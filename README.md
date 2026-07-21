# Cost-Sensitive Conformal Prediction for Imbalanced High-Stakes Decisions

A leakage-safe benchmark of conformal prediction methods for imbalanced,
cost-asymmetric binary decisions (credit, fraud, healthcare, industrial, etc.),
with a cost-controlled abstention rule.

**Core finding.** Marginal conformal prediction meets its overall coverage target
but severely under-covers the rare, costly minority class (as low as ~0.5% on some
datasets). Class-conditional (Mondrian) conformal prediction restores minority
coverage to the target across all datasets. Coupled with cost-controlled
abstention it lowers expected cost when human review is inexpensive, with a
dataset-specific break-even that we quantify.

## Repository structure

```
.
├── src/cost_conformal/        # the engineered package (importable, tested)
│   ├── conformal.py           # marginal + Mondrian conformal predictors
│   ├── data.py                # dataset loaders (OpenML + CSV)
│   ├── evaluation.py          # cost matrix, coverage/cost metrics
│   └── plots.py               # figures
├── scripts/
│   └── run_benchmark.py       # CLI benchmark runner + deferral-cost analysis
├── tests/test_smoke.py        # smoke test
├── requirements.txt
└── pyproject.toml
```

## Quick start

The benchmark CLI downloads 15 imbalanced datasets from OpenML
automatically and regenerates the tables and figures.

```bash
pip install -e .
python scripts/run_benchmark.py \
  --models hgb logreg rf et gb ada gnb \
  --probability-calibrations none sigmoid isotonic \
  --output-dir results_large
```

Runs on CPU with 10 seeds by default. Results are saved to the output directory
as CSV tables and PNG figures, including 95% confidence intervals and paired
bootstrap deferral-cost sensitivity. Each dataset/seed writes a checkpoint under
`<output-dir>/checkpoints`, so rerunning the same command resumes completed
pairs. Use `--no-resume` to ignore checkpoints.

## Full ESWA experiment

The expanded ESWA grid runs:

```text
15 datasets * 7 models * 3 probability calibrations * 10 seeds = 3150 runs
```

Start or resume the full grid:

```bash
python scripts/run_benchmark.py \
  --models hgb logreg rf et gb ada gnb \
  --probability-calibrations none sigmoid isotonic \
  --output-dir results_eswa
```

Resume works automatically from `results_eswa/checkpoints`. Do not pass
`--no-resume` unless you want to recompute the grid.

## Using the package (engineered version)

```bash
pip install -e .
python scripts/run_benchmark.py \
  --model hgb --output-dir results_large
pytest -q
```

## Datasets

Fifteen imbalanced datasets, auto-loaded from OpenML:

- Finance/fraud/credit: `uci_default`, `bank_marketing`, `adult`, `fraud`,
  `credit_g`
- Healthcare/science/industrial: `aps_failure`, `diabetes130us`, `miniboone`,
  `mammography`, `sick_numeric`, `ozone_level_8hr`, `seismic_bumps`
- General imbalanced tabular benchmarks: `wilt`, `pc1`, `oil_spill`

The Kaggle 2023 balanced credit-card dataset is intentionally not included.

Main output tables:

- `run_manifest.json`: arguments, package versions, git commit, datasets, seeds
- `dataset_profile.csv`: sample sizes, feature counts, positive rates, split counts
- `method_table.csv`: per-dataset, per-seed metrics
- `method_summary.csv`: per-dataset method means with 95% CIs across seeds
- `method_stat_tests.csv`: paired seed-level comparisons against Mondrian CP
- `cross_dataset_stat_tests.csv`: dataset-level paired tests and ranks
- `model_summary.csv`: model/method/calibration aggregate ranks and metrics
- `frontier.csv`: cost-vs-abstention frontier points
- `deferral_table.csv`: per-seed paired-bootstrap cost comparisons
- `deferral_sensitivity.csv`: Mondrian-vs-threshold cost difference with 95% CI
  and paired-bootstrap probability that Mondrian is cheaper
- `credit_default_case.csv`: focused credit-default summary for `uci_default`
  and `credit_g`
- `credit_default_scenarios.csv`: credit-default cost scenarios over
  false-negative and review-cost settings
- `ablation_summary.csv`: alpha-frontier and deferral-cost ablations
- `failure_analysis.csv`: high-abstention, low-review-tolerance, and
  undercoverage flags

Compared methods:

- Conformal: `marginal_cp`, `mondrian_cp`, `aps_cp`, `raps_cp`,
  `cost_controlled_mondrian`
- Decision baselines: `cost_tuned_threshold`, `class_weighted_threshold`
- Reject/deferral baselines: `confidence_rejector`,
  `risk_controlled_rejector`, `class_conditional_rejector`,
  `capacity_limited_mondrian`

Base models:

- `hgb`, `logreg`, `rf`, `et`, `gb`, `ada`, `gnb`

Probability calibration:

- `none`, `sigmoid`, `isotonic`


## Notes for collaborators

- Keep large data files out of git (see `.gitignore`); download datasets via the
  loaders instead.
- Results folders and LaTeX build artifacts are git-ignored.
- Choose a license before making the repo public (an MIT template is included in
  `LICENSE` — edit or replace it).
