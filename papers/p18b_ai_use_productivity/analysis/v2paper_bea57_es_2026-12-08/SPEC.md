# Spec note (b): event study on the BEA private lines (per-job real value added)

*Exploratory, not pre-registered. Author decision of 8 December 2026 (paper v2 brief, item 1b), after referee report B §3.1. Written and committed before any computation; 2026-12-08, about 21:05 UTC. No multiple-testing correction. Every outcome is reported whatever it shows.*

**Why.** The 151-industry BLS panel holds 43% of 2019 private employment but only 16–23% of the most exposed tercile; it misses banks, computer systems design, most professional services and management of companies. The 57 BEA private lines of the cross-section cover these.

**Data (held files only, no download).** National rows of BEA SAGDP9 (real value added, chained 2017 dollars) and QCEW US private own-5 annual average employment, mapped to lines exactly as in the decomposition (`p18b_v2_accounting.base_data`, NAICS 2022 code map included). Outcome y_it = ln(real VA / QCEW jobs), 2015–2025, reference year 2022.

**Units.** Primary: 55 units, the 57 matched lines with publishing (46), broadcasting and telecom (48) and data processing (49) merged into one unit closed under the 2022 NAICS reclassification (real VA of the merged unit by Törnqvist aggregation with nominal VA weights, `p18b_v2_accounting.tq_growth`; jobs summed). Reason: QCEW moved about 203,000 jobs between these lines in 2022, the reference year, which would create a level step at the reference. Companion: all 57 lines separately.

**Exposures.** Mapped to lines the way the cross-section dose is built: each look-1 kept state × industry cell (2,350) gets Σ_o w_{o|rj} x_o over the 22 SOC major groups with May 2019 OEWS state × industry staffing; the line exposure is the 2019-employment-weighted mean over its kept cells (the decomposition's RPS line dose). RPS: x_o = h_o (2025 waves). Task exposure: x_o = the Eloundou et al. human-rated beta averaged within major group with national 2019 private OEWS employment weights (the rule of `p18b_v2_inference` "elo_major"). Merged unit: 2019-job-weighted mean of its lines. Each exposure is scaled by its 2019-job-weighted IQR across units.

**Estimator.** WLS two-way fixed effects event study, unit and year effects, exposure × year (k ≠ 2022), 2019 QCEW job weights, one exposure at a time (`p18b_v2_inference.es_model` on this panel). Raw contrasts: 2023–25 average and 2025. Trend-adjusted, same estimator as the recomputed Table 3 (spec a): v2 weight rule with this panel's own Σ_ind (industry-level wild bootstrap, B = 9,999) and Σ_sec (τ from the one-way sector-year ANOVA of this panel's joint-fit residuals, ρ = 0.8); M̄ = max |second difference| of this panel's own 2015–19 leads (rule of `mbar.json`); M ∈ {0, 0.5 M̄}; drift leads 2015–19 (primary) and 2015–21 (companion).

**Inference.** Restricted wild cluster bootstrap by two-digit sector (18 sectors in `p18b_load.LINES`), Webb weights, CRV3 studentization, test inversion with the exact bias-interval maximum, B = 9,999, seed [20261207, 0, 3]; 95% and 90%. Per-year coefficients with pointwise restricted-CRV3 95% intervals; the 2015–19 leads are reported first and separately from 2020–21. This bootstrap has not been size-validated for 18 unequal sectors; intervals are provisional.

**Per-hour variant.** KLEMS (BEA–BLS production account) hours are held through 2024 only, not 2025. Variant: y = ln(real VA) − ln(KLEMS hours index), hours by Törnqvist over each unit's KLEMS industries with labor-compensation weights (as `p18b_v2_accounting.levels`; lines 72 and 73 share KLEMS code 622HO and so share hours growth), 2015–2024, targets the 2023–24 average and 2024, same estimator and inference. Per job and per hour differ by hours per job: ln(VA/job) = ln(VA/hour) + ln(hours/job).

**What is reported.** Unit count and coverage of 2019 private jobs (and of the most exposed tercile against the 151-industry panel); the per-year path; raw and trend-adjusted contrasts for both exposures, both unit sets, per job and per hour (2024 end); the weights on the leads; the leave-producers-out raw contrast as a descriptive companion. Labeled exploratory and provisional.

**Runtime.** Estimated under 10 min on one core. Pilot with B = 199 first. spark-5856 core 4 only, nice 19.

## Addendum (2026-12-08, about 21:15 UTC; committed before (b) or this item was computed)

Review A asks that the event-study text replace "a pre-2020 placebo confirms the drift" with the observed pre-period slope and its uncertainty. Descriptive diagnostic, added for both panels (the 151 BLS industries and the BEA units of this note): the least-squares slope of the 2015–19 lead coefficients on the year (a linear contrast of the leads, not forced through 2022), with restricted-CRV3 95% and 90% intervals by the same inversion (12 sectors for the BLS panel, 18 for the BEA panel), B = 9,999, reported in % a year. Labeled exploratory; no rule depends on it.
