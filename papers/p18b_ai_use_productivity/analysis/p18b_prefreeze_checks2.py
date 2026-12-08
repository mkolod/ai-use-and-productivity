"""P18b pre-freeze checks, second batch (no productivity outcome is read at all here).

4. dCDH horizon-0 synthetic-outcome check on the observed BTOS state adoption histories, cohort
   first switching in 2024Q3 (plan v1.4 section 5 classification: first quarter whose share
   differs from the 2023Q4 value by more than 1.0 point). Held-until-switch path: dose held at
   the 2023Q4 value until the first switch, observed afterwards. DID_0 = [mean_w dY(switchers) -
   mean_w dY(controls)] / mean_w (D_2024Q3 - D_2023Q4)(switchers), dY = Y_2024Q3 - Y_2024Q2,
   weights 2019 state hours. Synthetic outcomes Y = theta x path (no noise): (a) held path,
   (b) observed path. p18b_sim has no dCDH estimator (support counts only), so this is a
   hand-built check of the comparison, not of a routine.
7. RPS direct-industry savings vs the occupation-mapped dose by sector; BTOS sector share vs the
   SUSB 2022 share of sector employment in firms with 500+ employees.

Run from the repo root: PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_prefreeze_checks2.py <out_dir>
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.analysis import p18b_load as L
from ailabor.analysis import p18b_sim as S

OUTD = Path(sys.argv[1] if len(sys.argv) > 1 else "out")
OUTD.mkdir(parents=True, exist_ok=True)
res = {}

# ---------------- 4. dCDH horizon-0, 2024Q3 cohort ---------------------------------------------
bq = L.btos_quarterly()
bq = bq[bq.State.isin(L.STATE_ABBR.values())]
qs = sorted(bq.q.unique())
D = bq.pivot(index="State", columns="q", values="pct").reindex(columns=qs)
w19 = L.quarterly_state_panel().assign(st=lambda t: t.state.map(L.STATE_ABBR)) \
    .groupby("st").w2019.first()           # 2019 hours weights only; no lny read
D = D.loc[[s for s in D.index if s in w19.index]]
cols = [str(q) for q in qs]
X = D.to_numpy(float)
base = X[:, 0]
okb = np.isfinite(base)
later = X[:, 1:]
obs = np.isfinite(later) & okb[:, None]
cross = obs & (np.abs(later - base[:, None]) > 1.0)
first = np.where(cross.any(axis=1), cross.argmax(axis=1), np.inf)
first[~okb] = -1
t = cols.index("2024Q3") - 1                      # index in `later`
sw = first == t
ctrl = okb & (first > t) & obs[:, t]
held = X.copy()
for i in range(len(X)):
    if okb[i]:
        stop = len(cols) if not np.isfinite(first[i]) or first[i] < 0 else int(first[i]) + 1
        held[i, :stop] = base[i]
w = w19.reindex(D.index).to_numpy(float)
k, km1 = cols.index("2024Q3"), cols.index("2024Q2")
theta = 1.0
den = np.average(held[sw, k] - base[sw], weights=w[sw])
out4 = dict(states=list(D.index), n_states=len(D), n_unclassifiable=int((~okb).sum()),
            switchers=list(D.index[sw]), controls=list(D.index[ctrl]),
            n_switchers=int(sw.sum()), n_controls=int(ctrl.sum()),
            switchers_up=int((sw & (held[:, k] > base)).sum()),
            switchers_down=int((sw & (held[:, k] < base)).sum()),
            w_switchers={s: float(x) for s, x in zip(D.index[sw], w[sw] / w[sw].sum())},
            w_controls={s: float(x) for s, x in zip(D.index[ctrl], w[ctrl] / w[ctrl].sum())},
            denominator_mean_dD_2023Q4_to_2024Q3=float(den))
for nm, path in (("held", held), ("observed", X)):
    Y = theta * path
    dY = Y[:, k] - Y[:, km1]
    okc = ctrl & np.isfinite(dY)
    oks = sw & np.isfinite(dY)
    num = np.average(dY[oks], weights=w[oks]) - np.average(dY[okc], weights=w[okc])
    out4[f"recovered_theta_{nm}_path"] = float(num / den)
    out4[f"switchers_with_dY_{nm}"] = int(oks.sum())
    out4[f"controls_with_dY_{nm}"] = int(okc.sum())
    out4[f"ctrl_mean_dY_{nm}"] = float(np.average(dY[okc], weights=w[okc]))
# controls observed in 2024Q2 too (dY needs both quarters)
res["dcdh_2024Q3_h0"] = out4
print(json.dumps(out4, indent=1))

# ---------------- 7a. RPS direct industry vs mapped dose -----------------------------------
c, cov, geo = S.combined_setup()
d = pd.read_excel(L.RPS_XLSX, "GenAI_TimeSavings_Ind", header=None)
names = d.iloc[0]
body = d.iloc[3:].set_index(0)
body.index = body.index.astype(str)
rps_sec = {}
for j, nm in names.items():
    if isinstance(nm, str):
        v = pd.to_numeric(body.loc[L.RPS_WAVES_2025, j], errors="coerce")
        rps_sec[nm] = float(v.mean())
NAME2SEC = {"Utilities": "22", "Construction": "23", "Manufacturing": "31-33", "Wholesale Trade": "42",
            "Retail Trade": "44-45", "Transport/Warehousing": "48-49", "Information": "51",
            "Finance & Insurance": "52", "Real Estate & Leasing": "53",
            "Professional & Tech. Serv.": "54", "Management of Cos.": "55", "Admin & Waste Serv.": "56",
            "Education Services": "61", "Health Care & Social Assist.": "62",
            "Arts/Entertainment/Rec.": "71", "Accommodation & Food Serv.": "72", "Other Services": "81",
            "Ag./Forestry/Fishing": "11"}
sec_emp = c.groupby("sector").emp2019.sum()
sec_D1 = c.groupby("sector").apply(lambda t: np.average(t.D1, weights=t.emp2019), include_groups=False)
sec_B = c.groupby("sector").apply(lambda t: np.average(t.B, weights=t.emp2019), include_groups=False)
t7 = pd.DataFrame({"mapped_D1": sec_D1, "btos_B": sec_B, "emp": sec_emp})
t7["rps_direct"] = pd.Series({v: rps_sec.get(k, np.nan) for k, v in NAME2SEC.items()})


def wcorr(a, b, wt):
    m = np.isfinite(a) & np.isfinite(b)
    a, b, wt = a[m], b[m], wt[m]
    ca, cb = a - np.average(a, weights=wt), b - np.average(b, weights=wt)
    return float(np.average(ca * cb, weights=wt) / np.sqrt(np.average(ca ** 2, weights=wt) * np.average(cb ** 2, weights=wt))), int(m.sum())


# ---------------- 7b. BTOS sector share vs SUSB 500+ employment share ----------------------
susb = pd.read_csv(Path(L.RAW).parent.parent.parent / "ai-labor-program/data/raw/census_susb_p16/2026-11-26/us_state_naics_detailedsizes_2022.txt"
                   if not (L.RAW / "census_susb_p16").exists() else
                   sorted((L.RAW / "census_susb_p16").glob("*/us_state_naics_detailedsizes_2022.txt"))[-1],
                   dtype=str, encoding="latin-1")
susb = susb[(susb.STATE == "00")]
susb["EMPL"] = pd.to_numeric(susb.EMPL, errors="coerce")
e = susb.pivot_table(index="NAICS", columns="ENTRSIZE", values="EMPL", aggfunc="sum")
t7["large500_share"] = pd.Series({s: float(1 - e.loc[s, "37"] / e.loc[s, "01"]) for s in t7.index if s in e.index})
sec_btos = L.btos_quarterly("Sector", "Sector")
sec_btos = sec_btos[(sec_btos.q >= pd.Period("2025Q1")) & (sec_btos.q <= pd.Period("2025Q3"))]
sec_btos = sec_btos.groupby(sec_btos.Sector.astype(str)).pct.mean()
t7["btos_sector"] = pd.Series({s: sec_btos.get({"31-33": "31", "44-45": "44", "48-49": "48"}.get(s, s), np.nan)
                               for s in t7.index})
ew = t7.emp.to_numpy(float)
r = {}
for a, b in (("rps_direct", "mapped_D1"), ("btos_sector", "large500_share"), ("btos_B", "large500_share")):
    r[f"{a}~{b}_unweighted"], n = wcorr(t7[a].to_numpy(float), t7[b].to_numpy(float), np.ones(len(t7)))
    r[f"{a}~{b}_empweighted"], _ = wcorr(t7[a].to_numpy(float), t7[b].to_numpy(float), ew)
    r[f"{a}~{b}_n"] = n
res["correlations"] = r
t7.to_csv(OUTD / "sector_checks.csv")
print(t7.round(3).to_string())
print(json.dumps(r, indent=1))
json.dump(res, open(OUTD / "prefreeze_checks2.json", "w"), indent=1, default=str)
