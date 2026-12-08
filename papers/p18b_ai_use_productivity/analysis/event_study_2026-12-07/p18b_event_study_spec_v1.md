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
