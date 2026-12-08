---
title: "Does AI Use Explain the US Productivity Pickup? Early Evidence from States, Industries and the Industries That Make AI"
author: "Marek Kolodziej"
date: "Draft v1, 8 December 2026. Working paper; not peer reviewed."
thanks: "Repository: github.com/mkolod/ai-labor-program, `papers/p18b_ai_use_productivity/` (branch p18b-paper). The two registered tests follow an analysis plan frozen on 7 December 2026 before any post-2022 outcome was loaded; every other analysis here is exploratory and was specified after those results were seen (Section 3). AI disclosure: the author used an AI assistant (Claude, Anthropic) for coding and drafting and reviewed all content, for which the author is responsible. One cited study (Massenkoff and McCrory 2026) is Anthropic research."
abstract: |
  US labor productivity has grown about 1.4 percentage points a year faster since late 2022 than over 2005–22. Did the industries and states that use generative AI most pull ahead? Not detectably, so far. Tests of reported AI use are too imprecise to resolve an effect of the size reported time savings imply: across 2,350 state-by-industry cells, each extra point of work hours that AI is predicted to save goes with about half a point a year of faster productivity growth, against a quarter point if every saved hour became output, and the design could reliably detect only effects about nine times that large. The measured pickup sits instead in the industries that make AI. Four producer industries (software, data hosting, computer systems design, computer hardware) account for essentially all of a +0.30-point annual acceleration across 57 industries, mostly because their job growth slowed while output kept rising. Industries with more AI-exposed tasks gained more output per hour in 2023–25, about 7% between the 75th and 25th percentile, but they were already pulling ahead before 2020. Above that trend the gap is about 3%, roughly 1.5–2% a year, and includes zero once the trend may bend modestly. The data neither show broad AI-driven gains nor rule them out.
---

# 1. Introduction

Since ChatGPT's release in November 2022, output per hour in the US nonfarm business sector has grown about 2.7% a year, roughly 1.4 percentage points (pp) a year faster than its 1.3% pace over 2005–22 (Kolodziej 2026). That shift is about the size of the late-1990s information-technology boom, which raised labor productivity growth by roughly 1.5 points a year (Oliner and Sichel 2000; Jorgenson, Ho and Stiroh 2008). It is tempting to credit generative AI. The companion paper to this one showed that four years of aggregate data cannot say whether AI is behind it: a national time series has one pickup and many candidate causes, from a cyclical rise in utilization to post-pandemic reallocation and capital deepening (Fernald 2026; Abdelrahman and Foerster 2026).

This paper asks a narrower question that public data can answer: **did productivity growth speed up more where AI is used more?** If AI drives the pickup, industries and states whose workers report larger AI time savings, or whose tasks are more exposed to large language models, should have pulled ahead of the rest after 2022. We answer with three pieces of evidence, in decreasing order of evidential weight.

First, two **registered tests** relate productivity acceleration to AI use. The main one compares 2,350 state-by-industry cells: each cell's 2019 occupation mix, combined with the hours workers in each occupation say generative AI saves them (Bick, Blandin and Deming 2026), gives the cell a predicted dose of AI time savings. The second relates each state's quarterly output per hour to the share of its firms that use AI. Both were fixed in a plan frozen before any post-2022 outcome was loaded. Both are inconclusive. The cross-section's slope is positive but imprecise, and its interval contains both zero and the value that full conversion of saved hours into output would imply. The design could reliably detect only effects about nine times the size reported savings can produce, which was known before the freeze.

Second, an **exploratory decomposition** asks where the measured acceleration came from. On fixed 2019 output weights, the 57 matched private industries accelerated by +0.30 points a year, and four AI-producing industries account for essentially all of it. Their productivity rose mostly because their employment growth slowed while their output kept growing.

Third, an **exploratory event study** on 151 national industries measured per hour finds that industries with more AI-exposed tasks (Eloundou et al. 2024) raised output per hour more after 2022. But they had been pulling ahead since at least 2015. Above a straight-line extension of that earlier trend, the excess is modest, about 1.5–2% a year by 2025, and its interval includes zero once the counterfactual trend is allowed to bend by half its largest pre-2020 bend. Reported AI time savings, fully converted into output, could account for only about 3% of the gap.

What does this mean for decisions? For **productivity forecasts**, the evidence so far neither shows broad AI-driven gains in AI-using industries nor rules them out; the pickup in the national numbers is, in our matched industries, a pickup in the industries that build AI. For **workers**, the clearest labor-market fact is that employment growth in the AI-producing industries turned from +2.9% a year in 2014–19 to −1.3% a year in 2023–25 while their output kept rising; whether AI inside those firms caused it, or the post-2022 tech hiring correction and higher interest rates did, these data can't say. For the **AI industry**, measured gains are concentrated in its own production, consistent with an early stage of diffusion in which complementary investment and reorganization lag the technology (David 1990; Brynjolfsson, Rock and Syverson 2021; Baily et al. 2025). Early data are not a forecast: adoption is rising fast, and an effect that is small now can grow.

The paper also contributes a template for testing a technology's productivity effect while it is still arriving: a pre-registered dose design with an explicit full-conversion benchmark, inference that allows for broad-sector shocks with few clusters, a decomposition that separates producers from users, and a pre-registered second look in September 2027 when 2026 industry data arrive (Section 9).

Section 2 relates our results to prior work. Section 3 states what was fixed in advance. Sections 4–5 describe data and methods, Section 6 the registered results, Sections 7–8 the exploratory decomposition and event study, Section 9 the second look, and Section 10 what the results mean.

# 2. Related literature

**AI use and time savings.** Bick, Blandin and Deming (2026) document rapid adoption of generative AI: by late 2024 nearly 40% of US adults aged 18–64 used it, and reported time savings equaled about 1.4% of all work hours. Their St. Louis Fed Real-Time Population Survey (RPS) provides our dose and our benchmark. On the firm side, the Census Bureau's Business Trends and Outlook Survey (BTOS) shows low but rising AI use, concentrated in information and professional services (Bonney et al. 2024). Task-exposure measures rate what large language models *could* do rather than what workers report they do (Eloundou et al. 2024); Massenkoff and McCrory (2026) combine such ratings with observed usage. Yin and Ogut (2026) show that usage-log exposure measures inherit the selection of each platform's users, a caution for log-derived measures that does not transfer directly to survey reports like the RPS.

**Industry evidence since 2022.** Çakır Melek and Miller (2026) combine the Chicago Fed's quarterly industry productivity data with BTOS and find that higher-adoption industries tended to grow faster but that adoption explains little of the change in aggregate contributions; a few industries carry most of the gain. Leukhina and Bass (2025) find a positive correlation between industry productivity growth over 2019–24 and AI use across 19 industries, with information services highest on both. Hobijn et al. (2025) find that post-2019 growth is mostly within industries, with little reallocation. Carollo et al. (2026) review the evidence and judge AI's aggregate productivity effect small so far, with the pickup largely predating generative AI's diffusion.

**Firm and task studies.** In a customer-support deployment, an AI assistant raised issues resolved per hour by about 14–15% on average (Brynjolfsson, Li and Raymond 2025). Earlier AI adoption showed firm-level effects without detectable industry-level effects (Acemoglu et al. 2022), Danish administrative data show near-zero earnings and hours effects of chatbot adoption so far (Humlum and Vestergaard 2025), and AI-investing firms grew mostly through product innovation (Babina et al. 2024).

**Diffusion and measurement.** General-purpose technologies raise measured productivity only after complementary investment in skills, processes and organization, which can make measured productivity dip first and rise later (David 1990; Brynjolfsson, Rock and Syverson 2021). Firms' ability to absorb a new technology depends on their prior related knowledge (Cohen and Levinthal 1990), so early gains should concentrate where that knowledge already sits, among the producers. Baily et al. (2025) argue that generative AI has features of both a general-purpose technology and an "invention of a method of invention," and that integration is historically slow.

**Methods.** Our inference follows the few-cluster literature (Bertrand, Duflo and Mullainathan 2004; Cameron, Gelbach and Miller 2008; MacKinnon, Nielsen and Webb 2021, 2023; Webb 2023), and our trend bounds follow Rambachan and Roth (2023).

Table 4 in Section 10 sets each comparable prior finding beside ours and says where they agree, differ or cannot be compared.

# 3. What was fixed in advance, and what wasn't

The analysis plan (v1.6) fixed the estimating equations, sample rules, doses, weights, pretrend gates, inference method and the label each registered outcome would receive. It was internally frozen at commit 4c491d94, recorded on 8 December 2026 at 03:28 UTC (the evening of 7 December in Pacific time), before any productivity outcome for 2020 or later was opened. A blind loader dropped every post-2022 outcome row at read time until the freeze marker existed, and 18 unit tests check it. The freeze record lists file checksums, seeds and the data cutoff.

The freeze was not the start of our knowledge. We knew P18's national result, the 2010–19 historical outcomes used to calibrate the design, both doses (which predate the outcomes), the BTOS pretrend failure (computed on 2010–19 data before the freeze), and the design's low power. Look 1 was expected to return "Undetermined."

Three things happened after the registered results were seen. (i) One data bug was found and fixed: QCEW files use NAICS 2022 codes from 2022 onward, and our crosswalk listed only 2017 codes, so publishing and broadcasting were dropped in every state. We added the mapping and a test and reran the frozen specification unchanged; every registered number below comes from that rerun, and the original outputs are kept (Appendix A4). (ii) Every analysis in Sections 7 and 8, and the robustness checks in the Appendix, was specified in a dated, committed note before it was computed, but after the registered results were seen. These are exploratory. They carry no multiple-testing correction and decide nothing. (iii) External reviewers read four rounds of the results; their requests led to the sector-clustered event-study inference, the trend-bound relabeling, the NAICS boundary audit and the industry-specific capital shares, all exploratory. The second-look protocol for the event study (Section 9) was frozen on 8 December 2026 at tag `p18b-look2-prereg-v4.3`, before any 2026 data existed, and was itself shaped by the look-1 results it follows up.

# 4. Data

**Combined state-by-industry panel.** The outcome is the productivity *acceleration* of each state × industry cell: mean annual growth of real value added per job in 2023–25 minus its 2014–19 mean, in points a year (2020–22 left out). Real value added comes from BEA state GDP by industry (57 private lines), jobs from QCEW. Of 2,508 cells that met the pre-set disclosure mask, 2,350 remain at look 1; the 158 lost cells hold 3.7% of 2019 jobs, mostly suppressed for the first time in 2025.

**The AI-use dose.** Each occupation group *o*'s share of work hours saved with generative AI, *h<sub>o</sub>*, is the equal-weight average of the four 2025 RPS waves, with non-users counted as zero. A cell's dose is

```math
D_{rj} = \sum_{o} w_{o\mid rj}\, h_o ,
```

where *w<sub>o|rj</sub>* is occupation *o*'s share of employment in industry *j* in state *r* in May 2019 (BLS OEWS). The employment-weighted mean dose is 1.54% of hours, with a standard deviation (SD) of 0.44 points across cells. The dose is *predicted* savings: national occupation-level reports mapped through pre-pandemic staffing, not savings measured in each cell. A second dose, the BTOS share of firms using AI (2025Q1–Q3, by industry), is firm-weighted and used for direction only.

**Quarterly state panel.** Quarterly real GDP per hour by state (BEA, CES hours) and the BTOS state share of AI-using firms, 2024Q1–2025Q3: 284 state-quarters in 46 states (small-sample BTOS suppression removes five states).

**National industry panel (exploratory).** 151 four-digit industries from BLS detailed-industry productivity, 2015–2025, measured per *hour*. Each industry gets two exposures from its May 2019 occupation mix: the RPS hours saved, and the human-rated task exposure ("beta") of Eloundou et al. (2024). Both are scaled so one unit is the gap between the 75th- and 25th-percentile industry. With 2019 job weights they correlate 0.63 (0.38 unweighted). The 151 industries hold 43% of 2019 private employment, but only 16–23% of the employment in the most exposed tercile of industries: colleges, physicians' offices, management of companies, computer systems design, banks, real estate and engineering services are among the large exposed industries the panel leaves out.

# 5. Methods

## 5.1 The registered cross-section

```math
\Delta g_{rj} = \alpha_r + b\,D_{rj} + c\,\mathrm{EmpShock}_{rj} + \sum_{k=1}^{4} \gamma_k\,\mathrm{AIprod}_{k,j} + u_{rj}
```

State intercepts *α<sub>r</sub>* absorb anything common to a state. EmpShock, the cell's 2019–21 employment change, controls for the pandemic. Four dummies for the AI-producing industries (computer and electronic products; publishing including software; data processing and hosting; computer systems design) keep chipmakers' and software firms' gains from being read as AI *users'* gains. Cells are weighted by 2019 employment. The headline is *b*: points a year of faster productivity growth per point of predicted hours saved.

**The benchmark.** If every saved hour became output, one point of hours saved would raise output per worker by about 0.79% (the plan's conversion factor from saved hours to output per hour), built up over the three-year window, so full conversion implies *b* ≈ 0.79/3 ≈ +0.26 points a year per point of dose. The plan set magnitude thresholds in SD units: "large" means more than 1 point a year per SD of dose (2.26 per point for RPS).

**The pretrend gate.** The same equation on history (2015–19 growth minus 2010–14 growth) gives a placebo slope; a dose passes if it lies within ±0.263 per point (scaled to units for BTOS).

**The quarterly test.** ln *y<sub>ut</sub>* = *α<sub>u</sub>* + *λ<sub>t</sub>* + *β*<sub>0</sub>*D<sub>u,t</sub>* + *β*<sub>1</sub>*D<sub>u,t−1</sub>* + *ε<sub>ut</sub>*, with state and quarter effects; the headline *β*<sub>0</sub> + *β*<sub>1</sub> is the change in output per hour one quarter after a sustained one-point rise in adoption. A pre-set lead check requires the sum of two leads to lie within ±0.18% per SD of the adoption rise.

**Labels and levels.** A 10% budget is split across two looks by Bonferroni: 2% at look 1 (2023–25 data), 8% at look 2 (with 2026), with Holm across the two doses within a look. Labels are Positive, Negative or Undetermined. Magnitudes always get 90% intervals whatever the label.

## 5.2 Inference with few effective clusters

> **Box: what a panel can and cannot see**
>
> *Fixed effects.* Suppose AI saves lawyers more time than cooks. Legal services in Boston and in St. Louis then get higher doses than restaurants in either city. But Boston's whole economy may have grown faster after 2022 for reasons unrelated to AI, say a biotech boom. A state fixed effect gives each state its own baseline, so the comparison becomes *lawyers versus cooks within Boston* and *lawyers versus cooks within St. Louis*, never Boston's lawyers against St. Louis's cooks. In the national event study, industry fixed effects remove permanent differences between industries, and year fixed effects remove everything common to all industries in a year, *including the national pickup itself*. What remains is whether more exposed industries moved *relative* to less exposed ones. That is why a cross-section cannot see a gain shared equally by every industry: the "missing intercept."
>
> *Why clustering matters.* Legal services in Boston and legal services in St. Louis are not two independent experiments. A shock to the legal business, such as a slump in corporate deal-making, hits both at once. If we treated our 2,350 cells as independent, we would count the same legal-sector shock 51 times and believe we knew far more than we do. Clustering lets observations in the same group share shocks. Here the doses vary mainly *across* industries, because occupation mix is an industry trait, so the relevant groups are broad sectors: our 2,350 cells behave like 6–7 independent sectors, and the 151 national industries like 4–6.
>
> *What this costs.* With so few effective groups, the textbook clustered standard error is itself unreliable. In a simulation that adds sector-by-year shocks of the estimated size to the actual event-study exposures, tests that cluster by industry rejected a true null in 28–45% of draws at a nominal 10%.

**The wild cluster bootstrap.** With few clusters we use the wild cluster bootstrap (Cameron, Gelbach and Miller 2008), which redraws one random sign per sector, refits, and reads the test's critical values off the redrawn statistics; Webb's six-point weights improve it when clusters are very few (Webb 2023; MacKinnon, Nielsen and Webb 2023). In the pre-freeze simulation for the cross-section, the analytic test with *t*(17) critical values rejected a true null in 17–26% of draws at a nominal 10%; the sector wild bootstrap rejected 8–10%, and its 90% intervals covered 88–89% of the time. The registered test imposes the null, clusters by the 18 two-digit sectors, uses 9,999 draws, and inverts the test over a grid for intervals. The national event study clusters by 12 broad sectors.

**Why not Driscoll–Kraay.** Driscoll–Kraay standard errors allow correlation across units and over time, but they average over time periods and need a long time dimension to be reliable (Driscoll and Kraay 1998; Hoechle 2007). Our quarterly panel has 7 quarters, the annual panel collapses time into one acceleration per cell, and the event study has 11 years. Short panels with serial correlation are where conventional inference fails (Bertrand, Duflo and Mullainathan 2004). With few sectors and a short time dimension, the recommended tool is the wild cluster bootstrap with clusters at the level of the shared shocks (MacKinnon, Nielsen and Webb 2021, 2023), so we use a sector wild cluster bootstrap instead.

## 5.3 The national event study (exploratory)

```math
y_{it} = \alpha_i + \lambda_t + \sum_{k \neq 2022} \beta_k\, E_i\, 1[t=k] + \varepsilon_{it}
```

Here *y<sub>it</sub>* is log output per hour of industry *i* in year *t*, *E<sub>i</sub>* its exposure (in units of the interquartile range), and *β<sub>k</sub>* the gap in year *k* between an industry at the 75th and one at the 25th percentile of exposure, relative to 2022. Weights are 2019 employment. Intervals come from a 12-sector wild cluster bootstrap-t (Webb weights, CRV1 studentization, 9,999 draws); simultaneous (sup-t) bands cover all ten years at once. Every coefficient is converted to a percent gap, 100(*e<sup>β</sup>* − 1).

**Trend bounds.** Exposed industries were already diverging before 2020, so a raw post-2022 gap partly continues an old trend. Following Rambachan and Roth (2023), we bound the counterfactual drift path *δ<sub>t</sub>* (with *δ*<sub>2022</sub> = 0) by limiting its curvature: every second difference must satisfy |*δ*<sub>*t*+1</sub> − 2*δ<sub>t</sub>* + *δ*<sub>*t*−1</sub>| ≤ *M*. At *M* = 0 the counterfactual is a straight line through the pre-period; at *M* = 0.5*M̄* it may bend by half the largest bend observed among the 2015–19 leads. The excess over trend is an affine contrast of post-2022 and lead coefficients whose weights minimize interval length, and the interval adds the worst-case bias through the bias-aware critical value applied to the bootstrap-*t* distribution.

# 6. Registered results: the use tests are too imprecise to answer

*Everything in this section is pre-registered; the numbers come from the rerun after the NAICS fix.*

**Table 1. Registered results (look 1, 2023–25). Slopes per point of dose; 90% intervals by inverting the sector wild cluster bootstrap; two-sided p**

| Estimate | Value | 90% interval | p | Label or gate |
|--------------------------------------|----------:|--------------------:|------:|------------------------------|
| **Cross-section, RPS hours saved (headline)** | **+0.52** | −0.75 to +2.44 | 0.52 | **Undetermined**; pretrend gate passed (+0.04 vs ±0.26) |
| Same, per SD of dose | +0.23 | −0.33 to +1.08 | | |
| Cross-section, BTOS firm adoption | +0.030 | −0.118 to +0.198 | 0.69 | **Undetermined**; pretrend gate **failed** (+0.057 vs ±0.020) |
| RPS, AI users only | +0.49 | −0.77 to +2.36 | 0.54 | companion |
| RPS, industry-mean part / within-industry part | +0.51 / +0.92 | −0.77 to +2.42 / −0.74 to +2.68 | 0.54 / 0.30 | companions |
| RPS minus its pre-2020 placebo slope | +0.49 | −1.92 to +3.93 | 0.74 | companion |
| RPS, without AI-producer dummies | +1.36 | −0.01 to +3.01 | 0.105 | companion |
| National per-hour gradient (28 lines, 44% of matched jobs) | +3.50 | −2.42 to +9.36 | 0.27 | companion |
| Same, per job / hours per job | +3.63 / +0.12 | −4.19 to +9.19 / −2.24 to +0.71 | 0.32 / 0.75 | companions |
| National scenario: share of P18's +1.4 pp explained if effects are proportional to dose | 58% | upper end 270% | | "no informative limit" |
| **Quarterly, BTOS state adoption, b0 + b1 (% per point)** | **+0.060** | −0.35 to +0.47 | 0.81 | **Undetermined**; lead check **failed** (+0.186 vs ±0.18) |

*Notes.* 2,350 cells, 2019 employment weights, state fixed effects, pandemic control, producer dummies; 18-sector wild cluster restricted bootstrap, Webb weights, B = 9,999, seed 20261207. Full-conversion benchmark: ±0.263 per point (RPS), ±0.0198 (BTOS). Exclusion flags at 90%, 98% and 99% are in Appendix A1. Quarterly: 284 state-quarters, 46 states, state and quarter effects.

**The headline is positive but imprecise.** Across cells, each extra point of predicted hours saved goes with about half a point a year of faster productivity growth. Full conversion of saved hours would give about a quarter point. The interval is wide enough to contain zero, the full-conversion value and a slope nine times larger; the only magnitude it rules out, at the pre-set 90% reading, is a large negative effect of more than 1 point a year per SD of dose. The registered label is Undetermined. Its registered companions agree in sign and none is decisive. The business-adoption dose is also Undetermined, and its pretrend gate failed: in 2010–19, industries that would later adopt AI were already accelerating, by nearly three times the gate's limit.

**Imprecision was the expected outcome.** At 80% power and the registered 2% level, the minimum detectable RPS slope is 2.3 points a year per point of dose, about nine times the full-conversion value. The design could detect only effects far larger than reported savings can produce. A low explanatory power is not evidence against AI either: the dose explains 0.30% of the variation in cell acceleration after controls, and a true effect at the full-conversion value would explain only about 0.08%.

**Why the producers matter.** Dropping the producer dummies nearly triples the slope, to +1.36, because the AI producers have high doses and accelerated sharply. That is the gap between a cross-section that credits the producers' own gains to AI *use* and one that doesn't; Section 7 shows why the distinction matters.

**The national per-hour companion and the scenario.** On the 28 lines where BLS publishes hours, the per-hour gradient is larger (+3.5 points a year per point) and as imprecise. The registered national scenario, which assumes effects proportional to dose, zero effect at zero use and no spillovers, would assign 58% of P18's pickup to AI use; its interval runs past several times the whole pickup, so the pre-set rule labels it "no informative limit." It is an illustration, not a finding.

**The quarterly test is a null.** A one-point rise in a state's share of AI-using firms, sustained for two quarters, goes with about +0.06% higher output per hour. The pre-set lead check narrowly fails (by 0.006). A test of one-quarter responses cannot see multi-year organizational lags, so it says nothing about medium-run effects.

**Sensitivity of the cross-section.** The cells inherit most of their dose variation from a handful of sectors: the effective number of sectors is 7.0 for RPS (professional services alone holds 30% of the partialled dose variation) and 6.0 for BTOS. Dropping one sector at a time moves the RPS slope between +0.18 (manufacturing dropped) and +1.10 (management of companies dropped); no single drop makes it decisive. Exploratory variants (Appendix A3) leave the picture unchanged: equal cell weights turn both slopes slightly negative, and a pay-growth control absorbs four-fifths of both, though pay also responds to productivity.

# 7. Exploratory: the pickup sits in the industries that make AI

*Everything in this section is exploratory and descriptive: specified after the registered results were seen, in dated notes committed before computation. Nothing here changes a registered label.*

**Which measure of the pickup?** The plan's sanity check compared the matched cells' own acceleration with the national break and failed: the cells *decelerated* (−0.36 points a year) while the nation accelerated. The answer depends on weights and universe more than on data. Over the same windows (2023–25 against 2014–19), BLS nonfarm output per hour accelerated by +1.16 points a year and BEA private real GDP per QCEW job by +0.86. Within our 57 matched lines, a chained index per job gives +0.45, fixed 2019 output weights +0.30, and fixed 2019 job weights −0.23.

Figure 1 shows the exact bridge between the last three. Start from −0.23, the acceleration in the industry of a randomly chosen 2019 job. *Level premia*, each industry's output share minus its job share times its acceleration (a decomposition in the spirit of Tang and Wang 2004), add +0.52: high-value-added, low-employment industries accelerated. The four AI producers supply +0.15 of that and other industries (banks, chemicals, wholesale trade, securities) +0.37. That gives the fixed-output-weight +0.30. *Weight drift*, the rising nominal share of accelerating industries, adds +0.20, and workers moving between industries subtracts 0.05, giving the chained +0.45. Workers moving into more productive industries did *not* drive the pickup. The step from −0.23 to the cells' −0.40 is mostly banks, which accelerated sharply but have almost no 2019 employment in the kept state cells.

A job-weighted index answers a narrow question: what happened to productivity in the industry of a typical baseline job. It is not the median worker's productivity and says nothing about displacement. It also leans on labor-intensive services (food services −2.4 points, other services −6.5) whose real output is hard to measure.

![Exact decomposition of the acceleration across the 57 matched industries, 2023–25 against 2014–19 (pp per year). Exploratory, descriptive.](figures/p18b_f3_bridge.pdf){width=92%}

**Which industries carried it?** We define an industry's *contribution* as its 2019 share of output times its acceleration, in points a year. Contributions sum to the fixed-weight aggregate, and because the weights are fixed they exclude gains from reallocation. Banks illustrate the arithmetic: credit intermediation accelerated by 6.4 points a year (from −1.5% to +4.9% a year in output per job) and produced 4.6% of the matched output, so it adds 6.4 × 0.046 ≈ +0.30. A large acceleration in a tiny industry adds little.

![Contributions to the +0.30 pp/yr fixed-weight acceleration, by industry. Exploratory, descriptive.](figures/p18b_f2_contributions.pdf){width=92%}

Figure 2 gives the answer. The four AI producers together contribute +0.30 points a year, essentially all of the aggregate: data processing and hosting +0.13, computer systems design +0.12, publishing including software +0.08, and computer and electronic products −0.02. The other 53 industries net to about zero. Outside the producers, a few industries with large gains (banks +0.30, chemicals +0.14, retail +0.10, securities +0.09) offset many slowing ones (other services −0.19, management of companies −0.11, insurance −0.10). Banks and chemicals do not stand out as AI users; interest-rate margins (the bank line includes Federal Reserve banks) and prices are plausible explanations. The producers hold 7.5% of 2019 matched output and 3.8% of jobs. Their contribution is positive in every draw of a bootstrap over states and on every way of grouping the information industries (+0.30 to +0.38). Their *share* of an aggregate this close to zero is unstable, so we report points, not shares.

**How did the producers gain?** Productivity acceleration splits exactly into an output part and a labor part. By a rule fixed before computation, an industry's gain is "jobs-led" if slower job growth accounts for more than half of it.

**Table 2. The AI producers: output kept growing while job growth slowed (BEA real value added, QCEW jobs; growth in % a year)**

| Industry | Output 2014–19 | Output 2023–25 | Jobs 2014–19 | Jobs 2023–25 | Productivity accel. (pp/yr) | Reading |
|------------------------------------|---------:|---------:|---------:|---------:|-----------:|-------------------|
| Computer and electronic products | +4.5 | +0.1 | +0.2 | −2.8 | −1.3 | no acceleration |
| Publishing, incl. software | +7.5 | +9.7 | +0.6 | −1.6 | +4.4 | output-led |
| Data processing and hosting | +12.0 | +13.5 | +6.5 | +0.6 | +7.4 | jobs-led |
| Computer systems design | +9.4 | +9.0 | +4.2 | −1.1 | +4.9 | jobs-led |
| Publishing + broadcasting + data processing† | +7.9 | +8.8 | +0.7 | −1.6 | +3.2 | jobs-led |
| Four producers (fixed 2019 output weights) | | | | | +4.0 | output −0.3, jobs −4.2 |

*Notes.* †A group closed under the NAICS 2022 reclassification, which moved about 203,000 of the 320,000 jobs in internet publishing, broadcasting and search out of data processing in 2022; because the windows skip 2022, the break moves line accelerations by less than 1 point (Appendix A5). Readings are unchanged with KLEMS hours as the labor input.

Output grew on average over 2023–25 in every producer line. By 2025 producer output stood 8% (computer products, about 1% a year) to 143% (data processing and hosting, about 16% a year) above 2019. What changed is employment: summed producer jobs grew 2.9% a year in 2014–19 and fell 1.3% a year in 2023–25. Producer employment stopped growing after 2022 and fell in 2024–25. That timing fits the post-2022 tech hiring correction and the rise in interest rates as well as AI-driven efficiency inside the producers; aggregate timing cannot separate them. Faster investment in computers and software explains only a sixth of the producers' acceleration: using each producer's own ICT income share from the BEA–BLS production account cuts it from +4.0 to +3.3 points a year, and it does not remove the jobs-led pattern.

**What this means for the AI question.** In our matched industries, the fixed-weight pickup is a pickup in the industries that build AI, and their gains came mostly from producing more with fewer added workers. A cross-industry test of AI *use*, which by design sets the producers aside, is therefore looking for a gradient across user industries whose aggregate barely moved. That is consistent with the registered nulls, and it does not change them.

# 8. Exploratory: task-exposed industries pulled ahead, but they already were

*Everything in this section is exploratory. The event-study specification was committed on 7 December 2026 before estimation, after the registered results were seen; the sector-clustered inference and trend bounds were added after external review. The intervals are provisional: the 12-sector bootstrap-t has not been size-validated for these contrasts.*

![Event study: output per hour in industries at the 75th versus 25th percentile of exposure, relative to 2022. Points with pointwise 90% and 95% intervals and simultaneous 90% bands from the 12-sector wild cluster bootstrap. Exploratory.](figures/p18b_f1_event_study.pdf){width=100%}

Figure 3 shows the two paths. For **task exposure**, the gap between an industry at the 75th and one at the 25th percentile rose from 2022 to about 4.9% in 2023, 7.1% in 2024 and 10.1% in 2025: about 3.3% a year. Most of it is more output rather than fewer hours (output +5.8%, hours −1.4% on average over 2023–25). The sign of the 2023–25 average survives dropping any one of the 12 broad sectors, the AI producers, a telework control (Dingel and Neiman 2020) and a control for the industry's 2019–22 hiring surge. For **reported time savings**, the gap is smaller (about 5.9% by 2025) and fragile: with sector clustering its average covers zero, and dropping food services cuts it to about 1.3%.

**The trend.** The task-exposure gap did not start in 2023. In 2015 more exposed industries were 6.7% *behind* their 2022 relative position, and they closed that gap at about 1.4% a year through 2019, before the pandemic. A pre-2020 placebo confirms the drift is real: removing the 2015–17 trend takes the 2018–19 gap to about zero. So a large part of the post-2022 gap continues an old divergence, plausibly the diffusion of cloud software and automation, rather than anything new.

**Table 3. Event-study gap and the excess over the earlier trend (% gap per interquartile range of exposure; 95% intervals, 12-sector wild cluster bootstrap)**

| Quantity | Task exposure: 2023–25 avg | Task exposure: 2025 | RPS: 2023–25 avg | RPS: 2025 |
|----------------------------------|----------------:|----------------:|----------------:|----------------:|
| Raw gap relative to 2022 | +7.4 (+1.9 to +13.1) | +10.1 | +5.2 (−1.9 to +12.8) | +5.9 |
| Excess over a straight-line trend from 2015–19 leads | +3.0 (+0.4 to +5.7) | +5.5 (+3.0 to +7.9) | +5.5 (+1.0 to +10.3) | +8.6 (+3.5 to +13.9) |
| Same, trend allowed to bend by half its largest pre-2020 bend | (−4.6 to +18.1) | (−4.0 to +22.0) | (−13.9 to +33.7) | (−16.5 to +42.5) |
| Excess over a straight-line trend from all 2015–21 leads | +3.5 (+0.4 to +6.6) | +6.0 (+3.7 to +8.4) | +5.6 (+0.7 to +10.7) | +8.3 (+2.8 to +14.1) |
| Same, bending trend | (−0.1 to +13.5) | (+0.4 to +17.7) | (−7.6 to +19.9) | (−8.4 to +22.7) |
| Excess over a GLS line fitted to 2015–19 leads alone | +3.6 (−1.1 to +8.5) | +4.4 (+1.1 to +7.9) | +6.1 (−3.0 to +16.0) | +7.3 (+0.8 to +14.2) |
| Raw, with hiring-surge and telework controls | +6.7 | +10.4 | +2.5 | +1.9 |

*Notes.* 151 BLS four-digit industries, 2019 employment weights, industry and year effects. Trend rows: Rambachan–Roth smoothness bounds; affine weights minimize variance under the industry-level bootstrap covariance; bias-aware critical value on the 12-cluster bootstrap-*t* (CRV1), 9,999 draws. *M̄* (largest pre-2020 bend): 1.78 (RPS), 0.74 (task exposure), hundredths of a log point per year². Under a bending trend the estimator's center is not a point estimate of the excess, so only intervals are shown. Equal-weight versions and the full set of estimators are in Appendix A2.

**How large is the excess?** With a straight-line trend from the pre-pandemic leads, the task-exposure excess averages about 3% over 2023–25 and reaches about 4.4–6.0% by 2025, depending on the estimator: roughly **1.5–2% a year** between an industry at the 75th and one at the 25th percentile of exposure, on top of a pre-2020 divergence of about 1.4% a year. Once the trend may bend by half its largest pre-2020 bend, every 2023–25 average includes zero (one 2025 coefficient on the all-leads estimator narrowly excludes it). The RPS excess is larger as a point estimate but far less stable.

**Scale.** For scale only, since one is a gap between industries and the others economy-wide shifts: P18's aggregate pickup is about 1.4 points a year in output per hour, and the 1995–2004 IT boom added about 1.5 points a year. The excess applies to the more exposed part of an industry set that covers 43% of private employment and under a quarter of the most exposed jobs, so it does not translate into a national number, and these comparisons do not identify the national effect.

**Could reported AI time savings explain it?** Project each industry's reported savings on its task exposure with the same weights: across the task-exposure interquartile range, fitted savings differ by 0.38 points of hours. Even if every saved hour became output, that implies a 2025 productivity gap of at most about 0.30%, or 0.20% for the 2023–25 mean under a linear adoption ramp. The observed gap is about 34 times that ceiling in 2025 and about 36 times for the mean. Reported savings could account for about 3% of the 2025 gap. Channels outside reported savings could raise AI's true contribution: quality improvements and new tasks that deflators count as real output, back-end automation (claims processing, routing, fraud scoring) that raises output without any worker reporting "hours saved," and bottleneck tasks whose speed-up frees complementary capital and staff. But a gap 34–36 times the ceiling is implausible for these channels alone, given modest firm adoption. The likelier reading is that something other than AI sorted industries by task content: the continuing pre-2020 trend, the post-2022 hiring correction and rate shock, or demand and price shifts that held back low-exposure services.

**Two lenses.** RPS measures *reported use*, assigned at the level of 22 occupation groups; task exposure measures *potential*, at the detailed-occupation level. They correlate only 0.38 across industries (0.63 with job weights). Coarseness doesn't explain the difference: rebuilding task exposure at the RPS's resolution *lowers* the correlation to 0.29, and the RPS ratings are repeatable (split-wave reliability 0.90–0.93). So the measures differ in substance. Reported use may miss enterprise automation, adoption may lag potential, or task potential may proxy for things that aren't AI use. Common 2019 staffing does not make 2025 reported savings exogenous: faster-growing sectors may have adopted AI faster.

# 9. The second look: what September 2027 will report

*The look-2 protocol for the event study is pre-registered and descriptive; the combined panel's second look follows the frozen plan.*

**Combined panel.** At look 2 the state-by-industry cross-section is rerun on 2023–26 with the 2026 RPS dose at its registered 8% level, with the same labels and gates.

**Event study.** The look-2 event-study protocol was written because of the look-1 results above, and every choice in it was made with them in view. Its purpose is to measure what 2026 adds. It was amended twice before any 2026 data existed, all on archived and simulated data. The originally registered unrestricted 12-sector bootstrap failed its own pre-set size rule (a simulated familywise false-label rate of at most 7.5% at a nominal 5%; it reached 12.5% and 10.8% with two studentizations), because 12 unequal sectors are too few for it. The author amended the inference to the restricted (null-imposed) wild cluster bootstrap with a cluster-jackknife (CRV3) studentization and a predeclared confirmation seed; that version passed narrowly (150 of 2,000 panels) but had very low power. To raise power the author then changed the estimator's weights to account for sector-by-year shocks. The final version failed the same size rule narrowly on the confirmation seed (152 of 2,000 panels, 7.6%). The two versions straddled the operational threshold, and these simulations do not establish a meaningful difference in their underlying error rates: realized familywise size is about 6–8% against a nominal 5% in both. As the rule required, look 2 is therefore **descriptive**: estimates and intervals, no significance labels and no verdicts. The protocol was frozen at tag `p18b-look2-prereg-v4.3` on 8 December 2026.

**What it will print.** For each exposure, at a straight-line trend and at half the maximum bend: (i) the **2026 level** of the gap above the pre-2020 trend; (ii) the **2026 excess increment**, the change from 2025 to 2026 beyond the trend's annual drift, printed beside the **raw change** from 2025; (iii) a required companion that adds hiring-surge and telework controls and drops the AI producers; (iv) the output-versus-hours split; and (v) other companions, a version bridge across BLS data vintages, and the list of industries that drop out. Each estimate carries 90% and 97.5% intervals from the restricted bootstrap. In simulation, the 97.5% intervals covered 95.3–98.5% of the time at a straight-line trend and 98.3–100% at the bending trend; the 90% intervals are nominal.

**What it can and cannot answer.** The 2026 level partly carries the gap already seen by 2025; only the 2026 change is identified by new data. Precision is limited: under archived noise, an excess increment would need to be about 6% (task exposure) or 19% (RPS) to be detected 80% of the time, about 4 and 8 times the historical pace. A persistent level gain and a small increment can coexist. Nothing in look 2 can attribute the gap to AI or speak for industries outside the 151. Both looks run on the first BLS release that includes 2026 for every industry group, expected in September 2027.

# 10. What it means, and what it doesn't

**For productivity.** In the industries we observe, higher task exposure predicted a larger productivity gain after 2022. Part of the gap predates that year, and the estimated excess includes zero under modest departures from a straight-line trend. The registered tests of reported use remain too imprecise to resolve an effect at the time-savings benchmark. The fixed-weight matched index accelerates only because four producer industries do, and the task-exposure gap is far too large to be reported time savings alone. A cross-section also cannot see a gain shared equally by every industry, so none of this bounds AI's national contribution from above.

**For workers.** These data don't establish whether AI is displacing workers. The producers' employment growth turned from +2.9% a year to −1.3% a year while their output kept growing, a labor-market fact whatever its cause, and consistent with evidence of slower hiring of young workers into AI-exposed occupations without a rise in their unemployment (Massenkoff and McCrory 2026). Telling AI efficiency apart from the tech hiring correction and higher interest rates needs worker-level data on hiring, separations and earnings.

**For the AI industry and its investors.** The measured gains sit in AI's own production, plus banks and chemicals. That is what an early stage of diffusion looks like: absorptive capacity is highest where the relevant knowledge already sits (Cohen and Levinthal 1990), and the complementary investments that let users turn a general-purpose technology into output take years and can depress measured productivity at first (Brynjolfsson, Rock and Syverson 2021). A J-curve would bias our use gradients toward zero now and toward larger values later. One untested possibility is that a few token-heavy users carry substantial AI revenue without broad productivity gains; we have no spending or usage data to test it.

**For policy.** Productivity-based arguments, whether for counting on an AI dividend in budget projections or for expecting large near-term displacement, have no support yet from industry-level use data. Neither is ruled out. The useful policy response is measurement: firm- and worker-level data on AI use, hours and output, linked to industry statistics, would turn tests like ours from Undetermined into informative ones.

**Table 4. Comparison with prior estimates**

| Study | Sample, period, measure | Their finding | Ours | Agree? |
|----------------|------------------|--------------------|--------------------|------------------|
| Çakır Melek and Miller (2026) | Chicago Fed quarterly industry LP, BTOS, 2023Q4–2025Q2 | Higher-adoption industries grew faster; adoption explains little of the shift; gains concentrated | BTOS gradient positive, imprecise, failed pretrend; gains concentrated in producers | Agree on concentration; our design adds the pretrend, which weakens the adoption link |
| Leukhina and Bass (2025) | 19 industries, 2019–24 growth, 2023 AI use | Positive correlation; information services highest on both | Raw correlation positive (0.26 output-weighted); slope falls by 60% once producers are set aside | Agree in sign; differ in reading: the correlation leans on producers |
| Hobijn et al. (2025) | 87 industries, post-2019 | Growth mostly within industries; little reallocation | Workers moving between industries subtracts 0.05 pp/yr | Agree |
| Carollo et al. (2026) | Review of US evidence | AI's aggregate productivity effect small so far; pickup predates genAI | Use tests imprecise; task-exposure gap partly predates 2022 | Agree |
| Bick, Blandin and Deming (2026) | RPS surveys | Savings ≈ 1.4% of all work hours (late 2024) | Used as dose; ceiling: savings explain ≈ 3% of the exposure gap | Not comparable (input, not estimate) |
| Brynjolfsson, Li and Raymond (2025) | One firm, customer support | +14–15% issues resolved per hour | No detectable industry gradient | Not comparable: one task vs industries; our design could not detect gains that size once diluted |
| Acemoglu et al. (2022) | US establishments, 2010–18 AI hiring | Firm effects, no detectable industry effects | No detectable industry effect of use | Agree |
| Humlum and Vestergaard (2025) | Danish administrative data, 2023–24 | Near-zero earnings and hours effects | No detectable use gradient | Agree in direction; different outcome |
| Massenkoff and McCrory (2026) | Occupations, observed exposure | No systematic unemployment rise; slower hiring of young workers | Producer job growth fell; no worker-level data | Not comparable; consistent in spirit |
| Fernald (2026); Abdelrahman and Foerster (2026) | National TFP and LP | Pickup largely utilization or capital deepening | Not tested; our year effects remove the national pickup | Not comparable |

**Limitations.** Three post-2022 years. Doses that vary mainly across six or seven effective sectors. Predicted rather than observed cell-level savings, self-reported. A national panel covering 43% of employment and under a quarter of the most exposed jobs. Value added per job in the state panel but hours saved in the dose. A cross-section that cannot see uniform gains. Adoption is rising quickly, and an effect that is small in early data can grow fast; early data are evidence to date, not a forecast.

# References

Abdelrahman, H., and A. Foerster (2026). "Have We Entered an Era of High Productivity Growth?" FRBSF Economic Letter 2026-14.

Acemoglu, D., D. Autor, J. Hazell and P. Restrepo (2022). "Artificial Intelligence and Jobs: Evidence from Online Vacancies." *Journal of Labor Economics* 40(S1): S293–S340.

Babina, T., A. Fedyk, A. He and J. Hodson (2024). "Artificial Intelligence, Firm Growth, and Product Innovation." *Journal of Financial Economics* 151: 103745.

Baily, M. N., D. M. Byrne, A. T. Kane and P. E. Soto (2025). "Generative AI at the Crossroads: Light Bulb, Dynamo, or Microscope?" Finance and Economics Discussion Series 2025-053, Federal Reserve Board. doi:10.17016/FEDS.2025.053.

Bertrand, M., E. Duflo and S. Mullainathan (2004). "How Much Should We Trust Differences-in-Differences Estimates?" *Quarterly Journal of Economics* 119(1): 249–275.

Bick, A., A. Blandin and D. J. Deming (2026). "The Rapid Adoption of Generative AI." *Management Science*, published online, doi:10.1287/mnsc.2025.02523 (NBER Working Paper 32966, 2024). St. Louis Fed Real-Time Population Survey, 2025 waves.

Bonney, K., C. Breaux, C. Buffington, E. Dinlersoz, L. Foster, N. Goldschlag, J. Haltiwanger, Z. Kroff and K. Savage (2024). "Tracking Firm Use of AI in Real Time: A Snapshot from the Business Trends and Outlook Survey." NBER Working Paper 32319.

Brynjolfsson, E., D. Li and L. Raymond (2025). "Generative AI at Work." *Quarterly Journal of Economics* 140(2): 889–942.

Brynjolfsson, E., D. Rock and C. Syverson (2021). "The Productivity J-Curve: How Intangibles Complement General Purpose Technologies." *American Economic Journal: Macroeconomics* 13(1): 333–372.

Çakır Melek, N., and S. Miller (2026). "A New U.S. Productivity Chapter? What Industry Data Say About AI." Federal Reserve Bank of Kansas City Economic Bulletin, 11 February.

Cameron, A. C., J. B. Gelbach and D. L. Miller (2008). "Bootstrap-Based Improvements for Inference with Clustered Errors." *Review of Economics and Statistics* 90(3): 414–427.

Carollo, N., L. D. Crane, D. Garcia Molina and J. Nichols (2026). "Artificial Intelligence and the U.S. Economy: Current Evidence." Finance and Economics Discussion Series 2026-074, Federal Reserve Board. doi:10.17016/FEDS.2026.074.

Cohen, W. M., and D. A. Levinthal (1990). "Absorptive Capacity: A New Perspective on Learning and Innovation." *Administrative Science Quarterly* 35(1): 128–152.

David, P. A. (1990). "The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox." *American Economic Review* 80(2): 355–361.

Dingel, J. I., and B. Neiman (2020). "How Many Jobs Can Be Done at Home?" *Journal of Public Economics* 189: 104235.

Driscoll, J. C., and A. C. Kraay (1998). "Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data." *Review of Economics and Statistics* 80(4): 549–560.

Eloundou, T., S. Manning, P. Mishkin and D. Rock (2024). "GPTs are GPTs: Labor Market Impact Potential of LLMs." *Science* 384(6702): 1306–1308.

Fernald, J. (2026). "How Is AI Showing Up in the Productivity Statistics?" Slides, Federal Reserve Bank of Cleveland, Conversations on Central Banking, November.

Hobijn, B., M. Mestieri, N. Werquin and J. Zhang (2025). "Quarterly Industry-Level Labor Productivity Data for the U.S." Federal Reserve Bank of Chicago *Economic Perspectives* 2025(1).

Hoechle, D. (2007). "Robust Standard Errors for Panel Regressions with Cross-Sectional Dependence." *Stata Journal* 7(3): 281–312.

Humlum, A., and E. Vestergaard (2025). "Large Language Models, Small Labor Market Effects." NBER Working Paper 33777.

Jorgenson, D. W., M. S. Ho and K. J. Stiroh (2008). "A Retrospective Look at the U.S. Productivity Growth Resurgence." *Journal of Economic Perspectives* 22(1): 3–24.

Kolodziej, M. (2026). "US Productivity since ChatGPT: Back to the Postwar Pace, Too Early to See AI." Working paper, version 8.4, 5 December.

Leukhina, O., and M. Bass (2025). "Industry-Level Growth, AI Use and the U.S. Postpandemic Recovery." Federal Reserve Bank of St. Louis, On the Economy, 13 May.

MacKinnon, J. G., M. Ø. Nielsen and M. D. Webb (2021). "Wild Bootstrap and Asymptotic Inference with Multiway Clustering." *Journal of Business & Economic Statistics* 39(2): 505–519.

MacKinnon, J. G., M. Ø. Nielsen and M. D. Webb (2023). "Cluster-Robust Inference: A Guide to Empirical Practice." *Journal of Econometrics* 232(2): 272–299.

Massenkoff, M., and P. McCrory (2026). "Labor Market Impacts of AI: A New Measure and Early Evidence." Anthropic Economic Research, 5 March.

Oliner, S. D., and D. E. Sichel (2000). "The Resurgence of Growth in the Late 1990s: Is Information Technology the Story?" *Journal of Economic Perspectives* 14(4): 3–22.

Rambachan, A., and J. Roth (2023). "A More Credible Approach to Parallel Trends." *Review of Economic Studies* 90(5): 2555–2591.

Tang, J., and W. Wang (2004). "Sources of Aggregate Labour Productivity Growth in Canada and the United States." *Canadian Journal of Economics* 37(2): 421–444.

Webb, M. D. (2023). "Reworking Wild Bootstrap-Based Inference for Clustered Errors." *Canadian Journal of Economics* 56(3): 839–858.

Yin, M., and B. Ogut (2026). "Who Uses AI? Platform Selection and the Measurement of Occupational AI Exposure." arXiv:2605.21743.

\newpage

# Appendix {.unnumbered}

This appendix holds the registered exclusion flags, the full trend-bound table, the exploratory checks on the cross-section, the sanity record and the data fix, the NAICS boundary and capital-deepening details, and the look-2 precision table. Each section says whether its contents are registered or exploratory. Every number is read from committed outputs; nothing was re-estimated for the paper. 

# A1. Registered exclusion flags (cross-section)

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

# A2. Trend bounds, full table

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

# A3. Exploratory checks on the cross-section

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

# A4. Sanity record and the data fix

*Registered checks; failures reported as they came out; none changes a label.*

| Check | Result |
|----------------------------------|----------------------------------------------------------------|
| Cell count and weights | Fail: 2,350 of 2,508 cells; 3.7% of 2019 jobs lost, mostly to 2025 suppressions |
| Matched aggregate vs national break | Fail: −0.36 against a band of +0.4 to +2.4; bridged in A6 |
| Dose coverage | Pass |
| Blind loading (no post-2022 row before the freeze) | Pass |
| Bootstrap | Fail on a strict flag: fallback variance in 7.5% of draws, all from one companion; 0% in the headline inversions; no grid-edge endpoints |
| Two-seed reproducibility | Fail on a strict flag: identical estimates; p-values differ by 0.5–1.1 pp |
| Controls vs 2010–19 fits | Fail: producer dummies flip from negative to large positive; pandemic control stable (0.08 vs 0.11) |

**The NAICS 2022 bug.** From 2022, QCEW files use NAICS 2022 codes (511 → 513, 515 → 516) while BEA's state lines use NAICS 2017. Our crosswalk listed only the 2017 codes, so publishing and broadcasting/telecom failed the disclosure rule in every state, dropping 100 cells (1.5% of 2019 jobs). We added the mapping and a test and reran the frozen specification unchanged: cells rose from 2,250 to 2,350 and the sanity statistic moved from −0.39 to −0.36. National private employment growth from our files matches BLS within 0.05 pp in every year 2014–2025.

# A5. Producers: NAICS boundary and capital deepening

*Exploratory.* About 320,000 jobs in 2017 code 519130 (internet publishing, broadcasting and search) are affected by the 2022 classification bridge; about 76,000 move to publishing, 127,000 to broadcasting and telecom, and 115,000 stay in data processing. This is a level break in 2022; because the acceleration windows skip 2022, it moves line accelerations by −0.96 to +0.43 points. On the group closed under the split (publishing + broadcasting/telecom + data processing), productivity accelerates +3.19 points (output +0.95, jobs −2.25), still jobs-led, and the producer contribution is +0.31. Data processing's acceleration per KLEMS hour (2017 definitions) is about +7.5, close to the +7.37 per QCEW job. Producer contributions on every grouping of the information lines: +0.30 to +0.38. Summed producer jobs (2019 = 100): 109.5 in 2022, 109.8 in 2023, 105.3 in 2025. BLS detailed-industry data for seven producer industries per hour: productivity +1.73 = output −0.64 − hours (−2.37).

**ICT capital deepening.** With each producer's own ICT income share from the BEA–BLS industry production account (1997–2024; 2025 carries the 2024 share), removing faster ICT deepening cuts the four-line acceleration from +3.96 to +3.28 points (−17%); the economy-wide 0.05 share removes 13% (to +3.45). Shares are 35% in hosting but 11–13% in publishing and 3–5% in computer systems design. Hosting's ICT stock per job grew fast in both periods, so it loses only 0.04 points. On KLEMS's own capital-services measure, deepening could explain all of publishing's pickup but not hosting's or computer systems design's. The fixed-weight aggregate falls from +0.30 to +0.23 and the producers' contribution from +0.30 to +0.25.

# A6. The acceleration measured several ways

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

# A7. Look 2: precision of the descriptive estimates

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
