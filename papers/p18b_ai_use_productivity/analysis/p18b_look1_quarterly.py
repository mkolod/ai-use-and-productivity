"""P18b look 1, quarterly BTOS state panel (plan v1.6 section 5), run after the CES 2014-2025 pull
(author OK 2026-12-07). Calls the runner's quarterly() first (synthetic dCDH rule, outcome
coverage), then estimates what that function leaves pending, exactly as section 5 states:

- label: TWFE distributed lag ln y = a_u + l_t + b0 D_t + b1 D_{t-1}, 2019 hours weights, state
  CR1, t(50), one two-sided test of b0 + b1 = 0 at 10% (BTOS only, no Holm); WCR check (Webb,
  null imposed, B = 9,999);
- lead gate: separate regression with leads of one and two quarters; pass iff
  |(l1 + l2) x 0.99| <= 0.18 (% per SD), point estimates only; 90% interval of the sum printed;
- dCDH descriptive: 2024Q3 cohort, horizon 0, switchers/controls from prefreeze_checks2, shown
  only if the synthetic held-path rule passed.

Estimation code is p18b_sim._twfe_cr1 (the simulation's estimator). Usage: OUT dir as argv[1].
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "papers/p18b_ai_use_productivity/analysis"))
import p18b_look1 as R                                   # noqa: E402
from ailabor.analysis import p18b_load as L              # noqa: E402
from ailabor.analysis import p18b_sim as S               # noqa: E402

SD_PUB, TOL = 0.99, 0.18
import os
B_WCR, SEED = int(os.environ.get("P18B_WCR_B", "9999")), 20261207 + 55
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

res = dict(runner_quarterly=R.quarterly(out))
p, D, SE, qs = S.quarterly_setup()
states = [s for s in D.index if s in set(p.state_abbr)]
D = D.loc[states]
qlab = [str(q) for q in qs]
assert qlab[0] == "2023Q4" and qlab[-1] == "2025Q3" and len(qlab) == 8, qlab
pi = p.set_index(["state_abbr", "year", "quarter"]).sort_index()
idx = [(s, int(q[:4]), int(q[-1])) for s in states for q in qlab]
y = pi.reindex(idx).lny.to_numpy(float)
w = pi.reindex(idx).w2019.to_numpy(float)
Dm = D.to_numpy(float)
nS, nT = Dm.shape
unit = np.repeat(np.arange(nS), nT)
tt = np.tile(np.arange(nT), nS)
nan1 = np.full((nS, 1), np.nan)
Dt = Dm.ravel()
Dlag = np.hstack([nan1, Dm[:, :-1]]).ravel()
Dl1 = np.hstack([Dm[:, 1:], nan1]).ravel()
Dl2 = np.hstack([Dm[:, 2:], nan1, nan1]).ravel()
ok = np.isfinite(y) & np.isfinite(Dt) & np.isfinite(Dlag) & np.isfinite(w)
tcrit = stats.t.ppf(0.95, df=nS - 1)

# ---- label: TWFE distributed lag (units: % per point of adoption = 100 x log points)
X = np.column_stack([Dt[ok], Dlag[ok]])
b, V, _, _ = S._twfe_cr1(y[ok], X, unit[ok], tt[ok], w[ok])
est, se = float(b.sum()), float(np.sqrt(V.sum()))
tstat = est / se
p_t = float(2 * stats.t.sf(abs(tstat), df=nS - 1))
twfe = dict(b0=100 * b[0], b1=100 * b[1], headline_b0_plus_b1=100 * est, se=100 * se,
            lo90=100 * (est - tcrit * se), hi90=100 * (est + tcrit * se), t=tstat, df=nS - 1,
            p_two_sided=p_t, n_obs=int(ok.sum()), n_states=int(len(np.unique(unit[ok]))),
            quarters_used=sorted({qlab[i] for i in tt[ok]}),
            per_sd_of_rise_pct=100 * est * SD_PUB, units="% of output per hour per point of BTOS share")
twfe["direction"] = ("Positive" if est > 0 else "Negative") if p_t < 0.10 else "Undetermined"

# WCR check: reparametrize y = theta D_{t-1} + b0 (D_t - D_{t-1}); impose theta = 0
Xr = np.column_stack([Dt[ok] - Dlag[ok]])
br, _, yd_r, Xd_r = S._twfe_cr1(y[ok], Xr, unit[ok], tt[ok], w[ok])
fit_r = Xd_r @ br
u_r = yd_r - fit_r
rng = np.random.default_rng(SEED)
G = unit[ok]
cnt = 0
tstars = np.empty(B_WCR)
for r in range(B_WCR):
    v = S.webb(rng, nS)[G]
    ys = fit_r + u_r * v
    bs, Vs, _, _ = S._twfe_cr1(ys, X, G, tt[ok], w[ok])
    tstars[r] = bs.sum() / np.sqrt(Vs.sum())
twfe["wcr_p_two_sided"] = float(np.mean(np.abs(tstars) >= abs(tstat)))
twfe["wcr_B"] = B_WCR

# ---- lead gate
okl = ok & np.isfinite(Dl1) & np.isfinite(Dl2)
Xl = np.column_stack([Dt[okl], Dlag[okl], Dl1[okl], Dl2[okl]])
bl, Vl, _, _ = S._twfe_cr1(y[okl], Xl, unit[okl], tt[okl], w[okl])
ls = float(bl[2] + bl[3])
ls_se = float(np.sqrt(Vl[2, 2] + Vl[3, 3] + 2 * Vl[2, 3]))
gate_val = abs(100 * ls * SD_PUB)
Vll = Vl[2:4, 2:4]
wald = float(bl[2:4] @ np.linalg.solve(Vll, bl[2:4]))
lead = dict(l1=100 * bl[2], l2=100 * bl[3], lead_sum=100 * ls, lead_sum_se=100 * ls_se,
            lead_sum_lo90=100 * (ls - tcrit * ls_se), lead_sum_hi90=100 * (ls + tcrit * ls_se),
            gate_value_pct_per_sd=gate_val, tolerance=TOL, sd_used=SD_PUB,
            **{"pass": bool(gate_val <= TOL)},
            joint_wald_chi2_2=wald, joint_wald_p=float(stats.chi2.sf(wald, 2)),
            n_obs=int(okl.sum()), quarters_used=sorted({qlab[i] for i in tt[okl]}))
twfe["label"] = (twfe["direction"] if twfe["direction"] == "Undetermined"
                 else f"{twfe['direction']}" + ("" if lead["pass"] else ", pre-trend concern"))

# ---- dCDH descriptive (2024Q3 cohort, horizon 0)
dc = dict(rule_pass=res["runner_quarterly"].get("dcdh_rule_pass"))
chk = json.loads((out / "dcdh_synthetic_check" / "prefreeze_checks2.json").read_text())["dcdh_2024Q3_h0"]
Y = pi.lny.unstack(["year", "quarter"])
k, km1 = (2024, 3), (2024, 2)
dY = 100 * (Y[k] - Y[km1])
dY.index = [s for s in dY.index]
sw = [s for s in chk["switchers"] if np.isfinite(dY.get(s, np.nan))]
ct = [s for s in chk["controls"] if np.isfinite(dY.get(s, np.nan))]
dc.update(switchers_with_outcome=len(sw), controls_with_outcome=len(ct),
          denominator=chk["denominator_mean_dD_2023Q4_to_2024Q3"], flag="marginal support",
          dates="2024Q3 vs 2024Q2 outcome over the 2023Q4->2024Q3 dose change")
if dc["rule_pass"]:
    ws = np.array([chk["w_switchers"][s] for s in sw]); wc = np.array([chk["w_controls"][s] for s in ct])
    num = np.average(dY[sw], weights=ws) - np.average(dY[ct], weights=wc)
    dc.update(numerator_pct=float(num), estimate_pct_per_point=float(num / dc["denominator"]))
else:
    dc["estimate_pct_per_point"] = None
    dc["note"] = "synthetic held-path rule failed: support counts only"

res.update(twfe=twfe, lead_gate=lead, dcdh=dc,
           panel=dict(ces_pull=str(L.io.latest_pull("ces_state_post", L.P18B)),
                      sqgdp_pull=str(L.io.latest_pull("bea_sqgdp", L.P18B)),
                      btos_missing_share=float(np.isnan(Dm).mean())))
R.jdump(res, out / "quarterly_results.json")
print(json.dumps(res, indent=1, default=str))
