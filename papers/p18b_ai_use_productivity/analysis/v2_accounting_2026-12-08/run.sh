#!/bin/bash
# P18b v2 accounting (exploratory, not pre-registered), single run. nice 19, allowed cores of spark-5856.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/v2_accounting_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $O/status.txt
nice -n 19 taskset -c 0,1,5-9,15-19 /home/marek/ai-labor-program/.venv/bin/python papers/p18b_ai_use_productivity/analysis/p18b_v2_accounting.py $O > $O/log.txt 2>&1
echo "rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
