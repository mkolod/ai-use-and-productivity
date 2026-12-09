"""P18b look 2: frozen weights for the ALL-LEADS companion (prereg v4.1, "Which arrays each companion uses").

The all-leads companion estimates the drift from the 2015-21 leads instead of 2015-19. Its weights are computed by the
SAME frozen rule as the primary weights (p18b_rr_v3.py, section 3): Rambachan-Roth FLCI half-length minimized at
alpha = 0.025 under the archived INDUSTRY-level wild bootstrap covariance of the look-1 coefficients (9,999 draws,
Webb, seed 20261207), extended to 2026 by p18b_rr_sector.augment_2026, ridge only if needed; M in {0, .5, 1} x the
frozen 2015-19 M-bar. The only difference is the lead set (2015-21). Archived 2015-25 vintage only; nothing from 2026.

Before writing, the script recomputes the PRIMARY weights (leads 2015-19) with the same code and checks them against
the frozen look2_weights_v1.json (whose SHA-256 must be unchanged), so "same method" is verified, not asserted.

Usage: p18b_look2_allleads_weights.py --out DIR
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
import p18b_rr_sector as R                                     # noqa: E402
import p18b_rr_v3 as R3                                        # noqa: E402
import p18b_v2_inference as V                                  # noqa: E402

PRIMARY = HERE / "rr_v3_2026-12-08" / "look2_weights_v1.json"
PRIMARY_SHA = "3140e7f7c4f45f6702fe42fa4c0b2c2f40a37c79bd8ee6ca48387d80f4d0d4ec"
ALL_LEADS = list(range(2015, 2022))
PRE_LEADS = list(range(2015, 2020))
TOL = 1e-10
LOOK2_TARGETS = {"step1_level_2026": ([2026], np.array([1.0])),
                 "step2_excess_increment_2026_minus_2025": ([2025, 2026], np.array([-1.0, 1.0])),
                 "secondary_pooled_2023_26": ([2023, 2024, 2025, 2026], np.ones(4) / 4)}


def weights_for(ba, Sai, Sas, ya, leads, mbar):
    out = {}
    for tn, (py, l) in LOOK2_TARGETS.items():
        si, ss = R3.sd_obj(ba, Sai, ya, py, leads), R3.sd_obj(ba, Sas, ya, py, leads)
        tt = dict(post_years=py, l=[float(x) for x in l], by_M={})
        for f in R3.FRACS:
            M = f * mbar
            w = np.array(si.flci(l, M, 0.025)["w"])
            g = si.g(w, l)
            nb = float(np.abs(si.P.T @ g).sum())
            tt["by_M"][str(f)] = dict(M_logpts=M, M_pp=100 * M, w=[float(x) for x in w],
                                      w_by_lead_year=dict(zip([str(k) for k in leads], [float(x) for x in w])),
                                      bias_norm_P_g_l1=nb, worst_case_bias_logpts=M * nb,
                                      sd_industry_logpts=float(np.sqrt(g @ Sai @ g)),
                                      sd_sector_logpts=float(np.sqrt(g @ Sas @ g)),
                                      slope_removed_check=float(w @ np.array([k - E.REF for k in leads], float)),
                                      l_dot_t=float(l @ np.array([k - E.REF for k in py], float)))
        out[tn] = tt
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    raw = PRIMARY.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PRIMARY_SHA, "primary weights changed"
    P = json.loads(raw)
    panel = V.es_setup()[0]
    mbj = V.jload(R3.MBAR)
    W = dict(version="look2_weights_allleads_v1", created="2026-12-08 (deterministic: no timestamp, so the hash reproduces)",
             status="DRAFT until committed with the look-2 pre-registration (v4.1 or later) and its freeze record",
             companion="all-leads (2015-21) estimator; magnitudes only, never changes a label or verdict",
             primary_weights=dict(file="analysis/rr_v3_2026-12-08/look2_weights_v1.json", sha256=PRIMARY_SHA),
             vintage=P["vintage"], code="papers/p18b_ai_use_productivity/analysis/p18b_look2_allleads_weights.py",
             specification=P["specification"], estimator=P["estimator"], lead_years=ALL_LEADS,
             smoothness=P["smoothness"],
             weight_rule=P["weight_rule"].replace("Companions and the output/hours split reuse these weights unchanged.",
                                                  "Identical to the primary rule except the drift leads are 2015-21; "
                                                  "M-bar is the frozen 2015-19 value."),
             cells={})
    check = {}
    for ex in ("rps", "eloundou"):
        for wn, wc in (("wls", "w"), ("equal", "one")):
            key = f"{ex}_{wn}"
            m, ek, _, df = V.es_model(panel, f"E_{ex}", wcol=wc)
            years = sorted(df.year.unique())
            K = len(ek)
            inds = df.groupby("naics", sort=True).bsec.first()
            cats = sorted(inds.unique())
            onehot = (inds.to_numpy()[:, None] == np.array(cats)[None, :]).astype(float)
            db, _ = R.sector_draws(m, onehot, E.B)
            Ss = np.cov(db.T)
            _, _, _, dbi = F.boot_draws(m, np.eye(K), nb=E.B)
            Si = np.cov(dbi.T)
            mbar = mbj["cells"][key]["Mbar"]
            ba, Sai, _ = R.augment_2026(m.b, Si, ek)
            Sai, cinfo = R3.ridge(Sai)
            _, Sas, _ = R.augment_2026(m.b, Ss, ek)
            ya = years + [2026]
            # 1. same method reproduces the frozen primary weights
            prim = weights_for(ba, Sai, Sas, ya, PRE_LEADS, mbar)
            pc = P["cells"][key]
            dmax = 0.0
            for tn, tt in prim.items():
                for f, r in tt["by_M"].items():
                    z = pc["targets"][tn]["by_M"][f]
                    for fld in ("w", "bias_norm_P_g_l1", "worst_case_bias_logpts", "sd_industry_logpts", "sd_sector_logpts"):
                        dmax = max(dmax, float(np.max(np.abs(np.asarray(r[fld]) - np.asarray(z[fld])))))
            assert abs(mbar - pc["Mbar_frozen"]) < 1e-15 and cinfo["ridge_lambda"] == pc["covariance_check"]["ridge_lambda"]
            check[key] = dmax
            print(key, "primary reproduction max abs diff", dmax, flush=True)
            assert dmax < TOL, (key, dmax)
            # 2. all-leads companion weights
            W["cells"][key] = dict(Mbar_frozen=mbar, covariance_check=cinfo,
                                   targets=weights_for(ba, Sai, Sas, ya, ALL_LEADS, mbar))
    W["primary_reproduction_max_abs_diff"] = check
    p = a.out / "look2_weights_allleads_v1.json"
    V.jdump(W, p)
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    (a.out / "look2_weights_allleads_v1.sha256").write_text(h + "  look2_weights_allleads_v1.json\n")
    assert hashlib.sha256(PRIMARY.read_bytes()).hexdigest() == PRIMARY_SHA
    T = ["# All-leads companion weights (w on leads 2015-21; log-point estimator)", "",
         f"look2_weights_allleads_v1.json SHA-256 {h}. Primary look2_weights_v1.json unchanged ({PRIMARY_SHA}); "
         f"same code reproduces it to {max(check.values()):.1e}.", "",
         "| Cell | Target | M/M̄ | w 2015..2021 | ‖P′g‖₁ | worst-case bias (pp) | SD industry / sector (pp) |", "|---|---|---|---|---|---|---|"]
    for key, c in W["cells"].items():
        for tn, t in c["targets"].items():
            for f, r in t["by_M"].items():
                T.append(f"| {key} | {tn} | {f} | {', '.join(f'{x:+.3f}' for x in r['w'])} | {r['bias_norm_P_g_l1']:.2f} | "
                         f"{100 * r['worst_case_bias_logpts']:.2f} | {100 * r['sd_industry_logpts']:.2f} / {100 * r['sd_sector_logpts']:.2f} |")
    (a.out / "tables.md").write_text("\n".join(T) + "\n")
    print(p, h)


if __name__ == "__main__":
    main()
