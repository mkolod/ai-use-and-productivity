"""P18b look 2: reference tests required before the trigger release is downloaded (prereg v4.1, "Reference tests").

Archived 2015-25 vintage only; nothing from 2026 is read.

Test 1, 2026-target fixture. Rebuilds the synthetic fixture panel and multipliers exactly as p18b_look2_fixture.py and
  recomputes every cell with the look-2 run code (p18b_look2_wcr.rep_stats: restricted wild cluster bootstrap, CRV1 and
  CRV3, test inversion, exact maximum over the shift interval) at B = 999 and 9,999; every number must match the
  committed fixture JSON to 1e-8 (absolute, log points). The fixture file hash is checked first.

Test 2, look-1 Table 9b. Table 9b (results note v3/v3.1) is an UNRESTRICTED 12-sector wild bootstrap-t, CRV1,
  bias-aware critical value taken at the ends of the shift interval (max of q|t*+r| and q|t*-r|), np.quantile.
  The v4 rule (restricted, CRV3, exact maximum over the interval, order-statistic quantile) is a different interval,
  so Table 9b cannot be reproduced by it. The test therefore has three parts:
  (a) v3 path: rerun p18b_rr_v3's Table 9b computation (same seed, same draws regenerated from the archived seed) and
      compare every cell's estimate, CRV1 SE, critical values, half-lengths and the 90/95/97.5% intervals, both bias
      rules, with the archived unrounded results.json, to 1e-8 (log points);
  (b) v4 code on the same data: the look-2 cross-section class (p18b_look2_wcr.XS) on the archived 151 x 11 panel,
      with the same sector multipliers, must give the same estimates and CRV1 SEs, and its restricted bootstrap t*
      evaluated at theta0 = estimate (where restricted and unrestricted residuals coincide) must equal Table 9b's
      unrestricted t* draws draw by draw; the v3 critical value applied to those draws must then reproduce the archived
      95% intervals to 1e-8. This shows the v4 machinery reproduces Table 9b wherever the two rules coincide;
  (c) for information only (no tolerance): the v4-rule 95% intervals (restricted, CRV3 and CRV1, exact maximum) for the
      same targets, so the size of the rule change on look-1 data is visible.
  Plus a display check: the archived values, rounded, equal the printed Table 9b (to 0.05 pp).

Test 3, frozen arrays: SHA-256 of look2_weights_v1.json (unchanged) and look2_weights_allleads_v1.json.

Usage: p18b_look2_reftests.py --out DIR [--skip-fixture]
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
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_look2_fixture as FX                                # noqa: E402
import p18b_look2_wcr as W                                     # noqa: E402
import p18b_rr_sector as R                                     # noqa: E402
import p18b_rr_v3 as R3                                        # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402

TOL = 1e-8
FIXTURE = HERE / "look2_wcr_2026-12-08" / "reference_fixture_2026_targets.json"
FIXTURE_SHA = "5d2efe7879cc9f3a4414dd175a90533ba5f0578d89db1346eae36fa31f0bc690"
RR3 = HERE / "rr_v3_2026-12-08" / "results.json"
WEIGHTS = {"rr_v3_2026-12-08/look2_weights_v1.json": "3140e7f7c4f45f6702fe42fa4c0b2c2f40a37c79bd8ee6ca48387d80f4d0d4ec",
           "look2_allleads_weights_2026-12-08/look2_weights_allleads_v1.json":
               "ba0bee4351234e37f8b472b75dd579a5c7b7db3b8d05eb755ebfc24ff86b53a1"}
# Printed Table 9b (results note v3.1), 95%: (cell, key) -> (center or None, lo, hi), % per IQR, one decimal
PRINTED = {
    ("rps_wls", "all_leads_2015_21|avg_2023_25|frozen_2015_19|0.0"): (5.6, 0.7, 10.7),
    ("eloundou_wls", "all_leads_2015_21|avg_2023_25|frozen_2015_19|0.0"): (3.5, 0.4, 6.6),
    ("rps_wls", "all_leads_2015_21|avg_2023_25|frozen_2015_19|0.5"): (None, -7.6, 19.9),
    ("eloundou_wls", "all_leads_2015_21|avg_2023_25|frozen_2015_19|0.5"): (None, -0.1, 13.5),
    ("rps_wls", "all_leads_2015_21|y2025|frozen_2015_19|0.0"): (8.3, 2.8, 14.1),
    ("eloundou_wls", "all_leads_2015_21|y2025|frozen_2015_19|0.0"): (6.0, 3.7, 8.4),
    ("rps_wls", "all_leads_2015_21|y2025|frozen_2015_19|0.5"): (None, -8.4, 22.7),
    ("eloundou_wls", "all_leads_2015_21|y2025|frozen_2015_19|0.5"): (None, 0.4, 17.7),
    ("rps_wls", "prepandemic_2015_19|avg_2023_25|frozen_2015_19|0.0"): (5.5, 1.0, 10.3),
    ("eloundou_wls", "prepandemic_2015_19|avg_2023_25|frozen_2015_19|0.0"): (3.0, 0.4, 5.7),
    ("rps_wls", "prepandemic_2015_19|avg_2023_25|frozen_2015_19|0.5"): (None, -13.9, 33.7),
    ("eloundou_wls", "prepandemic_2015_19|avg_2023_25|frozen_2015_19|0.5"): (None, -4.6, 18.1),
    ("rps_wls", "prepandemic_2015_19|y2025|frozen_2015_19|0.0"): (8.6, 3.5, 13.9),
    ("eloundou_wls", "prepandemic_2015_19|y2025|frozen_2015_19|0.0"): (5.5, 3.0, 7.9),
    ("rps_wls", "prepandemic_2015_19|y2025|frozen_2015_19|0.5"): (None, -16.5, 42.5),
    ("eloundou_wls", "prepandemic_2015_19|y2025|frozen_2015_19|0.5"): (None, -4.0, 22.0),
    ("rps_wls", "gls_line_2015_19|avg_2023_25|none|0.0"): (6.1, -3.0, 16.0),
    ("eloundou_wls", "gls_line_2015_19|avg_2023_25|none|0.0"): (3.6, -1.1, 8.5),
    ("rps_wls", "gls_line_2015_19|y2025|none|0.0"): (7.3, 0.8, 14.2),
    ("eloundou_wls", "gls_line_2015_19|y2025|none|0.0"): (4.4, 1.1, 7.9),
    ("rps_equal", "prepandemic_2015_19|avg_2023_25|frozen_2015_19|0.0"): (None, -0.4, 7.1),
    ("rps_equal", "prepandemic_2015_19|y2025|frozen_2015_19|0.0"): (None, -0.8, 10.3),
    ("eloundou_equal", "prepandemic_2015_19|avg_2023_25|frozen_2015_19|0.0"): (None, -1.1, 1.8),
    ("eloundou_equal", "prepandemic_2015_19|y2025|frozen_2015_19|0.0"): (None, -0.9, 5.0),
}


def lp(pct):
    return np.log1p(np.asarray(pct, float) / 100)


def test_fixture(path=FIXTURE, sha=FIXTURE_SHA):
    raw = path.read_bytes()
    h = hashlib.sha256(raw).hexdigest()
    assert h == sha, h
    fx = json.loads(raw)
    S = W.setup()
    ys, _ = W.noise_panels(S, 0, FX.SEED_FIX, 10)
    y = ys[0] + W.path_panel(S, W.configs(S)["pace"])
    d_y = float(np.abs(y - np.array(fx["y_logpts"])).max())
    worst, n = 0.0, 0
    for B in (999, 9999):
        Vm = W.WEBB[np.random.default_rng([FX.SEED_FIX, 0, 1]).integers(0, 6, size=(B, S["C"]))]
        a = W.rep_stats(S, [y], Vm, with_gain=False)[0]
        for ie, ex in enumerate(W.EXPOS):
            for isp, sp in enumerate(W.SPECS):
                for i, st in enumerate(W.STEPS):
                    for j, mk in enumerate(W.MS):
                        ref = fx["cells"][f"B{B}|{ex}|{sp}|{st}|M{mk}"]
                        o = a[ie, isp, i, j]
                        for k_, f in enumerate(W.FIELDS):
                            if f.startswith(("cgain", "ncx")):
                                continue
                            if ref[f] is None:
                                assert np.isnan(o[k_]), (B, ex, sp, st, mk, f)
                                continue
                            worst = max(worst, abs(float(o[k_]) - ref[f]))
                            n += 1
                        worst = max(worst, abs(float(S["bias"][ex][2 * i + j]) - ref["worst_case_bias"]))
    ok = worst <= TOL and d_y == 0.0
    return dict(sha256=h, panel_max_abs_diff=d_y, numbers_compared=n, max_abs_diff_logpts=worst, tol=TOL, passed=ok)


def test_table9b():
    arch = json.loads(RR3.read_bytes())
    B = arch["B"]
    assert arch["seed"] == E.SEED and B == E.B
    panel = V.es_setup()[0]
    mbj = V.jload(R3.MBAR)
    res = dict(a_v3_path={}, b_v4_code={}, c_v4_rule_95={}, printed={})
    wa = dict(est=0.0, se=0.0, crit=0.0, half=0.0, ci=0.0)
    wb = dict(est=0.0, se_rel=0.0, tstar=0.0, ci=0.0, cgain_endpoint_vs_exact=0.0)
    n_a = n_b = 0
    for ex in ("rps", "eloundou"):
        for wn, wc in (("wls", "w"), ("equal", "one")):
            key = f"{ex}_{wn}"
            m, ek, _, df = V.es_model(panel, f"E_{ex}", wcol=wc)
            years = sorted(df.year.unique())
            K = len(ek)
            inds = df.groupby("naics", sort=True).bsec.first()
            cats = sorted(inds.unique())
            sec = np.array([cats.index(s) for s in inds])
            C = len(cats)
            onehot = (sec[:, None] == np.arange(C)[None, :]).astype(float)
            db, scd = R.sector_draws(m, onehot, B)
            Ss = np.cov(db.T)
            bt = R.BT(m, onehot, db, scd)
            _, _, _, dbi = F.boot_draws(m, np.eye(K), nb=B)
            Si = np.cov(dbi.T)
            mbar = dict(frozen_2015_19=mbj["cells"][key]["Mbar"],
                        look1_all_leads=mbj["cells"][key]["look1_Mbar_all_leads_pp"] / 100)
            # v4 cross-section objects on the archived panel (rows = industries in sorted NAICS order, as in m)
            d2 = df.sort_values(["naics", "year"])
            assert list(d2.naics.unique()) == list(inds.index)
            y = d2.y.to_numpy().reshape(m.G, m.T)
            wi = d2.groupby("naics", sort=True)[wc].first().to_numpy()
            assert np.allclose(d2[wc].to_numpy().reshape(m.G, m.T), wi[:, None])
            Ei = d2.groupby("naics", sort=True)[f"E_{ex}"].first().to_numpy()
            X = W.XS([Ei], wi, sec, C, bt.cfac)
            rng = np.random.default_rng(E.SEED)                       # same stream as R.sector_draws
            Vm = np.concatenate([E.WEBB[rng.integers(0, 6, size=(min(500, B - s0), C))] for s0 in range(0, B, 500)])

            def gfull(g):
                gt = np.zeros(len(years))
                gt[[years.index(k) for k in ek]] = g
                gt[years.index(E.REF)] = -g.sum()
                return gt

            jobs = []
            for k9, r in arch["cells"][key]["table9b"].items():
                est_name, tn, mk, f = k9.split("|")
                py, l = R3.TARGETS[tn]
                for al in ("0.1", "0.05", "0.025"):
                    alpha = float(al)
                    if est_name == "gls_line_2015_19":
                        g, mb = R3.gls_line_g(m.b, Si, ek, list(range(2015, 2020)), py, l), 0.0
                    else:
                        leads = list(range(2015, 2022)) if est_name == "all_leads_2015_21" else list(range(2015, 2020))
                        ss, si = R3.sd_obj(m.b, Ss, years, py, leads), R3.sd_obj(m.b, Si, years, py, leads)
                        _, g, mb = R3.chosen_g(si, ss, l, float(f) * mbar[mk], alpha)
                    new = R3.both_rules(bt, g, mb, alpha)
                    old = r[al]
                    # (a) v3 path against archived unrounded values
                    wa["est"] = max(wa["est"], abs(new["est_logpts"] - old["est_logpts"]))
                    wa["se"] = max(wa["se"], abs(new["se_crv1"] - old["se_crv1"]))
                    for rule in ("pad", "fold"):
                        wa["crit"] = max(wa["crit"], abs(new[rule]["crit"] - old[rule]["crit"]))
                        wa["half"] = max(wa["half"], abs(new[rule]["half"] - old[rule]["half"]))
                        wa["ci"] = max(wa["ci"], float(np.abs(lp(new[rule]["ci"]) - lp(old[rule]["ci"])).max()))
                    n_a += 1
                    if al != "0.05":
                        continue
                    # (b) v4 code on the same data and multipliers
                    st = X.stats((y @ gfull(g))[:, None], Vm)
                    est4, se1 = float(st["est"][0]), float(st["se1"][0])
                    t4 = st["A"][:, 0] / np.sqrt(st["fac1"] * st["P0" + "1"][:, 0])     # t*(theta0 = est), d = 0
                    t3 = R3.tdraws(bt, g)
                    wb["est"] = max(wb["est"], abs(est4 - old["est_logpts"]))
                    wb["se_rel"] = max(wb["se_rel"], abs(se1 / old["se_crv1"] - 1))
                    wb["tstar"] = max(wb["tstar"], float(np.abs(t4 - t3).max()))
                    h4 = R3.fold_cv(t4, mb / se1, alpha) * se1
                    wb["ci"] = max(wb["ci"], float(np.abs(lp([E.pct(est4 - h4), E.pct(est4 + h4)]) - lp(old["fold"]["ci"])).max()))
                    n_b += 1
                    # (c) v4 rule on the same target (information only)
                    out_c = dict(center_pct=float(E.pct(est4)), table9b_fold_95=old["fold"]["ci"])
                    for s in ("1", "3"):
                        se = float(st["se" + s][0])
                        rr = np.array([mb / se])
                        args = (st["A"][:, 0][None], st["Bc"][None], st["P0" + s][:, 0][None], st["P1" + s][:, 0][None],
                                st["P2" + s][None], np.array([[st["fac" + s]]]))
                        Dp, Dn, ncx = W.invert(*args, np.array([se]), rr, alpha)
                        out_c[f"v4_crv{s}_95"] = [float(E.pct(est4 - se * Dp[0])), float(E.pct(est4 - se * Dn[0]))]
                        out_c[f"v4_crv{s}_nonconvex"] = bool(ncx[0])
                        a_, b_ = W.tails(t4[None], alpha)
                        full, end = W.envelope_max(a_, b_, rr)
                        if s == "1":
                            wb["cgain_endpoint_vs_exact"] = max(wb["cgain_endpoint_vs_exact"], float(full[0] / end[0] - 1))
                    res["c_v4_rule_95"][f"{key}|{k9}"] = out_c
                    if (key, k9) in PRINTED:
                        c0, lo, hi = PRINTED[(key, k9)]
                        dd = max(abs(old["fold"]["ci"][0] - lo), abs(old["fold"]["ci"][1] - hi),
                                 0.0 if c0 is None else abs(old["pct"] - c0))
                        res["printed"][f"{key}|{k9}"] = dict(printed=[c0, lo, hi], archived=[old["pct"]] + old["fold"]["ci"],
                                                             max_abs_diff_pp=dd, ok=dd <= 0.05 + 1e-9)
            print(key, f"{n_a} v3-path comparisons, {n_b} v4-code comparisons", flush=True)
    res["a_v3_path"] = dict(cells_x_alphas=n_a, max_abs_diff_logpts=wa, tol=TOL, passed=max(wa.values()) <= TOL)
    res["b_v4_code"] = dict(cells=n_b, max_diff=wb, tol=TOL,
                            passed=max(wb["est"], wb["tstar"], wb["ci"]) <= TOL and wb["se_rel"] <= 1e-10)
    res["printed_ok"] = all(v["ok"] for v in res["printed"].values()) and len(res["printed"]) == len(PRINTED)
    return res


def test_hashes():
    out = {}
    for rel, sha in WEIGHTS.items():
        h = hashlib.sha256((HERE / rel).read_bytes()).hexdigest()
        out[rel] = dict(sha256=h, expected=sha, passed=h == sha)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--skip-fixture", action="store_true")
    ap.add_argument("--fixture-v2", nargs=4, metavar=("FIXTURE", "FIXTURE_SHA", "WEIGHTS_V2", "WEIGHTS_V2_SHA"),
                    help="only test the v4.2 fixture (weights v2, 90%% companion bar)")
    a = ap.parse_args()
    if a.fixture_v2:
        fx, fsha, wv2, wsha = a.fixture_v2
        W.use_v2(wv2, wsha)
        a.out.mkdir(parents=True, exist_ok=True)
        r = test_fixture(Path(fx), fsha)
        V.jdump(r, a.out / "reftest_fixture_v2.json")
        print("fixture_v2", r)
        return
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = dict(label="P18b look-2 reference tests (archived 2015-25 data only)", tol_logpts=TOL)
    res["hashes"] = test_hashes()
    print("hashes", {k: v["passed"] for k, v in res["hashes"].items()}, flush=True)
    res["table9b"] = test_table9b()
    print("table9b", res["table9b"]["a_v3_path"], res["table9b"]["b_v4_code"], "printed", res["table9b"]["printed_ok"],
          f"{time.time() - t0:.0f}s", flush=True)
    if not a.skip_fixture:
        res["fixture"] = test_fixture()
        print("fixture", res["fixture"], f"{time.time() - t0:.0f}s", flush=True)
    res["all_passed"] = (all(v["passed"] for v in res["hashes"].values()) and res["table9b"]["a_v3_path"]["passed"]
                         and res["table9b"]["b_v4_code"]["passed"] and res["table9b"]["printed_ok"]
                         and (a.skip_fixture or res["fixture"]["passed"]))
    V.jdump(res, a.out / "reftests.json")
    T = ["# Look-2 reference tests", "", f"All passed: **{res['all_passed']}** (tolerance {TOL:g} log points).", "",
         "## Table 9b, v4 rule against the printed v3-path interval (95%, % per IQR; information only)", "",
         "| Cell | Center | Table 9b (v3 path) | v4 rule, CRV3 | v4 rule, CRV1 |", "|---|---|---|---|---|"]
    for k, c in res["table9b"]["c_v4_rule_95"].items():
        f = lambda x: f"{x[0]:+.1f} to {x[1]:+.1f}"  # noqa: E731
        T.append(f"| {k} | {c['center_pct']:+.2f} | {f(c['table9b_fold_95'])} | {f(c['v4_crv3_95'])} | {f(c['v4_crv1_95'])} |")
    (a.out / "tables.md").write_text("\n".join(T) + "\n")
    print("all_passed", res["all_passed"], f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
