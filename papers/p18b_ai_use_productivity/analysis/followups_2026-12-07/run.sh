#!/bin/bash
# P18b follow-up checks (exploratory, not pre-registered), single run of the spec addendum. Core 4 of spark-5856, nice 19.
set -u
cd /home/marek/ai-labor-wt-p18b
O=papers/p18b_ai_use_productivity/analysis/followups_2026-12-07
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $O/status.txt
nice -n 19 taskset -c 4 /home/marek/ai-labor-program/.venv/bin/python -W ignore papers/p18b_ai_use_productivity/analysis/p18b_followups.py --out $O > $O/log.txt 2>&1
rc=$?
echo "rc=$rc $(date -u +%FT%TZ)" >> $O/status.txt
git add $O/tables.md $O/results.json $O/log.txt $O/status.txt $O/run.sh
git commit -q -m "P18b exploratory, not pre-registered: follow-up check outputs, single run of the spec addendum (rc=$rc)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019iVxjYhyvXHdAPbGGiSaMe" -- $O && git push -q origin p18b-sim && echo "committed+pushed $(git rev-parse --short HEAD)" >> $O/status.txt || echo "commit/push FAILED" >> $O/status.txt
