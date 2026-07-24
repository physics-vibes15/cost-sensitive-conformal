# Deferral-cost sensitivity: does Mondrian+abstention still beat the cost-tuned
# threshold as the (previously free) human-review cost rises? Trains once per
# (dataset, seed); re-scores Mondrian at several deferral costs.
from __future__ import annotations
import sys, os
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl")
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from cost_conformal.data import load_builtin_dataset
from cost_conformal.conformal import ConformalPredictor
from cost_conformal.evaluation import CostMatrix, evaluate_prediction_mask, evaluate_hard_predictions, tune_cost_threshold

DATASETS = ["uci_default","bank_marketing","adult","aps_failure","diabetes130us","miniboone","fraud"]
SEEDS = [7, 19, 31]
ALPHA = 0.10
DEFER_COSTS = [0.0, 0.5, 1.0, 2.0]
FN, FP = 10.0, 1.0

rows = []
for name in DATASETS:
    ds = load_builtin_dataset(name, SEEDS[0])
    for seed in SEEDS:
        Xtr,Xtmp,ytr,ytmp = train_test_split(ds.X, ds.y, test_size=.4, stratify=ds.y, random_state=seed)
        Xcal,Xte,ycal,yte = train_test_split(Xtmp,ytmp,test_size=.5,stratify=ytmp,random_state=seed+1)
        model = make_pipeline(StandardScaler(with_mean=False), HistGradientBoostingClassifier(random_state=seed))
        model.fit(Xtr,ytr)
        cal_p, te_p = model.predict_proba(Xcal), model.predict_proba(Xte)
        cp = ConformalPredictor.fit(cal_p, ycal, alpha=ALPHA, mode="mondrian")
        mask = cp.predict_mask(te_p)
        thr = tune_cost_threshold(ycal, cal_p[:,1], CostMatrix(FP,FN,0.0))
        thr_pred = (te_p[:,1] >= thr).astype(int)
        for d in DEFER_COSTS:
            cm = CostMatrix(false_positive=FP, false_negative=FN, defer=d)
            m = evaluate_prediction_mask(yte, mask, cm)
            t = evaluate_hard_predictions(yte, thr_pred, cm)  # threshold never abstains -> defer-independent
            rows.append(dict(dataset=name, seed=seed, defer_cost=d,
                             mondrian_cost=m["mean_cost"], mondrian_abstain=m["abstention_rate"],
                             threshold_cost=t["mean_cost"]))
df = pd.DataFrame(rows)
agg = df.groupby(["dataset","defer_cost"]).mean(numeric_only=True).reset_index()
agg["mondrian_wins"] = agg["mondrian_cost"] < agg["threshold_cost"]
Path(ROOT/"results_large").mkdir(exist_ok=True)
agg.to_csv(ROOT/"results_large/deferral_sensitivity.csv", index=False)

# figure: mean cost vs deferral cost, Mondrian (solid) vs threshold (dashed), per dataset
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(10,5.5))
cmap = plt.get_cmap("tab10")
for i,name in enumerate(DATASETS):
    g = agg[agg.dataset==name].sort_values("defer_cost")
    ax.plot(g.defer_cost, g.mondrian_cost, "-o", color=cmap(i), label=name)
    ax.plot(g.defer_cost, g.threshold_cost, "--", color=cmap(i), alpha=0.6)
ax.set_xlabel("deferral (human-review) cost"); ax.set_ylabel("mean cost")
ax.set_title("Deferral-cost sensitivity: Mondrian+abstain (solid) vs cost-threshold (dashed)")
ax.legend(fontsize=8, ncol=2); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(ROOT/"results_large/deferral_sensitivity.png", dpi=150)

print("Mean cost by deferral cost (Mondrian vs threshold), and who wins:")
print(agg.round(3).to_string(index=False))
