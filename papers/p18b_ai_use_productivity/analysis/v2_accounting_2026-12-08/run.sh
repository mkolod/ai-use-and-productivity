#!/bin/bash
# P18b v2 accounting (exploratory, not pre-registered), single run. nice 19, allowed cores of .
set -u
cd "$(git rev-parse --show-toplevel)"
O=papers/p18b_ai_use_productivity/analysis/v2_accounting_2026-12-08
export PYTHONPATH=src OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
echo "start $(date -u +%FT%TZ)" > $O/status.txt
${PY:-python} papers/p18b_ai_use_productivity/analysis/p18b_v2_accounting.py $O > $O/log.txt 2>&1
echo "rc=$? $(date -u +%FT%TZ)" >> $O/status.txt
