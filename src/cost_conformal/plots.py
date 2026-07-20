from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def plot_coverage_bars(
    method_table: pd.DataFrame,
    output_path: str | Path,
    target_coverage: float,
) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    plot_frame = method_table[
        method_table["method"].isin(["marginal_cp", "mondrian_cp"])
    ].copy()
    grouped = (
        plot_frame.groupby("method")[["coverage_class_0", "coverage_class_1"]]
        .mean()
        .rename(columns={"coverage_class_0": "Class 0", "coverage_class_1": "Class 1"})
    )
    grouped.plot(kind="bar", ax=ax, color=["#4C78A8", "#F58518"], rot=0)
    ax.axhline(
        target_coverage,
        color="#D62728",
        linestyle="--",
        linewidth=1.4,
        label=f"Target {target_coverage:.2f}",
    )
    ax.set_ylim(0.0, 1.02)
    ax.set_ylabel("Coverage")
    ax.set_xlabel("")
    ax.set_title("Per-class coverage: marginal vs Mondrian conformal")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def plot_cost_abstention_frontier(frontier: pd.DataFrame, output_path: str | Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    for method, group in frontier.groupby("method"):
        group = group.sort_values("abstention_rate")
        ax.plot(
            group["abstention_rate"],
            group["mean_cost"],
            marker="o",
            linewidth=1.8,
            label=method,
        )

    ax.set_xlabel("Abstention rate")
    ax.set_ylabel("Mean cost")
    ax.set_title("Cost-vs-abstention frontier")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def plot_deferral_sensitivity(sensitivity: pd.DataFrame, output_path: str | Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 5.5))
    cmap = plt.get_cmap("tab20")
    for idx, dataset in enumerate(sensitivity["dataset"].drop_duplicates()):
        group = sensitivity[sensitivity["dataset"] == dataset].sort_values("defer_cost")
        ax.plot(
            group["defer_cost"],
            group["mondrian_cost"],
            "-o",
            color=cmap(idx),
            label=dataset,
        )
        ax.plot(
            group["defer_cost"],
            group["threshold_cost"],
            "--",
            color=cmap(idx),
            alpha=0.6,
        )
    ax.set_xlabel("Deferral (human-review) cost")
    ax.set_ylabel("Mean cost")
    ax.set_title("Deferral-cost sensitivity: Mondrian+abstain vs cost-threshold")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, fontsize=8, ncol=2)
    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def plot_minority_coverage_by_dataset(
    method_table: pd.DataFrame,
    output_path: str | Path,
    target_coverage: float,
) -> None:
    """Grouped bars of minority-class (class 1) coverage per dataset: marginal vs Mondrian."""
    frame = method_table[method_table["method"].isin(["marginal_cp", "mondrian_cp"])]
    pivot = (
        frame.groupby(["dataset", "method"])["coverage_class_1"].mean().unstack("method")
    )
    order = pivot.min(axis=1).sort_values().index  # most-failing datasets first
    pivot = pivot.loc[order]

    fig, ax = plt.subplots(figsize=(13, 4.8))
    pivot[["marginal_cp", "mondrian_cp"]].plot(
        kind="bar", ax=ax, color=["#8899AA", "#C0392B"], rot=30, width=0.8
    )
    ax.axhline(target_coverage, color="k", linestyle="--", linewidth=1.2,
               label=f"target {target_coverage:.2f}")
    ax.set_ylim(0.0, 1.05)
    ax.set_ylabel("minority-class coverage")
    ax.set_xlabel("")
    ax.set_title("Minority-class coverage by dataset: marginal CP fails, Mondrian restores it")
    ax.legend(frameon=False, fontsize=9)
    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)
