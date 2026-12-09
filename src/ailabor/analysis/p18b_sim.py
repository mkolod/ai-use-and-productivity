"""Paper 18b design simulation (plan v1.2 section 9, with the coordinator's review items and the
author decisions of 2026-12-07). Uses historical outcome blocks from 2010-2019 only.

COMBINED STATE x INDUSTRY PANEL
  Cells, weights (2019 employment), state fixed effects, the four AI-producing dummies and the
  availability mask are those of the real design (p18b_load.cells). A historical block has four
  baseline growth years, a gap of g in {0,1,2} years and a post window of three years (look 1) or
  four years (look 2, the same years plus one), all inside 2010-2019; the first growth year 2010
  uses the 2009 level. (The plan's six-year baseline and three-year gap do not fit inside
  2010-2019; see the results note.) No employment-shock control (the 2019-21 shock has no
  historical analogue); a block-relative shock is a sensitivity.

  DGP for one outer replication (explicit; review item 1):
    ytilde_k = M y_k                (block outcome, look k, partialled on state FE + AI dummies,
                                     i.e. the primary fitted with the dose coefficient set to 0)
    h*      ~ N(h, se_h^2)          (all 22 RPS occupation estimates redrawn jointly)
    T*_k    = A h*_k                (true dose; A = OEWS staffing shares; look 2 uses 2026 h)
    y*_k    = ytilde_k o (v_sector x w_state) + beta_k T*_k
  with v, w independent Webb six-point weights (two-way dependence kept). At reliability 1 the
  same T* is used for estimation; at reliability rho the estimated dose is
  D = T* + c z_line (industry-level noise), c set so that the reliability is rho in the estimation
  metric (emp-weighted, partialled; pre-freeze fix of the v2 scaling, realized 0.41/0.44).
  beta_1 = f x 0.263 per point (look 1), beta_2 = f x 0.198 per point (look 2), f in {0,1,2};
  per-SD scenarios set beta_1 = s / sd(D), s in {0.2, 0.4}, and beta_2 in the same ratio.

  Inference per (look, dose, sample): wild cluster restricted (WCR) bootstrap-t, MacKinnon,
  Nielsen and Webb (2021) multiway variant with the plan's product weights: residuals restricted
  under H0: b = b0, multiplied by v_sector x w_state (Webb, independent); studentized by the
  two-way CGM CV1 variance V = c_S V_S + c_R V_R - c_SR V_SR (each c_G = G/(G-1) (N-1)/(N-K)),
  falling back to max(c_S V_S, c_R V_R) when V <= 0. Symmetric p-values; intervals by test
  inversion on a grid. Everything is linear in b0, so p(b0) on the grid is exact for a fixed
  set of B bootstrap draws (see _wcr).

QUARTERLY STATE PANEL
  2015Q1-2019Q4 blocks of 8 quarters (13 start quarters); the observed BTOS state paths
  2023Q4-2025Q3 are attached quarter by quarter; one lag, so 7 usable quarters. TWFE distributed
  lag, unit and quarter effects, 2019 hours weights, state-clustered CR1 t-test at 10% (BTOS only,
  no Holm; author decision). DGP: TWFE residuals under the null x state Webb weights (keeps the
  within-state serial correlation) + theta T_t.

Run: PYTHONPATH=src python -m ailabor.analysis.p18b_sim <part> [--reps R] [--boot B] [--seed S]
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy import stats

from ailabor.analysis import p18b_load as L

SEED = 20261207
WEBB = np.array([-np.sqrt(1.5), -1.0, -np.sqrt(0.5), np.sqrt(0.5), 1.0, np.sqrt(1.5)])
BENCH1, BENCH2 = 0.263, 0.198          # full pass-through per point at look 1 / look 2
P18_SHIFT = 1.4                        # P18's shift, points a year
ALPHA1, ALPHA2 = 0.02, 0.08            # look levels for the direction labels
OUT = L.io.ROOT / "papers" / "p18b_ai_use_productivity" / "analysis" / "sim"


def webb(rng, size):
    return WEBB[rng.integers(0, 6, size=size)]


# --------------------------------------- linear algebra ---------------------------------------

class Partialler:
    """M = I - P_W in the sqrt(weight)-transformed space, W = [state dummies, extra columns]."""

    def __init__(self, state_idx: np.ndarray, w: np.ndarray, extra: np.ndarray | None):
        self.n = len(w)
        self.sw = np.sqrt(w)
        G = state_idx.max() + 1
        self.S = sp.csr_matrix((self.sw, (state_idx, np.arange(self.n))), shape=(G, self.n))
        self.den = np.asarray(self.S.multiply(self.S).sum(axis=1)).ravel()
        self.sidx = state_idx
        self.Z = None
        if extra is not None and extra.size:
            Z = self._fe(extra * self.sw[:, None])
            keep = np.linalg.norm(Z, axis=0) > 1e-10
            self.Z = Z[:, keep]
            self.ZtZi = np.linalg.inv(self.Z.T @ self.Z)
        self.K = G + (0 if self.Z is None else self.Z.shape[1])

    def _fe(self, X):
        coef = (self.S @ X) / self.den[:, None] if X.ndim == 2 else (self.S @ X) / self.den
        return X - (self.sw[:, None] * coef[self.sidx] if X.ndim == 2 else self.sw * coef[self.sidx])

    def __call__(self, X):
        """Partial a raw (untransformed) vector/matrix: multiply by sqrt(w), then project."""
        return self.tilde(X * (self.sw[:, None] if X.ndim == 2 else self.sw))

    def tilde(self, Xt):
        """Project an already transformed vector/matrix."""
        R = self._fe(Xt)
        if self.Z is not None:
            R = R - self.Z @ (self.ZtZi @ (self.Z.T @ R))
        return R


class Clusters:
    def __init__(self, ids: dict[str, np.ndarray], n: int, K: int):
        self.mats, self.c = {}, {}
        for k, g in ids.items():
            G = g.max() + 1
            self.mats[k] = sp.csr_matrix((np.ones(n), (g, np.arange(n))), shape=(G, n))
            self.c[k] = G / (G - 1) * (n - 1) / (n - K)


def _var_coefs(cl: Clusters, dt, P, Q=None):
    """Cluster-sum quadratic coefficients for scores dt*(P - b0 Q). Returns dict k -> (A,B,C),
    each an array over the columns of P (bootstrap draws)."""
    out = {}
    sP = dt[:, None] * P if P.ndim == 2 else dt * P
    sQ = None if Q is None else (dt[:, None] * Q if Q.ndim == 2 else dt * Q)
    for k, M in cl.mats.items():
        p = M @ sP
        if sQ is None:
            out[k] = (cl.c[k] * (p ** 2).sum(axis=0), None, None)
        else:
            q = M @ sQ
            out[k] = (cl.c[k] * (p ** 2).sum(axis=0), cl.c[k] * (p * q).sum(axis=0),
                      cl.c[k] * (q ** 2).sum(axis=0))
    return out


def _ev(vc, k, b0=None):
    A, B, C = vc[k]
    return A if b0 is None else A[..., None] - 2 * B[..., None] * b0 + C[..., None] * b0 ** 2


def _raw2way(vc, b0=None):
    """Two-way CV1 variance before the fallback (None for one-way)."""
    if "SR" not in vc:
        return None
    return _ev(vc, "S", b0) + _ev(vc, "R", b0) - _ev(vc, "SR", b0)


def _combine(vc, b0=None):
    """Two-way CV1 variance (numerator; divide by S^2) from coefficient dict, with fallback."""
    if "SR" not in vc:
        return _ev(vc, "S", b0)
    vS, vR, vSR = _ev(vc, "S", b0), _ev(vc, "R", b0), _ev(vc, "SR", b0)
    v = vS + vR - vSR
    return np.where(v > 0, v, np.maximum(vS, vR))


def _wcr(Mp: Partialler, cl: Clusters, yt, dt, V, grid_k=8.0, n_grid=321, Md_v=None):
    """WCR bootstrap-t for b in yt = b dt + u (both already partialled and transformed).
    V: n x B bootstrap multipliers. Returns b_hat, se, p(0), CI90 (lo, hi) and CI flags."""
    S = dt @ dt
    b = (dt @ yt) / S
    u = yt - b * dt
    vco = _var_coefs(cl, dt, u)
    se = np.sqrt(_combine(vco) / S ** 2)
    raw_o = _raw2way(vco)
    fb_obs = bool(raw_o is not None and raw_o <= 0)
    if not np.isfinite(se) or se <= 0:
        return dict(b=b, se=np.nan, p0=np.nan, lo=np.nan, hi=np.nan)
    a_v = (dt * yt) @ V / S
    c_v = (dt * dt) @ V / S
    P = Mp.tilde(yt[:, None] * V) - a_v[None, :] * dt[:, None]
    Md = Mp.tilde(dt[:, None] * V) if Md_v is None else Md_v
    Q = Md - c_v[None, :] * dt[:, None]
    vc = _var_coefs(cl, dt, P, Q)
    grid = b + se * np.linspace(-grid_k, grid_k, n_grid)
    grid = np.unique(np.concatenate([grid, [0.0]]))
    num = a_v[:, None] - grid[None, :] * c_v[:, None]
    vstar = _combine(vc, grid) / S ** 2
    raw_b = _raw2way(vc, grid)
    fb_b = (raw_b <= 0) if raw_b is not None else np.zeros_like(vstar, bool)
    tstar = num / np.sqrt(np.where(vstar > 0, vstar, np.nan))
    tobs = (b - grid) / se
    pv = np.nanmean(np.abs(tstar) >= np.abs(tobs)[None, :], axis=0)
    p0 = float(pv[grid == 0.0][0])
    acc = grid[pv > 0.10]
    lo, hi = (acc.min(), acc.max()) if acc.size else (np.nan, np.nan)
    return dict(b=b, se=se, p0=p0, lo=lo, hi=hi, lo_edge=bool(acc.size and lo <= grid[0]),
                hi_edge=bool(acc.size and hi >= grid[-1]), fb_obs=fb_obs,
                fb_boot0=float(fb_b[:, grid == 0.0].mean()), fb_boot=float(fb_b.mean()),
                grid_lo=float(grid[0]), grid_hi=float(grid[-1]))


# --------------------------------------- combined panel ---------------------------------------

# Supplementary 6-3-3 panel (2001-2019): lines without a comparable QCEW crosswalk across the
# NAICS 2002 -> 2007 break, set from the `crosswalk` check before any 6-3-3 simulation result.
# Lines 48 (515, 517) and 49 (518, 519): NAICS 2007 abolished 516 (internet publishing, to 519)
# and split 5181 (ISPs to 517, portals to 519); QCEW 2001-2006 is on NAICS 2002, so the code sets
# change content in 2007 (national log jump at 2007 vs neighbouring years: +0.03 and +0.09; no
# other line's code set changes). BEA SAGDP9 is on one NAICS basis for all years. Every other
# line keeps the same 3-/4-digit codes in all years 2001-2019.
DROP_633: tuple = (48, 49)
# staffing weights for the RPS dose: "state" (OEWS May 2019 state x industry research file, the
# plan's primary once the file arrived) or "national" (the pre-set industry-only fallback)
STAFFING = {"mode": "state"}
PANELS = ("v1", "633", "v1c")      # v1c = 2010-19 short blocks on the 6-3-3 common sample


def combined_setup(panel: str = "v1", cells_kw: dict | None = None):
    c, cov = L.cells(**(cells_kw or {})) if panel == "v1" else L.cells(2001, drop_lines=DROP_633)
    if panel != "v1":
        u = L.cells()[1]
        cov = dict(cov, emp2019_share_lost_vs_primary_universe=1 - cov["emp2019_kept"] / u["emp2019_universe"],
                   cells_possible_primary=u["cells_possible"], cells_kept_primary=u["cells_kept"])
    h1 = L.rps_dose_occ(L.RPS_WAVES_2025)
    h2 = L.rps_dose_occ(L.RPS_WAVES_2026)
    st = L.oews_staffing()
    lines = sorted(L.LINES)
    socs = L.SOC_MAJOR
    A = st.pivot_table(index="line", columns="soc", values="w", fill_value=0).reindex(
        index=lines, columns=socs, fill_value=0).to_numpy()
    li = {l: i for i, l in enumerate(lines)}
    cell_line = c.line.map(li).to_numpy()
    btos = L.btos_dose_lines().reindex(lines).to_numpy()
    if STAFFING["mode"] == "state":
        # plan v1.5: state x industry staffing (OEWS research file) replaces the fallback
        ss = L.oews_state_staffing()
        key = pd.MultiIndex.from_arrays([c.state, c.line])
        Acell = ss.pivot_table(index=["state", "line"], columns="soc", values="w") \
            .reindex(columns=socs).reindex(key).to_numpy()
        c["covered"] = ss.groupby(["state", "line"]).covered.first().reindex(key).to_numpy()
        c["D1"] = Acell @ h1.h.reindex(socs).to_numpy()
        c["D2"] = Acell @ h2.h.reindex(socs).to_numpy()
    else:
        Acell = None
        c["covered"] = 0.0
        c["D1"] = (A @ h1.h.reindex(socs).to_numpy())[cell_line]
        c["D2"] = (A @ h2.h.reindex(socs).to_numpy())[cell_line]
    c["B"] = btos[cell_line]
    return c, cov, dict(A=A, Acell=Acell, h1=h1.reindex(socs), h2=h2.reindex(socs),
                        cell_line=cell_line, lines=lines)


def blocks(panel: str = "v1"):
    if panel == "633":
        return blocks_633()
    out = []
    for g in (2, 1, 0):
        for s in range(2010, 2020):
            if s + 4 + g + 4 - 1 <= 2019:
                out.append(dict(start=s, gap=g, base=list(range(s, s + 4)),
                                post1=list(range(s + 4 + g, s + 7 + g)),
                                post2=list(range(s + 4 + g, s + 8 + g))))
    return out


def blocks_633(first_growth: int = 2002, last: int = 2019):
    """Plan structure: six baseline growth years, a three-year gap, a three-year post window
    (look 1) or four years (look 2, the same years plus one)."""
    out = []
    for s in range(first_growth, last + 1):
        if s + 6 + 3 + 4 - 1 <= last:
            out.append(dict(start=s, gap=3, base=list(range(s, s + 6)),
                            post1=list(range(s + 9, s + 12)), post2=list(range(s + 9, s + 13))))
    return out


def block_outcomes(c: pd.DataFrame, blk: dict):
    yrs = sorted(int(k[2:]) for k in c.columns if k.startswith("lp"))
    g = {y: c[f"lp{y}"] - c[f"lp{y - 1}"] for y in yrs[1:]}
    base = sum(g[y] for y in blk["base"]) / len(blk["base"])
    y1 = sum(g[y] for y in blk["post1"]) / 3 - base
    y2 = sum(g[y] for y in blk["post2"]) / 4 - base
    return y1.to_numpy(), y2.to_numpy()


def wsd(x, w):
    m = np.average(x, weights=w)
    return float(np.sqrt(np.average((x - m) ** 2, weights=w)))


def national_sd(c, col):
    """SD across national industries (lines), 2019 employment weights (plan: standardization)."""
    # national line dose = 2019-employment-weighted mean over the line's cells (constant within a
    # line under the national-staffing fallback, where the first value is used as before)
    t = c.groupby("line").apply(lambda d: pd.Series({
        "d": d[col].iloc[0] if d[col].nunique() == 1 else np.average(d[col], weights=d.emp2019),
        "w": d.emp2019.sum()}), include_groups=False)
    return wsd(t.d.to_numpy(), t.w.to_numpy())


def holm(p_a, p_b, alpha):
    """Two-dose Holm: returns rejections (bool, bool)."""
    if not (np.isfinite(p_a) and np.isfinite(p_b)):
        return False, False
    first_a = p_a <= p_b
    p1, p2 = (p_a, p_b) if first_a else (p_b, p_a)
    r1 = p1 <= alpha / 2
    r2 = r1 and p2 <= alpha
    return (r1, r2) if first_a else (r2, r1)


def decompose(d0, y):
    """Restricted residuals (b = 0) of the full design in raw units, split additively into a
    line component (weighted line mean across states), a state component (weighted state mean of
    the rest) and a cell remainder."""
    Mp = d0["Mp"]
    u = Mp(y) / Mp.sw
    w = d0["cs"].emp2019.to_numpy(float)
    def gmean(x, g):
        return (np.bincount(g, x * w) / np.bincount(g, w))[g]
    a = gmean(u, d0["lineidx"])
    b = gmean(u - a, d0["sidx"])
    return a, b, u - a - b


def outer_draw(rng, d0):
    nS, nR = d0["secidx"].max() + 1, d0["sidx"].max() + 1
    return (webb(rng, nS)[d0["secidx"]], webb(rng, nR)[d0["sidx"]], webb(rng, len(d0["sidx"])))


def recombine(parts, draw):
    a, b, e = parts
    v, w, x = draw
    return v * a + w * b + x * e


def sector_leverage(c, Mp, col):
    """Share of the partialled dose's sum of squares by sector (largest sector and its share)."""
    dt = Mp(c[col].to_numpy())
    lev = pd.Series(dt ** 2).groupby(c.sector.to_numpy()).sum()
    return dict(top=str(lev.idxmax()), share=float(lev.max() / lev.sum()),
                shares={k: float(v) for k, v in (lev / lev.sum()).round(4).items()})


def run_combined(reps: int, B: int, seed: int, scenarios: list[dict], samples=("all", "users"),
                 inner_variant: str = "sector", log=print, panel: str = "v1"):
    c, cov, geo = combined_setup(panel)
    rng = np.random.default_rng(seed)
    blks = blocks(panel)
    Y = [block_outcomes(c, b) for b in blks]
    sd1 = national_sd(c, "D1")
    res = []
    designs = {}
    for samp in samples:
        m = np.ones(len(c), bool) if samp == "all" else \
            ~c.line.isin(list(L.AI_PRODUCING)).to_numpy()
        cs = c[m].reset_index(drop=True)
        sidx = pd.factorize(cs.state)[0]
        secidx = pd.factorize(cs.sector)[0]
        extra = cs[[f"ai_{v}" for v in L.AI_PRODUCING.values()]].to_numpy() if samp == "all" else None
        Mp = Partialler(sidx, cs.emp2019.to_numpy(float), extra)
        cl = Clusters({"S": secidx, "R": sidx, "SR": pd.factorize(cs.sector + "_" + cs.state)[0]},
                      len(cs), Mp.K + 1)
        designs[samp] = dict(m=m, cs=cs, sidx=sidx, secidx=secidx, Mp=Mp, cl=cl)
    # inner multipliers: fixed across replications (common random numbers), product Webb weights
    inner = {}
    for samp, d in designs.items():
        nS, nR = d["secidx"].max() + 1, d["sidx"].max() + 1
        vS, vR = webb(rng, (nS, B)), webb(rng, (nR, B))
        inner[samp] = vS[d["secidx"]] * vR[d["sidx"]] if inner_variant == "prod" else vS[d["secidx"]]
    # BTOS partialled dose and M(dt o V) do not change across replications: cache
    btos_cache = {}
    for samp, d in designs.items():
        bt = d["Mp"](d["cs"].B.to_numpy())
        btos_cache[samp] = (bt, d["Mp"].tilde(bt[:, None] * inner[samp]))
    A, cell_line = geo["A"], geo["cell_line"]
    h1, h2 = geo["h1"], geo["h2"]
    d0 = designs["all"]
    d0["lineidx"] = pd.factorize(c.line)[0]
    decomp = [{k: decompose(d0, Yb[k - 1]) for k in (1, 2)} for Yb in Y]
    t0 = time.time()
    for si, sc in enumerate(scenarios):
        for r in range(reps):
            bi = r % len(blks)
            hs1 = h1.h.to_numpy() + h1.se.to_numpy() * rng.standard_normal(len(h1))
            hs2 = h2.h.to_numpy() + h2.se.to_numpy() * rng.standard_normal(len(h2))
            if geo["Acell"] is None:
                T1, T2 = (A @ hs1)[cell_line], (A @ hs2)[cell_line]
            else:
                T1, T2 = geo["Acell"] @ hs1, geo["Acell"] @ hs2
            rho = sc["rho"]
            rel1 = rel2 = 1.0
            if rho < 1:
                # One line-level noise draw z, scaled so that the reliability of each dose is rho
                # in the estimation metric (emp-weighted, partialled on state FE + AI dummies, all
                # cells): D = T + c z, c^2 = (1 - rho)/rho SS(M T)/SS(M z). v2 shrank T by
                # sqrt(rho) and scaled the noise by the unweighted cell SD of T, which gave a
                # realized reliability of about 0.41 (look 1) / 0.44 (look 2), not 0.5.
                z = rng.standard_normal(A.shape[0])[cell_line]
                Mp0 = designs["all"]["Mp"]
                mz = Mp0(z)
                Ds, rels = [], []
                for T in (T1, T2):
                    mt = Mp0(T)
                    D = T + np.sqrt((1 - rho) / rho * (mt @ mt) / (mz @ mz)) * z
                    md_ = Mp0(D)
                    Ds.append(D)
                    rels.append(float((mt @ md_) ** 2 / ((mt @ mt) * (md_ @ md_))))
                D1, D2 = Ds
                rel1, rel2 = rels
            else:
                D1, D2 = T1, T2
            # outer DGP: additive two-way decomposition of the restricted residuals of the full
            # design (line means = national industry shocks, then state means, then cell
            # remainder), each component multiplied by its own Webb draw (sector-level for the
            # line component, so lines in a sector stay correlated; state-level; cell-level)
            row = dict(scenario=sc["name"], rep=r, block=bi, gap=blks[bi]["gap"],
                       start=blks[bi]["start"], beta1=sc["beta1"], beta2=sc["beta2"], rho=rho,
                       rel_real1=rel1, rel_real2=rel2)
            draws = [outer_draw(rng, d0) for _ in range(2)]      # main, placebo
            ystar_raw = {}
            for k in (1, 2):
                ystar_raw[k] = recombine(decomp[bi][k], draws[0]) + \
                    (sc["beta1"] * T1 if k == 1 else sc["beta2"] * T2)
            ypl_raw = recombine(decomp[bi][1], draws[1])
            for samp, d in designs.items():
                m, Mp, cl = d["m"], d["Mp"], d["cl"]
                dt1, dt2 = Mp(D1[m]), Mp(D2[m])
                for k, dt_rps in ((1, dt1), (2, dt2)):
                    ystar = Mp(ystar_raw[k][m])
                    rr = _wcr(Mp, cl, ystar, dt_rps, inner[samp])
                    bt, Mbt = btos_cache[samp]
                    rb = _wcr(Mp, cl, ystar, bt, inner[samp], Md_v=Mbt)
                    for nm, rv in (("rps", rr), ("btos", rb)):
                        for key, val in rv.items():
                            row[f"{samp}_l{k}_{nm}_{key}"] = val
                # placebo (pre-trend) draw: independent null draw of the look-1 block, RPS dose
                ypl = Mp(ypl_raw[m])
                row[f"{samp}_placebo_b"] = (dt1 @ ypl) / (dt1 @ dt1)
                # v2: the same placebo draw on the look-2 dose (gate +-0.198) and on BTOS
                row[f"{samp}_placebo_b2"] = (dt2 @ ypl) / (dt2 @ dt2)
                bt = btos_cache[samp][0]
                row[f"{samp}_placebo_btos_b"] = (bt @ ypl) / (bt @ bt)
            row["meanD1"] = float(np.average(D1, weights=c.emp2019))
            row["meanD2"] = float(np.average(D2, weights=c.emp2019))
            res.append(row)
            if r % 100 == 0:
                log(f"[combined] {sc['name']} rep {r}/{reps} elapsed {time.time() - t0:.0f}s")
    return pd.DataFrame(res), dict(cov=cov, sd1=sd1, sd2=national_sd(c, "D2"),
                                   sdB=national_sd(c, "B"), n_cells=len(c),
                                   n_users=int(designs.get("users", designs["all"])["m"].sum()),
                                   blocks=blks, panel=panel,
                                   leverage_rps=sector_leverage(c, d0["Mp"], "D1"),
                                   leverage_btos=sector_leverage(c, d0["Mp"], "B"))


# ---------------------------------- synthetic size check -------------------------------------

def run_synthetic(reps: int, B: int, seed: int, log=print):
    """Size of the WCR tests on synthetic outcomes with known state, sector and cell shocks on the
    real geometry, including one high-leverage sector (the sector with the largest weighted dose
    deviation gets three times the sector-shock SD). Variants: product weights (plan), one-way
    sector weights (MNW 2021's WCR on the dimension with fewer clusters), analytic two-way CV1
    with t(G_S - 1)."""
    c, cov, geo = combined_setup()
    rng = np.random.default_rng(seed + 1)
    sidx = pd.factorize(c.state)[0]
    secidx, seclab = pd.factorize(c.sector)
    extra = c[[f"ai_{v}" for v in L.AI_PRODUCING.values()]].to_numpy()
    Mp = Partialler(sidx, c.emp2019.to_numpy(float), extra)
    cl = Clusters({"S": secidx, "R": sidx, "SR": pd.factorize(c.sector + "_" + c.state)[0]},
                  len(c), Mp.K + 1)
    dt = Mp(c.D1.to_numpy())
    lev = pd.Series(dt ** 2).groupby(secidx).sum()
    hi_sec = int(lev.idxmax())
    nS, nR = secidx.max() + 1, sidx.max() + 1
    V2 = webb(rng, (nS, B))[secidx] * webb(rng, (nR, B))[sidx]
    V1 = webb(rng, (nS, B))[secidx]
    Md2, Md1 = Mp.tilde(dt[:, None] * V2), Mp.tilde(dt[:, None] * V1)
    lineidx = pd.factorize(c.line)[0]
    nL = lineidx.max() + 1
    # (sector SD, line SD, state SD, cell SD multiplier)
    scen = {"balanced": (1.0, 1.0, 1.0, 1.0), "sector_heavy": (2.0, 1.0, 0.5, 1.0),
            "state_heavy": (0.5, 0.5, 2.0, 1.0), "cell_only": (0.0, 0.0, 0.0, 1.0)}
    rows = []
    sw = np.sqrt(c.emp2019.to_numpy(float))
    cell_sd = (3 / np.sqrt(c.emp2019 / c.emp2019.median()).clip(0.3, 3)).to_numpy()
    for name, (s_sec, s_line, s_st, s_cell) in scen.items():
        for r in range(reps):
            es = rng.standard_normal(nS) * s_sec
            es[hi_sec] *= 3
            el = rng.standard_normal(nL) * s_line
            # state shocks loaded on the cell's dose deviation (survive the state effects)
            gs = rng.standard_normal(nR) * s_st
            y = es[secidx] + el[lineidx] + gs[sidx] * (c.D1.to_numpy() - c.D1.mean()) / c.D1.std() \
                + rng.standard_normal(len(c)) * s_cell * cell_sd
            yt = Mp(y)
            a = _wcr(Mp, cl, yt, dt, V2, Md_v=Md2)
            b = _wcr(Mp, cl, yt, dt, V1, Md_v=Md1)
            tstat = a["b"] / a["se"]
            p_an = 2 * stats.t.sf(abs(tstat), df=nS - 1)
            rows.append(dict(design=name, rep=r, p_prod=a["p0"], p_sector=b["p0"], p_analytic=p_an))
        log(f"[synthetic] {name} done")
    return pd.DataFrame(rows), dict(high_leverage_sector=str(seclab[hi_sec]),
                                    lev_share=float(lev.max() / lev.sum()))


# ---------------------------------------- quarterly panel -------------------------------------

def quarterly_setup():
    p = L.quarterly_state_panel()
    p["state_abbr"] = p.state.map(L.STATE_ABBR)
    bq = L.btos_quarterly()
    bq = bq[bq.State.isin(L.STATE_ABBR.values())]
    qs = sorted(bq.q.unique())
    D = bq.pivot(index="State", columns="q", values="pct").reindex(columns=qs)
    SE = bq.pivot(index="State", columns="q", values="se").reindex(columns=qs)
    return p, D, SE, qs


def _twfe_cr1(y, X, unit, time_, w):
    """WLS of y on X with unit and time effects; CR1 by unit. Returns coef, vcov."""
    sw = np.sqrt(w)
    def dm(v):
        v = v.copy()
        for _ in range(50):          # alternating projections (balanced-ish panel)
            v = v - pd.Series(v * w).groupby(unit).transform("sum").to_numpy() / \
                pd.Series(w).groupby(unit).transform("sum").to_numpy()
            v2 = v - pd.Series(v * w).groupby(time_).transform("sum").to_numpy() / \
                pd.Series(w).groupby(time_).transform("sum").to_numpy()
            if np.max(np.abs(v2 - v)) < 1e-12:
                v = v2
                break
            v = v2
        return v
    yd = dm(y)
    Xd = np.column_stack([dm(X[:, j]) for j in range(X.shape[1])])
    Xw, yw = Xd * sw[:, None], yd * sw
    XtXi = np.linalg.pinv(Xw.T @ Xw)
    b = XtXi @ Xw.T @ yw
    e = yw - Xw @ b
    G = pd.factorize(unit)[0]
    nG = G.max() + 1
    sc = np.zeros((nG, X.shape[1]))
    np.add.at(sc, G, Xw * e[:, None])
    n, k = len(y), X.shape[1] + nG + len(np.unique(time_)) - 1
    cfac = nG / (nG - 1) * (n - 1) / (n - k)
    Vc = cfac * XtXi @ (sc.T @ sc) @ XtXi
    return b, Vc, yd, Xd


def support_counts(D: pd.DataFrame, SE: pd.DataFrame, horizon: int):
    """dCDH support from dose data alone (states only). For each period t (with t-1 and t+h in
    the window), a state is a quasi-stayer if |D_{t+h} - D_{t-1}| < SE of that change, a switcher
    otherwise. Returns per-period counts."""
    cols = list(D.columns)
    out = []
    for i in range(1, len(cols) - horizon):
        a, bq = cols[i - 1], cols[i + horizon]
        ch = (D[bq] - D[a])
        se = np.sqrt(SE[bq] ** 2 + SE[a] ** 2)
        ok = ch.notna() & se.notna()
        qs = int(((ch.abs() < se) & ok).sum())
        sw = int(((ch.abs() >= se) & ok).sum())
        out.append(dict(period=str(cols[i]), horizon=horizon, quasi_stayers=qs, switchers=sw))
    return pd.DataFrame(out)


def support_plan(D: pd.DataFrame, horizon: int, thr: float = 1.0):
    """Plan v1.4 section 5 support counts (dose data only). Counting unit: switch cohort = the
    calendar quarter of a state's FIRST switch, i.e. the first observed quarter whose BTOS share
    differs from the state's 2023Q4 value by more than thr (1.0 point); states never crossing by
    2025Q3 are stayers. States without a 2023Q4 value are unclassifiable. Eligible controls for
    cohort t at horizon h: classifiable states not switched in any observed quarter up to t+h
    and observed at t+h (not-yet-switchers and stayers). A cohort qualifies with at least 10
    controls and 20 switchers. Switchers are also split by 2023Q4-dose tercile (descriptive)."""
    cols = list(D.columns)
    X = D.to_numpy(float)
    b = X[:, 0]
    okb = np.isfinite(b)
    later = X[:, 1:]
    obs = np.isfinite(later) & okb[:, None]
    cross = obs & (np.abs(later - b[:, None]) > thr)
    first = np.where(cross.any(axis=1), cross.argmax(axis=1), np.inf)
    first[~okb] = -1                                            # unclassifiable
    terc = np.full(len(b), -1)
    if okb.sum() >= 3:
        q1, q2 = np.quantile(b[okb], [1 / 3, 2 / 3])
        terc[okb] = np.digitize(b[okb], [q1, q2])
    out = []
    for t in range(later.shape[1] - horizon):
        sw = (first == t)
        ctrl = okb & (first > t + horizon) & obs[:, t + horizon]
        rec = dict(cohort=str(cols[t + 1]), horizon=horizon, switchers=int(sw.sum()),
                   controls=int(ctrl.sum()))
        for k in range(3):
            rec[f"sw_tercile{k + 1}"] = int((sw & (terc == k)).sum())
        rec["qualifies"] = bool(rec["controls"] >= 10 and rec["switchers"] >= 20)
        out.append(rec)
    return pd.DataFrame(out)


def _wvar_demeaned(v, unit, time_, w):
    """Hours-weighted variance of v after the TWFE (unit + time) demeaning used in estimation."""
    _, _, vd, _ = _twfe_cr1(v, np.ones((len(v), 1)), unit, time_, w)
    return float(np.average(vd ** 2, weights=w))


def run_quarterly(reps: int, seed: int, B_check: int = 199, log=print):
    p, D, SE, qs = quarterly_setup()
    rng = np.random.default_rng(seed + 2)
    states = [s for s in D.index if s in set(p.state_abbr)]
    D, SE = D.loc[states], SE.loc[states]
    rise = (D[qs[-1]] - D[qs[0]]).dropna()
    w19 = p.groupby("state_abbr").w2019.first().reindex(states)
    sd_rise = wsd(rise.to_numpy(), w19.reindex(rise.index).to_numpy())
    starts = [(y, q) for y in range(2015, 2019) for q in range(1, 5)][:13]
    p = p.set_index(["state_abbr", "year", "quarter"]).sort_index()
    theta1 = 0.18 / sd_rise / 100           # log points per point of adoption (0.18% per SD)
    scen = [dict(name="null", theta=0.0, rho=1.0), dict(name="0.18%/SD", theta=theta1, rho=1.0),
            dict(name="0.36%/SD", theta=2 * theta1, rho=1.0),
            dict(name="0.18%/SD rho=0.5", theta=theta1, rho=0.5),
            dict(name="0.36%/SD rho=0.5", theta=2 * theta1, rho=0.5)]
    tcrit = stats.t.ppf(0.95, df=len(states) - 1)
    rows, sup = [], []
    t0 = time.time()
    for sc in scen:
        for r in range(reps):
            y0, q0 = starts[r % len(starts)]
            per = pd.period_range(f"{y0}Q{q0}", periods=8, freq="Q")
            idx = [(s, pp.year, pp.quarter) for s in states for pp in per]
            yb = p.reindex(idx).lny.to_numpy()
            wb = p.reindex(idx).w2019.to_numpy()
            # true dose: redraw from the published SEs (same draw used to generate and estimate)
            Dr = (D + SE.fillna(0) * rng.standard_normal(D.shape)).to_numpy()
            unit = np.repeat(np.arange(len(states)), 8)
            tt = np.tile(np.arange(8), len(states))
            rel_real = 1.0
            if sc["rho"] < 1:
                # One noise draw z per state-quarter (independent of the SE redraw above), scaled
                # so that the reliability of the contemporaneous dose is rho in the estimation
                # metric: hours-weighted TWFE-demeaned variance on the estimation sample.
                # v1 scaled by the UNWEIGHTED, simple-mean-demeaned variance (dominated by small
                # states with large SEs), which gave a realized reliability of about 0.25.
                z = rng.standard_normal(Dr.shape)
                lagD = np.column_stack([np.full(len(states), np.nan), Dr[:, :-1]]).ravel()
                ok0 = np.isfinite(yb) & np.isfinite(Dr.ravel()) & np.isfinite(lagD) & np.isfinite(wb)
                vT = _wvar_demeaned(Dr.ravel()[ok0], unit[ok0], tt[ok0], wb[ok0])
                vZ = _wvar_demeaned(z.ravel()[ok0], unit[ok0], tt[ok0], wb[ok0])
                Dobs = Dr + np.sqrt((1 - sc["rho"]) / sc["rho"] * vT / vZ) * z
                rel_real = vT / _wvar_demeaned(Dobs.ravel()[ok0], unit[ok0], tt[ok0], wb[ok0])
            else:
                Dobs = Dr
            Dt, Dlag = Dr.ravel(), np.column_stack([np.full(len(states), np.nan), Dr[:, :-1]]).ravel()
            Ot = Dobs.ravel()
            Olag = np.column_stack([np.full(len(states), np.nan), Dobs[:, :-1]]).ravel()
            Olead1 = np.column_stack([Dobs[:, 1:], np.full(len(states), np.nan)]).ravel()
            Olead2 = np.column_stack([Dobs[:, 2:], np.full((len(states), 2), np.nan)]).ravel()
            ok = np.isfinite(yb) & np.isfinite(Ot) & np.isfinite(Olag) & np.isfinite(wb)
            # null residuals of the block outcome: TWFE on the estimation dose (null imposed: no dose)
            _, _, yd, _ = _twfe_cr1(yb[ok], np.ones((ok.sum(), 1)), unit[ok], tt[ok], wb[ok])
            v = webb(rng, len(states))[unit[ok]]
            ystar = yd * v + sc["theta"] * Dt[ok]
            X = np.column_stack([Ot[ok], Olag[ok]])
            b, Vc, _, _ = _twfe_cr1(ystar, X, unit[ok], tt[ok], wb[ok])
            est = b.sum()
            se = np.sqrt(Vc.sum())
            lo, hi = est - tcrit * se, est + tcrit * se
            # leads (pre-trend): separate regression with two leads, usable quarters 2..6
            okl = ok & np.isfinite(Olead1) & np.isfinite(Olead2)
            sel = okl[ok]
            Xl = np.column_stack([Ot[okl], Olag[okl], Olead1[okl], Olead2[okl]])
            bl, Vl, _, _ = _twfe_cr1(ystar[sel], Xl, unit[okl], tt[okl], wb[okl])
            lead_sum = bl[2] + bl[3]
            tol = 0.18 / sd_rise / 100
            # observed-dose SD of the within-period rise (hours weights), for per-observed-SD units
            rise_o = Dobs[:, -1] - Dobs[:, 0]
            mo = np.isfinite(rise_o)
            sd_obs = wsd(rise_o[mo], w19.to_numpy()[mo])
            rise_t = Dr[:, -1] - Dr[:, 0]
            mt = np.isfinite(rise_t)
            sd_true = wsd(rise_t[mt], w19.to_numpy()[mt])
            tol_obs = 0.18 / sd_obs / 100
            rows.append(dict(scenario=sc["name"], rep=r, start=f"{y0}Q{q0}", theta=sc["theta"],
                             est=est, se=se, lo=lo, hi=hi, n=int(ok.sum()),
                             lead_sum=lead_sum, lead_pass=bool(abs(lead_sum) <= tol),
                             lead_pass_obs=bool(abs(lead_sum) <= tol_obs), sd_obs=sd_obs,
                             sd_true=sd_true, rel_real=rel_real, rho=sc["rho"]))
            if sc["name"] == "null":
                Dsim = pd.DataFrame(Dr, index=states, columns=D.columns)
                for hz in (0, 1):
                    spl = support_plan(Dsim, hz)
                    s = support_counts(Dsim, SE, hz)
                    sup.append(dict(rep=r, horizon=hz,
                                    all_periods=bool(((s.quasi_stayers >= 10) & (s.switchers >= 20)).all()),
                                    any_period=bool(((s.quasi_stayers >= 10) & (s.switchers >= 20)).any()),
                                    min_qs=int(s.quasi_stayers.min()), min_sw=int(s.switchers.min()),
                                    pooled_qs=int(s.quasi_stayers.sum()), pooled_sw=int(s.switchers.sum()),
                                    plan_n_qual=int(spl.qualifies.sum()), plan_any=bool(spl.qualifies.any()),
                                    plan_all=bool(spl.qualifies.all()), plan_n_cohorts=len(spl),
                                    plan_max_sw=int(spl.switchers.max()),
                                    plan_min_ctrl=int(spl.controls.min()),
                                    plan_sw_with_ctrl=int(spl.switchers[spl.controls >= 10].sum())))
            if r % 200 == 0:
                log(f"[quarterly] {sc['name']} rep {r}/{reps} elapsed {time.time() - t0:.0f}s")
    obs_support = pd.concat([support_counts(D, SE, 0), support_counts(D, SE, 1)])
    obs_support_plan = pd.concat([support_plan(D, 0), support_plan(D, 1)])
    meta = dict(sd_rise=sd_rise, theta_018=theta1, n_states=len(states),
                btos_missing_share=float(D.isna().mean().mean()), quarters=[str(q) for q in qs],
                tcrit=tcrit)
    meta["support_plan_observed"] = obs_support_plan.to_dict("records")
    return pd.DataFrame(rows), pd.DataFrame(sup), obs_support, meta


# -------------------------------------------- main --------------------------------------------

def combined_scenarios(sd1: float):
    sc = [dict(name="null", beta1=0.0, beta2=0.0, rho=1.0),
          dict(name="f=1 (0.263/pt)", beta1=BENCH1, beta2=BENCH2, rho=1.0),
          dict(name="f=2 (0.526/pt)", beta1=2 * BENCH1, beta2=2 * BENCH2, rho=1.0),
          dict(name="0.2/SD", beta1=0.2 / sd1, beta2=0.2 / sd1 * BENCH2 / BENCH1, rho=1.0),
          dict(name="0.4/SD", beta1=0.4 / sd1, beta2=0.4 / sd1 * BENCH2 / BENCH1, rho=1.0),
          dict(name="0.2/SD rho=0.5", beta1=0.2 / sd1, beta2=0.2 / sd1 * BENCH2 / BENCH1, rho=0.5),
          dict(name="0.4/SD rho=0.5", beta1=0.4 / sd1, beta2=0.4 / sd1 * BENCH2 / BENCH1, rho=0.5)]
    return sc


def real_placebos():
    """Real 2015-19 vs 2010-14 placebo (2010-2019 outcomes, primary specification, look-1 dose)
    for RPS and BTOS, with the plan v1.4 section 8 gates: RPS +-0.263 per point; BTOS 'the same
    rule in its own units', i.e. the same standardized tolerance (0.263 x SD of the RPS dose per
    SD of the BTOS dose), converted to points of firm adoption. Also look-2 versions (+-0.198)."""
    c, cov, geo = combined_setup()
    w = c.emp2019.to_numpy(float)
    Mp = Partialler(pd.factorize(c.state)[0], w,
                    c[[f"ai_{v}" for v in L.AI_PRODUCING.values()]].to_numpy())
    g = {y: c[f"lp{y}"] - c[f"lp{y - 1}"] for y in range(2010, 2020)}
    ypl = (sum(g[y] for y in range(2015, 2020)) - sum(g[y] for y in range(2010, 2015))) / 5
    yt = Mp(ypl.to_numpy())
    out = {}
    sd = {k: national_sd(c, k) for k in ("D1", "D2", "B")}
    for k in ("D1", "D2", "B"):
        dt = Mp(c[k].to_numpy())
        out[f"placebo_{k}"] = float((dt @ yt) / (dt @ dt))
        out[f"placebo_{k}_per_sd"] = out[f"placebo_{k}"] * sd[k]
    out.update(sd_D1=sd["D1"], sd_D2=sd["D2"], sd_B=sd["B"],
               gate_rps_l1=BENCH1, gate_rps_l2=BENCH2,
               gate_per_sd_l1=BENCH1 * sd["D1"], gate_per_sd_l2=BENCH2 * sd["D2"],
               gate_btos_l1=BENCH1 * sd["D1"] / sd["B"], gate_btos_l2=BENCH2 * sd["D2"] / sd["B"])
    out["staffing"] = STAFFING["mode"]
    out["sd_D1_cells"] = wsd(c.D1.to_numpy(), w)
    if STAFFING["mode"] == "state":
        # within-industry companion: state and line effects, cells with >= 80% covered mass
        keep = (c.covered >= L.COVER_MIN).to_numpy()
        cw = c[keep].reset_index(drop=True)
        lines_d = pd.get_dummies(cw.line, drop_first=True).to_numpy(float)
        Mw = Partialler(pd.factorize(cw.state)[0], cw.emp2019.to_numpy(float), lines_d)
        ytw = Mw(ypl.to_numpy()[keep])
        for k in ("D1", "D2"):
            dtw = Mw(cw[k].to_numpy())
            out[f"placebo_within_{k}"] = float((dtw @ ytw) / (dtw @ dtw))
            out[f"within_sd_{k}"] = float(np.sqrt((dtw @ dtw) / cw.emp2019.sum()))
        out.update(within_cells=int(keep.sum()), within_emp_share=float(cw.emp2019.sum() / w.sum()),
                   covered_mean_w=float(np.average(c.covered, weights=w)))
    out["pass_rps_l1"] = abs(out["placebo_D1"]) <= BENCH1
    out["pass_rps_l2_2025dose_sameblocks"] = abs(out["placebo_D2"]) <= BENCH2
    out["pass_btos_l1"] = abs(out["placebo_B"]) <= out["gate_btos_l1"]
    out["pass_btos_l2"] = abs(out["placebo_B"]) <= out["gate_btos_l2"]
    return out


def crosswalk():
    """Comparable-industry check for the 6-3-3 panel (2001-2019): for each BEA line, national
    QCEW private employment (sum of the line's codes over states, all disclosed rows) by year,
    the share of state rows present, and the log change at each NAICS-vintage break year
    (2007: NAICS 2002->2007; 2011: ->2012; 2017: ->2017) against the mean absolute change in the
    two neighbouring years. Also BEA SAGDP9 real GDP availability for 2001-2008."""
    q = L.qcew_state_private(2001)
    code_line = {c: line for line, (_, codes) in L.LINES.items() for c in codes}
    allcodes = sorted(set(q.industry_code))
    q = q[q.industry_code.isin(code_line)].copy()
    q["line"] = q.industry_code.map(code_line)
    nat = q.groupby(["line", "year"]).emp.sum().unstack("year")
    present = q.groupby(["line", "year"]).industry_code.nunique().unstack("year")
    rows = []
    for line, (sec, codes) in L.LINES.items():
        r = dict(line=line, sector=sec, codes=" ".join(codes))
        ln = np.log(nat.loc[line].replace(0, np.nan)) if line in nat.index else None
        r["codes_all_years"] = bool(line in present.index and (present.loc[line] == len(codes)).all())
        for by in (2007, 2011, 2017):
            if ln is None:
                r[f"jump{by}"] = np.nan
                continue
            dl = ln.diff()
            nb = np.nanmean(np.abs([dl.get(by - 1, np.nan), dl.get(by + 1, np.nan)]))
            r[f"dlog{by}"] = float(dl.get(by, np.nan))
            r[f"jump{by}"] = float(abs(dl.get(by, np.nan)) - nb)
        rows.append(r)
    old_codes = [c for c in ("516", "5161", "5181", "5182") if c in allcodes]
    g = L.sagdp_real()
    g = g[g.line.isin(L.LINES) & g.year.between(2001, 2008)]
    bea = dict(rows=len(g), share_published=float(g.gdp.notna().mean()))
    return pd.DataFrame(rows), dict(naics2002_info_codes_present=old_codes, bea_2001_2008=bea)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=["combined", "synthetic", "quarterly", "timing", "placebo",
                                     "crosswalk"])
    ap.add_argument("--reps", type=int, default=1000)
    ap.add_argument("--boot", type=int, default=999)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--scenarios", default="")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--inner", default="sector", choices=["sector", "prod"])
    ap.add_argument("--panel", default="v1", choices=list(PANELS))
    ap.add_argument("--samples", default="all,users")
    ap.add_argument("--staffing", default="state", choices=["state", "national"])
    a = ap.parse_args(argv)
    STAFFING["mode"] = a.staffing
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    meta = dict(seed=a.seed, reps=a.reps, boot=a.boot, part=a.part, inner=a.inner, staffing=a.staffing)
    if a.part == "placebo":
        res = real_placebos()
        (out / "placebo_real.json").write_text(json.dumps(res, indent=1, default=str))
        print(json.dumps(res, default=str))
        return
    if a.part == "crosswalk":
        cw, info = crosswalk()
        cw.to_csv(out / "crosswalk_633.csv", index=False)
        (out / "crosswalk_633.json").write_text(json.dumps(info, indent=1, default=str))
        print(cw.round(3).to_string())
        print(json.dumps(info, default=str))
        return
    meta.update(panel=a.panel)
    if a.part in ("combined", "timing"):
        c, cov, geo = combined_setup(a.panel)
        sd1 = national_sd(c, "D1")
        sc = combined_scenarios(sd1)
        if a.scenarios:
            keep = a.scenarios.split(",")
            sc = [s for i, s in enumerate(sc) if str(i) in keep]
        t = time.time()
        df, m = run_combined(a.reps, a.boot, a.seed, sc, inner_variant=a.inner,
                             samples=tuple(a.samples.split(",")), panel=a.panel)
        meta.update(m, seconds=time.time() - t, scenarios=sc)
        tag = f"timing_{a.panel}_B{a.boot}" if a.part == "timing" else \
            f"combined_{a.panel}_{a.inner}_{a.scenarios or 'all'}_B{a.boot}_{a.seed}"
        df.to_parquet(out / f"{tag}.parquet")
    elif a.part == "synthetic":
        t = time.time()
        df, m = run_synthetic(a.reps, a.boot, a.seed)
        meta.update(m, seconds=time.time() - t)
        tag = f"synthetic_{a.seed}"
        df.to_parquet(out / f"{tag}.parquet")
    else:
        t = time.time()
        df, sup, obs, m = run_quarterly(a.reps, a.seed)
        meta.update(m, seconds=time.time() - t)
        tag = f"quarterly_{a.seed}"
        df.to_parquet(out / f"{tag}.parquet")
        sup.to_parquet(out / f"{tag}_support.parquet")
        obs.to_csv(out / f"{tag}_support_observed.csv", index=False)
    (out / f"{tag}.json").write_text(json.dumps(meta, indent=1, default=str))
    print(json.dumps({k: v for k, v in meta.items() if k not in ("blocks", "scenarios")},
                     default=str))


if __name__ == "__main__":
    main()
