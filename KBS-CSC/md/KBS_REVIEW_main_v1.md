# KBS Reviewer Report: `main_v1.tex`

**Target journal:** *Knowledge-Based Systems* (Elsevier)  
**Review type:** Full pre-submission peer review  
**Recommendation:** **Major revision**  
**Confidence:** High for manuscript-internal findings; external claims and repository status should be rechecked immediately before submission.

## Summary

The manuscript studies marginal and Mondrian conformal prediction for imbalanced binary classification, then connects prediction sets to cost-sensitive abstention and human review. The benchmark is potentially useful: 15 datasets, 7 classifiers, 3 calibration regimes, and 10 seeds provide a broad empirical frame. The manuscript also makes a sensible distinction between ordinary set coverage and deferral-adjusted coverage in the revised results text.

The central problem is positioning and evidential discipline. The minority-coverage failure of marginal conformal prediction and the corrective role of Mondrian prediction are established findings, not new discoveries. The paper can become publishable if it presents those results as a large benchmark confirmation and makes the operational cost, capacity constraint, reviewer-error sensitivity, and break-even analysis the primary contribution. Several methodological and reporting problems still prevent acceptance.

## Overall assessment

| Dimension | Assessment |
|---|---|
| KBS fit | **Borderline but defensible.** Decision-support framing is present, but the technical contribution currently reads more like a conformal-prediction benchmark than a knowledge-based systems paper. |
| Novelty | **Moderate after repositioning.** Coverage result is confirmatory; cost-controlled deferral and operational thresholds may provide the main contribution. |
| Methodological validity | **Major concerns.** Selection, coverage guarantees, cost evaluation, and statistical dependence need tighter treatment. |
| Reproducibility | **Incomplete.** Experimental protocol is fairly detailed, but the code/data link, alpha grid, full result artifacts, and exact implementation details need repair. |
| Writing and organization | **Generally clear.** Claims sometimes remain stronger than the evidence, and several tables need clearer definitions and uncertainty reporting. |
| Editorial decision | **Major revision.** Not ready for acceptance or minor revision. |

## Critical blockers

| ID | Issue | Why it blocks acceptance | Required fix | Effort | Estimated acceptance increase* |
|---|---|---|---|---:|---:|
| C1 | Guarantee after cost-based alpha selection is unclear | Selecting `alpha*` can invalidate the stated finite-sample guarantee unless selection is separated or explicitly treated as tuning | Show exact selection/final-calibration split in method and code; specify alpha grid; prove the conditional claim or downgrade claim to empirical validity | 2–4 days | +12–18% |
| C2 | Ordinary coverage and reviewer-resolved coverage are mixed in headline interpretation | Counting deferred cases as covered can inflate coverage and makes comparison with conformal coverage invalid | Report ordinary set coverage and deferral-adjusted coverage separately in abstract, tables, figures, and conclusion; never call the latter a conformal guarantee | 1–2 days | +10–15% |
| C3 | Statistical evidence uses non-independent pooled tests | Dataset/configuration reuse makes extreme pooled p-values misleading; primary tests are not reported consistently | Make dataset-level paired analysis primary; report Friedman statistic, df, p, effect sizes, CIs, and seed dispersion; remove or clearly demote pooled p-values | 2–4 days | +10–15% |
| C4 | Knowledge-guided score is not demonstrated as a KBS contribution | Rules are described for three datasets, but rule provenance, expert validation, and operational benefit are limited | Add a reproducible rule-engine specification, ablation across all relevant settings, leakage checks, and decision-support interpretation; or demote this claim | 3–7 days | +8–14% |
| C5 | Reproducibility package is not submission-ready | Broken/unresolvable availability link and unspecified implementation choices prevent verification | Provide public versioned repository or archival DOI; include exact environment, alpha grid, split behavior for `None` calibration, result files, and run instructions | 1–3 days | +8–12% |

\*Percentages are reviewer judgment, not measured probabilities. They indicate expected improvement in editorial readiness if the issue is fixed well; effects overlap and must not be added mechanically.

## Major comments

### M1. Reposition novelty around operational decision support

The manuscript already cites prior work establishing that marginal conformal prediction can under-cover minority classes and that Mondrian calibration addresses class-wise validity. Therefore, the 61.71 percentage-point improvement should be framed as a benchmark confirmation and quantification, not as a new theoretical discovery.

The stronger KBS-facing contribution is the connection among class-conditional sets, asymmetric costs, review capacity, human error, and break-even review cost. Make this the primary research question. Explain what a deployed decision-support architect learns from the benchmark that is not available from standard conformal or selective-classification studies.

**Effort:** 1–2 days. **Estimated acceptance increase:** +8–12%.

### M2. Clarify the four-way set taxonomy

For binary scores `S(X,y)=1-P_hat(y|X)`, the empty set and the doubleton set cannot both occur under one fixed pair of thresholds. Their nonzero aggregate frequencies can arise after averaging across configurations, but the manuscript should say this explicitly. The deployment mapping currently reads as if all four outputs occur within one configuration.

Add a short proposition or explanatory paragraph and define whether reported set frequencies are pooled over dataset/model/calibration/seed configurations.

**Effort:** 0.5–1 day. **Estimated acceptance increase:** +4–7%.

### M3. Define all selection and calibration procedures

Specify the candidate alpha grid, endpoints, resolution, selection objective, tie rule, and whether the selection split is used for every method. For the `None` calibration condition, state whether the nominal calibration split is discarded or returned to model training. Report all split sizes by dataset and class, especially where minority calibration counts are small.

**Effort:** 1–2 days. **Estimated acceptance increase:** +7–10%.

### M4. Add uncertainty and complete model reporting

The manuscript reports ten seeds but many tables provide only means. Add mean ± SD or confidence intervals, with the resampling unit stated. Include AdaBoost and Gaussian Naive Bayes wherever the calibration comparison claims to cover seven models. Explain any exclusions. Add per-dataset results, at least in supplementary material, including coverage, set size, abstention, cost, and break-even threshold.

**Effort:** 2–5 days, depending on existing artifacts. **Estimated acceptance increase:** +7–11%.

### M5. Resolve anomalous cost behavior

RAPS has higher minority coverage and higher abstention than marginal CP but also higher mean cost at zero review cost. This may be valid because aggregation across datasets with different prevalences can reverse within-dataset comparisons, but the manuscript must demonstrate that explanation. Provide per-dataset paired differences and state whether costs are prevalence-weighted, macro-averaged, or pooled.

**Effort:** 1–2 days. **Estimated acceptance increase:** +4–7%.

### M6. Separate point-prediction recall from conformal set coverage

The table places Bayes and class-weighted point predictors beside conformal methods under “Minority Coverage.” For point predictions this is recall, not set coverage. Rename the column or split the table into compatible metric families. Add a precise footnote.

**Effort:** 0.5–1 day. **Estimated acceptance increase:** +3–5%.

### M7. Strengthen KBS literature and journal fit

The manuscript cites conformal, cost-sensitive, and selective-classification literature, but KBS relevance is mostly asserted. Add directly relevant KBS work on knowledge-based decision support, human-AI decision systems, cost-sensitive reasoning, and operational deployment. Do not add citations only for appearance: explain how each stream informs the framework.

**Effort:** 2–4 days. **Estimated acceptance increase:** +5–9%.

### M8. Validate rule-modulated scoring

The expert rules appear hand-specified and use dataset-specific thresholds. Explain who defined them, why thresholds are domain-plausible, whether they were fixed before seeing test labels, and how performance changes with `lambda`. Compare against no-rule scoring and at least one rule perturbation or shuffled-rule control. Current wording “preserving distribution-free conformal safety” should be limited to the exact exchangeability conditions actually established.

**Effort:** 2–5 days. **Estimated acceptance increase:** +5–9%.

## Minor comments

| ID | Comment | Effort | Estimated acceptance increase* |
|---|---|---:|---:|
| m1 | Add Algorithm 1 for cost-controlled Mondrian routing. | 0.5–1 day | +2–4% |
| m2 | Add notation table for alpha, quantiles, costs, prevalence, capacity, and reviewer error. | 0.5–1 day | +2–3% |
| m3 | Report runtime and memory overhead; relevant to operational decision support. | 0.5–1 day | +1–3% |
| m4 | Replace informal or unstable repository identity with versioned archival DOI. | 0.5–1 day | +2–4% |
| m5 | Use Elsevier's dedicated generative-AI declaration heading and name tools/purpose/oversight precisely. | 0.5 day | +1–3% |
| m6 | Remove duplicate CRediT declaration; assign validation/data curation roles if accurate. | 0.5 day | +1–2% |
| m7 | Check corresponding-author metadata and remove leftover CAS template boilerplate. | 0.5 day | +1–2% |
| m8 | Ensure all figures, supplementary files, and table values are generated from the same run artifact. | 1–2 days | +2–4% |
| m9 | Avoid claiming “model-agnostic” behavior beyond tested models and datasets. | 0.5 day | +1–2% |
| m10 | Add limitations for binary-only evaluation, synthetic cost matrix, assumed reviewer-error model, and OpenML dataset shift. | 0.5–1 day | +2–4% |

## Reviewer panel synthesis

### Editor-in-Chief perspective

The topic can interest KBS readers if the paper answers a decision-support question rather than presenting only another conformal benchmark. Current fit is borderline because the knowledge-based component is mostly framing plus hand-coded rules. Major revision is warranted, not rejection, because the empirical scope and cost analysis could support a clear contribution.

### Methodology perspective

The split-conformal construction is promising and several arithmetic relationships appear internally coherent. Main concerns are post-selection validity, incomplete alpha specification, dependence in statistical tests, missing dispersion, and unclear aggregation. These are fixable but require analysis changes, not only prose edits.

### Domain perspective

The related work now acknowledges established Mondrian results, but the contribution hierarchy must be corrected. Add KBS-specific literature and make the operational cost/deferment problem the research gap. Do not present known coverage behavior as the main novelty.

### Cross-disciplinary and practice perspective

The paper needs a clearer deployment story: who sets costs, who controls review capacity, what happens when reviewers are wrong, and how a system owner chooses among policies. A small worked case with an explicit queue/capacity interpretation would materially improve KBS relevance.

### Devil's-advocate perspective

The strongest counterargument is that cost reduction is produced by near-free human review and, in one headline result, very high deferral. If review is expensive, capacity-limited, or imperfect, the advantage may shrink or disappear. The paper partly acknowledges this, but the main claims, abstract, and figures must be aligned with the constrained and noisy-review results.

## Required revision roadmap

### Must fix before resubmission

1. Repair validity language and document alpha selection/final calibration.
2. Separate ordinary conformal coverage from reviewer-adjusted resolution.
3. Recompute or re-report statistical comparisons at the dataset level with effect sizes and uncertainty.
4. Publish complete reproducibility artifacts and specify every omitted implementation choice.
5. Reframe novelty and strengthen KBS decision-support grounding.
6. Validate or narrow the knowledge-guided scoring claim.

### Strongly recommended

1. Add per-dataset supplementary tables and a routing algorithm.
2. Report all seven models in calibration analyses.
3. Explain RAPS cost anomaly with paired per-dataset analysis.
4. Add a notation table, runtime analysis, and deployment example.
5. Audit all declarations, metadata, references, and build assets.

## Final decision

**Major revision.** The manuscript has a potentially publishable benchmark and an interesting operational cost angle. Acceptance requires a substantive revision of the claims and evidence, especially post-selection validity, coverage definitions, statistical dependence, reproducibility, and KBS fit. Fixing only prose or formatting will not be sufficient.

