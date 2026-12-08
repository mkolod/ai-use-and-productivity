"""P18b, EXPLORATORY, NOT PRE-REGISTERED (after the freeze; author-approved 7 Dec 2026).

Four companion checks on the look-1 rerun sample (commit c27f336d, NAICS fix fa57c946). Nothing
here changes any frozen output, gate or pass/fail.
 1. Downstream I-O exposure: purchases from the four AI-producing commodities (334, 511, 514, 5415)
    as a share of each line's intermediate inputs, BEA summary use table before redefinitions,
    producers' prices, year 2019 (held AllTablesIO.zip). Correlation with national-line
    acceleration; added to the frozen annual equation as an extra regressor.
 2. Composition: change in each cell's QCEW average annual pay growth (2023-25 minus 2014-19,
    100 x dlog of total annual wages / annual average employment); correlation with the cell
    acceleration and the gradient with it as an extra regressor.
 3. Unweighted primary gradients (all cells weight 1) beside the frozen weighted ones.
 4. ICT capital deepening: pending (see note in the write-up).

Usage: python explore_checks.py OUTDIR CONTRIB_CSV
"""
from __future__ import annotations

import io as _io
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p18b_look1 as R                                        # noqa: E402
from ailabor.analysis import p18b_load as L                   # noqa: E402
from ailabor.utils import io                                  # noqa: E402

LABEL = "exploratory, not pre-registered"
W0, W1 = list(range(2014, 2020)), [2023, 2024, 2025]
YEARS = list(range(2013, 2026))
AI_COMMOD = ["334", "511", "514", "5415"]
IO_COL = {5: ["113FF"], 10: ["22"], 11: ["23"], 14: ["321"], 15: ["327"], 16: ["331"], 17: ["332"],
          18: ["333"], 19: ["334"], 20: ["335"], 21: ["3361MV"], 22: ["3364OT"], 23: ["337"],
          24: ["339"], 26: ["311FT"], 27: ["313TT"], 28: ["315AL"], 29: ["322"], 30: ["323"],
          31: ["324"], 32: ["325"], 33: ["326"], 34: ["42"], 35: ["441", "445", "452", "4A0"],
          37: ["481"], 38: ["482"], 39: ["483"], 40: ["484"], 41: ["485"], 42: ["486"],
          43: ["487OS"], 44: ["493"], 46: ["511"], 47: ["512"], 48: ["513"], 49: ["514"],
          52: ["521CI"], 53: ["523"], 54: ["524"], 55: ["525"], 58: ["532RL"], 61: ["5411"],
          62: ["5415"], 63: ["5412OP"], 64: ["55"], 66: ["561"], 67: ["562"], 69: ["61"],
          71: ["621"], 72: ["622"], 73: ["623"], 74: ["624"], 77: ["711AS"], 78: ["713"],
          80: ["721"], 81: ["722"], 82: ["81"]}


def io_exposure() -> pd.Series:
    z = zipfile.ZipFile(io.latest_pull("bea_io_import", Path.home() / "ai-labor-program/data/raw") / "AllTablesIO.zip")
    d = pd.read_excel(_io.BytesIO(z.read("IOUse_Before_Redefinitions_PRO_1997-2023_Summary.xlsx")),
                      sheet_name="2019", header=None)
    cols = d.iloc[5].tolist()
    codes = d.iloc[:, 0].astype(str).tolist()
    r0, r1 = codes.index("111CA"), codes.index("Other")          # commodity rows incl. used/other
    u = d.iloc[r0:r1 + 1].copy()
    u.index = codes[r0:r1 + 1]
    u.columns = cols
    u = u.apply(pd.to_numeric, errors="coerce").fillna(0.0)
    out = {}
    for line, cc in IO_COL.items():
        assert line in L.LINES and all(c in u.columns for c in cc), line
        out[line] = float(u.loc[AI_COMMOD, cc].to_numpy().sum() / u[cc].to_numpy().sum())
    return pd.Series(out)


def qcew_state_wages(cache: Path) -> pd.DataFrame:
    """Statewide own-5 rows (agglvl 54-56): total annual wages and annual average employment."""
    if cache.exists():
        return pd.read_parquet(cache)
    files = L._qcew_files(2013)
    rows = []
    for y in YEARS:
        with zipfile.ZipFile(files[y]) as z, z.open(z.namelist()[0]) as fh:
            t = _io.TextIOWrapper(fh, encoding="latin1")
            hdr = [h.strip('"') for h in t.readline().strip().split(",")]
            ix = {k: hdr.index(k) for k in ("area_fips", "own_code", "industry_code", "agglvl_code",
                                             "disclosure_code", "annual_avg_emplvl", "total_annual_wages")}
            for ln in t:
                v = ln.rstrip("\n").split(",")
                if v[ix["own_code"]] != '"5"' or v[ix["agglvl_code"]].strip('"') not in ("54", "55", "56"):
                    continue
                a = v[ix["area_fips"]].strip('"')
                if not a.endswith("000") or a[:2] not in L.STATES:
                    continue
                rows.append((a[:2], v[ix["industry_code"]].strip('"'), y, v[ix["disclosure_code"]].strip('"'),
                             v[ix["annual_avg_emplvl"]].strip('"'), v[ix["total_annual_wages"]].strip('"')))
    d = pd.DataFrame(rows, columns=["state", "industry_code", "year", "disc", "emp", "wages"])
    for k in ("emp", "wages"):
        d[k] = pd.to_numeric(d[k], errors="coerce")
        d.loc[d.disc.str.strip() == "N", k] = np.nan
    cache.parent.mkdir(parents=True, exist_ok=True)
    d.to_parquet(cache)
    return d


def cell_pay_acc(c: pd.DataFrame) -> pd.Series:
    q = qcew_state_wages(io.paths()["interim"] / "p18b_explore" / "qcew_state_wages_2013_2025.parquet")
    cl = {x: l for l, (_, cs) in L.LINES.items() for x in cs}
    cl.update({x: l for l, cs in L.QCEW_NAICS2022_CODES.items() for x in cs if x not in cl})
    q = q[q.industry_code.isin(cl)].copy()
    q["line"] = q.industry_code.map(cl)
    g = q.groupby(["state", "line", "year"])[["emp", "wages"]].sum(min_count=1)
    pay = (g.wages / g.emp).unstack("year").reindex(columns=YEARS)
    gr = 100 * np.log(pay).diff(axis=1)
    acc = gr[W1].mean(axis=1, skipna=False) - gr[W0].mean(axis=1, skipna=False)
    return acc.reindex(pd.MultiIndex.from_arrays([c.state, c.line])).to_numpy()


def wcorr(x, y, w):
    x, y, w = (np.asarray(a, float) for a in (x, y, w))
    k = np.isfinite(x) & np.isfinite(y) & np.isfinite(w)
    x, y, w = x[k], y[k], w[k] / w[k].sum()
    mx, my = w @ x, w @ y
    return float(w @ ((x - mx) * (y - my)) / np.sqrt(w @ (x - mx) ** 2 * w @ (y - my) ** 2))


def keep(r):
    return {k: r[k] for k in ("b", "se", "p0", "lo", "hi", "n", "partial_r2")}


def main(out: Path, contrib_csv: Path):
    out.mkdir(parents=True, exist_ok=True)
    res = dict(label=LABEL)
    c, cov, geo = R.final_setup()
    c = c[c[["D1", "B"]].notna().all(axis=1)].reset_index(drop=True)
    Wsec = R.sector_draws(R.SEED, c.sector.unique(), 9999)
    base = ["empshock"] + R.AI
    prim = R.Design(c, base)
    Vp = prim.V(Wsec)
    res["frozen_primary_reproduced"] = {nm: keep(R.wcr(prim, c.dg, c[col], Vp)) for nm, col in (("rps", "D1"), ("btos", "B"))}

    # 1. I-O exposure
    ex = io_exposure()
    t = pd.read_csv(contrib_csv)
    t = t[t.group == "matched"].set_index("line")
    t["io_exp"] = ex.reindex(t.index)
    users = ~t.ai_producer
    res["io"] = dict(
        exposure=ex.round(5).to_dict(),
        exposure_wmean_output=float(np.average(t.io_exp, weights=t.out_share)),
        corr_acc=dict(output_w=wcorr(t.io_exp, t.acc, t.out_share), job_w=wcorr(t.io_exp, t.acc, t.job_share),
                      unweighted=wcorr(t.io_exp, t.acc, np.ones(len(t))),
                      users_only_output_w=wcorr(t.io_exp[users], t.acc[users], t.out_share[users]),
                      users_only_job_w=wcorr(t.io_exp[users], t.acc[users], t.job_share[users])),
        corr_with_dose=dict(rps_job_w=wcorr(t.io_exp, t.rps, t.job_share), btos_job_w=wcorr(t.io_exp, t.btos, t.job_share)))
    c["io_exp"] = 100 * c.line.map(ex).astype(float)               # percentage points of inputs
    dio = R.Design(c, base + ["io_exp"])
    res["io"]["gradient_with_io_control"] = {nm: keep(R.wcr(dio, c.dg, c[col], Vp)) for nm, col in (("rps", "D1"), ("btos", "B"))}
    res["io"]["io_coef_alone"] = keep(R.wcr(prim, c.dg, c.io_exp, Vp))
    res["io"]["io_coef_with_rps"] = keep(R.wcr(R.Design(c, base + ["D1"]), c.dg, c.io_exp, Vp))
    (out / "checks.json").write_text(json.dumps(res, indent=1, default=float))

    # 2. composition (pay growth acceleration)
    c["pay_acc"] = cell_pay_acc(c)
    ok = c.pay_acc.notna().to_numpy()
    cp = c[ok].reset_index(drop=True)
    dp0 = R.Design(cp, base)
    Vq = dp0.V(Wsec)
    dpc = R.Design(cp, base + ["pay_acc"])
    res["composition"] = dict(
        cells=int(ok.sum()), cells_missing_pay=int((~ok).sum()),
        corr_cell_emp_w=wcorr(cp.pay_acc, cp.dg, cp.emp2019), corr_cell_unweighted=wcorr(cp.pay_acc, cp.dg, np.ones(len(cp))),
        pay_acc_wmean=float(np.average(cp.pay_acc, weights=cp.emp2019)),
        gradient_same_cells_no_control={nm: keep(R.wcr(dp0, cp.dg, cp[col], Vq)) for nm, col in (("rps", "D1"), ("btos", "B"))},
        gradient_with_pay_control={nm: keep(R.wcr(dpc, cp.dg, cp[col], Vq)) for nm, col in (("rps", "D1"), ("btos", "B"))},
        pay_coef={nm: keep(R.wcr(R.Design(cp, base + [col]), cp.dg, cp.pay_acc, Vq)) for nm, col in (("with_rps", "D1"), ("with_btos", "B"))})
    (out / "checks.json").write_text(json.dumps(res, indent=1, default=float))

    # 3. unweighted gradients (same design, every cell weight 1)
    cu = c.assign(emp2019=1.0)
    du = R.Design(cu, base)
    res["unweighted"] = {nm: keep(R.wcr(du, cu.dg, cu[col], Vp)) for nm, col in (("rps", "D1"), ("btos", "B"))}
    res["unweighted"]["users_only"] = {}
    us = cu[~cu.line.isin(list(L.AI_PRODUCING))].reset_index(drop=True)
    duu = R.Design(us, ["empshock"])
    res["unweighted"]["users_only"] = {nm: keep(R.wcr(duu, us.dg, us[col], duu.V(Wsec))) for nm, col in (("rps", "D1"), ("btos", "B"))}

    res["ict_capital"] = "pending: industry x asset-type (software, computers) stocks are not in the held BEA files"
    (out / "checks.json").write_text(json.dumps(res, indent=1, default=float))
    (out / "DONE").write_text(LABEL + "\n")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
