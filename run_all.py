# =============================================================================
# Cost-Sensitive Conformal Prediction under Imbalance -- full reproducible run.
# Regenerates EVERY table and figure in the paper, over all datasets.
#   * 7 imbalanced datasets: auto-downloaded from OpenML
#   * 1 balanced control (Credit-Card 2023): put creditcard_2023.csv beside this
#     script (from kaggle.com/datasets/nelgiriyewithana/credit-card-fraud-detection-dataset-2023)
# Paste into a Colab cell or run: python run_all.py   (CPU, ~3-4 min)
# Outputs: results_table.csv, fig_minority_coverage.png, fig_deferral_sensitivity.png
# =============================================================================
import os, warnings, numpy as np, pandas as pd
warnings.filterwarnings("ignore")
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score, average_precision_score
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import datetime

# ---- where to save results (so you never lose them) ---------------------------
# Set OUTPUT_DIR to a fixed path if you want; otherwise it is chosen automatically:
#   * on Google Colab  -> mounts your Google Drive and saves there (persists)
#   * on your computer -> Desktop, else Documents, else Downloads, else home
# Each run creates its own timestamped subfolder, so nothing gets overwritten.
OUTPUT_DIR = None  # e.g. "/content/drive/MyDrive/my_results" or r"C:\\Users\\me\\Desktop"

def resolve_output_dir():
    if OUTPUT_DIR:
        base = OUTPUT_DIR
    else:
        try:
            import google.colab  # running on Colab?
            from google.colab import drive
            if not os.path.ismount("/content/drive"):
                drive.mount("/content/drive")
            base = "/content/drive/MyDrive"
        except Exception:
            home = os.path.expanduser("~")
            base = home
            for cand in ("Desktop", "Documents", "Downloads"):
                if os.path.isdir(os.path.join(home, cand)):
                    base = os.path.join(home, cand); break
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    out = os.path.join(base, "conformal_results", stamp)
    os.makedirs(out, exist_ok=True)
    return out

OUT_DIR = resolve_output_dir()
print(f"Results will be saved to:\n  {OUT_DIR}")

SEEDS = [7, 19, 31, 42, 101, 202, 303, 404, 505, 606]; ALPHA = 0.10
FN, FP = 10.0, 1.0
DEFER_GRID = np.linspace(0, 2, 9)

# (name, loader-kwargs or None for CSV, positive-rule, is_control)
OPENML = [
    ("uci_default",    dict(data_id=42477),          lambda y: y.astype(str) == "1"),
    ("bank_marketing", dict(name="bank-marketing"),  lambda y: y.astype(str) == "2"),
    ("adult",          dict(name="adult", version=2),lambda y: y.astype(str) == ">50K"),
    ("aps_failure",    dict(data_id=41138),          lambda y: y.astype(str) == "pos"),
    ("diabetes130us",  dict(data_id=4541),           lambda y: y.astype(str) == "<30"),
    ("miniboone",      dict(data_id=41150),          lambda y: y.astype(str) == "True"),
    ("fraud",          dict(data_id=1597),           lambda y: y.astype(str) == "1"),
]

def load_openml(kw, pos):
    d = fetch_openml(as_frame=True, parser="auto", **kw); X = d.data.copy()
    for c in X.columns:
        if str(X[c].dtype) in ("object", "category"):
            X[c] = X[c].astype("category").cat.codes
    return X.fillna(0).to_numpy(float), pos(d.target).astype(int).to_numpy()

def cq(s, a):
    s = np.sort(s); k = int(np.ceil((s.size + 1) * (1 - a))); return float(s[min(max(k, 1), s.size) - 1])
def fit_marginal(Pc, yc, a): return cq(1 - Pc[np.arange(len(yc)), yc], a)
def fit_mondrian(Pc, yc, a): return np.array([cq(1 - Pc[yc == c, c], a) for c in (0, 1)])
def evaluate(mask, y, defer_cost):
    size = mask.sum(1); automated = size == 1; ypred = np.argmax(mask, 1)
    cost = np.full(len(y), defer_cost, float); a = automated
    cost[a & (y == 0) & (ypred == 1)] = FP; cost[a & (y == 1) & (ypred == 0)] = FN; cost[a & (y == ypred)] = 0.0
    cov = mask[np.arange(len(y)), y]
    return dict(marg=cov.mean(), cov1=cov[y == 1].mean(), abstain=(~automated).mean(), cost=cost.mean())
def tune_threshold(yc, pc):
    ths = np.linspace(0, 1, 501); pred = pc[:, None] >= ths[None, :]; y = yc[:, None]
    mc = FP * ((y == 0) & pred).mean(0) + FN * ((y == 1) & ~pred).mean(0); return float(ths[int(np.argmin(mc))])
def threshold_cost(pt, y, thr):
    p = (pt >= thr).astype(int)
    return float(np.mean([FN if (a == 0 and b == 1) else FP if (a == 1 and b == 0) else 0 for a, b in zip(p, y)]))
def threshold_cost_percase(pt, y, thr):
    p = (pt >= thr).astype(int)
    c = np.zeros(len(y)); c[(p==1)&(y==0)] = FP; c[(p==0)&(y==1)] = FN; return c
def mondrian_cost_percase(mask, y, defer_cost=0.0):
    size = mask.sum(1); auto = size==1; yp = np.argmax(mask,1)
    c = np.full(len(y), defer_cost, float)
    c[auto&(y==0)&(yp==1)] = FP; c[auto&(y==1)&(yp==0)] = FN; c[auto&(y==yp)] = 0.0; return c
def fit_model(Xtr, ytr, seed):
    return make_pipeline(StandardScaler(with_mean=False), HistGradientBoostingClassifier(random_state=seed)).fit(Xtr, ytr)

# assemble dataset list (control appended only if the CSV is present)
datasets = [(n, "openml", kw, pos, False) for (n, kw, pos) in OPENML]
if os.path.exists("creditcard_2023.csv"):
    datasets.append(("creditcard_2023", "csv", None, None, True))
    print("Balanced control creditcard_2023.csv found -> included.")
else:
    print("(control creditcard_2023.csv not found -> running 7 imbalanced datasets only)")

rows = []
for name, kind, kw, pos, is_ctrl in datasets:
    if kind == "openml":
        X, y = load_openml(kw, pos)
    else:
        dfc = pd.read_csv("creditcard_2023.csv").drop(columns=["id"], errors="ignore")
        y = dfc["Class"].astype(int).to_numpy(); X = dfc.drop(columns=["Class"]).to_numpy(float)
    acc = {k: [] for k in ["marg_cov","marg_min","mond_cov","mond_min","mond_cost","mond_ab","b05","bc","auroc","auprc"]}
    pc_mond = pc_thr = None  # per-case cost arrays (captured on first seed) for paired bootstrap
    for sd in SEEDS:
        Xtr, Xt, ytr, yt = train_test_split(X, y, test_size=.4, stratify=y, random_state=sd)
        Xca, Xte, yca, yte = train_test_split(Xt, yt, test_size=.5, stratify=yt, random_state=sd+1)
        clf = fit_model(Xtr, ytr, sd); Pc, Pt = clf.predict_proba(Xca), clf.predict_proba(Xte)
        mg = evaluate((1 - Pt) <= fit_marginal(Pc, yca, ALPHA), yte, 0.0)
        mo = evaluate((1 - Pt) <= fit_mondrian(Pc, yca, ALPHA), yte, 0.0)
        thr = tune_threshold(yca, Pc[:, 1])
        acc["marg_cov"].append(mg["marg"]); acc["marg_min"].append(mg["cov1"])
        acc["mond_cov"].append(mo["marg"]); acc["mond_min"].append(mo["cov1"])
        acc["mond_cost"].append(mo["cost"]); acc["mond_ab"].append(mo["abstain"])
        acc["b05"].append(threshold_cost(Pt[:, 1], yte, 0.5)); acc["bc"].append(threshold_cost(Pt[:, 1], yte, thr))
        acc["auroc"].append(roc_auc_score(yte, Pt[:, 1])); acc["auprc"].append(average_precision_score(yte, Pt[:, 1]))
        if sd == SEEDS[0]:
            mask0 = (1 - Pt) <= fit_mondrian(Pc, yca, ALPHA)
            pc_mond = mondrian_cost_percase(mask0, yte, 0.0)
            pc_thr = threshold_cost_percase(Pt[:, 1], yte, thr)
    mc = np.array(acc["mond_cost"]); half = 1.96 * mc.std(ddof=1) / np.sqrt(len(mc))
    rng = np.random.default_rng(0); n = len(pc_mond); idx = rng.integers(0, n, size=(1000, n))
    p_cheaper = float((pc_mond[idx].mean(1) < pc_thr[idx].mean(1)).mean())
    rows.append({"dataset": name, "n": len(y), "pos": round(float(y.mean()), 4), "control": is_ctrl,
                 "ci_lo": round(float(mc.mean()-half), 3), "ci_hi": round(float(mc.mean()+half), 3),
                 "p_mond_cheaper": round(p_cheaper, 3),
                 **{k: round(float(np.mean(v)), 3) for k, v in acc.items()}})
tab = pd.DataFrame(rows)

pd.set_option("display.width", 200)
print("\n== DISCRIMINATION ==");  print(tab[["dataset","n","pos","auroc","auprc"]].to_string(index=False))
print("\n== COVERAGE (target 0.90) =="); print(tab[["dataset","marg_cov","marg_min","mond_cov","mond_min"]].to_string(index=False))
print("\n== COST (deferral cost = 0), 95% CI on Mondrian cost, paired-bootstrap P(Mondrian cheaper) ==")
print(tab[["dataset","b05","bc","mond_cost","mond_ab","ci_lo","ci_hi","p_mond_cheaper"]].to_string(index=False))
tab.to_csv(os.path.join(OUT_DIR, "results_table.csv"), index=False)

# ---- Figure 1: minority coverage, ALL datasets (control included), sorted ----
t = tab.sort_values("marg_min").reset_index(drop=True); x = np.arange(len(t)); w = 0.38
fig, ax = plt.subplots(figsize=(12, 4.6))
ax.bar(x - w/2, t.marg_min, w, label="Marginal CP", color="#8899aa")
ax.bar(x + w/2, t.mond_min, w, label="Mondrian CP", color="#c0392b")
ax.axhline(0.9, ls="--", color="k", label="target 90%"); ax.set_ylim(0, 1.08)
lbls = [f"{n}*" if c else n for n, c in zip(t.dataset, t.control)]
ax.set_xticks(x); ax.set_xticklabels(lbls, rotation=30, ha="right")
ax.set_ylabel("minority-class coverage")
ax.set_title("Minority-class coverage: marginal CP fails under imbalance, class-conditional restores it  (*=balanced control)")
ax.legend(); fig.tight_layout(); fig.savefig(os.path.join(OUT_DIR, "fig_minority_coverage.png"), dpi=150); plt.close(fig)

# ---- Figure 2: deferral-cost sensitivity, IMBALANCED only (control is separable, cost~0) ----
fig, ax = plt.subplots(figsize=(10, 5.5)); cm = plt.get_cmap("tab10")
imb = tab[~tab.control].reset_index(drop=True)
for i, r in imb.iterrows():
    ax.plot(DEFER_GRID, r.mond_cost + DEFER_GRID * r.mond_ab, "-o", color=cm(i), label=r.dataset)  # affine: cost0 + d*abstain
    ax.plot(DEFER_GRID, np.full_like(DEFER_GRID, r.bc), "--", color=cm(i), alpha=0.6)
ax.set_xlabel("deferral (human-review) cost"); ax.set_ylabel("mean cost")
ax.set_title("Deferral-cost sensitivity: Mondrian+abstain (solid) vs cost-threshold (dashed)")
ax.legend(fontsize=8, ncol=2); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(os.path.join(OUT_DIR, "fig_deferral_sensitivity.png"), dpi=150); plt.close(fig)

print("\nSaved to:", OUT_DIR)
for f in ("results_table.csv", "fig_minority_coverage.png", "fig_deferral_sensitivity.png"):
    print("   -", os.path.join(OUT_DIR, f))
# On Colab, also offer a direct download to your computer:
try:
    import google.colab
    from google.colab import files
    for f in ("results_table.csv", "fig_minority_coverage.png", "fig_deferral_sensitivity.png"):
        files.download(os.path.join(OUT_DIR, f))
except Exception:
    pass
