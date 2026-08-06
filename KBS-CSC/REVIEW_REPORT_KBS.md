# Peer Review Report — Submission `KBS-CSC`

**Journal:** Knowledge-Based Systems (Elsevier) — Regular Submission  
**Manuscript Title:** Cost-Sensitive Conformal Prediction and Human-in-the-Loop Abstention for Imbalanced High-Stakes Decision Support: A Multi-Domain Benchmark  
**Authors:** Manpreet Singh (Boston University), Akshatha Srikantha (UC Irvine), Shyamal Lakhanpal (University of Maryland)  
**Review Suite:** Academic Research Suite (ARS v1.10.0) — 5-Reviewer Simulated Panel (EIC + Methodology R1 + Domain R2 + Perspective R3 + Devil's Advocate DA)  
**Review Date:** 2026-07-31  

---

## 0. Executive Editorial Summary

| Metric / Dimension | Evaluation |
|---|---|
| **Overall Quality Score** | **52 / 100** (5.2 / 10) |
| **Recommended Decision** | **Major Revision** (Desk/EIC Reject Risk on Novelty Framing & Evidence Integrity) |
| **Acceptance Likelihood (As-Is)** | **~20–25%** (Reject: ~65%, Major Revision: ~30%, Minor: ~5%, Accept: ~0%) |
| **Acceptance Likelihood (Post-Revision)** | **~55–60%** (if all 8 Blockers & 20 Must-Fix issues are addressed) |

### Key Verdict Rationale
The manuscript addresses an important operational problem: restoring valid coverage on minority classes under severe data imbalance and optimizing human-in-the-loop deferral costs using distribution-free uncertainty quantification. The benchmark scope (15 OpenML tabular datasets, 7 base classifiers, 3 calibration methods, 10 random seeds = 3,150 experimental fits) is solid. However, the manuscript in its current form suffers from **fatal flaws in evidence integrity, uncited prior art, and unsupported claims**:
1. **Uncited Prior Art**: The core headline result—that marginal conformal prediction fails on minority classes under imbalance and Mondrian CP restores it—is well-established prior art (Löfström et al., 2015; Norinder & Boström, 2017; Toccaceli & Gammerman, 2019) that is uncited and claimed as novel discovery.
2. **Broken Reproducibility Link**: The code link (`github.com/physics-vibes15/cost-sensitive-conformal`) returns HTTP 404.
3. **Incoherent Method & Figure Alignment**: Fig. 2 claims 4 methods (including APS/RAPS) but shows only 2; Fig. 5 fails to plot the Pareto frontier or cost-controlled Mondrian; Fig. 6 displays mathematically impossible non-monotonic cost curves under increasing review costs; Fig. 4 & Fig. 7 list methods never defined in text (`Cap-Limited Mondrian`, `Class-Cond. Rej.`).
4. **Undelivered Contributions**: Claimed noisy reviewer error rates ($\epsilon_{\mathrm{hum}}$) and dataset-specific break-even thresholds ($C_{\mathrm{rev}}^*$) are never presented in results tables or figures.
5. **Circular Cost Metrics**: Deferrals are counted as covered assuming $C_{\mathrm{rev}}=0$ and $\epsilon_{\mathrm{hum}}=0$ with 71.9% abstention, which creates a cost reduction by construction rather than realistic operational performance.

---

## 1. Phase 0: Field Analysis & Reviewer Panel Configuration

- **Primary Discipline:** Distribution-Free Uncertainty Quantification / Applied Machine Learning
- **Secondary Discipline:** Decision Support Systems & Operational Cost Optimization
- **Target Journal Tier:** Q1 Applied AI / Knowledge-Based Systems (Elsevier, IF ≈ 8.0)
- **Review Mode:** `full` (5 Independent Reviewers + Editorial Synthesis)

| Seat | Persona / Identity | Analytical Focus & Perspective |
|---|---|---|
| **EIC** | KBS Area Editor (Decision Support Systems) | Journal scope fit, knowledge representation, compliance, readership relevance |
| **R1 — Methodology** | Conformal Prediction & Selective Classification Theorist | Validity of guarantees, split exchangeability, statistical testing, reproducibility |
| **R2 — Domain** | Imbalanced Learning & Cost-Sensitive ML Expert | Literature coverage, prior art, baseline selection, benchmark taxonomy |
| **R3 — Perspective** | Deployed ML Systems & Operations Researcher | Queueing economics, human capacity limits, figure/table audit, practical utility |
| **DA — Devil's Advocate** | Adversarial Methodologist | Counter-arguments, circular reasoning, cherry-picking, critical defects |

---

## 2. Phase 1: Parallel Independent Reviewer Reports

### 2.1 Editor-in-Chief (EIC) Report — Scope, Fit & Compliance

#### Scope & Fit for KBS
Knowledge-Based Systems (KBS) requires submissions to contribute to knowledge representation, decision reasoning, or actionable decision-support machinery. Generic ML benchmarks without domain-specific decision logic risk desk rejection as "applied ML on public data without methodological novelty."
- **Strengths:** Explicit decision-support framing with asymmetric cost matrices ($C_{\mathrm{FN}}, C_{\mathrm{FP}}, C_{\mathrm{rev}}$), human deferral logic, and capacity modeling (§5.1–5.2).
- **Deficits:** 
  - Section 5.1 (Four-tier deployment architecture) and Section 5.2 ($M/M/k$ queueing model) are purely descriptive without empirical validation or numerical simulation.
  - Zero KBS-published papers are cited in the bibliography.
  - Generative AI disclosure does not conform to Elsevier's mandatory format.

#### Metadata & Formatting Audit
- **Abstract:** 187 words (Compliant with $\le 200$ guidance).
- **Highlights:** 5 bullet points (Compliant with $\le 85$ characters per bullet).
- **Data Availability:** **NON-COMPLIANT** — GitHub URL returns HTTP 404.
- **AI Declaration:** **NON-COMPLIANT** — Missing required dedicated section header `"Declaration of Generative AI and AI-assisted technologies in the writing process"` above References.
- **Affiliations & CRediT:**
  - Author 2 affiliation is incomplete (`University of California` instead of `University of California, Irvine`).
  - Corresponding author hierarchy is inverted (`\cormark[1]` on Author 1, `\cormark[2]` named "Principal corresponding author" on Author 3).
  - CRediT roles are duplicated in Declarations and omit critical roles (`Data curation`, `Validation`, `Supervision`).

---

### 2.2 Reviewer 1 (Methodology) Report — Rigor, Stats & Reproducibility

#### Verified Mathematical & Analytical Correctness
- **Quantile Definitions:** Quantiles $q_{\mathrm{marg}}$ and $q_y$ (Eqs. 3 and 6) use correct finite-sample split-conformal rank forms $\lceil (n+1)(1-\alpha) \rceil / n$.
- **Break-Even Derivation:** Closed-form solution for $C_{\mathrm{rev}}^*$ (Eq. 14) is algebraically sound.
- **Nemenyi Critical Difference:** Calculated CD = 2.710 for $k=8, N=15, \alpha=0.05$ matches theoretical value $q_{0.05} \sqrt{k(k+1)/(6N)}$.

#### Methodological Defects & Blockers
1. **M1 (Data-Dependent Level Selection Breaks Validity Guarantee):** Section 2.3 selects optimal miscoverage level $\alpha^* = \arg\min_{\alpha \in \mathcal{A}} \widehat{\mathbb{E}}[L]$ on the *conformal calibration set*. Selecting $\alpha$ dynamically on the calibration split destroys finite-sample distribution-free coverage guarantees for $\alpha^*$. Either carve a separate grid-search split or explicitly state that Cost-Controlled Mondrian is a heuristic tuning. Furthermore, candidate grid $\mathcal{A}$ is never defined.
2. **M2 (Circular Coverage Convention):** Section 2.3 counts deferred instances as "covered" ($\epsilon_{\mathrm{hum}}=0$). This makes empirical coverage monotonically dependent on abstention rate (71.9% abstention inflates coverage to 97.7%). Standard set coverage ($Y \in \hat{C}(X)$) must be reported separately from deferral-adjusted coverage.
3. **M3 (Statistical Reporting Inconsistencies):**
   - Section 4.1 correctly disclaims pooled p-values due to dataset reuse, yet Abstract ($p < 10^{-80}$), Section 4.2 ($p = 2.93 \times 10^{-40}$), and Section 6.1 ($p = 1.52 \times 10^{-82}$) rely heavily on pooled p-values.
   - Friedman test statistic ($\chi_F^2$, degrees of freedom, p-value) is omitted.
   - Tables 2 and 3 report no standard deviations or confidence intervals across the 10 seeds.
4. **M4 (Truncated Model Set in Table 3):** Table 3 presents calibration effects for only 5 of 7 models, silently omitting AdaBoost and Gaussian Naive Bayes without explanation.
5. **M15 (Binary Set Configuration Mutuality):** Section 2.3 describes sets as producing $\{0\}$, $\{1\}$, $\{0,1\}$, and $\emptyset$. In binary classification with non-conformity score $S(X,y) = 1 - \hat{P}(Y=y \mid X)$, sets $\{0,1\}$ (requiring $q_0 + q_1 \ge 1$) and $\emptyset$ (requiring $q_0 + q_1 < 1$) are mutually exclusive for any single $(q_0, q_1)$ pair. Non-zero counts for both in Table 2 occur only across pooled configurations.

---

### 2.3 Reviewer 2 (Domain) Report — Literature, Baselines & Prior Art

#### Prior Art & Gap Statement Deficits
- **D1 (Uncited Prior Art):** The core finding that marginal conformal prediction fails under class imbalance while class-conditional (Mondrian) CP restores it is well-known prior art:
  - *Löfström et al. (2015)*: Demonstrated standard CP over-covers majority and under-covers minority in binary imbalanced data.
  - *Norinder & Boström (2017)*: Applied Mondrian CP specifically to resolve class imbalance in bioactivity data.
  - *Toccaceli & Gammerman (2019)*: Inductive Mondrian conformal predictors for imbalanced tasks.
  - *MAKE (2026)*: Class-conditional CP for anomaly detection under extreme imbalance.
  - **Required Action:** The manuscript must cite these foundational works and reposition its contribution from "discovering minority coverage failure" to "conducting a large-scale 15-dataset benchmark and economic deferral analysis."

#### Dataset & Baseline Errors
- **M10 (Dataset Discrepancy):** Table 1 lists `oil_spill` as 5.3% minority (17.9:1 ratio, 49 features). The canonical Kubat et al. oil spill dataset has 41 positives out of 937 samples (4.4% minority, 22:1 ratio, 48 features). OpenML IDs for `seismic_bumps` (45562 vs canonical 40878) must be verified.
- **Missing Baselines:** 
  - No standard imbalanced learning techniques (SMOTE, Focal Loss, Class-Weighted Ensembles) are included.
  - Learning-to-Defer (L2D) literature (Mozannar & Sontag, 2020) is cited as a target gap but no empirical L2D baseline is evaluated.

---

### 2.4 Reviewer 3 (Perspective) Report — Systems Engineering, Queueing & Figures

#### Figure-by-Figure Audit
1. **Fig. 1 (`minority_coverage_by_dataset.png`):**
   - Caption states Mondrian "maintains valid coverage across all datasets," but `aps_failure` Mondrian bar lies at 89.8% (below 90% line).
   - Missing error bars across 10 seeds. Y-axis uses 0–1 fraction while text uses percentages.
2. **Fig. 2 (`coverage_bars.png`):** **BLOCKER** — Caption & text claim comparison across 4 methods (Marginal, Mondrian, APS, RAPS) and overall coverage. The plot actually displays only 2 methods (Marginal, Mondrian) and 2 classes.
3. **Fig. 3 (`imbalance_gap.png`):**
   - Text claims minority coverage "degrades monotonically" with imbalance. The plot directly refutes this: `fraud` (most imbalanced at 580:1) achieves marginal coverage of ~68.5% (second highest in plot).
   - Legend box occludes data point at (3.5, 0.577). Label text collides heavily (`ozone_level_8hr`/`oil_spill`).
4. **Fig. 4 (`cd_minority_coverage.png`):**
   - Method inventory mismatch: Lists `Cap-Limited Mondrian`, `Class-Cond. Rej.`, `Class-Wt. Thr.` which are never defined in text. Omits APS and RAPS.
   - Text claim "Marginal CP lies more than one CD away from EVERY class-conditional method" is false (gap to Class-Cond. Rej. is 1.70 < CD 2.71; crossbar is drawn).
5. **Fig. 5 (`cost_abstention_frontier.png`):** **CRITICAL BLOCKER** — Illegible plot with thousands of overlapping stem markers. No Pareto frontier is drawn, no $C_{\mathrm{rev}}$ encoding exists, cost-controlled Mondrian and confidence rejectors are missing from the plot.
6. **Fig. 6 (`deferral_sensitivity.png`):** **CRITICAL BLOCKER** — Displays expected cost *decreasing* as $C_{\mathrm{rev}}$ increases for multiple datasets, which is mathematically impossible for cost-optimal policies. Promised break-even thresholds ($C_{\mathrm{rev}}^*$) are omitted.
7. **Fig. 7 (`model_method_heatmap.png`):** Good heatmap, but method labels do not match text definitions (`ADA`, `LOGREG`), and colormap is not colorblind-safe.

#### Operational Queueing Analysis (§5.2)
The $M/M/k$ queueing model condition $\rho = \frac{\lambda r_{\mathrm{abs}}}{k \mu} < 1$ is never instantiated with empirical arrival rates ($\lambda$), service rates ($\mu$), or staff counts ($k$). Reporting a 71.9% abstention rate as optimal is operationally infeasible without budget constraints ($r_{\mathrm{abs}} \le r_{\max}$).

---

### 2.5 Devil's Advocate (DA) Report — Critical Flaws & Counter-Arguments

#### The Primary Counter-Argument (Rejection Case)
*"The manuscript's coverage findings are established theorems re-measured at scale without citation, and its cost savings are produced by construction through setting review costs to zero and routing 72% of traffic to infallible human reviewers."*

#### Categorized Critical Defect List
| ID | Severity | Category | Description & Impact |
|---|---|---|---|
| **DA-1** | **CRITICAL** | Circular Evidence | Headline 16x cost reduction (0.021 vs 0.340) relies on $C_{\mathrm{rev}}=0$, $\epsilon_{\mathrm{hum}}=0$, 71.9% abstention, and counting deferrals as covered. At $C_{\mathrm{rev}}=0.5$, cost advantage collapses. |
| **DA-2** | **CRITICAL** | Incoherent Methods | 12 different method names used across text/tables/figures. Text says "8 methods", next line says "5 baselines", Table 2 shows 6, Figs 4/7 show 8 different methods. |
| **DA-3** | **CRITICAL** | Undelivered Claim | Claimed evaluation of noisy human review ($\epsilon_{\mathrm{hum}} > 0$) in Section 1 contribution 3 is completely missing from results. |
| **DA-4** | **CRITICAL** | Undelivered Claim | Claimed quantification of dataset-specific break-even thresholds ($C_{\mathrm{rev}}^*$) in Section 1 contribution 4 is omitted from all tables and figures. |
| **DA-5** | **MAJOR** | Impossible Results | Fig. 6 displays cost curves decreasing with increasing review cost, violating non-decreasing cost bounds. |
| **DA-6** | **MAJOR** | Metric Distortion | Counting deferrals as covered makes coverage trivially inflatable by abstaining on all samples. |
| **DA-7** | **MAJOR** | Baseline Selection | Comparisons exclude standard imbalanced techniques (SMOTE, class-weighting) and actual L2D models. |
| **DA-8** | **MAJOR** | Overclaiming | Abstract headlines "<1% minority coverage" as generic, whereas it occurs in only 1 dataset-model combination (`aps_failure` + HGB). |

---

## 3. Phase 2: Editorial Synthesis & Final Decision Package

### 3.1 Reviewer Consensus & Key Divergence Points
- **Consensus (5/5 Reviewers):** The empirical dataset asset (15 datasets, 7 models, 3 calibrations, 10 seeds) is valuable and publishable, but the manuscript cannot be accepted in its current state due to severe evidence-reporting contradictions, missing prior art citations, 404 code link, and incoherent figure rendering.
- **Divergence:** EIC and Perspective reviewers emphasized the need to validate or instantiate the Section 5 deployment/queueing claims, while Methodology and Devil's Advocate prioritized fixing the data-dependent $\alpha^*$ selection and circular coverage metrics.

---

### 3.2 Formal Editorial Decision Letter

**Decision:** **MAJOR REVISION**  
**Manuscript Number:** KBS-CSC  
**Journal:** Knowledge-Based Systems (Elsevier)  

Dear Authors,

Thank you for submitting your manuscript titled *"Cost-Sensitive Conformal Prediction and Human-in-the-Loop Abstention for Imbalanced High-Stakes Decision Support: A Multi-Domain Benchmark"* to *Knowledge-Based Systems*.

Your manuscript has been evaluated by an editorial panel comprising 5 specialist reviewers (covering conformal prediction theory, imbalanced learning, decision support engineering, and adversarial methodology). While the reviewers recognize the substantial empirical effort involving 3,150 experimental runs across 15 tabular datasets, the panel has identified critical blockers that prevent publication in its current form.

Most notably, the manuscript claims novel discovery of minority coverage failures under marginal CP that are established prior art (requiring proper citation and repositioning), provides a code repository link that returns HTTP 404, presents figures that directly contradict their captions or display mathematically impossible trends (Fig. 2, Fig. 5, Fig. 6), and fails to deliver two of its primary claimed contributions ($\epsilon_{\mathrm{hum}}$ noisy review evaluation and explicit dataset $C_{\mathrm{rev}}^*$ break-even tables).

We invite you to resubmit a thoroughly revised manuscript addressing the prioritized action items outlined below.

Sincerely,  
*Editor-in-Chief & Editorial Board*  
*Knowledge-Based Systems (Elsevier)*

---

### 3.3 Prioritized Actionable Revision Roadmap

#### 🔴 Category A: Mandatory Blockers (Must resolve before resubmission)
1. **B1 (Fix Broken Code Link):** Publish repository publicly, generate a static Zenodo DOI, and update the Data Availability Statement.
2. **B2 (Rebuild Figure 5):** Re-generate `cost_abstention_frontier.png` to plot actual Pareto frontiers per method, encode $C_{\mathrm{rev}}$ clearly, include Cost-Controlled Mondrian and confidence rejectors, and eliminate overplotting.
3. **B3 (Fix Figure 2 & Caption Mismatch):** Update `coverage_bars.png` to include all 4 promised methods (Marginal, Mondrian, APS, RAPS) and overall coverage, or correct the text and caption.
4. **B4 (Unify & Normalize Method Inventory):** Define a canonical list of decision methods in Section 3.3 and enforce strict consistency across text, Table 2, Fig. 4, and Fig. 7. Eliminate undefined terms (`Cap-Limited Mondrian`, `Class-Cond. Rej.`).
5. **B5 (Debug & Correct Figure 6):** Fix evaluation logic causing non-monotonic cost curves in `deferral_sensitivity.png`, add line legends, and overlay dataset-specific break-even thresholds ($C_{\mathrm{rev}}^*$).
6. **B6 (Deliver Claimed Contributions 3 & 4):**
   - Run noise-sweep evaluations for human error rates $\epsilon_{\mathrm{hum}} \in \{0, 0.02, 0.05, 0.10\}$ and include findings in Section 4.
   - Provide a formal table of numerical break-even review thresholds ($C_{\mathrm{rev}}^*$) for all 15 datasets.
7. **B7 (Reposition Novelty & Cite Prior Art):** Cite foundational prior art on class-conditional/Mondrian CP under imbalance (Löfström et al., 2015; Norinder & Boström, 2017; Toccaceli & Gammerman, 2019; MAKE, 2026). Frame coverage restoration as large-scale benchmark confirmation, positioning novelty on economic cost-deferral modeling.
8. **B8 (Reconcile Cost Claim Arithmetic):** Reconcile Section 4.2 text claim ($C_{\mathrm{rev}}=0.5$ cost = 0.335) with Table 2 math ($0.021 + 0.719 \times 0.5 = 0.381$). Report budget-constrained operating points ($r_{\mathrm{abs}} \le 10\%, 20\%$).

#### 🟠 Category B: Must-Fix Technical & Statistical Revisions
1. **M1:** Clarify data-dependent $\alpha^*$ tuning on calibration data and explicitly specify candidate search grid $\mathcal{A}$.
2. **M2:** Report standard conformal set coverage ($Y \in \hat{C}(X)$) separately from deferral-adjusted coverage.
3. **M3:** Standardize statistical reporting: drop/caveat pooled p-values, report Friedman test statistics ($\chi_F^2$, df, p), and add standard deviations/CIs to Tables 2 and 3.
4. **M4:** Include AdaBoost and Gaussian Naive Bayes in Table 3 or formally state exclusion criteria.
5. **M5:** Correct text claim regarding "monotone coverage degradation" to reflect non-monotonic behavior observed in `fraud` (Fig. 3).
6. **M6:** Qualify "<1% coverage" statements as dataset-model specific extrema (`aps_failure` + HGB).
7. **M7:** Fix dataset name typo/discrepancies in Table 1 (`oil_spill` 4.4% vs 5.3%; verify OpenML IDs for `seismic_bumps` and `sick_numeric`).
8. **M8:** Format Generative AI declaration as a standalone section header immediately preceding References in compliance with Elsevier guidelines.
9. **M9:** Fix author metadata: update Author 2 affiliation to "University of California, Irvine", fix inverted corresponding author marks, and de-duplicate CRediT roles.
10. **M10:** Replace LaTeX backtick dataset formatting (`` `dataset` ``) with `\texttt{dataset}` throughout.

---
