#!/bin/bash
# waits for DONE, then writes the v4 (state staffing) tables and a synthetic size summary
W=/home/marek/ai-labor-wt-p18b; A=$W/papers/p18b_ai_use_productivity/analysis; O=$A/sim_v4_state
until [ -f $O/DONE ]; do sleep 60; done
cd $W; export PYTHONPATH=src OMP_NUM_THREADS=1
PY="nice -n 19 taskset -c 4 /home/marek/ai-labor-program/.venv/bin/python -W ignore"
$PY -m ailabor.analysis.p18b_sim_report_v2 $A/sim $O $O/tables_v4_state.md > $O/log_report.txt 2>&1
$PY - > $O/synthetic_summary.md 2>>$O/log_report.txt <<'PY'
import pandas as pd
d = pd.read_parquet("papers/p18b_ai_use_productivity/analysis/sim_v4_state/synthetic_20261207.parquet")
o = pd.read_parquet("papers/p18b_ai_use_productivity/analysis/sim/synthetic_20261207.parquet")
rows = []
for nm, x in (("national (v1)", o), ("state (v4)", d)):
    for g, y in x.groupby("design"):
        rows.append({"Staffing": nm, "Design": g, "R": len(y), **{f"{c} rej. 10%": round(100 * (y[c] <= 0.10).mean(), 1) for c in ("p_sector", "p_prod", "p_analytic")}})
print(pd.DataFrame(rows).to_markdown(index=False))
PY
echo "REPORT_DONE $(date -Is)" > $O/REPORT_DONE
