# P18b v3 trend bounds, bands and frozen look-2 weights (exploratory, not pre-registered (v3: relabelled trend bounds, sector bands, frozen look-2 weights))

Sector wild bootstrap-t, 12 clusters, CRV1 by sector, B = 9,999, seed 20261207. % per IQR; endpoints converted. pad = symmetric bootstrap-t interval widened by the worst-case bias (v2 rule); fold = bias-aware critical value max(q|t*+r|, q|t*-r|), r = bias/SE (v3 rule). Weights chosen under the industry Σ.

## 1. Table 9b, relabelled

| Cell | Estimator (drift leads) | M̄ calibration | Target | M/M̄ | Center | 95% pad | 95% fold | 97.5% fold | 90% fold |
|---|---|---|---|---|---|---|---|---|---|
| rps_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +5.60 | +0.7 to +10.7 | +0.7 to +10.7 | +0.1 to +11.4 | +1.5 to +9.9 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +5.28 | -8.8 to +21.6 | -7.6 to +19.9 | -8.9 to +21.8 | -5.7 to +17.6 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | +5.28 | -11.5 to +25.2 | -10.1 to +23.3 | -11.6 to +25.4 | -8.2 to +20.7 |
| rps_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +5.60 | +0.7 to +10.7 | +0.7 to +10.7 | +0.1 to +11.4 | +1.5 to +9.9 |
| rps_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | +5.28 | -10.1 to +23.2 | -8.7 to +21.4 | -10.1 to +23.3 | -6.7 to +18.8 |
| rps_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | +5.28 | -13.8 to +28.6 | -12.5 to +26.6 | -13.9 to +28.8 | -10.6 to +24.0 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +8.31 | +2.8 to +14.1 | +2.8 to +14.1 | +2.2 to +14.8 | +3.6 to +13.2 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +6.04 | -9.7 to +24.5 | -8.4 to +22.7 | -9.8 to +24.7 | -6.4 to +20.1 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +6.04 | -14.4 to +31.3 | -13.1 to +29.5 | -14.5 to +31.5 | -11.2 to +26.7 |
| rps_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +8.31 | +2.8 to +14.1 | +2.8 to +14.1 | +2.2 to +14.8 | +3.6 to +13.2 |
| rps_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +6.04 | -11.8 to +27.6 | -10.6 to +25.7 | -12.0 to +27.7 | -8.6 to +23.0 |
| rps_wls | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +6.04 | -18.4 to +37.8 | -17.2 to +35.9 | -18.5 to +38.0 | -15.4 to +32.9 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +5.54 | +1.0 to +10.3 | +1.0 to +10.3 | +0.4 to +10.9 | +1.6 to +9.7 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | +7.26 | -15.6 to +36.3 | -13.9 to +33.7 | -15.9 to +36.8 | -10.9 to +29.1 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | +7.26 | -19.5 to +42.9 | -17.2 to +39.0 | -19.6 to +43.1 | -14.3 to +34.2 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +8.57 | +3.5 to +13.9 | +3.5 to +13.9 | +3.0 to +14.4 | +4.2 to +13.2 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | +9.05 | -18.8 to +46.4 | -16.5 to +42.5 | -19.1 to +47.2 | -13.3 to +37.1 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | +9.05 | -25.0 to +58.6 | -22.9 to +54.3 | -25.2 to +58.9 | -19.8 to +48.2 |
| rps_wls | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +6.09 | -3.0 to +16.0 | -3.0 to +16.0 | -4.7 to +18.1 | -1.0 to +13.7 |
| rps_wls | gls_line_2015_19 | none | y2025 | 0.0 | +7.28 | +0.8 to +14.2 | +0.8 to +14.2 | -0.3 to +15.4 | +2.2 to +12.6 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +2.68 | -0.7 to +6.2 | -0.7 to +6.2 | -1.0 to +6.5 | -0.4 to +5.8 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +2.15 | -8.0 to +13.4 | -7.1 to +12.4 | -8.0 to +13.4 | -6.2 to +11.2 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | +2.13 | -12.3 to +19.0 | -11.5 to +17.9 | -12.5 to +19.3 | -10.7 to +16.8 |
| rps_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +2.68 | -0.7 to +6.2 | -0.7 to +6.2 | -1.0 to +6.5 | -0.4 to +5.8 |
| rps_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | +2.15 | -8.0 to +13.4 | -7.1 to +12.4 | -8.0 to +13.4 | -6.2 to +11.2 |
| rps_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | +2.13 | -12.3 to +19.0 | -11.5 to +17.9 | -12.5 to +19.3 | -10.7 to +16.8 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +3.86 | -1.1 to +9.1 | -1.1 to +9.1 | -1.8 to +9.8 | -0.4 to +8.3 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +2.77 | -12.6 to +20.9 | -11.7 to +19.6 | -12.6 to +20.9 | -10.6 to +18.2 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +2.73 | -20.1 to +32.0 | -19.3 to +30.8 | -20.2 to +32.2 | -18.3 to +29.1 |
| rps_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +3.86 | -1.1 to +9.1 | -1.1 to +9.1 | -1.8 to +9.8 | -0.4 to +8.3 |
| rps_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +2.77 | -12.6 to +20.9 | -11.7 to +19.6 | -12.6 to +20.9 | -10.6 to +18.2 |
| rps_equal | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +2.73 | -20.1 to +32.0 | -19.3 to +30.8 | -20.2 to +32.2 | -18.3 to +29.1 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +3.27 | -0.4 to +7.1 | -0.4 to +7.1 | -0.8 to +7.5 | +0.0 to +6.6 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | +1.96 | -10.4 to +16.0 | -9.5 to +14.9 | -10.4 to +16.0 | -8.6 to +13.7 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | +1.96 | -17.1 to +25.3 | -16.2 to +24.1 | -17.1 to +25.4 | -15.4 to +22.9 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +4.58 | -0.8 to +10.3 | -0.8 to +10.3 | -1.5 to +11.0 | -0.1 to +9.4 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | +2.48 | -15.7 to +24.5 | -14.9 to +23.3 | -15.7 to +24.5 | -13.4 to +21.2 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | +2.48 | -26.0 to +41.9 | -25.3 to +40.6 | -26.0 to +42.0 | -24.0 to +38.2 |
| rps_equal | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +2.45 | -1.3 to +6.4 | -1.3 to +6.4 | -1.8 to +6.9 | -0.7 to +5.7 |
| rps_equal | gls_line_2015_19 | none | y2025 | 0.0 | +3.22 | -0.9 to +7.5 | -0.9 to +7.5 | -1.5 to +8.2 | -0.2 to +6.8 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +3.47 | +0.4 to +6.6 | +0.4 to +6.6 | -0.1 to +7.2 | +1.0 to +6.1 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +6.47 | -1.7 to +15.3 | -0.1 to +13.5 | -1.6 to +14.9 | +0.8 to +12.6 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | +6.49 | -4.4 to +18.6 | -2.0 to +15.7 | -4.5 to +18.7 | -1.1 to +14.5 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +3.47 | +0.4 to +6.6 | +0.4 to +6.6 | -0.1 to +7.2 | +1.0 to +6.1 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | +6.56 | -2.7 to +16.7 | -0.6 to +14.2 | -2.3 to +16.1 | +0.2 to +13.4 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | +6.42 | -4.6 to +18.7 | -3.3 to +17.2 | -4.7 to +18.8 | -1.8 to +15.3 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +6.03 | +3.7 to +8.4 | +3.7 to +8.4 | +3.3 to +8.9 | +4.0 to +8.0 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +8.75 | -0.8 to +19.2 | +0.4 to +17.7 | -0.8 to +18.6 | +2.0 to +16.4 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +8.73 | -4.0 to +23.2 | -3.0 to +21.8 | -4.0 to +23.2 | -0.9 to +19.2 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +6.03 | +3.7 to +8.4 | +3.7 to +8.4 | +3.3 to +8.9 | +4.0 to +8.0 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +9.00 | -1.6 to +20.7 | -0.3 to +19.2 | -1.5 to +20.4 | +1.3 to +16.7 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +8.68 | -5.7 to +25.2 | -4.4 to +23.5 | -5.3 to +24.8 | -2.1 to +20.7 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +3.04 | +0.4 to +5.7 | +0.4 to +5.7 | +0.0 to +6.2 | +0.9 to +5.3 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | +6.15 | -5.7 to +19.5 | -4.6 to +18.1 | -5.1 to +18.4 | -3.6 to +17.5 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | +6.56 | -10.5 to +27.0 | -8.8 to +24.6 | -10.6 to +27.5 | -6.5 to +21.5 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +5.45 | +3.0 to +7.9 | +3.0 to +7.9 | +2.8 to +8.2 | +3.4 to +7.6 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | +8.24 | -5.1 to +23.5 | -4.0 to +22.0 | -4.6 to +22.5 | -3.1 to +21.6 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | +8.93 | -12.1 to +34.9 | -9.8 to +31.6 | -12.0 to +35.5 | -7.7 to +28.6 |
| eloundou_wls | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +3.61 | -1.1 to +8.5 | -1.1 to +8.5 | -1.7 to +9.2 | -0.5 to +7.9 |
| eloundou_wls | gls_line_2015_19 | none | y2025 | 0.0 | +4.43 | +1.1 to +7.9 | +1.1 to +7.9 | +0.7 to +8.3 | +1.6 to +7.4 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +1.12 | -0.3 to +2.6 | -0.3 to +2.6 | -0.5 to +2.8 | -0.1 to +2.3 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +0.25 | -5.6 to +6.5 | -5.3 to +6.2 | -5.6 to +7.1 | -5.0 to +5.7 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | -0.18 | -9.4 to +9.9 | -9.0 to +9.5 | -9.4 to +9.9 | -8.6 to +9.0 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +1.12 | -0.3 to +2.6 | -0.3 to +2.6 | -0.5 to +2.8 | -0.1 to +2.3 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | -0.18 | -7.8 to +8.1 | -7.4 to +7.7 | -7.5 to +8.6 | -7.0 to +7.1 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | -0.18 | -12.6 to +14.0 | -12.3 to +13.6 | -12.6 to +14.1 | -11.9 to +13.0 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +3.03 | +0.8 to +5.3 | +0.8 to +5.3 | +0.5 to +5.6 | +1.1 to +5.0 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +1.75 | -8.4 to +13.0 | -7.7 to +12.1 | -8.2 to +13.5 | -7.0 to +11.3 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +1.10 | -14.6 to +19.7 | -14.0 to +18.8 | -14.7 to +19.8 | -13.2 to +17.8 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +3.03 | +0.8 to +5.3 | +0.8 to +5.3 | +0.5 to +5.6 | +1.1 to +5.0 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +1.10 | -12.0 to +16.1 | -11.3 to +15.3 | -11.5 to +17.0 | -10.6 to +14.3 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +1.10 | -20.1 to +27.9 | -19.5 to +26.9 | -20.1 to +28.0 | -18.8 to +25.8 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +0.35 | -1.1 to +1.8 | -1.1 to +1.8 | -1.3 to +2.0 | -0.8 to +1.5 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | -1.07 | -9.7 to +8.4 | -9.2 to +7.7 | -9.7 to +8.4 | -8.5 to +7.0 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | -1.07 | -14.6 to +14.6 | -14.1 to +14.0 | -14.6 to +14.6 | -13.6 to +13.2 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +1.98 | -0.9 to +5.0 | -0.9 to +5.0 | -1.3 to +5.4 | -0.3 to +4.3 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | -0.26 | -14.3 to +16.1 | -13.4 to +14.9 | -14.3 to +16.1 | -12.5 to +13.7 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | -0.26 | -22.1 to +27.6 | -21.3 to +26.4 | -22.1 to +27.6 | -20.4 to +25.0 |
| eloundou_equal | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +0.02 | -1.5 to +1.6 | -1.5 to +1.6 | -1.7 to +1.8 | -1.2 to +1.3 |
| eloundou_equal | gls_line_2015_19 | none | y2025 | 0.0 | +1.41 | -1.2 to +4.1 | -1.2 to +4.1 | -1.5 to +4.4 | -0.9 to +3.8 |

## 2. Per-year sector bands (90%)

| Cell | Year | % | Pointwise 90% | Sup-t 90% | Pointwise 95% | Sup-t 95% |
|---|---|---|---|---|---|---|
| rps_wls | 2015 | +2.44 | -14.8 to +23.2 | -24.6 to +39.3 | -20.5 to +32.0 | -32.9 to +56.4 |
| rps_wls | 2016 | +3.09 | -11.1 to +19.5 | -20.4 to +33.6 | -15.9 to +26.3 | -27.9 to +47.3 |
| rps_wls | 2017 | +3.48 | -10.4 to +19.6 | -19.5 to +32.9 | -15.1 to +26.2 | -26.7 to +46.1 |
| rps_wls | 2018 | +4.17 | -8.9 to +19.1 | -16.4 to +29.8 | -13.5 to +25.5 | -23.1 to +41.1 |
| rps_wls | 2019 | +3.01 | -9.2 to +16.8 | -14.5 to +24.1 | -12.7 to +21.5 | -20.3 to +33.2 |
| rps_wls | 2020 | +2.74 | -7.1 to +13.6 | -12.1 to +20.1 | -8.8 to +15.7 | -17.2 to +27.4 |
| rps_wls | 2021 | +0.06 | -1.8 to +1.9 | -3.6 to +3.8 | -2.3 to +2.5 | -4.9 to +5.3 |
| rps_wls | 2023 | +5.07 | -3.9 to +14.9 | -4.8 to +16.0 | -8.2 to +20.2 | -8.3 to +20.4 |
| rps_wls | 2024 | +4.55 | -1.6 to +11.0 | -5.5 to +15.7 | -2.6 to +12.2 | -9.1 to +20.2 |
| rps_wls | 2025 | +5.86 | +0.6 to +11.4 | -4.9 to +17.9 | +0.1 to +12.0 | -8.7 to +22.8 |
| rps_equal | 2015 | -0.52 | -14.3 to +15.5 | -17.1 to +19.4 | -18.5 to +21.4 | -20.4 to +24.4 |
| rps_equal | 2016 | -0.24 | -9.0 to +9.3 | -12.7 to +14.0 | -11.5 to +12.4 | -15.3 to +17.5 |
| rps_equal | 2017 | -0.58 | -9.0 to +8.6 | -12.3 to +12.7 | -11.0 to +11.0 | -14.8 to +16.0 |
| rps_equal | 2018 | +0.71 | -8.0 to +10.2 | -10.5 to +13.3 | -10.3 to +13.1 | -12.8 to +16.3 |
| rps_equal | 2019 | -0.92 | -6.8 to +5.3 | -9.7 to +8.8 | -8.8 to +7.7 | -11.6 to +11.1 |
| rps_equal | 2020 | -0.62 | -6.3 to +5.4 | -10.2 to +10.0 | -7.6 to +6.9 | -12.2 to +12.5 |
| rps_equal | 2021 | -0.22 | -2.1 to +1.6 | -3.6 to +3.3 | -2.3 to +1.9 | -4.4 to +4.1 |
| rps_equal | 2023 | +1.74 | -0.1 to +3.6 | -1.4 to +4.9 | -0.5 to +4.0 | -2.1 to +5.7 |
| rps_equal | 2024 | +2.61 | +0.9 to +4.3 | -0.5 to +5.9 | +0.5 to +4.8 | -1.2 to +6.6 |
| rps_equal | 2025 | +3.43 | +0.6 to +6.3 | -1.6 to +8.7 | +0.1 to +6.9 | -2.6 to +9.9 |
| eloundou_wls | 2015 | -6.67 | -21.5 to +11.0 | -28.8 to +22.3 | -24.0 to +14.7 | -31.9 to +27.9 |
| eloundou_wls | 2016 | -4.93 | -19.4 to +12.1 | -26.3 to +22.6 | -21.6 to +15.4 | -29.3 to +27.9 |
| eloundou_wls | 2017 | -3.86 | -18.6 to +13.5 | -25.2 to +23.6 | -20.8 to +16.7 | -28.2 to +28.8 |
| eloundou_wls | 2018 | -2.24 | -15.5 to +13.1 | -21.6 to +21.9 | -17.5 to +15.9 | -24.4 to +26.4 |
| eloundou_wls | 2019 | -1.10 | -12.0 to +11.1 | -17.2 to +18.2 | -14.1 to +13.8 | -19.6 to +21.7 |
| eloundou_wls | 2020 | -0.88 | -10.9 to +10.2 | -15.8 to +16.6 | -12.9 to +12.9 | -18.0 to +19.8 |
| eloundou_wls | 2021 | -0.47 | -2.9 to +2.1 | -4.9 to +4.1 | -3.8 to +2.9 | -5.6 to +4.9 |
| eloundou_wls | 2023 | +4.86 | -2.4 to +12.7 | -3.6 to +14.0 | -3.9 to +14.5 | -4.9 to +15.6 |
| eloundou_wls | 2024 | +7.13 | +2.3 to +12.2 | -0.7 to +15.6 | +0.7 to +14.0 | -2.0 to +17.1 |
| eloundou_wls | 2025 | +10.14 | +5.4 to +15.1 | +2.1 to +18.8 | +4.6 to +15.9 | +0.9 to +20.3 |
| eloundou_equal | 2015 | -14.25 | -24.8 to -2.2 | -26.6 to +0.2 | -26.5 to -0.0 | -28.0 to +2.1 |
| eloundou_equal | 2016 | -12.66 | -21.7 to -2.5 | -24.5 to +1.0 | -23.8 to +0.2 | -25.7 to +2.7 |
| eloundou_equal | 2017 | -11.94 | -20.5 to -2.4 | -23.2 to +1.0 | -22.3 to -0.3 | -24.5 to +2.7 |
| eloundou_equal | 2018 | -9.31 | -17.1 to -0.8 | -19.0 to +1.6 | -18.1 to +0.5 | -20.1 to +2.9 |
| eloundou_equal | 2019 | -7.71 | -13.8 to -1.2 | -15.6 to +0.9 | -14.6 to -0.3 | -16.5 to +2.0 |
| eloundou_equal | 2020 | -6.51 | -12.3 to -0.3 | -14.7 to +2.5 | -12.8 to +0.2 | -15.6 to +3.6 |
| eloundou_equal | 2021 | -2.20 | -4.5 to +0.1 | -4.9 to +0.5 | -4.8 to +0.5 | -5.2 to +0.9 |
| eloundou_equal | 2023 | +0.45 | -0.2 to +1.1 | -0.8 to +1.7 | -0.3 to +1.2 | -0.9 to +1.9 |
| eloundou_equal | 2024 | +4.69 | +1.5 to +8.0 | +0.5 to +9.1 | +0.7 to +8.8 | -0.0 to +9.6 |
| eloundou_equal | 2025 | +8.07 | +4.1 to +12.2 | +2.4 to +14.0 | +3.2 to +13.2 | +1.8 to +14.8 |

## 3. Frozen look-2 weights (w on leads 2015–19; log-point estimator)

| Cell | Target | M/M̄ | M (pp/yr²) | w 2015..2019 | ‖P′g‖₁ | worst-case bias (pp) | SD industry / sector (pp) | cond (ridge) |
|---|---|---|---|---|---|---|---|---|
| rps_wls | step1_level_2026 | 0.0 | 0.000 | -0.186, -2.645, +4.521, -4.621, +3.015 | 27.04 | 0.00 | 2.08 / 2.55 | 4.4e+03 (0.0e+00) |
| rps_wls | step1_level_2026 | 0.5 | 0.890 | +0.000, -0.217, +0.435, -0.217, -1.333 | 14.22 | 12.65 | 5.08 / 6.44 | 4.4e+03 (0.0e+00) |
| rps_wls | step1_level_2026 | 1.0 | 1.780 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 24.92 | 5.18 / 6.56 | 4.4e+03 (0.0e+00) |
| rps_wls | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.047, -0.470, +0.621, -0.588, +0.466 | 7.96 | 0.00 | 0.48 / 1.88 | 4.4e+03 (0.0e+00) |
| rps_wls | step2_excess_increment_2026_minus_2025 | 0.5 | 0.890 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 4.45 | 1.05 / 2.18 | 4.4e+03 (0.0e+00) |
| rps_wls | step2_excess_increment_2026_minus_2025 | 1.0 | 1.780 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 8.90 | 1.05 / 2.18 | 4.4e+03 (0.0e+00) |
| rps_wls | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.403, -1.619, +3.047, -3.002, +2.268 | 18.48 | 0.00 | 1.53 / 1.75 | 4.4e+03 (0.0e+00) |
| rps_wls | secondary_pooled_2023_26 | 0.5 | 0.890 | +0.000, -0.000, +0.000, -0.000, -0.833 | 7.50 | 6.67 | 3.91 / 4.91 | 4.4e+03 (0.0e+00) |
| rps_wls | secondary_pooled_2023_26 | 1.0 | 1.780 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 13.35 | 3.91 / 4.91 | 4.4e+03 (0.0e+00) |
| rps_equal | step1_level_2026 | 0.0 | 0.000 | -0.661, -0.002, -0.439, -0.148, +1.142 | 25.76 | 0.00 | 2.74 / 2.47 | inf (2.7e-05) |
| rps_equal | step1_level_2026 | 0.5 | 1.457 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 20.39 | 4.06 / 3.48 | inf (2.7e-05) |
| rps_equal | step1_level_2026 | 1.0 | 2.913 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 40.78 | 4.06 / 3.48 | inf (2.7e-05) |
| rps_equal | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.122, -0.089, -0.055, +0.057, +0.147 | 7.68 | 0.00 | 2.26 / 1.84 | inf (2.7e-05) |
| rps_equal | step2_excess_increment_2026_minus_2025 | 0.5 | 1.457 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 7.28 | 2.35 / 1.97 | inf (2.7e-05) |
| rps_equal | step2_excess_increment_2026_minus_2025 | 1.0 | 2.913 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 14.57 | 2.35 / 1.97 | inf (2.7e-05) |
| rps_equal | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.351, -0.032, -0.384, -0.107, +0.833 | 14.84 | 0.00 | 1.94 / 1.69 | inf (2.7e-05) |
| rps_equal | secondary_pooled_2023_26 | 0.5 | 1.457 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 10.92 | 2.76 / 2.35 | inf (2.7e-05) |
| rps_equal | secondary_pooled_2023_26 | 1.0 | 2.913 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 21.85 | 2.76 / 2.35 | inf (2.7e-05) |
| eloundou_wls | step1_level_2026 | 0.0 | 0.000 | -0.949, -0.513, +0.230, -0.471, +2.152 | 31.70 | 0.00 | 2.97 / 1.68 | inf (1.2e-05) |
| eloundou_wls | step1_level_2026 | 0.5 | 0.370 | +0.000, -0.702, +1.404, -2.563, +1.148 | 18.42 | 6.81 | 4.24 / 4.45 | inf (1.2e-05) |
| eloundou_wls | step1_level_2026 | 1.0 | 0.739 | +0.000, -0.256, +0.512, -0.275, -1.307 | 14.29 | 10.57 | 5.46 / 5.86 | inf (1.2e-05) |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.269, -0.123, +0.032, +0.087, +0.372 | 9.54 | 0.00 | 1.83 / 1.46 | inf (1.2e-05) |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 0.5 | 0.370 | +0.000, -0.125, +0.249, -0.214, -0.215 | 5.30 | 1.96 | 2.10 / 1.99 | inf (1.2e-05) |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 1.0 | 0.739 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 3.70 | 2.16 / 2.08 | inf (1.2e-05) |
| eloundou_wls | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.743, -0.361, +0.144, -0.201, +1.649 | 20.82 | 0.00 | 2.18 / 1.37 | inf (1.2e-05) |
| eloundou_wls | secondary_pooled_2023_26 | 0.5 | 0.370 | +0.000, -0.549, +1.097, -1.940, +1.022 | 10.83 | 4.00 | 3.14 / 3.19 | inf (1.2e-05) |
| eloundou_wls | secondary_pooled_2023_26 | 1.0 | 0.739 | +0.000, -0.213, +0.425, -0.217, -0.827 | 7.72 | 5.71 | 4.03 / 4.29 | inf (1.2e-05) |
| eloundou_equal | step1_level_2026 | 0.0 | 0.000 | -0.885, +0.310, -0.124, -0.340, +0.771 | 24.89 | 0.00 | 2.55 / 1.57 | inf (2.3e-05) |
| eloundou_equal | step1_level_2026 | 0.5 | 1.057 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 14.79 | 3.58 / 2.99 | inf (2.3e-05) |
| eloundou_equal | step1_level_2026 | 1.0 | 2.113 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 29.58 | 3.58 / 2.99 | inf (2.3e-05) |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.175, +0.029, -0.033, -0.021, +0.099 | 7.39 | 0.00 | 1.97 / 2.17 | inf (2.3e-05) |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 0.5 | 1.057 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 5.28 | 2.04 / 2.27 | inf (2.3e-05) |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 1.0 | 2.113 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 10.57 | 2.04 / 2.27 | inf (2.3e-05) |
| eloundou_equal | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.559, +0.216, -0.103, -0.254, +0.550 | 14.41 | 0.00 | 1.79 / 0.74 | inf (2.3e-05) |
| eloundou_equal | secondary_pooled_2023_26 | 0.5 | 1.057 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 7.92 | 2.42 / 1.71 | inf (2.3e-05) |
| eloundou_equal | secondary_pooled_2023_26 | 1.0 | 2.113 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 15.85 | 2.42 / 1.71 | inf (2.3e-05) |

## 4. Detectable effects, 80% power, true bias zero (% per IQR; approximate 2026 covariance)

| Cell | Step | M = 0: 2.5% fold (5%) | M = 0.5 M̄: 2.5% fold (5%) | M = 0.5 M̄: 2.5% pad (v2 rule) |
|---|---|---|---|---|
| rps_wls | step1_level_2026 | 10.0 (9.3) | 56.8 (50.7) | 65.3 |
| rps_wls | step2_excess_increment_2026_minus_2025 | 5.7 (5.3) | 12.7 (11.3) | 13.4 |
| rps_equal | step1_level_2026 | 9.5 (8.7) | 37.5 (35.8) | 38.6 |
| rps_equal | step2_excess_increment_2026_minus_2025 | 8.5 (7.8) | 14.4 (13.3) | 15.3 |
| eloundou_wls | step1_level_2026 | 5.0 (4.6) | 26.3 (23.7) | 28.3 |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 7.2 (6.6) | 10.9 (9.4) | 11.7 |
| eloundou_equal | step1_level_2026 | 6.1 (5.5) | 28.5 (26.8) | 30.1 |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 9.2 (8.5) | 14.6 (13.4) | 15.7 |
