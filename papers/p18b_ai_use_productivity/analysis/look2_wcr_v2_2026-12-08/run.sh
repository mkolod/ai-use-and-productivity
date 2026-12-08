#!/bin/bash
# P18b look-2 v4.2 validation: weights v2 + 90% companion bar; restricted bootstrap, CRV1 and CRV3, both seeds.
# spark-5856 core 4 only, nice 19, one process at a time. Code committed before this run (0629f753 + fixes in the next commit).
set -u
cd /home/marek/ai-labor-wt-p18b
A=papers/p18b_ai_use_productivity/analysis
O=$A/look2_wcr_v2_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/home/marek/ai-labor-program/.venv/bin/python
WJ=$A/look2_weights_v2_2026-12-08/look2_weights_v2.json
SHA=$(cut -d' ' -f1 $A/look2_weights_v2_2026-12-08/look2_weights_v2.sha256)
V2="--weights-v2 $WJ --weights-v2-sha $SHA"
P=$A/p18b_look2_wcr.py
run() { nice -n 19 taskset -c 4 $PY -W ignore "$@"; }
run $P --out $O/main --seed 20261207 --reps 2000 --boot 999 --checks $V2 > $O/main.log 2>&1; echo "main rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
run $P --out $O/confirm --seed 20261208 --reps 2000 --boot 999 $V2 > $O/confirm.log 2>&1; echo "confirm rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
run $A/p18b_look2_fixture.py $O/reference_fixture_2026_targets_v2.json --weights-v2 $WJ $SHA > $O/fixture.log 2>&1; echo "fixture rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
run $P --borderline $O/main --out $O/b9999 --n 60 --boot 9999 $V2 > $O/b9999.log 2>&1; echo "b9999 rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
run $P --joint --out $O/joint --seed 20261207 --reps 400 --boot 999 $V2 > $O/joint.log 2>&1; echo "joint rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
run $A/p18b_look2_wcr_report.py $O >> $O/status.txt 2>&1
echo "DONE $(date -u +%FT%TZ)" >> $O/status.txt
