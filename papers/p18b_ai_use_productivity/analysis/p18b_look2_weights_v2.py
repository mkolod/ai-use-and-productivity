"""P18b look 2: weights v2 (author decision 2026-12-08, after round-4 Review B §2.2; before any 2026 data).

v1 (look2_weights_v1.json, unchanged, SHA-256 3140e7f7...d4ec) chose w_M under the archived INDUSTRY-level bootstrap
covariance Sigma_ind only. That covariance treats industries as independent, so it misses year-specific shocks shared
by every industry in a broad sector, and the RPS weights oscillated (+4.52 on 2017, -4.62 on 2018), which the
validation showed amplifies sector shocks (simulated RPS step-1 SD 7.7 vs 2.55 under the archived sector bootstrap).

v2 rule. Same FLCI rule, constraints, targets, M grid and 2026 extension as v1 (p18b_rr_v3.py section 3; at M = 0 the
rule is minimum variance subject to removing a linear trend exactly, g'l = 0), but the covariance is
    Sigma_v2 = Sigma_ind (archived, 2026-extended, ridge as in v1) + Sigma_sec,
where Sigma_sec is the covariance of the event coefficients induced by broad-sector x year shocks:
    every industry in sector s gets the same shock z_{s,t} in year t, sd tau = 3.87 log points (one-way ANOVA of the
    archived residuals on sector-year cells; validation record, Noise), AR(1) over years with rho = 0.8 (the
    simulation's archived-persistence design), stationary.
Because every regressor is a time-invariant industry variable times year dummies (balanced panel), any contrast
g'beta-hat equals h'Y with Y_i = sum_t gfull_t y_it and h the WLS slope row on (1, E_i) (cross-section form,
validated in p18b_look2_wcr --checks). Hence, exactly,
    Var_sec(g'beta-hat) = tau^2 * kappa * gfull' R gfull,   kappa = sum_s (sum_{i in s} h_i)^2,   R_tt' = rho^|t-t'|,
i.e. Sigma_sec = tau^2 kappa T' R T with T the map from event coefficients to the full year vector (2022 = -sum).
Industry and year fixed effects drop out because gfull sums to zero and h sums to zero. Uses covariances only: no
outcome enters the choice of weights except through Sigma_ind, which v1 already used.

Each cell (rps/eloundou x wls/equal) uses its own h (its exposure and weighting) and its own Sigma_ind. The all-leads
companion (leads 2015-21) uses the same Sigma_v2 of its cell with the 2015-21 lead set.

Also (descriptive only, no rule): the look-1 analogs (2025 level and 2025-2024 increment on 2015-25 archived data)
under v1-rule and v2-rule weights, with the v4.2 interval (restricted wild cluster bootstrap, 12 sectors, CRV3, exact
max over the shift interval, B = 9,999) and, for comparison, the look-1 inference vintage (unrestricted CRV1
bootstrap-t, endpoint fold rule, np.quantile; p18b_rr_v3).

Usage: p18b_look2_weights_v2.py --out DIR
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p18b_event_study as E                                   # noqa: E402
import p18b_followups as F                                     # noqa: E402
import p18b_look2_wcr as W                                     # noqa: E402
import p18b_rr_sector as R                                     # noqa: E402
import p18b_rr_v3 as R3                                        # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402

V1 = HERE / "rr_v3_2026-12-08" / "look2_weights_v1.json"
V1_SHA = "3140e7f7c4f45f6702fe42fa4c0b2c2f40a37c79bd8ee6ca48387d80f4d0d4ec"
TAU = 0.0387          # log points / 100: 3.87 hundredths (validation record; recomputed and asserted below)
RHO = 0.8
LEADSETS = {"primary_2015_19": list(range(2015, 2020)), "all_leads_2015_21": list(range(2015, 2022))}
LOOK2_TARGETS = {"step1_level_2026": ([2026], np.array([1.0])),
                 "step2_excess_increment_2026_minus_2025": ([2025, 2026], np.array([-1.0, 1.0])),
                 "secondary_pooled_2023_26": ([2023, 2024, 2025, 2026], np.ones(4) / 4)}
ANALOGS = {"step1_analog_level_2025": ([2025], np.array([1.0])),
           "step2_analog_increment_2025_minus_2024": ([2024, 2025], np.array([-1.0, 1.0]))}


def sec_cov(h, sec, C, years, ek, tau=TAU, rho=RHO):
    kappa = float(sum(h[sec == c].sum() ** 2 for c in range(C)))
    yr = np.array(years, float)
    Rm = rho ** np.abs(yr[:, None] - yr[None, :])
    T = np.zeros((len(years), len(ek)))
    for j, k in enumerate(ek):
        T[years.index(k), j] = 1.0
        T[years.index(E.REF), j] = -1.0
    return tau ** 2 * kappa * T.T @ Rm @ T, kappa


def choose(b, S, years, py, l, leads, M):
    si = R3.sd_obj(b, S, years, py, leads)
    w = np.array(si.flci(l, M, 0.025)["w"])
    g = si.g(w, l)
    return w, g, float(np.abs(si.P.T @ g).sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    raw = V1.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == V1_SHA
    P1 = json.loads(raw)
    panel = V.es_setup()[0]
    mbj = V.jload(R3.MBAR)
    # tau check against the simulation's ANOVA sigma
    import p18b_look2_sim as L
    S0 = L.setup()
    assert abs(S0["sigma"] - TAU) < 5e-5, S0["sigma"]
    Wj = dict(version="look2_weights_v2", created="2026-12-08 (deterministic: no timestamp)",
              status="DRAFT until committed with the look-2 pre-registration (v4.2 or later) and its freeze record",
              supersedes=dict(file="analysis/rr_v3_2026-12-08/look2_weights_v1.json", sha256=V1_SHA,
                              note="v1 stays on record unchanged"),
              vintage=P1["vintage"], code="papers/p18b_ai_use_productivity/analysis/p18b_look2_weights_v2.py",
              specification=P1["specification"], estimator=P1["estimator"], smoothness=P1["smoothness"],
              weight_rule=("As v1 (FLCI half-length minimized at alpha = 0.025; M = 0 is minimum variance with g'l = 0), "
                           "but under Sigma_ind + Sigma_sec. Sigma_ind: archived industry-level wild bootstrap covariance "
                           "(9,999 draws, Webb, seed 20261207), 2026 extension and ridge exactly as v1. Sigma_sec = tau^2 "
                           "kappa T'RT: sector x year shocks shared by all industries in a broad sector, tau = 0.0387 "
                           "(sector-year ANOVA of archived residuals), AR(1) rho = 0.8 stationary, kappa = sum_s (sum_{i in s} "
                           "h_i)^2 with h the cell's WLS slope row. Covariances only; no outcome is used beyond Sigma_ind."),
              sector_shock=dict(tau_logpts=TAU, tau_anova_recomputed=S0["sigma"], rho=RHO, sectors=12),
              lead_sets=LEADSETS, cells={})
    analogs = {}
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
            db, scd = R.sector_draws(m, onehot, E.B)
            Ss = np.cov(db.T)
            bt = R.BT(m, onehot, db, scd)
            _, _, _, dbi = F.boot_draws(m, np.eye(K), nb=E.B)
            Si = np.cov(dbi.T)
            mbar = mbj["cells"][key]["Mbar"]
            d2 = df.sort_values(["naics", "year"])
            y = d2.y.to_numpy().reshape(m.G, m.T)
            wi = d2.groupby("naics", sort=True)[wc].first().to_numpy()
            Ei = d2.groupby("naics", sort=True)[f"E_{ex}"].first().to_numpy()
            X = W.XS([Ei], wi, sec, C, bt.cfac)
            # 2026-extended covariances
            ba, Sai, _ = R.augment_2026(m.b, Si, ek)
            Sai, cinfo = R3.ridge(Sai)
            _, Sas, _ = R.augment_2026(m.b, Ss, ek)
            ya, eka = years + [2026], ek + [2026]
            Ssec_a, kappa = sec_cov(X.h, sec, C, ya, eka)
            Sv2 = Sai + Ssec_a
            cell = dict(Mbar_frozen=mbar, covariance_check=cinfo, kappa=kappa,
                        sigma_sec_diag_logpts2={str(k): float(Ssec_a[j, j]) for j, k in enumerate(eka)},
                        targets={})
            for ls, leads in LEADSETS.items():
                cell["targets"][ls] = {}
                for tn, (py, l) in LOOK2_TARGETS.items():
                    tt = dict(post_years=py, l=[float(x) for x in l], by_M={})
                    for f in R3.FRACS:
                        M = f * mbar
                        w, g, nb = choose(ba, Sv2, ya, py, l, leads, M)
                        z1 = P1["cells"][key]["targets"][tn]["by_M"][str(f)] if ls == "primary_2015_19" else None
                        tt["by_M"][str(f)] = dict(
                            M_logpts=M, M_pp=100 * M, w=[float(x) for x in w],
                            w_by_lead_year=dict(zip([str(k) for k in leads], [float(x) for x in w])),
                            bias_norm_P_g_l1=nb, worst_case_bias_logpts=M * nb,
                            sd_v2_model_logpts=float(np.sqrt(g @ Sv2 @ g)),
                            sd_industry_logpts=float(np.sqrt(g @ Sai @ g)),
                            sd_sector_shock_model_logpts=float(np.sqrt(g @ Ssec_a @ g)),
                            sd_sector_bootstrap_logpts=float(np.sqrt(g @ Sas @ g)),
                            slope_removed_check=float(w @ np.array([k - E.REF for k in leads], float)),
                            l_dot_t=float(l @ np.array([k - E.REF for k in py], float)),
                            v1_w=None if z1 is None else z1["w"])
                    cell["targets"][ls][tn] = tt
            Wj["cells"][key] = cell
            # look-1 analogs, descriptive (archived 2015-25; no 2026)
            Ssec11, _ = sec_cov(X.h, sec, C, years, ek)
            an = {}
            for tn, (py, l) in ANALOGS.items():
                for f in (0.0, 0.5):
                    M = f * mbar
                    for wv, S_ in (("v1_rule", Si), ("v2_rule", Si + Ssec11)):
                        w, g, nb = choose(m.b, S_, years, py, l, LEADSETS["primary_2015_19"], M)
                        mb = M * nb
                        gt = np.zeros(len(years))
                        gt[[years.index(k) for k in ek]] = g
                        gt[years.index(E.REF)] = -g.sum()
                        Vm = W.WEBB[np.random.default_rng([20261207, 0, 2]).integers(0, 6, size=(E.B, C))]
                        st = X.stats((y @ gt)[:, None], Vm)
                        est = float(st["est"][0])
                        assert abs(est - g @ m.b) < 1e-10
                        o = dict(w=[float(x) for x in w], est_pct=float(E.pct(est)), worst_case_bias_logpts=mb,
                                 sd_v2_model_logpts=float(np.sqrt(g @ (Si + Ssec11) @ g)))
                        for s in ("3", "1"):
                            se = float(st["se" + s][0])
                            Dp, Dn, ncx = W.invert(st["A"][:, 0][None], st["Bc"][None], st["P0" + s][:, 0][None],
                                                   st["P1" + s][:, 0][None], st["P2" + s][None], np.array([[st["fac" + s]]]),
                                                   np.array([se]), np.array([mb / se]), 0.025)
                            o[f"v42_restricted_crv{s}_975"] = [float(E.pct(est - se * Dp[0])), float(E.pct(est - se * Dn[0]))]
                        r = R3.both_rules(bt, g, mb, 0.025)
                        o["look1_vintage_unrestricted_crv1_975"] = r["fold"]["ci"]
                        an[f"{tn}|M{f}|{wv}"] = o
            analogs[key] = an
            print(key, "kappa", kappa, flush=True)
    p = a.out / "look2_weights_v2.json"
    V.jdump(Wj, p)
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    (a.out / "look2_weights_v2.sha256").write_text(h + "  look2_weights_v2.json\n")
    V.jdump(analogs, a.out / "look1_analogs_v1_vs_v2.json")
    assert hashlib.sha256(V1.read_bytes()).hexdigest() == V1_SHA
    f2 = lambda x: f"{x[0]:+.1f} to {x[1]:+.1f}"  # noqa: E731
    T = ["# Look-2 weights v2 (Sigma_ind + sector x year shocks, tau 3.87, rho 0.8)", "",
         f"look2_weights_v2.json SHA-256 {h}. v1 unchanged ({V1_SHA}).", "",
         "## Weights (w on leads; log-point estimator) and SDs (hundredths of a log point)", "",
         "| Cell | Leads | Target | M/M̄ | w v2 | w v1 | ‖P′g‖₁ | bias | SD v2 model | SD industry | SD sector model | SD sector bootstrap |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for key, c in Wj["cells"].items():
        for ls, tg in c["targets"].items():
            for tn, t in tg.items():
                for f, r in t["by_M"].items():
                    v1w = "" if r["v1_w"] is None else ", ".join(f"{x:+.2f}" for x in r["v1_w"])
                    T.append(f"| {key} | {ls} | {tn} | {f} | {', '.join(f'{x:+.2f}' for x in r['w'])} | {v1w} | "
                             f"{r['bias_norm_P_g_l1']:.2f} | {100 * r['worst_case_bias_logpts']:.2f} | "
                             f"{100 * r['sd_v2_model_logpts']:.2f} | {100 * r['sd_industry_logpts']:.2f} | "
                             f"{100 * r['sd_sector_shock_model_logpts']:.2f} | {100 * r['sd_sector_bootstrap_logpts']:.2f} |")
    T += ["", "## Look-1 analogs under v1-rule and v2-rule weights (descriptive; % per IQR; 97.5% intervals)", "",
          "| Cell | Analog | M/M̄ | Weights | Estimate | v4.2 rule (restricted CRV3) | restricted CRV1 | look-1 vintage (unrestricted CRV1) |",
          "|---|---|---|---|---|---|---|---|"]
    for key, an in analogs.items():
        for k, o in an.items():
            tn, mk, wv = k.split("|")
            T.append(f"| {key} | {tn} | {mk[1:]} | {wv} | {o['est_pct']:+.2f} | {f2(o['v42_restricted_crv3_975'])} | "
                     f"{f2(o['v42_restricted_crv1_975'])} | {f2(o['look1_vintage_unrestricted_crv1_975'])} |")
    (a.out / "tables.md").write_text("\n".join(T) + "\n")
    print(p, h)


if __name__ == "__main__":
    main()
