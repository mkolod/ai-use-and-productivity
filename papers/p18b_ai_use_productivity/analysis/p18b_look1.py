"""P18b look 1 (plan v1.6, frozen at commit 4c491d9; marker 8210435). Applies the plan to the real
2009-2025 data. No rule here is chosen after any 2023+ value was seen: the runner was written and
tested on the 2010-19 placebo data before its first look-1 run.

Modes
  placebo_check  pre-freeze placebo on the 2009-22 mask through this runner's estimator path and
                 through p18b_sim.real_placebos(); must reproduce +0.224 (RPS) and +0.0703 (BTOS).
  look1          everything below; writes results.json, sanity.json, tables.md and DONE.

Contents (plan section): combined annual panel, RPS headline and BTOS, Holm at 2% within the look,
nominal-90% magnitude intervals from the sector WCR bootstrap (Webb weights once per sector,
two-way CV1 studentization, B = 9,999, test inversion on 321 points over b +- 8 SE plus 0) (4, 8);
upper flags (8); users-only and all-cells-without-producer-dummies companions (4); industry-mean
vs within split and the within-industry gradient on cells >= 80% covered (4); both placebos on the
final sample, the dual-sample rule and the label truth table (8); the trend-adjusted gradient
b - b(placebo) with M in {0, 0.13, 0.26} and the primary-placebo bootstrap covariance (8); the
national scenario with the recomputed matched and hours-weighted means and the reliability grid
(3, 7); the survey-redraw interval sensitivity (3); explanatory power (7); Module B national
per hour / per job / hours per job with the BLS hours file and the reconciliation steps 1-2 (6, 7);
the quarterly BTOS panel (5) where its outcome data are held; every look-1 sanity check (9).

Operational choices fixed before the first look-1 run (not in the plan's text):
  * EmpShock = 100 x ln(emp2021 / emp2019), QCEW, cell level (plan section 13: log change 2019-21).
  * "2010-19 fits" for the controls check: the placebo outcome (2015-19 minus 2010-14 mean growth)
    on the final sample with the same regressors, EmpShock replaced by its historical analogue
    100 x ln(emp2014 / emp2012) (the two years ending where the placebo's post window starts).
  * Gates and per-SD units use the frozen SDs 0.443 (RPS) and 5.884 (BTOS); the final-sample SDs
    are printed beside them.
  * Module B: US row of SAGDP9 (real value added) over BLS hours and BLS employment for lines
    whose NAICS codes are all published by BLS (44-45 = the BLS 3-digit retail codes); intercept,
    2019 QCEW employment weights, sector-clustered WCR (one-way).
Run from the repo root:
  PYTHONPATH=src python papers/p18b_ai_use_productivity/analysis/p18b_look1.py look1 --out <dir>
"""
from __future__ import annotations

import argparse
import datetime as dt_
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.analysis import p18b_load as L
from ailabor.analysis import p18b_sim as S

SEED, SEED2 = 20261207, 20261208
SD_RPS, SD_BTOS = 0.443, 5.884                 # frozen look-1 standardization (plan 3, 8)
GATE_RPS = 0.263                               # look-1 benchmark and RPS placebo gate
GATE_BTOS = GATE_RPS * SD_RPS / SD_BTOS        # 0.0198
ALPHA = 0.02                                   # look-1 direction level, Holm over two doses
HRS_MEAN_DESIGN = 1.54
P18 = 1.4
M_GRID = (0.0, 0.13, 0.26)
RHO_GRID = (1.0, 0.75, 0.5)
LAST = 2025
AI = [f"ai_{v}" for v in L.AI_PRODUCING.values()]
REPO = L.io.ROOT
LOG = print


def now():
    return dt_.datetime.now(dt_.timezone.utc).isoformat(timespec="seconds")


def jdump(obj, path):
    Path(path).write_text(json.dumps(obj, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))


# ------------------------------------------- designs -------------------------------------------

class Design:
    def __init__(self, cs: pd.DataFrame, extra_cols: list[str], line_fe: bool = False,
                 national: bool = False):
        self.cs = cs.reset_index(drop=True)
        self.w = self.cs.emp2019.to_numpy(float)
        n = len(self.cs)
        self.sidx = np.zeros(n, int) if national else pd.factorize(self.cs.state)[0]
        self.secidx = pd.factorize(self.cs.sector)[0]
        extra = [self.cs[extra_cols].to_numpy(float)] if extra_cols else []
        if line_fe:
            extra.append(pd.get_dummies(self.cs.line, drop_first=True).to_numpy(float))
        X = np.column_stack(extra) if extra else None
        self.Mp = S.Partialler(self.sidx, self.w, X)
        ids = {"S": self.secidx} if national else {
            "S": self.secidx, "R": self.sidx,
            "SR": pd.factorize(self.cs.sector + "_" + self.cs.state)[0]}
        self.cl = S.Clusters(ids, n, self.Mp.K + 1)

    def V(self, Wsec: dict):
        """n x B multipliers: one Webb draw per sector (shared across states), common to all
        designs through the sector-keyed table Wsec."""
        return np.stack([Wsec[s] for s in self.cs.sector])


def sector_draws(seed: int, sectors, B: int):
    rng = np.random.default_rng(seed)
    return {s: S.webb(rng, B) for s in sorted(sectors)}


def wcr(des: Design, y, d, V):
    yt, dt = des.Mp(np.asarray(y, float)), des.Mp(np.asarray(d, float))
    r = S._wcr(des.Mp, des.cl, yt, dt, V)
    r["partial_r2"] = float((dt @ yt) ** 2 / ((dt @ dt) * (yt @ yt)))
    r["n"] = int(len(yt))
    return {k: (float(v) if isinstance(v, (np.floating, float, np.bool_, bool, int, np.integer)) and not isinstance(v, bool) else v)
            for k, v in r.items()}


def wcr_dstar(des: Design, y, d, V, MDs):
    """S._wcr with the dose redrawn per replication (plan 4 step 2, D* from one common draw h*):
    y*(b0) = M(y o v) - b0 [M(d o v) - M D*], regressed on the observed dose. MDs: partialled,
    transformed D* (n x B). With MDs = M d in every column it equals S._wcr exactly."""
    Mp, cl = des.Mp, des.cl
    yt, dt = Mp(np.asarray(y, float)), Mp(np.asarray(d, float))
    Sdd = dt @ dt
    b = (dt @ yt) / Sdd
    u = yt - b * dt
    se = np.sqrt(S._combine(S._var_coefs(cl, dt, u)) / Sdd ** 2)
    a_v = (dt * yt) @ V / Sdd
    P = Mp.tilde(yt[:, None] * V) - a_v[None, :] * dt[:, None]
    Md = Mp.tilde(dt[:, None] * V) - MDs
    c1 = dt @ Md / Sdd
    Q = Md - c1[None, :] * dt[:, None]
    vc = S._var_coefs(cl, dt, P, Q)
    grid = np.unique(np.concatenate([b + se * np.linspace(-8, 8, 321), [0.0]]))
    num = a_v[:, None] - grid[None, :] * (c1[:, None] + 1.0)
    vstar = S._combine(vc, grid) / Sdd ** 2
    tstar = num / np.sqrt(np.where(vstar > 0, vstar, np.nan))
    pv = np.nanmean(np.abs(tstar) >= np.abs((b - grid) / se)[None, :], axis=0)
    acc = grid[pv > 0.10]
    lo, hi = (acc.min(), acc.max()) if acc.size else (np.nan, np.nan)
    return dict(b=float(b), se=float(se), p0=float(pv[grid == 0.0][0]), lo=float(lo), hi=float(hi),
                lo_edge=bool(acc.size and lo <= grid[0]), hi_edge=bool(acc.size and hi >= grid[-1]))


def direction(rej, b):
    return ("Positive" if b > 0 else "Negative") if rej else "Undetermined"


def flags(r, sd, bench):
    return dict(per_sd=dict(b=r["b"] * sd, lo=r["lo"] * sd, hi=r["hi"] * sd),
                large_positive_ruled_out=bool(r["hi"] * sd < 1.0),
                large_negative_ruled_out=bool(r["lo"] * sd > -1.0),
                positive_beyond_savings_ruled_out=bool(r["hi"] < bench),
                negative_beyond_savings_ruled_out=bool(r["lo"] > -bench),
                pass_through_multiple_upper=float(r["hi"] / GATE_RPS) if bench == GATE_RPS else None)


def module_label(dir_rps, dir_btos, pass_rps, pass_btos):
    """Plan 8 label rules / truth table. pass_*: every governing placebo version passes."""
    dirs = {"rps": dir_rps, "btos": dir_btos}
    pos = [k for k, v in dirs.items() if v == "Positive"]
    neg = [k for k, v in dirs.items() if v == "Negative"]
    if pos and neg:
        return "No module label (a Negative with a Positive)"
    if neg:
        return "Negative printed, no module label"
    if not pos:
        return "Undetermined"
    ok = all({"rps": pass_rps, "btos": pass_btos}[k] for k in pos)
    return "Supportive association" if ok else "Positive, pre-trend concern"


# --------------------------------------------- data --------------------------------------------

def growth(c, years):
    return {y: (c[f"lp{y}"] - c[f"lp{y - 1}"]).to_numpy(float) for y in years}


def final_setup():
    S.STAFFING["mode"] = "state"
    c, cov, geo = S.combined_setup(cells_kw=dict(first_year=2009, last_year=LAST, mask_last=LAST))
    g = growth(c, range(2010, LAST + 1))
    c["dg"] = np.mean([g[y] for y in (2023, 2024, 2025)], axis=0) - \
        np.mean([g[y] for y in range(2014, 2020)], axis=0)
    c["ypl"] = (sum(g[y] for y in range(2015, 2020)) - sum(g[y] for y in range(2010, 2015))) / 5
    c["empshock"] = 100 * (np.log(c.emp2021) - np.log(c.emp2019))
    c["empshock_hist"] = 100 * (np.log(c.emp2014) - np.log(c.emp2012))
    return c, cov, geo


def placebo_point(c, dcol, extra):
    des = Design(c, extra)
    yt, dt = des.Mp(c.ypl.to_numpy(float)), des.Mp(c[dcol].to_numpy(float))
    return float(dt @ yt / (dt @ dt))


def placebo_check(out: Path):
    """Pre-freeze placebo (2009-22 mask, simulation specification: state FE + producer dummies,
    no EmpShock) through this runner, and through p18b_sim.real_placebos()."""
    S.STAFFING["mode"] = "state"
    c, cov, geo = S.combined_setup()
    g = growth(c, range(2010, 2020))
    c["ypl"] = (sum(g[y] for y in range(2015, 2020)) - sum(g[y] for y in range(2010, 2015))) / 5
    mine = dict(rps=placebo_point(c, "D1", AI), btos=placebo_point(c, "B", AI),
                rps_look2_proxy=placebo_point(c, "D2", AI), cells=len(c))
    sim = S.real_placebos()
    res = dict(runner=mine, sim_real_placebos={k: sim[k] for k in ("placebo_D1", "placebo_B", "placebo_D2")},
               recorded=dict(rps=0.224, btos=0.0703, rps_look2_proxy=0.180),
               reproduced=bool(round(mine["rps"], 3) == 0.224 and round(mine["btos"], 4) == 0.0703
                               and round(mine["rps_look2_proxy"], 3) == 0.180
                               and abs(mine["rps"] - sim["placebo_D1"]) < 1e-12
                               and abs(mine["btos"] - sim["placebo_B"]) < 1e-12))
    # the D*-redraw routine equals S._wcr when D* = D (small B, pre-freeze data)
    des = Design(c, AI)
    Wsec = sector_draws(SEED, c.sector.unique(), 199)
    V = des.V(Wsec)
    dt = des.Mp(c.D1.to_numpy(float))
    a = wcr(des, c.ypl, c.D1, V)
    b = wcr_dstar(des, c.ypl, c.D1, V, np.repeat(dt[:, None], V.shape[1], axis=1))
    res["wcr_dstar_equals_wcr"] = bool(all(abs(a[k] - b[k]) < 1e-9 for k in ("b", "se", "p0", "lo", "hi")))
    res["pre_freeze_placebo_wcr_B199"] = {k: a[k] for k in ("b", "se", "p0", "lo", "hi")}
    jdump(res, out / "placebo_check.json")
    LOG(json.dumps(res, default=str))
    return res


# ------------------------------------------- pieces --------------------------------------------

def hours_per_job_lines():
    """BLS 2019 hours per job by BEA line (prefreeze_hours.py logic: nearest published parent)."""
    b = L.bls_industry(("Hours worked", "Employment"))
    b = b[b.year == 2019].pivot_table(index="naics", columns="measure", values="value", aggfunc="first")
    rows = {}
    for line, (sec, codes) in L.LINES.items():
        h = e = 0.0
        for code in codes:
            cand = [code] if code in b.index else []
            if not cand and "-" in code:
                lo, hi = code.split("-")
                cand = [x for x in b.index if len(x) == 3 and lo <= x[:2] <= hi]
            kk = code
            while not cand and len(kk) > 2:
                kk = kk[:-1]
                cand = [kk] if kk in b.index else []
            for x in cand:
                if np.isfinite(b.loc[x, "Hours worked"]) and np.isfinite(b.loc[x, "Employment"]):
                    h += b.loc[x, "Hours worked"]
                    e += b.loc[x, "Employment"]
        rows[line] = h / e if e else np.nan
    return pd.Series(rows)


def means(c):
    w = c.emp2019.to_numpy(float)
    hpj = c.line.map(hours_per_job_lines()).astype(float)
    miss = hpj.isna().to_numpy()
    hpj[miss] = np.average(hpj[~miss], weights=w[~miss])
    hw = w * hpj.to_numpy(float)
    return dict(D_matched=float(np.average(c.D1, weights=w)), D_hrs=float(np.average(c.D1, weights=hw)),
                D_hrs_design=HRS_MEAN_DESIGN, emp_share_without_bls_hours=float(w[miss].sum() / w.sum()),
                dG_matched=float(np.average(c.dg, weights=w)))


def rho_res(des: Design, c, geo, corr: float, R: int = 2000, seed: int = SEED + 31):
    """Residualized reliability (plan 3): 1 - mean_draws SS(M nu) / SS(M D), nu = A (h* - h)."""
    rng = np.random.default_rng(seed)
    h, se = geo["h1"].h.to_numpy(), geo["h1"].se.to_numpy()
    A = geo["Acell"]
    md = des.Mp(c.D1.to_numpy(float))
    ss = []
    for _ in range(R // 200):
        z = np.sqrt(1 - corr) * rng.standard_normal((len(h), 200)) + \
            np.sqrt(corr) * rng.standard_normal((1, 200))
        nu = A @ (se[:, None] * z)
        mn = des.Mp(nu)
        ss.append((mn ** 2).sum(axis=0))
    return float(1 - np.mean(np.concatenate(ss)) / (md @ md))


def hstar_MD(des: Design, geo, corr: float, B: int, seed: int):
    rng = np.random.default_rng(seed)
    h, se = geo["h1"].h.to_numpy(), geo["h1"].se.to_numpy()
    z = np.sqrt(1 - corr) * rng.standard_normal((len(h), B)) + np.sqrt(corr) * rng.standard_normal((1, B))
    Ds = geo["Acell"] @ (h[:, None] + se[:, None] * z)
    return des.Mp(Ds)


def wls_coefs(c, ycol, regs):
    """WLS with state dummies; coefficients and two-way (sector, state) CV1 SEs for `regs`."""
    w = c.emp2019.to_numpy(float)
    sw = np.sqrt(w)
    Xs = pd.get_dummies(c.state).to_numpy(float)
    X = np.column_stack([c[regs].to_numpy(float), Xs]) * sw[:, None]
    y = c[ycol].to_numpy(float) * sw
    XtXi = np.linalg.pinv(X.T @ X)
    beta = XtXi @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    V = 0
    groups = {"S": pd.factorize(c.sector)[0], "R": pd.factorize(c.state)[0],
              "SR": pd.factorize(c.sector + "_" + c.state)[0]}
    parts = {}
    for nm, g in groups.items():
        G = g.max() + 1
        sc = np.zeros((G, k))
        np.add.at(sc, g, X * e[:, None])
        parts[nm] = G / (G - 1) * (n - 1) / (n - k) * XtXi @ (sc.T @ sc) @ XtXi
    V = parts["S"] + parts["R"] - parts["SR"]
    d = np.diag(V)[:len(regs)]
    dfb = np.maximum(np.diag(parts["S"]), np.diag(parts["R"]))[:len(regs)]
    dsr = np.diag(parts["SR"])[:len(regs)]     # last resort: cell-level CV1 when both are <= 0
    se = np.sqrt(np.where(d > 0, d, np.where(dfb > 0, dfb, np.abs(dsr))))
    return {r: dict(coef=float(beta[i]), se=float(se[i])) for i, r in enumerate(regs)}


def loo_rmse(c, ycol, dcol, extra, group):
    """Leave-one-group-out RMSE with and without the dose (2019-employment weights). A held-out
    state's fixed effect is its own weighted mean residual (only within-state variation is
    predicted)."""
    w = c.emp2019.to_numpy(float)
    y = c[ycol].to_numpy(float)
    st = pd.factorize(c.state)[0]
    Sd = np.eye(st.max() + 1)[st]
    E = c[extra].to_numpy(float)
    gid = pd.factorize(c[group])[0]
    out = {}
    for name, X0 in (("without", np.column_stack([E])), ("with", np.column_stack([E, c[dcol].to_numpy(float)]))):
        sse = 0.0
        for g in range(gid.max() + 1):
            tr, te = gid != g, gid == g
            X = np.column_stack([X0, Sd])
            keep = X[tr].any(axis=0)
            Xt = X[:, keep]
            sw = np.sqrt(w[tr])
            beta = np.linalg.lstsq(Xt[tr] * sw[:, None], y[tr] * sw, rcond=None)[0]
            k0 = X0.shape[1]
            bfull = np.zeros(X.shape[1])
            bfull[keep] = beta            # regressors absent from training (held-out producer) = 0
            bx = bfull[:k0]
            r = y[te] - X0[te] @ bx
            # state effects: from training where the state is present, else the test mean
            fe_full = bfull[k0:]
            have = keep[k0:][st[te]]
            fe = fe_full[st[te]]
            if (~have).any():
                rs = pd.Series(r * w[te]).groupby(st[te]).transform("sum") / \
                    pd.Series(w[te]).groupby(st[te]).transform("sum")
                fe = np.where(have, fe, rs.to_numpy())
            sse += float(np.sum(w[te] * (r - fe) ** 2))
        out[name] = float(np.sqrt(sse / w.sum()))
    out["reduction"] = float(1 - out["with"] / out["without"])
    out["below_1pct_threshold"] = bool(out["reduction"] < 0.01)
    return out


def module_b(c, Wsec):
    """National industries: per hour, per job, hours per job (plan 6) and reconciliation 1-2."""
    b = L.bls_industry(("Hours worked", "Employment"))
    piv = b.pivot_table(index=["naics", "year"], columns="measure", values="value", aggfunc="first")
    allc = set(b.naics)
    us = L.sagdp_real_us().set_index(["line", "year"]).gdp
    rows = []
    for line, (sec, codes) in L.LINES.items():
        if line not in set(c.line):
            continue
        cc = []
        for code in codes:
            if code in allc:
                cc.append(code)
            elif code == "44-45":
                cc += [x for x in allc if len(x) == 3 and x[:2] in ("44", "45")]
            else:
                cc = None
                break
        if not cc:
            continue
        H = piv.loc[cc, "Hours worked"].groupby(level="year").sum(min_count=len(cc))
        N = piv.loc[cc, "Employment"].groupby(level="year").sum(min_count=len(cc))
        yrs = range(2013, LAST + 1)
        try:
            Y = np.array([us.loc[(line, y)] for y in yrs], float)
            Hv = np.array([H.loc[y] for y in yrs], float)
            Nv = np.array([N.loc[y] for y in yrs], float)
        except KeyError:
            continue
        if not (np.isfinite(Y).all() and np.isfinite(Hv).all() and np.isfinite(Nv).all()):
            continue
        lg = {"YH": 100 * np.log(Y / Hv), "YN": 100 * np.log(Y / Nv), "HN": 100 * np.log(Hv / Nv)}
        rec = dict(line=line, sector=sec, codes=" ".join(sorted(cc)))
        for k, v in lg.items():
            gr = dict(zip(list(yrs)[1:], np.diff(v)))
            rec[f"dg_{k}"] = np.mean([gr[y] for y in (2023, 2024, 2025)]) - np.mean([gr[y] for y in range(2014, 2020)])
        sub = c[c.line == line]
        rec["D"] = float(np.average(sub.D1, weights=sub.emp2019))
        rec["emp2019"] = float(sub.emp2019.sum())
        rec["hours2019_bls"] = float(H.loc[2019])
        rows.append(rec)
    t = pd.DataFrame(rows)
    t["state"] = "US"
    des = Design(t, [], national=True)
    V = des.V(Wsec)
    res = {k: wcr(des, t[f"dg_{k}"], t.D, V) for k in ("YH", "YN", "HN")}
    res["identity_check_b_YH_minus_(YN-HN)"] = res["YH"]["b"] - (res["YN"]["b"] - res["HN"]["b"])
    res["lines"] = int(len(t))
    res["emp_share_of_matched"] = float(t.emp2019.sum() / c.emp2019.sum())
    res["line_table"] = t.drop(columns="state").round(6).to_dict("records")
    # reconciliation steps 1-2 (plan 7)
    step1 = float(np.average(c.dg, weights=c.emp2019))
    step2 = float(np.average(t.dg_HN, weights=t.hours2019_bls))
    res["reconciliation"] = dict(step1_matched_per_job_acceleration=step1,
                                 step2_hours_per_job_acceleration=step2,
                                 matched_per_hour=step1 - step2,
                                 p18_shift=P18, residual_after_steps_1_2=P18 - (step1 - step2),
                                 note="steps 3-5 (coverage, baseline/dating, aggregation) are left "
                                      "to the write-up; lines without BLS hours carry the matched "
                                      "average (hours-weighted mean over covered lines)")
    return res


def quarterly(out: Path):
    """Plan 5. Runs only if the state outcome panel covers 2023Q4-2025Q3; the synthetic dCDH
    check (dose data only) always runs."""
    res = {}
    sub = out / "dcdh_synthetic_check"
    sub.mkdir(exist_ok=True)
    r = subprocess.run([sys.executable, str(REPO / "papers/p18b_ai_use_productivity/analysis/p18b_prefreeze_checks2.py"),
                        str(sub)], cwd=REPO, capture_output=True, text=True)
    try:
        chk = json.loads((sub / "prefreeze_checks2.json").read_text())["dcdh_2024Q3_h0"]
        th = chk["recovered_theta_held_path"]
        res["dcdh_synthetic_held_path_theta"] = th
        res["dcdh_rule_pass"] = bool(abs(th - 1.0) <= 0.01)
        res["dcdh_support"] = dict(switchers=chk["n_switchers"], controls=chk["n_controls"])
    except Exception as e:      # noqa: BLE001
        res["dcdh_error"] = f"{type(e).__name__}: {e}; stderr tail: {r.stderr[-500:]}"
    p = L.quarterly_state_panel()
    have = sorted(set(zip(p.year, p.quarter)))
    need = [(y, q) for y in (2023, 2024, 2025) for q in (1, 2, 3, 4) if (2023, 4) <= (y, q) <= (2025, 3)]
    missing = [f"{y}Q{q}" for y, q in need if (y, q) not in have]
    res["outcome_quarters_missing"] = missing
    if missing:
        res["status"] = ("NOT RUN: the quarterly state outcome needs CES state employment and hours "
                         "for 2023Q4-2025Q3; only 2014-2019 CES files are held (no download without "
                         "the author's OK). TWFE label, lead gate and dCDH outcome estimate pending.")
        return res
    res["status"] = "outcome data present; estimation not implemented in this runner"
    return res


# --------------------------------------------- main --------------------------------------------

def look1(out: Path, B: int):
    t0 = time.time()
    R, SAN = {"meta": dict(started_utc=now(), B=B, seed=SEED, plan="v1.6",
                           freeze_marker=L.FREEZE_MARKER.read_text().split())}, {}
    c, cov, geo = final_setup()
    nan_dose = c[["D1", "B"]].isna().any(axis=1).to_numpy()
    emp_with_dose = float(c.emp2019[~nan_dose].sum() / c.emp2019.sum())
    if nan_dose.any():
        c = c[~nan_dose].reset_index(drop=True)
    R["sample"] = dict(cov, cells=len(c), cells_dropped_no_dose=int(nan_dose.sum()),
                       sd_D1_lines_final=S.national_sd(c, "D1"), sd_B_lines_final=S.national_sd(c, "B"),
                       sd_D1_frozen=SD_RPS, sd_B_frozen=SD_BTOS)
    Wsec = sector_draws(SEED, c.sector.unique(), B)
    prim = Design(c, ["empshock"] + AI)
    Vp = prim.V(Wsec)
    LOG(f"[{now()}] setup done, {len(c)} cells, {time.time() - t0:.0f}s")

    # headline: RPS and BTOS, Holm at 2%
    rr, rb = wcr(prim, c.dg, c.D1, Vp), wcr(prim, c.dg, c.B, Vp)
    hr, hb = S.holm(rr["p0"], rb["p0"], ALPHA)
    R["primary"] = dict(
        rps=dict(rr, direction=direction(hr, rr["b"]), **flags(rr, SD_RPS, GATE_RPS)),
        btos=dict(rb, direction=direction(hb, rb["b"]), **flags(rb, SD_BTOS, GATE_BTOS)),
        holm_alpha=ALPHA)
    LOG(f"[{now()}] primary done {time.time() - t0:.0f}s")

    # companions
    comp = {}
    users = c[~c.line.isin(list(L.AI_PRODUCING))]
    du = Design(users, ["empshock"])
    for nm, col in (("rps", "D1"), ("btos", "B")):
        comp[f"users_only_{nm}"] = wcr(du, users.dg, users[col], du.V(Wsec))
    dn = Design(c, ["empshock"])
    for nm, col in (("rps", "D1"), ("btos", "B")):
        comp[f"all_cells_no_producer_dummies_{nm}"] = wcr(dn, c.dg, c[col], Vp)
    lm = c.groupby("line").apply(lambda d: np.average(d.D1, weights=d.emp2019), include_groups=False)
    c["D1_line"] = c.line.map(lm).astype(float)
    c["D1_dev"] = c.D1 - c.D1_line
    db = Design(c, ["empshock"] + AI + ["D1_dev"])
    comp["split_industry_mean_rps"] = wcr(db, c.dg, c.D1_line, Vp)
    dw = Design(c, ["empshock"] + AI + ["D1_line"])
    comp["split_within_rps"] = wcr(dw, c.dg, c.D1_dev, Vp)
    cw = c[c.covered >= L.COVER_MIN].reset_index(drop=True)
    dwl = Design(cw, ["empshock"], line_fe=True)
    Vw = dwl.V(Wsec)
    comp["within_industry_rps_cov80"] = wcr(dwl, cw.dg, cw.D1, Vw)
    comp["within_industry_placebo_final_cov80"] = wcr(dwl, cw.ypl, cw.D1, Vw)
    comp["within_industry_placebo_prefreeze_recorded"] = -3.96
    comp["within_cells"] = int(len(cw))
    comp["within_emp_share"] = float(cw.emp2019.sum() / c.emp2019.sum())
    R["companions"] = comp
    LOG(f"[{now()}] companions done {time.time() - t0:.0f}s")

    # placebos: pre-freeze (recorded and recomputed) and final-sample, dual-sample rule
    pc = placebo_check(out)
    pl_r, pl_b = wcr(prim, c.ypl, c.D1, Vp), wcr(prim, c.ypl, c.B, Vp)
    pre_r, pre_b = pc["runner"]["rps"], pc["runner"]["btos"]
    pass_r = dict(prefreeze=bool(abs(pre_r) <= GATE_RPS), final=bool(abs(pl_r["b"]) <= GATE_RPS))
    pass_b = dict(prefreeze=bool(abs(pre_b) <= GATE_BTOS), final=bool(abs(pl_b["b"]) <= GATE_BTOS))
    R["placebos"] = dict(gate_rps=GATE_RPS, gate_btos=GATE_BTOS,
                         gate_btos_formula_final_sds=GATE_RPS * R["sample"]["sd_D1_lines_final"] / R["sample"]["sd_B_lines_final"],
                         rps=dict(prefreeze=pre_r, final=pl_r, pass_=pass_r, both_pass=all(pass_r.values())),
                         btos=dict(prefreeze=pre_b, final=pl_b, pass_=pass_b, both_pass=all(pass_b.values())))
    dr, dbt = R["primary"]["rps"]["direction"], R["primary"]["btos"]["direction"]
    col = {(True, True): "Both gates pass", (False, True): "RPS fails, BTOS passes",
           (True, False): "RPS passes, BTOS fails", (False, False): "Both fail"}[
        (all(pass_r.values()), all(pass_b.values()))]
    R["labels"] = dict(rps=dr, btos=dbt, truth_table_column=col,
                       module=module_label(dr, dbt, all(pass_r.values()), all(pass_b.values())),
                       wcr_size_rule="passed under state staffing (freeze record): labels not withheld")
    LOG(f"[{now()}] placebos done {time.time() - t0:.0f}s")

    # trend-adjusted gradient and primary-placebo bootstrap covariance
    ta = {}
    for nm, col_ in (("rps", "D1"), ("btos", "B")):
        r = wcr(prim, c.dg - c.ypl, c[col_], Vp)
        r["M_intervals"] = {str(m): [r["lo"] - m, r["hi"] + m] for m in M_GRID}
        dt = prim.Mp(c[col_].to_numpy(float))
        Sdd = dt @ dt
        draws = []
        for ycol in ("dg", "ypl"):
            yt = prim.Mp(c[ycol].to_numpy(float))
            u = yt - (dt @ yt) / Sdd * dt
            draws.append((dt * u) @ Vp / Sdd)
        r["boot_cov_primary_placebo"] = float(np.cov(draws[0], draws[1])[0, 1])
        r["boot_corr_primary_placebo"] = float(np.corrcoef(draws[0], draws[1])[0, 1])
        ta[nm] = r
    R["trend_adjusted"] = ta
    LOG(f"[{now()}] trend-adjusted done {time.time() - t0:.0f}s")

    # reliability and survey-redraw sensitivity
    rel = {str(k): rho_res(prim, c, geo, k) for k in (0.0, 0.5, 1.0)}
    hs = {}
    for k in (0.0, 0.5, 1.0):
        hs[str(k)] = wcr_dstar(prim, c.dg, c.D1, Vp, hstar_MD(prim, geo, k, B, SEED + 41))
    R["reliability"] = dict(rho_res=rel, rho_res_primary=rel["0.0"],
                            unidentified=bool(rel["0.0"] <= 0), grid=list(RHO_GRID))
    R["hstar_redraw_intervals_rps"] = hs
    LOG(f"[{now()}] reliability done {time.time() - t0:.0f}s")

    # national scenario
    mn = means(c)
    rho_list = list(RHO_GRID) + ([rel["0.0"]] if rel["0.0"] > 0 else [])
    scen = {"means": mn}
    for bn, rb_ in (("raw", rr), ("trend_adjusted", ta["rps"])):
        rows = {}
        for pair, Dbar, dG in (("matched", mn["D_matched"], mn["dG_matched"]), ("hrs_1.4", mn["D_hrs"], P18)):
            if dG <= 0:
                rows[pair] = dict(heading="share not defined: observed matched acceleration <= 0",
                                  contribution=rb_["b"] * Dbar, contribution_lo=rb_["lo"] * Dbar,
                                  contribution_hi=rb_["hi"] * Dbar, observed_matched_acceleration=dG)
                continue
            cell = {"Dbar": Dbar, "dG": dG}
            for rho in rho_list:
                cell[f"rho={rho:.4g}"] = dict(share=rb_["b"] / rho * Dbar / dG, upper=rb_["hi"] / rho * Dbar / dG)
            up1 = rb_["hi"] * Dbar / dG
            cell["reading_label_rho1"] = ("the dose-proportional channel can't explain most of the shift" if up1 < 0.5
                                          else "can't explain all of it" if up1 <= 1.0 else "no informative limit")
            cell["confounding_shifts"] = {f"{s:+.2f}": (rb_["b"] + s) * Dbar / dG for s in (-0.26, -0.13, 0.13, 0.26)}
            cell["shift_to_zero_share"] = -rb_["b"]
            rows[pair] = cell
        scen[bn] = rows
    R["national_scenario"] = scen

    # explanatory power
    R["explanatory_power"] = dict(
        partial_r2_rps=rr["partial_r2"], partial_r2_btos=rb["partial_r2"],
        loo_sector_rps=loo_rmse(c, "dg", "D1", ["empshock"] + AI, "sector"),
        loo_state_rps=loo_rmse(c, "dg", "D1", ["empshock"] + AI, "state"))
    LOG(f"[{now()}] scenario + explanatory power done {time.time() - t0:.0f}s")

    # Module B
    try:
        R["module_b"] = module_b(c, Wsec)
    except Exception as e:      # noqa: BLE001
        R["module_b"] = dict(error=f"{type(e).__name__}: {e}")
    LOG(f"[{now()}] module B done {time.time() - t0:.0f}s")

    # quarterly
    R["quarterly"] = quarterly(out)
    LOG(f"[{now()}] quarterly done {time.time() - t0:.0f}s")

    # ------------------------------------------ sanity ------------------------------------------
    S.STAFFING["mode"] = "state"
    c0, cov0, _ = S.combined_setup()
    st_tot = pd.DataFrame({"design": c0.groupby("state").emp2019.sum(), "final": c.groupby("state").emp2019.sum()})
    se_tot = pd.DataFrame({"design": c0.groupby("sector").emp2019.sum(), "final": c.groupby("sector").emp2019.sum()})
    SAN["cell_count_and_weights"] = dict(
        cells=len(c), design_cells=2508, design_cells_recomputed=len(c0),
        emp_share_lost=cov["emp2019_share_lost"],
        pass_=bool(abs(len(c) / 2508 - 1) <= 0.05 and cov["emp2019_share_lost"] <= 0.03),
        state_totals=st_tot.fillna(0).to_dict("index"), sector_totals=se_tot.fillna(0).to_dict("index"))
    SAN["matched_aggregate_acceleration"] = dict(value=mn["dG_matched"], band=[0.4, 2.4],
                                                 pass_=bool(0.4 <= mn["dG_matched"] <= 2.4))
    cov80 = float(c0.emp2019[c0.covered >= L.COVER_MIN].sum() / c0.emp2019.sum())
    cov80f = float(c.emp2019[c.covered >= L.COVER_MIN].sum() / c.emp2019.sum())
    SAN["dose_coverage"] = dict(emp_share_with_dose=emp_with_dose, emp_share_cov80=cov80f,
                                emp_share_cov80_design_sample=cov80,
                                pass_=bool(emp_with_dose == 1.0 and cov80f >= 0.95))
    log = [json.loads(x) for x in L.BLIND_LOG.read_text().splitlines()] if L.BLIND_LOG.exists() else []
    mts = L.FREEZE_MARKER.read_text().split()[1]
    bad = [e for e in log if (e["max_year_returned"] or 0) > 2022 and (not e["marker_present"] or e["utc"] < mts.replace("Z", "+00:00"))]
    SAN["blind_loading"] = dict(log_entries=len(log), entries_after_2022=sum((e["max_year_returned"] or 0) > 2022 for e in log),
                                violations=bad, marker_utc=mts,
                                note="loads before marker commit 8210435 were not logged; the loader dropped rows after 2022 by construction (tests)",
                                pass_=not bad)
    ests = [rr, rb, pl_r, pl_b, ta["rps"], ta["btos"]] + [v for k, v in comp.items() if isinstance(v, dict)]
    edge = any(e.get("lo_edge") or e.get("hi_edge") for e in ests)
    fb = max(e.get("fb_boot", 0) for e in ests)
    SAN["bootstrap"] = dict(any_grid_edge=bool(edge), max_cv1_fallback_share=float(fb),
                            any_observed_fallback=bool(any(e.get("fb_obs") for e in ests)),
                            pass_=bool(not edge and fb <= 0.01))
    W2 = sector_draws(SEED2, c.sector.unique(), B)
    V2 = prim.V(W2)
    rr2, rb2 = wcr(prim, c.dg, c.D1, V2), wcr(prim, c.dg, c.B, V2)
    SAN["reproducibility"] = dict(b_identical=bool(rr2["b"] == rr["b"] and rb2["b"] == rb["b"]),
                                  p_diff_rps_pp=100 * abs(rr2["p0"] - rr["p0"]),
                                  p_diff_btos_pp=100 * abs(rb2["p0"] - rb["p0"]),
                                  pass_=bool(rr2["b"] == rr["b"] and rb2["b"] == rb["b"]
                                             and abs(rr2["p0"] - rr["p0"]) <= 0.006 and abs(rb2["p0"] - rb["p0"]) <= 0.006))
    now_c = wls_coefs(c, "dg", ["D1", "empshock"] + AI)
    hist_c = wls_coefs(c.assign(empshock=c.empshock_hist), "ypl", ["D1", "empshock"] + AI)
    ctl = {}
    for k in ["empshock"] + AI:
        a, h = now_c[k], hist_c[k]
        ok = (np.sign(a["coef"]) == np.sign(h["coef"]) or abs(a["coef"]) <= 2 * a["se"]) and \
            abs(a["coef"]) <= 3 * abs(h["coef"])
        ctl[k] = dict(look1=a, fit_2010_19=h, pass_=bool(ok))
    SAN["controls"] = dict(coefs=ctl, pass_=bool(all(v["pass_"] for v in ctl.values())))
    SAN["_note"] = "No sanity result changes the specification, gates or labels (plan 9)."
    R["meta"].update(finished_utc=now(), seconds=time.time() - t0)
    jdump(R, out / "results.json")
    jdump(SAN, out / "sanity.json")
    tables(R, SAN, out)
    LOG(f"[{now()}] look 1 written {time.time() - t0:.0f}s")


def fmt(x, d=3):
    return "n/a" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:.{d}f}"


def tables(R, SAN, out: Path):
    L_ = ["# P18b look 1: tables (generated; no interpretation)", "",
          f"Plan v1.6, freeze commit {R['meta']['freeze_marker'][0]}; B = {R['meta']['B']}; seed {SEED}.",
          f"Cells {R['sample']['cells']}; 2019 employment lost {100 * R['sample']['emp2019_share_lost']:.1f}%.", "",
          "## Combined panel (per point; 90% intervals; p two-sided, Holm at 2%)", "",
          "| Estimate | b | 90% lo | 90% hi | p (b=0) | per SD | direction / note |", "|---|---|---|---|---|---|---|"]
    for nm, k, sd in (("RPS (headline)", "rps", SD_RPS), ("BTOS", "btos", SD_BTOS)):
        r = R["primary"][k]
        L_.append(f"| {nm} | {fmt(r['b'])} | {fmt(r['lo'])} | {fmt(r['hi'])} | {fmt(r['p0'], 4)} | {fmt(r['b'] * sd)} | {r['direction']} |")
    for nm, r in R["companions"].items():
        if isinstance(r, dict):
            L_.append(f"| {nm} | {fmt(r['b'])} | {fmt(r['lo'])} | {fmt(r['hi'])} | {fmt(r['p0'], 4)} | | |")
    for k in ("rps", "btos"):
        r = R["trend_adjusted"][k]
        L_.append(f"| trend-adjusted {k} (b - placebo) | {fmt(r['b'])} | {fmt(r['lo'])} | {fmt(r['hi'])} | {fmt(r['p0'], 4)} | | cov {fmt(r['boot_cov_primary_placebo'], 4)} |")
    p = R["placebos"]
    L_ += ["", "## Placebos and labels", "", "| Placebo | pre-freeze | final sample | gate | pre pass | final pass |", "|---|---|---|---|---|---|",
           f"| RPS | {fmt(p['rps']['prefreeze'])} | {fmt(p['rps']['final']['b'])} | ±{GATE_RPS} | {p['rps']['pass_']['prefreeze']} | {p['rps']['pass_']['final']} |",
           f"| BTOS | {fmt(p['btos']['prefreeze'], 4)} | {fmt(p['btos']['final']['b'], 4)} | ±{GATE_BTOS:.4f} | {p['btos']['pass_']['prefreeze']} | {p['btos']['pass_']['final']} |",
           "", f"Directions: RPS {R['labels']['rps']}, BTOS {R['labels']['btos']}; truth-table column: {R['labels']['truth_table_column']}; module label: **{R['labels']['module']}**.", "",
           "## Flags (RPS)", ""]
    fr = R["primary"]["rps"]
    for k in ("large_positive_ruled_out", "large_negative_ruled_out", "positive_beyond_savings_ruled_out",
              "negative_beyond_savings_ruled_out", "pass_through_multiple_upper"):
        L_.append(f"- {k}: {fr[k]}")
    L_ += ["", "## National scenario", "", f"Means: {json.dumps({k: round(v, 4) if isinstance(v, float) else v for k, v in R['national_scenario']['means'].items()})}",
           f"rho_res (corr 0 / 0.5 / 1): {json.dumps({k: round(v, 4) for k, v in R['reliability']['rho_res'].items()})}", ""]
    for bn in ("raw", "trend_adjusted"):
        for pair, cell in R["national_scenario"][bn].items():
            if "heading" in cell:
                L_.append(f"- {bn}, {pair}: {cell['heading']}; contribution {fmt(cell['contribution'])} [{fmt(cell['contribution_lo'])}, {fmt(cell['contribution_hi'])}]")
                continue
            parts = [f"{k}: {fmt(v['share'])} (upper {fmt(v['upper'])})" for k, v in cell.items() if k.startswith("rho=")]
            L_.append(f"- {bn}, {pair}: " + "; ".join(parts) + f"; label (rho=1): {cell['reading_label_rho1']}")
    mb = R["module_b"]
    L_ += ["", "## Module B (national industries)", ""]
    if "error" in mb:
        L_.append(f"Error: {mb['error']}")
    else:
        L_.append(f"Lines {mb['lines']}, {100 * mb['emp_share_of_matched']:.0f}% of matched employment.")
        for k, nm in (("YH", "per hour"), ("YN", "per job"), ("HN", "hours per job")):
            r = mb[k]
            L_.append(f"- {nm}: b {fmt(r['b'])} [{fmt(r['lo'])}, {fmt(r['hi'])}], p {fmt(r['p0'], 4)}")
        L_.append(f"- reconciliation: {json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in mb['reconciliation'].items() if k != 'note'})}")
    q = R["quarterly"]
    L_ += ["", "## Quarterly BTOS panel", "", f"{q.get('status')}",
           f"dCDH synthetic held-path check: theta {q.get('dcdh_synthetic_held_path_theta')}, rule pass {q.get('dcdh_rule_pass')}", "",
           "## Sanity checks (plan 9)", "", "| Check | Pass |", "|---|---|"]
    for k, v in SAN.items():
        if isinstance(v, dict):
            L_.append(f"| {k} | {v['pass_']} |")
    (out / "tables.md").write_text("\n".join(L_) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["placebo_check", "look1"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--boot", type=int, default=9999)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.mode == "placebo_check":
        placebo_check(out)
    else:
        look1(out, a.boot)      # DONE is written by run_look1.sh after the persistence step


if __name__ == "__main__":
    main()
