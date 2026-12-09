# Spec note: leave-finance-out check in the BEA event study (paper v2.2)

*Exploratory, not pre-registered. Author decision of 8 December 2026 (paper v2.2 brief, Part 1), after Review B of v2.1 (§2.3 and recommendation 4). Written and committed before any computation, 2026-12-08. No multiple-testing correction. Reported whatever it shows, as a new Table 6 row.*

**Why.** Section 7 warns that credit intermediation's +0.30 pp/yr contribution may reflect FISIM moving with post-2022 interest margins. Banks carry high white-collar exposure and large job weight in the 55-unit BEA panel.

**Sample.** The 55-unit primary BEA panel of spec (b) (`v2paper_bea57_es_2026-12-08/SPEC.md`), minus two units: line 52 (monetary authorities, credit intermediation and related activities) and line 53 (securities, commodity contracts and investments). 53 units remain. Insurance (54) and funds/trusts (55) stay, so sector 52 keeps two units and the panel keeps 18 two-digit sectors.

**Exposures.** Unchanged from spec (b), including the IQR scaling (the 55-unit IQR, so the per-IQR units match the existing Table 6 rows).

**Estimator, weights, inference.** Identical to spec (b) and to its "no AI suppliers" row: `p18b_v2paper_bea_es._analyse` on the reduced panel; WLS two-way FE event study with 2019 job weights, one exposure at a time; trend-adjusted rows by the v2 weight rule with this reduced panel's own Σ_ind, τ (sector-year ANOVA) and M̄ (2015–19 leads); M ∈ {0, 0.5 M̄}; drift leads 2015–19 (primary) and 2015–21 (companion). Restricted wild cluster bootstrap by the 18 two-digit sectors, Webb weights, CRV3 studentization, test inversion, B = 9,999, seed [20261207, 0, 3]. Not size-checked for 18 unequal sectors; provisional.

**Reported.** Per job, 2023–25 average and 2025: raw and trend-adjusted contrasts for both exposures (RPS and task exposure), 95% and 90% restricted CRV3 intervals, τ and M̄. Per hour not run. Pilot at B = 199 first; spark-5856, core 4 or a free core among 0, 1, 5–9, nice 19. Estimated runtime about 2 minutes.
