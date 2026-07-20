#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
from pathlib import Path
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
(ROOT / ".matplotlib-cache").mkdir(exist_ok=True)
(ROOT / ".cache").mkdir(exist_ok=True)

from cost_conformal.conformal import ConformalPredictor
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
    parser.add_argument("--seeds", nargs="+", type=int, default=[7, 19, 31])
    parser.add_argument("--model", choices=["hgb", "logreg"], default="hgb",
                        help="Base classifier: hgb (scales to 100k+ rows) or logreg.")
    parser.add_argument("--fp-cost", type=float, default=1.0)
    parser.add_argument("--fn-cost", type=float, default=10.0)
    parser.add_argument("--defer-cost", type=float, default=0.0)
    parser.add_argument("--defer-costs", nargs="+", type=float, default=[0.0, 0.5, 1.0, 2.0])
    parser.add_argument("--frontier-alpha-min", type=float, default=0.01)
    parser.add_argument("--frontier-alpha-max", type=float, default=0.45)
    parser.add_argument("--frontier-steps", type=int, default=23)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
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

    args.output_dir.mkdir(parents=True, exist_ok=True)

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
            result = run_one_dataset(
                dataset,
                seed,
                args.alpha,
                costs,
                defer_costs=args.defer_costs,
                model_name=args.model,
                frontier_alpha_min=args.frontier_alpha_min,
                frontier_alpha_max=args.frontier_alpha_max,
                frontier_steps=args.frontier_steps,
            )
            method_rows.extend(result["method_rows"])
            frontier_rows.extend(result["frontier_rows"])
            deferral_rows.extend(result["deferral_rows"])

    method_table = pd.DataFrame(method_rows)
    frontier = pd.DataFrame(frontier_rows)
    deferral = pd.DataFrame(deferral_rows)
    deferral_summary = (
        deferral.groupby(["dataset", "defer_cost"]).mean(numeric_only=True).reset_index()
    )
    deferral_summary["mondrian_wins"] = (
        deferral_summary["mondrian_cost"] < deferral_summary["threshold_cost"]
    )

    method_table.to_csv(args.output_dir / "method_table.csv", index=False)
    frontier.to_csv(args.output_dir / "frontier.csv", index=False)
    deferral_summary.to_csv(args.output_dir / "deferral_sensitivity.csv", index=False)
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


def run_one_dataset(
    dataset: Dataset,
    seed: int,
    alpha: float,
    costs: CostMatrix,
    defer_costs: list[float],
    model_name: str,
    frontier_alpha_min: float,
    frontier_alpha_max: float,
    frontier_steps: int,
) -> dict[str, list[dict[str, float | str | int | bool]]]:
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

    if model_name == "hgb":
        model = make_pipeline(
            StandardScaler(with_mean=False),
            HistGradientBoostingClassifier(random_state=seed),
        )
    else:
        model = make_pipeline(
            StandardScaler(),
            LogisticRegression(
                max_iter=3000,
                class_weight="balanced",
                solver="lbfgs",
                random_state=seed,
            ),
        )
    model.fit(X_train, y_train)

    cal_proba = model.predict_proba(X_cal)
    test_proba = model.predict_proba(X_test)

    method_rows = []
    mondrian_mask = None
    for method_name, mode in [
        ("marginal_cp", "marginal"),
        ("mondrian_cp", "mondrian"),
    ]:
        cp = ConformalPredictor.fit(cal_proba, y_cal, alpha=alpha, mode=mode)
        prediction_mask = cp.predict_mask(test_proba)
        if mode == "mondrian":
            mondrian_mask = prediction_mask
        row = evaluate_prediction_mask(y_test, prediction_mask, costs)
        row.update({"dataset": dataset.name, "seed": seed, "method": method_name, "alpha": alpha})
        method_rows.append(row)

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

    deferral_rows = []
    if mondrian_mask is None:
        raise RuntimeError("Mondrian prediction mask was not computed")
    for defer_cost in defer_costs:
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
        deferral_rows.append(
            {
                "dataset": dataset.name,
                "seed": seed,
                "defer_cost": defer_cost,
                "mondrian_cost": mondrian_metrics["mean_cost"],
                "mondrian_abstain": mondrian_metrics["abstention_rate"],
                "threshold_cost": threshold_metrics["mean_cost"],
                "mondrian_wins": mondrian_metrics["mean_cost"]
                < threshold_metrics["mean_cost"],
            }
        )

    frontier_rows = []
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


if __name__ == "__main__":
    main()
