# P18b national industry event study (exploratory, not pre-registered (decided after look-1 outcomes were seen))

Spec: p18b_event_study_spec_v1.md (committed before estimation). BLS 4-Digit industries, N = 151, 2015–2025, reference 2022. Wild cluster bootstrap by industry, Webb weights, B = 9,999. Entries: 100(exp β − 1)% per weighted-IQR exposure contrast [pointwise 90% interval]; simultaneous 90% band in the last column of table 1.

## Sample and exposure

- Dropped for no OEWS staffing match: none
- Industries sharing an OEWS aggregate's staffing: 44
- AI-producer industries (companion drop): 3341, 3342, 3343, 3344, 3345, 5111, 5112
- Correlation of RPS and Eloundou exposure across industries: 0.38
- rps: weighted IQR (raw units) 0.6000; weighted mean OEWS covered share 0.997
- eloundou: weighted IQR (raw units) 0.1676; weighted mean OEWS covered share 0.923
- telework: weighted IQR (raw units) 0.1895; weighted mean OEWS covered share 0.807

## Exposure: rps

### 1. Event-time coefficients, log output per hour

| Year | WLS | Equal weight | WLS simultaneous 90% band |
|---|---|---|---|
| 2015 | +2.44 [-6.45, +12.17] | -0.52 [-7.07, +6.49] | [-11.49, +18.56] |
| 2016 | +3.09 [-5.71, +12.72] | -0.24 [-6.06, +5.94] | [-9.85, +17.89] |
| 2017 | +3.48 [-5.40, +13.19] | -0.58 [-5.98, +5.13] | [-9.09, +17.78] |
| 2018 | +4.17 [-3.57, +12.53] | +0.71 [-3.98, +5.62] | [-6.66, +16.25] |
| 2019 | +3.01 [-4.45, +11.05] | -0.92 [-5.02, +3.36] | [-6.91, +13.99] |
| 2020 | +2.74 [-2.98, +8.79] | -0.62 [-4.75, +3.70] | [-5.31, +11.46] |
| 2021 | +0.06 [-2.86, +3.07] | -0.22 [-2.07, +1.66] | [-3.75, +4.02] |
| 2023 | +5.07 [-0.30, +10.72] | +1.74 [-0.67, +4.21] | [-1.24, +11.77] |
| 2024 | +4.55 [+0.14, +9.15] | +2.61 [-0.20, +5.50] | [-1.32, +10.76] |
| 2025 | +5.86 [+2.55, +9.28] | +3.43 [-0.44, +7.44] | [+0.36, +11.66] |
| **Avg 2023–25** | **+5.16 [+0.92, +9.58]** | +2.59 [-0.22, +5.48] | |
| 95% (headline) | +5.16 [+0.17, +10.40] | +2.59 [-0.82, +6.11] | |

Pre-trend (WLS, leads 2015–2021): sup |t| = 1.16, bootstrap p = 0.624 (90% critical value 2.79). Equal weight: sup |t| = 0.36, p = 0.990.

### 2. Companions (WLS; average 2023–25 and 2025)

| Specification | Avg 2023–25 [90%] | 2025 [90%] |
|---|---|---|
| Main (log output per hour) (N = 151) | +5.16 [+0.92, +9.58] | +5.86 [+2.55, +9.28] |
| Log output (N = 151) | +3.31 [+0.31, +6.40] | +3.18 [+0.06, +6.39] |
| Log hours (N = 151) | -1.75 [-3.91, +0.45] | -2.53 [-4.83, -0.18] |
| Excluding AI producers (N = 144) | +5.04 [-0.69, +11.09] | +5.24 [+0.91, +9.76] |
| Telework × year control (N = 151) | +2.97 [-1.49, +7.63] | +2.40 [-2.58, +7.63] |
| Reference 2021, 2022 dropped (N = 151) | +5.10 [+2.69, +7.56] | +5.80 [+2.97, +8.71] |

Output − hours − productivity coefficients, max |difference| = 5.2e-17.
Leave one industry out, headline range: +2.64% (dropping 7225) to +5.69% (dropping 4931).

## Exposure: eloundou

### 1. Event-time coefficients, log output per hour

| Year | WLS | Equal weight | WLS simultaneous 90% band |
|---|---|---|---|
| 2015 | -6.67 [-18.96, +7.48] | -14.25 [-18.71, -9.55] | [-22.56, +12.48] |
| 2016 | -4.93 [-16.88, +8.74] | -12.66 [-16.98, -8.12] | [-20.14, +13.19] |
| 2017 | -3.86 [-15.55, +9.43] | -11.94 [-15.76, -7.95] | [-18.43, +13.30] |
| 2018 | -2.24 [-12.46, +9.19] | -9.31 [-12.62, -5.89] | [-15.02, +12.47] |
| 2019 | -1.10 [-10.17, +8.89] | -7.71 [-10.83, -4.47] | [-12.29, +11.52] |
| 2020 | -0.88 [-8.17, +6.99] | -6.51 [-9.95, -2.93] | [-10.66, +9.97] |
| 2021 | -0.47 [-3.32, +2.46] | -2.20 [-3.99, -0.38] | [-4.51, +3.73] |
| 2023 | +4.86 [-0.31, +10.29] | +0.45 [-1.30, +2.23] | [-1.47, +11.59] |
| 2024 | +7.13 [+3.69, +10.67] | +4.69 [+2.24, +7.20] | [+1.59, +12.97] |
| 2025 | +10.14 [+6.66, +13.74] | +8.07 [+4.82, +11.42] | [+3.77, +16.91] |
| **Avg 2023–25** | **+7.35 [+3.98, +10.83]** | +4.36 [+2.05, +6.72] | |
| 95% (headline) | +7.35 [+3.29, +11.57] | +4.36 [+1.60, +7.19] | |

Pre-trend (WLS, leads 2015–2021): sup |t| = 1.11, bootstrap p = 0.635 (90% critical value 2.78). Equal weight: sup |t| = 4.65, p = 0.000.

### 2. Companions (WLS; average 2023–25 and 2025)

| Specification | Avg 2023–25 [90%] | 2025 [90%] |
|---|---|---|
| Main (log output per hour) (N = 151) | +7.35 [+3.98, +10.83] | +10.14 [+6.66, +13.74] |
| Log output (N = 151) | +5.83 [+3.57, +8.13] | +7.62 [+4.24, +11.10] |
| Log hours (N = 151) | -1.42 [-3.44, +0.64] | -2.29 [-4.49, -0.05] |
| Excluding AI producers (N = 144) | +7.44 [+3.71, +11.31] | +10.27 [+6.34, +14.34] |
| Telework × year control (N = 151) | +7.45 [+3.70, +11.32] | +11.08 [+5.50, +16.97] |
| Reference 2021, 2022 dropped (N = 151) | +7.86 [+4.94, +10.86] | +10.67 [+6.09, +15.44] |

Output − hours − productivity coefficients, max |difference| = 2.8e-17.
Leave one industry out, headline range: +5.79% (dropping 7225) to +7.88% (dropping 4931).

