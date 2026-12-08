# P18b look-2 size simulation (2000 panels, B = 999 per panel)

look-2 pre-registration v3 validation: size/coverage/power simulation (archived 2015-25 data only). Weights SHA-256 3140e7f7…; sector × year shock SD (×1) 3.87 log points; 151 industries (144 in the companion), 12 sectors. Rates in %, Clopper–Pearson 95% intervals. Shock ×0 is a diagnostic (industry residuals only), not part of the size rule. Runtime 4.6 min.

Reference checks (archived 2015–25): max |Δβ| 1.5e-14; CRV1 SE rel. diff 2.8e-13; bootstrap-t draws vs look-1 code 2.4e-11; CRV3 vs brute-force leave-one-sector-out 3.8e-13; path shift vs rebuilt panels 4.4e-12.

## Size rule (pre-registered)

| Studentization | Max familywise false-label rate | Where | ≤ 7.5%? |
|---|---|---|---|
| CRV1 | 12.5 [11.1, 14.0] | global_null, shock x2 | no |
| CRV3 | 10.8 [9.5, 12.2] | global_null, shock x1 | no |

**Outcome: none: look 2 descriptive, no labels or verdicts.**

## Familywise false labels and false verdicts

| Configuration | Shock | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |
|---|---|---|---|---|---|
| global_null | ×1 | 12.3 [10.9, 13.8] | 12.2 [10.8, 13.8] | 10.8 [9.5, 12.2] | 10.8 [9.5, 12.2] |
| global_null | ×2 | 12.5 [11.1, 14.0] | 12.5 [11.1, 14.0] | 10.4 [9.1, 11.8] | 10.3 [9.0, 11.8] |
| global_null | ×0 | 14.4 [12.9, 16.1] | 14.4 [12.9, 16.1] | 14.6 [13.1, 16.3] | 14.6 [13.1, 16.3] |
| persistence | ×1 | 3.5 [2.7, 4.4] | 1.8 [1.2, 2.4] | 2.5 [1.8, 3.2] | 1.2 [0.8, 1.8] |
| persistence | ×2 | 4.4 [3.5, 5.4] | 3.5 [2.7, 4.3] | 3.2 [2.5, 4.1] | 2.4 [1.8, 3.2] |
| persistence | ×0 | 6.7 [5.6, 7.9] | 1.8 [1.2, 2.4] | 6.6 [5.5, 7.7] | 1.8 [1.2, 2.4] |
| one_active | ×1 | 7.0 [5.9, 8.2] | 6.0 [5.0, 7.1] | 5.5 [4.5, 6.5] | 4.8 [3.9, 5.8] |
| one_active | ×2 | 6.9 [5.8, 8.1] | 6.5 [5.5, 7.7] | 5.3 [4.4, 6.4] | 5.1 [4.1, 6.1] |
| one_active | ×0 | 11.3 [9.9, 12.8] | 9.8 [8.6, 11.2] | 10.9 [9.6, 12.4] | 9.4 [8.2, 10.8] |
| opposite_signs | ×1 | 2.9 [2.2, 3.7] | 2.1 [1.6, 2.9] | 2.4 [1.7, 3.1] | 1.7 [1.1, 2.3] |
| opposite_signs | ×2 | 3.7 [2.9, 4.6] | 3.5 [2.7, 4.3] | 2.9 [2.2, 3.7] | 2.5 [1.9, 3.3] |
| opposite_signs | ×0 | 2.0 [1.4, 2.7] | 0.6 [0.3, 1.0] | 2.1 [1.6, 2.9] | 0.8 [0.4, 1.2] |
| curvature_up | ×1 | 2.1 [1.5, 2.8] | 0.5 [0.3, 1.0] | 1.2 [0.8, 1.8] | 0.1 [0.0, 0.4] |
| curvature_up | ×2 | 1.3 [0.9, 1.9] | 0.3 [0.1, 0.7] | 1.3 [0.9, 1.9] | 0.2 [0.1, 0.5] |
| curvature_up | ×0 | 7.5 [6.4, 8.7] | 0.8 [0.4, 1.2] | 7.6 [6.5, 8.9] | 0.7 [0.4, 1.2] |
| curvature_down | ×1 | 1.1 [0.7, 1.6] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.1 [0.0, 0.3] |
| curvature_down | ×2 | 0.8 [0.5, 1.3] | 0.1 [0.0, 0.3] | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] |
| curvature_down | ×0 | 6.0 [5.0, 7.1] | 0.0 [0.0, 0.2] | 5.9 [5.0, 7.1] | 0.0 [0.0, 0.2] |
| pace (not in rule) | ×1 | 1.1 [0.7, 1.6] | 0.9 [0.5, 1.4] | 0.7 [0.3, 1.1] | 0.6 [0.3, 1.0] |
| pace (not in rule) | ×2 | 2.3 [1.7, 3.1] | 2.2 [1.6, 2.9] | 1.9 [1.3, 2.6] | 1.8 [1.3, 2.5] |
| pace (not in rule) | ×0 | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.1 [0.0, 0.4] |
| global_null|joint_dgp (not in rule) | ×1 | 12.3 [10.9, 13.8] | 12.2 [10.8, 13.8] | 10.8 [9.5, 12.2] | 10.8 [9.5, 12.2] |
| global_null|joint_dgp (not in rule) | ×2 | 12.5 [11.1, 14.0] | 12.5 [11.1, 14.0] | 10.4 [9.1, 11.8] | 10.3 [9.0, 11.8] |
| global_null|joint_dgp (not in rule) | ×0 | 14.4 [12.9, 16.1] | 14.4 [12.9, 16.1] | 14.6 [13.1, 16.3] | 14.6 [13.1, 16.3] |
| persistence|joint_dgp (not in rule) | ×1 | 4.0 [3.1, 4.9] | 1.4 [0.9, 2.0] | 3.2 [2.5, 4.1] | 0.9 [0.6, 1.5] |
| persistence|joint_dgp (not in rule) | ×2 | 3.9 [3.1, 4.8] | 2.3 [1.7, 3.1] | 2.9 [2.3, 3.8] | 1.6 [1.1, 2.3] |
| persistence|joint_dgp (not in rule) | ×0 | 8.5 [7.3, 9.8] | 1.8 [1.2, 2.4] | 8.0 [6.8, 9.3] | 1.5 [1.0, 2.1] |
| one_active|joint_dgp (not in rule) | ×1 | 9.3 [8.1, 10.7] | 9.0 [7.8, 10.4] | 7.1 [6.1, 8.4] | 7.0 [5.9, 8.2] |
| one_active|joint_dgp (not in rule) | ×2 | 7.3 [6.2, 8.6] | 7.1 [6.0, 8.3] | 6.2 [5.1, 7.3] | 6.0 [5.0, 7.1] |
| one_active|joint_dgp (not in rule) | ×0 | 41.2 [39.1, 43.4] | 41.2 [39.1, 43.4] | 36.6 [34.5, 38.8] | 36.6 [34.5, 38.8] |
| opposite_signs|joint_dgp (not in rule) | ×1 | 4.2 [3.4, 5.2] | 4.0 [3.1, 4.9] | 3.8 [3.0, 4.7] | 3.4 [2.6, 4.3] |
| opposite_signs|joint_dgp (not in rule) | ×2 | 5.3 [4.4, 6.4] | 5.2 [4.3, 6.3] | 4.0 [3.2, 5.0] | 3.8 [3.0, 4.7] |
| opposite_signs|joint_dgp (not in rule) | ×0 | 4.2 [3.4, 5.2] | 3.6 [2.8, 4.5] | 4.1 [3.3, 5.1] | 3.5 [2.7, 4.3] |
| curvature_up|joint_dgp (not in rule) | ×1 | 5.9 [5.0, 7.1] | 1.2 [0.8, 1.8] | 4.9 [4.0, 5.9] | 0.7 [0.4, 1.2] |
| curvature_up|joint_dgp (not in rule) | ×2 | 2.6 [2.0, 3.5] | 0.9 [0.5, 1.4] | 2.3 [1.7, 3.1] | 0.3 [0.1, 0.7] |
| curvature_up|joint_dgp (not in rule) | ×0 | 16.7 [15.1, 18.4] | 1.9 [1.3, 2.6] | 15.4 [13.9, 17.1] | 2.4 [1.7, 3.1] |
| curvature_down|joint_dgp (not in rule) | ×1 | 3.7 [2.9, 4.6] | 0.0 [0.0, 0.2] | 2.9 [2.2, 3.7] | 0.0 [0.0, 0.2] |
| curvature_down|joint_dgp (not in rule) | ×2 | 1.7 [1.2, 2.4] | 0.1 [0.0, 0.3] | 1.2 [0.8, 1.8] | 0.0 [0.0, 0.2] |
| curvature_down|joint_dgp (not in rule) | ×0 | 13.9 [12.4, 15.5] | 0.0 [0.0, 0.2] | 13.3 [11.8, 14.9] | 0.0 [0.0, 0.2] |
| pace|joint_dgp (not in rule) | ×1 | 0.4 [0.1, 0.7] | 0.2 [0.1, 0.5] | 0.4 [0.2, 0.8] | 0.1 [0.0, 0.4] |
| pace|joint_dgp (not in rule) | ×2 | 1.4 [0.9, 2.0] | 1.2 [0.8, 1.8] | 1.2 [0.8, 1.8] | 1.0 [0.6, 1.5] |
| pace|joint_dgp (not in rule) | ×0 | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] |

Curvature cases count only labels and verdicts that rely on 0.5 M̄ (robust ones).

## Per exposure: false labels by step, and conditional power (shock ×1 and ×2)

| Configuration | Shock | Stud. | Exposure | False step 1 | False step 2 | Step 2 opened | Positive once opened | False verdict |
|---|---|---|---|---|---|---|---|---|
| global_null | ×1 | CRV1 | rps | 7.0 | 0.5 | 3.3 [2.6, 4.2] | 15.2 [7.5, 26.1] (n = 66) | 6.9 |
| global_null | ×1 | CRV1 | eloundou | 5.7 | 0.5 | 3.1 [2.4, 4.0] | 17.7 [9.2, 29.5] (n = 62) | 5.6 |
| global_null | ×1 | CRV3 | rps | 5.5 | 0.2 | 2.9 [2.2, 3.7] | 7.0 [1.9, 17.0] (n = 57) | 5.5 |
| global_null | ×1 | CRV3 | eloundou | 5.4 | 0.4 | 3.0 [2.3, 3.8] | 11.7 [4.8, 22.6] (n = 60) | 5.4 |
| global_null | ×2 | CRV1 | rps | 6.8 | 0.5 | 3.3 [2.6, 4.2] | 15.2 [7.5, 26.1] (n = 66) | 6.8 |
| global_null | ×2 | CRV1 | eloundou | 5.9 | 0.4 | 3.2 [2.5, 4.1] | 13.8 [6.5, 24.7] (n = 65) | 5.9 |
| global_null | ×2 | CRV3 | rps | 5.2 | 0.2 | 2.5 [1.9, 3.3] | 7.8 [2.2, 18.9] (n = 51) | 5.1 |
| global_null | ×2 | CRV3 | eloundou | 5.2 | 0.3 | 2.9 [2.2, 3.7] | 10.5 [4.0, 21.5] (n = 57) | 5.2 |
| persistence | ×1 | CRV1 | rps | 1.0 | 1.2 | 8.7 [7.5, 10.0] | 12.1 [7.6, 17.9] (n = 174) | 1.1 |
| persistence | ×1 | CRV1 | eloundou | 0.3 | 1.1 | 10.9 [9.6, 12.4] | 9.6 [6.0, 14.3] (n = 219) | 0.6 |
| persistence | ×1 | CRV3 | rps | 0.7 | 0.8 | 6.5 [5.4, 7.6] | 10.9 [6.1, 17.5] (n = 129) | 0.9 |
| persistence | ×1 | CRV3 | eloundou | 0.2 | 0.8 | 9.0 [7.8, 10.4] | 8.8 [5.1, 14.0] (n = 181) | 0.4 |
| persistence | ×2 | CRV1 | rps | 2.0 | 0.8 | 5.4 [4.5, 6.5] | 13.0 [7.3, 20.8] (n = 108) | 2.1 |
| persistence | ×2 | CRV1 | eloundou | 0.9 | 0.7 | 7.1 [6.1, 8.4] | 9.1 [4.9, 15.0] (n = 143) | 1.3 |
| persistence | ×2 | CRV3 | rps | 1.6 | 0.4 | 4.7 [3.8, 5.7] | 7.5 [3.1, 14.9] (n = 93) | 1.6 |
| persistence | ×2 | CRV3 | eloundou | 0.7 | 0.5 | 6.3 [5.3, 7.5] | 8.7 [4.4, 15.1] (n = 126) | 0.9 |
| one_active | ×1 | CRV1 | rps | 7.0 | 0.5 | 3.3 [2.6, 4.2] | 15.2 [7.5, 26.1] (n = 66) | 6.0 |
| one_active | ×1 | CRV1 | eloundou | 0.0 | 0.0 | 32.6 [30.5, 34.7] | 39.1 [35.3, 43.0] (n = 652) | 0.0 |
| one_active | ×1 | CRV3 | rps | 5.5 | 0.2 | 2.9 [2.2, 3.7] | 7.0 [1.9, 17.0] (n = 57) | 4.8 |
| one_active | ×1 | CRV3 | eloundou | 0.0 | 0.0 | 28.5 [26.5, 30.5] | 35.4 [31.5, 39.5] (n = 570) | 0.0 |
| one_active | ×2 | CRV1 | rps | 6.8 | 0.5 | 3.3 [2.6, 4.2] | 15.2 [7.5, 26.1] (n = 66) | 6.3 |
| one_active | ×2 | CRV1 | eloundou | 0.1 | 0.0 | 15.2 [13.7, 16.9] | 29.8 [24.8, 35.3] (n = 305) | 0.1 |
| one_active | ×2 | CRV3 | rps | 5.2 | 0.2 | 2.5 [1.9, 3.3] | 7.8 [2.2, 18.9] (n = 51) | 4.9 |
| one_active | ×2 | CRV3 | eloundou | 0.1 | 0.0 | 13.2 [11.7, 14.7] | 24.7 [19.6, 30.4] (n = 263) | 0.1 |
| opposite_signs | ×1 | CRV1 | rps | 1.6 | 0.2 | 1.6 [1.1, 2.2] | 16.1 [5.5, 33.7] (n = 31) | 1.6 |
| opposite_signs | ×1 | CRV1 | eloundou | 0.3 | 1.1 | 10.9 [9.6, 12.4] | 9.6 [6.0, 14.3] (n = 219) | 0.6 |
| opposite_signs | ×1 | CRV3 | rps | 1.3 | 0.1 | 1.3 [0.9, 1.9] | 3.8 [0.1, 19.6] (n = 26) | 1.3 |
| opposite_signs | ×1 | CRV3 | eloundou | 0.2 | 0.8 | 9.0 [7.8, 10.4] | 8.8 [5.1, 14.0] (n = 181) | 0.4 |
| opposite_signs | ×2 | CRV1 | rps | 2.1 | 0.3 | 2.1 [1.5, 2.8] | 14.3 [5.4, 28.5] (n = 42) | 2.1 |
| opposite_signs | ×2 | CRV1 | eloundou | 0.9 | 0.7 | 7.1 [6.1, 8.4] | 9.1 [4.9, 15.0] (n = 143) | 1.4 |
| opposite_signs | ×2 | CRV3 | rps | 1.6 | 0.1 | 1.6 [1.1, 2.3] | 6.2 [0.8, 20.8] (n = 32) | 1.6 |
| opposite_signs | ×2 | CRV3 | eloundou | 0.7 | 0.5 | 6.3 [5.3, 7.5] | 8.7 [4.4, 15.1] (n = 126) | 0.9 |
| curvature_up | ×1 | CRV1 | rps | 0.4 | 0.4 | 9.0 [7.8, 10.3] | 30.0 [23.4, 37.3] (n = 180) | 0.1 |
| curvature_up | ×1 | CRV1 | eloundou | 1.0 | 0.4 | 7.7 [6.6, 9.0] | 18.2 [12.4, 25.2] (n = 154) | 0.4 |
| curvature_up | ×1 | CRV3 | rps | 0.3 | 0.2 | 6.7 [5.6, 7.8] | 28.6 [21.1, 37.0] (n = 133) | 0.0 |
| curvature_up | ×1 | CRV3 | eloundou | 0.4 | 0.4 | 7.2 [6.1, 8.4] | 18.1 [12.1, 25.3] (n = 144) | 0.1 |
| curvature_up | ×2 | CRV1 | rps | 0.2 | 0.1 | 5.5 [4.6, 6.6] | 24.3 [16.7, 33.4] (n = 111) | 0.0 |
| curvature_up | ×2 | CRV1 | eloundou | 0.8 | 0.3 | 6.0 [5.0, 7.1] | 13.3 [7.8, 20.7] (n = 120) | 0.3 |
| curvature_up | ×2 | CRV3 | rps | 0.2 | 0.1 | 5.0 [4.1, 6.0] | 22.0 [14.3, 31.4] (n = 100) | 0.0 |
| curvature_up | ×2 | CRV3 | eloundou | 0.7 | 0.3 | 5.4 [4.5, 6.5] | 14.8 [8.7, 22.9] (n = 108) | 0.2 |
| curvature_down | ×1 | CRV1 | rps | 0.5 | 0.0 | 1.0 [0.6, 1.5] | 0.0 [0.0, 16.8] (n = 20) | 0.0 |
| curvature_down | ×1 | CRV1 | eloundou | 0.5 | 0.1 | 1.0 [0.6, 1.5] | 15.0 [3.2, 37.9] (n = 20) | 0.0 |
| curvature_down | ×1 | CRV3 | rps | 0.4 | 0.0 | 0.8 [0.5, 1.3] | 0.0 [0.0, 20.6] (n = 16) | 0.0 |
| curvature_down | ×1 | CRV3 | eloundou | 0.4 | 0.0 | 0.9 [0.6, 1.5] | 5.3 [0.1, 26.0] (n = 19) | 0.1 |
| curvature_down | ×2 | CRV1 | rps | 0.2 | 0.0 | 1.6 [1.1, 2.2] | 3.2 [0.1, 16.7] (n = 31) | 0.0 |
| curvature_down | ×2 | CRV1 | eloundou | 0.5 | 0.1 | 1.6 [1.1, 2.3] | 18.8 [7.2, 36.4] (n = 32) | 0.1 |
| curvature_down | ×2 | CRV3 | rps | 0.1 | 0.0 | 1.4 [0.9, 2.0] | 0.0 [0.0, 12.8] (n = 27) | 0.0 |
| curvature_down | ×2 | CRV3 | eloundou | 0.4 | 0.1 | 1.5 [1.0, 2.1] | 10.0 [2.1, 26.5] (n = 30) | 0.0 |
| pace | ×1 | CRV1 | rps | 0.9 | 0.0 | 10.4 [9.1, 11.8] | 23.1 [17.5, 29.4] (n = 208) | 0.8 |
| pace | ×1 | CRV1 | eloundou | 0.2 | 0.0 | 14.3 [12.8, 16.0] | 15.0 [11.1, 19.6] (n = 287) | 0.1 |
| pace | ×1 | CRV3 | rps | 0.5 | 0.0 | 8.0 [6.8, 9.3] | 20.0 [14.1, 27.0] (n = 160) | 0.5 |
| pace | ×1 | CRV3 | eloundou | 0.1 | 0.0 | 12.2 [10.7, 13.7] | 15.6 [11.3, 20.8] (n = 243) | 0.1 |
| pace | ×2 | CRV1 | rps | 1.6 | 0.0 | 6.2 [5.2, 7.4] | 20.0 [13.4, 28.1] (n = 125) | 1.6 |
| pace | ×2 | CRV1 | eloundou | 0.7 | 0.0 | 8.0 [6.8, 9.2] | 11.3 [6.8, 17.3] (n = 159) | 0.7 |
| pace | ×2 | CRV3 | rps | 1.4 | 0.0 | 5.4 [4.5, 6.5] | 17.6 [10.9, 26.1] (n = 108) | 1.4 |
| pace | ×2 | CRV3 | eloundou | 0.5 | 0.0 | 7.4 [6.3, 8.6] | 11.5 [6.8, 17.8] (n = 148) | 0.5 |

## Coverage of the 97.5% intervals (primary; paths satisfying each M)

| Configuration | Shock | Stud. | Exposure | step1 M0 | step1 0.5M̄ | step2 M0 | step2 0.5M̄ |
|---|---|---|---|---|---|---|---|
| global_null | ×1 | CRV1 | rps | 93.0 | 99.2 | 89.8 | 97.8 |
| global_null | ×1 | CRV1 | eloundou | 94.3 | 99.2 | 93.8 | 97.2 |
| global_null | ×1 | CRV3 | rps | 94.5 | 99.2 | 91.2 | 97.7 |
| global_null | ×1 | CRV3 | eloundou | 94.6 | 99.2 | 94.5 | 97.3 |
| global_null | ×2 | CRV1 | rps | 93.2 | 98.4 | 91.0 | 96.8 |
| global_null | ×2 | CRV1 | eloundou | 94.2 | 96.9 | 93.3 | 96.1 |
| global_null | ×2 | CRV3 | rps | 94.8 | 98.6 | 92.8 | 97.5 |
| global_null | ×2 | CRV3 | eloundou | 94.8 | 97.2 | 94.2 | 96.6 |
| persistence | ×1 | CRV1 | rps | 93.0 | 99.2 | 89.8 | 97.8 |
| persistence | ×1 | CRV1 | eloundou | 94.3 | 99.2 | 93.8 | 97.2 |
| persistence | ×1 | CRV3 | rps | 94.5 | 99.2 | 91.2 | 97.7 |
| persistence | ×1 | CRV3 | eloundou | 94.6 | 99.2 | 94.5 | 97.3 |
| persistence | ×2 | CRV1 | rps | 93.2 | 98.4 | 91.0 | 96.8 |
| persistence | ×2 | CRV1 | eloundou | 94.2 | 96.9 | 93.3 | 96.1 |
| persistence | ×2 | CRV3 | rps | 94.8 | 98.6 | 92.8 | 97.5 |
| persistence | ×2 | CRV3 | eloundou | 94.8 | 97.2 | 94.2 | 96.6 |
| one_active | ×1 | CRV1 | rps | 93.0 | 99.2 | 89.8 | 97.8 |
| one_active | ×1 | CRV1 | eloundou | 94.3 | 99.2 | 93.8 | 97.2 |
| one_active | ×1 | CRV3 | rps | 94.5 | 99.2 | 91.2 | 97.7 |
| one_active | ×1 | CRV3 | eloundou | 94.6 | 99.2 | 94.5 | 97.3 |
| one_active | ×2 | CRV1 | rps | 93.2 | 98.4 | 91.0 | 96.8 |
| one_active | ×2 | CRV1 | eloundou | 94.2 | 96.9 | 93.3 | 96.1 |
| one_active | ×2 | CRV3 | rps | 94.8 | 98.6 | 92.8 | 97.5 |
| one_active | ×2 | CRV3 | eloundou | 94.8 | 97.2 | 94.2 | 96.6 |
| opposite_signs | ×1 | CRV1 | rps | 93.0 | 99.2 | 89.8 | 97.8 |
| opposite_signs | ×1 | CRV1 | eloundou | 94.3 | 99.2 | 93.8 | 97.2 |
| opposite_signs | ×1 | CRV3 | rps | 94.5 | 99.2 | 91.2 | 97.7 |
| opposite_signs | ×1 | CRV3 | eloundou | 94.6 | 99.2 | 94.5 | 97.3 |
| opposite_signs | ×2 | CRV1 | rps | 93.2 | 98.4 | 91.0 | 96.8 |
| opposite_signs | ×2 | CRV1 | eloundou | 94.2 | 96.9 | 93.3 | 96.1 |
| opposite_signs | ×2 | CRV3 | rps | 94.8 | 98.6 | 92.8 | 97.5 |
| opposite_signs | ×2 | CRV3 | eloundou | 94.8 | 97.2 | 94.2 | 96.6 |
| curvature_up | ×1 | CRV1 | rps | — | 97.0 | — | 95.7 |
| curvature_up | ×1 | CRV1 | eloundou | — | 97.9 | — | 96.4 |
| curvature_up | ×1 | CRV3 | rps | — | 97.0 | — | 96.2 |
| curvature_up | ×1 | CRV3 | eloundou | — | 98.5 | — | 96.7 |
| curvature_up | ×2 | CRV1 | rps | — | 97.0 | — | 95.5 |
| curvature_up | ×2 | CRV1 | eloundou | — | 96.8 | — | 95.8 |
| curvature_up | ×2 | CRV3 | rps | — | 97.0 | — | 96.0 |
| curvature_up | ×2 | CRV3 | eloundou | — | 97.1 | — | 96.2 |
| curvature_down | ×1 | CRV1 | rps | — | 95.7 | — | 94.8 |
| curvature_down | ×1 | CRV1 | eloundou | — | 98.2 | — | 96.3 |
| curvature_down | ×1 | CRV3 | rps | — | 96.0 | — | 95.6 |
| curvature_down | ×1 | CRV3 | eloundou | — | 98.4 | — | 96.8 |
| curvature_down | ×2 | CRV1 | rps | — | 96.0 | — | 94.8 |
| curvature_down | ×2 | CRV1 | eloundou | — | 96.6 | — | 96.0 |
| curvature_down | ×2 | CRV3 | rps | — | 96.5 | — | 95.5 |
| curvature_down | ×2 | CRV3 | eloundou | — | 97.2 | — | 96.6 |
| pace | ×1 | CRV1 | rps | 93.0 | 99.2 | 89.8 | 97.8 |
| pace | ×1 | CRV1 | eloundou | 94.3 | 99.2 | 93.8 | 97.2 |
| pace | ×1 | CRV3 | rps | 94.5 | 99.2 | 91.2 | 97.7 |
| pace | ×1 | CRV3 | eloundou | 94.6 | 99.2 | 94.5 | 97.3 |
| pace | ×2 | CRV1 | rps | 93.2 | 98.4 | 91.0 | 96.8 |
| pace | ×2 | CRV1 | eloundou | 94.2 | 96.9 | 93.3 | 96.1 |
| pace | ×2 | CRV3 | rps | 94.8 | 98.6 | 92.8 | 97.5 |
| pace | ×2 | CRV3 | eloundou | 94.8 | 97.2 | 94.2 | 96.6 |

## 80%-power detectable effects (%, primary, no gate; replaces prereg Table 2 approximations)

| Step | M | Exposure | CRV1 ×1 | CRV1 ×2 | CRV3 ×1 | CRV3 ×2 |
|---|---|---|---|---|---|---|
| step1 | 0.0 M̄ | rps | 129.7 | 418.5 | 177.0 | 689.5 |
| step1 | 0.0 M̄ | eloundou | 36.1 | 79.7 | 42.4 | 94.1 |
| step1 | 0.5 M̄ | rps | 63.4 | 106.8 | 82.1 | 142.4 |
| step1 | 0.5 M̄ | eloundou | 59.5 | 138.6 | 71.3 | 161.1 |
| step2 | 0.0 M̄ | rps | 23.1 | 44.6 | 30.7 | 59.3 |
| step2 | 0.0 M̄ | eloundou | 21.8 | 38.6 | 25.5 | 44.9 |
| step2 | 0.5 M̄ | rps | 26.5 | 42.0 | 32.9 | 53.8 |
| step2 | 0.5 M̄ | eloundou | 25.5 | 41.0 | 29.7 | 47.5 |

## Realism: simulated SD of the estimator vs the frozen JSON's archived sector-bootstrap SD (log points)

| Exposure | Step | M | Frozen SD (sector) | Sim SD ×0 | Sim SD ×1 | Sim SD ×2 | Mean CRV1 SE ×1 | Mean CRV3 SE ×1 |
|---|---|---|---|---|---|---|---|---|
| rps | step1 | 0.0 | 0.0255 | 0.0413 | 0.1882 | 0.3713 | 0.1288 | 0.2078 |
| rps | step1 | 0.5 | 0.0644 | 0.0736 | 0.1020 | 0.1578 | 0.0714 | 0.1099 |
| rps | step2 | 0.0 | 0.0188 | 0.0362 | 0.0540 | 0.0891 | 0.0386 | 0.0596 |
| rps | step2 | 0.5 | 0.0218 | 0.0420 | 0.0544 | 0.0809 | 0.0384 | 0.0590 |
| eloundou | step1 | 0.0 | 0.0168 | 0.0454 | 0.0746 | 0.1278 | 0.0600 | 0.0795 |
| eloundou | step1 | 0.5 | 0.0445 | 0.0585 | 0.1005 | 0.1765 | 0.0797 | 0.1079 |
| eloundou | step2 | 0.0 | 0.0146 | 0.0387 | 0.0508 | 0.0767 | 0.0400 | 0.0525 |
| eloundou | step2 | 0.5 | 0.0199 | 0.0435 | 0.0541 | 0.0787 | 0.0433 | 0.0569 |

