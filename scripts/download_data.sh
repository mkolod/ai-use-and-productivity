#!/bin/bash
# Download the scripted raw inputs into data/raw/ (never edited afterwards) and list the manual ones.
# Sources, versions and terms: config/sources.yaml. Set BLS_API_KEY for the CES series (free key from BLS).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
uv run python -m ailabor.ingest.ai_use bea_sagdp bea_sqgdp qcew_annual qcew_annual_post btos_state ces_state ces_state_post
cat <<'MSG'
Manual downloads (place each under data/raw/<name>/<date>/; URLs and checksums in config/sources.yaml and data/provenance.jsonl):
  - BLS labor productivity for detailed industries (xlsx)           -> data/raw/ai_use/bls_hours/
  - BLS OEWS May 2019 state-by-industry research file (xlsx)        -> data/raw/ai_use/oews/
  - BLS QCEW 2009 and 2019 annual single files, OEWS 2019 national industry staffing
  - Census BTOS AI core questions, Census SUSB, BEA input-output and fixed-asset tables
  - Eloundou et al. (2024) occupation exposure (occ_level.csv), Dingel and Neiman (2020)
  - St. Louis Fed RPS generative-AI tracker (genai_tracker_All_Results.xlsx): not redistributed;
    needed only to recompute the RPS-dose results (see WITHHELD.json)
MSG
