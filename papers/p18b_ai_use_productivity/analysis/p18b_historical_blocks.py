"""P18b design simulation: raw historical dose-acceleration slopes per block (pre-existing-trend bias, plan section 9), dose descriptives and the plan placebo (2015-19 vs 2010-14). 2010-2019 outcomes only.
Run from the repo root: PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_historical_blocks.py  (writes into out/; move to analysis/sim)"""
import numpy as np, pandas as pd, json
from ailabor.analysis import p18b_sim as S, p18b_load as L
c, cov, geo = S.combined_setup()
w = c.emp2019.to_numpy(float)
sidx = pd.factorize(c.state)[0]
Mp = S.Partialler(sidx, w, c[[f"ai_{v}" for v in L.AI_PRODUCING.values()]].to_numpy())
rows = []
for b in S.blocks():
    y1, y2 = S.block_outcomes(c, b)
    for k, y, D in ((1, y1, c.D1.to_numpy()), (2, y2, c.D2.to_numpy())):
        yt, dt = Mp(y), Mp(D)
        bt = Mp(c.B.to_numpy())
        rows.append(dict(start=b["start"], gap=b["gap"], look=k,
                         raw_corr=float(np.corrcoef(D, y)[0, 1]),
                         wcorr_partial=float((dt @ yt) / np.sqrt((dt @ dt) * (yt @ yt))),
                         slope_rps=float((dt @ yt) / (dt @ dt)),
                         slope_btos=float((bt @ yt) / (bt @ bt)),
                         resid_sd=float(np.sqrt(np.average((yt / Mp.sw - (dt @ yt) / (dt @ dt) * dt / Mp.sw) ** 2, weights=w)))))
h = pd.DataFrame(rows)
# placebo of the plan: 2015-19 vs 2010-14, look-1 style (5-year means)
g = {y: c[f"lp{y}"] - c[f"lp{y-1}"] for y in range(2010, 2020)}
ypl = (sum(g[y] for y in range(2015, 2020)) - sum(g[y] for y in range(2010, 2015))) / 5
dt = Mp(c.D1.to_numpy()); yt = Mp(ypl.to_numpy())
pl = float((dt @ yt) / (dt @ dt))
desc = dict(sd_D1_nat=S.national_sd(c, "D1"), sd_D2_nat=S.national_sd(c, "D2"), sd_B_nat=S.national_sd(c, "B"),
            mean_D1_w=float(np.average(c.D1, weights=w)), mean_D2_w=float(np.average(c.D2, weights=w)),
            corr_D1_B=float(np.corrcoef(c.D1, c.B)[0, 1]), corr_D1_D2=float(np.corrcoef(c.D1, c.D2)[0, 1]),
            rps_nat_2025=L.rps_national(L.RPS_WAVES_2025), rps_nat_2026=L.rps_national(L.RPS_WAVES_2026),
            placebo_2015_19_vs_2010_14=pl, n_cells=len(c), n_sectors=int(c.sector.nunique()), cov=cov)
h.to_csv("out/historical_blocks.csv", index=False)
json.dump(desc, open("out/descriptives.json", "w"), indent=1)
print(h.round(3).to_string()); print(json.dumps(desc, indent=1))
