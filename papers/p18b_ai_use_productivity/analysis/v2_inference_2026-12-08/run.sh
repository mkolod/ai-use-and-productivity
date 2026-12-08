#!/bin/bash
# P18b v2 inference (exploratory, not pre-registered; part mbar feeds the look-2 prereg).
# Pilot (B = 199, every part, into ./pilot) then the full run (B = 9,999), then report, commit, push.
# Core 4 of spark-5856 only (P18b exception, author 12-07), nice 19. Launch with:
#   nohup bash papers/p18b_ai_use_productivity/analysis/v2_inference_2026-12-08/run.sh >/dev/null 2>&1 &
set -u
cd /home/marek/ai-labor-wt-p18b
OUT=papers/p18b_ai_use_productivity/analysis/v2_inference_2026-12-08
PY=/home/marek/ai-labor-program/.venv/bin/python
SCRIPT=papers/p18b_ai_use_productivity/analysis/p18b_v2_inference.py
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $OUT/status.txt
for part in q mbar rps cov es cs report; do
  nice -n 19 taskset -c 4 $PY -W ignore $SCRIPT $part --out $OUT/pilot --boot 199 >> $OUT/log_pilot.txt 2>&1
  rc=$?; echo "pilot $part rc=$rc $(date -u +%FT%TZ)" >> $OUT/status.txt
  [ $rc -ne 0 ] && { echo "PILOT FAILED at $part" >> $OUT/status.txt; exit 1; }
done
for part in q mbar rps cov es cs report; do
  nice -n 19 taskset -c 4 $PY -W ignore $SCRIPT $part --out $OUT --boot 9999 >> $OUT/log.txt 2>&1
  rc=$?; echo "full $part rc=$rc $(date -u +%FT%TZ)" >> $OUT/status.txt
done
echo "$(date -u +%FT%TZ)" > $OUT/DONE
git add $OUT
git commit -q -m "P18b exploratory, not pre-registered: v2 inference outputs (review additions; archived M-bar for the look-2 prereg)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019iVxjYhyvXHdAPbGGiSaMe" && git push -q origin p18b-sim && echo "committed+pushed $(git rev-parse --short HEAD) $(date -u +%FT%TZ)" >> $OUT/status.txt || echo "commit/push FAILED $(date -u +%FT%TZ)" >> $OUT/status.txt
