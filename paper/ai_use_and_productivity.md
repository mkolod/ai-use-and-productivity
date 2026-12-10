---
title: "Does AI Use Explain the US Productivity Pickup? Early Evidence from States, Industries and the Industries That Supply AI"
author: "Marek Kolodziej"
date: "Draft v2.3, 10 December 2026. Working paper; not peer reviewed."
thanks: "Code, plans and outputs: github.com/mkolod/ai-use-and-productivity. The two tests labeled *planned* follow a blinded analysis plan frozen on 8 December 2026 at 03:27 UTC, before our code loaded any post-2022 outcome but after public 2023–25 aggregates and industry analyses existed (Section 3). Every other analysis is exploratory and was specified after those results were seen; Appendix A8 records which analyses had a dated note committed before computation. AI disclosure: the author used an AI assistant (Claude, Anthropic) for coding and drafting and reviewed all content, for which the author is responsible."
abstract: |
  US labor productivity has grown about 1.45 percentage points a year faster since late 2022 than over 2005–22. Did the industries and states that use generative AI most pull ahead? So far the data cannot tell. Across 2,350 state-by-industry cells, whose predicted savings differ mostly between industries, the association between predicted AI time savings and productivity acceleration is too imprecise to distinguish zero from the gain implied by full conversion of saved time into output. In a separate accounting exercise, four broad industries that supply AI-related goods and services (software, hosting, computer systems design, hardware) contributed 0.30 percentage points a year to a fixed-weight output-per-job acceleration of the same size across 57 industries. Gains and losses in the other 53 industries largely offset; banks alone added about 0.30 points. Slower employment growth accounts for most of the producer contribution. Relative to 2022, the productivity gap across one interquartile range of task exposure to language models averaged 6.0% per job in a 55-industry BEA panel and 7.4% per hour in a 151-industry BLS panel over 2023–25, but more exposed industries were already pulling ahead before 2020. Average gaps above fitted pre-2020 trends were smaller, about 3–4%, and both 95% intervals included zero. Two straight-line exceptions in the BEA panel are fragile: reported time savings, whose interval admits zero once the trend may bend or once banks and securities are left out, and task exposure without banks and securities, which admits zero once the trend may bend. For forecasters and policy makers, the pickup can neither be credited to AI use yet nor ruled out as an AI effect.
---

# 1. Introduction

Since ChatGPT's release in November 2022, output per hour in the US nonfarm business sector has grown about 2.75% a year through 2026Q3, roughly 1.45 percentage points (pp) a year faster than its 1.3% pace over 2005–22 (Kolodziej 2026).[^vintage] That is about the size of the late-1990s information-technology boom, which raised labor productivity growth by roughly 1.5 points a year (Oliner and Sichel 2000; Jorgenson, Ho and Stiroh 2008). It is tempting to credit generative AI. The companion paper showed that four years of aggregate data cannot say whether AI is behind it: one national pickup has many candidate causes, from utilization to post-pandemic reallocation and capital deepening (Fernald 2026; Abdelrahman and Foerster 2026).

This paper asks a narrower question that public data can answer: did productivity growth speed up more where AI is used more? If reported savings translate into local output in proportion to our predicted dose, industries and states with larger predicted savings should pull ahead. Most of the variation in that prediction is across industries. A national AI effect need not show up this way: a gain shared equally by every industry, or one that spills over from users to the industries they buy from and sell to, leaves no relative gradient. We answer with three pieces of evidence, in decreasing order of evidential weight.

First, two planned tests, fixed in a blinded analysis plan, relate productivity acceleration to AI use. The main one compares 2,350 state-by-industry cells, each with a predicted dose of AI time savings built from its 2019 occupation mix and the hours workers in each occupation say generative AI saves them (Bick, Blandin and Deming 2026). After state effects and controls, 97.3% of that dose's variance lies between industries, so the test mostly compares industries; resolving the rest across states within industries is a contribution to measurement, not an independent confirmation. The second relates each state's quarterly output per hour to the share of its firms that use AI. Both are inconclusive. The cross-section's slope is positive but its 90% confidence interval contains both zero and the value full conversion of saved hours into output would imply, and the design could reliably detect only effects about nine times that size, which we knew before the freeze.

Second, an exploratory decomposition asks where the measured acceleration of the 57 matched private industries came from. On fixed 2019 output weights that index accelerated by +0.30 points a year. Four broad industries that supply AI-related goods and services contribute about the same amount; gains and losses among the other 53 largely offset, with banks alone adding about +0.30. The four producers' productivity rose mostly because their employment growth slowed while output kept growing. That index holds 84% of 2019 private output, and Section 7 shows what each step from the national +1.16 points to the matched +0.30 drops.

Third, exploratory event studies on two industry panels, 151 detailed BLS industries measured per hour and the 57 BEA lines measured per job, find that industries with more AI-exposed tasks (Eloundou et al. 2024) stood further ahead of less exposed ones after 2022: across one interquartile range of exposure, the gap relative to 2022 averaged 7.4% per hour and 6.0% per job over 2023–25, and reached 10.1% and 8.3% in 2025. But they had been pulling ahead since at least 2015. Above a straight-line extension of that trend, the average excess is about 3–4%, and once inference is built for the few broad sectors that drive the exposure, its 95% interval includes zero in both panels (in the BEA panel it moves just above zero when banks and securities are left out). In the BLS panel the calibrated direct-hours gain in 2025 is 0.30%, compared with a 10.1% raw task-exposure gap and an estimated 5.8% excess above trend.

What does this mean for decisions? For productivity forecasts, the evidence neither shows broad AI-driven gains in AI-using industries nor rules them out. For workers, the clearest fact is that employment in the four AI-supplying industries went from growing 2.9% a year in 2014–19 to shrinking 1.3% a year in 2023–25 while their output kept growing; whether AI inside those firms, the post-2022 tech hiring correction, higher interest rates or a tax change caused it, these data cannot say. For the AI industry, measured gains so far sit in its own supply industries and a few others, consistent with an early stage of diffusion in which complementary investment lags the technology (David 1990; Brynjolfsson, Rock and Syverson 2021; Baily et al. 2025). Early data are not a forecast: adoption is rising fast, and an effect that is small now can grow.

The paper also offers a template for testing a technology's productivity effect while it is still arriving: a dose design with an explicit benchmark, inference that allows for broad-sector shocks with few clusters, a decomposition that separates suppliers from users, and a pre-registered second look in September 2027 (Section 9). Section 2 reviews prior work, Section 3 states what was fixed in advance, Sections 4–5 describe data and methods, Section 6 gives the planned results, Sections 7–8 the exploratory evidence, Section 9 the second look and Section 10 what it means. The planned methods were fixed on simulated and pre-2020 data before the post-2022 outcomes were loaded; the exploratory ones were chosen afterward, and the Appendix holds the full record.

# 2. Related literature

Start with AI use and time savings. Bick, Blandin and Deming (2026) document rapid adoption of generative AI: 45% of US adults aged 18–64 used it by late 2024, and reported time savings equaled about 1.4% of all work hours. Their St. Louis Fed Real-Time Population Survey (RPS) provides our dose and our benchmark. On the firm side, the Census Bureau's Business Trends and Outlook Survey (BTOS) shows low but rising AI use, concentrated in information and professional services (Bonney et al. 2024). Task-exposure measures rate what language models *could* do rather than what workers report they do (Eloundou et al. 2024); Massenkoff and McCrory (2026) combine such ratings with observed usage. Yin and Ogut (2026) show that usage-log measures inherit the selection of each platform's users, a caution that does not transfer directly to survey reports like the RPS.

The closest precedent is in the same source. In their October 2025 revision (Figure 9c–d), Bick, Blandin and Deming (2025c) compare the RPS-implied effective-labor and productivity gains of each industry with its 2022–24 productivity growth relative to its 2015–19 trend, and find correlations of 0.39 and 0.00. We extend that comparison in four ways: variation across states within industries (a measurement refinement, since most of our dose still varies across industries), explicit pretrend diagnostics, inference built for few broad sectors, and outcomes through 2025.

Other industry evidence since 2022 points the same way. Çakır Melek and Miller (2026) combine the Chicago Fed's quarterly industry productivity data with BTOS. Higher-adoption industries tended to grow faster, but adoption explains little of the change in industries' contributions to aggregate growth, and a few industries carry most of the gain; that distinction between growth and contribution is the one our accounting draws. Leukhina and Bass (2025) find a positive correlation between industry productivity growth over 2019–24 and AI use across 19 industries, with information services highest on both. Hobijn et al. (2025) find that post-2019 growth is mostly within industries. Carollo et al. (2026) judge AI's aggregate productivity effect small so far, with the pickup largely predating generative AI's diffusion.

Firm and task studies find effects that industry data have not yet shown. In a customer-support deployment, an AI assistant raised issues resolved per hour by about 14–15% (Brynjolfsson, Li and Raymond 2025). Earlier AI adoption showed firm-level effects without detectable industry-level effects (Acemoglu et al. 2022); Danish administrative data show near-zero earnings and hours effects of chatbot adoption so far (Humlum and Vestergaard 2025); AI-investing firms grew mostly through product innovation (Babina et al. 2024).

Finally, diffusion, measurement and methods. General-purpose technologies raise measured productivity only after complementary investment, which can make measured productivity dip first (David 1990; Brynjolfsson, Rock and Syverson 2021). Absorptive capacity is highest where related knowledge already sits (Cohen and Levinthal 1990). Baily et al. (2025) argue that integration of generative AI is historically slow. Our inference follows the few-cluster literature (Bertrand, Duflo and Mullainathan 2004; Cameron, Gelbach and Miller 2008; MacKinnon, Nielsen and Webb 2021, 2023; Webb 2023), and our trend bounds follow Rambachan and Roth (2023). Table 7 in Section 10 sets each comparable prior finding beside ours.

# 3. What was fixed in advance, and what wasn't

The plan we follow is a blinded analysis plan, not a prospective pre-registration. Frozen on 8 December 2026, it fixed the estimating equations, sample rules, doses, weights, pretrend gates, inference and the label each planned outcome would receive. Code enforced the blinding: until the freeze marker existed, the outcome loader dropped every row after 2022, and 18 unit tests check it; for 2020–22 the guarantee rests on the freeze record, so the pandemic control was computed after the freeze by code written before it. What code could not blind was public knowledge. The companion paper's national result (Kolodziej 2026), Çakır Melek and Miller (2026), Leukhina and Bass (2025) and Hobijn et al. (2025) already showed that information and technology services led post-2022 growth, and the four producer dummies in the main equation were chosen knowing that; without them the slope nearly triples (Section 6). We also knew the design's low power and expected look 1 to return "Undetermined." We call the look-1 tests *planned* and keep the plan's labels (Positive, Negative, Undetermined); "pre-registered" is reserved for the September 2027 second look, whose protocol was frozen before release of the 2026 annual outcomes it uses.

One data bug surfaced after the first planned run: from 2022 QCEW uses NAICS 2022 codes, our crosswalk listed only 2017 codes, and publishing and broadcasting were dropped in every state. We added the mapping and a test and reran the frozen specification unchanged; Table 1 shows both runs, and Table 2's numbers come from the rerun. Everything else in the paper, Sections 7 and 8 and the appendix checks, is exploratory: chosen after the planned results were seen, shaped in part by external reviewers, uncorrected for multiple testing, and deciding nothing. Some exploratory analyses had a dated specification note committed before computation and some were committed together with their code; Appendix A8 gives the timestamped record.

**Table 1. Headline numbers before and after the NAICS 2022 crosswalk fix (90% intervals)**

| | Original run | Corrected rerun |
|------------------------------|--------------------------|--------------------------|
| Cells | 2,250 | 2,350 |
| RPS slope (90% interval), p | +0.56 (−0.74 to +2.68), 0.51 | +0.52 (−0.75 to +2.44), 0.52 |
| RPS pretrend placebo vs ±0.263 | −0.25, passed | +0.04, passed |
| BTOS slope (90% interval), p | +0.032 (−0.122 to +0.219), 0.68 | +0.030 (−0.118 to +0.198), 0.69 |
| BTOS pretrend placebo vs ±0.0198 | +0.037, failed | +0.057, failed |
| Labels | both Undetermined | both Undetermined |

# 4. Data

In the combined state-by-industry panel, the outcome is the productivity *acceleration* of each state × industry cell: mean annual growth of real value added per job in 2023–25 minus its 2014–19 mean, in points a year (2020–22 left out). Growth is 100 times the log change, so a window's mean growth equals the log change over the window divided by its length. Real value added comes from BEA state GDP by industry (57 private lines, excluding farms, mining, real estate and government), jobs from QCEW. Of 2,508 cells that met the pre-set disclosure mask, 2,350 remain at look 1; the 158 lost cells hold 3.7% of 2019 jobs, mostly suppressed for the first time in 2025.

For the AI-use dose, each occupation group *o*'s share of work hours saved with generative AI, *h<sub>o</sub>*, is the equal-weight average of the four 2025 RPS waves, with non-users counted as zero. A cell's dose is

```math
D_{rj} = \sum_{o} w_{o\mid rj}\, h_o ,
```

where *w<sub>o|rj</sub>* is the share of 22 occupation groups in industry *j*'s employment in state *r* in May 2019 (BLS OEWS). The employment-weighted mean dose is 1.54% of hours (standard deviation, SD, 0.44 points across cells). The dose is *predicted* savings: national occupation-level reports mapped through pre-pandemic staffing. It assumes a worker in a given occupation group saves the same share of hours in every state and industry, a lawyer in a rural factory as much as one in a software firm, so its variation within an industry reflects 2019 staffing differences across states, not local adoption. The second dose is the BTOS share of firms answering yes to the survey's original question, "In the last two weeks, did this business use Artificial Intelligence (AI) in producing goods or services?", which includes earlier forms of AI such as machine learning and voice recognition, averaged over 2025Q1–Q3 by industry. Census replaced the question in November 2025, outside our sample. BTOS is firm-weighted and is used for direction only.

The quarterly state panel pairs real GDP per hour by state (BEA, CES hours) with the BTOS state share of AI-using firms, 2024Q1–2025Q3: 284 state-quarters in 46 states (BTOS suppression removes five).

Two national industry panels serve the exploratory event studies. The first has 151 four-digit industries from BLS detailed-industry productivity, 2015–2025, per *hour*. They hold 43% of 2019 private QCEW employment. Ranking 244 private OEWS industries by task exposure, they hold only 16–23% of 2019 OEWS employment in the job-weighted top tercile (16% counting only OEWS industries that match a panel industry exactly, 23% as an upper bound that also counts broader OEWS industries containing one); colleges, physicians' offices, management of companies, computer systems design, banks, real estate and engineering services are among the large exposed industries missing. The second has the 57 BEA private lines nationally, per *job* (BEA real value added over QCEW jobs), 2015–2025, with publishing, broadcasting and data processing merged into one unit closed under the 2022 NAICS reclassification: 55 units holding 97% of 2019 private QCEW jobs, banks, computer systems design and professional services included. KLEMS hours are held through 2024 only, so the per-hour variant of this panel ends in 2024. Each industry gets two exposures from its 2019 occupation mix, the RPS hours saved and the human-rated task exposure ("beta") of Eloundou et al. (2024), scaled so one unit is the gap between the 75th- and 25th-percentile industry (IQR). In the BEA panel both are built exactly like the cross-section dose, with task exposure averaged to the 22 occupation groups.

# 5. Methods

## 5.1 The planned cross-section

```math
\Delta g_{rj} = \alpha_r + b\,D_{rj} + c\,\mathrm{EmpShock}_{rj} + \sum_{k=1}^{4} \gamma_k\,\mathrm{AIprod}_{k,j} + u_{rj}
```

State intercepts *α<sub>r</sub>* absorb anything common to a state. EmpShock, the cell's 2019–21 employment change, controls for the pandemic; the plan took this control as defined in the companion paper (Kolodziej 2026), and the 2019–22 hiring surge, a concern raised later, enters only as an exploratory check (Appendix A3). Four dummies mark the industries that supply AI-related goods and services (computer and electronic products; publishing including software; data processing and hosting; computer systems design). They are broad industries: membership, not AI revenue. They are also among the heaviest internal users of AI coding tools, so the dummies absorb these industries' average gains whether those came from supplying AI or from using it. The specification treats both as a supplier effect, which pushes the use slope toward zero if internal use mattered; the companion without the dummies (Table 2) shows how much rides on that choice. The dummies absorb those lines' average acceleration, but their across-state dose variation still contributes to *b*. Cells are weighted by 2019 employment. The headline is *b*: points a year of faster productivity growth per point of predicted hours saved.

The headline has no industry fixed effects because occupation mix is mainly an industry trait: after state effects and controls, 97% of the employment-weighted dose variance is between industries and 3% within them (Appendix A3). Industry effects would discard almost all the variation the design was built on and leave a within-industry component whose own 2010–19 placebo slope was large and negative (−3.96 per point before the freeze). The plan therefore kept industry effects for a companion. Table 2 reports two different companions that should not be confused: a split of the dose into its industry mean and its within-industry deviation in one regression (+0.51 and +0.92), and a regression with industry fixed effects on the 2,201 well-covered cells (+0.59). Both use the same occupation ratings, so they are not independent corroboration.

The direct-hours benchmark comes from Bick, Blandin and Deming. In the February 2025 version of their work, which the companion paper (Kolodziej 2026) used, time savings in the November 2024 wave equal 1.4% of all work hours, and a standard production model turns them into a potential labor-productivity gain of about 1.1% (Bick, Blandin and Deming 2025a, 2025b).[^bbd] The two numbers measure different things. The 1.4% is saved hours as a share of hours worked. The 1.1% is model-implied output: the saved hours, weighted by the wages of the workers who save them, give an effective-labor gain, which is then multiplied by a labor share of 0.57. The conversion κ = 1.1/1.4 ≈ 0.79, as the companion paper adopted it, therefore carries the national wage composition and an assumed production technology, and applying it to each cell's predicted hours adds a calibration assumption: that a point of hours saved has the national wage weight and output elasticity in every cell. On that assumption a point of hours saved raises output per hour by about 0.79%. Our plan states 0.79 and cites it to the companion paper in code, but neither the plan nor the pre-freeze record derives it; the companion paper does. The outcome is per job, and in logs

```math
\Delta \ln\frac{Y}{N} = \Delta \ln\frac{Y}{H} + \Delta \ln\frac{H}{N},
```

so the benchmark also assumes hours per job unchanged: saved hours are reused within the job, not cut. If firms trimmed hours instead, output per hour would rise and output per job would not. On the 28 lines with BLS hours, the hours-per-job gradient is near zero (+0.12 per point, Table 2). Savings were near zero in 2022 and the 2025 wave average stands for 2025's level. Because a window's mean annual log growth is the window's log change divided by its length, a level gain of 0.79·*D* by 2025 relative to 2022 raises mean 2023–25 growth by 0.79·*D*/3 *whatever the shape of the ramp*:

```math
b^{\ast} = \frac{\kappa}{3} = \frac{0.79}{3} \approx 0.263 \ \text{points a year per point of dose}.
```

The event-study benchmark in Section 8 differs: it averages annual *level* gaps over 2023–25, which does depend on the ramp (a linear ramp gives two-thirds of the 2025 level). The BTOS benchmark, ±0.0198 per point of firm adoption, is a rescaling, not an economic prediction: it is the RPS benchmark expressed per SD of dose and converted to BTOS units, 0.263 × 0.443/5.884. The plan also set magnitude thresholds: "large" means more than 1 point a year per SD of dose (2.26 per point for RPS).

[^vintage]: Version 2.3 updates these descriptive figures, and the national row of Table 3, to the companion paper's version 8.5, which uses the BLS release of 8 December 2026; that release revised only 2026Q3, raising the 2022Q4–2026Q3 rate from 2.67% to 2.75% a year and the shift from 1.37 to 1.45 pp (version 2.2 rounded it to 1.4). The frozen look-2 pre-registration records, and the planned look-1 results, which fixed the national break at 1.4 pp before the outcome data were loaded (including the national scenario share in Table 2), are left untouched.

[^bbd]: Later versions changed the inputs but not the frozen value. The February 2025 NBER revision gives about 1.9% before the labor-share adjustment and 1.1% after it. The October 2025 revision (Section 5.4; Bick, Blandin and Deming 2025c) gives 2.1% for effective labor and 1.2% for productivity in its baseline, with 1.1% as a sensitivity that assumes a smaller gain per AI-assisted hour. With the 1.2% baseline the cross-section benchmark would be (1.2/1.4)/3 ≈ 0.286 points a year per point of dose instead of 0.263; both lie well inside the headline's 90% interval (−0.75 to +2.44). The published version is Bick, Blandin and Deming (2026).

The 2025 savings may be endogenous. Staffing shares are fixed in 2019, but occupation savings *h<sub>o</sub>* come from 2025. If occupations concentrated in booming sectors adopted AI faster, or reported more enthusiasm, because demand was booming, then *h<sub>o</sub>* responds to 2023–25 shocks and *b* is biased upward. State effects cannot remove a national sector shock that favors high-dose occupations; nor can the producer dummies remove it within those lines. This is one reason the intervals are described as conditional on the constructed dose and the slope is not read causally.

For the pretrend gate, the same equation on history (2015–19 growth minus 2010–14 growth) gives a placebo slope; a dose passes if the placebo point estimate lies within ±0.263 per point (±0.0198 for BTOS). A gate on a point estimate is a diagnostic, not a test of equivalence.

For the quarterly test, with state *r* and quarter *t*,

```math
\ln y_{rt} = \alpha_r + \lambda_t + \beta_0 D_{r,t} + \beta_1 D_{r,t-1} + \varepsilon_{rt},
```

and the headline *β*<sub>0</sub> + *β*<sub>1</sub> is the change in output per hour one quarter after a sustained one-point rise in adoption. A pre-set lead check requires the sum of two leads to lie within ±0.18% per SD of the adoption rise.

Labels follow an error budget. The cross-section's 10% two-sided budget is split by Bonferroni across two looks: 2% at look 1 (2023–25), 8% at look 2 (with 2026). Within a look, Holm's procedure covers exactly two tests, the RPS and BTOS slopes, so the first step is at 1%. The quarterly test is outside that family: it has one look and one test at 10%. A Positive label also needs the pretrend gate to pass. Magnitudes always get 90% intervals whatever the label.

## 5.2 Inference with few effective clusters

> **Box: what a panel can and cannot see**
>
> *Fixed effects.* Suppose AI saves lawyers more time than cooks. Legal services in Boston and in St. Louis then get higher doses than restaurants in either city. But Boston's whole economy may have grown faster after 2022 for reasons unrelated to AI. A state fixed effect gives each state its own baseline, so the comparison becomes *lawyers versus cooks within Boston* and *within St. Louis*. In the national event studies, industry effects remove permanent differences between industries, and year effects remove everything common to all industries in a year, *including the national pickup itself*. What remains is whether more exposed industries moved *relative* to less exposed ones. A cross-section therefore cannot see a gain shared equally by every industry.
>
> *Why clustering matters.* Legal services in Boston and in St. Louis are not two independent experiments: a slump in corporate deal-making hits both. Treating 2,350 cells as independent would count the same legal-sector shock 51 times. Because occupation mix is an industry trait, the relevant groups are broad sectors: our cells behave like 6–7 independent sectors, the 151 national industries like 4–6.
>
> *What this costs.* With so few effective groups the textbook clustered standard error is unreliable. In a simulation that adds sector-by-year shocks of the estimated size to the actual event-study exposures, tests that cluster by industry rejected a true null in 28–45% of draws at a nominal 10%.

With few clusters we use the wild cluster bootstrap (Cameron, Gelbach and Miller 2008): each draw multiplies every sector's residuals by one random weight, refits and recomputes the statistic, and the test reads its critical values from the redrawn statistics. We use Webb's six-point weights, which work better than random signs when clusters are very few (Webb 2023; MacKinnon, Nielsen and Webb 2023). The *restricted* version imposes the null when it builds the residuals; inverting the test over candidate values gives the interval. In the pre-freeze simulation for the cross-section, the analytic test with *t*(17) critical values rejected a true null in 17–26% of draws at a nominal 10%; the restricted sector bootstrap rejected 8–10%, and its 90% intervals covered 88–89%. The planned cross-section uses the restricted bootstrap by 18 two-digit sectors with 9,999 draws. Driscoll–Kraay errors, which need a long time dimension, are not an option with 7 quarters or 11 years (Driscoll and Kraay 1998; Hoechle 2007).

## 5.3 The national event studies (exploratory)

```math
y_{it} = \alpha_i + \lambda_t + \sum_{k \neq 2022} \beta_k\, E_i\, 1[t=k] + \varepsilon_{it}
```

Here *y<sub>it</sub>* is log productivity of industry *i* in year *t*, *E<sub>i</sub>* its exposure in IQR units, and *β<sub>k</sub>* the gap in year *k* between an industry at the 75th and one at the 25th percentile, relative to 2022. Weights are 2019 employment. Every coefficient is reported as a percent gap, $100(e^{\hat\beta_k}-1)$.

Exposed industries were already diverging before 2020, so a raw post-2022 gap partly continues an old trend. Following Rambachan and Roth (2023), we bound the counterfactual drift path $\delta_t$ (with $\delta_{2022}=0$) by its curvature: every second difference must satisfy $|\delta_{t+1}-2\delta_t+\delta_{t-1}| \le M$. At *M* = 0 the counterfactual is a straight line through the normalized 2022 zero; at *M* = 0.5*M̄* it may bend by half the largest bend among the 2015–19 leads. The excess over trend is an affine contrast,

```math
\hat\theta = \sum_{k \in \text{post}} \ell_k \hat\beta_k - \sum_{k \in \text{leads}} w_k \hat\beta_k ,
```

with ℓ the target (1/3 on each of 2023–25, or 1 on 2025) and lead weights *w* that remove a linear trend exactly and minimize the interval's length. Because 2022 is the normalization, a level shift during 2020–22 moves every lead relative to 2022; the estimate absorbs it only to the extent that the weights sum to zero, and a change in slope after 2019 is admitted only through *M* > 0. Coverage of every trend-adjusted interval is conditional on the chosen *M*.

Trend-adjusted intervals use the restricted CRV3 version, the look-2 specification. It chooses *w* under the industry-level bootstrap covariance of the coefficients plus the covariance implied by sector-by-year shocks (standard deviation 3.87 hundredths of a log point, persistence 0.8), studentizes with the cluster-jackknife (CRV3) variance and uses the restricted bootstrap with test inversion. It was size-checked only on the look-2 targets, where it narrowly missed its own tolerance (a 7.6% familywise false-label rate on the confirmation seed against 7.5%; Section 9); its coverage for the look-1 contrasts and for the BEA panel was not established. The weights and *M̄* are held fixed across bootstrap draws, and the worst-case bias enters through a bias-aware critical value. Paper v1's look-1 version, with weights chosen under the industry covariance alone and an unrestricted 12-sector CRV1 bootstrap-*t*, under-covers under sector shocks; its numbers are in Appendix A2. For the headline contrast, the task-exposure 2023–25 average on 2015–19 leads, the restricted CRV3 weights on 2015–19 are −0.62, −0.03, +0.27, −0.17, +0.61 (sum +0.06), against −0.52, −0.64, +0.72, −1.05, +2.01 in the look-1 version; the newer weights cut the contrast's SD under the sector-shock model from 3.9 to 3.1 hundredths of a log point.

# 6. Planned results: the use tests are too imprecise to answer

*Everything in this section follows the blinded analysis plan; the numbers come from the rerun after the NAICS fix.*

\begingroup\small

**Table 2. Planned results (look 1, 2023–25). Slopes per point of dose; two-sided p**

| Estimate | Value | 90% interval | p | Inf. | Label or gate |
|------------------------------------|-----------:|----------------------:|------:|----:|-------------------------|
| **Cross-section, RPS hours saved (headline)** | **+0.52** | −0.75 to +2.44 | 0.52 | S | **Undetermined**; pretrend gate passed (+0.04 vs ±0.263) |
| Same, per SD of dose | +0.23 | −0.33 to +1.08 | | S | |
| Cross-section, BTOS firm adoption | +0.030 | −0.118 to +0.198 | 0.69 | S | **Undetermined**; pretrend gate **failed** (+0.057 vs ±0.0198) |
| RPS, users only (four producer lines dropped) | +0.49 | −0.77 to +2.36 | 0.54 | S | companion |
| RPS, industry-mean part / within-industry deviation | +0.51 / +0.92 | −0.77 to +2.42 / −0.74 to +2.68 | 0.54 / 0.30 | S | companions |
| RPS, industry fixed effects (2,201 cells) | +0.59 | −1.33 to +2.90 | 0.64 | S | companion |
| RPS minus its pre-2020 placebo slope | +0.49 | −1.92 to +3.93 | 0.74 | S | companion |
| RPS, without producer dummies | +1.36 | −0.01 to +3.01 | 0.105 | S | companion |
| National per-hour gradient (28 lines, 44% of matched jobs) | +3.50 | −2.42 to +9.36 | 0.27 | S | companion |
| Same, per job / hours per job | +3.63 / +0.12 | −4.19 to +9.19 / −2.24 to +0.71 | 0.32 / 0.75 | S | companions |
| National scenario: share of the national +1.4 pp if effects are proportional to dose | 58% | upper end 270% | | S | "no informative limit" |
| **Quarterly, BTOS state adoption, b₀ + b₁ (% per point)** | **+0.060** | −0.35 to +0.47 | 0.81 | Q | **Undetermined**; lead check **failed** (+0.186 vs ±0.18) |

\endgroup

*Notes.* Inf. (inference method): S = 18-sector wild cluster restricted bootstrap (Webb weights, B = 9,999, seed 20261207), intervals by test inversion. Cross-section: 2,350 cells, 2019 employment weights, state effects, pandemic control, producer dummies. Q = state-clustered (46 contributing states) *t* test with the plan's *t*(50) reference, wild bootstrap p = 0.80 beside it; 284 state-quarters, state and quarter effects. The users-only companion drops all 180 cells of the four producer lines (2,170 cells and 53 lines remain; 4.0% of 2019 jobs dropped) and the dummies with them; "user" means an industry outside the four lines, not measured use. Exclusion flags at 90%, 98% and 99% are in Appendix A1.

The headline is positive but imprecise. Each extra point of predicted hours saved goes with about half a point a year of faster productivity growth, against about a quarter point under full conversion. The 90% interval contains zero, the benchmark and a slope nine times larger. The only magnitude it excludes is a large negative effect (more than 1 point a year per SD of dose): the 90% interval and the unadjusted 98% interval exclude it, and the 99% interval used at the first Holm step admits it. The planned label is Undetermined. The companions agree in sign and none is decisive. The BTOS dose is also Undetermined and its pretrend gate failed: in 2010–19, industries that would later adopt AI were already accelerating, by nearly three times the gate. The RPS gate passed on the point estimate, but the placebo's own 90% interval (−2.27 to +2.11) is about eight times wider than the gate, so it admits pretrends far larger than the benchmark.

Imprecision was the expected outcome. At 80% power and the 2% level, the minimum detectable RPS slope is 2.3 points a year per point of dose, about nine times the benchmark. That is the power of the slope test alone. The complete decision, which also requires the pretrend gate and the Holm step, is weaker still: in the design simulation an effect at the benchmark earned a Positive label in 0.6% of draws and twice the benchmark in 2.4%. Low explanatory power is not evidence against AI either: the dose explains 0.30% of the variation in cell acceleration after controls, and a true effect at the benchmark would explain about 0.08%.

The producers matter. Dropping the producer dummies nearly triples the slope, to +1.36, because the four supplying industries have high doses and accelerated sharply. Since the dummies were chosen knowing that technology industries led (Section 3), readers should weigh both numbers; Section 7 shows why the distinction matters.

The short-run estimate is inconclusive. A one-point rise in a state's share of AI-using firms, sustained for two quarters, goes with about +0.06% higher output per hour, with a 90% interval from −0.35% to +0.47%, and the lead check fails narrowly (by 0.006). With 46 contributing states the natural reference distribution is *t*(45) rather than the plan's *t*(50); the p-value is 0.81 either way. A test of one-quarter responses cannot see multi-year organizational lags.

The cross-section's sensitivity follows from its few effective sectors. The effective number of sectors is 7.0 for RPS (professional services alone holds 30% of the partialled dose variation) and 6.0 for BTOS. Dropping one sector at a time moves the RPS slope between +0.18 and +1.10; no drop makes it decisive. Exploratory variants (Appendix A3) leave the picture unchanged. One is new: adding the 2019–22 hiring surge used in the event studies, against the possibility that industries that over-hired in 2021–22 mechanically gained output per job later, moves the RPS slope from +0.52 to +0.45 (90%: −0.98 to +2.50) and the BTOS slope from +0.030 to +0.025.

# 7. Exploratory: where the measured acceleration sits

*Everything in this section is exploratory and descriptive, chosen after the planned results were seen; Appendix A8 records which parts had a note committed before computation. Nothing here changes a planned label.*

Start from the national pickup and work down to the matched index. The plan's sanity check compared the matched cells' own acceleration with the national break and failed: the cells *decelerated* (−0.36 points a year) while the nation accelerated. Table 3 bridges the measures over the same windows (2023–25 against 2014–19). Each step drops something. BLS nonfarm output per hour accelerated by +1.16 points a year. BEA private real GDP per QCEW private job, +0.86, changes three things at once: per job rather than per hour, BEA's private-industry output (which includes farms and owner-occupied housing) rather than nonfarm business, and QCEW rather than BLS labor input, so the step does not isolate hours per job. On fixed 2019 output weights over all private BEA lines, the acceleration is +0.78. Dropping farms, mining and real estate, as the plan's 57-line universe does, removes +0.53 of that, almost all of it real estate (+0.48: 13.6% of private output, accelerating by 3.5 points a year with few jobs, much of it imputed housing rent that nonfarm business excludes) and oil and gas (+0.06). That leaves the matched lines' fixed-weight +0.30 (+0.25 in all-private weights). Real estate thus bridges BEA's all-private index to the matched lines, but it cannot explain why BLS nonfarm output per hour (+1.16), which already excludes owner-occupied housing, accelerated more than any BEA row. That gap reflects the labor denominator (hours rather than QCEW jobs), the commercial real estate and mining that nonfarm business keeps, and wedges between BEA and BLS output measures (Fernald 2026). Chaining instead of fixing weights adds +0.20 for weight drift and subtracts 0.05 for workers moving between industries, giving +0.45. Fixed 2019 *job* weights give −0.23, and the job weights of the kept state cells −0.40, mostly because banks, which accelerated sharply, are suppressed in almost every state cell (−0.14 of the −0.18 step). Government is outside every row. The producer findings below therefore describe the matched index, which holds 84% of 2019 private output.

**Table 3. The acceleration measured several ways (2023–25 minus 2014–19, points a year)**

| Measure | Weights and universe | Value |
|------------------------------------------------|-------------------------------------|------:|
| National break, output per hour, quarterly since 2022Q4 | BLS nonfarm business | +1.45 |
| Same, annual windows | BLS nonfarm business | +1.16 |
| BEA private real GDP per QCEW private job | all private, chained | +0.86 |
| Fixed-weight output index, all private lines | 62 lines, 2019 VA shares | +0.78 |
| Chained index per matched job | 57 lines, time-varying VA shares | +0.45 |
| Fixed-weight output index | 57 lines, 2019 VA shares | +0.30 |
| Fixed-weight job index | 57 lines, 2019 national jobs | −0.23 |
| Job weights from kept state cells | 2019 jobs in kept cells | −0.40 |
| Matched cells' own growth (sanity statistic) | kept cells | −0.36 |

Figure 1 shows the exact bridge inside the matched lines. Start from −0.23, the acceleration in the industry of a randomly chosen 2019 job. *Level premia*, each industry's output share minus its job share times its acceleration (in the spirit of Tang and Wang 2004), add +0.52: high-value-added, low-employment industries accelerated. The four suppliers provide +0.15 of that and other industries (banks, chemicals, wholesale trade, securities) +0.37, giving the fixed-output-weight +0.30. Weight drift adds +0.20 and job reallocation subtracts 0.05, giving +0.45 (full-precision terms in Appendix A6). A job-weighted index is not the median worker's productivity and leans on labor-intensive services whose real output is hard to measure.

![Exact decomposition of the acceleration across the 57 matched industries, 2023–25 against 2014–19 (pp per year). Exploratory, descriptive.](figures/f3_bridge.pdf){width=88%}

Which industries carried it? An industry's *contribution* is its 2019 share of matched output times its acceleration. Contributions sum to the fixed-weight aggregate and exclude reallocation. Banks illustrate the arithmetic: credit intermediation accelerated by 6.4 points a year (from −1.5% to +4.9% a year in output per job) with 4.6% of matched output, so it adds 6.4 × 0.046 ≈ +0.30.

![Contributions to the +0.30 pp/yr fixed-weight acceleration, by industry. Exploratory, descriptive.](figures/f2_contributions.pdf){width=88%}

The four supplying industries together contribute +0.30 points a year (Figure 2): data processing and hosting +0.13, computer systems design +0.12, publishing including software +0.08, computer and electronic products −0.02. Gains and losses in the other 53 largely offset (net −0.002). Banks contribute as much as the four suppliers combined, and chemicals (+0.14), retail (+0.10) and securities (+0.09) add more, offset by other services (−0.19), management of companies (−0.11), insurance (−0.10) and many smaller declines. A near-zero net among the 53 places no restriction on whether high-dose users grew faster than low-dose users; it says only that their gains and losses cancel on these weights. The suppliers hold 7.5% of matched output and 3.8% of jobs; their contribution is positive in every draw of a bootstrap over states and on every grouping of the information lines (+0.30 to +0.38). Their *share* of an aggregate this close to zero is unstable, so we report points.

The largest contributors call for measurement caution. Real output in hosting and in banking leans on deflators that are hard to measure: quality-adjusted prices for data services, and for banks the imputed output of financial intermediation (FISIM), which moves with interest margins; the bank line also includes the Federal Reserve banks. A bank contribution as large as all four suppliers' is a reason for caution about industry-level measurement after 2022, though not proof of mismeasurement: higher rates may genuinely have raised banks' real intermediation output. Chemicals, similarly, may reflect prices and margins rather than AI.

How did the producers gain? Productivity growth splits exactly into output growth minus job growth, each 100 times a log change, so the split is exact in logs. By a rule fixed before computation, an industry's gain is "jobs-led" if slower job growth accounts for more than half of it.

**Table 4. The four supplying industries: output kept growing while job growth slowed (growth in % a year)**

| Industry | Output 2014–19 | Output 2023–25 | Jobs 2014–19 | Jobs 2023–25 | Productivity accel. (pp/yr) | Reading |
|------------------------------------|---------:|---------:|---------:|---------:|-----------:|-------------------|
| Computer and electronic products | +4.5 | +0.1 | +0.2 | −2.8 | −1.3 | no acceleration |
| Publishing, incl. software | +7.5 | +9.7 | +0.6 | −1.6 | +4.4 | output-led |
| Data processing and hosting | +12.0 | +13.5 | +6.5 | +0.6 | +7.4 | jobs-led |
| Computer systems design | +9.4 | +9.0 | +4.2 | −1.1 | +4.9 | jobs-led |
| Publishing + broadcasting + data processing† | +7.9 | +8.8 | +0.7 | −1.6 | +3.2 | jobs-led |
| Four suppliers (fixed 2019 output weights) | | | | | +4.0 | output −0.3, jobs −4.2 |

*Notes.* BEA real value added, QCEW jobs. †A group closed under the NAICS 2022 reclassification, which moved about 203,000 of the 320,000 jobs in internet publishing, broadcasting and search out of data processing in 2022 (Appendix A5). Readings are unchanged with KLEMS hours as the labor input.

Output grew over 2023–25 in every supplier line, and by 2025 stood 8% (computer products) to 143% (hosting) above 2019. What changed is employment: summed supplier jobs grew 2.9% a year in 2014–19 and fell 1.3% a year in 2023–25, stopping after 2022 and falling in 2024–25. Several non-AI forces fit that timing: the correction after the 2020–22 tech hiring surge, higher interest rates, and the 2022 change to Section 174 of the tax code, which required software development costs to be amortized rather than expensed and raised the after-tax cost of software staff. The tax channel is one plausible cause, not an identified one, and it partly reversed inside our window: immediate deduction of domestic research and software-development expenditures returned for tax years beginning after December 31, 2024 (Section 174A, added by Public Law 119-21 in 2025). AI-driven efficiency inside these firms fits too, and aggregate timing cannot separate these forces. These lines also sell much that is not AI (legacy software, cloud storage, games, IT consulting, defense electronics), so the contribution measures industry membership, not AI production. Faster investment in computers and software explains about a sixth of the suppliers' acceleration (Appendix A5).

What does this mean for the AI question? In the matched index, the fixed-weight acceleration equals the suppliers' contribution, gained mostly by producing more with fewer added workers. A cross-industry test of AI *use* that sets the suppliers aside looks for a gradient across user industries whose gains and losses, on fixed 2019 output weights, summed to almost exactly zero (−0.002 points a year).

# 8. Exploratory: task-exposed industries pulled ahead, but they already were

*Everything in this section is exploratory. The 151-industry specification was committed on 8 December 2026 at 05:17 UTC, before estimation and after the planned results were seen; sector-clustered inference, the trend bounds, the BEA-line panel, the restricted CRV3 inference and the leave-finance-out check were added after external review.*

![Event study: output per hour in 151 BLS industries at the 75th versus 25th percentile of exposure, relative to 2022. Points with pointwise 90% and 95% intervals and simultaneous 90% bands from the 12-sector wild cluster bootstrap (look-1 version). Exploratory.](figures/f1_event_study.pdf){width=96%}

Start with the years before 2020, which are the only ones used to fit the trend. In the 151-industry panel, more task-exposed industries stood 6.7% *behind* their 2022 relative position in 2015 and gained on less exposed ones through 2019 (Figure 3). The least-squares slope of the 2015–19 leads is +1.5% a year, with a 95% interval of +0.2 to +3.6 under the restricted CRV3 inference; for RPS it is +0.2% a year (−4.8 to +5.6). In the BEA panel the task-exposure slope is +1.2% a year (95%: −1.1 to +3.6). So the pre-2020 drift in task exposure is about as large as the post-2022 excess and, in the BLS panel, distinguishable from zero, while its size is imprecise; the simultaneous band for individual leads covers zero in every year, which by itself neither proves nor disproves a trend. The 2020–21 coefficients are reported separately in Appendix A2 and are not used for the primary trend.

After 2022, the task-exposure gap between an industry at the 75th and one at the 25th percentile, relative to 2022, was about 4.9% in 2023, 7.1% in 2024 and 10.1% in 2025. Its average over 2023–25, 7.4%, is an average level difference, not cumulative growth to 2025. Most of it is more output rather than fewer hours. The sign survives dropping any one of the 12 broad sectors, the AI suppliers, a telework control (Dingel and Neiman 2020) and the hiring-surge control. For reported time savings the gap is smaller (5.2% on average, 5.9% in 2025) and fragile: dropping food services cuts the average to about 1.3%.

\begingroup\footnotesize

\needspace{14\baselineskip}
**Table 5. Event-study gap and the excess over the earlier trend, 151 BLS industries (% gap per IQR of exposure; restricted CRV3, 95% intervals)**

| Quantity | Task: avg 2023–25 | Task: 2025 | RPS: avg 2023–25 | RPS: 2025 |
|:--------------------|----------------------:|----------------------:|----------------------:|----------------------:|
| Raw gap vs 2022 | +7.4 (+1.9,\ +13.0) | +10.1 (+4.9,\ +18.1) | +5.2 (−12.2,\ +31.1) | +5.9 (−9.7,\ +36.2) |
| Line, 2015–19 leads | +4.1 (−3.5,\ +10.3) | +5.8 (−3.5,\ +11.4) | +4.8 (−11.6,\ +19.3) | +5.9 (−12.2,\ +22.6) |
| Bend ≤ 0.5M̄ | (−8.0,\ +20.3) | (−9.6,\ +25.5) | (−26.0,\ +56.1) | (−30.8,\ +74.0) |
| Line, 2015–21 leads | +4.3 (−2.3,\ +9.6) | +6.0 (−2.0,\ +10.8) | +4.4 (−10.0,\ +20.6) | +5.4 (−9.9,\ +23.2) |
| GLS line, 2015–19 | +3.6 (−2.4,\ +8.3) | +4.4 (−0.9,\ +7.7) | +6.1 (−9.8,\ +19.4)‡ | +7.3 (−6.6,\ +13.3) |
| Raw, surge + telework | +6.7 | +10.4 | +2.5 | +1.9 |

\endgroup

*Notes.* 151 BLS four-digit industries, 2019 employment weights, industry and year effects. "Line": excess over a straight-line trend fitted to the named leads; "Bend ≤ 0.5M̄": the same 2015–19 estimator when the trend may bend by half its largest pre-2020 bend. Weights chosen under the industry covariance plus sector-by-year shocks; restricted 12-sector bootstrap with CRV3 studentization and test inversion, exact bias-interval maximum (B = 9,999). It was size-checked only for the look-2 targets (Section 9), where it narrowly missed its own tolerance, not for these contrasts. ‡Not convex: inside the hull shown, the test also rejects scattered values between +11.8% and +19.4%, about 2.6 points in all, so the hull overstates the accepted set's length by about 9%. *M̄* (largest pre-2020 bend): 1.78 (RPS) and 0.74 (task exposure), hundredths of a log point per year². Under a bending trend the estimator's center is not a point estimate, so only intervals are shown. Full table, 90% intervals, the weights and the look-1 version in Appendix A2.

How large is the excess? Under paper v1's look-1 inference the straight-line excess for task exposure excluded zero (Appendix A2). Under the restricted CRV3 inference, which supersedes it, no 95% trend-adjusted interval in the 151-industry BLS panel excludes zero for either exposure, even with a straight-line trend; only the raw task-exposure gap still does. The restricted CRV3 point estimates for task exposure are close to the old ones: about 4% for the 2023–25 average and 6% for 2025, which as an annualized 2025 endpoint is roughly 2% a year above the fitted trend, conditional on that fit. The two methods differ mostly in inference, not in point estimates: holding the look-1 weights fixed and switching only to the restricted CRV3 bootstrap already puts the 2023–25 average's interval across zero (−0.3 to +5.5) while the 2025 level stays above it (+2.0 to +8.2). Inference also explains why the RPS intervals widen so much more than the task-exposure ones (Table 5 and Appendix A2): the RPS gap rests on one broad sector, food services, whose removal cuts the average gap from 5.2% to about 1.3%, and the jackknife variance drops each sector in turn, whereas task exposure is spread more evenly across sectors. For scale only: the aggregate pickup is about 1.45 points a year and the 1995–2004 IT boom added about 1.5. The gap is between industries, applies to the more exposed part of an industry set covering 43% of private employment, and does not translate into a national number.

Do the white-collar industries change the picture? The BEA-line panel (Table 6) covers 97% of private jobs, including banks, computer systems design, professional services and management of companies. It measures productivity per job rather than per hour and uses exposures built exactly like the cross-section dose. Its task-exposure gap looks like the BLS panel's: relative to 2022 it averaged 6.0% per job over 2023–25 and reached 8.3% in 2025, after a pre-2020 deficit of 7.0% in 2015. Adjusting for the earlier trend lowers the estimated average gap from 6.0% to 3.0%. Its interval incorporates joint uncertainty about the post-period gap and the fitted trend and includes zero; so does the 2025 excess (+3.9%), and both do once the trend may bend. Reported time savings are the exception. The RPS gap is smaller (+3.8% on average), but its straight-line excess, +1.8% on average and +2.7% in 2025, has 95% intervals that exclude zero on 2015–19 straight-line leads; both include zero under the curvature allowance or the 2015–21 straight-line fit.

Two features of this panel argue for caution about that exception. Its sector-by-year shock variance is estimated at zero (Table 6 note), so its lead weights collapse to the industry covariance and do not hedge against persistent broad-sector shocks the way the BLS weights do, and its 18-sector bootstrap was not size-checked. And it leans on banks. Leaving out credit intermediation and securities, whose real output rests on imputed interest margins (Section 7), leaves the raw gaps unchanged (+6.1% for task exposure and +3.8% for RPS on average), but the subpanel's sector-shock variance becomes positive and the trend-adjusted results trade places. The RPS straight-line excess, +2.0% on average, now has an interval that includes zero, while the task-exposure excess, +3.1% on average, has one just above it (lower end +0.2), as do its 2015–21 straight-line fits; its 2025 straight-line excess (+4.0%) still includes zero, and every interval does once the trend may bend. This check was specified before computation and carries no multiplicity correction. What it shows is that a single straight-line interval that excludes zero in this panel is not robust in either direction; none of these exploratory results changes the planned test. Without the AI suppliers the raw task-exposure gap is +4.8% (+0.8 to +10.8). Per hour, with KLEMS hours through 2024, the task-exposure gap is +4.4% for 2023–24 and its straight-line excess +2.2% (−1.2 to +4.8). Per job and per hour differ by hours per job: over the same 2023–24 window the per-job task gap averages about 5.0% and the per-hour gap 4.4%, so relatively rising hours per job in more exposed industries account for about half a point of the per-job gap. Keeping the 57 lines separate, despite the 2022 reclassification step, changes nothing visible: the task-exposure excess is +3.0% (−0.7 to +5.4) for the average and +3.8% (−1.3 to +7.1) for 2025.

\begingroup\footnotesize

\needspace{14\baselineskip}
**Table 6. Event study on the BEA private lines (55 units, % gap per IQR; restricted CRV3 bootstrap by 18 sectors, 95% intervals)**

| Quantity | Task: avg 2023–25 | Task: 2025 | RPS: avg 2023–25 | RPS: 2025 |
|:--------------------|----------------------:|----------------------:|----------------------:|----------------------:|
| Gap in 2015 | −7.0 (−14.8,\ +2.7) | | −5.4 (−13.3,\ +5.8) | |
| Slope 2015–19 (%/yr) | +1.2 (−1.1,\ +3.6) | | +0.9 (−0.3,\ +1.7) | |
| Raw gap vs 2022 | +6.0 (+3.5,\ +11.0) | +8.3 (+4.7,\ +14.2) | +3.8 (−0.3,\ +7.7) | +5.8 (+0.5,\ +11.1) |
| Line, 2015–19 leads | +3.0 (−0.6,\ +5.4) | +3.9 (−1.2,\ +7.1) | +1.8 (+0.2,\ +4.0) | +2.7 (+0.6,\ +5.9) |
| Bend ≤ 0.5M̄ | (−2.7,\ +13.8) | (−4.5,\ +19.4) | (−6.4,\ +9.7) | (−9.0,\ +14.9) |
| Line, 2015–21 leads | +2.0 (−0.7,\ +3.7) | +2.8 (−1.0,\ +5.0) | +1.2 (−0.5,\ +2.5) | +1.9 (−0.4,\ +4.2) |
| Raw, no AI suppliers | +4.8 (+0.8,\ +10.8) | +6.1 (+1.1,\ +13.2) | +2.0 (−1.6,\ +6.9) | +2.8 (−1.8,\ +9.3) |
| Ex-finance: raw‡ | +6.1 (+2.8,\ +11.9) | +8.6 (+3.9,\ +15.2) | +3.8 (−0.4,\ +7.7) | +5.8 (+0.5,\ +11.1) |
| Ex-finance: line, 2015–19‡ | +3.1 (+0.2,\ +7.4) | +4.0 (−0.2,\ +8.9) | +2.0 (−2.0,\ +5.5) | +3.2 (−1.9,\ +7.8) |
| Ex-finance: bend ≤ 0.5M̄‡ | (−4.9,\ +13.6) | (−7.6,\ +18.9) | (−6.3,\ +9.8) | (−9.0,\ +15.3) |
| *Per hour (ends 2024)* | *Task: avg 2023–24* | *Task: 2024* | *RPS: avg 2023–24* | *RPS: 2024* |
| Per hour: raw gap | +4.4 (+2.0,\ +9.1) | +5.0 (+2.0,\ +12.0) | +2.5 (−1.4,\ +6.1) | +2.8 (−1.9,\ +7.2) |
| Per hour: line, 2015–19 | +2.2 (−1.2,\ +4.8) | +1.9 (−2.3,\ +5.1) | +1.0 (−0.1,\ +3.2) | +0.7 (−0.7,\ +3.1) |

\endgroup

*Notes.* BEA real value added over QCEW jobs, 2015–2025; publishing, broadcasting and data processing merged (closed under the 2022 NAICS change). Weights chosen by the look-2 rule. This panel's sector-year shock variance is estimated at zero, so the rule reduces to the industry covariance: the variance comes from a one-way analysis of variance of the residuals by sector and year, truncated at zero, and 9 of the 18 two-digit sectors (33% of 2019 jobs) hold a single unit and 4 more hold two. In a one-unit sector the industry's own shock and the sector's shock cannot be separated, so the within-sector mean square comes only from the multi-unit sectors, chiefly manufacturing's 19 dissimilar lines; it exceeds the between-sector mean square, and the estimate truncates to zero. The 151-industry panel averages about 13 industries per sector. *M̄*: 0.93 (task) and 0.79 (RPS) hundredths of a log point. With the sector-shock term at zero, these weights do not hedge against persistent sector shocks, and the 18-sector restricted bootstrap has not been size-checked for this panel. ‡Ex-finance: exploratory check added in v2.2, specified in a note committed before computation: credit intermediation and securities dropped, 53 units in the same 18 sectors, exposures on the 55-unit IQR scale, same estimator, weight rule and inference; this subpanel's sector-shock variance is positive, so its weights do allow for sector shocks; *M̄* 1.01 (task) and 0.86 (RPS). Per hour uses KLEMS hours, which end in 2024. Appendix A2 gives the 57-line version, 90% intervals for the raw, straight-line, bending and all-leads per-job rows (full panel and without banks and securities) and the per-year path.

Could reported AI time savings explain the gap? Project each BLS industry's reported savings on its task exposure with the same weights: across the task-exposure IQR, fitted savings differ by 0.38 points of hours. At the 0.79 conversion that implies a 2025 productivity gap of about 0.303% (the *direct-hours benchmark*; 90%: 0.19 to 0.41), or 0.202% for the 2023–25 mean under a linear adoption ramp. Two denominators answer different questions, and both ratios are illustrative. Against the raw gap, the benchmark is about 3.0% of it in 2025 (0.303/10.14) and 2.7% for the mean (0.202/7.35), the source of v1's "34–36 times." Against the restricted CRV3 straight-line excess of Table 5, it is about 5.2% in 2025 (0.303/5.8) and 4.9% for the mean (0.202/4.1); v1's look-1 excesses gave 5.5% and 6.7%. Either way the direct-hours channel is small beside the point estimates, but a ratio to an excess whose interval includes zero cannot bound the share of the excess caused by AI: the trend-adjusted intervals include zero, and the projection counts only reported saved time. Quality improvements and new tasks that deflators count as real output, back-end automation that raises output without any worker reporting "hours saved," and bottleneck tasks whose speed-up frees complementary capital and staff are all outside it, and we have no independent measure of their size. Something other than AI may also have sorted industries by task content: the continuing pre-2020 trend, the post-2022 hiring correction and rate shock, or demand and price shifts.

The two exposures are different lenses. RPS measures *reported use* at the level of 22 occupation groups; task exposure measures *potential* at the detailed-occupation level. They correlate only 0.38 across BLS industries (0.63 with job weights; 0.73 across BEA units, where both are built at the group level). Coarseness does not explain the difference: rebuilding task exposure at the RPS's resolution *lowers* the BLS correlation to 0.29, and the RPS ratings are repeatable across industries (split-wave reliability 0.90–0.93), though that says nothing about local uptake within an occupation. So the measures differ in substance.

# 9. The second look: what September 2027 can teach

*The look-2 protocol for the event study is pre-registered and descriptive; the combined panel's second look follows the frozen plan.*

For the combined panel, at look 2 the state-by-industry cross-section is rerun on 2023–26 with the 2026 RPS dose at its 8% level (Holm first step 4%), with the same labels and gates. The design simulation did not compute a look-2 minimum detectable effect. It projected the slope's standard error to fall from 0.80 to 0.59 per point and gave decision rates: a Positive label in 4.6% of draws at the look-2 benchmark (0.79/4 ≈ 0.198) and 8.6% at twice it. A normal approximation with that standard error puts the 80%-power effect near 1.7 per point, about eight to nine times the look-2 benchmark, so look 2 cannot plausibly resolve effects near one or two times the benchmark.

The look-2 event-study protocol was written because of the look-1 results, with every choice made in their view. It measures what 2026 adds, using the restricted CRV3 inference of Section 8 and the final (v2) weights. Its size check on archived and simulated data found realized familywise false-label rates of about 6–8% against a nominal 5%, just above the protocol's 7.5% tolerance on the confirmation seed, so as the rule required look 2 is **descriptive**: estimates and intervals, no significance labels. Appendix A7 records the full history.

Both weight versions are on record. On the archived 2015–25 data, the 2025 level above a straight-line trend from the 2015–19 leads is +8.6% (RPS) and +5.5% (task exposure) with the look-1 weights (Appendix A2), and +5.9% and +5.8% with the final look-2 weights chosen at the look-2 interval level. The final weights are smoother and, in simulation, cut the standard deviation of the RPS estimate by 43%.

What will look 2 print, and what can it answer? For each exposure, at a straight-line trend and at half the maximum bend: the 2026 level above the pre-2020 trend; the 2026 *excess increment*, the change from 2025 to 2026 beyond the trend's drift, beside the raw change; a companion with hiring-surge and telework controls and without the AI suppliers; the output-versus-hours split; and a vintage bridge. Each estimate carries 90% and 97.5% intervals. In simulation, across both seeds, the 97.5% intervals covered 94.8–98.5% of the time at a straight-line trend and 97.9–100% at the bending trend, conditional on the curvature limit. The 2026 level partly carries the gap already seen; only the 2026 change is identified by new data. An excess increment would need to be about 6% (task exposure) or 19% (RPS) to be detected 80% of the time, about 4 and 8 times the historical pace. Nothing in look 2 can attribute the gap to AI or speak for industries outside the 151. Both looks run on the first BLS release that includes 2026 for every industry group, expected in September 2027; the state panel's 2026 outcome is the complete annual BEA state-by-industry release.

# 10. What it means, and what it doesn't

For productivity, the evidence is this. In two industry panels, higher task exposure predicted a larger productivity gain after 2022. Much of the gap continues a pre-2020 divergence, and with restricted CRV3 inference built for few broad sectors, the 95% intervals for the task-exposure excess over that trend include zero in both panels, as do those for reported time savings in the BLS panel. In the BEA panel the straight-line excess for reported time savings, +1.8% on average and +2.7% in 2025, has 95% intervals above zero, but both admit zero once the trend may bend or once banks and securities are left out, and without them the task-exposure average moves just above zero instead; no single straight-line interval in that panel is robust. The planned tests of reported use are too imprecise to resolve an effect at the time-savings benchmark. In the matched index, the fixed-weight acceleration equals the contribution of four broad AI-supplying industries while gains and losses elsewhere offset; that index holds 84% of 2019 private output. A cross-section also cannot see a gain shared equally by every industry, so none of this bounds AI's national contribution from above.

For workers, these data do not establish whether AI is displacing workers. Employment in the supplying industries went from growing 2.9% a year to shrinking 1.3% a year while their output kept growing, a fact whatever its cause, and consistent with evidence of slower hiring of young workers into AI-exposed occupations without a rise in their unemployment (Massenkoff and McCrory 2026). Telling AI efficiency apart from the hiring correction, interest rates and the Section 174 change (and its 2025 reversal) needs worker-level data on hiring, separations and earnings.

For the AI industry and its investors, measured gains sit in the industries that supply AI-related goods and services, and in banks and chemicals. That pattern is consistent with an early stage of diffusion: absorptive capacity is highest where the knowledge already sits, and the complementary investments that let users turn a general-purpose technology into output take years (Cohen and Levinthal 1990; Brynjolfsson, Rock and Syverson 2021). A J-curve, in which measured gains dip while firms invest and rise later, is one possible timing pattern; it would bias use gradients toward zero now and toward larger values later. The panel does not estimate that trajectory, and the slowdown in supplier hiring fits other explanations (Section 7).

For policy, productivity-based arguments, whether for counting on an AI dividend in budget projections or for expecting large near-term displacement, have no support yet from industry-level use data, and neither is ruled out. The useful response is measurement: firm- and worker-level data on AI use, hours and output, linked to industry statistics, would turn tests like ours into informative ones.

\begingroup\small

\needspace{14\baselineskip}
**Table 7. Comparison with prior estimates that address the same question**

| Study | Their finding | Ours | Agreement on the empirical question |
|--------------------|------------------------------|------------------------------|------------------------------|
| Çakır Melek and Miller (2026) | Higher-adoption industries grew faster (Chicago Fed industry productivity and BTOS, 2023Q4–2025Q2); adoption explains little of the change in contributions; gains concentrated | BTOS gradient positive, imprecise, failed pretrend; contributions concentrated in suppliers and banks | Agree on concentration and on growth versus contribution; our pretrend weakens the adoption link |
| Leukhina and Bass (2025) | Positive correlation of 2019–24 growth with AI use across 19 industries; information highest on both | Raw correlation positive (0.26, output-weighted); slope falls by 60% once suppliers are set aside | Same sign; the correlation leans on suppliers |
| Hobijn et al. (2025) | Post-2019 growth mostly within industries (87 industries) | Job reallocation subtracts 0.05 pp a year | Agree |
| Bick, Blandin and Deming (2025c), Fig. 9c–d | Correlation of RPS-implied gains with 2022–24 productivity growth relative to trend: 0.39 (effective labor), 0.00 (productivity) | RPS slope positive but imprecise across 2,350 state-industry cells; outcomes through 2025 | Neither finds a reliable industry link. The findings differ: theirs is a near-zero correlation, ours an imprecise slope that neither confirms nor rules out zero |
| Carollo et al. (2026) | Aggregate effect small so far; pickup predates generative AI | Use gradients too imprecise to confirm or rule out a small effect; exposure gap partly predates 2022 | Agree on timing; on size, imprecision is not evidence of a small effect |
| Acemoglu et al. (2022) | Firm-level effects of AI hiring, no detectable industry-level employment effects (2010–18) | No detectable industry productivity gradient | Same direction, different outcome (employment), so a different question |

\endgroup

*Notes.* Studies whose estimand differs are discussed in Section 2 and left out of the table: Humlum and Vestergaard (2025), near-zero earnings and hours effects in Danish administrative data (an imprecise US slope cannot corroborate a precise null); Brynjolfsson, Li and Raymond (2025), 14–15% more issues resolved per hour in one firm's customer support; Bick, Blandin and Deming (2025a, 2026), our input; Massenkoff and McCrory (2026), occupations and unemployment; Fernald (2026) and Abdelrahman and Foerster (2026), national productivity, which our year effects remove.

The limitations are worth listing in one place. Three post-2022 years. Doses that vary mainly across six or seven effective sectors. Predicted, self-reported savings, with 2025 occupation savings possibly responding to the same shocks. A plan frozen after public aggregates existed. A BLS panel missing most of the most exposed jobs, and a BEA panel that covers them but only per job, with inference not size-checked for it and a trend-adjusted result that turns on banks. Value added per job in the state panel but hours saved in the dose. Deflators for hosting and banking that are hard to measure. A cross-section that cannot see uniform gains. Early data are evidence to date, not a forecast.

# References

Abdelrahman, H., and A. Foerster (2026). "Have We Entered an Era of High Productivity Growth?" FRBSF Economic Letter 2026-14.

Acemoglu, D., D. Autor, J. Hazell and P. Restrepo (2022). "Artificial Intelligence and Jobs: Evidence from Online Vacancies." *Journal of Labor Economics* 40(S1): S293–S340.

Babina, T., A. Fedyk, A. He and J. Hodson (2024). "Artificial Intelligence, Firm Growth, and Product Innovation." *Journal of Financial Economics* 151: 103745.

Baily, M. N., D. M. Byrne, A. T. Kane and P. E. Soto (2025). "Generative AI at the Crossroads: Light Bulb, Dynamo, or Microscope?" Finance and Economics Discussion Series 2025-053, Federal Reserve Board.

Bertrand, M., E. Duflo and S. Mullainathan (2004). "How Much Should We Trust Differences-in-Differences Estimates?" *Quarterly Journal of Economics* 119(1): 249–275.

Bick, A., A. Blandin and D. J. Deming (2025a). "The Rapid Adoption of Generative AI." NBER Working Paper 32966, revised February 2025.

Bick, A., A. Blandin and D. J. Deming (2025b). "The Impact of Generative AI on Work Productivity." Federal Reserve Bank of St. Louis, On the Economy, 27 February.

Bick, A., A. Blandin and D. J. Deming (2025c). "The Rapid Adoption of Generative AI." Federal Reserve Bank of St. Louis working paper version, revised October 2025.

Bick, A., A. Blandin and D. J. Deming (2026). "The Rapid Adoption of Generative AI." *Management Science* 72(10): 8440–8456, doi:10.1287/mnsc.2025.02523. St. Louis Fed Real-Time Population Survey, 2025 waves.

Bonney, K., C. Breaux, C. Buffington, E. Dinlersoz, L. Foster, N. Goldschlag, J. Haltiwanger, Z. Kroff and K. Savage (2024). "Tracking Firm Use of AI in Real Time: A Snapshot from the Business Trends and Outlook Survey." NBER Working Paper 32319.

Brynjolfsson, E., D. Li and L. Raymond (2025). "Generative AI at Work." *Quarterly Journal of Economics* 140(2): 889–942.

Brynjolfsson, E., D. Rock and C. Syverson (2021). "The Productivity J-Curve: How Intangibles Complement General Purpose Technologies." *American Economic Journal: Macroeconomics* 13(1): 333–372.

Çakır Melek, N., and S. Miller (2026). "A New U.S. Productivity Chapter? What Industry Data Say About AI." Federal Reserve Bank of Kansas City Economic Bulletin, 11 February.

Cameron, A. C., J. B. Gelbach and D. L. Miller (2008). "Bootstrap-Based Improvements for Inference with Clustered Errors." *Review of Economics and Statistics* 90(3): 414–427.

Carollo, N., L. D. Crane, D. Garcia Molina and J. Nichols (2026). "Artificial Intelligence and the U.S. Economy: Current Evidence." Finance and Economics Discussion Series 2026-074, Federal Reserve Board.

Cohen, W. M., and D. A. Levinthal (1990). "Absorptive Capacity: A New Perspective on Learning and Innovation." *Administrative Science Quarterly* 35(1): 128–152.

David, P. A. (1990). "The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox." *American Economic Review* 80(2): 355–361.

Dingel, J. I., and B. Neiman (2020). "How Many Jobs Can Be Done at Home?" *Journal of Public Economics* 189: 104235.

Driscoll, J. C., and A. C. Kraay (1998). "Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data." *Review of Economics and Statistics* 80(4): 549–560.

Eloundou, T., S. Manning, P. Mishkin and D. Rock (2024). "GPTs are GPTs: Labor Market Impact Potential of LLMs." *Science* 384(6702): 1306–1308.

Fernald, J. (2026). "How Is AI Showing Up in the Productivity Statistics?" Slides, Federal Reserve Bank of Cleveland, Conversations on Central Banking, November.

Hobijn, B., M. Mestieri, N. Werquin and J. Zhang (2025). "Quarterly Industry-Level Labor Productivity Data for the U.S." Federal Reserve Bank of Chicago *Economic Perspectives* 2025(1).

Hoechle, D. (2007). "Robust Standard Errors for Panel Regressions with Cross-Sectional Dependence." *Stata Journal* 7(3): 281–312.

Humlum, A., and E. Vestergaard (2025). "Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI." NBER Working Paper 33777 (first circulated as "Large Language Models, Small Labor Market Effects").

Jorgenson, D. W., M. S. Ho and K. J. Stiroh (2008). "A Retrospective Look at the U.S. Productivity Growth Resurgence." *Journal of Economic Perspectives* 22(1): 3–24.

Kolodziej, M. (2026). "US Productivity since ChatGPT: Back to the Postwar Pace." Working paper, version 8.4, 5 December.

Leukhina, O., and M. Bass (2025). "Industry-Level Growth, AI Use and the U.S. Postpandemic Recovery." Federal Reserve Bank of St. Louis, On the Economy, 13 May.

MacKinnon, J. G., M. Ø. Nielsen and M. D. Webb (2021). "Wild Bootstrap and Asymptotic Inference with Multiway Clustering." *Journal of Business & Economic Statistics* 39(2): 505–519.

MacKinnon, J. G., M. Ø. Nielsen and M. D. Webb (2023). "Cluster-Robust Inference: A Guide to Empirical Practice." *Journal of Econometrics* 232(2): 272–299.

Massenkoff, M., and P. McCrory (2026). "Labor Market Impacts of AI: A New Measure and Early Evidence." Anthropic Economic Research, 5 March.

Oliner, S. D., and D. E. Sichel (2000). "The Resurgence of Growth in the Late 1990s: Is Information Technology the Story?" *Journal of Economic Perspectives* 14(4): 3–22.

Rambachan, A., and J. Roth (2023). "A More Credible Approach to Parallel Trends." *Review of Economic Studies* 90(5): 2555–2591.

Tang, J., and W. Wang (2004). "Sources of Aggregate Labour Productivity Growth in Canada and the United States." *Canadian Journal of Economics* 37(2): 421–444.

US Census Bureau (2025). Business Trends and Outlook Survey, AI-use question (original wording through 2025Q3; revised 17 November 2025).

Webb, M. D. (2023). "Reworking Wild Bootstrap-Based Inference for Clustered Errors." *Canadian Journal of Economics* 56(3): 839–858.

Yin, M., and B. Ogut (2026). "Who Uses AI? Platform Selection and the Measurement of Occupational AI Exposure." arXiv:2605.21743.

\newpage

# Appendix {.unnumbered}

This appendix holds the planned exclusion flags and quarterly details, the full trend-bound tables for both event-study panels, the exploratory checks on the cross-section, the sanity record and data fix, the NAICS boundary and capital-deepening details, the full-precision bridge, the look-2 validation record and the timestamped chronology. Each section says whether its contents are planned or exploratory. Every number is read from committed outputs.

# A1. Planned exclusion flags and the quarterly test

*Planned.* Intervals invert the wild cluster restricted bootstrap-*t* (Webb weights by sector, two-way CV1 variance) over ±12 standard errors in 0.05-SE steps. "Large" means more than 1 point a year per SD of dose (2.26 per point for RPS, 0.17 for BTOS); the benchmark is ±0.263 per point (RPS) and ±0.0198 (BTOS). The plan reads the magnitude flags off the 90% row.

| Dose, level | Interval per point [per SD] | Large neg. excl. | Large pos. excl. | −Bench. excl. | +Bench. excl. |
|-------------------------|-------------------------------|-------------|-------------|-------------|-------------|
| RPS, 90% | −0.75 to +2.44 [−0.33, +1.08] | yes | no | no | no |
| RPS, 98% (planned level, unadjusted) | −1.97 to +3.10 [−0.87, +1.37] | yes | no | no | no |
| RPS, 99% (Holm first step) | −2.67 to +3.33 [−1.18, +1.47] | no | no | no | no |
| BTOS, 90% | −0.118 to +0.198 [−0.70, +1.16] | yes | no | no | no |
| BTOS, 98% | −0.252 to +0.273 [−1.48, +1.61] | no | no | no | no |

Pretrend placebos with intervals: RPS +0.036 per point (90%: −2.27 to +2.11) against ±0.263; BTOS +0.057 (−0.065 to +0.236) against ±0.0198, a fail. On inference checks, the headline inversions used the fallback variance in 0% of draws; a one-way sector-clustered variance gives −0.70 to +2.35. The planned "up to 8%" fallback rate traces to one companion (the within-industry deviation: 20% of draws at b = 0). The test at a nominal 2% rejects about 2.9% of the time in the design simulation; two seeds give p-values 0.5–1.1 pp apart. Partial R²: 0.30% (RPS) and 0.16% (BTOS) against 0.076% and 0.074% expected at the benchmark.

In the quarterly test, b₀ = +0.084 (SE 0.167), b₁ = −0.024 (SE 0.118), covariance 0.0090; headline +0.060 (SE 0.245). State-clustered *t* with 46 contributing states: p = 0.81 against the plan's *t*(50) and against *t*(45); wild bootstrap by state p = 0.80. Lead check: sum of two leads +0.186% per SD of the adoption rise (frozen SD 0.99 points) against ±0.18, a fail; the joint Wald test of both leads (p = 0.28) tests a different hypothesis and does not override the gate. Heterogeneity-robust estimator (one 2024Q3 cohort, descriptive): −0.12. Rows: 357 possible, 54 lacking a current BTOS value and 19 additional rows lacking a lagged one (357 − 54 − 19 = 284); AK, MS, ND, RI and WV drop out.

# A2. Trend bounds, full tables

*Exploratory.* % gap per IQR. "Look 1": weights under the industry covariance, unrestricted 12-sector bootstrap-*t*, CRV1, fold critical value. "Restricted CRV3" (the look-2 specification): weights under industry plus sector-shock covariance (chosen at each interval's own level), restricted 12-sector bootstrap, CRV3, inversion. B = 9,999. Weights and *M̄* are fixed across draws.

In the 151 BLS industries, the 90% restricted CRV3 intervals are as follows. Task exposure: raw +2.8 to +12.3 (avg), +5.9 to +15.8 (2025); straight line from 2015–19 leads −1.8 to +9.2 and −0.7 to +10.5; bending −5.3 to +17.1 and −6.1 to +21.4; all leads −0.9 to +9.0 and +0.6 to +10.4; GLS −1.1 to +7.6 and +0.8 to +7.3. RPS: raw −8.3 to +14.9 and $-5.0$ to +17.6; straight line −8.0 to +9.9 and −7.5 to +11.6; bending −19.0 to +24.4 and −22.9 to +33.9; all leads −6.7 to +9.0 and −5.8 to +10.3. The restricted 95% intervals with CRV1 studentization in place of CRV3 are similar (e.g., task average −2.8 to +9.5). Lead weights at *M* = 0 for the 2025 target (task exposure): look 1 −0.41, −1.06, +1.66, −2.45, +2.59; restricted CRV3 −0.74, −0.04, +0.28, −0.28, +0.70. Equal-weight versions (look 1): task −1.1 to +1.8 (avg) and −0.9 to +5.0 (2025); RPS −0.4 to +7.1 and −0.8 to +10.3. At *M* = *M̄* every interval covers zero. An earlier version with industry-clustered intervals, now known to be too narrow, is superseded.

\needspace{14\baselineskip}
**Table A2. Look-1 version of Table 5 (paper v1; 95% intervals)**

| Quantity | Task: avg 2023–25 | Task: 2025 | RPS: avg 2023–25 | RPS: 2025 |
|:--------------------|----------------------:|----------------------:|----------------------:|----------------------:|
| Raw gap vs 2022 | +7.4 (+1.9,\ +13.1) | +10.1 (+4.6,\ +15.9) | +5.2 (−1.9,\ +12.8) | +5.9 (+0.1,\ +12.0) |
| Line, 2015–19 leads | +3.0 (+0.4,\ +5.7) | +5.5 (+3.0,\ +7.9) | +5.5 (+1.0,\ +10.3) | +8.6 (+3.5,\ +13.9) |
| Bend ≤ 0.5M̄ | (−4.6,\ +18.1) | (−4.0,\ +22.0) | (−13.9,\ +33.7) | (−16.5,\ +42.5) |
| Line, 2015–21 leads | +3.5 (+0.4,\ +6.6) | +6.0 (+3.7,\ +8.4) | +5.6 (+0.7,\ +10.7) | +8.3 (+2.8,\ +14.1) |
| GLS line, 2015–19 | +3.6 (−1.1,\ +8.5) | +4.4 (+1.1,\ +7.9) | +6.1 (−3.0,\ +16.0) | +7.3 (+0.8,\ +14.2) |

Weights under the industry covariance, 12-sector unrestricted bootstrap-*t* with CRV1 studentization and a bias-aware critical value; these are paper v1's provisional numbers, reproduced exactly, and they under-cover under sector shocks. GLS weights are the same as in Table 5; only inference differs. The width of the gap in Table 5's non-convex interval comes from a deterministic re-evaluation of that inversion at its archived seed, which reproduces the hull exactly and scans it on a 4,001-point grid.

The pre-2020 lead slopes (restricted CRV3, 95% / 90% intervals) are, in the 151 BLS industries, task exposure +1.45 (+0.2 to +3.6 / +0.3 to +3.1); RPS +0.21 (−4.8 to +5.6 / −2.5 to +4.2). BEA units (per job): task exposure +1.15 (−1.1 to +3.6 / −0.7 to +3.0); RPS +0.90 (−0.3 to +1.7 / +0.1 to +1.5).

In the BEA units, per job, the 90% restricted CRV3 intervals for the contrasts of Table 6 are as follows (average 2023–25, then 2025). Task exposure: raw +3.9 to +9.7 and +5.4 to +12.6; straight line from 2015–19 leads +0.5 to +5.2 and +0.1 to +6.7; bending (0.5*M̄*) −1.5 to +12.0 and −3.0 to +16.9; all leads +0.2 to +3.4 and +0.4 to +4.7. RPS: raw +0.9 to +6.8 and +2.3 to +9.9; straight line +0.8 to +3.6 and +1.4 to +5.3; bending −4.1 to +8.6 and −5.9 to +13.2; all leads +0.0 to +2.2 and +0.3 to +3.8. The 2015 gap and the raw rows without AI suppliers were archived with 95% intervals only. Without banks and securities (53 units), the 90% intervals are, for task exposure: raw +3.5 to +10.6 and +5.2 to +13.6; straight line +0.7 to +6.6 and +0.8 to +8.0; bending −3.2 to +12.0 and −5.3 to +17.0; all leads +2.9 (95%: +0.3 to +6.7; 90%: +0.9 to +5.9) and +3.8 (95%: +0.1 to +8.1; 90%: +1.1 to +7.3). RPS: raw +0.8 to +6.8 and +2.3 to +9.9; straight line −0.3 to +4.9 and +0.3 to +7.1; bending −4.4 to +8.6 and −6.3 to +13.6; all leads +1.9 (95%: −1.3 to +4.9; 90%: +0.1 to +4.4) and +3.0 (95%: −1.1 to +7.1; 90%: +0.8 to +6.5). The per-year path (95% restricted CRV3) for task exposure is 2015 −7.0 (−14.8 to +2.7), 2016 −5.8, 2017 −5.5, 2018 −4.3, 2019 −2.4 (−7.5 to +3.4); 2020 −0.3 (−7.0 to +8.9), 2021 −1.7 (−3.8 to +0.6); 2023 +4.1 (+2.5 to +6.8), 2024 +5.8 (+2.8 to +12.5), 2025 +8.3 (+4.7 to +14.2). RPS: 2015 −5.4, 2019 −1.8, 2020 −0.2, 2021 −0.8, 2023 +2.3, 2024 +3.3, 2025 +5.8. Coverage: 55 units, 97.4% of 2019 private QCEW jobs. Ranking the 55 BEA units by task exposure, the job-weighted top tercile holds 14 units and 41 million 2019 QCEW jobs, and the 151 BLS industries hold about 46% of those jobs (approximate, prefix matching across two employment concepts). That is a different universe and denominator from Section 4's 16–23%, which ranks 244 detailed OEWS industries and divides by OEWS employment; broad BEA units mix exposed and less exposed industries, so their top tercile includes more of the BLS panel. The 57 separate lines give a companion. Task exposure: raw +6.0 (+3.5 to +10.9) avg and +8.3 (+4.7 to +14.2) in 2025; straight-line excess +3.0 (−0.7 to +5.4) and +3.8 (−1.3 to +7.1); bending −2.7 to +13.5 (avg). RPS: raw +3.8 (−0.3 to +7.6) and +5.8 (+0.6 to +10.9); straight-line excess +1.9 (−0.0 to +4.4) and +2.8 (+0.4 to +6.5).

Further event-study details come from the look-1 run on the 151 industries. Output/hours split of the 2023–25 average: RPS +3.31/−1.75; task +5.83/−1.42. Leave one broad sector out: RPS +1.27 (food services out) to +7.28 (manufacturing out); task +5.18 (food services out) to +8.37 (wholesale out). AI suppliers excluded / information dropped: RPS +5.04/+5.61, task +7.44/+7.88. Reference year 2021: +5.10 and +7.86. Telework × year: RPS +2.97, task +7.45. Hiring surge (employment) × year: +4.46 and +6.60. Direct-hours benchmark: fitted RPS savings across the task-exposure IQR 0.383 points of hours (90%: 0.246 to 0.520); 0.303% in 2025 (0.194 to 0.411) and 0.202% for the 2023–25 mean under a linear ramp (0.303% if adoption had been complete from early 2023). Disattenuated RPS–task correlation 0.40.

# A3. Exploratory checks on the cross-section

*Exploratory; each adds one item to the frozen equation; 90% intervals; 18-sector restricted bootstrap.*

| Version | RPS slope | 90% interval | BTOS slope | 90% interval |
|----------------------------------------|---------:|-----------------:|---------:|-----------------:|
| Frozen | +0.52 | −0.75 to +2.44 | +0.030 | −0.118 to +0.198 |
| 2019–22 hiring surge added (new in v2) | +0.45 | −0.98 to +2.50 | +0.025 | −0.129 to +0.205 |
| Producer-input exposure added | +0.57 | −0.82 to +2.39 | +0.040 | −0.126 to +0.221 |
| Pay-growth control added | +0.10 | −1.02 to +1.73 | +0.007 | −0.148 to +0.179 |
| Unweighted | −0.47 | −2.48 to +2.74 | −0.021 | −0.203 to +0.183 |
| Information sector dropped | +0.34 | −0.99 to +2.33 | +0.005 | −0.166 to +0.177 |
| Top-5 tech-hub states dropped | +0.39 | −1.09 to +2.29 | +0.028 | −0.141 to +0.192 |

The surge is the cell's 2019–22 log employment change minus its 2016–19 change (QCEW), matching the event-study control; EmpShock stays in. Its weighted correlation is +0.23 with the RPS dose and +0.54 with EmpShock; its own coefficient is +0.023 per point (90%: −0.035 to +0.091). Purchases from the suppliers average 6.1% of intermediate inputs and do not move the slopes. Pay growth absorbs four-fifths of both slopes but responds to productivity too. Dose variance shares: after state effects, EmpShock and producer dummies, with 2019 employment weights, 97.3% of the RPS dose variance is in the industry-mean part, 3.3% in the within-industry deviation and −0.6% in twice their covariance.

# A4. Sanity record and the data fix

*Planned checks; failures reported as they came out; none changes a label.*

| Check | Result |
|----------------------------------|----------------------------------------------------------------|
| Cell count and weights | Fail: 2,350 of 2,508 cells; 3.7% of 2019 jobs lost, mostly to 2025 suppressions |
| Matched aggregate vs national break | Fail: −0.36 against a band of +0.4 to +2.4; bridged in Table 3 |
| Dose coverage | Pass |
| Blind loading (no post-2022 row before the freeze) | Pass |
| Bootstrap | Fail on a strict flag: fallback variance in 7.5% of draws, all from one companion; 0% in the headline |
| Two-seed reproducibility | Fail on a strict flag: identical estimates; p-values differ by 0.5–1.1 pp |
| Controls vs 2010–19 fits | Fail: producer dummies flip from negative to large positive; pandemic control stable (0.08 vs 0.11) |

The NAICS 2022 bug arose because, from 2022, QCEW uses NAICS 2022 codes (511 → 513, 515 → 516) while BEA's state lines use NAICS 2017. Our crosswalk listed only 2017 codes, so publishing and broadcasting/telecom failed the disclosure rule in every state, dropping 100 cells (1.5% of 2019 jobs). Cells rose from 2,250 to 2,350 and the sanity statistic moved from −0.39 to −0.36 (Table 1 gives the headline numbers). National private employment growth from our files matches BLS within 0.05 pp in every year 2014–2025.

# A5. Suppliers: NAICS boundary and capital deepening

*Exploratory.* About 320,000 jobs in 2017 code 519130 (internet publishing, broadcasting and search) cross the 2022 bridge: about 76,000 move to publishing, 127,000 to broadcasting and telecom, 115,000 stay in data processing. This is a level break in 2022; because the acceleration windows skip 2022 it moves line accelerations by −0.96 to +0.43 points. On the closed group, productivity accelerates +3.19 points (output +0.95, jobs −2.25), still jobs-led, and the supplier contribution is +0.31. Data processing's acceleration per KLEMS hour (2017 definitions) is about +7.5, close to +7.37 per QCEW job. Summed supplier jobs (2019 = 100): 109.5 in 2022, 109.8 in 2023, 105.3 in 2025. BLS detailed data for seven supplier industries per hour: productivity +1.73 = output −0.64 − hours (−2.37).

For ICT capital deepening, with each supplier's own ICT income share from the BEA–BLS production account (1997–2024; 2025 carries 2024), removing faster ICT deepening cuts the four-line acceleration from +3.96 to +3.28 points (−17%); the economy-wide 0.05 share removes 13%. Shares are 35% in hosting, 11–13% in publishing and 3–5% in computer systems design. The fixed-weight aggregate falls from +0.30 to +0.23 and the suppliers' contribution to +0.25.

# A6. Full-precision bridge

*Exploratory.* The bridge from the chained matched index to job weights is exact: −0.2254 (within, 2019 job weights) + 0.5212 (level premia: suppliers 0.1546, others 0.3666) + 0.1976 (weight drift) $-$\ 0.0471 (job reallocation) = +0.4464, log residual 0.000005 (v1's "+0.447 versus +0.446" was rounding of the terms). The fixed-output-weight aggregate is +0.2959 and the suppliers' contribution +0.2977; in publishing, the output acceleration (+2.23) slightly exceeds the slower-jobs component (+2.19), so the pre-set rule reads it as output-led; Table 4's rounded 2.2 and 2.2 hide that. The step from −0.23 to −0.40 is mostly credit intermediation (−0.14 of −0.18). All private lines on fixed 2019 output weights: +0.775, of which real estate +0.477, oil and gas +0.056, other mining and farms −0.007, matched lines +0.249. Bootstrap over states (2,000 draws, cell sample): aggregate +0.10 (5th–95th: −0.25 to +0.38), suppliers +0.35 (+0.18 to +0.56), others −0.28 (−0.62 to +0.02); the suppliers' share ranges from −980% to +1,160%.

# A7. Look 2: size-check history and precision

*Pre-registered protocol v4.3 (tag p18b-look2-prereg-v4.3); size checks on archived and simulated data only.*

The originally registered unrestricted 12-sector bootstrap failed the protocol's size rule (worst familywise false-label rate at most 7.5% at a nominal 5%): 12.5% (CRV1) and 10.8% (CRV3), because 12 unequal sectors are too few for it. The inference was amended, before release of the 2026 annual outcomes used here, to the restricted bootstrap with CRV3 studentization and a predeclared confirmation seed. That version (v4, look-1 weights) passed narrowly with CRV3 (150 of 2,000 panels) but had low power. The weights were then changed to account for sector-by-year shocks (v2 weights). The final version failed narrowly on the confirmation seed: CRV1 6.2% [5.2, 7.4] on the main seed and 7.8% [6.7, 9.1] on the confirmation seed; CRV3 6.5% [5.4, 7.6] and 7.6% [6.5, 8.8] (152 of 2,000). The two versions straddle an operational threshold; these simulations do not establish a meaningful difference in error rates. Every worst case is the global null with persistent sector shocks.

**80%-power detectable effects at 2.5% (% per IQR, CRV3, final weights, zero drift).**

| Target | *M* | RPS | Task exposure |
|----------------------------------|--------|------:|------:|
| 2026 level above trend | 0 | 59% | 19% |
| | 0.5*M̄* | 88% | 32% |
| 2026 excess increment | 0 | 19% | 6.1% |
| | 0.5*M̄* | 25% | 10% |

The historical excess pace is about 2.4% a year (RPS) and 1.5% (task). Marginal coverage of the 97.5% CRV3 intervals: 95.3–98.5% at *M* = 0 and 98.3–100% at 0.5*M̄* (main seed); 94.8–98.5% and 97.9–100% (confirmation seed). On the archived data the final weights give 2025 level analogs of +5.9% (RPS; 97.5%: −15.7 to +45.8) and +5.8% (task; −8.6 to +12.2). Reference tests reproduce the look-1 trend table exactly (240 cell-levels) and a 2026-target fixture (320 numbers).

# A8. Chronology and reproducibility record

*Times are UTC on 8 December 2026.* Plan version 1.6 was committed at 03:27:42 (commit 4c491d94), and the freeze marker that unlocks the outcome loader at 03:28:08. The freeze record lists the checksums of the 2019–2025 QCEW files as downloaded and unopened and states that BEA flags through 2022 were used for the cell mask only. Before the freeze we knew the companion paper's national result, the 2010–19 historical outcomes used to calibrate the design, both doses, the BTOS pretrend failure and the design's low power. The first look-1 outputs were committed at 04:01, the NAICS 2022 mapping and its test at 04:11, and the unchanged rerun at 04:23.

The exploratory record differs by analysis. The national industry-contribution table behind Section 7 (05:08) and three cross-section checks (05:18) were committed together with their code, without a separate note before computation; so were the capital-deepening check (05:24) and the NAICS audit and fixed-weight bridge (06:47). The first specification committed before estimation was the 151-industry event study's (05:17). The follow-up checks, including the jobs-led rule of Section 7, were specified in a note at 05:33. The three analyses added in v2 (the BEA-line event study, Table 5 with restricted CRV3 and the hiring-surge check) and the leave-finance-out check added in v2.2 each had a dated note committed before computation. External reviewers read several rounds of results; their requests shaped the sector-clustered inference, the trend bounds, the NAICS audit, the capital-deepening check and these later analyses. The second-look protocol was frozen at tag `p18b-look2-prereg-v4.3`, before release of either 2026 annual outcome it uses (BLS detailed-industry productivity for 2026, expected in September 2027, and BEA's annual state GDP by industry for 2026), and was itself shaped by the look-1 results it follows up.
