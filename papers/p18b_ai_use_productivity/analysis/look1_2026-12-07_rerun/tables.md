# P18b look 1: tables (generated; no interpretation)

Plan v1.6, freeze commit 4c491d94e91fc44e472c479f03149aafcb24a32c; B = 9999; seed 20261207.
Cells 2350; 2019 employment lost 3.7%.

## Combined panel (per point; 90% intervals; p two-sided, Holm at 2%)

| Estimate | b | 90% lo | 90% hi | p (b=0) | per SD | direction / note |
|---|---|---|---|---|---|---|
| RPS (headline) | 0.522 | -0.745 | 2.443 | 0.5204 | 0.231 | Undetermined |
| BTOS | 0.030 | -0.118 | 0.198 | 0.6935 | 0.174 | Undetermined |
| users_only_rps | 0.491 | -0.769 | 2.362 | 0.5427 | | |
| users_only_btos | 0.029 | -0.119 | 0.198 | 0.6986 | | |
| all_cells_no_producer_dummies_rps | 1.357 | -0.012 | 3.012 | 0.1050 | | |
| all_cells_no_producer_dummies_btos | 0.099 | -0.082 | 0.251 | 0.2598 | | |
| split_industry_mean_rps | 0.510 | -0.773 | 2.415 | 0.5359 | | |
| split_within_rps | 0.924 | -0.740 | 2.676 | 0.2997 | | |
| within_industry_rps_cov80 | 0.592 | -1.333 | 2.902 | 0.6361 | | |
| within_industry_placebo_final_cov80 | -3.893 | -10.532 | 0.533 | 0.3090 | | |
| trend-adjusted rps (b - placebo) | 0.486 | -1.920 | 3.933 | 0.7397 | | cov -0.0690 |
| trend-adjusted btos (b - placebo) | -0.027 | -0.186 | 0.072 | 0.6706 | | cov 0.0027 |

## Placebos and labels

| Placebo | pre-freeze | final sample | gate | pre pass | final pass |
|---|---|---|---|---|---|
| RPS | 0.224 | 0.036 | ±0.263 | True | True |
| BTOS | 0.0703 | 0.0567 | ±0.0198 | False | False |

Directions: RPS Undetermined, BTOS Undetermined; truth-table column: RPS passes, BTOS fails; module label: **Undetermined**.

## Flags (RPS)

- large_positive_ruled_out: False
- large_negative_ruled_out: True
- positive_beyond_savings_ruled_out: False
- negative_beyond_savings_ruled_out: False
- pass_through_multiple_upper: 9.287501787855165

## National scenario

Means: {"D_matched": 1.5447, "D_hrs": 1.5449, "D_hrs_design": 1.54, "emp_share_without_bls_hours": 0.542, "dG_matched": -0.3596}
rho_res (corr 0 / 0.5 / 1): {"0.0": 0.9118, "0.5": 0.9507, "1.0": 0.9898}

- raw, matched: share not defined: observed matched acceleration <= 0; contribution 0.807 [-1.151, 3.773]
- raw, hrs_1.4: rho=1: 0.576 (upper 2.695); rho=0.75: 0.769 (upper 3.594); rho=0.5: 1.153 (upper 5.391); rho=0.9118: 0.632 (upper 2.956); label (rho=1): no informative limit
- trend_adjusted, matched: share not defined: observed matched acceleration <= 0; contribution 0.751 [-2.965, 6.075]
- trend_adjusted, hrs_1.4: rho=1: 0.537 (upper 4.340); rho=0.75: 0.715 (upper 5.786); rho=0.5: 1.073 (upper 8.679); rho=0.9118: 0.589 (upper 4.760); label (rho=1): no informative limit

## Module B (national industries)

Lines 28, 44% of matched employment.
- per hour: b 3.503 [-2.423, 9.356], p 0.2665
- per job: b 3.627 [-4.192, 9.187], p 0.3234
- hours per job: b 0.124 [-2.235, 0.709], p 0.7452
- reconciliation: {"step1_matched_per_job_acceleration": -0.3596, "step2_hours_per_job_acceleration": -0.1599, "matched_per_hour": -0.1997, "p18_shift": 1.4, "residual_after_steps_1_2": 1.5997}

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
