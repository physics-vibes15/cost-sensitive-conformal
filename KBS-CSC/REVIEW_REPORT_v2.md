# Final Pre-Submission Review — `main.tex`

**Manuscript:** Cost-Sensitive Conformal Prediction and Human-in-the-Loop Abstention for Imbalanced High-Stakes Decision Support: A Multi-Domain Benchmark
**Authors:** Manpreet Singh (Boston University), Akshatha Srikantha (UC Irvine), Shyamal Lakhanpal (University of Maryland)
**Target venue:** Knowledge-Based Systems (Elsevier), `cas-sc` single-column template
**Review scope:** `main.tex` and `figs/*.png` + `Graphical_Abstract.png` only. No other files, results folders, or code were reviewed.
**Review date:** 2026-07-30
**Review mode:** 5-reviewer simulated panel (EIC + methodology + domain + cross-perspective + devil's advocate), then editorial synthesis.
**Author biographies/photos:** intentionally omitted per author instruction — not flagged.

---

## 0. Headline verdict

| | |
|---|---|
| **Quality score** | **52 / 100** (5.2 / 10) |
| **Recommended decision** | **Major Revision**, with a real desk/EIC reject risk on novelty framing |
| **Acceptance likelihood if submitted as-is** | ~**20–25%** eventual acceptance (Reject ~65%, Major Revision ~30%, Minor ~5%, Accept ~0%) |
| **Acceptance likelihood after the 8 blockers are fixed and the novelty is repositioned** | ~**55–60%** |

The manuscript is well written, well organised, and the aggregate numbers that *can* be cross-checked do check out. It fails at the level of **evidence integrity, not prose**: two figures do not show what their captions claim, one figure exhibits a mathematically impossible trend, the set of compared methods is inconsistent across text/tables/figures, the code link is dead (HTTP 404), two of four claimed contributions are not delivered, and the central empirical finding has uncited prior art. Each of those is individually fatal in a KBS review round; together they read as a manuscript assembled faster than its evidence was checked.

---

## 1. Reviewer configuration (Phase 0)

Field analysis: primary discipline **distribution-free uncertainty quantification / applied machine learning**; secondary **decision support systems & cost-sensitive operations research**; paradigm **empirical benchmark with light theory**; maturity **complete draft, pre-submission**; venue tier **Q1 applied-AI journal (KBS, IF ≈ 8)**.

| Seat | Configured identity | Angle |
|---|---|---|
| EIC | KBS-class area editor, decision-support systems | Scope fit, originality, readership relevance, compliance |
| R1 — Methodology | Conformal prediction / selective classification theorist | Validity of guarantees, splits, statistics, reproducibility |
| R2 — Domain | Imbalanced-learning and cost-sensitive ML researcher | Literature coverage, prior art, benchmark design |
| R3 — Perspective | Deployed ML risk / human-in-the-loop operations | Practical viability, economics, stakeholder impact |
| DA — Devil's Advocate | Adversarial methodologist | Strongest counter-argument, circularity, overclaiming |

---

## 2. Editor-in-Chief report — scope, fit, compliance

### 2.1 Scope and fit for KBS

**Assessment: borderline-acceptable, currently under-argued.**

KBS's first editorial filter is whether a submission contributes knowledge representation, reasoning, or decision-support machinery — not whether a generic ML pipeline was applied to public datasets. The most common early return at KBS and its sister journals is precisely "applied-method-X to dataset-Y with no methodological novelty."

As written, this manuscript's core is a **benchmark of two known conformal predictors plus a cost-tuned abstention wrapper**. What keeps it in scope:

- explicit decision-support framing (asymmetric costs, human deferral, review budgets);
- §5.1's four-tier deployment architecture (quantile server, routing engine, audit/recalibration pipeline);
- §5.2's capacity/queueing treatment of the human reviewer pool.

What weakens it:

- §5.1 is **purely descriptive** — no implementation, latency numbers, or validation. It is the only KBS-native section in the paper and it carries no evidence.
- §5.2's M/M/k model is never instantiated: no λ, μ, k, or C_delay values, no experiment, no worked staffing example. It currently reads as decoration.
- **Zero KBS-published work is cited.** For a KBS submission, an editor reads that as the authors not knowing the journal's own literature.
- The word "knowledge-based" appears in the framing but no knowledge representation or reasoning component exists.

**Action:** either (a) instantiate §5.1–5.2 into a genuine decision-support contribution — a worked deployment with the queueing model parameterised from one dataset's arrival rates, showing the abstention-budget controller actually holding r_abs ≤ r_max — or (b) accept that the paper is an empirical benchmark and make the case for KBS on the strength of the operational cost analysis. Option (a) is materially stronger and is the difference between "major revision" and "reject, out of scope."

### 2.2 Structure and completeness

Structure is sound and follows a conventional arc: Introduction → Related Work (3 subsections) → Methodology (4) → Experimental Setup (5) → Results (5) → Discussion (3) → Conclusion (2) → Declarations → 34 references. Section cross-references in the roadmap paragraph (line 141) all resolve correctly. Body length ≈ 7,700 words — on the short side for KBS (typical 8,000–12,000) and consistent with the missing per-dataset results noted in §3.

**Present and compliant:**

| Element | Status |
|---|---|
| Abstract | **187 words** — within Elsevier's ≤200 guidance ✓ |
| Keywords | 6, appropriate ✓ |
| Highlights | 5 bullets, longest 72 chars — within the 85-char limit ✓ |
| Graphical abstract | Present, 2185 × 1037 px — exceeds Elsevier's 1328 × 531 minimum ✓ |
| CRediT statement | Present (but see §2.4) |
| Funding / competing interests / ethics | Present |
| Data availability | Present but **broken** (see §2.3) |
| ORCIDs | All three authors ✓ |

**Missing / weak:**

- **No per-dataset results table.** A paper claiming a "comprehensive benchmark" over 15 datasets reports three aggregate tables and no per-dataset numbers. Reviewers will ask for coverage / set size / abstention / cost / C*_rev per dataset, at minimum as an appendix or supplementary file.
- **No algorithm block.** Cost-controlled Mondrian is the paper's own method and exists only as prose. Add Algorithm 1.
- **No notation table.** With q₀, q₁, α, α*, τ*, r_abs, ε_hum, C_FP, C_FN, C_rev, C*_rev, π₁, ρ, λ, μ, k in play, one is warranted.
- **No dispersion anywhere.** Ten seeds are run; no table or figure reports SD, IQR, or CI across them (the single exception is the one bootstrap CI at line 402).
- **No runtime/overhead reporting** — relevant for a deployment-oriented KBS paper.
- Abstract is a single dense block; KBS accepts unstructured abstracts, so this is acceptable, but the cost claim in it is unsupported (see §6, DA-1).

### 2.3 Required Elsevier statements — compliance findings

1. **Data/code availability link is dead.** `https://github.com/physics-vibes15/cost-sensitive-conformal` returns **HTTP 404** (checked 2026-07-30). This is a blocker: it breaks the reproducibility claim in §3.5 and the Data Availability Statement simultaneously, and Elsevier's editorial system flags unresolvable availability links. If the repo is private, make it public before submission or replace it with an archival DOI. **Strongly recommended:** deposit on Zenodo and cite the DOI — GitHub URLs are not archival, and KBS reviewers increasingly require a versioned snapshot. Add a pinned `requirements.txt` (the stack is bleeding-edge — see §3.6).
2. **AI-usage declaration is non-compliant in form.** Elsevier requires a dedicated section titled *"Declaration of Generative AI and AI-assisted technologies in the writing process"*, placed immediately above the references, documenting **the name of the tool**, the purpose, and the extent of author oversight. The manuscript instead has a `\item \textbf{Use of AI Tools}` bullet inside a general Declarations list that names no tool. Position is fine; heading and content are not. Note also that if generative AI was used for "reference organisation" (as stated), that is beyond basic grammar checking and must be described explicitly.
3. **Competing-interest statement** — content is fine; Elsevier prefers the exact heading "Declaration of competing interest." Low risk.
4. The repo username in a public availability statement (`physics-vibes15`) reads informally for a Q1 submission. Cosmetic, but an institutional or project-named repo is better.

### 2.4 Author metadata and CRediT

- **`\affiliation[2]` is incomplete:** `organization={University of California}` with `city={Irvine}` — the institution's name is "University of California, Irvine." Fix the organization field.
- **Corresponding-author marks are inconsistent:** author 1 (Singh) carries `\cormark[1]` = "Corresponding author"; author 3 (Lakhanpal) carries `\cormark[2]` = "Principal corresponding author." Having the *third* author be "principal" while the first is merely "corresponding" will be queried by production. In the CAS template convention, `cor1` is the principal. Decide on one corresponding author, or make the hierarchy deliberate and correct.
- **CRediT is duplicated** — once via per-author `\credit{}` macros and again in the Declarations list. Keep the `\credit{}` macros (the CAS template renders them) and drop the duplicate bullet, or vice versa.
- **CRediT content is implausible as stated:** authors 1 and 2 carry byte-identical role sets (Conceptualization, Formal analysis, Investigation, Methodology, Writing – original draft), only author 3 has Software and Visualization, and **nobody** holds Data curation, Validation, Supervision, or Project administration. For a 3,150-run benchmark, "Validation" and "Data curation" being unassigned is odd. Editors do read these.
- `orcid = 0000-...` (with spaces) for author 1 vs `orcid=0009-...` for others — harmless, but make it consistent.
- Leftover template boilerplate should be deleted: the `\def\tsc#1{...}` block with `\tsc{WGM} \tsc{QE} \tsc{EP} \tsc{PMS} \tsc{BEC} \tsc{DE}` (lines 33–40) is Elsevier sample-file residue, unused in the manuscript.

### 2.5 Build risk (noted, not a manuscript defect)

`main.log` shows the last compile **failed fatally**: `LaTeX Error: File 'makecell.sty' not found` (a `cas-common.sty` dependency), no output PDF. Also flagged for production: the `\usepackage{lastpage}` + `\AtBeginDocument{\gdef\lastpage{\pageref{LastPage}}}` hack overwrites a class-internal macro, and `\resizebox{\textwidth}{!}{...}` on Tables 1 and 3 can shrink type below Elsevier's minimum legible size. Verify a clean build produces a PDF whose table text is ≥ 7 pt before submitting.

---

## 3. Reviewer 1 — Methodology, statistics, reproducibility

### 3.1 What is correct (verified independently)

Credit where due — these were checked, not assumed:

- **Split-conformal quantile levels** (Eqs. 4 and 6): `⌈(n+1)(1-α)⌉ / n`, applied marginally and per class — correct finite-sample forms.
- **Break-even derivation** (Eqs. 12–14): the algebra solving `E[L_conf] < E[L_point]` for `C_rev` is correct as printed.
- **Bayes threshold** `τ* = C_FP/(C_FN + C_FP)` = 1/11 under the stated cost matrix — correct.
- **Critical difference value:** for k = 8 methods and N = 15 datasets, Nemenyi CD = q₀.₀₅ · √(k(k+1)/6N) = 3.031 × √0.8 = **2.710** — the figure's stated CD = 2.71 is exactly right.
- **Set-size ↔ abstention arithmetic in Table 2 is internally consistent.** For binary sets, avg size = 2·P(|C|=2) + P(|C|=1) and r_abs = P(|C|=2) + P(|C|=0). Solving each row gives coherent, non-negative probabilities throughout (e.g. Mondrian: P₂ = 0.372, P₁ = 0.617, P₀ = 0.012; Cost-Controlled: P₂ = 0.715, P₁ = 0.281, P₀ = 0.005).
- **Table 1's imbalance ratios all reproduce from the stated minority percentages** (checked all 15 rows; max deviation is `fraud`, 587:1 computed vs 580:1 printed — acceptable rounding).
- **Aggregate headline numbers reproduce from the figures.** Averaging Fig. 1's 15 marginal-CP bars gives ≈ 30.4% (text: 30.5%); Mondrian bars give ≈ 92.3% (text: 92.2%). Fig. 7's column means give 0.306 / 0.923 / 0.977 versus the text's 30.5% / 92.2% / 97.7%. Table 3's nine rows average to 92.0% minority coverage against Table 2's 92.2%. This is genuinely good internal bookkeeping.

### 3.2 M1 (major) — the cost-controlled predictor's validity claim does not hold as constructed

§3.2 (line 349) carefully establishes exchangeability for the *probability calibrator* via four disjoint splits: 48% base model / 12% probability calibrator / 20% conformal calibration / 20% test. That argument is correct and well constructed.

But §2.3 then selects the operating level `α* = argmin_α Ê[L]` **by evaluating candidate α on the calibration split** — the same split that produces q₀ and q₁. Selecting the miscoverage level on the split that defines the quantiles is a data-dependent choice of α, and the finite-sample class-conditional guarantee `P(Y ∈ Ĉ(X) | Y=y) ≥ 1-α` does **not** transfer to the selected α*. The paper nonetheless presents cost-controlled Mondrian as inheriting distribution-free validity (§5.1, §6.1). Fixes: (i) carve a fourth split for α selection, (ii) apply a multiplicity correction over the α grid, or (iii) state plainly that cost-controlled Mondrian is a heuristic tuning of a valid procedure with no transferred guarantee. Given the empirical coverage (97.7%) is *above* target, (iii) is defensible and cheap — but it must be said.

**Additionally: the α grid `A` is never specified.** Its endpoints and resolution determine α* entirely. Unreproducible as written.

### 3.3 M2 (major) — "a deferred instance is counted as covered" makes the headline coverage metric partly circular

§2.3 line 218 states that a deferred instance counts as covered "since its true label is resolved by the human reviewer." Three problems:

1. **It contradicts §3.4's own metric definition** ("Percentage of true positive samples contained within prediction sets"). An **empty** prediction set contains no label, yet under the abstention convention it counts as covered. Coverage and abstention are then not independent quantities.
2. **It makes coverage trivially inflatable.** Under this convention, a predictor that abstains on everything achieves 100% coverage. The reported 97.7% at 71.9% abstention is therefore not comparable to the 92.2% at 38.3% abstention, nor to any coverage number in the conformal literature.
3. **It also credits the human with perfect accuracy** (ε_hum = 0), which is precisely the assumption §4.4 and §6.1 admit is untested.

Report both: (a) standard set coverage (true label ∈ Ĉ(X)) and (b) deferral-adjusted coverage, clearly labelled, everywhere the number appears — including the abstract and graphical abstract.

### 3.4 M3 (major) — statistical reporting is internally inconsistent and incomplete

- §4.1 (line 402) commendably disclaims the pooled p-value: because the 315 configurations reuse 15 datasets, the bootstrap CI and Friedman–Nemenyi analysis are declared the primary evidence. Good.
- But the **abstract still headlines `p < 10⁻⁸⁰`**, and **§6.1 headlines `p = 1.52 × 10⁻⁸²`** — the very quantity §4.1 says not to rely on. And **§4.2 headlines three more pooled p-values** for the cost claims (2.93 × 10⁻⁴⁰, 1.18 × 10⁻⁷², 5.12 × 10⁻⁵⁴) with no equivalent caveat, no CIs, and no effect sizes. Pick one standard and apply it throughout. A reviewer who reads §4.1 and then the abstract will conclude the caveat was added late and not propagated.
- **The Friedman test statistic and its p-value are never reported** — only the CD. Report χ²_F, df, and p.
- **No dispersion in Tables 2 and 3.** Ten seeds are run; report mean ± SD (or 95% CI). As printed, a reader cannot tell whether 91.5% and 91.3% (Table 3, HGB/GB None vs Sigmoid) differ at all — yet the text draws conclusions from such gaps.
- **No effect sizes** for the cost comparisons (a rank-biserial correlation or Cliff's δ alongside each Wilcoxon).
- p-values reported to three significant figures (2.93 × 10⁻⁴⁰) imply a precision that pooled non-independent tests cannot support.

### 3.5 M4 (major) — Table 3 silently covers only 5 of 7 base models

Table 3 groups results into "Gradient Boosted (HGB/GB)", "Random Forests (RF/ET)", and "Linear (LogReg)". **AdaBoost and Gaussian Naive Bayes are absent**, with no explanation — yet §3.2 devotes a full paragraph to each, and Fig. 7 shows GNB is the most anomalous model in the study (marginal-CP coverage 0.44 versus 0.26–0.31 for every other model). The two models most likely to stress probability calibration are the two excluded from the calibration analysis. Either add them or state why they are excluded.

### 3.6 Reproducibility

Positive: fixed seed list {7, 19, 31, 42, 101, 202, 303, 404, 505, 606}; explicit split fractions; explicit cost matrix; explicit bootstrap count; programmatic OpenML retrieval. This is above average.

Gaps:
- **The code link 404s** (§2.3) — which nullifies the rest.
- The α grid `A` is unspecified (§3.2 above).
- The software stack (Python 3.14, scikit-learn 1.9.0, NumPy 2.5.1, pandas 3.0.3) **checks out as real and current** — scikit-learn 1.9.0 released 2026-06-02, NumPy 2.5.0 2026-06-21, pandas 3.0.0 2026-01-21, Python 3.14 2025-10-07. No issue, but note the stack is ~8 weeks old at submission; pin exact versions in a lockfile since pandas 3.0 carries breaking changes.
- **The "None" calibration regime is under-specified:** with no probability calibrator, is the dedicated 12% split discarded (base model trained on 48%) or folded back into training (60%)? This changes the base model and hence every downstream number. State it.
- "3,150 experimental runs" counts model fits (15 × 7 × 3 × 10 ✓), but each fit is evaluated under 8+ decision methods. Clarify that "runs" = fits, not method evaluations, so the count is not mistaken for independent trials.
- `n_cal ≥ 200` for isotonic regression (§3.2) is asserted without citation or justification.

### 3.7 M15 (major) — the four-configuration set taxonomy is not achievable within a single configuration

§2.3 presents four possible outputs — {0}, {1}, {0,1}, ∅ — and Table 2 reports non-zero mass on both {0,1} and ∅. But with the score S(X,y) = 1 − P̂(y|X) in the binary case, P̂(0|X) + P̂(1|X) = 1, so:

- Ĉ(X) = {0,1} requires S(X,0) ≤ q₀ **and** S(X,1) ≤ q₁ ⟹ q₀ + q₁ ≥ 1;
- Ĉ(X) = ∅ requires S(X,0) > q₀ **and** S(X,1) > q₁ ⟹ q₀ + q₁ < 1.

The two are **mutually exclusive for any fixed (q₀, q₁)**. Within a single dataset × model × calibration × seed run, either empties or doubletons can occur — never both. The non-zero mass on both in Table 2 arises only from averaging across 315 configurations. As written, §2.3 reads as though a single deployed system produces all four outputs, and §5.1's routing engine is specified on that premise. This deserves a sentence of theory (it is a genuinely interesting property of the binary case) rather than being papered over.

### 3.8 M11 / M17 (major) — Table 2 mixes incommensurable quantities, and one row is anomalous

- **M11:** the "Minority Coverage" column reports 80.0% for the Bayes cost-tuned threshold — a point predictor, for which "coverage" is recall, a different quantity from conformal set coverage. Nowhere is this defined. Either add a column definition footnote or split the table.
- **M17:** RAPS attains *higher* minority coverage (48.7% vs 30.5%) and *higher* abstention (15.7% vs 12.5%) than marginal CP, yet a *higher* mean cost (0.444 vs 0.413) at C_rev = 0. With free deferral and asymmetric costs (C_FN = 10), better minority coverage and more abstention should both reduce cost. This is either an aggregation artifact (differing π₁ across datasets) or a bug. It is unremarked in the text and a sharp reviewer will find it.

---

## 4. Reviewer 2 — Domain, literature, prior art

### 4.1 D1 (blocker) — the central finding has uncited prior art

Contributions 1 and 2 are: (1) marginal CP severely under-covers the minority class under imbalance; (2) Mondrian CP restores it. Both are **established results in the conformal prediction literature**, and the manuscript cites none of the work that established them:

- **Löfström, Boström, Linusson & Johansson (2015), "Bias reduction through conditional conformal prediction," *Intelligent Data Analysis* 19(5).** An empirical study of standard vs class-wise (label-conditional) CP focused on the binary setting, reporting exactly the paper's finding: standard CP over-covers the majority and under-covers the minority on class-imbalanced problems.
- **Norinder & Boström (2017), "Applying Mondrian Cross-Conformal Prediction to Estimate Prediction Confidence on Large Imbalanced Bioactivity Data Sets," *J. Chem. Inf. Model.* 57(7).** Mondrian CP applied specifically to solve the imbalance problem, with domain cost consequences.
- **Toccaceli & Gammerman (2019), "Combination of inductive Mondrian conformal predictors," *Machine Learning* 108.**
- **Boström & Johansson (2021), "Mondrian conformal predictive distributions," COPA/PMLR 152.**
- **A 2026 paper on class-conditional conformal prediction for anomaly detection under extreme class imbalance** (*Machine Learning and Knowledge Extraction* 8(7):190) — near-identical in premise to this manuscript's Contributions 1–2.

The manuscript's Related Work cites `vovk2012conditional`, `ding2023class`, `shi2024rc3p`, and `stutz2022learning`, and then asserts these "focus on set size efficiency or adaptive coverage, without analyzing how class-conditional set guarantees translate into monetary or clinical decision costs under human review." That gap statement is **defensible for the cost/deferral contribution** and **indefensible for the coverage contribution** — the coverage result is textbook.

**Consequence:** as framed, an informed reviewer will read Contributions 1–2 as a re-demonstration at larger scale. That is publishable — as a *benchmark* contribution, honestly labelled — but not as discovery. **Reposition:** make the cost/deferral economics and the break-even analysis the headline novelty, demote coverage restoration to a well-powered confirmation of known theory across 15 datasets and 7 models (which is a real, citable service to the field), and cite the prior art above.

### 4.2 Citation accuracy audit — all 34 references

Every reference was checked for existence, authorship, title, and venue. **All 34 are real publications** — there are no fabricated or hallucinated references, which is worth stating explicitly. Two defects and a set of unverified page ranges:

| # | Key | Status | Note |
|---|---|---|---|
| 1 | `he2009learning` | ✅ Verified | He & Garcia, IEEE TKDE 21(9):1263–1284, 2009 |
| 2 | `vovk2005algorithmic` | ✅ Verified | Vovk, Gammerman & Shafer, Springer 2005 |
| 3 | `angelopoulos2021gentle` | ✅ Verified | arXiv:2107.07511 |
| 4 | `lei2018distribution` | ✅ Verified | JASA 113(523):1094–1111 |
| 5 | `romano2020classification` | ✅ Verified | NeurIPS 33 (APS). Pages unverified |
| 6 | `sadinle2019least` | ✅ Verified | JASA 114(525):223–234 |
| 7 | `elyaniv2010foundations` | ✅ Verified | JMLR 11:1605–1641 |
| 8 | `geifman2017selective` | ✅ Verified | NeurIPS 30. Pages unverified |
| 9 | `angelopoulos2024risk` | ✅ Verified | Conformal risk control, ICLR 2024 |
| 10 | `ding2023class` | ✅ Verified | NeurIPS 36, 2023 |
| 11 | `gibbs2021adaptive` | ✅ Verified | NeurIPS 34:1660–1672 |
| 12 | `stutz2022learning` | ✅ Verified | ICLR 2022 |
| 13 | `shi2024rc3p` | ✅ Verified | NeurIPS 37, 2024 (RC3P) |
| 14 | `elkan2001foundations` | ✅ Verified | IJCAI 2001:973–978 |
| 15 | `zadrozny2002transforming` | ✅ Verified | KDD 2002:694–699 |
| 16 | `weiss2004mining` | ✅ Verified | SIGKDD Explor. 6(1):7–19 |
| 17 | `chow1970optimum` | ✅ Verified | IEEE Trans. Inf. Theory 16(1):41–46 |
| 18 | `mozannar2020consistent` | ✅ Verified | ICML 2020. Page range printed as 7076–7086; commonly cited 7076–7087 — check |
| 19 | `straitouri2023improving` | ✅ Verified | ICML 2023 |
| 20 | `straitouri2024decision` | ✅ Verified | ICML 2024 |
| 21 | `hemmer2021complementarity` | ⚠️ **Author order wrong** | Correct order: Hemmer, Schemmer, **Vössing, Kühl** (PACIS 2021). Manuscript prints "Hemmer, Schemmer, Kühl, Vössing" — positions 3 and 4 swapped. Verified against the AIS eLibrary record |
| 22 | `barber2023conformal` | ✅ Verified | Ann. Statist. 51(2):816–845 |
| 23 | `romano2020equalized` | ✅ Verified | HDSR 2(2) |
| 24 | `charoenphakdee2021rejection` | ✅ Verified | ICML 2021 |
| 25 | `cauchois2021knowing` | ✅ Verified | JMLR 22(81):1–42 |
| 26 | `bhatt2021uncertainty` | ✅ Verified | AIES 2021:401–413. `\emph{et~al.}` truncation is acceptable only if KBS style permits — Elsevier normally requires all authors |
| 27 | `papadopoulos2002inductive` | ✅ Verified | ECML 2002:345–356 |
| 28 | `vovk2012conditional` | ✅ Verified | ACML 2012 / PMLR 25:475–490 |
| 29 | `angelopoulos2021uncertainty` | ✅ Verified | ICLR 2021 (RAPS) |
| 30 | `huang2024saps` | ✅ Verified | Huang et al., ICML 2024 (SAPS) |
| 31 | `tibshirani2019covariate` | ✅ Verified | NeurIPS 32 |
| 32 | `guo2017calibration` | ✅ Verified | ICML 2017:1321–1330 |
| 33 | `cortes2016rejection` | ✅ Verified | ALT 2016:67–82 |
| 34 | `geifman2019selectivenet` | ✅ Verified | ICML 2019:2151–2159 |

**Cross-checks:** all 34 entries are cited in the text and all in-text keys resolve to an entry — no orphans, no dangling `\cite`s. `\begin{thebibliography}{34}` matches the 34 entries.

**Attribution accuracy (content, not metadata):** line 151 attributes "on imbalanced data, marginal CP satisfies global coverage by over-covering the majority while under-covering the minority" partly to `romano2020classification`. Romano et al. (2020) is about adaptive/conditional coverage and set efficiency, not imbalance specifically. Attribute this to Löfström et al. (2015) or Vovk (2012) instead — where it belongs.

**Reference style:** the bibliography is hand-rolled in IEEE style (quoted titles, `vol.`, `no.`, `pp.`, `\emph{}` journals) rather than the Elsevier/KBS numbered style, and does not use the bundled `cas-model2-names.bst`. It will compile and be readable, but expect a production-stage rework. Converting to BibTeX with the correct `.bst` now is cheaper than doing it at proof.

### 4.3 M10 (major) — dataset factual error in Table 1

**`oil_spill`:** the canonical Kubat–Holte–Matwin oil-spill dataset has **41 positives out of 937 instances = 4.4%, ≈ 22:1 imbalance**, with 48 numeric features plus a patch number and label. Table 1 states **5.3% and 17.9:1** with 49 features. The percentage and ratio are internally consistent with each other but inconsistent with the dataset. Either the wrong OpenML variant was pulled or the numbers were transcribed incorrectly — verify and correct.

**OpenML IDs to verify:** `seismic_bumps` is given as 45562, but the canonical OpenML seismic-bumps dataset is **40878**; `sick_numeric` is given as 41946 (unconfirmed). The other 13 IDs are consistent with OpenML records (42477, 1461, 1590, 41138, 4541, 41150, 1597, 310, 40983, 1487, 1068, 311, 31). Since IDs are the sole provenance record for a programmatically retrieved benchmark, every one must be exact.

All other Table 1 statistics — sample counts, feature counts, minority percentages, and imbalance ratios — are consistent with the published datasets and with each other (checked row by row).

### 4.4 Related Work — coverage gaps beyond §4.1

- **No KBS-published literature cited** (see §2.1). For a KBS submission this is a self-inflicted wound.
- **Cost-sensitive CP** is treated as an empty field; check for work coupling conformal sets with explicit loss matrices before claiming the gap.
- **Imbalanced-learning baselines are absent from the comparison entirely**: no SMOTE, no class-weighted resampling, no threshold-moving beyond the Bayes rule, no cost-sensitive tree ensembles. A KBS reader in imbalanced learning will immediately ask why the standard toolkit is not in the baseline set, given `he2009learning` and `weiss2004mining` are cited but not compared against.
- The Learning-to-Defer literature is cited (`mozannar2020consistent`, `hemmer2021complementarity`) and named as the gap being filled — but **no L2D method is actually implemented as a baseline**. Claiming a gap relative to L2D while not comparing to L2D is the weakest link in the baseline design.

---

## 5. Reviewer 3 — Cross-perspective, practical impact, figures

### 5.1 Figure-by-figure audit (image vs caption vs text)

Every figure was opened and inspected against its caption and every text sentence referring to it.

---

**Fig. 1 — `minority_coverage_by_dataset.png`** (line 393, 0.68\textwidth)
*Image:* grouped bar chart, 15 datasets sorted ascending by marginal-CP coverage, marginal (grey) vs Mondrian (red), dashed target at 0.90. Clean, readable, correct dataset count.
*Verdict:* **matches caption in substance; two defects.**
- ❌ Caption says Mondrian "maintains valid coverage across all datasets," but the `aps_failure` Mondrian bar sits at ≈ 0.898 — visibly *below* the dashed target line. Reword to "at or near the target on all datasets (89.8%–95.2%)."
- ❌ No error bars despite 10 seeds.
- ⚠️ Y-axis is a 0–1 fraction while the text and tables use percentages; unify.
- ✅ Bar averages reproduce the text's 30.5% / 92.2% (verified).

---

**Fig. 2 — `coverage_bars.png`** (line 404, 0.62\textwidth)
*Caption claims:* "Comparison of **overall coverage**, majority class coverage (Y=0), and minority class coverage (Y=1) across **Marginal CP, Mondrian CP, APS, and RAPS** methods."
*Image actually shows:* **two** methods (`marginal_cp`, `mondrian_cp`) and **two** series (Class 0, Class 1). No overall-coverage series. **No APS. No RAPS.**
*Text at line 402 says:* "Figure 2 breaks down coverage performance across alternative conformal set construction methods" — it does not.
*Verdict:* **BLOCKER — caption and text describe a figure that does not exist.** Either regenerate the figure with all four methods and the overall-coverage series, or rewrite caption and text to match the two-method reality.
Secondary: enormous whitespace, two bar groups in a full-width canvas, legend floating in the plot body, and the content is a strict aggregate of Fig. 1 — low information density and redundant. Consider merging into Fig. 1 or converting to two table rows.
✅ The values shown (marginal: 0.96 majority / 0.305 minority; Mondrian: 0.917 / 0.923) are consistent with Table 2 and with the Introduction's "96% majority / minority near zero" sentence.

---

**Fig. 3 — `imbalance_gap.png`** (line 413, 0.60\textwidth)
*Caption:* minority coverage vs imbalance ratio (log x) for the HistGradientBoosting base model.
*Verdict:* **matches its caption, but refutes the text sentence that introduces it, and has readability defects.**
- ❌ **BLOCKER-adjacent contradiction.** Line 411 states: "minority coverage under marginal CP **degrades monotonically** as the imbalance ratio grows." The figure shows `fraud` — the *most* imbalanced dataset at 580:1 — with marginal-CP coverage ≈ **0.685**, the second-highest marginal value in the entire plot, far above `aps_failure` (0.008 at 58:1) and `mammography` (0.15 at 42.5:1). The relationship is emphatically **not monotone**, and the paper's own figure is the evidence against it. Rewrite the claim (e.g. "degrades sharply but non-monotonically; PCA-derived features in `fraud` make the minority class unusually separable") — and better, discuss the exception, since it is the most interesting data point in the paper.
- ❌ **The legend box occludes a data point.** A marginal-CP marker at ≈ (4, 0.577) is hidden behind the legend — almost certainly `uci_default`, one of the three case-study datasets. Move the legend outside the axes.
- ❌ Point labels collide: `ozone_level_8hr`/`oil_spill` overprint into "ozone_leve..oil.spill"; `pc1`/`wilt`/`sick_numeric` and `seismic_bumps` overlap.
- ⚠️ Values here are HGB-only and differ substantially from Fig. 1's cross-model averages (`pc1`: ≈ 0.21 here vs ≈ 0.075 in Fig. 1). Both are correct under their own aggregation, but the text quotes numbers from both without saying which — see §5.2.

---

**Fig. 4 — `cd_minority_coverage.png`** (line 441, 0.68\textwidth)
*Image:* Nemenyi CD diagram, 8 methods, CD = 2.71, ranks: Cost-Ctrl Mondrian 1.37, Class-Wt. Thr. 3.23, Mondrian CP 3.23, Cost-Tuned Thr. 3.53, Cap-Limited Mondrian 4.37, Class-Cond. Rej. 6.10, Risk-Ctrl Rej. 6.37, Marginal CP 7.80.
*Verdict:* **CD value correct; method set wrong; one text claim false; rendering defects.**
- ❌ **The eight methods here are not the eight methods in §3.3.** APS and RAPS — both in Table 2 — are absent. "Cap-Limited Mondrian," "Class-Cond. Rej.," and "Class-Wt. Thr." appear here and **nowhere in the text**. See the method-inventory blocker in §6, DA-2.
- ❌ **Line 439's claim is false as stated:** "Marginal CP ranks last and lies more than one critical difference away from **every** class-conditional method." Marginal CP (7.80) vs Class-Cond. Rej. (6.10) is a gap of 1.70 < CD = 2.71 — and the diagram itself joins them with a crossbar. Restrict the claim to the methods it holds for (Mondrian CP, cost-controlled Mondrian, cap-limited Mondrian, both thresholds).
- ❌ The horizontal CD bar is drawn *through* the "Cost-Ctrl Mondrian" label, striking out the text. Several connector lines also strike through labels.
- ❌ The Friedman statistic and p-value are absent from both figure and text.
- ✅ CD = 2.71 verified correct for k = 8, N = 15, α = 0.05.

---

**Fig. 5 — `cost_abstention_frontier.png`** (line 451, 0.62\textwidth) — **the worst figure in the manuscript**
*Caption claims:* "Pareto frontier of expected decision cost vs abstention rate across varying human review costs C_rev ∈ {0, 0.5, 1.0, 2.0}. **Cost-controlled Mondrian** conformal deferral achieves lower expected cost than Bayes thresholding and **confidence rejectors** across a broad operational review cost range."
*Text at line 449 claims:* "the cost-abstention Pareto frontier as human review cost C_rev ranges from **0.1 to 5.0**."
*Image actually shows:* a dense overplotted stem-marker scatter of what appear to be all raw runs, three legend entries (`cost_tuned_threshold`, `marginal_cp`, `mondrian_cp`), y-axis to 3.0, x-axis 0–1.
*Verdict:* **BLOCKER on four counts:**
1. **No Pareto frontier is drawn.** No frontier line, no dominated/non-dominated distinction.
2. **No C_rev encoding at all** — neither the caption's {0, 0.5, 1.0, 2.0} nor the text's 0.1–5.0 is visible as colour, panel, or marker.
3. **The two methods the caption's claim is about are absent**: no cost-controlled Mondrian series, no confidence rejector. The `cost_tuned_threshold` series is in the legend but **completely invisible** in the plot (overplotted or empty).
4. **Illegible.** Tens of thousands of overlapping stem markers form solid orange and green masses; nothing can be read off the figure, and the plotted range (up to 3.0) is never reconciled with Table 2's 0.021–0.444.

Additionally the text's "0.1 to 5.0" contradicts the caption and §3.4/§3.5's {0, 0.5, 1.0, 2.0} — a third inconsistent statement of the same sweep. **This figure must be rebuilt from scratch:** aggregate to means per method per C_rev, draw the actual frontier, include cost-controlled Mondrian and the rejector baselines, and fix one C_rev grid across the whole paper.

---

**Fig. 6 — `deferral_sensitivity.png`** (line 503, 0.66\textwidth)
*Caption claims:* "Sensitivity of expected decision cost **and the break-even review threshold (C*_rev)** to the human review cost C_rev, under the expert-oracle assumption."
*Image actually shows:* 30 line series (15 datasets × 2 unexplained line styles) of mean cost vs deferral cost over four x-values {0, 0.5, 1.0, 2.0}.
*Verdict:* **BLOCKER on three counts:**
1. **C*_rev is never shown.** No break-even markers, no crossing annotations, no threshold axis. The caption promises the paper's fourth contribution and the figure does not deliver it.
2. **Solid vs dashed is unexplained.** The title says "Mondrian+abstain vs cost-threshold" and the legend maps colours to datasets only — so the reader cannot tell which style is which method. Every claim read off this figure is therefore unverifiable.
3. **Several curves violate monotonicity, which is impossible.** For any fixed deferral policy, E[L] = (fixed error terms) + r_abs · C_rev is non-decreasing in C_rev; for a policy re-optimised at each C_rev, E[L] is a pointwise minimum of increasing affine functions and is *still* non-decreasing. Yet multiple series **decrease** as C_rev rises — e.g. the `miniboone`-coloured solid line falls from ≈ 1.0 at C_rev = 1.0 to ≈ 0.2 at C_rev = 2.0, and several grey/purple/red series decline across the range. A non-deferring threshold baseline should moreover be **flat** in C_rev; several dashed series are not. This points to an evaluation or plotting bug, and it is exactly the kind of thing a methodology reviewer checks first.

Also: 30 overlapping series with recycled colours is unreadable — split into small multiples, or plot the median with an IQR band and highlight the three case-study datasets. And four grid points is thin support for a "sensitivity analysis" whose purpose is locating a threshold; use a finer C_rev grid.

---

**Fig. 7 — `model_method_heatmap.png`** (line 493, 0.72\textwidth) — **the best figure in the manuscript**
*Verdict:* **matches caption; readable; numerically verified.** 7 models × 8 methods with annotated cell values. Column means reproduce the text exactly: Marginal CP 0.306 (text 30.5%), Mondrian CP 0.923 (92.2%), Cost-Ctrl Mondrian 0.977 (97.7%). The caption's claim that class-conditional methods "stay near target across all seven base models" is fully supported (0.92–0.98).
- ❌ Same method-inventory problem as Fig. 4: no APS/RAPS; "Cap-Limited Mondrian" and "Class-Cond. Rej." undefined in the text.
- ⚠️ Red–yellow–green diverging colormap is not colourblind-safe and implies a midpoint that doesn't exist; use `viridis` or `cividis`.
- ⚠️ Row labels (`ADA`, `LOGREG`) don't match the text's abbreviations (AdaBoost, LogReg).

---

**Graphical abstract — `Graphical_Abstract.png`**
*Verdict:* **professional, on-message, technically compliant.** Four-panel narrative (imbalanced data → marginal CP fails → Mondrian restores → cost-controlled abstention) with a results bar. 2185 × 1037 px exceeds Elsevier's 1328 × 531 minimum. Text is legible at reduced size. The 30.5% → 92.2% figure matches the paper.
- ❌ "≈ 0.2–28% positive" contradicts Table 1, whose minority range is **0.17%–30.0%** (`credit_g` is 30.0%, `miniboone` 28.1%). Correct to "0.17%–30%."
- ⚠️ That label partly overlaps the majority bar in the first panel.
- ⚠️ A stray dark marker/stem artifact sits at the lower right of the "Cost-controlled abstention" panel.
- ⚠️ "expected cost ↓ lower" is vague where a number would land harder — but see DA-1 before quoting the C_rev = 0 figure.

### 5.2 Numeric consistency across abstract, tables, figures, and text

Treating the 90% / α = 0.10 results as correct and checking only consistency:

**Consistent (verified):** 30.5% marginal / 92.2% Mondrian / 97.7% cost-controlled across abstract, §4.1, Table 2, Fig. 1, Fig. 7 and the graphical abstract; 61.7 pp = 92.2 − 30.5; the bootstrap CI [58.20, 65.22] straddles 61.71 sensibly; Table 2's set-size/abstention arithmetic; LogReg's "≈1.35 average set size" (§3.2) against Table 3's 1.28/1.30/1.48 (mean 1.353); Table 3's row means against Table 2; §4.3's "90.6% → 94.0%" against Table 3; Table 1's ratios against its percentages; the `aps_failure` case study's 89.8% Mondrian and 0.8% marginal against Figs. 1 and 3; 15 × 7 × 3 × 10 = 3,150 and 15 × 7 × 3 = 315.

**Inconsistent — must fix:**

| # | Location | Problem |
|---|---|---|
| C1 | §4.2 line 458 vs Table 2 | "at C_rev = 0.5 the deferral-adjusted costs converge (0.335 for Mondrian deferral vs 0.340 for Bayes)". From Table 2, cost-controlled Mondrian at C_rev = 0.5 is 0.021 + 0.719 × 0.5 = **0.381**, not 0.335. If α* is re-tuned at each C_rev (which §2.3 implies), say so explicitly and report the re-tuned r_abs — otherwise the two numbers cannot both be right. **This is the single most consequential arithmetic gap in the paper**, because it is the sentence that decides whether the method wins at realistic review costs. |
| C2 | Abstract & §6.1 vs §4.1 | §4.1 declares the pooled p-value not primary evidence; the abstract headlines `p < 10⁻⁸⁰` and §6.1 headlines `p = 1.52 × 10⁻⁸²`. Also 61.7 pp (abstract) vs 61.71 pp (§4.1, §6.1) — harmonise. |
| C3 | Abstract/§1/§6.1 vs Figs. 1 & 3 | "dropping below 1% coverage" is one dataset × one model family (`aps_failure`, gradient-boosted, 0.8%). Fig. 1's cross-model average for `aps_failure` is ≈ 11.5%, and the lowest aggregate bar is `seismic_bumps` ≈ 4%. Qualify every occurrence. |
| C4 | §4.1 line 400 vs Figs. 1 & 3 | `seismic_bumps` (4.0%) and `pc1` (7.6%) are cross-model averages, while the `aps_failure` "<1%" in the same paragraph is HGB-only, and Fig. 3 shows `pc1` at ≈ 21% for HGB. Label each number's aggregation. |
| C5 | §4.2 line 449 vs caption + §3.4 + §3.5 | C_rev sweep stated three ways: "0.1 to 5.0" (text), "{0, 0.5, 1.0, 2.0}" (caption, §3.4, §3.5). |
| C6 | §4.5 line 515 vs Fig. 1 | Case study 1: `uci_default` marginal 57.7% and Mondrian 90.3%; Fig. 1's bars read ≈ 0.60 and ≈ 0.91. Bar-reading is approximate — verify against source numbers, and state which aggregation the case study uses. |
| C7 | §4.5 line 516 | "reduces expected breakdown costs by 65.3% relative to Bayes threshold tuning" — **at which C_rev?** Unstated. Same for case study 1's 13.6% (stated at C_rev = 0.5, but then in tension with C1's near-parity at that same C_rev). |
| C8 | Graphical abstract vs Table 1 | "≈ 0.2–28% positive" vs actual 0.17%–30.0%. |
| C9 | §4.1 line 411 vs Fig. 3 | "degrades monotonically" — refuted by `fraud`. |
| C10 | §4.1 line 439 vs Fig. 4 | "more than one CD from every class-conditional method" — false for Class-Cond. Rej. |
| C11 | Fig. 1 caption vs Fig. 1 | "maintains valid coverage across all datasets" vs `aps_failure` at 89.8% < 90%. §4.5 similarly says "restores... to the 90% target (89.8%)". |
| C12 | Table 1 vs published dataset | `oil_spill` 5.3% / 17.9:1 vs canonical 4.4% / ≈22:1. |

### 5.3 Practical impact and stakeholder perspective

**Strengths.** The costs modelled are the ones practitioners actually argue about — review overhead, reviewer error, staffing capacity. §5.2's recognition that a 71.9% abstention rate is an operational impossibility, and that abstention must be budgeted, is honest and useful. The threats-to-validity section is genuinely thorough (drift, quantile variance under n₁ < 50, reviewer fatigue, modality limits). Case studies in three distinct domains help the KBS readership.

**Gaps that matter to a deploying reader.**
- **The recommended operating point cannot be staffed.** 71.9% of cases routed to human review is not a decision support system; it is a triage queue with a model attached. The paper acknowledges this in §5.2 but still reports cost-controlled Mondrian as the headline method in the abstract, Table 2 (bolded), and the graphical abstract. A deployment reader needs the *budget-constrained* operating point as the primary result — what coverage and cost are attainable at r_abs ≤ 5%, 10%, 20%? That analysis is the paper's most valuable possible contribution and it is missing (the "Cap-Limited Mondrian" column in Figs. 4 and 7 suggests it exists in the results but was never written up).
- **ε_hum > 0 is never evaluated** (see DA-3). Every practitioner's first question about a deferral system is what happens when the human is wrong; the paper defines ε_hum, then sets it to zero everywhere.
- **No delay cost is quantified** despite C_delay(W) being introduced.
- **Fairness is deferred to future work** while the datasets include `adult`, `credit_g`, `uci_default`, and `diabetes130us` — four datasets with well-documented demographic disparities, where a system that defers minority-class cases at 72% has obvious differential-burden implications. One paragraph acknowledging this is the minimum; §6.2's forward reference is not enough given the datasets in hand.
- **No cost of the coverage/deferral trade-off in operational units.** Convert abstention rates into reviewer-hours per 10,000 decisions for one case study; that single number would do more for a KBS audience than any table in the paper.

### 5.4 Clarity, grammar, typography

Prose quality is good — clear, economical, few grammatical errors, consistent terminology. Specific defects:

1. **50 instances of backtick quoting** — `` `fraud` ``, `` `aps\_failure` ``, `` `oil\_spill` `` etc. render in LaTeX as ‘fraud (a left single quote on both sides), not as a code span. Replace all with `\texttt{...}` or `\emph{...}`. Affects lines 320, 341, 400, 515–517 and throughout.
2. **§3.3 is visibly broken** (lines 361–369): the paragraph "We compare eight decision methods..." ends with a dangling colon — "The probability outputs feeding all methods are produced under three calibration regimes:" — followed not by a list but by a second, contradictory paragraph, "We compare the cost-controlled Mondrian conformal predictor against 5 competitive baseline decision strategies:". Two drafts have been merged and neither removed. This is the first thing a reviewer will notice.
3. **§3.3 item 2 conflates two estimators:** "Threshold tuned to minimize empirical cost on calibration data (τ* = C_FP/(C_FN+C_FP))" — empirical minimisation and the closed-form Bayes threshold are different procedures giving different thresholds. State which was used (§2.4 uses the closed form).
4. **α is overloaded four ways:** miscoverage level (0.10), Nemenyi significance level (0.05, Fig. 4), AdaBoost stage weight α_t (Eq. 10), and the tuned α*. Rename at least the Nemenyi level and the AdaBoost weight.
5. **α* vs α^⋆:** §2.3 writes `\alpha^\star`, §4.4 writes `C_{\mathrm{rev}}^\star` while §2.4 and elsewhere use `C_{\mathrm{rev}}^*`. Unify.
6. "guarantees a net reduction in expected financial or clinical decision costs" (line 257) — overclaim for plug-in finite-sample estimates. Use "implies."
7. Mixed spelling conventions: "organisation" (Declarations) against American usage elsewhere.
8. §3.4 metric 1 is labelled "Minority Class Coverage (1−α)" — naming a measured quantity after its target. Rename to "Empirical minority coverage (target 1−α = 0.90)."
9. Leftover `\tsc{}` template macros (lines 33–40).
10. Repeated redundancy: §5 and §6 both open with "This section..." sentences that restate the section heading; four such sentences could be cut.
11. "Marginal CP minority coverage fails below 1%" (line 516) — "fails below" is not idiomatic; use "falls below."

---

## 6. Devil's Advocate report

### Strongest counter-argument (the case for rejection)

*The paper's headline result is a known theorem re-measured, and its novel result is measured under an assumption that makes it true by construction.*

Contributions 1–2 restate what Löfström et al. (2015) and the Mondrian CP literature established a decade ago: marginal validity is an average, averages are dominated by the majority class, and class-conditional calibration fixes it. Fifteen datasets and 3,150 fits make this a well-powered confirmation, not a discovery — and the paper does not cite the work it is confirming.

Contributions 3–4 are the genuinely new part, and they rest on a stack of assumptions that all lean the same way. The headline cost number (0.021 vs 0.340, a 16× reduction, bolded in Table 2 and echoed in the abstract and graphical abstract) is computed at **C_rev = 0** — human review is free — while **71.9% of all cases are routed to that free human**, and every deferred case is credited as **both** correctly resolved (ε_hum = 0) **and** covered. Under those three assumptions the result is not an empirical finding; it is an identity. The paper's own §4.2 shows that at C_rev = 0.5 — still an implausibly cheap human — the advantage over a plain Bayes threshold shrinks to about 1.5% (0.335 vs 0.340), and that number does not even reconcile with Table 2 (which implies 0.381, i.e. the method *losing*). Strip the free-and-infallible-reviewer assumption and the paper's central practical claim is, on its own evidence, unresolved.

The abstract's assertion that the method "significantly reduces overall expected decision costs... **under realistic human review budgets**" is therefore not supported anywhere in the manuscript. No realistic review budget is modelled; the one section that takes budgets seriously (§5.2) exists to explain why the headline operating point is unusable.

### Issue list

| ID | Sev | Dimension | Location | Issue |
|---|---|---|---|---|
| **DA-1** | **CRITICAL** | Circular evidence / overclaim | Abstract, Table 2, §4.2, graphical abstract | Headline cost advantage holds at C_rev = 0 with 71.9% deferral, ε_hum = 0, and deferrals counted as covered. The abstract's "under realistic human review budgets" is unsupported; §4.2's own C_rev = 0.5 figure shows near-parity, and that figure contradicts Table 2. Fix by (a) reporting a budget-constrained operating point as the headline, (b) resolving C1, (c) rewriting the abstract's cost sentence. |
| **DA-2** | **CRITICAL** | Method inventory incoherence | §3.3, Table 2, Figs. 4 & 7 | At least **twelve** distinct method names appear across the paper with no consistent inventory: Marginal CP, Mondrian CP (Raw), Cost-Controlled Mondrian, APS, RAPS, Default τ=0.5, Bayes Cost-Tuned, Class-Weighted Threshold, Confidence Rejector, Conformal Risk Control Rejector, **Class-Cond. Rej.**, **Cap-Limited Mondrian**. §3.3 says "eight" in one paragraph and "5 baselines" in the next; Table 2 shows 6 rows including APS/RAPS; Figs. 4 and 7 show 8 columns *excluding* APS/RAPS and *including* two methods defined nowhere in the text. A reader cannot map any result to any method. This alone justifies a major revision. |
| **DA-3** | **CRITICAL** | Undelivered contribution | §1 contribution 3 vs §4.4, §6.1 | Contribution 3 explicitly claims the framework parameterises "**noisy human review error rates (ε_hum)**." No result in the paper uses ε_hum > 0; §4.4 and §6.1 both defer it to future work. Either run the ε_hum sweep (cheap — it is a post-hoc reweighting of already-computed deferral sets) or rewrite the contribution. |
| **DA-4** | **CRITICAL** | Undelivered contribution | §1 contribution 4, abstract, Fig. 6 | Contribution 4 and the abstract claim "**dataset-specific break-even thresholds**" are "formally quantified." No C*_rev value for any dataset appears anywhere — not in a table, not in the text, and not in Fig. 6, whose caption promises them. A single table of 15 C*_rev values would convert this from an unsupported claim into the paper's best contribution. |
| **DA-5** | MAJOR | Impossible result | Fig. 6 | Expected cost decreasing in C_rev is impossible for any fixed or re-optimised policy. Multiple series decrease. Bug, mislabelled series, or both — but as printed, the paper's sensitivity analysis contains results that cannot occur. |
| **DA-6** | MAJOR | Circular metric | §2.3 line 218, §3.4 | Deferrals counted as covered ⟹ coverage is monotone in abstention ⟹ "97.7% coverage" carries no information without the abstention rate beside it, and empty sets are counted as covering a label they exclude. |
| **DA-7** | MAJOR | Confirmation bias in baseline selection | §3.3 | Every baseline is a threshold or a rejector on the *same* probability outputs. No resampling method, no cost-sensitive learner, no L2D method — despite L2D being named as the gap being filled. The comparison set is chosen from the family the proposed method dominates by construction. |
| **DA-8** | MAJOR | Cherry-picked extremum | Abstract, §1, §6.1 | "<1%" is the minimum over 315 configurations, presented as the characteristic behaviour. The honest aggregate is 30.5%, which is still a damning number and does not require the extremum. |
| **DA-9** | MAJOR | Unfalsifiable framing | §5.1, §5.2 | The four-tier architecture and M/M/k model are stated, never instantiated, never validated. They cannot be wrong because they make no checkable claim — which is also why they add no evidence. |
| MINOR | | Alternative explanation ignored | §4.3 | Isotonic regression raising coverage (90.6 → 94.0) while raising set size (1.22 → 1.40) is consistent with the sets simply getting bigger, not with better-ordered scores. Distinguish sharpness from conservatism before attributing the gain to calibration quality. |
| MINOR | | So-what test | §4.1 | If Mondrian CP is the right answer and has been since 2012, the paper's actionable advice reduces to "use class-conditional calibration." The cost/budget analysis is what makes that advice non-obvious — lead with it. |

### Ignored alternative explanations

1. **`fraud`'s anomalous marginal coverage (0.685 at 580:1)** is treated as noise; it is the paper's best natural experiment. PCA features make the positive class unusually separable, which suggests marginal CP's failure is driven by *score overlap*, not imbalance ratio per se. That reframing is more interesting — and more useful to practitioners — than the (false) monotonicity claim.
2. **GNB's outlier marginal coverage (0.44 vs 0.26–0.31)** in Fig. 7 goes unmentioned, and GNB is then excluded from Table 3 without comment. Extreme overconfidence changing the score distribution's shape is a plausible mechanism worth a sentence.
3. **RAPS costing more than marginal CP** despite better coverage and more abstention (M17) is never addressed.

### Missing stakeholder perspectives

- **The human reviewers.** A 71.9% deferral rate transfers most of the decision burden onto the people the system was meant to assist, and reviewer fatigue is acknowledged (§5.3 item 4) only as a threat to the cost model — not as a cost to the reviewers.
- **The subjects of the decisions.** Deferral means delay. For a 30-day-readmission prediction or a fraud hold, delay is itself a harm to the individual, and it appears in the paper only as C_delay in an uninstantiated queueing formula.
- **Regulators / auditors.** §5.1 promises an immutable audit store but no discussion of how set-valued predictions and abstentions are explained to a subject or regulator under adverse-action or right-to-explanation requirements — a natural KBS discussion point.
- **Protected groups.** Four of fifteen datasets carry demographic sensitivity; deferred to future work (§6.2).

### Observations (non-defects)

- The exchangeability argument for the four-way split (§3.2) is careful and correct; many papers get this wrong.
- Acknowledging the non-independence of the 315 configurations (§4.1) and down-weighting the pooled p-value is unusually honest — it just needs propagating to the abstract and conclusion.
- The threats-to-validity section is above the norm for this venue.
- Table 1 with OpenML IDs plus per-dataset prose is exactly the provenance discipline benchmark papers should have.

---

## 7. Prioritised issue list

### 🔴 BLOCKERS — must be resolved before submission (8)

| # | Issue | Location | Fix |
|---|---|---|---|
| **B1** | Fig. 5 shows none of what its caption and text claim: no Pareto frontier, no C_rev encoding, no cost-controlled Mondrian, no confidence rejector, invisible third series, illegible overplotting | `cost_abstention_frontier.png`, §4.2 | Rebuild the figure entirely; aggregate to per-method means per C_rev; draw the frontier |
| **B2** | Fig. 2 caption and §4.1 text claim four methods (incl. APS, RAPS) and an overall-coverage series; the image has two methods and two classes | `coverage_bars.png`, line 402, 407 | Regenerate with all four methods, or rewrite caption + text |
| **B3** | Method inventory incoherent: "eight methods" vs "5 baselines" in adjacent paragraphs; APS/RAPS in Table 2 but not in Figs. 4/7; "Cap-Limited Mondrian", "Class-Cond. Rej.", "Class-Wt. Thr." appear only in figures and are never defined | §3.3, Table 2, Figs. 4, 7 | Define one canonical method set, use it everywhere, delete the duplicated paragraph |
| **B4** | Data/code availability URL returns **HTTP 404** | Declarations line 591, §3.5 | Make the repo public **and** mint a Zenodo DOI; verify the link resolves |
| **B5** | Fig. 6 shows expected cost *decreasing* in C_rev for several datasets — mathematically impossible; solid/dashed unlabelled; the promised C*_rev is not shown | `deferral_sensitivity.png`, §4.4 | Debug the evaluation, add a line-style legend, annotate break-even crossings |
| **B6** | The C_rev = 0.5 cost claim (0.335 vs 0.340) is irreconcilable with Table 2 (0.021 + 0.719 × 0.5 = 0.381) | §4.2 line 458 | Recompute; if α* is re-tuned per C_rev, state it and report the re-tuned r_abs |
| **B7** | Contributions 3 (noisy reviewer ε_hum) and 4 (dataset-specific C*_rev values) are claimed but never delivered | §1 vs §4.4, §6.1 | Run the ε_hum sweep and add a per-dataset C*_rev table, or rewrite both contributions |
| **B8** | Core coverage finding has uncited prior art (Löfström et al. 2015; Norinder & Boström 2017; MAKE 2026 class-conditional CP under extreme imbalance) | §2.1, §2.2 | Cite the prior art and reposition novelty onto the cost/deferral analysis |

### 🟠 MUST-FIX — expected in the first review round (20)

| # | Issue | Location |
|---|---|---|
| M1 | α* selected on the same split that defines q₀/q₁ ⟹ the class-conditional guarantee does not transfer to cost-controlled Mondrian; α grid unspecified | §2.3, §3.2 |
| M2 | "Deferred instance counted as covered" contradicts §3.4's metric and makes coverage monotone in abstention (empty sets counted as covering) | §2.3 line 218, §3.4 |
| M3 | Pooled p-values disclaimed in §4.1 but headlined in the abstract, §4.2 and §6.1; Friedman χ²/p never reported; no SD/CI in Tables 2–3; no effect sizes | Abstract, §4.1, §4.2, §6.1 |
| M4 | Table 3 covers only 5 of 7 base models — AdaBoost and GNB silently dropped | Table 3 |
| M5 | "degrades monotonically as imbalance grows" refuted by the paper's own Fig. 3 (`fraud` at 580:1 has ≈ 0.685) | line 411 |
| M6 | "<1% coverage" is a single dataset × model-family extremum presented as general | Abstract, §1, §6.1 |
| M7 | Fig. 1 caption "maintains valid coverage across all datasets" vs `aps_failure` at 89.8% < 90% | Fig. 1 caption, §4.5 |
| M8 | "more than one CD from every class-conditional method" is false (Class-Cond. Rej. 6.10 vs Marginal 7.80, gap 1.70 < CD 2.71) | line 439 |
| M9 | §3.3 contains two contradictory baseline paragraphs plus a dangling colon; item 2 conflates empirical cost tuning with the closed-form τ* | §3.3 |
| M10 | `oil_spill` stated as 5.3% / 17.9:1; canonical is 4.4% / ≈22:1. Verify OpenML IDs for `seismic_bumps` (45562 vs canonical 40878) and `sick_numeric` (41946) | Table 1, §3.1 |
| M11 | Table 2's "Minority Coverage" column mixes conformal set coverage with point-predictor recall (Bayes 80.0%) undefined | Table 2 |
| M12 | No per-dataset results for a 15-dataset "comprehensive benchmark" | §4 |
| M13 | AI declaration not in Elsevier's required form: needs its own section titled "Declaration of Generative AI and AI-assisted technologies in the writing process" immediately above the references, naming the tool(s) | Declarations |
| M14 | `\affiliation[2]` should be "University of California, Irvine"; cor1/cor2 hierarchy inverted (author 3 "principal"); CRediT duplicated and implausibly assigned (no Data curation / Validation / Supervision; authors 1–2 identical) | lines 62–96, 592–595 |
| M15 | Binary four-configuration set taxonomy: {0,1} requires q₀+q₁ ≥ 1 and ∅ requires q₀+q₁ < 1 — mutually exclusive within a configuration | §2.3 |
| M16 | 50 backtick-quoted dataset names render as ‘name; α overloaded four ways; `*` vs `\star` inconsistent | throughout |
| M17 | RAPS: higher coverage + higher abstention yet higher cost than marginal CP at C_rev = 0 — unexplained | Table 2 |
| M18 | §5.2's M/M/k model never instantiated (no λ, μ, k, C_delay, no experiment) | §5.2 |
| M19 | Bibliography hand-rolled in IEEE style rather than KBS/Elsevier numbered style (`cas-model2-names.bst` unused); `hemmer2021complementarity` author order wrong (correct: Hemmer, Schemmer, Vössing, Kühl); `bhatt2021` uses "et al." truncation | §Bibliography |
| M20 | KBS scope: no KBS-published work cited; the only KBS-native sections (§5.1, §5.2) are descriptive and unvalidated; no imbalanced-learning baselines (SMOTE, class weighting, cost-sensitive ensembles) and no L2D baseline despite L2D being named as the gap | §2, §3.3, §5 |

### 🟡 NICE-TO-HAVE — strengthens the paper (12)

| # | Issue |
|---|---|
| N1 | Add Algorithm 1 (cost-controlled Mondrian pseudocode) and a notation table |
| N2 | Report runtime / computational overhead per method |
| N3 | Fig. 3: move the legend out of the axes (it hides a `uci_default` point) and de-collide the labels; Fig. 7: colourblind-safe colormap, harmonise model abbreviations |
| N4 | Fig. 2 is a strict aggregate of Fig. 1 — merge or convert to table rows |
| N5 | Graphical abstract: fix "≈0.2–28%" → "0.17–30%"; nudge the overlapping label; remove the stray marker artifact |
| N6 | Delete leftover `\tsc{WGM}`…`\tsc{DE}` template boilerplate |
| N7 | Build: manuscript did not compile here (`makecell.sty` missing, a `cas-common.sty` dependency); the `\gdef\lastpage` override may break Elsevier production; `\resizebox` on Tables 1 & 3 risks sub-minimum font size |
| N8 | Mixed British/American spelling ("organisation") |
| N9 | "guarantees a net reduction" → "implies" (line 257) |
| N10 | Add a pinned dependency file; pandas 3.0's breaking changes make exact pinning important |
| N11 | Intro pairs an aggregate (96% majority) with a single-config extremum (<1% minority) in one sentence |
| N12 | Convert abstention into reviewer-hours per 10,000 decisions for at least one case study; add one paragraph on differential deferral burden across protected groups given `adult`/`credit_g`/`uci_default`/`diabetes130us` |

---

## 8. Overall quality score

**52 / 100 (5.2 / 10)**

| Dimension | Score | Rationale |
|---|---|---|
| Originality / novelty | 4/10 | Coverage finding is known and uncited prior art; cost/deferral framing is genuinely new but under-delivered (DA-3, DA-4) |
| Methodological rigour | 5/10 | Splits and quantile construction correct and carefully argued; but α* selection breaks the guarantee, coverage metric is partly circular, statistics pooled over non-independent runs, no dispersion reported |
| Evidence integrity | 3/10 | Two figures contradict their captions, one contains impossible results, one key arithmetic claim doesn't reconcile, method inventory incoherent, code link dead |
| Experimental scope | 8/10 | 15 datasets × 7 models × 3 calibrations × 10 seeds is a real benchmark; dataset provenance well documented |
| Internal consistency | 6/10 | Aggregate bookkeeping is genuinely good (verified in six independent places); the failures are concentrated in figure/caption/text alignment and the cost claims |
| Writing / presentation | 7/10 | Clear, economical prose; abstract and highlights compliant; graphical abstract professional; marred by the §3.3 merge artifact and 50 backtick errors |
| KBS fit | 5/10 | Decision-support framing present but the KBS-native content is descriptive and unvalidated; no KBS literature cited |
| Reproducibility | 4/10 | Seeds, splits, versions and cost parameters all specified — then undermined by a 404 code link and an unspecified α grid |
| Compliance / metadata | 6/10 | Most Elsevier elements present; AI declaration non-compliant in form, affiliation incomplete, corresponding-author hierarchy inverted, CRediT duplicated |

---

## 9. Estimated acceptance likelihood for Knowledge-Based Systems

### If submitted as-is (today)

**Decision: Reject or Major Revision — Reject is more likely.**

| Outcome | Probability |
|---|---|
| Accept | ~0% |
| Minor Revision | ~5% |
| Major Revision | ~30% |
| Reject (incl. desk reject) | ~65% |
| **Eventual acceptance at KBS after any revision rounds** | **~20–25%** |

Reasoning: a KBS reviewer opening Fig. 5 sees an illegible plot that does not show the frontier its caption promises; opening Fig. 2 sees two of the four advertised methods; clicking the code link gets a 404. Any one of those triggers a rejection recommendation without further reading, and they are all visible in the first ten minutes. Layered on top: an editor applying KBS's scope filter sees an ML benchmark whose knowledge-based-systems content is two unvalidated descriptive subsections, and a domain reviewer sees the headline coverage result restated without its prior art.

### After the 8 blockers are fixed and novelty is repositioned

**Decision: Major Revision → likely acceptance.**

| Outcome | Probability |
|---|---|
| Accept / Minor Revision on first response | ~25% |
| Major Revision then acceptance | ~35% |
| Reject | ~40% |
| **Eventual acceptance** | **~55–60%** |

The underlying experimental asset — 3,150 fits across 15 datasets, 7 models, 3 calibration regimes, with verified internal arithmetic — is genuinely publishable at KBS. What is missing is not data but discipline in reporting it: a coherent method set, figures that show what they claim, honest positioning against prior art, and a headline result stated at a review cost someone could actually pay.

---

## 10. Shortest path to acceptance

**Nine work items, roughly 2–3 weeks. Do them in this order.**

1. **Fix the two dead ends first (half a day).** Publish the repo, mint a Zenodo DOI, and put both in the Data Availability Statement. Rewrite the AI declaration as its own section titled "Declaration of Generative AI and AI-assisted technologies in the writing process," immediately above the references, naming the tool. These are the cheapest reject-triggers in the paper. *(B4, M13)*

2. **Freeze one canonical method set and propagate it (1 day).** Pick the final list, define every member once in §3.3, delete the duplicated paragraph, and make Table 2, Fig. 4 and Fig. 7 show *that* set. Either define "Cap-Limited Mondrian" and "Class-Cond. Rej." in the text or remove them from the figures; either add APS/RAPS to Figs. 4 and 7 or drop them from Table 2. *(B3, M9)*

3. **Rebuild Figs. 5, 6 and 2 (2–3 days).** Fig. 5: per-method means at each C_rev, an actual frontier, all four methods the caption names. Fig. 6: debug the monotonicity violation, add a line-style legend, annotate C*_rev crossings, and use a finer C_rev grid. Fig. 2: all four methods and the overall-coverage series, or a rewritten caption. Then re-read every caption against its image once more. *(B1, B2, B5)*

4. **Resolve the C_rev = 0.5 arithmetic and re-headline the cost result (1–2 days).** Recompute 0.335 vs Table 2's implied 0.381; if α* is re-tuned per C_rev, say so and report the re-tuned r_abs. Then make the **budget-constrained** operating point the headline — coverage and cost at r_abs ≤ 5%, 10%, 20% — and demote the C_rev = 0 / 71.9%-deferral number to a limiting case. Rewrite the abstract's cost sentence, which currently claims "realistic human review budgets" that the paper never models. *(B6, DA-1)*

5. **Deliver contributions 3 and 4 (2–3 days).** Sweep ε_hum ∈ {0, 0.02, 0.05, 0.10} — it is a post-hoc reweighting of deferral outcomes you have already computed. Add a table of C*_rev for all 15 datasets. If either is out of scope, rewrite the contribution list to match what the paper actually does. Do not leave a claimed contribution undelivered. *(B7, DA-3, DA-4)*

6. **Reposition the novelty (1 day).** Add Löfström et al. (2015), Norinder & Boström (2017), Toccaceli & Gammerman (2019), and the 2026 MAKE class-conditional/extreme-imbalance paper. State plainly that coverage restoration confirms known theory at unprecedented scale, and that the novelty is the cost/deferral economics and the break-even analysis. Cite at least three KBS papers. This converts your most likely reviewer objection into a strength. *(B8, M20)*

7. **Harmonise every number and statistic (1–2 days).** Work through §5.2's C1–C12 table. One statistical standard throughout: bootstrap CIs + Friedman/Nemenyi as primary, pooled p-values either dropped or uniformly caveated (including the abstract and §6.1). Add mean ± SD to Tables 2 and 3. Add AdaBoost and GNB to Table 3. Fix the monotonicity claim, the CD claim, the "<1%" qualifications, and Table 1's `oil_spill` row. *(M3–M8, M10, M17)*

8. **Add the missing scaffolding (1–2 days).** Algorithm 1, a notation table, per-dataset results as an appendix or supplementary file, and a validity caveat for cost-controlled Mondrian's tuned α* (with the α grid specified). Instantiate §5.2's queueing model with numbers from one dataset, or compress it. *(M1, M12, M15, M18, N1)*

9. **Copy-edit and build (half a day).** Replace all 50 backtick quotes with `\texttt{}`; fix the affiliation and corresponding-author marks; de-duplicate CRediT and fill the missing roles; delete the `\tsc{}` boilerplate; disambiguate α; install `makecell` and confirm a clean PDF with legible table type. *(M14, M16, M19, N6–N9)*

**The one-sentence version:** the experiments are strong enough for KBS — spend three weeks making the figures, the method list, the cost claim, and the prior-art positioning tell the same true story, and this goes from a likely reject to a likely accept.

---

*Report generated by the ARS academic-paper-reviewer 5-seat panel (EIC + methodology + domain + perspective + devil's advocate) with editorial synthesis. Read-only review: no manuscript file was modified. Verification notes — citation existence and metadata were checked against the published literature, with targeted external verification for the `hemmer2021complementarity` author order, the `oil_spill` dataset statistics, the OpenML `seismic-bumps` identifier, the software-stack release dates, the code-repository URL (404), and the prior-art claims in §4.1. Items marked "verify" could not be confirmed to certainty and require author confirmation. Numeric consistency was checked by recomputation from the manuscript's own tables and by measuring the supplied figures; the 90% / α = 0.10 results were treated as ground truth per instruction.*
