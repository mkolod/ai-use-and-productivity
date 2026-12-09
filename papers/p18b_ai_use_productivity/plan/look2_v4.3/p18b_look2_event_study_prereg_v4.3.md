---
title: "P18b look 2: pre-registration of the national industry event study, v4.3 (validated draft; approval and tag pending)"
date: 2026-12-08
---

**In plain terms.** Look 2 will be descriptive. The protocol let it attach "positive" or "negative" labels only if, in simulation, its procedure gave false labels in no more than 7.5% of no-effect cases on two separate seeds; the final design reached 7.6% on the second seed, so, as the rule says, the September 2027 report will give estimates and intervals but no labels and no verdicts. Little is lost: even if AI-exposed industries kept diverging at their historical pace, the labeled test would almost never have confirmed it. What will be printed is how far the 2026 productivity level of the more AI-exposed industries sits above their pre-2020 trend, how much that gap changed in 2026, and how uncertain both numbers are; none of it can attribute the gap to AI or speak for industries outside the 151 covered.

**Status: validated draft; approval and tag pending.** Version 4.3, written 2026-12-08. v4.3 is an editorial revision of v4.2 after the review of v4.2 (Review A): it changes no rule, weight, threshold, simulation or number; it fixes the reference-test count, carries both coverage ranges into the reporting template, states which interval endpoints are printed when the two searches disagree, and defines the 2025 comparison for the increment (response `p18b_look2_v4.2_response.md`). It stays a draft until the author explicitly approves the freeze; the freeze record will then give this protocol's commit hash and tag, the frozen weights `analysis/look2_weights_v2_2026-12-08/look2_weights_v2.json` (SHA-256 `84f8b3fbc3de0a37d6c90507b9eb9ae32fc59d896d93f931ed53f60633b76ed7`, commit 0629f753, with the all-leads companion arrays), the validation record (`p18b_look2_validation_record.md`; outputs commit 0492d83a), the archived 151 industry codes, exposure scales, 2019 weights, producer code list, telework and surge inputs, and the data cutoff (no BLS vintage containing 2026 opened). The superseded v1 weights stay on record unchanged (`analysis/rr_v3_2026-12-08/look2_weights_v1.json`, commit 74d16447, SHA-256 `3140e7f7…d0d4ec`); v1–v4.2 stay unchanged as superseded drafts. After the freeze, any change is a dated amendment; none is possible once the trigger release has been downloaded.

## Amendment history and outcome

**History, in one paragraph.** v3 pre-registered an unrestricted 12-sector wild cluster bootstrap and a size rule: the simulated familywise false-label rate at a nominal 5% had to be at most 7.5%. It failed (12.5% with CRV1, 10.8% with CRV3), because 12 unequal clusters are too few for that bootstrap. The author amended the inference to the restricted (null-imposed) bootstrap (v4) and added a predeclared confirmation seed; v4 passed narrowly with CRV3 (7.5%, 150 of 2,000 panels on the confirmation seed) but had very low power. To raise power, the author then changed the weights to v2 (chosen under the industry covariance plus modeled sector × year shocks) and let the required companion pass on its 90% interval (v4.2). v4.2 failed the same size rule narrowly, so look 2 is descriptive. **All of this happened on archived and simulated data, before any 2026 data existed.** One sentence for any report: *"The originally specified bootstrap exceeded its size tolerance; before any 2026 outcomes existed we amended the procedure twice, and the final version narrowly missed the same pre-set size rule, so look 2 reports estimates and intervals without significance labels."*

**The v4.2 result (Table A).** Worst familywise false-label rate over all pre-registered null configurations, both shock sizes and both persistence designs; 2,000 panels per seed, B = 999, restricted bootstrap; in % with exact binomial 95% intervals:

| Studentization | Main seed (20261207) | Confirmation seed (20261208) | Passes both? |
|---|---|---|---|
| CRV1 | 6.2 [5.2, 7.4] | 7.8 [6.7, 9.1] | no |
| CRV3 | 6.5 [5.4, 7.6] | 7.6 [6.5, 8.8] (152 of 2,000) | no |

Every worst case is the global null with persistent sector shocks at the archived size. Both studentizations exceed 7.5% on the confirmation seed, so under the pre-set rule **no labels or verdicts are given; look 2 is descriptive.**

**How to read the failure.** v1 weights "passed" at 150 of 2,000 and v2 weights failed at 152 of 2,000. The versions straddled the operational threshold. These simulations do not establish a meaningful difference in their underlying error rates: the two exact binomial intervals almost coincide (6.4–8.7% and 6.5–8.8%), and because the weights changed while the seeds were reused, overlapping marginal intervals cannot identify the cause of the two-panel difference either. The right summary is that the procedure's realized familywise size is about 6–8% under the global null in both versions, against a nominal 5%. The main driver is Eloundou's step-1 test, which falsely labels 3.6–5.0% of null panels at a nominal 2.5% (CRV3, all four noise designs, both seeds; RPS 1.6–2.7%). The binomial intervals are Monte Carlo uncertainty for one simulated cell, not a bound on real-world error.

**Why the author applied the rule rather than revert to v1 or amend a third time.** The rule was fixed before the result and says what happens on a fail; explanations do not change a pre-set pass/fail. Reverting to v1 would mean picking, after the fact, whichever version happened to land under the line, when the two differ by two panels in 2,000. The versions straddled the operational threshold. These simulations do not establish a meaningful difference in their underlying error rates. A third, size-calibrated amendment (for example, critical values tuned to hit 5% in the simulation) would be a further change made after seeing a failure, and its calibration would rest on the same simulated noise model whose realism is the open question. The cost of applying the rule is small: power was low enough that the labels would almost always have read "Undetermined", while the estimates and intervals carry the information either way.

**Disclosure.** This study exists because of results already seen. The look-1 event study (exploratory) found that industries more exposed to AI raised output per hour faster in 2023–25 than less exposed ones: +5.2% (RPS) and +7.4% (Eloundou) for a 75th-versus-25th-percentile contrast. Every choice below was made with those results in view: the telework control in the required companion (chosen knowing that at look 1 it cut the RPS gap from +4.46% to +2.53% while Eloundou held at +6.69%), the bias-aware critical value, the frozen weights and both amendments. The years 2015–2025 are reused; only 2026 is new. The 2026 level is measured relative to 2022 and so **partly carries the gap already seen**: on the archived data with the v2 weights the 2025 level lies above the 2015–19 trend at $M = 0$ by +5.9% (RPS) and +5.8% (Eloundou), with v4.2 97.5% intervals −15.7 to +45.8 and −8.6 to +12.2 (with v1 weights +8.6% and +5.5%; validation record §1b). Only the 2026 change is identified by the new data, and even it uses the 2025 coefficient and the earlier leads.

## Targets

For each exposure, RPS and Eloundou:

- **2026 level above trend**, $\theta_1 = \beta_{2026} - \delta_{2026}$: the 2026 coefficient (relative to 2022) minus the counterfactual drift allowed by the smoothness restriction.
- **2026 excess increment**,

```math
\theta_2 = (\beta_{2026} - \beta_{2025}) - (\delta_{2026} - \delta_{2025}),
```

the new-year change in the gap beyond the counterfactual annual drift, printed beside the **raw increment** $\beta_{2026} - \beta_{2025}$. Only the raw change is described as the gap "widening" or "narrowing"; the two can differ in sign (a 1% widening against 2% drift is about a 1% shortfall). Both are always printed; there is no gate.

- **Pooled mean** $\tfrac14\sum_{k=2023}^{2026}\beta_k$, three-quarters of it years already seen.

Each target is estimated at $M = 0$ and $M = 0.5\bar M$, with 90% and 97.5% intervals.

## Data, sample, release trigger and version bridge

- **Trigger.** The first BLS vintage in which both detailed-industry productivity groups (manufacturing and mining; selected services) include 2026. Both files are downloaded the same day; all years 2015–2026 come from them; release dates and SHA-256 hashes are recorded. Expected September 2027.
- **Series.** Sheet MachineReadable, basis "All workers": real sectoral output, hours, employment. $y_{it} = \ln(\text{output}_{it}) - \ln(\text{hours}_{it})$, 2015–2026, reference 2022.
- **Industries.** The same 151 four-digit industries as look 1, no additions: 43% of 2019 private employment and only 16–23% of top-tercile Eloundou employment. Results describe the covered industries, not the private economy.
- **Dropout.** An industry missing because its group's file isn't out yet is never dropped: the run waits. An industry *drops out* only if a released file lacks its output, hours or employment for some year, or BLS redefines it so the series breaks. Dropouts are listed with 2019 employment and exposures.
- **Coverage flag.** Every estimate carries a flag if survivors hold less than 90% of the 151 industries' 2019 employment, or less than 90% of the retained exposure mass $\sum_{i \in S} w_i (E_i - \bar E)^2 / \sum_{i=1}^{151} w_i (E_i - \bar E)^2$ for either exposure ($w_i$ the unnormalized frozen 2019 employment, $\bar E$ the frozen 151-industry weighted mean). The run goes ahead either way.
- **Weights.** Primary: the frozen look-1 2019 employment weights. Revised 2019 weights from the new release: companion.
- **Version bridge** (2023–25 average and 2025 coefficient): (1) look-1 code, archived vintage, 151 industries, 2015–25; (2) the archived vintage restricted to the survivors; (3) the new vintage on the same survivors, 2015–25 (revisions); (4) step 3 plus 2026 = **the primary run**. The revised-weight companion branches from step 3.

## Exposures, equation and trend bound

$E_i = \sum_o w_{io,2019}\, e_o$ with the frozen look-1 May 2019 OEWS staffing file. **RPS**: hours saved by SOC major group, pooled over the four 2025 waves (the frozen look-1 dose). **Eloundou**: human-rated beta, averaged to six-digit SOC. Each $E_i$ is divided by its frozen-weight interquartile range over the 151.

```math
y_{it} = \alpha_i + \lambda_t + \sum_{k \neq 2022} \beta_k\, E_i\, 1[t=k] + \varepsilon_{it}
```

WLS with the frozen 2019 weights (equal weights: companion). Arithmetic is on the log scale; displayed figures are $100(e^x - 1)\%$, converted at interval endpoints.

**Smoothness restriction** (Rambachan and Roth 2023): the drift path $\delta_t$, $\delta_{2022} = 0$, has every second difference over 2015–2026 bounded by $M$ (hundredths of a log point per year²). $\bar M$ is fixed from the archived 2015–19 leads: RPS 1.780 (equal weights 2.913); Eloundou 0.739 (2.113). Estimates are printed at $M \in \{0, 0.5\bar M\}$, and at $\bar M$ as a further magnitude. $M = 0$ assumes a straight-line counterfactual through 2022; $0.5\bar M$ allows curvature.

**Bias bound.** Order the event years $2015,\dots,2021,2023,\dots,2026$. Let $D$ be the $10\times 12$ second-difference matrix on 2015–2026 with the 2022 column deleted ($10\times 11$), and $P = D^{+}$. Every drift path allowed at $M$ is $\delta = Ps + c\,\ell$ with $|s_j| \le M$ and $\ell_k = k - 2022$; the weights satisfy $g'\ell = 0$, so the worst-case bias of $\hat\theta = g'\hat\beta$ is

```math
b_M = \max_{|s_j|\le M} g'Ps = M\,\lVert P'g\rVert_1,
```

attained by $s = M\,\mathrm{sign}(P'g)$ (implementation `p18b_followups.SD`, hash-checked against the frozen JSON to $10^{-8}$).

## Estimator: frozen weights v2

$\hat\theta = l'\hat\beta_{post} - w_M'\hat\beta_{pre}$, with $\hat\beta_{pre}$ the **2015–19 leads only** and $l = (1)$ on 2026 for the level, $l = (-1, +1)$ on (2025, 2026) for the increment. The weights minimize the Rambachan–Roth half-length at $\alpha = 2.5\%$ (at $M = 0$: the minimum-variance weights subject to $g'\ell = 0$) under

```math
\Sigma_{v2} = \Sigma_{ind} + \Sigma_{sec}, \qquad \Sigma_{sec} = \tau^2 \kappa\, T' R\, T, \quad R_{tt'} = \rho^{|t-t'|}, \quad \kappa = \textstyle\sum_s \big(\sum_{i \in s} h_i\big)^2 .
```

$\Sigma_{ind}$ is the archived industry-level wild bootstrap covariance of the look-1 coefficients (9,999 draws, seed 20261207), extended to 2026 by a fixed rule, with the smallest ridge that makes it positive definite. $\Sigma_{sec}$ is what sector × year shocks add: industries in a broad sector share that sector's shock each year, SD $\tau = 3.87$ log points (one-way ANOVA of the archived residuals on sector-year cells), AR(1) $\rho = 0.8$ (the archived sector-cell autocorrelation); $h$ is the cell's weighted cross-sectional slope row, so $\mathrm{Var}_{sec}(g'\hat\beta) = \tau^2\kappa\,\tilde g' R \tilde g$ exactly. The v1 weights, chosen under $\Sigma_{ind}$ alone, oscillated and amplified sector shocks and revisions; v2 keeps every v1 constraint, target and $M$. Code: `p18b_look2_weights_v2.py` (commit 0629f753), which also re-derives v1 exactly. The equal-weight companion uses the JSON's equal-weight cells; the all-leads companion uses its own v2-rule weights on 2015–21 (`all_leads_2015_21`); every other companion reuses the primary arrays, which keeps the bias bound valid because $E_i$ is among the regressors in every specification.

**Table 1. Frozen weights v2, WLS (v1 for comparison; full arrays in the JSON)**

| Target | $M$ | v2: $w$ on 2015–2019 | Bias bound (pp) | v1: $w$ on 2015–2019 | Simulated SD, v2 / v1 |
|---|---|---|---:|---|---|
| RPS, level | 0 | −0.875, −0.235, +0.499, −0.316, +0.769 | 0 | −0.186, −2.645, +4.521, −4.621, +3.015 | 4.38 / 7.68 |
| | $0.5\bar M$ | 0, 0, 0, −0.417, −0.778 | 13.20 | 0, −0.217, +0.435, −0.217, −1.333 | 4.83 / 5.12 |
| RPS, increment | 0 | −0.186, −0.048, +0.077, −0.043, +0.127 | 0 | −0.047, −0.470, +0.621, −0.588, +0.466 | 1.62 / 1.86 |
| | $0.5\bar M$ | 0, 0, 0, 0, −0.333 | 4.45 | same | 1.77 / 1.77 |
| Eloundou, level | 0 | −0.953, −0.081, +0.319, −0.218, +0.811 | 0 | −0.949, −0.513, +0.230, −0.471, +2.152 | 4.36 / 5.28 |
| | $0.5\bar M$ | 0, −0.443, +0.217, −0.809, +0.270 | 6.85 | 0, −0.702, +1.404, −2.563, +1.148 | 4.37 / 4.90 |
| Eloundou, increment | 0 | −0.238, −0.025, +0.075, −0.007, +0.156 | 0 | −0.269, −0.123, +0.032, +0.087, +0.372 | 1.58 / 1.74 |
| | $0.5\bar M$ | 0, −0.010, +0.020, −0.191, −0.092 | 1.99 | 0, −0.125, +0.249, −0.214, −0.215 | 1.62 / 1.67 |

SDs of the primary estimate in hundredths of a log point across 2,000 simulated global-null panels (archived persistence, shocks ×1; v1 from the v4 run). The v2 weights cut the RPS level SD by 43%, from 7.68 to 4.38; the other cells move 0–17%. Each row satisfies $\sum_k w_k (k - 2022) = l'(t_{post} - 2022)$, so a straight-line drift through 2022 is removed exactly.

## Intervals: restricted wild cluster bootstrap, CRV3, by test inversion

**Clusters and draws.** The 12 broad NAICS sectors; Webb six-point weights, one per sector and draw, shared by every target, specification and outcome in the run; B = 9,999, seed 20261207. **Studentization: CRV3** (the leave-one-sector-out jackknife), the author's choice: it had the lower worst-case rate on the confirmation seed and gives the wider intervals of the two.

**The test of one candidate value.** For a target with estimate $\hat\theta$, standard error $\hat s$, worst-case bias $b_M$ and $r = b_M/\hat s$, a candidate $\theta_0$ is accepted at level $\alpha$ if

```math
\frac{|\hat\theta - \theta_0|}{\hat s} \;\le\; c_\alpha(\theta_0) = \max_{u \in [-r,\,r]} Q_{1-\alpha}\big(|t^*(\theta_0) + u|\big),
```

where $t^*_b(\theta_0)$ are bootstrap $t$ statistics from the event study re-estimated subject to $g'\beta = \theta_0$ (restricted residuals, wild-resampled by sector) and $Q_{1-\alpha}$ is the $\lceil (1-\alpha)B \rceil$-th smallest value. The restricted fit imposes the mean affine contrast $g'\beta = \theta_0$; the allowance for $|g'\beta - \theta| \le b_M$ enters only through the shift $u$. The maximum over $u$ is exact (lower envelope of V-shaped functions; never below a 4,001-point grid); in the validation it exceeded the endpoint rule in 12% (CRV1) and 18% (CRV3) of bias-aware tests, by up to 18%.

**Intervals.** The set of accepted $\theta_0$, reported as its hull. The outer search is numerical: 16 points on each side of $\hat\theta$, then 24 bisection steps. About 1% of acceptance sets are not intervals (flagged; hull used). A dense-grid comparison (8,001 candidate nulls) on all 94 disconnected or near-zero 97.5% sets in 40 simulated panels found hull ends within 0.003 standard errors in 90% of cases (four cases, all sets in three to five pieces, differed by 0.3–0.8 standard errors at one end), no case where the hull's coverage of zero changed, and two where the hull covers zero but zero itself falls in a gap. The look-2 run repeats the dense-grid comparison for every printed interval and reports any disagreement. **Which endpoint is printed.** Each end of each printed interval is the outermost accepted value recovered by either search (the standard search or the dense grid), after local refinement of that end by the same bisection; when the two searches disagree, the table therefore prints the wider (conservative) hull and lists both values in a note. The dense grid is a check, not a proof: it cannot guarantee that every disconnected piece of an acceptance set has been found. Exact cross-sectional form: every statistic equals that of a weighted cross-sectional slope on $E_i$, checked against the panel code to $10^{-10}$.

**What the intervals are worth.** Marginal simulated coverage of the 97.5% CRV3 intervals (main seed, each configuration and noise design separately, paths that satisfy the stated $M$): 95.3–98.5% at $M = 0$ (lowest: Eloundou under the global null) and 98.3–100% at $0.5\bar M$ (on the confirmation seed 94.8–98.5% and 97.9–100%). These are marginal rates for single targets in simulated panels, not joint or real-world guarantees. The 90% intervals are nominal: their simulated coverage was not tabulated. The intervals are approximate, slightly short for Eloundou at $M = 0$, and are reported as such.

## Precision of the descriptive estimates

The v4.2 changes still buy precision, now reported as the precision of the descriptive estimates. **The direct measure** is the simulated standard deviation of the primary estimate (Table 1): for the RPS level at $M = 0$ it falls 43%, from 7.68 to 4.38 hundredths of a log point; the other cells move 0–17%. Table 2 gives the effect that the (unused) 2.5% test would have detected 80% of the time: a rough guide to how large a 2026 effect must be before the 97.5% interval would usually sit clear of zero.

**Table 2. 80%-power detectable effects at 2.5% (% per IQR, WLS, CRV3, restricted bootstrap, v2 weights; zero drift; 2,000 panels, B = 999; v4/v1 weights in parentheses)**

| Target | $M$ | Exposure | Archived persistence, ×1 | ×2 | Weaker persistence, ×1 | ×2 |
|---|---|---|---:|---:|---:|---:|
| 2026 level above trend | 0 | RPS | 59% (127%) | 128% (389%) | 83% (643%) | 195% (5286%) |
|  | 0 | Eloundou | 19% (22%) | 33% (42%) | 25% (29%) | 43% (60%) |
|  | $0.5\bar M$ | RPS | 88% (93%) | 185% (201%) | 130% (146%) | 313% (384%) |
|  | $0.5\bar M$ | Eloundou | 32% (35%) | 49% (58%) | 42% (58%) | 66% (109%) |
| Excess increment | 0 | RPS | 19% (22%) | 41% (48%) | 55% (66%) | 115% (150%) |
|  | 0 | Eloundou | 6.1% (6.6%) | 12% (13%) | 18% (19%) | 30% (31%) |
|  | $0.5\bar M$ | RPS | 25% (25%) | 50% (50%) | 63% (63%) | 128% (128%) |
|  | $0.5\bar M$ | Eloundou | 10% (10%) | 16% (17%) | 22% (22%) | 34% (35%) |

The historical excess pace is about 2.4% a year (RPS) and 1.5% (Eloundou). Under archived persistence ×1 the increment thresholds are about 8 times the RPS pace and 4 times the Eloundou pace; the level thresholds are about 10 times (RPS) and 3 times (Eloundou) the +5.9% and +5.8% look-1 level analogs. **What the labels would have achieved (hypothetical).** With a single active exposure (Eloundou level +13.1%, increment +7.2%, about 5 times its pace), the full labeled rule would have reached the correct "additional divergence" verdict in 13% of panels (v4: 2%); at the historical pace in 1% or less for either exposure (RPS 1.0%, Eloundou 0.5%; v4: 0.2% or less), mostly because the increment was never examined (89% and 78% of panels) or its interval covered zero (10% and 17%); with the level held at its look-1 value, the correct "above trend" verdict in 4–6% (v4: 1–2%). In the shared-outcome construction (both exposures in one outcome, 400 panels, CRV3, archived persistence ×1), correct verdicts were 39 of 400 in the one-active case, 9.75% (exact 95% interval 7.03–13.09%; v4: 10 of 400, 2.50%), and 5 and 0 of 400 at the pace for RPS and Eloundou (1.25% and 0%; the exact upper bound for 0 of 400 is 0.92%; v4: 3 and 0). All of these verdicts are hypothetical: they describe a rule that will not be applied.

**Two levers changed at once.** The v2 weights change the primary estimates and the primary false labels; the 90% companion bar changes only the hypothetical final verdicts once a primary result qualifies. The before-and-after gain in correct verdicts cannot be split between the two from these counts. The precision gain in Tables 1 and 2 comes from the weights alone, since the companion bar plays no part in them. Because v4.3 prints every companion estimate and gives no verdicts, the 90% bar has no operative role in September 2027.

## Descriptive reporting plan (September 2027)

**What is printed**, for each exposure, in one table each at $M = 0$ and $0.5\bar M$, every row with its estimate, **90% interval and 97.5% interval** (CRV3 restricted inversion), and the coverage flag:

1. The **2026 level** above the pre-2020 trend.
2. The **2026 excess increment** and, beside it, the **raw increment** $\beta_{2026} - \beta_{2025}$.
3. The **required companion** for both rows: adds the pandemic hiring-overshoot control $\text{Surge}_i = \Delta \ln H_{i,2019\to22} - \Delta \ln H_{i,2016\to19}$ and the Dingel–Neiman telework share, each interacted with year, and drops the AI producers (four-digit industries in NAICS 334, 511, 518 and 5415; frozen code list). Exposure scaling stays at the 151.
4. The **output and hours split** of both rows: the same weights applied to the output and hours coefficient vectors, so the productivity estimate equals the output part minus the hours part exactly, with intervals for each part and for their sum (output minus hours contribution) at $M = 0$.
5. The **pooled mean** 2023–26 and the full event-study figure (12-sector pointwise and sup-t bands).
6. **Other companions**, magnitudes with intervals: telework alone; the employment surge; equal weights; revised 2019 weights; the all-leads (2015–21) estimator; industry-clustered intervals; leave one sector out; leave one industry out (point only); intangible intensity × year (2019 BEA software and R&D net stock over value added, from archived files).
7. The four-step **version bridge**, the dropout list and the size disclosure.

**The 2025 comparison.** Every 2025 figure printed beside a 2026 figure (the gap already seen by 2025, and the 2025 coefficient inside the raw and excess increments) comes from the same run as the 2026 estimate: the new vintage, the same survivor sample and the same frozen v2 weights (version bridge step 4). The archived look-1 analogs (+5.9% RPS and +5.8% Eloundou with v2 weights) appear only in the version bridge, never as the comparison for the 2026 increment. Simulated precision and realized precision can differ: on the archived data the v2 weights gave wider realized 97.5% intervals for the 2025 level analogs than the v1 weights (RPS −15.7 to +45.8 against −3.3 to +30.1; validation record §1b), even though their simulated SD is lower, so a realized 2026 interval may be wide even though the design is more precise on average.

**How it is worded.** Magnitudes in the text, intervals in tables (the text may quote one 90% interval per headline number). Templates:

- *"In 2026 the productivity level of industries one IQR more exposed (Eloundou) was X% above their pre-2020 trend (90% interval a to b; 97.5% interval c to d). This includes the gap already seen by 2025, which was Y% in the same data, sample and weights."*
- *"In 2026 alone the gap widened by Z% (raw); beyond the trend's annual drift the change was W% (90% interval …)."*
- *"Allowing the trend to bend by half the largest pre-2020 curvature, the level estimate is X′% (90% interval …)."*
- *"With hiring-overshoot and telework controls and without AI producers, the level is X″% (90% interval …)."*
- *"Output contributed O% and hours H% (90% intervals …)."*

**No significance language**: no "significant", "confirmed", "positive result", "rejects", stars or p-values. Saying an interval "includes zero" or "lies above zero" is allowed only as a plain description of the printed numbers, never as a finding. Every report states that the procedure's simulated familywise false-label rate was about 6–8% against a nominal 5%; that the marginal simulated coverage of its 97.5% intervals was 95.3–98.5% at zero curvature ($M = 0$) and 98.3–100% at half-maximum curvature ($0.5\bar M$) (main seed); that the headline 90% intervals are nominal, their simulated coverage not tabulated; that the 2026 level partly carries the look-1 gap; and that nothing here attributes the gap to AI.

## Reference tests and fixtures

Before the trigger release is downloaded, the look-2 run code must pass these tests, each to $10^{-8}$ (absolute, log points). All exist and pass now (`p18b_look2_reftests.py`, outputs in `analysis/look2_reftests_2026-12-08/`, commits 0629f753 and 0492d83a):

1. **Historical Table 9b (look 1)**, by the original *unrestricted* path (12-sector wild bootstrap-t, CRV1, endpoint bias rule, linear-interpolation quantiles) from the archived seed's draws. The manifest (`reftests.json`) covers 80 cells, 2 exposures × 2 weightings (WLS, equal) × 20 cells (estimator, target, curvature calibration and $M$), each at 3 levels (90%, 95%, 97.5%): **240 cell-levels**. Each cell-level compares the estimate, the CRV1 standard error and, for both bias rules, the critical value, half-length and both interval ends; all 240 match the archived unrounded `rr_v3` results exactly (difference 0), and all 24 printed entries match. The look-2 code on the same panel and multipliers, run on the 80 cells at the 95% level, reproduces the estimates to $8\times10^{-15}$, the CRV1 SEs to $2\times10^{-13}$ (relative) and, at $\theta_0 = \hat\theta$, Table 9b's bootstrap $t$ draws to $1.2\times10^{-12}$ (largest absolute difference). (v4.2 said "60 cells × 3 levels" in error: 60 is the running count after the first of the four series.)
2. **2026-target fixture v2.** A synthetic 2015–2026 panel (archived fitted effects, one simulated noise draw and the "pace" paths; no 2026 data) with its exact multipliers and the expected estimates, standard errors and intervals for every exposure, specification, target and $M$ at B = 999 and 9,999, by the restricted v4.2 calculation with v2 weights: `analysis/look2_wcr_v2_2026-12-08/reference_fixture_2026_targets_v2.json`, SHA-256 `fcf1664b43375634b7b8cb039189efc6104b57293bc0134c42f8d1ad641a06e0`; an independent rerun reproduces all 320 numbers exactly (difference 0). The v4 fixture (SHA-256 `5d2efe78…bc690`) is reproduced exactly too and stays on record.
3. **Unit tests** for covariance ordering, the omitted reference year, the weight constraint, the bias norm, the inner shift-interval maximum, the inversion endpoints, the dense outer null grid and the JSON hashes.

## Outputs and run

`tables.md`, `results.json` and one figure per exposure in a new directory `analysis/event_study_look2_<run date>/`, with release dates and file hashes. The code is the validated restricted-bootstrap code (`p18b_look2_wcr.py`) with the frozen v2 weights, CRV3 and both targets, run once, in full, whatever the results.

**Results page.** The estimates and intervals lead; the coverage statement above and the 2025 comparison from the same run sit on the same page. Suggested opening: *"The pre-registered procedure narrowly missed its own simulation size rule (7.6% false labels against a 7.5% tolerance in its most adverse setting), so, as specified in advance, we report estimates and their uncertainty without significance labels. In 2026 the more AI-exposed industries' productivity was X% above their pre-2020 trend (90% interval a to b)."*
