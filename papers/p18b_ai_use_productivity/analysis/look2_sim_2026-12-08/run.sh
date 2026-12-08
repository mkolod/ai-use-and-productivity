#!/bin/bash
# P18b look-2 size/coverage/power simulation (prereg v3 validation item 2). spark-5856 core 4 only (author-approved for P18b), nice 19, one process.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/look2_sim_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/home/marek/ai-labor-program/.venv/bin/python
nice -n 19 taskset -c 4 $PY -W ignore papers/p18b_ai_use_productivity/analysis/p18b_look2_sim.py --out $O --reps 2000 --boot 999 --checks > $O/log.txt 2>&1
rc=$?
nice -n 19 taskset -c 4 $PY papers/p18b_ai_use_productivity/analysis/p18b_look2_sim_report.py $O >> $O/log.txt 2>&1
echo "rc=$rc report_rc=$? $(date -u +%FT%TZ)" > $O/DONE
