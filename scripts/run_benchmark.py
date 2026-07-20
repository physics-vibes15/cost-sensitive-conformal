#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import pickle
import sys

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".matplotlib-cache"))
os.environ.setdefault("XDG_CACHE_HOME", str(ROOT / ".cache"))
os.environ.setdefault("SCIKIT_LEARN_DATA", str(ROOT / ".cache" / "scikit_learn_data"))
(ROOT / ".matplotlib-cache").mkdir(exist_ok=True)
(ROOT / ".cache").mkdir(exist_ok=True)

from cost_conformal.conformal import AdaptiveConformalPredictor, ConformalPredictor
from cost_conformal.data import (
    OPENML_DATASETS,
    Dataset,
    load_builtin_dataset,
    load_csv_dataset,
)
from cost_conformal.evaluation import (
    CostMatrix,
    evaluate_hard_predictions,
    evaluate_prediction_mask,
    hard_prediction_costs,
    prediction_mask_costs,
    tune_cost_threshold,
)
from cost_conformal.plots import (
    plot_cost_abstention_frontier,
    plot_coverage_bars,
    plot_deferral_sensitivity,
    plot_minority_coverage_by_dataset,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Benchmark cost-sensitive conformal prediction under imbalance."
    )
    parser.add_argument(
        "--datasets",
        nargs="+",
        default=list(OPENML_DATASETS),
        help="Datasets to run. Default: all 15 OpenML benchmarks.",
    )
    parser.add_argument("--csv", type=Path, help="Optional CSV dataset path.")
    parser.add_argument("--target", help="Target column for --csv.")
    parser.add_argument("--positive-label", default="1", help="Positive label for --csv.")
    parser.add_argument("--dataset-name", help="Name to use for the CSV dataset.")
    parser.add_argument("--alpha", type=float, default=0.10, help="Target error level.")
    parser.add_argument(
        "--seeds",
        nargs="+",
        type=int,
        default=[7, 19, 31, 42, 101, 202, 303, 404, 505, 606],
    )
    parser.add_argument("--model", choices=["hgb", "logreg"], default="hgb",
                        help="Base classifier: hgb (scales to 100k+ rows) or logreg.")
    parser.add_argument("--fp-cost", type=float, default=1.0)
    parser.add_argument("--fn-cost", type=float, default=10.0)
    parser.add_argument("--defer-cost", type=float, default=0.0)
    parser.add_argument("--defer-costs", nargs="+", type=float, default=[0.0, 0.5, 1.0, 2.0])
    parser.add_argument("--bootstrap-samples", type=int, default=1000)
    parser.add_argument("--bootstrap-seed", type=int, default=0)
    parser.add_argument("--raps-penalty", type=float, default=0.01)
    parser.add_argument("--review-capacity", type=float, default=0.10)
    parser.add_argument("--frontier-alpha-min", type=float, default=0.01)
    parser.add_argument("--frontier-alpha-max", type=float, default=0.45)
    parser.add_argument("--frontier-steps", type=int, default=23)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    parser.add_argument(
        "--no-resume",
        action="store_false",
        dest="resume",
        help="Ignore existing per-dataset/seed checkpoints.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not 0.0 < args.alpha < 1.0:
        raise SystemExit("--alpha must be in (0, 1)")
    if not 0.0 < args.frontier_alpha_min < args.frontier_alpha_max < 1.0:
        raise SystemExit(
            "--frontier-alpha-min and --frontier-alpha-max must satisfy "
            "0 < min < max < 1"
        )
    if args.frontier_steps < 2:
        raise SystemExit("--frontier-steps must be at least 2")
    if not 0.0 <= args.review_capacity <= 1.0:
        raise SystemExit("--review-capacity must be in [0, 1]")

    print(
        f"Benchmark start: {len(args.datasets) + int(bool(args.csv))} datasets, "
        f"{len(args.seeds)} seeds, model={args.model}, output={args.output_dir}",
        flush=True,
    )
    args.output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.output_dir / "checkpoints"
    checkpoint_dir.mkdir(exist_ok=True)

    costs = CostMatrix(
        false_positive=args.fp_cost,
        false_negative=args.fn_cost,
        defer=args.defer_cost,
    )

    datasets: list[Dataset] = [
        load_builtin_dataset(name, args.seeds[0]) for name in args.datasets
    ]
    if args.csv:
        if not args.target:
            raise SystemExit("--target is required when --csv is provided")
        datasets.append(
            load_csv_dataset(
                args.csv,
                target=args.target,
                positive_label=args.positive_label,
                dataset_name=args.dataset_name,
            )
        )

    method_rows: list[dict[str, float | str | int]] = []
    frontier_rows: list[dict[str, float | str | int]] = []
    deferral_rows: list[dict[str, float | str | int | bool]] = []

    for dataset in datasets:
        for seed in args.seeds:
            checkpoint = checkpoint_path(checkpoint_dir, dataset.name, seed, args)
            if args.resume and checkpoint.exists():
                print(f"Skipping {dataset.name} seed={seed}; checkpoint exists.", flush=True)
                result = load_checkpoint(checkpoint)
            else:
                print(f"Running {dataset.name} seed={seed}...", flush=True)
                result = run_one_dataset(
                    dataset,
                    seed,
                    args.alpha,
                    costs,
                    defer_costs=args.defer_costs,
                    bootstrap_samples=args.bootstrap_samples,
                    bootstrap_seed=args.bootstrap_seed,
                    raps_penalty=args.raps_penalty,
                    review_capacity=args.review_capacity,
                    model_name=args.model,
                    frontier_alpha_min=args.frontier_alpha_min,
                    frontier_alpha_max=args.frontier_alpha_max,
                    frontier_steps=args.frontier_steps,
                )
                save_checkpoint(checkpoint, result)
                print(f"Saved checkpoint: {checkpoint.name}", flush=True)
            method_rows.extend(result["method_rows"])
            frontier_rows.extend(result["frontier_rows"])
            deferral_rows.extend(result["deferral_rows"])

    print("Building summary tables...", flush=True)
    method_table = pd.DataFrame(method_rows)
    frontier = pd.DataFrame(frontier_rows)
    deferral = pd.DataFrame(deferral_rows)
    method_summary = summarize_methods(method_table)
    deferral_summary = summarize_deferral(deferral)

    print("Writing CSV outputs...", flush=True)
    method_table.to_csv(args.output_dir / "method_table.csv", index=False)
    method_summary.to_csv(args.output_dir / "method_summary.csv", index=False)
    frontier.to_csv(args.output_dir / "frontier.csv", index=False)
    deferral.to_csv(args.output_dir / "deferral_table.csv", index=False)
    deferral_summary.to_csv(args.output_dir / "deferral_sensitivity.csv", index=False)
    print("Rendering plots...", flush=True)
    plot_coverage_bars(
        method_table,
        args.output_dir / "coverage_bars.png",
        target_coverage=1.0 - args.alpha,
    )
    plot_cost_abstention_frontier(frontier, args.output_dir / "cost_abstention_frontier.png")
    plot_minority_coverage_by_dataset(
        method_table,
        args.output_dir / "minority_coverage_by_dataset.png",
        target_coverage=1.0 - args.alpha,
    )
    plot_deferral_sensitivity(
        deferral_summary, args.output_dir / "deferral_sensitivity.png"
    )

    summary_cols = [
        "method",
        "marginal_coverage",
        "coverage_class_0",
        "coverage_class_1",
        "average_set_size",
        "abstention_rate",
        "mean_cost",
    ]
    summary = method_table.groupby("method")[summary_cols[1:]].mean().reset_index()
    print(summary[summary_cols].round(4).to_string(index=False))
    print(f"\nWrote outputs to {args.output_dir.resolve()}")


def checkpoint_path(
    checkpoint_dir: Path,
    dataset_name: str,
    seed: int,
    args: argparse.Namespace,
) -> Path:
    safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in dataset_name)
    key = checkpoint_key(dataset_name, seed, args)
    return checkpoint_dir / f"{safe_name}_seed{seed}_{key}.pkl"


def checkpoint_key(dataset_name: str, seed: int, args: argparse.Namespace) -> str:
    payload = {
        "dataset": dataset_name,
        "seed": seed,
        "csv": str(args.csv) if args.csv else None,
        "target": args.target,
        "positive_label": args.positive_label,
        "dataset_name": args.dataset_name,
        "alpha": args.alpha,
        "model": args.model,
        "fp_cost": args.fp_cost,
        "fn_cost": args.fn_cost,
        "defer_cost": args.defer_cost,
        "defer_costs": args.defer_costs,
        "bootstrap_samples": args.bootstrap_samples,
        "bootstrap_seed": args.bootstrap_seed,
        "raps_penalty": args.raps_penalty,
        "review_capacity": args.review_capacity,
        "frontier_alpha_min": args.frontier_alpha_min,
        "frontier_alpha_max": args.frontier_alpha_max,
        "frontier_steps": args.frontier_steps,
    }
    raw = json.dumps(payload, sort_keys=True).encode()
    return hashlib.sha1(raw).hexdigest()[:12]


def load_checkpoint(path: Path) -> dict[str, list[dict[str, float | str | int | bool]]]:
    with path.open("rb") as handle:
        return pickle.load(handle)


def save_checkpoint(
    path: Path,
    result: dict[str, list[dict[str, float | str | int | bool]]],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(".tmp")
    with tmp_path.open("wb") as handle:
        pickle.dump(result, handle)
    tmp_path.replace(path)


def log_step(dataset_name: str, seed: int, message: str) -> None:
    print(f"[{dataset_name} seed={seed}] {message}", flush=True)


def run_one_dataset(
    dataset: Dataset,
    seed: int,
    alpha: float,
    costs: CostMatrix,
    defer_costs: list[float],
    bootstrap_samples: int,
    bootstrap_seed: int,
    raps_penalty: float,
    review_capacity: float,
    model_name: str,
    frontier_alpha_min: float,
    frontier_alpha_max: float,
    frontier_steps: int,
) -> dict[str, list[dict[str, float | str | int | bool]]]:
    log_step(dataset.name, seed, "Splitting train/calibration/test data")
    X_train, X_tmp, y_train, y_tmp = train_test_split(
        dataset.X,
        dataset.y,
        test_size=0.40,
        stratify=dataset.y,
        random_state=seed,
    )
    X_cal, X_test, y_cal, y_test = train_test_split(
        X_tmp,
        y_tmp,
        test_size=0.50,
        stratify=y_tmp,
        random_state=seed + 1,
    )

    log_step(dataset.name, seed, f"Fitting base {model_name} model")
    model, _ = make_model(model_name, seed)
    model.fit(X_train, y_train)

    log_step(dataset.name, seed, "Predicting calibration/test probabilities")
    cal_proba = model.predict_proba(X_cal)
    test_proba = model.predict_proba(X_test)

    method_rows = []
    mondrian_mask = None
    for method_name, mode in [
        ("marginal_cp", "marginal"),
        ("mondrian_cp", "mondrian"),
    ]:
        log_step(dataset.name, seed, f"Evaluating {method_name}")
        cp = ConformalPredictor.fit(cal_proba, y_cal, alpha=alpha, mode=mode)
        prediction_mask = cp.predict_mask(test_proba)
        if mode == "mondrian":
            mondrian_mask = prediction_mask
        row = evaluate_prediction_mask(y_test, prediction_mask, costs)
        row.update({"dataset": dataset.name, "seed": seed, "method": method_name, "alpha": alpha})
        method_rows.append(row)

    for method_name, penalty in [
        ("aps_cp", 0.0),
        ("raps_cp", raps_penalty),
    ]:
        log_step(dataset.name, seed, f"Evaluating {method_name}")
        cp = AdaptiveConformalPredictor.fit(
            cal_proba, y_cal, alpha=alpha, penalty=penalty
        )
        row = evaluate_prediction_mask(y_test, cp.predict_mask(test_proba), costs)
        row.update({"dataset": dataset.name, "seed": seed, "method": method_name, "alpha": alpha})
        method_rows.append(row)

    log_step(dataset.name, seed, "Tuning cost-controlled Mondrian alpha")
    tuned_alpha = tune_cost_controlled_mondrian_alpha(
        cal_proba,
        y_cal,
        costs,
        target_coverage=1.0 - alpha,
        alpha_grid=np.linspace(frontier_alpha_min, frontier_alpha_max, frontier_steps),
        seed=seed,
    )
    tuned_cp = ConformalPredictor.fit(
        cal_proba, y_cal, alpha=tuned_alpha, mode="mondrian"
    )
    tuned_row = evaluate_prediction_mask(y_test, tuned_cp.predict_mask(test_proba), costs)
    tuned_row.update(
        {
            "dataset": dataset.name,
            "seed": seed,
            "method": "cost_controlled_mondrian",
            "alpha": tuned_alpha,
        }
    )
    method_rows.append(tuned_row)

    log_step(dataset.name, seed, "Tuning cost threshold baseline")
    threshold = tune_cost_threshold(y_cal, cal_proba[:, 1], costs)
    threshold_pred = (test_proba[:, 1] >= threshold).astype(int)
    threshold_row = evaluate_hard_predictions(y_test, threshold_pred, costs)
    threshold_row.update(
        {
            "dataset": dataset.name,
            "seed": seed,
            "method": "cost_tuned_threshold",
            "alpha": np.nan,
            "threshold": threshold,
        }
    )
    method_rows.append(threshold_row)

    log_step(dataset.name, seed, "Fitting class-weighted baseline")
    weighted_model, weighted_final_step = make_model(model_name, seed)
    sample_weight = balanced_sample_weight(y_train)
    weighted_model.fit(
        X_train,
        y_train,
        **{f"{weighted_final_step}__sample_weight": sample_weight},
    )
    weighted_cal_proba = weighted_model.predict_proba(X_cal)
    weighted_test_proba = weighted_model.predict_proba(X_test)
    weighted_threshold = tune_cost_threshold(y_cal, weighted_cal_proba[:, 1], costs)
    weighted_pred = (weighted_test_proba[:, 1] >= weighted_threshold).astype(int)
    weighted_row = evaluate_hard_predictions(y_test, weighted_pred, costs)
    weighted_row.update(
        {
            "dataset": dataset.name,
            "seed": seed,
            "method": "class_weighted_threshold",
            "alpha": np.nan,
            "threshold": weighted_threshold,
        }
    )
    method_rows.append(weighted_row)

    log_step(dataset.name, seed, "Tuning confidence rejector")
    confidence_tau = tune_confidence_tau(y_cal, cal_proba, costs)
    confidence_mask = confidence_reject_mask(test_proba, confidence_tau)
    confidence_row = evaluate_prediction_mask(y_test, confidence_mask, costs)
    confidence_row.update(
        {
            "dataset": dataset.name,
            "seed": seed,
            "method": "confidence_rejector",
            "alpha": np.nan,
            "threshold": confidence_tau,
        }
    )
    method_rows.append(confidence_row)

    if mondrian_mask is None:
        raise RuntimeError("Mondrian prediction mask was not computed")
    log_step(dataset.name, seed, "Applying capacity-limited Mondrian")
    capacity_mask = capacity_limited_mask(
        mondrian_mask,
        test_proba,
        max_defer_rate=review_capacity,
    )
    capacity_row = evaluate_prediction_mask(y_test, capacity_mask, costs)
    capacity_row.update(
        {
            "dataset": dataset.name,
            "seed": seed,
            "method": "capacity_limited_mondrian",
            "alpha": alpha,
            "review_capacity": review_capacity,
        }
    )
    method_rows.append(capacity_row)

    deferral_rows = []
    for defer_cost in defer_costs:
        log_step(dataset.name, seed, f"Bootstrapping deferral cost={defer_cost}")
        defer_cost_matrix = CostMatrix(
            false_positive=costs.false_positive,
            false_negative=costs.false_negative,
            defer=defer_cost,
        )
        mondrian_metrics = evaluate_prediction_mask(
            y_test, mondrian_mask, defer_cost_matrix
        )
        threshold_metrics = evaluate_hard_predictions(
            y_test, threshold_pred, defer_cost_matrix
        )
        mondrian_cost = prediction_mask_costs(y_test, mondrian_mask, defer_cost_matrix)
        threshold_cost = hard_prediction_costs(y_test, threshold_pred, defer_cost_matrix)
        boot = paired_bootstrap_diff(
            mondrian_cost - threshold_cost,
            samples=bootstrap_samples,
            seed=bootstrap_seed + seed,
        )
        deferral_rows.append(
            {
                "dataset": dataset.name,
                "seed": seed,
                "defer_cost": defer_cost,
                "mondrian_cost": mondrian_metrics["mean_cost"],
                "mondrian_abstain": mondrian_metrics["abstention_rate"],
                "threshold_cost": threshold_metrics["mean_cost"],
                "cost_diff": boot["observed"],
                "cost_diff_ci_lo": boot["ci_lo"],
                "cost_diff_ci_hi": boot["ci_hi"],
                "p_mondrian_cheaper": boot["p_less_than_zero"],
                "mondrian_wins": mondrian_metrics["mean_cost"]
                < threshold_metrics["mean_cost"],
            }
        )

    frontier_rows = []
    log_step(dataset.name, seed, f"Building frontier ({frontier_steps} alpha steps)")
    alpha_grid = np.linspace(frontier_alpha_min, frontier_alpha_max, frontier_steps)
    for frontier_alpha in alpha_grid:
        for method_name, mode in [
            ("marginal_cp", "marginal"),
            ("mondrian_cp", "mondrian"),
        ]:
            cp = ConformalPredictor.fit(
                cal_proba, y_cal, alpha=float(frontier_alpha), mode=mode
            )
            row = evaluate_prediction_mask(y_test, cp.predict_mask(test_proba), costs)
            row.update(
                {
                    "dataset": dataset.name,
                    "seed": seed,
                    "method": method_name,
                    "alpha": float(frontier_alpha),
                }
            )
            frontier_rows.append(row)

    threshold_frontier = threshold_row.copy()
    threshold_frontier.update({"method": "cost_tuned_threshold", "alpha": np.nan})
    frontier_rows.append(threshold_frontier)

    return {
        "method_rows": method_rows,
        "frontier_rows": frontier_rows,
        "deferral_rows": deferral_rows,
    }


def make_model(model_name: str, seed: int):
    if model_name == "hgb":
        return (
            make_pipeline(
                StandardScaler(with_mean=False),
                HistGradientBoostingClassifier(random_state=seed),
            ),
            "histgradientboostingclassifier",
        )
    return (
        make_pipeline(
            StandardScaler(),
            LogisticRegression(
                max_iter=3000,
                solver="lbfgs",
                random_state=seed,
            ),
        ),
        "logisticregression",
    )


def balanced_sample_weight(y: np.ndarray) -> np.ndarray:
    y = np.asarray(y, dtype=int)
    counts = np.bincount(y, minlength=2)
    weights = np.zeros(2, dtype=float)
    present = counts > 0
    weights[present] = y.size / (present.sum() * counts[present])
    return weights[y]


def tune_confidence_tau(
    cal_y: np.ndarray,
    cal_proba: np.ndarray,
    costs: CostMatrix,
    grid_size: int = 101,
) -> float:
    thresholds = np.linspace(0.5, 1.0, grid_size)
    losses = []
    for tau in thresholds:
        losses.append(
            evaluate_prediction_mask(
                cal_y, confidence_reject_mask(cal_proba, tau), costs
            )["mean_cost"]
        )
    return float(thresholds[int(np.argmin(losses))])


def tune_cost_controlled_mondrian_alpha(
    cal_proba: np.ndarray,
    cal_y: np.ndarray,
    costs: CostMatrix,
    target_coverage: float,
    alpha_grid: np.ndarray,
    seed: int,
) -> float:
    idx = np.arange(cal_y.size)
    if np.min(np.bincount(cal_y, minlength=2)) < 2:
        return float(alpha_grid[0])
    fit_idx, tune_idx = train_test_split(
        idx,
        test_size=0.5,
        stratify=cal_y,
        random_state=seed + 17,
    )
    candidates = []
    for alpha in alpha_grid:
        cp = ConformalPredictor.fit(
            cal_proba[fit_idx], cal_y[fit_idx], alpha=float(alpha), mode="mondrian"
        )
        metrics = evaluate_prediction_mask(
            cal_y[tune_idx], cp.predict_mask(cal_proba[tune_idx]), costs
        )
        if metrics["coverage_class_1"] >= target_coverage:
            candidates.append((metrics["mean_cost"], float(alpha)))
    if candidates:
        return min(candidates)[1]
    return float(alpha_grid[0])


def confidence_reject_mask(proba: np.ndarray, tau: float) -> np.ndarray:
    pred = np.argmax(proba, axis=1)
    confident = np.max(proba, axis=1) >= tau
    mask = np.ones_like(proba, dtype=bool)
    mask[confident] = False
    mask[np.flatnonzero(confident), pred[confident]] = True
    return mask


def capacity_limited_mask(
    prediction_mask: np.ndarray,
    proba: np.ndarray,
    max_defer_rate: float,
) -> np.ndarray:
    mask = np.asarray(prediction_mask, dtype=bool).copy()
    deferred = np.flatnonzero(mask.sum(axis=1) != 1)
    max_deferred = int(np.floor(max_defer_rate * mask.shape[0]))
    overflow = deferred.size - max_deferred
    if overflow <= 0:
        return mask

    confidence = np.max(proba[deferred], axis=1)
    automate = deferred[np.argsort(-confidence)[:overflow]]
    pred = np.argmax(proba[automate], axis=1)
    mask[automate] = False
    mask[automate, pred] = True
    return mask


def summarize_methods(method_table: pd.DataFrame) -> pd.DataFrame:
    metric_cols = [
        "marginal_coverage",
        "coverage_class_0",
        "coverage_class_1",
        "average_set_size",
        "abstention_rate",
        "mean_cost",
    ]
    rows = []
    for (dataset, method), group in method_table.groupby(["dataset", "method"]):
        row = {"dataset": dataset, "method": method, "n_seeds": int(group["seed"].nunique())}
        for metric in metric_cols:
            mean, lo, hi = mean_ci(group[metric].to_numpy(dtype=float))
            row[f"{metric}_mean"] = mean
            row[f"{metric}_ci_lo"] = lo
            row[f"{metric}_ci_hi"] = hi
        rows.append(row)
    return pd.DataFrame(rows)


def summarize_deferral(deferral: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (dataset, defer_cost), group in deferral.groupby(["dataset", "defer_cost"]):
        diff_mean, diff_lo, diff_hi = mean_ci(group["cost_diff"].to_numpy(dtype=float))
        rows.append(
            {
                "dataset": dataset,
                "defer_cost": defer_cost,
                "n_seeds": int(group["seed"].nunique()),
                "mondrian_cost": float(group["mondrian_cost"].mean()),
                "mondrian_abstain": float(group["mondrian_abstain"].mean()),
                "threshold_cost": float(group["threshold_cost"].mean()),
                "cost_diff": diff_mean,
                "cost_diff_ci_lo": diff_lo,
                "cost_diff_ci_hi": diff_hi,
                "p_mondrian_cheaper": float(group["p_mondrian_cheaper"].mean()),
                "mondrian_wins": bool(diff_mean < 0.0),
            }
        )
    return pd.DataFrame(rows)


def mean_ci(values: np.ndarray) -> tuple[float, float, float]:
    values = values[np.isfinite(values)]
    mean = float(np.mean(values))
    if values.size < 2:
        return mean, float("nan"), float("nan")
    half_width = 1.96 * float(np.std(values, ddof=1)) / np.sqrt(values.size)
    return mean, mean - half_width, mean + half_width


def paired_bootstrap_diff(
    paired_diffs: np.ndarray,
    samples: int,
    seed: int,
) -> dict[str, float]:
    paired_diffs = np.asarray(paired_diffs, dtype=float)
    observed = float(np.mean(paired_diffs))
    if samples <= 0 or paired_diffs.size == 0:
        return {
            "observed": observed,
            "ci_lo": float("nan"),
            "ci_hi": float("nan"),
            "p_less_than_zero": float("nan"),
        }
    rng = np.random.default_rng(seed)
    boot_means = np.empty(samples, dtype=float)
    for idx in range(samples):
        boot_means[idx] = np.mean(
            paired_diffs[rng.integers(0, paired_diffs.size, size=paired_diffs.size)]
        )
    lo, hi = np.quantile(boot_means, [0.025, 0.975])
    return {
        "observed": observed,
        "ci_lo": float(lo),
        "ci_hi": float(hi),
        "p_less_than_zero": float(np.mean(boot_means < 0.0)),
    }


if __name__ == "__main__":
    main()
