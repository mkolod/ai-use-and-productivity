#!/bin/bash
# P18b look 1 RERUN (loader fix fa57c946, runner unchanged): runner, then the 14x14 persistence covariance on the selected map (same script as
# pre-freeze, seed +18), then DONE; then commit and push the outputs. Core 4 of spark-5856, nice 19.
set -u
cd /home/marek/ai-labor-wt-p18b
OUT=papers/p18b_ai_use_productivity/analysis/look1_2026-12-07_rerun
PY=/home/marek/ai-labor-program/.venv/bin/python
mkdir -p $OUT
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $OUT/status.txt
nice -n 19 taskset -c 4 $PY -W ignore papers/p18b_ai_use_productivity/analysis/p18b_look1.py look1 --out $OUT > $OUT/log_look1.txt 2>&1
rc1=$?
echo "look1 rc=$rc1 $(date -u +%FT%TZ)" >> $OUT/status.txt
nice -n 19 taskset -c 4 $PY -W ignore papers/p18b_ai_use_productivity/analysis/p18b_prefreeze_checks.py $OUT/persistence_selected_map > $OUT/log_persistence.txt 2>&1
rc2=$?
echo "persistence rc=$rc2 $(date -u +%FT%TZ)" >> $OUT/status.txt
echo "$(date -u +%FT%TZ) look1_rc=$rc1 persistence_rc=$rc2" > $OUT/DONE
git add $OUT
git commit -q -m "P18b look 1 rerun after the QCEW NAICS 2022 crosswalk fix fa57c946 (plan v1.6; look1_rc=$rc1, persistence_rc=$rc2)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019iVxjYhyvXHdAPbGGiSaMe" && git push -q origin p18b-sim && echo "committed+pushed $(git rev-parse --short HEAD) $(date -u +%FT%TZ)" >> $OUT/status.txt || echo "commit/push FAILED $(date -u +%FT%TZ)" >> $OUT/status.txt
