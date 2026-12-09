# P18b freeze record, 7 December 2026

Goes with plan v1.6 (p18b_ai_use_productivity_plan_v1.6.md). Worktree ~/ai-labor-wt-p18b, branch p18b-sim (pushed to origin).

## Statement on outcomes

**No productivity outcome for 2020 or later has been opened.** Annual outcomes used: 2001–2019; quarterly outcomes used: 2015Q1–2019Q4; BEA publication flags through 2022 were used for the cell mask only. Later years in the downloaded BEA files were filtered out by script on read. The QCEW annual files for 2019–2025 (qcew_annual_post) were downloaded on 7 December and are unopened; the simulations read the held 2019 vintage, which has the same checksum as the new 2019 file. Until papers/p18b_ai_use_productivity/FREEZE_COMMIT holds a 40-hex commit hash, the blind loader (src/ailabor/analysis/p18b_load.py) drops every outcome row after 2022 at read time (tests: 14 pass). The marker does not exist yet.

## Code commits (branch p18b-sim)

| Commit | Content |
|---|---|
| **32b430836a92294885a1ac445ec734bb6868f1ee** (latest) | State × industry staffing replaces the fallback; real placebos and within-industry companion; state-map rerun launched |
| 888cd788241062ac28889910ce5d8696eb88cd42 | Provenance and checksums for QCEW 2019–2025 (unopened) and the two manual files |
| 5dd09f1e4660c9c4cec4921098ee7ec7b3179176 | Pre-freeze checks: combined-panel reliability fix and rerun, hours-weighted dose, block-slope covariance, dCDH 2024Q3 check, correlations; blind-loader freeze marker; BLS hours loader |
| 967316ee0fc60e2d560692ab5f622bf74990f283 | Design simulation v2 outputs and tables |
| c2dcad70636812c567c48ade6203cd5f3c918861 | Design simulation v2 code (quarterly noise fix, support rule, BTOS placebo, 6-3-3 panel) |
| 0dd257a9a40044c48397568828cd68f158789ffd, 1336bb56, 8a5f027b | Design simulation v1: blind loaders, simulation code, tests, outputs |

Uncommitted at the time of writing: in-progress outputs of sim_v4_state (logs, synthetic_20261207.*). They are committed with the WCR size result.

## Input files (SHA-256)

Paths relative to data/raw/.

| File | SHA-256 | Status |
|---|---|---|
| p18b/oews/oes_research_2019_allsectors.xlsx (OEWS May 2019 state × industry, sheet state_industry_M2019; manual, 7 Dec) | 0fb9a57e02b3f22570ac73725116ee961e92f9acdfc1f2d68e91036619a30d10 | Used (staffing map) |
| p18b/bls_hours/labor-productivity-detailed-industries.xlsx (BLS, released 2026-09-24; manual) | 9c1213923977e6dcefd20b6185537434e9057428cb9a16b3329a8ccb4dd117dd | 2019 hours per job only |
| stlfed_rps_genai/2026-12-01/genai_tracker_All_Results.xlsx (RPS) | 25d98339c8cecfc8612e36e8e469629324246505673651f814746bde82590877 | Dose |
| btos_ai/2026-11-05/AI_Core_Questions.xlsx (BTOS national, sector, subsector, state) | e058a098af64427b0cf0c1455435023aeb9a84142a55175d322687e61a3da3ce | Dose |
| p4_oews_2019_ind/2026-11-05/oesm19in4.zip (OEWS May 2019 national industry) | 384b7dff0f56059b0d84e966a4858b595fd0613c35fef7e5feab43cee9b73eaa | Fallback map; fill for suppressed mass |
| p18b/bea_sagdp/2026-12-07/SAGDP.zip | 3d3c5bc7bd243138cd4ec07d6f5e862bdb533683a538c3a6db61aa2fbc7085ef | Outcomes ≤2019, flags ≤2022 |
| p18b/bea_sqgdp/2026-12-07/SQGDP.zip | 1649260cdceb4166d350fe5cc7d56c796dcaacdefa15d302b0d3a23c7fda7f2c | Outcomes ≤2019Q4 |
| p18b/btos_state/2026-12-07/State.xlsx | 01df1a5879c07f47b06c56a981a26e3f569eec07b713ddad9264de9799fb817c | Held |
| p18b/btos_state/2026-12-07/State_v1.xlsx | fbe817174c05f6d792ce70c32d271386d88b01fc998a688cd8ec5488728d1197 | Held |
| p18b/btos_state/2026-12-07/Subsector.xlsx | 5781ab076d4caf58d3730f287ccc55d1b55be5b7fc1f6aa970d263509b63f057 | Held |
| p18b/btos_state/2026-12-07/Subsector_v1.xlsx | 412c28703e5162bc5e0e7722679986a3996d60a9f84d2111d77931b30d947c18 | Held |
| p18b/ces_state/2026-12-07/ces_state_b0_2014-2019.json | 759951dcf230291d5124248b92b8c077ec39b2becfdf5eacb29c76965e061b62 | Used |
| p18b/ces_state/2026-12-07/ces_state_b1_2014-2019.json | 2a6c4cdd7e7448fed6cd93c1782dd94c6fd0a545ff232442f8bd5a312b365b8b | Used |
| p18b/ces_state/2026-12-07/ces_state_b2_2014-2019.json | 765e056ee024ebcb97b2ea64dd034147604ff6fe8ca82fbe0bbdbdda875bddd7 | Used |
| p18b/ces_state/2026-12-07/ces_state_b3_2014-2019.json | 5c136b95f273f3bc0f2a488ea3f4a0b63219663ad048360d3a7558b73cee4ae8 | Used |
| p18b/ces_state/2026-12-07/ces_state_smu_hours_b0_2014-2019.json | 44864c6632df680bc46cffd532a3649d1fa900de8a86b65226442036bcc65467 | Used |
| p18b/ces_state/2026-12-07/ces_state_smu_hours_b1_2014-2019.json | e9ab8e2f329c35632e3dab4ca1477f8b9bc00a9173cc5aa9b11972b1b8fb7518 | Used |

QCEW annual single files:

| Year | File | SHA-256 |
|---|---|---|
| 2001 | p7_qcew_annual/2026-11-10/ | 42234f0fb3a9c7ba86338b426837352dd5e46d20353016494bc3ba009a1944e1 |
| 2002 | same | ddf0879991bc09e0712d255fff6b64dfd6791770db4a3d4a6b0af43cdf2a8149 |
| 2003 | same | 52e2286dee5e60213d50aeadf3439911f245060ae70ac2254074a3df83727bee |
| 2004 | same | f363fe380b9b030ec0b6150de36d6baffb773836bccb883f130af6524eead42d |
| 2005 | same | 883b02aac5af7d27c85c500d1d37c13013d32c048f8785d86d71da612dd81d31 |
| 2006 | same | 8962b4c72e5ba6d209fd6994b97464bac3b0f32a9d86ad1f6f5be23dad791763 |
| 2007 | same | c5929731b4e3dbe491faf5663248407f39edc5f85b4277f9c643a2e727566a30 |
| 2008 | same | 1a7c161f666fba64972bef60daca9b4fa7d88814ff12f68e7383c90714dbc9ae |
| 2009 | same | 0bedd5a843efd3e611d82d18b9c4688ef154caba160620f7ae30d04dbbd1c042 |
| 2010 | p18b/qcew_annual/2026-12-07/ | 7e16346d408eee039f776e04bac0ad78d5619bba2e1974a36a1514dc70339923 |
| 2011 | same | 2cd4665f003e8e189d325a0a43d2d011d9ae851ed83f7fb9bd5754181dc9cd7d |
| 2012 | same | 8722ceb01567a4cc5e68f0de9a2fe91ee6b55e6d4f4a6f07b6097a348ac2ffb3 |
| 2013 | same | 4485d675aa0fea95e4763a998c6558e36a994f00ac6c5557e714484a52a0c893 |
| 2014 | same | a8656a37cedb9a7860561eac80d3c36b4cf450083df6cdd403c37c38fd520e92 |
| 2015 | same | 7d520fdabf07f48b83b3596f8d969dd0ef45b3b2a4e42531c743d0108d1b8cc3 |
| 2016 | same | 29d62214a154b71a9b1b13b6e52bc927c39c2ed888f1a23d8cb2361bee9af7f8 |
| 2017 | same | f0f6f86ebd3493d7b6ac1e6f0ef7f7f937d16ed0494d18a47fd78afa0a29e09d |
| 2018 | same | 7a5f948c28ef7f5498bb3522d36c80eb6ca8fed1942159dc897286f648b6115e |
| 2019 (held, used) | p7_v9_qcew2019/2026-11-29/ | ce3b0bbab9098170cd7f646908e6dfa6181db4119edfdb21f80ae415be1eae29 |
| 2019 (new pull, unopened) | p18b/qcew_annual_post/2026-12-07/ | ce3b0bbab9098170cd7f646908e6dfa6181db4119edfdb21f80ae415be1eae29 (identical) |
| 2020 | same, unopened | dbc9eea24a9dd1d7d5c011defba76e47f6d938b714933c851517e2737d02be44 |
| 2021 | same, unopened | 96fc23b5f16adeaed7a97ae4063bb59feda1471c635082c4ccdcd6c42882d209 |
| 2022 | same, unopened | 29f852b0f6405615b45e41d40e930d2e93dd8cecab505f8395b0ceb50061551d |
| 2023 | same, unopened | 6284aff110a81196803c4f2ab8613a511838878d1763b8a1a8a21231200b8f61 |
| 2024 | same, unopened | 334ac1ec9101f516ed9698859a165666c6f6d08a51b35cb5fc1e1bf62e06b0da |
| 2025 | same, unopened | 94ebbc589b1b500671c1fd507e2589a9eeb24dcd30eb07f1ce37b0018643f865 |

The 2019–2025 checksums match qcew_annual_post/2026-12-07/SHA256SUMS (provenance in provenance.jsonl).

## Seeds

- Design simulation and all reruns: **20261207**.
- Historical block-slope covariance (B = 9,999): 20261207 + 18.
- Look-1 reproducibility check (plan Section 9): 20261207 and 20261208.

## Mask

- Primary: BEA published every year 2009–2022 and QCEW disclosed 2009–2019; **2,508 of 2,907 cells**, 1.2% of 2019 employment lost. At look 1 the mask extends to 2025 (look 2: 2026); cells and employment lost are reported.
- Supplementary 6-3-3 blocks: QCEW 2001–2019, two lines without a comparable NAICS 2002→2007 code set dropped; 2,344 cells, 2.8% lost (crosswalk_633.csv).

## Staffing map

- **Selected: state × industry**, OEWS May 2019 research file (sha256 above). Published major-group mass over the line's total; suppressed mass filled with the national industry mix; suppressed code total gives covered 0. Covered mass 0.990 of employment; 2,316 of 2,508 cells (99.1% of employment) at least 80% covered; 52 cells covered 0.
- Dose SD across lines 0.443 (look 1) and 0.519 (look 2 proxy); within-industry SD 0.065 and 0.074; mean 1.545.
- Fallback (national staffing) reproduced by `--staffing national`; its real placebos are bit-identical to sim_v2.
- Doses: RPS 2025 equal-weight mean of four waves; look-2 proxy February–August 2026 (full-year 2026 governs at look 2); BTOS original question 2025Q1–Q3, subsector or sector, SD 5.884.

## Real placebos (2015–19 vs 2010–14) and gates

| Placebo | Fallback | State map (governs) | Gate | Pass |
|---|---|---|---|---|
| RPS, look 1 | +0.345 | +0.224 | ±0.263 | Yes |
| RPS, look 2 (proxy dose) | +0.278 | +0.180 | ±0.198 | Yes |
| BTOS, look 1 | +0.0703 | +0.0703 | ±0.0198 (0.263 × 0.443 / 5.884) | No |
| BTOS, look 2 | +0.0703 | +0.0703 | ±0.0175 (0.198 × 0.519 / 5.884) | No |
| Within-industry RPS, look 1 / 2 (descriptive) | — | −3.96 / −3.13 | — | — |

## Simulations run

| Output folder | Content | Status |
|---|---|---|
| sim/ | v1: bootstrap choice on four synthetic designs; null and alternatives on 2010–19 blocks; quarterly panel | Done (0dd257a9) |
| sim_v2/ | v2: quarterly noise fix; plan support rule; BTOS placebo; B = 9,999 subset (null R = 1,000, full pass-through R = 500); 6-3-3 panel | Done (967316ee) |
| sim_v3_relfix/ | Combined-panel reliability-0.5 fix; scenarios 4–6, R = 500, B = 499 | Done (5dd09f1e) |
| prefreeze/ | Hours-weighted mean; 14 × 14 block-slope covariance (B = 9,999); dCDH 2024Q3 synthetic check; mapping and large-firm correlations | Done (5dd09f1e) |
| sim_v4_state/ | State staffing: combined scenarios 0–6 at B = 499; null at B = 9,999 (R = 1,000); full pass-through at B = 9,999 (R = 500); 6-3-3 and v1c panels; synthetic sector-WCR size check | **Running** |

**WCR size under state staffing (filled 2026-12-07 19:35 PT):** synthetic designs (1,000 reps, B = 499): sector WCR rejects 8.1–8.9% at nominal 10% and 1.5–2.1% at 2% (product weights 9.7–25.0%, analytic CV1 16.6–25.7%). Historical blocks (v1 panel, B = 499): 90% coverage of RPS 89.3% (look 1) and 88.0% (look 2) under the null, 87.4–90.2% at 0.2–0.4 per SD and full pass-through; null rejection at 10%: 10.7% (look 1), 12.0% (look 2). Passes the pre-set rule (≤ 1.5× nominal, ≥ 85% coverage): sector WCR is retained. B = 9,999 subset still running; recorded when done. Rule: kept if rejection ≤ 1.5 × nominal and 90% coverage ≥ 85%; otherwise the pre-set fallback order; if none passes, combined-panel direction labels are withheld.

## Still to do before the freeze-commit marker

1. Fill the WCR size line above and in plan v1.6, Section 4; commit sim_v4_state outputs.
2. Commit plan v1.6 and this record; write that commit's hash to papers/p18b_ai_use_productivity/FREEZE_COMMIT (author OK required).
