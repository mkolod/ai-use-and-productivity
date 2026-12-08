#!/bin/bash
# P18b v3 trend bounds, sector bands, frozen look-2 weights (exploratory). Core 4 of spark-5856 (author-approved for P18b), nice 19.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/rr_v3_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
nice -n 19 taskset -c 4 /home/marek/ai-labor-program/.venv/bin/python -W ignore papers/p18b_ai_use_productivity/analysis/p18b_rr_v3.py --out $O --boot 9999 > $O/log.txt 2>&1
echo "rc=$? $(date -u +%FT%TZ)" > $O/DONE
