# P18b look-1 trend bounds, sector-clustered (exploratory, not pre-registered (sector-clustered trend bounds after the look-1 reviews))

Δ^SD(M) FLCI (Rambachan–Roth), look-1 estimator (2015–21 leads + reference zero). Σ = covariance of 9,999 broad-sector wild bootstrap coefficient draws (12 clusters, Webb, seed 20261207). Percent per IQR of exposure, intervals converted at the endpoints. Industry-clustered intervals (followups_2026-12-07) are invalid under sector × year shocks and are not repeated here. Headline: industry-chosen w (the look-1 weights) with its interval from the sector wild bootstrap-t (CRV1 by sector, percentile-t), widened by the worst-case bias M·‖P′g‖₁ on each side for M > 0 (the look-2 rule). The normal FLCI on the bootstrap covariance is shown beside it; it uses the normal critical value on an uncorrected 12-cluster covariance and is too narrow. The sector-optimal w is shown for completeness but is not credible: the 12-cluster Σ is near-singular (smallest/largest eigenvalue rps_wls 2e-08, rps_equal 9e-07, eloundou_wls 3e-07, eloundou_equal 2e-06), and the optimal w loads on its smallest direction, whose SD under the industry Σ is far larger.

Validation: industry-clustered Σ reproduces the look-1 95% FLCI at M = 0, max |diff| = rps_wls 0.0e+00, rps_equal 0.0e+00, eloundou_wls 0.0e+00, eloundou_equal 0.0e+00.

## M̄ = look-1 rule (all leads 2015–21 + reference zero)

| Exposure, weights | Target | Point | M̄ (pp) | M | Bootstrap-t 90% | Bootstrap-t 95% | 95% verdict | Normal FLCI 95% | Sector-optimal w: 95% | its SD sector / industry Σ (pp) |
|---|---|---|---|---|---|---|---|---|---|---|
| rps_wls | avg_2023_25 | +5.16 | 2.585 | 0.0 × M̄ | +1.45 to +9.93 | +0.73 to +10.71 | excludes 0 | +2.52 to +8.78 | +8.82 to +10.44 | 0.38 / 3.48 |
| rps_wls | avg_2023_25 | +5.16 | 2.585 | 0.5 × M̄ | -8.61 to +21.27 | -10.06 to +23.22 | covers 0 | -4.46 to +16.01 | -5.17 to +9.78 | 0.80 / 3.97 |
| rps_wls | avg_2023_25 | +5.16 | 2.585 | 1.0 × M̄ | -12.46 to +26.61 | -13.85 to +28.64 | covers 0 | -8.49 to +21.11 | -10.11 to +17.02 | 1.05 / 3.79 |
| rps_wls | y2025 | +5.86 | 2.585 | 0.0 × M̄ | +3.60 to +13.24 | +2.84 to +14.08 | excludes 0 | +4.68 to +12.07 | +12.16 to +14.05 | 0.43 / 3.16 |
| rps_wls | y2025 | +5.86 | 2.585 | 0.5 × M̄ | -10.50 to +25.65 | -11.84 to +27.56 | covers 0 | -7.80 to +21.96 | -8.79 to +15.41 | 1.34 / 4.78 |
| rps_wls | y2025 | +5.86 | 2.585 | 1.0 × M̄ | -17.18 to +35.78 | -18.42 to +37.84 | covers 0 | -14.68 to +31.79 | -16.24 to +27.76 | 1.77 / 4.53 |
| rps_equal | avg_2023_25 | +2.59 | 2.913 | 0.0 × M̄ | -0.38 to +5.84 | -0.71 to +6.19 | covers 0 | -0.37 to +5.83 | +3.46 to +7.24 | 0.91 / 3.00 |
| rps_equal | avg_2023_25 | +2.59 | 2.913 | 0.5 × M̄ | -7.11 to +12.34 | -7.97 to +13.39 | covers 0 | -6.54 to +11.66 | -6.54 to +11.65 | 2.25 / 2.45 |
| rps_equal | avg_2023_25 | +2.59 | 2.913 | 1.0 × M̄ | -11.48 to +17.83 | -12.31 to +18.96 | covers 0 | -11.20 to +17.46 | -11.20 to +17.46 | 2.60 / 2.79 |
| rps_equal | y2025 | +3.43 | 2.913 | 0.0 × M̄ | -0.35 to +8.25 | -1.14 to +9.12 | covers 0 | -0.30 to +8.20 | +4.13 to +8.45 | 1.04 / 3.72 |
| rps_equal | y2025 | +3.43 | 2.913 | 0.5 × M̄ | -11.60 to +19.43 | -12.62 to +20.87 | covers 0 | -11.02 to +18.69 | -11.02 to +18.70 | 3.07 / 3.34 |
| rps_equal | y2025 | +3.43 | 2.913 | 1.0 × M̄ | -19.29 to +30.77 | -20.06 to +32.03 | covers 0 | -18.86 to +30.08 | -18.82 to +30.04 | 3.45 / 3.65 |
| eloundou_wls | avg_2023_25 | +7.35 | 0.934 | 0.0 × M̄ | +0.95 to +6.05 | +0.44 to +6.59 | excludes 0 | +0.90 to +6.11 | -0.48 to +3.02 | 0.88 / 2.14 |
| eloundou_wls | avg_2023_25 | +7.35 | 0.934 | 0.5 × M̄ | -0.53 to +14.22 | -2.71 to +16.71 | covers 0 | +0.55 to +12.92 | +0.30 to +12.04 | 1.76 / 2.84 |
| eloundou_wls | avg_2023_25 | +7.35 | 0.934 | 1.0 × M̄ | -3.26 to +17.07 | -4.60 to +18.72 | covers 0 | -1.36 to +14.82 | -1.31 to +14.81 | 2.42 / 3.09 |
| eloundou_wls | y2025 | +10.14 | 0.934 | 0.0 × M̄ | +4.04 to +8.05 | +3.69 to +8.42 | excludes 0 | +3.56 to +8.55 | +2.21 to +6.02 | 0.93 / 2.46 |
| eloundou_wls | y2025 | +10.14 | 0.934 | 0.5 × M̄ | -1.16 to +19.60 | -1.58 to +20.72 | covers 0 | +0.89 to +17.76 | +1.11 to +17.31 | 2.08 / 3.74 |
| eloundou_wls | y2025 | +10.14 | 0.934 | 1.0 × M̄ | -4.34 to +23.47 | -5.65 to +25.18 | covers 0 | -2.45 to +21.08 | -2.38 to +21.05 | 2.81 / 3.86 |
| eloundou_equal | avg_2023_25 | +4.36 | 3.213 | 0.0 × M̄ | -0.08 to +2.33 | -0.31 to +2.57 | covers 0 | -0.31 to +2.57 | +0.27 to +1.81 | 0.39 / 1.59 |
| eloundou_equal | avg_2023_25 | +4.36 | 3.213 | 0.5 × M̄ | -7.43 to +7.64 | -7.82 to +8.09 | covers 0 | -7.35 to +7.54 | -6.91 to +7.96 | 1.12 / 2.49 |
| eloundou_equal | avg_2023_25 | +4.36 | 3.213 | 1.0 × M̄ | -12.26 to +13.56 | -12.62 to +14.04 | covers 0 | -12.18 to +13.45 | -12.18 to +13.45 | 1.27 / 2.61 |
| eloundou_equal | y2025 | +8.07 | 3.213 | 0.0 × M̄ | +1.13 to +4.96 | +0.77 to +5.34 | excludes 0 | +1.04 to +5.05 | +2.64 to +4.38 | 0.43 / 2.20 |
| eloundou_equal | y2025 | +8.07 | 3.213 | 0.5 × M̄ | -11.32 to +15.25 | -12.00 to +16.14 | covers 0 | -11.04 to +14.89 | -10.35 to +15.48 | 1.64 / 3.60 |
| eloundou_equal | y2025 | +8.07 | 3.213 | 1.0 × M̄ | -19.47 to +26.91 | -20.08 to +27.89 | covers 0 | -19.21 to +26.51 | -19.21 to +26.51 | 1.91 / 3.77 |

## M̄ = frozen rule (2015–19 leads, second differences 2016–18; tables §7)

| Exposure, weights | Target | Point | M̄ (pp) | M | Bootstrap-t 90% | Bootstrap-t 95% | 95% verdict | Normal FLCI 95% | Sector-optimal w: 95% | its SD sector / industry Σ (pp) |
|---|---|---|---|---|---|---|---|---|---|---|
| rps_wls | avg_2023_25 | +5.16 | 1.780 | 0.0 × M̄ | +1.45 to +9.93 | +0.73 to +10.71 | excludes 0 | +2.52 to +8.78 | +8.82 to +10.44 | 0.38 / 3.48 |
| rps_wls | avg_2023_25 | +5.16 | 1.780 | 0.5 × M̄ | -7.38 to +19.66 | -8.84 to +21.58 | covers 0 | -3.18 to +14.47 | -3.38 to +7.74 | 0.80 / 3.97 |
| rps_wls | avg_2023_25 | +5.16 | 1.780 | 1.0 × M̄ | -10.08 to +23.26 | -11.51 to +25.24 | covers 0 | -6.00 to +17.91 | -7.03 to +12.56 | 0.90 / 3.87 |
| rps_wls | y2025 | +5.86 | 1.780 | 0.0 × M̄ | +3.60 to +13.24 | +2.84 to +14.08 | excludes 0 | +4.68 to +12.07 | +12.16 to +14.05 | 0.43 / 3.16 |
| rps_wls | y2025 | +5.86 | 1.780 | 0.5 × M̄ | -8.32 to +22.65 | -9.69 to +24.51 | covers 0 | -5.54 to +19.05 | -6.03 to +12.02 | 1.34 / 4.78 |
| rps_wls | y2025 | +5.86 | 1.780 | 1.0 × M̄ | -13.08 to +29.38 | -14.38 to +31.34 | covers 0 | -10.46 to +25.58 | -11.63 to +20.11 | 1.52 / 4.65 |
| rps_equal | avg_2023_25 | +2.59 | 2.913 | 0.0 × M̄ | -0.38 to +5.84 | -0.71 to +6.19 | covers 0 | -0.37 to +5.83 | +3.46 to +7.24 | 0.91 / 3.00 |
| rps_equal | avg_2023_25 | +2.59 | 2.913 | 0.5 × M̄ | -7.11 to +12.34 | -7.97 to +13.39 | covers 0 | -6.54 to +11.66 | -6.54 to +11.65 | 2.25 / 2.45 |
| rps_equal | avg_2023_25 | +2.59 | 2.913 | 1.0 × M̄ | -11.48 to +17.83 | -12.31 to +18.96 | covers 0 | -11.20 to +17.46 | -11.20 to +17.46 | 2.60 / 2.79 |
| rps_equal | y2025 | +3.43 | 2.913 | 0.0 × M̄ | -0.35 to +8.25 | -1.14 to +9.12 | covers 0 | -0.30 to +8.20 | +4.13 to +8.45 | 1.04 / 3.72 |
| rps_equal | y2025 | +3.43 | 2.913 | 0.5 × M̄ | -11.60 to +19.43 | -12.62 to +20.87 | covers 0 | -11.02 to +18.69 | -11.02 to +18.70 | 3.07 / 3.34 |
| rps_equal | y2025 | +3.43 | 2.913 | 1.0 × M̄ | -19.29 to +30.77 | -20.06 to +32.03 | covers 0 | -18.86 to +30.08 | -18.82 to +30.04 | 3.45 / 3.65 |
| eloundou_wls | avg_2023_25 | +7.35 | 0.739 | 0.0 × M̄ | +0.95 to +6.05 | +0.44 to +6.59 | excludes 0 | +0.90 to +6.11 | -0.48 to +3.02 | 0.88 / 2.14 |
| eloundou_wls | avg_2023_25 | +7.35 | 0.739 | 0.5 × M̄ | +0.10 to +13.35 | -1.69 to +15.29 | covers 0 | +0.89 to +12.35 | +0.81 to +11.32 | 1.63 / 2.84 |
| eloundou_wls | avg_2023_25 | +7.35 | 0.739 | 1.0 × M̄ | -2.55 to +16.22 | -4.38 to +18.59 | covers 0 | -0.56 to +14.03 | -0.57 to +13.96 | 2.42 / 3.09 |
| eloundou_wls | y2025 | +10.14 | 0.739 | 0.0 × M̄ | +4.04 to +8.05 | +3.69 to +8.42 | excludes 0 | +3.56 to +8.55 | +2.21 to +6.02 | 0.93 / 2.46 |
| eloundou_wls | y2025 | +10.14 | 0.739 | 0.5 × M̄ | +0.61 to +18.05 | -0.81 to +19.23 | covers 0 | +1.26 to +16.79 | +1.89 to +16.22 | 1.95 / 3.74 |
| eloundou_wls | y2025 | +10.14 | 0.739 | 1.0 × M̄ | -3.14 to +21.93 | -4.01 to +23.16 | covers 0 | -1.11 to +19.54 | -0.93 to +19.72 | 2.67 / 3.84 |
| eloundou_equal | avg_2023_25 | +4.36 | 2.113 | 0.0 × M̄ | -0.08 to +2.33 | -0.31 to +2.57 | covers 0 | -0.31 to +2.57 | +0.27 to +1.81 | 0.39 / 1.59 |
| eloundou_equal | avg_2023_25 | +4.36 | 2.113 | 0.5 × M̄ | -5.35 to +6.17 | -5.65 to +6.51 | covers 0 | -5.12 to +5.92 | -5.12 to +5.92 | 1.12 / 2.49 |
| eloundou_equal | avg_2023_25 | +4.36 | 2.113 | 1.0 × M̄ | -8.98 to +9.47 | -9.36 to +9.93 | covers 0 | -8.90 to +9.37 | -8.90 to +9.37 | 1.27 / 2.61 |
| eloundou_equal | y2025 | +8.07 | 2.113 | 0.0 × M̄ | +1.13 to +4.96 | +0.77 to +5.34 | excludes 0 | +1.04 to +5.05 | +2.64 to +4.38 | 0.43 / 2.20 |
| eloundou_equal | y2025 | +8.07 | 2.113 | 0.5 × M̄ | -7.67 to +12.13 | -8.38 to +13.00 | covers 0 | -7.24 to +11.61 | -7.24 to +11.61 | 1.64 / 3.60 |
| eloundou_equal | y2025 | +8.07 | 2.113 | 1.0 × M̄ | -13.97 to +18.80 | -14.63 to +19.72 | covers 0 | -13.70 to +18.43 | -13.12 to +19.17 | 1.64 / 3.60 |

## Look-2 estimator on look-1 data (2015–19 leads only; 2025 level vs trend; frozen M̄)

| Exposure, weights | Point (%) | M = 0: bootstrap-t 95% / 97.5% | M = 0.5 M̄: bootstrap-t 95% / 97.5% | Increment 2025 − 2024, M = 0: 95% / 97.5% |
|---|---|---|---|---|
| rps_wls | +8.57 | +3.53 to +13.86 / +3.05 to +14.40 | -18.79 to +46.43 / -22.41 to +53.42 | +3.95: +3.04 to +4.87 / +2.95 to +4.96 |
| rps_equal | +4.58 | -0.85 to +10.31 / -1.47 to +11.01 | -15.65 to +24.51 / -16.18 to +25.29 | +1.50: -0.63 to +3.68 / -0.87 to +3.93 |
| eloundou_wls | +5.45 | +3.03 to +7.93 / +2.76 to +8.21 | -5.11 to +23.46 / -5.49 to +23.64 | +2.47: -0.87 to +5.93 / -1.22 to +6.30 |
| eloundou_equal | +1.98 | -0.93 to +4.97 / -1.34 to +5.41 | -14.28 to +16.05 / -15.02 to +17.06 | +1.36: -0.43 to +3.18 / -0.60 to +3.36 |

## Look-2 detectable effects (80% power, true bias zero; industry-chosen w, sector Σ; approximate 2026 covariance; % per IQR)

| Exposure, weights | Step | SD at M = 0 (pp) | Bootstrap-t: M = 0, 5% / 2.5% | Bootstrap-t: M = 0.5 M̄, 5% / 2.5% | Normal FLCI: M = 0, 5% / 2.5% | Normal FLCI: M = 0.5 M̄, 5% / 2.5% |
|---|---|---|---|---|---|---|
| rps_wls | 2026 level vs trend | 2.55 | 9.3 / 10.0 | 56.3 / 65.3 | 7.4 / 8.2 | 33.3 / 35.9 |
| rps_wls | increment 2026 − 2025 | 1.88 | 5.3 / 5.7 | 12.6 / 13.4 | 5.4 / 6.0 | 10.4 / 11.1 |
| rps_equal | 2026 level vs trend | 2.69 | 9.4 / 10.3 | 37.5 / 38.6 | 7.8 / 8.6 | 33.7 / 35.2 |
| rps_equal | increment 2026 − 2025 | 1.83 | 7.7 / 8.5 | 14.4 / 15.3 | 5.3 / 5.8 | 12.9 / 13.6 |
| eloundou_wls | 2026 level vs trend | 1.47 | 4.0 / 4.4 | 23.5 / 23.7 | 4.2 / 4.6 | 17.8 / 18.6 |
| eloundou_wls | increment 2026 − 2025 | 1.46 | 6.6 / 7.2 | 10.4 / 11.4 | 4.2 / 4.6 | 7.1 / 7.7 |
| eloundou_equal | 2026 level vs trend | 1.64 | 5.8 / 6.4 | 28.5 / 30.1 | 4.7 / 5.2 | 24.9 / 26.1 |
| eloundou_equal | increment 2026 − 2025 | 2.17 | 8.5 / 9.2 | 14.6 / 15.7 | 6.3 / 6.9 | 11.5 / 12.3 |
