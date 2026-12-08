---
title: "Supplement to: Does AI Use Explain the US Productivity Pickup?"
date: "Draft v1, 8 December 2026. Anonymized supplement for review."
---

This supplement holds the registered exclusion flags, the full trend-bound table, the exploratory checks on the cross-section, the sanity record and the data fix, the NAICS boundary and capital-deepening details, and the look-2 precision table. Each section says whether its contents are registered or exploratory. Every number is read from committed outputs; nothing was re-estimated for the paper. References are listed in the main paper.

# S1. Registered exclusion flags (cross-section)

*Registered.* Intervals invert the wild cluster restricted bootstrap-*t* (Webb weights by sector, two-way CV1 variance) over a grid of ±12 standard errors in 0.05-SE steps. "Large" means more than 1 point a year per SD of dose (2.26 per point for RPS, 0.17 for BTOS); the benchmark is full conversion of saved hours, ±0.263 per point for RPS and ±0.0198 for BTOS. The plan reads the magnitude flags off the 90% row.

| Dose, level | Interval per point [per SD] | Large negative excluded | Large positive excluded | ±benchmark excluded |
|-----------------------------|---------------------------------|-----------|-----------|-----------|
| RPS, 90% | −0.75 to +2.44 [−0.33, +1.08] | yes | no | no / no |
| RPS, 98% (registered level, unadjusted) | −1.97 to +3.10 [−0.87, +1.37] | yes | no | no / no |
| RPS, 99% (Holm first step) | −2.67 to +3.33 [−1.18, +1.47] | no | no | no / no |
| BTOS, 90% | −0.118 to +0.198 [−0.70, +1.16] | yes | no | no / no |
| BTOS, 98% | −0.252 to +0.273 [−1.48, +1.61] | no | no | no / no |

The unadjusted 98% interval excludes the predefined large-harm threshold; the 99% first-step interval includes it. Neither dose excludes harm the size of the full-conversion benchmark. Pretrend placebos with intervals: RPS +0.036 per point (90%: −2.27 to +2.11) against ±0.263, which passes the gate on the point estimate, though the placebo interval is about eight times wider than the gate; BTOS +0.057 (−0.065 to +0.236) against ±0.0198, a fail. A gate on a point estimate is a diagnostic; passing it does not establish equivalence.

**Inference checks.** The headline inversions used the fallback variance in 0% of draws; a one-way sector-clustered variance gives −0.70 to +2.35 for RPS. The registered "up to 8%" fallback rate traces to one companion (RPS within-industry part: 20% of draws at b = 0 and 7.5% across its grid). The test at a nominal 2% rejects about 2.9% of the time in the design simulation (within the plan's 1.5× rule), and two seeds give p-values 0.5–1.1 pp apart; no result is near the threshold. Partial R²: 0.30% (RPS) and 0.16% (BTOS) against an expected 0.076% and 0.074% at the full-conversion benchmark.

**Quarterly test.** b0 = +0.084 (SE 0.167), b1 = −0.024 (SE 0.118), covariance 0.0090; headline +0.060 (SE 0.245; t(50) p = 0.81; wild bootstrap p = 0.80). Lead check: sum of two leads +0.186% per SD of the adoption rise (frozen SD 0.99 points) against ±0.18, a fail; the joint Wald test of both leads (p = 0.28) tests a different hypothesis and doesn't override the gate. Heterogeneity-robust estimator (one 2024Q3 cohort, marginal support, descriptive): −0.12. Rows: 357 possible, 54 lacking a current BTOS value, 19 a lagged one; AK, MS, ND, RI and WV drop out.

# S2. Trend bounds, full table

*Exploratory.* % gap per IQR; 95% intervals; 12-sector wild bootstrap-*t*, Webb weights, CRV1 by sector, 9,999 draws. For *M* > 0 the critical value is the larger of the 95th percentiles of |*t*\* + *b<sub>M</sub>*/se| and |*t*\* − *b<sub>M</sub>*/se|. Weights come from the industry-level covariance; the 12-cluster covariance is near-singular.

| Drift leads; *M̄* calibration; weights | Target | *M* | RPS | Task exposure |
|-------------------------------------|--------------|--------|--------------------|--------------------|
| 2015–21; 2015–19; minimum variance | 2023–25 avg | 0 | +5.6 (+0.7 to +10.7) | +3.5 (+0.4 to +6.6) |
| | | 0.5*M̄* | −7.6 to +19.9 | −0.1 to +13.5 |
| | 2025 | 0 | +8.3 (+2.8 to +14.1) | +6.0 (+3.7 to +8.4) |
| | | 0.5*M̄* | −8.4 to +22.7 | +0.4 to +17.7 |
| 2015–19; 2015–19; minimum variance | 2023–25 avg | 0 | +5.5 (+1.0 to +10.3) | +3.0 (+0.4 to +5.7) |
| | | 0.5*M̄* | −13.9 to +33.7 | −4.6 to +18.1 |
| | 2025 | 0 | +8.6 (+3.5 to +13.9) | +5.5 (+3.0 to +7.9) |
| | | 0.5*M̄* | −16.5 to +42.5 | −4.0 to +22.0 |
| 2015–19; none; GLS straight line | 2023–25 avg | 0 | +6.1 (−3.0 to +16.0) | +3.6 (−1.1 to +8.5) |
| | 2025 | 0 | +7.3 (+0.8 to +14.2) | +4.4 (+1.1 to +7.9) |
| Equal weights, 2015–19; 2015–19 | avg / 2025 | 0 | −0.4 to +7.1 / −0.8 to +10.3 | −1.1 to +1.8 / −0.9 to +5.0 |

*M̄*: 1.78 (RPS) and 0.74 (task exposure), hundredths of a log point per year². At *M* = *M̄* every interval covers zero. The all-leads task-exposure 2025 interval at 0.5*M̄* is −0.8 to +19.2 under an earlier rule that widened the interval by the worst-case bias on each side, and −0.3 to +19.2 with the all-leads *M̄* (0.93). An earlier version of this analysis with industry-clustered intervals, now known to be too narrow, failed the same 95% rule. The minimum-variance and GLS rows use the same leads with different weights and legitimately differ. The look-2 protocol's archived 2025 analogs are the 2015–19 minimum-variance row with its final weights (+5.9% RPS, +5.8% task exposure).

**Event-study details.** Raw 2023–25 average (2025): RPS +5.16 (+5.86), task exposure +7.35 (+10.14). Output/hours split of the average: RPS +3.31/−1.75; task exposure +5.83/−1.42. Leave one broad sector out: RPS +1.27 (food services out) to +7.28 (manufacturing out); task exposure +5.18 (food services out) to +8.37 (wholesale out). AI producers excluded / information sector dropped: RPS +5.04/+5.61, task exposure +7.44/+7.88. Reference year 2021: +5.10 and +7.86. Telework × year: RPS +2.97, task exposure +7.45. Hiring surge (employment) × year: +4.46 and +6.60. Pointwise sector-clustered p for the raw contrast: 0.24 (RPS), 0.03 (task exposure); the trend-adjusted contrasts have their own intervals. In the event-study figure the leads are imprecise under sector clustering; their simultaneous band covers zero in every year, which is why the trend question rests on the bound. With an effective 4–6 clusters, CRV1 studentization can understate the variance (MacKinnon, Nielsen and Webb 2023); the look-2 size simulation compared CRV1 with a cluster-jackknife (CRV3) studentization, and neither met its pre-set size rule.

**Plausibility ceiling.** Fitted RPS savings across the task-exposure IQR: 0.383 points of hours (90%: 0.246 to 0.520). Ceiling at 0.79 conversion: 0.303% in 2025 (0.194 to 0.411) and 0.202% for the 2023–25 mean under a linear ramp. Ratios: 34 (2025), 36 (mean against the ramp ceiling); 24 if adoption had been complete from early 2023. RPS split-wave reliability across industries 0.90–0.93; disattenuated RPS–task-exposure correlation 0.40.

# S3. Exploratory checks on the cross-section

*Exploratory; each adds one item to the frozen equation; 90% intervals.*

| Version | RPS slope | 90% interval | BTOS slope | 90% interval |
|----------------------------------------|---------:|-----------------:|---------:|-----------------:|
| Frozen | +0.52 | −0.75 to +2.44 | +0.030 | −0.118 to +0.198 |
| Producer-input exposure added | +0.57 | −0.82 to +2.39 | +0.040 | −0.126 to +0.221 |
| Pay-growth control added | +0.10 | −1.02 to +1.73 | +0.007 | −0.148 to +0.179 |
| Unweighted | −0.47 | −2.48 to +2.74 | −0.021 | −0.203 to +0.183 |
| Information sector dropped | +0.34 | −0.99 to +2.33 | +0.005 | −0.166 to +0.177 |
| Top-5 tech-hub states dropped | +0.39 | −1.09 to +2.29 | +0.028 | −0.141 to +0.192 |

Purchases from the producers average 6.1% of intermediate inputs (output-weighted) and don't move the slopes. Pay growth absorbs four-fifths of both slopes but responds to productivity too, so it proves nothing causal. Leave one of 18 sectors out: RPS +0.18 (manufacturing) to +1.10 (management of companies); BTOS +0.002 to +0.078.

# S4. Sanity record and the data fix

*Registered checks; failures reported as they came out; none changes a label.*

| Check | Result |
|----------------------------------|----------------------------------------------------------------|
| Cell count and weights | Fail: 2,350 of 2,508 cells; 3.7% of 2019 jobs lost, mostly to 2025 suppressions |
| Matched aggregate vs national break | Fail: −0.36 against a band of +0.4 to +2.4; bridged in S6 |
| Dose coverage | Pass |
| Blind loading (no post-2022 row before the freeze) | Pass |
| Bootstrap | Fail on a strict flag: fallback variance in 7.5% of draws, all from one companion; 0% in the headline inversions; no grid-edge endpoints |
| Two-seed reproducibility | Fail on a strict flag: identical estimates; p-values differ by 0.5–1.1 pp |
| Controls vs 2010–19 fits | Fail: producer dummies flip from negative to large positive; pandemic control stable (0.08 vs 0.11) |

**The NAICS 2022 bug.** From 2022, QCEW files use NAICS 2022 codes (511 → 513, 515 → 516) while BEA's state lines use NAICS 2017. Our crosswalk listed only the 2017 codes, so publishing and broadcasting/telecom failed the disclosure rule in every state, dropping 100 cells (1.5% of 2019 jobs). We added the mapping and a test and reran the frozen specification unchanged: cells rose from 2,250 to 2,350 and the sanity statistic moved from −0.39 to −0.36. National private employment growth from our files matches BLS within 0.05 pp in every year 2014–2025.

# S5. Producers: NAICS boundary and capital deepening

*Exploratory.* About 320,000 jobs in 2017 code 519130 (internet publishing, broadcasting and search) are affected by the 2022 classification bridge; about 76,000 move to publishing, 127,000 to broadcasting and telecom, and 115,000 stay in data processing. This is a level break in 2022; because the acceleration windows skip 2022, it moves line accelerations by −0.96 to +0.43 points. On the group closed under the split (publishing + broadcasting/telecom + data processing), productivity accelerates +3.19 points (output +0.95, jobs −2.25), still jobs-led, and the producer contribution is +0.31. Data processing's acceleration per KLEMS hour (2017 definitions) is about +7.5, close to the +7.37 per QCEW job. Producer contributions on every grouping of the information lines: +0.30 to +0.38. Summed producer jobs (2019 = 100): 109.5 in 2022, 109.8 in 2023, 105.3 in 2025. BLS detailed-industry data for seven producer industries per hour: productivity +1.73 = output −0.64 − hours (−2.37).

**ICT capital deepening.** With each producer's own ICT income share from the BEA–BLS industry production account (1997–2024; 2025 carries the 2024 share), removing faster ICT deepening cuts the four-line acceleration from +3.96 to +3.28 points (−17%); the economy-wide 0.05 share removes 13% (to +3.45). Shares are 35% in hosting but 11–13% in publishing and 3–5% in computer systems design. Hosting's ICT stock per job grew fast in both periods, so it loses only 0.04 points. On KLEMS's own capital-services measure, deepening could explain all of publishing's pickup but not hosting's or computer systems design's. The fixed-weight aggregate falls from +0.30 to +0.23 and the producers' contribution from +0.30 to +0.25.

# S6. The acceleration measured several ways

*Exploratory.* 2023–25 minus 2014–19 mean annual growth, points a year. Each row is a different estimand, so dividing a producer contribution by the national break would mix them.

| Step | Weights and universe | Value |
|------------------------------------------------|-------------------------------------|------:|
| National break, output per hour, quarterly since 2022Q4 | BLS nonfarm business | +1.40 |
| Same, annual windows | BLS nonfarm business | +1.16 |
| BEA private real GDP per QCEW private job | all private | +0.86 |
| Chained index per matched job | 57 lines, time-varying VA shares | +0.45 |
| Fixed-weight output index | 57 lines, 2019 VA shares | +0.30 |
| Fixed-weight job index | 57 lines, 2019 national jobs | −0.23 |
| Job weights from kept state cells | 2019 jobs in kept cells | −0.40 |
| Matched cells' own growth (sanity statistic) | kept cells | −0.36 |

The bridge from +0.45 to job weights is exact: −0.225 (within, 2019 job weights) + 0.521 (level premia; producers 0.155, others 0.367) + 0.198 (weight drift) − 0.047 (job reallocation) = +0.447, log residual 0.000005; +0.446 is the full-precision total. The step from −0.23 to −0.40 is mostly credit intermediation (−0.14 of −0.18). The table's +1.16 → +0.86 step changes output concept, coverage and labor denominator together, so it doesn't isolate hours per job. Bootstrap over states (2,000 draws, cell sample, real-dollar weights): aggregate +0.10 (5th–95th: −0.25 to +0.38), producers +0.35 (+0.18 to +0.56), non-producers −0.28 (−0.62 to +0.02); the producers' share ranges from −980% to +1,160%, which is why we report points.

# S7. Look 2: precision of the descriptive estimates

*Pre-registered protocol v4.3 (tag p18b-look2-prereg-v4.3), validation on archived and simulated data only.*

**Size rule outcome (worst familywise false-label rate over all pre-registered null configurations; 2,000 panels per seed; B = 999; restricted bootstrap; exact binomial 95% intervals).** Final version: CRV1 6.2% [5.2, 7.4] on the main seed and 7.8% [6.7, 9.1] on the confirmation seed; CRV3 6.5% [5.4, 7.6] and 7.6% [6.5, 8.8] (152 of 2,000). Both exceed the 7.5% tolerance on the confirmation seed; every worst case is the global null with persistent sector shocks at the archived size. The earlier version (v4) passed with CRV3 at 150 of 2,000; the originally registered unrestricted bootstrap failed at 12.5% (CRV1) and 10.8% (CRV3).

**80%-power detectable effects at 2.5% (% per IQR, CRV3, restricted bootstrap, final weights, zero drift; archived persistence and shock size).**

| Target | *M* | RPS | Task exposure |
|----------------------------------|--------|------:|------:|
| 2026 level above trend | 0 | 59% | 19% |
| | 0.5*M̄* | 88% | 32% |
| 2026 excess increment | 0 | 19% | 6.1% |
| | 0.5*M̄* | 25% | 10% |

The historical excess pace is about 2.4% a year (RPS) and 1.5% (task exposure). The final weights cut the simulated SD of the RPS level estimate by 43% (7.68 to 4.38 hundredths of a log point). Marginal simulated coverage of the 97.5% CRV3 intervals: 95.3–98.5% at *M* = 0 and 98.3–100% at 0.5*M̄* (main seed); 94.8–98.5% and 97.9–100% (confirmation seed). On the archived data the final weights give 2025 level analogs of +5.9% (RPS; 97.5% interval −15.7 to +45.8) and +5.8% (task exposure; −8.6 to +12.2), so a realized 2026 interval may be wide even though the design is more precise on average. Reference tests reproduce the look-1 trend table exactly (240 cell-levels, difference 0) and a 2026-target fixture (320 numbers, difference 0).
