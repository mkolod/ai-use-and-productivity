"""P18b look-1 Rambachan-Roth smoothness bounds with BROAD-SECTOR-clustered covariance
(EXPLORATORY, NOT PRE-REGISTERED; 2026-12-08, after the look-1 results and the v2 inference).

Same Delta^SD(M) FLCI as p18b_followups.honest (look-1 estimator: all 2015-21 leads plus the
reference zero), but Sigma is the covariance of the coefficient vector over B sector-level wild
bootstrap draws (Webb six-point, one draw per broad NAICS sector, 12 clusters, unrestricted,
seed 20261207: the same RNG stream as p18b_v2_inference.sector_boot) instead of industry-level draws.
Targets: average 2023-25 and 2025. M in {0, 0.5, 1} x M-bar, for two M-bar versions:
  - look1: max |second difference| over all leads 2015-21 plus the reference zero (look-1 rule);
  - frozen: max |second difference| 2016-18 on the 2015-19 leads (v2_inference mbar.json, tables §7).
Two estimator-weight variants:
  - "sector-optimal": w_M minimizes the FLCI half-length under the sector Sigma (the literal swap).
    With 12 clusters the sector Sigma has rank <= 11 and a near-zero smallest eigenvalue for 10
    coefficients, so the minimum-variance w loads on that direction and its variance is badly
    understated (diagnostics printed);
  - "industry-chosen": w_M is the look-1 weight (chosen under the industry Sigma), and only its
    standard deviation and the FLCI half-length are recomputed under the sector Sigma.
Headline intervals for the industry-chosen w use the sector wild bootstrap-t (CRV1 by sector,
percentile-t) for g'b, widened by the worst-case bias on each side for M > 0 (the look-2 rule).
Also, for the look-2 pre-registration (detectability only, no data from 2026 exists):
  - the look-2 estimator (weights on the 2015-19 leads only) on the 2025 level (look-1 analog of step 1);
  - approximate 80%-power detectable effects for the 2026 level against the trend (step 1) and the
    increment b2026 - b2025 (step 2), on Sigma augmented with a 2026 coefficient that copies the 2025
    coefficient's variance and covariances with other years, and whose covariance with 2025 is the
    mean post-period covariance (independent year shocks around a common reference shock).

Usage: p18b_rr_sector.py --out DIR [--boot B]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402

LABEL = "exploratory, not pre-registered (sector-clustered trend bounds after the look-1 reviews)"
FU = HERE / "followups_2026-12-07" / "results.json"
MBAR = HERE / "v2_inference_2026-12-08" / "mbar.json"
FRACS = (0.0, 0.5, 1.0)
TARGETS = {"avg_2023_25": np.ones(3) / 3, "y2025": np.array([0, 0, 1.0])}


def sector_draws(m, onehot, nb, seed=E.SEED, chunk=500):
    """Unrestricted sector wild bootstrap (stream of V.sector_boot): coefficient draws (n, K) and
    per-cluster score draws (n, C, K) for CRV1 standard errors of any linear combination."""
    C = onehot.shape[1]
    sec_of = onehot.argmax(axis=1)
    rng = np.random.default_rng(seed)
    ds, ss = [], []
    for s0 in range(0, nb, chunk):
        n = min(chunk, nb - s0)
        v = E.WEBB[rng.integers(0, 6, size=(n, C))][:, sec_of]
        e = m._dm(v[:, :, None] * m.u[None])
        db = np.einsum("kgt,ngt->nk", m.A, e)
        ub = e - np.einsum("gtk,nk->ngt", m.X, db)
        ds.append(db)
        ss.append(np.einsum("ngk,gc->nck", np.einsum("kgt,ngt->ngk", m.A, ub), onehot))
    return np.concatenate(ds), np.concatenate(ss)


class BT:
    """Sector wild bootstrap-t (WCU percentile-t, CRV1 by sector) for a fixed combination g'b; for M > 0
    the interval is widened by the worst-case bias on each side (the look-2 pre-registration's rule)."""

    def __init__(self, m, onehot, db, sc):
        self.b, self.db, self.sc = m.b, db, sc
        self.sc0 = np.einsum("gk,gc->ck", np.einsum("kgt,gt->gk", m.A, m.u), onehot)
        C = onehot.shape[1]
        N, K = m.G * m.T, m.G + m.T - 1 + m.X.shape[-1]
        self.cfac = C / (C - 1) * (N - 1) / (N - K)

    def crit(self, g, alpha):
        t = (self.db @ g) / np.sqrt(self.cfac * ((self.sc @ g) ** 2).sum(axis=1))
        return float(np.quantile(np.abs(t), 1 - alpha))

    def interval(self, g, mb, alpha):
        est = float(g @ self.b)
        se = float(np.sqrt(self.cfac * ((self.sc0 @ g) ** 2).sum()))
        c = self.crit(g, alpha)
        h = c * se + mb
        return dict(est=est, se_crv1=se, crit=c, maxbias=mb, half=h, pct=float(E.pct(est)),
                    ci=[float(E.pct(est - h)), float(E.pct(est + h))])


def bt_fixed(bt, sel, ev, l, M, alpha):
    w = np.array(sel.flci(l, M, alpha)["w"])
    g = ev.g(w, l)
    r = bt.interval(g, M * float(np.abs(ev.P.T @ g).sum()), alpha)
    r["kappa"] = r["crit"] * r["se_crv1"] / float(np.sqrt(g @ ev.S @ g))   # effective multiple of the Sigma SD
    return r


def flci_fixed(sel, ev, l, M, alpha):
    """FLCI with w_M chosen by sel (an SD on another Sigma), sd and half-length evaluated under ev."""
    w = np.array(sel.flci(l, M, alpha)["w"])
    g = ev.g(w, l)
    sd = float(np.sqrt(g @ ev.S @ g))
    mb = M * float(np.abs(ev.P.T @ g).sum())
    chi = sd * F.cv_alpha(mb / sd, alpha)
    th = float(l @ ev.b[ev.post] - w @ ev.b[ev.pre])
    return dict(est=th, half=chi, lo=th - chi, hi=th + chi, sd=sd, maxbias=mb, w=[float(x) for x in w],
                pct=float(E.pct(th)), ci=[float(E.pct(th - chi)), float(E.pct(th + chi))])


def flci_pair(ss, si, l, M, alpha):
    return dict(sector_optimal=ss.flci(l, M, alpha), industry_chosen=flci_fixed(si, ss, l, M, alpha))


def bounds(ss, si, bt, Mbar, targets):
    out = {}
    for nm, l in targets.items():
        r = dict(point=float(E.pct(l @ ss.b[ss.post])), M={})
        for f in FRACS:
            M = f * Mbar
            r["M"][str(f)] = dict(M=M, M_pp=100 * M, flci90=flci_pair(ss, si, l, M, 0.10),
                                  flci95=flci_pair(ss, si, l, M, 0.05), idset=ss.idset(l, M),
                                  bt90=bt_fixed(bt, si, ss, l, M, 0.10), bt95=bt_fixed(bt, si, ss, l, M, 0.05))
            w = np.array(r["M"][str(f)]["flci95"]["sector_optimal"]["w"])
            g = ss.g(w, l)
            r["M"][str(f)]["sector_optimal_sd_under_industry"] = float(np.sqrt(g @ si.S @ g))
        out[nm] = r
    return out


def augment_2026(b, S, ek):
    """Append a 2026 coefficient (see module docstring). Returns beta, Sigma, years incl. ref."""
    K = len(ek)
    j25 = ek.index(2025)
    post = [ek.index(k) for k in E.HEAD]
    Sa = np.zeros((K + 1, K + 1))
    Sa[:K, :K] = S
    Sa[K, :K] = Sa[:K, K] = S[j25]
    pairs = [S[i, j] for a, i in enumerate(post) for j in post[a + 1:]]
    Sa[K, j25] = Sa[j25, K] = float(np.mean(pairs))
    Sa[K, K] = S[j25, j25]
    return np.append(b, b[j25]), Sa, float(np.linalg.eigvalsh(Sa).min())


def mde(ss, si, l, M, alpha, crit):
    """80%-power detectable effect (log points and %) at (M, alpha), true bias zero: industry-chosen w,
    SD under the sector Sigma; normal FLCI, and the bootstrap-t rule (crit * SD + worst-case bias)
    with crit = the look-1 analog combination's bootstrap-t half-width (critical value x CRV1 SE)
    divided by its SD under the sector Sigma."""
    r = flci_fixed(si, ss, l, M, alpha)
    z8 = stats.norm.ppf(0.80)
    th = r["half"] + z8 * r["sd"]
    tb = crit * r["sd"] + r["maxbias"] + z8 * r["sd"]
    return dict(half=r["half"], sd=r["sd"], maxbias=r["maxbias"], mde_logpts=float(th), mde_pct=float(E.pct(th)),
                crit_bt=crit, mde_bt_logpts=float(tb), mde_bt_pct=float(E.pct(tb)), w=r["w"])


def look2_sd(beta, S, years, post):
    sd = F.SD(beta, S, years, E.REF, post)
    sd.pre = [j for j, k in enumerate(sd.yrs) if 2015 <= k <= 2019]     # look-2 estimator: 2015-19 leads only
    return sd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=E.B)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    panel = V.es_setup()[0]
    fu = V.jload(FU)["honest"]
    mb = V.jload(MBAR)["cells"]
    res = dict(label=LABEL, B=a.boot, seed=E.SEED, clusters=None, cells={}, validation={}, look2={})
    for ex in ("rps", "eloundou"):
        for wn, wc in (("wls", "w"), ("equal", "one")):
            key = f"{ex}_{wn}"
            m, ek, rh, df = V.es_model(panel, f"E_{ex}", wcol=wc)
            years = sorted(df.year.unique())
            inds = df.groupby("naics", sort=True).bsec.first()
            cats = sorted(inds.unique())
            onehot = (inds.to_numpy()[:, None] == np.array(cats)[None, :]).astype(float)
            res["clusters"] = len(cats)
            db, scd = sector_draws(m, onehot, a.boot)
            Ss = np.cov(db.T)
            bt = BT(m, onehot, db, scd)
            sd = F.SD(m.b, Ss, years, E.REF, list(E.HEAD))
            mbar = dict(look1=sd.Mbar, frozen=mb[key]["Mbar"])
            assert abs(100 * sd.Mbar - mb[key]["look1_Mbar_all_leads_pp"]) < 1e-9
            _, _, _, dbi = F.boot_draws(m, np.eye(len(ek)), nb=a.boot)
            Si = np.cov(dbi.T)
            sdi = F.SD(m.b, Si, years, E.REF, list(E.HEAD))
            # validation: the industry-clustered covariance reproduces the look-1 FLCI table
            if a.boot == E.B:
                r0 = sdi.flci(TARGETS["avg_2023_25"], 0.0, 0.05)["ci"]
                ref = fu[key]["targets"]["avg_2023_25"]["M"]["0.0"]["flci95"]["ci"]
                res["validation"][key] = dict(industry_flci95_M0=r0, followups=ref,
                                              max_abs_diff=float(np.max(np.abs(np.subtract(r0, ref)))),
                                              se_ratio_sector_over_industry=list(np.sqrt(np.diag(Ss) / np.diag(Si))))
            ev_s, ev_i = np.linalg.eigvalsh(Ss), np.linalg.eigvalsh(Si)
            cell = dict(Mbar_pp={k: 100 * v for k, v in mbar.items()}, se_sector=list(np.sqrt(np.diag(Ss))),
                        eig_ratio_min_max=dict(sector=float(ev_s[0] / ev_s[-1]), industry=float(ev_i[0] / ev_i[-1])),
                        by_mbar={})
            for mk, mv in mbar.items():
                cell["by_mbar"][mk] = bounds(sd, sdi, bt, mv, TARGETS)
            res["cells"][key] = cell
            # look-2 estimator on look-1 data (2025 level; analog of step 1) and detectability
            sd2, sd2i = look2_sd(m.b, Ss, years, [2025]), look2_sd(m.b, Si, years, [2025])
            l1 = np.array([1.0])
            an = dict(M={})
            for f in (0.0, 0.5):
                an["M"][str(f)] = dict(flci95=flci_pair(sd2, sd2i, l1, f * mbar["frozen"], 0.05),
                                       flci975=flci_pair(sd2, sd2i, l1, f * mbar["frozen"], 0.025),
                                       bt95=bt_fixed(bt, sd2i, sd2, l1, f * mbar["frozen"], 0.05),
                                       bt975=bt_fixed(bt, sd2i, sd2, l1, f * mbar["frozen"], 0.025))
            sd3, sd3i = look2_sd(m.b, Ss, years, [2024, 2025]), look2_sd(m.b, Si, years, [2024, 2025])
            l2 = np.array([-1.0, 1.0])
            an["increment_2025_M0"] = dict(bt95=bt_fixed(bt, sd3i, sd3, l2, 0.0, 0.05),
                                           bt975=bt_fixed(bt, sd3i, sd3, l2, 0.0, 0.025))
            ba, Sa, mineig = augment_2026(m.b, Ss, ek)
            _, Sai, _ = augment_2026(m.b, Si, ek)
            ya = years + [2026]
            s1, s1i = look2_sd(ba, Sa, ya, [2026]), look2_sd(ba, Sai, ya, [2026])
            s2, s2i = look2_sd(ba, Sa, ya, [2025, 2026]), look2_sd(ba, Sai, ya, [2025, 2026])
            det = dict(min_eig_aug=mineig, step1={}, step2={})
            for f in (0.0, 0.5):
                for al in (0.05, 0.025):
                    tag = f"M{f}_a{al}"
                    M = f * mbar["frozen"]
                    c1 = bt_fixed(bt, sd2i, sd2, l1, M, al)["kappa"]
                    c2 = bt_fixed(bt, sd3i, sd3, l2, M, al)["kappa"]
                    det["step1"][tag] = mde(s1, s1i, np.array([1.0]), M, al, c1)
                    det["step2"][tag] = mde(s2, s2i, l2, M, al, c2)
            res["look2"][key] = dict(analog_2025=an, detect=det)
            print(key, f"{time.time() - t0:.0f}s", flush=True)
    V.jdump(res, a.out / "results.json")
    tables(res, a.out)


def ci(r):
    return f"{r['ci'][0]:+.2f} to {r['ci'][1]:+.2f}"


def verdict(r):
    lo, hi = r["ci"]
    return "excludes 0" if lo > 0 or hi < 0 else "covers 0"


def tables(res, out):
    T = [f"# P18b look-1 trend bounds, sector-clustered ({res['label']})", "",
         f"Δ^SD(M) FLCI (Rambachan–Roth), look-1 estimator (2015–21 leads + reference zero). Σ = covariance of "
         f"{res['B']:,} broad-sector wild bootstrap coefficient draws ({res['clusters']} clusters, Webb, seed {res['seed']}). "
         "Percent per IQR of exposure, intervals converted at the endpoints. Industry-clustered intervals (followups_2026-12-07) "
         "are invalid under sector × year shocks and are not repeated here. Headline: industry-chosen w (the look-1 weights) with "
         "its interval from the sector wild bootstrap-t (CRV1 by sector, percentile-t), widened by the worst-case bias M·‖P′g‖₁ on each "
         "side for M > 0 (the look-2 rule). The normal FLCI on the bootstrap covariance is shown beside it; it uses the normal critical "
         "value on an uncorrected 12-cluster covariance and is too narrow. The sector-optimal w is shown for completeness but is not credible: the 12-cluster Σ "
         "is near-singular (smallest/largest eigenvalue " + ", ".join(f"{k} {c['eig_ratio_min_max']['sector']:.0e}" for k, c in res["cells"].items())
         + "), and the optimal w loads on its smallest direction, whose SD under the industry Σ is far larger.", ""]
    if res["validation"]:
        T += ["Validation: industry-clustered Σ reproduces the look-1 95% FLCI at M = 0, max |diff| = "
              + ", ".join(f"{k} {v['max_abs_diff']:.1e}" for k, v in res["validation"].items()) + ".", ""]
    for mk, title in (("look1", "M̄ = look-1 rule (all leads 2015–21 + reference zero)"),
                      ("frozen", "M̄ = frozen rule (2015–19 leads, second differences 2016–18; tables §7)")):
        T += [f"## {title}", "",
              "| Exposure, weights | Target | Point | M̄ (pp) | M | Bootstrap-t 90% | Bootstrap-t 95% | 95% verdict | "
              "Normal FLCI 95% | Sector-optimal w: 95% | its SD sector / industry Σ (pp) |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for key, c in res["cells"].items():
            for tn, t in c["by_mbar"][mk].items():
                for f, r in t["M"].items():
                    a5, so = r["flci95"]["industry_chosen"], r["flci95"]["sector_optimal"]
                    T.append(f"| {key} | {tn} | {t['point']:+.2f} | {c['Mbar_pp'][mk]:.3f} | {f} × M̄ | "
                             f"{ci(r['bt90'])} | {ci(r['bt95'])} | {verdict(r['bt95'])} | {ci(a5)} | {ci(so)} | "
                             f"{100 * so['sd']:.2f} / {100 * r['sector_optimal_sd_under_industry']:.2f} |")
        T.append("")
    T += ["## Look-2 estimator on look-1 data (2015–19 leads only; 2025 level vs trend; frozen M̄)", "",
          "| Exposure, weights | Point (%) | M = 0: bootstrap-t 95% / 97.5% | M = 0.5 M̄: bootstrap-t 95% / 97.5% | "
          "Increment 2025 − 2024, M = 0: 95% / 97.5% |",
          "|---|---|---|---|---|"]
    for key, c in res["look2"].items():
        an = c["analog_2025"]["M"]
        inc = c["analog_2025"]["increment_2025_M0"]
        T.append(f"| {key} | {an['0.0']['bt95']['pct']:+.2f} | {ci(an['0.0']['bt95'])} / {ci(an['0.0']['bt975'])} | "
                 f"{ci(an['0.5']['bt95'])} / {ci(an['0.5']['bt975'])} | {inc['bt95']['pct']:+.2f}: {ci(inc['bt95'])} / {ci(inc['bt975'])} |")
    T += ["", "## Look-2 detectable effects (80% power, true bias zero; industry-chosen w, sector Σ; approximate 2026 covariance; % per IQR)", "",
          "| Exposure, weights | Step | SD at M = 0 (pp) | Bootstrap-t: M = 0, 5% / 2.5% | Bootstrap-t: M = 0.5 M̄, 5% / 2.5% | "
          "Normal FLCI: M = 0, 5% / 2.5% | Normal FLCI: M = 0.5 M̄, 5% / 2.5% |", "|---|---|---|---|---|---|---|"]
    for key, c in res["look2"].items():
        d = c["detect"]
        for st in ("step1", "step2"):
            x = d[st]
            T.append(f"| {key} | {'2026 level vs trend' if st == 'step1' else 'increment 2026 − 2025'} | "
                     f"{100 * x['M0.0_a0.05']['sd']:.2f} | {x['M0.0_a0.05']['mde_bt_pct']:.1f} / {x['M0.0_a0.025']['mde_bt_pct']:.1f} | "
                     f"{x['M0.5_a0.05']['mde_bt_pct']:.1f} / {x['M0.5_a0.025']['mde_bt_pct']:.1f} | "
                     f"{x['M0.0_a0.05']['mde_pct']:.1f} / {x['M0.0_a0.025']['mde_pct']:.1f} | "
                     f"{x['M0.5_a0.05']['mde_pct']:.1f} / {x['M0.5_a0.025']['mde_pct']:.1f} |")
    T.append("")
    (out / "tables.md").write_text("\n".join(T))


if __name__ == "__main__":
    main()
