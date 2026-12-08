"""P18b follow-up checks (EXPLORATORY, NOT PRE-REGISTERED; after the freeze and after the event study).

Spec: "Addendum (follow-ups), 2026-12-07" in p18b_event_study_spec_v1.md (commit f9bc159c, before any
of this was run). Nothing here changes a frozen output, gate or pass/fail.

 1. AI producers: split the productivity acceleration into output and jobs (BEA lines 19/46/49/62,
    national rows; BLS 4-digit 3341-3345, 5111, 5112). Descriptive.
 2. Event study with top/bottom exposure-tercile indicators (middle = reference).
 3. Drops: NAICS 51, and the top-5 tech-hub states, from the frozen look-1 annual gradients;
    NAICS 51 from the event study.
 4. Rambachan-Roth Delta^SD(M) fixed-length confidence intervals (FLCI) on the event study,
    implemented directly (no honestdid package held):
      - delta_t is the bias path, delta_2022 = 0, |second differences 2016-2024| <= M.
      - Write delta = s*lin + P d with lin_t = t - 2022, D the 9x10 second-difference matrix on the
        free coefficients, P = pinv(D) (D P = I). The estimator l'b_post - w'b_pre has bias
        g'delta, g = (-w, l); it is finite iff g'lin = 0, and then its worst case is
        M * ||P'g||_1 (d ranges over the cube [-1, 1]^9).
      - FLCI half-length = sigma_w * cv_alpha(maxbias_w / sigma_w), cv_alpha(t) the 1-alpha quantile
        of |N(t, 1)|. w minimizes it: variance is minimized under a cap h on ||P'g||_1 (SLSQP, QP)
        over a grid of caps between the smallest attainable cap (LP) and the cap of the
        minimum-variance (GLS) extrapolation, and the shortest interval is kept (as in honestdid).
      - Sigma = covariance of the 9,999 wild-bootstrap coefficient draws (same seed and draws as
        the event-study run).
      - Identified set at the point estimates: linear programs over delta_post with delta_pre =
        b_pre; empty when the leads themselves break the bound.
    Plus a descriptive OLS line through the 2015-2021 leads extrapolated to 2023-2025.

Usage: p18b_followups.py --out DIR [--pilot]   (--pilot: noise outcomes, B = 199, no state panel)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p18b_event_study as E                                   # noqa: E402
from ailabor.analysis import p18b_load as L                     # noqa: E402
from ailabor.build import exposure as EXP                       # noqa: E402
from ailabor.utils import io                                    # noqa: E402

LABEL = "exploratory, not pre-registered (follow-ups after the event study)"
W0, W1 = list(range(2014, 2020)), [2023, 2024, 2025]
BLS_PROD = ["3341", "3342", "3343", "3344", "3345", "5111", "5112"]
BEA_PROD = [19, 46, 49, 62]
ES_DIR = Path(__file__).resolve().parent / "event_study_2026-12-07"


# ---------------------------------------------------------------- shared
def build_panel():
    panel, meta = E.bls_panel()
    codes = sorted(panel.naics.unique())
    d = E.oews_4d()
    smap = E.staffing_map(d, codes)
    h = L.rps_dose_occ(L.RPS_WAVES_2025).h
    elo = EXP.eloundou_soc(pd.read_csv(E.ELO)).set_index("soc").eloundou_human_beta
    expo = {"rps": E.exposure(d, smap, "major", h), "eloundou": E.exposure(d, smap, "detailed", elo)}
    panel = panel[panel.naics.isin(smap)].copy()
    w19 = panel[panel.year == 2019].set_index("naics").w
    for k, e in expo.items():
        e = e.reindex(w19.index)
        panel[f"E_{k}"] = panel.naics.map(e.E / E.wiqr(e.E.to_numpy(), w19.to_numpy()))
    panel["one"] = 1.0
    return panel, w19


def boot_draws(m: E.ES, Rs, nb=E.B, seed=E.SEED, chunk=500):
    """E.ES.boot with the same RNG stream, also returning the coefficient draws."""
    rng = np.random.default_rng(seed)
    est, se = Rs @ m.b, m._se(m.u, Rs)
    ts, ds = [], []
    for s0 in range(0, nb, chunk):
        n = min(chunk, nb - s0)
        v = E.WEBB[rng.integers(0, 6, size=(n, m.G))]
        e = m._dm(v[:, :, None] * m.u[None])
        db = np.einsum("kgt,ngt->nk", m.A, e)
        ub = e - np.einsum("gtk,nk->ngt", m.X, db)
        ts.append((db @ Rs.T) / m._se(ub, Rs))
        ds.append(db)
    return est, se, np.concatenate(ts), np.concatenate(ds)


def summarize(est, se, t, names, sim=None, pre=None):
    out = {}
    for j, k in enumerate(names):
        q90, q95 = np.quantile(np.abs(t[:, j]), [0.90, 0.95])
        out[k] = dict(b=float(est[j]), se=float(se[j]), pct=float(E.pct(est[j])),
                      ci90=[float(E.pct(est[j] - q90 * se[j])), float(E.pct(est[j] + q90 * se[j]))],
                      ci95=[float(E.pct(est[j] - q95 * se[j])), float(E.pct(est[j] + q95 * se[j]))])
    extra = {}
    if sim is not None:
        ta = np.abs(t[:, sim])
        s90, s95 = np.quantile(ta.max(axis=1), [0.90, 0.95])
        for jj, j in enumerate(sim):
            out[names[j]]["band90"] = [float(E.pct(est[j] - s90 * se[j])), float(E.pct(est[j] + s90 * se[j]))]
        tp = np.max(np.abs(est[pre] / se[pre]))
        mx = np.abs(t[:, pre]).max(axis=1)
        extra["pretrend"] = dict(sup_t=float(tp), p=float((mx >= tp).mean()), crit90=float(np.quantile(mx, 0.9)))
    return out, extra


# ---------------------------------------------------------------- 1. producers
def growth_acc(s: pd.Series):
    g = 100 * np.log(s).diff()
    return dict(g1419=float(g[W0].mean()), g2325=float(g[W1].mean()), acc=float(g[W1].mean() - g[W0].mean()),
                annual={int(y): float(g[y]) for y in (2022, 2023, 2024, 2025)})


def label(prod_acc, out_acc, job_acc):
    if prod_acc > 0 and out_acc > 0 and out_acc >= 0.5 * prod_acc:
        return "output-led"
    if prod_acc > 0 and -job_acc > 0.5 * prod_acc:
        return "jobs-led"
    return "mixed" if prod_acc > 0 else "no productivity acceleration"


def producers():
    import explore_industry_contributions as EIC
    real, desc = EIC.bea_us("SAGDP9")
    nom, _ = EIC.bea_us("SAGDP2")
    q = EIC.qcew_us(io.paths()["interim"] / "p18b_explore" / "qcew_us_private_2013_2025.parquet")
    q = q[q.agglvl_code.isin(["14", "15", "16"])]
    code_line = {c: l for l, (_, cs) in L.LINES.items() for c in cs}
    code_line.update({c: l for l, cs in L.QCEW_NAICS2022_CODES.items() for c in cs if c not in code_line})
    qi = q[q.industry_code.isin(code_line)].copy()
    qi["line"] = qi.industry_code.map(code_line)
    emp = qi.groupby(["line", "year"]).emp.sum(min_count=1).unstack("year").reindex(columns=EIC.YEARS)
    bea = {}
    for l in BEA_PROD:
        o, j = growth_acc(real.loc[l, EIC.YEARS]), growth_acc(emp.loc[l, EIC.YEARS])
        pa = o["acc"] - j["acc"]
        bea[l] = dict(industry=desc[l], prod_acc=pa, output=o, jobs=j, w=float(nom.loc[l, 2019]),
                      label=label(pa, o["acc"], j["acc"]))
    w = np.array([bea[l]["w"] for l in BEA_PROD])
    w = w / w.sum()
    agg = {k: float(w @ [bea[l][k2]["acc"] if k2 else bea[l]["prod_acc"] for l in BEA_PROD])
           for k, k2 in (("prod_acc", None), ("out_acc", "output"), ("job_acc", "jobs"))}
    agg["annual_jobs"] = {y: float(w @ [bea[l]["jobs"]["annual"][y] for l in BEA_PROD]) for y in (2022, 2023, 2024, 2025)}
    agg["label"] = label(agg["prod_acc"], agg["out_acc"], agg["job_acc"])

    d = L.bls_industry(measures=["Real sectoral output", "Hours worked", "Employment"])
    d = d[(d.digit == "4-Digit") & d.naics.isin(BLS_PROD) & d.year.between(2013, 2025)]
    d = d[((d.measure != "Employment") & (d.units == "Index (2017=100)"))
          | ((d.measure == "Employment") & (d.units == "Thousands of jobs"))]
    p = d.pivot_table(index=["naics", "year"], columns="measure", values="value", aggfunc="first")
    names = d.drop_duplicates("naics").set_index("naics").industry
    bls = {}
    for i in BLS_PROD:
        x = p.loc[i]
        o, hr, j = (growth_acc(x[c]) for c in ("Real sectoral output", "Hours worked", "Employment"))
        pa = o["acc"] - hr["acc"]
        bls[i] = dict(industry=names[i], prod_acc=pa, output=o, hours=hr, jobs=j, w=float(x.loc[2019, "Employment"]),
                      label=label(pa, o["acc"], hr["acc"]))
    w = np.array([bls[i]["w"] for i in BLS_PROD])
    w = w / w.sum()
    bagg = {k: float(w @ [bls[i][k2]["acc"] if k2 else bls[i]["prod_acc"] for i in BLS_PROD])
            for k, k2 in (("prod_acc", None), ("out_acc", "output"), ("hrs_acc", "hours"), ("job_acc", "jobs"))}
    bagg["annual_jobs"] = {y: float(w @ [bls[i]["jobs"]["annual"][y] for i in BLS_PROD]) for y in (2022, 2023, 2024, 2025)}
    bagg["label"] = label(bagg["prod_acc"], bagg["out_acc"], bagg["hrs_acc"])
    return dict(bea=bea, bea_agg=agg, bls=bls, bls_agg=bagg)


# ---------------------------------------------------------------- 2. terciles
def terciles(panel, w19, Ecol, wcol, nb):
    e1 = panel.groupby("naics")[Ecol].first().reindex(w19.index)
    q1, q2 = E.wquant(e1.to_numpy(), w19.to_numpy(), 1 / 3), E.wquant(e1.to_numpy(), w19.to_numpy(), 2 / 3)
    df = panel.copy()
    df["Ttop"] = (df[Ecol] >= q2).astype(float)
    df["Tbot"] = (df[Ecol] <= q1).astype(float)
    years = sorted(df.year.unique())
    ek = [k for k in years if k != E.REF]
    cols = []
    for z in ("Ttop", "Tbot"):
        for k in ek:
            df[f"{z}_{k}"] = df[z] * (df.year == k)
            cols.append(f"{z}_{k}")
    m = E.ES(df, "y", cols, wcol, E.REF)
    n = len(ek)
    R = np.zeros((n + 3, 2 * n))
    for j in range(n):
        R[j, j], R[j, n + j] = 1, -1
    for k in E.HEAD:
        j = ek.index(k)
        R[n, j] += 1 / 3
        R[n, n + j] -= 1 / 3
        R[n + 1, j] += 1 / 3
        R[n + 2, n + j] += 1 / 3
    est, se, t, _ = boot_draws(m, R, nb=nb)
    names = [str(k) for k in ek] + ["head_top_minus_bottom", "head_top_vs_middle", "head_bottom_vs_middle"]
    pre = [j for j, k in enumerate(ek) if k < E.REF]
    c, extra = summarize(est, se, t, names, sim=list(range(n)), pre=pre)
    g = df.groupby("naics")[["Ttop", "Tbot"]].first().reindex(w19.index)
    return dict(cut=[float(q1), float(q2)], n_top=int(g.Ttop.sum()), n_bot=int(g.Tbot.sum()),
                emp_share_top=float(w19[g.Ttop == 1].sum() / w19.sum()),
                emp_share_bot=float(w19[g.Tbot == 1].sum() / w19.sum()), coefs=c, **extra)


# ---------------------------------------------------------------- 4. Delta^SD FLCI
def cv_alpha(tb, alpha):
    f = lambda c: stats.norm.cdf(c - tb) - stats.norm.cdf(-c - tb) - (1 - alpha)
    return optimize.brentq(f, 0.0, tb + 10.0)


class SD:
    def __init__(self, beta, Sigma, years, ref, post):
        self.b, self.S = np.asarray(beta), np.asarray(Sigma)
        self.yrs = [k for k in years if k != ref]
        full = list(years)
        n = len(full)
        Dfull = np.zeros((n - 2, n))
        for i in range(n - 2):
            Dfull[i, i:i + 3] = [1, -2, 1]
        self.D = np.delete(Dfull, full.index(ref), axis=1)
        self.P = np.linalg.pinv(self.D)
        assert np.allclose(self.D @ self.P, np.eye(n - 2))
        self.lin = np.array([k - ref for k in self.yrs], float)
        assert np.allclose(self.D @ self.lin, 0)
        self.pre = [j for j, k in enumerate(self.yrs) if k < ref]
        self.post = [self.yrs.index(k) for k in post]
        seq = np.append(self.b[self.pre], 0.0)
        self.Mbar = float(np.max(np.abs(seq[2:] - 2 * seq[1:-1] + seq[:-2])))

    def g(self, w, l):
        g = np.zeros(len(self.yrs))
        g[self.pre], g[self.post] = -w, l
        return g

    def frontier(self, l):
        """Candidate weights w: the GLS extrapolation, the minimum-bias LP solution, and the
        minimum-variance w under each cap h on ||P'g||_1 (61-point grid). Independent of M and alpha."""
        key = tuple(np.round(l, 12))
        if key in getattr(self, "_fr", {}):
            return self._fr[key]
        npre = len(self.pre)
        Aeq = self.lin[self.pre][None, :]
        beq = np.array([l @ self.lin[self.post]])
        Ppre, c0 = self.P[self.pre].T, self.P[self.post].T @ l       # c(w) = -Ppre w + c0
        m9 = Ppre.shape[0]
        Spp = self.S[np.ix_(self.pre, self.pre)]
        Spq = self.S[np.ix_(self.pre, self.post)] @ l
        K = np.block([[2 * Spp, Aeq.T], [Aeq, np.zeros((1, 1))]])
        w_gls = np.linalg.solve(K, np.concatenate([2 * Spq, beq]))[:npre]
        cv = lambda w: -Ppre @ w + c0
        A_ub = np.block([[-Ppre, -np.eye(m9)], [Ppre, -np.eye(m9)]])
        b_ub = np.concatenate([-c0, c0])
        lp = optimize.linprog(np.r_[np.zeros(npre), np.ones(m9)], A_ub=A_ub, b_ub=b_ub,
                              A_eq=np.c_[Aeq, np.zeros((1, m9))], b_eq=beq, bounds=[(None, None)] * (npre + m9))
        hmin, hmax = lp.fun, np.abs(cv(w_gls)).sum()
        obj = lambda x: x[:npre] @ Spp @ x[:npre] - 2 * x[:npre] @ Spq
        jac = lambda x: np.r_[2 * Spp @ x[:npre] - 2 * Spq, np.zeros(m9)]
        Jeq = np.r_[Aeq[0], np.zeros(m9)][None, :]
        J1 = np.c_[Ppre, np.eye(m9)]                      # u - c(w) >= 0
        J2 = np.c_[-Ppre, np.eye(m9)]                     # u + c(w) >= 0
        J3 = np.r_[np.zeros(npre), -np.ones(m9)][None, :]
        cands = [w_gls, lp.x[:npre]]
        prev = w_gls
        for h in np.linspace(hmin, hmax, 61)[::-1]:
            cons = [dict(type="eq", fun=lambda x: np.array([Aeq[0] @ x[:npre] - beq[0]]), jac=lambda x: Jeq),
                    dict(type="ineq", fun=lambda x: x[npre:] - cv(x[:npre]), jac=lambda x: J1),
                    dict(type="ineq", fun=lambda x: x[npre:] + cv(x[:npre]), jac=lambda x: J2),
                    dict(type="ineq", fun=lambda x, h=h: np.array([h * (1 + 1e-9) - x[npre:].sum()]), jac=lambda x: J3)]
            r = optimize.minimize(obj, np.r_[prev, np.abs(cv(prev))], jac=jac, constraints=cons, method="SLSQP",
                                  options=dict(maxiter=1000, ftol=1e-15))
            if r.success:
                prev = r.x[:npre]
                cands.append(prev)
        self._fr = {**getattr(self, "_fr", {}), key: (cands, Aeq, beq)}
        return self._fr[key]

    def flci(self, l, M, alpha):
        l = np.asarray(l, float)
        var = lambda w: self.g(w, l) @ self.S @ self.g(w, l)
        cvec = lambda w: self.P.T @ self.g(w, l)
        cands, Aeq, beq = self.frontier(l)
        if M == 0:
            cands = cands[:1]                                 # GLS is optimal when the bias is zero
        best = None
        for w in cands:
            if abs(Aeq[0] @ w - beq[0]) > 1e-8:
                continue
            sd = np.sqrt(var(w))
            mb = M * np.abs(cvec(w)).sum()
            chi = sd * cv_alpha(mb / sd, alpha)
            if best is None or chi < best[0]:
                best = (chi, w, sd, mb)
        chi, w, sd, mb = best
        th = l @ self.b[self.post] - w @ self.b[self.pre]
        return dict(est=float(th), half=float(chi), lo=float(th - chi), hi=float(th + chi), sd=float(sd),
                    maxbias=float(mb), w=[float(x) for x in w],
                    pct=float(E.pct(th)), ci=[float(E.pct(th - chi)), float(E.pct(th + chi))])

    def idset(self, l, M):
        l = np.asarray(l, float)
        Dpre, Dpost = self.D[:, self.pre], self.D[:, self.post]
        r0 = Dpre @ self.b[self.pre]
        A_ub = np.vstack([Dpost, -Dpost])
        b_ub = np.concatenate([M - r0, M + r0])
        out = []
        for s in (1, -1):
            r = optimize.linprog(s * l, A_ub=A_ub, b_ub=b_ub + 1e-12, bounds=[(None, None)] * len(self.post))
            if not r.success:
                return None
            out.append(s * r.fun)
        lo_d, hi_d = out
        base = l @ self.b[self.post]
        return [float(E.pct(base - hi_d)), float(E.pct(base - lo_d))]

    def linear_extrap(self, l):
        l = np.asarray(l, float)
        xp = self.lin[self.pre]
        X = np.c_[np.ones_like(xp), xp]
        H = np.linalg.solve(X.T @ X, X.T)
        Xq = np.c_[np.ones(len(self.post)), self.lin[self.post]]
        gpre = -(Xq @ H).T @ l
        g = np.zeros(len(self.yrs))
        g[self.pre], g[self.post] = gpre, l
        ex = g @ self.b
        se = float(np.sqrt(g @ self.S @ g))
        slope = float((H @ self.b[self.pre])[1])
        return dict(excess=float(E.pct(ex)), se_logpts=se, slope_pct_per_year=float(100 * slope),
                    ci90_descr=[float(E.pct(ex - 1.645 * se)), float(E.pct(ex + 1.645 * se))])


def honest(panel, Ecol, wcol, nb):
    df = panel.copy()
    years = sorted(df.year.unique())
    cols = E.event_xcols(df, Ecol, years, E.REF)
    m = E.ES(df, "y", cols, wcol, E.REF)
    K = len(cols)
    est, se, t, db = boot_draws(m, np.eye(K), nb=nb)
    Sig = np.cov(db.T)
    sd = SD(m.b, Sig, years, E.REF, list(E.HEAD))
    targets = {"avg_2023_25": np.ones(3) / 3, "y2025": np.array([0, 0, 1.0])}
    out = dict(Mbar=sd.Mbar, Mbar_pct=100 * sd.Mbar, se_boot=[float(x) for x in np.sqrt(np.diag(Sig))],
               se_crv1=[float(x) for x in se], targets={})
    for nm, l in targets.items():
        r = dict(point=float(E.pct(l @ m.b[sd.post])), linear_extrap=sd.linear_extrap(l), M={})
        for f in (0.0, 0.5, 1.0):
            M = f * sd.Mbar
            r["M"][str(f)] = dict(M=M, flci90=sd.flci(l, M, 0.10), flci95=sd.flci(l, M, 0.05), idset=sd.idset(l, M))
        out["targets"][nm] = r
    return out


# ---------------------------------------------------------------- 3. state-panel drops
def state_drops():
    import p18b_look1 as R
    keep = lambda r: {k: r[k] for k in ("b", "se", "p0", "lo", "hi", "n")}
    c, cov, geo = R.final_setup()
    c = c[c[["D1", "B"]].notna().all(axis=1)].reset_index(drop=True)
    Wsec = R.sector_draws(R.SEED, c.sector.unique(), 9999)
    base = ["empshock"] + R.AI

    def grads(cs, regs):
        des = R.Design(cs.reset_index(drop=True), regs)
        V = des.V(Wsec)
        cs = des.cs
        return {nm: keep(R.wcr(des, cs.dg, cs[col], V)) for nm, col in (("rps", "D1"), ("btos", "B"))}

    res = dict(frozen=grads(c, base))
    ci = c[c.sector != "51"]
    regs_i = ["empshock"] + [a for a in R.AI if ci[a].abs().sum() > 0]
    res["drop_info"] = dict(cells=int(len(ci)), regressors=regs_i, lines_dropped=sorted(int(x) for x in c[c.sector == "51"].line.unique()),
                            **grads(ci, regs_i))
    prod = c.line.isin(list(L.AI_PRODUCING))
    share = (c[prod].groupby("state").emp2019.sum() / c.groupby("state").emp2019.sum()).fillna(0).sort_values(ascending=False)
    hubs = share.index[:5].tolist()
    ch = c[~c.state.isin(hubs)]
    res["drop_hubs"] = dict(states=hubs, producer_share_pct={s: float(100 * share[s]) for s in share.index[:7]},
                            cells=int(len(ch)), **grads(ch, base))
    return res


# ---------------------------------------------------------------- main
def main(out: Path, pilot: bool):
    out.mkdir(parents=True, exist_ok=True)
    nb = 199 if pilot else E.B
    panel, w19 = build_panel()
    res = dict(label=LABEL, spec="p18b_event_study_spec_v1.md, Addendum (follow-ups), 2026-12-07 (commit f9bc159c)",
               pilot=pilot, B=nb, seed=E.SEED)
    if pilot:
        rng = np.random.default_rng(1)
        a = rng.normal(size=panel.naics.nunique())
        panel["y"] = panel.naics.map(dict(zip(sorted(panel.naics.unique()), a))) + rng.normal(0, .05, len(panel))
    else:
        old = json.loads((ES_DIR / "results.json").read_text())
        chk = {ex: (E.head_point(panel, f"E_{ex}"), old["results"][ex]["main_wls"]["coefs"]["head"]["b"]) for ex in ("rps", "eloundou")}
        res["reproduce_headline"] = {k: dict(now=v[0], frozen=v[1]) for k, v in chk.items()}
        assert all(abs(a - b) < 1e-10 for a, b in chk.values()), chk
        res["producers"] = producers()
    info = panel.naics.str.startswith("51")
    res["info_industries"] = sorted(panel[info].naics.unique().tolist())
    res["terciles"], res["drop_info_es"], res["honest"] = {}, {}, {}
    for ex in ("rps", "eloundou"):
        Ec = f"E_{ex}"
        for wn, wc in (("wls", "w"), ("equal", "one")):
            key = f"{ex}_{wn}"
            res["terciles"][key] = terciles(panel, w19, Ec, wc, nb)
            r = E.run_spec(panel[~info], Ec, wcol=wc, nb=nb)
            r.pop("_b", None)
            res["drop_info_es"][key] = r
            res["honest"][key] = honest(panel, Ec, wc, nb)
            (out / "results.json").write_text(json.dumps(res, indent=1, default=float))
            print(key, "done", flush=True)
    if not pilot:
        res["state_drops"] = state_drops()
    (out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    tables(res, out)


def f(c, k="ci90"):
    return f"{c['pct']:+.2f} [{c[k][0]:+.2f}, {c[k][1]:+.2f}]"


def tables(res, out):
    T = [f"# P18b follow-up checks ({LABEL})", "",
         f"Spec: {res['spec']}. B = {res['B']}, seed {res['seed']}. Event-study entries: 100(exp b - 1)% [pointwise 90%].", ""]
    if "producers" in res:
        P = res["producers"]
        T += ["## 1. AI producers: output versus jobs (acceleration = 2023-25 mean minus 2014-19 mean, points a year)", "",
              "| BEA line | Productivity | Real VA | Jobs (QCEW) | Jobs growth 2022 / 23 / 24 / 25 | Reading |", "|---|---:|---:|---:|---|---|"]
        for l, r in P["bea"].items():
            a = r["jobs"]["annual"]
            T.append(f"| {l} {r['industry']} | {r['prod_acc']:+.2f} | {r['output']['acc']:+.2f} | {r['jobs']['acc']:+.2f} | "
                     f"{a[2022]:+.1f} / {a[2023]:+.1f} / {a[2024]:+.1f} / {a[2025]:+.1f} | {r['label']} |")
        g = P["bea_agg"]
        a = g["annual_jobs"]
        T.append(f"| **Four lines (2019 VA weights)** | {g['prod_acc']:+.2f} | {g['out_acc']:+.2f} | {g['job_acc']:+.2f} | "
                 f"{a[2022]:+.1f} / {a[2023]:+.1f} / {a[2024]:+.1f} / {a[2025]:+.1f} | {g['label']} |")
        T += ["", "| BLS industry | Output/hour | Output | Hours | Jobs | Jobs growth 2022 / 23 / 24 / 25 | Reading |",
              "|---|---:|---:|---:|---:|---|---|"]
        for i, r in P["bls"].items():
            a = r["jobs"]["annual"]
            T.append(f"| {i} {r['industry']} | {r['prod_acc']:+.2f} | {r['output']['acc']:+.2f} | {r['hours']['acc']:+.2f} | "
                     f"{r['jobs']['acc']:+.2f} | {a[2022]:+.1f} / {a[2023]:+.1f} / {a[2024]:+.1f} / {a[2025]:+.1f} | {r['label']} |")
        g = P["bls_agg"]
        a = g["annual_jobs"]
        T += [f"| **Seven (2019 job weights)** | {g['prod_acc']:+.2f} | {g['out_acc']:+.2f} | {g['hrs_acc']:+.2f} | {g['job_acc']:+.2f} | "
              f"{a[2022]:+.1f} / {a[2023]:+.1f} / {a[2024]:+.1f} / {a[2025]:+.1f} | {g['label']} |", ""]
    T += ["## 2. Exposure terciles (top minus bottom; middle tercile is the reference)", "",
          "| Exposure, weights | Cutoffs (IQR units) | n top / bottom | Avg 2023-25 top - bottom | 2025 top - bottom | Top vs middle | Bottom vs middle | Lead sup-t (p) |",
          "|---|---|---|---:|---:|---:|---:|---|"]
    for k, r in res["terciles"].items():
        c = r["coefs"]
        T.append(f"| {k} | {r['cut'][0]:.2f} / {r['cut'][1]:.2f} | {r['n_top']} / {r['n_bot']} | {f(c['head_top_minus_bottom'])} | "
                 f"{f(c['2025'])} | {f(c['head_top_vs_middle'])} | {f(c['head_bottom_vs_middle'])} | "
                 f"{r['pretrend']['sup_t']:.2f} ({r['pretrend']['p']:.3f}) |")
    T += ["", "| Year | " + " | ".join(res["terciles"]) + " |", "|---|" + "---:|" * len(res["terciles"])]
    for y in [str(k) for k in range(2015, 2026) if k != 2022]:
        T.append(f"| {y} | " + " | ".join(f(r["coefs"][y]) for r in res["terciles"].values()) + " |")
    T += ["", "## 3. Drops", ""]
    if "state_drops" in res:
        S = res["state_drops"]
        T += [f"Tech-hub states (rule: top-5 share of 2019 matched-cell jobs in the four producer lines): {', '.join(S['drop_hubs']['states'])}.", "",
              "| State panel (annual gradient) | RPS [90%] | BTOS [90%] | Cells |", "|---|---:|---:|---:|"]
        for nm, k in (("Frozen", "frozen"), ("Drop information (NAICS 51)", "drop_info"), ("Drop top-5 tech-hub states", "drop_hubs")):
            r = S[k]
            T.append(f"| {nm} | {r['rps']['b']:+.3f} [{r['rps']['lo']:+.3f}, {r['rps']['hi']:+.3f}] | "
                     f"{r['btos']['b']:+.4f} [{r['btos']['lo']:+.4f}, {r['btos']['hi']:+.4f}] | {r['rps']['n']} |")
        T.append("")
    T += [f"Event study, NAICS 51 dropped ({', '.join(res['info_industries'])}):", "",
          "| Exposure, weights | Avg 2023-25 [90%] | 95% | 2025 [90%] | Lead sup-t (p) |", "|---|---:|---:|---:|---|"]
    for k, r in res["drop_info_es"].items():
        c = r["coefs"]
        T.append(f"| {k} (N = {r['n_ind']}) | {f(c['head'])} | {f(c['head'], 'ci95')} | {f(c['2025'])} | "
                 f"{r['pretrend']['sup_t']:.2f} ({r['pretrend']['p']:.3f}) |")
    T += ["", "## 4. Trend-continuation bound (Rambachan-Roth Delta^SD(M), FLCI)", "",
          "| Exposure, weights | Target | Point | M (x Mbar) | FLCI 90% | FLCI 95% | Identified set | Linear extrap. of leads: excess [descr. 90%] |",
          "|---|---|---:|---|---:|---:|---|---|"]
    for k, r in res["honest"].items():
        for tn, tr in r["targets"].items():
            le = tr["linear_extrap"]
            for fm, mr in tr["M"].items():
                ids = "empty" if mr["idset"] is None else f"[{mr['idset'][0]:+.2f}, {mr['idset'][1]:+.2f}]"
                T.append(f"| {k} | {tn} | {tr['point']:+.2f} | {fm} (M = {100 * mr['M']:.2f} pp) | "
                         f"[{mr['flci90']['ci'][0]:+.2f}, {mr['flci90']['ci'][1]:+.2f}] | [{mr['flci95']['ci'][0]:+.2f}, {mr['flci95']['ci'][1]:+.2f}] | "
                         f"{ids} | {le['excess']:+.2f} [{le['ci90_descr'][0]:+.2f}, {le['ci90_descr'][1]:+.2f}] |")
    T += ["", "Mbar = largest absolute second difference of the leads (with the reference zero). FLCI centers equal the "
          "affine estimate l'b_post - w'b_pre; at M = 0 this is the minimum-variance linear extrapolation through the reference year."]
    (out / "tables.md").write_text("\n".join(T) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--pilot", action="store_true")
    a = ap.parse_args()
    main(a.out, a.pilot)
