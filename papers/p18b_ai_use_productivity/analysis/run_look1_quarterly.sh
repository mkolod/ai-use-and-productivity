#!/bin/bash
# P18b look 1 quarterly BTOS state panel (plan v1.6 section 5) after the CES 2014-2025 pull.
# Output: look1_2026-12-07_rerun/quarterly. Core 4 of spark-5856, nice 19.
set -u
cd /home/marek/ai-labor-wt-p18b
OUT=papers/p18b_ai_use_productivity/analysis/look1_2026-12-07_rerun/quarterly
PY=/home/marek/ai-labor-program/.venv/bin/python
mkdir -p $OUT
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $OUT/status.txt
nice -n 19 taskset -c 4 $PY -W ignore papers/p18b_ai_use_productivity/analysis/p18b_look1_quarterly.py $OUT > $OUT/log_quarterly.txt 2>&1
rc=$?
echo "quarterly rc=$rc $(date -u +%FT%TZ)" >> $OUT/status.txt
git add $OUT
git commit -q -m "P18b look 1 quarterly BTOS state panel outputs (plan v1.6 section 5; rc=$rc)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019iVxjYhyvXHdAPbGGiSaMe" && git push -q origin p18b-sim && echo "committed+pushed $(git rev-parse --short HEAD) $(date -u +%FT%TZ)" >> $OUT/status.txt || echo "commit/push FAILED $(date -u +%FT%TZ)" >> $OUT/status.txt
