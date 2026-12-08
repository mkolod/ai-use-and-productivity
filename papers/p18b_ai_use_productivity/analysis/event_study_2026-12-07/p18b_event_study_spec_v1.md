---
title: "P18b national industry event study: specification v1"
date: 2026-12-07
---

**Status.** Exploratory, not pre-registered. This design was chosen on 2026-12-07, after the frozen look-1 outcomes had been seen. It doesn't replace or amend the frozen look-1 analysis, whose outputs stay untouched. It is written down and committed before any estimate is computed, and it is run once as written. Nothing below changes after the run.

## Data and sample

- **Outcome source.** BLS labor productivity for detailed industries (release of 2026-09-24, sheet MachineReadable, basis "All workers"): the real sectoral output index, the hours-worked index, and employment (thousands of jobs).
- **Years.** 2015 through 2025, the latest year in the release. Reference year 2022.
- **Industry set.** One mutually exclusive set at a single NAICS depth: the 4-digit industries with complete output, hours and employment in every year 2015–2025. Rule: the deepest depth at which the complete industries hold at least 95% of that depth's 2019 employment. That is 4-digit (151 of 160 industries, 95.5% of 2019 employment; 5-digit reaches 75%, 6-digit 67%). The nine dropped industries lack 2024 or 2025 output. Industries without a 2019 OEWS staffing match are dropped and listed. These coverage facts were computed before any outcome regression.
- **Weights.** 2019 BLS employment of the industry.

## Exposure

$E_i = \sum_o w_{io,2019}\, e_o$, with $w_{io,2019}$ the occupation's share of the industry's May 2019 national OEWS employment (4-digit file; where OEWS publishes only an aggregate of 4-digit industries, every member takes the aggregate's staffing). Shares are renormalized over occupations with a score; the covered share is reported.

- **(a) RPS:** $e_o = h_o$, hours saved (% of work hours) by SOC major group, pooled equally over the four 2025 waves, the same $h_o$ as the frozen dose.
- **(b) Eloundou:** $e_o$ = human-rated beta, O*NET-SOC codes averaged to 6-digit SOC, matched to OEWS detailed occupations.

Each $E$ is divided by its 2019-employment-weighted interquartile range over the industry set, so a one-unit change is a 75th-versus-25th-percentile contrast. Weighted quantile: the smallest value whose cumulative weight share reaches the percentile.

## Equation

```math
y_{it} = \alpha_i + \lambda_t + \sum_{k \neq 2022} \beta_k\, E_i\, 1[t=k] + \varepsilon_{it}
```

$y_{it} = \ln(\text{output index}_{it}) - \ln(\text{hours index}_{it})$, log output per hour built from the two published series, so the output and hours regressions subtract exactly. Estimated by WLS with 2019 employment weights (main) and with equal weights. Each $\beta_k$ is reported as $100(e^{\beta_k}-1)\%$.

**Headline:** the average $\bar\beta = (\beta_{2023}+\beta_{2024}+\beta_{2025})/3$, reported as a percent level gap for the IQR contrast.

## Inference

Wild cluster bootstrap by industry, unrestricted (residuals from the estimated model), Webb six-point weights, B = 9,999, seed 20261207. Intervals are bootstrap-t: CRV1 standard errors (with the $G/(G-1)\cdot(N-1)/(N-K)$ correction) recomputed in each draw. Pointwise 90% and 95% intervals per coefficient and for $\bar\beta$; simultaneous 90% and 95% sup-t bands over all ten event-time coefficients. Pre-trend summary: the sup-t statistic over the seven lead coefficients (2015–2021) against its bootstrap distribution, and the simultaneous band over the leads. Intervals are converted to percent at the endpoints.

## Companions (all same sample, weights and bootstrap unless stated)

1. **Output and hours.** The same regression on $\ln$ output index and $\ln$ hours index; the output coefficient minus the hours coefficient equals the productivity coefficient (checked numerically).
2. **Excluding AI producers.** Drop the 4-digit industries inside the four frozen AI-producing lines: NAICS 334 (computer and electronic products), 511 (publishing, including software), 518 (data processing) and 5415 (computer systems design). Exposure scaling kept from the full set.
3. **Leave one industry out.** Headline re-estimated dropping each industry in turn; range reported, with the industry at each end. No bootstrap.
4. **Telework.** Add $\sum_{k\neq 2022}\gamma_k\, TW_i\, 1[t=k]$, with $TW_i$ the staffing-weighted Dingel–Neiman teleworkable share (O*NET-SOC averaged to 6-digit SOC), rescaled by its weighted IQR. Run only if the scores are held locally (they are: pull of 2026-11-05).
5. **Reference 2021.** Drop 2022 observations and use 2021 as the reference year; headline is still the 2023–2025 average.

Companions 1, 2, 4 and 5 are run for both exposures with WLS; the equal-weight version is run for the main equation only.

## Reporting

`tables.md` and `results.json` in `analysis/event_study_2026-12-07/`, plus one event-study figure per exposure (point estimates with pointwise 90% intervals and the simultaneous 90% band). Magnitudes in text; intervals only in tables. No result decides anything in the frozen paper; any use of these numbers is labeled exploratory.

## Addendum (follow-ups), 2026-12-07

**Status.** Exploratory, not pre-registered. Four follow-up checks asked for after the event study and the industry-contribution note had been seen. Written and committed before any of them is computed; run once as written. They don't change the frozen look-1 outputs, the event-study outputs above, or any pre-set pass/fail. Outputs go to the new directory `analysis/followups_2026-12-07/`; the write-up is `p18b_followups_v1.md`. Same data, weights, seed (20261207), B = 9,999 and Webb wild cluster bootstrap as above unless stated.

**1. AI producers: output versus jobs.** Descriptive, no inference.

- *State-panel lines.* The four AI-producing BEA lines (19, 46, 49, 62), national rows as in the industry-contribution note: real value added (SAGDP9) and QCEW private employment, with the NAICS 2022 fix. Growth 100·Δln. Acceleration = 2023–25 mean minus 2014–19 mean. Productivity acceleration = value-added acceleration − employment acceleration (exact). Reported per line and for the four together (2019 nominal value-added weights, as in the note).
- *Event-study industries.* The seven producer 4-digit BLS industries (3341–3345, 5111, 5112): real sectoral output, hours and employment from the same BLS release, same windows. Output-per-hour acceleration = output acceleration − hours acceleration (exact); employment acceleration reported beside hours. Per industry and 2019-employment-weighted.
- Also reported: annual employment growth 2022–2025, to show the 2023 tech hiring correction.
- *Reading rule, fixed now.* "Output-led" if the output acceleration is at least half of the productivity acceleration and positive; "jobs-led" if the employment (hours, for BLS) deceleration is more than half; otherwise "mixed".

**2. Exposure terciles (event study).** Replace $E_i$ with two indicators, top tercile $T_i$ and bottom tercile $L_i$ (middle tercile is the reference), each interacted with year dummies (2022 omitted), in the same two-way FE equation. Tercile cutoffs: 2019-employment-weighted 1/3 and 2/3 quantiles over the 151 industries (the same weighted-quantile rule as the IQR scaling), used for both WLS and equal weights. Headline: the top-minus-bottom contrast $\beta^T_k - \beta^L_k$, per year and averaged over 2023–25, in percent; also top-vs-middle and bottom-vs-middle averages. Same bootstrap-t intervals (pointwise 90/95%, simultaneous sup-t bands over the ten contrasts, lead sup-t pre-trend test). Both exposures, WLS and equal weight.

**3. Drops.**

- *State panel* (frozen look-1 annual equation: 2,350 cells, state FE, EmpShock, producer dummies, 2019-employment weights, sector wild-cluster restricted bootstrap with the frozen seed and draws; nominal 90% intervals). (a) Drop the information sector, NAICS 51 (lines 46–49); the dummies for lines 46 and 49 drop out. (b) Separately, drop the top-5 tech-hub states, defined by rule: the five states with the largest share of 2019 matched-cell employment in the four AI-producing lines. The list is reported. RPS and BTOS gradients, with the frozen gradients beside them.
- *Event study.* Drop the NAICS 51 4-digit industries only; exposure scaling kept from the full set. Both exposures, WLS and equal weight.

**4. Trend-continuation bound (event study).** Rambachan and Roth (2023) smoothness restriction $\Delta^{SD}(M)$: the bias path $\delta_t$ (with $\delta_{2022}=0$) has every second difference, 2016–2024, bounded by $M$ in absolute value. $M \in \{0, 0.5, 1\} \times \bar M$, with $\bar M$ the largest absolute second difference of the estimated leads (2015–2021 and the reference zero). Targets: the 2023–25 average and the 2025 coefficient. Inputs: the event-study point estimates and the covariance of the 9,999 wild-bootstrap coefficient draws. Inference: the fixed-length confidence interval (FLCI) of Rambachan and Roth, the method honestdid recommends for $\Delta^{SD}$: the affine estimator $l'\hat\beta_{post} - w'\hat\beta_{pre}$ whose half-length $\sigma_w\, cv_\alpha(\text{max bias}_w/\sigma_w)$ is smallest, with $cv_\alpha(t)$ the $1-\alpha$ quantile of $|N(t,1)|$, max bias from the polytope, and $w$ optimized by minimizing variance under a bias cap over a grid of caps. Implemented directly in Python (no honestdid package for Python is held; R's HonestDiD is not installed), documented in the code and the write-up. Also reported: the identified set given the point estimates (linear programs). 90% and 95%. Both exposures; WLS (main) and equal weight. Percent conversion at the endpoints. *Survival rule, fixed now:* the excess "survives" at a given $M$ if the 95% FLCI for the 2023–25 average lies above zero.
- *Descriptive comparison.* OLS line through the seven leads (2015–2021, with intercept), extrapolated to 2023–2025; the excess is the coefficient minus the extrapolated value, with a standard error from the bootstrap covariance. Descriptive only.
