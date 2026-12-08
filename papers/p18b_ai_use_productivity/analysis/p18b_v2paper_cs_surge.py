"""P18b paper v2, EXPLORATORY (spec v2paper_cs_surge_2026-12-08/SPEC.md, committed 31e884da before this code ran).

State x industry cross-section: the frozen look-1 equation plus a 2019-22 hiring-surge control matching the event-study
control: Surge = 100 x [(ln emp2022 - ln emp2019) - (ln emp2019 - ln emp2016)], QCEW cell employment. Registered
inference (18-sector restricted WCR, Webb, B = 9,999, seed 20261207). Descriptive add-ons: users-only rule and counts;
variance shares of the residualized RPS dose (industry-mean vs within-industry part).

Usage: p18b_v2paper_cs_surge.py OUTDIR [B]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p18b_look1 as R                                        # noqa: E402
from ailabor.analysis import p18b_load as L                   # noqa: E402

LABEL = "exploratory, not pre-registered (paper v2, spec c)"


def keep(r):
    return {k: r[k] for k in ("b", "se", "p0", "lo", "hi", "n", "partial_r2")}


def wcorr(x, y, w):
    w = w / w.sum()
    mx, my = w @ x, w @ y
    return float(w @ ((x - mx) * (y - my)) / np.sqrt(w @ (x - mx) ** 2 * w @ (y - my) ** 2))


def main(out: Path, B: int = 9999):
    out.mkdir(parents=True, exist_ok=True)
    c, cov, geo = R.final_setup()
    c = c[c[["D1", "B"]].notna().all(axis=1)].reset_index(drop=True)
    c["surge"] = 100 * ((np.log(c.emp2022) - np.log(c.emp2019)) - (np.log(c.emp2019) - np.log(c.emp2016)))
    assert np.isfinite(c.surge).all(), "surge not finite"
    Wsec = R.sector_draws(R.SEED, c.sector.unique(), B)
    base = ["empshock"] + R.AI
    prim = R.Design(c, base)
    Vp = prim.V(Wsec)
    surg = R.Design(c, base + ["surge"])
    w = c.emp2019.to_numpy(float)
    res = dict(label=LABEL, B=B, seed=R.SEED, cells=len(c))
    res["frozen_reproduced"] = {nm: keep(R.wcr(prim, c.dg, c[col], Vp)) for nm, col in (("rps", "D1"), ("btos", "B"))}
    res["with_surge"] = {nm: keep(R.wcr(surg, c.dg, c[col], Vp)) for nm, col in (("rps", "D1"), ("btos", "B"))}
    res["surge_coef"] = {nm: keep(R.wcr(R.Design(c, base + [col]), c.dg, c.surge, Vp)) for nm, col in (("with_rps", "D1"), ("with_btos", "B"))}
    res["surge_summary"] = dict(wmean=float(np.average(c.surge, weights=w)),
                                wsd=float(np.sqrt(np.average((c.surge - np.average(c.surge, weights=w)) ** 2, weights=w))),
                                corr_w_rps=wcorr(c.surge.to_numpy(), c.D1.to_numpy(), w),
                                corr_w_btos=wcorr(c.surge.to_numpy(), c.B.to_numpy(), w),
                                corr_w_empshock=wcorr(c.surge.to_numpy(), c.empshock.to_numpy(), w))
    # users-only rule and counts (registered companion: cells in the four producer lines dropped, dummies dropped)
    prodmask = c.line.isin(list(L.AI_PRODUCING))
    res["users_only_rule"] = dict(rule="drop every cell in the four producer lines (19, 46, 49, 62); equation without producer dummies",
                                  cells_kept=int((~prodmask).sum()), cells_dropped=int(prodmask.sum()),
                                  lines_kept=int(c.line[~prodmask].nunique()), lines_dropped=int(c.line[prodmask].nunique()),
                                  emp2019_share_dropped=float(w[prodmask.to_numpy()].sum() / w.sum()))
    # variance shares of the residualized RPS dose
    lm = c.groupby("line").apply(lambda d: np.average(d.D1, weights=d.emp2019), include_groups=False)
    c["D1_line"] = c.line.map(lm).astype(float)
    c["D1_dev"] = c.D1 - c.D1_line
    a, d = prim.Mp(c.D1_line.to_numpy(float)), prim.Mp(c.D1_dev.to_numpy(float))
    tot = (a + d) @ (a + d)
    res["dose_variance_shares"] = dict(
        convention="residuals after state effects, EmpShock and producer dummies, 2019 employment weights; shares of the residual variance of D",
        industry_mean=float(a @ a / tot), within_industry=float(d @ d / tot), twice_cov=float(2 * a @ d / tot),
        raw_unresidualized=dict(industry_mean=float(np.average((c.D1_line - np.average(c.D1, weights=w)) ** 2, weights=w)
                                                    / np.average((c.D1 - np.average(c.D1, weights=w)) ** 2, weights=w))))
    (out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    f = lambda r: f"{r['b']:+.3f} ({r['lo']:+.3f} to {r['hi']:+.3f}), p = {r['p0']:.3f}"  # noqa: E731
    T = ["# Cross-section with the 2019-22 hiring-surge control (exploratory)", "",
         f"{len(c)} cells; 18-sector restricted WCR, Webb, B = {B}; 90% intervals.", "",
         "| Dose | Frozen | + surge control |", "|---|---|---|"]
    for nm in ("rps", "btos"):
        T.append(f"| {nm} | {f(res['frozen_reproduced'][nm])} | {f(res['with_surge'][nm])} |")
    T += ["", f"Surge coefficient (with RPS): {f(res['surge_coef']['with_rps'])}; (with BTOS): {f(res['surge_coef']['with_btos'])}",
          f"Surge summary: {json.dumps(res['surge_summary'])}", f"Users only: {json.dumps(res['users_only_rule'])}",
          f"Dose variance shares: {json.dumps(res['dose_variance_shares'])}"]
    (out / "tables.md").write_text("\n".join(T) + "\n")
    (out / "DONE").write_text(LABEL + "\n")
    print("\n".join(T))


if __name__ == "__main__":
    main(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 9999)
