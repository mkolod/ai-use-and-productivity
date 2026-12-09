"""P18b ICT capital-deepening check (exploratory, not pre-registered; author-approved 7 Dec 2026).

Real ICT capital per worker by plan line from BEA's detailed fixed-asset estimates (net stocks of
private nonresidential fixed assets by industry and asset type, current cost = stk1, chained 2017
dollars = stk2; updated 30 Sep 2026). ICT = computers and peripherals (EP1A-EP1H), communications
equipment (EP20), software (ENS1-ENS3). A line's real ICT stock grows at the Tornqvist index of its
(BEA industry x asset) cells, weighted by average current-cost shares in t-1 and t. Workers are QCEW
national private employment by line (same as the industry-contribution table). Acceleration =
2023-25 mean minus 2014-19 mean of annual growth (100 x dln), points a year.

Growth accounting for (c): adjusted acceleration = productivity acceleration - s x ICT deepening
acceleration, with s the ICT income share of value added. No BEA-BLS KLEMS file is held, so s = 0.05
(stated assumption), sensitivity 0.03 and 0.10.

Usage: PYTHONPATH=src python p18b_ict_check.py <out_dir>
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import explore_industry_contributions as E  # noqa: E402
from ailabor.analysis import p18b_load as L  # noqa: E402
from ailabor.utils import io  # noqa: E402

LABEL = "exploratory, not pre-registered"
RAW = Path("data/raw/p18b/bea_fixed_assets")
W0, W1, YEARS = E.W0, E.W1, E.YEARS
SHARES = (0.03, 0.05, 0.10)
ASSETS = {"computers": [f"EP1{c}" for c in "ABCDEFGH"], "communications": ["EP20"],
          "software": ["ENS1", "ENS2", "ENS3"]}
ICT = sum(ASSETS.values(), [])
# plan line (SAGDP9) -> BEA fixed-asset industry codes (2017 NAICS)
XWALK = {5: ["113F"], 10: ["2211", "2212", "2213"], 11: ["2300"], 14: ["3210"], 15: ["3270"],
         16: ["3310"], 17: ["3320"], 18: ["3330"], 19: ["3340"], 20: ["3350"], 21: ["336M"],
         22: ["336O"], 23: ["3370"], 24: ["3380", "3390"], 26: ["3110", "3120"], 27: ["313T"],
         28: ["315A"], 29: ["3220"], 30: ["3230"], 31: ["3240"], 32: ["3250"], 33: ["3260"],
         34: ["4210", "4220"], 35: ["4410", "4450", "4520", "442R"], 37: ["4810"], 38: ["4820"],
         39: ["4830"], 40: ["4840"], 41: ["4850"], 42: ["4860"], 43: ["487S"], 44: ["4930"],
         46: ["5110"], 47: ["5120"], 48: ["5130"], 49: ["5140"],
         52: ["5210", "5221", "5223", "5229"], 53: ["5230"], 54: ["524A", "5243"], 55: ["5250"],
         58: ["5320"], 61: ["5411"], 62: ["5415"], 63: ["5412"], 64: ["5500"], 66: ["5610"],
         67: ["5620"], 69: ["6100"], 71: ["6210"], 72: ["622H"], 73: ["6230"], 74: ["6240"],
         77: ["711A"], 78: ["7130"], 80: ["7210"], 81: ["7220"], 82: ["8100"],
         # excluded lines (shown separately)
         4: ["110C"], 7: ["2110"], 8: ["2120"], 9: ["2130"], 57: ["5310"]}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(f: str) -> pd.DataFrame:
    """Datasets sheet -> long frame (ind, asset, year, value)."""
    ws = openpyxl.load_workbook(RAW / f, read_only=True)["Datasets"]
    rows = list(ws.iter_rows(values_only=True))
    yrs = [int(y) for y in rows[0][1:]]
    out = []
    for r in rows[1:]:
        if not r[0]:
            continue
        m = re.fullmatch(r"K\w{2}(\w{4})\d(\w{4})\.A", str(r[0]).strip())
        assert m, r[0]
        out.append(pd.Series(r[1:], index=yrs, name=(m.group(1), m.group(2))))
    d = pd.DataFrame(out).apply(pd.to_numeric, errors="coerce")
    d.index = pd.MultiIndex.from_tuples(d.index, names=["ind", "asset"])
    return d[[y for y in yrs if y >= YEARS[0]]]


def tornqvist(nom: pd.DataFrame, real: pd.DataFrame) -> pd.Series:
    """100 x Tornqvist growth of the cells in nom/real (rows = cells, cols = years)."""
    ok = (real > 0) & (real.shift(1, axis=1) > 0)
    dl = np.log(real.where(real > 0)).diff(axis=1).where(ok, 0.0)
    sh = nom.where(nom > 0, 0.0) / nom.where(nom > 0, 0.0).sum()
    w = (sh + sh.shift(1, axis=1)) / 2
    w = w.where(ok, 0.0)
    w = w / w.sum()
    return 100 * (w * dl).sum()


def main(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    nomK, realK = load("detailnonres_stk1.xlsx"), load("detailnonres_stk2.xlsx")
    real, _ = E.bea_us("SAGDP9")
    q = E.qcew_us(io.paths()["interim"] / "p18b_explore" / "qcew_us_private_2013_2025.parquet")
    q = q[q.agglvl_code.isin(["14", "15", "16"])]
    allmap = {**{l: c for l, (_, c) in L.LINES.items()}, **{l: c for l, (_, c) in E.EXCLUDED.items()}}
    code_line = {c: l for l, cs in allmap.items() for c in cs}
    code_line.update({c: l for l, cs in L.QCEW_NAICS2022_CODES.items() for c in cs if c not in code_line})
    qi = q[q.industry_code.isin(code_line)].copy()
    qi["line"] = qi.industry_code.map(code_line)
    emp = qi.groupby(["line", "year"]).emp.sum(min_count=1).unstack("year").reindex(columns=YEARS)
    base = pd.read_csv(Path(__file__).resolve().parent / "explore_industry_contrib_2026-12-07"
                       / "industry_contributions.csv").set_index("line")
    assert set(XWALK) == set(base.index), set(XWALK) ^ set(base.index)
    inds = set(nomK.index.get_level_values("ind"))
    assert all(c in inds for cs in XWALK.values() for c in cs)

    def acc(g):
        return float(g[W0].mean()), float(g[W1].mean()), float(g[W1].mean() - g[W0].mean())

    rows = []
    for l, cs in XWALK.items():
        gE = 100 * np.log(emp.loc[l, YEARS]).diff()
        r = dict(line=l)
        for name, aset in [("ict", ICT), *ASSETS.items(), ("equip", ["EQ00"])]:
            idx = [(c, a) for c in cs for a in aset]
            gK = tornqvist(nomK.loc[idx], realK.loc[idx])
            r[f"{name}_k1419"], r[f"{name}_k2325"], r[f"{name}_acc"] = acc(gK - gE)
        sel = [(c, a) for c in cs for a in ICT]
        r["ict_nom2019_musd"] = float(nomK.loc[sel, 2019].sum())
        rows.append(r)
    t = base.join(pd.DataFrame(rows).set_index("line"))
    for s in SHARES:
        t[f"acc_adj_{s:.2f}"] = t.acc - s * t.ict_acc
    t["ict_per_job_2019_usd"] = 1e6 * t.ict_nom2019_musd / t.emp2019

    m = t.group == "matched"
    tm = t[m]
    prod = tm.ai_producer.astype(bool)
    wavg = lambda d, c, w: float(np.average(d[c], weights=d[w]))  # noqa: E731
    rank = tm.ict_acc.rank(ascending=False)
    summ = dict(label=LABEL, source=dict(
        files={f: sha(RAW / f) for f in ("detailnonres_stk1.xlsx", "detailnonres_stk2.xlsx")},
        ict_assets=ASSETS, ict_share_assumption=0.05, sensitivity=list(SHARES)))
    summ["a"] = dict(
        producers={int(l): dict(ict_acc=float(tm.ict_acc[l]), rank_of_57=int(rank[l]),
                                pct_lines_below=float((tm.ict_acc < tm.ict_acc[l]).mean()))
                   for l in tm.index[prod]},
        producers_output_w=wavg(tm[prod], "ict_acc", "out_share"),
        nonproducers_output_w=wavg(tm[~prod], "ict_acc", "out_share"),
        nonproducers_job_w=wavg(tm[~prod], "ict_acc", "job_share"),
        all_median=float(tm.ict_acc.median()), all_p75=float(tm.ict_acc.quantile(.75)),
        all_p90=float(tm.ict_acc.quantile(.9)),
        producers_k1419_output_w=wavg(tm[prod], "ict_k1419", "out_share"),
        producers_k2325_output_w=wavg(tm[prod], "ict_k2325", "out_share"),
        nonproducers_k1419_output_w=wavg(tm[~prod], "ict_k1419", "out_share"),
        nonproducers_k2325_output_w=wavg(tm[~prod], "ict_k2325", "out_share"))
    summ["b"] = {f"{x}_{wn}": E.wcorr(d.ict_acc, d.acc, d[w] if w else np.ones(len(d)))
                 for x, d in (("all", tm), ("users", tm[~prod]))
                 for wn, w in (("output_w", "out_share"), ("job_w", "job_share"), ("unweighted", None))}
    summ["b"].update({f"all_{k}_output_w": E.wcorr(tm[f"{k}_acc"], tm.acc, tm.out_share)
                      for k in (*ASSETS, "equip")})
    A_out = float(tm.c_out.sum())
    summ["c"] = dict(agg_output_w=A_out, producers_acc_output_w=wavg(tm[prod], "acc", "out_share"),
                     producers_contrib=float(tm.c_out[prod].sum()))
    for s in SHARES:
        k = f"acc_adj_{s:.2f}"
        summ["c"][f"s{s:.2f}"] = dict(
            producers_acc_output_w=wavg(tm[prod], k, "out_share"),
            producers_contrib=float((tm.out_share * tm[k])[prod].sum()),
            agg_output_w=float((tm.out_share * tm[k]).sum()),
            producers_share_of_agg=float((tm.out_share * tm[k])[prod].sum() / (tm.out_share * tm[k]).sum()),
            per_line={int(l): float(tm.loc[l, k]) for l in tm.index[prod]})
    xw = pd.DataFrame([dict(line=l, industry=t.industry[l], bea_fa_codes=" ".join(cs)) for l, cs in XWALK.items()])
    xw.to_csv(out / "crosswalk.csv", index=False)
    t.reset_index().to_csv(out / "ict_check.csv", index=False)
    (out / "summary.json").write_text(json.dumps(summ, indent=1, default=float))
    (out / "DONE").write_text(LABEL + "\n")
    print(json.dumps(summ, indent=1, default=float))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
