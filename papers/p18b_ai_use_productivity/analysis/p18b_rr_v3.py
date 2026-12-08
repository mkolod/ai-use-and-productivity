"""P18b v3 (exploratory, not pre-registered; 2026-12-08, after the second-round reviews of the look-1 note).

Four jobs, all on the archived look-1 vintage (2015-2025), nothing from 2026:
 1. Table 9b relabelled and extended. Two affine estimators of the excess over the trend, each named by
    (a) the leads that estimate the drift, (b) the years that calibrate M-bar, (c) the covariance that
    chose the weights:
      - all_leads:  w on the 2015-21 leads (+ reference zero), chosen under the industry Sigma (look-1 rule);
      - prepandemic: w on the 2015-19 leads only, chosen under the industry Sigma (the look-2 estimator);
      - gls_line_1519: Table 9's 'linear trend from pre-pandemic leads' row (GLS line on 2015-19 leads,
        ignoring lead-post covariance), M = 0 only.
    Intervals: sector wild bootstrap-t (12 clusters, CRV1 by sector), with two bias rules for M > 0:
      - pad: +/- worst-case bias added to the symmetric bootstrap-t interval (v2 rule);
      - fold: bias-aware critical value c = max(q_{1-a}|t* + r|, q_{1-a}|t* - r|), r = b_M / se,
        interval est +/- c se (the bootstrap-t analog of Rambachan-Roth's folded-normal cv_a(b/sigma)).
 2. Per-year 12-sector bootstrap-t pointwise and sup-t (simultaneous over all 10 coefficients) bands,
    90% and 95%, and redrawn Figures 1-2.
 3. Frozen look-2 affine weights (versioned JSON): step 1 (2026 level), step 2 (excess increment
    2026 - 2025) and the secondary pooled 2023-26 mean, per exposure and weighting, M in {0, .5, 1} x frozen
    M-bar, chosen at alpha = 0.025 under the archived INDUSTRY-level bootstrap covariance with the
    prospective 2026 extension of p18b_rr_sector.augment_2026; ridge only if ill-conditioned.
 4. Approximate 80%-power detectable effects at 2.5% (and 5% for comparison) for the frozen weights, under
    both bias rules.

Usage: p18b_rr_v3.py --out DIR [--boot B]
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
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_rr_sector as R                                     # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402

LABEL = "exploratory, not pre-registered (v3: relabelled trend bounds, sector bands, frozen look-2 weights)"
MBAR = HERE / "v2_inference_2026-12-08" / "mbar.json"
FRACS = (0.0, 0.5, 1.0)
TARGETS = {"avg_2023_25": ([2023, 2024, 2025], np.ones(3) / 3), "y2025": ([2025], np.array([1.0]))}
RIDGE_COND = 1e10


def sd_obj(beta, S, years, post, leads):
    sd = F.SD(beta, S, years, E.REF, post)
    sd.pre = [j for j, k in enumerate(sd.yrs) if k in leads]
    return sd


def tdraws(bt, g):
    return (bt.db @ g) / np.sqrt(bt.cfac * ((bt.sc @ g) ** 2).sum(axis=1))


def se0(bt, g):
    return float(np.sqrt(bt.cfac * ((bt.sc0 @ g) ** 2).sum()))


def fold_cv(t, r, alpha):
    return float(max(np.quantile(np.abs(t + r), 1 - alpha), np.quantile(np.abs(t - r), 1 - alpha)))


def both_rules(bt, g, mb, alpha):
    est, se = float(g @ bt.b), se0(bt, g)
    t = tdraws(bt, g)
    c0 = float(np.quantile(np.abs(t), 1 - alpha))
    hp = c0 * se + mb
    cf = fold_cv(t, mb / se, alpha)
    hf = cf * se
    return dict(est_logpts=est, pct=float(E.pct(est)), se_crv1=se, maxbias=mb,
                pad=dict(crit=c0, half=hp, ci=[float(E.pct(est - hp)), float(E.pct(est + hp))]),
                fold=dict(crit=cf, half=hf, ci=[float(E.pct(est - hf)), float(E.pct(est + hf))]))


def chosen_g(sel, ev, l, M, alpha):
    w = np.array(sel.flci(l, M, alpha)["w"])
    g = ev.g(w, l)
    return w, g, M * float(np.abs(ev.P.T @ g).sum())


def gls_line_g(b, S, ek, leads, post_years, lw):
    """Table 9 row (p18b_v2_inference trend_g, through_ref=True) on covariance S."""
    yrs = np.array(ek, float)
    pre = [ek.index(k) for k in leads]
    pidx = [ek.index(k) for k in post_years]
    xp, xq = yrs[pre] - E.REF, yrs[pidx] - E.REF
    Si = np.linalg.inv(S[np.ix_(pre, pre)])
    Hs = (xp @ Si) / (xp @ Si @ xp)
    g = np.zeros(len(ek))
    g[pidx] += lw
    g[pre] -= (lw @ xq) * Hs
    return g


def bands(bt, K):
    se = np.array([se0(bt, np.eye(K)[j]) for j in range(K)])
    T = np.stack([tdraws(bt, np.eye(K)[j]) for j in range(K)], axis=1)
    out = {}
    for a in (0.10, 0.05):
        pw = np.quantile(np.abs(T), 1 - a, axis=0)
        sup = float(np.quantile(np.abs(T).max(axis=1), 1 - a))
        out[str(a)] = dict(pointwise_crit=pw.tolist(), sup_crit=sup,
                           pointwise=[[float(E.pct(bt.b[j] - pw[j] * se[j])), float(E.pct(bt.b[j] + pw[j] * se[j]))] for j in range(K)],
                           sup=[[float(E.pct(bt.b[j] - sup * se[j])), float(E.pct(bt.b[j] + sup * se[j]))] for j in range(K)])
    return dict(se_crv1=se.tolist(), pct=[float(E.pct(x)) for x in bt.b[:K]], **out)


def ridge(S):
    ev = np.linalg.eigvalsh(S)
    cond = float(ev[-1] / ev[0]) if ev[0] > 0 else float('inf')
    lam = 0.0
    if ev[0] <= 0 or cond > RIDGE_COND:          # the 2026 extension need not be positive definite
        lam = float(max(0.0, -ev[0]) + 1e-6 * np.mean(np.diag(S)))
        S = S + lam * np.eye(len(S))
    return S, dict(cond=cond, ridge_lambda=lam, min_eig=float(ev[0]), max_eig=float(ev[-1]))


def mde(kappa, t_an, sd, mb, alpha):
    """80%-power detectable effect, true bias zero. CRV1 SE approximated as kappa x sd (kappa from the
    look-1 analog combination); t_an = the analog's bootstrap-t draws."""
    z8 = stats.norm.ppf(0.80)
    se = kappa * sd
    c0 = float(np.quantile(np.abs(t_an), 1 - alpha))
    pad = c0 * se + mb + z8 * sd
    fold = fold_cv(t_an, mb / se, alpha) * se + z8 * sd
    return dict(sd=sd, maxbias=mb, kappa=kappa, pad_logpts=pad, pad_pct=float(E.pct(pad)),
                fold_logpts=fold, fold_pct=float(E.pct(fold)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=E.B)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    panel = V.es_setup()[0]
    mbj = V.jload(MBAR)
    res = dict(label=LABEL, B=a.boot, seed=E.SEED, cells={})
    W = dict(version="look2_weights_v1", created_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             status="DRAFT until committed with the look-2 pre-registration v3",
             vintage=mbj["vintage"], code="papers/p18b_ai_use_productivity/analysis/p18b_rr_v3.py",
             specification=("y_it = ln(output/hours); industry and year effects; event-time interactions E_i x 1[t=k], k != 2022; "
                            "151 archived industries; frozen 2019 employment weights (wls) or equal weights; exposure per frozen IQR"),
             estimator="theta_hat = l' beta_post - w' beta_pre (log points); beta relative to 2022",
             lead_years=[2015, 2016, 2017, 2018, 2019],
             smoothness=("Delta^SD(M): |delta_{t+1} - 2 delta_t + delta_{t-1}| <= M for every second difference over 2015-2026, "
                         "delta_2022 = 0; worst-case bias = M x ||P' g||_1"),
             weight_rule=("w_M minimizes the Rambachan-Roth FLCI half-length at alpha = 0.025 under the archived INDUSTRY-level "
                          "wild bootstrap covariance (9,999 draws, Webb, seed 20261207) of the look-1 coefficients, extended to 2026 "
                          "by p18b_rr_sector.augment_2026 (2026 copies 2025's variance and covariances; cov(2025, 2026) = mean "
                          "post-period covariance), ridge lambda = max(0, -min eigenvalue) + 1e-6 x mean variance, applied only if the extension is not positive definite or its condition number exceeds 1e10. Inference is separate "
                          "(12-sector wild bootstrap-t). Companions and the output/hours split reuse these weights unchanged."),
             cells={})
    for ex in ("rps", "eloundou"):
        for wn, wc in (("wls", "w"), ("equal", "one")):
            key = f"{ex}_{wn}"
            m, ek, rh, df = V.es_model(panel, f"E_{ex}", wcol=wc)
            years = sorted(df.year.unique())
            K = len(ek)
            inds = df.groupby("naics", sort=True).bsec.first()
            cats = sorted(inds.unique())
            onehot = (inds.to_numpy()[:, None] == np.array(cats)[None, :]).astype(float)
            db, scd = R.sector_draws(m, onehot, a.boot)
            Ss = np.cov(db.T)
            bt = R.BT(m, onehot, db, scd)
            _, _, _, dbi = F.boot_draws(m, np.eye(K), nb=a.boot)
            Si = np.cov(dbi.T)
            mbar = dict(frozen_2015_19=mbj["cells"][key]["Mbar"],
                        look1_all_leads=mbj["cells"][key]["look1_Mbar_all_leads_pp"] / 100)
            cell = dict(years=ek, clusters=len(cats), bands=bands(bt, K), table9b={})
            # 1. Table 9b, relabelled
            for est_name, leads in (("all_leads_2015_21", list(range(2015, 2022))), ("prepandemic_2015_19", list(range(2015, 2020)))):
                for tn, (py, l) in TARGETS.items():
                    ss, si = sd_obj(m.b, Ss, years, py, leads), sd_obj(m.b, Si, years, py, leads)
                    for mk, mv in mbar.items():
                        if est_name == "prepandemic_2015_19" and mk != "frozen_2015_19":
                            continue
                        for f in FRACS:
                            M = f * mv
                            r = {}
                            for al in (0.10, 0.05, 0.025):
                                w, g, mb = chosen_g(si, ss, l, M, al)
                                r[str(al)] = both_rules(bt, g, mb, al)
                            r["w"] = [float(x) for x in w]
                            cell["table9b"][f"{est_name}|{tn}|{mk}|{f}"] = dict(
                                leads=leads, mbar_calibration=mk, M=M, M_pp=100 * M, weights_from="industry Sigma (look-1 bootstrap)", **r)
                # Table 9 GLS line (M = 0 only)
            for tn, (py, l) in TARGETS.items():
                g = gls_line_g(m.b, Si, ek, list(range(2015, 2020)), py, l)
                cell["table9b"][f"gls_line_2015_19|{tn}|none|0.0"] = dict(
                    leads=list(range(2015, 2020)), mbar_calibration="none", M=0.0, weights_from="GLS line fit on the leads, industry Sigma (Table 9 row)",
                    **{str(al): both_rules(bt, g, 0.0, al) for al in (0.10, 0.05, 0.025)})
            # 3. frozen look-2 weights
            ba, Sai, _ = R.augment_2026(m.b, Si, ek)
            Sai, cinfo = ridge(Sai)
            ba_s, Sas, _ = R.augment_2026(m.b, Ss, ek)
            ya = years + [2026]
            wc_ = dict(Mbar_frozen=mbar["frozen_2015_19"], covariance_check=cinfo, targets={})
            look2_targets = {"step1_level_2026": ([2026], np.array([1.0])),
                             "step2_excess_increment_2026_minus_2025": ([2025, 2026], np.array([-1.0, 1.0])),
                             "secondary_pooled_2023_26": ([2023, 2024, 2025, 2026], np.ones(4) / 4)}
            for tn, (py, l) in look2_targets.items():
                si, ss = sd_obj(ba, Sai, ya, py, range(2015, 2020)), sd_obj(ba, Sas, ya, py, range(2015, 2020))
                tt = dict(post_years=py, l=[float(x) for x in l], by_M={})
                for f in FRACS:
                    M = f * mbar["frozen_2015_19"]
                    r = si.flci(l, M, 0.025)
                    w = np.array(r["w"])
                    g = si.g(w, l)
                    nb = float(np.abs(si.P.T @ g).sum())
                    tt["by_M"][str(f)] = dict(M_logpts=M, M_pp=100 * M, w=[float(x) for x in w],
                                              w_by_lead_year=dict(zip([str(k) for k in range(2015, 2020)], [float(x) for x in w])),
                                              bias_norm_P_g_l1=nb, worst_case_bias_logpts=M * nb,
                                              sd_industry_logpts=float(np.sqrt(g @ Sai @ g)),
                                              sd_sector_logpts=float(np.sqrt(g @ Sas @ g)),
                                              slope_removed_check=float(w @ np.array([k - E.REF for k in range(2015, 2020)], float)),
                                              l_dot_t=float(l @ np.array([k - E.REF for k in py], float)))
                wc_["targets"][tn] = tt
            W["cells"][key] = wc_
            # 4. detectable effects with the frozen weights
            det = {}
            an = {"step1_level_2026": ([2025], np.array([1.0])), "step2_excess_increment_2026_minus_2025": ([2024, 2025], np.array([-1.0, 1.0]))}
            for tn, (py, l) in an.items():
                si_an, ss_an = sd_obj(m.b, Si, years, py, range(2015, 2020)), sd_obj(m.b, Ss, years, py, range(2015, 2020))
                d = {}
                for f in (0.0, 0.5):
                    M = f * mbar["frozen_2015_19"]
                    w_an, g_an, _ = chosen_g(si_an, ss_an, l, M, 0.025)
                    kappa = se0(bt, g_an) / float(np.sqrt(g_an @ Ss @ g_an))
                    t_an = tdraws(bt, g_an)
                    fz = wc_["targets"][tn]["by_M"][str(f)]
                    for al in (0.05, 0.025):
                        d[f"M{f}_a{al}"] = mde(kappa, t_an, fz["sd_sector_logpts"], fz["worst_case_bias_logpts"], al)
                det[tn] = d
            cell["detect"] = det
            res["cells"][key] = cell
            print(key, f"{time.time() - t0:.0f}s", flush=True)
    V.jdump(res, a.out / "results.json")
    wp = a.out / "look2_weights_v1.json"
    V.jdump(W, wp)
    (a.out / "look2_weights_v1.sha256").write_text(hashlib.sha256(wp.read_bytes()).hexdigest() + "  look2_weights_v1.json\n")
    tables(res, W, a.out)
    figures(res, a.out)


def ci(x):
    return f"{x[0]:+.1f} to {x[1]:+.1f}"


def tables(res, W, out):
    T = [f"# P18b v3 trend bounds, bands and frozen look-2 weights ({res['label']})", "",
         f"Sector wild bootstrap-t, 12 clusters, CRV1 by sector, B = {res['B']:,}, seed {res['seed']}. % per IQR; endpoints converted. "
         "pad = symmetric bootstrap-t interval widened by the worst-case bias (v2 rule); fold = bias-aware critical value "
         "max(q|t*+r|, q|t*-r|), r = bias/SE (v3 rule). Weights chosen under the industry Σ.", "",
         "## 1. Table 9b, relabelled", "",
         "| Cell | Estimator (drift leads) | M̄ calibration | Target | M/M̄ | Center | 95% pad | 95% fold | 97.5% fold | 90% fold |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for key, c in res["cells"].items():
        for k, r in c["table9b"].items():
            est, tn, mk, f = k.split("|")
            T.append(f"| {key} | {est} | {mk} | {tn} | {f} | {r['0.05']['pct']:+.2f} | {ci(r['0.05']['pad']['ci'])} | "
                     f"{ci(r['0.05']['fold']['ci'])} | {ci(r['0.025']['fold']['ci'])} | {ci(r['0.1']['fold']['ci'])} |")
    T += ["", "## 2. Per-year sector bands (90%)", "", "| Cell | Year | % | Pointwise 90% | Sup-t 90% | Pointwise 95% | Sup-t 95% |", "|---|---|---|---|---|---|---|"]
    for key, c in res["cells"].items():
        b = c["bands"]
        for j, y in enumerate(c["years"]):
            T.append(f"| {key} | {y} | {b['pct'][j]:+.2f} | {ci(b['0.1']['pointwise'][j])} | {ci(b['0.1']['sup'][j])} | "
                     f"{ci(b['0.05']['pointwise'][j])} | {ci(b['0.05']['sup'][j])} |")
    T += ["", "## 3. Frozen look-2 weights (w on leads 2015–19; log-point estimator)", "",
          "| Cell | Target | M/M̄ | M (pp/yr²) | w 2015..2019 | ‖P′g‖₁ | worst-case bias (pp) | SD industry / sector (pp) | cond (ridge) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for key, c in W["cells"].items():
        for tn, t in c["targets"].items():
            for f, r in t["by_M"].items():
                T.append(f"| {key} | {tn} | {f} | {r['M_pp']:.3f} | {', '.join(f'{x:+.3f}' for x in r['w'])} | {r['bias_norm_P_g_l1']:.2f} | "
                         f"{100 * r['worst_case_bias_logpts']:.2f} | {100 * r['sd_industry_logpts']:.2f} / {100 * r['sd_sector_logpts']:.2f} | "
                         f"{c['covariance_check']['cond']:.1e} ({c['covariance_check']['ridge_lambda']:.1e}) |")
    T += ["", "## 4. Detectable effects, 80% power, true bias zero (% per IQR; approximate 2026 covariance)", "",
          "| Cell | Step | M = 0: 2.5% fold (5%) | M = 0.5 M̄: 2.5% fold (5%) | M = 0.5 M̄: 2.5% pad (v2 rule) |", "|---|---|---|---|---|"]
    for key, c in res["cells"].items():
        for st, d in c["detect"].items():
            T.append(f"| {key} | {st} | {d['M0.0_a0.025']['fold_pct']:.1f} ({d['M0.0_a0.05']['fold_pct']:.1f}) | "
                     f"{d['M0.5_a0.025']['fold_pct']:.1f} ({d['M0.5_a0.05']['fold_pct']:.1f}) | {d['M0.5_a0.025']['pad_pct']:.1f} |")
    T.append("")
    (out / "tables.md").write_text("\n".join(T))


def figures(res, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    for ex in ("rps", "eloundou"):
        c = res["cells"][f"{ex}_wls"]
        b = c["bands"]
        yrs = sorted(c["years"] + [E.REF])
        ix = {y: j for j, y in enumerate(c["years"])}
        pt = [0.0 if y == E.REF else b["pct"][ix[y]] for y in yrs]
        lo = [0.0 if y == E.REF else b["0.1"]["pointwise"][ix[y]][0] for y in yrs]
        hi = [0.0 if y == E.REF else b["0.1"]["pointwise"][ix[y]][1] for y in yrs]
        slo = [0.0 if y == E.REF else b["0.1"]["sup"][ix[y]][0] for y in yrs]
        shi = [0.0 if y == E.REF else b["0.1"]["sup"][ix[y]][1] for y in yrs]
        fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
        ax.fill_between(yrs, slo, shi, color="#9ecae1", alpha=0.45, lw=0, label="Simultaneous 90% band (sup-t, 12 sectors)")
        ax.errorbar(yrs, pt, yerr=[np.subtract(pt, lo), np.subtract(hi, pt)], fmt="o", color="#08519c",
                    capsize=3, lw=1.2, label="Estimate, pointwise 90% interval (12 sectors)")
        ax.axhline(0, color="#444", lw=0.8)
        ax.axvline(E.REF + 0.5, color="#888", lw=0.8, ls="--")
        name = {"rps": "RPS hours-saved exposure", "eloundou": "Eloundou task exposure"}[ex]
        ax.set_title(f"Output per hour gap, 75th vs 25th percentile of {name}\n(reference {E.REF}; exploratory; "
                     "broad-sector wild cluster bootstrap-t)", fontsize=9)
        ax.set_ylabel("% difference relative to 2022")
        ax.set_xticks(yrs)
        ax.tick_params(labelsize=8)
        ax.legend(fontsize=7, frameon=False, loc="upper left")
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        fig.savefig(out / f"event_study_{ex}_sector.png")
        plt.close(fig)


if __name__ == "__main__":
    main()
