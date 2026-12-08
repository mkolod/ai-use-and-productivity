"""Tables for the P18b design simulation v2 (review round 3) from saved simulation outputs only
(no outcome data read).

Run: PYTHONPATH=src python -m ailabor.analysis.p18b_sim_report_v2 <v1 dir> <v2 dir> <out.md>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.analysis.p18b_sim import ALPHA1, ALPHA2, BENCH1, BENCH2, holm

LOOKS = ((1, ALPHA1, "beta1", BENCH1), (2, ALPHA2, "beta2", BENCH2))


def f1(x):
    return "" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{100 * x:.1f}"


def md(df: pd.DataFrame) -> str:
    return df.to_markdown(index=False)


def labels(d, samp, k, alpha):
    """Per-dose direction labels at look k under Holm at alpha: +1 Positive, -1 Negative, 0."""
    pr, pb = d[f"{samp}_l{k}_rps_p0"].to_numpy(), d[f"{samp}_l{k}_btos_p0"].to_numpy()
    br, bb = d[f"{samp}_l{k}_rps_b"].to_numpy(), d[f"{samp}_l{k}_btos_b"].to_numpy()
    rej = np.array([holm(a, b, alpha) for a, b in zip(pr, pb)]).reshape(-1, 2)
    lr = np.where(rej[:, 0], np.sign(br), 0).astype(int)
    lb = np.where(rej[:, 1], np.sign(bb), 0).astype(int)
    return lr, lb


def module_label(lr, lb, gr, gb):
    """Plan v1.4 section 8. Supportive association: Positive for at least one dose, the other not
    Negative, and the pre-trend of every Positive dose within its gate (if both Positive, both
    must pass). Positive, pre-trend concern: a Positive with the other not Negative but a
    governing gate failing. The plan names no module label otherwise."""
    pos_any = (lr == 1) | (lb == 1)
    neg_any = (lr == -1) | (lb == -1)
    gates_ok = ((lr != 1) | gr) & ((lb != 1) | gb)
    out = np.full(len(np.atleast_1d(lr)), "", dtype=object)
    out[:] = "Undetermined (no Positive or Negative)"
    out[neg_any & ~pos_any] = "No module label (Negative only)"
    out[pos_any & neg_any] = "No module label (Positive and Negative)"
    out[pos_any & ~neg_any & gates_ok] = "Supportive association"
    out[pos_any & ~neg_any & ~gates_ok] = "Positive, pre-trend concern"
    return out


def truth_table(real):
    name = {1: "Positive", 0: "Undetermined", -1: "Negative"}
    rows = []
    for lr in (1, 0, -1):
        for lb in (1, 0, -1):
            r = {"RPS": name[lr], "BTOS": name[lb]}
            for gr, gb, col in ((True, True, "both gates pass"), (False, True, "RPS fails, BTOS passes"),
                                (True, False, "RPS passes, BTOS fails"), (False, False, "both fail")):
                r[col] = module_label(np.array([lr]), np.array([lb]), np.array([gr]), np.array([gb]))[0]
            rows.append(r)
    t = pd.DataFrame(rows)
    obs = ("both fail" if not real["pass_rps_l1"] and not real["pass_btos_l1"] else
           "RPS fails, BTOS passes" if not real["pass_rps_l1"] else
           "RPS passes, BTOS fails" if not real["pass_btos_l1"] else "both gates pass")
    return t, obs


def combined_v2(d: pd.DataFrame, meta: dict, real: dict, samp="all"):
    """Item 4 outputs per scenario from the v2 B = 499 rerun."""
    sd1, sdB = meta["sd1"], meta["sdB"]
    gb_l1, gb_l2 = real["gate_btos_l1"], real["gate_btos_l2"]
    rows_a, rows_b, rows_c = [], [], []
    for scen in d.scenario.unique():
        x = d[d.scenario == scen]
        n = len(x)
        lab = {k: labels(x, samp, k, a) for k, a, _, _ in LOOKS}
        hi1, hi2 = x[f"{samp}_l1_rps_hi"].to_numpy(), x[f"{samp}_l2_rps_hi"].to_numpy()
        plr1 = np.abs(x[f"{samp}_placebo_b"].to_numpy()) <= BENCH1
        plr2 = np.abs(x[f"{samp}_placebo_b2"].to_numpy()) <= BENCH2
        plb = x[f"{samp}_placebo_btos_b"].to_numpy()
        plb1, plb2 = np.abs(plb) <= gb_l1, np.abs(plb) <= gb_l2
        m1 = module_label(*lab[1], plr1, plb1)
        m2 = module_label(*lab[2], plr2, plb2)
        sup1, sup2 = m1 == "Supportive association", m2 == "Supportive association"
        lr1, lb1 = lab[1]
        lr2, lb2 = lab[2]
        null = x.beta1.iloc[0] == 0
        allr = np.column_stack([lr1, lb1, lr2, lb2])
        false_lab = (allr != 0).any(axis=1) if null else (allr == -1).any(axis=1)
        # conditional look-1 feasibility given the REAL gates (RPS fails at +0.34; BTOS per real)
        m1_real = module_label(lr1, lb1, np.full(n, real["pass_rps_l1"]), np.full(n, real["pass_btos_l1"]))
        rows_a.append({
            "Scenario": scen, "R": n,
            "P(upper < +0.263/pt), look 1": f1(np.mean(hi1 < 0.263)),
            "P(upper < +0.263/pt), look 2": f1(np.mean(hi2 < 0.263)),
            "P(upper < +0.198/pt), look 2": f1(np.mean(hi2 < BENCH2)),
            "Mean upper, multiples of benchmark, look 1 / 2":
                f"{np.nanmean(hi1) / BENCH1:.1f} / {np.nanmean(hi2) / BENCH2:.1f}"})
        rows_b.append({
            "Scenario": scen,
            "RPS Positive, look 1": f1(np.mean(lr1 == 1)), "BTOS Positive, look 1": f1(np.mean(lb1 == 1)),
            "BTOS Positive & RPS Undetermined, look 1": f1(np.mean((lb1 == 1) & (lr1 == 0))),
            "Supportive look 1, simulated gates": f1(np.mean(sup1)),
            "Supportive look 1, given real gates": f1(np.mean(m1_real == "Supportive association")),
            "Positive, pre-trend concern, given real gates": f1(np.mean(m1_real == "Positive, pre-trend concern")),
            "Supportive, either look (simulated gates)": f1(np.mean(sup1 | sup2)),
            "Supportive, both looks": f1(np.mean(sup1 & sup2)),
            ("Any false direction label (null rejection, 4 tests)" if null else
             "Any false direction label (any Negative, 4 tests)"): f1(np.mean(false_lab))})
        r = {"Scenario": scen}
        for alpha, an in ((ALPHA1, "2%"), (ALPHA2, "8%")):
            for k in (1, 2):
                lr, lb = labels(x, samp, k, alpha)
                r[f"RPS Positive at {an}, look {k}"] = f1(np.mean(lr == 1))
                r[f"BTOS Positive at {an}, look {k}"] = f1(np.mean(lb == 1))
        rows_c.append(r)
    return pd.DataFrame(rows_a), pd.DataFrame(rows_b), pd.DataFrame(rows_c)


def final_resolution(d499: pd.DataFrame, dfin: pd.DataFrame, samp="all"):
    rows = []
    for name, d in (("B = 499 (v1 rerun)", d499), ("B = 9,999", dfin)):
        for scen in dfin.scenario.unique():
            x = d[d.scenario == scen]
            if x.empty:
                continue
            r = {"Run": name, "Scenario": scen, "R": len(x)}
            for k, alpha, bcol, bench in LOOKS:
                lr, lb = labels(x, samp, k, alpha)
                p = x[f"{samp}_l{k}_rps_p0"].to_numpy()
                lo, hi = x[f"{samp}_l{k}_rps_lo"].to_numpy(), x[f"{samp}_l{k}_rps_hi"].to_numpy()
                beta = x[bcol].to_numpy()
                r[f"L{k} RPS rejects at look level"] = f1(np.mean(p <= alpha))
                r[f"L{k} RPS Holm rejection"] = f1(np.mean(lr != 0))
                r[f"L{k} coverage 90%"] = f1(np.mean((lo <= beta) & (beta <= hi)))
                r[f"L{k} P(upper < 0.263)"] = f1(np.mean(hi < 0.263))
                edge = (x[f"{samp}_l{k}_rps_lo_edge"] | x[f"{samp}_l{k}_rps_hi_edge"]) if \
                    f"{samp}_l{k}_rps_lo_edge" in x else pd.Series(np.nan)
                r[f"L{k} endpoint at grid edge"] = f1(float(edge.mean()))
                if f"{samp}_l{k}_rps_fb_obs" in x:
                    fo = np.mean(np.r_[x[f"{samp}_l{k}_rps_fb_obs"], x[f"{samp}_l{k}_btos_fb_obs"]])
                    fb = np.mean(np.r_[x[f"{samp}_l{k}_rps_fb_boot"], x[f"{samp}_l{k}_btos_fb_boot"]])
                    f0 = np.mean(np.r_[x[f"{samp}_l{k}_rps_fb_boot0"], x[f"{samp}_l{k}_btos_fb_boot0"]])
                    r[f"L{k} fallback: observed / boot at b0=0 / boot all grid"] = \
                        f"{100 * fo:.2f} / {100 * f0:.2f} / {100 * fb:.2f}"
            rows.append(r)
    return pd.DataFrame(rows)


def quarterly_v2(q1: pd.DataFrame, q2: pd.DataFrame, meta: dict):
    rows = []
    sdp = meta["sd_rise"]
    for name, q in (("v1", q1), ("v2", q2)):
        for sc, d in q.groupby("scenario", sort=False):
            t = d.est / d.se
            pos, neg = t > meta["tcrit"], t < -meta["tcrit"]
            cover = (d.lo <= d.theta) & (d.theta <= d.hi)
            null = d.theta.iloc[0] == 0
            r = {"Run": name, "Scenario": sc, "Positive (null rows: null rejection)": f1(pos.mean()),
                 "Negative (null rows: null rejection)": f1(neg.mean()),
                 "Coverage of true effect": f1(cover.mean()),
                 "SE, % per published SD (0.99)": f"{100 * d.se.mean() * sdp:.3f}",
                 "SE, % per observed SD": (f"{100 * (d.se * d.sd_obs).mean():.3f}" if "sd_obs" in d else ""),
                 "Upper, % per observed SD": (f"{100 * (d.hi * d.sd_obs).mean():.2f}" if "sd_obs" in d else ""),
                 "Mean est / true": ("" if null else f"{(d.est / d.theta).mean():.2f}"),
                 "Realized reliability": (f"{d.rel_real.mean():.2f}" if "rel_real" in d else ""),
                 "Leads pass": f1(d.lead_pass.mean()),
                 "Supportive (null rows: false Supportive)": f1((pos & d.lead_pass).mean())}
            rows.append(r)
    return pd.DataFrame(rows)


def support_v2(sup: pd.DataFrame, obs_v1: pd.DataFrame, meta: dict):
    plan_obs = pd.DataFrame(meta["support_plan_observed"])
    rows = []
    for hz in (0, 1):
        o1 = obs_v1[obs_v1.horizon == hz]
        q1 = ((o1.quasi_stayers >= 10) & (o1.switchers >= 20))
        s = sup[sup.horizon == hz]
        rows.append({"Rule / counting unit": "v1: calendar quarter t; quasi-stayer if abs(D(t+h) − D(t−1)) < SE",
                     "Horizon": hz, "Qualifying periods, observed dose": f"{int(q1.sum())} of {len(o1)}",
                     "P(any qualifies)": f1(s.any_period.mean()), "P(all qualify)": f1(s.all_periods.mean())})
        po = plan_obs[plan_obs.horizon == hz]
        rows.append({"Rule / counting unit": "plan v1.4 §5: switch cohort, first switch > 1.0 pt from 2023Q4",
                     "Horizon": hz, "Qualifying periods, observed dose": f"{int(po.qualifies.sum())} of {len(po)}",
                     "P(any qualifies)": f1(s.plan_any.mean()), "P(all qualify)": f1(s.plan_all.mean())})
    return pd.DataFrame(rows), plan_obs


def section6(v2: Path, d499: pd.DataFrame, meta499: dict) -> str:
    cw = pd.read_csv(v2 / "crosswalk_633.csv")
    designs = [("2010–19 primary (4-g-3/4, 6 blocks)", d499, meta499)]
    for panel, nm in (("v1c", "2010–19 blocks on the 6-3-3 sample"), ("633", "6-3-3/4, 2001–19 (6 blocks)")):
        fs = sorted(v2.glob(f"combined_{panel}_sector_*_B499_*.parquet"))
        if fs:
            designs.append((nm, pd.concat([pd.read_parquet(f) for f in fs], ignore_index=True),
                            json.loads(fs[0].with_suffix(".json").read_text())))
    rows = []
    for nm, d, m in designs:
        cov = m["cov"]
        lost = cov.get("emp2019_share_lost_vs_primary_universe", cov["emp2019_share_lost"])
        for scen in ("null", "f=1 (0.263/pt)", "f=2 (0.526/pt)"):
            x = d[d.scenario == scen]
            if x.empty:
                continue
            r = {"Design": nm, "Scenario": scen, "R": len(x), "Cells": cov["cells_kept"],
                 "2019 emp. lost": f1(lost),
                 "Sector leverage, RPS / BTOS (top: 54)":
                     f"{100 * m['leverage_rps']['share']:.1f} / {100 * m['leverage_btos']['share']:.1f}"}
            for k, alpha, bcol, bench in LOOKS:
                lo, hi = x[f"all_l{k}_rps_lo"].to_numpy(), x[f"all_l{k}_rps_hi"].to_numpy()
                beta = x[bcol].to_numpy()
                r[f"L{k} coverage 90%"] = f1(np.mean((lo <= beta) & (beta <= hi)))
                r[f"L{k} RPS rejects at 10%"] = f1(np.mean(x[f"all_l{k}_rps_p0"] <= 0.10))
                r[f"L{k} P(upper < 0.263)"] = f1(np.mean(hi < 0.263))
                r[f"L{k} SE per point"] = f"{np.nanmean(x[f'all_l{k}_rps_se']):.2f}"
            r["L1 mean upper per point (per SD)"] = \
                f"{np.nanmean(x['all_l1_rps_hi']):.2f} ({np.nanmean(x['all_l1_rps_hi']) * m['sd1']:.2f})"
            rows.append(r)
    dropped = cw[cw.line.isin([48, 49])][["line", "codes", "dlog2007", "jump2007"]]
    return ("## 6. Supplementary 6-3-3 blocks (2001–2019) beside the 2010–19 primary\n\n" +
            md(pd.DataFrame(rows)) +
            "\n\nPercent; all cells; B = 499. Coverage = interval coverage of the true β; 2019 emp. lost is "
            "relative to the primary 57-line universe. The 2010–19 results and the +0.34 placebo are unchanged.\n\n"
            "### 6a. Crosswalk: lines without a comparable NAICS 2002→2007 code set (dropped from 6-3-3)\n\n" +
            md(dropped.round(3)) +
            "\n\nAll other 55 lines keep identical QCEW codes 2001–2019 (all present every year); BEA SAGDP9 "
            "is on one NAICS basis, 99.9% of 2001–08 line-state values published. jump = |Δlog national "
            "employment| in 2007 minus the mean of 2006 and 2008.\n")


def identity_checks(v1: Path, v2: Path, q1, q2, d499):
    """v2 reruns vs v1 outputs on every shared column (same seed; v2 only adds columns)."""
    out = {}
    a = q1[q1.scenario.isin(["null", "0.18%/SD", "0.36%/SD"])].reset_index(drop=True)
    b = q2[q2.scenario.isin(["null", "0.18%/SD", "0.36%/SD"])].reset_index(drop=True)
    out["quarterly rho=1"] = bool(len(a) == len(b) and all(np.array_equal(a[c].to_numpy(), b[c].to_numpy())
                                                           for c in ("est", "se", "lo", "hi", "lead_sum")))
    old = pd.concat([pd.read_parquet(f) for f in sorted(v1.glob("combined_sector_*_20261207.parquet"))],
                    ignore_index=True)
    ok = True
    for scen in old.scenario.unique():
        x, y = old[old.scenario == scen].reset_index(drop=True), d499[d499.scenario == scen].reset_index(drop=True)
        if len(x) != len(y):
            ok = False
            continue
        for c in x.columns:
            if c in y and x[c].dtype.kind in "fib":
                ok &= bool(np.allclose(x[c].to_numpy(float), y[c].to_numpy(float), rtol=0, atol=0, equal_nan=True))
    out["combined B=499 vs v1"] = bool(ok)
    return out


def main(v1: str, v2: str, out_md: str):
    v1, v2 = Path(v1), Path(v2)
    S = []
    real = json.loads((v2 / "placebo_real.json").read_text())

    # 1. quarterly
    qm = json.loads((v2 / "quarterly_20261207.json").read_text())
    q1 = pd.read_parquet(v1 / "quarterly_20261207.parquet")
    q2 = pd.read_parquet(v2 / "quarterly_20261207.parquet")
    comb499 = sorted(v2.glob("combined_v1_sector_*_B499_*.parquet"))
    d499 = pd.concat([pd.read_parquet(f) for f in comb499], ignore_index=True)
    meta499 = json.loads(comb499[0].with_suffix(".json").read_text())
    idc = identity_checks(v1, v2, q1, q2, d499)
    (v2 / "identity_checks.json").write_text(json.dumps(idc))
    S.append("## 1. Quarterly panel: reliability-0.5 noise scaling (bug fixed)\n\n" + md(quarterly_v2(q1, q2, qm)) +
             f"\n\nPercent; R = 1,000; ρ = 1 rows bit-identical v1 → v2: {'yes' if idc['quarterly rho=1'] else 'NO'}. v1 noise was calibrated on the "
             "unweighted, simple-mean-demeaned variance (realized reliability ≈ 0.25 in the hours-weighted TWFE "
             "metric) and SEs were standardized by the published SD; v2 calibrates on the estimation metric "
             "(one noise draw per state-quarter, independent of the SE redraw) and reports per observed SD.\n")

    # 2. support
    sup = pd.read_parquet(v2 / "quarterly_20261207_support.parquet")
    obs1 = pd.read_csv(v2 / "quarterly_20261207_support_observed.csv")
    st, plan_obs = support_v2(sup, obs1, qm)
    S.append("## 2. Quarterly support: eligibility by horizon\n\n" + md(st) +
             "\n\nR = 1,000 SE redraws (null scenario). Qualifies = ≥ 10 controls (quasi-stayers) and ≥ 20 "
             "switchers. Plan rule: controls = classifiable states not yet switched by t+h and observed at t+h; "
             "the 1.0-point rule is not passed to an estimator here (support counts only).\n")
    S.append("### 2a. Observed eligibility matrix, plan rule (switch cohort × horizon)\n\n" +
             md(plan_obs.rename(columns={"cohort": "Switch cohort", "horizon": "Horizon"})) +
             "\n\nObserved 2023Q4–2025Q3 state BTOS shares; terciles of the 2023Q4 dose (descriptive).\n")
    o1 = obs1.copy()
    o1["qualifies"] = (o1.quasi_stayers >= 10) & (o1.switchers >= 20)
    S.append("### 2b. Observed eligibility matrix, v1 rule (calendar quarter × horizon)\n\n" + md(o1) + "\n")

    # 3. final resolution
    fin = sorted(v2.glob("combined_v1_sector_*_B9999_*.parquet"))
    if fin:
        dfin = pd.concat([pd.read_parquet(f) for f in fin], ignore_index=True)
        S.append("## 3. Final resolution (B = 9,999) vs B = 499, all cells\n\n" + md(final_resolution(d499, dfin)) +
                 "\n\nPercent. Grid: 321 points over b̂ ± 8 SE plus 0. Fallback = two-way CV1 variance ≤ 0, "
                 "replaced by max(V_S, V_R); shares over both doses.\n")

    # 4. outputs
    a, b, c = combined_v2(d499, meta499, real)
    S.append("## 4a. Magnitude flag at the benchmark\n\n" + md(a) +
             f"\n\nPercent; all cells; B = 499 rerun (v1 estimates reproduced exactly: {'yes' if idc['combined B=499 vs v1'] else 'NO'}). 'Positive effects above reported "
             "savings ruled out' needs upper < benchmark.\n")
    S.append("## 4b. Look-1 feasibility per dose and joint module support (both doses, both looks)\n\n" + md(b) +
             "\n\nPercent. Simulated gates: independent null placebo draw, RPS ±0.263 (look 1) / ±0.198 (look 2, "
             "same draw on the 2026 dose), BTOS standardized gate (table 5). Real gates: RPS +0.345 fails, BTOS "
             f"{real['placebo_B']:+.3f} fails; with both failing, no look-1 Supportive is reachable.\n")
    S.append("## 4c. Look 1 vs look 2 at a common threshold (Holm)\n\n" + md(c) +
             "\n\nPercent; the gain at a common threshold isolates the extra year plus refreshed dose.\n")

    # 5. truth table and real placebos
    t, obs = truth_table(real)
    S.append("## 5. Module label truth table (plan v1.4 §8)\n\n" + md(t) +
             f"\n\nObserved look-1 gate status: **{obs}**.\n")
    pt = pd.DataFrame([
        {"Placebo (2015–19 vs 2010–14)": "RPS, 2025 dose", "Per point": f"{real['placebo_D1']:+.3f}",
         "Per SD": f"{real['placebo_D1_per_sd']:+.3f}", "Gate per point": f"±{BENCH1:.3f}",
         "Gate per SD": f"±{real['gate_per_sd_l1']:.3f}", "Passes": "yes" if real["pass_rps_l1"] else "no"},
        {"Placebo (2015–19 vs 2010–14)": "BTOS, 2025Q1–Q3 share", "Per point": f"{real['placebo_B']:+.4f}",
         "Per SD": f"{real['placebo_B_per_sd']:+.3f}", "Gate per point": f"±{real['gate_btos_l1']:.4f}",
         "Gate per SD": f"±{real['gate_per_sd_l1']:.3f}", "Passes": "yes" if real["pass_btos_l1"] else "no"},
        {"Placebo (2015–19 vs 2010–14)": "BTOS vs look-2 gate", "Per point": f"{real['placebo_B']:+.4f}",
         "Per SD": f"{real['placebo_B_per_sd']:+.3f}", "Gate per point": f"±{real['gate_btos_l2']:.4f}",
         "Gate per SD": f"±{real['gate_per_sd_l2']:.3f}", "Passes": "yes" if real["pass_btos_l2"] else "no"},
    ])
    S.append("### 5a. Real placebos and gates\n\n" + md(pt) +
             f"\n\nBTOS gate = 0.263 × SD(RPS dose) {real['sd_D1']:.3f} / SD(BTOS dose) {real['sd_B']:.2f} "
             "(the same standardized tolerance, in points of firm adoption). Thresholds unchanged; recorded "
             "as a disclosed result.\n")

    # 6. 6-3-3
    cwj = v2 / "crosswalk_633.json"
    if cwj.exists():
        S.append(section6(v2, d499, meta499))

    # 7. covariance and bootstrap roles
    S.append("## 7. What the redraws use\n\n" + md(pd.DataFrame([
        {"Element": "RPS h* covariance", "Used in v1/v2": "Independent normals per occupation, N(h_o, se_o²): "
         "correlation 0 across the 22 SOC groups (diagonal covariance)"},
        {"Element": "se_o and wave dependence", "Used in v1/v2": "se of the equal-weight mean over waves = "
         "√(Σ se_w²)/n_w, waves treated as independent samples (2025: 4 waves; 2026: 3 waves)"},
        {"Element": "Source", "Used in v1/v2": "Published marginal SEs, St. Louis Fed RPS workbook "
         "(GenAI_TimeSavings_Occ); no replicate weights or joint draws"},
        {"Element": "Look 1 vs look 2 draws", "Used in v1/v2": "Independent (disjoint waves)"},
        {"Element": "Conditioning", "Used in v1/v2": "Every combined-panel result conditions on correlation 0; "
         "intervals within a replication condition on that replication's T* (error-free latent dose at ρ = 1)"},
        {"Element": "Outer bootstrap (data generator)", "Used in v1/v2": "Creates each replication's world: "
         "historical-block null residuals split into line/state/cell parts × Webb weights (sector, state, cell) "
         "+ β·T*, with T* from the h* redraw; same T* in outcome and regression at ρ = 1"},
        {"Element": "Inner bootstrap (inference)", "Used in v1/v2": "The test applied to each replication as to "
         "real data: WCR bootstrap-t, sector Webb weights, null imposed, B draws (499; 9,999 final) fixed across "
         "replications; gives p-values and inverted 90% intervals"},
    ])) + "\n\nThe noisy-dose (ρ = 0.5) rows answer a different question from the shared-dose rows.\n")

    Path(out_md).write_text("# P18b design simulation v2: tables\n\n"
                            "Seed 20261207; outcomes 2001–2019 only (2010–19 primary). Percent unless noted.\n\n"
                            + "\n".join(S))
    print(Path(out_md).read_text())


if __name__ == "__main__":
    main(*sys.argv[1:4])
