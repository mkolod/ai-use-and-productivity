# P18b look-2 size simulation (50 panels, B = 999 per panel)

look-2 pre-registration v3 validation: size/coverage/power simulation (archived 2015-25 data only). Weights SHA-256 3140e7f7…; sector × year shock SD (×1) 3.87 log points; 151 industries (144 in the companion), 12 sectors. Rates in %, Clopper–Pearson 95% intervals. Shock ×0 is a diagnostic (industry residuals only), not part of the size rule. Runtime 0.8 min.

Reference checks (archived 2015–25): max |Δβ| 1.5e-14; CRV1 SE rel. diff 2.8e-13; bootstrap-t draws vs look-1 code 2.4e-11; CRV3 vs brute-force leave-one-sector-out 3.8e-13; path shift vs rebuilt panels 4.4e-12.

## Size rule (pre-registered)

| Studentization | Max familywise false-label rate | Where | ≤ 7.5%? |
|---|---|---|---|
| CRV1 | 28.0 [16.2, 42.5] | global_null, shock x2 | no |
| CRV3 | 26.0 [14.6, 40.3] | global_null, shock x2 | no |

**Outcome: none: look 2 descriptive, no labels or verdicts.**

## Familywise false labels and false verdicts

| Configuration | Shock | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |
|---|---|---|---|---|---|
| global_null | ×1 | 26.0 [14.6, 40.3] | 26.0 [14.6, 40.3] | 20.0 [10.0, 33.7] | 20.0 [10.0, 33.7] |
| global_null | ×2 | 28.0 [16.2, 42.5] | 28.0 [16.2, 42.5] | 26.0 [14.6, 40.3] | 26.0 [14.6, 40.3] |
| global_null | ×0 | 16.0 [7.2, 29.1] | 16.0 [7.2, 29.1] | 18.0 [8.6, 31.4] | 18.0 [8.6, 31.4] |
| persistence | ×1 | 6.0 [1.3, 16.5] | 2.0 [0.1, 10.6] | 6.0 [1.3, 16.5] | 2.0 [0.1, 10.6] |
| persistence | ×2 | 8.0 [2.2, 19.2] | 6.0 [1.3, 16.5] | 2.0 [0.1, 10.6] | 2.0 [0.1, 10.6] |
| persistence | ×0 | 8.0 [2.2, 19.2] | 2.0 [0.1, 10.6] | 8.0 [2.2, 19.2] | 2.0 [0.1, 10.6] |
| one_active | ×1 | 16.0 [7.2, 29.1] | 16.0 [7.2, 29.1] | 8.0 [2.2, 19.2] | 8.0 [2.2, 19.2] |
| one_active | ×2 | 14.0 [5.8, 26.7] | 14.0 [5.8, 26.7] | 10.0 [3.3, 21.8] | 10.0 [3.3, 21.8] |
| one_active | ×0 | 12.0 [4.5, 24.3] | 12.0 [4.5, 24.3] | 16.0 [7.2, 29.1] | 14.0 [5.8, 26.7] |
| opposite_signs | ×1 | 8.0 [2.2, 19.2] | 6.0 [1.3, 16.5] | 8.0 [2.2, 19.2] | 6.0 [1.3, 16.5] |
| opposite_signs | ×2 | 12.0 [4.5, 24.3] | 10.0 [3.3, 21.8] | 4.0 [0.5, 13.7] | 4.0 [0.5, 13.7] |
| opposite_signs | ×0 | 4.0 [0.5, 13.7] | 2.0 [0.1, 10.6] | 4.0 [0.5, 13.7] | 2.0 [0.1, 10.6] |
| curvature_up | ×1 | 8.0 [2.2, 19.2] | 0.0 [0.0, 7.1] | 4.0 [0.5, 13.7] | 0.0 [0.0, 7.1] |
| curvature_up | ×2 | 4.0 [0.5, 13.7] | 0.0 [0.0, 7.1] | 4.0 [0.5, 13.7] | 0.0 [0.0, 7.1] |
| curvature_up | ×0 | 8.0 [2.2, 19.2] | 2.0 [0.1, 10.6] | 10.0 [3.3, 21.8] | 0.0 [0.0, 7.1] |
| curvature_down | ×1 | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] |
| curvature_down | ×2 | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] |
| curvature_down | ×0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 7.1] | 6.0 [1.3, 16.5] | 0.0 [0.0, 7.1] |
| pace (not in rule) | ×1 | 2.0 [0.1, 10.6] | 2.0 [0.1, 10.6] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] |
| pace (not in rule) | ×2 | 2.0 [0.1, 10.6] | 2.0 [0.1, 10.6] | 2.0 [0.1, 10.6] | 2.0 [0.1, 10.6] |
| pace (not in rule) | ×0 | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] |
| global_null|joint_dgp (not in rule) | ×1 | 26.0 [14.6, 40.3] | 26.0 [14.6, 40.3] | 20.0 [10.0, 33.7] | 20.0 [10.0, 33.7] |
| global_null|joint_dgp (not in rule) | ×2 | 28.0 [16.2, 42.5] | 28.0 [16.2, 42.5] | 26.0 [14.6, 40.3] | 26.0 [14.6, 40.3] |
| global_null|joint_dgp (not in rule) | ×0 | 16.0 [7.2, 29.1] | 16.0 [7.2, 29.1] | 18.0 [8.6, 31.4] | 18.0 [8.6, 31.4] |
| persistence|joint_dgp (not in rule) | ×1 | 4.0 [0.5, 13.7] | 0.0 [0.0, 7.1] | 4.0 [0.5, 13.7] | 0.0 [0.0, 7.1] |
| persistence|joint_dgp (not in rule) | ×2 | 6.0 [1.3, 16.5] | 4.0 [0.5, 13.7] | 4.0 [0.5, 13.7] | 2.0 [0.1, 10.6] |
| persistence|joint_dgp (not in rule) | ×0 | 16.0 [7.2, 29.1] | 2.0 [0.1, 10.6] | 12.0 [4.5, 24.3] | 2.0 [0.1, 10.6] |
| one_active|joint_dgp (not in rule) | ×1 | 16.0 [7.2, 29.1] | 16.0 [7.2, 29.1] | 16.0 [7.2, 29.1] | 16.0 [7.2, 29.1] |
| one_active|joint_dgp (not in rule) | ×2 | 18.0 [8.6, 31.4] | 18.0 [8.6, 31.4] | 14.0 [5.8, 26.7] | 14.0 [5.8, 26.7] |
| one_active|joint_dgp (not in rule) | ×0 | 40.0 [26.4, 54.8] | 40.0 [26.4, 54.8] | 36.0 [22.9, 50.8] | 36.0 [22.9, 50.8] |
| opposite_signs|joint_dgp (not in rule) | ×1 | 16.0 [7.2, 29.1] | 14.0 [5.8, 26.7] | 12.0 [4.5, 24.3] | 10.0 [3.3, 21.8] |
| opposite_signs|joint_dgp (not in rule) | ×2 | 16.0 [7.2, 29.1] | 14.0 [5.8, 26.7] | 10.0 [3.3, 21.8] | 10.0 [3.3, 21.8] |
| opposite_signs|joint_dgp (not in rule) | ×0 | 8.0 [2.2, 19.2] | 6.0 [1.3, 16.5] | 4.0 [0.5, 13.7] | 2.0 [0.1, 10.6] |
| curvature_up|joint_dgp (not in rule) | ×1 | 10.0 [3.3, 21.8] | 0.0 [0.0, 7.1] | 10.0 [3.3, 21.8] | 0.0 [0.0, 7.1] |
| curvature_up|joint_dgp (not in rule) | ×2 | 6.0 [1.3, 16.5] | 2.0 [0.1, 10.6] | 8.0 [2.2, 19.2] | 0.0 [0.0, 7.1] |
| curvature_up|joint_dgp (not in rule) | ×0 | 14.0 [5.8, 26.7] | 4.0 [0.5, 13.7] | 18.0 [8.6, 31.4] | 4.0 [0.5, 13.7] |
| curvature_down|joint_dgp (not in rule) | ×1 | 6.0 [1.3, 16.5] | 0.0 [0.0, 7.1] | 6.0 [1.3, 16.5] | 0.0 [0.0, 7.1] |
| curvature_down|joint_dgp (not in rule) | ×2 | 2.0 [0.1, 10.6] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] |
| curvature_down|joint_dgp (not in rule) | ×0 | 10.0 [3.3, 21.8] | 0.0 [0.0, 7.1] | 10.0 [3.3, 21.8] | 0.0 [0.0, 7.1] |
| pace|joint_dgp (not in rule) | ×1 | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] |
| pace|joint_dgp (not in rule) | ×2 | 0.0 [0.0, 7.1] | 0.0 [0.0, 7.1] | 2.0 [0.1, 10.6] | 2.0 [0.1, 10.6] |
| pace|joint_dgp (not in rule) | ×0 | 2.0 [0.1, 10.6] | 0.0 [0.0, 7.1] | 2.0 [0.1, 10.6] | 0.0 [0.0, 7.1] |

Curvature cases count only labels and verdicts that rely on 0.5 M̄ (robust ones).

## Per exposure: false labels by step, and conditional power (shock ×1 and ×2)

| Configuration | Shock | Stud. | Exposure | False step 1 | False step 2 | Step 2 opened | Positive once opened | False verdict |
|---|---|---|---|---|---|---|---|---|
| global_null | ×1 | CRV1 | rps | 16.0 | 0.0 | 12.0 [4.5, 24.3] | 0.0 [0.0, 45.9] (n = 6) | 16.0 |
| global_null | ×1 | CRV1 | eloundou | 12.0 | 2.0 | 4.0 [0.5, 13.7] | 50.0 [1.3, 98.7] (n = 2) | 12.0 |
| global_null | ×1 | CRV3 | rps | 8.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 8.0 |
| global_null | ×1 | CRV3 | eloundou | 12.0 | 2.0 | 4.0 [0.5, 13.7] | 50.0 [1.3, 98.7] (n = 2) | 12.0 |
| global_null | ×2 | CRV1 | rps | 14.0 | 0.0 | 8.0 [2.2, 19.2] | 0.0 [0.0, 60.2] (n = 4) | 14.0 |
| global_null | ×2 | CRV1 | eloundou | 14.0 | 2.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 14.0 |
| global_null | ×2 | CRV3 | rps | 10.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 10.0 |
| global_null | ×2 | CRV3 | eloundou | 16.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 16.0 |
| persistence | ×1 | CRV1 | rps | 0.0 | 2.0 | 16.0 [7.2, 29.1] | 12.5 [0.3, 52.7] (n = 8) | 0.0 |
| persistence | ×1 | CRV1 | eloundou | 2.0 | 2.0 | 8.0 [2.2, 19.2] | 25.0 [0.6, 80.6] (n = 4) | 2.0 |
| persistence | ×1 | CRV3 | rps | 0.0 | 2.0 | 16.0 [7.2, 29.1] | 12.5 [0.3, 52.7] (n = 8) | 0.0 |
| persistence | ×1 | CRV3 | eloundou | 2.0 | 2.0 | 10.0 [3.3, 21.8] | 20.0 [0.5, 71.6] (n = 5) | 2.0 |
| persistence | ×2 | CRV1 | rps | 4.0 | 0.0 | 14.0 [5.8, 26.7] | 0.0 [0.0, 41.0] (n = 7) | 4.0 |
| persistence | ×2 | CRV1 | eloundou | 2.0 | 2.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 2.0 |
| persistence | ×2 | CRV3 | rps | 2.0 | 0.0 | 12.0 [4.5, 24.3] | 0.0 [0.0, 45.9] (n = 6) | 2.0 |
| persistence | ×2 | CRV3 | eloundou | 0.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 0.0 |
| one_active | ×1 | CRV1 | rps | 16.0 | 0.0 | 12.0 [4.5, 24.3] | 0.0 [0.0, 45.9] (n = 6) | 16.0 |
| one_active | ×1 | CRV1 | eloundou | 0.0 | 0.0 | 38.0 [24.7, 52.8] | 21.1 [6.1, 45.6] (n = 19) | 0.0 |
| one_active | ×1 | CRV3 | rps | 8.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 8.0 |
| one_active | ×1 | CRV3 | eloundou | 0.0 | 0.0 | 30.0 [17.9, 44.6] | 26.7 [7.8, 55.1] (n = 15) | 0.0 |
| one_active | ×2 | CRV1 | rps | 14.0 | 0.0 | 8.0 [2.2, 19.2] | 0.0 [0.0, 60.2] (n = 4) | 14.0 |
| one_active | ×2 | CRV1 | eloundou | 0.0 | 0.0 | 16.0 [7.2, 29.1] | 37.5 [8.5, 75.5] (n = 8) | 0.0 |
| one_active | ×2 | CRV3 | rps | 10.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 10.0 |
| one_active | ×2 | CRV3 | eloundou | 0.0 | 0.0 | 12.0 [4.5, 24.3] | 33.3 [4.3, 77.7] (n = 6) | 0.0 |
| opposite_signs | ×1 | CRV1 | rps | 4.0 | 0.0 | 4.0 [0.5, 13.7] | 0.0 [0.0, 84.2] (n = 2) | 4.0 |
| opposite_signs | ×1 | CRV1 | eloundou | 2.0 | 2.0 | 8.0 [2.2, 19.2] | 25.0 [0.6, 80.6] (n = 4) | 2.0 |
| opposite_signs | ×1 | CRV3 | rps | 4.0 | 0.0 | 4.0 [0.5, 13.7] | 0.0 [0.0, 84.2] (n = 2) | 4.0 |
| opposite_signs | ×1 | CRV3 | eloundou | 2.0 | 2.0 | 10.0 [3.3, 21.8] | 20.0 [0.5, 71.6] (n = 5) | 2.0 |
| opposite_signs | ×2 | CRV1 | rps | 8.0 | 0.0 | 8.0 [2.2, 19.2] | 0.0 [0.0, 60.2] (n = 4) | 8.0 |
| opposite_signs | ×2 | CRV1 | eloundou | 2.0 | 2.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 2.0 |
| opposite_signs | ×2 | CRV3 | rps | 4.0 | 0.0 | 4.0 [0.5, 13.7] | 0.0 [0.0, 84.2] (n = 2) | 4.0 |
| opposite_signs | ×2 | CRV3 | eloundou | 0.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 0.0 |
| curvature_up | ×1 | CRV1 | rps | 2.0 | 2.0 | 16.0 [7.2, 29.1] | 50.0 [15.7, 84.3] (n = 8) | 0.0 |
| curvature_up | ×1 | CRV1 | eloundou | 0.0 | 4.0 | 8.0 [2.2, 19.2] | 75.0 [19.4, 99.4] (n = 4) | 0.0 |
| curvature_up | ×1 | CRV3 | rps | 2.0 | 0.0 | 16.0 [7.2, 29.1] | 37.5 [8.5, 75.5] (n = 8) | 0.0 |
| curvature_up | ×1 | CRV3 | eloundou | 0.0 | 2.0 | 6.0 [1.3, 16.5] | 66.7 [9.4, 99.2] (n = 3) | 0.0 |
| curvature_up | ×2 | CRV1 | rps | 2.0 | 0.0 | 14.0 [5.8, 26.7] | 28.6 [3.7, 71.0] (n = 7) | 0.0 |
| curvature_up | ×2 | CRV1 | eloundou | 2.0 | 0.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 0.0 |
| curvature_up | ×2 | CRV3 | rps | 2.0 | 0.0 | 12.0 [4.5, 24.3] | 16.7 [0.4, 64.1] (n = 6) | 0.0 |
| curvature_up | ×2 | CRV3 | eloundou | 2.0 | 0.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 0.0 |
| curvature_down | ×1 | CRV1 | rps | 0.0 | 0.0 | 2.0 [0.1, 10.6] | 0.0 [0.0, 97.5] (n = 1) | 0.0 |
| curvature_down | ×1 | CRV1 | eloundou | 0.0 | 0.0 | 4.0 [0.5, 13.7] | 50.0 [1.3, 98.7] (n = 2) | 0.0 |
| curvature_down | ×1 | CRV3 | rps | 0.0 | 0.0 | 2.0 [0.1, 10.6] | 0.0 [0.0, 97.5] (n = 1) | 0.0 |
| curvature_down | ×1 | CRV3 | eloundou | 0.0 | 0.0 | 4.0 [0.5, 13.7] | 50.0 [1.3, 98.7] (n = 2) | 0.0 |
| curvature_down | ×2 | CRV1 | rps | 0.0 | 0.0 | 8.0 [2.2, 19.2] | 0.0 [0.0, 60.2] (n = 4) | 0.0 |
| curvature_down | ×2 | CRV1 | eloundou | 0.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 0.0 |
| curvature_down | ×2 | CRV3 | rps | 0.0 | 0.0 | 4.0 [0.5, 13.7] | 0.0 [0.0, 84.2] (n = 2) | 0.0 |
| curvature_down | ×2 | CRV3 | eloundou | 0.0 | 0.0 | 6.0 [1.3, 16.5] | 0.0 [0.0, 70.8] (n = 3) | 0.0 |
| pace | ×1 | CRV1 | rps | 0.0 | 0.0 | 20.0 [10.0, 33.7] | 30.0 [6.7, 65.2] (n = 10) | 0.0 |
| pace | ×1 | CRV1 | eloundou | 2.0 | 0.0 | 12.0 [4.5, 24.3] | 50.0 [11.8, 88.2] (n = 6) | 2.0 |
| pace | ×1 | CRV3 | rps | 0.0 | 0.0 | 16.0 [7.2, 29.1] | 12.5 [0.3, 52.7] (n = 8) | 0.0 |
| pace | ×1 | CRV3 | eloundou | 0.0 | 0.0 | 10.0 [3.3, 21.8] | 40.0 [5.3, 85.3] (n = 5) | 0.0 |
| pace | ×2 | CRV1 | rps | 2.0 | 0.0 | 14.0 [5.8, 26.7] | 28.6 [3.7, 71.0] (n = 7) | 2.0 |
| pace | ×2 | CRV1 | eloundou | 0.0 | 0.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 0.0 |
| pace | ×2 | CRV3 | rps | 2.0 | 0.0 | 12.0 [4.5, 24.3] | 0.0 [0.0, 45.9] (n = 6) | 2.0 |
| pace | ×2 | CRV3 | eloundou | 0.0 | 0.0 | 6.0 [1.3, 16.5] | 33.3 [0.8, 90.6] (n = 3) | 0.0 |

## Coverage of the 97.5% intervals (primary; paths satisfying each M)

| Configuration | Shock | Stud. | Exposure | step1 M0 | step1 0.5M̄ | step2 M0 | step2 0.5M̄ |
|---|---|---|---|---|---|---|---|
| global_null | ×1 | CRV1 | rps | 84.0 | 98.0 | 90.0 | 98.0 |
| global_null | ×1 | CRV1 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| global_null | ×1 | CRV3 | rps | 92.0 | 98.0 | 90.0 | 100.0 |
| global_null | ×1 | CRV3 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| global_null | ×2 | CRV1 | rps | 86.0 | 98.0 | 84.0 | 94.0 |
| global_null | ×2 | CRV1 | eloundou | 86.0 | 94.0 | 92.0 | 96.0 |
| global_null | ×2 | CRV3 | rps | 90.0 | 98.0 | 90.0 | 96.0 |
| global_null | ×2 | CRV3 | eloundou | 84.0 | 96.0 | 94.0 | 96.0 |
| persistence | ×1 | CRV1 | rps | 84.0 | 98.0 | 90.0 | 98.0 |
| persistence | ×1 | CRV1 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| persistence | ×1 | CRV3 | rps | 92.0 | 98.0 | 90.0 | 100.0 |
| persistence | ×1 | CRV3 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| persistence | ×2 | CRV1 | rps | 86.0 | 98.0 | 84.0 | 94.0 |
| persistence | ×2 | CRV1 | eloundou | 86.0 | 94.0 | 92.0 | 96.0 |
| persistence | ×2 | CRV3 | rps | 90.0 | 98.0 | 90.0 | 96.0 |
| persistence | ×2 | CRV3 | eloundou | 84.0 | 96.0 | 94.0 | 96.0 |
| one_active | ×1 | CRV1 | rps | 84.0 | 98.0 | 90.0 | 98.0 |
| one_active | ×1 | CRV1 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| one_active | ×1 | CRV3 | rps | 92.0 | 98.0 | 90.0 | 100.0 |
| one_active | ×1 | CRV3 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| one_active | ×2 | CRV1 | rps | 86.0 | 98.0 | 84.0 | 94.0 |
| one_active | ×2 | CRV1 | eloundou | 86.0 | 94.0 | 92.0 | 96.0 |
| one_active | ×2 | CRV3 | rps | 90.0 | 98.0 | 90.0 | 96.0 |
| one_active | ×2 | CRV3 | eloundou | 84.0 | 96.0 | 94.0 | 96.0 |
| opposite_signs | ×1 | CRV1 | rps | 84.0 | 98.0 | 90.0 | 98.0 |
| opposite_signs | ×1 | CRV1 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| opposite_signs | ×1 | CRV3 | rps | 92.0 | 98.0 | 90.0 | 100.0 |
| opposite_signs | ×1 | CRV3 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| opposite_signs | ×2 | CRV1 | rps | 86.0 | 98.0 | 84.0 | 94.0 |
| opposite_signs | ×2 | CRV1 | eloundou | 86.0 | 94.0 | 92.0 | 96.0 |
| opposite_signs | ×2 | CRV3 | rps | 90.0 | 98.0 | 90.0 | 96.0 |
| opposite_signs | ×2 | CRV3 | eloundou | 84.0 | 96.0 | 94.0 | 96.0 |
| curvature_up | ×1 | CRV1 | rps | — | 98.0 | — | 96.0 |
| curvature_up | ×1 | CRV1 | eloundou | — | 98.0 | — | 90.0 |
| curvature_up | ×1 | CRV3 | rps | — | 98.0 | — | 98.0 |
| curvature_up | ×1 | CRV3 | eloundou | — | 98.0 | — | 92.0 |
| curvature_up | ×2 | CRV1 | rps | — | 98.0 | — | 98.0 |
| curvature_up | ×2 | CRV1 | eloundou | — | 94.0 | — | 92.0 |
| curvature_up | ×2 | CRV3 | rps | — | 98.0 | — | 98.0 |
| curvature_up | ×2 | CRV3 | eloundou | — | 94.0 | — | 94.0 |
| curvature_down | ×1 | CRV1 | rps | — | 98.0 | — | 92.0 |
| curvature_down | ×1 | CRV1 | eloundou | — | 98.0 | — | 94.0 |
| curvature_down | ×1 | CRV3 | rps | — | 98.0 | — | 92.0 |
| curvature_down | ×1 | CRV3 | eloundou | — | 98.0 | — | 94.0 |
| curvature_down | ×2 | CRV1 | rps | — | 96.0 | — | 92.0 |
| curvature_down | ×2 | CRV1 | eloundou | — | 96.0 | — | 96.0 |
| curvature_down | ×2 | CRV3 | rps | — | 96.0 | — | 94.0 |
| curvature_down | ×2 | CRV3 | eloundou | — | 96.0 | — | 96.0 |
| pace | ×1 | CRV1 | rps | 84.0 | 98.0 | 90.0 | 98.0 |
| pace | ×1 | CRV1 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| pace | ×1 | CRV3 | rps | 92.0 | 98.0 | 90.0 | 100.0 |
| pace | ×1 | CRV3 | eloundou | 88.0 | 100.0 | 90.0 | 96.0 |
| pace | ×2 | CRV1 | rps | 86.0 | 98.0 | 84.0 | 94.0 |
| pace | ×2 | CRV1 | eloundou | 86.0 | 94.0 | 92.0 | 96.0 |
| pace | ×2 | CRV3 | rps | 90.0 | 98.0 | 90.0 | 96.0 |
| pace | ×2 | CRV3 | eloundou | 84.0 | 96.0 | 94.0 | 96.0 |

## 80%-power detectable effects (%, primary, no gate; replaces prereg Table 2 approximations)

| Step | M | Exposure | CRV1 ×1 | CRV1 ×2 | CRV3 ×1 | CRV3 ×2 |
|---|---|---|---|---|---|---|
| step1 | 0.0 M̄ | rps | 88.6 | 283.0 | 125.2 | 414.9 |
| step1 | 0.0 M̄ | eloundou | 37.6 | 68.2 | 45.8 | 77.1 |
| step1 | 0.5 M̄ | rps | 67.2 | 124.5 | 89.7 | 189.6 |
| step1 | 0.5 M̄ | eloundou | 54.2 | 114.4 | 66.2 | 131.9 |
| step2 | 0.0 M̄ | rps | 21.6 | 44.0 | 24.9 | 56.7 |
| step2 | 0.0 M̄ | eloundou | 24.1 | 40.7 | 28.5 | 52.3 |
| step2 | 0.5 M̄ | rps | 27.2 | 44.4 | 34.2 | 58.8 |
| step2 | 0.5 M̄ | eloundou | 31.8 | 47.3 | 37.5 | 57.5 |

## Realism: simulated SD of the estimator vs the frozen JSON's archived sector-bootstrap SD (log points)

| Exposure | Step | M | Frozen SD (sector) | Sim SD ×0 | Sim SD ×1 | Sim SD ×2 | Mean CRV1 SE ×1 | Mean CRV3 SE ×1 |
|---|---|---|---|---|---|---|---|---|
| rps | step1 | 0.0 | 0.0255 | 0.0428 | 0.1877 | 0.3637 | 0.1175 | 0.1864 |
| rps | step1 | 0.5 | 0.0644 | 0.0822 | 0.1136 | 0.1686 | 0.0720 | 0.1107 |
| rps | step2 | 0.0 | 0.0188 | 0.0388 | 0.0627 | 0.0993 | 0.0380 | 0.0579 |
| rps | step2 | 0.5 | 0.0218 | 0.0464 | 0.0663 | 0.0962 | 0.0394 | 0.0608 |
| eloundou | step1 | 0.0 | 0.0168 | 0.0486 | 0.0877 | 0.1542 | 0.0614 | 0.0807 |
| eloundou | step1 | 0.5 | 0.0445 | 0.0642 | 0.0967 | 0.1600 | 0.0797 | 0.1066 |
| eloundou | step2 | 0.0 | 0.0146 | 0.0457 | 0.0601 | 0.0832 | 0.0411 | 0.0532 |
| eloundou | step2 | 0.5 | 0.0199 | 0.0517 | 0.0680 | 0.0919 | 0.0460 | 0.0602 |

