"""P18b pre-freeze checks (2010-2019 outcomes only; no post-2019 productivity outcome is read).

1. Realized reliability of the combined-panel reliability-0.5 noise (run_combined) in the
   estimation metric: emp-weighted, partialled on state FE + AI dummies, per sample and dose.
2. National hours-weighted mean RPS dose (cells weighted by 2019 employment x the state's 2019
   CES private average weekly hours; no industry-specific hours are on disk).
3. Covariance of the 12 historical block slopes (6 blocks x look 1/2) and the 2015-19 vs 2010-14
   placebo from the same wild bootstrap draws (restricted residuals of the annual growths under
   b = 0, plan product weights v_sector x w_state, common across years), plus the pre-2020 part of
   the primary (minus its 2014-19 baseline) against the placebo.

Run from the repo root: PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_prefreeze_checks.py <out_dir>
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
rng = np.random.default_rng(S.SEED + 18)
c, cov, geo = S.combined_setup()
A, cell_line, h1, h2 = geo["A"], geo["cell_line"], geo["h1"], geo["h2"]
w = c.emp2019.to_numpy(float)

designs = {}
for samp in ("all", "users"):
    m = np.ones(len(c), bool) if samp == "all" else ~c.line.isin(list(L.AI_PRODUCING)).to_numpy()
    cs = c[m].reset_index(drop=True)
    extra = cs[[f"ai_{v}" for v in L.AI_PRODUCING.values()]].to_numpy() if samp == "all" else None
    designs[samp] = dict(m=m, Mp=S.Partialler(pd.factorize(cs.state)[0], cs.emp2019.to_numpy(float), extra))


# ---------------- 1. realized reliability of the combined-panel rho = 0.5 noise -----------------
def noisy(T, z, rho, how):
    if how == "v2":                      # as in run_combined (unweighted cell SD of T)
        return T.mean() + np.sqrt(rho) * (T - T.mean()) + np.sqrt(1 - rho) * T.std() * z
    raise ValueError(how)


def realized(R=2000, rho=0.5):
    rec = {f"{s}_D{k}": [] for s in designs for k in (1, 2)}
    rec.update({f"{s}_D{k}_corr2": [] for s in designs for k in (1, 2)})
    for _ in range(R):
        hs1 = h1.h.to_numpy() + h1.se.to_numpy() * rng.standard_normal(len(h1))
        hs2 = h2.h.to_numpy() + h2.se.to_numpy() * rng.standard_normal(len(h2))
        T1, T2 = (A @ hs1)[cell_line], (A @ hs2)[cell_line]
        z = rng.standard_normal(A.shape[0])[cell_line]
        for k, T in ((1, T1), (2, T2)):
            D = noisy(T, z, rho, "v2")
            for s, d in designs.items():
                tt, dd = d["Mp"](T[d["m"]]), d["Mp"](D[d["m"]])
                rec[f"{s}_D{k}"].append((tt @ tt) / (dd @ dd))            # var(T)/var(D) metric
                rec[f"{s}_D{k}_corr2"].append((tt @ dd) ** 2 / ((tt @ tt) * (dd @ dd)))
    return {k: float(np.mean(v)) for k, v in rec.items()}


rel = realized()
print("realized reliability (v2 routine):", json.dumps(rel, indent=1))

# ---------------- 2. hours-weighted national mean dose ----------------------------------------
ces = L.ces_state()
ces19 = ces[ces.year == 2019].copy()
fips = {v: k for k, v in getattr(L, "STATE_FIPS", {}).items()} if hasattr(L, "STATE_FIPS") else None
awh = ces19.groupby("state").awh.mean()
emp_ces = ces19.groupby("state").emp.mean()
hours_info = dict(n_states_awh=int(awh.notna().sum()))
# map cell state labels to CES state FIPS codes
st = c.state.astype(str)
if st.isin(awh.index).all():
    key = st
else:
    key = st.str.zfill(2) if st.str.zfill(2).isin(awh.index).all() else None
if key is None:
    p = L.quarterly_state_panel()
    raise SystemExit(f"state key mismatch: cells {st.unique()[:5]}, ces {list(awh.index[:5])}")
cw = w * awh.reindex(key).to_numpy()
hw = dict(
    emp_weighted_D1=float(np.average(c.D1, weights=w)), hours_weighted_D1=float(np.average(c.D1, weights=cw)),
    emp_weighted_D2=float(np.average(c.D2, weights=w)), hours_weighted_D2=float(np.average(c.D2, weights=cw)),
    rps_national_2025=L.rps_national(L.RPS_WAVES_2025), rps_national_2026=L.rps_national(L.RPS_WAVES_2026),
    awh_2019_min=float(awh.min()), awh_2019_max=float(awh.max()),
    awh_2019_empweighted=float(np.average(awh, weights=emp_ces.reindex(awh.index))), **hours_info)
print("hours-weighted:", json.dumps(hw, indent=1))

# ---------------- 3. bootstrap covariance of the 12 block slopes + placebo ---------------------
B = 9999
d0 = designs["all"]
Mp = d0["Mp"]
secidx = pd.factorize(c.sector)[0]
sidx = pd.factorize(c.state)[0]
years = list(range(2010, 2020))
G = np.column_stack([(c[f"lp{y}"] - c[f"lp{y - 1}"]).to_numpy() for y in years])   # cells x 10
U = Mp(G)                                    # restricted (b = 0) residuals, sqrt-w transformed
dts = {"D1": Mp(c.D1.to_numpy()), "D2": Mp(c.D2.to_numpy())}


def comb(base, post):
    a = np.zeros(len(years))
    for y in base:
        a[years.index(y)] -= 1 / len(base)
    for y in post:
        a[years.index(y)] += 1 / len(post)
    return a


stats_def = []
for b in S.blocks():
    stats_def.append((f"s{b['start']}g{b['gap']}L1", comb(b["base"], b["post1"]), "D1"))
    stats_def.append((f"s{b['start']}g{b['gap']}L2", comb(b["base"], b["post2"]), "D2"))
stats_def.append(("placebo", comb(range(2010, 2015), range(2015, 2020)), "D1"))
stats_def.append(("primary_pre2020_part", comb(range(2014, 2020), []), "D1"))   # -mean g(2014-19)

point = {n: float(dts[d] @ (U @ a) / (dts[d] @ dts[d])) for n, a, d in stats_def}
draws = np.empty((B, len(stats_def)))
for bb in range(0, B, 1000):
    nb = min(1000, B - bb)
    V = S.webb(rng, (secidx.max() + 1, nb))[secidx] * S.webb(rng, (sidx.max() + 1, nb))[sidx]
    for j, (n, a, d) in enumerate(stats_def):
        ys = Mp.tilde((U @ a)[:, None] * V)
        draws[bb:bb + nb, j] = (dts[d] @ ys) / (dts[d] @ dts[d])
names = [n for n, _, _ in stats_def]
C = pd.DataFrame(np.cov(draws, rowvar=False), index=names, columns=names)
R = pd.DataFrame(np.corrcoef(draws, rowvar=False), index=names, columns=names)
C.to_csv(OUTD / "block_slope_cov.csv")
R.to_csv(OUTD / "block_slope_corr.csv")
json.dump(dict(reliability_v2=rel, hours=hw, point=point, B=B, seed=S.SEED + 18,
               weights="product Webb v_sector x w_state, common across years"),
          open(OUTD / "prefreeze_checks.json", "w"), indent=1)
print(pd.Series(point).round(3).to_string())
print(C.round(4).to_string())
print(R.round(2).to_string())
