#!/bin/bash
# Borderline B = 9,999 rerun after fixing the CRV3 standard-error index in run_borderline (first run: b9999/, kept).
# Waits for the joint sensitivity to finish so only one process uses core 4.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/look2_wcr_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/home/marek/ai-labor-program/.venv/bin/python
until grep -q "^DONE" $O/status.txt 2>/dev/null; do sleep 20; done
nice -n 19 taskset -c 4 $PY -W ignore papers/p18b_ai_use_productivity/analysis/p18b_look2_wcr.py --borderline $O/main --out $O/b9999_v2 --n 60 --boot 9999 > $O/b9999_v2.log 2>&1
echo "b9999_v2 rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
