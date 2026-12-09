"""P18b paper v2.2: width of the gap inside the one non-convex restricted-CRV3 interval of Table 5
(RPS, GLS line 2015-19, 2023-25 average, 95%). Deterministic re-evaluation of spec (a) at its archived
seed; it wraps p18b_look2_wcr.invert to record the rejected grid points between the hull ends.
Reads nothing new and changes no estimate (the hull ends must reproduce the archived interval)."""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_event_study as E                                   # noqa: E402
import p18b_look2_wcr as W                                     # noqa: E402
import p18b_v2paper_table3 as T3                               # noqa: E402

REC = []
_orig = W.invert


def invert_rec(A, Bc, P0, P1, P2, fac, se, r, alpha):
    Dp, Dn, ncx = _orig(A, Bc, P0, P1, P2, fac, se, r, alpha)
    if ncx[0]:
        # fine scan of the hull in se units, same acceptance rule as invert
        Dall = np.linspace(Dn[0], Dp[0], 4001)
        accs = []
        for ch in np.array_split(Dall, 16):
            D = ch[None, :]
            d = (se[:, None] * D)[..., None]
            t = W.tstar(A[:, None], Bc[:, None], P0[:, None], P1[:, None], P2[:, None], fac[:, :, None], d)
            a, b = W.tails(t, alpha)
            c, _ = W.envelope_max(a, b, np.broadcast_to(r[:, None], D.shape))
            accs.append((np.abs(D) <= c)[0])
        acc, D = np.concatenate(accs), Dall[None, :]
        REC.append(dict(D=D[0].tolist(), acc=acc.tolist(), se=float(se[0])))
    return Dp, Dn, ncx


W.invert = invert_rec
if __name__ == "__main__":
    out = Path(sys.argv[1])
    sys.argv = [sys.argv[0], "--out", str(out)]
    T3.main()
    res = json.loads((out / "results.json").read_text())
    cell = res["cells"]["rps_wls"]["rows"]["gls_line_2015_19|avg_2023_25|0.0|0.05"]["new"]
    est = res["cells"]["rps_wls"]["rows"]["gls_line_2015_19|avg_2023_25|0.0|0.05"]["new"]
    summ = []
    for r in REC:
        D, acc, se = np.array(r["D"]), np.array(r["acc"]), r["se"]
        lp = lambda x: float(E.pct(cell["est_logpts"] - se * x))
        rej = D[~acc]
        summ.append(dict(gap_pct=sorted([lp(rej.min()), lp(rej.max())]) if len(rej) else None, n_grid=len(D), n_rejected=int((~acc).sum()), se=se,
                         rejected_D=[float(D[~acc].min()), float(D[~acc].max())] if (~acc).any() else None))
    (out / "nonconvex_gap.json").write_text(json.dumps(dict(cell=cell, scans=summ), indent=1))
    print(json.dumps(summ))
