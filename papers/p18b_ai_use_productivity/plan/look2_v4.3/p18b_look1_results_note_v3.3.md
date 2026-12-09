---
title: "Does AI use explain the productivity pickup? First-look results"
subtitle: "Results note for external reviewers, v3.3, 8 December 2026. Pre-registered results and exploratory follow-ups, clearly separated. Revised after three rounds of external review; v3.1 made only wording and display corrections to v3, v3.2 changed one glyph, and v3.3 updates the pointers to the look-2 protocol (now v4.3, descriptive). No look-1 number changed."
---

# Abstract

**Not yet detectably, and three years of data can't say much more.** US labor productivity has grown faster since late 2022 than in the decade before. We asked whether the industries and states that use generative AI most pulled ahead. Across US state-industry cells, the estimated association between predicted AI time savings and productivity acceleration is imprecise: about half a point a year per point of hours saved, with an interval that contains both zero and the value full conversion of saved time would imply. Four technology-producing industries account for nearly all the net acceleration in our fixed-weight matched-industry index; their employment growth slowed more than their output growth. In the industries we observe, higher task exposure predicted a larger productivity gain after 2022: about 7% on average in 2023–25 between the 75th- and 25th-percentile industry. Part of that gap predates 2022, and the estimated excess over the earlier trend includes zero once the trend may bend modestly. Reported AI time savings, converted fully into output, could explain only about a thirty-fifth of it (about 3% of the 2025 gap), so most of the gap is something other than reported savings. These comparisons leave the national AI contribution and its consequences for workers unresolved. For decisions: the data so far neither show broad AI-driven productivity gains nor rule them out, and early data is not a forecast. The second look, expected in September 2027 once BLS publishes 2026 industry data, estimates the task-exposure gap in that new year.

# 1. The answer in four headlines

**First, the frozen cross-section is imprecise.** Across 2,350 state-by-industry cells, each extra point of predicted hours saved goes with about +0.5 points a year of faster productivity acceleration (2023–25 against 2014–19). Full conversion of saved hours into output would give about +0.26. Plan v1.6 fixed the "large harm" threshold in advance at −1 point a year per standard deviation of dose (−2.26 per point) and reads magnitude flags off the 90% interval, which excludes it. The unadjusted 98% interval excludes the predefined large-harm threshold. The 99% first-step interval includes it. No interval excludes a harmful slope as large as the full-conversion value, nor a positive one nine times larger. The registered label is **Undetermined**. The business-adoption dose (BTOS) is also Undetermined, and it failed its pretrend gate.

**Second, the quarterly test is a null.** A one-point rise in a state's share of AI-using firms, sustained for two quarters, goes with about +0.06% higher output per hour, indistinguishable from zero. Its pre-set lead check narrowly fails.

**Third, four producer industries carry the fixed-weight acceleration.** On fixed 2019 output weights across 57 matched industries, the aggregate accelerates by +0.30 points a year and the four AI producers (software and other publishing, data processing and hosting, computer systems design, computer and electronic products) contribute +0.30 points. The other 53 lines contribute −0.00 points. This is an accounting statement about one index, not an allocation of the national pickup.

**Fourth, the producers' productivity rose because their employment growth slowed more than their output growth.** Output grew on average over 2023–25 in every producer line, publishing by 9.7% a year and hosting by 13.5%. Job growth fell from +2.9% a year in 2014–19 to -1.3% a year in 2023–25, an outright decline. Producer employment peaked in 2023 and fell in 2024–25. Two of the four lines are jobs-led; one is output-led; one didn't accelerate.

The first two headlines are pre-registered. Everything from Section 4 on is exploratory: chosen after the frozen results were seen, each specified in a dated, committed note before it was computed, and none changes a pre-set pass or fail.

# 2. What was fixed in advance, and what wasn't

The analysis plan (v1.6) was frozen on 7 December 2026, before any post-2022 row was loaded; the freeze record lists the commit, timestamp and data cutoff. It fixed the estimating equations, sample rules, doses, weights, pretrend gates, inference method and the labels each outcome would get. This note reports the first of two looks: look 1 uses 2023–25 data and tests at 2%; look 2 adds 2026 data and tests at 8%. The national event study in Section 5 is exploratory here and gets its own pre-registered protocol at look 2, now descriptive (Section 12).

One data bug was found after the freeze and fixed (Section 10). The frozen specification was rerun unchanged on the corrected data; every pre-registered number below comes from that rerun, and the original outputs are kept. The v2 additions after the reviews (exclusion flags, placebo intervals, leverage, sector-level event-study inference, the NAICS boundary audit, industry ICT shares, the corrected ceiling) are exploratory reporting and change no label.

# 3. Pre-registered results

## 3.1 The cross-section

```math
\Delta g_{rj} = \alpha_r + b\,D_{rj} + c\,\mathrm{EmpShock}_{rj} + \sum_{k=1}^{4} \gamma_k\,\mathrm{AIprod}_{k,j} + u_{rj}
```

$\Delta g_{rj}$ is the mean annual growth of real value added per worker in state $r$ and industry $j$ in 2023–25 minus its 2014–19 mean. $D_{rj}$ is the cell's predicted share of work hours saved by generative AI: each occupation's reported savings in the 2025 waves of the St. Louis Fed's Real-Time Population Survey (RPS; Bick, Blandin and Deming), applied to the cell's 2019 occupation mix. Its employment-weighted mean is 1.54% of hours, SD 0.44 points. State intercepts absorb anything common to a state; a pandemic employment control and four producer dummies keep chipmakers' and software firms' gains from being read as AI users' gains. Cells are weighted by 2019 employment.

**Table 1. Pre-registered cross-section (wild cluster bootstrap; two-sided p; Holm across the two doses at 2%)**

| Estimate | Slope | 90% interval | p | Label / gate |
|---|---:|---:|---:|---|
| RPS hours saved (headline), per point | +0.52 | −0.75 to +2.44 | 0.52 | Undetermined; pretrend gate passed |
| BTOS firm adoption, per point | +0.030 | −0.118 to +0.198 | 0.69 | Undetermined; **pretrend gate failed** (placebo +0.057 vs ±0.0198) |
| RPS, AI users only | +0.49 | −0.77 to +2.36 | 0.54 | registered companion |
| RPS, industry-mean part | +0.51 | −0.77 to +2.42 | 0.54 | registered companion |
| RPS, within-industry part | +0.92 | −0.74 to +2.68 | 0.30 | registered companion |
| RPS minus pre-2020 placebo slope | +0.49 | −1.92 to +3.93 | 0.74 | registered companion |
| RPS, no AI-producer dummies | +1.36 | −0.01 to +3.01 | 0.105 | registered companion |

The registered companions all agree in sign with the headline; none is decisive. (The exploratory equal-weight versions in Table 7 change sign.) Without the producer dummies the slope nearly triples, because the producers have high doses and accelerated sharply: relative to other cells, by about 7 points a year in hosting, 4.6 in software publishing and 3.7 in computer systems design, after decelerating relatively in 2010–19.

**What the interval rules out.** Table 2 gives the pre-set exclusion flags at each level. Intervals invert the wild cluster bootstrap-t test (Webb weights by sector, two-way CV1 variance) over a grid of ±12 standard errors in 0.05-SE steps. Thresholds are per SD of dose: "large" means more than 1 point a year per SD (2.26 per point for RPS, 0.17 for BTOS); the "benchmark" is full conversion, ±0.263 per point for RPS and ±0.0198 for BTOS.

**Table 2. Exclusion flags (slope per point; per SD in brackets)**

| Dose, level | Interval | Large negative excluded | Large positive excluded | ±benchmark excluded |
|---|---:|---|---|---|
| RPS, 90% | −0.75 to +2.44 [−0.33, +1.08] | yes | no | no / no |
| RPS, 98% (registered level, unadjusted) | −1.97 to +3.10 [−0.87, +1.37] | yes | no | no / no |
| RPS, 99% (Holm first step) | −2.67 to +3.33 [−1.18, +1.47] | no | no | no / no |
| BTOS, 90% | −0.118 to +0.198 [−0.70, +1.16] | yes | no | no / no |
| BTOS, 98% | −0.252 to +0.273 [−1.48, +1.61] | no | no | no / no |

The pre-set flag reads the 90% row: RPS excludes large harm and BTOS excludes it too. At 98% only RPS does, and at the 99% Holm first step neither does. Neither dose excludes harm the size of the full-conversion benchmark. The formal label, Undetermined, is the decision; the flags describe magnitudes.

**Pretrend gates with intervals.** The gate compares the same slope on 2015–19 minus 2010–14 growth (points a year) with a pre-set limit. RPS passes: +0.036 per point [90%: −2.27, +2.11] against ±0.263, or +0.016 per SD [−1.01, +0.93] against ±0.117. BTOS fails: +0.057 per percentage point of firms [−0.065, +0.236] against ±0.0198, nearly three times the limit. A gate on a point estimate is a diagnostic. Passing it doesn't establish equivalence: the RPS placebo interval is about eight times wider than its gate.

**Dependence and leverage.** The 2,350 cells inherit most of their dose variation from 18 sectors, and in practice from fewer. The effective number of sectors (inverse Herfindahl of the partialled dose variation) is 7.0 for RPS, with professional services holding 30%, and 6.0 for BTOS. Dropping one sector at a time moves the RPS slope between +0.18 (manufacturing dropped) and +1.10 (management of companies dropped), and BTOS between +0.002 and +0.078. No single drop makes either decisive.

**Inference checks.** The headline bootstrap inversions use the fallback variance in 0% of draws at b = 0 and across the inversion grid, so excluding fallback draws leaves the endpoints unchanged; a one-way sector-clustered variance gives [−0.70, +2.35] for RPS. (The sanity record's "up to 8%" fallback rate is traced to one registered companion, the RPS within-industry part: 20% of draws at b = 0 and 7.5% across its inversion grid. Every other estimate is at or below 0.01%.) The test at a nominal 2% rejects about 2.9% of the time in the design simulation, and two seeds give p-values 0.5–1.1 pp apart. Neither matters here, as no result is near the threshold.

**Power.** At 80% power and the registered 2% level, the minimum detectable RPS slope is 2.3 points a year per point of dose, about nine times the +0.26 full-conversion value; for BTOS it is 0.21 against 0.0198. The frozen design could detect only effects far larger than reported savings can produce. That was known before the freeze, and look 1 was expected to be Undetermined.

## 3.2 The quarterly test

The second test relates each state's quarterly real GDP per hour to its BTOS share of AI-using firms, with state and quarter effects, after ChatGPT only (2024Q1–2025Q3).

**Table 3. Pre-registered quarterly test (% output per hour per point of adoption)**

| Term | Estimate | SE | 90% interval |
|---|---:|---:|---:|
| Current quarter, b0 | +0.084 | 0.167 | −0.20 to +0.36 |
| One-quarter lag, b1 | −0.024 | 0.118 | −0.22 to +0.17 |
| Headline b0 + b1 (p = 0.81; wild bootstrap 0.80) | +0.060 | 0.245 | −0.35 to +0.47 |
| Lead check: sum of two leads, % per SD of dose (limit ±0.18) | +0.186 | | Fail |
| Heterogeneity-robust estimator (one cohort, descriptive) | −0.12 | | |

Cov(b0, b1) = 0.0090 %² (correlation +0.46). **Dynamic meaning.** The headline is the modeled difference in output per hour at quarter t+1 when adoption rises by one point at t and stays higher at t+1. A one-quarter pulse would show only b1 at t+1 (−0.02%). The lead gate scales by the frozen within-period SD of the adoption rise, 0.99 points. The two-lead sum exceeds the registered limit by 0.006; the joint Wald test of both leads (p = 0.28) tests a different hypothesis and doesn't override the gate. A test of one-quarter responses can't see multi-year organizational lags (a J-curve), so this null says nothing about medium-run effects.

**Coverage.** 51 states × 7 quarters = 357 possible rows; 284 are used. 54 lack a current BTOS value and 19 a lagged one (state BTOS estimates are suppressed in small samples). Five states (AK, MS, ND, RI, WV) drop out entirely, which leaves 46; dropped rows fall from 12 in 2024Q1 to 5 in 2025Q3.

## 3.3 Noise versus explanatory power

The dose explains almost none of the variation. With identical controls and 2019 weights, the exact partial R² is 0.30% for RPS and 0.16% for BTOS. At the full-conversion benchmark the expected value is 0.076% (RPS) and 0.074% (BTOS), from the partialled dose SD (0.36 points for RPS) and the partialled outcome SD (3.4 points a year). The simple approximation (0.26 × 0.44 / 4.5)² ≈ 0.065% gives the same order. A low R² is what a true effect of plausible size looks like in this panel, so it isn't evidence against AI; the gap between observed and expected fit carries little information by itself.

# 4. Exploratory: where the measured acceleration came from

## 4.1 From the national break to the matched index

The plan's sanity check compared our panel's aggregate with the national productivity break (+1.4 points a year). It failed (−0.36). Table 4 bridges the denominators. Each row is a different estimand, so dividing a producer contribution by +1.40 would mix them.

**Table 4. The same acceleration computed several ways (2023–25 minus 2014–19 mean annual growth, points a year)**

| Step | Weights and universe | Value |
|---|---|---:|
| National break, output per hour, quarterly since 2022Q4 | BLS nonfarm business | +1.40 |
| Same, annual windows | BLS nonfarm business | +1.16 |
| BEA private real GDP per QCEW private job | all private | +0.86 |
| Chained index per matched job | 57 lines, time-varying VA shares | +0.45 |
| Fixed-weight output index | 57 lines, 2019 VA shares | +0.30 |
| Fixed-weight job index | 57 lines, 2019 national jobs | −0.23 |
| Job weights from kept state cells | 2019 jobs in kept cells | −0.40 |
| Matched cells' own growth (sanity statistic) | kept cells | −0.36 |

**The bridge from +0.45 to job weights is exact:**

```math
\underbrace{+0.45}_{\text{chained}} = \underbrace{-0.23}_{\text{within, 2019 job weights}} + \underbrace{0.52}_{\text{level premia}} + \underbrace{0.20}_{\text{weight drift}} \underbrace{-\,0.05}_{\text{job reallocation}}
```

The displayed terms sum to +0.44 because of rounding. +0.446 is the full-precision result rounded for display; the components, each rounded separately to three decimals (−0.225, +0.521, +0.198, −0.047), sum to +0.447. The log residual is 0.000005 (`v2_accounting_2026-12-08/results.json`). Level premia (output share minus job share, times each line's acceleration) are the main term: high-value-added, low-employment lines accelerated. The four producers supply +0.16 of the +0.52; credit intermediation, chemicals, wholesale and securities supply most of the rest. Weight drift is the rising nominal share of accelerating lines. Workers moving between lines works slightly *against* the aggregate (−0.05). The further step from −0.23 to −0.40 is mostly credit intermediation (−0.14 of −0.18). It accelerated by 6.4 points but has almost no 2019 employment in the kept state cells, against 2.2% of national jobs.

A job-weighted index answers a narrow question: what happened to productivity in the industry of a randomly sampled baseline job. It is not the median worker's productivity, and it says nothing about displacement. It also leans on labor-intensive services (food services −2.3 points, other services −6.4, administrative support −1.0) whose real output is hard to deflate.

## 4.2 Which industries carry the fixed-weight index

**Table 5. Contributions on fixed 2019 output weights, 57 lines (points a year)**

| Statistic | Unadjusted | ICT-adjusted (industry shares) | Cell sample [5th–95th, state bootstrap] |
|---|---:|---:|---:|
| Aggregate | +0.30 | +0.23 | +0.10 [−0.25, +0.38] |
| Four producers' contribution | +0.30 | +0.25 | +0.35 [+0.18, +0.56] |
| Nonproducer contribution, same weights | −0.00 | −0.01 | |
| Nonproducer-only mean (reweighted to 92.5% of output) | −0.00 | −0.01 | −0.28 [−0.62, +0.02] |
| Producers on the stable information group: contribution / nonproducer contribution / nonproducer mean | +0.31 / +0.06 / +0.07 | | |
| Four producers' contribution on 2019 job weights | +0.14 | | |

The producers hold 7.5% of 2019 output and 3.8% of jobs. Their contribution is positive in every bootstrap draw and on every grouping (+0.30 to +0.38). A *share* of an aggregate near zero is unstable (the bootstrap 5th–95th range of the share runs from −980% to +1,160%), so we report points only. Outside the producers, a few lines net against many slowing ones: credit intermediation (growth from −1.5% a year to +4.9%), chemicals (−0.6% to +5.2%) and securities.

## 4.3 The producers: employment growth slowed more than output growth

Productivity acceleration splits exactly into an output part and a labor part. By a rule fixed beforehand, a line is "jobs-led" if slower labor growth accounts for more than half of it.

**Table 6. AI producers: growth, acceleration and levels (BEA real value added, QCEW jobs)**

| Unit | Series | Growth 2014–19 (% a yr) | Growth 2023–25 | Accel. (points) | Level 2022 (2019 = 100) | 2023 | 2025 | Reading (prod. accel.) |
|--------------------|-------|--------:|--------:|--------:|---------:|------:|------:|-------------|
| Computer products | Output | +4.46 | +0.12 | −4.34 | 107.2 | 103.3 | 107.6 | none (−1.34) |
| | Jobs | +0.18 | −2.81 | −3.00 | 101.2 | 101.9 | 93.0 | |
| Publishing | Output | +7.46 | +9.68 | +2.23 | 139.6 | 157.6 | 186.6 | output-led (+4.42) |
| | Jobs | +0.61 | −1.58 | −2.19 | 124.2* | 123.8 | 118.4 | |
| Data processing | Output | +12.02 | +13.46 | +1.43 | 162.1 | 186.6 | 242.8 | jobs-led (+7.37) |
| | Jobs | +6.50 | +0.57 | −5.94 | 95.5* | 98.5 | 97.2 | |
| Systems design | Output | +9.39 | +8.99 | −0.40 | 139.5 | 150.8 | 182.7 | jobs-led (+4.88) |
| | Jobs | +4.22 | −1.07 | −5.29 | 112.8 | 112.3 | 109.2 | |
| Stable info group† | Output | +7.86 | +8.81 | +0.95 | 127.0 | 140.9 | 165.4 | jobs-led (+3.19) |
| | Jobs | +0.65 | −1.60 | −2.25 | 108.1 | 107.7 | 103.0 | |
| Four lines, summed | Output | +8.26 | +8.90 | +0.64 | 137.3 | 149.5 | 179.3 | |
| | Jobs | +2.89 | −1.31 | −4.20 | 109.5 | 109.8 | 105.3 | |

\*2022 level distorted by the NAICS 2022 reclassification (below). †Publishing + broadcasting/telecom + data processing, closed under the reclassification. Four-line output-weighted acceleration (fixed 2019 VA weights on line growth): productivity +3.96 = output −0.25 − jobs (−4.21). The summed index (Törnqvist output, summed jobs) gives output +0.64 because summing reweights lines toward the fast growers. BLS detailed-industry data for seven producer industries, per hour: productivity +1.73 = output −0.64 − hours (−2.37). The two sources measure different groups, outputs and labor inputs; they agree that the labor component dominates. Readings are unchanged with KLEMS hours as the labor input.

These are differences in growth rates. Output grew on average over 2023–25 in every line (computer products dipped in 2023 and recovered), and 2025 output stands 8% (computer products) to 143% (hosting) above 2019. What changed is that employment growth slowed far more than output growth: summed producer jobs grew 2.9% a year in 2014–19 and fell 1.3% a year in 2023–25. Producer employment stopped growing after 2022, peaked in 2023 (109.8, against 109.5 in 2022) and fell in 2024–25. That timing fits the post-2022 tech hiring correction and the interest-rate rise, but aggregate timing can't separate those from AI-driven efficiency inside the producers.

**NAICS 2022 boundary.** From 2022, QCEW uses NAICS 2022 codes while BEA output stays on 2017 definitions. About 320,000 jobs in 2017 code 519130 (internet publishing, broadcasting and search) are affected by the classification bridge. About 203,000 move: roughly 76,000 to publishing and 127,000 to broadcasting and telecom. About 115,000 stay in data processing. This is a *level* break in 2022. The acceleration windows skip 2022, so it moves line accelerations by less than 1 point (−0.96 to +0.43). On a group that is closed under the split, publishing + broadcasting/telecom + data processing, productivity accelerates +3.19 points (output +0.95, jobs −2.25), still jobs-led, and the producer contribution is +0.31. Data processing's acceleration per KLEMS hour (2017 definitions) is about +7.5, close to the +7.37 per QCEW job, so the break isn't driving it.

**ICT capital deepening removes about a sixth.** Using each producer's own ICT income share from the BEA–BLS industry production account (1997–2024; the 2025 share carries the 2024 value, and comparisons on KLEMS capital services use 2023–24 as the post window), removing faster ICT deepening cuts the four-line acceleration from +3.96 to +3.28 points (−17%). The economy-wide 0.05 share removes 13% (to +3.45). Shares are 35% in hosting, but only 11–13% in publishing and 3–5% in computer systems design. Hosting's ICT stock per job grew fast in both periods, so its *acceleration* is near zero and it loses only 0.04 points. Most of the extra removal is in publishing; on KLEMS's own capital-services measure, deepening could explain all of publishing's pickup, but not hosting's or computer systems design's. Capital deepening doesn't remove the jobs-led pattern.

## 4.4 Other exploratory checks on the cross-section

Each check adds one item to the frozen equation.

**Table 7. Exploratory checks (90% intervals)**

| Version | RPS slope | 90% interval | BTOS slope | 90% interval |
|---|---:|---:|---:|---:|
| Frozen | +0.52 | −0.75 to +2.44 | +0.030 | −0.118 to +0.198 |
| Producer-input exposure added | +0.57 | −0.82 to +2.39 | +0.040 | −0.126 to +0.221 |
| Pay-growth control added | +0.10 | −1.02 to +1.73 | +0.007 | −0.148 to +0.179 |
| Unweighted | −0.47 | −2.48 to +2.74 | −0.021 | −0.203 to +0.183 |
| Information sector dropped | +0.34 | −0.99 to +2.33 | +0.005 | −0.166 to +0.177 |
| Top-5 tech-hub states dropped | +0.39 | −1.09 to +2.29 | +0.028 | −0.141 to +0.192 |

Purchases from the producers (6.1% of inputs, output-weighted) don't move the slopes. Pay growth absorbs four-fifths of both, but it responds to productivity too, so it proves nothing causal. Equal weights turn both slightly negative. Two measurement limits apply to every row: the outcome is value added per *job* while the dose is *hours* saved, so shifts in weekly hours enter the outcome (Table 4's step from +1.16 to +0.86 changes the output concept, coverage and labor denominator together, so it doesn't isolate hours per job); and 158 cells (3.7% of 2019 jobs) are suppressed, 113 first in 2025, possibly not at random. The national event study below is per hour and unaffected by suppression.

# 5. Exploratory: the national per-hour event study

A national panel of 151 4-digit BLS industries, 2015–2025, measures output per *hour*. Each industry's 2019 occupation mix gives two exposures: RPS reported hours saved, and the task-exposure scores of Eloundou, Manning, Mishkin and Rock (human-rated beta). With 2019 job weights, the weighting that governs the headline, the two exposures correlate 0.63; unweighted, 0.38 (Section 7). Each is scaled so one unit is the gap between the 75th- and 25th-percentile industry:

```math
y_{it} = \alpha_i + \lambda_t + \sum_{k \neq 2022} \beta_k\, E_i\, 1[t=k] + \varepsilon_{it}
```

Year effects absorb the national pickup itself; only the *relative* movement of high- versus low-exposure industries identifies $\beta_k$. Weights are 2019 employment.

**Coverage limits external validity.** The 151 industries hold 43% of 2019 private employment, but only 16–23% of the employment in top-tercile-exposure industries. Colleges, physicians' offices, management of companies, computer systems design, credit intermediation, real estate and engineering services are among the largest exposed industries left out.

**Inference must allow broad-sector shocks.** Industries in the same broad sector share shocks, and some inherit identical staffing data. In a simulation that adds sector × year shocks of the estimated size to the actual exposures and weights, the industry-clustered test rejected a true null in 28–45% of draws at a nominal 10%. That rate describes the simulated design, not a measured error frequency for our estimate, but with an effective 4–6 of 12 broad sectors it rules out industry clustering. **All event-study intervals below are clustered by broad sector (12 clusters).** v1's industry-clustered intervals are not valid.

![](/home/marek/ai-labor-wt-p18b/papers/p18b_ai_use_productivity/analysis/rr_v3_2026-12-08/event_study_rps_sector.png){width=49%} ![](/home/marek/ai-labor-wt-p18b/papers/p18b_ai_use_productivity/analysis/rr_v3_2026-12-08/event_study_eloundou_sector.png){width=49%}

*Figures 1–2. Event study, RPS (left) and Eloundou (right) exposure. Points: gap between 75th- and 25th-percentile industries relative to 2022, % of output per hour. Bars: pointwise 90% intervals; shading: simultaneous (sup-t) 90% band over all ten years; both from the 12-sector wild cluster bootstrap-t.*

**Table 8. Event-study headline, 2023–25 average (% gap, 75th vs 25th percentile industry)**

| Quantity | RPS | Eloundou |
|---|---:|---:|
| Point estimate | +5.16 | +7.35 |
| Sector-clustered 90% interval (wild cluster bootstrap, 12 sectors) | −0.87 to +11.55 | +3.00 to +11.89 |
| Sector-clustered 95% interval | −1.94 to +12.77 | +1.94 to +13.06 |
| p (head = 0), sector-clustered, raw contrast | 0.24 | 0.03 |
| Leave one broad sector out, range of point estimates | +1.27 (food services out) to +7.28 (manufacturing out) | +5.18 (food services out) to +8.37 (wholesale out) |
| 2025 only | +5.86 | +10.14 |
| Output / hours | +3.31 / −1.75 | +5.83 / −1.42 |

**RPS doesn't survive.** With sector clustering its interval covers zero, and dropping food services cuts it to +1.3%.

**Eloundou survives sector clustering, and its sign survives every single-sector drop.** That establishes sign stability; we haven't computed intervals for the drops. The p-value of 0.03 applies to this raw contrast only; trend-adjusted contrasts have their own intervals (Table 9b). Most of the gap is output, not fewer hours. In the figures the leads are imprecise under sector clustering: their simultaneous band covers zero in every year, which is why the trend question below rests on the bound, not on the bands.

**Table 9. Raw and adjusted point estimates (% gap; 2023–25 average / 2025)**

| Specification | RPS avg | RPS 2025 | Eloundou avg | Eloundou 2025 |
|---|---:|---:|---:|---:|
| Raw | +5.16 | +5.86 | +7.35 | +10.14 |
| Excess over trend, drift from all 2015–21 leads ($M = 0$) | +5.60 | +8.31 | +3.47 | +6.03 |
| Excess over trend, drift from 2015–19 leads only ($M = 0$) | +5.54 | +8.57 | +3.04 | +5.45 |
| Excess over a GLS straight line fitted to 2015–19 leads | +6.09 | +7.28 | +3.61 | +4.43 |
| 2015–19 slope only, level shift allowed | +5.83 | +6.88 | +4.62 | +5.96 |
| Telework × year | +2.97 | +2.40 | +7.45 | +11.08 |
| Hiring surge 2019–22 (employment) × year | +4.46 | +5.14 | +6.60 | +9.50 |
| Hiring surge (hours) + telework × year | +2.53 | +1.93 | +6.69 | +10.39 |
| AI producers excluded / information sector dropped | +5.04 / +5.61 | | +7.44 / +7.88 | |
| Reference year 2021 (2022 dropped) | +5.10 | | +7.86 | |

The two "excess over trend" rows use Rambachan–Roth minimum-variance weights, which draw on the covariance between the leads and the post-2022 coefficients (all share the 2022 reference); the GLS row fits a line to the leads alone. Same leads, different weights, different answers. The look-2 pre-registration's archived 2025 analogues with its earlier v1 weights (+8.6% RPS, +5.5% Eloundou) are the 2015–19 minimum-variance row (with the final v2 weights of protocol v4.3 they are +5.9% and +5.8%); v2's "pre-pandemic" figures (+7.28%, +4.43%) are the GLS row.

The **hiring-surge companion** interacts each industry's 2019–22 employment (or hours) growth above its 2016–19 pace with year. Eloundou survives it: +6.6% on average and +9.5% in 2025. RPS falls to +4.5%, and to +2.5% with telework added. The surge measure correlates only +0.25 with Eloundou exposure.

**The pre-trend.** The Eloundou gap was −6.7% in 2015 and closed by about 1.3–1.8% a year before the pandemic. A pre-2020 placebo endpoint shows the trend is real: in 2018–19 the gap rose 2.3% against 2017, and removing the 2015–17 trend takes that to +0.06%.

**A correction to v2's Table 9b.** v2 called its target the excess over the "pre-2020 trend". Its $M = 0$ rows in fact estimated the drift from all 2015–21 leads, the look-1 estimator; only the curvature allowance $\bar M$ was calibrated on 2015–19. Table 9b now names, for every row, the leads that estimate the drift, the years that calibrate $\bar M$ and the source of the weights, and adds the 2015–19 estimator. It also replaces v2's rule (widen the interval by the worst-case bias on each side) with the bias-aware critical value of Rambachan and Roth, the folded-normal $cv_\alpha(b_M/\sigma)$, applied to the bootstrap-t distribution. The look-2 pre-registration uses the same rule. At $M = 0$ the two rules coincide.

**Table 9b. Excess over the trend, broad-sector-clustered (% gap per IQR; 95% intervals; WLS unless noted)**

| Drift leads; $\bar M$ calibration; weights | Target | $M$ | RPS | Eloundou |
|---|---|---|---:|---:|
| 2015–21; 2015–19; minimum-variance under the industry covariance | 2023–25 average | 0 | +5.6 (+0.7 to +10.7) | +3.5 (+0.4 to +6.6) |
| | | $0.5\bar M$ | −7.6 to +19.9 | −0.1 to +13.5 |
| | 2025 | 0 | +8.3 (+2.8 to +14.1) | +6.0 (+3.7 to +8.4) |
| | | $0.5\bar M$ | −8.4 to +22.7 | +0.4 to +17.7 |
| 2015–19; 2015–19; same rule (the look-2 estimator with its earlier v1 weights) | 2023–25 average | 0 | +5.5 (+1.0 to +10.3) | +3.0 (+0.4 to +5.7) |
| | | $0.5\bar M$ | −13.9 to +33.7 | −4.6 to +18.1 |
| | 2025 | 0 | +8.6 (+3.5 to +13.9) | +5.5 (+3.0 to +7.9) |
| | | $0.5\bar M$ | −16.5 to +42.5 | −4.0 to +22.0 |
| 2015–19; none; GLS straight line (Table 9) | 2023–25 average | 0 | +6.1 (−3.0 to +16.0) | +3.6 (−1.1 to +8.5) |
| | 2025 | 0 | +7.3 (+0.8 to +14.2) | +4.4 (+1.1 to +7.9) |
| Equal weights, 2015–19; 2015–19; same rule | average / 2025 | 0 | −0.4 to +7.1 / −0.8 to +10.3 | −1.1 to +1.8 / −0.9 to +5.0 |

$\bar M$ (hundredths of a log point per year²), frozen 2015–19 rule: 1.78 (RPS) and 0.74 (Eloundou). Intervals: sector wild bootstrap-t (12 clusters, Webb weights, CRV1 by sector, 9,999 draws); for $M > 0$ the critical value is the larger of the 95th percentiles of $|t^* + b_M/\mathrm{se}|$ and $|t^* - b_M/\mathrm{se}|$. The all-leads Eloundou 2025 interval at $0.5\bar M$ is −0.8 to +19.2 with v2's padding rule and −0.3 to +19.2 with the look-1 $\bar M$ (0.93). At $M = \bar M$ every interval covers zero. Weights come from the industry-level covariance; the 12-cluster covariance is near-singular. Code and tables: `analysis/rr_v3_2026-12-08/` (commit 74d16447).

**Reading.** With a straight-line trend ($M = 0$), both excesses exclude zero under either minimum-variance estimator: Eloundou +3.0% (2015–19 leads) to +3.5% (all leads) on average and +5.5% to +6.0% in 2025; RPS +5.5–5.6% and +8.3–8.6%. The GLS straight line is weaker: with sector inference both of its averages cover zero. Once the trend may bend by half the largest pre-2020 bend ($M = 0.5\bar M$), every average covers zero, and so does every 2015–19-estimator interval. The one exception is the Eloundou 2025 coefficient on the all-leads estimator, which now narrowly excludes zero; under v2's padding rule it narrowly missed. Equal weights on the 2015–19 estimator survive nowhere. The original v1 decision, with industry-clustered intervals, failed at 95%; Table 9b is a later exploratory rerun. So the Eloundou pull-ahead, the most robust pattern in the data (it survives sector clustering, the producers, telework and the hiring surge, and keeps its sign in every single-sector drop), partly continues a pre-2020 trend, and its excess survives only a straight-line trend, with one narrow exception. Look 2 tests it under a pre-registered rule.

**These intervals are provisional.** The 12-sector bootstrap-t hasn't been size-validated for these contrasts, and some are narrower than their industry-clustered counterparts. That can happen legitimately (projecting out a trend removes persistent sector level shifts), but with an effective 4–6 clusters CRV1 studentization can also understate the variance (MacKinnon, Nielsen and Webb 2023). A narrower interval doesn't establish calibration. The look-2 size simulation compared CRV1 with a cluster-jackknife (CRV3) studentization; neither met the protocol's pre-set size rule, so look 2 reports CRV3 intervals without labels.

**Scale, per year.** Projecting the trend leaves a 2025 excess of about +4.4% to +6.0%, depending on the estimator, built up over three years: roughly **1.5–2% a year** between an industry at the 75th and one at the 25th percentile of exposure. For scale only (one is a gap between industries, the other an economy-wide shift), P18's aggregate pickup over the 2005–22 pace is about 1.4 points a year in output per hour, and the 1995–2004 IT boom raised labor productivity growth by about 1.5 points a year (Oliner and Sichel 2000; Jorgenson, Ho and Stiroh 2008). The gap applies to the more exposed part of the 43% of employment covered. These comparisons do not identify the national effect. Reported AI time savings can account for only about 3% of the raw 2025 gap (Section 6).

# 6. The plausibility ceiling

How large could the Eloundou gap be if it came only from reported AI time savings turned into output? We project each industry's RPS savings on its Eloundou exposure with the same 2019 job weights. Across the Eloundou IQR, fitted savings differ by 0.38 points of hours [90%: 0.25, 0.52]. At full conversion (0.79 of saved hours), that implies a 2025 productivity gap of at most about **0.30%** [0.19, 0.41], or 0.20% for the 2023–25 mean under a linear adoption ramp. On matched horizons the observed gap is **about 34 times** the ceiling in 2025 (10.14 / 0.30) and **about 37 times** for the 2023–25 mean (7.35 / 0.20). Reported savings could explain about 3% of the 2025 gap. If adoption had been complete from early 2023, a separate and less plausible scenario, the mean's ceiling would be the full 0.30% and the multiple 24. (v1's ceiling, 0.47%, used the RPS IQR, which sorts different industries.) These are plausibility calculations under a conversion assumption; they don't estimate the share of the gap caused by AI.

They are strong evidence that most of the Eloundou gap is not reported AI time savings converted to output. Other channels could raise AI's true contribution above the ceiling:

1. **Quality and new tasks.** Better output, or tasks that weren't done before, that deflators register as real output without fewer hours.
2. **Invisible enterprise automation.** Back-end AI (claims processing, routing, fraud scoring, self-service bots) raises output per hour without surviving workers logging "hours saved".
3. **Bottlenecks and complementarity.** Speeding up a bottleneck task can free complementary capital and staff, so gains scale with more than one worker's saved time.

A gap 34–37 times the ceiling is implausible for these channels alone, given modest firm adoption rates in BTOS. The likelier reading is that something other than AI sorted industries by task content: the continuing pre-2020 trend (cloud software and automation diffusion), the post-2022 hiring correction and rate shock, or demand and price shifts that held back low-exposure services. Task-level studies such as customer-support deployments (Brynjolfsson, Li and Raymond 2025) show a mechanism but can't calibrate a national ceiling.

# 7. Two lenses: actual use versus task potential

RPS measures *actual reported use*: hours workers say AI saved them in 2025, assigned at the level of 22 SOC major groups. That makes it coarse: every industry gets the same savings for, say, all office and administrative workers. Eloundou measures *task potential* at the detailed-occupation level. Across the 151 industries they correlate 0.38 (0.63 with job weights).

Coarseness doesn't explain the gap. Rebuilding Eloundou at RPS's major-group resolution *lowers* the correlation to 0.29 (0.55 weighted), while the rebuilt and detailed Eloundou scores correlate 0.91. Across the 22 major groups themselves, the two measures correlate 0.66. RPS ratings are also repeatable: split-wave reliability across industries is 0.90–0.93 (Spearman–Brown), and correcting for it raises the correlation only to 0.40. So the two measures differ in substance, not just noise, although reliability can't rule out systematic measurement differences. Reported use may miss enterprise automation (Section 6), adoption may lag potential, or task potential may proxy for things that aren't AI use. Common 2019 staffing shares don't make the 2025 reported savings exogenous: faster-growing sectors may have taken up AI faster. We report both measures with equal prominence.

# 8. Related literature

Massenkoff and McCrory (2026, Anthropic) build an "observed exposure" measure from actual AI usage across occupations. They find no systematic rise in unemployment in exposed occupations and suggestive evidence of slower hiring of younger workers into them. That fits our caveat that hiring can adjust before productivity or unemployment moves. Yin and Ogut (2026) show that platform selection shapes occupation exposure measured from usage logs. Their point bears on log-derived measures like observed exposure; extending it to survey-reported savings such as RPS would need a separate argument. We cite both as literature only and don't use their data. Disclosure: Massenkoff and McCrory is Anthropic work, and this study was carried out with Claude, an Anthropic model.

# 9. What it means, and what it doesn't

**In brief.** Industries with greater task exposure recorded a larger productivity gain after 2022. Using pre-pandemic leads and a straight-line trend, the estimated excess averaged about 3% across 2023–25. Its interval includes zero when the counterfactual trend can bend modestly. The registered tests of reported AI use remain too imprecise to resolve a gain of the size implied by reported time savings.

**For productivity.** In the industries we observe, higher task exposure predicted a larger productivity gain after 2022. Part of the gap predates that year, and the estimated excess includes zero under modest departures from a straight-line trend. The registered tests of reported use remain too imprecise to resolve an effect at the time-savings benchmark. The fixed-weight matched index accelerates only because four producer industries do, and the task-exposure gap is far too large to be reported time savings alone.

**For workers.** These data don't establish whether AI is displacing workers. A job-weighted index describes the industry of a randomly sampled baseline job, not individual workers. The producers' slower employment growth is a labor-market fact whatever its cause, but they kept adding output. Displacement needs worker-level evidence on hiring, separations and earnings, which we don't have.

**For AI revenue (hypothesis).** Output-weighted gains sit in a few industries, mostly the producers, plus finance and chemicals. One possibility is that a small number of token-heavy users carry substantial AI revenue without broad productivity gains. We have no spending or usage data to test this.

**Caveats.** Three years of data. Doses that vary mainly across 6–7 effective sectors. A national panel covering 43% of employment and under a quarter of the most exposed jobs. A cross-section can't see gains spread evenly across industries. Adoption is rising quickly, and early data is not a forecast.

# 10. Methods for non-specialists

> **Box: what a panel can and cannot see**
>
> *What the fixed effects remove.* State intercepts remove anything common to all industries in a state. In the event study, industry effects remove permanent level differences, and year effects remove anything common to all industries in a year, including the national pickup itself.
>
> *Where the identifying variation comes from.* What's left is the comparison between cells (or industries) with more and less AI exposure. Occupation mix is mainly an industry trait, so most dose variation is *across industries*.
>
> *Why many rows are not many observations.* The state panel has 2,350 cells, but cells in the same sector share shocks; in effect there are 6–7 independent sectors. The event study has 151 industries, but they behave like 4–6 broad sectors. The quarterly panel has 284 rows over only 7 quarters. Treating rows as independent overstates precision badly, as the 28–45% false-rejection rate in the event-study simulation shows.

**Why the wild cluster bootstrap.** With few clusters, textbook clustered standard errors are unreliable. In our pre-freeze simulation, the analytic test with t(17) critical values rejected a true null in 17–26% of draws at a nominal 10%; a wild cluster bootstrap that redraws one sign per sector rejected 8–10%, and its 90% intervals covered 88–89% of the time.

**Why not Driscoll–Kraay.** Driscoll–Kraay standard errors allow correlation across units and over time, but they average over periods and need a long time dimension (Driscoll and Kraay 1998; Hoechle 2007). The quarterly panel has 7 quarters, and the annual panel collapses time into one acceleration per cell. Short panels with serial correlation are where conventional inference fails (Bertrand, Duflo and Mullainathan 2004); for few clusters the recommended tool is the wild cluster bootstrap (MacKinnon, Nielsen and Webb 2021).

**Multiple testing.** The frozen combined panel splits a 10% budget across its two looks by Bonferroni: 2% at look 1, 8% at look 2, with Holm across the two doses within a look. The look-2 event study was registered as a separate family at 5%; its simulation rule selected descriptive reporting, so it gives no tests (Section 12). Exploratory results carry no correction and decide nothing.

# 11. The sanity record and the code fix

**Table 10. Pre-set sanity checks (failures reported as they came out; none changes a label)**

| Check | Result |
|---|---|
| Cell count and weights | Fail: 2,350 of 2,508 cells; 3.7% of 2019 jobs lost, mostly to 2025 suppressions |
| Matched aggregate vs national break | Fail: −0.36 against a band of +0.4 to +2.4; bridged in Table 4 |
| Dose coverage | Pass |
| Blind loading (no post-2022 row before the freeze) | Pass |
| Bootstrap | Fail on a strict flag: fallback variance in 7.5% of draws, all from one registered companion (RPS within-industry part); 0% in the headline inversions; no grid-edge endpoints |
| Two-seed reproducibility | Fail on a strict flag: identical estimates; p-values differ by 0.5–1.1 pp |
| Controls vs 2010–19 fits | Fail: producer dummies flip from negative to large positive; pandemic control stable (0.08 vs 0.11) |

**The NAICS 2022 bug (disclosed).** From 2022, QCEW files use NAICS 2022 codes (511 → 513, 515 → 516), while BEA's state lines use NAICS 2017. Our crosswalk listed only the 2017 codes, so publishing and broadcasting/telecom failed the disclosure rule in every state, dropping 100 cells (1.5% of 2019 jobs). We added the mapping and a test and reran the frozen specification unchanged: cells rose from 2,250 to 2,350 and the sanity statistic moved from −0.39 to −0.36. The fix restores rows but not the 519130 level break (Section 4.3). National private employment growth from our files matches BLS within 0.05 pp in every year 2014–2025.

# 12. Next

The combined panel follows its registered 8% second-look rule. For the national event study, v4.3 reports both 2026 targets for each exposure with approximate CRV3 intervals. Its simulation rule selected descriptive reporting. The two 2026 targets are the 2026 level above the pre-2020 trend and the 2026 excess increment (printed beside the raw change from 2025); the required companion adds hiring-surge and telework controls and drops the AI producers. Both looks run on the first BLS release that includes 2026 for every industry group, expected in September 2027. The event-study pre-registration (`p18b_look2_event_study_prereg_v4.3.md`) is a **validated draft** until the author approves and tags its freeze; its weights are `analysis/look2_weights_v2_2026-12-08/look2_weights_v2.json` (commit 0629f753), and the validation record is `p18b_look2_validation_record.md`. The look-1 freeze record is `p18b_freeze_record_2026-12-07.md`.

# References

- Bertrand, M., E. Duflo and S. Mullainathan (2004). "How Much Should We Trust Differences-in-Differences Estimates?" *Quarterly Journal of Economics* 119(1): 249–275.
- Bick, A., A. Blandin and D. J. Deming (2024). "The Rapid Adoption of Generative AI." NBER Working Paper 32966; St. Louis Fed Real-Time Population Survey (2025 waves).
- Brynjolfsson, E., D. Li and L. Raymond (2025). "Generative AI at Work." *Quarterly Journal of Economics*.
- Driscoll, J. C. and A. C. Kraay (1998). "Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data." *Review of Economics and Statistics* 80(4): 549–560.
- Eloundou, T., S. Manning, P. Mishkin and D. Rock (2024). "GPTs are GPTs: Labor market impact potential of LLMs." *Science* 384(6702): 1306–1308.
- Hoechle, D. (2007). "Robust Standard Errors for Panel Regressions with Cross-Sectional Dependence." *Stata Journal* 7(3): 281–312.
- Jorgenson, D. W., M. S. Ho and K. J. Stiroh (2008). "A Retrospective Look at the U.S. Productivity Growth Resurgence." *Journal of Economic Perspectives* 22(1): 3–24.
- MacKinnon, J. G., M. Ø. Nielsen and M. D. Webb (2021). "Wild Bootstrap and Asymptotic Inference with Multiway Clustering." *Journal of Business & Economic Statistics* 39(2): 505–519.
- MacKinnon, J. G., M. Ø. Nielsen and M. D. Webb (2023). "Cluster-robust inference: A guide to empirical practice." *Journal of Econometrics* 232(2): 272–299.
- Massenkoff, M. and P. McCrory (2026). "Labor market impacts of AI: A new measure and early evidence." Anthropic Economic Research, March 2026. (Title as given by a reviewer; not verified against the source.)
- Oliner, S. D. and D. E. Sichel (2000). "The Resurgence of Growth in the Late 1990s: Is Information Technology the Story?" *Journal of Economic Perspectives* 14(4): 3–22.
- Rambachan, A. and J. Roth (2023). "A More Credible Approach to Parallel Trends." *Review of Economic Studies* 90(5): 2555–2591.
- Yin, M. and B. Ogut (2026). "Who Uses AI? Platform Selection and the Measurement of Occupational AI Exposure." arXiv:2605.21743. (Authors and title as given by a reviewer; not verified against the source.)
