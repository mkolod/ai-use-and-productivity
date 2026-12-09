# P18b v3 trend bounds, bands and frozen look-2 weights (exploratory, not pre-registered (v3: relabelled trend bounds, sector bands, frozen look-2 weights))

Sector wild bootstrap-t, 12 clusters, CRV1 by sector, B = 199, seed 20261207. % per IQR; endpoints converted. pad = symmetric bootstrap-t interval widened by the worst-case bias (v2 rule); fold = bias-aware critical value max(q|t*+r|, q|t*-r|), r = bias/SE (v3 rule). Weights chosen under the industry Σ.

## 1. Table 9b, relabelled

| Cell | Estimator (drift leads) | M̄ calibration | Target | M/M̄ | Center | 95% pad | 95% fold | 97.5% fold | 90% fold |
|---|---|---|---|---|---|---|---|---|---|
| rps_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +5.30 | +0.3 to +10.6 | +0.3 to +10.6 | -0.4 to +11.3 | +1.0 to +9.8 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +5.28 | -8.2 to +20.7 | -7.0 to +19.2 | -8.2 to +20.7 | -5.3 to +17.1 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | +5.28 | -10.8 to +24.3 | -9.7 to +22.7 | -10.9 to +24.3 | -8.0 to +20.5 |
| rps_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +5.30 | +0.3 to +10.6 | +0.3 to +10.6 | -0.4 to +11.3 | +1.0 to +9.8 |
| rps_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | +5.28 | -9.4 to +22.3 | -8.2 to +20.8 | -9.4 to +22.3 | -6.6 to +18.7 |
| rps_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | +5.28 | -13.2 to +27.7 | -12.1 to +26.1 | -13.2 to +27.7 | -10.5 to +23.8 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +8.07 | +1.8 to +14.7 | +1.8 to +14.7 | +1.5 to +15.1 | +3.1 to +13.2 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +6.04 | -8.8 to +23.3 | -7.7 to +21.8 | -9.4 to +24.1 | -6.1 to +19.8 |
| rps_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +6.04 | -13.6 to +30.1 | -12.5 to +28.5 | -14.1 to +30.9 | -11.0 to +26.3 |
| rps_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +8.07 | +1.8 to +14.7 | +1.8 to +14.7 | +1.5 to +15.1 | +3.1 to +13.2 |
| rps_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +6.04 | -11.0 to +26.3 | -9.9 to +24.8 | -11.5 to +27.1 | -8.4 to +22.7 |
| rps_wls | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +6.04 | -17.6 to +36.5 | -16.6 to +34.9 | -18.1 to +37.3 | -15.2 to +32.6 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +5.01 | +0.2 to +10.0 | +0.2 to +10.0 | -0.4 to +10.7 | +0.9 to +9.3 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | +7.26 | -14.8 to +35.1 | -13.1 to +32.4 | -15.4 to +36.0 | -10.2 to +28.1 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | +7.26 | -18.8 to +41.6 | -16.8 to +38.3 | -19.0 to +42.1 | -14.2 to +34.2 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +7.94 | +2.4 to +13.8 | +2.4 to +13.8 | +1.9 to +14.4 | +3.2 to +12.9 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | +9.05 | -17.6 to +44.3 | -15.9 to +41.4 | -18.1 to +45.2 | -12.5 to +35.9 |
| rps_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | +9.05 | -23.9 to +56.3 | -22.1 to +52.6 | -24.4 to +57.3 | -18.9 to +46.6 |
| rps_wls | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +5.75 | -3.4 to +15.8 | -3.4 to +15.8 | -6.4 to +19.5 | -2.7 to +14.9 |
| rps_wls | gls_line_2015_19 | none | y2025 | 0.0 | +6.75 | -0.8 to +14.8 | -0.8 to +14.8 | -1.7 to +15.9 | +0.8 to +13.1 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +2.94 | -1.3 to +7.3 | -1.3 to +7.3 | -1.6 to +7.7 | -0.7 to +6.7 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +2.15 | -7.4 to +12.7 | -6.9 to +12.1 | -7.4 to +12.7 | -6.3 to +11.4 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | +2.13 | -12.2 to +18.8 | -11.3 to +17.6 | -12.3 to +19.0 | -10.7 to +16.8 |
| rps_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +2.94 | -1.3 to +7.3 | -1.3 to +7.3 | -1.6 to +7.7 | -0.7 to +6.7 |
| rps_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | +2.15 | -7.4 to +12.7 | -6.9 to +12.1 | -7.4 to +12.7 | -6.3 to +11.4 |
| rps_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | +2.13 | -12.2 to +18.8 | -11.3 to +17.6 | -12.3 to +19.0 | -10.7 to +16.8 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +4.22 | -2.6 to +11.5 | -2.6 to +11.5 | -3.6 to +12.6 | -1.2 to +9.9 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +2.77 | -12.2 to +20.3 | -11.5 to +19.4 | -12.3 to +20.5 | -10.7 to +18.2 |
| rps_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +2.73 | -19.9 to +31.7 | -19.0 to +30.3 | -19.9 to +31.8 | -18.3 to +29.2 |
| rps_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +4.22 | -2.6 to +11.5 | -2.6 to +11.5 | -3.6 to +12.6 | -1.2 to +9.9 |
| rps_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +2.77 | -12.2 to +20.3 | -11.5 to +19.4 | -12.3 to +20.5 | -10.7 to +18.2 |
| rps_equal | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +2.73 | -19.9 to +31.7 | -19.0 to +30.3 | -19.9 to +31.8 | -18.3 to +29.2 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +3.51 | -1.6 to +8.8 | -1.6 to +8.8 | -1.9 to +9.3 | -0.7 to +7.9 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | +1.96 | -10.8 to +16.5 | -9.9 to +15.4 | -10.9 to +16.7 | -8.8 to +13.9 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | +1.96 | -17.5 to +25.9 | -16.6 to +24.7 | -17.6 to +26.1 | -15.6 to +23.1 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +4.87 | -2.9 to +13.3 | -2.9 to +13.3 | -3.3 to +13.8 | -1.9 to +12.1 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | +2.48 | -15.8 to +24.7 | -15.3 to +24.0 | -16.1 to +25.1 | -13.3 to +21.1 |
| rps_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | +2.48 | -26.1 to +42.1 | -25.7 to +41.4 | -26.4 to +42.6 | -23.9 to +38.1 |
| rps_equal | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +2.42 | -2.1 to +7.2 | -2.1 to +7.2 | -2.7 to +7.8 | -1.2 to +6.2 |
| rps_equal | gls_line_2015_19 | none | y2025 | 0.0 | +3.16 | -1.3 to +7.8 | -1.3 to +7.8 | -2.3 to +8.9 | -0.8 to +7.2 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +3.66 | +0.8 to +6.6 | +0.8 to +6.6 | +0.4 to +7.0 | +1.2 to +6.1 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +6.37 | -2.7 to +16.3 | -0.5 to +13.8 | -2.1 to +15.2 | +0.3 to +13.1 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | +6.48 | -4.8 to +19.1 | -2.6 to +16.4 | -4.8 to +19.1 | -1.4 to +14.9 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +3.66 | +0.8 to +6.6 | +0.8 to +6.6 | +0.4 to +7.0 | +1.2 to +6.1 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | +6.54 | -3.7 to +17.9 | -0.8 to +14.4 | -3.5 to +17.5 | -0.4 to +14.1 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | +6.42 | -4.9 to +19.1 | -4.2 to +18.2 | -5.0 to +19.2 | -2.0 to +15.6 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +6.33 | +3.8 to +8.9 | +3.8 to +8.9 | +3.6 to +9.1 | +4.1 to +8.6 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +8.70 | -1.7 to +20.3 | -0.9 to +19.3 | -1.7 to +19.6 | +1.2 to +17.4 |
| eloundou_wls | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +8.68 | -4.8 to +24.1 | -4.4 to +23.5 | -4.2 to +23.5 | -1.9 to +20.4 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +6.33 | +3.8 to +8.9 | +3.8 to +8.9 | +3.6 to +9.1 | +4.1 to +8.6 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +8.84 | -2.5 to +21.5 | -1.9 to +20.8 | -2.7 to +21.8 | +0.5 to +17.6 |
| eloundou_wls | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +8.68 | -6.0 to +25.6 | -5.5 to +25.0 | -6.2 to +25.9 | -3.2 to +22.0 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +3.16 | +0.7 to +5.7 | +0.7 to +5.7 | +0.2 to +6.2 | +1.2 to +5.2 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | +6.10 | -5.1 to +18.6 | -4.5 to +17.9 | -4.8 to +17.9 | -3.2 to +16.9 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | +6.56 | -9.9 to +26.0 | -7.7 to +23.1 | -10.0 to +26.4 | -5.9 to +20.7 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +5.68 | +3.3 to +8.1 | +3.3 to +8.1 | +3.1 to +8.3 | +3.5 to +7.9 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | +8.29 | -4.7 to +23.0 | -4.5 to +22.8 | -4.3 to +22.1 | -3.0 to +21.7 |
| eloundou_wls | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | +8.93 | -11.3 to +33.8 | -9.6 to +31.3 | -11.3 to +34.4 | -7.7 to +28.5 |
| eloundou_wls | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +3.57 | -0.6 to +7.9 | -0.6 to +7.9 | -1.4 to +8.7 | -0.1 to +7.4 |
| eloundou_wls | gls_line_2015_19 | none | y2025 | 0.0 | +4.37 | +0.9 to +8.0 | +0.9 to +8.0 | +0.5 to +8.4 | +1.4 to +7.4 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.0 | +1.28 | -0.1 to +2.7 | -0.1 to +2.7 | -0.4 to +3.0 | +0.1 to +2.5 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 0.5 | +0.37 | -5.8 to +6.9 | -5.4 to +6.5 | -6.1 to +7.1 | -4.9 to +5.6 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | avg_2023_25 | 1.0 | -0.18 | -9.4 to +9.9 | -9.0 to +9.5 | -9.4 to +10.0 | -8.5 to +8.9 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.0 | +1.28 | -0.1 to +2.7 | -0.1 to +2.7 | -0.4 to +3.0 | +0.1 to +2.5 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 0.5 | -0.18 | -7.8 to +8.1 | -7.4 to +7.6 | -7.6 to +8.7 | -7.0 to +7.1 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | avg_2023_25 | 1.0 | -0.18 | -12.6 to +14.0 | -12.2 to +13.5 | -12.7 to +14.1 | -11.8 to +13.0 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.0 | +3.16 | +1.3 to +5.0 | +1.3 to +5.0 | +1.0 to +5.3 | +1.6 to +4.8 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 0.5 | +1.74 | -8.5 to +13.1 | -8.1 to +12.6 | -9.4 to +14.0 | -7.5 to +10.5 |
| eloundou_equal | all_leads_2015_21 | frozen_2015_19 | y2025 | 1.0 | +1.10 | -14.5 to +19.6 | -14.1 to +19.0 | -14.6 to +19.6 | -13.2 to +17.7 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.0 | +3.16 | +1.3 to +5.0 | +1.3 to +5.0 | +1.0 to +5.3 | +1.6 to +4.8 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | y2025 | 0.5 | +1.10 | -11.9 to +16.0 | -11.4 to +15.4 | -11.9 to +16.0 | -10.5 to +14.2 |
| eloundou_equal | all_leads_2015_21 | look1_all_leads | y2025 | 1.0 | +1.10 | -20.0 to +27.8 | -19.6 to +27.1 | -20.0 to +27.8 | -18.7 to +25.8 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.0 | +0.28 | -1.3 to +1.9 | -1.3 to +1.9 | -1.6 to +2.2 | -0.9 to +1.5 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 0.5 | -1.07 | -9.5 to +8.2 | -9.2 to +7.7 | -9.5 to +8.2 | -8.7 to +7.2 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | avg_2023_25 | 1.0 | -1.07 | -14.5 to +14.4 | -14.1 to +14.0 | -14.5 to +14.4 | -13.7 to +13.4 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.0 | +1.85 | -1.3 to +5.0 | -1.3 to +5.0 | -2.0 to +5.8 | -0.3 to +4.1 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 0.5 | -0.26 | -14.3 to +16.0 | -13.8 to +15.4 | -14.3 to +16.1 | -13.0 to +14.3 |
| eloundou_equal | prepandemic_2015_19 | frozen_2015_19 | y2025 | 1.0 | -0.26 | -22.0 to +27.6 | -21.6 to +26.9 | -22.1 to +27.6 | -20.9 to +25.7 |
| eloundou_equal | gls_line_2015_19 | none | avg_2023_25 | 0.0 | +0.08 | -1.5 to +1.7 | -1.5 to +1.7 | -1.7 to +1.9 | -1.1 to +1.3 |
| eloundou_equal | gls_line_2015_19 | none | y2025 | 0.0 | +1.49 | -1.2 to +4.3 | -1.2 to +4.3 | -1.3 to +4.4 | -0.8 to +3.9 |

## 2. Per-year sector bands (90%)

| Cell | Year | % | Pointwise 90% | Sup-t 90% | Pointwise 95% | Sup-t 95% |
|---|---|---|---|---|---|---|
| rps_wls | 2015 | +2.44 | -15.8 to +24.6 | -22.3 to +35.0 | -21.6 to +33.9 | -29.4 to +48.6 |
| rps_wls | 2016 | +3.09 | -12.3 to +21.1 | -18.3 to +30.1 | -17.0 to +28.0 | -24.7 to +41.1 |
| rps_wls | 2017 | +3.48 | -11.4 to +20.8 | -17.4 to +29.6 | -15.9 to +27.3 | -23.6 to +40.1 |
| rps_wls | 2018 | +4.17 | -9.9 to +20.5 | -14.6 to +27.0 | -14.3 to +26.6 | -20.2 to +36.0 |
| rps_wls | 2019 | +3.01 | -10.0 to +17.9 | -12.9 to +21.8 | -13.1 to +22.1 | -17.8 to +29.1 |
| rps_wls | 2020 | +2.74 | -7.7 to +14.4 | -10.7 to +18.2 | -9.7 to +16.8 | -15.0 to +24.1 |
| rps_wls | 2021 | +0.06 | -2.0 to +2.1 | -3.2 to +3.5 | -2.4 to +2.6 | -4.3 to +4.7 |
| rps_wls | 2023 | +5.07 | -2.2 to +12.8 | -3.9 to +14.8 | -5.5 to +16.8 | -6.8 to +18.4 |
| rps_wls | 2024 | +4.55 | -1.4 to +10.8 | -4.5 to +14.5 | -1.8 to +11.3 | -7.5 to +18.2 |
| rps_wls | 2025 | +5.86 | +0.9 to +11.1 | -3.9 to +16.6 | +0.3 to +11.7 | -7.1 to +20.6 |
| rps_equal | 2015 | -0.52 | -14.0 to +15.0 | -17.2 to +19.5 | -21.7 to +26.4 | -21.9 to +26.6 |
| rps_equal | 2016 | -0.24 | -7.9 to +8.0 | -12.8 to +14.1 | -12.2 to +13.3 | -16.4 to +19.1 |
| rps_equal | 2017 | -0.58 | -7.8 to +7.2 | -12.4 to +12.8 | -11.0 to +11.1 | -15.8 to +17.4 |
| rps_equal | 2018 | +0.71 | -7.1 to +9.2 | -10.5 to +13.3 | -11.0 to +14.0 | -13.8 to +17.7 |
| rps_equal | 2019 | -0.92 | -6.4 to +4.9 | -9.8 to +8.8 | -9.3 to +8.3 | -12.4 to +12.1 |
| rps_equal | 2020 | -0.62 | -6.2 to +5.3 | -10.2 to +10.0 | -6.7 to +5.9 | -13.1 to +13.7 |
| rps_equal | 2021 | -0.22 | -2.0 to +1.6 | -3.6 to +3.3 | -2.3 to +1.9 | -4.7 to +4.4 |
| rps_equal | 2023 | +1.74 | -0.2 to +3.7 | -1.4 to +5.0 | -0.5 to +4.0 | -2.4 to +6.0 |
| rps_equal | 2024 | +2.61 | +0.8 to +4.4 | -0.6 to +5.9 | +0.3 to +5.0 | -1.5 to +6.9 |
| rps_equal | 2025 | +3.43 | +0.7 to +6.2 | -1.6 to +8.7 | +0.2 to +6.8 | -3.1 to +10.4 |
| eloundou_wls | 2015 | -6.67 | -21.6 to +11.1 | -28.1 to +21.1 | -23.6 to +14.0 | -31.2 to +26.6 |
| eloundou_wls | 2016 | -4.93 | -19.0 to +11.6 | -25.6 to +21.5 | -21.7 to +15.5 | -28.6 to +26.7 |
| eloundou_wls | 2017 | -3.86 | -18.4 to +13.3 | -24.5 to +22.4 | -20.6 to +16.3 | -27.6 to +27.6 |
| eloundou_wls | 2018 | -2.24 | -15.5 to +13.2 | -20.9 to +20.9 | -17.0 to +15.1 | -23.8 to +25.4 |
| eloundou_wls | 2019 | -1.10 | -12.2 to +11.4 | -16.7 to +17.4 | -13.5 to +13.0 | -19.1 to +20.9 |
| eloundou_wls | 2020 | -0.88 | -11.3 to +10.7 | -15.2 to +15.9 | -12.9 to +12.8 | -17.5 to +19.1 |
| eloundou_wls | 2021 | -0.47 | -3.0 to +2.1 | -4.7 to +3.9 | -3.4 to +2.6 | -5.4 to +4.7 |
| eloundou_wls | 2023 | +4.86 | -1.9 to +12.1 | -3.3 to +13.7 | -3.1 to +13.5 | -4.6 to +15.2 |
| eloundou_wls | 2024 | +7.13 | +2.3 to +12.2 | -0.4 to +15.3 | +0.4 to +14.3 | -1.7 to +16.7 |
| eloundou_wls | 2025 | +10.14 | +5.3 to +15.2 | +2.4 to +18.4 | +4.7 to +15.9 | +1.2 to +19.9 |
| eloundou_equal | 2015 | -14.25 | -24.0 to -3.3 | -25.4 to -1.5 | -25.8 to -0.9 | -27.1 to +0.8 |
| eloundou_equal | 2016 | -12.66 | -21.4 to -3.0 | -23.3 to -0.6 | -22.6 to -1.5 | -24.9 to +1.5 |
| eloundou_equal | 2017 | -11.94 | -20.3 to -2.6 | -22.1 to -0.5 | -21.5 to -1.2 | -23.6 to +1.5 |
| eloundou_equal | 2018 | -9.31 | -16.5 to -1.5 | -18.0 to +0.3 | -17.6 to -0.2 | -19.4 to +2.0 |
| eloundou_equal | 2019 | -7.71 | -13.4 to -1.6 | -14.8 to -0.0 | -14.3 to -0.6 | -15.9 to +1.3 |
| eloundou_equal | 2020 | -6.51 | -12.1 to -0.5 | -13.8 to +1.4 | -12.5 to -0.0 | -15.0 to +2.8 |
| eloundou_equal | 2021 | -2.20 | -3.9 to -0.4 | -4.6 to +0.2 | -4.6 to +0.3 | -5.0 to +0.6 |
| eloundou_equal | 2023 | +0.45 | -0.2 to +1.1 | -0.7 to +1.6 | -0.2 to +1.2 | -0.8 to +1.8 |
| eloundou_equal | 2024 | +4.69 | +1.7 to +7.8 | +0.9 to +8.6 | +0.7 to +8.8 | +0.3 to +9.3 |
| eloundou_equal | 2025 | +8.07 | +4.5 to +11.8 | +3.0 to +13.4 | +3.3 to +13.1 | +2.2 to +14.3 |

## 3. Frozen look-2 weights (w on leads 2015–19; log-point estimator)

| Cell | Target | M/M̄ | M (pp/yr²) | w 2015..2019 | ‖P′g‖₁ | worst-case bias (pp) | SD industry / sector (pp) | cond (ridge) |
|---|---|---|---|---|---|---|---|---|
| rps_wls | step1_level_2026 | 0.0 | 0.000 | -0.527, -2.086, +4.027, -4.111, +2.841 | 28.25 | 0.00 | 2.01 / 2.70 | 4.2e+03 (0.0e+00) |
| rps_wls | step1_level_2026 | 0.5 | 0.890 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 12.46 | 5.03 / 6.64 | 4.2e+03 (0.0e+00) |
| rps_wls | step1_level_2026 | 1.0 | 1.780 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 24.92 | 5.03 / 6.64 | 4.2e+03 (0.0e+00) |
| rps_wls | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.159, -0.301, +0.531, -0.509, +0.433 | 8.30 | 0.00 | 0.49 / 1.78 | 4.2e+03 (0.0e+00) |
| rps_wls | step2_excess_increment_2026_minus_2025 | 0.5 | 0.890 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 4.45 | 1.05 / 2.12 | 4.2e+03 (0.0e+00) |
| rps_wls | step2_excess_increment_2026_minus_2025 | 1.0 | 1.780 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 8.90 | 1.05 / 2.12 | 4.2e+03 (0.0e+00) |
| rps_wls | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.639, -1.206, +2.627, -2.595, +2.151 | 19.35 | 0.00 | 1.48 / 1.88 | 4.2e+03 (0.0e+00) |
| rps_wls | secondary_pooled_2023_26 | 0.5 | 0.890 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 6.67 | 3.81 / 4.98 | 4.2e+03 (0.0e+00) |
| rps_wls | secondary_pooled_2023_26 | 1.0 | 1.780 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 13.35 | 3.81 / 4.98 | 4.2e+03 (0.0e+00) |
| rps_equal | step1_level_2026 | 0.0 | 0.000 | -0.978, +0.572, -0.541, -0.687, +1.621 | 26.61 | 0.00 | 2.37 / 3.07 | 5.1e+297 (6.5e-10) |
| rps_equal | step1_level_2026 | 0.5 | 1.457 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 20.39 | 3.73 / 3.47 | 5.1e+297 (6.5e-10) |
| rps_equal | step1_level_2026 | 1.0 | 2.913 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 40.78 | 3.73 / 3.47 | 5.1e+297 (6.5e-10) |
| rps_equal | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.161, -0.041, -0.102, +0.105, +0.155 | 7.93 | 0.00 | 2.20 / 1.85 | 5.1e+297 (6.5e-10) |
| rps_equal | step2_excess_increment_2026_minus_2025 | 0.5 | 1.457 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 7.28 | 2.28 / 1.97 | 5.1e+297 (6.5e-10) |
| rps_equal | step2_excess_increment_2026_minus_2025 | 1.0 | 2.913 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 14.57 | 2.28 / 1.97 | 5.1e+297 (6.5e-10) |
| rps_equal | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.559, +0.348, -0.483, -0.488, +1.230 | 15.58 | 0.00 | 1.70 / 2.08 | 5.1e+297 (6.5e-10) |
| rps_equal | secondary_pooled_2023_26 | 0.5 | 1.457 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 10.92 | 2.58 / 2.37 | 5.1e+297 (6.5e-10) |
| rps_equal | secondary_pooled_2023_26 | 1.0 | 2.913 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 21.85 | 2.58 / 2.37 | 5.1e+297 (6.5e-10) |
| eloundou_wls | step1_level_2026 | 0.0 | 0.000 | -0.520, -1.497, +1.920, -2.521, +3.034 | 30.19 | 0.00 | 2.78 / 1.46 | 1.4e+298 (1.4e-09) |
| eloundou_wls | step1_level_2026 | 0.5 | 0.370 | +0.000, -1.941, +3.881, -4.478, +2.050 | 21.02 | 7.77 | 3.37 / 3.47 | 1.4e+298 (1.4e-09) |
| eloundou_wls | step1_level_2026 | 1.0 | 0.739 | +0.000, -0.540, +1.079, -0.540, -1.333 | 14.54 | 10.75 | 5.27 / 5.78 | 1.4e+298 (1.4e-09) |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.264, -0.164, +0.087, -0.001, +0.467 | 9.74 | 0.00 | 1.77 / 1.58 | 1.4e+298 (1.4e-09) |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 0.5 | 0.370 | +0.000, -0.300, +0.601, -0.348, -0.270 | 5.39 | 1.99 | 2.03 / 2.05 | 1.4e+298 (1.4e-09) |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 1.0 | 0.739 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 3.70 | 2.12 / 2.21 | 1.4e+298 (1.4e-09) |
| eloundou_wls | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.423, -0.983, +1.068, -1.483, +2.315 | 19.89 | 0.00 | 2.08 / 1.09 | 1.4e+298 (1.4e-09) |
| eloundou_wls | secondary_pooled_2023_26 | 0.5 | 0.370 | +0.000, -1.400, +2.800, -3.281, +1.674 | 12.66 | 4.68 | 2.53 / 2.53 | 1.4e+298 (1.4e-09) |
| eloundou_wls | secondary_pooled_2023_26 | 1.0 | 0.739 | +0.000, -0.413, +0.826, -0.413, -0.833 | 7.91 | 5.85 | 3.90 / 4.21 | 1.4e+298 (1.4e-09) |
| eloundou_equal | step1_level_2026 | 0.0 | 0.000 | -0.962, +0.593, +0.188, -1.163, +0.962 | 23.51 | 0.00 | 2.32 / 1.73 | 3.6e+297 (4.4e-10) |
| eloundou_equal | step1_level_2026 | 0.5 | 1.057 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 14.79 | 3.22 / 2.96 | 3.6e+297 (4.4e-10) |
| eloundou_equal | step1_level_2026 | 1.0 | 2.113 | -0.000, -0.000, -0.000, -0.000, -1.333 | 14.00 | 29.58 | 3.22 / 2.96 | 3.6e+297 (4.4e-10) |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 0.0 | 0.000 | -0.219, +0.082, -0.025, -0.042, +0.111 | 7.53 | 0.00 | 1.71 / 2.15 | 3.6e+297 (4.4e-10) |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 0.5 | 1.057 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 5.28 | 1.78 / 2.25 | 3.6e+297 (4.4e-10) |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 1.0 | 2.113 | -0.000, -0.000, -0.000, -0.000, -0.333 | 5.00 | 10.57 | 1.78 / 2.25 | 3.6e+297 (4.4e-10) |
| eloundou_equal | secondary_pooled_2023_26 | 0.0 | 0.000 | -0.598, +0.398, +0.099, -0.824, +0.699 | 13.44 | 0.00 | 1.67 / 0.86 | 3.6e+297 (4.4e-10) |
| eloundou_equal | secondary_pooled_2023_26 | 0.5 | 1.057 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 7.92 | 2.21 / 1.69 | 3.6e+297 (4.4e-10) |
| eloundou_equal | secondary_pooled_2023_26 | 1.0 | 2.113 | -0.000, -0.000, -0.000, -0.000, -0.833 | 7.50 | 15.85 | 2.21 / 1.69 | 3.6e+297 (4.4e-10) |

## 4. Detectable effects, 80% power, true bias zero (% per IQR; approximate 2026 covariance)

| Cell | Step | M = 0: 2.5% fold (5%) | M = 0.5 M̄: 2.5% fold (5%) | M = 0.5 M̄: 2.5% pad (v2 rule) |
|---|---|---|---|---|
| rps_wls | step1_level_2026 | 11.1 (10.4) | 55.1 (49.3) | 58.2 |
| rps_wls | step2_excess_increment_2026_minus_2025 | 5.1 (4.8) | 12.6 (11.4) | 13.1 |
| rps_equal | step1_level_2026 | 13.6 (13.0) | 38.3 (36.6) | 38.8 |
| rps_equal | step2_excess_increment_2026_minus_2025 | 10.8 (9.8) | 14.2 (13.2) | 15.4 |
| eloundou_wls | step1_level_2026 | 4.2 (4.0) | 22.1 (21.1) | 23.0 |
| eloundou_wls | step2_excess_increment_2026_minus_2025 | 7.7 (7.2) | 11.1 (9.3) | 12.1 |
| eloundou_equal | step1_level_2026 | 7.4 (6.2) | 28.5 (27.5) | 28.9 |
| eloundou_equal | step2_excess_increment_2026_minus_2025 | 9.0 (7.5) | 14.7 (13.7) | 15.3 |
