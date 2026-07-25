"""Post-process existing results into a new folder with explicit degenerate method handling."""

import sys
from pathlib import Path
import json
import shutil

sys.path.insert(0, ".")

import pandas as pd
import numpy as np

# Import summary and plotting logic directly from run_benchmark
from scripts.run_benchmark import (
    summarize_methods,
    summarize_deferral,
    paired_method_tests,
    cross_dataset_tests,
    credit_default_case,
    summarize_ablations,
    failure_analysis,
    summarize_models,
    plot_coverage_bars,
    plot_cost_abstention_frontier,
    plot_minority_coverage_by_dataset,
    plot_deferral_sensitivity,
)

def main():
    src_dir = Path("results_eswa")
    dest_dir = Path("results_new")
    dest_dir.mkdir(parents=True, exist_ok=True)

    print(f"Reading raw tables from {src_dir}...")
    method_table = pd.read_csv(src_dir / "method_table.csv")
    frontier = pd.read_csv(src_dir / "frontier.csv")
    deferral = pd.read_csv(src_dir / "deferral_table.csv")
    dataset_profile = pd.read_csv(src_dir / "dataset_profile.csv")
    credit_scenarios = pd.read_csv(src_dir / "credit_default_scenarios.csv")
    
    with open(src_dir / "run_manifest.json", "r") as f:
        manifest = json.load(f)

    # 1. Flag degenerate configurations (set_size == 2.0 & abstention == 1.0)
    method_table["is_degenerate"] = (method_table["average_set_size"] >= 1.99) & (method_table["abstention_rate"] >= 0.99)
    n_degenerate = method_table["is_degenerate"].sum()
    print(f"Identified {n_degenerate} / {len(method_table)} degenerate method evaluations.")

    # 2. Exclude degenerate method configurations from metric comparison summaries
    valid_method_table = method_table[~method_table["is_degenerate"]].copy()

    print("Re-generating summary tables without degenerate noise...")
    method_summary = summarize_methods(valid_method_table)
    deferral_summary = summarize_deferral(deferral)
    stats = paired_method_tests(valid_method_table, baseline="mondrian_cp")
    cross_stats = cross_dataset_tests(method_summary, baseline="mondrian_cp")
    credit_case = credit_default_case(method_summary, deferral_summary)
    ablations = summarize_ablations(frontier, deferral_summary)
    failures = failure_analysis(method_summary, deferral_summary)
    model_summary = summarize_models(method_summary)

    print(f"Writing outputs to {dest_dir}...")
    manifest["args"]["output_dir"] = str(dest_dir)
    manifest["notes"] = "Filtered degenerate aps_cp/raps_cp configurations (set size = 2.0, abstention = 1.0)."
    with open(dest_dir / "run_manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)

    dataset_profile.to_csv(dest_dir / "dataset_profile.csv", index=False)
    method_table.to_csv(dest_dir / "method_table.csv", index=False)
    valid_method_table.to_csv(dest_dir / "method_table_valid.csv", index=False)
    method_summary.to_csv(dest_dir / "method_summary.csv", index=False)
    frontier.to_csv(dest_dir / "frontier.csv", index=False)
    deferral.to_csv(dest_dir / "deferral_table.csv", index=False)
    deferral_summary.to_csv(dest_dir / "deferral_sensitivity.csv", index=False)
    stats.to_csv(dest_dir / "method_stat_tests.csv", index=False)
    cross_stats.to_csv(dest_dir / "cross_dataset_stat_tests.csv", index=False)
    model_summary.to_csv(dest_dir / "model_summary.csv", index=False)
    credit_case.to_csv(dest_dir / "credit_default_case.csv", index=False)
    credit_scenarios.to_csv(dest_dir / "credit_default_scenarios.csv", index=False)
    ablations.to_csv(dest_dir / "ablation_summary.csv", index=False)
    failures.to_csv(dest_dir / "failure_analysis.csv", index=False)

    print("Rendering plots...")
    plot_coverage_bars(valid_method_table, dest_dir / "coverage_bars.png", target_coverage=0.90)
    plot_cost_abstention_frontier(frontier, dest_dir / "cost_abstention_frontier.png")
    plot_minority_coverage_by_dataset(valid_method_table, dest_dir / "minority_coverage_by_dataset.png", target_coverage=0.90)
    plot_deferral_sensitivity(deferral_summary, dest_dir / "deferral_sensitivity.png")

    print("Done! All results processed into 'results_new/'.")

if __name__ == "__main__":
    main()
