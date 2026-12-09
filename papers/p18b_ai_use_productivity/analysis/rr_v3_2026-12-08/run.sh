#!/bin/bash
# P18b v3 trend bounds, sector bands, frozen look-2 weights (exploratory). of (author-approved for P18b), nice 19.
set -u
cd "$(git rev-parse --show-toplevel)"
O=papers/p18b_ai_use_productivity/analysis/rr_v3_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
${PY:-python} -W ignore papers/p18b_ai_use_productivity/analysis/p18b_rr_v3.py --out $O --boot 9999 > $O/log.txt 2>&1
echo "rc=$? $(date -u +%FT%TZ)" > $O/DONE
