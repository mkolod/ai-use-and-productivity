"""P18b paper v1: tidy figure inputs from committed look-1 outputs (presentation only).

No estimation. Reads three committed output files on branch p18b-sim and writes tidy CSVs that
figures.R draws (house style, docs/figure_style.md):

  1. analysis/rr_v3_2026-12-08/results.json -> figures/data/event_study.csv
     Event-study coefficients (% gap, 75th vs 25th percentile industry, relative to 2022) with
     12-sector wild cluster bootstrap-t pointwise 90%/95% intervals and simultaneous (sup-t) 90%
     bands, for the employment-weighted RPS and Eloundou exposures (results note v3.3, Figs 1-2).
  2. analysis/explore_industry_contrib_2026-12-07/industry_contributions.csv
     -> figures/data/contributions.csv: contribution = 2019 output share x acceleration (pp/yr),
     57 matched lines (results note v3.3, Table 5; industry gains summary).
  3. analysis/v2_accounting_2026-12-08/results.json -> figures/data/bridge.csv: the exact
     decomposition of the chained matched-line acceleration (results note v3.3, Section 4.1).

Usage (repo root): python papers/p18b_ai_use_productivity/paper/fig_data.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "analysis"
OUT = Path(__file__).resolve().parent / "figures" / "data"
OUT.mkdir(parents=True, exist_ok=True)

# 1. Event study paths
rr = json.loads((A / "rr_v3_2026-12-08" / "results.json").read_text())
rows = []
for cell, name in [("rps_wls", "Reported AI time savings (RPS)"),
                   ("eloundou_wls", "Task exposure (Eloundou et al.)")]:
    c = rr["cells"][cell]
    b = c["bands"]
    for j, y in enumerate(c["years"]):
        rows.append(dict(
            exposure=name, year=y, est=b["pct"][j],
            lower_0_9=b["0.1"]["pointwise"][j][0], upper_0_9=b["0.1"]["pointwise"][j][1],
            lower_0_95=b["0.05"]["pointwise"][j][0], upper_0_95=b["0.05"]["pointwise"][j][1],
            sup_lo=b["0.1"]["sup"][j][0], sup_hi=b["0.1"]["sup"][j][1]))
    rows.append(dict(exposure=name, year=2022, est=0.0, lower_0_9=0.0, upper_0_9=0.0,
                     lower_0_95=0.0, upper_0_95=0.0, sup_lo=0.0, sup_hi=0.0))
rows.sort(key=lambda r: (r["exposure"], r["year"]))
with open(OUT / "event_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)

# 2. Industry contributions (matched lines only)
SHORT = {
    "Monetary Authorities- central bank, credit intermediation, and related services": "Credit intermediation (banks)",
    "Data processing, hosting, and other information services": "Data processing and hosting",
    "Computer systems design and related services": "Computer systems design",
    "Publishing industries (except Internet)": "Publishing, incl. software",
    "Computer and electronic product manufacturing": "Computer and electronic products",
    "Broadcasting (except Internet) and telecommunications": "Broadcasting and telecom",
    "Management of companies and enterprises": "Management of companies",
    "Insurance carriers and related activities": "Insurance carriers",
    "Food services and drinking places": "Food services and drinking places",
    "Securities, commodity contracts, and other financial investments and related activities": "Securities and investments",
    "Other services (except government and government enterprises)": "Other services",
    "Chemical manufacturing": "Chemicals",
}
SRC2 = A / "explore_industry_contrib_2026-12-07" / "industry_contributions.csv"
if not SRC2.exists():   # withheld (RPS tracker values, see WITHHELD.json): keep the committed contributions.csv
    print("skip contributions.csv: input withheld (WITHHELD.json); committed figure data kept")
lines = [r for r in csv.DictReader(open(SRC2)) if r["group"] == "matched"] if SRC2.exists() else None
if lines is not None:
    assert len(lines) == 57, len(lines)
    tot = sum(float(r["c_out"]) for r in lines)
    prod = sum(float(r["c_out"]) for r in lines if r["ai_producer"] == "True")
    assert abs(tot - 0.2959) < 1e-3 and abs(prod - 0.298) < 1e-3, (tot, prod)
    with open(OUT / "contributions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["line", "industry", "short", "ai_producer", "acc", "out_share", "contribution"])
        for r in lines:
            nm = r["industry"]
            w.writerow([r["line"], nm, SHORT.get(nm, nm), r["ai_producer"], r["acc"], r["out_share"], r["c_out"]])

# 3. Decomposition bridge
br = json.loads((A / "v2_accounting_2026-12-08" / "results.json").read_text())["bridges"]
steps = [
    ("Within industries, 2019 job weights", br["within_job_weighted"], "start"),
    ("Level premia: four AI producers", br["level_premia_producers"], "step"),
    ("Level premia: other industries", br["level_premia_nonproducers"], "step"),
    ("Fixed 2019 output weights", br["within_output_fixed"], "total"),
    ("Weight drift toward accelerating lines", br["weight_drift"], "step"),
    ("Workers moving between lines", br["reallocation_denison"], "step"),
    ("Chained index per matched job", br["aggregate"], "total"),
]
chk = br["within_job_weighted"] + br["level_premia_producers"] + br["level_premia_nonproducers"]
assert abs(chk - br["within_output_fixed"]) < 1e-3, chk
assert abs(br["within_output_fixed"] + br["weight_drift"] + br["reallocation_denison"] - br["aggregate"]) < 1e-3
with open(OUT / "bridge.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order", "label", "value", "kind"])
    for i, (lab, v, k) in enumerate(steps):
        w.writerow([i + 1, lab, v, k])
print("wrote", sorted(p.name for p in OUT.iterdir()))
