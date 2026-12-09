"""EXPLORATORY, NOT PRE-REGISTERED (after the freeze; 7 Dec 2026).

Industry-contribution table at the national BEA-line level for the plan's matched private lines,
with the plan's excluded private industries shown separately. Descriptive only: plain shares,
differences and weighted correlations, plus a bootstrap over states for the AI-producer share.
Nothing here changes any frozen output, gate or pass/fail.

Data: BEA SAGDP9 (real, chained 2017 $) and SAGDP2 (nominal) US rows; QCEW US000 private
(own 5) rows; doses from the look-1 rerun setup (commit c27f336d, NAICS fix fa57c946).
Growth = 100 x dlog of real VA per QCEW worker; acceleration = 2023-25 mean minus 2014-19 mean.

Usage: python explore_industry_contributions.py OUTDIR [B]
"""
from __future__ import annotations

import io as _io
import json
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.analysis import ai_use_load as L
from ailabor.analysis import ai_use_sim as S
from ailabor.utils import io

W0, W1 = list(range(2014, 2020)), [2023, 2024, 2025]
YEARS = list(range(2013, 2026))
EXCLUDED = {4: ("11", ["111", "112"]), 7: ("21", ["211"]), 8: ("21", ["212"]),
            9: ("21", ["213"]), 57: ("53", ["531"])}
SEED = 20261207
LABEL = "exploratory, not pre-registered"


def qcew_us(cache: Path) -> pd.DataFrame:
    """US000 own-5 rows (annual average employment) for 2013-2025, streamed from the raw zips."""
    if cache.exists():
        return pd.read_parquet(cache)
    files = L._qcew_files(2013)
    miss = [y for y in YEARS if y not in files]
    assert not miss, f"QCEW years missing: {miss}"
    rows = []
    for y in YEARS:
        with zipfile.ZipFile(files[y]) as z, z.open(z.namelist()[0]) as fh:
            t = _io.TextIOWrapper(fh, encoding="latin1")
            hdr = [h.strip('"') for h in t.readline().strip().split(",")]
            for ln in t:
                if ln.startswith('"US000","5",'):
                    rows.append(dict(zip(hdr, [v.strip('"') for v in ln.strip().split(",")])))
    d = pd.DataFrame(rows)[["industry_code", "agglvl_code", "year", "disclosure_code", "annual_avg_emplvl"]]
    d["year"] = d.year.astype(int)
    d["emp"] = pd.to_numeric(d.annual_avg_emplvl, errors="coerce")
    d.loc[d.disclosure_code.fillna("").str.strip() == "N", "emp"] = np.nan
    cache.parent.mkdir(parents=True, exist_ok=True)
    d.to_parquet(cache)
    return d


def bea_us(prefix: str) -> pd.DataFrame:
    z = io.latest_pull("bea_sagdp", L.AI_USE_RAW) / "SAGDP.zip"
    m = [n for n in zipfile.ZipFile(z).namelist() if n.startswith(prefix + "__ALL_AREAS")][0]
    d = pd.read_csv(zipfile.ZipFile(z).open(m), encoding="latin1", dtype=str)
    d = d[d.GeoFIPS.fillna("").str.strip().str.strip('"') == "00000"]
    d = d[d.LineCode.notna()]
    d["line"] = d.LineCode.astype(float).astype(int)
    yrs = [c for c in d.columns if re.fullmatch(r"\d{4}", c)]
    desc = d.set_index("line").Description.str.strip()
    return d.set_index("line")[yrs].apply(pd.to_numeric, errors="coerce").rename(columns=int), desc


def wcorr(x, y, w):
    x, y, w = map(lambda a: np.asarray(a, float), (x, y, w))
    k = np.isfinite(x) & np.isfinite(y) & np.isfinite(w)
    x, y, w = x[k], y[k], w[k] / w[k].sum()
    mx, my = w @ x, w @ y
    return float(w @ ((x - mx) * (y - my)) / np.sqrt(w @ (x - mx) ** 2 * w @ (y - my) ** 2))


def doses(lines_all):
    """RPS: (i) look-1 state-staffing cells, 2019-employment-weighted mean per line (as national_sd);
    (ii) national-staffing fallback A @ h (also for excluded industries). BTOS: plan's line rule."""
    S.STAFFING["mode"] = "state"
    c, _, geo = S.combined_setup(cells_kw=dict(first_year=2009, last_year=2025, mask_last=2025))
    c = c[c[["D1", "B"]].notna().all(axis=1)]
    rps_cell = c.groupby("line").apply(lambda d: np.average(d.D1, weights=d.emp2019), include_groups=False)
    keep = dict(L.LINES)
    try:
        L.LINES.update(EXCLUDED)
        st = L.oews_staffing()
        h = geo["h1"].h if "h" in getattr(geo["h1"], "columns", []) else geo["h1"]
        st["h"] = st.soc.map(h)
        rps_nat = st.groupby("line").apply(lambda t: (t.w * t.h).sum() / t.w[t.h.notna()].sum(),
                                           include_groups=False)
        btos = L.btos_dose_lines()
    finally:
        L.LINES.clear()
        L.LINES.update(keep)
    return (rps_cell.reindex(lines_all), rps_nat.reindex(lines_all), btos.reindex(lines_all), c)


def main(out: Path, B: int = 2000):
    out.mkdir(parents=True, exist_ok=True)
    real, desc = bea_us("SAGDP9")
    nom, _ = bea_us("SAGDP2")
    q = qcew_us(io.paths()["interim"] / "ai_use_explore" / "qcew_us_private_2013_2025.parquet")
    q = q[q.agglvl_code.isin(["14", "15", "16"])]
    matched = sorted(L.LINES)
    allmap = {**{l: c for l, (_, c) in L.LINES.items()}, **{l: c for l, (_, c) in EXCLUDED.items()}}
    code_line = {c: l for l, cs in allmap.items() for c in cs}
    code_line.update({c: l for l, cs in L.QCEW_NAICS2022_CODES.items() for c in cs if c not in code_line})
    qi = q[q.industry_code.isin(code_line)].copy()
    qi["line"] = qi.industry_code.map(code_line)
    emp = qi.groupby(["line", "year"]).emp.sum(min_count=1).unstack("year").reindex(columns=YEARS)

    rps_cell, rps_nat, btos, cells = doses(matched + sorted(EXCLUDED))
    rows = []
    for l in matched + sorted(EXCLUDED):
        lp = 100 * np.log(real.loc[l, YEARS] / emp.loc[l, YEARS])
        g = lp.diff()
        rows.append(dict(line=l, industry=desc[l], group="matched" if l in L.LINES else "excluded",
                         ai_producer=l in L.AI_PRODUCING,
                         g1419=g[W0].mean(), g2325=g[W1].mean(), acc=g[W1].mean() - g[W0].mean(),
                         nom2019=nom.loc[l, 2019], emp2019=emp.loc[l, 2019],
                         rps_cell=rps_cell.get(l, np.nan), rps_nat=rps_nat.get(l, np.nan),
                         btos=btos.get(l, np.nan)))
    t = pd.DataFrame(rows)
    t["rps"] = t.rps_cell.fillna(t.rps_nat)
    m = t.group == "matched"
    t["out_share"] = np.where(m, t.nom2019 / t.nom2019[m].sum(), t.nom2019 / t.nom2019.sum())
    t["job_share"] = np.where(m, t.emp2019 / t.emp2019[m].sum(), t.emp2019 / t.emp2019.sum())
    t["c_out"] = t.out_share * t.acc
    t["c_job"] = t.job_share * t.acc
    tm = t[m].copy()
    A_out, A_job = tm.c_out.sum(), tm.c_job.sum()
    tm["sh_out"] = tm.c_out / A_out
    t.loc[m, "sh_out"] = tm.sh_out

    # summaries
    prod = tm.ai_producer
    top5 = tm.nlargest(5, "c_out")
    tert = {}
    for d in ("rps", "btos"):
        cut = tm[d].quantile(2 / 3)
        hi = tm[d] >= cut
        tert[d] = dict(cut=float(cut), n=int(hi.sum()), contrib=float(tm.c_out[hi].sum()),
                       share=float(tm.c_out[hi].sum() / A_out), out_share=float(tm.out_share[hi].sum()),
                       lines=[int(x) for x in tm.line[hi]])
    corr = {f"{d}_{w}": wcorr(tm[d], tm.acc, tm[ws]) for d in ("rps", "btos")
            for w, ws in (("output_w", "out_share"), ("job_w", "job_share"))}
    corr.update({f"{d}_unweighted": wcorr(tm[d], tm.acc, np.ones(len(tm))) for d in ("rps", "btos")})
    np_ = tm[~prod]
    excl_prod = float((np_.out_share * np_.acc).sum() / np_.out_share.sum())

    # chained (Tornqvist) VA index per matched QCEW worker, with and without producers (reference)
    def chain_acc(ls):
        dl = np.log(real.loc[ls, YEARS]).diff(axis=1)
        sh = nom.loc[ls, YEARS] / nom.loc[ls, YEARS].sum()
        gY = 100 * ((sh + sh.shift(1, axis=1)) / 2 * dl).sum()
        gE = 100 * np.log(emp.loc[ls, YEARS].sum()).diff()
        gg = gY - gE
        return float(gg[W1].mean() - gg[W0].mean())

    summ = dict(label=LABEL, lines_matched=int(m.sum()),
                agg_output_weighted=float(A_out), agg_job_weighted=float(A_job),
                producers=dict(contrib=float(tm.c_out[prod].sum()), share=float(tm.c_out[prod].sum() / A_out),
                               out_share=float(tm.out_share[prod].sum()), job_share=float(tm.job_share[prod].sum()),
                               contrib_job_w=float(tm.c_job[prod].sum())),
                top5=dict(lines=[int(x) for x in top5.line], contrib=float(top5.c_out.sum()),
                          share=float(top5.c_out.sum() / A_out)),
                high_dose_tercile=tert, corr_acc_dose=corr,
                agg_output_weighted_excl_producers=excl_prod,
                chain_per_worker=dict(all=chain_acc(tm.line.tolist()),
                                      excl_producers=chain_acc(np_.line.tolist())),
                excluded_vs_all=dict(
                    out_share_of_excluded_in_private_incl=float(t.nom2019[~m].sum() / t.nom2019.sum()),
                    agg_output_weighted_incl_excluded=float((t.nom2019 * t.acc).sum() / t.nom2019.sum())))

    # bootstrap over states on the look-1 matched cells (state sums of real VA and jobs per line;
    # 2019 real VA as the output weight, i.e. 2017-dollar shares)
    cy = cells.copy()
    for y in YEARS:
        cy[f"va{y}"] = np.exp(cy[f"lp{y}"] / 100) * (cy.emp2019 if y == 2019 else cy[f"emp{y}"])
    vacols, ecols = [f"va{y}" for y in YEARS], [f"emp{y}" if y != 2019 else "emp2019" for y in YEARS]
    states = np.array(sorted(cy.state.unique()))
    by = {s: cy[cy.state == s] for s in states}
    prodset = set(L.AI_PRODUCING)

    def stat(draw):
        dd = pd.concat([by[s] for s in draw])
        V = dd.groupby("line")[vacols].sum().to_numpy()
        E = dd.groupby("line")[ecols].sum().to_numpy()
        ln = dd.groupby("line")[vacols].sum().index.to_numpy()
        g = 100 * np.diff(np.log(V / E), axis=1)              # columns = 2014..2025
        a = g[:, [y - 2014 for y in W1]].mean(1) - g[:, [y - 2014 for y in W0]].mean(1)
        w = V[:, YEARS.index(2019)] / V[:, YEARS.index(2019)].sum()
        pr = np.isin(ln, list(prodset))
        tot = w @ a
        return tot, (w[pr] @ a[pr]), (w[pr] @ a[pr]) / tot, (w[~pr] @ a[~pr]) / w[~pr].sum()
    point = stat(states)
    rng = np.random.default_rng(SEED)
    bs = np.array([stat(rng.choice(states, len(states), replace=True)) for _ in range(B)])
    summ["bootstrap_states"] = dict(
        B=B, seed=SEED, cells=len(cy), sample="look-1 rerun matched cells (2009-2025 mask), 2019 real-VA weights",
        point=dict(agg=point[0], producer_contrib=point[1], producer_share=point[2], agg_excl_producers=point[3]),
        p05_p95=dict(agg=list(np.percentile(bs[:, 0], [5, 95])),
                     producer_contrib=list(np.percentile(bs[:, 1], [5, 95])),
                     producer_share=list(np.percentile(bs[:, 2], [5, 95])),
                     agg_excl_producers=list(np.percentile(bs[:, 3], [5, 95]))),
        share_draws_producer_share_gt_1=float((bs[:, 2] > 1).mean()),
        share_draws_agg_le_0=float((bs[:, 0] <= 0).mean()))

    t.to_csv(out / "industry_contributions.csv", index=False)
    (out / "summary.json").write_text(json.dumps(summ, indent=1, default=float))
    (out / "DONE").write_text(LABEL + "\n")
    print(json.dumps(summ, indent=1, default=float))


if __name__ == "__main__":
    main(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 2000)
