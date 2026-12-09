# P18b look-2 validation: restricted wild cluster bootstrap (2000 panels, B = 999)

look-2 validation of the restricted wild cluster bootstrap (test inversion), archived 2015-25 data only. Weights SHA-256 3140e7f7c4f45f6702fe42fa4c0b2c2f40a37c79bd8ee6ca48387d80f4d0d4ec. Code SHA-256 17d6c57f4091dd44…. Sector × year shock SD (×1) 3.87 log points. Rates in %, Clopper–Pearson 95% intervals. Runtime main seed 15.4 min.

Reference checks: cross-section vs panel estimate 2.4e-13, CRV1 SE 1.9e-12, CRV3 SE 4.6e-12 (relative); restricted bootstrap t, cross-section vs brute-force panel 5.3e-11 (CRV1), 1.0e-10 (CRV3); exact shift-interval maximum vs a 4,001-point grid: never below the grid, at most 0.0007 above (grid step 0.0025); interval shift vs rebuilt panels 1.5e-14; inversion endpoint checks 0 failures of 64.

## Size rule (pre-registered; both seeds must pass)

| Studentization | Main seed max familywise false labels | Where | Confirmation seed max | Where | Passes |
|---|---|---|---|---|---|
| CRV1 | 6.9 [5.8, 8.0] | global_null, archived|rho0.8|m2 | 7.8 [6.6, 9.0] | global_null, archived|rho0.8|m1 | no |
| CRV3 | 6.9 [5.8, 8.1] | global_null, archived|rho0.8|m2 | 7.5 [6.4, 8.7] | global_null, archived|rho0.8|m1 | yes |

**Outcome: CRV3.**

## Familywise false labels / false verdicts (main seed)

| Configuration | Design | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |
|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | 6.5 [5.5, 7.7] | 6.5 [5.5, 7.7] | 6.2 [5.1, 7.3] | 6.2 [5.1, 7.3] |
| global_null | archived|rho0.8|m2 | 6.9 [5.8, 8.0] | 6.9 [5.8, 8.0] | 6.9 [5.8, 8.1] | 6.9 [5.8, 8.1] |
| global_null | weak|rho0|m1 | 5.8 [4.8, 6.9] | 5.8 [4.8, 6.9] | 5.8 [4.8, 6.9] | 5.8 [4.8, 6.9] |
| global_null | weak|rho0|m2 | 5.5 [4.5, 6.6] | 5.5 [4.5, 6.6] | 5.5 [4.5, 6.6] | 5.5 [4.5, 6.6] |
| persistence | archived|rho0.8|m1 | 2.1 [1.6, 2.9] | 0.2 [0.1, 0.6] | 2.1 [1.5, 2.8] | 0.1 [0.0, 0.4] |
| persistence | archived|rho0.8|m2 | 1.8 [1.3, 2.5] | 0.6 [0.3, 1.0] | 1.5 [1.0, 2.1] | 0.7 [0.3, 1.1] |
| persistence | weak|rho0|m1 | 1.1 [0.7, 1.6] | 0.3 [0.1, 0.7] | 1.1 [0.7, 1.7] | 0.4 [0.1, 0.7] |
| persistence | weak|rho0|m2 | 1.3 [0.9, 1.9] | 1.1 [0.7, 1.6] | 1.2 [0.8, 1.8] | 1.0 [0.6, 1.5] |
| one_active | archived|rho0.8|m1 | 2.4 [1.7, 3.1] | 2.2 [1.6, 2.9] | 1.9 [1.3, 2.6] | 1.7 [1.2, 2.4] |
| one_active | archived|rho0.8|m2 | 1.9 [1.3, 2.6] | 1.8 [1.3, 2.5] | 2.0 [1.4, 2.7] | 1.9 [1.3, 2.6] |
| one_active | weak|rho0|m1 | 1.7 [1.2, 2.4] | 1.6 [1.1, 2.2] | 1.8 [1.2, 2.4] | 1.6 [1.1, 2.3] |
| one_active | weak|rho0|m2 | 1.8 [1.2, 2.4] | 1.7 [1.2, 2.4] | 1.8 [1.3, 2.5] | 1.8 [1.3, 2.5] |
| opposite_signs | archived|rho0.8|m1 | 1.8 [1.2, 2.4] | 0.4 [0.1, 0.7] | 1.8 [1.3, 2.5] | 0.2 [0.1, 0.6] |
| opposite_signs | archived|rho0.8|m2 | 1.8 [1.3, 2.5] | 0.9 [0.5, 1.4] | 1.6 [1.1, 2.2] | 0.9 [0.5, 1.4] |
| opposite_signs | weak|rho0|m1 | 1.4 [0.9, 2.0] | 0.7 [0.3, 1.1] | 1.3 [0.9, 1.9] | 0.7 [0.3, 1.1] |
| opposite_signs | weak|rho0|m2 | 1.4 [0.9, 2.0] | 1.1 [0.7, 1.7] | 1.5 [1.0, 2.1] | 1.2 [0.8, 1.8] |
| curvature_up | archived|rho0.8|m1 | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_up | archived|rho0.8|m2 | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m1 | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m2 | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m1 | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m2 | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m1 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m2 | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| pace (not in rule) | archived|rho0.8|m1 | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| pace (not in rule) | archived|rho0.8|m2 | 0.4 [0.2, 0.8] | 0.4 [0.2, 0.8] | 0.2 [0.1, 0.6] | 0.2 [0.1, 0.6] |
| pace (not in rule) | weak|rho0|m1 | 0.3 [0.1, 0.7] | 0.3 [0.1, 0.7] | 0.2 [0.1, 0.6] | 0.2 [0.1, 0.6] |
| pace (not in rule) | weak|rho0|m2 | 0.7 [0.3, 1.1] | 0.7 [0.3, 1.1] | 0.7 [0.4, 1.2] | 0.7 [0.4, 1.2] |
| attain_step1_pos | archived|rho0.8|m1 | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] |
| attain_step1_pos | archived|rho0.8|m2 | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.7 [0.4, 1.2] | 0.0 [0.0, 0.2] |
| attain_step1_pos | weak|rho0|m1 | 1.1 [0.7, 1.6] | 0.1 [0.0, 0.3] | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.3] |
| attain_step1_pos | weak|rho0|m2 | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] | 0.6 [0.3, 1.0] | 0.0 [0.0, 0.2] |
| attain_step1_neg | archived|rho0.8|m1 | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| attain_step1_neg | archived|rho0.8|m2 | 0.5 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m1 | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m2 | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| attain_step2_pos | archived|rho0.8|m1 | 0.9 [0.6, 1.5] | 0.0 [0.0, 0.2] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |
| attain_step2_pos | archived|rho0.8|m2 | 0.9 [0.6, 1.5] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step2_pos | weak|rho0|m1 | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.4] | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.3] |
| attain_step2_pos | weak|rho0|m2 | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |
| attain_step2_neg | archived|rho0.8|m1 | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.3 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| attain_step2_neg | archived|rho0.8|m2 | 0.5 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m1 | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m2 | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |

Curvature and bound-attaining cases count only labels and verdicts that rely on 0.5 M̄.

## Familywise false labels / false verdicts (confirmation seed)

| Configuration | Design | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |
|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | 7.8 [6.6, 9.0] | 7.8 [6.6, 9.0] | 7.5 [6.4, 8.7] | 7.5 [6.4, 8.7] |
| global_null | archived|rho0.8|m2 | 6.8 [5.7, 7.9] | 6.8 [5.7, 7.9] | 6.5 [5.5, 7.7] | 6.5 [5.5, 7.7] |
| global_null | weak|rho0|m1 | 6.1 [5.1, 7.2] | 6.1 [5.1, 7.2] | 5.9 [4.9, 7.0] | 5.9 [4.9, 7.0] |
| global_null | weak|rho0|m2 | 6.2 [5.2, 7.3] | 6.2 [5.2, 7.3] | 5.7 [4.7, 6.8] | 5.7 [4.7, 6.8] |
| persistence | archived|rho0.8|m1 | 1.4 [0.9, 2.0] | 0.1 [0.0, 0.4] | 1.4 [0.9, 2.0] | 0.2 [0.1, 0.5] |
| persistence | archived|rho0.8|m2 | 2.1 [1.5, 2.8] | 0.9 [0.5, 1.4] | 1.5 [1.0, 2.1] | 0.6 [0.3, 1.0] |
| persistence | weak|rho0|m1 | 1.1 [0.7, 1.6] | 0.6 [0.3, 1.0] | 1.2 [0.8, 1.8] | 0.7 [0.3, 1.1] |
| persistence | weak|rho0|m2 | 1.6 [1.1, 2.3] | 1.2 [0.8, 1.8] | 1.7 [1.2, 2.4] | 1.1 [0.7, 1.7] |
| one_active | archived|rho0.8|m1 | 2.9 [2.2, 3.7] | 2.4 [1.7, 3.1] | 2.8 [2.1, 3.6] | 2.4 [1.8, 3.2] |
| one_active | archived|rho0.8|m2 | 2.5 [1.8, 3.2] | 2.1 [1.5, 2.8] | 2.3 [1.7, 3.1] | 2.1 [1.6, 2.9] |
| one_active | weak|rho0|m1 | 1.8 [1.2, 2.4] | 1.7 [1.1, 2.3] | 1.8 [1.3, 2.5] | 1.7 [1.2, 2.4] |
| one_active | weak|rho0|m2 | 1.9 [1.3, 2.6] | 1.8 [1.3, 2.5] | 1.9 [1.3, 2.6] | 1.8 [1.3, 2.5] |
| opposite_signs | archived|rho0.8|m1 | 1.4 [0.9, 2.0] | 0.3 [0.1, 0.7] | 1.3 [0.9, 1.9] | 0.4 [0.1, 0.7] |
| opposite_signs | archived|rho0.8|m2 | 1.8 [1.2, 2.4] | 0.8 [0.4, 1.2] | 1.2 [0.8, 1.8] | 0.7 [0.3, 1.1] |
| opposite_signs | weak|rho0|m1 | 1.1 [0.7, 1.7] | 0.7 [0.3, 1.1] | 1.1 [0.7, 1.7] | 0.7 [0.4, 1.2] |
| opposite_signs | weak|rho0|m2 | 1.7 [1.1, 2.3] | 1.4 [0.9, 2.0] | 1.8 [1.2, 2.4] | 1.3 [0.9, 1.9] |
| curvature_up | archived|rho0.8|m1 | 0.3 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.3 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| curvature_up | archived|rho0.8|m2 | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m1 | 0.3 [0.1, 0.7] | 0.1 [0.0, 0.3] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m2 | 0.2 [0.1, 0.5] | 0.1 [0.0, 0.3] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m1 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m2 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m1 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m2 | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] |
| pace (not in rule) | archived|rho0.8|m1 | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| pace (not in rule) | archived|rho0.8|m2 | 0.4 [0.1, 0.7] | 0.4 [0.1, 0.7] | 0.4 [0.1, 0.7] | 0.4 [0.1, 0.7] |
| pace (not in rule) | weak|rho0|m1 | 0.5 [0.3, 1.0] | 0.5 [0.2, 0.9] | 0.7 [0.3, 1.1] | 0.6 [0.3, 1.0] |
| pace (not in rule) | weak|rho0|m2 | 0.9 [0.6, 1.5] | 0.9 [0.6, 1.5] | 0.9 [0.5, 1.4] | 0.9 [0.5, 1.4] |
| attain_step1_pos | archived|rho0.8|m1 | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] |
| attain_step1_pos | archived|rho0.8|m2 | 1.1 [0.7, 1.6] | 0.1 [0.0, 0.3] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step1_pos | weak|rho0|m1 | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.3] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |
| attain_step1_pos | weak|rho0|m2 | 0.8 [0.4, 1.2] | 0.1 [0.0, 0.3] | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] |
| attain_step1_neg | archived|rho0.8|m1 | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| attain_step1_neg | archived|rho0.8|m2 | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m1 | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m2 | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| attain_step2_pos | archived|rho0.8|m1 | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.7 [0.3, 1.1] | 0.0 [0.0, 0.2] |
| attain_step2_pos | archived|rho0.8|m2 | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.3] | 1.1 [0.7, 1.6] | 0.0 [0.0, 0.2] |
| attain_step2_pos | weak|rho0|m1 | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.3] | 1.1 [0.7, 1.7] | 0.0 [0.0, 0.2] |
| attain_step2_pos | weak|rho0|m2 | 1.1 [0.7, 1.6] | 0.1 [0.0, 0.3] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |
| attain_step2_neg | archived|rho0.8|m1 | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| attain_step2_neg | archived|rho0.8|m2 | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m1 | 0.6 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m2 | 0.6 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.5 [0.3, 1.0] | 0.0 [0.0, 0.2] |

Curvature and bound-attaining cases count only labels and verdicts that rely on 0.5 M̄.

## Per exposure (main seed, CRV3): false signed labels by step, false verdicts, conditional power, correct verdict

| Configuration | Design | Exposure | False step 1 | False step 2 | False verdict | Step 2 opened | Positive once opened | Correct final verdict |
|---|---|---|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | rps | 1.9 [1.3, 2.6] | 0.1 [0.0, 0.4] | 1.9 [1.3, 2.6] | 1.1 [0.7, 1.6] | 9.5 [1.2, 30.4] (n = 21) | 98.1 [97.4, 98.7] |
| global_null | archived|rho0.8|m1 | eloundou | 4.4 [3.5, 5.4] | 0.4 [0.1, 0.7] | 4.4 [3.5, 5.4] | 1.8 [1.2, 2.4] | 20.0 [8.4, 36.9] (n = 35) | 95.6 [94.6, 96.5] |
| global_null | archived|rho0.8|m2 | rps | 1.9 [1.4, 2.7] | 0.1 [0.0, 0.3] | 1.9 [1.4, 2.7] | 1.1 [0.7, 1.7] | 4.5 [0.1, 22.8] (n = 22) | 98.0 [97.3, 98.6] |
| global_null | archived|rho0.8|m2 | eloundou | 5.0 [4.1, 6.0] | 0.2 [0.1, 0.6] | 5.0 [4.1, 6.0] | 2.2 [1.6, 2.9] | 11.4 [3.8, 24.6] (n = 44) | 95.0 [94.0, 95.9] |
| global_null | weak|rho0|m1 | rps | 1.8 [1.2, 2.4] | 0.0 [0.0, 0.2] | 1.8 [1.2, 2.4] | 0.9 [0.5, 1.4] | 0.0 [0.0, 19.5] (n = 17) | 98.2 [97.6, 98.8] |
| global_null | weak|rho0|m1 | eloundou | 4.0 [3.2, 5.0] | 0.3 [0.1, 0.7] | 4.0 [3.2, 5.0] | 2.3 [1.7, 3.1] | 13.0 [4.9, 26.3] (n = 46) | 96.0 [95.0, 96.8] |
| global_null | weak|rho0|m2 | rps | 1.8 [1.3, 2.5] | 0.0 [0.0, 0.2] | 1.8 [1.3, 2.5] | 1.0 [0.6, 1.5] | 0.0 [0.0, 16.8] (n = 20) | 98.2 [97.5, 98.7] |
| global_null | weak|rho0|m2 | eloundou | 3.7 [2.9, 4.6] | 0.1 [0.0, 0.4] | 3.7 [2.9, 4.6] | 1.8 [1.3, 2.5] | 8.1 [1.7, 21.9] (n = 37) | 96.3 [95.4, 97.1] |
| persistence | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 5.2 [4.3, 6.3] | 8.6 [4.0, 15.6] (n = 105) | 1.5 [1.0, 2.1] |
| persistence | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.4] | 1.6 [1.1, 2.2] | 0.1 [0.0, 0.4] | 13.4 [11.9, 15.0] | 11.2 [7.7, 15.6] (n = 268) | 0.9 [0.5, 1.4] |
| persistence | archived|rho0.8|m2 | rps | 0.2 [0.1, 0.6] | 0.1 [0.0, 0.4] | 0.2 [0.1, 0.6] | 2.6 [2.0, 3.5] | 5.7 [1.2, 15.7] (n = 53) | 0.6 [0.3, 1.0] |
| persistence | archived|rho0.8|m2 | eloundou | 0.4 [0.2, 0.8] | 0.7 [0.3, 1.1] | 0.4 [0.2, 0.8] | 7.2 [6.2, 8.5] | 9.0 [4.9, 14.8] (n = 145) | 0.5 [0.2, 0.9] |
| persistence | weak|rho0|m1 | rps | 0.2 [0.1, 0.5] | 0.1 [0.0, 0.4] | 0.2 [0.1, 0.5] | 2.1 [1.5, 2.8] | 4.9 [0.6, 16.5] (n = 41) | 0.6 [0.3, 1.0] |
| persistence | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.4] | 0.7 [0.3, 1.1] | 0.1 [0.0, 0.4] | 8.9 [7.7, 10.2] | 7.3 [3.9, 12.2] (n = 178) | 0.9 [0.5, 1.4] |
| persistence | weak|rho0|m2 | rps | 0.5 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.5 [0.3, 1.0] | 1.5 [1.0, 2.1] | 0.0 [0.0, 11.6] (n = 30) | 0.4 [0.1, 0.7] |
| persistence | weak|rho0|m2 | eloundou | 0.4 [0.2, 0.9] | 0.2 [0.1, 0.6] | 0.4 [0.2, 0.9] | 5.5 [4.6, 6.6] | 4.5 [1.5, 10.2] (n = 111) | 0.2 [0.1, 0.6] |
| one_active | archived|rho0.8|m1 | rps | 1.9 [1.3, 2.6] | 0.1 [0.0, 0.4] | 1.7 [1.2, 2.4] | 1.1 [0.7, 1.6] | 9.5 [1.2, 30.4] (n = 21) | 98.1 [97.4, 98.7] |
| one_active | archived|rho0.8|m1 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 45.5 [43.3, 47.7] | 93.0 [91.1, 94.5] (n = 909) | 2.1 [1.6, 2.9] |
| one_active | archived|rho0.8|m2 | rps | 1.9 [1.4, 2.7] | 0.1 [0.0, 0.3] | 1.8 [1.3, 2.5] | 1.1 [0.7, 1.7] | 4.5 [0.1, 22.8] (n = 22) | 98.0 [97.3, 98.6] |
| one_active | archived|rho0.8|m2 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 20.8 [19.0, 22.6] | 68.9 [64.2, 73.3] (n = 415) | 0.2 [0.1, 0.6] |
| one_active | weak|rho0|m1 | rps | 1.8 [1.2, 2.4] | 0.0 [0.0, 0.2] | 1.6 [1.1, 2.3] | 0.9 [0.5, 1.4] | 0.0 [0.0, 19.5] (n = 17) | 98.2 [97.6, 98.8] |
| one_active | weak|rho0|m1 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 33.0 [30.9, 35.1] | 41.4 [37.6, 45.2] (n = 660) | 0.1 [0.0, 0.4] |
| one_active | weak|rho0|m2 | rps | 1.8 [1.3, 2.5] | 0.0 [0.0, 0.2] | 1.8 [1.3, 2.5] | 1.0 [0.6, 1.5] | 0.0 [0.0, 16.8] (n = 20) | 98.2 [97.5, 98.7] |
| one_active | weak|rho0|m2 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 13.5 [12.0, 15.1] | 29.6 [24.2, 35.5] (n = 270) | 0.0 [0.0, 0.2] |
| opposite_signs | archived|rho0.8|m1 | rps | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 0.0 [0.0, 70.8] (n = 3) | 0.4 [0.2, 0.9] |
| opposite_signs | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.4] | 1.6 [1.1, 2.2] | 0.1 [0.0, 0.4] | 13.4 [11.9, 15.0] | 11.2 [7.7, 15.6] (n = 268) | 0.4 [0.2, 0.9] |
| opposite_signs | archived|rho0.8|m2 | rps | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.5 [0.2, 0.9] | 0.0 [0.0, 30.8] (n = 10) | 0.1 [0.0, 0.4] |
| opposite_signs | archived|rho0.8|m2 | eloundou | 0.4 [0.2, 0.8] | 0.7 [0.3, 1.1] | 0.4 [0.2, 0.8] | 7.2 [6.2, 8.5] | 9.0 [4.9, 14.8] (n = 145) | 0.1 [0.0, 0.4] |
| opposite_signs | weak|rho0|m1 | rps | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.5 [0.2, 0.9] | 0.0 [0.0, 30.8] (n = 10) | 0.0 [0.0, 0.2] |
| opposite_signs | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.4] | 0.7 [0.3, 1.1] | 0.1 [0.0, 0.4] | 8.9 [7.7, 10.2] | 7.3 [3.9, 12.2] (n = 178) | 0.0 [0.0, 0.2] |
| opposite_signs | weak|rho0|m2 | rps | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.8 [0.4, 1.2] | 0.8 [0.4, 1.2] | 0.0 [0.0, 21.8] (n = 15) | 0.0 [0.0, 0.2] |
| opposite_signs | weak|rho0|m2 | eloundou | 0.4 [0.2, 0.9] | 0.2 [0.1, 0.6] | 0.4 [0.2, 0.9] | 5.5 [4.6, 6.6] | 4.5 [1.5, 10.2] (n = 111) | 0.0 [0.0, 0.2] |
| curvature_up | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 5.8 [4.8, 6.9] | 28.7 [20.6, 37.9] (n = 115) | — |
| curvature_up | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 8.3 [7.1, 9.6] | 34.9 [27.7, 42.7] (n = 166) | — |
| curvature_up | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 2.7 [2.0, 3.5] | 25.9 [15.0, 39.7] (n = 54) | — |
| curvature_up | archived|rho0.8|m2 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 5.2 [4.3, 6.3] | 19.2 [12.2, 28.1] (n = 104) | — |
| curvature_up | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 2.3 [1.7, 3.1] | 13.0 [4.9, 26.3] (n = 46) | — |
| curvature_up | weak|rho0|m1 | eloundou | 0.2 [0.1, 0.5] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 6.2 [5.2, 7.4] | 14.4 [8.8, 21.8] (n = 125) | — |
| curvature_up | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 1.6 [1.1, 2.3] | 3.1 [0.1, 16.2] (n = 32) | — |
| curvature_up | weak|rho0|m2 | eloundou | 0.4 [0.2, 0.8] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 4.2 [3.4, 5.2] | 11.8 [5.8, 20.6] (n = 85) | — |
| curvature_down | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |
| curvature_down | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 12.5 [0.3, 52.7] (n = 8) | — |
| curvature_down | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.3 [0.1, 0.7] | 0.0 [0.0, 45.9] (n = 6) | — |
| curvature_down | archived|rho0.8|m2 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.9 [0.6, 1.5] | 15.8 [3.4, 39.6] (n = 19) | — |
| curvature_down | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 0.0 [0.0, 60.2] (n = 4) | — |
| curvature_down | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.5 [0.3, 1.0] | 0.0 [0.0, 28.5] (n = 11) | — |
| curvature_down | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.6 [0.3, 1.0] | 0.0 [0.0, 26.5] (n = 12) | — |
| curvature_down | weak|rho0|m2 | eloundou | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 11.8 [1.5, 36.4] (n = 17) | — |
| pace | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 7.0 [5.9, 8.2] | 22.1 [15.6, 29.9] (n = 140) | 0.2 [0.1, 0.6] |
| pace | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 19.1 [17.4, 20.9] | 28.5 [24.0, 33.3] (n = 383) | 0.1 [0.0, 0.4] |
| pace | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 3.3 [2.6, 4.2] | 18.2 [9.8, 29.6] (n = 66) | 0.0 [0.0, 0.2] |
| pace | archived|rho0.8|m2 | eloundou | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 9.6 [8.3, 10.9] | 16.2 [11.3, 22.2] (n = 191) | 0.0 [0.0, 0.2] |
| pace | weak|rho0|m1 | rps | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 2.7 [2.0, 3.5] | 13.0 [5.4, 24.9] (n = 54) | 0.0 [0.0, 0.2] |
| pace | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 12.6 [11.2, 14.1] | 11.1 [7.5, 15.7] (n = 252) | 0.0 [0.0, 0.2] |
| pace | weak|rho0|m2 | rps | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.9] | 1.6 [1.1, 2.3] | 3.1 [0.1, 16.2] (n = 32) | 0.0 [0.0, 0.2] |
| pace | weak|rho0|m2 | eloundou | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 6.5 [5.4, 7.6] | 8.5 [4.3, 14.7] (n = 129) | 0.0 [0.0, 0.2] |
| attain_step1_pos | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 13.0 [11.5, 14.5] | 34.0 [28.2, 40.1] (n = 259) | — |
| attain_step1_pos | archived|rho0.8|m1 | eloundou | 0.4 [0.2, 0.8] | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] | 29.5 [27.6, 31.6] | 49.1 [45.0, 53.2] (n = 591) | — |
| attain_step1_pos | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 5.2 [4.3, 6.3] | 22.1 [14.6, 31.3] (n = 104) | — |
| attain_step1_pos | archived|rho0.8|m2 | eloundou | 0.5 [0.2, 0.9] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 13.4 [11.9, 15.0] | 28.7 [23.4, 34.6] (n = 268) | — |
| attain_step1_pos | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 3.8 [3.0, 4.7] | 14.5 [7.5, 24.4] (n = 76) | — |
| attain_step1_pos | weak|rho0|m1 | eloundou | 0.6 [0.3, 1.0] | 0.4 [0.1, 0.7] | 0.1 [0.0, 0.3] | 19.9 [18.2, 21.7] | 17.3 [13.7, 21.4] (n = 398) | — |
| attain_step1_pos | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 1.9 [1.4, 2.7] | 5.1 [0.6, 17.3] (n = 39) | — |
| attain_step1_pos | weak|rho0|m2 | eloundou | 0.4 [0.2, 0.9] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 8.4 [7.2, 9.7] | 10.7 [6.5, 16.4] (n = 168) | — |
| attain_step1_neg | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | archived|rho0.8|m1 | eloundou | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | archived|rho0.8|m2 | eloundou | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.4 [0.1, 0.7] | 0.0 [0.0, 41.0] (n = 7) | — |
| attain_step1_neg | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |
| attain_step1_neg | weak|rho0|m1 | eloundou | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |
| attain_step1_neg | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.3 [0.1, 0.7] | 0.0 [0.0, 45.9] (n = 6) | — |
| attain_step1_neg | weak|rho0|m2 | eloundou | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 0.0 [0.0, 60.2] (n = 4) | — |
| attain_step2_pos | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 8.6 [7.5, 10.0] | 31.2 [24.4, 38.7] (n = 173) | — |
| attain_step2_pos | archived|rho0.8|m1 | eloundou | 0.5 [0.2, 0.9] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 39.1 [36.9, 41.2] | 56.7 [53.2, 60.2] (n = 781) | — |
| attain_step2_pos | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 3.9 [3.1, 4.8] | 24.4 [15.3, 35.4] (n = 78) | — |
| attain_step2_pos | archived|rho0.8|m2 | eloundou | 0.7 [0.3, 1.1] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 17.6 [16.0, 19.3] | 32.7 [27.8, 37.8] (n = 352) | — |
| attain_step2_pos | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 3.1 [2.4, 4.0] | 14.5 [6.9, 25.8] (n = 62) | — |
| attain_step2_pos | weak|rho0|m1 | eloundou | 0.6 [0.3, 1.0] | 0.4 [0.1, 0.7] | 0.1 [0.0, 0.3] | 27.2 [25.3, 29.2] | 17.8 [14.7, 21.3] (n = 544) | — |
| attain_step2_pos | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 1.6 [1.1, 2.3] | 3.1 [0.1, 16.2] (n = 32) | — |
| attain_step2_pos | weak|rho0|m2 | eloundou | 0.5 [0.3, 1.0] | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 11.5 [10.1, 13.0] | 11.7 [7.9, 16.6] (n = 230) | — |
| attain_step2_neg | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | archived|rho0.8|m1 | eloundou | 0.3 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 0.0 [0.0, 60.2] (n = 4) | — |
| attain_step2_neg | archived|rho0.8|m2 | eloundou | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 97.5] (n = 1) | — |
| attain_step2_neg | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |
| attain_step2_neg | weak|rho0|m1 | eloundou | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 30.8] (n = 10) | — |
| attain_step2_neg | weak|rho0|m2 | eloundou | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |

## Coverage of 97.5% intervals (main seed, primary; paths satisfying each M)

| Configuration | Design | Stud. | Exposure | step1 M0 | step1 0.5M̄ | step2 M0 | step2 0.5M̄ |
|---|---|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | CRV1 | rps | 97.7 | 100.0 | 98.5 | 100.0 |
| global_null | archived|rho0.8|m1 | CRV1 | eloundou | 95.8 | 100.0 | 95.7 | 100.0 |
| global_null | archived|rho0.8|m1 | CRV3 | rps | 98.1 | 100.0 | 98.2 | 100.0 |
| global_null | archived|rho0.8|m1 | CRV3 | eloundou | 95.6 | 100.0 | 95.9 | 100.0 |
| global_null | archived|rho0.8|m2 | CRV1 | rps | 98.2 | 100.0 | 98.9 | 100.0 |
| global_null | archived|rho0.8|m2 | CRV1 | eloundou | 95.0 | 100.0 | 95.9 | 99.9 |
| global_null | archived|rho0.8|m2 | CRV3 | rps | 98.0 | 100.0 | 98.3 | 100.0 |
| global_null | archived|rho0.8|m2 | CRV3 | eloundou | 95.0 | 100.0 | 95.9 | 99.9 |
| global_null | weak|rho0|m1 | CRV1 | rps | 98.3 | 100.0 | 98.5 | 100.0 |
| global_null | weak|rho0|m1 | CRV1 | eloundou | 95.9 | 100.0 | 96.2 | 99.3 |
| global_null | weak|rho0|m1 | CRV3 | rps | 98.2 | 100.0 | 98.6 | 100.0 |
| global_null | weak|rho0|m1 | CRV3 | eloundou | 96.0 | 100.0 | 96.4 | 99.4 |
| global_null | weak|rho0|m2 | CRV1 | rps | 98.2 | 100.0 | 98.5 | 100.0 |
| global_null | weak|rho0|m2 | CRV1 | eloundou | 96.2 | 99.6 | 95.9 | 99.0 |
| global_null | weak|rho0|m2 | CRV3 | rps | 98.2 | 100.0 | 98.4 | 100.0 |
| global_null | weak|rho0|m2 | CRV3 | eloundou | 96.3 | 99.6 | 96.2 | 98.8 |
| persistence | archived|rho0.8|m1 | CRV1 | rps | 97.7 | 100.0 | 98.5 | 100.0 |
| persistence | archived|rho0.8|m1 | CRV1 | eloundou | 95.8 | 100.0 | 95.7 | 100.0 |
| persistence | archived|rho0.8|m1 | CRV3 | rps | 98.1 | 100.0 | 98.2 | 100.0 |
| persistence | archived|rho0.8|m1 | CRV3 | eloundou | 95.6 | 100.0 | 95.9 | 100.0 |
| persistence | archived|rho0.8|m2 | CRV1 | rps | 98.2 | 100.0 | 98.9 | 100.0 |
| persistence | archived|rho0.8|m2 | CRV1 | eloundou | 95.0 | 100.0 | 95.9 | 99.9 |
| persistence | archived|rho0.8|m2 | CRV3 | rps | 98.0 | 100.0 | 98.3 | 100.0 |
| persistence | archived|rho0.8|m2 | CRV3 | eloundou | 95.0 | 100.0 | 95.9 | 99.9 |
| persistence | weak|rho0|m1 | CRV1 | rps | 98.3 | 100.0 | 98.5 | 100.0 |
| persistence | weak|rho0|m1 | CRV1 | eloundou | 95.9 | 100.0 | 96.2 | 99.3 |
| persistence | weak|rho0|m1 | CRV3 | rps | 98.2 | 100.0 | 98.6 | 100.0 |
| persistence | weak|rho0|m1 | CRV3 | eloundou | 96.0 | 100.0 | 96.4 | 99.4 |
| persistence | weak|rho0|m2 | CRV1 | rps | 98.2 | 100.0 | 98.5 | 100.0 |
| persistence | weak|rho0|m2 | CRV1 | eloundou | 96.2 | 99.6 | 95.9 | 99.0 |
| persistence | weak|rho0|m2 | CRV3 | rps | 98.2 | 100.0 | 98.4 | 100.0 |
| persistence | weak|rho0|m2 | CRV3 | eloundou | 96.3 | 99.6 | 96.2 | 98.8 |
| one_active | archived|rho0.8|m1 | CRV1 | rps | 97.7 | 100.0 | 98.5 | 100.0 |
| one_active | archived|rho0.8|m1 | CRV1 | eloundou | 95.8 | 100.0 | 95.7 | 100.0 |
| one_active | archived|rho0.8|m1 | CRV3 | rps | 98.1 | 100.0 | 98.2 | 100.0 |
| one_active | archived|rho0.8|m1 | CRV3 | eloundou | 95.6 | 100.0 | 95.9 | 100.0 |
| one_active | archived|rho0.8|m2 | CRV1 | rps | 98.2 | 100.0 | 98.9 | 100.0 |
| one_active | archived|rho0.8|m2 | CRV1 | eloundou | 95.0 | 100.0 | 95.9 | 99.9 |
| one_active | archived|rho0.8|m2 | CRV3 | rps | 98.0 | 100.0 | 98.3 | 100.0 |
| one_active | archived|rho0.8|m2 | CRV3 | eloundou | 95.0 | 100.0 | 95.9 | 99.9 |
| one_active | weak|rho0|m1 | CRV1 | rps | 98.3 | 100.0 | 98.5 | 100.0 |
| one_active | weak|rho0|m1 | CRV1 | eloundou | 95.9 | 100.0 | 96.2 | 99.3 |
| one_active | weak|rho0|m1 | CRV3 | rps | 98.2 | 100.0 | 98.6 | 100.0 |
| one_active | weak|rho0|m1 | CRV3 | eloundou | 96.0 | 100.0 | 96.4 | 99.4 |
| one_active | weak|rho0|m2 | CRV1 | rps | 98.2 | 100.0 | 98.5 | 100.0 |
| one_active | weak|rho0|m2 | CRV1 | eloundou | 96.2 | 99.6 | 95.9 | 99.0 |
| one_active | weak|rho0|m2 | CRV3 | rps | 98.2 | 100.0 | 98.4 | 100.0 |
| one_active | weak|rho0|m2 | CRV3 | eloundou | 96.3 | 99.6 | 96.2 | 98.8 |
| curvature_up | archived|rho0.8|m1 | CRV1 | rps | — | 100.0 | — | 100.0 |
| curvature_up | archived|rho0.8|m1 | CRV1 | eloundou | — | 100.0 | — | 99.9 |
| curvature_up | archived|rho0.8|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| curvature_up | archived|rho0.8|m1 | CRV3 | eloundou | — | 99.9 | — | 99.9 |
| curvature_up | archived|rho0.8|m2 | CRV1 | rps | — | 100.0 | — | 99.9 |
| curvature_up | archived|rho0.8|m2 | CRV1 | eloundou | — | 99.8 | — | 99.1 |
| curvature_up | archived|rho0.8|m2 | CRV3 | rps | — | 100.0 | — | 99.9 |
| curvature_up | archived|rho0.8|m2 | CRV3 | eloundou | — | 99.9 | — | 99.3 |
| curvature_up | weak|rho0|m1 | CRV1 | rps | — | 100.0 | — | 100.0 |
| curvature_up | weak|rho0|m1 | CRV1 | eloundou | — | 99.8 | — | 99.3 |
| curvature_up | weak|rho0|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| curvature_up | weak|rho0|m1 | CRV3 | eloundou | — | 99.7 | — | 99.4 |
| curvature_up | weak|rho0|m2 | CRV1 | rps | — | 100.0 | — | 99.9 |
| curvature_up | weak|rho0|m2 | CRV1 | eloundou | — | 99.2 | — | 98.4 |
| curvature_up | weak|rho0|m2 | CRV3 | rps | — | 100.0 | — | 99.8 |
| curvature_up | weak|rho0|m2 | CRV3 | eloundou | — | 99.1 | — | 98.5 |
| attain_step1_pos | archived|rho0.8|m1 | CRV1 | rps | — | 99.9 | — | 100.0 |
| attain_step1_pos | archived|rho0.8|m1 | CRV1 | eloundou | — | 99.5 | — | 99.4 |
| attain_step1_pos | archived|rho0.8|m1 | CRV3 | rps | — | 99.9 | — | 99.9 |
| attain_step1_pos | archived|rho0.8|m1 | CRV3 | eloundou | — | 99.5 | — | 99.4 |
| attain_step1_pos | archived|rho0.8|m2 | CRV1 | rps | — | 99.9 | — | 99.8 |
| attain_step1_pos | archived|rho0.8|m2 | CRV1 | eloundou | — | 99.1 | — | 98.7 |
| attain_step1_pos | archived|rho0.8|m2 | CRV3 | rps | — | 99.9 | — | 99.7 |
| attain_step1_pos | archived|rho0.8|m2 | CRV3 | eloundou | — | 99.1 | — | 98.9 |
| attain_step1_pos | weak|rho0|m1 | CRV1 | rps | — | 99.9 | — | 99.9 |
| attain_step1_pos | weak|rho0|m1 | CRV1 | eloundou | — | 99.2 | — | 99.1 |
| attain_step1_pos | weak|rho0|m1 | CRV3 | rps | — | 99.9 | — | 100.0 |
| attain_step1_pos | weak|rho0|m1 | CRV3 | eloundou | — | 99.2 | — | 99.2 |
| attain_step1_pos | weak|rho0|m2 | CRV1 | rps | — | 99.9 | — | 99.9 |
| attain_step1_pos | weak|rho0|m2 | CRV1 | eloundou | — | 98.9 | — | 98.4 |
| attain_step1_pos | weak|rho0|m2 | CRV3 | rps | — | 99.9 | — | 99.8 |
| attain_step1_pos | weak|rho0|m2 | CRV3 | eloundou | — | 98.9 | — | 98.5 |
| attain_step2_neg | archived|rho0.8|m1 | CRV1 | rps | — | 100.0 | — | 99.9 |
| attain_step2_neg | archived|rho0.8|m1 | CRV1 | eloundou | — | 99.5 | — | 99.4 |
| attain_step2_neg | archived|rho0.8|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| attain_step2_neg | archived|rho0.8|m1 | CRV3 | eloundou | — | 99.7 | — | 99.2 |
| attain_step2_neg | archived|rho0.8|m2 | CRV1 | rps | — | 99.9 | — | 99.9 |
| attain_step2_neg | archived|rho0.8|m2 | CRV1 | eloundou | — | 99.2 | — | 98.9 |
| attain_step2_neg | archived|rho0.8|m2 | CRV3 | rps | — | 99.9 | — | 99.9 |
| attain_step2_neg | archived|rho0.8|m2 | CRV3 | eloundou | — | 99.3 | — | 99.0 |
| attain_step2_neg | weak|rho0|m1 | CRV1 | rps | — | 99.9 | — | 100.0 |
| attain_step2_neg | weak|rho0|m1 | CRV1 | eloundou | — | 99.4 | — | 99.0 |
| attain_step2_neg | weak|rho0|m1 | CRV3 | rps | — | 99.9 | — | 100.0 |
| attain_step2_neg | weak|rho0|m1 | CRV3 | eloundou | — | 99.2 | — | 99.1 |
| attain_step2_neg | weak|rho0|m2 | CRV1 | rps | — | 100.0 | — | 99.8 |
| attain_step2_neg | weak|rho0|m2 | CRV1 | eloundou | — | 98.7 | — | 98.5 |
| attain_step2_neg | weak|rho0|m2 | CRV3 | rps | — | 99.9 | — | 99.8 |
| attain_step2_neg | weak|rho0|m2 | CRV3 | eloundou | — | 98.9 | — | 98.4 |

## 80%-power detectable effects (%, primary, no gate, zero drift)

| Step | M | Exposure | CRV1 archived|rho0.8|m1 | CRV1 archived|rho0.8|m2 | CRV1 weak|rho0|m1 | CRV1 weak|rho0|m2 | CRV3 archived|rho0.8|m1 | CRV3 archived|rho0.8|m2 | CRV3 weak|rho0|m1 | CRV3 weak|rho0|m2 |
|---|---|---|---|---|---|---|---|---|---|---|
| step1 | 0.0 M̄ | rps | 76.9 | 194.2 | 288.7 | 1374.5 | 127.3 | 389.2 | 642.8 | 5285.7 |
| step1 | 0.0 M̄ | eloundou | 19.9 | 36.5 | 26.6 | 51.4 | 21.9 | 42.3 | 29.4 | 59.8 |
| step1 | 0.5 M̄ | rps | 71.6 | 130.5 | 101.1 | 212.2 | 93.5 | 200.6 | 145.5 | 383.7 |
| step1 | 0.5 M̄ | eloundou | 30.9 | 47.4 | 48.3 | 90.4 | 35.2 | 57.6 | 58.3 | 108.7 |
| step2 | 0.0 M̄ | rps | 14.6 | 30.2 | 43.3 | 87.2 | 22.2 | 47.6 | 65.8 | 150.3 |
| step2 | 0.0 M̄ | eloundou | 5.9 | 11.6 | 16.6 | 27.3 | 6.6 | 13.1 | 18.6 | 30.7 |
| step2 | 0.5 M̄ | rps | 19.9 | 34.9 | 44.7 | 77.9 | 25.1 | 49.9 | 63.1 | 128.3 |
| step2 | 0.5 M̄ | eloundou | 9.0 | 14.0 | 19.2 | 30.1 | 10.4 | 16.9 | 22.0 | 34.9 |

## Noiseless truths (log points ×100 and %) and noiseless estimates

| Configuration | Exposure | True excess level 2026 | True excess increment | Raw increment | Max |Δ²drift| | Own-path primary est. (s1 M0, s1 0.5, s2 M0, s2 0.5) | Joint-path primary | Joint-path companion |
|---|---|---|---|---|---|---|---|---|
| global_null | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +0.000 | 0.000 | +0.00, +0.00, +0.00, +0.00 | +0.00, +0.00, +0.00, +0.00 | +0.00, +0.00, +0.00, +0.00 |
| global_null | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | +0.000 | 0.000 | +0.00, +0.00, +0.00, +0.00 | +0.00, +0.00, +0.00, +0.00 | +0.00, +0.00, +0.00, +0.00 |
| persistence | rps | +8.250 (+8.60%) | +0.000 (+0.00%) | +0.000 | 0.000 | +8.25, +8.25, +0.00, +0.00 | +8.25, +8.25, +0.00, +0.00 | +8.19, +8.19, +0.00, +0.00 |
| persistence | eloundou | +5.354 (+5.50%) | +0.000 (+0.00%) | +0.000 | 0.000 | +5.35, +5.35, +0.00, +0.00 | +5.35, +5.35, +0.00, +0.00 | +2.13, +2.13, +0.00, +0.00 |
| one_active | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +0.000 | 0.000 | +0.00, +0.00, +0.00, +0.00 | -0.00, -0.00, -0.00, -0.00 | -8.00, -8.00, -4.52, -4.52 |
| one_active | eloundou | +12.307 (+13.10%) | +6.953 (+7.20%) | +6.953 | 0.000 | +12.31, +12.31, +6.95, +6.95 | +12.31, +12.31, +6.95, +6.95 | +17.31, +17.31, +9.78, +9.78 |
| opposite_signs | rps | -5.657 (-5.50%) | +0.000 (+0.00%) | +0.000 | 0.000 | -5.66, -5.66, +0.00, +0.00 | -5.66, -5.66, +0.00, +0.00 | -11.49, -11.49, +0.00, +0.00 |
| opposite_signs | eloundou | +5.354 (+5.50%) | +0.000 (+0.00%) | +0.000 | 0.000 | +5.35, +5.35, +0.00, +0.00 | +5.35, +5.35, +0.00, +0.00 | +11.23, +11.23, +0.00, +0.00 |
| curvature_up | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +3.560 | 0.890 | +8.90, +8.90, +3.56, +3.56 | +8.90, +8.90, +3.56, +3.56 | +10.19, +10.19, +4.08, +4.08 |
| curvature_up | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | +1.479 | 0.370 | +3.70, +3.70, +1.48, +1.48 | +3.70, +3.70, +1.48, +1.48 | -0.62, -0.62, -0.25, -0.25 |
| curvature_down | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | -3.560 | 0.890 | -8.90, -8.90, -3.56, -3.56 | -8.90, -8.90, -3.56, -3.56 | -10.19, -10.19, -4.08, -4.08 |
| curvature_down | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | -1.479 | 0.370 | -3.70, -3.70, -1.48, -1.48 | -3.70, -3.70, -1.48, -1.48 | +0.62, +0.62, +0.25, +0.25 |
| pace | rps | +10.590 (+11.17%) | +2.340 (+2.37%) | +2.340 | 0.000 | +10.59, +10.59, +2.34, +2.34 | +10.59, +10.59, +2.34, +2.34 | +10.57, +10.57, +2.38, +2.38 |
| pace | eloundou | +6.794 (+7.03%) | +1.440 (+1.45%) | +1.440 | 0.000 | +6.79, +6.79, +1.44, +1.44 | +6.79, +6.79, +1.44, +1.44 | +2.63, +2.63, +0.49, +0.49 |
| attain_step1_pos | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +4.277 | 0.890 | +16.49, +12.65, +5.40, +4.45 | +16.49, +12.65, +5.40, +4.45 | +17.47, +14.49, +5.96, +5.10 |
| attain_step1_pos | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | +1.872 | 0.370 | +9.02, +6.81, +2.77, +1.96 | +9.02, +6.81, +2.77, +1.96 | +0.46, +1.02, -0.15, -0.23 |
| attain_step1_neg | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | -4.277 | 0.890 | -16.49, -12.65, -5.40, -4.45 | -16.49, -12.65, -5.40, -4.45 | -17.47, -14.49, -5.96, -5.10 |
| attain_step1_neg | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | -1.872 | 0.370 | -9.02, -6.81, -2.77, -1.96 | -9.02, -6.81, -2.77, -1.96 | -0.46, -1.02, +0.15, +0.23 |
| attain_step2_pos | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +3.900 | 0.890 | +12.29, +12.46, +4.41, +4.45 | +12.29, +12.46, +4.41, +4.45 | +10.99, +14.22, +4.35, +5.10 |
| attain_step2_pos | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | +2.007 | 0.370 | +11.02, +6.81, +3.33, +1.96 | +11.02, +6.81, +3.33, +1.96 | +7.89, +1.43, +1.93, -0.15 |
| attain_step2_neg | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | -3.900 | 0.890 | -12.29, -12.46, -4.41, -4.45 | -12.29, -12.46, -4.41, -4.45 | -10.99, -14.22, -4.35, -5.10 |
| attain_step2_neg | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | -2.007 | 0.370 | -11.02, -6.81, -3.33, -1.96 | -11.02, -6.81, -3.33, -1.96 | -7.89, -1.43, -1.93, +0.15 |

## Diagnostics

Interior versus endpoint maximum of the bias-aware critical value (tests of zero at 0.5 M̄): CRV1 larger in 14.7% of tests (max +10.2%), CRV3 in 20.3% (max +11.3%). Non-convex acceptance sets (coarse grid): CRV1 0.93%, CRV3 1.05%.

| Design | Exposure | Step | M | Simulated SD of estimate (log pts) | Mean CRV1 SE | Mean CRV3 SE |
|---|---|---|---|---|---|---|
| archived|rho0.8|m1 | rps | step1 | 0.0 | 0.0768 | 0.0540 | 0.0859 |
| archived|rho0.8|m1 | rps | step1 | 0.5 | 0.0512 | 0.0399 | 0.0610 |
| archived|rho0.8|m1 | rps | step2 | 0.0 | 0.0186 | 0.0129 | 0.0206 |
| archived|rho0.8|m1 | rps | step2 | 0.5 | 0.0177 | 0.0127 | 0.0200 |
| archived|rho0.8|m1 | eloundou | step1 | 0.0 | 0.0528 | 0.0411 | 0.0555 |
| archived|rho0.8|m1 | eloundou | step1 | 0.5 | 0.0490 | 0.0387 | 0.0526 |
| archived|rho0.8|m1 | eloundou | step2 | 0.0 | 0.0174 | 0.0131 | 0.0182 |
| archived|rho0.8|m1 | eloundou | step2 | 0.5 | 0.0167 | 0.0128 | 0.0178 |
| archived|rho0.8|m2 | rps | step1 | 0.0 | 0.1495 | 0.1018 | 0.1646 |
| archived|rho0.8|m2 | rps | step1 | 0.5 | 0.0944 | 0.0672 | 0.1068 |
| archived|rho0.8|m2 | rps | step2 | 0.0 | 0.0368 | 0.0250 | 0.0403 |
| archived|rho0.8|m2 | rps | step2 | 0.5 | 0.0346 | 0.0239 | 0.0384 |
| archived|rho0.8|m2 | eloundou | step1 | 0.0 | 0.0956 | 0.0717 | 0.0999 |
| archived|rho0.8|m2 | eloundou | step1 | 0.5 | 0.0912 | 0.0694 | 0.0971 |
| archived|rho0.8|m2 | eloundou | step2 | 0.0 | 0.0338 | 0.0251 | 0.0353 |
| archived|rho0.8|m2 | eloundou | step2 | 0.5 | 0.0325 | 0.0244 | 0.0344 |
| weak|rho0|m1 | rps | step1 | 0.0 | 0.1862 | 0.1274 | 0.2060 |
| weak|rho0|m1 | rps | step1 | 0.5 | 0.0748 | 0.0563 | 0.0869 |
| weak|rho0|m1 | rps | step2 | 0.0 | 0.0461 | 0.0350 | 0.0541 |
| weak|rho0|m1 | rps | step2 | 0.5 | 0.0411 | 0.0322 | 0.0492 |
| weak|rho0|m1 | eloundou | step1 | 0.0 | 0.0676 | 0.0531 | 0.0722 |
| weak|rho0|m1 | eloundou | step1 | 0.5 | 0.0887 | 0.0695 | 0.0963 |
| weak|rho0|m1 | eloundou | step2 | 0.0 | 0.0426 | 0.0336 | 0.0446 |
| weak|rho0|m1 | eloundou | step2 | 0.5 | 0.0430 | 0.0347 | 0.0460 |
| weak|rho0|m2 | rps | step1 | 0.0 | 0.3706 | 0.2506 | 0.4068 |
| weak|rho0|m2 | rps | step1 | 0.5 | 0.1405 | 0.0977 | 0.1555 |
| weak|rho0|m2 | rps | step2 | 0.0 | 0.0847 | 0.0598 | 0.0954 |
| weak|rho0|m2 | rps | step2 | 0.5 | 0.0723 | 0.0519 | 0.0823 |
| weak|rho0|m2 | eloundou | step1 | 0.0 | 0.1242 | 0.0948 | 0.1325 |
| weak|rho0|m2 | eloundou | step1 | 0.5 | 0.1708 | 0.1307 | 0.1841 |
| weak|rho0|m2 | eloundou | step2 | 0.0 | 0.0716 | 0.0540 | 0.0742 |
| weak|rho0|m2 | eloundou | step2 | 0.5 | 0.0720 | 0.0552 | 0.0760 |

## B = 999 versus B = 9,999 on borderline tests

76 borderline tests (zero within 0.05 SE of a 97.5% endpoint) on 60 panels: zero-excluded decision agrees in 65.8% (excluded 41 at 999, 29 at 9,999); endpoint change in SE units median 0.079, 90th percentile 0.313, max 1.335.

## Joint-outcome sensitivity (400 panels; both exposures' paths in one outcome)

| Configuration | Design | CRV1 false labels | CRV3 false labels |
|---|---|---|---|
| persistence | archived|rho0.8|m1 | 1.8 [0.7, 3.6] | 2.2 [1.0, 4.2] |
| persistence | archived|rho0.8|m2 | 2.8 [1.4, 4.9] | 2.5 [1.2, 4.5] |
| persistence | weak|rho0|m1 | 1.2 [0.4, 2.9] | 0.8 [0.2, 2.2] |
| persistence | weak|rho0|m2 | 1.2 [0.4, 2.9] | 1.2 [0.4, 2.9] |
| one_active | archived|rho0.8|m1 | 1.2 [0.4, 2.9] | 1.5 [0.6, 3.2] |
| one_active | archived|rho0.8|m2 | 2.5 [1.2, 4.5] | 1.8 [0.7, 3.6] |
| one_active | weak|rho0|m1 | 2.5 [1.2, 4.5] | 2.0 [0.9, 3.9] |
| one_active | weak|rho0|m2 | 3.0 [1.6, 5.2] | 2.5 [1.2, 4.5] |
| opposite_signs | archived|rho0.8|m1 | 2.0 [0.9, 3.9] | 2.2 [1.0, 4.2] |
| opposite_signs | archived|rho0.8|m2 | 2.2 [1.0, 4.2] | 2.5 [1.2, 4.5] |
| opposite_signs | weak|rho0|m1 | 2.0 [0.9, 3.9] | 2.0 [0.9, 3.9] |
| opposite_signs | weak|rho0|m2 | 2.5 [1.2, 4.5] | 2.2 [1.0, 4.2] |
| curvature_up | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_up | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| curvature_up | weak|rho0|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_up | weak|rho0|m2 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_down | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_down | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| curvature_down | weak|rho0|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_down | weak|rho0|m2 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| pace | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| pace | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| pace | weak|rho0|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| pace | weak|rho0|m2 | 0.5 [0.1, 1.8] | 0.5 [0.1, 1.8] |
| attain_step1_pos | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| attain_step1_pos | archived|rho0.8|m2 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| attain_step1_pos | weak|rho0|m1 | 0.2 [0.0, 1.4] | 0.0 [0.0, 0.9] |
| attain_step1_pos | weak|rho0|m2 | 0.8 [0.2, 2.2] | 0.5 [0.1, 1.8] |
| attain_step1_neg | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.2 [0.0, 1.4] |
| attain_step1_neg | archived|rho0.8|m2 | 0.5 [0.1, 1.8] | 0.2 [0.0, 1.4] |
| attain_step1_neg | weak|rho0|m1 | 0.2 [0.0, 1.4] | 0.0 [0.0, 0.9] |
| attain_step1_neg | weak|rho0|m2 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| attain_step2_pos | archived|rho0.8|m1 | 0.2 [0.0, 1.4] | 0.0 [0.0, 0.9] |
| attain_step2_pos | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step2_pos | weak|rho0|m1 | 0.5 [0.1, 1.8] | 0.2 [0.0, 1.4] |
| attain_step2_pos | weak|rho0|m2 | 0.0 [0.0, 0.9] | 0.5 [0.1, 1.8] |
| attain_step2_neg | archived|rho0.8|m1 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step2_neg | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step2_neg | weak|rho0|m1 | 0.2 [0.0, 1.4] | 0.0 [0.0, 0.9] |
| attain_step2_neg | weak|rho0|m2 | 0.2 [0.0, 1.4] | 0.5 [0.1, 1.8] |

Worst pre-registered configuration: CRV1 3.0% (one_active, weak|rho0|m2), CRV3 2.5% (persistence, archived|rho0.8|m2).

