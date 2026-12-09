---
title: "P18b: Does AI use explain the productivity pickup?"
subtitle: "Research plan v1.6, 7 December 2026: the final pre-freeze version. Revises v1.5 after two external reviews (both approved the design; their clarifications are applied) and the pre-freeze record; the frozen inputs are listed in the freeze record of 7 December 2026. A short follow-up to P18 (\"US Productivity since ChatGPT\", v8.4). Historical outcomes (2001–2019) and modern doses (2023–2026) have been used; no productivity outcome for 2020 or later has been opened."
fontsize: 10pt
---

# 1. The question and what we expect to be able to say

**Question.** P18 dates a shift of roughly +1.4 points a year in US nonfarm output per hour since 2022Q4 and shows that four years of aggregate data can't say why. This paper asks a narrower question that public data can answer: **did productivity growth accelerate more in industries and states whose 2019 occupational mix predicts larger AI time savings?** The dose is *predicted* savings: national occupation-level savings reported by workers, mapped to cells through 2019 state-by-industry staffing patterns. It is not savings observed in each cell. The headline is the gradient: the change in annual productivity growth per point of predicted hours saved, in natural units and per standard deviation (SD) of the dose. How much of P18's +1.4 points AI could explain is reported only as a labeled scenario (Section 7).

**Planned abstract, in this order, written around whatever the realized numbers are.** (1) The savings workers report and the gain they would predict if saved time became output (the full-pass-through gradient). (2) The observed gradient and its 90% interval beside that prediction, with its magnitude flags, and **beside it the trend-adjusted gradient** (observed minus the 2015–19 vs 2010–14 placebo slope), labeled a sensitivity that assumes the historical acceleration gradient persisted unchanged into 2023–25. (3) The national per-hour gradient. (4) The BTOS direction result and the quarterly level effect. (5) The scenario at most once, with its assumptions. Interpretation is symmetric: **a flat slope is compatible with uniform gains, noisy doses and low power, so it is not evidence for cyclical or capital-deepening explanations; a positive slope can reflect non-AI shocks to the same industries, so it is not proof of an AI effect.** No sentence of the abstract is drafted before the look-1 results exist.

**What we expect, stated before any modern outcome.** RPS workers reported saving about 1.4% of work hours with generative AI in November 2024 and about 2.1% in August 2026; P18 converts this to 0.3–0.5 points a year of labor productivity. If the gain scales with reported savings, the first-look gradient is about 0.263 points a year per point of hours saved (0.117 per SD at the dose SD of 0.443). The design simulation gives these expectations under a true zero:

- The upper 90% endpoint falls below full pass-through (+0.263 per point at look 1), the flag that matters, in **about 10% of draws** (9.8% at 499 bootstrap draws, 9.3% at 9,999). At look 2 the comparable figure against 0.198 is 12.7% (9,999 draws).
- It falls below +1.0 per SD, a much easier threshold (8.6 times full pass-through), in 69% of draws.
- The mean upper endpoint is 1.81 per point, 6.9 times full pass-through.

So the likely result is that large differential effects are ruled out in at least one direction while effects of the reported size are neither confirmed nor excluded. The first look is written as a short bounds note on that basis (Section 11). We report associations; causal language is reserved for the narrow quarterly estimand and only when its support and pre-trend checks pass, and even then its identifying assumptions are stated beside it.

**What has been seen before the freeze (disclosure).** P18's aggregate results and BLS-industry regressions; the national BTOS series to September 2025; the RPS tracker's national, occupation-group and published industry series. For the design simulation and pre-freeze checks we used BEA annual and quarterly state GDP by industry, QCEW annual files, CES state hours, BTOS state, sector and subsector tabulations, the OEWS May 2019 state-by-industry research file (arrived 7 December) and 2019 hours per job from BLS detailed-industry data. **Historical outcomes and modern doses were used:** annual outcomes for 2001–2019, quarterly outcomes for 2015Q1–2019Q4, BEA publication flags through 2022 for the cell mask, and the 2025 and 2026 RPS waves and 2023Q4–2025Q3 BTOS shares as doses. QCEW annual files for 2019–2025 were downloaded on 7 December and are unopened. Later outcome years were filtered out by script on read; no post-2019 productivity outcome has been opened.

**The selected staffing map governs; under it the RPS placebo passes and the BTOS placebo fails.** The state-by-industry staffing file arrived before the cutoff, so it replaces the national-staffing fallback, as v1.5 specified; the author confirmed that the selected map's placebo governs after the state-map placebo below had been computed. The real annual placebos (2015–19 vs 2010–14) on the state-map doses are **RPS +0.224 per point of hours saved against a gate of ±0.263 (pass; look-2 version +0.180 against ±0.198, pass) and BTOS +0.070 per point of firm adoption against ±0.0198 (fail)**. The RPS route to a Supportive label is therefore open at look 1 if the final-sample placebo also passes. **The pass is fragile.** The dose SD barely moves (0.442 to 0.443), yet the placebo falls from +0.345 under the fallback to +0.224, because the state map adds a small within-industry component (SD 0.065) whose own 2010–19 placebo slope is large and negative (−3.96 per point). The fallback result (+0.345, fail) stays on record and is printed beside the selected one; it doesn't veto the selected map. The 12 historical block slopes (computed on the fallback dose) are all positive, 0.10–0.61 per point, and strongly dependent; they enter as a persistence sensitivity (Section 8).

# 2. Design overview

| Module | Unit, n | Outcome | AI measure | Role |
|---|---|---|---|---|
| Combined panel | State × industry cells, 51 × 57 (2,508) | Change in growth of value added per worker, 2023–25 vs 2014–19 | RPS predicted hours saved (headline); BTOS share (direction) | **Main** |
| Quarterly panel | 51 states × quarters, 2023Q4–2025Q3; sectors × quarters | Quarterly log output per hour | BTOS share (original question); RPS descriptive | **Main** (within-period effect) |
| National industries | ~62 private industries | Change in growth per hour, per job, hours per job | Same doses; Eloundou exposure | Secondary; per-hour companion |
| Historical-trend check | ~18 sectors × years, 2010–22 | Annual log productivity | Fixed 2025 BTOS share × year | Diagnostic |
| States alone | 50 states + DC | Change in BLS state growth per hour | BTOS state share | Secondary |
| Growth accounting | Private business | Contribution to growth | AI-related capital services | Descriptive |
| Aggregate series | US, quarterly | P18's break | National BTOS, RPS, AI investment | Descriptive |
| AEI cross-check | As combined and national | Same | AEI usage share | Secondary, disclosed |

Growth rates are annual log changes ×100 (points a year) in estimation; text converts to percent changes. AEI results appear only in a separately labeled table (Section 12).

# 3. The doses

**RPS hours saved (headline dose).** The St. Louis Fed tracker reports, for 22 occupation groups, the share of work hours saved with generative AI, with non-users counted as zero. It is respondents' estimate of time saved for the same work, not realized extra output; the gap between the two is what the gradient tests. **The 2025 annual average (frozen):** h_o averages the four 2025 waves with equal weights (the workbook gives no wave sample sizes). The last 2025 wave is a sensitivity. Look 2 uses the 2026 annual average built the same way; the February–August 2026 waves were a pre-freeze proxy only. Cells get

```math
D^{\mathrm{RPS}}_{rj} = \sum_o w_{o\mid rj}\, h_o ,
```

with w the May 2019 employment share of occupation o in industry j of state r.

**Staffing map (selected: state × industry).** OEWS May 2019 research file, sheet state_industry_M2019. A major group's share is its published mass over the line's total; suppressed mass is filled with the national industry mix; a suppressed code total gives covered mass 0 (national mix). Covered mass is 0.990 of 2019 employment; 2,316 of 2,508 cells (99.1% of employment) are at least 80% covered and enter the within-industry regression; 52 cells have covered mass 0. Dose SD across lines: 0.443 at look 1 and 0.519 at look 2 (used for standardization); within-industry SD 0.065 and 0.074. The fallback (national industry staffing, dose varying only between industries) is reproduced by one switch and printed as a disclosed alternative.

**Two means, two populations.** The 2019-employment-weighted mean dose over the 2,508 matched cells is **1.54** (1.545 under either map). Weighting by hours as well (state CES weekly hours, or BLS 2019 hours per job where available) moves it by less than 0.001, so the **national hours-weighted mean used in the per-hour scenario is 1.54**, replacing the planning value of 1.80 (the national RPS mean over all workers). The 0.26 gap is coverage and mapping, not hours. Both means are recomputed on the final look-1 sample by the same script, and the recomputed values are used.

**Common survey draws and the default interval.** The same 22 occupation estimates enter every cell, so their sampling error is common. If joint occupation-wave draws or replicate weights arrive from the RPS team, each bootstrap replication rebuilds all cell doses and the national mean from one draw h*. **If they don't arrive before look 1, the primary interval holds ĥ fixed at the published point estimates (conditional inference), with a sensitivity that redraws h* from the published marginal SEs under a common cross-occupation correlation of 0, 0.5 and 1.**

**Reliability, residualized in both parts.** The scenario uses

```math
\rho_{\mathrm{res}} = 1 - \frac{\overline{\mathrm{Var}_w(\tilde\nu)}}{\mathrm{Var}_w(\tilde D)},
```

where the tilde marks residuals after the same state effects, controls and 2019 weights as the regression, D is the observed dose, and ν = D* − D̂ is one draw from the dose's sampling distribution, so each draw represents one measurement error; the bar averages the weighted residual noise variance over survey draws. The covariance assumption is the one used for the draws (correlation 0, with 0.5 and 1 as sensitivities). **ρ̂_res is held fixed in the ratio interval** (not redrawn). **If ρ̂_res ≤ 0 the correction is flagged as unidentified and no division is made.** This is a classical additive-error correction with no general guarantee about the direction of the remaining bias; the fixed grid ρ ∈ {1, 0.75, 0.5} is reported beside ρ̂_res.

**Mapping to the outcome window.** With use near zero in 2022, full pass-through of 2025 savings gives a first-look benchmark of **0.79/3 = 0.263 points a year per point of hours saved**.

**Dose-only check of the mapping (done).** RPS's published direct industry savings (2025 waves) correlate with the occupation-mapped dose at 0.89 across 18 sectors (0.95 employment-weighted), well above the 0.5 trigger for "the mapping weakly preserves cross-industry variation". The direct series still runs as a sensitivity dose.

**BTOS AI-use share (direction only).** Published survey-weighted shares, biweekly waves averaged to quarters, original question only (replaced on 17 November 2025; never spliced). Cross-sectional dose: the 2025Q1–Q3 mean, industry-only (subsector where published, sector otherwise; SD 5.884 points of adoption). BTOS is firm-weighted and no size-class tabulation exists, so we report its correlation with the SUSB 2022 share of employment in firms with 500+ workers (sector share 0.46 unweighted, 0.29 employment-weighted; line dose 0.47 and 0.32) and a gradient controlling for that share. Firm weighting understates exposure most where large firms dominate. BTOS never enters the scenario, and its dose can't be refreshed at look 2, because the original question ended.

# 4. Combined state × industry panel (main)

**Cells and outcome.** Private BEA industries for real GDP by state (57 leaf lines) in 50 states and DC, excluding farms, mining, real estate and government. A cell is dropped if any year of 2009–2025 (look 2: 2009–2026) is missing or suppressed; we report the cells and employment lost. Outcome: real value added per worker (BEA over QCEW employment); sensitivity with CES hours.

**Primary specification.**

```math
\Delta g_{rj} = \alpha_r + b\,D_{rj} + c\,\mathrm{EmpShock}_{rj,2019\text{–}21} + \textstyle\sum_{k=1}^{4} \gamma_k\,\mathrm{AIprod}_{k,j} + u_{rj},
```

with Δg the 2023–25 mean minus the 2014–19 mean of annual growth (2020–22 excluded), state effects, P18's pandemic employment shock, and dummies for the four AI-producing industries (computer and electronic products; publishing incl. software; data processing and hosting; computer systems design). Weights: 2019 employment. Companions with equal prominence: users only; between and within industries (cells at least 80% covered); the national per-hour and per-job results. The within-industry placebo (−3.96 per point at look 1) is printed beside the within-industry gradient.

**Inference.** Residuals correlate within states and, mainly, within two-digit sectors (18 clusters). For H₀: b = b₀: (1) regress y − b₀D̂ on the controls, keep Xγ̃ and ũ; (2) take the dose for the replication (D* = D̂ under the conditional default, or one common draw h*); (3) draw Webb six-point weights **once per sector**, shared across states (MacKinnon, Nielsen and Webb 2021); (4) y* = Xγ̃ + b₀D* + ũ·v*; (5) t* = (b̂* − b₀)/se*, with se* the square root of the two-way (state and sector) CV1 variance, or of max(V_state, V_sector) when that variance is not positive, computed the same way for the sample statistic; (6) symmetric p-value from **B = 9,999** replications, intervals by test inversion over a grid of b₀ (321 points over b̂ ± 8 SE plus 0), checked for grid-edge endpoints.

**What the simulation recorded (fallback map).** Product weights rejected a true null in 15.6–26.4% of draws at nominal 10% and failed the size rule; the one-way sector bootstrap rejected 7.8–9.9% and passed. At B = 9,999 the single-dose RPS test rejects 1.8% at look 1's 2% and 10.9% at look 2's 8%; 90% coverage is 90.0% and 87.5% (floor 85%). The CV1 fallback never fired; no endpoint reached a grid edge.

**Sector-bootstrap size under state staffing.** Within-industry dose variation can load state shocks onto the dose, so the size check is rerun on the selected map.

> **WCR size under state staffing (filled 2026-12-07 19:35 PT):** synthetic designs (1,000 reps, B = 499): sector WCR rejects 8.1–8.9% at nominal 10% and 1.5–2.1% at 2% (product weights 9.7–25.0%, analytic CV1 16.6–25.7%). Historical blocks (v1 panel, B = 499): 90% coverage of RPS 89.3% (look 1) and 88.0% (look 2) under the null, 87.4–90.2% at 0.2–0.4 per SD and full pass-through; null rejection at 10%: 10.7% (look 1), 12.0% (look 2). Passes the pre-set rule (≤ 1.5× nominal, ≥ 85% coverage): sector WCR is retained. B = 9,999 subset still running; recorded when done.

**Rule (pre-set).** The sector bootstrap is kept if, on the synthetic nulls, it rejects at most 1.5 times the nominal rate and its 90% intervals cover at least 85%. If it fails, the pre-set fallback order of the design simulation applies: the first method in that order that passes the same rule on the same synthetic designs is used. If none passes, direction labels are withheld for the combined panel, and intervals are printed with a note that their size is not controlled.

# 5. Quarterly post-period panel (main)

**Estimand.** Only quarters after ChatGPT; units whose adoption rose more are compared with units whose adoption rose less. This estimates the effect of within-period changes in adoption on the productivity level, not the 2022Q4 jump. **The label goes to the plain two-way fixed-effects distributed lag; its headline is β₀ + β₁**, the level effect one quarter after a permanent one-point rise, under homogeneous linear effects over two quarters.

```math
\ln y_{ut} = \alpha_u + \lambda_t + \beta_0\, D_{u,t} + \beta_1\, D_{u,t-1} + \varepsilon_{ut}, \qquad \text{headline } \beta_0+\beta_1 .
```

A passing lead check leaves contemporaneous state shocks and adoption responses to productivity unresolved, so the headline uses association language and states these assumptions beside any causal reading.

**Survey regime and the direction test.** Original-question BTOS quarters, 2023Q4–2025Q3. **One two-sided test of β₀ + β₁ = 0 at 10%, BTOS only.** RPS is descriptive. A new-question analysis follows once eight new-question quarters exist, never pooled. **State panel (primary):** 51 states; BEA quarterly real private GDP by state over CES private hours; 2019 hours weights; state clustering with t(50); WCR bootstrap check. **Sector panel (secondary):** about 18–20 sectors, sector-clustered WCR bootstrap.

**Robust estimator, descriptive, states only.** de Chaisemartin and D'Haultfœuille (2024), `did_multiplegt_dyn`. A state's first switch is the first quarter its BTOS share differs from its 2023Q4 value by more than 1.0 point; treatment is held at the 2023Q4 value until then; controls are states not yet switched by t + h and observed then; later switchers stay available as controls while eligible. An estimate is shown only where observed counts reach 20 switchers and 10 controls: **only the 2024Q3 cohort at horizon 0** (20 switchers, all upward; 14 controls), flagged as marginal.

**Hand check of that comparison (done, synthetic outcome).** Script `p18b_prefreeze_checks2.py` (output prefreeze_checks2.json) on 51 BTOS states with 2019 hours weights. Switchers: CA, CT, GA, ID, IL, IN, LA, MA, MD, MI, MO, MT, NY, OH, OR, SC, TN, VA, WA, WI; controls: AL, AR, AZ, CO, DE, FL, IA, KY, NC, NH, NJ, PA, SD, TX; weights 2019 state hours normalized within group. The numerator is Y(2024Q3) − Y(2024Q2), switchers minus controls; the denominator is the switchers' mean cumulative dose change D(2024Q3) − D(2023Q4) = 1.36 points. With a synthetic outcome Y = θ × held-until-switch path it recovers θ exactly (1.00); if outcomes respond to the observed path it recovers 0.25θ, because controls drift +0.59 points in that quarter. One of 20 switchers and 2 of 14 controls lack one of the two quarters. The printed cell states these dates (2024Q3 vs 2024Q2 outcome over the 2023Q4→2024Q3 dose change). **Rule:** at look 1, before the real outcome, the estimator is run on the same synthetic held-path outcome; if it doesn't return 1.00 (±0.01) on this sample, only the support counts are published. The fixed-effects test doesn't depend on this.

**Pre-trend (lead) gate, executable.** Leads of one and two quarters are estimated with their 90% intervals and joint Wald ellipse (printed, not gating). The gate uses **point estimates only**, as in the simulation: with lead coefficients ℓ̂₁, ℓ̂₂ per point of adoption and the published within-period SD of 0.99 points,

```math
\text{pass} \iff \bigl|(\hat\ell_1 + \hat\ell_2)\times 0.99\bigr| \le 0.18 \quad (\%\ \text{per SD}).
```

Example: ℓ̂₁ = 0.10 and ℓ̂₂ = 0.06 give |0.16 × 0.99| = 0.158, pass; ℓ̂₁ = 0.15 and ℓ̂₂ = 0.07 give 0.218, fail. The printed interval for the sum uses Var(ℓ̂₁) + Var(ℓ̂₂) + 2Cov(ℓ̂₁, ℓ̂₂). Passing is limited evidence, since leads also pick up feedback.

# 6. Secondary modules

**National industries: per hour, per job, hours per job.** About 62 private BEA industries; real value added over BLS annual hours by detailed industry. With one output numerator,

```math
\Delta g^{Y/H}_j = \Delta g^{Y/N}_j - \Delta g^{H/N}_j ,
```

growth in output per hour equals growth per job minus growth in hours per job, estimated on the same sample. The identity can't show that AI shortened the workweek. Sector-clustered WCR bootstrap; robustness on KLEMS, unweighted, excluding manufacturing, users only. BLS detailed-industry hours miss construction, most services and finance, covering about 45% of matched employment. **Historical-trend check:** fixed 2025 BTOS sector share × year, 2010–2022, descriptive. **States alone:** BLS state productivity on BTOS state use; HC3 and a nine-division wild bootstrap. **Growth accounting:** CD^AI = Σ_{j∈AI} s_j(Δln K_j − Δln H), 2023–25 minus 2014–19, an upper bound on AI-specific capital deepening under stated conditions. **Aggregate series:** descriptive only.

# 7. Headline outputs and the national scenario

**Headline.** The RPS gradient b̂, per point and per SD, with its 90% interval and magnitude flags, **beside the trend-adjusted gradient b̂ − b̂(placebo)** (Section 8), the users-only and between/within companions, and the national per-hour and per-job gradients. Text states the pass-through multiple (upper endpoint over 0.263 at look 1). The missing intercept applies throughout: a uniform gain or spillovers to low-use units are invisible to every gradient.

**Reconciliation to P18 (shown once, before any ratio).** (1) Matched per-job acceleration, panel cells, 2019 employment weights; (2) **minus** the hours-per-job acceleration from the national-industries identity, aggregated to the matched lines with 2019 national-industry hours weights (e.g., +1.0 per job and +0.2 in hours per job give +0.8 per hour); lines without BLS hours carry the matched average and the gap goes to the residual; (3) coverage: excluded industries and the nonfarm business boundary; (4) baseline and dating; (5) aggregation: value-added weights, reallocation, chained-volume nonadditivity; (6) **residual** = P18's +1.4 minus steps 1–5. Each step is printed with its sign; P18's shift is held fixed.

**The national scenario (labeled, never the headline).**

```math
\begin{gathered}\mathrm{Share} = \frac{(\beta/\rho_{\mathrm{res}})\,\bar D}{\Delta G},\qquad \beta \in \{\hat b,\ \hat b - \hat b_{\mathrm{placebo}}\},\\ (\bar D, \Delta G) \in \{(\bar D_{\mathrm{matched}}, \text{matched target}),\ (\bar D_{\mathrm{hrs}} = 1.54,\ 1.4)\},\qquad \rho_{\mathrm{res}} \in \{1, 0.75, 0.5, \hat\rho_{\mathrm{res}}\}.\end{gathered}
```

One row per β (raw and trend-adjusted), one column per mean–target pair, each with the 90% upper end. Assumptions: linear response; dose independent of non-AI growth shocks given controls (for the trend-adjusted row: persistence of the historical acceleration gradient); zero effect at zero dose; no spillovers; transport to the whole private economy. Residual confounding: shares with β shifted by ±0.13 and ±0.26, and the shift that moves the point share to zero. β and D̄ come from the same bootstrap replications; ΔG and ρ̂_res are fixed. Reading labels for the upper end (ρ = 1): below 50% "the dose-proportional channel can't explain most of the shift"; 50–100% "can't explain all of it"; above 100% "no informative limit".

**If the matched denominator is zero or negative.** No share is printed for that column and none of the reading labels is used. The column prints instead the implied dose-proportional contribution β·D̄ in points a year with its 90% interval, beside the observed matched acceleration, under the heading "share not defined: observed matched acceleration ≤ 0". The 1.4 column is unaffected.

**What the simulated upper end means.** Under the simulated null the mean conditional upper endpoint is 1.81 per point; with the hours-weighted mean 1.54 that is about 2.8 points a year, roughly twice P18's 1.4 (199%). It is a design expectation, not an observed share.

**Explanatory power.** Partial R² beside every coefficient; leave-one-sector-out and leave-one-state-out RMSE; a reduction under 1% is "below the pre-set threshold for out-of-sample explanatory power". At full pass-through the expected partial R² is about 0.07%.

# 8. Labels, gates, error rates and power

**Two kinds of statement.** *Magnitudes* use nominal 90% intervals at every look. *Direction labels* carry the error control: the combined panel's two-sided 10% budget is split 2% to look 1 and 8% to look 2, with Holm over the two doses within a look; the quarterly panel has one BTOS test at 10%.

| Label | Kind | Rule |
|---|---|---|
| Positive / Negative / Undetermined | Direction, per dose | Holm-adjusted two-sided test at the look's level (quarterly: single test at 10%) |
| Supportive association | Direction, module | Positive for at least one dose, the other not Negative, every governing placebo passes |
| Positive, pre-trend concern | Direction, module | Positive, other not Negative, a governing placebo fails |
| Large positive (negative) effect ruled out | Magnitude | Upper endpoint below +1.0 per SD (lower above −1.0 per SD) |
| Positive (negative) effects beyond reported savings ruled out | Magnitude | Upper endpoint below the benchmark (lower above minus it) |

**Which placebo governs.** The governing placebos are those of each dose labeled Positive, on the **selected (state) map**. Each has two versions, and **both must pass at the look where it governs**: the *pre-freeze* version (2009–19 mask, simulation specification) and the *final-sample* version (balanced mask through the look's last year, full specification with EmpShock). The gate is the look's benchmark: RPS ±0.263 per point at look 1 and ±0.198 at look 2. BTOS uses the same standardized tolerance, **recomputed by formula** as 0.263 × SD(RPS) / SD(BTOS) at look 1 and 0.198 × SD(RPS, look 2) / SD(BTOS) at look 2. At look 2 the pre-freeze RPS version is recomputed on the full-year 2026 dose, still on 2010–19 outcomes, and replaces the February–August proxy value; the BTOS pre-freeze value can't change, so the BTOS route stays closed at look 2 whatever its final-sample version shows. Fallback-map placebos are printed and never govern.

| Dose, look | Map | Sample (mask) | Dose SD | Gate | Pre-freeze placebo | Final-sample placebo | Supportive eligible |
|---|---|---|---|---|---|---|---|
| RPS, look 1 | State | 2009–19; final 2009–25 | 0.443 | ±0.263 | +0.224, pass (fallback +0.345, fail) | Computed at look 1 | **Yes, if final passes** |
| BTOS, look 1 | Industry | same | 5.884 | ±0.0198 (0.263 × 0.443 / 5.884) | +0.0703, fail | Computed, printed | No |
| RPS, look 2 | State | 2009–19; final 2009–26 | 0.519 (proxy) | ±0.198 | Proxy +0.180, pass; full-year 2026 governs | Computed at look 2 | Yes, if both full-year versions pass |
| BTOS, look 2 | Industry | same | 5.884 | ±0.0175 (0.198 × 0.519 / 5.884) | +0.0703, fail | Computed, printed | No |
| Quarterly BTOS (one look) | States | 2023Q4–2025Q3 | 0.99 (rise) | Sum of leads ±0.18% per SD | Not applicable | Lead gate at look 1 | Yes, if the lead gate passes |

So at look 1 the observed column of the truth table is "RPS passes, BTOS fails", pending the final-sample RPS placebo:

| Direction, RPS / BTOS | Both gates pass | RPS fails, BTOS passes | **RPS passes, BTOS fails (observed pre-freeze)** | Both fail |
|---|---|---|---|---|
| Pos. / Pos. | Supportive | Pre-trend concern | **Pre-trend concern** | Pre-trend concern |
| Pos. / Undet. | Supportive | Pre-trend concern | **Supportive** | Pre-trend concern |
| Undet. / Pos. | Supportive | Supportive | **Pre-trend concern** | Pre-trend concern |
| Undet. / Undet. | Undetermined | Undetermined | **Undetermined** | Undetermined |
| Any Negative with a Positive | No module label | Same | **Same** | Same |
| Negative, no Positive | Negative printed, no module label | Same | **Same** | Same |

If the final-sample RPS placebo fails, the "Both fail" column applies. A Supportive label reached through the RPS route is printed with the fragility statement of Section 1 and the within-industry placebo beside it.

**Trend-adjusted and bounded-drift sensitivity (descriptive).** The placebo is a difference in growth gradients between two windows; subtracting it assumes that this difference recurs in the modern acceleration absent AI. A constant pre-existing dose–growth gradient would already cancel in the acceleration. **M = 0 is therefore described as persistence of the historical acceleration gradient.** M on the fixed grid {0, 0.13, 0.26} widens the interval of b − b(placebo) by ±M. The primary and placebo slopes come from common bootstrap draws with identical dose construction, sample and specification; their covariance is printed. On pre-2020 data, the bootstrap covariance between the placebo and the pre-2020 part of the primary (minus the 2014–19 mean growth gradient) is −0.021 per point² (correlation −0.50): if post-2022 residuals are independent of pre-2020 ones, a positive placebo goes with a lower primary, not a higher one. **Persistence sensitivity:** the 12 historical slopes (0.10–0.61 per point, bootstrap SDs 0.20–0.36) are printed with their 14 × 14 joint covariance (with the placebo and the primary's pre-2020 part) from common replications (B = 9,999); pairwise correlations reach 0.93, so they carry far less information than 12 independent slopes. They were computed on the fallback dose and are recomputed on the selected map by the same script at look 1.

**Simulated error rates and magnitudes (combined panel, all cells, fallback map; percent of draws).** Seed 20261207; R = 1,000 under the null and 500 per alternative; B = 499 unless noted. The reliability-0.5 column now uses the corrected noise routine. The v2 routine calibrated noise on the unweighted, unpartialled cell SD and realized reliability 0.41 (look 1) and 0.44 (look 2) in the estimation metric; the fix calibrates it in the 2019-employment-weighted, partialled metric (realized 0.50 and 0.50; reliability-1 rows bit-identical). Cells marked † come from the v2 routine and weren't rerun.

| Quantity | Null | Full pass-through | Twice that | 0.4 per SD | 0.4 per SD, rel. 0.5 |
|---|---|---|---|---|---|
| RPS Positive (Holm), look 1 / look 2 | 0.4 / 3.6 | 0.6 / 4.6 | 2.4 / 8.6 | 2.2 / 11.4 | 2.8 / 6.4 |
| BTOS Positive (Holm), look 1 | 0.2 | 0.6 | 1.0 | 1.2 | 1.2 |
| Upper below 0.263, look 1 | 9.8 | 5.0 | 1.6 | 1.0 | 3.2 |
| Upper below 0.198, look 2 | 11.8 | 7.0 | 4.2 | 2.0 | 1.8† |
| Upper < +1.0 per SD, look 1 | 69 | 61 | 53 | 40 | 49† |
| Mean upper, multiples of benchmark, look 1 | 6.9 | 7.8 | 8.9 | 10.2 | 8.8† |
| Positive, pre-trend concern at look 1, fallback placebos | 0.6 | 1.2 | 3.4 | 3.2 | 3.4† |
| Any false direction label, 4 tests (null: any rejection; else any Negative) | 10.8 | 3.8 | 0.8 | 0.4 | 0.4† |

At B = 9,999 the any-rejection count under the global null is **92 of 1,000** (9.2%; per test 5, 5, 63 and 35), and P(upper < 0.198) at look 2 is **12.7%** under the null and 6.0% at full pass-through. Coverage under the null is 90.1% and 87.5%; the look-1 and look-2 estimates correlate at 0.65. With the corrected reliability-0.5 routine the estimate averages 0.44–0.49 of the true effect, matching ρ. The state-map rerun (sim_v4_state) will be attached to the freeze record when complete and doesn't change any rule. Under the state map the RPS placebo passes, so the rate of Supportive at look 1 is no longer zero by construction; it is read from that rerun.

**Quarterly state panel (BTOS, one test at 10%).** Null rejection 6.3%, coverage 93.7%, false Supportive 1.7%. At 0.18% per SD of the rise: Positive 30.2%, Supportive 20.7%; at 0.36%: Positive 72.5%, Supportive 54.1%. With reliability 0.5: Positive 22.0% and 53.4%, Supportive 16.5% and 40.5%, coverage of the true effect 79.8% and 60.5%. Intervals describe the association with measured adoption unless a measurement model supports inference on the latent effect.

# 9. Look-1 sanity checks

These run on the final look-1 sample **before any result is interpreted**. Each has a pre-set pass condition, and every failure is reported in the note with its value. **No sanity result changes the specification**, the gates or the labels.

| Check | Pass condition |
|---|---|
| Cell count and weights vs the design | Cells in the final 2009–25 mask within 5% of the design's 2,508, and employment lost at most 3% (design: 1.2%); state and sector 2019-employment totals printed against the design |
| Matched aggregate acceleration | Matched-sample per-job acceleration, 2014–19 to 2023–25, within ±1.0 point a year of P18's +1.4 (that is, 0.4–2.4); outside it, the reconciliation steps are printed first |
| Dose coverage | Share of 2019 employment with a dose 100%; share in cells at least 80% covered at least 95% (design: 99.1%) |
| Blind loading | Loader log shows no row after 2022 read before the freeze-commit marker existed |
| Bootstrap | No interval endpoint at a grid edge; CV1 fallback in at most 1% of replications (design: 0.00%) |
| Reproducibility | Point estimates identical under seeds 20261207 and 20261208; bootstrap p-values within 0.6 pp |
| Controls | EmpShock and producer-dummy coefficients have the same sign as in the 2010–19 fits or lie within 2 SE of zero, and are at most three times their 2010–19 size |

# 10. Freeze

The design specification is this document. The feasibility freeze is recorded in **p18b_freeze_record_2026-12-07.md**: code commits, input files with SHA-256, seeds, mask, staffing map, simulations run, and an explicit statement that no post-2019 productivity outcome was opened. The sector-bootstrap size result under state staffing (Section 4) is filled in from the running simulation before the freeze-commit marker is written; until then the blind loader drops every outcome row after 2022. Quantities that need future data (final-sample placebos, the look-2 full-year dose and placebo, matched means on the final sample) are rules to be executed, not values. Failed gates stay reported; realized bounds are published whatever their pattern.

**Supplementary 6-3-3 calibration (no rule changes).** On 2001–2019 with a 6-year baseline, 3-year gap and 3-year post window, the look-1 SE is 1.19 per point (0.80 in the primary) and coverage is 91.0% and 90.7%; short blocks on the same 2,344 cells give SE 0.78 and coverage 89.7% and 88.6%. Calendar era, gap and baseline length change together, so this shows sensitivity to the calibration without isolating block overlap as the cause. The original primary calibration is retained.

# 11. Timing and the pre-set looks

**Look 1: a short bounds note** on annual 2023–25 data, every rule above unchanged; a secondary version extends to 2026Q2 with quarterly data (preliminary, no label). Message: **too early to detect at the cross-section; here is what each future year buys.** It reports realized bounds and flags beside the expected values in Section 8 and what look 2 adds (SE per point 0.80 → 0.59; expected upper endpoint 1.81 → 1.35 per point). **Look 2** (2026 annual BEA data, expected September 2027) extends outcomes to 2026 and refreshes the RPS dose to the 2026 annual average, once, with no other change.

| Constant | Look 1 | Look 2 |
|---|---|---|
| Growth window | 2023–25 vs 2014–19 | 2023–26 vs 2014–19 |
| RPS dose | 2025 annual average, state map | 2026 annual average, state map |
| Benchmark | 0.79/3 = 0.263 per point | 0.79/4 = 0.198 per point |
| Placebo gates, RPS / BTOS | ±0.263 / ±0.0198 (pre-freeze +0.224 pass / +0.070 fail) | ±0.198 / ±0.0175 (BTOS route closed) |
| Scenario numerator | β × D̄₂₀₂₅ (matched; hours-weighted 1.54) | β × D̄₂₀₂₆ |
| Denominator | Matched target 2023–25; 1.4 | Matched target 2023–26; P18's shift through 2026 |
| Direction level | 2% (Holm) | 8% (Holm) |

The quarterly panel has one look. Both annual looks are reported in full, including an undetermined first look.

# 12. Anthropic Economic Index: secondary cross-check with disclosure

AEI task-level usage shares, mapped with the same 2019 OEWS weights, replace the dose in the combined panel and national industries. It measures one provider's assistant, overweights software work and starts in 2025. **Conflict of interest:** the AEI is published by Anthropic, and this analysis is designed, coded and drafted with Claude, an Anthropic model; the paper says so in the main text [author to add any further relationship or none]. AEI estimates appear in one separately labeled table only, never in the abstract, headline or a label.

# 13. Variables and data

| Variable | Definition | Source | Level |
|---|---|---|---|
| Δg | VA per worker growth, 2023–25 (look 2: 2023–26) minus 2014–19 mean | BEA state GDP by industry; QCEW | State × industry |
| Per hour, per job, hours per job | National decomposition | BEA; BLS detailed-industry hours; KLEMS | Industry |
| ln y (quarterly) | Real private GDP over CES private hours | BEA quarterly state GDP; CES | State × quarter |
| D^RPS | Annual-average hours saved, OEWS-weighted | St. Louis Fed RPS; OEWS May 2019 state × industry | Cell; industry |
| D^BTOS | AI-use share, original question | Census BTOS | Sector; state; quarter |
| Large-firm share; E; AEI | 500+ employment share; Eloundou β; AEI usage | SUSB 2022; Eloundou et al. 2024; Anthropic | Sector; industry |
| EmpShock; AIprod_k | Log employment change 2019–21; four producer dummies | QCEW; Section 4 | Cell; industry |
| K_j, s_j | AI-related capital services, income share | BLS; BEA fixed assets; Census C30 | Sector |

**Held (checksums in the freeze record):** BEA annual and quarterly state GDP by industry, QCEW annual 2001–2025 (the 2019–2025 pull unopened), CES state, BTOS tables, RPS workbook, OEWS May 2019 national and state × industry, BLS detailed-industry productivity. **To obtain (needs author OK):** BEA national GDP by industry; BLS state productivity; KLEMS; BEA fixed assets; RPS joint draws or replicate weights; C30; AEI and Eloundou scores. Plain HTTP clients, no browser spoofing; each source a single dated vintage.

# 14. Prior work, and where we expect to agree or differ

- **Brynjolfsson, Li and Raymond (2025, *QJE*):** a 15% average increase in issues resolved per hour with an AI assistant in a call center. A null here would differ from naive aggregation of such firm-level gains; given the design's low power, it wouldn't by itself say why.
- **Acemoglu, Autor, Hazell and Restrepo (2022, *JOLE*):** firm-level AI hiring effects without detectable industry effects in 2010–18; our prior for a null.
- **Humlum and Vestergaard (2025, NBER WP 33777):** wide chatbot adoption, modest savings, near-zero earnings and hours effects; we expect to agree.
- **Babina, Fedyk, He and Hodson (2024, *JFE*):** AI-investing firms grew through product innovation without sales-per-worker gains.
- **Bick, Blandin and Deming (2024 WP; 2026, *Management Science*):** the RPS savings behind the benchmark and dose. **Bonney et al. (2024, NBER WP 32319):** low, concentrated firm AI use in BTOS. **Eloundou, Manning, Mishkin and Rock (2024, *Science*):** exposure as potential. **Brynjolfsson, Rock and Syverson (2021, *AEJ: Macro*):** a J-curve would bias gradients down.
- **Methods:** Cameron, Gelbach and Miller (2011); MacKinnon, Nielsen and Webb (2021, 2023); Adão, Kolesár and Morales (2019); de Chaisemartin and D'Haultfœuille (2024, *REStat*); Rambachan and Roth (2023, *REStud*).

# 15. Limits and decisions

**Limits.** Three (then four) post years; a pandemic beside the baseline; predicted rather than observed cell savings; a small within-industry dose component that drives the RPS placebo pass; firm-weighted adoption; self-reported savings; pre-2020 differential trends of full-pass-through size in the historical data; reverse causality; the missing intercept. Real power needs firm-level data.

**Decided by the author (7 December 2026).** The selected staffing map (state × industry) governs; the fallback results stay disclosed. The BTOS tolerance is recomputed by formula (0.263 × RPS SD / BTOS SD). The 6-3-3 blocks are a supplementary calibration. The trend-adjusted gradient appears beside the raw one in the abstract and scenario table. No further review rounds. Earlier decisions stand (BTOS-only quarterly test, fixed-effects label, sector bootstrap subject to the Section 4 rule, bounds-note format, look-2 rules).

**Open before the freeze-commit marker:** the sector-bootstrap size result under state staffing (Section 4). **Open after:** RPS joint draws (else the conditional default).
