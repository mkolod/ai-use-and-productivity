#!/bin/bash
# After the v4.2 run: v1 shared-outcome correct-verdict counts (post-processing of the archived v1 joint run). Core 4, one process.
set -u
cd /home/marek/ai-labor-wt-p18b
A=papers/p18b_ai_use_productivity/analysis
O=$A/look2_wcr_v2_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
until grep -q "^DONE" $O/status.txt 2>/dev/null; do sleep 30; done
nice -n 19 taskset -c 4 /home/marek/ai-labor-program/.venv/bin/python -W ignore $A/p18b_look2_joint_verdicts.py $A/look2_wcr_2026-12-08/joint $A/look2_wcr_2026-12-08/joint/joint_verdicts_v1.json > $O/after.log 2>&1
echo "v1 joint verdicts rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
echo "ALLDONE $(date -u +%FT%TZ)" >> $O/status.txt
FX=$O/reference_fixture_2026_targets_v2.json
nice -n 19 taskset -c 4 /home/marek/ai-labor-program/.venv/bin/python -W ignore $A/p18b_look2_reftests.py --out $A/look2_reftests_2026-12-08 --fixture-v2 $FX $(sha256sum $FX | cut -d' ' -f1) $A/look2_weights_v2_2026-12-08/look2_weights_v2.json $(cut -d' ' -f1 $A/look2_weights_v2_2026-12-08/look2_weights_v2.sha256) > $O/after_fixture.log 2>&1
echo "fixture v2 reftest rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
echo "ALLDONE2 $(date -u +%FT%TZ)" >> $O/status.txt
