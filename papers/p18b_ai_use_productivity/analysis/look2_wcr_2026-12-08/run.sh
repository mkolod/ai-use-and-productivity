#!/bin/bash
# P18b look-2 restricted-bootstrap validation. spark-5856 core 4 only (author-approved for P18b), nice 19, one process at a time.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/look2_wcr_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/home/marek/ai-labor-program/.venv/bin/python
P=papers/p18b_ai_use_productivity/analysis/p18b_look2_wcr.py
R=papers/p18b_ai_use_productivity/analysis/p18b_look2_wcr_report.py
run() { nice -n 19 taskset -c 4 $PY -W ignore "$@"; }
run $P --out $O/main --seed 20261207 --reps 2000 --boot 999 --checks > $O/main.log 2>&1; r1=$?
echo "main rc=$r1 $(date -u +%FT%TZ)" >> $O/status.txt
run $P --out $O/confirm --seed 20261208 --reps 2000 --boot 999 > $O/confirm.log 2>&1; r2=$?
echo "confirm rc=$r2 $(date -u +%FT%TZ)" >> $O/status.txt
run $P --borderline $O/main --out $O/b9999 --n 60 --boot 9999 > $O/b9999.log 2>&1; r3=$?
echo "b9999 rc=$r3 $(date -u +%FT%TZ)" >> $O/status.txt
run $P --joint --out $O/joint --seed 20261207 --reps 400 --boot 999 > $O/joint.log 2>&1; r4=$?
echo "joint rc=$r4 $(date -u +%FT%TZ)" >> $O/status.txt
[ -f $R ] && run $R $O >> $O/status.txt 2>&1
echo "DONE $(date -u +%FT%TZ)" >> $O/status.txt
