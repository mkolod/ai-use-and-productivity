# P18b look-2 validation: restricted wild cluster bootstrap (2000 panels, B = 999)

look-2 validation of the restricted wild cluster bootstrap (test inversion), archived 2015-25 data only. Weights SHA-256 84f8b3fbc3de0a37d6c90507b9eb9ae32fc59d896d93f931ed53f60633b76ed7. Code SHA-256 32a037b174bb2364…. Sector × year shock SD (×1) 3.87 log points. Rates in %, Clopper–Pearson 95% intervals. Runtime main seed 18.5 min.

Reference checks: cross-section vs panel estimate 2.3e-13, CRV1 SE 2.9e-12, CRV3 SE 6.0e-12 (relative); restricted bootstrap t, cross-section vs brute-force panel 6.5e-11 (CRV1), 6.7e-11 (CRV3); exact shift-interval maximum vs a 4,001-point grid: never below the grid, at most 0.0007 above (grid step 0.0025); interval shift vs rebuilt panels 2.3e-14; inversion endpoint checks 0 failures of 64.

## Size rule (pre-registered; both seeds must pass)

| Studentization | Main seed max familywise false labels | Where | Confirmation seed max | Where | Passes |
|---|---|---|---|---|---|
| CRV1 | 6.2 [5.2, 7.4] | global_null, archived|rho0.8|m1 | 7.8 [6.7, 9.1] | global_null, archived|rho0.8|m1 | no |
| CRV3 | 6.5 [5.4, 7.6] | global_null, archived|rho0.8|m1 | 7.6 [6.5, 8.8] | global_null, archived|rho0.8|m1 | no |

**Outcome: none: look 2 descriptive.**

## Familywise false labels / false verdicts (main seed)

| Configuration | Design | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |
|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | 6.2 [5.2, 7.4] | 6.2 [5.2, 7.4] | 6.5 [5.4, 7.6] | 6.5 [5.4, 7.6] |
| global_null | archived|rho0.8|m2 | 6.0 [5.0, 7.2] | 6.0 [5.0, 7.2] | 5.9 [5.0, 7.1] | 5.9 [5.0, 7.1] |
| global_null | weak|rho0|m1 | 5.3 [4.4, 6.4] | 5.3 [4.4, 6.4] | 5.0 [4.1, 6.0] | 5.0 [4.1, 6.0] |
| global_null | weak|rho0|m2 | 5.2 [4.3, 6.3] | 5.2 [4.3, 6.3] | 6.2 [5.2, 7.4] | 6.2 [5.2, 7.4] |
| persistence | archived|rho0.8|m1 | 2.1 [1.6, 2.9] | 1.1 [0.7, 1.6] | 1.8 [1.3, 2.5] | 0.1 [0.0, 0.4] |
| persistence | archived|rho0.8|m2 | 1.3 [0.9, 1.9] | 0.8 [0.5, 1.3] | 1.4 [0.9, 2.0] | 0.5 [0.3, 1.0] |
| persistence | weak|rho0|m1 | 1.3 [0.9, 1.9] | 0.6 [0.3, 1.0] | 1.1 [0.7, 1.7] | 0.3 [0.1, 0.7] |
| persistence | weak|rho0|m2 | 1.0 [0.6, 1.5] | 0.6 [0.3, 1.0] | 0.9 [0.5, 1.4] | 0.5 [0.3, 1.0] |
| one_active | archived|rho0.8|m1 | 2.5 [1.9, 3.3] | 1.9 [1.3, 2.6] | 2.6 [1.9, 3.4] | 1.7 [1.1, 2.3] |
| one_active | archived|rho0.8|m2 | 1.5 [1.0, 2.1] | 1.4 [0.9, 2.0] | 1.6 [1.1, 2.3] | 1.5 [1.0, 2.1] |
| one_active | weak|rho0|m1 | 1.7 [1.1, 2.3] | 1.5 [1.0, 2.1] | 1.6 [1.1, 2.2] | 1.4 [0.9, 2.0] |
| one_active | weak|rho0|m2 | 1.7 [1.1, 2.3] | 1.7 [1.1, 2.3] | 2.1 [1.5, 2.8] | 2.1 [1.5, 2.8] |
| opposite_signs | archived|rho0.8|m1 | 1.9 [1.3, 2.6] | 1.2 [0.8, 1.8] | 1.7 [1.1, 2.3] | 0.3 [0.1, 0.7] |
| opposite_signs | archived|rho0.8|m2 | 1.1 [0.7, 1.7] | 0.9 [0.6, 1.5] | 1.3 [0.9, 1.9] | 0.7 [0.3, 1.1] |
| opposite_signs | weak|rho0|m1 | 1.1 [0.7, 1.6] | 0.5 [0.2, 0.9] | 0.9 [0.5, 1.4] | 0.2 [0.1, 0.5] |
| opposite_signs | weak|rho0|m2 | 1.0 [0.6, 1.5] | 0.7 [0.4, 1.2] | 1.0 [0.6, 1.5] | 0.7 [0.3, 1.1] |
| curvature_up | archived|rho0.8|m1 | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] |
| curvature_up | archived|rho0.8|m2 | 0.2 [0.1, 0.6] | 0.1 [0.0, 0.4] | 0.3 [0.1, 0.7] | 0.1 [0.0, 0.3] |
| curvature_up | weak|rho0|m1 | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.5 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m2 | 0.4 [0.2, 0.9] | 0.1 [0.0, 0.4] | 0.3 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m1 | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m2 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m1 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m2 | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| pace (not in rule) | archived|rho0.8|m1 | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| pace (not in rule) | archived|rho0.8|m2 | 0.2 [0.1, 0.6] | 0.2 [0.1, 0.6] | 0.2 [0.1, 0.5] | 0.2 [0.1, 0.5] |
| pace (not in rule) | weak|rho0|m1 | 0.2 [0.1, 0.5] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| pace (not in rule) | weak|rho0|m2 | 0.3 [0.1, 0.7] | 0.3 [0.1, 0.7] | 0.3 [0.1, 0.7] | 0.3 [0.1, 0.7] |
| attain_step1_pos | archived|rho0.8|m1 | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.4] | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.3] |
| attain_step1_pos | archived|rho0.8|m2 | 1.0 [0.6, 1.5] | 0.4 [0.2, 0.8] | 1.1 [0.7, 1.6] | 0.2 [0.1, 0.5] |
| attain_step1_pos | weak|rho0|m1 | 1.5 [1.0, 2.1] | 0.3 [0.1, 0.7] | 1.2 [0.8, 1.8] | 0.2 [0.1, 0.6] |
| attain_step1_pos | weak|rho0|m2 | 1.2 [0.8, 1.8] | 0.4 [0.2, 0.9] | 1.3 [0.9, 1.9] | 0.1 [0.0, 0.4] |
| attain_step1_neg | archived|rho0.8|m1 | 0.6 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |
| attain_step1_neg | archived|rho0.8|m2 | 0.9 [0.6, 1.5] | 0.0 [0.0, 0.2] | 0.7 [0.4, 1.2] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m1 | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m2 | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |
| attain_step2_pos | archived|rho0.8|m1 | 0.9 [0.6, 1.5] | 0.1 [0.0, 0.4] | 1.0 [0.6, 1.5] | 0.1 [0.0, 0.3] |
| attain_step2_pos | archived|rho0.8|m2 | 1.0 [0.6, 1.5] | 0.4 [0.2, 0.8] | 1.0 [0.6, 1.5] | 0.2 [0.1, 0.5] |
| attain_step2_pos | weak|rho0|m1 | 1.5 [1.0, 2.1] | 0.3 [0.1, 0.7] | 1.2 [0.8, 1.8] | 0.2 [0.1, 0.6] |
| attain_step2_pos | weak|rho0|m2 | 1.4 [0.9, 2.0] | 0.4 [0.1, 0.7] | 1.2 [0.8, 1.8] | 0.1 [0.0, 0.4] |
| attain_step2_neg | archived|rho0.8|m1 | 0.6 [0.3, 1.0] | 0.0 [0.0, 0.2] | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] |
| attain_step2_neg | archived|rho0.8|m2 | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m1 | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m2 | 0.9 [0.6, 1.5] | 0.0 [0.0, 0.2] | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] |

Curvature and bound-attaining cases count only labels and verdicts that rely on 0.5 M̄.

## Familywise false labels / false verdicts (confirmation seed)

| Configuration | Design | CRV1 false labels | CRV1 false verdicts | CRV3 false labels | CRV3 false verdicts |
|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | 7.8 [6.7, 9.1] | 7.8 [6.7, 9.1] | 7.6 [6.5, 8.8] | 7.6 [6.5, 8.8] |
| global_null | archived|rho0.8|m2 | 7.6 [6.5, 8.8] | 7.6 [6.5, 8.8] | 6.8 [5.7, 8.0] | 6.8 [5.7, 8.0] |
| global_null | weak|rho0|m1 | 6.4 [5.4, 7.6] | 6.4 [5.4, 7.6] | 6.2 [5.2, 7.4] | 6.2 [5.2, 7.4] |
| global_null | weak|rho0|m2 | 6.6 [5.6, 7.8] | 6.6 [5.6, 7.8] | 6.3 [5.3, 7.5] | 6.3 [5.3, 7.5] |
| persistence | archived|rho0.8|m1 | 1.9 [1.3, 2.6] | 0.6 [0.3, 1.0] | 1.6 [1.1, 2.3] | 0.2 [0.1, 0.5] |
| persistence | archived|rho0.8|m2 | 1.4 [0.9, 2.0] | 0.5 [0.3, 1.0] | 1.3 [0.9, 1.9] | 0.3 [0.1, 0.7] |
| persistence | weak|rho0|m1 | 1.3 [0.9, 1.9] | 0.4 [0.2, 0.8] | 0.9 [0.6, 1.5] | 0.2 [0.1, 0.6] |
| persistence | weak|rho0|m2 | 1.1 [0.7, 1.7] | 0.5 [0.2, 0.9] | 1.1 [0.7, 1.7] | 0.5 [0.2, 0.9] |
| one_active | archived|rho0.8|m1 | 2.9 [2.2, 3.7] | 2.3 [1.7, 3.1] | 2.7 [2.0, 3.5] | 2.5 [1.8, 3.2] |
| one_active | archived|rho0.8|m2 | 2.9 [2.2, 3.7] | 2.7 [2.0, 3.5] | 2.5 [1.8, 3.2] | 2.3 [1.7, 3.1] |
| one_active | weak|rho0|m1 | 2.6 [1.9, 3.4] | 2.4 [1.8, 3.2] | 2.5 [1.8, 3.2] | 2.2 [1.6, 3.0] |
| one_active | weak|rho0|m2 | 2.4 [1.8, 3.2] | 2.4 [1.7, 3.1] | 2.1 [1.5, 2.8] | 2.0 [1.4, 2.7] |
| opposite_signs | archived|rho0.8|m1 | 1.6 [1.1, 2.2] | 0.5 [0.3, 1.0] | 1.5 [1.0, 2.1] | 0.2 [0.1, 0.5] |
| opposite_signs | archived|rho0.8|m2 | 1.4 [0.9, 2.0] | 0.7 [0.3, 1.1] | 1.4 [0.9, 2.0] | 0.4 [0.2, 0.9] |
| opposite_signs | weak|rho0|m1 | 1.1 [0.7, 1.7] | 0.4 [0.2, 0.9] | 0.9 [0.5, 1.4] | 0.2 [0.1, 0.6] |
| opposite_signs | weak|rho0|m2 | 1.1 [0.7, 1.7] | 0.7 [0.3, 1.1] | 1.1 [0.7, 1.7] | 0.7 [0.4, 1.2] |
| curvature_up | archived|rho0.8|m1 | 0.2 [0.1, 0.6] | 0.1 [0.0, 0.3] | 0.2 [0.1, 0.6] | 0.1 [0.0, 0.3] |
| curvature_up | archived|rho0.8|m2 | 0.3 [0.1, 0.7] | 0.1 [0.0, 0.3] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m1 | 0.4 [0.2, 0.9] | 0.1 [0.0, 0.3] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| curvature_up | weak|rho0|m2 | 0.7 [0.4, 1.2] | 0.1 [0.0, 0.4] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m1 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | archived|rho0.8|m2 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m1 | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] |
| curvature_down | weak|rho0|m2 | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] |
| pace (not in rule) | archived|rho0.8|m1 | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] |
| pace (not in rule) | archived|rho0.8|m2 | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] |
| pace (not in rule) | weak|rho0|m1 | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] |
| pace (not in rule) | weak|rho0|m2 | 0.4 [0.1, 0.7] | 0.2 [0.1, 0.5] | 0.2 [0.1, 0.6] | 0.2 [0.1, 0.5] |
| attain_step1_pos | archived|rho0.8|m1 | 0.9 [0.5, 1.4] | 0.2 [0.1, 0.6] | 1.2 [0.8, 1.8] | 0.2 [0.1, 0.6] |
| attain_step1_pos | archived|rho0.8|m2 | 1.1 [0.7, 1.7] | 0.4 [0.2, 0.8] | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.4] |
| attain_step1_pos | weak|rho0|m1 | 1.1 [0.7, 1.7] | 0.1 [0.0, 0.4] | 1.1 [0.7, 1.7] | 0.0 [0.0, 0.2] |
| attain_step1_pos | weak|rho0|m2 | 1.8 [1.3, 2.5] | 0.2 [0.1, 0.6] | 1.8 [1.2, 2.4] | 0.1 [0.0, 0.3] |
| attain_step1_neg | archived|rho0.8|m1 | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] |
| attain_step1_neg | archived|rho0.8|m2 | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.5 [0.3, 1.0] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m1 | 0.9 [0.6, 1.5] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step1_neg | weak|rho0|m2 | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step2_pos | archived|rho0.8|m1 | 0.9 [0.5, 1.4] | 0.2 [0.1, 0.6] | 1.2 [0.8, 1.8] | 0.2 [0.1, 0.6] |
| attain_step2_pos | archived|rho0.8|m2 | 1.1 [0.7, 1.7] | 0.4 [0.1, 0.7] | 1.1 [0.7, 1.6] | 0.1 [0.0, 0.4] |
| attain_step2_pos | weak|rho0|m1 | 1.1 [0.7, 1.6] | 0.1 [0.0, 0.4] | 1.1 [0.7, 1.7] | 0.0 [0.0, 0.2] |
| attain_step2_pos | weak|rho0|m2 | 1.8 [1.3, 2.5] | 0.2 [0.1, 0.6] | 1.7 [1.1, 2.3] | 0.1 [0.0, 0.3] |
| attain_step2_neg | archived|rho0.8|m1 | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 0.4 [0.2, 0.8] | 0.0 [0.0, 0.2] |
| attain_step2_neg | archived|rho0.8|m2 | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.5 [0.3, 1.0] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m1 | 0.9 [0.6, 1.5] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |
| attain_step2_neg | weak|rho0|m2 | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] |

Curvature and bound-attaining cases count only labels and verdicts that rely on 0.5 M̄.

## Per exposure (main seed, CRV3): false signed labels by step, false verdicts, conditional power, correct verdict

| Configuration | Design | Exposure | False step 1 | False step 2 | False verdict | Step 2 opened | Positive once opened | Correct final verdict |
|---|---|---|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | rps | 2.6 [1.9, 3.4] | 0.1 [0.0, 0.3] | 2.6 [1.9, 3.4] | 0.9 [0.5, 1.4] | 5.6 [0.1, 27.3] (n = 18) | 97.4 [96.6, 98.1] |
| global_null | archived|rho0.8|m1 | eloundou | 4.0 [3.2, 5.0] | 0.1 [0.0, 0.4] | 4.0 [3.2, 5.0] | 1.2 [0.8, 1.8] | 12.5 [2.7, 32.4] (n = 24) | 96.0 [95.0, 96.8] |
| global_null | archived|rho0.8|m2 | rps | 1.6 [1.1, 2.3] | 0.1 [0.0, 0.3] | 1.6 [1.1, 2.3] | 0.7 [0.4, 1.2] | 7.1 [0.2, 33.9] (n = 14) | 98.4 [97.7, 98.9] |
| global_null | archived|rho0.8|m2 | eloundou | 4.4 [3.5, 5.4] | 0.2 [0.1, 0.5] | 4.4 [3.5, 5.4] | 1.6 [1.1, 2.3] | 12.5 [3.5, 29.0] (n = 32) | 95.6 [94.6, 96.5] |
| global_null | weak|rho0|m1 | rps | 1.6 [1.1, 2.2] | 0.1 [0.0, 0.3] | 1.6 [1.1, 2.2] | 0.6 [0.3, 1.0] | 8.3 [0.2, 38.5] (n = 12) | 98.5 [97.8, 98.9] |
| global_null | weak|rho0|m1 | eloundou | 3.5 [2.8, 4.5] | 0.1 [0.0, 0.4] | 3.5 [2.8, 4.5] | 1.8 [1.2, 2.4] | 8.6 [1.8, 23.1] (n = 35) | 96.5 [95.5, 97.2] |
| global_null | weak|rho0|m2 | rps | 2.1 [1.5, 2.8] | 0.0 [0.0, 0.2] | 2.1 [1.5, 2.8] | 1.1 [0.7, 1.6] | 0.0 [0.0, 16.1] (n = 21) | 97.9 [97.2, 98.5] |
| global_null | weak|rho0|m2 | eloundou | 4.2 [3.4, 5.2] | 0.1 [0.0, 0.4] | 4.2 [3.4, 5.2] | 2.1 [1.5, 2.8] | 7.1 [1.5, 19.5] (n = 42) | 95.8 [94.8, 96.6] |
| persistence | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 7.5 [6.4, 8.8] | 3.3 [1.1, 7.6] (n = 151) | 5.5 [4.6, 6.6] |
| persistence | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.4] | 1.4 [0.9, 2.0] | 0.1 [0.0, 0.4] | 15.3 [13.8, 17.0] | 9.1 [6.1, 12.9] (n = 307) | 4.3 [3.5, 5.3] |
| persistence | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.2 [0.1, 0.5] | 0.1 [0.0, 0.3] | 4.8 [3.9, 5.8] | 4.2 [1.2, 10.4] (n = 95) | 2.8 [2.1, 3.6] |
| persistence | archived|rho0.8|m2 | eloundou | 0.4 [0.2, 0.8] | 0.8 [0.4, 1.2] | 0.5 [0.2, 0.9] | 8.4 [7.2, 9.7] | 8.9 [5.1, 14.3] (n = 168) | 1.9 [1.4, 2.7] |
| persistence | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.3 [0.1, 0.7] | 0.1 [0.0, 0.4] | 7.3 [6.2, 8.6] | 4.1 [1.5, 8.7] (n = 147) | 4.1 [3.3, 5.1] |
| persistence | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.4] | 0.8 [0.5, 1.3] | 0.2 [0.1, 0.5] | 12.2 [10.8, 13.7] | 6.6 [3.8, 10.4] (n = 244) | 2.9 [2.2, 3.7] |
| persistence | weak|rho0|m2 | rps | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.4] | 3.8 [3.0, 4.7] | 1.3 [0.0, 7.2] (n = 75) | 2.1 [1.5, 2.8] |
| persistence | weak|rho0|m2 | eloundou | 0.4 [0.2, 0.8] | 0.4 [0.1, 0.7] | 0.4 [0.2, 0.8] | 7.4 [6.3, 8.7] | 4.7 [1.9, 9.4] (n = 149) | 1.9 [1.4, 2.7] |
| one_active | archived|rho0.8|m1 | rps | 2.6 [1.9, 3.4] | 0.1 [0.0, 0.3] | 1.7 [1.1, 2.3] | 0.9 [0.5, 1.4] | 5.6 [0.1, 27.3] (n = 18) | 97.4 [96.6, 98.1] |
| one_active | archived|rho0.8|m1 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 55.9 [53.7, 58.1] | 93.3 [91.7, 94.7] (n = 1118) | 13.0 [11.6, 14.6] |
| one_active | archived|rho0.8|m2 | rps | 1.6 [1.1, 2.3] | 0.1 [0.0, 0.3] | 1.5 [1.0, 2.1] | 0.7 [0.4, 1.2] | 7.1 [0.2, 33.9] (n = 14) | 98.4 [97.7, 98.9] |
| one_active | archived|rho0.8|m2 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 28.1 [26.1, 30.1] | 66.3 [62.2, 70.2] (n = 561) | 2.5 [1.9, 3.3] |
| one_active | weak|rho0|m1 | rps | 1.6 [1.1, 2.2] | 0.1 [0.0, 0.3] | 1.4 [0.9, 2.0] | 0.6 [0.3, 1.0] | 8.3 [0.2, 38.5] (n = 12) | 98.5 [97.8, 98.9] |
| one_active | weak|rho0|m1 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 41.9 [39.7, 44.0] | 40.1 [36.8, 43.6] (n = 837) | 2.5 [1.9, 3.3] |
| one_active | weak|rho0|m2 | rps | 2.1 [1.5, 2.8] | 0.0 [0.0, 0.2] | 2.1 [1.5, 2.8] | 1.1 [0.7, 1.6] | 0.0 [0.0, 16.1] (n = 21) | 97.9 [97.2, 98.5] |
| one_active | weak|rho0|m2 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 20.3 [18.6, 22.2] | 31.4 [27.0, 36.2] (n = 407) | 0.8 [0.5, 1.3] |
| opposite_signs | archived|rho0.8|m1 | rps | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 33.3 [0.8, 90.6] (n = 3) | 0.2 [0.1, 0.6] |
| opposite_signs | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.4] | 1.4 [0.9, 2.0] | 0.1 [0.0, 0.4] | 15.3 [13.8, 17.0] | 9.1 [6.1, 12.9] (n = 307) | 0.2 [0.1, 0.6] |
| opposite_signs | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 33.3 [0.8, 90.6] (n = 3) | 0.0 [0.0, 0.2] |
| opposite_signs | archived|rho0.8|m2 | eloundou | 0.4 [0.2, 0.8] | 0.8 [0.4, 1.2] | 0.5 [0.2, 0.9] | 8.4 [7.2, 9.7] | 8.9 [5.1, 14.3] (n = 168) | 0.0 [0.0, 0.2] |
| opposite_signs | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | 0.1 [0.0, 0.4] |
| opposite_signs | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.4] | 0.8 [0.5, 1.3] | 0.2 [0.1, 0.5] | 12.2 [10.8, 13.7] | 6.6 [3.8, 10.4] (n = 244) | 0.1 [0.0, 0.4] |
| opposite_signs | weak|rho0|m2 | rps | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 0.2 [0.1, 0.6] | 0.0 [0.0, 52.2] (n = 5) | 0.0 [0.0, 0.2] |
| opposite_signs | weak|rho0|m2 | eloundou | 0.4 [0.2, 0.8] | 0.4 [0.1, 0.7] | 0.4 [0.2, 0.8] | 7.4 [6.3, 8.7] | 4.7 [1.9, 9.4] (n = 149) | 0.0 [0.0, 0.2] |
| curvature_up | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 8.2 [7.1, 9.5] | 21.8 [15.8, 28.9] (n = 165) | — |
| curvature_up | archived|rho0.8|m1 | eloundou | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 9.1 [7.9, 10.4] | 34.6 [27.7, 42.0] (n = 182) | — |
| curvature_up | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 5.2 [4.3, 6.3] | 11.5 [6.1, 19.3] (n = 104) | — |
| curvature_up | archived|rho0.8|m2 | eloundou | 0.3 [0.1, 0.7] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 5.8 [4.8, 6.9] | 19.1 [12.4, 27.5] (n = 115) | — |
| curvature_up | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 7.8 [6.7, 9.1] | 11.5 [7.0, 17.6] (n = 156) | — |
| curvature_up | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.4] | 0.4 [0.1, 0.7] | 0.0 [0.0, 0.2] | 8.2 [7.0, 9.4] | 17.2 [11.7, 23.9] (n = 163) | — |
| curvature_up | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 4.0 [3.2, 5.0] | 9.9 [4.4, 18.5] (n = 81) | — |
| curvature_up | weak|rho0|m2 | eloundou | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 5.0 [4.0, 6.0] | 10.1 [5.0, 17.8] (n = 99) | — |
| curvature_down | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 97.5] (n = 1) | — |
| curvature_down | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 0.0 [0.0, 60.2] (n = 4) | — |
| curvature_down | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 97.5] (n = 1) | — |
| curvature_down | archived|rho0.8|m2 | eloundou | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.6 [0.3, 1.0] | 0.0 [0.0, 26.5] (n = 12) | — |
| curvature_down | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| curvature_down | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.3 [0.1, 0.7] | 0.0 [0.0, 45.9] (n = 6) | — |
| curvature_down | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 97.5] (n = 1) | — |
| curvature_down | weak|rho0|m2 | eloundou | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.7 [0.4, 1.2] | 7.1 [0.2, 33.9] (n = 14) | — |
| pace | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 11.1 [9.8, 12.6] | 14.0 [9.7, 19.2] (n = 222) | 0.9 [0.6, 1.5] |
| pace | archived|rho0.8|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 22.1 [20.3, 23.9] | 24.7 [20.8, 29.0] (n = 441) | 0.5 [0.2, 0.9] |
| pace | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 6.6 [5.5, 7.7] | 10.7 [6.0, 17.3] (n = 131) | 0.1 [0.0, 0.3] |
| pace | archived|rho0.8|m2 | eloundou | 0.2 [0.1, 0.5] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.5] | 12.2 [10.8, 13.8] | 18.4 [13.7, 23.8] (n = 245) | 0.3 [0.1, 0.7] |
| pace | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 10.0 [8.7, 11.3] | 6.0 [3.2, 10.3] (n = 199) | 0.3 [0.1, 0.7] |
| pace | weak|rho0|m1 | eloundou | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 16.5 [14.9, 18.2] | 12.4 [9.1, 16.5] (n = 330) | 0.2 [0.1, 0.5] |
| pace | weak|rho0|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 5.0 [4.1, 6.0] | 6.0 [2.2, 12.6] (n = 100) | 0.1 [0.0, 0.3] |
| pace | weak|rho0|m2 | eloundou | 0.2 [0.1, 0.6] | 0.0 [0.0, 0.2] | 0.2 [0.1, 0.6] | 9.6 [8.3, 11.0] | 7.8 [4.4, 12.6] (n = 192) | 0.0 [0.0, 0.2] |
| attain_step1_pos | archived|rho0.8|m1 | rps | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] | 24.1 [22.3, 26.1] | 33.3 [29.1, 37.7] (n = 483) | — |
| attain_step1_pos | archived|rho0.8|m1 | eloundou | 0.5 [0.2, 0.9] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 35.5 [33.4, 37.6] | 50.1 [46.4, 53.9] (n = 710) | — |
| attain_step1_pos | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 13.0 [11.6, 14.6] | 16.5 [12.2, 21.6] (n = 260) | — |
| attain_step1_pos | archived|rho0.8|m2 | eloundou | 0.6 [0.3, 1.0] | 0.4 [0.1, 0.7] | 0.1 [0.0, 0.4] | 18.4 [16.7, 20.2] | 28.8 [24.2, 33.7] (n = 368) | — |
| attain_step1_pos | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 18.5 [16.8, 20.3] | 13.5 [10.2, 17.4] (n = 370) | — |
| attain_step1_pos | weak|rho0|m1 | eloundou | 0.7 [0.4, 1.2] | 0.5 [0.3, 1.0] | 0.2 [0.1, 0.6] | 27.0 [25.0, 29.0] | 18.6 [15.4, 22.1] (n = 539) | — |
| attain_step1_pos | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 9.5 [8.3, 10.9] | 9.5 [5.7, 14.6] (n = 190) | — |
| attain_step1_pos | weak|rho0|m2 | eloundou | 0.7 [0.3, 1.1] | 0.7 [0.3, 1.1] | 0.1 [0.0, 0.4] | 14.0 [12.5, 15.6] | 13.6 [9.8, 18.1] (n = 280) | — |
| attain_step1_neg | archived|rho0.8|m1 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | archived|rho0.8|m1 | eloundou | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | archived|rho0.8|m2 | eloundou | 0.7 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | weak|rho0|m1 | eloundou | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step1_neg | weak|rho0|m2 | eloundou | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |
| attain_step2_pos | archived|rho0.8|m1 | rps | 0.1 [0.0, 0.4] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] | 13.1 [11.6, 14.6] | 26.8 [21.5, 32.6] (n = 261) | — |
| attain_step2_pos | archived|rho0.8|m1 | eloundou | 0.5 [0.2, 0.9] | 0.4 [0.2, 0.9] | 0.0 [0.0, 0.2] | 40.0 [37.8, 42.2] | 52.9 [49.3, 56.4] (n = 800) | — |
| attain_step2_pos | archived|rho0.8|m2 | rps | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 7.1 [6.1, 8.4] | 14.7 [9.3, 21.6] (n = 143) | — |
| attain_step2_pos | archived|rho0.8|m2 | eloundou | 0.6 [0.3, 1.0] | 0.4 [0.1, 0.7] | 0.1 [0.0, 0.4] | 20.6 [18.8, 22.4] | 29.9 [25.5, 34.5] (n = 412) | — |
| attain_step2_pos | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 11.0 [9.7, 12.5] | 10.5 [6.7, 15.3] (n = 220) | — |
| attain_step2_pos | weak|rho0|m1 | eloundou | 0.7 [0.4, 1.2] | 0.6 [0.3, 1.0] | 0.2 [0.1, 0.6] | 29.8 [27.8, 31.9] | 19.1 [16.0, 22.5] (n = 596) | — |
| attain_step2_pos | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 5.6 [4.6, 6.7] | 8.9 [4.4, 15.8] (n = 112) | — |
| attain_step2_pos | weak|rho0|m2 | eloundou | 0.7 [0.3, 1.1] | 0.7 [0.3, 1.1] | 0.1 [0.0, 0.4] | 15.6 [14.0, 17.3] | 14.4 [10.7, 18.8] (n = 312) | — |
| attain_step2_neg | archived|rho0.8|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | archived|rho0.8|m1 | eloundou | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | archived|rho0.8|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 97.5] (n = 1) | — |
| attain_step2_neg | archived|rho0.8|m2 | eloundou | 0.8 [0.4, 1.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | weak|rho0|m1 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | weak|rho0|m1 | eloundou | 0.9 [0.5, 1.4] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | n/a (n = 0) | — |
| attain_step2_neg | weak|rho0|m2 | rps | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.3] | 0.0 [0.0, 97.5] (n = 1) | — |
| attain_step2_neg | weak|rho0|m2 | eloundou | 0.8 [0.5, 1.3] | 0.0 [0.0, 0.2] | 0.0 [0.0, 0.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 84.2] (n = 2) | — |

## Coverage of 97.5% intervals (main seed, primary; paths satisfying each M)

| Configuration | Design | Stud. | Exposure | step1 M0 | step1 0.5M̄ | step2 M0 | step2 0.5M̄ |
|---|---|---|---|---|---|---|---|
| global_null | archived|rho0.8|m1 | CRV1 | rps | 97.5 | 100.0 | 97.9 | 100.0 |
| global_null | archived|rho0.8|m1 | CRV1 | eloundou | 96.0 | 100.0 | 95.2 | 100.0 |
| global_null | archived|rho0.8|m1 | CRV3 | rps | 97.4 | 100.0 | 98.0 | 100.0 |
| global_null | archived|rho0.8|m1 | CRV3 | eloundou | 96.0 | 100.0 | 95.3 | 100.0 |
| global_null | archived|rho0.8|m2 | CRV1 | rps | 98.5 | 100.0 | 98.4 | 100.0 |
| global_null | archived|rho0.8|m2 | CRV1 | eloundou | 95.4 | 100.0 | 95.3 | 99.9 |
| global_null | archived|rho0.8|m2 | CRV3 | rps | 98.4 | 100.0 | 98.3 | 100.0 |
| global_null | archived|rho0.8|m2 | CRV3 | eloundou | 95.6 | 99.9 | 95.3 | 99.8 |
| global_null | weak|rho0|m1 | CRV1 | rps | 98.4 | 100.0 | 98.0 | 100.0 |
| global_null | weak|rho0|m1 | CRV1 | eloundou | 96.2 | 100.0 | 96.7 | 99.4 |
| global_null | weak|rho0|m1 | CRV3 | rps | 98.5 | 100.0 | 98.2 | 100.0 |
| global_null | weak|rho0|m1 | CRV3 | eloundou | 96.5 | 100.0 | 96.7 | 99.4 |
| global_null | weak|rho0|m2 | CRV1 | rps | 98.4 | 100.0 | 98.0 | 100.0 |
| global_null | weak|rho0|m2 | CRV1 | eloundou | 96.4 | 99.8 | 96.4 | 98.8 |
| global_null | weak|rho0|m2 | CRV3 | rps | 97.9 | 100.0 | 97.9 | 100.0 |
| global_null | weak|rho0|m2 | CRV3 | eloundou | 95.8 | 99.8 | 96.3 | 99.0 |
| persistence | archived|rho0.8|m1 | CRV1 | rps | 97.5 | 100.0 | 97.9 | 100.0 |
| persistence | archived|rho0.8|m1 | CRV1 | eloundou | 96.0 | 100.0 | 95.2 | 100.0 |
| persistence | archived|rho0.8|m1 | CRV3 | rps | 97.4 | 100.0 | 98.0 | 100.0 |
| persistence | archived|rho0.8|m1 | CRV3 | eloundou | 96.0 | 100.0 | 95.3 | 100.0 |
| persistence | archived|rho0.8|m2 | CRV1 | rps | 98.5 | 100.0 | 98.4 | 100.0 |
| persistence | archived|rho0.8|m2 | CRV1 | eloundou | 95.4 | 100.0 | 95.3 | 99.9 |
| persistence | archived|rho0.8|m2 | CRV3 | rps | 98.4 | 100.0 | 98.3 | 100.0 |
| persistence | archived|rho0.8|m2 | CRV3 | eloundou | 95.6 | 99.9 | 95.3 | 99.8 |
| persistence | weak|rho0|m1 | CRV1 | rps | 98.4 | 100.0 | 98.0 | 100.0 |
| persistence | weak|rho0|m1 | CRV1 | eloundou | 96.2 | 100.0 | 96.7 | 99.4 |
| persistence | weak|rho0|m1 | CRV3 | rps | 98.5 | 100.0 | 98.2 | 100.0 |
| persistence | weak|rho0|m1 | CRV3 | eloundou | 96.5 | 100.0 | 96.7 | 99.4 |
| persistence | weak|rho0|m2 | CRV1 | rps | 98.4 | 100.0 | 98.0 | 100.0 |
| persistence | weak|rho0|m2 | CRV1 | eloundou | 96.4 | 99.8 | 96.4 | 98.8 |
| persistence | weak|rho0|m2 | CRV3 | rps | 97.9 | 100.0 | 97.9 | 100.0 |
| persistence | weak|rho0|m2 | CRV3 | eloundou | 95.8 | 99.8 | 96.3 | 99.0 |
| one_active | archived|rho0.8|m1 | CRV1 | rps | 97.5 | 100.0 | 97.9 | 100.0 |
| one_active | archived|rho0.8|m1 | CRV1 | eloundou | 96.0 | 100.0 | 95.2 | 100.0 |
| one_active | archived|rho0.8|m1 | CRV3 | rps | 97.4 | 100.0 | 98.0 | 100.0 |
| one_active | archived|rho0.8|m1 | CRV3 | eloundou | 96.0 | 100.0 | 95.3 | 100.0 |
| one_active | archived|rho0.8|m2 | CRV1 | rps | 98.5 | 100.0 | 98.4 | 100.0 |
| one_active | archived|rho0.8|m2 | CRV1 | eloundou | 95.4 | 100.0 | 95.3 | 99.9 |
| one_active | archived|rho0.8|m2 | CRV3 | rps | 98.4 | 100.0 | 98.3 | 100.0 |
| one_active | archived|rho0.8|m2 | CRV3 | eloundou | 95.6 | 99.9 | 95.3 | 99.8 |
| one_active | weak|rho0|m1 | CRV1 | rps | 98.4 | 100.0 | 98.0 | 100.0 |
| one_active | weak|rho0|m1 | CRV1 | eloundou | 96.2 | 100.0 | 96.7 | 99.4 |
| one_active | weak|rho0|m1 | CRV3 | rps | 98.5 | 100.0 | 98.2 | 100.0 |
| one_active | weak|rho0|m1 | CRV3 | eloundou | 96.5 | 100.0 | 96.7 | 99.4 |
| one_active | weak|rho0|m2 | CRV1 | rps | 98.4 | 100.0 | 98.0 | 100.0 |
| one_active | weak|rho0|m2 | CRV1 | eloundou | 96.4 | 99.8 | 96.4 | 98.8 |
| one_active | weak|rho0|m2 | CRV3 | rps | 97.9 | 100.0 | 97.9 | 100.0 |
| one_active | weak|rho0|m2 | CRV3 | eloundou | 95.8 | 99.8 | 96.3 | 99.0 |
| curvature_up | archived|rho0.8|m1 | CRV1 | rps | — | 100.0 | — | 100.0 |
| curvature_up | archived|rho0.8|m1 | CRV1 | eloundou | — | 100.0 | — | 99.8 |
| curvature_up | archived|rho0.8|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| curvature_up | archived|rho0.8|m1 | CRV3 | eloundou | — | 100.0 | — | 100.0 |
| curvature_up | archived|rho0.8|m2 | CRV1 | rps | — | 100.0 | — | 99.9 |
| curvature_up | archived|rho0.8|m2 | CRV1 | eloundou | — | 99.7 | — | 99.5 |
| curvature_up | archived|rho0.8|m2 | CRV3 | rps | — | 100.0 | — | 99.9 |
| curvature_up | archived|rho0.8|m2 | CRV3 | eloundou | — | 99.7 | — | 99.5 |
| curvature_up | weak|rho0|m1 | CRV1 | rps | — | 100.0 | — | 100.0 |
| curvature_up | weak|rho0|m1 | CRV1 | eloundou | — | 99.9 | — | 99.2 |
| curvature_up | weak|rho0|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| curvature_up | weak|rho0|m1 | CRV3 | eloundou | — | 99.9 | — | 99.4 |
| curvature_up | weak|rho0|m2 | CRV1 | rps | — | 100.0 | — | 99.9 |
| curvature_up | weak|rho0|m2 | CRV1 | eloundou | — | 99.7 | — | 98.6 |
| curvature_up | weak|rho0|m2 | CRV3 | rps | — | 100.0 | — | 99.8 |
| curvature_up | weak|rho0|m2 | CRV3 | eloundou | — | 99.7 | — | 98.5 |
| attain_step1_pos | archived|rho0.8|m1 | CRV1 | rps | — | 100.0 | — | 100.0 |
| attain_step1_pos | archived|rho0.8|m1 | CRV1 | eloundou | — | 99.5 | — | 99.5 |
| attain_step1_pos | archived|rho0.8|m1 | CRV3 | rps | — | 99.8 | — | 99.9 |
| attain_step1_pos | archived|rho0.8|m1 | CRV3 | eloundou | — | 99.5 | — | 99.5 |
| attain_step1_pos | archived|rho0.8|m2 | CRV1 | rps | — | 100.0 | — | 99.8 |
| attain_step1_pos | archived|rho0.8|m2 | CRV1 | eloundou | — | 99.4 | — | 99.1 |
| attain_step1_pos | archived|rho0.8|m2 | CRV3 | rps | — | 99.9 | — | 99.7 |
| attain_step1_pos | archived|rho0.8|m2 | CRV3 | eloundou | — | 99.4 | — | 99.2 |
| attain_step1_pos | weak|rho0|m1 | CRV1 | rps | — | 100.0 | — | 99.9 |
| attain_step1_pos | weak|rho0|m1 | CRV1 | eloundou | — | 99.2 | — | 99.2 |
| attain_step1_pos | weak|rho0|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| attain_step1_pos | weak|rho0|m1 | CRV3 | eloundou | — | 99.3 | — | 99.2 |
| attain_step1_pos | weak|rho0|m2 | CRV1 | rps | — | 99.8 | — | 99.9 |
| attain_step1_pos | weak|rho0|m2 | CRV1 | eloundou | — | 99.2 | — | 98.4 |
| attain_step1_pos | weak|rho0|m2 | CRV3 | rps | — | 99.9 | — | 99.8 |
| attain_step1_pos | weak|rho0|m2 | CRV3 | eloundou | — | 99.2 | — | 98.3 |
| attain_step2_neg | archived|rho0.8|m1 | CRV1 | rps | — | 100.0 | — | 99.9 |
| attain_step2_neg | archived|rho0.8|m1 | CRV1 | eloundou | — | 99.4 | — | 99.5 |
| attain_step2_neg | archived|rho0.8|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| attain_step2_neg | archived|rho0.8|m1 | CRV3 | eloundou | — | 99.2 | — | 99.5 |
| attain_step2_neg | archived|rho0.8|m2 | CRV1 | rps | — | 99.9 | — | 99.9 |
| attain_step2_neg | archived|rho0.8|m2 | CRV1 | eloundou | — | 99.1 | — | 98.9 |
| attain_step2_neg | archived|rho0.8|m2 | CRV3 | rps | — | 99.9 | — | 99.9 |
| attain_step2_neg | archived|rho0.8|m2 | CRV3 | eloundou | — | 99.2 | — | 99.1 |
| attain_step2_neg | weak|rho0|m1 | CRV1 | rps | — | 100.0 | — | 100.0 |
| attain_step2_neg | weak|rho0|m1 | CRV1 | eloundou | — | 99.2 | — | 98.9 |
| attain_step2_neg | weak|rho0|m1 | CRV3 | rps | — | 100.0 | — | 100.0 |
| attain_step2_neg | weak|rho0|m1 | CRV3 | eloundou | — | 99.1 | — | 98.9 |
| attain_step2_neg | weak|rho0|m2 | CRV1 | rps | — | 100.0 | — | 99.8 |
| attain_step2_neg | weak|rho0|m2 | CRV1 | eloundou | — | 98.9 | — | 98.6 |
| attain_step2_neg | weak|rho0|m2 | CRV3 | rps | — | 100.0 | — | 99.8 |
| attain_step2_neg | weak|rho0|m2 | CRV3 | eloundou | — | 98.9 | — | 98.7 |

## 80%-power detectable effects (%, primary, no gate, zero drift)

| Step | M | Exposure | CRV1 archived|rho0.8|m1 | CRV1 archived|rho0.8|m2 | CRV1 weak|rho0|m1 | CRV1 weak|rho0|m2 | CRV3 archived|rho0.8|m1 | CRV3 archived|rho0.8|m2 | CRV3 weak|rho0|m1 | CRV3 weak|rho0|m2 |
|---|---|---|---|---|---|---|---|---|---|---|
| step1 | 0.0 M̄ | rps | 40.9 | 78.2 | 54.8 | 107.2 | 58.8 | 127.5 | 83.4 | 194.9 |
| step1 | 0.0 M̄ | eloundou | 17.4 | 29.4 | 22.7 | 38.0 | 18.8 | 32.5 | 24.9 | 42.8 |
| step1 | 0.5 M̄ | rps | 69.0 | 122.5 | 93.1 | 182.6 | 88.4 | 184.9 | 129.9 | 313.0 |
| step1 | 0.5 M̄ | eloundou | 29.2 | 41.9 | 36.7 | 55.6 | 32.2 | 48.9 | 42.1 | 66.1 |
| step2 | 0.0 M̄ | rps | 12.6 | 26.0 | 36.1 | 68.2 | 18.7 | 40.6 | 54.5 | 114.6 |
| step2 | 0.0 M̄ | eloundou | 5.5 | 10.6 | 16.4 | 26.4 | 6.1 | 11.8 | 18.3 | 29.9 |
| step2 | 0.5 M̄ | rps | 19.9 | 34.9 | 44.7 | 77.9 | 25.1 | 49.9 | 63.1 | 128.3 |
| step2 | 0.5 M̄ | eloundou | 8.7 | 13.6 | 18.9 | 28.9 | 10.2 | 16.4 | 21.7 | 33.8 |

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
| attain_step1_pos | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +4.434 | 0.890 | +17.41, +13.20, +5.53, +4.45 | +17.41, +13.20, +5.53, +4.45 | +18.69, +15.12, +6.06, +5.10 |
| attain_step1_pos | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | +2.007 | 0.370 | +9.24, +6.85, +2.85, +1.99 | +9.24, +6.85, +2.85, +1.99 | +1.59, -0.38, +0.32, -0.34 |
| attain_step1_neg | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | -4.434 | 0.890 | -17.41, -13.20, -5.53, -4.45 | -17.41, -13.20, -5.53, -4.45 | -18.69, -15.12, -6.06, -5.10 |
| attain_step1_neg | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | -2.007 | 0.370 | -9.24, -6.85, -2.85, -1.99 | -9.24, -6.85, -2.85, -1.99 | -1.59, +0.38, -0.32, +0.34 |
| attain_step2_pos | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | +3.900 | 0.890 | +11.68, +12.46, +4.28, +4.45 | +11.68, +12.46, +4.28, +4.45 | +10.16, +14.07, +4.20, +5.10 |
| attain_step2_pos | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | +2.038 | 0.370 | +9.95, +6.85, +3.03, +1.99 | +9.95, +6.85, +3.03, +1.99 | +6.39, +1.48, +1.49, -0.12 |
| attain_step2_neg | rps | +0.000 (+0.00%) | +0.000 (+0.00%) | -3.900 | 0.890 | -11.68, -12.46, -4.28, -4.45 | -11.68, -12.46, -4.28, -4.45 | -10.16, -14.07, -4.20, -5.10 |
| attain_step2_neg | eloundou | +0.000 (+0.00%) | +0.000 (+0.00%) | -2.038 | 0.370 | -9.95, -6.85, -3.03, -1.99 | -9.95, -6.85, -3.03, -1.99 | -6.39, -1.48, -1.49, +0.12 |

## Diagnostics

Interior versus endpoint maximum of the bias-aware critical value (tests of zero at 0.5 M̄): CRV1 larger in 12.4% of tests (max +12.7%), CRV3 in 17.9% (max +18.4%). Non-convex acceptance sets (coarse grid): CRV1 0.86%, CRV3 1.03%.

| Design | Exposure | Step | M | Simulated SD of estimate (log pts) | Mean CRV1 SE | Mean CRV3 SE |
|---|---|---|---|---|---|---|
| archived|rho0.8|m1 | rps | step1 | 0.0 | 0.0438 | 0.0341 | 0.0517 |
| archived|rho0.8|m1 | rps | step1 | 0.5 | 0.0483 | 0.0377 | 0.0577 |
| archived|rho0.8|m1 | rps | step2 | 0.0 | 0.0162 | 0.0115 | 0.0183 |
| archived|rho0.8|m1 | rps | step2 | 0.5 | 0.0177 | 0.0127 | 0.0200 |
| archived|rho0.8|m1 | eloundou | step1 | 0.0 | 0.0436 | 0.0349 | 0.0461 |
| archived|rho0.8|m1 | eloundou | step1 | 0.5 | 0.0437 | 0.0353 | 0.0467 |
| archived|rho0.8|m1 | eloundou | step2 | 0.0 | 0.0158 | 0.0119 | 0.0166 |
| archived|rho0.8|m1 | eloundou | step2 | 0.5 | 0.0162 | 0.0123 | 0.0171 |
| archived|rho0.8|m2 | rps | step1 | 0.0 | 0.0785 | 0.0555 | 0.0880 |
| archived|rho0.8|m2 | rps | step1 | 0.5 | 0.0888 | 0.0634 | 0.1009 |
| archived|rho0.8|m2 | rps | step2 | 0.0 | 0.0319 | 0.0220 | 0.0354 |
| archived|rho0.8|m2 | rps | step2 | 0.5 | 0.0346 | 0.0239 | 0.0384 |
| archived|rho0.8|m2 | eloundou | step1 | 0.0 | 0.0761 | 0.0573 | 0.0790 |
| archived|rho0.8|m2 | eloundou | step1 | 0.5 | 0.0774 | 0.0586 | 0.0811 |
| archived|rho0.8|m2 | eloundou | step2 | 0.0 | 0.0308 | 0.0229 | 0.0322 |
| archived|rho0.8|m2 | eloundou | step2 | 0.5 | 0.0317 | 0.0237 | 0.0333 |
| weak|rho0|m1 | rps | step1 | 0.0 | 0.0554 | 0.0433 | 0.0660 |
| weak|rho0|m1 | rps | step1 | 0.5 | 0.0666 | 0.0511 | 0.0784 |
| weak|rho0|m1 | rps | step2 | 0.0 | 0.0393 | 0.0309 | 0.0472 |
| weak|rho0|m1 | rps | step2 | 0.5 | 0.0411 | 0.0322 | 0.0492 |
| weak|rho0|m1 | eloundou | step1 | 0.0 | 0.0538 | 0.0440 | 0.0585 |
| weak|rho0|m1 | eloundou | step1 | 0.5 | 0.0579 | 0.0479 | 0.0641 |
| weak|rho0|m1 | eloundou | step2 | 0.0 | 0.0417 | 0.0333 | 0.0440 |
| weak|rho0|m1 | eloundou | step2 | 0.5 | 0.0422 | 0.0338 | 0.0448 |
| weak|rho0|m2 | rps | step1 | 0.0 | 0.0998 | 0.0713 | 0.1128 |
| weak|rho0|m2 | rps | step1 | 0.5 | 0.1232 | 0.0870 | 0.1382 |
| weak|rho0|m2 | rps | step2 | 0.0 | 0.0690 | 0.0497 | 0.0786 |
| weak|rho0|m2 | rps | step2 | 0.5 | 0.0723 | 0.0519 | 0.0823 |
| weak|rho0|m2 | eloundou | step1 | 0.0 | 0.0940 | 0.0726 | 0.1004 |
| weak|rho0|m2 | eloundou | step1 | 0.5 | 0.1031 | 0.0809 | 0.1123 |
| weak|rho0|m2 | eloundou | step2 | 0.0 | 0.0695 | 0.0527 | 0.0723 |
| weak|rho0|m2 | eloundou | step2 | 0.5 | 0.0700 | 0.0534 | 0.0734 |

## B = 999 versus B = 9,999 on borderline tests

79 borderline tests (zero within 0.05 SE of a 97.5% endpoint) on 60 panels: zero-excluded decision agrees in 55.7% (excluded 47 at 999, 30 at 9,999); endpoint change in SE units median 0.075, 90th percentile 0.487, max 7.356.

## Joint-outcome sensitivity (400 panels; both exposures' paths in one outcome)

| Configuration | Design | CRV1 false labels | CRV3 false labels |
|---|---|---|---|
| persistence | archived|rho0.8|m1 | 2.5 [1.2, 4.5] | 2.5 [1.2, 4.5] |
| persistence | archived|rho0.8|m2 | 2.0 [0.9, 3.9] | 2.0 [0.9, 3.9] |
| persistence | weak|rho0|m1 | 1.2 [0.4, 2.9] | 0.8 [0.2, 2.2] |
| persistence | weak|rho0|m2 | 1.5 [0.6, 3.2] | 1.5 [0.6, 3.2] |
| one_active | archived|rho0.8|m1 | 0.8 [0.2, 2.2] | 0.5 [0.1, 1.8] |
| one_active | archived|rho0.8|m2 | 1.0 [0.3, 2.5] | 0.5 [0.1, 1.8] |
| one_active | weak|rho0|m1 | 1.2 [0.4, 2.9] | 0.0 [0.0, 0.9] |
| one_active | weak|rho0|m2 | 1.0 [0.3, 2.5] | 0.8 [0.2, 2.2] |
| opposite_signs | archived|rho0.8|m1 | 1.5 [0.6, 3.2] | 1.2 [0.4, 2.9] |
| opposite_signs | archived|rho0.8|m2 | 1.8 [0.7, 3.6] | 1.5 [0.6, 3.2] |
| opposite_signs | weak|rho0|m1 | 1.0 [0.3, 2.5] | 1.0 [0.3, 2.5] |
| opposite_signs | weak|rho0|m2 | 1.0 [0.3, 2.5] | 1.2 [0.4, 2.9] |
| curvature_up | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_up | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| curvature_up | weak|rho0|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_up | weak|rho0|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| curvature_down | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| curvature_down | archived|rho0.8|m2 | 0.5 [0.1, 1.8] | 0.5 [0.1, 1.8] |
| curvature_down | weak|rho0|m1 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| curvature_down | weak|rho0|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| pace | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| pace | archived|rho0.8|m2 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| pace | weak|rho0|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| pace | weak|rho0|m2 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| attain_step1_pos | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| attain_step1_pos | archived|rho0.8|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step1_pos | weak|rho0|m1 | 0.5 [0.1, 1.8] | 0.0 [0.0, 0.9] |
| attain_step1_pos | weak|rho0|m2 | 0.2 [0.0, 1.4] | 0.0 [0.0, 0.9] |
| attain_step1_neg | archived|rho0.8|m1 | 0.0 [0.0, 0.9] | 0.0 [0.0, 0.9] |
| attain_step1_neg | archived|rho0.8|m2 | 0.5 [0.1, 1.8] | 0.5 [0.1, 1.8] |
| attain_step1_neg | weak|rho0|m1 | 0.2 [0.0, 1.4] | 0.5 [0.1, 1.8] |
| attain_step1_neg | weak|rho0|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step2_pos | archived|rho0.8|m1 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step2_pos | archived|rho0.8|m2 | 0.5 [0.1, 1.8] | 0.8 [0.2, 2.2] |
| attain_step2_pos | weak|rho0|m1 | 1.2 [0.4, 2.9] | 0.8 [0.2, 2.2] |
| attain_step2_pos | weak|rho0|m2 | 0.5 [0.1, 1.8] | 0.0 [0.0, 0.9] |
| attain_step2_neg | archived|rho0.8|m1 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |
| attain_step2_neg | archived|rho0.8|m2 | 0.5 [0.1, 1.8] | 0.5 [0.1, 1.8] |
| attain_step2_neg | weak|rho0|m1 | 0.2 [0.0, 1.4] | 0.5 [0.1, 1.8] |
| attain_step2_neg | weak|rho0|m2 | 0.2 [0.0, 1.4] | 0.2 [0.0, 1.4] |

Worst pre-registered configuration: CRV1 2.5% (persistence, archived|rho0.8|m1), CRV3 2.5% (persistence, archived|rho0.8|m1).

