#!/bin/bash
# P18b exploratory event study, single run of spec v1. Core 4 of spark-5856, nice 19; commits and pushes outputs.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/event_study_2026-12-07
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $O/status.txt
nice -n 19 taskset -c 4 /home/marek/ai-labor-program/.venv/bin/python -W ignore papers/p18b_ai_use_productivity/analysis/p18b_event_study.py --out $O > $O/log.txt 2>&1
rc=$?
echo "rc=$rc $(date -u +%FT%TZ)" >> $O/status.txt
git add $O/tables.md $O/results.json $O/event_study_*.png $O/log.txt $O/status.txt
git commit -q -m "P18b exploratory event study outputs, single run of spec v1 (rc=$rc)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019iVxjYhyvXHdAPbGGiSaMe" -- $O && git push -q origin p18b-sim && echo "committed+pushed $(git rev-parse --short HEAD)" >> $O/status.txt || echo "commit/push FAILED" >> $O/status.txt
