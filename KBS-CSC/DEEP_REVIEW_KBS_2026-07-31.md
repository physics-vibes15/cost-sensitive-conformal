# Deep review report: Knowledge-Based Systems

**Manuscript:** *Cost-Sensitive Conformal Prediction for Imbalanced High-Stakes Decisions*  
**Target:** Knowledge-Based Systems, Elsevier  
**Review date:** 2026-07-31  
**Mode:** Five-perspective pre-submission review: EIC, methodology, domain, cross-disciplinary, devil's advocate.

## Editorial verdict

**Major revision. Do not submit yet.**

Revision work fixed most earlier evidence-integrity failures. The repository now contains noisy-review results, dataset-level break-even output, regenerated figures, pinned dependencies, provenance notes, and a monotonicity guard. The paper is materially stronger.

Remaining risk is concentrated in four places: abstract framing, public reproducibility, theorem wording, and KBS-specific validation.

| State | Estimated eventual acceptance |
|---|---:|
| Current revision | 45–55% |
| After remaining blockers | 60–70% |
| After blockers plus stronger KBS baselines and operational case study | 70–78% |

These are reviewer judgment estimates, not journal probabilities. Percentage lifts overlap.

KBS scope remains plausible because the journal covers AI and knowledge-based systems that support human prediction and decision-making, with theory and practical applications. The manuscript must make its operational decision-support contribution primary. [KBS scope](https://shop.elsevier.com/journals/knowledge-based-systems/0950-7051)

## What changed since prior review

| Earlier concern | Current status | Evidence |
|---|---|---|
| Free-review result presented as practical headline | Mostly fixed | §4.2 now calls it a limiting case and headlines the 10% capacity result |
| (C_{rev}=0.5) arithmetic mismatch | Fixed in prose | §4.2 identifies 0.335 as fixed raw Mondrian, not re-tuned policy |
| Tuned-α leakage concern | Improved | Separate selection/calibration split described in §2.3; final theorem audit still needed |
| Method inventory mismatch | Improved | §3.3 now states twelve named strategies |
| Noisy-review contribution absent | Fixed | §4.4 table and `results_v2/noisy_human_review.csv` |
| Break-even contribution absent | Fixed | §4.4 table and `results_v2/breakeven_thresholds.csv` |
| Impossible decreasing cost curves | Fixed in pipeline | `validate_deferral_monotonicity()` runs before figure rendering |
| Figure overplotting / missing legend | Improved | Figures regenerated from canonical CSV outputs |
| Novelty overclaims coverage discovery | Improved but abstract still needs work | Contributions repositioned; abstract still says “falls below 1%” first |

## Remaining critical blockers

| ID | Finding | Why it can trigger rejection | Required fix | Effort | Acceptance lift |
|---|---|---|---|---:|---:|
| C1 | Abstract still foregrounds single-configuration `<1%` result | Reads like extremum presented as characteristic behavior; weakens novelty positioning | Lead with 30.5% aggregate minority coverage and 61.71 pp difference; describe `<1%` as one observed configuration | 0.5 d | +3–6 pp |
| C2 | Data/code URL remains unverified and manuscript still points to GitHub | Reproducibility claim fails if URL returns 404; local provenance README is not an archival release | Publish exact snapshot, mint DOI, replace URL, verify link; include commit/hash in Data Availability | 0.5–1 d, external | +6–10 pp |
| C3 | Post-selection theorem needs formal audit | Current prose says conditional validity, but theorem still uses “on (D_{cal2})” while the guarantee concerns future test data; quantile convention and class sample-size condition must be explicit | State theorem for exchangeable test point conditional on selection split; specify finite-sample quantile, (n_yge1), and whether capacity tuning changes target validity | 1–2 d | +6–10 pp |
| C4 | Elsevier AI declaration requires factual completion | Section exists, but tool name and actual use must match author disclosure; generic or inaccurate disclosure creates ethics/compliance risk | Verify §Declarations names tool, purpose, human oversight, and no AI authorship. Elsevier requires a dedicated statement immediately before references. [Policy](https://www.elsevier.com/about/policies-and-standards/the-use-of-generative-ai-and-ai-assisted-technologies-in-writing-for-elsevier) | 0.5 d | +2–4 pp |

## Major issues before submission

| ID | Issue | Required fix | Effort | Lift |
|---|---|---|---:|---:|
| M1 | Ordinary conformal coverage and human-resolved coverage still sit in same summary table | Separate set coverage, automated error, abstention, human resolution accuracy, and total cost in table headings | 0.5–1 d | +4–7 pp |
| M2 | Statistical unit must stay explicit | Use dataset-level paired summaries as primary evidence; report effect sizes and uncertainty; do not headline pooled configuration p-values | 1–2 d | +4–7 pp |
| M3 | Baseline family remains narrow | Add one resampling or cost-sensitive learner and one Learning-to-Defer/rejector comparator, or narrow claim to conformal/selective baselines | 2–4 d | +5–9 pp |
| M4 | KBS architecture remains mostly conceptual | Instantiate one workflow with reviewer queue, delay, audit record, recalibration trigger, and reviewer-hours per 10,000 cases | 1–2 d | +3–6 pp |
| M5 | Fairness and burden analysis absent | Report deferral burden by available protected-group fields where valid; otherwise state why unavailable. Discuss delay and reviewer load | 1–2 d | +2–5 pp |
| M6 | Per-dataset output should be supplementary artifact | Add coverage, set size, abstention, cost, (C^*_{rev}), uncertainty, and seed count in one linked table | 1–2 d | +4–7 pp |
| M7 | Abstract still claims broad practical cost value | State costs are conditional on (C_{FP}, C_{FN}, C_{rev}), reviewer-error model, exchangeability, and review capacity | 0.5 d | +3–5 pp |
| M8 | Queueing model has no numerical validation | Add (lambda,mu,k,C_{delay}) example, or remove M/M/k claims and present architecture as design guidance | 1 d | +2–4 pp |

## Minor and compliance items

| ID | Issue | Fix | Effort |
|---|---|---|---:|
| N1 | Bibliography and author metadata need final CAS/Elsevier check | Compile with journal style; verify CRediT, affiliations, corresponding author, author order | 0.5–1 d |
| N2 | Clean build not demonstrated | Compile from fresh environment; resolve `makecell`; inspect table font size and all references | 0.5–1 d |
| N3 | Figure captions need one final image-to-text audit | Check every method name, count, range, line style, and table value against current PNG/CSV | 0.5 d |
| N4 | Runtime overhead absent | Report fit and inference time or state computational cost outside scope | 0.5–1 d |
| N5 | Claims about “guarantees” need local qualification | Use “under exchangeability and stated calibration construction”; never imply deployment guarantee under drift | 0.5 d |
| N6 | Add Algorithm 1 and notation table | Make selection, calibration, routing, and cost calculation reproducible from one page | 1 d |

## Panel assessment

### EIC

KBS fit: plausible. Decision-support relevance: good. Current editorial concern: paper still resembles a conformal benchmark with an operational wrapper. The wrapper must become the contribution, with coverage restoration framed as confirmation of established theory.

### Methodology reviewer

Benchmark breadth is strong. Split selection is the right repair, but theorem statement needs exact conditioning and test-point language. Cost estimates are useful only when policy identity, review cost, reviewer error, and statistical aggregation unit remain visible.

### Domain reviewer

Related work now supports Mondrian prior art, but novelty should focus on the interaction between class-conditional sets, asymmetric decision cost, capacity, noisy review, and break-even analysis. Add cost-sensitive and Learning-to-Defer comparators if claiming a general decision-support advance.

### Cross-disciplinary reviewer

High abstention transfers work to humans and may delay decisions. Credit, fraud, and healthcare examples need reviewer-hours, delay, fairness, and auditability discussion. A single concrete workflow would improve KBS relevance more than another aggregate plot.

### Devil's advocate

The strongest counterargument remains simple: Mondrian works because it calibrates by class, exactly as prior theory predicts. The free-review cost result can also be an accounting identity. The paper survives this attack only if it leads with budget-constrained economics and makes every assumption visible.

## Strengths

- 15 datasets, 7 models, 3 calibration settings, 10 seeds.
- Explicit asymmetric cost matrix and review-capacity constraint.
- Noisy-review and break-even analyses now delivered as artifacts.
- Cost curves now guarded against mathematically impossible decreases.
- Clear exchangeability and distribution-shift limitations.
- Honest recognition that 71.9% abstention is not a deployable operating point.

## Recommended order

1. Fix abstract and theorem wording.
2. Replace GitHub-only availability with verified archival release.
3. Separate coverage metrics in tables and abstract.
4. Add one cost-sensitive/L2D baseline.
5. Add one operational KBS workflow with reviewer burden and delay.
6. Add supplementary per-dataset table and final statistical audit.
7. Compile cleanly, verify figures, metadata, bibliography, and declarations.

## Effort and acceptance outlook

| Package | Effort | Expected result |
|---|---:|---|
| C1–C4 only | 3–5 working days | Safer major-revision submission; ~60–70% eventual acceptance |
| Critical + M1–M6 | 10–17 working days | Strong KBS submission; ~70–78% eventual acceptance |
| Full polish | 14–22 working days | Best submission state; no acceptance guarantee |

**Bottom line:** major blocker work largely succeeded. Four items still matter before submission: rewrite abstract, formalize theorem, verify archival code release, and complete Elsevier AI disclosure. Then strengthen KBS fit with one operational workflow and one stronger baseline.

## Verification boundary

Review based on local source, figures, CSV outputs, provenance notes, and repository state. Full `pytest` could not run because `pytest` is unavailable in current environment. Python compile/import checks and the monotonicity guard pass. No independent rerun of all 3,150 fits performed.
