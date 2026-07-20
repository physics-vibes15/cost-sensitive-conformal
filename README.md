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
  --model hgb --output-dir results_large
```

Runs on CPU in a few minutes. Results are saved to the output directory as CSV
tables and PNG figures, including deferral-cost sensitivity.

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


## Notes for collaborators

- Keep large data files out of git (see `.gitignore`); download datasets via the
  loaders instead.
- Results folders and LaTeX build artifacts are git-ignored.
- Choose a license before making the repo public (an MIT template is included in
  `LICENSE` — edit or replace it).
