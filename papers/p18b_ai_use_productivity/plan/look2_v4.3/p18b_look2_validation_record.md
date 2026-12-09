---
title: "P18b look 2: validation record"
subtitle: "Size, coverage and power of the look-2 rule on the archived data, 8 December 2026. Updated for pre-registration v4.2 (validated draft): weights v2 and the 90% companion bar failed the size rule narrowly, so look 2 is descriptive. The v4 results are kept as the earlier step. Editorial update for pre-registration v4.3 (no new computation; v4.2 copy kept as _v4.2)."
---

# 1. Result

**In plain terms.** The final design missed its pre-set size rule by a hair: on the predeclared confirmation seed, 7.6% of no-effect simulations (CRV3; 7.8% with CRV1) produced a false signed label, against a 7.5% tolerance. Under the rule, look 2 is therefore descriptive: estimates with 90% and 97.5% intervals, no labels, no verdicts. The earlier version's narrow pass (150 of 2,000) and this narrow fail (152 of 2,000) straddled the operational threshold. These simulations do not establish a meaningful difference in their underlying error rates. In both, the realized familywise size is about 6–8% against a nominal 5%, driven mainly by Eloundou's level test. The new weights still make the estimates more precise, most of all for RPS.

**v4.2 (weights v2, companion at 90%).** Neither studentization passes the two-seed size rule (Table 1b). CRV1's worst familywise false-label rate is 6.2% on the main seed and 7.8% on the confirmation seed; CRV3's is 6.5% and 7.6% (152 of 2,000 panels; exact binomial interval 6.5–8.8% for that cell). All four worst cases are the global null with persistent sector shocks at the archived size. **Under the rule, look 2 is descriptive.** The realized familywise size is about 6–8%, not 5%: under the global null Eloundou's level test falsely labels 3.6–5.0% of panels at a nominal 2.5% (CRV3, all four noise designs, both seeds), RPS's 1.6–2.7%, and the increment test 0.6% or less because it opens only after a false level label. v4 showed the same pattern (Eloundou 3.7–5.0%). Power improved, and is now reported as the precision of the descriptive estimates (Table 3b): the RPS level detectable effect fell from 127% to 59% per IQR and Eloundou's from 22% to 19%; the increment thresholds from 22% to 19% (RPS) and 6.6% to 6.1% (Eloundou). The labeled rule would have reached a correct "additional divergence" verdict in 13% of one-active panels (v4: 2%) and in 1% or less at the historical pace (Table 2b); shared-outcome counts are below. A labeled look 2 would almost certainly have returned "Undetermined"; these rates are now hypothetical.

**The earlier step (v4: weights v1, companion at 97.5%).** With a confirmation seed declared before the run, the restricted wild cluster bootstrap passed with CRV3 and failed with CRV1. CRV1's worst familywise false-label rate was 6.9% on the main seed but 7.8% on the confirmation seed; CRV3's was 6.9% and 7.5%, the second exactly at the 7.5% tolerance (150 of 2,000 panels; exact binomial interval 6.38–8.74% for that cell, which is Monte Carlo uncertainty for one simulated configuration, not a simultaneous bound over the configurations searched, nor a bound on real-world error; one more false label would have failed the gate). Both worst cases are the global null with persistent sector shocks. The pass was narrow, and the rule's familywise size was plausibly about 7%, not 5%: Eloundou's step-1 test rejected 4–5% of the time at a nominal 2.5%. Power was very low (Section 4), which is what led the author to the v4.2 design changes, made after this simulation and before any 2026 data, using covariances only. The unrestricted bootstrap that v3 pre-registered had failed the same check at 12.5% and 10.8% (Section 2).

Everything here uses the archived 2015–25 vintage; the 2026 column is synthetic. No BLS vintage containing 2026 has been opened. v4, v4.2 and v4.3 (the current protocol, editorial changes only) remain drafts ("validated draft") until the author approves and tags the freeze.

# 1b. v4.2 rerun: what changed and what it shows

**Changes (author decisions after round-4 Review B; covariances only).** (1) Weights v2: the same FLCI rule and constraints, under the industry covariance plus a modeled sector × year shock covariance ($\tau$ = 3.87 log points from the archived sector-year ANOVA, AR(1) $\rho = 0.8$, shocks shared by all industries in a sector; prereg v4.2, Estimator). The all-leads companion arrays are computed the same way over 2015–21. (2) The required companion passes on its 90% interval (at each step and $M$), not its 97.5% interval. Everything else in the simulation is as in Section 3, on both seeds, with code written and committed before the run (0629f753, c7111203).

**Table 1b. Size rule, v4.2 (worst familywise false-label rate over all pre-registered configurations, both shock sizes and both persistence designs)**

| Studentization (restricted) | Main seed | Where | Confirmation seed | Where | Passes both? |
|---|---|---|---|---|---|
| CRV1 | 6.2 [5.2, 7.4] | global null, archived ×1 | 7.8 [6.7, 9.1] | global null, archived ×1 | no |
| CRV3 | 6.5 [5.4, 7.6] | global null, archived ×1 | 7.6 [6.5, 8.8] | global null, archived ×1 | no |

Counts: CRV1 125 and 156 of 2,000; CRV3 129 and 152 of 2,000. Each bracket is Monte Carlo uncertainty for that one simulated cell, not a simultaneous bound over the configurations searched, nor a bound on real-world error. The v4 deciding cell (150 of 2,000, interval 6.38–8.74%) and this one (152, 6.48–8.85%) straddled the operational threshold. These simulations do not establish a meaningful difference in their underlying error rates; because the weights changed while the seeds were reused, overlapping marginal intervals also cannot identify the cause of the two-panel difference. Every other pre-registered configuration stays at or below 2.6% (main seed) and 2.9% (confirmation seed); false verdicts never exceed false labels. Full tables: `look2_wcr_v2_2026-12-08/tables.md`.

**Table 2b. Hypothetical power and correct verdicts of the labeled rule, v4.2, CRV3, archived persistence ×1, main seed, 2,000 panels (exposure-specific signal; v4 in parentheses)**

| Configuration | Exposure | Step 2 never opened | Opened, interval covers zero | Step 2 Positive | Correct final verdict |
|---|---|---:|---:|---:|---:|
| One active (+13.1% level, +7.2% increment) | Eloundou | 44.1% (54%) | 3.8% | 52.2% (42%) | 13.0% (2%) |
| Historical pace | RPS | 88.9% (93%) | 9.6% | 1.6% | 1.0% (≤0.2%) |
| Historical pace | Eloundou | 78.0% (81%) | 16.6% | 5.5% | 0.5% (≤0.2%) |
| Persistence (levels only) | RPS; Eloundou | — | — | — | 5.5%; 4.3% (1–2%) |

In the one-active case the companion still fails the level step in 34% of panels (v4: 39%), which is where most correct verdicts are lost; the confirmation seed gives 12.7% correct. With CRV1 the one-active rate is 33%.

**Shared-outcome construction** (both exposures' paths in one outcome; 400 panels, archived persistence ×1, CRV3; correct final verdicts of the labeled rule, all hypothetical; exact Clopper–Pearson 95% intervals):

| Configuration | Exposure | v4.2 (weights v2, 90% bar) | v4 (weights v1, 97.5% bar; archived joint run) |
|---|---|---:|---:|
| One active | Eloundou | 39 / 400 = 9.75% [7.03, 13.09] | 10 / 400 = 2.50% [1.21, 4.55] |
| One active | RPS (null) | 398 / 400 | 394 / 400 |
| Historical pace | RPS | 5 / 400 = 1.25% [0.41, 2.89] | 3 / 400 = 0.75% [0.15, 2.18] |
| Historical pace | Eloundou | 0 / 400 = 0% [0, 0.92] | 0 / 400 = 0% [0, 0.92] |
| Persistence | RPS | 26 / 400 | 2 / 400 |
| Persistence | Eloundou | 4 / 400 | 0 / 400 |

With CRV1: one active 94 and 26; pace 10 and 3 (RPS), 3 and 0 (Eloundou). (`look2_wcr_v2_2026-12-08/joint/joint.json`; `look2_wcr_2026-12-08/joint/joint_verdicts_v1.json`.) The two constructions differ in the companion's population contrast (Section 5), so the direction of the power change is scenario-specific. For 0 of 400 the bracket's upper end, 0.92%, is the two-sided exact 95% upper bound.

**Two levers, not separable.** Between v4 and v4.2 the weights (which move the primary estimates and primary false labels) and the companion bar (97.5% to 90%, which moves only the final verdicts once a primary result qualifies) changed together. The before-and-after gain in correct verdicts in Table 2b and above cannot be split between them from these counts. The precision measures (Table 3b, simulated SDs) involve the weights only. Since look 2 is descriptive and prints every companion estimate, the 90% bar has no operative role in September 2027.

**Table 3b. 80%-power detectable effects, v4.2 (% per IQR, primary, CRV3, no gate, zero drift, archived persistence ×1; v4 in parentheses; all designs in prereg v4.2 Table 2)**

| Target | $M = 0$, RPS | $M = 0$, Eloundou | $0.5\bar M$, RPS | $0.5\bar M$, Eloundou |
|---|---:|---:|---:|---:|
| 2026 level | 59% (127%) | 19% (22%) | 88% (93%) | 32% (35%) |
| Excess increment | 19% (22%) | 6.1% (6.6%) | 25% (25%) | 10% (10%) |

The largest gain is under weaker persistence: RPS level 83% (643%). CRV1 values are smaller (RPS level 41%, Eloundou increment 5.5%).

**Simulated SD of the primary estimates (hundredths of a log point, global null, archived ×1; level and increment at $M = 0$ and $0.5\bar M$).** v2 against v1: RPS 4.38, 4.83, 1.62, 1.77 against 7.68, 5.12, 1.86, 1.77; Eloundou 4.36, 4.37, 1.58, 1.62 against 5.28, 4.90, 1.74, 1.67. The RPS level SD falls 43%, from 7.68 to 4.38; the others 0–17%. This is the direct precision measure; the detectable effects in Table 3b are scenario-dependent power summaries.

**B = 999 versus B = 9,999 (v4.2).** 79 borderline tests (zero within 0.05 standard errors of a 97.5% endpoint) on 60 global-null panels were rerun at B = 9,999 with fresh multipliers. Endpoints moved by a median of 0.07 standard errors (90th percentile 0.49; one far end of a long RPS interval moved 7.4). Because these cases sit on the boundary, decisions flip often: they agree in 56%. In this selected subset 26 tests excluded zero at 999 draws but not at 9,999, against 9 the other way. As for v4, these are selected boundary tests, several can feed one family decision, and the subset is not representative, so the imbalance does not establish whether the 999-draw familywise rate overstates or understates the 9,999-draw rate; that would need paired, complete panel-level decisions on a representative sample, which were not run. It does not change the outcome: the rule is applied to the pre-registered 999-draw simulation as written.

**Other diagnostics (v4.2).** Marginal simulated coverage of the 97.5% CRV3 intervals (main seed; each configuration, noise design, exposure and step separately, on paths satisfying the stated $M$): 95.3–98.5% at zero curvature, $M = 0$ (80 cells; lowest: Eloundou under the global null), and 98.3–100% at half-maximum curvature, $0.5\bar M$ (176 cells, including the bound-attaining paths). On the confirmation seed the ranges are 94.8–98.5% and 97.9–100% (CRV1, main seed: 95.2–98.5% and 98.4–100%). Coverage of the 90% intervals was not tabulated (`tables.md` and `results.json` record coverage at 97.5% only), so the 90% intervals are nominal. The full-interval critical value exceeded the endpoint rule in 12.4% of CRV1 and 17.9% of CRV3 bias-aware tests, by up to 12.7% and 18.4%. Non-convex acceptance sets: 0.9% (CRV1), 1.0% (CRV3). Joint-outcome sensitivity: worst non-null familywise false-label rate 2.5% for both studentizations (persistence, archived ×1; 400 panels). Under v2 the bound-attaining paths reach the v2 bounds exactly (13.20, 4.45, 6.85, 1.99; Section 5 shows the v1 values).

**Look-1 analogs under v1 and v2 weights (descriptive; archived 2015–25; % per IQR; 97.5% intervals).** Computed in the same job as the v2 weights; they played no part in choosing them.

| Analog, $M = 0$ | Weights | Estimate | v4.2 inference (restricted, CRV3) | Look-1 inference vintage (unrestricted CRV1, endpoint rule) |
|---|---|---:|---|---|
| RPS 2025 level | v1 | +8.6 | −3.3 to +30.1 | +3.0 to +14.4 |
| | v2 | +5.9 | −15.7 to +45.8 | −4.1 to +16.9 |
| Eloundou 2025 level | v1 | +5.5 | +0.6 to +8.7 | +2.8 to +8.2 |
| | v2 | +5.8 | −8.6 to +12.2 | −0.5 to +12.5 |
| RPS 2025 − 2024 increment | v1 | +4.0 | +2.7 to +8.4 | +2.9 to +5.0 |
| | v2 | +1.7 | −0.8 to +7.0 | +0.7 to +2.6 |
| Eloundou 2025 − 2024 increment | v1 | +2.5 | −1.2 to +6.0 | −1.2 to +6.3 |
| | v2 | +1.8 | −2.9 to +5.0 | −0.2 to +3.9 |

At $0.5\bar M$ the v1 and v2 analogs are close (RPS level +9.1 both; Eloundou +8.1 and +7.9) and every interval covers zero. On the archived data the v2 weights give wider v4.2 intervals for the level analogs and smaller increment analogs. These are single realizations under a different inference vintage for the second column; the simulation, not this realization, measures power, and no rule depends on these numbers. Realized interval widths can grow even when simulated precision improves: the v2 level intervals here are wider than the v1 ones although the v2 simulated SDs are lower. For that reason, the 2026 increment is reported against a 2025 comparison from the same vintage, survivor sample and weights (prereg v4.3, Descriptive reporting plan), not against these archived analogs. (`analysis/look2_weights_v2_2026-12-08/look1_analogs_v1_vs_v2.json`.)

# 2. The pre-registered version failed its own check

v3 pre-registered an unrestricted 12-sector wild cluster bootstrap-t, Webb weights, and required a simulated familywise false-label rate of at most 7.5% at nominal 5%. In v3's simulation (2,000 panels, B = 999; code fffa5093, outputs 3e1b5678) it failed for both studentizations:

| Studentization (unrestricted) | Worst familywise false-label rate | Where | ≤ 7.5%? |
|---|---|---|---|
| CRV1 | 12.5 [11.1, 14.0] | global null, sector shocks ×2 | no |
| CRV3 | 10.8 [9.5, 12.2] | global null, sector shocks ×1 | no |

Under v3's rule this made look 2 descriptive. The diagnostics (2cf6244d; exploratory, no rule changed) found no bug: the over-rejection persists with homoskedastic errors, and food services and accommodation (NAICS 72, two industries, 23% of 2019 weight) carries 58% of the RPS step-1 estimator's variance under sector shocks, so the unrestricted bootstrap has too few effective clusters. A diagnostic restricted bootstrap on step 1 alone gave familywise rates of 5.7–6.0%. The author then amended look 2 to the restricted bootstrap, before any 2026 data existed, keeping the size rule, the 7.5% threshold and the frozen weights.

# 3. What was run

- **Rule.** The whole look-2 rule of prereg v4: both exposures, both steps, $M \in \{0, 0.5\bar M\}$, the required companion on the same panel, labels and verdicts; restricted bootstrap by test inversion with the bias-aware critical value maximized exactly over the full shift interval; CRV1 and CRV3 side by side; frozen weights (hash-checked).
- **Noise.** Archived industry residuals from the joint fit with both exposures, sector-year weighted cell means removed (so sector shocks are not counted twice), wild-resampled with one Webb weight per industry for 2015–25; plus broad-sector × year shocks with SD $m\sigma$, $m \in \{1, 2\}$, $\sigma$ = 3.87 log points (ANOVA of the archived residuals). **Archived persistence:** sector shocks AR(1) with $\rho = 0.8$ (the archived sector-cell lag-1 autocorrelation, 0.51 over 11 years, matches $\rho = 0.8$ after small-sample bias), and the 2026 industry residual keeps the industry's own weight (archived industry lag-1 autocorrelation 0.59, matching $\rho$ near 1). **Weaker persistence:** independent sector shocks and an independent 2026 weight (v3's rule). Four noise designs in all.
- **Configurations.** Global null; persistence (levels at the look-1 analogs, +8.6% and +5.5%, zero excess increments); one active (Eloundou level +13.1%, increment at v3's detectable effect, +7.2%; RPS null); opposite signs; v3's curvature boundary (post-2022 second differences $\pm 0.5\bar M$); and Review A's **bound-attaining paths**: for each step, the admissible path at $0.5\bar M$ that attains $b_M$ exactly, and its sign-reversed twin (four configurations). A "pace" configuration (excess at the historical pace) measures power only.
- **Truth.** Each exposure's path enters its own regressions; it lies in their span, so every estimate and interval shifts exactly by the noiseless estimate (checked on rebuilt panels to $10^{-14}$). A joint-outcome sensitivity puts both exposures' paths into one outcome, built as $a = C^{-1}Dm$ (Review A), so that each separate weighted regression has the intended marginal slope; there the residuals also carry the other exposure.
- **Counts.** 2,000 panels per seed, B = 999 per panel; main seed 20261207, predeclared confirmation seed 20261208 (declared in commit 17ccdff0, before the run); borderline cases rerun at B = 9,999; joint-outcome sensitivity on 400 panels. Core 4 only, one process; about 15 minutes per seed with the exact cross-sectional form.
- **Counting.** A *false signed label* is a step label of the wrong sign or a signed label on a zero target; a *false verdict* is a final verdict whose claim is false. In curvature and bound-attaining cases only labels and verdicts that rely on $0.5\bar M$ count, because the $M = 0$ label assumes a straight line. Rates are in %, with Clopper–Pearson 95% intervals; the 7.5% gate applies to the point estimate.

# 4. Results of the earlier step (v4: weights v1, companion at 97.5%)

**Table 1. Size rule (worst familywise false-label rate over all pre-registered configurations, both shock sizes and both persistence designs)**

| Studentization (restricted) | Main seed | Where | Confirmation seed | Where | Passes both? |
|---|---|---|---|---|---|
| CRV1 | 6.9 [5.8, 8.0] | global null, archived ×2 | 7.8 [6.6, 9.0] | global null, archived ×1 | no |
| CRV3 | 6.9 [5.8, 8.1] | global null, archived ×2 | 7.5 [6.4, 8.7] | global null, archived ×1 | yes |

**Table 2. Familywise false signed labels and false verdicts, main seed (worst of the four noise designs)**

| Configuration | CRV1 labels | CRV1 verdicts | CRV3 labels | CRV3 verdicts |
|---|---|---|---|---|
| Global null | 6.9 [5.8, 8.0] | 6.9 [5.8, 8.0] | 6.9 [5.8, 8.1] | 6.9 [5.8, 8.1] |
| Persistence (levels at look-1 analogs) | 2.1 [1.6, 2.9] | 1.1 [0.7, 1.6] | 2.1 [1.5, 2.8] | 1.0 [0.6, 1.5] |
| One active (Eloundou) | 2.4 [1.7, 3.1] | 2.2 [1.6, 2.9] | 2.0 [1.4, 2.7] | 1.9 [1.3, 2.6] |
| Opposite signs | 1.8 [1.3, 2.5] | 1.1 [0.7, 1.7] | 1.8 [1.3, 2.5] | 1.2 [0.8, 1.8] |
| Curvature boundary, up | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| Curvature boundary, down | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| Pace (power; not in rule) | 0.7 [0.3, 1.1] | 0.7 [0.3, 1.1] | 0.7 [0.4, 1.2] | 0.7 [0.4, 1.2] |
| Bound-attaining, step 1, + | 1.1 [0.7, 1.6] | 0.1 [0.0, 0.3] | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.3] |
| Bound-attaining, step 1, − | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| Bound-attaining, step 2, + | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.4] | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.3] |
| Bound-attaining, step 2, − | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |

On the confirmation seed the worst rates per configuration are within 0.9 points of these (global null 7.8% CRV1, 7.5% CRV3; all others at most 2.9%).

**Where the false labels come from.** Under the global null with CRV3, the false labels are almost all step 1: per exposure and across designs and seeds, RPS 1.8–2.8% and Eloundou 3.7–5.0% against a nominal 2.5%, with step 2 at 0.5% or less because it opens only after a false step 1. Eloundou's step-1 test over-rejects; RPS's is roughly at size.

**Coverage.** 97.5% intervals on paths that satisfy each $M$: at $M = 0$, 95.0–98.9% across designs and configurations (lowest: Eloundou step 1); at $0.5\bar M$, 98.4–100%, including the bound-attaining paths. The bias-aware intervals are conservative when the true drift is straight, as expected.

**Power and the chance of a correct verdict (CRV3, archived persistence ×1; exposure-specific signal: each exposure's path enters only its own regressions).** In the one-active case, Eloundou's step 2 never opens in 54% of panels (step 1 not Positive); it opens in 46% and is Positive in 93% of those (42% overall), but the correct final verdict ("above trend, with additional divergence") is reached in only 2%: in 39% of panels the required companion, with fewer industries and two more controls, fails to exclude zero at step 1. At the historical pace, step 2 never opens in 93% (RPS) and 81% (Eloundou) of panels, and a correct divergence verdict is reached in 0.2% or less. The one-active increment (+7.2%) is about 5 times the Eloundou historical pace (1.5% a year); the Eloundou step-2 detectable effect (6.6%) is about 4.4 times that pace, and the step-1 one (22%) about 4 times the +5.5% look-1 level analog. Shared-outcome correct-verdict counts for v4 are in Section 1b. With persistence only, the correct "above trend" verdict is reached in 1–2%. With CRV1 these are somewhat higher (9% in the one-active case). Under weaker persistence or ×2 shocks all of these are lower. **Look 2 is very unlikely to deliver a positive verdict unless the 2026 gap is far larger than look 1's.**

**Table 3. 80%-power detectable effects at 2.5% (% per IQR, primary, CRV3, no gate, zero drift)**

| Step | $M$ | Exposure | Archived ×1 | Archived ×2 | Weaker ×1 | Weaker ×2 |
|---|---|---|---:|---:|---:|---:|
| 1: 2026 level above trend | 0 | RPS | 127% | 389% | 643% | 5286% |
|  | 0 | Eloundou | 22% | 42% | 29% | 60% |
| 1 | $0.5\bar M$ | RPS | 93% | 201% | 146% | 384% |
|  | $0.5\bar M$ | Eloundou | 35% | 58% | 58% | 109% |
| 2: excess increment | 0 | RPS | 22% | 48% | 66% | 150% |
|  | 0 | Eloundou | 6.6% | 13% | 19% | 31% |
| 2 | $0.5\bar M$ | RPS | 25% | 50% | 63% | 128% |
|  | $0.5\bar M$ | Eloundou | 10% | 17% | 22% | 35% |

CRV1's are smaller (RPS step 1 at $M = 0$: 77% under archived ×1; Eloundou step 2 at $M = 0$: 5.9%). The restricted intervals are long with 12 unequal clusters: the median simulated 97.5% interval for RPS step 1 at $M = 0$ is about 12.7 CRV3 standard errors wide (14.5 with CRV1; Eloundou about 6), against about 4.5 for a normal-theory interval.

**Interior versus endpoint maximum.** At $0.5\bar M$ the full-interval critical value exceeded the endpoint rule in 14.7% of CRV1 tests and 20.3% of CRV3 tests, by at most 11.3% (mean about 0.8% when it did). Using the endpoint rule would have understated some intervals; v4 uses the exact maximum. Acceptance sets that are not intervals: about 1% (hull used).

**B = 999 versus B = 9,999.** 76 borderline tests (zero within 0.05 standard errors of a 97.5% endpoint) on 60 global-null panels were rerun at B = 9,999 with fresh multipliers. Endpoints moved by a median of 0.08 standard errors (90th percentile 0.31). Because these cases sit on the boundary, decisions flip often: they agree in 66%. In this selected subset 19 tests excluded zero at 999 draws but not at 9,999, against 7 the other way. These are selected boundary tests, several can feed one family decision, and the subset is not representative, so the imbalance does not establish whether the 999-draw familywise rate overstates or understates the 9,999-draw rate; that would need paired, complete panel-level decisions on a representative sample, which were not run. (A first rerun used the wrong standard-error field for CRV3; it is kept in `b9999/` and superseded by `b9999_v2/`.)

**Joint-outcome sensitivity.** With both exposures' paths in one outcome (400 panels, panels rebuilt for every configuration), the worst familywise false-label rate over the non-null pre-registered configurations is 3.0% with CRV1 (one active, weaker persistence ×2) and 2.5% with CRV3 (persistence, archived ×2), close to the own-path results (at most 2.9%). The global null is identical under both constructions. The joint construction does not change the size conclusion.

# 5. Noiseless truths (v4, weights v1)

True targets in hundredths of a log point (percent in parentheses), and the noiseless primary estimates with the weights for $M = 0$ and $0.5\bar M$; the joint-outcome companion is shown at $M = 0$. Own-path primary estimates equal the truth plus the drift's bias exactly; the companion recovers the own-path truth exactly too, because $E_i$ is among its regressors. Under the joint-outcome construction the primary still recovers the marginal truth, but the companion does not: controls and the dropped producers change its population contrast (Eloundou persistence: +2.13 against +5.35).

| Configuration | Exposure | Excess level 2026 | Excess increment | Raw increment | Primary step 1, $M = 0$, $0.5\bar M$ | Primary step 2, same | Joint companion, steps 1, 2 |
|---|---|---|---|---|---|---|---|
| Global null | RPS | 0 | 0 | 0 | 0, 0 | 0, 0 | 0, 0 |
| Global null | Eloundou | 0 | 0 | 0 | 0, 0 | 0, 0 | 0, 0 |
| Persistence | RPS | +8.25 (+8.6%) | 0 | 0 | +8.25, +8.25 | 0, 0 | +8.19, 0 |
| Persistence | Eloundou | +5.35 (+5.5%) | 0 | 0 | +5.35, +5.35 | 0, 0 | +2.13, 0 |
| One active | RPS | 0 | 0 | 0 | 0, 0 | 0, 0 | −8.00, −4.52 |
| One active | Eloundou | +12.31 (+13.1%) | +6.95 (+7.2%) | +6.95 | +12.31, +12.31 | +6.95, +6.95 | +17.31, +9.78 |
| Opposite signs | RPS | −5.66 (−5.5%) | 0 | 0 | −5.66, −5.66 | 0, 0 | −11.49, 0 |
| Opposite signs | Eloundou | +5.35 (+5.5%) | 0 | 0 | +5.35, +5.35 | 0, 0 | +11.23, 0 |
| Curvature, up | RPS | 0 | 0 | +3.56 | +8.90, +8.90 | +3.56, +3.56 | +10.19, +4.08 |
| Curvature, up | Eloundou | 0 | 0 | +1.48 | +3.70, +3.70 | +1.48, +1.48 | −0.62, −0.25 |
| Curvature, down | RPS | 0 | 0 | −3.56 | −8.90, −8.90 | −3.56, −3.56 | −10.19, −4.08 |
| Curvature, down | Eloundou | 0 | 0 | −1.48 | −3.70, −3.70 | −1.48, −1.48 | +0.62, +0.25 |
| Pace | RPS | +10.59 (+11.2%) | +2.34 (+2.4%) | +2.34 | +10.59, +10.59 | +2.34, +2.34 | +10.57, +2.38 |
| Pace | Eloundou | +6.79 (+7.0%) | +1.44 (+1.5%) | +1.44 | +6.79, +6.79 | +1.44, +1.44 | +2.63, +0.49 |
| Attain step 1, + | RPS | 0 | 0 | +4.28 | +16.49, +12.65 | +5.40, +4.45 | +17.47, +5.96 |
| Attain step 1, + | Eloundou | 0 | 0 | +1.87 | +9.02, +6.81 | +2.77, +1.96 | +0.46, −0.15 |
| Attain step 1, − | RPS | 0 | 0 | −4.28 | −16.49, −12.65 | −5.40, −4.45 | −17.47, −5.96 |
| Attain step 1, − | Eloundou | 0 | 0 | −1.87 | −9.02, −6.81 | −2.77, −1.96 | −0.46, +0.15 |
| Attain step 2, + | RPS | 0 | 0 | +3.90 | +12.29, +12.46 | +4.41, +4.45 | +10.99, +4.35 |
| Attain step 2, + | Eloundou | 0 | 0 | +2.01 | +11.02, +6.81 | +3.33, +1.96 | +7.89, +1.93 |
| Attain step 2, − | RPS | 0 | 0 | −3.90 | −12.29, −12.46 | −4.41, −4.45 | −10.99, −4.35 |
| Attain step 2, − | Eloundou | 0 | 0 | −2.01 | −11.02, −6.81 | −3.33, −1.96 | −7.89, −1.93 |

Bound-attaining paths reach the frozen bounds exactly: 12.65 (RPS step 1), 4.45 (RPS step 2), 6.81 and 1.96 (Eloundou), with every second difference at $0.5\bar M$ (0.890 and 0.370 hundredths of a log point a year²).

# 6. Reproduction

| Item | Value |
|---|---|
| Weights v2 (v4.2; frozen with the protocol) | `analysis/look2_weights_v2_2026-12-08/look2_weights_v2.json` (primary and all-leads arrays, all cells), commit 0629f753, SHA-256 84f8b3fbc3de0a37d6c90507b9eb9ae32fc59d896d93f931ed53f60633b76ed7; code `p18b_look2_weights_v2.py`, which re-derives v1 exactly |
| Weights v1 (v4; superseded, on record) | `analysis/rr_v3_2026-12-08/look2_weights_v1.json`, commit 74d16447049834f427883fec584dccd91f6bf100, SHA-256 3140e7f7c4f45f6702fe42fa4c0b2c2f40a37c79bd8ee6ca48387d80f4d0d4ec (unchanged) |
| All-leads arrays by the v1 rule (superseded by the v2 JSON) | `analysis/look2_allleads_weights_2026-12-08/look2_weights_allleads_v1.json`, commit 0629f753, SHA-256 ba0bee4351234e37f8b472b75dd579a5c7b7db3b8d05eb755ebfc24ff86b53a1 (same code reproduces v1's primary arrays with difference 0) |
| Reference tests | `p18b_look2_reftests.py`, `analysis/look2_reftests_2026-12-08/` (`reftests.json`), commit 0629f753: historical Table 9b by the original unrestricted path, 80 cells (2 exposures × 2 weightings × 20) × 3 levels = 240 cell-levels, each comparing estimate, CRV1 SE and, for both bias rules, critical value, half-length and both ends: difference 0; 24 of 24 printed entries match; look-2 code bridge on the 80 cells at 95%: estimates 8e-15, SEs 2e-13 (relative), bootstrap t draws 1.2e-12; v4 fixture exact (288 numbers); hashes; all passed |
| v4.2 validation (code before run) | `p18b_look2_wcr.py` with `--weights-v2` (commits 0629f753, c7111203); outputs `analysis/look2_wcr_v2_2026-12-08/` (main, confirm, b9999, joint, fixture; pilot `pilot20/` in c7111203), commit 0492d83a226c9dd4f3f3a5337f12e71d77ac7bfe |
| 2026-target fixture v2 | `look2_wcr_v2_2026-12-08/reference_fixture_2026_targets_v2.json`, SHA-256 fcf1664b43375634b7b8cb039189efc6104b57293bc0134c42f8d1ad641a06e0; reference test `look2_reftests_2026-12-08/reftest_fixture_v2.json`: 320 numbers reproduced, difference 0 |
| Failed unrestricted validation | code fffa509325d23d632c535dc1f17ebe31c8a1380d; outputs 3e1b5678da7930305922aad46be7694cab6f9d3a; diagnostics 2cf6244d41e6a26bd5bdb487572901a15de71dc5 |
| Restricted validation code (written before the run) | `p18b_look2_wcr.py`, commit 17ccdff0b41f88694afd66db0ff9ae2771d1084f, SHA-256 17d6c57f4091dd4411e16db4e6f49da38ea890e5aa1e1dcd4891cd503c7cfffb; imports `p18b_look2_sim.py` (SHA-256 5ca3ae61…5b3ccd) |
| Outputs, report, fixture | `analysis/look2_wcr_2026-12-08/` (main, confirm, b9999, joint; `tables.md`, `summary.json`), commits a2245ac26032d4c53fa727d27f17ffeaa875c6af and 0e246dc79d91e1f04734f65fe073223d59aa0799 |
| 2026-target fixture | `reference_fixture_2026_targets.json`, SHA-256 5d2efe7879cc9f3a4414dd175a90533ba5f0578d89db1346eae36fa31f0bc690 (`p18b_look2_fixture.py`) |
| BLS detailed-industry productivity (2026-09-24 release) | SHA-256 9c1213923977e6dcefd20b6185537434e9057428cb9a16b3329a8ccb4dd117dd |
| OEWS May 2019 national four-digit (oesm19in4.zip) | SHA-256 384b7dff0f56059b0d84e966a4858b595fd0613c35fef7e5feab43cee9b73eaa |
| RPS tracker (2026-12-01) | SHA-256 25d98339c8cecfc8612e36e8e469629324246505673651f814746bde82590877 |
| Eloundou et al. occupation file (2026-10-24) | SHA-256 40c74f53de40aec91c0017d80690cbba915f83a8bb414bcf2f884692f1749acb |
| Dingel–Neiman telework (2026-11-05) | SHA-256 42ff3ae084478b554526671710b53a16d39f88c3eebb24f56f46372d7243bd40 |
| Software | Python 3.12.14, NumPy 2.3.5, SciPy 1.18.1, pandas 2.3.3; spark-5856, core 4, one thread |

**Checks** (in `main/meta.json`): cross-section versus panel estimates $2\times10^{-13}$, CRV1 and CRV3 standard errors $5\times10^{-12}$ (relative); restricted bootstrap statistics against a brute-force panel restricted bootstrap $10^{-10}$; the inner shift-interval maximum never below a 4,001-point grid and at most 0.0007 above it (grid step 0.0025); inversion endpoints 64 of 64 correct (selection: the primary specification on the first noise panel of the checks stream, both exposures, steps and $M$, CRV1 and CRV3, i.e. 16 intervals, each probed just inside and just outside both hull ends at $10^{-4}$ standard errors; a check of the hull ends, not of the outer search, which v4.2 adds as a dense-grid comparison); leave-one-sector-out designs well conditioned (largest condition number 1,131, companion; no failed jackknife replicate). **v4.2 adds** (in `look2_wcr_v2_2026-12-08/main/meta.json`): a dense outer-grid comparison (8,001 candidate nulls) on every disconnected or near-zero (an end within 0.25 standard errors of zero) 97.5% acceptance set found on 40 noise panels, all designs, exposures, specifications, targets and both studentizations: 94 tests (54 non-convex, 40 near zero); hull ends agree with the dense grid to a median of 0.001 and a 90th percentile of 0.003 standard errors; four sets, each in three to five pieces, differ by 0.30–0.81 standard errors at one end; changes in whether the hull excludes zero: 0; cases where the hull covers zero but zero itself is rejected (it falls in a gap between pieces): 2. Under descriptive reporting the endpoints are the result, so prereg v4.3 prints, at each end, the outermost accepted value recovered by either search after local refinement (the conservative choice) and lists both values where they disagree. The dense grid is a check, not a proof that every disconnected piece has been found. The other v4 checks repeat with the same results (cross-section vs panel $2\times10^{-13}$, restricted t* $7\times10^{-11}$, inner maximum vs grid at most 0.0007, endpoints 64 of 64).

# 7. Two notes for the protocol

**Reusing the weights and the bias bound in the companion (Review B §2.2).** A drift $\delta_t E_i$ enters any of the companions with coefficient exactly $\delta_t$ on $E_i \times 1[t]$, because $E_i$ is among the regressors whatever controls are added or industries dropped; so $g'\hat\beta$ is biased by $g'\delta$ in every specification, and the bound $b_M = M\lVert P'g\rVert_1$, which depends only on $g$ and $M$, is unchanged.

**The v1 RPS weights oscillated, and amplified sector shocks and revisions (Review B §2.3; corrected wording per round-4 Review A).** The v1 RPS step-1 weights at $M = 0$ were −0.19, −2.65, +4.52, −4.62 and +3.02 on 2015–19, chosen under the archived *industry-level* covariance, in which adjacent leads are highly correlated. Year-specific sector shocks are not differenced away. Three different quantities: (a) the archived *sector-bootstrap* SD evaluated at those weights is 2.55 hundredths of a log point (it did not choose the weights); (b) the simulated SD of the estimate is 7.7 under archived persistence and 18.6 under independent sector shocks (both ×1); Eloundou's smoother weights give 5.3 and 6.8; (c) v4.2's weights are chosen under a third basis, the industry covariance plus modeled sector × year shocks (Section 1b), under which the v2 RPS step-1 weights have a model SD of 4.68. Because the estimate is $\hat\beta_{2026} - w'\hat\beta_{pre}$, a revision that moves the 2017 or 2018 coefficient by $x$ moves the RPS step-1 estimate by $-4.52x$ or $+4.62x$. v4 kept those weights, and the cost showed up as the very large RPS step-1 detectable effects above; v4.2 replaces them (v1 stays on record). The version bridge (step 3, revisions on common survivors) will report how much revisions moved the estimate.
