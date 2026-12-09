# Does AI Use Explain the US Productivity Pickup?

Code, frozen plans and paper sources for Marek Kolodziej, "Does AI Use Explain the US Productivity Pickup? Early Evidence from States, Industries and the Industries That Supply AI" (working paper, draft v2.2, December 2026; not peer reviewed).

**Findings in brief.** US labor productivity has grown about 1.4 percentage points a year faster since late 2022 than over 2005–22. Across 2,350 state-by-industry cells, the link between predicted generative-AI time savings and productivity acceleration is positive but too imprecise to tell zero from the gain that full conversion of saved time into output would imply. In an accounting exercise, four broad industries that supply AI (software, hosting, computer systems design, hardware) contributed about 0.30 points a year to a matched 57-industry acceleration of the same size, mostly because their employment growth slowed while output kept growing. Industries with more AI-exposed tasks pulled ahead after 2022, but they were already pulling ahead before 2020, and the excess over that trend is not distinguishable from zero once inference allows for broad-sector shocks.

- Paper (SSRN): https://ssrn.com/abstract=7802820 (DOI 10.2139/ssrn.7802820)
- Working-paper PDF: [`working-paper/does_ai_use_explain_the_productivity_pickup.pdf`](working-paper/does_ai_use_explain_the_productivity_pickup.pdf), a copy for convenience; the canonical version is on SSRN (abstract 7802820).
- Archived release (Zenodo): https://doi.org/10.5281/zenodo.24992795 (version 2.2; all versions: https://doi.org/10.5281/zenodo.24992794)
- Companion paper and repository: "US Productivity since ChatGPT: Back to the Postwar Pace" (SSRN 7802720), [github.com/mkolod/productivity-since-chatgpt](https://github.com/mkolod/productivity-since-chatgpt)

## How to cite

```
Kolodziej, Marek (2026). "Does AI Use Explain the US Productivity Pickup? Early Evidence from
States, Industries and the Industries That Supply AI." Working paper, draft v2.2.
SSRN working paper 7802820, doi:10.2139/ssrn.7802820. Code and data:
https://doi.org/10.5281/zenodo.24992795
```

Machine-readable metadata are in `CITATION.cff`.

## Repository map

| Path | Contents |
|---|---|
| `paper/` | Paper source (`ai_use_and_productivity.md`), build script, LaTeX template and filter, figure scripts and figure data |
| `plans/` | Frozen analysis plan v1.6, pre-freeze and freeze records, the freeze marker `FREEZE_COMMIT` read by the blind loaders (see "Pre-registration"), look-2 pre-registration v4.3 with its validation record and freeze record, look-1 results note |
| `analysis/` | Analysis scripts, `METHODS.md` (methods mapped to code and tests), dated output directories with specification notes, logs and results |
| `src/ailabor/analysis/ai_use_*.py` | Blind data loaders, design simulation and report code |
| `src/ailabor/ingest/ai_use.py` | Download code for the scripted raw inputs |
| `src/ailabor/build/` | Occupation crosswalks and the task-exposure helper used by the event studies |
| `tests/unit/test_blind_analysis.py` | Tests of the blinding rule and loaders |
| `scripts/download_data.sh` | Downloads the scripted inputs and lists the manual ones |
| `config/sources.yaml` | Registry of every data source: URL, version, licence, redistribution terms |
| `data/provenance.jsonl` | Checksums and dates of the raw files used |
| `WITHHELD.json` | Files withheld from every commit, with their SHA-256 |
| `COMMIT_MAP.tsv` | Map from the original development commits to this repository's commits |

## Requirements and setup

Python 3.12 with [uv](https://docs.astral.sh/uv/), R 4.x (figures only), pandoc 3 and tectonic (paper PDF).

```bash
git clone https://github.com/mkolod/ai-use-and-productivity && cd ai-use-and-productivity
uv sync --locked --extra dev          # exact environment from uv.lock, with pytest
uv run pytest tests/unit/test_blind_analysis.py
```

R packages are pinned in `renv.lock` (`Rscript -e 'renv::restore()'`).

## How to reproduce

Times are approximate single-core figures from the original runs; we did not re-time them on other hardware.

| Step | Command (from the repository root) | Time |
|---|---|---|
| 1. Data download | `bash scripts/download_data.sh` (then place the manual files it lists) | 10–30 min |
| 2. Look-1 planned tests | `analysis/run_look1_rerun.sh` (a run record; see "Path history") | about 1–3 h (B = 9,999) |
| 3. Event studies | `bash analysis/rr_v3_2026-12-08/run.sh` and `.../v2paper_bea57_es_2026-12-08` scripts | about 1–2 h each |
| 4. Decomposition | `bash analysis/v2_accounting_2026-12-08/run.sh` | minutes |
| 5. Figure data and figures | `uv run python paper/fig_data.py && Rscript paper/figures.R` | under 1 min |
| 6. Paper PDF | `cd paper && sh build.sh` | under 1 min |

Every output directory holds the outputs used in the paper, so steps 5 and 6 run without any data download. Each analysis directory's `run.sh` names the script and settings that produced it (with the paths of the time; see "Path history"); `METHODS.md` maps every table and figure to its code.

## Pre-registration

- **Planned tests.** The state-by-industry cross-section and the quarterly state panel follow `plans/ai_use_productivity_plan_v1.6.md`, frozen on 8 December 2026 at 03:27 UTC before the code loaded any post-2022 outcome. The freeze commit is tagged in the original repository and recorded in `plans/freeze_record_2026-12-07.md` and `plans/FREEZE_COMMIT` (which holds the original commit hash; `COMMIT_MAP.tsv` gives its hash here). The loaders refuse outcome years after 2022 until that marker exists.
- **Second look (September 2027).** `plans/look2_v4.3/` holds the frozen look-2 pre-registration v4.3 (a descriptive event study), its validation record and freeze record; the tag `p18b-look2-prereg-v4.3` marks it.
- **Exploratory work.** Everything else (the decomposition, the event studies, the follow-up checks) was specified after the look-1 results were seen. Directories whose specification note was committed before computation say so in their `SPEC.md`, and Appendix A8 of the paper lists them.

## Path history

Release v2.2 (archived on Zenodo) and the earlier tags use the development layout. In December 2026 the paths were given neutral names in one commit, without rewriting history:

| Before (v2.2) | Now |
|---|---|
| `papers/p18b_ai_use_productivity/paper/p18b_paper.md`, `figures/p18b_f*` | `paper/ai_use_and_productivity.md`, `paper/figures/f*` |
| `papers/p18b_ai_use_productivity/plan/p18b_*` | `plans/*` (the `p18b_` prefix dropped) |
| `papers/p18b_ai_use_productivity/FREEZE_COMMIT` | `plans/FREEZE_COMMIT` |
| `papers/p18b_ai_use_productivity/analysis/p18b_*.py` | `analysis/*.py` (prefix dropped) |
| `src/ailabor/analysis/p18b_load.py`, `p18b_sim*.py`, `src/ailabor/ingest/p18b.py` | `ai_use_load.py`, `ai_use_sim*.py`, `ingest/ai_use.py` |
| `tests/unit/test_p18b_blind.py`, `data/provenance_p18b.jsonl` | `tests/unit/test_blind_analysis.py`, `data/provenance.jsonl` |
| raw-data folders `data/raw/p18b/`, `data/raw/manual/p18b/`, `data/raw/p7_qcew_annual/`, `data/raw/p7_v9_qcew2019/` | `data/raw/ai_use/`, `data/raw/manual/ai_use/`, `data/raw/qcew_annual_2001_2009/`, `data/raw/qcew_annual_2019/` |

The frozen records keep their content byte for byte, so they still name the old paths: the plans, pre-freeze and freeze records, the look-2 pre-registration and its records, `FREEZE_COMMIT`, `data/provenance.jsonl`, `COMMIT_MAP.tsv`, and every dated output directory under `analysis/` (its `run.sh`, logs, `SPEC.md` notes and results), as do `analysis/run_look1*.sh`. Read `papers/p18b_ai_use_productivity/` there as the repository root, `plan/` as `plans/`, and drop the `p18b_` prefix from script names. The tag `p18b-look2-prereg-v4.3` keeps its name. Generated table headings and labels in the report code still read "P18b" so that the committed tables rebuild byte for byte; "P18b" was the development label of this paper and "P18" that of the companion paper.

## Data

No raw data are included; `scripts/download_data.sh` fetches the scripted sources and `config/sources.yaml` records each source's URL, version and terms.

| Source | Use | Terms |
|---|---|---|
| BEA regional GDP by state and industry (SAGDP, SQGDP), BEA input-output tables, BEA fixed assets | Output, I-O and ICT checks | US government work, public domain; cite BEA |
| BLS QCEW, CES state series, OEWS (May 2019 research file and national industry staffing), BLS detailed-industry productivity | Jobs, hours, staffing weights, outcomes | US government work, public domain; cite BLS |
| Census BTOS (AI use by state, sector, subsector) and SUSB | Firm AI-use dose, size controls | US government work, public domain; cite Census |
| Eloundou et al. (2024) occupation exposure | Task exposure | MIT; cite the paper |
| Dingel and Neiman (2020) | Occupation crosswalk check | GPL-3.0 repository; cite the paper |
| St. Louis Fed Real-Time Population Survey (Bick, Blandin and Deming) generative-AI tracker | AI time-savings dose | Not redistributed; see below |

**Withheld RPS files.** Files that contain Real-Time Population Survey tracker values (occupation-level hours saved, and doses built from them for lines, cells and sectors) are left out of every commit; `WITHHELD.json` lists each path with the SHA-256 of every version. To rebuild them, download the tracker workbook from the St. Louis Fed (`genai_tracker_All_Results.xlsx`, see `config/sources.yaml`) into `data/raw/stlfed_rps_genai/<date>/` and rerun the scripts. Without it, the RPS-dose estimates cannot be recomputed, and `fig_data.py` keeps the committed `contributions.csv` instead of rebuilding it. Results quoted in the paper and the committed results files that contain only estimates remain in the repository.

## Licence

One file, `LICENSE`: MIT for code, CC BY 4.0 for the paper text, figures and documentation; data follow each source's terms.

## AI assistance and conflict of interest

The author used an AI assistant (Claude, Anthropic) for coding and drafting and reviewed all content, for which the author is responsible. Commit messages keep the `Co-Authored-By` lines that record the assistant's part.
