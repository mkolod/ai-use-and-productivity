"""P18b look 2: validation of the RESTRICTED wild cluster bootstrap (null imposed), CRV1 and CRV3, by test inversion.

Amendment context (author decision 2026-12-08, binding): the pre-registered UNRESTRICTED wild cluster bootstrap failed its
own size check (look2_sim_2026-12-08, commit 3e1b5678: familywise 12.5% CRV1, 10.8% CRV3 at a 5% target). Before any
2026 data exist, look 2 is amended to the restricted bootstrap (12 broad sectors, Webb weights). Frozen weights
(look2_weights_v1.json) and the 7.5% size tolerance are unchanged. Archived 2015-25 vintage only; 2026 is synthetic.

Interval (written into prereg v4 before this run):
  For a target theta = g'beta with estimate th, standard error s (CRV1 or CRV3 on the original data), worst-case bias b
  (= 0 at M = 0) and r = b / s: a candidate theta0 is ACCEPTED iff |th - theta0| / s <= c(theta0), where
      c(theta0) = max over u in [-r, r] of Q_{1-a}( |t*(theta0) + u| ),
  t*(theta0) are the B restricted-bootstrap t statistics with the null g'beta = theta0 imposed (restricted WLS fit,
  restricted residuals, sector-level Webb multipliers, re-estimation, (g'beta* - theta0) / se*(same studentization)),
  and Q_{1-a} is the ceil((1-a)B)-th order statistic. The maximum over the whole interval [-r, r] is computed exactly
  (lower envelope of V-shaped functions; see envelope_max). The interval is the set of accepted theta0, reported as its
  hull [lo, hi] (non-convexity is flagged and counted). At M = 0 this is the usual restricted bootstrap-t inversion.

Cross-section shortcut (exact): with time-invariant regressors interacted with every year and a balanced panel, the
panel two-way FE WLS estimate of g'beta equals the WLS slope on E_i of Y_i = sum_t gfull_t y_it (gfull_2022 =
-sum of the event weights) on (1, E_i [, Surge_i, Tele_i]) over industries, with identical CRV1 (panel small-sample
factor) and leave-one-sector-out CRV3; the sector wild bootstrap maps one-to-one. Verified in --checks against the
panel code of p18b_look2_sim.py (itself verified against the look-1 code) and against a brute-force panel restricted
bootstrap.

Noise designs (per Review A round 3, item 3): archived industry residuals from the joint TWFE fit, with the
sector-year weighted cell means removed (so sector shocks are not counted twice), wild-resampled with one Webb weight
per industry over 2015-25; plus broad-sector x year shocks N(0, (m sigma)^2), m in {1, 2}, sigma from the ANOVA of
the archived residuals.
  * "archived" persistence: sector shocks AR(1) with rho = 0.8 (the archived sector-cell lag-1 autocorrelation, 0.51
    over 11 years, matches rho = 0.8 after small-sample bias); 2026 industry residual = the industry's own 2015-25
    weight x its 2025 residual (archived industry lag-1 autocorrelation 0.59 matches rho near 1).
  * "weak" persistence: iid sector shocks (rho = 0); 2026 industry residual = an independent Webb weight x its 2025
    residual (the v3 rule).
Configurations: exposure paths built jointly (Review A item 1): outcome += sum_e X_ie a_e(t), a(t) = C^-1 D m(t),
C = X'WX of the weighted-centred IQR-scaled exposures, D = diag(C), so each separate weighted regression has the
intended marginal slope path m_e(t). Truths are verified on the noiseless panel.

Size rule (pre-registered, unchanged; confirmation added before this run): a studentization passes if its familywise
false-label rate (point estimate) is <= 7.5% in every pre-registered null configuration, both shock sizes and both
persistence designs, on the main seed (20261207) AND on the predeclared confirmation seed (20261208). CRV1 if it
passes; else CRV3 if it passes; else look 2 is descriptive.

Usage: p18b_look2_wcr.py --out DIR [--seed 20261207] [--reps 2000] [--boot 999] [--checks]
       p18b_look2_wcr.py --borderline MAINDIR --out DIR [--n 120] [--boot 9999]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_look2_sim as L  # noqa: E402

LABEL = "look-2 validation of the restricted wild cluster bootstrap (test inversion), archived 2015-25 data only"
SEED_MAIN, SEED_CONFIRM = 20261207, 20261208
ALPHA, ALPHA90 = 0.025, 0.10
SIZE_TOL = 0.075
DESIGNS = (("archived", 0.8, 1.0), ("archived", 0.8, 2.0), ("weak", 0.0, 1.0), ("weak", 0.0, 2.0))
DNAME = [f"{p}|rho{rho:g}|m{m:g}" for p, rho, m in DESIGNS]
EXPOS, SPECS, STEPS, MS = L.EXPOS, L.SPECS, L.STEPS, L.MS
WEBB = L.WEBB
FIELDS = ("est", "se1", "se3", "lo1", "hi1", "lo3", "hi3", "lo1_90", "hi1_90", "lo3_90", "hi3_90",
          "cgain1", "cgain3", "ncx1", "ncx3")
NCOARSE, NBISECT = 16, 24
# v4.2 switches (author decisions 2026-12-08, round-4 Review B): defaults reproduce the v4 (v1-weights) run exactly.
COMP90 = False                     # companion passes on its 90% interval (at each step and M) instead of 97.5%
WEIGHTS_V2 = None                  # (path, sha256) of look2_weights_v2.json; primary arrays = its primary_2015_19 cells


def use_v2(path, sha):
    """Switch to weights v2 and the 90% companion bar (must be called before setup())."""
    global COMP90, WEIGHTS_V2
    COMP90, WEIGHTS_V2 = True, (Path(path), sha)

    def load_v2():
        raw = Path(path).read_bytes()
        h = hashlib.sha256(raw).hexdigest()
        assert h == sha, f"weights v2 hash {h} != {sha}"
        Wj = json.loads(raw)
        for c in Wj["cells"].values():
            c["targets"] = c["targets"]["primary_2015_19"]
            for t in c["targets"].values():
                for z in t["by_M"].values():                     # field names of v1 (informational only)
                    z["sd_sector_logpts"] = z["sd_sector_bootstrap_logpts"]
        return Wj, h
    L.load_weights = load_v2


def mstat(alpha, B):
    m = int(np.ceil(round((1 - alpha) * B, 9)))
    return m, B - m + 1


# ---------------------------------------------------------------- envelope: exact max over u of Q(|t+u|)
def envelope_max(a, b, r):
    """a = upper order stats t_(m-1+j), b = -lower order stats -t_(j), j = 0..J-1 (last axis); r >= 0 (broadcast).
    Q_{1-a}(|t+u|) = min_j max(a_j + u, b_j - u). Returns (max over u in [-r, r], value at u = +/-r max)."""
    us = (b - a) / 2
    o = np.argsort(us, axis=-1)
    us = np.take_along_axis(us, o, -1)
    a_s, b_s = np.take_along_axis(a, o, -1), np.take_along_axis(b, o, -1)
    J = a.shape[-1]
    inf = np.full(a.shape[:-1] + (1,), np.inf)
    alpha_k = np.concatenate([inf, np.minimum.accumulate(a_s, axis=-1)], -1)          # min over s < k
    beta_k = np.concatenate([np.flip(np.minimum.accumulate(np.flip(b_s, -1), axis=-1), -1), inf], -1)  # s >= k
    lo_k = np.concatenate([-inf, us], -1)
    hi_k = np.concatenate([us, inf], -1)
    rr = np.asarray(r, float)[..., None]
    lo_c, hi_c = np.maximum(lo_k, -rr), np.minimum(hi_k, rr)
    with np.errstate(invalid="ignore"):
        uc = np.where(np.isinf(alpha_k), -np.inf, np.where(np.isinf(beta_k), np.inf, (beta_k - alpha_k) / 2))
    uc = np.clip(uc, lo_c, hi_c)
    val = np.minimum(alpha_k + uc, beta_k - uc)
    val = np.where(lo_c <= hi_c, val, -np.inf)
    full = val.max(-1)
    g = lambda u: np.min(np.maximum(a + u, b - u), axis=-1)  # noqa: E731
    r0 = np.asarray(r, float)
    end = np.maximum(g(r0[..., None]), g(-r0[..., None]))
    assert J >= 1
    return full, end


def tails(t, alpha):
    B = t.shape[-1]
    m, J = mstat(alpha, B)
    p = np.partition(t, [J - 1, m - 1], axis=-1)
    lo = np.sort(p[..., :J], axis=-1)
    hi = np.sort(p[..., m - 1:], axis=-1)
    return hi, -lo


# ---------------------------------------------------------------- cross-section structures
class XS:
    """Cross-sectional WLS for one (exposure, spec): rows = industries kept, cols = (1, E [, Surge, Tele])."""

    def __init__(self, cols, wi, sec, C, cfac):
        n = len(wi)
        self.X = np.column_stack([np.ones(n)] + list(cols))
        self.w, self.sec, self.C, self.cfac = wi, sec, C, cfac
        self.oh = (sec[:, None] == np.arange(C)[None, :]).astype(float)
        XtW = (self.X * wi[:, None]).T
        self.inv = np.linalg.inv(XtW @ self.X)
        self.h = (self.inv @ XtW)[1]                                       # theta = h . Y
        self.Mres = np.eye(n) - self.X @ self.inv @ XtW                    # residual maker
        self.mvec = self.X @ self.inv[:, 1] / self.inv[1, 1]              # restricted-residual direction
        self.Hc = self.oh.T * self.h[None, :]                              # (C, n)
        self.K1 = self.Hc @ self.Mres                                      # scores of residuals of any vector
        J = np.zeros((C, n))
        self.cond = []
        for c in range(C):
            k = sec != c
            Xk = self.X[k]
            A = (Xk * wi[k, None]).T @ Xk
            self.cond.append(float(np.linalg.cond(A)))
            hc = np.zeros(n)
            hc[k] = (np.linalg.inv(A) @ (Xk * wi[k, None]).T)[1]
            J[c] = hc - self.h
        self.J = J

    def stats(self, Y, V):
        """Y: (n, T) target-transformed outcomes; V: (B, C) sector multipliers. Returns est, CRV1/CRV3 se and the
        pieces of the restricted bootstrap t, affine in d = est - theta0: numerator A + d Bc, squared score sum
        P0 + 2 d P1 + d^2 P2 (times fac), per studentization."""
        est = self.h @ Y
        e = self.Mres @ Y
        se1 = np.sqrt(self.cfac * ((self.Hc @ e) ** 2).sum(0))
        se3 = np.sqrt((self.C - 1) / self.C * ((self.J @ Y) ** 2).sum(0))
        A = V @ (self.Hc @ e)                                              # (B, T)
        Bc = V @ (self.Hc @ self.mvec)                                     # (B,)
        out = dict(est=est, se1=se1, se3=se3, A=A, Bc=Bc)
        for tag, Kmat, fac in (("1", self.K1, self.cfac), ("3", self.J, (self.C - 1) / self.C)):
            Ze = np.einsum("ia,ci,it->act", self.oh, Kmat, e)
            Zm = np.einsum("ia,ci,i->ac", self.oh, Kmat, self.mvec)
            p = np.einsum("ba,act->bct", V, Ze)
            q = V @ Zm                                                     # (B, C)
            out["P0" + tag] = (p ** 2).sum(1)
            out["P1" + tag] = np.einsum("bct,bc->bt", p, q)
            out["P2" + tag] = (q ** 2).sum(1)
            out["fac" + tag] = fac
        return out


def tstar(A, Bc, P0, P1, P2, fac, d):
    """Restricted bootstrap t at offset d = th - theta0 (broadcast over trailing draw axis)."""
    return (A + d * Bc) / np.sqrt(fac * (P0 + 2 * d * P1 + d * d * P2))


def invert(A, Bc, P0, P1, P2, fac, se, r, alpha):
    """Vectorised test inversion. Leading axis N tests, trailing axis B draws (Bc, P2 may be (N, B)).
    Returns Dpos (>0), Dneg (<0) hull ends in units of se (lo = est - se Dpos, hi = est - se Dneg), non-convex flag."""
    N, B = A.shape
    m, _ = mstat(alpha, B)
    det = np.maximum(P0 * P2 - P1 ** 2, 1e-300)
    Tmax = np.sqrt((A ** 2 * P2 - 2 * A * Bc * P1 + Bc ** 2 * P0) / det / fac)
    Dmax = 1.05 * (r + np.partition(Tmax, m - 1, axis=-1)[:, m - 1]) + 1.0

    def accept(D):                                           # D: (N, k)
        d = (se[:, None] * D)[..., None]
        t = tstar(A[:, None], Bc[:, None], P0[:, None], P1[:, None], P2[:, None], fac[:, :, None], d)
        a, b = tails(t, alpha)
        c, _ = envelope_max(a, b, np.broadcast_to(r[:, None], D.shape))
        return np.abs(D) <= c

    ends, ncx = [], np.zeros(N, bool)
    for sgn in (1.0, -1.0):
        grid = sgn * Dmax[:, None] * np.arange(1, NCOARSE + 1)[None, :] / NCOARSE
        acc = accept(grid)
        assert not acc[:, -1].any(), "acceptance at Dmax"
        k = np.where(acc.any(1), NCOARSE - 1 - np.argmax(acc[:, ::-1], axis=1), -1)   # last accepted index
        ncx |= np.array([(~acc[i, :k[i]]).any() if k[i] > 0 else False for i in range(N)])
        left = np.where(k >= 0, np.take_along_axis(grid, np.maximum(k, 0)[:, None], 1)[:, 0], 0.0)
        right = np.take_along_axis(grid, (k + 1)[:, None], 1)[:, 0]
        for _ in range(NBISECT):
            mid = (left + right) / 2
            ok = accept(mid[:, None])[:, 0]
            left, right = np.where(ok, mid, left), np.where(ok, right, mid)
        ends.append(left)
    return ends[0], ends[1], ncx


def cgain(A, Bc, P0, P1, P2, fac, se, est, r, alpha):
    """Full-interval max over endpoint max of the critical value, for the test of theta0 = 0."""
    t = tstar(A, Bc, P0, P1, P2, fac, est[:, None])
    a, b = tails(t, alpha)
    full, end = envelope_max(a, b, r)
    return full / end - 1


# ---------------------------------------------------------------- setup
def gfull_of(g_event):
    gt = np.zeros(12)
    gt[[L.YEARS.index(k) for k in L.EK]] = g_event
    gt[L.YEARS.index(L.REF)] = -g_event.sum()
    return gt


def setup():
    S = L.setup()
    sec, wi, C = S["sec"], S["wi"], S["C"]
    u = S["u_arch"]
    cm = np.array([[np.average(u[sec == c, t], weights=wi[sec == c]) for t in range(u.shape[1])] for c in range(C)])
    S["u_within"] = u - cm[sec]
    S["xs"], S["G"], S["bias"] = {}, {}, {}
    for ex in EXPOS:
        keep = ~S["prod"]
        S["xs"][(ex, "primary")] = XS([S["expo"][ex]], wi, sec, C, S["designs"][(ex, "primary")].cfac)
        S["xs"][(ex, "companion")] = XS([S["expo"][ex][keep], S["surge"][keep], S["tele"][keep]], wi[keep], sec[keep], C,
                                        S["designs"][(ex, "companion")].cfac)
        gs, bs = L.target_matrix(S, ex)                     # order: (step1,M0),(step1,M.5),(step2,M0),(step2,M.5)
        S["G"][ex] = np.array([gfull_of(g) for g in gs]).T  # (12, 4)
        S["bias"][ex] = bs
    # joint-path construction
    X = np.column_stack([S["expo"][e] - np.average(S["expo"][e], weights=wi) for e in EXPOS])
    Cm = (X * wi[:, None]).T @ X
    S["Xc"], S["Amap"] = X, np.linalg.solve(Cm, np.diag(np.diag(Cm)))   # a = C^-1 D m
    return S


def noise_panels(S, r, seed, B):
    rp = np.random.default_rng([seed, r, 0])
    rv = np.random.default_rng([seed, r, 1])
    G, C, sec = len(S["wi"]), S["C"], S["sec"]
    v = WEBB[rp.integers(0, 6, size=G)]
    v26 = WEBB[rp.integers(0, 6, size=G)]
    z = rp.standard_normal((C, 12))
    V = WEBB[rv.integers(0, 6, size=(B, C))]
    uw = S["u_within"]
    R = {"archived": np.c_[v[:, None] * uw, v * uw[:, -1]], "weak": np.c_[v[:, None] * uw, v26 * uw[:, -1]]}
    zz = {0.0: z}
    z8 = z.copy()
    for k in range(1, 12):
        z8[:, k] = 0.8 * z8[:, k - 1] + 0.6 * z[:, k]
    zz[0.8] = z8
    ys = [S["fe12"] + R[p] + m * S["sigma"] * zz[rho][sec] for p, rho, m in DESIGNS]
    return ys, V


def rep_stats(S, ys, V, with_gain=True):
    """Returns (n_design, ex, spec, step, M, field)."""
    out = np.full((len(ys), len(EXPOS), len(SPECS), len(STEPS), len(MS), len(FIELDS)), np.nan)
    jobs = []                                    # collect tests for vectorised inversion
    for idd, y in enumerate(ys):
        for ie, ex in enumerate(EXPOS):
            for isp, sp in enumerate(SPECS):
                X = S["xs"][(ex, sp)]
                yy = y if sp == "primary" else y[~S["prod"]]
                st = X.stats(yy @ S["G"][ex], V)
                for it in range(4):
                    i, j = divmod(it, 2)
                    o = out[idd, ie, isp, i, j]
                    o[0], o[1], o[2] = st["est"][it], st["se1"][it], st["se3"][it]
                    for s in ("1", "3"):
                        se = st["se" + s][it]
                        rr = S["bias"][ex][it] / se
                        pieces = (st["A"][:, it], st["Bc"], st["P0" + s][:, it], st["P1" + s][:, it], st["P2" + s],
                                  st["fac" + s], se, rr, st["est"][it])
                        jobs.append(((idd, ie, isp, i, j), s, ALPHA, pieces))
                        if j == 0 or (COMP90 and sp == "companion"):
                            jobs.append(((idd, ie, isp, i, j), s, ALPHA90, pieces))
    for alpha in (ALPHA, ALPHA90):
        for s in ("1", "3"):
            sel = [jb for jb in jobs if jb[2] == alpha and jb[1] == s]
            P = sel[0][3]
            fac = P[5]
            A = np.array([jb[3][0] for jb in sel])
            Bc = np.array([jb[3][1] for jb in sel])
            P0 = np.array([jb[3][2] for jb in sel])
            P1 = np.array([jb[3][3] for jb in sel])
            P2 = np.array([jb[3][4] for jb in sel])
            facs = np.array([jb[3][5] for jb in sel])[:, None]
            se = np.array([jb[3][6] for jb in sel])
            rr = np.array([jb[3][7] for jb in sel])
            est = np.array([jb[3][8] for jb in sel])
            Dp, Dn, ncx = invert(A, Bc, P0, P1, P2, facs, se, rr, alpha)
            lo, hi = est - se * Dp, est - se * Dn
            if alpha == ALPHA:
                fl, fh = FIELDS.index("lo" + s), FIELDS.index("hi" + s)
                gain = cgain(A, Bc, P0, P1, P2, facs, se, est, rr, alpha) if with_gain else np.full(len(sel), np.nan)
            else:
                fl, fh = FIELDS.index("lo" + s + "_90"), FIELDS.index("hi" + s + "_90")
            for n_, jb in enumerate(sel):
                o = out[jb[0]]
                o[fl], o[fh] = lo[n_], hi[n_]
                if alpha == ALPHA:
                    o[FIELDS.index("cgain" + s)] = gain[n_]
                    o[FIELDS.index("ncx" + s)] = float(ncx[n_])
    return out


# ---------------------------------------------------------------- configurations (joint construction)
def configs(S):
    base = L.configs(S)                                     # excess and drift paths per exposure (log points)
    import p18b_followups as F
    sd = F.SD(np.zeros(len(L.EK)), np.eye(len(L.EK)), L.YEARS, L.REF, [2025, 2026])
    C = {}
    for k, c in base.items():
        C[k] = dict(prereg=c["prereg"], curvature=c["curvature"],
                    exc={e: np.array([c["paths"][e][0].get(t, 0.0) for t in L.EK]) for e in EXPOS},
                    drift={e: np.array([c["paths"][e][1].get(t, 0.0) for t in L.EK]) for e in EXPOS})
    for st in STEPS:
        for sgn in (1, -1):
            dr = {}
            for e in EXPOS:
                t = S["targets"][(e, st, "0.5")]
                dr[e] = sd.P @ (sgn * t["M"] * np.sign(sd.P.T @ t["g"]))
            C[f"attain_{st}_{'pos' if sgn > 0 else 'neg'}"] = dict(
                prereg=True, curvature=True, exc={e: np.zeros(len(L.EK)) for e in EXPOS}, drift=dr)
    for c in C.values():
        c["m"] = {e: c["exc"][e] + c["drift"][e] for e in EXPOS}
        i25, i26 = L.EK.index(2025), L.EK.index(2026)
        c["truth"] = {e: {"step1": float(c["exc"][e][i26]), "step2": float(c["exc"][e][i26] - c["exc"][e][i25]),
                          "raw_increment": float(c["m"][e][i26] - c["m"][e][i25]),
                          "drift_2026": float(c["drift"][e][i26]),
                          "max_abs_second_diff_drift": float(np.abs(sd.D @ c["drift"][e]).max())} for e in EXPOS}
    return C


def path_panel(S, cfg, ex=None):
    """ex None: joint path P_it = sum_e Xc_ie a_e(t), a(t) = C^-1 D m(t) (each separate weighted regression has
    marginal slope path m_e). ex given: own path E_ex,i m_ex(t) (enters exposure ex's regressions only)."""
    Mt = np.zeros((2, 12))
    for ie, e in enumerate(EXPOS):
        Mt[ie, [L.YEARS.index(k) for k in L.EK]] = cfg["m"][e]
    if ex is None:
        return S["Xc"] @ (S["Amap"] @ Mt)
    return S["expo"][ex][:, None] * Mt[EXPOS.index(ex)][None, :]


def path_shift(S, cfg, joint=False):
    """Noiseless estimates (ex, spec, step, M): own-path (exact shift of every estimate and interval, since the path
    lies in the span of that exposure's regressors) or joint (noiseless truth check only)."""
    d = np.zeros((len(EXPOS), len(SPECS), len(STEPS), len(MS)))
    for ie, ex in enumerate(EXPOS):
        P = path_panel(S, cfg, None if joint else ex)
        for isp, sp in enumerate(SPECS):
            X = S["xs"][(ex, sp)]
            yy = P if sp == "primary" else P[~S["prod"]]
            d[ie, isp] = (X.h @ (yy @ S["G"][ex])).reshape(2, 2)
    return d


# ---------------------------------------------------------------- evaluation
def correct_verdict(V, tr, other_tr):
    t1, t2 = tr["step1"], tr["step2"]
    o1 = other_tr["step1"]
    if (t1 > 1e-12 and o1 < -1e-12) or (t1 < -1e-12 and o1 > 1e-12):
        return V == 0
    if t1 > 1e-12:
        return np.isin(V, [1, 2]) if t2 > 1e-12 else np.isin(V, [4, 5])
    if t1 < -1e-12:
        return V == 7
    return V == 8


def evaluate_one(a, d, cfg, stud):
    """a: (R, ex, spec, step, M, field) noise stats for one design; d: noiseless shift (ex, spec, step, M)."""
    s = str(stud)
    est = a[..., 0] + d[None]
    lo = a[..., FIELDS.index("lo" + s)] + d[None]
    hi = a[..., FIELDS.index("hi" + s)] + d[None]
    lo90 = a[..., FIELDS.index("lo" + s + "_90")] + d[None]
    hi90 = a[..., FIELDS.index("hi" + s + "_90")] + d[None]
    R = a.shape[0]
    o = {}
    L1 = {ex: L.step1_label(lo[:, ie, 0, 0], hi[:, ie, 0, 0]) for ie, ex in enumerate(EXPOS)}
    pos1 = {ex: np.isin(L1[ex], [L.PR, L.P_]) for ex in EXPOS}
    neg1 = {ex: np.isin(L1[ex], [L.NR, L.N_]) for ex in EXPOS}
    conflict = (pos1["rps"] & neg1["eloundou"]) | (pos1["eloundou"] & neg1["rps"])
    fam_lab, fam_ver = np.zeros(R, bool), np.zeros(R, bool)
    for ie, ex in enumerate(EXPOS):
        tr = cfg["truth"][ex]
        L2 = L.step2_label(lo[:, ie, 0, 1], hi[:, ie, 0, 1], lo90[:, ie, 0, 1], hi90[:, ie, 0, 1], L.PACE[ex], pos1[ex])
        s1, r1 = L.claims(L1[ex], hi[:, ie, 0, 0, 1] < 0)
        s2, r2 = L.claims(L2, hi[:, ie, 0, 1, 1] < 0)
        f1 = L.false_claim(s1, r1, tr["step1"], cfg["curvature"])
        f2 = L.false_claim(s2, r2, tr["step2"], cfg["curvature"])
        clo = lo90 if COMP90 else lo                         # v4.2: companion bar is its 90% interval
        cp0 = {st: clo[:, ie, 1, i, 0] > 0 for i, st in enumerate(STEPS)}
        cpR = {st: (clo[:, ie, 1, i, 0] > 0) & (clo[:, ie, 1, i, 1] > 0) for i, st in enumerate(STEPS)}
        pos2 = np.isin(L2, [L.PR, L.P_])
        V = np.full(R, 8)
        V[neg1[ex]] = 7
        p = pos1[ex]
        V[p & ~cp0["step1"]] = 6
        V[p & cp0["step1"] & ~pos2] = 5
        V[p & cp0["step1"] & ~pos2 & (L1[ex] == L.PR) & cpR["step1"]] = 4
        V[p & cp0["step1"] & pos2 & ~cp0["step2"]] = 3
        V[p & cp0["step1"] & pos2 & cp0["step2"]] = 2
        V[p & cp0["step1"] & pos2 & cp0["step2"] & (L1[ex] == L.PR) & (L2 == L.PR) & cpR["step1"] & cpR["step2"]] = 1
        V[conflict] = 0
        robust_v = np.isin(V, [1, 4])
        t1, t2 = tr["step1"], tr["step2"]
        fv = (np.isin(V, [1, 2, 3, 4, 5, 6]) & (not t1 > 1e-12)) | (np.isin(V, [1, 2]) & (not t2 > 1e-12)) | \
             ((V == 7) & (not t1 < -1e-12))
        if cfg["curvature"]:
            fv = fv & robust_v
        other = cfg["truth"][EXPOS[1 - ie]]
        cv = None if cfg["curvature"] else correct_verdict(V, tr, other)
        cov = {}
        for i, st in enumerate(STEPS):
            th = tr[st]
            for j, mk in enumerate(MS):
                if mk == "0.0" and cfg["curvature"]:
                    continue
                cov[f"{st}|M{mk}"] = (lo[:, ie, 0, i, j] <= th) & (th <= hi[:, ie, 0, i, j])
        o[ex] = dict(L1=L1[ex], L2=L2, false1=f1, false2=f2, false_any=f1 | f2, verdict=V, false_verdict=fv,
                     opened=pos1[ex], pos2_open=pos2, cov=cov, correct_verdict=cv)
        fam_lab |= f1 | f2
        fam_ver |= fv
    o["fam_false_label"], o["fam_false_verdict"] = fam_lab, fam_ver
    return o


def evaluate(S, arr):
    """arr: (R, design, ex, spec, step, M, field)."""
    C = configs(S)
    res = dict(configs={}, mde80={}, size_rule={}, diagnostics={})
    for cn, cfg in C.items():
        d = path_shift(S, cfg)
        dj = path_shift(S, cfg, joint=True)
        res["configs"][cn] = dict(prereg=cfg["prereg"], curvature=cfg["curvature"], truth=cfg["truth"],
                                  noiseless_own={ex: {sp: d[ie, isp].tolist() for isp, sp in enumerate(SPECS)}
                                                 for ie, ex in enumerate(EXPOS)},
                                  noiseless_joint={ex: {sp: dj[ie, isp].tolist() for isp, sp in enumerate(SPECS)}
                                                   for ie, ex in enumerate(EXPOS)}, cells={})
        for idd, dn in enumerate(DNAME):
            for stud in (1, 3):
                o = evaluate_one(arr[:, idd], d, cfg, stud)
                cell = dict(fam_false_label=L.rate(o["fam_false_label"]), fam_false_verdict=L.rate(o["fam_false_verdict"]))
                for ex in EXPOS:
                    x = o[ex]
                    cell[ex] = dict(
                        false_label_step1=L.rate(x["false1"]), false_label_step2=L.rate(x["false2"]),
                        false_label_any=L.rate(x["false_any"]), false_verdict=L.rate(x["false_verdict"]),
                        step2_opened=L.rate(x["opened"]),
                        step2_positive_given_opened=L.rate(x["pos2_open"][x["opened"]]),
                        step2_positive_uncond=L.rate(x["pos2_open"] & x["opened"]),
                        correct_verdict=None if x["correct_verdict"] is None else L.rate(x["correct_verdict"]),
                        step1_labels={L.LNAMES[k]: int((x["L1"] == k).sum()) for k in np.unique(x["L1"])},
                        step2_labels={L.LNAMES[k]: int((x["L2"] == k).sum()) for k in np.unique(x["L2"])},
                        verdicts={L.VNAMES[k]: int((x["verdict"] == k).sum()) for k in np.unique(x["verdict"])},
                        coverage={k: L.rate(v) for k, v in x["cov"].items()})
                res["configs"][cn]["cells"][f"{dn}|CRV{stud}"] = cell
    for idd, dn in enumerate(DNAME):
        for stud in (1, 3):
            for ie, ex in enumerate(EXPOS):
                for isp, sp in enumerate(SPECS):
                    for i, st in enumerate(STEPS):
                        for j, mk in enumerate(MS):
                            lo = arr[:, idd, ie, isp, i, j, FIELDS.index(f"lo{stud}")]
                            q = float(np.quantile(-lo, 0.80))
                            res["mde80"][f"{dn}|CRV{stud}|{ex}|{sp}|{st}|M{mk}"] = dict(logpts=q, pct=float(100 * np.expm1(q)))
    for stud in (1, 3):
        worst = None
        for key, c in res["configs"].items():
            if not c["prereg"]:
                continue
            for dn in DNAME:
                r = c["cells"][f"{dn}|CRV{stud}"]["fam_false_label"]
                if worst is None or r["rate"] > worst[2]["rate"]:
                    worst = (key, dn, r)
        res["size_rule"][f"CRV{stud}"] = dict(max_fam_false_label=worst[2], at=f"{worst[0]}, {worst[1]}",
                                              passes=bool(worst[2]["rate"] <= SIZE_TOL))
    s1, s3 = res["size_rule"]["CRV1"]["passes"], res["size_rule"]["CRV3"]["passes"]
    res["size_rule"]["chosen_this_seed"] = "CRV1" if s1 else ("CRV3" if s3 else "none")
    # diagnostics: interior vs endpoint critical value; non-convex acceptance sets; simulated SDs
    for s in ("1", "3"):
        g = arr[:, :, :, :, :, 1, FIELDS.index("cgain" + s)]
        res["diagnostics"][f"cgain_M0.5_CRV{s}"] = dict(share_gt_1e9=float((g > 1e-9).mean()), max=float(np.nanmax(g)),
                                                        mean_when_pos=float(g[g > 1e-9].mean()) if (g > 1e-9).any() else 0.0)
        res["diagnostics"][f"nonconvex_CRV{s}"] = float(arr[..., FIELDS.index("ncx" + s)].mean())
    res["diagnostics"]["sd_est"] = {f"{dn}|{ex}|{st}|M{mk}": float(arr[:, idd, ie, 0, i, j, 0].std())
                                    for idd, dn in enumerate(DNAME) for ie, ex in enumerate(EXPOS)
                                    for i, st in enumerate(STEPS) for j, mk in enumerate(MS)}
    res["diagnostics"]["mean_se"] = {f"{dn}|{ex}|{st}|M{mk}|CRV{s}": float(arr[:, idd, ie, 0, i, j, s].mean())
                                     for idd, dn in enumerate(DNAME) for ie, ex in enumerate(EXPOS)
                                     for i, st in enumerate(STEPS) for j, mk in enumerate(MS) for s in (1, 2)}
    return res


# ---------------------------------------------------------------- checks
def checks(S, B):
    out = {}
    rng = np.random.default_rng(11)
    # 1. cross-section vs panel (unrestricted pieces) on two simulated panels
    mx_est = mx_se1 = mx_se3 = 0.0
    for r in range(2):
        ys, V = noise_panels(S, 900 + r, SEED_MAIN, B)
        for y in ys[:2]:
            for ex in EXPOS:
                gs, bs = L.target_matrix(S, ex)
                for sp in SPECS:
                    D = S["designs"][(ex, sp)]
                    yy = y if sp == "primary" else y[~S["prod"]]
                    b, s = D.fit(yy)
                    st_, _ = L.panel_stats(D, b, s, np.array([D.gvec(g) for g in gs]), bs, V)
                    x = S["xs"][(ex, sp)].stats(yy @ S["G"][ex], V)
                    mx_est = max(mx_est, float(np.abs(st_[:, 0] - x["est"]).max()))
                    mx_se1 = max(mx_se1, float(np.abs(st_[:, 1] / x["se1"] - 1).max()))
                    mx_se3 = max(mx_se3, float(np.abs(st_[:, 2] / x["se3"] - 1).max()))
    out["xs_vs_panel"] = dict(max_abs_est=mx_est, max_rel_se1=mx_se1, max_rel_se3=mx_se3)
    # 2. restricted bootstrap t*: brute-force panel vs cross-section affine form
    ys, V = noise_panels(S, 950, SEED_MAIN, 200)
    mx1 = mx3 = 0.0
    for ex in EXPOS:
        gs, bs = L.target_matrix(S, ex)
        for sp in SPECS:
            D = S["designs"][(ex, sp)]
            yy = ys[0] if sp == "primary" else ys[0][~S["prod"]]
            X = S["xs"][(ex, sp)]
            x = X.stats(yy @ S["G"][ex], V)
            secv = S["sec"] if sp == "primary" else S["sec"][~S["prod"]]
            for it in (0, 3):
                g = D.gvec(gs[it])
                b, _ = D.fit(yy)
                th = g @ b
                for th0 in (0.0, th - 0.05, th + 0.2):
                    Hg = D.Hinv @ g
                    bt = b - Hg * (g @ b - th0) / (g @ Hg)
                    yd = yy - yy.mean(1, keepdims=True)
                    ut = yd - np.einsum("gtk,k->gt", D.X, bt)
                    ystar = np.einsum("gtk,k->gt", D.X, bt)[None] + V[:, secv][:, :, None] * ut[None]
                    bb, ss = D.fit(ystar)
                    a_ = g @ D.Hinv
                    num = bb @ g - th0
                    s1 = np.sqrt(D.cfac * ((ss @ a_) ** 2).sum(1))
                    # leave-one-sector-out: b_(-c) - b = Lc (X'Wu - X_c'W u_c) = Lc (stot - s_c), stot = 0 at the fit
                    stot = ss.sum(1)
                    th_c = np.einsum("k,ckl,bcl->bc", g, D.Lc, stot[:, None, :] - ss)
                    s3b = np.sqrt((D.C - 1) / D.C * (th_c ** 2).sum(1))
                    d = th - th0
                    t1x = tstar(x["A"][:, it], x["Bc"], x["P0" + "1"][:, it], x["P1" + "1"][:, it], x["P2" + "1"], x["fac1"], d)
                    t3x = tstar(x["A"][:, it], x["Bc"], x["P0" + "3"][:, it], x["P1" + "3"][:, it], x["P2" + "3"], x["fac3"], d)
                    mx1 = max(mx1, float(np.abs(num / s1 - t1x).max()))
                    mx3 = max(mx3, float(np.abs(num / s3b - t3x).max()))
    out["restricted_tstar_panel_vs_xs"] = dict(max_abs_crv1=mx1, max_abs_crv3=mx3)
    # 3. envelope exact max vs dense grid
    gap_hi, gap_lo = 0.0, 0.0
    for _ in range(200):
        t = rng.standard_t(4, size=999) * rng.uniform(0.5, 2) + rng.normal(0, 0.3)
        r = rng.uniform(0, 5)
        a, b = tails(t[None], ALPHA)
        full, _ = envelope_max(a, b, np.array([r]))
        grid = np.linspace(-r, r, 4001)
        gv = np.array([np.sort(np.abs(t + u))[mstat(ALPHA, 999)[0] - 1] for u in grid])
        gap_hi = max(gap_hi, float(gv.max() - full[0]))            # must be <= 0 (envelope >= grid)
        gap_lo = max(gap_lo, float(full[0] - gv.max()))            # <= grid step (Lipschitz 1)
    out["envelope_vs_grid"] = dict(max_grid_minus_exact=gap_hi, max_exact_minus_grid=gap_lo, grid_step=float(10 / 4000))
    # 4. shift invariance: rebuild a panel with each configuration's joint path added
    C = configs(S)
    ys, V = noise_panels(S, 960, SEED_MAIN, B)
    a0 = rep_stats(S, ys[:1], V, with_gain=False)[0]
    mx = 0.0
    for cn in ("persistence", "one_active", "attain_step1_pos"):
        cfg = C[cn]
        d = path_shift(S, cfg)
        for ie, ex in enumerate(EXPOS):
            a1 = rep_stats(S, [ys[0] + path_panel(S, cfg, ex)], V, with_gain=False)[0]
            for f in ("est", "lo1", "hi1", "lo3", "hi3", "lo1_90", "hi3_90"):
                k = FIELDS.index(f)
                diff = np.abs(a0[ie, ..., k] + d[ie] - a1[ie, ..., k])
                mx = max(mx, float(np.nanmax(diff)))
    out["max_abs_ci_shift_vs_rebuilt_panel"] = mx
    # 5. inversion endpoints: just inside accepted, just outside rejected (primary, design 0)
    bad = 0
    ntest = 0
    for ex in EXPOS:
        X = S["xs"][(ex, "primary")]
        x = X.stats(ys[0] @ S["G"][ex], V)
        for it in range(4):
            for s in ("1", "3"):
                se = x["se" + s][it]
                rr = S["bias"][ex][it] / se
                lo = a0[EXPOS.index(ex), 0, it // 2, it % 2, FIELDS.index("lo" + s)]
                hi = a0[EXPOS.index(ex), 0, it // 2, it % 2, FIELDS.index("hi" + s)]
                for th0, want in ((lo + 1e-4 * se, True), (lo - 1e-4 * se, False), (hi - 1e-4 * se, True), (hi + 1e-4 * se, False)):
                    D_ = (x["est"][it] - th0) / se
                    t = tstar(x["A"][:, it], x["Bc"], x["P0" + s][:, it], x["P1" + s][:, it], x["P2" + s], x["fac" + s], se * D_)
                    a, b = tails(t[None], ALPHA)
                    c, _ = envelope_max(a, b, np.array([rr]))
                    bad += int((abs(D_) <= c[0]) != want)
                    ntest += 1
    out["inversion_endpoint_checks"] = dict(n=ntest, failures=bad)
    out["inversion_endpoint_checks"]["selection"] = ("primary specification, first noise panel of the checks stream "
                                                     "(rep 960, archived persistence x1), both exposures, both steps, both M, "
                                                     "CRV1 and CRV3: 2 x 2 x 2 x 2 = 16 intervals x 4 probes (just inside and "
                                                     "just outside each hull end, 1e-4 se)")
    if COMP90 or WEIGHTS_V2 is not None:
        out["outer_grid_dense"] = dense_grid_check(S, B)
    out["loso_max_cond_xs"] = {f"{ex}|{sp}": max(S["xs"][(ex, sp)].cond) for ex in EXPOS for sp in SPECS}
    return out


def dense_grid_check(S, B, n_panels=40, ngrid=8001):
    """Outer null-grid search (Review A round 4): the hull from 16 coarse points per side + bisection versus a dense
    grid of candidate nulls, for every disconnected (non-convex) acceptance set and every near-zero interval
    (an end within 0.25 se of zero) found on n_panels noise panels (all designs, exposures, specs, targets, CRV1/3,
    97.5%). Reports endpoint differences (se units) and whether the hull's zero-exclusion label changes."""
    rows = []
    for r in range(n_panels):
        ys, V = noise_panels(S, 970 + r, SEED_MAIN, B)
        for idd, y in enumerate(ys):
            for ie, ex in enumerate(EXPOS):
                for sp in SPECS:
                    X = S["xs"][(ex, sp)]
                    yy = y if sp == "primary" else y[~S["prod"]]
                    st = X.stats(yy @ S["G"][ex], V)
                    for it in range(4):
                        for s in ("1", "3"):
                            se = np.array([st["se" + s][it]])
                            rr = np.array([S["bias"][ex][it]]) / se
                            args = (st["A"][:, it][None], st["Bc"][None], st["P0" + s][:, it][None], st["P1" + s][:, it][None],
                                    st["P2" + s][None], np.array([[st["fac" + s]]]))
                            Dp, Dn, ncx = invert(*args, se, rr, ALPHA)
                            est = st["est"][it]
                            lo, hi = est - se[0] * Dp[0], est - se[0] * Dn[0]
                            near = min(abs(lo), abs(hi)) / se[0] < 0.25
                            if not (ncx[0] or near):
                                continue
                            span = 1.5 * max(Dp[0], -Dn[0]) + 1.0
                            Dg = np.linspace(-span, span, ngrid)
                            d = (se[0] * Dg)[:, None]
                            t = tstar(args[0], args[1], args[2], args[3], args[4], args[5], d)
                            a_, b_ = tails(t, ALPHA)
                            c, _ = envelope_max(a_, b_, np.full(ngrid, rr[0]))
                            acc = np.abs(Dg) <= c
                            Da = Dg[acc]
                            glo, ghi = est - se[0] * Da.max(), est - se[0] * Da.min()
                            # theta0 = 0 corresponds to D = est / se
                            zero_acc_dense = bool(np.interp(est / se[0], Dg, acc.astype(float)) > 0.5)
                            rows.append(dict(rep=970 + r, design=DNAME[idd], ex=ex, spec=sp, target=it, stud="CRV" + s,
                                             nonconvex=bool(ncx[0]), near_zero=bool(near),
                                             dlo_se=float((glo - lo) / se[0]), dhi_se=float((ghi - hi) / se[0]),
                                             excl_hull=bool(lo > 0 or hi < 0), excl_dense_hull=bool(glo > 0 or ghi < 0),
                                             zero_accepted_dense=zero_acc_dense,
                                             dense_components=int(np.sum(np.diff(acc.astype(int)) == 1) + int(acc[0]))))
    n = len(rows)
    return dict(n_panels=n_panels, grid_points=ngrid, n_tests=n, n_nonconvex=sum(x["nonconvex"] for x in rows),
                n_near_zero=sum(x["near_zero"] for x in rows),
                max_abs_endpoint_diff_se=float(max([abs(x["dlo_se"]) for x in rows] + [abs(x["dhi_se"]) for x in rows] + [0.0])),
                hull_label_changes=sum(x["excl_hull"] != x["excl_dense_hull"] for x in rows),
                hull_includes_zero_but_zero_rejected=sum((not x["excl_hull"]) and (not x["zero_accepted_dense"]) for x in rows),
                rows=rows)


# ---------------------------------------------------------------- main
def jdump(o, p):
    p.write_text(json.dumps(o, indent=1, default=float))


def run_main(a):
    t0 = time.time()
    S = setup()
    meta = dict(label=LABEL, seed=a.seed, reps=a.reps, boot=a.boot, designs=DNAME, fields=FIELDS,
                axes=["rep", "design", "exposure", "spec", "step", "M", "field"], exposures=EXPOS, specs=SPECS,
                steps=STEPS, Ms=MS, weights_sha256=S["weights_sha"], sigma_sector_year_logpts=S["sigma"],
                alpha=ALPHA, size_tol=SIZE_TOL, ncoarse=NCOARSE, nbisect=NBISECT, companion_bar_90=COMP90,
                weights_v2=None if WEIGHTS_V2 is None else str(WEIGHTS_V2[0]),
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                sim_code_sha256=hashlib.sha256((HERE / "p18b_look2_sim.py").read_bytes()).hexdigest())
    print(f"setup {time.time() - t0:.0f}s", flush=True)
    if a.checks:
        meta["checks"] = checks(S, a.boot)
        print("checks", json.dumps(meta["checks"]), flush=True)
    jdump(meta, a.out / "meta.json")
    arr = np.zeros((a.reps, len(DESIGNS), len(EXPOS), len(SPECS), len(STEPS), len(MS), len(FIELDS)))
    t1 = time.time()
    for r in range(a.reps):
        ys, V = noise_panels(S, r, a.seed, a.boot)
        arr[r] = rep_stats(S, ys, V)
        if (r + 1) % a.ckpt == 0 or r + 1 == a.reps:
            np.savez_compressed(a.out / "stats.npz", arr=arr[:r + 1])
            el = time.time() - t1
            print(f"rep {r + 1}/{a.reps} {el:.0f}s eta {el / (r + 1) * (a.reps - r - 1):.0f}s", flush=True)
    res = evaluate(S, arr)
    res["meta"] = meta
    res["runtime_s"] = time.time() - t0
    jdump(res, a.out / "results.json")
    print(f"done {time.time() - t0:.0f}s; this seed: {res['size_rule']['chosen_this_seed']}", flush=True)


def run_borderline(a):
    """Re-run borderline tests at B = 9,999 on the same panels (same panel stream, new multiplier stream length)."""
    S = setup()
    M = json.loads((a.borderline / "meta.json").read_text())
    arr = np.load(a.borderline / "stats.npz")["arr"]
    # borderline: zero within 0.05 standard errors of a 97.5% endpoint (primary), at the noise panel (global null)
    cands = []
    for s in (1, 3):
        se = arr[..., 0, :, :, FIELDS.index(f"se{s}")]   # fixed: se3 is field 2 (first version used field s)
        for f in ("lo", "hi"):
            v = np.abs(arr[..., 0, :, :, FIELDS.index(f"{f}{s}")]) / se
            idx = np.argwhere(v < 0.05)
            cands += [(tuple(i), s) for i in idx]
    rng = np.random.default_rng(5)
    reps = sorted({c[0][0] for c in cands})
    rng.shuffle(reps)
    reps = sorted(reps[:a.n])
    sel = [c for c in cands if c[0][0] in set(reps)]
    rows = []
    t0 = time.time()
    for r in reps:
        ys, _ = noise_panels(S, r, M["seed"], M["boot"])
        rv = np.random.default_rng([M["seed"], r, 7])            # independent 9,999-draw multipliers
        V = WEBB[rv.integers(0, 6, size=(a.boot, S["C"]))]
        big = rep_stats(S, ys, V, with_gain=False)
        for (i, s) in [c for c in sel if c[0][0] == r]:
            _, idd, ie, i_, j = i
            o_small, o_big = arr[r, idd, ie, 0, i_, j], big[idd, ie, 0, i_, j]
            ex0 = lambda o: bool(o[FIELDS.index(f"lo{s}")] > 0 or o[FIELDS.index(f"hi{s}")] < 0)  # noqa: E731
            rows.append(dict(rep=int(r), design=DNAME[idd], exposure=EXPOS[ie], step=STEPS[i_], M=MS[j], stud=f"CRV{s}",
                             lo999=float(o_small[FIELDS.index(f"lo{s}")]), hi999=float(o_small[FIELDS.index(f"hi{s}")]),
                             lo9999=float(o_big[FIELDS.index(f"lo{s}")]), hi9999=float(o_big[FIELDS.index(f"hi{s}")]),
                             se=float(o_small[FIELDS.index(f"se{s}")]), excl999=ex0(o_small), excl9999=ex0(o_big)))
        print(f"rep {r} done {time.time() - t0:.0f}s", flush=True)
    agree = np.mean([x["excl999"] == x["excl9999"] for x in rows]) if rows else float("nan")
    dl = [abs(x["lo9999"] - x["lo999"]) / x["se"] for x in rows] + [abs(x["hi9999"] - x["hi999"]) / x["se"] for x in rows]
    summ = dict(n_tests=len(rows), n_panels=len(reps), decision_agreement=float(agree),
                n_excl999=int(sum(x["excl999"] for x in rows)), n_excl9999=int(sum(x["excl9999"] for x in rows)),
                endpoint_shift_in_se=dict(median=float(np.median(dl)), p90=float(np.quantile(dl, 0.9)), max=float(np.max(dl))))
    jdump(dict(summary=summ, rows=rows), a.out / "borderline.json")
    print("summary", json.dumps(summ), flush=True)


def run_joint(a):
    """Sensitivity: one joint outcome per configuration (both exposures' paths in the same panel, a = C^-1 D m), so
    each regression's residuals also carry the other exposure's orthogonal component. Panels rebuilt per
    configuration (no shift shortcut). Same seeds as the main run (common random numbers)."""
    S = setup()
    C = configs(S)
    names = [k for k, c in C.items() if k != "global_null" and (c["prereg"] or k == "pace")]
    arr = np.zeros((a.reps, len(names), len(DESIGNS), len(EXPOS), len(SPECS), len(STEPS), len(MS), len(FIELDS)))
    t0 = time.time()
    for r in range(a.reps):
        ys, V = noise_panels(S, r, a.seed, a.boot)
        for ic, cn in enumerate(names):
            P = path_panel(S, C[cn])
            arr[r, ic] = rep_stats(S, [y + P for y in ys], V, with_gain=False)
        if (r + 1) % 25 == 0 or r + 1 == a.reps:
            np.savez_compressed(a.out / "stats_joint.npz", arr=arr[:r + 1], names=np.array(names))
            el = time.time() - t0
            print(f"rep {r + 1}/{a.reps} {el:.0f}s eta {el / (r + 1) * (a.reps - r - 1):.0f}s", flush=True)
    res = {}
    zero = np.zeros((len(EXPOS), len(SPECS), len(STEPS), len(MS)))
    for ic, cn in enumerate(names):
        res[cn] = {}
        for idd, dn in enumerate(DNAME):
            for stud in (1, 3):
                o = evaluate_one(arr[:, ic, idd], zero, C[cn], stud)
                res[cn][f"{dn}|CRV{stud}"] = dict(fam_false_label=L.rate(o["fam_false_label"]),
                                                  fam_false_verdict=L.rate(o["fam_false_verdict"]))
                for ex in EXPOS:
                    x = o[ex]
                    res[cn][f"{dn}|CRV{stud}"][ex] = dict(
                        step2_opened=L.rate(x["opened"]), step2_positive_uncond=L.rate(x["pos2_open"] & x["opened"]),
                        correct_verdict=None if x["correct_verdict"] is None else
                        L.rate(x["correct_verdict"]),
                        verdicts={L.VNAMES[k]: int((x["verdict"] == k).sum()) for k in np.unique(x["verdict"])})
    worst = {}
    for stud in (1, 3):
        w = max(((cn, dn, res[cn][f"{dn}|CRV{stud}"]["fam_false_label"]) for cn in names if C[cn]["prereg"] for dn in DNAME),
                key=lambda x: x[2]["rate"])
        worst[f"CRV{stud}"] = dict(at=f"{w[0]}, {w[1]}", **w[2])
    jdump(dict(seed=a.seed, reps=a.reps, boot=a.boot, configs=names, cells=res, worst_prereg=worst,
               runtime_s=time.time() - t0), a.out / "joint.json")
    print("worst", json.dumps(worst), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=SEED_MAIN)
    ap.add_argument("--reps", type=int, default=2000)
    ap.add_argument("--boot", type=int, default=999)
    ap.add_argument("--ckpt", type=int, default=100)
    ap.add_argument("--checks", action="store_true")
    ap.add_argument("--borderline", type=Path)
    ap.add_argument("--n", type=int, default=60)
    ap.add_argument("--joint", action="store_true")
    ap.add_argument("--weights-v2", type=Path, help="look2_weights_v2.json: v4.2 run (weights v2 + 90%% companion bar)")
    ap.add_argument("--weights-v2-sha")
    a = ap.parse_args()
    if a.weights_v2:
        use_v2(a.weights_v2, a.weights_v2_sha)
    a.out.mkdir(parents=True, exist_ok=True)
    if a.borderline:
        run_borderline(a)
    elif a.joint:
        run_joint(a)
    else:
        run_main(a)


if __name__ == "__main__":
    main()
