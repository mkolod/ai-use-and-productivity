# Spec note (c): state × industry cross-section with a 2019–22 hiring-surge control

*Exploratory, not pre-registered. Author decision of 8 December 2026 (paper v2 brief, item 1c), after referee report B §3.4. Written and committed before any computation; 2026-12-08, about 21:05 UTC. No multiple-testing correction. Every outcome is reported whatever it shows.*

**What.** The frozen look-1 equation (state effects, EmpShock = 2019–21 log employment change, four producer dummies, 2019 employment weights) with one regressor added: the cell's 2019–22 hiring surge, defined to match the event-study control (employment surge × year in `p18b_v2_inference`): Surge_rj = 100 × [(ln emp_2022 − ln emp_2019) − (ln emp_2019 − ln emp_2016)], QCEW cell employment. EmpShock stays in.

**Data.** The look-1 rerun sample (2,350 cells, `p18b_look1.final_setup`); no download.

**Inference.** As registered: 18-sector wild cluster restricted bootstrap, Webb weights, B = 9,999, seed 20261207 (`p18b_look1.sector_draws`, `wcr`), test inversion; 90% intervals and two-sided p.

**What is reported.** RPS and BTOS slopes with and without the surge control on the same cells (the frozen numbers must reproduce), the surge coefficient, the weighted correlation of surge with each dose. Descriptive add-ons requested by the reviewers, no outcome model choice: (i) the users-only companion's rule and counts (cells and lines dropped); (ii) the share of residualized (state effects, EmpShock, producer dummies), 2019-employment-weighted RPS dose variance in the industry-mean part and the within-industry part (D = D̄_line + (D − D̄_line); shares of Var(resid D̄_line), Var(resid dev) and 2·Cov, summing to one).

**Runtime.** About 3 min on one core. spark-5856 core 4 only, nice 19.
