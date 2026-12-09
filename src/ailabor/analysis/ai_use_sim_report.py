"""Tables for the design-simulation note from the ai_use_sim outputs (no outcome data read).

Run: PYTHONPATH=src python -m ailabor.analysis.ai_use_sim_report <sim output dir>
Writes tables.md and summary.json into that directory.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.analysis.ai_use_sim import ALPHA1, ALPHA2, BENCH1, BENCH2, NATIONAL_SHIFT, holm


def pct(x, n=None):
    x = float(np.mean(x)) if not np.isscalar(x) else float(x)
    return f"{100 * x:.1f}"


def mcse(p, n):
    return 100 * np.sqrt(max(p * (1 - p), 1e-12) / n)


def combined_tables(df: pd.DataFrame, meta: dict, nat1: float, nat2: float):
    sd1, sd2 = meta["sd1"], meta["sd2"]
    out = []
    for (scen, samp), _ in [((s, smp), None) for s in df.scenario.unique() for smp in ("all", "users")]:
        d = df[df.scenario == scen]
        if f"{samp}_l1_rps_p0" not in d:
            continue
        n = len(d)
        rec = dict(scenario=scen, sample=samp, R=n)
        sup_any = np.zeros(n, bool)
        for k, alpha, beta_col, sd, nat, bench in ((1, ALPHA1, "beta1", sd1, nat1, BENCH1),
                                                   (2, ALPHA2, "beta2", sd2, nat2, BENCH2)):
            pr, pb = d[f"{samp}_l{k}_rps_p0"].to_numpy(), d[f"{samp}_l{k}_btos_p0"].to_numpy()
            br, bb = d[f"{samp}_l{k}_rps_b"].to_numpy(), d[f"{samp}_l{k}_btos_b"].to_numpy()
            rej = np.array([holm(a, b, alpha) for a, b in zip(pr, pb)])
            pos_r, neg_r = rej[:, 0] & (br > 0), rej[:, 0] & (br < 0)
            pos_b, neg_b = rej[:, 1] & (bb > 0), rej[:, 1] & (bb < 0)
            pl_ok = np.abs(d[f"{samp}_placebo_b"].to_numpy()) <= BENCH1
            supportive = ((pos_r & ~neg_b) | (pos_b & ~neg_r)) & pl_ok
            sup_any |= supportive
            lo, hi = d[f"{samp}_l{k}_rps_lo"].to_numpy(), d[f"{samp}_l{k}_rps_hi"].to_numpy()
            beta = d[beta_col].to_numpy()
            cover = (lo <= beta) & (beta <= hi)
            blo, bhi = d[f"{samp}_l{k}_btos_lo"].to_numpy(), d[f"{samp}_l{k}_btos_hi"].to_numpy()
            scen_hi = hi * nat / NATIONAL_SHIFT
            rec.update({
                f"l{k}_rej_rps_any": np.mean(rej[:, 0]), f"l{k}_pos_rps": np.mean(pos_r),
                f"l{k}_neg_rps": np.mean(neg_r), f"l{k}_rej_btos_any": np.mean(rej[:, 1]),
                f"l{k}_pos_btos": np.mean(pos_b), f"l{k}_neg_btos": np.mean(neg_b),
                f"l{k}_rej_rps_unadj": np.mean(pr <= alpha), f"l{k}_rej_rps_10": np.mean(pr <= 0.10),
                f"l{k}_rej_btos_10": np.mean(pb <= 0.10),
                f"l{k}_supportive": np.mean(supportive), f"l{k}_cover90_rps": np.mean(cover),
                f"l{k}_cover90_btos_null": np.mean((blo <= 0) & (0 <= bhi)) if scen == "null" else np.nan,
                f"l{k}_se_rps": np.nanmean(d[f"{samp}_l{k}_rps_se"]),
                f"l{k}_se_rps_sd": np.nanmean(d[f"{samp}_l{k}_rps_se"]) * sd,
                f"l{k}_hi_mean": np.nanmean(hi), f"l{k}_hi_mean_sd": np.nanmean(hi) * sd,
                f"l{k}_P_hi_lt_1sd": np.mean(hi * sd < 1.0), f"l{k}_P_lo_gt_m1sd": np.mean(lo * sd > -1.0),
                f"l{k}_P_hi_lt_bench": np.mean(hi < bench),
                f"l{k}_scen_hi_mean": np.nanmean(scen_hi),
                f"l{k}_P_scen_lt50": np.mean(scen_hi < 0.5), f"l{k}_P_scen_lt100": np.mean(scen_hi < 1.0),
                f"l{k}_edge": np.mean(d[f"{samp}_l{k}_rps_hi_edge"] | d[f"{samp}_l{k}_rps_lo_edge"]),
                f"l{k}_bias_rps": np.nanmean(br) - np.mean(beta),
            })
        rec["placebo_pass"] = np.mean(np.abs(d[f"{samp}_placebo_b"]) <= BENCH1)
        rec["support_either_look"] = np.mean(sup_any)
        rec["corr_l1_l2_rps"] = float(np.corrcoef(d[f"{samp}_l1_rps_b"], d[f"{samp}_l2_rps_b"])[0, 1])
        rec["corr_l1_l2_btos"] = float(np.corrcoef(d[f"{samp}_l1_btos_b"], d[f"{samp}_l2_btos_b"])[0, 1])
        out.append(rec)
    return pd.DataFrame(out)


def synthetic_table(df):
    rows = []
    for des, d in df.groupby("design", sort=False):
        n = len(d)
        r = dict(design=des, R=n)
        for v in ("prod", "sector", "analytic"):
            for a in (0.10, 0.08, 0.02):
                r[f"{v}_{int(a * 100)}"] = np.mean(d[f"p_{v}"] <= a)
        rows.append(r)
    return pd.DataFrame(rows)


def quarterly_tables(q, sup, meta):
    rows = []
    tol = 0.18 / meta["sd_rise"] / 100
    for sc, d in q.groupby("scenario", sort=False):
        n = len(d)
        t = d.est / d.se
        pos, neg = (t > meta["tcrit"]), (t < -meta["tcrit"])
        cover = (d.lo <= d.theta) & (d.theta <= d.hi)
        rows.append(dict(scenario=sc, R=n, pos=pos.mean(), neg=neg.mean(), cover90=cover.mean(),
                         se_pct_per_sd=100 * d.se.mean() * meta["sd_rise"],
                         hi_pct_per_sd=100 * d.hi.mean() * meta["sd_rise"],
                         lead_pass=d.lead_pass.mean(), supportive=(pos & d.lead_pass).mean(),
                         P_hi_lt_018=(100 * d.hi * meta["sd_rise"] < 0.18).mean()))
    s = sup.groupby("horizon").agg(R=("rep", "size"), all_periods=("all_periods", "mean"),
                                   any_period=("any_period", "mean"), min_qs=("min_qs", "median"),
                                   min_sw=("min_sw", "median"), pooled_qs=("pooled_qs", "median"),
                                   pooled_sw=("pooled_sw", "median")).reset_index()
    return pd.DataFrame(rows), s


def main(d: str):
    d = Path(d)
    desc = json.loads((d / "descriptives.json").read_text())
    res = {}
    comb = sorted(d.glob("combined_*.parquet"))
    if comb:
        df = pd.concat([pd.read_parquet(f) for f in comb], ignore_index=True)
        meta = json.loads(comb[0].with_suffix(".json").read_text())
        ct = combined_tables(df, meta, desc["rps_nat_2025"], desc["rps_nat_2026"])
        ct.to_csv(d / "combined_summary.csv", index=False)
        res["combined"] = ct
    syn = sorted(d.glob("synthetic_*.parquet"))
    if syn:
        st = synthetic_table(pd.read_parquet(syn[0]))
        st.to_csv(d / "synthetic_summary.csv", index=False)
        res["synthetic"] = st
    qf = sorted(d.glob("quarterly_*[0-9].parquet"))
    if qf:
        qm = json.loads(qf[0].with_suffix(".json").read_text())
        qt, qs = quarterly_tables(pd.read_parquet(qf[0]),
                                  pd.read_parquet(str(qf[0]).replace(".parquet", "_support.parquet")), qm)
        qt.to_csv(d / "quarterly_summary.csv", index=False)
        qs.to_csv(d / "quarterly_support_summary.csv", index=False)
        res["quarterly"], res["support"] = qt, qs
    with open(d / "tables.md", "w") as f:
        for k, t in res.items():
            f.write(f"## {k}\n\n{t.round(4).to_markdown(index=False)}\n\n")
    print((d / "tables.md").read_text())


if __name__ == "__main__":
    main(sys.argv[1])
