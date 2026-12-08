"""P18b look 2: size, coverage and power simulation required by the look-2 pre-registration v3 (validation item 2).

Archived 2015-25 vintage only (151 industries); nothing from 2026 exists or is downloaded. The 2026 column is synthetic.

Design (pre-registration v3, "Validation before the trigger release", item 2; author decisions of 2026-12-08):
  * Noise panel, 2015-2026: archived fitted industry + year effects (joint TWFE with both exposures x year;
    2026 year effect = 2025's) + wild-resampled archived industry residuals (one Webb weight per industry for
    2015-25; 2026 = an independent Webb weight times the industry's 2025 residual) + broad-sector x year shocks
    N(0, (m sigma)^2), m in {1, 2}, sigma from a one-way ANOVA of the archived residuals on sector-year cells
    (the v2 rule). Common random numbers across m.
  * Each panel runs the whole look-2 rule for both exposures: frozen weights (look2_weights_v1.json, reused as
    is, hash-checked), steps 1 and 2, M in {0, 0.5 Mbar}, 12-sector unrestricted wild bootstrap-t (Webb, B per
    panel) studentized by CRV1 and by CRV3 (leave-one-sector-out jackknife, also inside every bootstrap
    statistic), bias-aware critical value c_a(r) = max(q_{1-a}|t*+r|, q_{1-a}|t*-r|), r = b_M / se, alpha 2.5%
    per exposure; the required companion (hiring surge x year + telework x year, producers dropped) on the
    same panel; labels and verdicts per the pre-registration tables.
  * Configurations add a deterministic exposure path to the panel. The estimator and the unrestricted
    bootstrap are linear and the path lies in the span of the event regressors, so a path shifts every
    estimate by the estimator applied to the path and leaves residuals, standard errors and t-draws
    unchanged. The run therefore stores, per panel, the noise-only estimates, both standard errors and the
    critical values, and each configuration is evaluated on all panels by adding its exact path shift
    (verified in the pilot by rebuilding panels with the path added; max abs difference printed).
    Primary: each exposure's path enters its own regression (the truth is each exposure's own event-study
    estimand). Sensitivity ("joint DGP"): both paths are in one outcome, so each regression also picks up
    the other exposure's path through the exposure correlation; truth still = own path. Not used by the
    size rule.

Usage: p18b_look2_sim.py --out DIR [--reps 2000] [--boot 999] [--checks]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LABEL = "look-2 pre-registration v3 validation: size/coverage/power simulation (archived 2015-25 data only)"
WEIGHTS = HERE / "rr_v3_2026-12-08" / "look2_weights_v1.json"
WEIGHTS_SHA = "3140e7f7c4f45f6702fe42fa4c0b2c2f40a37c79bd8ee6ca48387d80f4d0d4ec"
SEED = 20261207
REF = 2022
YEARS = list(range(2015, 2027))
EK = [k for k in YEARS if k != REF]                  # event years, 11
LEADS = list(range(2015, 2020))
EXPOS = ("rps", "eloundou")
SPECS = ("primary", "companion")
STEPS = ("step1", "step2")
MS = ("0.0", "0.5")
MULTS = (1.0, 2.0, 0.0)                                  # 0 = diagnostic only (no sector shocks); not in the size rule
RULE_MULTS = (1.0, 2.0)
TNAME = {"step1": "step1_level_2026", "step2": "step2_excess_increment_2026_minus_2025"}
LVEC = {"step1": {2026: 1.0}, "step2": {2025: -1.0, 2026: 1.0}}
ALPHA = 0.025
SIZE_TOL = 0.075
PRODUCERS = ["3341", "3342", "3343", "3344", "3345", "5111", "5112"]   # NAICS 334/511/518/5415 four-digit codes in the 151
PACE = {"rps": 0.0234, "eloundou": 0.0144}                             # historical excess pace, log points / yr (prereg)
WEBB = np.array([-np.sqrt(1.5), -1.0, -np.sqrt(0.5), np.sqrt(0.5), 1.0, np.sqrt(1.5)])
FIELDS = ("est", "se1", "se3", "c1", "c3", "c1_90", "c3_90")


# ---------------------------------------------------------------- design
class Design:
    """Two-way FE WLS as within-industry demeaning + explicit year dummies (exact FWL; industry FE are nested
    in sectors, so leave-one-sector-out keeps the year effects and drops whole industries)."""

    def __init__(self, cols, wi, sec, nC, T):
        # cols: list of (G,) industry-level variables; each gets x 1[t=k], k != REF. Year dummies first.
        G = len(wi)
        self.G, self.T, self.C = G, T, nC
        yrs = YEARS[:T]
        ek = [k for k in yrs if k != REF]
        blocks = [np.broadcast_to((np.array(yrs) == k).astype(float), (G, T)) for k in yrs[1:]]
        for z in cols:
            for k in ek:
                blocks.append(z[:, None] * (np.array(yrs) == k)[None, :])
        X = np.stack(blocks, axis=-1)
        self.X = X - X.mean(axis=1, keepdims=True)
        self.K = X.shape[-1]
        self.off = T - 1                                    # first event column
        self.wi, self.sec = wi, sec
        self.oh = (sec[:, None] == np.arange(nC)[None, :]).astype(float)
        Xw = self.X * wi[:, None, None]
        self.H = np.einsum("gtk,gtl->kl", Xw, self.X)
        self.Hc = np.einsum("gtk,gtl,gc->ckl", Xw, self.X, self.oh)
        self.Hinv = np.linalg.inv(self.H)
        self.Lc, self.cond = [], []
        for c in range(nC):
            A = self.H - self.Hc[c]
            self.cond.append(float(np.linalg.cond(A)))
            self.Lc.append(np.linalg.inv(A))
        self.Lc = np.array(self.Lc)
        N = G * T
        kint = len(cols) * len(ek)                          # interaction columns (look-1 code's small-sample K)
        self.cfac = nC / (nC - 1) * (N - 1) / (N - (G + T - 1 + kint))
        self.Xw = Xw

    def fit(self, y):
        """y: (..., G, T) raw. Returns beta (..., K), cluster scores (..., C, K)."""
        yd = y - y.mean(axis=-1, keepdims=True)
        b = np.einsum("kl,...l->...k", self.Hinv, np.einsum("gtk,...gt->...k", self.Xw, yd))
        u = yd - np.einsum("gtk,...k->...gt", self.X, b)
        s = np.einsum("gtk,...gt,gc->...ck", self.Xw, u, self.oh)
        return b, s

    def gvec(self, g_event):
        g = np.zeros(self.K)
        g[self.off:self.off + len(g_event)] = g_event
        return g


def fold_q(t, r, alpha):
    """c_alpha(r) over the last axis of t (bootstrap draws); r broadcast."""
    return np.maximum(np.quantile(np.abs(t + r), 1 - alpha, axis=-1), np.quantile(np.abs(t - r), 1 - alpha, axis=-1))


def panel_stats(D, b, s, gs, biases, V):
    """For one design and one panel: est, CRV1/CRV3 se, critical values for each target g.
    V: (B, C) bootstrap sector weights. gs: (n, K). biases: (n,)."""
    C = D.C
    a = gs @ D.Hinv                                         # (n, K)
    ac = np.einsum("ckl,nl->nck", D.Lc, gs)                 # (n, C, K)
    est = gs @ b
    se1 = np.sqrt(D.cfac * ((s @ a.T) ** 2).sum(axis=0))    # (n,)
    se3 = np.sqrt((C - 1) / C * (np.einsum("ck,nck->nc", s, ac) ** 2).sum(axis=1))
    Delta = (V @ s) @ D.Hinv                                # (B, K)
    Sst = V[:, :, None] * s[None] - np.einsum("ckl,bl->bck", D.Hc, Delta)   # (B, C, K)
    num = Delta @ gs.T                                      # (B, n)
    s1 = np.sqrt(D.cfac * (np.einsum("bck,nk->bnc", Sst, a) ** 2).sum(axis=2))
    s3 = np.sqrt((C - 1) / C * (np.einsum("bck,nck->bnc", Sst, ac) ** 2).sum(axis=2))
    t1, t3 = (num / s1).T, (num / s3).T                     # (n, B)
    c1 = fold_q(t1, (biases / se1)[:, None], ALPHA)
    c3 = fold_q(t3, (biases / se3)[:, None], ALPHA)
    c1_90 = fold_q(t1, (biases / se1)[:, None], 0.10)
    c3_90 = fold_q(t3, (biases / se3)[:, None], 0.10)
    return np.stack([est, se1, se3, c1, c3, c1_90, c3_90], axis=-1), (t1, t3)


# ---------------------------------------------------------------- setup
def load_weights():
    raw = WEIGHTS.read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    assert h == WEIGHTS_SHA, f"weights hash {h} != frozen {WEIGHTS_SHA}"
    return json.loads(raw), h


def g_event(w, step):
    g = np.zeros(len(EK))
    g[[EK.index(k) for k in LEADS]] = -np.asarray(w)
    for k, v in LVEC[step].items():
        g[EK.index(k)] += v
    return g


def anova_sigma(u, sec, C):
    T = u.shape[1]
    cells = [u[sec == c, t] for c in range(C) for t in range(T)]
    ns = np.array([len(x) for x in cells])
    means = np.array([x.mean() for x in cells])
    grand = u.mean()
    msb = np.sum(ns * (means - grand) ** 2) / (len(ns) - 1)
    msw = np.sum([((x - x.mean()) ** 2).sum() for x in cells]) / (ns.sum() - len(ns))
    n0 = (ns.sum() - (ns ** 2).sum() / ns.sum()) / (len(ns) - 1)
    return float(np.sqrt(max((msb - msw) / n0, 0.0)))


def setup():
    import p18b_event_study as E                                # noqa: F401
    import p18b_followups as F
    import p18b_v2_inference as V
    W, wh = load_weights()
    panel = V.es_setup()[0]
    assert panel.naics.nunique() == 151 and panel.year.min() == 2015 and panel.year.max() == 2025
    first = panel[panel.year == 2019].sort_values("naics").set_index("naics")
    codes = first.index.tolist()
    cats = sorted(first.bsec.unique())
    sec = np.array([cats.index(s) for s in first.bsec])
    C = len(cats)
    wide_h = panel.pivot_table(index="naics", columns="year", values="Hours worked").loc[codes]
    xh = np.log(wide_h)
    surge = ((xh[2022] - xh[2019]) - (xh[2019] - xh[2016])).to_numpy()
    expo = {ex: first[f"E_{ex}"].to_numpy() for ex in EXPOS}
    tele = first["E_telework"].to_numpy()
    wi = first["w"].to_numpy()
    prod = np.isin(codes, PRODUCERS)
    assert prod.sum() == len(PRODUCERS)
    # archived joint fit: both exposures x year (2015-25), fitted FE and residuals
    m, ek11, _, df = V.es_model(panel, "E_rps", extra=["E_eloundou"])
    df = df.sort_values(["naics", "year"])
    Y = df.y.to_numpy().reshape(m.G, m.T)
    Xraw = np.stack([df[c].to_numpy().reshape(m.G, m.T) for c in m.xcols], axis=-1)
    fe = Y - Xraw @ m.b - m.u                                # alpha_i + lambda_t (exact under FWL)
    assert np.allclose(fe - fe.mean(axis=1, keepdims=True) - (fe - fe.mean(axis=1, keepdims=True)).mean(axis=0), 0, atol=1e-9)
    fe12 = np.c_[fe, fe[:, -1]]                              # lambda_2026 := lambda_2025
    u_arch = m.u                                             # G x 11 (2015-25)
    sigma = anova_sigma(u_arch, sec, C)
    designs, targets = {}, {}
    for ex in EXPOS:
        designs[(ex, "primary")] = Design([expo[ex]], wi, sec, C, 12)
        keep = ~prod
        designs[(ex, "companion")] = Design([expo[ex][keep], surge[keep], tele[keep]], wi[keep], sec[keep], C, 12)
        cell = W["cells"][f"{ex}_wls"]
        sd = F.SD(np.zeros(len(EK)), np.eye(len(EK)), YEARS, REF, [2025, 2026])
        for st in STEPS:
            for mk in MS:
                z = cell["targets"][TNAME[st]]["by_M"][mk]
                g = g_event(z["w"], st)
                nb = float(np.abs(sd.P.T @ g).sum())
                assert abs(nb - z["bias_norm_P_g_l1"]) < 1e-8 * max(1, nb), (ex, st, mk, nb, z["bias_norm_P_g_l1"])
                assert abs(g @ np.array([k - REF for k in EK], float)) < 1e-9
                targets[(ex, st, mk)] = dict(g=g, bias=float(z["worst_case_bias_logpts"]), M=float(z["M_logpts"]),
                                             sd_sector=float(z["sd_sector_logpts"]), sd_industry=float(z["sd_industry_logpts"]))
    Mbar = {ex: W["cells"][f"{ex}_wls"]["Mbar_frozen"] for ex in EXPOS}
    return dict(panel=panel, codes=codes, cats=cats, sec=sec, C=C, surge=surge, expo=expo, tele=tele, wi=wi,
                prod=prod, fe12=fe12, u_arch=u_arch, sigma=sigma, designs=designs, targets=targets, Mbar=Mbar,
                weights_sha=wh, joint_model=m, ek11=ek11)


def target_matrix(S, ex):
    gs, bs = [], []
    for st in STEPS:
        for mk in MS:
            t = S["targets"][(ex, st, mk)]
            gs.append(t["g"])
            bs.append(t["bias"])
    return np.array(gs), np.array(bs)


# ---------------------------------------------------------------- simulation
def noise_panel(S, rng):
    G, C = len(S["wi"]), S["C"]
    v = WEBB[rng.integers(0, 6, size=G)]
    v26 = WEBB[rng.integers(0, 6, size=G)]
    z = rng.standard_normal((C, 12))
    R = np.c_[v[:, None] * S["u_arch"], v26 * S["u_arch"][:, -1]]
    return R, z


def run_rep(S, rng, B, keep_t=False):
    R, z = noise_panel(S, rng)
    V = WEBB[rng.integers(0, 6, size=(B, S["C"]))]
    out = np.zeros((len(MULTS), len(EXPOS), len(SPECS), len(STEPS), len(MS), len(FIELDS)))
    ys = {}
    for im, mult in enumerate(MULTS):
        y = S["fe12"] + R + mult * S["sigma"] * z[S["sec"]]
        ys[mult] = y
        for ie, ex in enumerate(EXPOS):
            gs_e, bs = target_matrix(S, ex)
            for isp, sp in enumerate(SPECS):
                D = S["designs"][(ex, sp)]
                yy = y if sp == "primary" else y[~S["prod"]]
                b, s = D.fit(yy)
                st_, _ = panel_stats(D, b, s, np.array([D.gvec(g) for g in gs_e]), bs, V)
                out[im, ie, isp] = st_.reshape(len(STEPS), len(MS), len(FIELDS))
    return out, (ys, V) if keep_t else None


# ---------------------------------------------------------------- configurations
def configs(S):
    """True paths on the log scale, per exposure: dict year -> beta_t (relative to 2022), plus true targets.
    beta_t = delta_t + excess_t; linear drift (slope irrelevant: the weights remove lines exactly) is zero."""
    L = np.log
    an = {"rps": L(1.086), "eloundou": L(1.055)}            # look-1 2025 analogs above the 2015-19 trend at M = 0
    mde2_elo = L(1.072)                                      # Eloundou step-2 2.5% detectable effect at M = 0 (Table 2)

    def lev(l25, inc):
        return {2023: l25 / 3, 2024: 2 * l25 / 3, 2025: l25, 2026: l25 + inc}

    def curv(ex, sgn):
        h = sgn * 0.5 * S["Mbar"][ex]                        # every second difference centred 2022-2025 = +/- 0.5 Mbar
        return {2023: h, 2024: 3 * h, 2025: 6 * h, 2026: 10 * h}

    zero = {}
    C = {
        "global_null": dict(prereg=True, curvature=False, paths={"rps": (zero, zero), "eloundou": (zero, zero)}),
        "persistence": dict(prereg=True, curvature=False, paths={ex: (lev(an[ex], 0.0), zero) for ex in EXPOS}),
        "one_active": dict(prereg=True, curvature=False, paths={"rps": (zero, zero),
                                                               "eloundou": (lev(an["eloundou"], mde2_elo), zero)}),
        "opposite_signs": dict(prereg=True, curvature=False, paths={"rps": (lev(L(0.945), 0.0), zero),
                                                                   "eloundou": (lev(an["eloundou"], 0.0), zero)}),
        "curvature_up": dict(prereg=True, curvature=True, paths={ex: (zero, curv(ex, +1)) for ex in EXPOS}),
        "curvature_down": dict(prereg=True, curvature=True, paths={ex: (zero, curv(ex, -1)) for ex in EXPOS}),
        "pace": dict(prereg=False, curvature=False, paths={ex: (lev(an[ex], PACE[ex]), zero) for ex in EXPOS}),
    }
    for c in C.values():
        c["truth"] = {}
        for ex, (exc, drift) in c["paths"].items():
            e = lambda k: exc.get(k, 0.0)                    # noqa: E731
            c["truth"][ex] = {"step1": e(2026), "step2": e(2026) - e(2025)}
            c["beta"] = c.get("beta", {})
            c["beta"][ex] = np.array([exc.get(k, 0.0) + drift.get(k, 0.0) for k in EK])
    return C


def path_shift(S, cfg, joint):
    """Exact estimator shift d[ex, spec, step, M] from adding the configured paths to the outcome."""
    d = np.zeros((len(EXPOS), len(SPECS), len(STEPS), len(MS)))
    for ie, ex in enumerate(EXPOS):
        P = np.zeros((len(S["wi"]), 12))
        for ex2 in EXPOS:
            if ex2 != ex and not joint:
                continue
            bt = np.zeros(12)
            bt[[YEARS.index(k) for k in EK]] = cfg["beta"][ex2]
            P += S["expo"][ex2][:, None] * bt[None, :]
        gs_e, _ = target_matrix(S, ex)
        for isp, sp in enumerate(SPECS):
            D = S["designs"][(ex, sp)]
            b, _ = D.fit(P if sp == "primary" else P[~S["prod"]])
            d[ie, isp] = (np.array([D.gvec(g) for g in gs_e]) @ b).reshape(len(STEPS), len(MS))
    return d


# ---------------------------------------------------------------- labels and verdicts
# step labels: codes
PR, P_, BS, NR, N_, U_, U_ABOVE, U_IMP, U_EXCL, NS, NOTOPEN = range(11)
LNAMES = {PR: "Positive, robust", P_: "Positive", BS: "Undetermined, bound-sensitive", NR: "Negative, robust",
          N_: "Negative", U_: "Undetermined", U_ABOVE: "Undetermined; 90% interval above the historical pace",
          U_IMP: "Undetermined, imprecise", U_EXCL: "Undetermined, historical pace excluded",
          NS: "Negative: shortfall against the trend", NOTOPEN: "not opened"}
VNAMES = ["Conflicting", "above trend, with additional divergence, robust", "above trend, with additional divergence",
          "above trend; additional divergence sensitive to the companion", "above trend, robust", "above trend",
          "above trend, not robust to hiring overshoot, telework or AI producers", "below trend",
          "not distinguishable from trend"]


def intervals(arr, stud, shift):
    """arr: (..., step, M, field) noise stats; returns lo/hi at 97.5% per M and the M=0 90% interval."""
    est = arr[..., 0] + shift
    se = arr[..., 1 if stud == 1 else 2]
    c = arr[..., 3 if stud == 1 else 4]
    c90 = arr[..., 5 if stud == 1 else 6]
    return est, est - c * se, est + c * se, est - c90 * se, est + c90 * se


def step1_label(lo, hi):
    a0, b0, a5, b5 = lo[..., 0] > 0, hi[..., 0] < 0, lo[..., 1] > 0, hi[..., 1] < 0
    L = np.full(a0.shape, U_)
    L[a0 & ~a5 & ~b5] = P_
    L[b0 & ~a5 & ~b5] = N_
    L[(a0 & b5) | (b0 & a5)] = BS
    L[a0 & a5] = PR
    L[b0 & b5] = NR
    return L


def step2_label(lo, hi, lo90, hi90, pace, opened):
    a0, b0, a5, b5 = lo[..., 0] > 0, hi[..., 0] < 0, lo[..., 1] > 0, hi[..., 1] < 0
    L = np.full(a0.shape, U_IMP)
    und = ~a0 & ~b0
    L[und & (lo90[..., 0] > pace)] = U_ABOVE
    L[und & (hi90[..., 0] < pace)] = U_EXCL
    L[b0 & ~a5] = NS
    L[a0 & ~a5 & ~b5] = P_
    L[(a0 & b5) | (b0 & a5)] = BS
    L[a0 & a5] = PR
    L[~opened] = NOTOPEN
    return L


def claims(L, lo5_excl_neg):
    """Sign claimed by a step label (+1, -1, 0) and whether the claim relies on 0.5 Mbar (robust)."""
    sgn = np.zeros(L.shape, int)
    sgn[np.isin(L, [PR, P_])] = 1
    sgn[np.isin(L, [NR, N_, NS])] = -1
    rob = np.isin(L, [PR, NR]) | ((L == NS) & lo5_excl_neg)
    return sgn, rob


def false_claim(sgn, rob, truth, curvature):
    tsg = np.sign(truth) if abs(truth) > 1e-12 else 0
    f = (sgn != 0) & (sgn != tsg)
    return f & rob if curvature else f


def evaluate_one(arr, d, cfg, stud):
    """arr: (R, ex, spec, step, M, field) for one shock size; d: (ex, spec, step, M) shift. Returns per-rep
    boolean/int outcomes."""
    est, lo, hi, lo90, hi90 = intervals(arr, stud, d[None])
    R = arr.shape[0]
    o = {}
    L1 = {ex: step1_label(lo[:, ie, 0, 0], hi[:, ie, 0, 0]) for ie, ex in enumerate(EXPOS)}
    pos1 = {ex: np.isin(L1[ex], [PR, P_]) for ex in EXPOS}
    neg1 = {ex: np.isin(L1[ex], [NR, N_]) for ex in EXPOS}
    conflict = (pos1["rps"] & neg1["eloundou"]) | (pos1["eloundou"] & neg1["rps"])
    fam_lab, fam_ver = np.zeros(R, bool), np.zeros(R, bool)
    for ie, ex in enumerate(EXPOS):
        tr = cfg["truth"][ex]
        L2 = step2_label(lo[:, ie, 0, 1], hi[:, ie, 0, 1], lo90[:, ie, 0, 1], hi90[:, ie, 0, 1], PACE[ex], pos1[ex])
        s1, r1 = claims(L1[ex], hi[:, ie, 0, 0, 1] < 0)
        s2, r2 = claims(L2, hi[:, ie, 0, 1, 1] < 0)
        f1 = false_claim(s1, r1, tr["step1"], cfg["curvature"])
        f2 = false_claim(s2, r2, tr["step2"], cfg["curvature"])
        # companion passes (same sign as the positive primary claim, 97.5% interval excludes zero)
        cp0 = {st: lo[:, ie, 1, i, 0] > 0 for i, st in enumerate(STEPS)}
        cpR = {st: (lo[:, ie, 1, i, 0] > 0) & (lo[:, ie, 1, i, 1] > 0) for i, st in enumerate(STEPS)}
        pos2 = np.isin(L2, [PR, P_])
        V = np.full(R, 8)                                   # not distinguishable
        V[neg1[ex]] = 7
        p = pos1[ex]
        V[p & ~cp0["step1"]] = 6
        V[p & cp0["step1"] & ~pos2] = 5
        V[p & cp0["step1"] & ~pos2 & (L1[ex] == PR) & cpR["step1"]] = 4
        V[p & cp0["step1"] & pos2 & ~cp0["step2"]] = 3
        V[p & cp0["step1"] & pos2 & cp0["step2"]] = 2
        V[p & cp0["step1"] & pos2 & cp0["step2"] & (L1[ex] == PR) & (L2 == PR) & cpR["step1"] & cpR["step2"]] = 1
        V[conflict] = 0
        # verdict claims: theta1 > 0 for rows 1-6, theta2 > 0 for rows 1-2, theta1 < 0 for row 7
        robust_v = np.isin(V, [1, 4])
        t1, t2 = tr["step1"], tr["step2"]
        fv = (np.isin(V, [1, 2, 3, 4, 5, 6]) & (not t1 > 1e-12)) | (np.isin(V, [1, 2]) & (not t2 > 1e-12)) | ((V == 7) & (not t1 < -1e-12))
        if cfg["curvature"]:
            fv = fv & robust_v
        # coverage (97.5%) of each target at each M where the path satisfies that M
        cov = {}
        for i, st in enumerate(STEPS):
            th = tr[st]
            for j, mk in enumerate(MS):
                if mk == "0.0" and cfg["curvature"]:
                    continue
                cov[f"{st}|M{mk}"] = (lo[:, ie, 0, i, j] <= th) & (th <= hi[:, ie, 0, i, j])
                cov[f"companion|{st}|M{mk}"] = (lo[:, ie, 1, i, j] <= th) & (th <= hi[:, ie, 1, i, j])
        o[ex] = dict(L1=L1[ex], L2=L2, false1=f1, false2=f2, false_any=f1 | f2, verdict=V, false_verdict=fv,
                     opened=pos1[ex], pos2_open=pos2, cov=cov)
        fam_lab |= f1 | f2
        fam_ver |= fv
    o["fam_false_label"], o["fam_false_verdict"] = fam_lab, fam_ver
    return o


def cp_ci(k, n, a=0.05):
    lo = 0.0 if k == 0 else stats.beta.ppf(a / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - a / 2, k + 1, n - k)
    return [float(lo), float(hi)]


def rate(x):
    x = np.asarray(x, bool)
    k, n = int(x.sum()), int(x.size)
    return dict(k=k, n=n, rate=k / n if n else float("nan"), ci95=cp_ci(k, n) if n else None)


def evaluate(S, arr):
    """arr: (R, mult, ex, spec, step, M, field)."""
    C = configs(S)
    res = dict(configs={}, mde80={}, size_rule={})
    for joint in (False, True):
        for cn, cfg in C.items():
            d = path_shift(S, cfg, joint)
            key = cn + ("|joint_dgp" if joint else "")
            res["configs"][key] = dict(prereg=cfg["prereg"] and not joint, curvature=cfg["curvature"],
                                       truth={ex: {k: float(v) for k, v in t.items()} for ex, t in cfg["truth"].items()},
                                       shift_primary={ex: d[ie, 0].tolist() for ie, ex in enumerate(EXPOS)}, cells={})
            for im, mult in enumerate(MULTS):
                for stud in (1, 3):
                    o = evaluate_one(arr[:, im], d, cfg, stud)
                    cell = dict(fam_false_label=rate(o["fam_false_label"]), fam_false_verdict=rate(o["fam_false_verdict"]))
                    for ex in EXPOS:
                        x = o[ex]
                        cell[ex] = dict(
                            false_label_step1=rate(x["false1"]), false_label_step2=rate(x["false2"]),
                            false_label_any=rate(x["false_any"]), false_verdict=rate(x["false_verdict"]),
                            step2_opened=rate(x["opened"]),
                            step2_positive_given_opened=rate(x["pos2_open"][x["opened"]]),
                            step2_positive_uncond=rate(x["pos2_open"] & x["opened"]),
                            step1_labels={LNAMES[k]: int((x["L1"] == k).sum()) for k in np.unique(x["L1"])},
                            step2_labels={LNAMES[k]: int((x["L2"] == k).sum()) for k in np.unique(x["L2"])},
                            verdicts={VNAMES[k]: int((x["verdict"] == k).sum()) for k in np.unique(x["verdict"])},
                            coverage={k: rate(v) for k, v in x["cov"].items()})
                    res["configs"][key]["cells"][f"m{mult:g}|CRV{stud}"] = cell
    # 80%-power detectable effects (true bias zero, no gate): smallest theta with P(lower end > 0) >= 0.8
    for im, mult in enumerate(MULTS):
        for stud in (1, 3):
            for ie, ex in enumerate(EXPOS):
                for isp, sp in enumerate(SPECS):
                    for i, st in enumerate(STEPS):
                        for j, mk in enumerate(MS):
                            a = arr[:, im, ie, isp, i, j]
                            need = a[:, 3 if stud == 1 else 4] * a[:, 1 if stud == 1 else 2] - a[:, 0]
                            q = float(np.quantile(need, 0.80))
                            res["mde80"][f"m{mult:g}|CRV{stud}|{ex}|{sp}|{st}|M{mk}"] = dict(logpts=q, pct=float(100 * np.expm1(q)))
    # pre-registered size rule
    for stud in (1, 3):
        worst = None
        for key, c in res["configs"].items():
            if not c["prereg"]:
                continue
            for mult in RULE_MULTS:
                r = c["cells"][f"m{mult:g}|CRV{stud}"]["fam_false_label"]
                if worst is None or r["rate"] > worst[2]["rate"]:
                    worst = (key, mult, r)
        res["size_rule"][f"CRV{stud}"] = dict(max_fam_false_label=worst[2], at=f"{worst[0]}, shock x{worst[1]:g}",
                                              passes=bool(worst[2]["rate"] <= SIZE_TOL))
    s1, s3 = res["size_rule"]["CRV1"]["passes"], res["size_rule"]["CRV3"]["passes"]
    res["size_rule"]["chosen"] = "CRV1" if s1 else ("CRV3" if s3 else "none: look 2 descriptive, no labels or verdicts")
    res["size_rule"]["rule"] = ("CRV1 if its simulated familywise false-label rate is <= 7.5% in every pre-registered "
                                "configuration and both shock sizes; else CRV3 if so; else descriptive (point rates)")
    return res


# ---------------------------------------------------------------- checks (archived 2015-25 data)
def checks(S, B):
    """Reference checks on the archived panel: beta, CRV1 SE and bootstrap-t draws against the look-1 code
    (p18b_rr_sector.BT / sector_draws, same RNG stream); CRV3 against brute-force leave-one-sector-out
    re-estimation; path-shift invariance on full simulated panels."""
    import p18b_event_study as E
    import p18b_rr_sector as R
    import p18b_v2_inference as V
    out = {}
    panel = S["panel"]
    rng = np.random.default_rng(1)
    for ex in EXPOS:
        m, ek, _, df = V.es_model(panel, f"E_{ex}")
        D = Design([S["expo"][ex]], S["wi"], S["sec"], S["C"], 11)
        Y = df.sort_values(["naics", "year"]).y.to_numpy().reshape(m.G, m.T)
        b, s = D.fit(Y)
        dbeta = float(np.abs(b[D.off:] - m.b).max())
        inds = df.groupby("naics", sort=True).bsec.first()
        cats = sorted(inds.unique())
        assert cats == S["cats"]
        onehot = (inds.to_numpy()[:, None] == np.array(cats)[None, :]).astype(float)
        db, scd = R.sector_draws(m, onehot, B)
        bt = R.BT(m, onehot, db, scd)
        gs = rng.standard_normal((3, len(ek)))
        # same bootstrap weights as sector_draws
        r2 = np.random.default_rng(E.SEED)
        Vb = np.concatenate([WEBB[r2.integers(0, 6, size=(min(500, B - s0), S["C"]))] for s0 in range(0, B, 500)])
        st_, (t1, t3) = panel_stats(D, b, s, np.array([D.gvec(g) for g in gs]), np.zeros(3), Vb)
        se_ref = np.array([float(np.sqrt(bt.cfac * ((bt.sc0 @ g) ** 2).sum())) for g in gs])
        t_ref = np.stack([(bt.db @ g) / np.sqrt(bt.cfac * ((bt.sc @ g) ** 2).sum(axis=1)) for g in gs])
        # CRV3 brute force
        b_lo = []
        for c in cats:
            mm, _, _, _ = V.es_model(panel[panel.bsec != c], f"E_{ex}")
            b_lo.append(mm.b)
        b_lo = np.array(b_lo)
        se3_bf = np.sqrt((S["C"] - 1) / S["C"] * (((b_lo - m.b) @ gs.T) ** 2).sum(axis=0))
        out[ex] = dict(max_abs_beta_diff=dbeta, max_rel_se1_diff=float(np.abs(st_[:, 1] / se_ref - 1).max()),
                       max_abs_tdraw_crv1_diff=float(np.abs(t1 - t_ref).max()),
                       max_rel_se3_diff_vs_bruteforce=float(np.abs(st_[:, 2] / se3_bf - 1).max()),
                       se3_over_se1=[float(x) for x in st_[:, 2] / st_[:, 1]])
    # leave-one-sector-out conditioning of the 2026 designs
    out["loso_max_cond"] = {f"{ex}|{sp}": max(S["designs"][(ex, sp)].cond) for ex in EXPOS for sp in SPECS}
    # shift invariance: rebuild two simulated panels with each configuration's path added
    C = configs(S)
    mx = 0.0
    for r in range(2):
        rr = np.random.default_rng([SEED, 999_000 + r])
        R0, z = noise_panel(S, rr)
        Vb = WEBB[rr.integers(0, 6, size=(B, S["C"]))]
        for cn, cfg in C.items():
            d = path_shift(S, cfg, False)
            for ie, ex in enumerate(EXPOS):
                bt_ = np.zeros(12)
                bt_[[YEARS.index(k) for k in EK]] = cfg["beta"][ex]
                y = S["fe12"] + R0 + S["sigma"] * z[S["sec"]]
                gs_e, bs = target_matrix(S, ex)
                for isp, sp in enumerate(SPECS):
                    Dd = S["designs"][(ex, sp)]
                    yy0 = y if sp == "primary" else y[~S["prod"]]
                    P = (S["expo"][ex][:, None] * bt_[None, :])
                    yy1 = yy0 + (P if sp == "primary" else P[~S["prod"]])
                    G = np.array([Dd.gvec(g) for g in gs_e])
                    a0, _ = panel_stats(Dd, *Dd.fit(yy0), G, bs, Vb)
                    a1, _ = panel_stats(Dd, *Dd.fit(yy1), G, bs, Vb)
                    a0[:, 0] += d[ie, isp].reshape(-1)
                    mx = max(mx, float(np.abs(a0 - a1).max()))
    out["max_abs_diff_shift_vs_rebuilt_panel"] = mx
    return out


# ---------------------------------------------------------------- main
def jdump(o, p):
    p.write_text(json.dumps(o, indent=1, default=float))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--reps", type=int, default=2000)
    ap.add_argument("--boot", type=int, default=999)
    ap.add_argument("--checks", action="store_true")
    ap.add_argument("--ckpt", type=int, default=100)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    S = setup()
    meta = dict(label=LABEL, reps=a.reps, boot=a.boot, seed=SEED, weights=str(WEIGHTS.relative_to(HERE.parents[2])),
                weights_sha256=S["weights_sha"], sigma_sector_year_logpts=S["sigma"], n_industries=len(S["wi"]),
                n_companion=int((~S["prod"]).sum()), clusters=S["C"], sectors=S["cats"], producers=PRODUCERS,
                Mbar=S["Mbar"], pace=PACE, alpha_per_exposure=ALPHA, size_tolerance=SIZE_TOL,
                fields=FIELDS, axes=["rep", "shock_mult", "exposure", "spec", "step", "M", "field"],
                exposures=EXPOS, specs=SPECS, steps=STEPS, Ms=MS, mults=MULTS,
                targets={f"{ex}|{st}|M{mk}": dict(g=S["targets"][(ex, st, mk)]["g"].tolist(),
                                                  worst_case_bias=S["targets"][(ex, st, mk)]["bias"],
                                                  frozen_sd_sector=S["targets"][(ex, st, mk)]["sd_sector"],
                                                  frozen_sd_industry=S["targets"][(ex, st, mk)]["sd_industry"])
                         for ex in EXPOS for st in STEPS for mk in MS})
    print(f"setup {time.time() - t0:.0f}s sigma={S['sigma']:.5f}", flush=True)
    if a.checks:
        meta["checks"] = checks(S, a.boot)
        print("checks", json.dumps(meta["checks"]), flush=True)
    jdump(meta, a.out / "meta.json")
    arr = np.zeros((a.reps, len(MULTS), len(EXPOS), len(SPECS), len(STEPS), len(MS), len(FIELDS)))
    t1 = time.time()
    for r in range(a.reps):
        arr[r], _ = run_rep(S, np.random.default_rng([SEED, r]), a.boot)
        if (r + 1) % a.ckpt == 0 or r + 1 == a.reps:
            np.savez_compressed(a.out / "stats.npz", arr=arr[:r + 1])
            el = time.time() - t1
            print(f"rep {r + 1}/{a.reps} {el:.0f}s eta {el / (r + 1) * (a.reps - r - 1):.0f}s", flush=True)
    res = evaluate(S, arr)
    res["meta"] = meta
    res["runtime_s"] = time.time() - t0
    jdump(res, a.out / "results.json")
    print(f"done {time.time() - t0:.0f}s; size rule: {res['size_rule']['chosen']}", flush=True)


if __name__ == "__main__":
    main()
