# P18b design simulation v2: tables

Seed 20261207; outcomes 2001–2019 only (2010–19 primary). Percent unless noted.

## 1. Quarterly panel: reliability-0.5 noise scaling (bug fixed)

| Run   | Scenario         |   Positive (null rows: null rejection) |   Negative (null rows: null rejection) |   Coverage of true effect |   SE, % per published SD (0.99) |   SE, % per observed SD |   Upper, % per observed SD |   Mean est / true |   Realized reliability |   Leads pass |   Supportive (null rows: false Supportive) |
|:------|:-----------------|---------------------------------------:|---------------------------------------:|--------------------------:|--------------------------------:|------------------------:|---------------------------:|------------------:|-----------------------:|-------------:|-------------------------------------------:|
| v1    | null             |                                    2.8 |                                    3.5 |                      93.7 |                           0.156 |                         |                            |                   |                        |         74.4 |                                        1.7 |
| v1    | 0.18%/SD         |                                   30.2 |                                    0   |                      91.9 |                           0.157 |                         |                            |              0.98 |                        |         73.8 |                                       20.7 |
| v1    | 0.36%/SD         |                                   72.5 |                                    0   |                      91.4 |                           0.156 |                         |                            |              0.97 |                        |         72.8 |                                       54.1 |
| v1    | 0.18%/SD rho=0.5 |                                   17   |                                    1.1 |                      48.7 |                           0.08  |                         |                            |              0.26 |                        |         93.1 |                                       14.8 |
| v1    | 0.36%/SD rho=0.5 |                                   36.5 |                                    0   |                       8   |                           0.082 |                         |                            |              0.29 |                        |         92.6 |                                       31.8 |
| v2    | null             |                                    2.8 |                                    3.5 |                      93.7 |                           0.156 |                   0.19  |                       0.32 |                   |                    1   |         74.4 |                                        1.7 |
| v2    | 0.18%/SD         |                                   30.2 |                                    0   |                      91.9 |                           0.157 |                   0.188 |                       0.53 |              0.98 |                    1   |         73.8 |                                       20.7 |
| v2    | 0.36%/SD         |                                   72.5 |                                    0   |                      91.4 |                           0.156 |                   0.188 |                       0.74 |              0.97 |                    1   |         72.8 |                                       54.1 |
| v2    | 0.18%/SD rho=0.5 |                                   22   |                                    0.2 |                      79.8 |                           0.113 |                   0.182 |                       0.46 |              0.53 |                    0.5 |         82.5 |                                       16.5 |
| v2    | 0.36%/SD rho=0.5 |                                   53.4 |                                    0   |                      60.5 |                           0.114 |                   0.185 |                       0.64 |              0.56 |                    0.5 |         80.1 |                                       40.5 |

Percent; R = 1,000; ρ = 1 rows bit-identical v1 → v2: yes. v1 noise was calibrated on the unweighted, simple-mean-demeaned variance (realized reliability ≈ 0.25 in the hours-weighted TWFE metric) and SEs were standardized by the published SD; v2 calibrates on the estimation metric (one noise draw per state-quarter, independent of the SE redraw) and reports per observed SD.

## 2. Quarterly support: eligibility by horizon

| Rule / counting unit                                              |   Horizon | Qualifying periods, observed dose   |   P(any qualifies) |   P(all qualify) |
|:------------------------------------------------------------------|----------:|:------------------------------------|-------------------:|-----------------:|
| v1: calendar quarter t; quasi-stayer if abs(D(t+h) − D(t−1)) < SE |         0 | 3 of 7                              |              100   |              1.7 |
| plan v1.4 §5: switch cohort, first switch > 1.0 pt from 2023Q4    |         0 | 1 of 7                              |                0.2 |              0   |
| v1: calendar quarter t; quasi-stayer if abs(D(t+h) − D(t−1)) < SE |         1 | 2 of 6                              |              100   |              0   |
| plan v1.4 §5: switch cohort, first switch > 1.0 pt from 2023Q4    |         1 | 0 of 6                              |                0.1 |              0   |

R = 1,000 SE redraws (null scenario). Qualifies = ≥ 10 controls (quasi-stayers) and ≥ 20 switchers. Plan rule: controls = classifiable states not yet switched by t+h and observed at t+h; the 1.0-point rule is not passed to an estimator here (support counts only).

### 2a. Observed eligibility matrix, plan rule (switch cohort × horizon)

| Switch cohort   |   Horizon |   switchers |   controls |   sw_tercile1 |   sw_tercile2 |   sw_tercile3 | qualifies   |
|:----------------|----------:|------------:|-----------:|--------------:|--------------:|--------------:|:------------|
| 2024Q1          |         0 |           4 |         35 |             1 |             2 |             1 | False       |
| 2024Q2          |         0 |           2 |         31 |             0 |             1 |             1 | False       |
| 2024Q3          |         0 |          20 |         14 |            10 |             6 |             4 | True        |
| 2024Q4          |         0 |           8 |          3 |             3 |             2 |             3 | False       |
| 2025Q1          |         0 |           5 |          1 |             0 |             1 |             4 | False       |
| 2025Q2          |         0 |           2 |          0 |             0 |             1 |             1 | False       |
| 2025Q3          |         0 |           0 |          0 |             0 |             0 |             0 | False       |
| 2024Q1          |         1 |           4 |         31 |             1 |             2 |             1 | False       |
| 2024Q2          |         1 |           2 |         14 |             0 |             1 |             1 | False       |
| 2024Q3          |         1 |          20 |          3 |            10 |             6 |             4 | False       |
| 2024Q4          |         1 |           8 |          1 |             3 |             2 |             3 | False       |
| 2025Q1          |         1 |           5 |          0 |             0 |             1 |             4 | False       |
| 2025Q2          |         1 |           2 |          0 |             0 |             1 |             1 | False       |

Observed 2023Q4–2025Q3 state BTOS shares; terciles of the 2023Q4 dose (descriptive).

### 2b. Observed eligibility matrix, v1 rule (calendar quarter × horizon)

| period   |   horizon |   quasi_stayers |   switchers | qualifies   |
|:---------|----------:|----------------:|------------:|:------------|
| 2024Q1   |         0 |              24 |          15 | False       |
| 2024Q2   |         0 |              25 |          12 | False       |
| 2024Q3   |         0 |              15 |          23 | True        |
| 2024Q4   |         0 |              24 |          15 | False       |
| 2025Q1   |         0 |               8 |          32 | False       |
| 2025Q2   |         0 |              15 |          30 | True        |
| 2025Q3   |         0 |              26 |          20 | True        |
| 2024Q1   |         1 |              23 |          13 | False       |
| 2024Q2   |         1 |              17 |          23 | True        |
| 2024Q3   |         1 |               7 |          30 | False       |
| 2024Q4   |         1 |               7 |          35 | False       |
| 2025Q1   |         1 |               2 |          38 | False       |
| 2025Q2   |         1 |              13 |          34 | True        |

## 3. Final resolution (B = 9,999) vs B = 499, all cells

| Run                | Scenario       |    R |   L1 RPS rejects at look level |   L1 RPS Holm rejection |   L1 coverage 90% |   L1 P(upper < 0.263) |   L1 endpoint at grid edge | L1 fallback: observed / boot at b0=0 / boot all grid   |   L2 RPS rejects at look level |   L2 RPS Holm rejection |   L2 coverage 90% |   L2 P(upper < 0.263) |   L2 endpoint at grid edge | L2 fallback: observed / boot at b0=0 / boot all grid   |
|:-------------------|:---------------|-----:|-------------------------------:|------------------------:|------------------:|----------------------:|---------------------------:|:-------------------------------------------------------|-------------------------------:|------------------------:|------------------:|----------------------:|---------------------------:|:-------------------------------------------------------|
| B = 499 (v1 rerun) | null           | 1000 |                            1.7 |                     0.6 |              90.1 |                   9.8 |                          0 | 0.00 / 0.00 / 0.00                                     |                           10.8 |                     7.5 |              87.5 |                  13.6 |                          0 | 0.00 / 0.00 / 0.00                                     |
| B = 499 (v1 rerun) | f=1 (0.263/pt) |  500 |                            2.4 |                     0.8 |              90.6 |                   5   |                          0 | 0.00 / 0.00 / 0.00                                     |                           11.2 |                     7   |              87.6 |                   7.8 |                          0 | 0.00 / 0.00 / 0.00                                     |
| B = 9,999          | null           | 1000 |                            1.8 |                     0.5 |              90   |                   9.3 |                          0 | 0.00 / 0.00 / 0.00                                     |                           10.9 |                     6.3 |              87.5 |                  13.7 |                          0 | 0.00 / 0.00 / 0.00                                     |
| B = 9,999          | f=1 (0.263/pt) |  500 |                            2.2 |                     0.6 |              90.2 |                   5   |                          0 | 0.00 / 0.00 / 0.00                                     |                           12.2 |                     6.2 |              87.6 |                   6.6 |                          0 | 0.00 / 0.00 / 0.00                                     |

Percent. Grid: 321 points over b̂ ± 8 SE plus 0. Fallback = two-way CV1 variance ≤ 0, replaced by max(V_S, V_R); shares over both doses.

## 4a. Magnitude flag at the benchmark

| Scenario       |    R |   P(upper < +0.263/pt), look 1 |   P(upper < +0.263/pt), look 2 |   P(upper < +0.198/pt), look 2 | Mean upper, multiples of benchmark, look 1 / 2   |
|:---------------|-----:|-------------------------------:|-------------------------------:|-------------------------------:|:-------------------------------------------------|
| null           | 1000 |                            9.8 |                           13.6 |                           11.8 | 6.9 / 6.8                                        |
| f=1 (0.263/pt) |  500 |                            5   |                            7.8 |                            7   | 7.8 / 7.9                                        |
| f=2 (0.526/pt) |  500 |                            1.6 |                            5   |                            4.2 | 8.9 / 8.7                                        |
| 0.2/SD         |  500 |                            3.2 |                            5.2 |                            4.8 | 9.0 / 8.7                                        |
| 0.4/SD         |  500 |                            1   |                            2.2 |                            2   | 10.2 / 10.4                                      |
| 0.2/SD rho=0.5 |  500 |                            5.6 |                            4.4 |                            3   | 8.2 / 8.8                                        |
| 0.4/SD rho=0.5 |  500 |                            3.2 |                            2   |                            1.8 | 8.8 / 9.6                                        |

Percent; all cells; B = 499 rerun (v1 estimates reproduced exactly: yes). 'Positive effects above reported savings ruled out' needs upper < benchmark.

## 4b. Look-1 feasibility per dose and joint module support (both doses, both looks)

| Scenario       |   RPS Positive, look 1 |   BTOS Positive, look 1 |   BTOS Positive & RPS Undetermined, look 1 |   Supportive look 1, simulated gates |   Supportive look 1, given real gates |   Positive, pre-trend concern, given real gates |   Supportive, either look (simulated gates) |   Supportive, both looks |   Any false direction label (null rejection, 4 tests) |   Any false direction label (any Negative, 4 tests) |
|:---------------|-----------------------:|------------------------:|-------------------------------------------:|-------------------------------------:|--------------------------------------:|------------------------------------------------:|--------------------------------------------:|-------------------------:|------------------------------------------------------:|----------------------------------------------------:|
| null           |                    0.4 |                     0.2 |                                        0.2 |                                  0.5 |                                     0 |                                             0.6 |                                         1   |                      0.2 |                                                  10.8 |                                               nan   |
| f=1 (0.263/pt) |                    0.6 |                     0.6 |                                        0.6 |                                  0.6 |                                     0 |                                             1.2 |                                         1.2 |                      0.4 |                                                 nan   |                                                 3.8 |
| f=2 (0.526/pt) |                    2.4 |                     1   |                                        1   |                                  0.8 |                                     0 |                                             3.4 |                                         3   |                      0.2 |                                                 nan   |                                                 0.8 |
| 0.2/SD         |                    1   |                     0.8 |                                        0.8 |                                  0.6 |                                     0 |                                             1.8 |                                         2.6 |                      0.2 |                                                 nan   |                                                 1   |
| 0.4/SD         |                    2.2 |                     1.2 |                                        1   |                                  1.4 |                                     0 |                                             3.2 |                                         3.2 |                      0.6 |                                                 nan   |                                                 0.4 |
| 0.2/SD rho=0.5 |                    1.2 |                     0.4 |                                        0.4 |                                  0   |                                     0 |                                             1.6 |                                         1.2 |                      0   |                                                 nan   |                                                 1   |
| 0.4/SD rho=0.5 |                    2.2 |                     1.2 |                                        1.2 |                                  1   |                                     0 |                                             3.4 |                                         3.6 |                      0.4 |                                                 nan   |                                                 0.4 |

Percent. Simulated gates: independent null placebo draw, RPS ±0.263 (look 1) / ±0.198 (look 2, same draw on the 2026 dose), BTOS standardized gate (table 5). Real gates: RPS +0.345 fails, BTOS +0.070 fails; with both failing, no look-1 Supportive is reachable.

## 4c. Look 1 vs look 2 at a common threshold (Holm)

| Scenario       |   RPS Positive at 2%, look 1 |   BTOS Positive at 2%, look 1 |   RPS Positive at 2%, look 2 |   BTOS Positive at 2%, look 2 |   RPS Positive at 8%, look 1 |   BTOS Positive at 8%, look 1 |   RPS Positive at 8%, look 2 |   BTOS Positive at 8%, look 2 |
|:---------------|-----------------------------:|------------------------------:|-----------------------------:|------------------------------:|-----------------------------:|------------------------------:|-----------------------------:|------------------------------:|
| null           |                          0.4 |                           0.2 |                          0.6 |                           0.4 |                          2.6 |                           1.8 |                          3.6 |                           2   |
| f=1 (0.263/pt) |                          0.6 |                           0.6 |                          1.4 |                           1   |                          3.8 |                           3.6 |                          4.6 |                           3.8 |
| f=2 (0.526/pt) |                          2.4 |                           1   |                          2.2 |                           1   |                          8   |                           4.8 |                          8.6 |                           5.6 |
| 0.2/SD         |                          1   |                           0.8 |                          0.6 |                           1   |                          4.2 |                           3.4 |                          6.2 |                           4.6 |
| 0.4/SD         |                          2.2 |                           1.2 |                          3   |                           1.6 |                         11.2 |                           7.6 |                         11.4 |                           7.8 |
| 0.2/SD rho=0.5 |                          1.2 |                           0.4 |                          1.4 |                           0.4 |                          4.2 |                           3.8 |                          3.6 |                           4.4 |
| 0.4/SD rho=0.5 |                          2.2 |                           1.2 |                          1.6 |                           1.6 |                          7.2 |                           8.6 |                          7   |                           7.8 |

Percent; the gain at a common threshold isolates the extra year plus refreshed dose.

## 5. Module label truth table (plan v1.4 §8)

| RPS          | BTOS         | both gates pass                         | RPS fails, BTOS passes                  | RPS passes, BTOS fails                  | both fail                               |
|:-------------|:-------------|:----------------------------------------|:----------------------------------------|:----------------------------------------|:----------------------------------------|
| Positive     | Positive     | Supportive association                  | Positive, pre-trend concern             | Positive, pre-trend concern             | Positive, pre-trend concern             |
| Positive     | Undetermined | Supportive association                  | Positive, pre-trend concern             | Supportive association                  | Positive, pre-trend concern             |
| Positive     | Negative     | No module label (Positive and Negative) | No module label (Positive and Negative) | No module label (Positive and Negative) | No module label (Positive and Negative) |
| Undetermined | Positive     | Supportive association                  | Supportive association                  | Positive, pre-trend concern             | Positive, pre-trend concern             |
| Undetermined | Undetermined | Undetermined (no Positive or Negative)  | Undetermined (no Positive or Negative)  | Undetermined (no Positive or Negative)  | Undetermined (no Positive or Negative)  |
| Undetermined | Negative     | No module label (Negative only)         | No module label (Negative only)         | No module label (Negative only)         | No module label (Negative only)         |
| Negative     | Positive     | No module label (Positive and Negative) | No module label (Positive and Negative) | No module label (Positive and Negative) | No module label (Positive and Negative) |
| Negative     | Undetermined | No module label (Negative only)         | No module label (Negative only)         | No module label (Negative only)         | No module label (Negative only)         |
| Negative     | Negative     | No module label (Negative only)         | No module label (Negative only)         | No module label (Negative only)         | No module label (Negative only)         |

Observed look-1 gate status: **both fail**.

### 5a. Real placebos and gates

| Placebo (2015–19 vs 2010–14)   |   Per point |   Per SD | Gate per point   | Gate per SD   | Passes   |
|:-------------------------------|------------:|---------:|:-----------------|:--------------|:---------|
| RPS, 2025 dose                 |      0.345  |    0.152 | ±0.263           | ±0.116        | no       |
| BTOS, 2025Q1–Q3 share          |      0.0703 |    0.414 | ±0.0197          | ±0.116        | no       |
| BTOS vs look-2 gate            |      0.0703 |    0.414 | ±0.0174          | ±0.102        | no       |

BTOS gate = 0.263 × SD(RPS dose) 0.442 / SD(BTOS dose) 5.88 (the same standardized tolerance, in points of firm adoption). Thresholds unchanged; recorded as a disclosed result.

## 6. Supplementary 6-3-3 blocks (2001–2019) beside the 2010–19 primary

| Design                              | Scenario       |    R |   Cells |   2019 emp. lost | Sector leverage, RPS / BTOS (top: 54)   |   L1 coverage 90% |   L1 RPS rejects at 10% |   L1 P(upper < 0.263) |   L1 SE per point |   L2 coverage 90% |   L2 RPS rejects at 10% |   L2 P(upper < 0.263) |   L2 SE per point | L1 mean upper per point (per SD)   |
|:------------------------------------|:---------------|-----:|--------:|-----------------:|:----------------------------------------|------------------:|------------------------:|----------------------:|------------------:|------------------:|------------------------:|----------------------:|------------------:|:-----------------------------------|
| 2010–19 primary (4-g-3/4, 6 blocks) | null           | 1000 |    2508 |              1.2 | 33.6 / 40.2                             |              90.1 |                     9.9 |                   9.8 |              0.8  |              87.5 |                    12.5 |                  13.6 |              0.59 | 1.81 (0.80)                        |
| 2010–19 primary (4-g-3/4, 6 blocks) | f=1 (0.263/pt) |  500 |    2508 |              1.2 | 33.6 / 40.2                             |              90.6 |                    10.2 |                   5   |              0.79 |              87.6 |                    12.6 |                   7.8 |              0.6  | 2.05 (0.91)                        |
| 2010–19 primary (4-g-3/4, 6 blocks) | f=2 (0.526/pt) |  500 |    2508 |              1.2 | 33.6 / 40.2                             |              88.6 |                    14.6 |                   1.6 |              0.79 |              86.4 |                    17.4 |                   5   |              0.58 | 2.34 (1.03)                        |
| 2010–19 blocks on the 6-3-3 sample  | null           | 1000 |    2344 |              2.8 | 35.3 / 41.6                             |              89.7 |                    10.3 |                   9   |              0.78 |              88.6 |                    11.4 |                  11.3 |              0.58 | 1.86 (0.81)                        |
| 2010–19 blocks on the 6-3-3 sample  | f=1 (0.263/pt) |  500 |    2344 |              2.8 | 35.3 / 41.6                             |              87.2 |                    12   |                   6.4 |              0.78 |              85.2 |                    13.8 |                   8   |              0.59 | 2.11 (0.91)                        |
| 2010–19 blocks on the 6-3-3 sample  | f=2 (0.526/pt) |  500 |    2344 |              2.8 | 35.3 / 41.6                             |              91.6 |                    12   |                   2.8 |              0.78 |              89.4 |                    10.8 |                   3.6 |              0.59 | 2.37 (1.03)                        |
| 6-3-3/4, 2001–19 (6 blocks)         | null           | 1000 |    2344 |              2.8 | 35.3 / 41.6                             |              91   |                     9   |                   8.1 |              1.19 |              90.7 |                     9.3 |                   8.4 |              0.94 | 2.80 (1.21)                        |
| 6-3-3/4, 2001–19 (6 blocks)         | f=1 (0.263/pt) |  500 |    2344 |              2.8 | 35.3 / 41.6                             |              89.2 |                    11   |                   5.8 |              1.19 |              90.2 |                    10.6 |                   5.4 |              0.94 | 3.08 (1.33)                        |
| 6-3-3/4, 2001–19 (6 blocks)         | f=2 (0.526/pt) |  500 |    2344 |              2.8 | 35.3 / 41.6                             |              90.8 |                    10.2 |                   4   |              1.18 |              89.6 |                     9.6 |                   4.8 |              0.93 | 3.26 (1.41)                        |

Percent; all cells; B = 499. Coverage = interval coverage of the true β; 2019 emp. lost is relative to the primary 57-line universe. The 2010–19 results and the +0.34 placebo are unchanged.

### 6a. Crosswalk: lines without a comparable NAICS 2002→2007 code set (dropped from 6-3-3)

|   line | codes   |   dlog2007 |   jump2007 |
|-------:|:--------|-----------:|-----------:|
|     48 | 515 517 |      0.045 |      0.029 |
|     49 | 518 519 |     -0.096 |      0.09  |

All other 55 lines keep identical QCEW codes 2001–2019 (all present every year); BEA SAGDP9 is on one NAICS basis, 99.9% of 2001–08 line-state values published. jump = |Δlog national employment| in 2007 minus the mean of 2006 and 2008.

## 7. What the redraws use

| Element                          | Used in v1/v2                                                                                                                                                                                                          |
|:---------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RPS h* covariance                | Independent normals per occupation, N(h_o, se_o²): correlation 0 across the 22 SOC groups (diagonal covariance)                                                                                                        |
| se_o and wave dependence         | se of the equal-weight mean over waves = √(Σ se_w²)/n_w, waves treated as independent samples (2025: 4 waves; 2026: 3 waves)                                                                                           |
| Source                           | Published marginal SEs, St. Louis Fed RPS workbook (GenAI_TimeSavings_Occ); no replicate weights or joint draws                                                                                                        |
| Look 1 vs look 2 draws           | Independent (disjoint waves)                                                                                                                                                                                           |
| Conditioning                     | Every combined-panel result conditions on correlation 0; intervals within a replication condition on that replication's T* (error-free latent dose at ρ = 1)                                                           |
| Outer bootstrap (data generator) | Creates each replication's world: historical-block null residuals split into line/state/cell parts × Webb weights (sector, state, cell) + β·T*, with T* from the h* redraw; same T* in outcome and regression at ρ = 1 |
| Inner bootstrap (inference)      | The test applied to each replication as to real data: WCR bootstrap-t, sector Webb weights, null imposed, B draws (499; 9,999 final) fixed across replications; gives p-values and inverted 90% intervals              |

The noisy-dose (ρ = 0.5) rows answer a different question from the shared-dose rows.
