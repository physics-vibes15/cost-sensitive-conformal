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
├── run_all.py                 # one-file reproducible run (all datasets, tables, figures)
├── src/cost_conformal/        # the engineered package (importable, tested)
│   ├── conformal.py           # marginal + Mondrian conformal predictors
│   ├── data.py                # dataset loaders (OpenML + CSV)
│   ├── evaluation.py          # cost matrix, coverage/cost metrics
│   └── plots.py               # figures
├── scripts/
│   ├── run_benchmark.py       # CLI benchmark runner
│   └── deferral_sensitivity.py# deferral-cost break-even analysis
├── tests/test_smoke.py        # smoke test
├── paper/                     # LaTeX paper + figures + results table
├── requirements.txt
└── pyproject.toml
```

## Quick start (fastest: one file)

`run_all.py` is fully self-contained. It downloads the seven imbalanced datasets
from OpenML automatically and regenerates every table and figure in the paper.

```bash
pip install scikit-learn pandas matplotlib scipy
python run_all.py
```

Runs on CPU in a few minutes. Results are saved to a timestamped folder
(`conformal_results/<date_time>/`) on your Desktop/Documents (local) or Google
Drive (Colab). On Google Colab you can instead paste the whole file into one cell
and run it.

### Optional balanced control

`run_all.py` also supports a balanced control dataset (Credit-Card 2023). It is
**not** included here (Kaggle license + size). To use it, download `creditcard_2023.csv`
from
<https://www.kaggle.com/datasets/nelgiriyewithana/credit-card-fraud-detection-dataset-2023>
and place it next to `run_all.py`; it will be picked up automatically.

## Using the package (engineered version)

```bash
pip install -e .
python scripts/run_benchmark.py \
  --datasets uci_default bank_marketing adult aps_failure diabetes130us miniboone fraud \
  --model hgb --output-dir results_large
python scripts/deferral_sensitivity.py
pytest -q
```

## Datasets

Seven imbalanced datasets, auto-loaded from OpenML: UCI Default (credit), Bank
Marketing, Adult/Census Income, APS Failure (industrial), Diabetes130US
(healthcare), MiniBooNE (physics), and the ULB credit-card fraud set. Sizes range
from 30k to 285k rows; minority prevalence from 0.17% to 28%.

## Reproducing the paper

The numbers, tables, and figures in `paper/` come from a 10-seed run of
`run_all.py`. To rebuild the PDF, upload `paper/paper.tex` and the two figures to
Overleaf (or run `pdflatex` locally) and compile with pdfLaTeX.

## Notes for collaborators

- Keep large data files out of git (see `.gitignore`); download datasets via the
  loaders instead.
- Results folders and LaTeX build artifacts are git-ignored.
- Choose a license before making the repo public (an MIT template is included in
  `LICENSE` — edit or replace it).
