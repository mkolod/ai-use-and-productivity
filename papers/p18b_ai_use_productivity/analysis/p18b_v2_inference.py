"""P18b v2 inference: reporting additions and exploratory checks after the look-1 results reviews
(EXPLORATORY, NOT PRE-REGISTERED, except part `mbar`, whose numbers are frozen into the look-2
pre-registration). Nothing here changes a frozen output, gate, label or pass/fail.

Parts (each writes <out>/<part>.json; `report` writes <out>/tables.md):
  cs     frozen cross-section: exclusion flags at several levels and the inversion method; placebo
         intervals with reference SDs; sector leverage and leave-one-sector-out slopes; interval
         endpoints under alternative variance calculations (fallback-draw effect); minimum
         detectable slope; exact partial R^2; RPS split-wave reliability at the cell level.
  q      quarterly BTOS panel: b0, b1, covariance, lead-gate SD, state-quarter coverage table.
  rps    RPS vs Eloundou: Eloundou rebuilt at SOC major-group resolution, rank and weighted
         correlations, split-wave RPS reliability, RPS savings projected on Eloundou exposure
         (corrected plausibility ceiling).
  es     event-study dependence (broad-sector x year disturbance, effective sector count, leave-one-
         sector-out, broad-sector wild bootstrap) and confounder companions (hiring surge x year,
         pre-pandemic-only trend, pre-2020 placebo endpoint).
  cov    coverage of the 151 BLS industries (QCEW 2019 private employment; OEWS top-tercile Eloundou).
  mbar   M-bar from the archived look-1 vintage on 2015-19 leads only (second differences centered
         2016-2018), both exposures and weightings; M at 0.5 and 1 x M-bar.

Run from the repo root:
  PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_v2_inference.py PART --out DIR [--boot B]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_look1 as R                                         # noqa: E402
from ailabor.analysis import p18b_load as L                     # noqa: E402
from ailabor.analysis import p18b_sim as S                      # noqa: E402
from ailabor.build import exposure as EXP                       # noqa: E402

LABEL = "exploratory, not pre-registered (v2 inference additions after the look-1 reviews)"
CONV = 0.79                     # P18 level conversion of hours saved (plan)
Z80 = stats.norm.ppf(0.80)
LOOK1 = HERE / "look1_2026-12-07_rerun"
ES_DIR = HERE / "event_study_2026-12-07"
FU_DIR = HERE / "followups_2026-12-07"


def jload(p):
    return json.loads(Path(p).read_text())


def jdump(obj, p):
    Path(p).write_text(json.dumps(obj, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))


def wcorr(x, y, w):
    x, y, w = map(lambda a: np.asarray(a, float), (x, y, w))
    mx, my = np.average(x, weights=w), np.average(y, weights=w)
    return float(np.sum(w * (x - mx) * (y - my)) / np.sqrt(np.sum(w * (x - mx) ** 2) * np.sum(w * (y - my) ** 2)))


def wrank(x, w):
    """Mid-point of the weighted CDF (weighted rank in [0, 1])."""
    x, w = np.asarray(x, float), np.asarray(w, float)
    o = np.argsort(x, kind="mergesort")
    cw = np.cumsum(w[o]) / w.sum()
    r = np.empty_like(cw)
    r[o] = cw - w[o] / w.sum() / 2
    return r


def corr_block(x, y, w):
    return dict(pearson=float(np.corrcoef(x, y)[0, 1]), pearson_w=wcorr(x, y, w),
                spearman=float(stats.spearmanr(x, y)[0]), spearman_w=wcorr(wrank(x, w), wrank(y, w), w))


# =============================================================== cross-section
def wcr_ext(des, y, d, V, mode="frozen", cl=None, grid_k=12.0, n_grid=481):
    """S._wcr on a wider grid (same 0.05-SE step, so the frozen 90% interval is reproduced), returning
    the p-value curve. mode: 'frozen' (two-way CV1, fallback max(vS, vR) where the two-way variance
    is <= 0), 'drop_fb' (two-way; draws with a non-positive two-way variance are excluded instead of
    replaced), 'oneway' (cl given with sector clusters only)."""
    Mp, cl = des.Mp, (cl or des.cl)
    yt, dt = Mp(np.asarray(y, float)), Mp(np.asarray(d, float))
    Sdd = dt @ dt
    b = (dt @ yt) / Sdd
    u = yt - b * dt
    vco = S._var_coefs(cl, dt, u)
    se = float(np.sqrt(S._combine(vco) / Sdd ** 2))
    a_v = (dt * yt) @ V / Sdd
    c_v = (dt * dt) @ V / Sdd
    P = Mp.tilde(yt[:, None] * V) - a_v[None, :] * dt[:, None]
    Q = Mp.tilde(dt[:, None] * V) - c_v[None, :] * dt[:, None]
    vc = S._var_coefs(cl, dt, P, Q)
    grid = np.unique(np.concatenate([b + se * np.linspace(-grid_k, grid_k, n_grid), [0.0]]))
    num = a_v[:, None] - grid[None, :] * c_v[:, None]
    raw = S._raw2way(vc, grid)
    if mode == "drop_fb":
        vstar = np.where(raw > 0, raw, np.nan) / Sdd ** 2
    else:
        vstar = S._combine(vc, grid) / Sdd ** 2
    tstar = num / np.sqrt(np.where(vstar > 0, vstar, np.nan))
    tobs = (b - grid) / se
    pv = np.nanmean(np.abs(tstar) >= np.abs(tobs)[None, :], axis=0)
    i0 = int(np.where(grid == 0.0)[0][0])
    out = dict(b=float(b), se=se, p0=float(pv[i0]), mode=mode, grid_lo=float(grid[0]), grid_hi=float(grid[-1]),
               fb_share_at_0=(float((raw[:, i0] <= 0).mean()) if raw is not None else 0.0),
               fb_share_all=(float((raw <= 0).mean()) if raw is not None else 0.0),
               t0_quantiles={str(a): float(np.nanquantile(np.abs(tstar[:, i0]), 1 - a)) for a in (0.01, 0.02, 0.05, 0.10)})
    for lev in (0.90, 0.95, 0.98, 0.99):
        acc = grid[pv > 1 - lev]
        lo, hi = (float(acc.min()), float(acc.max())) if acc.size else (np.nan, np.nan)
        out[f"ci{int(lev * 100)}"] = [lo, hi]
        out[f"ci{int(lev * 100)}_edge"] = bool(acc.size and (lo <= grid[0] or hi >= grid[-1]))
    return out


def cs_part(out: Path, B: int):
    t0 = time.time()
    res = dict(label=LABEL, B=B, seed=R.SEED)
    c, cov, geo = R.final_setup()
    nan_dose = c[["D1", "B"]].isna().any(axis=1).to_numpy()
    keep_geo = ~nan_dose
    c = c[keep_geo].reset_index(drop=True)
    Acell = geo["Acell"][keep_geo]
    sdfin = dict(rps=S.national_sd(c, "D1"), btos=S.national_sd(c, "B"))
    frozen = jload(LOOK1 / "results.json")
    Wsec = R.sector_draws(R.SEED, c.sector.unique(), B)
    prim = R.Design(c, ["empshock"] + R.AI)
    Vp = prim.V(Wsec)
    cl1 = S.Clusters({"S": prim.secidx}, len(c), prim.Mp.K + 1)
    doses = dict(rps=("D1", R.SD_RPS, R.GATE_RPS), btos=("B", R.SD_BTOS, R.GATE_BTOS))
    res["sample"] = dict(cells=len(c), sectors=int(c.sector.nunique()), states=int(c.state.nunique()),
                         sd_frozen=dict(rps=R.SD_RPS, btos=R.SD_BTOS), sd_final=sdfin)
    prim_res, alt = {}, {}
    for k, (col, sd, gate) in doses.items():
        r = wcr_ext(prim, c.dg, c[col], Vp)
        fz = frozen["primary"][k]
        r["reproduces_frozen"] = bool(abs(r["b"] - fz["b"]) < 1e-12 and abs(r["ci90"][0] - fz["lo"]) < 1e-9
                                      and abs(r["ci90"][1] - fz["hi"]) < 1e-9) if B == 9999 else None
        prim_res[k] = r
        alt[k] = dict(frozen=r, drop_fb=wcr_ext(prim, c.dg, c[col], Vp, mode="drop_fb"),
                      oneway_sector=wcr_ext(prim, c.dg, c[col], Vp, mode="oneway", cl=cl1))
    print(f"primary + alt variance {time.time() - t0:.0f}s", flush=True)

    # 1a exclusion flags at the frozen and stricter levels
    flags = {}
    for k, (col, sd, gate) in doses.items():
        r = prim_res[k]
        f = {}
        for lev in ("ci90", "ci95", "ci98", "ci99"):
            lo, hi = r[lev]
            f[lev] = dict(lo=lo, hi=hi, lo_per_sd=lo * sd, hi_per_sd=hi * sd,
                          large_negative_ruled_out=bool(lo * sd > -1.0), large_positive_ruled_out=bool(hi * sd < 1.0),
                          negative_beyond_benchmark_ruled_out=bool(lo > -gate),
                          positive_beyond_benchmark_ruled_out=bool(hi < gate), edge=r[f"{lev}_edge"])
        flags[k] = dict(levels=f, benchmark=gate, per_sd_threshold=1.0, sd=sd)
    res["flags"] = flags
    res["alt_variance"] = alt

    # 1b placebo intervals (final sample, primary design) and the pre-freeze placebo sample
    pl = {}
    for k, (col, sd, gate) in doses.items():
        r = wcr_ext(prim, c.ypl, c[col], Vp)
        pl[k] = dict(final=r, gate=gate, gate_per_sd=gate * sd, sd_frozen=sd, sd_final=sdfin[k],
                     per_sd=dict(b=r["b"] * sd, ci90=[x * sd for x in r["ci90"]]))
    S.STAFFING["mode"] = "state"
    c0, _, _ = S.combined_setup()
    g = R.growth(c0, range(2010, 2020))
    c0["ypl"] = (sum(g[y] for y in range(2015, 2020)) - sum(g[y] for y in range(2010, 2015))) / 5
    c0 = c0[~c0[["D1", "B"]].isna().any(axis=1)].reset_index(drop=True)
    des0 = R.Design(c0, R.AI)
    V0 = des0.V(R.sector_draws(R.SEED, c0.sector.unique(), B))
    for k, (col, sd, gate) in doses.items():
        r = wcr_ext(des0, c0.ypl, c0[col], V0)
        pl[k]["prefreeze"] = r
        pl[k]["prefreeze_per_sd"] = dict(b=r["b"] * sd, ci90=[x * sd for x in r["ci90"]])
    pl["units"] = ("outcome: 2015-19 minus 2010-14 mean annual growth of real value added per job, points a "
                   "year; RPS dose: % of work hours saved; BTOS dose: % of firms using AI; per SD = x frozen SD")
    res["placebo_intervals"] = pl
    print(f"placebos {time.time() - t0:.0f}s", flush=True)

    # 1c sector leverage and leave-one-sector-out
    lev = {}
    for k, (col, sd, gate) in doses.items():
        sl = S.sector_leverage(c, prim.Mp, col)
        sh = np.array(list(sl["shares"].values()))
        dt = prim.Mp(c[col].to_numpy(float))
        yt = prim.Mp(c.dg.to_numpy(float))
        bhat = dt @ yt / (dt @ dt)
        sc = pd.Series(dt * (yt - bhat * dt)).groupby(c.sector.to_numpy()).sum()
        lev[k] = dict(top=sl["top"], top_share=sl["share"], shares=sl["shares"],
                      effective_sectors=float(1 / np.sum(sh ** 2)),
                      score_shares={s: float(v) for s, v in (sc ** 2 / (sc ** 2).sum()).round(4).items()})
    loso = {k: {} for k in doses}
    for s in sorted(c.sector.unique()):
        cs_ = c[c.sector != s].reset_index(drop=True)
        des = R.Design(cs_, ["empshock"] + R.AI)
        V = des.V(Wsec)
        for k, (col, sd, gate) in doses.items():
            r = R.wcr(des, cs_.dg, cs_[col], V)
            loso[k][s] = dict(b=r["b"], lo=r["lo"], hi=r["hi"], p0=r["p0"], cells=len(cs_))
    for k in doses:
        bs = {s: v["b"] for s, v in loso[k].items()}
        lev[k]["loso"] = loso[k]
        lev[k]["loso_range"] = dict(min=min(bs.values()), min_drop=min(bs, key=bs.get),
                                    max=max(bs.values()), max_drop=max(bs, key=bs.get))
    res["sector_leverage"] = lev
    print(f"leverage + LOSO {time.time() - t0:.0f}s", flush=True)

    # 1d minimum detectable slope (80% power), bootstrap critical value under b = 0
    mds = {}
    for k, (col, sd, gate) in doses.items():
        r = prim_res[k]
        m = {}
        for a in ("0.01", "0.02", "0.1"):
            q = r["t0_quantiles"][a if a != "0.1" else "0.1"]
            m[a] = dict(crit_boot=q, mds=(q + Z80) * r["se"], mds_per_sd=(q + Z80) * r["se"] * sd,
                        crit_normal=float(stats.norm.ppf(1 - float(a) / 2)),
                        mds_normal=(stats.norm.ppf(1 - float(a) / 2) + Z80) * r["se"])
        mds[k] = dict(se=r["se"], benchmark=gate, by_alpha=m,
                      ratio_mds_to_benchmark_alpha02=m["0.02"]["mds"] / gate)
    res["mds"] = mds

    # 1e exact partial R^2 (identical controls and weights)
    pr2 = {}
    for k, (col, sd, gate) in doses.items():
        dt = prim.Mp(c[col].to_numpy(float))
        yt = prim.Mp(c.dg.to_numpy(float))
        W = c.emp2019.sum()
        bhat = dt @ yt / (dt @ dt)
        u = yt - bhat * dt
        sig = gate ** 2 * (dt @ dt)
        sdy_raw = S.wsd(c.dg.to_numpy(float), c.emp2019.to_numpy(float))
        sdd_raw = S.wsd(c[col].to_numpy(float), c.emp2019.to_numpy(float))
        pr2[k] = dict(observed=float((dt @ yt) ** 2 / ((dt @ dt) * (yt @ yt))),
                      predicted_at_benchmark=float(sig / (sig + u @ u)),
                      predicted_at_benchmark_over_total=float(sig / (yt @ yt)),
                      sd_dose_partialled=float(np.sqrt(dt @ dt / W)), sd_outcome_partialled=float(np.sqrt(yt @ yt / W)),
                      sd_dose_raw_cells=sdd_raw, sd_outcome_raw_cells=sdy_raw,
                      review_approx=float((gate * sd / 4.5) ** 2))
    res["partial_r2"] = pr2

    # RPS split-wave reliability at the cell level (state x industry staffing)
    socs = L.SOC_MAJOR
    occ = L.rps_occupation()
    rel = {}
    for nm, (wa, wb) in dict(alt=(["02/25", "08/25"], ["05/25", "11/25"]),
                             halves=(["02/25", "05/25"], ["08/25", "11/25"])).items():
        ha = occ[occ.wave.isin(wa)].groupby("soc").h.mean().reindex(socs).to_numpy()
        hb = occ[occ.wave.isin(wb)].groupby("soc").h.mean().reindex(socs).to_numpy()
        Da, Db = Acell @ ha, Acell @ hb
        r_w = wcorr(Da, Db, c.emp2019)
        ta, tb = prim.Mp(Da), prim.Mp(Db)
        r_res = float(ta @ tb / np.sqrt((ta @ ta) * (tb @ tb)))
        rel[nm] = dict(waves=[wa, wb], r_cells_w=r_w, sb_cells_w=2 * r_w / (1 + r_w),
                       r_cells_residualized=r_res, sb_cells_residualized=2 * r_res / (1 + r_res))
    res["rps_split_wave_cells"] = rel
    res["seconds"] = time.time() - t0
    jdump(res, out / "cs.json")


# =============================================================== quarterly
def q_part(out: Path, B: int):
    p, D, SE, qs = S.quarterly_setup()
    states_all = list(D.index)
    states = [s for s in D.index if s in set(p.state_abbr)]
    D = D.loc[states]
    qlab = [str(q) for q in qs]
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
    X = np.column_stack([Dt[ok], Dlag[ok]])
    b, V, _, _ = S._twfe_cr1(y[ok], X, unit[ok], tt[ok], w[ok])
    tcrit = stats.t.ppf(0.95, df=nS - 1)
    est = 100 * (b[0] + b[1])
    se = 100 * np.sqrt(V.sum())
    terms = dict(b0=100 * b[0], b1=100 * b[1], se_b0=100 * np.sqrt(V[0, 0]), se_b1=100 * np.sqrt(V[1, 1]),
                 cov_b0_b1=1e4 * V[0, 1], corr_b0_b1=float(V[0, 1] / np.sqrt(V[0, 0] * V[1, 1])),
                 sum=est, se_sum=se, lo90_sum=est - tcrit * se, hi90_sum=est + tcrit * se,
                 b1_lo90=100 * (b[1] - tcrit * np.sqrt(V[1, 1])), b1_hi90=100 * (b[1] + tcrit * np.sqrt(V[1, 1])),
                 b0_lo90=100 * (b[0] - tcrit * np.sqrt(V[0, 0])), b0_hi90=100 * (b[0] + tcrit * np.sqrt(V[0, 0])),
                 df=nS - 1, units="% of output per hour per point of BTOS share (CR1 by state)",
                 n_obs=int(ok.sum()), n_states_in_D=nS,
                 n_states_with_outcome=int(len({states[u] for u in unit[np.isfinite(y)]})))
    frz = jload(LOOK1 / "quarterly" / "quarterly_results.json")["twfe"]
    terms["reproduces_frozen"] = bool(abs(terms["sum"] - frz["headline_b0_plus_b1"]) < 1e-9 and terms["n_obs"] == frz["n_obs"])
    # dose SD for the lead gate and descriptive alternatives
    w_state = pd.Series(w, index=pd.MultiIndex.from_arrays([unit, tt])).groupby(level=0).first().to_numpy()
    rise = Dm[:, -1] - Dm[:, 0]
    okr = np.isfinite(rise) & np.isfinite(w_state)
    sdinfo = dict(sd_used=0.99, source="plan v1.6 section 5: published within-period SD of the rise, 0.99 points (frozen)",
                  descr_sd_rise_2023Q4_2025Q3_w=S.wsd(rise[okr], w_state[okr]) if okr.sum() > 2 else None,
                  descr_sd_rise_unweighted=float(np.nanstd(rise)), n_states_rise=int(okr.sum()))
    okd = np.isfinite(Dt) & np.isfinite(w)
    _, _, _, Xd = S._twfe_cr1(np.zeros(okd.sum()), Dt[okd][:, None], unit[okd], tt[okd], w[okd])
    sdinfo["descr_sd_two_way_demeaned_D_w"] = float(np.sqrt(np.average(Xd[:, 0] ** 2, weights=w[okd])))
    # coverage table: 46 states with outcome x 7 quarters with a lag (2024Q1-2025Q3) = 322 possible
    rows = []
    for i, s in enumerate(states):
        for j in range(1, nT):
            k = i * nT + j
            reason = ("used" if ok[k] else "no outcome" if not np.isfinite(y[k]) else
                      "BTOS current missing" if not np.isfinite(Dt[k]) else
                      "BTOS lag missing" if not np.isfinite(Dlag[k]) else "no weight")
            if np.isfinite(y[k]) or ok[k]:
                rows.append(dict(state=s, quarter=qlab[j], reason=reason))
    cov = pd.DataFrame(rows)
    by_q = cov.pivot_table(index="quarter", columns="reason", values="state", aggfunc="count", fill_value=0)
    by_s = cov[cov.reason != "used"].groupby("state").reason.agg(lambda s: ", ".join(f"{q}" for q in cov.loc[s.index, "quarter"]))
    lead = dict(sd_used=0.99, tolerance=0.18,
                gate=jload(LOOK1 / "quarterly" / "quarterly_results.json")["lead_gate"])
    res = dict(label=LABEL, terms=terms, lead_sd=sdinfo, lead=lead,
               coverage=dict(states_in_btos=len(states_all), states_with_outcome=terms["n_states_with_outcome"],
                             quarters_with_lag=qlab[1:], possible=int(len(cov)),
                             by_quarter=by_q.reset_index().to_dict("records"),
                             by_reason=cov.reason.value_counts().to_dict(),
                             states_missing_quarters=by_s.to_dict(),
                             states_without_outcome=sorted(set(states_all) - set(states)) +
                             sorted({states[u] for u in range(nS)} - {states[u] for u in unit[np.isfinite(y)]})))
    jdump(res, out / "q.json")


# =============================================================== event-study panel
def es_setup():
    panel, meta = E.bls_panel()
    codes = sorted(panel.naics.unique())
    d = E.oews_4d()
    smap = E.staffing_map(d, codes)
    h = L.rps_dose_occ(L.RPS_WAVES_2025).h
    elo = EXP.eloundou_soc(pd.read_csv(E.ELO)).set_index("soc").eloundou_human_beta
    expo = {"rps": E.exposure(d, smap, "major", h), "eloundou": E.exposure(d, smap, "detailed", elo)}
    dn = pd.read_csv(E.DN)
    tw = dn.assign(soc=dn.onetsoccode.str[:7]).groupby("soc").teleworkable.mean()
    expo["telework"] = E.exposure(d, smap, "detailed", tw)
    panel = panel[panel.naics.isin(smap)].copy()
    w19 = panel[panel.year == 2019].set_index("naics").w
    scale = {}
    for k, e in expo.items():
        e = e.reindex(w19.index)
        scale[k] = E.wiqr(e.E.to_numpy(), w19.to_numpy())
        panel[f"E_{k}"] = panel.naics.map(e.E / scale[k])
        panel[f"Eraw_{k}"] = panel.naics.map(e.E)
    panel["one"] = 1.0
    s2 = panel.naics.str[:2]
    panel["bsec"] = s2.replace({"32": "31-33", "33": "31-33", "31": "31-33", "45": "44-45", "44": "44-45",
                                "49": "48-49", "48": "48-49"})
    return panel, w19, d, smap, elo, h, scale, meta


def es_model(panel, Ecol, wcol="w", ycol="y", extra=None, ref=E.REF):
    df = panel.copy()
    years = sorted(df.year.unique())
    cols = E.event_xcols(df, Ecol, years, ref, extra)
    m = E.ES(df, ycol, cols, wcol, ref)
    ek = [k for k in years if k != ref]
    rh = np.zeros(len(cols))
    for k in E.HEAD:
        rh[ek.index(k)] = 1 / len(E.HEAD)
    return m, ek, rh, df


def se_cluster(m, u, Rs, onehot):
    """CRV1 SEs of Rs b clustered by the groups in onehot (G x C)."""
    s = np.einsum("kgt,...gt->...gk", m.A, u)
    v = np.einsum("qk,...gk->...gq", Rs, s)
    vc = np.einsum("...gq,gc->...cq", v, onehot)
    C = onehot.shape[1]
    N, K = m.G * m.T, m.G + m.T - 1 + m.X.shape[-1]
    cfac = C / (C - 1) * (N - 1) / (N - K)
    return np.sqrt(cfac * (vc ** 2).sum(axis=-2))


def sector_boot(m, rh, onehot, nb, seed=E.SEED, chunk=500):
    """Broad-sector-clustered wild bootstrap (Webb, one draw per broad sector): WCU percentile-t
    intervals for the head (as in the event-study run, with sector clusters), and a WCR p-value for
    head = 0 (null imposed by restricted WLS)."""
    Rs = rh[None, :]
    est = float(rh @ m.b)
    se = float(se_cluster(m, m.u, Rs, onehot)[0])
    C = onehot.shape[1]
    sec_of = onehot.argmax(axis=1)
    rng = np.random.default_rng(seed)
    tu = []
    for s0 in range(0, nb, chunk):
        n = min(chunk, nb - s0)
        v = E.WEBB[rng.integers(0, 6, size=(n, C))][:, sec_of]
        e = m._dm(v[:, :, None] * m.u[None])
        db = np.einsum("kgt,ngt->nk", m.A, e)
        ub = e - np.einsum("gtk,nk->ngt", m.X, db)
        tu.append((db @ Rs.T)[:, 0] / se_cluster(m, ub, Rs, onehot)[:, 0])
    tu = np.concatenate(tu)
    q90, q95 = np.quantile(np.abs(tu), [0.90, 0.95])
    # WCR: restricted b_r with rh b_r = 0
    Xi = m.XtWX_inv
    br = m.b - Xi @ rh * (rh @ m.b) / (rh @ Xi @ rh)
    fit = m.X @ br
    ur = m.y - fit
    rng = np.random.default_rng(seed + 1)
    tr = []
    for s0 in range(0, nb, chunk):
        n = min(chunk, nb - s0)
        v = E.WEBB[rng.integers(0, 6, size=(n, C))][:, sec_of]
        ys = fit[None] + m._dm(v[:, :, None] * ur[None])
        bs = np.einsum("kgt,ngt->nk", m.A, ys)
        us = ys - np.einsum("gtk,nk->ngt", m.X, bs)
        tr.append((bs @ rh) / se_cluster(m, us, Rs, onehot)[:, 0])
    tr = np.concatenate(tr)
    tobs = est / se
    return dict(est_pct=float(E.pct(est)), se_sector=se, clusters=int(C),
                ci90=[float(E.pct(est - q90 * se)), float(E.pct(est + q90 * se))],
                ci95=[float(E.pct(est - q95 * se)), float(E.pct(est + q95 * se))],
                crit90=float(q90), crit95=float(q95), wcr_p_head0=float(np.mean(np.abs(tr) >= abs(tobs))),
                t_obs=float(tobs), distinct_webb_patterns=float(6.0 ** C))


def sector_shock_sim(m, rh, panel_sorted, onehot, crit, R_=4000, seed=E.SEED + 7):
    """Broad-sector x year disturbance eta_st ~ N(0, sigma^2) on the actual exposure and weights.
    sigma calibrated from the main-spec residuals (one-way random-effects ANOVA on sector-year cells);
    analytic SD of the head shift; Monte Carlo size of the industry-clustered test (bootstrap
    critical values from the main run) with eta alone and with eta plus industry wild noise."""
    G, T = m.G, m.T
    a = np.einsum("k,kgt->gt", rh, m.A)              # head = sum a_gt y_gt
    sec = onehot.argmax(axis=1)
    C = onehot.shape[1]
    agg = onehot.T @ a                                  # C x T
    sd_unit = float(np.sqrt((agg ** 2).sum()))          # SD of head per unit sigma
    # calibration: ANOVA on residuals u (G x T) by sector-year cells
    u = m.u
    cells_u = [u[sec == c_, t] for c_ in range(C) for t in range(T)]
    ns = np.array([len(x) for x in cells_u])
    means = np.array([x.mean() for x in cells_u])
    grand = u.mean()
    msb = np.sum(ns * (means - grand) ** 2) / (len(ns) - 1)
    msw = np.sum([((x - x.mean()) ** 2).sum() for x in cells_u]) / (ns.sum() - len(ns))
    n0 = (ns.sum() - (ns ** 2).sum() / ns.sum()) / (len(ns) - 1)
    sig2 = max((msb - msw) / n0, 0.0)
    sigma = float(np.sqrt(sig2))
    Ig = np.eye(G)
    rng = np.random.default_rng(seed)
    out = dict(sigma_hat_logpts=sigma, sigma_hat_pct=100 * sigma, sd_head_per_unit_sigma=sd_unit,
               msb=float(msb), msw=float(msw), n0=float(n0), cells=int(len(ns)), sims={})
    se_main = float(m._se(m.u, rh[None, :])[0])
    for mult in (1.0, 2.0):
        s = mult * sigma
        rej = {"eta_only": [], "eta_plus_noise": []}
        heads = []
        for s0 in range(0, R_, 500):
            n = min(500, R_ - s0)
            eta = rng.normal(0, s, size=(n, C, T))[:, sec, :]           # n,G,T
            v = E.WEBB[rng.integers(0, 6, size=(n, G))]
            for nm, ys in (("eta_only", eta), ("eta_plus_noise", eta + v[:, :, None] * m.u[None])):
                yd = m._dm(ys)
                bs = np.einsum("kgt,ngt->nk", m.A, yd)
                us = yd - np.einsum("gtk,nk->ngt", m.X, bs)
                hd = bs @ rh
                se_s = m._se(us, rh[None, :])[:, 0]
                rej[nm].append(np.abs(hd / se_s))
                if nm == "eta_only":
                    heads.append(hd)
        hh = np.concatenate(heads)
        r = dict(sigma_pct=100 * s, sd_head_analytic_pct=100 * s * sd_unit, sd_head_mc_pct=float(100 * hh.std()),
                 ratio_to_main_se=s * sd_unit / se_main)
        for nm in rej:
            t = np.concatenate(rej[nm])
            r[f"reject10_{nm}"] = float(np.mean(t >= crit[0]))
            r[f"reject5_{nm}"] = float(np.mean(t >= crit[1]))
        out["sims"][str(mult)] = r
    out["main_se_industry_logpts"] = se_main
    return out


def es_part(out: Path, B: int):
    t0 = time.time()
    panel, w19, d, smap, elo, h, scale, meta = es_setup()
    es_res = jload(ES_DIR / "results.json")
    fu = jload(FU_DIR / "results.json")
    res = dict(label=LABEL, B=B, n_ind=int(panel.naics.nunique()), broad_sectors={}, dependence={},
               confounders={})
    bs_tab = panel[panel.year == 2019].groupby("bsec").agg(n=("naics", "size"), emp=("w", "sum"))
    bs_tab["emp_share"] = bs_tab.emp / bs_tab.emp.sum()
    res["broad_sectors"] = bs_tab.round(4).to_dict("index")
    # surge measures (BLS hours and employment)
    wide = panel.pivot_table(index="naics", columns="year", values=["Hours worked", "Employment"])
    for nm, meas in (("surge_hrs", "Hours worked"), ("surge_emp", "Employment")):
        x = np.log(wide[meas])
        sv = (x[2022] - x[2019]) - (x[2019] - x[2016])
        panel[nm] = panel.naics.map(sv)
        res.setdefault("surge_summary", {})[nm] = dict(
            mean_w=float(np.average(sv.reindex(w19.index), weights=w19)),
            sd_w=float(S.wsd(sv.reindex(w19.index).to_numpy(), w19.to_numpy())),
            corr_w_eloundou=wcorr(sv.reindex(w19.index), panel.groupby("naics").E_eloundou.first().reindex(w19.index), w19),
            corr_w_rps=wcorr(sv.reindex(w19.index), panel.groupby("naics").E_rps.first().reindex(w19.index), w19))
    for ex in ("rps", "eloundou"):
        Ec = f"E_{ex}"
        m, ek, rh, df = es_model(panel, Ec)
        assert abs(E.pct(rh @ m.b) - es_res["results"][ex]["main_wls"]["coefs"]["head"]["pct"]) < 1e-9
        inds = df.groupby("naics", sort=True).bsec.first()
        cats = sorted(inds.unique())
        onehot = (inds.to_numpy()[:, None] == np.array(cats)[None, :]).astype(float)
        # effective broad-sector count: share of the weighted exposure sum of squares
        e1 = df.groupby("naics", sort=True)[Ec].first().to_numpy()
        wi = m.wi
        dev = wi * (e1 - np.average(e1, weights=wi)) ** 2
        sh = onehot.T @ dev / dev.sum()
        a = np.einsum("k,kgt->gt", rh, m.A)
        infl = onehot.T @ np.abs(a).sum(axis=1)
        dep = dict(exposure_ss_shares=dict(zip(cats, np.round(sh, 4).tolist())),
                   effective_sectors_exposure_ss=float(1 / np.sum(sh ** 2)),
                   head_weight_shares=dict(zip(cats, np.round(infl / infl.sum(), 4).tolist())),
                   effective_sectors_head_weights=float(1 / np.sum((infl / infl.sum()) ** 2)),
                   n_sectors=len(cats))
        # leave one broad sector out
        lo_ = {}
        for s in cats:
            sub = panel[panel.bsec != s]
            mm, ekk, rhh, _ = es_model(sub, Ec)
            lo_[s] = dict(head_pct=float(E.pct(rhh @ mm.b)), y2025_pct=float(E.pct(mm.b[ekk.index(2025)])),
                          n_ind=int(sub.naics.nunique()))
        hv = {s: v["head_pct"] for s, v in lo_.items()}
        dep["loso"] = lo_
        dep["loso_range"] = dict(min=min(hv.values()), min_drop=min(hv, key=hv.get),
                                 max=max(hv.values()), max_drop=max(hv, key=hv.get))
        # sector-clustered wild bootstrap
        dep["sector_boot"] = sector_boot(m, rh, onehot, B)
        # industry bootstrap critical values for the head (main run, same seed)
        R_all = np.zeros((1, len(rh)))
        R_all[0] = rh
        _, se_i, t_i = m.boot(R_all, nb=B)
        crit = np.quantile(np.abs(t_i[:, 0]), [0.90, 0.95])
        dep["industry_boot_crit"] = crit.tolist()
        dep["sector_shock"] = sector_shock_sim(m, rh, df, onehot, crit)
        res["dependence"][ex] = dep
        print(f"{ex} dependence {time.time() - t0:.0f}s", flush=True)

        # ---- confounder companions
        cf = {}
        cf["raw"] = es_res["results"][ex]["main_wls"]["coefs"]["head"]
        cf["raw_2025"] = es_res["results"][ex]["main_wls"]["coefs"]["2025"]
        cf["telework"] = es_res["results"][ex]["telework"]["coefs"]["head"]
        cf["telework_2025"] = es_res["results"][ex]["telework"]["coefs"]["2025"]
        fh = fu["honest"][f"{ex}_wls"]["targets"]
        cf["trend_M0_all_leads"] = dict(avg=fh["avg_2023_25"]["M"]["0.0"], y2025=fh["y2025"]["M"]["0.0"])
        for nm, extra in (("surge_hrs", ["surge_hrs"]), ("surge_emp", ["surge_emp"]),
                          ("surge_hrs_telework", ["surge_hrs", "E_telework"])):
            r = E.run_spec(panel, Ec, extra=extra, nb=B, simultaneous=False)
            r.pop("_b", None)
            cf[nm] = r["coefs"]["head"]
            cf[nm + "_2025"] = r["coefs"]["2025"]
        # pre-pandemic-only trend (2015-19) and the pre-2020 placebo endpoint, bootstrap covariance
        K = len(rh)
        _, _, _, db = F.boot_draws(m, np.eye(K), nb=B)
        Sig = np.cov(db.T)
        b = m.b
        yrs = np.array(ek, float)
        pre = [ek.index(k) for k in range(2015, 2020)]
        post = [ek.index(k) for k in E.HEAD]
        l = np.ones(3) / 3

        def lin_combo(g):
            est = float(g @ b)
            sd = float(np.sqrt(g @ Sig @ g))
            return dict(est_pct=float(E.pct(est)), ci90=[float(E.pct(est - 1.645 * sd)), float(E.pct(est + 1.645 * sd))],
                        ci95=[float(E.pct(est - 1.96 * sd)), float(E.pct(est + 1.96 * sd))], sd_logpts=sd)

        def trend_g(pre_idx, through_ref, post_idx, lw, ref_year=E.REF):
            """g with g'b = lw'b_post - (trend prediction for post minus trend at the reference)."""
            xp = yrs[pre_idx] - ref_year
            xq = yrs[post_idx] - ref_year
            Spp = Sig[np.ix_(pre_idx, pre_idx)]
            Si = np.linalg.inv(Spp)
            if through_ref:      # delta_t = s (t - ref), GLS on the leads (RR Delta^SD(0) restricted to these leads)
                Hs = (xp @ Si) / (xp @ Si @ xp)
            else:                # slope only (intercept free): a level shift between the leads and the reference is allowed
                X = np.c_[np.ones_like(xp), xp]
                Hs = np.linalg.solve(X.T @ Si @ X, X.T @ Si)[1]
            g = np.zeros(K)
            g[post_idx] += lw
            g[pre_idx] -= (lw @ xq) * Hs
            return g, float(100 * (Hs @ b[pre_idx]))

        tr = {}
        for nm, thr in (("through_ref", True), ("slope_only", False)):
            for tg, lw, pidx in (("avg", l, post), ("y2025", np.array([1.0]), [ek.index(2025)])):
                g, sl = trend_g(pre, thr, pidx, lw)
                tr[f"{nm}_{tg}"] = dict(lin_combo(g), slope_pct_per_year=sl)
        cf["trend_prepandemic_2015_19"] = tr
        # pre-2020 placebo endpoint: re-reference to 2017; placebo post = 2018-19 mean
        i15, i16, i17, i18, i19 = (ek.index(k) for k in (2015, 2016, 2017, 2018, 2019))
        graw = np.zeros(K)
        graw[[i18, i19]] += 0.5
        graw[i17] -= 1.0
        g18 = np.zeros(K)
        g18[i18] += 1
        g18[i17] -= 1
        g19 = np.zeros(K)
        g19[i19] += 1
        g19[i17] -= 1
        # trend from 2015-17 (re-referenced to 2017), through the 2017 reference, extrapolated 1.5 years
        xp = np.array([-2.0, -1.0])
        Sp = np.array([[1, 0, -1], [0, 1, -1]], float)              # (b15-b17, b16-b17)
        idx3 = [i15, i16, i17]
        Spp = Sp @ Sig[np.ix_(idx3, idx3)] @ Sp.T
        Hs = (xp @ np.linalg.inv(Spp)) / (xp @ np.linalg.inv(Spp) @ xp)
        gtr = graw.copy()
        gtr[idx3] -= 1.5 * (Hs @ Sp)
        cf["placebo_pre2020"] = dict(raw_avg_2018_19_vs_2017=lin_combo(graw), raw_2018_vs_2017=lin_combo(g18),
                                     raw_2019_vs_2017=lin_combo(g19), trend_adj_avg_2018_19=lin_combo(gtr),
                                     note="contrasts re-referenced from the ref-2022 fit (exact in a balanced panel); "
                                          "normal intervals with the industry wild-bootstrap covariance")
        res["confounders"][ex] = cf
        print(f"{ex} confounders {time.time() - t0:.0f}s", flush=True)
    res["seconds"] = time.time() - t0
    jdump(res, out / "es.json")


# =============================================================== RPS vs Eloundou
def rps_part(out: Path, B: int):
    panel, w19, d, smap, elo, h, scale, meta = es_setup()
    es_res = jload(ES_DIR / "results.json")
    tot = d[d.o_group == "total"].drop_duplicates("naics")
    priv = set(tot[tot.own_code.astype(str).isin(["5", "235"])].naics)
    det = d[(d.o_group == "detailed") & d.naics.isin(priv)].dropna(subset=["emp"])
    occ_emp = det.groupby("occ_code").emp.sum()
    s = occ_emp.index.map(elo)
    ok = ~pd.isna(s)
    eo = pd.DataFrame(dict(emp=occ_emp[ok].to_numpy(), e=np.asarray(s[ok], float)), index=occ_emp.index[ok])
    eo["maj"] = eo.index.str[:2]
    elo_major = eo.groupby("maj").apply(lambda x: np.average(x.e, weights=x.emp), include_groups=False)
    ex_maj = E.exposure(d, smap, "major", elo_major).reindex(w19.index)
    t = pd.DataFrame(dict(rps=panel.groupby("naics").Eraw_rps.first(), elo=panel.groupby("naics").Eraw_eloundou.first()))
    t = t.reindex(w19.index)
    t["elo_major"] = ex_maj.E
    w = w19.to_numpy(float)
    res = dict(label=LABEL, n_ind=len(t),
               corr=dict(rps_vs_elo_detailed=corr_block(t.rps, t.elo, w),
                         rps_vs_elo_major=corr_block(t.rps, t.elo_major, w),
                         elo_major_vs_elo_detailed=corr_block(t.elo_major, t.elo, w)),
               elo_major_scores=elo_major.round(4).to_dict(),
               elo_occ_emp_source="OEWS May 2019 4-digit industry file, private rows (own codes 5 and 235), detailed occupations")
    # occupation level (22 major groups): RPS h vs rebuilt Eloundou
    socs = L.SOC_MAJOR
    maj_emp = eo.groupby("maj").emp.sum().reindex(socs)
    hh = h.reindex(socs)
    em = elo_major.reindex(socs)
    okm = hh.notna() & em.notna() & maj_emp.notna()
    res["corr_occupation_level"] = corr_block(hh[okm], em[okm], maj_emp[okm])
    # split-wave reliability
    occ = L.rps_occupation()
    rel = {}
    for nm, (wa, wb) in dict(alt=(["02/25", "08/25"], ["05/25", "11/25"]),
                             halves=(["02/25", "05/25"], ["08/25", "11/25"])).items():
        ha = occ[occ.wave.isin(wa)].groupby("soc").h.mean().reindex(socs)
        hb = occ[occ.wave.isin(wb)].groupby("soc").h.mean().reindex(socs)
        ea = E.exposure(d, smap, "major", ha).reindex(w19.index).E
        eb = E.exposure(d, smap, "major", hb).reindex(w19.index).E
        okk = ha.notna() & hb.notna()
        r_occ = float(np.corrcoef(ha[okk], hb[okk])[0, 1])
        r_occ_w = wcorr(ha[okk], hb[okk], maj_emp[okk])
        r_ind = float(np.corrcoef(ea, eb)[0, 1])
        r_ind_w = wcorr(ea, eb, w)
        sb = lambda r: 2 * r / (1 + r)
        rel[nm] = dict(waves=[wa, wb], r_occ=r_occ, sb_occ=sb(r_occ), r_occ_w=r_occ_w, sb_occ_w=sb(r_occ_w),
                       r_ind=r_ind, sb_ind=sb(r_ind), r_ind_w=r_ind_w, sb_ind_w=sb(r_ind_w))
    res["rps_split_wave"] = rel
    rel_ind = np.mean([v["sb_ind"] for v in rel.values()])
    res["disattenuated_rps_elo_pearson"] = float(res["corr"]["rps_vs_elo_detailed"]["pearson"] / np.sqrt(rel_ind))
    # projection of RPS savings on Eloundou exposure (same 2019 employment weights)
    X = np.c_[np.ones(len(t)), t.elo.to_numpy()]
    Wd = w / w.sum()
    XtWX = X.T @ (X * Wd[:, None])
    beta = np.linalg.solve(XtWX, X.T @ (Wd * t.rps.to_numpy()))
    e = t.rps.to_numpy() - X @ beta
    n = len(t)
    meat = (X * (Wd * e)[:, None]).T @ (X * (Wd * e)[:, None]) * n / (n - 2)
    Vb = np.linalg.solve(XtWX, np.linalg.solve(XtWX, meat).T)
    iqr_elo = scale["eloundou"]
    contrast = beta[1] * iqr_elo
    se_c = np.sqrt(Vb[1, 1]) * iqr_elo
    head = es_res["results"]["eloundou"]["main_wls"]["coefs"]["head"]["pct"]
    y25 = es_res["results"]["eloundou"]["main_wls"]["coefs"]["2025"]["pct"]
    ceil25 = CONV * contrast
    res["projection"] = dict(slope_pp_hours_per_unit_elo=float(beta[1]), se_slope_hc1=float(np.sqrt(Vb[1, 1])),
                             iqr_elo_raw=iqr_elo, fitted_savings_contrast_pp=float(contrast),
                             fitted_savings_contrast_se=float(se_c),
                             fitted_savings_ci90=[float(contrast - 1.645 * se_c), float(contrast + 1.645 * se_c)],
                             rps_iqr_raw=scale["rps"], rps_direct_contrast_pp=scale["rps"],
                             ceiling_2025_pct=float(ceil25), ceiling_2025_ci90=[float(CONV * (contrast - 1.645 * se_c)),
                                                                                 float(CONV * (contrast + 1.645 * se_c))],
                             ceiling_avg_2023_25_linear_ramp_pct=float(ceil25 * 2 / 3),
                             gap_avg_2023_25_pct=head, gap_2025_pct=y25,
                             ratio_gap2025_to_ceiling=float(y25 / ceil25), ratio_gapavg_to_ceiling_ramp=float(head / (ceil25 * 2 / 3)),
                             ratio_gapavg_to_ceiling2025=float(head / ceil25),
                             old_ceiling_rps_iqr=CONV * scale["rps"],
                             conv=CONV, r2_w=float(1 - np.sum(Wd * e ** 2) / np.sum(Wd * (t.rps - np.average(t.rps, weights=w)) ** 2)))
    jdump(res, out / "rps.json")


# =============================================================== coverage
def cov_part(out: Path, B: int):
    panel, w19, d, smap, elo, h, scale, meta = es_setup()
    codes = sorted(panel.naics.unique())
    f = L.io.latest_pull("p7_v9_qcew2019") / "2019_annual_singlefile.zip"
    parts = []
    with zipfile.ZipFile(f) as z, z.open(z.namelist()[0]) as fh:
        for ch in pd.read_csv(fh, usecols=["area_fips", "own_code", "industry_code", "agglvl_code",
                                           "annual_avg_emplvl", "disclosure_code"], dtype=str, chunksize=1_000_000):
            parts.append(ch[(ch.area_fips == "US000") & (ch.own_code == "5")])
    q = pd.concat(parts)
    q["emp"] = pd.to_numeric(q.annual_avg_emplvl, errors="coerce")
    tot = float(q[(q.agglvl_code == "11")].emp.iloc[0])
    q4 = q[q.industry_code.str.fullmatch(r"\d{4}") & q.agglvl_code.str.startswith("1")]
    by4 = q4.drop_duplicates("industry_code").set_index("industry_code").emp
    miss = [c for c in codes if c not in by4.index]
    num = float(by4.reindex(codes).sum())
    bls_emp = float(w19.sum()) * 1000
    res = dict(label=LABEL, qcew_file=str(f), qcew_private_total_2019=tot, qcew_151_sum=num,
               share_private_qcew=num / tot, codes_missing_in_qcew_4digit=miss,
               bls_151_employment_all_workers_2019=bls_emp)
    # OEWS: top-tercile Eloundou (industry level and occupation level)
    tt = d[d.o_group == "total"].drop_duplicates("naics")
    priv = tt[tt.own_code.astype(str).isin(["5", "235"])]
    allmap = {c: c for c in priv.naics}
    ex_all = E.exposure(d, allmap, "detailed", elo)
    ex_all["emp"] = priv.set_index("naics").emp.reindex(ex_all.index)
    ex_all = ex_all.dropna()
    cut = E.wquant(ex_all.E.to_numpy(), ex_all.emp.to_numpy(), 2 / 3)
    top = ex_all[ex_all.E >= cut]
    covered = set(smap.values())
    own = {v for k, v in smap.items() if v[:4] == k}
    res["oews_industry"] = dict(rows=len(ex_all), cut_top_tercile=float(cut),
                                share_all_emp_covered_upper=float(ex_all.emp[ex_all.index.isin(covered)].sum() / ex_all.emp.sum()),
                                share_all_emp_covered_own_rows=float(ex_all.emp[ex_all.index.isin(own)].sum() / ex_all.emp.sum()),
                                share_top_emp_covered_upper=float(top.emp[top.index.isin(covered)].sum() / top.emp.sum()),
                                share_top_emp_covered_own_rows=float(top.emp[top.index.isin(own)].sum() / top.emp.sum()),
                                top_rows_not_covered_largest=top[~top.index.isin(covered)].sort_values("emp", ascending=False)
                                .head(8).index.map(lambda c: f"{c} {tt.set_index('naics').naics_title.get(c, '')}").tolist())
    det = d[(d.o_group == "detailed") & d.naics.isin(set(priv.naics))].dropna(subset=["emp"]).copy()
    det["e"] = det.occ_code.map(elo)
    det = det.dropna(subset=["e"])
    oe = det.groupby("occ_code").agg(emp=("emp", "sum"), e=("e", "first"))
    cut_o = E.wquant(oe.e.to_numpy(), oe.emp.to_numpy(), 2 / 3)
    topo = set(oe.index[oe.e >= cut_o])
    dt_ = det[det.occ_code.isin(topo)]
    res["oews_occupation"] = dict(cut_top_tercile=float(cut_o),
                                  share_top_occ_emp_in_covered_upper=float(dt_.emp[dt_.naics.isin(covered)].sum() / dt_.emp.sum()),
                                  share_top_occ_emp_in_covered_own_rows=float(dt_.emp[dt_.naics.isin(own)].sum() / dt_.emp.sum()))
    jdump(res, out / "cov.json")


# =============================================================== archived M-bar
def mbar_part(out: Path, B: int):
    panel, w19, d, smap, elo, h, scale, meta = es_setup()
    fu = jload(FU_DIR / "results.json")
    bls = Path(L.BLS_HOURS_XLSX)
    res = dict(label="numbers to be frozen into the look-2 pre-registration (computed on the archived look-1 vintage)",
               vintage=dict(file=str(bls), sha256=hashlib.sha256(bls.read_bytes()).hexdigest(),
                            note="BLS detailed-industry productivity, release of 2026-09-24 (the file used at look 1)"),
               rule="M-bar = max |b_{t+1} - 2 b_t + b_{t-1}| over t = 2016, 2017, 2018 (leads 2015-2019 only); "
                    "the look-1 convention appends the reference zero (b_2022 = 0) to the lead sequence, which "
                    "does not enter these three second differences", cells={})
    for ex in ("rps", "eloundou"):
        for wn, wc in (("wls", "w"), ("equal", "one")):
            m, ek, rh, _ = es_model(panel, f"E_{ex}", wcol=wc)
            b = np.array([m.b[ek.index(k)] for k in range(2015, 2020)])
            sd2 = b[2:] - 2 * b[1:-1] + b[:-2]
            mb = float(np.max(np.abs(sd2)))
            look1 = fu["honest"][f"{ex}_{wn}"]["Mbar"]
            res["cells"][f"{ex}_{wn}"] = dict(leads_logpts=b.tolist(), second_diffs_2016_2018=sd2.tolist(),
                                              Mbar=mb, Mbar_pp=100 * mb, M_half=0.5 * mb, M_one=mb,
                                              M_half_pp=50 * mb, M_one_pp=100 * mb,
                                              look1_Mbar_all_leads_pp=100 * look1)
    jdump(res, out / "mbar.json")


# =============================================================== report
def f2(x, d=2):
    return "n/a" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:+.{d}f}"


def iv(a, d=2):
    return f"[{f2(a[0], d)}, {f2(a[1], d)}]"


def report(out: Path, B: int):
    T = [f"# P18b v2 inference tables ({LABEL})", "",
         "Generated by p18b_v2_inference.py; frozen outputs untouched.", ""]
    if (out / "cs.json").exists():
        cs = jload(out / "cs.json")
        T += ["## 1. Frozen cross-section", "",
              "### 1a. Exclusion flags (WCR bootstrap-t, Webb by sector, two-way CV1, test inversion on b ± 12 SE in 0.05-SE steps; "
              "the frozen 90% interval used b ± 8 SE on the same steps)", "",
              "| Dose | Level | Interval (per point) | Per SD | Large negative (< −1/SD) excluded | Large positive (> +1/SD) excluded | Below −benchmark excluded | Above +benchmark excluded |",
              "|---|---|---|---|---|---|---|---|"]
        for k, f in cs["flags"].items():
            for lev, v in f["levels"].items():
                T.append(f"| {k.upper()} | {lev[2:]}% | {iv([v['lo'], v['hi']], 3)} | {iv([v['lo_per_sd'], v['hi_per_sd']], 3)} | "
                         f"{v['large_negative_ruled_out']} | {v['large_positive_ruled_out']} | {v['negative_beyond_benchmark_ruled_out']} | "
                         f"{v['positive_beyond_benchmark_ruled_out']} |")
        T += ["", "### 1b. Placebo intervals (2015–19 minus 2010–14 growth)", "",
              "| Dose | Sample | b [90%] per point | b [90%] per SD | Gate per point (per SD) | Frozen SD (final-sample SD) |", "|---|---|---|---|---|---|"]
        for k in ("rps", "btos"):
            p = cs["placebo_intervals"][k]
            for smp, r, ps in (("final", p["final"], p["per_sd"]), ("pre-freeze", p["prefreeze"], p["prefreeze_per_sd"])):
                T.append(f"| {k.upper()} | {smp} | {f2(r['b'], 4)} {iv(r['ci90'], 4)} | {f2(ps['b'], 3)} {iv(ps['ci90'], 3)} | "
                         f"±{p['gate']:.4f} (±{p['gate_per_sd']:.3f}) | {p['sd_frozen']:.3f} ({p['sd_final']:.3f}) |")
        T += ["", f"Units: {cs['placebo_intervals']['units']}.", "",
              "### 1c. Sector leverage and leave-one-sector-out", ""]
        for k in ("rps", "btos"):
            lv = cs["sector_leverage"][k]
            top3 = sorted(lv["shares"].items(), key=lambda x: -x[1])[:3]
            lr = lv["loso_range"]
            T.append(f"- {k.upper()}: effective sectors {lv['effective_sectors']:.1f} of {len(lv['shares'])} (inverse Herfindahl of partialled-dose SS); "
                     f"top shares {', '.join(f'{s} {v:.2f}' for s, v in top3)}; LOSO slope {lr['min']:+.3f} (drop {lr['min_drop']}) to {lr['max']:+.3f} (drop {lr['max_drop']}).")
        T += ["", "| Sector dropped | RPS b [90%] | BTOS b [90%] |", "|---|---|---|"]
        for s in cs["sector_leverage"]["rps"]["loso"]:
            a, b = cs["sector_leverage"]["rps"]["loso"][s], cs["sector_leverage"]["btos"]["loso"][s]
            T.append(f"| {s} | {f2(a['b'], 3)} {iv([a['lo'], a['hi']], 3)} | {f2(b['b'], 4)} {iv([b['lo'], b['hi']], 4)} |")
        T += ["", "### 1d. Interval endpoints under alternative variance calculations", "",
              "| Dose | Variance | SE | 90% | 95% | p (b=0) | Fallback share (b=0 / all grid) |", "|---|---|---|---|---|---|---|"]
        for k in ("rps", "btos"):
            for nm, lab in (("frozen", "two-way, fallback (frozen)"), ("drop_fb", "two-way, fallback draws excluded"),
                            ("oneway_sector", "one-way sector CV1")):
                r = cs["alt_variance"][k][nm]
                T.append(f"| {k.upper()} | {lab} | {r['se']:.4f} | {iv(r['ci90'], 3)} | {iv(r['ci95'], 3)} | {r['p0']:.3f} | "
                         f"{r['fb_share_at_0']:.3f} / {r['fb_share_all']:.3f} |")
        T += ["", "### 1e. Minimum detectable slope (80% power; bootstrap critical value of |t*| under b = 0)", "",
              "| Dose | α | Critical value | MDS per point | MDS per SD | Benchmark |", "|---|---|---|---|---|---|"]
        for k in ("rps", "btos"):
            m = cs["mds"][k]
            for a, v in m["by_alpha"].items():
                T.append(f"| {k.upper()} | {a} | {v['crit_boot']:.2f} | {v['mds']:.3f} | {v['mds_per_sd']:.3f} | {m['benchmark']:.4f} |")
        T += ["", "### 1f. Partial R² (identical controls and 2019 weights)", "",
              "| Dose | Observed | Predicted at benchmark: signal/(signal+residual) | Review approximation | SD dose partialled (raw) | SD outcome partialled (raw) |",
              "|---|---|---|---|---|---|"]
        for k in ("rps", "btos"):
            p = cs["partial_r2"][k]
            T.append(f"| {k.upper()} | {p['observed']:.5f} | {p['predicted_at_benchmark']:.5f} | {p['review_approx']:.5f} | "
                     f"{p['sd_dose_partialled']:.3f} ({p['sd_dose_raw_cells']:.3f}) | {p['sd_outcome_partialled']:.3f} ({p['sd_outcome_raw_cells']:.3f}) |")
        T += ["", "RPS split-wave reliability, cells (Spearman-Brown): " + "; ".join(
            f"{nm}: weighted r {v['r_cells_w']:.3f} → {v['sb_cells_w']:.3f}, residualized r {v['r_cells_residualized']:.3f} → {v['sb_cells_residualized']:.3f}"
            for nm, v in cs["rps_split_wave_cells"].items()), ""]
    if (out / "q.json").exists():
        q = jload(out / "q.json")
        t = q["terms"]
        T += ["## 2. Quarterly BTOS panel", "",
              "| Term | Estimate (%) | SE | 90% (t50) |", "|---|---|---|---|",
              f"| b0 (current) | {f2(t['b0'], 3)} | {t['se_b0']:.3f} | {iv([t['b0_lo90'], t['b0_hi90']], 3)} |",
              f"| b1 (lag) | {f2(t['b1'], 3)} | {t['se_b1']:.3f} | {iv([t['b1_lo90'], t['b1_hi90']], 3)} |",
              f"| b0 + b1 | {f2(t['sum'], 3)} | {t['se_sum']:.3f} | {iv([t['lo90_sum'], t['hi90_sum']], 3)} |", "",
              f"Cov(b0, b1) = {t['cov_b0_b1']:.4f} (%²), correlation {t['corr_b0_b1']:+.3f}. Reproduces frozen: {t['reproduces_frozen']}.",
              f"Lead-gate SD: {q['lead_sd']['sd_used']} ({q['lead_sd']['source']}); descriptive: weighted SD of the 2023Q4→2025Q3 rise "
              f"{q['lead_sd']['descr_sd_rise_2023Q4_2025Q3_w']:.2f}, two-way-demeaned SD {q['lead_sd']['descr_sd_two_way_demeaned_D_w']:.2f}.", "",
              f"Coverage: {q['coverage']['states_with_outcome']} states with outcome × {len(q['coverage']['quarters_with_lag'])} quarters with a lag = "
              f"{q['coverage']['possible']} possible; by reason {q['coverage']['by_reason']}.", "",
              "| Quarter | " + " | ".join(k for k in q["coverage"]["by_quarter"][0] if k != "quarter") + " |",
              "|---|" + "---|" * (len(q["coverage"]["by_quarter"][0]) - 1)]
        for r in q["coverage"]["by_quarter"]:
            T.append(f"| {r['quarter']} | " + " | ".join(str(v) for k, v in r.items() if k != "quarter") + " |")
        T += ["", "States with dropped quarters: " + "; ".join(f"{s}: {v}" for s, v in q["coverage"]["states_missing_quarters"].items()) + ".",
              f"States without the outcome: {', '.join(q['coverage']['states_without_outcome']) or 'none'}.", ""]
    if (out / "rps.json").exists():
        r = jload(out / "rps.json")
        T += ["## 3. RPS vs Eloundou (151 BLS industries)", "",
              "| Pair | Pearson | Weighted Pearson | Spearman | Weighted Spearman |", "|---|---|---|---|---|"]
        for nm, lab in (("rps_vs_elo_detailed", "RPS vs Eloundou (detailed)"), ("rps_vs_elo_major", "RPS vs Eloundou (major-group)"),
                        ("elo_major_vs_elo_detailed", "Eloundou major vs detailed")):
            c = r["corr"][nm]
            T.append(f"| {lab} | {c['pearson']:.3f} | {c['pearson_w']:.3f} | {c['spearman']:.3f} | {c['spearman_w']:.3f} |")
        c = r["corr_occupation_level"]
        T.append(f"| 22 major groups: RPS h vs Eloundou major | {c['pearson']:.3f} | {c['pearson_w']:.3f} | {c['spearman']:.3f} | {c['spearman_w']:.3f} |")
        T += ["", "| RPS split | r occ (SB) | weighted r occ (SB) | r industries (SB) | weighted r industries (SB) |", "|---|---|---|---|---|"]
        for nm, v in r["rps_split_wave"].items():
            T.append(f"| {'/'.join(v['waves'][0])} vs {'/'.join(v['waves'][1])} | {v['r_occ']:.3f} ({v['sb_occ']:.3f}) | {v['r_occ_w']:.3f} ({v['sb_occ_w']:.3f}) | "
                     f"{v['r_ind']:.3f} ({v['sb_ind']:.3f}) | {v['r_ind_w']:.3f} ({v['sb_ind_w']:.3f}) |")
        p = r["projection"]
        T += ["", f"Disattenuated RPS–Eloundou Pearson (industry SB reliability): {r['disattenuated_rps_elo_pearson']:.3f}.", "",
              "| Projection of RPS savings on Eloundou exposure (2019 job weights) | Value |", "|---|---|",
              f"| Slope, pp of hours per unit Eloundou beta (HC1 SE) | {p['slope_pp_hours_per_unit_elo']:.3f} ({p['se_slope_hc1']:.3f}) |",
              f"| Fitted savings contrast across the Eloundou IQR ({p['iqr_elo_raw']:.4f}), pp of hours [90%] | {p['fitted_savings_contrast_pp']:.3f} {iv(p['fitted_savings_ci90'], 3)} |",
              f"| Ceiling, 2025 level = 0.79 × contrast (%) [90%] | {p['ceiling_2025_pct']:.3f} {iv(p['ceiling_2025_ci90'], 3)} |",
              f"| Ceiling, 2023–25 mean under a linear ramp (%) | {p['ceiling_avg_2023_25_linear_ramp_pct']:.3f} |",
              f"| Observed gap 2025 / 2023–25 mean (%) | {p['gap_2025_pct']:+.2f} / {p['gap_avg_2023_25_pct']:+.2f} |",
              f"| Ratio gap/ceiling: 2025; mean vs ramp ceiling; mean vs 2025 ceiling | {p['ratio_gap2025_to_ceiling']:.0f}; {p['ratio_gapavg_to_ceiling_ramp']:.0f}; {p['ratio_gapavg_to_ceiling2025']:.0f} |",
              f"| Former ceiling (0.79 × RPS IQR {p['rps_iqr_raw']:.2f}) | {p['old_ceiling_rps_iqr']:.3f} |", ""]
    if (out / "es.json").exists():
        es = jload(out / "es.json")
        T += ["## 4. Event-study dependence (broad NAICS sectors)", "",
              "| Exposure | Sectors | Effective (exposure SS) | Effective (head weights) | LOSO head range (%) | Sector-clustered 90% / 95% (%) | WCR p (head = 0) | σ̂ sector-year (pp) | SD of head from σ̂ shocks (pp) | ÷ industry SE | Size at nominal 10% / 5% (η + noise) |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for ex, dp in es["dependence"].items():
            lr, sb, ss = dp["loso_range"], dp["sector_boot"], dp["sector_shock"]
            s1 = ss["sims"]["1.0"]
            T.append(f"| {ex} | {dp['n_sectors']} | {dp['effective_sectors_exposure_ss']:.1f} | {dp['effective_sectors_head_weights']:.1f} | "
                     f"{lr['min']:+.2f} (drop {lr['min_drop']}) to {lr['max']:+.2f} (drop {lr['max_drop']}) | {iv(sb['ci90'])} / {iv(sb['ci95'])} | {sb['wcr_p_head0']:.3f} | "
                     f"{ss['sigma_hat_pct']:.2f} | {s1['sd_head_analytic_pct']:.2f} | {s1['ratio_to_main_se']:.2f} | {s1['reject10_eta_plus_noise']:.3f} / {s1['reject5_eta_plus_noise']:.3f} |")
        T += ["", "| Exposure | σ multiple | SD head (pp, analytic / MC) | Size 10% / 5%, η only | Size 10% / 5%, η + industry noise |", "|---|---|---|---|---|"]
        for ex, dp in es["dependence"].items():
            for mlt, s in dp["sector_shock"]["sims"].items():
                T.append(f"| {ex} | {mlt} | {s['sd_head_analytic_pct']:.2f} / {s['sd_head_mc_pct']:.2f} | {s['reject10_eta_only']:.3f} / {s['reject5_eta_only']:.3f} | "
                         f"{s['reject10_eta_plus_noise']:.3f} / {s['reject5_eta_plus_noise']:.3f} |")
        T += ["", "| Sector dropped | N | RPS head (%) | RPS 2025 | Eloundou head (%) | Eloundou 2025 |", "|---|---|---|---|---|---|"]
        for s in es["dependence"]["rps"]["loso"]:
            a, b = es["dependence"]["rps"]["loso"][s], es["dependence"]["eloundou"]["loso"][s]
            T.append(f"| {s} | {a['n_ind']} | {a['head_pct']:+.2f} | {a['y2025_pct']:+.2f} | {b['head_pct']:+.2f} | {b['y2025_pct']:+.2f} |")
        T += ["", "## 5. Event-study confounder companions (average 2023–25 and 2025; % per IQR)", "",
              "| Specification | RPS avg [90%] | RPS 2025 [90%] | Eloundou avg [90%] | Eloundou 2025 [90%] |", "|---|---|---|---|---|"]
        cr, ce = es["confounders"]["rps"], es["confounders"]["eloundou"]

        def cc(c):
            return f"{c['pct']:+.2f} {iv(c['ci90'])}"

        def tt(c):
            return f"{c['est_pct']:+.2f} {iv(c['ci90'])}"

        def fl(c):
            return f"{E.pct(c['flci90']['est']):+.2f} {iv(c['flci90']['ci'])}"
        T += [f"| Raw | {cc(cr['raw'])} | {cc(cr['raw_2025'])} | {cc(ce['raw'])} | {cc(ce['raw_2025'])} |",
              f"| Trend-adjusted, M = 0, all leads 2015–21 (look-1 follow-up) | {fl(cr['trend_M0_all_leads']['avg'])} | {fl(cr['trend_M0_all_leads']['y2025'])} | "
              f"{fl(ce['trend_M0_all_leads']['avg'])} | {fl(ce['trend_M0_all_leads']['y2025'])} |",
              f"| Trend-adjusted, M = 0, leads 2015–19 only, line through 2022 | {tt(cr['trend_prepandemic_2015_19']['through_ref_avg'])} | {tt(cr['trend_prepandemic_2015_19']['through_ref_y2025'])} | "
              f"{tt(ce['trend_prepandemic_2015_19']['through_ref_avg'])} | {tt(ce['trend_prepandemic_2015_19']['through_ref_y2025'])} |",
              f"| Trend-adjusted, 2015–19 slope only (level shift allowed) | {tt(cr['trend_prepandemic_2015_19']['slope_only_avg'])} | {tt(cr['trend_prepandemic_2015_19']['slope_only_y2025'])} | "
              f"{tt(ce['trend_prepandemic_2015_19']['slope_only_avg'])} | {tt(ce['trend_prepandemic_2015_19']['slope_only_y2025'])} |",
              f"| Telework × year | {cc(cr['telework'])} | {cc(cr['telework_2025'])} | {cc(ce['telework'])} | {cc(ce['telework_2025'])} |",
              f"| Surge (hours) × year | {cc(cr['surge_hrs'])} | {cc(cr['surge_hrs_2025'])} | {cc(ce['surge_hrs'])} | {cc(ce['surge_hrs_2025'])} |",
              f"| Surge (employment) × year | {cc(cr['surge_emp'])} | {cc(cr['surge_emp_2025'])} | {cc(ce['surge_emp'])} | {cc(ce['surge_emp_2025'])} |",
              f"| Surge (hours) + telework × year | {cc(cr['surge_hrs_telework'])} | {cc(cr['surge_hrs_telework_2025'])} | {cc(ce['surge_hrs_telework'])} | {cc(ce['surge_hrs_telework_2025'])} |", "",
              "Pre-2020 placebo endpoint (re-referenced to 2017):", "",
              "| Contrast | RPS [90%] | Eloundou [90%] |", "|---|---|---|"]
        for k, lab in (("raw_2018_vs_2017", "2018 vs 2017"), ("raw_2019_vs_2017", "2019 vs 2017"),
                       ("raw_avg_2018_19_vs_2017", "Mean 2018–19 vs 2017"), ("trend_adj_avg_2018_19", "Mean 2018–19, 2015–17 trend removed")):
            T.append(f"| {lab} | {tt(cr['placebo_pre2020'][k])} | {tt(ce['placebo_pre2020'][k])} |")
        T += ["", "Pre-pandemic slopes (% a year): " + "; ".join(
            f"{ex} through-ref {es['confounders'][ex]['trend_prepandemic_2015_19']['through_ref_avg']['slope_pct_per_year']:+.2f}, "
            f"slope-only {es['confounders'][ex]['trend_prepandemic_2015_19']['slope_only_avg']['slope_pct_per_year']:+.2f}" for ex in ("rps", "eloundou")),
              "Surge summary: " + "; ".join(f"{k}: weighted SD {v['sd_w']:.3f}, corr with Eloundou {v['corr_w_eloundou']:+.2f}, with RPS {v['corr_w_rps']:+.2f}"
                                            for k, v in es["surge_summary"].items()), ""]
    if (out / "cov.json").exists():
        c = jload(out / "cov.json")
        o, oo = c["oews_industry"], c["oews_occupation"]
        T += ["## 6. Coverage of the 151 BLS industries (2019)", "", "| Measure | Share |", "|---|---|",
              f"| Private employment, QCEW ({c['qcew_151_sum'] / 1e6:.1f}M of {c['qcew_private_total_2019'] / 1e6:.1f}M) | {100 * c['share_private_qcew']:.1f}% |",
              f"| Private employment, OEWS rows (own rows only / incl. shared aggregates) | {100 * o['share_all_emp_covered_own_rows']:.1f}% / {100 * o['share_all_emp_covered_upper']:.1f}% |",
              f"| Top-tercile Eloundou industries' employment (own rows / incl. shared aggregates) | {100 * o['share_top_emp_covered_own_rows']:.1f}% / {100 * o['share_top_emp_covered_upper']:.1f}% |",
              f"| Top-tercile Eloundou occupations' employment (own rows / incl. shared aggregates) | {100 * oo['share_top_occ_emp_in_covered_own_rows']:.1f}% / {100 * oo['share_top_occ_emp_in_covered_upper']:.1f}% |", "",
              f"Largest uncovered top-tercile industries: {'; '.join(o['top_rows_not_covered_largest'])}. QCEW codes missing: {c['codes_missing_in_qcew_4digit'] or 'none'}.", ""]
    if (out / "mbar.json").exists():
        mb = jload(out / "mbar.json")
        T += ["## 7. Archived M̄ (2015–19 leads; frozen for the look-2 pre-registration)", "",
              f"Rule: {mb['rule']}. Vintage: {Path(mb['vintage']['file']).name}, sha256 {mb['vintage']['sha256'][:16]}….", "",
              "| Exposure, weights | Second differences 2016/17/18 (pp) | M̄ (pp/yr²) | M at 0.5 × M̄ | M at 1 × M̄ | Look-1 M̄, all leads (pp) |", "|---|---|---|---|---|---|"]
        for k, v in mb["cells"].items():
            T.append(f"| {k} | {', '.join(f'{100 * x:+.3f}' for x in v['second_diffs_2016_2018'])} | {v['Mbar_pp']:.3f} | {v['M_half_pp']:.3f} | {v['M_one_pp']:.3f} | {v['look1_Mbar_all_leads_pp']:.3f} |")
        T.append("")
    (out / "tables.md").write_text("\n".join(T) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=["cs", "q", "rps", "es", "cov", "mbar", "report"])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=9999)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    dict(cs=cs_part, q=q_part, rps=rps_part, es=es_part, cov=cov_part, mbar=mbar_part, report=report)[a.part](a.out, a.boot)


if __name__ == "__main__":
    main()
