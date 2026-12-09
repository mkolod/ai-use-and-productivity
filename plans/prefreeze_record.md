# P18b pre-freeze record

Worktree ~/ai-labor-wt-p18b, branch p18b-sim. No productivity outcome after 2019 was read. Outputs in papers/p18b_ai_use_productivity/analysis/prefreeze/ and sim_v3_relfix/.

## 1. Combined-panel reliability-0.5 rows (bug: yes)

Realized reliability of the v2 routine in the estimation metric (2019-employment-weighted, partialled on state effects and AI-producer dummies; R = 2,000 dose draws):

| Dose | Target | Realized, squared correlation | Var(T)/Var(D) (not a reliability: v2 shrank T by √ρ) |
|---|---|---|---|
| Look 1 (2025), all cells | 0.50 | 0.41 | 0.85 |
| Look 2 (2026), all cells | 0.50 | 0.44 | 0.93 |
| Look 1, users only | 0.50 | 0.41 | 0.85 |
| Look 2, users only | 0.50 | 0.44 | 0.93 |

Fix: D = T + c·z_line with c² = (1−ρ)/ρ · SS(MT)/SS(Mz) in the estimation metric (same z draw, so the ρ = 1 rows are bit-identical: verified). Rerun of scenarios 4–6, v1 panel, R = 500, B = 499, seed 20261207 (spark-7960, 312 s):

| Run | Scenario | Realized rel. L1 / L2 | RPS Positive L1 / L2 (%) | BTOS Positive L1 / L2 (%) | Est./true L1 / L2 | Coverage of true L1 / L2 (%) | P(upper < 0.263) L1 / L2 (%) |
|---|---|---|---|---|---|---|---|
| v2 | 0.2/SD ρ=0.5 | 0.41 / 0.44 | 1.2 / 3.6 | 0.4 / 4.4 | 0.47 / 0.53 | 88.6 / 90.6 | 5.6 / 4.4 |
| fixed | 0.2/SD ρ=0.5 | 0.50 / 0.49 | 1.2 / 3.8 | 0.4 / 4.6 | 0.44 / 0.45 | 87.6 / 90.2 | 6.0 / 5.6 |
| v2 | 0.4/SD ρ=0.5 | 0.41 / 0.44 | 2.2 / 7.0 | 1.2 / 7.8 | 0.55 / 0.59 | 86.6 / 87.2 | 3.2 / 2.0 |
| fixed | 0.4/SD ρ=0.5 | 0.50 / 0.50 | 2.8 / 6.4 | 1.2 / 8.0 | 0.49 / 0.48 | 83.0 / 85.0 | 3.2 / 2.4 |

Note: same mechanism as the quarterly bug (calibration on the unweighted, unpartialled cell SD) but milder (0.41–0.44, not 0.25); conclusions unchanged, the attenuation now matches ρ (est./true ≈ 0.45–0.49).

## 2. National hours-weighted mean RPS dose

| Weighting (2,508 matched cells) | Look-1 dose (2025) | Look-2 dose (2026) |
|---|---|---|
| 2019 employment (reference) | 1.545 | 1.768 |
| Employment × state 2019 CES private avg. weekly hours | 1.544 | 1.767 |
| Employment × BLS 2019 hours per job of the line (45% of employment covered; rest at the mean) | 1.545 | 1.768 |
| National RPS mean, all workers (planning value) | 1.80 | 2.11 |

Note: hours weighting moves the matched mean by < 0.001; the hours-weighted mean is 1.54, so the 1.80 planning value should be replaced by 1.54 for the per-hour scenario (the 0.26 gap is coverage and mapping, not hours). BLS detailed-industry hours miss construction, most services and finance; a full-coverage version needs hours for those lines.

## 3. Bootstrap covariance of the 12 historical slopes and the placebo

Wild bootstrap, B = 9,999, seed 20261207+18: restricted (b = 0) residuals of the annual 2010–19 growths, product Webb weights (sector × state) common across years; all statistics from the same draws. Point estimates reproduce historical_blocks.csv. SDs (√diag) and correlations with the placebo and with the pre-2020 part of the primary (−mean growth 2014–19 on the look-1 dose):

| Slope (start, gap, look) | Estimate | Bootstrap SD | Corr. with placebo | Corr. with primary pre-2020 part |
|---|---|---|---|---|
| 2010 g2 L1 | 0.321 | 0.271 | 0.87 | −0.49 |
| 2010 g2 L2 | 0.358 | 0.202 | 0.69 | −0.57 |
| 2010 g1 L1 | 0.182 | 0.285 | 0.87 | −0.50 |
| 2010 g1 L2 | 0.335 | 0.213 | 0.66 | −0.59 |
| 2011 g1 L1 | 0.607 | 0.288 | 0.63 | −0.33 |
| 2011 g1 L2 | 0.389 | 0.223 | 0.55 | −0.38 |
| 2010 g0 L1 | 0.366 | 0.358 | 0.58 | −0.33 |
| 2010 g0 L2 | 0.217 | 0.234 | 0.47 | −0.48 |
| 2011 g0 L1 | 0.469 | 0.257 | 0.75 | −0.41 |
| 2011 g0 L2 | 0.366 | 0.223 | 0.55 | −0.42 |
| 2012 g0 L1 | 0.222 | 0.324 | 0.39 | −0.12 |
| 2012 g0 L2 | 0.098 | 0.235 | 0.33 | −0.17 |
| Placebo 2015–19 vs 2010–14 | 0.345 | 0.236 | 1 | −0.50 |
| Primary, pre-2020 part | −0.808 | 0.177 | −0.50 | 1 |

Cov(placebo, primary pre-2020 part) = −0.0209 (corr −0.50). Full 14×14 covariance and correlation: prefreeze/block_slope_cov.csv, block_slope_corr.csv. Note: the primary's post-window part (2023–25) needs post-2019 outcomes; if its residuals are independent of pre-2020 residuals, Cov(primary, placebo) = −0.021 per point², i.e. a placebo failure in the positive direction pulls the primary down, not up. The 12 slopes are strongly dependent (pairwise 0.0–0.93), so they carry far less than 12 slopes' information.

## 4. dCDH horizon-0 synthetic-outcome check, 2024Q3 cohort

Command: `PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_prefreeze_checks2.py papers/p18b_ai_use_productivity/analysis/prefreeze` (prefreeze_checks2.json). Sample: 51 BTOS states with 2019 hours weights; switch = first quarter with |share − 2023Q4 share| > 1.0 point. p18b_sim has no dCDH estimator (it only counts support), so this is a hand-built check of the comparison, not of a routine.

| Item | Value |
|---|---|
| Switchers (first switch 2024Q3), all upward | 20: CA, CT, GA, ID, IL, IN, LA, MA, MD, MI, MO, MT, NY, OH, OR, SC, TN, VA, WA, WI |
| Controls (not switched through 2024Q3, observed 2024Q3) | 14: AL, AR, AZ, CO, DE, FL, IA, KY, NC, NH, NJ, PA, SD, TX |
| Weights | 2019 state hours, normalized within group (largest: CA 0.21, NY 0.11; TX 0.26, FL 0.18) |
| Numerator | Y(2024Q3) − Y(2024Q2), switchers minus controls |
| Denominator | switchers' mean D(2024Q3) − D(2023Q4) = 1.36 points |
| Recovered θ, Y = θ × held-until-switch path | 1.00 (exact) |
| Recovered θ, Y = θ × observed path | 0.25 (controls drift +0.59 points in the quarter; 19 of 20 switchers and 12 of 14 controls have both quarters) |

Note: the comparison recovers θ only if outcomes respond to the held path; if they respond to the observed dose, the one-quarter numerator over the cumulative denominator recovers a quarter of θ here.

## 5. From saved B = 9,999 draws (combined v1, all cells)

| Statistic | Value |
|---|---|
| P(upper < 0.198) at look 2, global null (R = 1,000) | 12.7% (127) |
| P(upper < 0.198) at look 2, full pass-through f = 1 (R = 500) | 6.0% (30) |
| Any rejection among the four tests (RPS, BTOS × looks 1, 2; Holm 2% / 8%), global null | 92 of 1,000 (9.2%); per test 5, 5, 63, 35 |
| Same, f = 1 | 45 of 500 |

Note: no interval endpoint at a grid edge.

## 6. Quarterly lead gate

Table 1 used the **point estimate**: pass if |lead 1 + lead 2| ≤ 0.18% per published SD of the rise (per observed SD as a second column); no bound or interval enters the gate.

## 7. Mapping and large-firm correlations (held data only)

| Correlation (18 sectors) | Unweighted | 2019-employment-weighted |
|---|---|---|
| RPS direct industry savings (2025 waves) vs occupation-mapped dose | 0.89 | 0.95 |
| BTOS sector share (2025Q1–Q3) vs SUSB 2022 share of employment in firms 500+ | 0.46 | 0.29 |
| BTOS line dose (cell mean by sector) vs same | 0.47 | 0.32 |

Note: the mapping tracks the direct series closely; BTOS rises moderately with large-firm share, so firm weighting understates exposure most where large firms dominate (sector table: prefreeze/sector_checks.csv).

## 8. State × industry staffing (OEWS May 2019 research file, arrived 7 December)

File data/raw/p18b/oews/oes_research_2019_allsectors.xlsx, sheet state_industry_M2019, sha256 0fb9a57e…0d10 (verified in the loader). Rule as frozen: published major-group mass of the line's codes over their total; suppressed mass filled with the national industry mix; a suppressed code total gives covered 0 (national mix); cells < 80% covered leave only the within-industry regression. Fallback results stay on record in sim_v2/ and above; `--staffing national` reproduces them (real placebos bit-identical, checked).

| Dose quantity | Fallback (national staffing) | State staffing |
|---|---|---|
| SD across lines, look 1 / look 2 (standardization) | 0.442 / 0.517 | 0.443 / 0.519 |
| SD across cells, look 1 (2019 employment) | 0.442 | 0.448 |
| Within-industry SD, look 1 / look 2 (state + line effects, covered ≥ 80%) | 0 | 0.065 / 0.074 |
| Mean, look 1 (2019 employment) | 1.545 | 1.545 |
| Covered mass, employment-weighted; cells ≥ 80% (share of employment) | — | 0.990; 2,316 of 2,508 (99.1%) |
| Cells with covered 0 | — | 52 |

Real placebos (2015–19 vs 2010–14, primary specification), gates unchanged:

| Placebo | Fallback | State staffing | Gate | State: pass? |
|---|---|---|---|---|
| RPS look-1 dose, per point | +0.345 | +0.224 | ±0.263 | yes |
| RPS look-2 dose, per point | +0.278 | +0.180 | ±0.198 | yes |
| BTOS, per point of adoption | +0.0703 | +0.0703 | ±0.0198 (= 0.263 × 0.443 / 5.884) | no |
| BTOS look-2 gate | | | ±0.0175 (= 0.198 × 0.519 / 5.884) | no |
| Within-industry RPS placebo, look 1 / look 2 (descriptive) | — | −3.96 / −3.13 per point | — | — |

Note: the RPS placebo now passes, but the change comes from a small within-industry component (SD 0.065) whose own 2010–19 slope is large and negative (−3.96 per point); the pass is fragile to the staffing details and should be read with the within-industry placebo beside it. BTOS still fails, so a BTOS Positive can't be Supportive.

Simulation rerun under state staffing (nohup; spark-5856 core 4 + spark-7960 cores 0–3, nice 19): combined v1 scenarios 0–6 at B = 499, null at B = 9,999 (R = 1,000) and f = 1 at B = 9,999 (R = 500), 6-3-3 and v1c panels, synthetic sector-WCR size check; the quarterly panel does not use the staffing file and is carried over. Outputs: sim_v4_state/ (DONE, then REPORT_DONE with tables_v4_state.md and synthetic_summary.md). Results: pending at the time of writing.

## 9. Downloads (blind)

| Item | Status |
|---|---|
| QCEW annual single files 2019–2025 | downloaded 7 Dec to data/raw/p18b/qcew_annual_post/2026-12-07/ (SHA256SUMS + provenance.jsonl); unopened; the simulation keeps reading the held 2019 vintage |
| BLS detailed-industry labor productivity (manual, released 2026-09-24) | held, sha256 9c121392…7dd verified; loader `bls_industry` (MachineReadable, All workers; hours, employment, output, productivity) |
| Blind loader | rows from 2023 on are dropped at read time until papers/p18b_ai_use_productivity/FREEZE_COMMIT holds a commit hash; tests extended (14 pass) |
