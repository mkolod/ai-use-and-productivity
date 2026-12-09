"""P18b paper v2, EXPLORATORY (spec v2paper_table3_crv3_2026-12-08/SPEC.md, committed 31e884da before this code ran).

Table 3 (look-1 trend bounds, 151 BLS industries, 2015-25, WLS) recomputed with
  * v2 weight rule: FLCI at the interval's own level under Sigma_ind + Sigma_sec (tau 0.0387, rho 0.8; 2015-25, no
    2026 extension), as the look-1 analogs in p18b_look2_weights_v2.py;
  * restricted 12-sector wild cluster bootstrap, Webb, CRV3 (CRV1 companion), test inversion with the exact maximum
    over the bias interval (p18b_look2_wcr.invert), B = 9,999, multipliers seed [20261207, 0, 2];
beside the current provisional numbers (v1 weights, unrestricted CRV1 bootstrap-t, fold rule; p18b_rr_v3.both_rules),
which must reproduce Table 3.

Usage: p18b_v2paper_table3.py --out DIR [--boot B]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_look2_weights_v2 as W2                             # noqa: E402
import p18b_look2_wcr as W                                     # noqa: E402
import p18b_rr_sector as R                                     # noqa: E402
import p18b_rr_v3 as R3                                        # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402

LABEL = "exploratory, not pre-registered (paper v2, spec a)"
LEADS = {"prepandemic_2015_19": list(range(2015, 2020)), "all_leads_2015_21": list(range(2015, 2022))}
ALPHAS = (0.05, 0.10)


def flci(b, S, years, py, l, leads, M, al):
    si = R3.sd_obj(b, S, years, py, leads)
    w = np.array(si.flci(l, M, al)["w"])
    g = si.g(w, l)
    return w, g, float(np.abs(si.P.T @ g).sum())


def new_ci(X, y, years, ek, g, mb, Vm, al, b):
    gt = np.zeros(len(years))
    gt[[years.index(k) for k in ek]] = g
    gt[years.index(E.REF)] = -g.sum()
    st = X.stats((y @ gt)[:, None], Vm)
    est = float(st["est"][0])
    assert abs(est - g @ b) < 1e-9, (est, g @ b)
    o = dict(est_logpts=est, pct=float(E.pct(est)), maxbias=mb)
    for s in ("3", "1"):
        se = float(st["se" + s][0])
        Dp, Dn, ncx = W.invert(st["A"][:, 0][None], st["Bc"][None], st["P0" + s][:, 0][None], st["P1" + s][:, 0][None],
                               st["P2" + s][None], np.array([[st["fac" + s]]]), np.array([se]), np.array([mb / se]), al)
        o[f"crv{s}"] = dict(se=se, ci=[float(E.pct(est - se * Dp[0])), float(E.pct(est - se * Dn[0]))], nonconvex=bool(ncx[0]))
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=E.B)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    panel = V.es_setup()[0]
    mbj = V.jload(R3.MBAR)
    res = dict(label=LABEL, B=a.boot, cells={})
    for ex in ("rps", "eloundou"):
        key = f"{ex}_wls"
        m, ek, _, df = V.es_model(panel, f"E_{ex}", wcol="w")
        years = sorted(df.year.unique())
        K = len(ek)
        inds = df.groupby("naics", sort=True).bsec.first()
        cats = sorted(inds.unique())
        sec = np.array([cats.index(s) for s in inds])
        C = len(cats)
        onehot = (sec[:, None] == np.arange(C)[None, :]).astype(float)
        db, scd = R.sector_draws(m, onehot, a.boot)
        Ss = np.cov(db.T)
        bt = R.BT(m, onehot, db, scd)
        _, _, _, dbi = F.boot_draws(m, np.eye(K), nb=a.boot)
        Si = np.cov(dbi.T)
        mbar = mbj["cells"][key]["Mbar"]
        d2 = df.sort_values(["naics", "year"])
        y = d2.y.to_numpy().reshape(m.G, m.T)
        wi = d2.groupby("naics", sort=True)["w"].first().to_numpy()
        Ei = d2.groupby("naics", sort=True)[f"E_{ex}"].first().to_numpy()
        X = W.XS([Ei], wi, sec, C, bt.cfac)
        Ssec, kappa = W2.sec_cov(X.h, sec, C, years, ek)
        Sv2 = Si + Ssec
        Vm = W.WEBB[np.random.default_rng([20261207, 0, 2]).integers(0, 6, size=(a.boot, C))]
        cell = dict(Mbar=mbar, kappa=kappa, clusters=C, rows={})
        for tn, (py, l) in R3.TARGETS.items():
            lw = np.zeros(K)
            for k, v in zip(py, l):
                lw[ek.index(k)] = v
            for al in ALPHAS:
                cell["rows"][f"raw|{tn}|0.0|{al}"] = dict(current=R3.both_rules(bt, lw, 0.0, al),
                                                          new=new_ci(X, y, years, ek, lw, 0.0, Vm, al, m.b))
                g = R3.gls_line_g(m.b, Si, ek, LEADS["prepandemic_2015_19"], py, l)
                cell["rows"][f"gls_line_2015_19|{tn}|0.0|{al}"] = dict(current=R3.both_rules(bt, g, 0.0, al),
                                                                       new=new_ci(X, y, years, ek, g, 0.0, Vm, al, m.b))
                for ln, leads in LEADS.items():
                    for f in (0.0, 0.5):
                        M = f * mbar
                        ss, si = R3.sd_obj(m.b, Ss, years, py, leads), R3.sd_obj(m.b, Si, years, py, leads)
                        w1, g1, mb1 = R3.chosen_g(si, ss, l, M, al)
                        w2, g2, nb2 = flci(m.b, Sv2, years, py, l, leads, M, al)
                        cell["rows"][f"{ln}|{tn}|{f}|{al}"] = dict(
                            M=M, w_v1=w1.tolist(), w_v2=w2.tolist(),
                            sd_v2model_v1w=float(np.sqrt(g1 @ Sv2 @ g1)), sd_v2model_v2w=float(np.sqrt(g2 @ Sv2 @ g2)),
                            current=R3.both_rules(bt, g1, mb1, al),
                            new=new_ci(X, y, years, ek, g2, M * nb2, Vm, al, m.b),
                            new_with_v1_weights=new_ci(X, y, years, ek, g1, mb1, Vm, al, m.b))
        res["cells"][key] = cell
        print(key, f"{time.time() - t0:.0f}s", flush=True)
    res["runtime_s"] = time.time() - t0
    (a.out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    tables(res, a.out)
    (a.out / "DONE").write_text(f"{LABEL}; {res['runtime_s']:.0f}s\n")


def tables(res, out):
    ci = lambda x: f"{x[0]:+.1f} to {x[1]:+.1f}"  # noqa: E731
    T = ["# Table 3 recomputed: restricted CRV3 bootstrap and v2 sector-shock weights (exploratory)", "",
         f"B = {res['B']}. % gap per IQR. 'Current' = v1 weights, unrestricted 12-sector CRV1 bootstrap-t (fold rule), "
         "as in paper v1 Table 3. 'New' = v2 weights, restricted 12-sector bootstrap, CRV3, test inversion.", "",
         "| Exposure | Row | Target | M/M̄ | Current est | Current 95% | New est | New 95% (CRV3) | New 90% (CRV3) | New 95% (CRV1) | v1 weights, restricted CRV3 95% |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for key, c in res["cells"].items():
        for rk, r in c["rows"].items():
            row, tn, f, al = rk.split("|")
            if al != "0.05":
                continue
            r90 = c["rows"][f"{row}|{tn}|{f}|0.1"]
            cu, nw = r["current"], r["new"]
            v1r = ci(r["new_with_v1_weights"]["crv3"]["ci"]) if "new_with_v1_weights" in r else ""
            T.append(f"| {key} | {row} | {tn} | {f} | {cu['pct']:+.2f} | {ci(cu['fold']['ci'])} | {nw['pct']:+.2f} | "
                     f"{ci(nw['crv3']['ci'])} | {ci(r90['new']['crv3']['ci'])} | {ci(nw['crv1']['ci'])} | {v1r} |")
    T += ["", "## Lead weights at M = 0 (95% rule; log-point estimator)", ""]
    for key, c in res["cells"].items():
        for rk, r in c["rows"].items():
            if "w_v1" in r and rk.endswith("|0.0|0.05"):
                T.append(f"- {key} {rk}: v1 {', '.join(f'{x:+.3f}' for x in r['w_v1'])}; v2 {', '.join(f'{x:+.3f}' for x in r['w_v2'])}; "
                         f"SD under Sigma_v2: v1 weights {100 * r['sd_v2model_v1w']:.2f}, v2 weights {100 * r['sd_v2model_v2w']:.2f}")
    (out / "tables.md").write_text("\n".join(T) + "\n")


if __name__ == "__main__":
    main()
