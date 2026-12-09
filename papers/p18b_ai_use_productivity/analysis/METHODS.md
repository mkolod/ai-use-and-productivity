# P18b methods, mapped to code and tests

Plain-English description of every component behind the P18b paper (`../paper/p18b_paper.md`, draft v2), with the module that implements it, the test or check that guards it, and its status: **planned** (blinded analysis plan v1.6, committed 4c491d94 at 2026-12-08T03:27:42Z, marker `../FREEZE_COMMIT` 03:28:08Z; frozen before our code loaded post-2022 outcomes but after public 2023–25 aggregates and industry analyses existed, so the paper calls it a blinded plan, not a pre-registration), **look-2 registered** (protocol v4.3, tag `p18b-look2-prereg-v4.3`, 2026-12-08T20:00Z), or **exploratory** (specified in a dated, committed note after the look-1 results were seen; decides nothing). Paths are relative to this directory unless they start with `src/` or `tests/` (repo root).

## 1. Data and blind loading

| Component | What it does | Code | Guard |
|---|---|---|---|
| Blind loader | Drops every outcome row after 2022 at read time until `FREEZE_COMMIT` holds a 40-hex hash; BEA year columns after the cutoff are never parsed | `src/ailabor/analysis/p18b_load.py` (`frozen`, `_blind`, `sagdp_real`, `sqgdp_real_private`, `qcew_state_private`, `ces_state`, `bls_industry`) | `tests/unit/test_p18b_blind.py` (18 tests, incl. marker handling and the NAICS 2022 code map) |
| Cells and mask | 57 BEA private lines × 51 states; primary mask: BEA published 2009–22 and QCEW disclosed 2009–19 (2,508 cells); look 1 extends the mask to 2025 (2,350 cells) | `p18b_load.cells`; `p18b_look1.py` (`final_setup`) | sanity check "cell count and weights" (`look1_2026-12-07_rerun/sanity.json`) |
| NAICS 2022 fix | QCEW 513 → line 46, 516 → line 48 from 2022 (bug found after the freeze; frozen spec rerun unchanged) | `p18b_load._qcew_read` | `test_qcew_naics2022_codes_*` |
| RPS dose | 2025 four-wave equal-weight mean of hours saved by 22 SOC groups, non-users as zero, through May 2019 OEWS state × industry staffing (suppressed mass filled with the national industry mix) | `p18b_load.rps_dose_occ`, `oews_state_staffing`, `rps_dose_lines` | `test_state_staffing_shares_sum_to_one`; freeze record (dose SD 0.443, mean 1.545) |
| BTOS dose | Census BTOS share of firms using AI, original question, 2025Q1–Q3, subsector or sector | `p18b_load.btos_dose_lines`, `btos_quarterly` | freeze record (SD 5.884) |

## 2. Planned cross-section (plan v1.6 §§2–4, 7–9)

| Component | What it does | Code | Guard / output |
|---|---|---|---|
| Acceleration | 100·Δln(real VA per job), 2023–25 mean minus 2014–19 mean | `p18b_look1.growth` | `look1_2026-12-07_rerun/results.json` |
| Equation | WLS of acceleration on dose, state FE, 2019–21 employment shock, four producer dummies; 2019 employment weights | `p18b_look1.look1`, `wls_coefs` | `tables.md` |
| Inference | Wild cluster restricted bootstrap, Webb weights by 18 sectors, two-way CV1, B = 9,999, seed 20261207; intervals by test inversion (±12 SE, 0.05-SE grid); CV1 fallback when the two-way variance is not positive | `p18b_look1.wcr`, `sector_draws`; simulation code `src/ailabor/analysis/p18b_sim.py` (`_wcr`, `webb`) | size validated in `sim_v4_state/` (2.9% at nominal 2%; 90% coverage 88.1%); fallback rates in `v2_inference_2026-12-08/cs.json` |
| Labels and flags | Positive/Negative/Undetermined at 2% (Holm across doses); magnitude flags from the 90% interval against ±1 pt/yr per SD and the ±0.263 benchmark | `p18b_look1.direction`, `flags`, `module_label` | `tables.md` |
| Pretrend gate | Same equation on 2015–19 minus 2010–14 growth; pass if within ±0.263 per point (BTOS scaled) | `p18b_look1.placebo_point`, `placebo_check` | `placebo_check.json` |
| Companions | Users only; industry-mean and within-industry parts; trend-adjusted (b − placebo); no producer dummies; national per-hour/per-job module (28 lines) | `p18b_look1.look1`, `module_b`, `hours_per_job_lines` | `tables.md` |
| National scenario | (b/ρ_res)·D̄/ΔG with ΔG = 1.4 pp; illustration only | `p18b_look1.means`, `rho_res` | `tables.md` ("no informative limit") |
| Quarterly test | ln GDP per hour on BTOS adoption and its lag, state and quarter FE, state CR1, t(50), wild bootstrap p; lead check (two leads, ±0.18% per SD); dCDH one-cohort estimate | `p18b_look1_quarterly.py`; `p18b_look1.quarterly` | `look1_2026-12-07_rerun/quarterly/quarterly_results.json`; dCDH synthetic held-path check (θ = 1.0) |
| Sanity checks | Seven pre-set checks (plan §9) | `p18b_look1.look1` | `sanity.json` (failures reported in Appendix A4) |
| Design simulation (pre-freeze) | Bootstrap choice, size, power and MDE on 2010–19 blocks and synthetic designs | `src/ailabor/analysis/p18b_sim.py`, `p18b_sim_report*.py`; `p18b_historical_blocks.py`, `p18b_prefreeze_checks*.py`, `p18b_prefreeze_hours.py` | `sim/`, `sim_v2/`, `sim_v3_relfix/`, `sim_v4_state/`, `prefreeze/` |

## 3. Exploratory analyses after look 1

| Component | What it does | Code | Output |
|---|---|---|---|
| Industry contributions | Contribution = 2019 output share × acceleration on 57 national lines; producers vs others; bootstrap over states (2,000 draws) | `explore_industry_contributions.py` | `explore_industry_contrib_2026-12-07/` |
| Four checks | Producer-input exposure, pay-growth control, unweighted, (ICT pending → below) | `explore_checks.py` | `explore_industry_contrib_2026-12-07/checks/checks.json` |
| ICT deepening | Törnqvist real ICT stock per job (BEA detailed fixed assets) and its acceleration; adjusted acceleration at s = 0.03/0.05/0.10 | `p18b_ict_check.py` | `ict_check_2026-12-07/` |
| Accounting v2 | NAICS 2022 boundary audit and 2017-definition bridge; stable groupings; KLEMS industry ICT shares; exact bridge (within / level premia / weight drift / Denison) in the style of Tang and Wang (2004); producer levels | `p18b_v2_accounting.py` | `v2_accounting_2026-12-08/results.json` (log residual 4.8e-6) |
| Event study | 151 BLS 4-digit industries, 2015–25, log output per hour on industry and year FE and exposure × year (ref. 2022); RPS and Eloundou exposures scaled by weighted IQR; spec committed before estimation | `p18b_event_study.py` (spec `event_study_2026-12-07/p18b_event_study_spec_v1.md`) | `event_study_2026-12-07/` (industry-clustered bands superseded) |
| Follow-ups | Producer output vs jobs; exposure terciles; drops; first trend bounds | `p18b_followups.py` (`honest`, `SD`, `cv_alpha`) | `followups_2026-12-07/` |
| v2 inference | Exclusion flags at several levels, placebo intervals, leverage, sector-shock simulation (28–45% false rejections for industry clustering), coverage, reliability, ceiling, *M̄* | `p18b_v2_inference.py` | `v2_inference_2026-12-08/` |
| Sector-clustered bounds | Rambachan–Roth Δ^SD(M) bounds with the 12-sector bootstrap covariance | `p18b_rr_sector.py` | `rr_sector_2026-12-08/` |
| v3 bounds and bands | Relabeled trend table (drift leads, *M̄* calibration, weight source), bias-aware critical value on the bootstrap-t, GLS-line estimator, pointwise and sup-t 12-sector bands | `p18b_rr_v3.py` | `rr_v3_2026-12-08/results.json`, `tables.md` |

## 3b. Exploratory analyses for paper v2 (author decision 2026-12-08; spec notes committed 31e884da and addendum da5a1ec9 before computation)

| Component | What it does | Code | Output |
|---|---|---|---|
| (a) Table 3 with validated inference | Table 3 targets on the 151-industry panel with the v2 weight rule (FLCI at each interval's level under Σ_ind + Σ_sec, τ 0.0387, ρ 0.8, 2015–25) and the restricted 12-sector wild bootstrap, CRV3 (CRV1 companion), test inversion with the exact bias-interval maximum, B = 9,999; beside the look-1 numbers (v1 weights, unrestricted CRV1, fold rule), which reproduce Table 3 exactly | `p18b_v2paper_table3.py` (reuses `p18b_look2_wcr.XS/invert`, `p18b_look2_weights_v2.sec_cov`, `p18b_rr_v3`) | `v2paper_table3_crv3_2026-12-08/` |
| (b) BEA-line event study | 55 national BEA units (57 matched lines, 46/48/49 merged; 57-line companion), ln(real VA / QCEW jobs) 2015–25, ref. 2022; RPS and Eloundou (major-group) exposures through the look-1 state staffing; TWFE WLS, 2019 job weights; validated rule with own Σ_ind, own τ (ANOVA estimate 0 in every cell, so Σ_sec = 0) and own M̄; restricted 18-sector CRV3 bootstrap; per-hour variant with KLEMS hours to 2024; raw contrast without suppliers; pre-2020 lead slope on this panel and on the BLS panel | `p18b_v2paper_bea_es.py` | `v2paper_bea57_es_2026-12-08/` |
| (c) Cross-section + hiring surge | Frozen equation plus Surge = 100·[(ln e22 − ln e19) − (ln e19 − ln e16)] (QCEW cell jobs); registered inference; users-only rule and counts; residualized dose variance shares (industry mean vs within) | `p18b_v2paper_cs_surge.py` | `v2paper_cs_surge_2026-12-08/` |

All three run on spark-5856 core 4 (`nice 19 taskset -c 4`), pilots at B = 199 before the B = 9,999 runs. Data: held files only (symlinked from the p18b worktree's gitignored `data/raw` and `data/interim`).

## 3c. Benchmark provenance

The 0.79 conversion is Bick, Blandin and Deming's ratio of two rounded, wage-weighted aggregates from the November 2024 RPS wave (1.1% productivity from 1.4% of hours saved), adopted in P18 (`papers/p18_productivity_since_chatgpt/analysis/prod_rps.py`, `CONV`; P18 paper §RPS). The P18b plan v1.6 uses it (0.79/3 = 0.263, look 2 0.79/4 = 0.198) without deriving it; `p18b_v2_inference.CONV` cites "P18 level conversion (plan)". The BTOS gate ±0.0198 = 0.263 × 0.443 / 5.884 is a rescaling of the RPS benchmark per SD of dose.

## 4. Look-2 protocol (registered, descriptive)

| Component | Code | Output / test |
|---|---|---|
| Frozen weights v2 (Σ_ind + sector × year shocks, τ = 3.87, ρ = 0.8) and all-leads arrays | `p18b_look2_weights_v2.py`, `p18b_look2_allleads_weights.py` | `look2_weights_v2_2026-12-08/look2_weights_v2.json` (SHA-256 84f8b3fb…), `look2_allleads_weights_2026-12-08/` |
| Restricted wild cluster bootstrap, CRV1/CRV3, exact inner maximum, test inversion, dense outer-grid check | `p18b_look2_wcr.py`, report `p18b_look2_wcr_report.py` | `look2_wcr_2026-12-08/`, `look2_wcr_v2_2026-12-08/` |
| Original (unrestricted) size simulation and triage | `p18b_look2_sim.py`, `p18b_look2_sim_report.py` | `look2_sim_2026-12-08/`, `look2_sim_triage_2026-12-08/` |
| Shared-outcome verdict counts | `p18b_look2_joint_verdicts.py` | joint outputs |
| Reference tests (Table 9b reproduction, 240 cell-levels; 2026-target fixture, 320 numbers; hashes) | `p18b_look2_reftests.py`, `p18b_look2_fixture.py` | `look2_reftests_2026-12-08/` (all differences 0 or ≤ 1.2e-12) |

## 5. Paper figures (presentation only)

`../paper/fig_data.py` writes tidy CSVs from `rr_v3_2026-12-08/results.json` (event-study coefficients, pointwise 90/95% intervals, sup-t 90% bands), `explore_industry_contrib_2026-12-07/industry_contributions.csv` (contributions; asserts the 57-line total +0.296 and producers +0.298) and `v2_accounting_2026-12-08/results.json` (bridge; asserts the identities). `../paper/figures.R` draws them with the house theme (`R/figures/theme_ailabor.R`, `ail_save`): `p18b_f1_event_study`, `p18b_f2_contributions`, `p18b_f3_bridge` (PDF plus light and dark PNGs). No figure adds an analysis choice. v2 changes only Figure 2's subtitle and caption wording. Build: `../paper/build.sh` (pandoc + tectonic); run figures.R with the main repo's renv library (`R_LIBS=.../ai-labor-program/renv/library/...`).

## 6. Literature values

The 0.79 conversion of saved hours to output (see §3c) and the RPS hours-saved series are from Bick, Blandin and Deming (2026) and the St. Louis Fed RPS workbook (2025 waves; checksum in the freeze record). Eloundou et al. (2024) human-rated beta, Dingel and Neiman (2020) telework shares and BEA–BLS KLEMS ICT shares are read from held files. The IT-boom comparison (~1.5 pp/yr) is from Oliner and Sichel (2000) and Jorgenson, Ho and Stiroh (2008), for scale only. No literature value is unverified in the code path; bibliographic status is listed in the paper's handoff log.

## 7. Paper v2.2 additions (exploratory)

- Leave-finance-out BEA event study (Table 6, rows "Ex-finance"): `p18b_v22_bea_nofinance.py` runs `p18b_v2paper_bea_es._analyse` on the 55-unit panel minus units 52 (credit intermediation) and 53 (securities); 53 units, 18 sectors, restricted CRV3, B = 9,999, seed [20261207, 0, 3]. Spec `v22_bea_nofinance_2026-12-08/SPEC.md` (committed before computation); outputs `results.json`, `tables.md` in the same directory (B = 199 pilot in `pilot_b199/`).
- Width of the non-convex gap (Table 5 note): `p18b_v22_nonconvex_gap.py` re-evaluates spec (a) at its archived seed, wraps `p18b_look2_wcr.invert` and scans the hull of the RPS GLS-line 2023–25 interval on 4,001 points; hull reproduced exactly; output `v22_nonconvex_gap_2026-12-08/nonconvex_gap.json`.
