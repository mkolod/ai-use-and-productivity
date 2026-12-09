# P18b look 1: tables (generated; no interpretation)

Plan v1.6, freeze commit 4c491d94e91fc44e472c479f03149aafcb24a32c; B = 9999; seed 20261207.
Cells 2250; 2019 employment lost 5.1%.

## Combined panel (per point; 90% intervals; p two-sided, Holm at 2%)

| Estimate | b | 90% lo | 90% hi | p (b=0) | per SD | direction / note |
|---|---|---|---|---|---|---|
| RPS (headline) | 0.561 | -0.743 | 2.681 | 0.5140 | 0.249 | Undetermined |
| BTOS | 0.032 | -0.122 | 0.219 | 0.6776 | 0.191 | Undetermined |
| users_only_rps | 0.533 | -0.765 | 2.643 | 0.5345 | | |
| users_only_btos | 0.032 | -0.123 | 0.218 | 0.6843 | | |
| all_cells_no_producer_dummies_rps | 1.288 | -0.130 | 2.831 | 0.1253 | | |
| all_cells_no_producer_dummies_btos | 0.089 | -0.089 | 0.268 | 0.2749 | | |
| split_industry_mean_rps | 0.558 | -0.770 | 2.717 | 0.5246 | | |
| split_within_rps | 0.674 | -0.836 | 2.301 | 0.3915 | | |
| within_industry_rps_cov80 | 0.386 | -1.404 | 2.651 | 0.7409 | | |
| within_industry_placebo_final_cov80 | -3.729 | -10.437 | 0.584 | 0.4417 | | |
| trend-adjusted rps (b - placebo) | 0.813 | -1.681 | 4.761 | 0.6035 | | cov -0.1569 |
| trend-adjusted btos (b - placebo) | -0.005 | -0.167 | 0.115 | 0.9490 | | cov 0.0023 |

## Placebos and labels

| Placebo | pre-freeze | final sample | gate | pre pass | final pass |
|---|---|---|---|---|---|
| RPS | 0.224 | -0.251 | ±0.263 | True | True |
| BTOS | 0.0703 | 0.0370 | ±0.0198 | False | False |

Directions: RPS Undetermined, BTOS Undetermined; truth-table column: RPS passes, BTOS fails; module label: **Undetermined**.

## Flags (RPS)

- large_positive_ruled_out: False
- large_negative_ruled_out: True
- positive_beyond_savings_ruled_out: False
- negative_beyond_savings_ruled_out: False
- pass_through_multiple_upper: 10.195604311904779

## National scenario

Means: {"D_matched": 1.5319, "D_hrs": 1.5319, "D_hrs_design": 1.54, "emp_share_without_bls_hours": 0.5502, "dG_matched": -0.3871}
rho_res (corr 0 / 0.5 / 1): {"0.0": 0.9088, "0.5": 0.949, "1.0": 0.9894}

- raw, matched: share not defined: observed matched acceleration <= 0; contribution 0.860 [-1.139, 4.108]
- raw, hrs_1.4: rho=1: 0.614 (upper 2.934); rho=0.75: 0.819 (upper 3.912); rho=0.5: 1.229 (upper 5.868); rho=0.9088: 0.676 (upper 3.229); label (rho=1): no informative limit
- trend_adjusted, matched: share not defined: observed matched acceleration <= 0; contribution 1.245 [-2.574, 7.293]
- trend_adjusted, hrs_1.4: rho=1: 0.889 (upper 5.209); rho=0.75: 1.186 (upper 6.945); rho=0.5: 1.779 (upper 10.418); rho=0.9088: 0.979 (upper 5.732); label (rho=1): no informative limit

## Module B (national industries)

Lines 27, 44% of matched employment.
- per hour: b 3.729 [-10.924, 13.162], p 0.4156
- per job: b 3.805 [-13.398, 13.805], p 0.5925
- hours per job: b 0.076 [-2.615, 0.781], p 0.8638
- reconciliation: {"step1_matched_per_job_acceleration": -0.3871, "step2_hours_per_job_acceleration": -0.1718, "matched_per_hour": -0.2153, "p18_shift": 1.4, "residual_after_steps_1_2": 1.6153}

## Quarterly BTOS panel

NOT RUN: the quarterly state outcome needs CES state employment and hours for 2023Q4-2025Q3; only 2014-2019 CES files are held (no download without the author's OK). TWFE label, lead gate and dCDH outcome estimate pending.
dCDH synthetic held-path check: theta 1.0, rule pass True

## Sanity checks (plan 9)

| Check | Pass |
|---|---|
| cell_count_and_weights | False |
| matched_aggregate_acceleration | False |
| dose_coverage | True |
| blind_loading | True |
| bootstrap | False |
| reproducibility | False |
| controls | False |
