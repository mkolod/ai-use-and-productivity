"""P18b paper v2, EXPLORATORY (spec v2paper_bea57_es_2026-12-08/SPEC.md, committed 31e884da, addendum da5a1ec9,
both before this code ran).

Event study on the BEA private lines, national, per-job real value added (BEA SAGDP9 real VA / QCEW jobs, as in the
decomposition), 2015-2025, reference 2022; exposures mapped to lines the way the cross-section dose is built (22 SOC
major groups through May 2019 OEWS state x industry staffing, 2019-employment-weighted mean over the look-1 kept
cells). Primary units: 55 (lines 46, 48, 49 merged, closed under the NAICS 2022 reclassification); companion: 57.
Per-hour variant with KLEMS hours (held through 2024 only). Inference: restricted wild cluster bootstrap by 18
two-digit sectors, Webb, CRV3 (CRV1 companion), test inversion with the exact bias-interval maximum. Trend-adjusted
targets with the v2 weight rule (own Sigma_ind + Sigma_sec, own tau, rho 0.8) and own M-bar. Addendum: pre-2020 lead
slope on this panel and on the 151-industry BLS panel.

Usage (cwd = worktree root): p18b_v2paper_bea_es.py --out DIR [--boot B]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_look1 as R1                                        # noqa: E402
import p18b_look2_weights_v2 as W2                             # noqa: E402
import p18b_look2_wcr as W                                     # noqa: E402
import p18b_rr_sector as R                                     # noqa: E402
import p18b_rr_v3 as R3                                        # noqa: E402
import p18b_v2_accounting as AC                                # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402
from ailabor.analysis import p18b_load as L                    # noqa: E402

LABEL = "exploratory, not pre-registered (paper v2, spec b)"
MERGE = (46, 48, 49)
PROD_LINES = (19, 46, 49, 62)
LEADS = {"prepandemic_2015_19": list(range(2015, 2020)), "all_leads_2015_21": list(range(2015, 2022))}
TARGETS_JOB = {"avg_2023_25": ([2023, 2024, 2025], np.ones(3) / 3), "y2025": ([2025], np.array([1.0]))}
TARGETS_HR = {"avg_2023_24": ([2023, 2024], np.ones(2) / 2), "y2024": ([2024], np.array([1.0]))}
ALPHAS = (0.05, 0.10)


# ---------------------------------------------------------------- data
def line_exposures():
    """RPS and Eloundou (major-group) cell doses through the state staffing, line means over kept cells."""
    c, cov, geo = R1.final_setup()
    assert geo["Acell"] is not None and len(geo["Acell"]) == len(c)
    ok = c[["D1", "B"]].notna().all(axis=1).to_numpy()
    _, _, d, smap, elo, h, _, _ = V.es_setup()
    tot = d[d.o_group == "total"].drop_duplicates("naics")
    priv = set(tot[tot.own_code.astype(str).isin(["5", "235"])].naics)
    det = d[(d.o_group == "detailed") & d.naics.isin(priv)].dropna(subset=["emp"])
    occ_emp = det.groupby("occ_code").emp.sum()
    s = occ_emp.index.map(elo)
    m = ~pd.isna(s)
    eo = pd.DataFrame(dict(emp=occ_emp[m].to_numpy(), e=np.asarray(s[m], float)), index=occ_emp.index[m])
    eo["maj"] = eo.index.str[:2]
    elo_major = eo.groupby("maj").apply(lambda x: np.average(x.e, weights=x.emp), include_groups=False)
    ev = elo_major.reindex(L.SOC_MAJOR).to_numpy()
    assert np.isfinite(ev).all()
    c["Elo"] = geo["Acell"] @ ev
    c = c[ok].reset_index(drop=True)
    assert np.isfinite(c.Elo).all()
    agg = c.groupby("line").apply(lambda t: pd.Series(dict(rps=np.average(t.D1, weights=t.emp2019),
                                                           elo=np.average(t.Elo, weights=t.emp2019),
                                                           cells=len(t))), include_groups=False)
    return agg, elo_major, len(c)


def klems_hours_growth(K, lines):
    codes = sorted({AC.KL[l] for l in lines})
    lab = (K["labc"] + K["labc2"]).loc[codes]
    ws = lab / lab.sum()
    wb = (ws + ws.shift(1, axis=1)) / 2
    gh = (wb * pd.DataFrame({cc: AC.g100(K["hrs"].loc[cc]) for cc in codes}).T).sum(min_count=1)
    return gh


def build_panels(merge: bool):
    real, nom, desc, emp, qa, base = AC.base_data()
    K = AC.klems()
    agg, elo_major, ncells = line_exposures()
    lines = sorted(L.LINES)
    units = ([[l] for l in lines if l not in MERGE] + [list(MERGE)]) if merge else [[l] for l in lines]
    rows, meta = [], []
    yrs = list(range(2015, 2026))
    for ls in units:
        uid = "+".join(str(l) for l in ls)
        gY = AC.tq_growth(real, nom, ls) if len(ls) > 1 else AC.g100(real.loc[ls[0], AC.YEARS])
        lnY = (gY.fillna(0).cumsum() / 100)
        jobs = emp.loc[ls, AC.YEARS].sum()
        assert jobs[yrs].notna().all() and (jobs[yrs] > 0).all(), uid
        gh = klems_hours_growth(K, ls).reindex(AC.YEARS)
        gh[AC.YEARS[0]] = np.nan
        lnH = gh.fillna(0).cumsum() / 100
        w19 = float(jobs[2019])
        jw = emp.loc[ls, 2019].to_numpy(float)
        ex_r = float(np.average(agg.loc[ls, "rps"], weights=jw))
        ex_e = float(np.average(agg.loc[ls, "elo"], weights=jw))
        sec = L.LINES[ls[0]][0]
        assert all(L.LINES[l][0] == sec for l in ls)
        meta.append(dict(unit=uid, lines=ls, sector=sec, jobs2019=w19, rps=ex_r, elo=ex_e,
                         producer=any(l in PROD_LINES for l in ls), name="; ".join(desc[l] for l in ls)))
        for y in yrs:
            rows.append(dict(naics=uid, year=y, y=float(lnY[y] - np.log(jobs[y])),
                             yh=float(lnY[y] - lnH[y]) if y <= 2024 else np.nan, w=w19, one=1.0, bsec=sec,
                             Eraw_rps=ex_r, Eraw_eloundou=ex_e, jobs=float(jobs[y])))
    p = pd.DataFrame(rows)
    mt = pd.DataFrame(meta).set_index("unit")
    for k, col in (("rps", "rps"), ("eloundou", "elo")):
        s = E.wiqr(mt[col].to_numpy(), mt.jobs2019.to_numpy())
        mt[f"E_{k}"] = mt[col] / s
        p[f"E_{k}"] = p.naics.map(mt[f"E_{k}"])
        mt.attrs[f"iqr_{k}"] = s
    # coverage of 2019 private jobs (QCEW US private total, industry 10)
    tot = qa[(qa.industry_code == "10")].drop_duplicates("year").set_index("year").emp
    cover = float(mt.jobs2019.sum() / tot[2019])
    return p, mt, dict(cover_private_jobs_2019=cover, cells=ncells, elo_major=elo_major.round(4).to_dict(),
                       iqr={k: mt.attrs[f"iqr_{k}"] for k in ("rps", "eloundou")})


# ---------------------------------------------------------------- inference
class Cell:
    def __init__(self, panel, ex, ycol, B, seed_tag):
        df = panel.copy()
        m, ek, _, df = V.es_model(df, f"E_{ex}", wcol="w", ycol=ycol)
        self.m, self.ek, self.df = m, ek, df
        self.years = sorted(df.year.unique())
        K = len(ek)
        inds = df.groupby("naics", sort=True).bsec.first()
        cats = sorted(inds.unique())
        self.sec = np.array([cats.index(s) for s in inds])
        C = self.C = len(cats)
        onehot = (self.sec[:, None] == np.arange(C)[None, :]).astype(float)
        db, scd = R.sector_draws(m, onehot, B)
        self.Ss = np.cov(db.T)
        self.bt = R.BT(m, onehot, db, scd)
        _, _, _, dbi = F.boot_draws(m, np.eye(K), nb=B)
        self.Si = np.cov(dbi.T)
        d2 = df.sort_values(["naics", "year"])
        self.y = d2[ycol].to_numpy().reshape(m.G, m.T)
        wi = d2.groupby("naics", sort=True)["w"].first().to_numpy()
        Ei = d2.groupby("naics", sort=True)[f"E_{ex}"].first().to_numpy()
        self.X = W.XS([Ei], wi, self.sec, C, self.bt.cfac)
        self.Vm = W.WEBB[np.random.default_rng([20261207, 0, seed_tag]).integers(0, 6, size=(B, C))]

    def ci(self, g, mb, al):
        return _new_ci(self.X, self.y, self.years, self.ek, g, mb, self.Vm, al, self.m.b)

    def lw(self, py, l):
        v = np.zeros(len(self.ek))
        for k, x in zip(py, l):
            v[self.ek.index(k)] = x
        return v


def _new_ci(X, y, years, ek, g, mb, Vm, al, b):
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


def slope_g(ek):
    t = np.arange(2015, 2020, dtype=float)
    a = (t - t.mean()) / ((t - t.mean()) ** 2).sum()
    g = np.zeros(len(ek))
    for k, x in zip(range(2015, 2020), a):
        g[ek.index(k)] = x
    return g


def analyse(panel, ex, ycol, targets, B, seed_tag, prod_units=None):
    head0 = E.HEAD
    E.HEAD = tuple(k for k in head0 if k <= panel.year.max())       # es_model's unused head vector (per-hour ends 2024)
    try:
        return _analyse(panel, ex, ycol, targets, B, seed_tag, prod_units)
    finally:
        E.HEAD = head0


def _analyse(panel, ex, ycol, targets, B, seed_tag, prod_units=None):
    c = Cell(panel, ex, ycol, B, seed_tag)
    m = c.m
    lead = np.array([m.b[c.ek.index(k)] for k in range(2015, 2020)])
    sd2 = lead[2:] - 2 * lead[1:-1] + lead[:-2]
    mbar = float(np.max(np.abs(sd2)))
    mj, _, _, _ = V.es_model(panel.copy(), "E_rps", wcol="w", ycol=ycol, extra=["E_eloundou"])
    tau = W.L.anova_sigma(mj.u, c.sec, c.C)
    Ssec, kappa = W2.sec_cov(c.X.h, c.sec, c.C, c.years, c.ek, tau=tau)
    Sv2 = c.Si + Ssec
    out = dict(G=int(m.G), clusters=c.C, Mbar=mbar, tau=tau, kappa=kappa,
               path={str(k): dict(pct=float(E.pct(m.b[j])),
                                  ci95=c.ci(np.eye(len(c.ek))[j], 0.0, 0.05)["crv3"]["ci"])
                     for j, k in enumerate(c.ek)},
               rows={})
    gs = slope_g(c.ek)
    out["lead_slope"] = {str(al): c.ci(gs, 0.0, al) for al in ALPHAS}
    for tn, (py, l) in targets.items():
        lw = c.lw(py, l)
        for al in ALPHAS:
            out["rows"][f"raw|{tn}|0.0|{al}"] = c.ci(lw, 0.0, al)
            for ln, leads in LEADS.items():
                for f in (0.0, 0.5):
                    M = f * mbar
                    si = R3.sd_obj(m.b, Sv2, c.years, py, leads)
                    w = np.array(si.flci(l, M, al)["w"])
                    g = si.g(w, l)
                    nb = float(np.abs(si.P.T @ g).sum())
                    r = c.ci(g, M * nb, al)
                    r.update(M=M, w=w.tolist(), sd_v2model=float(np.sqrt(g @ Sv2 @ g)))
                    out["rows"][f"{ln}|{tn}|{f}|{al}"] = r
    if prod_units is not None:
        pk = panel[~panel.naics.isin(prod_units)].copy()
        cp = Cell(pk, ex, ycol, B, seed_tag + 10)
        out["raw_without_producers"] = {tn: cp.ci(cp.lw(py, l), 0.0, 0.05) for tn, (py, l) in targets.items()}
    return out


def bls_lead_slope(B):
    panel = V.es_setup()[0]
    res = {}
    for ex in ("rps", "eloundou"):
        c = Cell(panel, ex, "y", B, 4)
        gs = slope_g(c.ek)
        res[ex] = {str(al): c.ci(gs, 0.0, al) for al in ALPHAS}
    return res


def tercile_cover(mt):
    """Share of 2019 jobs in the most exposed tercile of BEA units (job-weighted) that lies in the 151 BLS industries
    (BLS 2019 employment mapped to units by NAICS prefix; approximate, different employment concepts)."""
    panel = V.es_setup()[0]
    b19 = panel[panel.year == 2019][["naics", "Employment"]].copy()
    code_unit = {}
    for u, r in mt.iterrows():
        for l in r.lines:
            for cc in L.LINES[l][1]:
                code_unit[cc.replace("-", "")] = u
    def unit_of(n):
        n = str(n)
        for k in range(len(n), 1, -1):
            if n[:k] in code_unit:
                return code_unit[n[:k]]
        if n[:2] in ("44", "45"):
            return code_unit.get("4445")
        return None
    b19["unit"] = b19.naics.map(unit_of)
    blsu = b19.groupby("unit").Employment.sum() * 1000
    out = {}
    for k in ("E_rps", "E_eloundou"):
        s = mt.sort_values(k)
        cw = s.jobs2019.cumsum() / s.jobs2019.sum()
        top = s.index[cw > 2 / 3]
        out[k] = dict(top_units=list(top), top_jobs=float(mt.loc[top, "jobs2019"].sum()),
                      bls151_jobs_in_top=float(blsu.reindex(top).fillna(0).sum()),
                      share=float(blsu.reindex(top).fillna(0).sum() / mt.loc[top, "jobs2019"].sum()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=E.B)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = dict(label=LABEL, B=a.boot, sets={})
    for setname, merge in (("units55_merged_info", True), ("lines57", False)):
        p, mt, info = build_panels(merge)
        prod_units = list(mt.index[mt.producer])
        st = dict(info=info, n_units=len(mt), units=mt.reset_index().drop(columns=[]).to_dict(orient="records"),
                  corr_exposures_w=float(np.cov(mt.E_rps, mt.E_eloundou, aweights=mt.jobs2019)[0, 1]
                                         / np.sqrt(np.cov(mt.E_rps, aweights=mt.jobs2019) * np.cov(mt.E_eloundou, aweights=mt.jobs2019))),
                  per_job={}, per_hour={})
        for ex in ("rps", "eloundou"):
            st["per_job"][ex] = analyse(p, ex, "y", TARGETS_JOB, a.boot, 3, prod_units)
            ph = p[p.year <= 2024].copy()
            st["per_hour"][ex] = analyse(ph, ex, "yh", TARGETS_HR, a.boot, 5)
            print(setname, ex, f"{time.time() - t0:.0f}s", flush=True)
        if merge:
            st["tercile_cover"] = tercile_cover(mt)
        res["sets"][setname] = st
        (a.out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    res["bls151_lead_slope"] = bls_lead_slope(a.boot)
    res["runtime_s"] = time.time() - t0
    (a.out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    tables(res, a.out)
    (a.out / "DONE").write_text(f"{LABEL}; {res['runtime_s']:.0f}s\n")


def tables(res, out):
    ci = lambda x: f"{x[0]:+.1f} to {x[1]:+.1f}"  # noqa: E731
    T = ["# Event study on the BEA private lines (exploratory)", "", f"B = {res['B']}. % gap per IQR of exposure; restricted CRV3 intervals.", ""]
    for sn, st in res["sets"].items():
        T += [f"## {sn}: {st['n_units']} units; {100 * st['info']['cover_private_jobs_2019']:.1f}% of 2019 private QCEW jobs; "
              f"job-weighted exposure correlation {st['corr_exposures_w']:.2f}", ""]
        if "tercile_cover" in st:
            for k, v in st["tercile_cover"].items():
                T.append(f"- top tercile by {k}: {len(v['top_units'])} units, BLS-151 share of their jobs {100 * v['share']:.1f}%")
        for meas in ("per_job", "per_hour"):
            for ex, r in st[meas].items():
                T += ["", f"### {meas}, {ex}: M̄ = {100 * r['Mbar']:.2f} (hundredths log pt), tau = {100 * r['tau']:.2f}, {r['clusters']} sectors", "",
                      "Path: " + "; ".join(f"{k} {v['pct']:+.1f} [{ci(v['ci95'])}]" for k, v in r["path"].items()),
                      f"Lead slope 2015–19 (%/yr): {r['lead_slope']['0.05']['pct']:+.2f} [95% {ci(r['lead_slope']['0.05']['crv3']['ci'])}; 90% {ci(r['lead_slope']['0.1']['crv3']['ci'])}]", "",
                      "| Row | Target | M/M̄ | Est | 95% CRV3 | 90% CRV3 | 95% CRV1 |", "|---|---|---|---|---|---|---|"]
                for rk, x in r["rows"].items():
                    row, tn, f, al = rk.split("|")
                    if al != "0.05":
                        continue
                    x90 = r["rows"][f"{row}|{tn}|{f}|0.1"]
                    T.append(f"| {row} | {tn} | {f} | {x['pct']:+.2f} | {ci(x['crv3']['ci'])} | {ci(x90['crv3']['ci'])} | {ci(x['crv1']['ci'])} |")
                if "raw_without_producers" in r:
                    T.append("Raw without producers: " + "; ".join(f"{tn} {v['pct']:+.2f} [{ci(v['crv3']['ci'])}]" for tn, v in r["raw_without_producers"].items()))
    T += ["", "## BLS 151-industry panel: pre-2020 lead slope (%/yr), restricted CRV3, 12 sectors", ""]
    for ex, r in res["bls151_lead_slope"].items():
        T.append(f"- {ex}: {r['0.05']['pct']:+.2f} [95% {ci(r['0.05']['crv3']['ci'])}; 90% {ci(r['0.1']['crv3']['ci'])}]")
    (out / "tables.md").write_text("\n".join(T) + "\n")


if __name__ == "__main__":
    main()
