"""P18b, EXPLORATORY, NOT PRE-REGISTERED (after the look-1 results review; 8 Dec 2026).

Accounting corrections and checks requested by the two look-1 results reviews. Nothing here
changes any frozen output, gate or pass/fail; outputs go to a new directory only.

1. NAICS 2022 boundary audit of the information lines (46, 48, 49), a constant-definition
   (2017 NAICS) bridge for 2022-25, and the producer output/jobs split and contribution on
   stable combined information groups, with computer systems design (62) separately.
2. Producers' ICT capital-deepening removal with industry-specific Tornqvist ICT income shares
   from the BEA-BLS integrated industry-level production account (KLEMS, 1997-2024, released
   2026-04-27), beside the 0.05 economy-wide scenario.
3. (a) Bridge from the chained matched aggregate (+0.45) and the job-weighted mean (-0.40) to
   the fixed-weight industry table (+0.30 / -0.23). (b) Three-term decomposition of the
   aggregate acceleration: within-industry (job weights), level premia, reallocation.
4. Producer levels (output, jobs, hours) indexed to 2019, pre/post growth and acceleration.
5. Producer and nonproducer contributions in points on the same fixed weights.

Acceleration = 2023-25 mean minus 2014-19 mean of 100 x dln (points a year), as in the
industry-contribution table. Usage (cwd = worktree): PYTHONPATH=src python p18b_v2_accounting.py OUT
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import explore_industry_contributions as E  # noqa: E402
import p18b_ict_check as IC  # noqa: E402
from ailabor.analysis import p18b_load as L  # noqa: E402
from ailabor.analysis import p18b_sim as S  # noqa: E402
from ailabor.utils import io  # noqa: E402

LABEL = "exploratory, not pre-registered (v2 accounting, after the look-1 results review)"
W0, W1, YEARS = E.W0, E.W1, E.YEARS
KLEMS_DIR = Path("data/raw/p18b/klems")
KLEMS_FILE = "BEA-BLS-industry-level-production-account-1997-2024.xlsx"
PROD = [19, 46, 49, 62]
GROUPS = {"info_46_49": [46, 49], "info_46_48_49": [46, 48, 49], "info_all_51": [46, 47, 48, 49]}
# plan line -> KLEMS production-account code (2017 NAICS); 72 and 73 share 622HO
KL = {5: "113FF", 10: "22", 11: "23", 14: "321", 15: "327", 16: "331", 17: "332", 18: "333",
      19: "334", 20: "335", 21: "3361MV", 22: "3364OT", 23: "337", 24: "339", 26: "311FT",
      27: "313TT", 28: "315AL", 29: "322", 30: "323", 31: "324", 32: "325", 33: "326", 34: "42",
      35: "44RT", 37: "481", 38: "482", 39: "483", 40: "484", 41: "485", 42: "486", 43: "487OS",
      44: "493", 46: "511", 47: "512", 48: "513", 49: "514", 52: "521CI", 53: "523", 54: "524",
      55: "525", 58: "532RL", 61: "5411", 62: "5415", 63: "5412OP", 64: "55", 66: "561",
      67: "562", 69: "61", 71: "621", 72: "622HO", 73: "622HO", 74: "624", 77: "711AS",
      78: "713", 80: "721", 81: "722", 82: "81"}


def g100(s):
    return 100 * np.log(s.astype(float)).diff()


def win(g):
    g = pd.Series(g)
    w1 = [y for y in W1 if y in g.index and np.isfinite(g[y])]
    return dict(g1419=float(g[W0].mean()), g2325=float(g[w1].mean()), acc=float(g[w1].mean() - g[W0].mean()),
                post_years=w1)


def label(prod_acc, out_acc, lab_acc):        # rule fixed in the follow-up spec addendum
    if prod_acc > 0 and out_acc > 0 and out_acc >= 0.5 * prod_acc:
        return "output-led"
    if prod_acc > 0 and -lab_acc > 0.5 * prod_acc:
        return "jobs-led"
    return "mixed" if prod_acc > 0 else "no productivity acceleration"


# ------------------------------------------------------------------ data
def base_data():
    real, desc = E.bea_us("SAGDP9")
    nom, _ = E.bea_us("SAGDP2")
    q = E.qcew_us(io.paths()["interim"] / "p18b_explore" / "qcew_us_private_2013_2025.parquet")
    qa = q.copy()
    q = q[q.agglvl_code.isin(["14", "15", "16"])]
    allmap = {**{l: c for l, (_, c) in L.LINES.items()}, **{l: c for l, (_, c) in E.EXCLUDED.items()}}
    code_line = {c: l for l, cs in allmap.items() for c in cs}
    code_line.update({c: l for l, cs in L.QCEW_NAICS2022_CODES.items() for c in cs if c not in code_line})
    qi = q[q.industry_code.isin(code_line)].copy()
    qi["line"] = qi.industry_code.map(code_line)
    emp = qi.groupby(["line", "year"]).emp.sum(min_count=1).unstack("year").reindex(columns=YEARS)
    base = pd.read_csv(HERE / "explore_industry_contrib_2026-12-07" / "industry_contributions.csv").set_index("line")
    return real, nom, desc, emp, qa, base


def qcode(qa, code):
    x = qa[qa.industry_code == code].drop_duplicates("year").set_index("year").emp
    return x.reindex(YEARS)


# ------------------------------------------------------------------ 1. boundary audit
def boundary(qa, emp):
    codes = ["511", "5111", "5112", "513", "5131", "5132", "515", "516", "5161", "5162", "517", "512",
             "518", "519", "519130", "519190", "519290", "5415", "541511", "541512", "541513", "541519", "51"]
    tab = pd.DataFrame({c: qcode(qa, c) for c in codes}).T.loc[:, 2017:] / 1e3
    lines = emp.loc[[46, 47, 48, 49, 62], 2017:] / 1e3
    lines.index = [f"line {l}" for l in lines.index]
    for g, ls in GROUPS.items():
        lines.loc[g] = emp.loc[ls, 2017:].sum() / 1e3
    jump = (100 * np.log(lines[2022] / lines[2021])).rename("dln_2022")

    # Constant-definition (2017 NAICS) bridge for 2022-25. Census concordance: 2017 519130 (internet
    # publishing and broadcasting and web search portals) splits into 2022 5131x (internet publishers of
    # newspapers, periodicals, books, directories, other), 516210 (streaming, social networks, other media
    # networks) and 519290 (web search portals and all other information services). Software publishers
    # (511210 -> 513210), 518210 and 512 keep their content. The transfer into each 2022 code is its 2022
    # level minus its 2017-NAICS counterpart's 2021 level carried at that counterpart's own growth
    # (scenario "trend": 2015-19 mean; scenario "y2021": 2021 growth); 519130's piece in 519290 closes the
    # identity. The transferred pieces then grow like 5131 and 5162 (scenario "own") or like the receiving
    # 2017 line's 2022-definition jobs (scenario "flat", no composition effect).
    s = {c: qcode(qa, c) for c in ["5111", "5112", "515", "519130", "519", "5131", "5132", "516", "5162", "519290",
                                   "518", "517"]}
    out = {}
    for gs in ("trend", "y2021"):
        def gr(x):
            gg = np.log(x).diff()
            return float(gg[list(range(2015, 2020))].mean()) if gs == "trend" else float(gg[2021])
        T513 = s["5131"][2022] - s["5111"][2021] * np.exp(gr(s["5111"]))
        T513_soft = s["5132"][2022] - s["5112"][2021] * np.exp(gr(s["5112"]))   # should be ~0 (no transfer)
        T516 = s["516"][2022] - s["515"][2021] * np.exp(gr(s["515"]))
        rest519 = s["519"] - s["519130"]
        T519 = s["519"][2022] - rest519[2021] * np.exp(gr(rest519))
        implied_519130_2022 = T513 + T516 + T519
        for ps in ("own", "flat"):
            e2017 = emp.loc[[46, 48, 49]].copy().astype(float)
            for y in range(2022, 2026):
                if ps == "own":
                    t513 = T513 * s["5131"][y] / s["5131"][2022]
                    t516 = T516 * s["5162"][y] / s["5162"][2022]
                else:
                    t513 = T513 * emp.loc[49, y] / emp.loc[49, 2022]
                    t516 = T516 * emp.loc[49, y] / emp.loc[49, 2022]
                e2017.loc[46, y] -= t513
                e2017.loc[48, y] -= t516
                e2017.loc[49, y] += t513 + t516
            r = {}
            for l in (46, 48, 49):
                gq, gb = g100(emp.loc[l]), g100(e2017.loc[l])
                r[int(l)] = dict(loader_dln2022=float(gq[2022]), bridge_dln2022=float(gb[2022]),
                                 loader_jobs=win(gq), bridge_jobs=win(gb),
                                 loader_annual={int(y): float(gq[y]) for y in range(2022, 2026)},
                                 bridge_annual={int(y): float(gb[y]) for y in range(2022, 2026)})
            out[f"{gs}_{ps}"] = dict(T513_k=T513 / 1e3, T516_k=T516 / 1e3, T519290_k=T519 / 1e3,
                                     check_software_transfer_k=T513_soft / 1e3,
                                     implied_519130_2022_k=implied_519130_2022 / 1e3,
                                     s519130_2021_k=s["519130"][2021] / 1e3,
                                     s519130_2021_x_trend_k=s["519130"][2021] * np.exp(gr(s["519130"])) / 1e3,
                                     lines=r, emp2017def=e2017)
    return tab, lines, jump, out


# ------------------------------------------------------------------ group accounting
def tq_growth(real, nom, ls):
    """100 x Tornqvist growth of real VA over lines ls, nominal-share weights (BEA SAGDP)."""
    dl = np.log(real.loc[ls, YEARS]).diff(axis=1)
    sh = nom.loc[ls, YEARS] / nom.loc[ls, YEARS].sum()
    return 100 * ((sh + sh.shift(1, axis=1)) / 2 * dl).sum().where(lambda x: x.index > YEARS[0])


def split(real, nom, emp, ls, empser=None):
    gY = tq_growth(real, nom, ls) if len(ls) > 1 else g100(real.loc[ls[0], YEARS])
    E_ = empser if empser is not None else emp.loc[ls, YEARS].sum()
    gE = g100(E_)
    o, j, p = win(gY), win(gE), win(gY - gE)
    return dict(prod=p, output=o, jobs=j, label=label(p["acc"], o["acc"], j["acc"]),
                jobs_annual={int(y): float(gE[y]) for y in range(2022, 2026)}, gY=gY, gE=gE)


def contributions(base, acc_override: dict, prodset: list, drop_lines=()):
    """Fixed 2019 nominal-output weights over the 57 matched lines (groups replace their members)."""
    t = base[base.group == "matched"].copy()
    rows = []
    used = set()
    for key, (members, a) in acc_override.items():
        rows.append(dict(unit=key, out=t.loc[members, "nom2019"].sum(), job=t.loc[members, "emp2019"].sum(),
                         acc=a, producer=key in prodset))
        used |= set(members)
    for l in t.index:
        if l in used or l in drop_lines:
            continue
        rows.append(dict(unit=str(l), out=t.loc[l, "nom2019"], job=t.loc[l, "emp2019"], acc=t.loc[l, "acc"],
                         producer=str(l) in prodset))
    d = pd.DataFrame(rows)
    d["w"] = d.out / d.out.sum()
    d["s"] = d.job / d.job.sum()
    P = d.producer
    tot = float((d.w * d.acc).sum())
    pc = float((d.w * d.acc)[P].sum())
    return dict(total=tot, producer_contrib=pc, nonproducer_contrib=tot - pc,
                producer_out_share=float(d.w[P].sum()), producer_job_share=float(d.s[P].sum()),
                nonproducer_only_mean=float((d.w * d.acc)[~P].sum() / d.w[~P].sum()),
                job_weighted_total=float((d.s * d.acc).sum()),
                producer_contrib_job_w=float((d.s * d.acc)[P].sum()),
                producer_acc_output_w=float((d.w * d.acc)[P].sum() / d.w[P].sum()))


# ------------------------------------------------------------------ 2. KLEMS ICT shares
def klems():
    wb = openpyxl.load_workbook(KLEMS_DIR / KLEMS_FILE, read_only=True)
    codes = {}
    for r in wb["NAICS codes"].iter_rows(values_only=True):
        if r[0] and r[1] is not None and r[0] != "Descriptions":
            codes[str(r[0]).strip()] = str(r[1]).strip()
    # data sheets use the longer 2017 BEA names for these two
    codes["Publishing industries, except internet (includes software)"] = "511"
    codes["Data processing, internet publishing, and other information services"] = "514"

    def sheet(name):
        rows = list(wb[name].iter_rows(values_only=True))
        hdr = rows[1]
        yrs = [int(y) for y in hdr[1:] if y]
        d = {}
        for r in rows[2:]:
            if r[0] and str(r[0]).strip() in codes:
                d[codes[str(r[0]).strip()]] = pd.to_numeric(pd.Series(r[1:1 + len(yrs)], index=yrs), errors="coerce")
        return pd.DataFrame(d).T
    out = {k: sheet(v) for k, v in dict(it="Capital_IT Compensation", sw="Capital_Software Compensation",
                                         va="Value Added", qit="Capital_IT_Quantity", qsw="Capital_Software_Quantity",
                                         qva="VA_Quantity", hrs="Labor Hours_Quantity",
                                         labc="Labor_NoCol Compensation", labc2="Labor_Col Compensation").items()}
    assert set(KL.values()) <= set(out["va"].index), set(KL.values()) - set(out["va"].index)
    return out


def ict_deepening_annual(emp):
    """Per-year 100 x dln real ICT stock (BEA fixed assets, Tornqvist) minus 100 x dln QCEW jobs."""
    nomK, realK = IC.load("detailnonres_stk1.xlsx"), IC.load("detailnonres_stk2.xlsx")
    res = {}
    for l, cs in IC.XWALK.items():
        idx = [(c, a) for c in cs for a in IC.ICT]
        gK = IC.tornqvist(nomK.loc[idx], realK.loc[idx]).reindex(YEARS)
        gK[YEARS[0]] = np.nan
        res[l] = gK - g100(emp.loc[l, YEARS])
    return pd.DataFrame(res).T, nomK, realK


def ict_block(K, emp, base, real, nom):
    share = ((K["it"] + K["sw"]) / K["va"])          # ICT capital income share of value added, by KLEMS industry
    sh_line = pd.DataFrame({l: share.loc[c] for l, c in KL.items()}).T.reindex(columns=range(1997, 2026))
    sh_line[2025] = sh_line[2024]                    # KLEMS ends 2024; 2025 carries 2024
    tq = (sh_line + sh_line.shift(1, axis=1)) / 2    # Tornqvist (two-year average) share
    deep, nomK, realK = ict_deepening_annual(emp)
    t = base[base.group == "matched"].copy()
    rows = []
    for l in t.index:
        d = deep.loc[l]
        contrib_tq = tq.loc[l, YEARS] * d               # per-year s_bar x ICT deepening
        r = dict(line=int(l), industry=t.industry[l], ai_producer=bool(t.ai_producer[l]),
                 share_2014_19=float(sh_line.loc[l, W0].mean()), share_2023_24=float(sh_line.loc[l, [2023, 2024]].mean()),
                 ict_deep_acc=win(d)["acc"], acc=float(t.acc[l]),
                 removal_tq=win(contrib_tq)["acc"], removal_005=0.05 * win(d)["acc"])
        r["acc_adj_tq"] = r["acc"] - r["removal_tq"]
        r["acc_adj_005"] = r["acc"] - r["removal_005"]
        rows.append(r)
    it = pd.DataFrame(rows).set_index("line")

    # Variant on KLEMS's own measures (consistent output concept): KLEMS real VA per KLEMS hour, ICT capital
    # services (IT + software, Tornqvist with compensation shares) per hour, 2023-24 post window.
    def kl_series(code):
        gva, gh = g100(K["qva"].loc[code]), g100(K["hrs"].loc[code])
        w_it = K["it"].loc[code] / (K["it"].loc[code] + K["sw"].loc[code])
        wb_ = (w_it + w_it.shift(1)) / 2
        gk = wb_ * g100(K["qit"].loc[code]) + (1 - wb_) * g100(K["qsw"].loc[code])
        s = share.loc[code]
        sb = (s + s.shift(1)) / 2
        return gva - gh, gk - gh, sb * (gk - gh)
    kv = {}
    for l in PROD:
        lp, kd, rem = kl_series(KL[l])
        kv[l] = dict(lp_acc=win(lp.reindex(YEARS))["acc"], ict_deep_acc=win(kd.reindex(YEARS))["acc"],
                     removal_tq=win(rem.reindex(YEARS))["acc"], post_years=[2023, 2024])
        kv[l]["lp_adj"] = kv[l]["lp_acc"] - kv[l]["removal_tq"]
    return it, sh_line, kv


# ------------------------------------------------------------------ 3. bridges
def bridges(real, nom, emp, base, cells):
    t = base[base.group == "matched"]
    ls = list(t.index)
    gY = pd.DataFrame({l: g100(real.loc[l, YEARS]) for l in ls}).T
    gE = pd.DataFrame({l: g100(emp.loc[l, YEARS]) for l in ls}).T
    g = gY - gE
    sh = nom.loc[ls, YEARS] / nom.loc[ls, YEARS].sum()
    wbar = (sh + sh.shift(1, axis=1)) / 2
    esh = emp.loc[ls, YEARS] / emp.loc[ls, YEARS].sum()
    ebar = (esh + esh.shift(1, axis=1)) / 2
    gEtot = g100(emp.loc[ls, YEARS].sum())
    agg = (wbar * gY).sum() - gEtot                       # chained per-worker aggregate (+0.45)
    w19 = sh[2019]
    s19 = emp.loc[ls, 2019] / emp.loc[ls, 2019].sum()
    within_tv = (wbar * g).sum()
    within_fixed = g.mul(w19, axis=0).sum()               # fixed nominal 2019 weights (+0.30)
    J = g.mul(s19, axis=0).sum()                          # fixed 2019 job weights (-0.23)
    drift = within_tv - within_fixed                      # time-varying vs fixed output weights
    denison = (wbar * gE).sum() - (ebar * gE).sum()       # jobs moving toward high-VA-per-job lines
    resid = agg - within_tv - denison                     # (ebar.gE vs total-jobs log growth), ~0
    for y in YEARS[1:]:
        pass
    terms = dict(aggregate=agg, within_job_weighted=J, level_premia=within_fixed - J, weight_drift=drift,
                 reallocation_denison=denison, log_residual=resid)
    T = {k: win(v.where(v.index > YEARS[0]))["acc"] for k, v in terms.items()}
    T["check_sum"] = T["within_job_weighted"] + T["level_premia"] + T["weight_drift"] + T["reallocation_denison"] + T["log_residual"]
    T["within_output_fixed"] = T["within_job_weighted"] + T["level_premia"]
    # per-term producer split (fixed weights)
    pr = t.ai_producer.astype(bool)
    acc_line = pd.Series({l: win(g.loc[l])["acc"] for l in ls})
    T["level_premia_producers"] = float(((w19 - s19) * acc_line)[pr.values].sum())
    T["level_premia_nonproducers"] = float(((w19 - s19) * acc_line)[~pr.values].sum())
    T["within_job_producers"] = float((s19 * acc_line)[pr.values].sum())
    # cell weights: matched-cell 2019 employment per line (look-1 rerun sample) applied to national lines
    ce = cells.groupby("line").emp2019.sum().reindex(ls).fillna(0)
    sc = ce / ce.sum()
    T["job_weighted_cell_weights"] = float((sc * acc_line).sum())
    T["cell_weights_lines_missing"] = [int(l) for l in ls if ce[l] == 0]
    T["cells_emp_weighted"] = float(np.average(cells.dg, weights=cells.emp2019)) if "dg" in cells else None
    # largest weight differences (cell vs national job weights) x acceleration
    dd = ((sc - s19) * acc_line).sort_values()
    T["cell_vs_national_top"] = {int(k): float(v) for k, v in pd.concat([dd.head(4), dd.tail(3)]).items()}
    return T


# ------------------------------------------------------------------ 4. levels
def levels(real, nom, emp, K):
    yrs = list(range(2019, 2026))
    out = {}
    units = {**{str(l): [l] for l in PROD + [48]}, **GROUPS, "four_producers_lines": PROD,
             "producers_19_info3_62": [19, 46, 48, 49, 62]}
    for name, ls in units.items():
        gY = tq_growth(real, nom, ls) if len(ls) > 1 else g100(real.loc[ls[0], YEARS])
        Y = np.exp(gY.fillna(0).cumsum() / 100)
        Ej = emp.loc[ls, YEARS].sum()
        # KLEMS hours: Tornqvist over the lines' KLEMS industries with labor-compensation weights
        codes = sorted({KL[l] for l in ls})
        lab = (K["labc"] + K["labc2"]).loc[codes]
        ws = lab / lab.sum()
        wb_ = (ws + ws.shift(1, axis=1)) / 2
        gh = (wb_ * pd.DataFrame({c: g100(K["hrs"].loc[c]) for c in codes}).T).sum(min_count=1)
        gh = gh.reindex(YEARS)
        gh[YEARS[0]] = np.nan
        H = np.exp(gh.fillna(0).cumsum() / 100)
        r = dict(lines=ls)
        for k, lev, gg in (("output", Y, gY), ("jobs", Ej, g100(Ej)), ("hours", H, gh)):
            idx = (100 * lev / lev[2019]).reindex(yrs)
            if k == "hours":
                idx[2025] = np.nan
            r[k] = dict(index2019={int(y): (float(idx[y]) if np.isfinite(idx[y]) else None) for y in yrs}, **win(gg))
        r["jobs_level_k"] = {int(y): float(Ej[y] / 1e3) for y in yrs}
        r["jobs_peak_year"] = int(Ej[yrs].idxmax())
        r["prod_per_job_acc"] = r["output"]["acc"] - r["jobs"]["acc"]
        r["label_jobs"] = label(r["prod_per_job_acc"], r["output"]["acc"], r["jobs"]["acc"])
        out[name] = r
    return out


# ------------------------------------------------------------------ main
def main(out: Path, pilot: bool = False):
    out.mkdir(parents=True, exist_ok=True)
    real, nom, desc, emp, qa, base = base_data()
    R = dict(label=LABEL)

    tab, lines, jump, br = boundary(qa, emp)
    tab.round(1).to_csv(out / "qcew_info_codes_k.csv")
    lines.round(1).to_csv(out / "info_lines_k.csv")
    for k, v in br.items():
        v.pop("emp2017def").round(0).to_csv(out / f"bridge_emp_2017def_{k}.csv")
    R["boundary"] = dict(dln_2022=jump.round(2).to_dict(), bridge=br)

    # group splits and contributions
    sp = {str(l): split(real, nom, emp, [l]) for l in PROD + [48, 47]}
    sp.update({g: split(real, nom, emp, ls) for g, ls in GROUPS.items()})
    # bridged (2017-definition) jobs for line 49 and 46 as a check on the single lines
    R["splits"] = {k: {kk: vv for kk, vv in v.items() if kk not in ("gY", "gE")} for k, v in sp.items()}
    acc = {k: v["prod"]["acc"] for k, v in sp.items()}
    C = {}
    C["four_lines"] = contributions(base, {}, ["19", "46", "49", "62"])
    C["19+G(46,49)+62"] = contributions(base, {"G1": ([46, 49], acc["info_46_49"])}, ["19", "G1", "62"])
    C["19+G(46,48,49)+62"] = contributions(base, {"G2": ([46, 48, 49], acc["info_46_48_49"])}, ["19", "G2", "62"])
    C["19+G(46..49)+62"] = contributions(base, {"G3": ([46, 47, 48, 49], acc["info_all_51"])}, ["19", "G3", "62"])
    C["G(46,48,49)+62 (no 19)"] = contributions(base, {"G2": ([46, 48, 49], acc["info_46_48_49"])}, ["G2", "62"])
    R["contributions"] = C

    # ICT
    K = klems()
    it, sh_line, kv = ict_block(K, emp, base, real, nom)
    it.round(4).to_csv(out / "ict_industry_shares.csv")
    sh_line.loc[:, 2010:2025].round(4).to_csv(out / "klems_ict_share_by_line.csv")
    t = base[base.group == "matched"]
    w = t.nom2019 / t.nom2019.sum()
    pr = t.ai_producer.astype(bool)
    ict = {}
    for k in ("acc", "acc_adj_005", "acc_adj_tq"):
        tot = float((w * it[k]).sum())
        pc = float((w * it[k])[pr].sum())
        ict[k] = dict(total=tot, producer_contrib=pc, nonproducer_contrib=tot - pc,
                      producer_acc_output_w=float((w * it[k])[pr].sum() / w[pr].sum()),
                      nonproducer_only_mean=float((w * it[k])[~pr].sum() / w[~pr].sum()))
    ict["producers"] = it.loc[PROD].to_dict(orient="index")
    # combined group G2 with industry shares (VA-weighted removal of members)
    wg = t.loc[[46, 48, 49], "nom2019"] / t.loc[[46, 48, 49], "nom2019"].sum()
    ict["G2_removal_tq_vaweighted"] = float((wg * it.loc[[46, 48, 49], "removal_tq"]).sum())
    ict["G2_acc"] = acc["info_46_48_49"]
    ict["klems_own_measures"] = kv
    ict["share_of_producer_acc_removed"] = dict(
        s005=1 - ict["acc_adj_005"]["producer_acc_output_w"] / ict["acc"]["producer_acc_output_w"],
        tq=1 - ict["acc_adj_tq"]["producer_acc_output_w"] / ict["acc"]["producer_acc_output_w"])
    ict["source"] = {f: hashlib.sha256((KLEMS_DIR / f).read_bytes()).hexdigest()
                     for f in sorted(p.name for p in KLEMS_DIR.glob("*.xlsx"))}
    R["ict"] = ict

    # bridges
    if pilot:
        cells = pd.DataFrame(dict(line=list(t.index), emp2019=t.emp2019.values))
    else:
        S.STAFFING["mode"] = "state"
        cells, _ = L.cells(first_year=2009, last_year=2025, mask_last=2025)
        if "dg" not in cells:
            cells = cells.copy()
            cells["dg"] = (cells[[f"lp{y}" for y in W1]].values - cells[[f"lp{y - 1}" for y in W1]].values).mean(1) \
                - (cells[[f"lp{y}" for y in W0]].values - cells[[f"lp{y - 1}" for y in W0]].values).mean(1)
    R["bridges"] = bridges(real, nom, emp, base, cells)
    R["levels"] = levels(real, nom, emp, K)
    (out / "results.json").write_text(json.dumps(R, indent=1, default=lambda o: float(o) if np.isscalar(o) else str(o)))
    (out / "DONE").write_text(LABEL + "\n")
    print("ok")


if __name__ == "__main__":
    main(Path(sys.argv[1]), "--pilot" in sys.argv)
