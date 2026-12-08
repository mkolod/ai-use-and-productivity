"""P18b national industry event study (exploratory, not pre-registered; spec v1 of 2026-12-07,
committed before estimation in analysis/event_study_2026-12-07/p18b_event_study_spec_v1.md).

y_it = a_i + l_t + sum_{k != ref} b_k E_i 1[t=k] + e_it on BLS 4-digit detailed industries,
2015-2025, WLS with 2019 employment weights; wild cluster bootstrap (Webb, B = 9,999).

Usage: p18b_event_study.py --out DIR [--pilot]   (--pilot replaces outcomes with noise, B = 199)
"""
from __future__ import annotations

import argparse
import io as _io
import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.analysis import p18b_load as L
from ailabor.build import exposure as EXP

LABEL = "exploratory, not pre-registered (decided after look-1 outcomes were seen)"
SEED = 20261207
B = 9999
Y0, Y1, REF = 2015, 2025, 2022
HEAD = (2023, 2024, 2025)
RAW_MAIN = Path("/home/marek/ai-labor-program/data/raw")
ELO = RAW_MAIN / "eloundou_gpts/2026-10-24/occ_level.csv"
DN = RAW_MAIN / "dingel_neiman/2026-11-05/occupations_workathome.csv"
AI_PREFIX = ("334", "511", "518", "5415")
WEBB = np.array([-np.sqrt(1.5), -1.0, -np.sqrt(0.5), np.sqrt(0.5), 1.0, np.sqrt(1.5)])


# ---------------------------------------------------------------- data
def bls_panel() -> tuple[pd.DataFrame, dict]:
    d = L.bls_industry(measures=["Real sectoral output", "Hours worked", "Employment"])
    d = d[d.year.between(Y0, Y1)]
    d = d[((d.measure != "Employment") & (d.units == "Index (2017=100)"))
          | ((d.measure == "Employment") & (d.units == "Thousands of jobs"))]
    info = {}
    for dg in ("3-Digit", "4-Digit", "5-Digit", "6-Digit"):
        x = d[d.digit == dg]
        c = x.pivot_table(index="naics", columns=["measure", "year"], values="value", aggfunc="first")
        ok = c.index[c.notna().all(axis=1) & (c.shape[1] == 3 * (Y1 - Y0 + 1))]
        e = x[(x.measure == "Employment") & (x.year == 2019)].set_index("naics").value
        info[dg] = dict(n=int(len(c)), complete=int(len(ok)), emp_share=float(e[ok].sum() / e.sum()))
    depth = [dg for dg in ("6-Digit", "5-Digit", "4-Digit", "3-Digit") if info[dg]["emp_share"] >= 0.95][0]
    x = d[d.digit == depth]
    w = x.pivot_table(index=["naics", "year"], columns="measure", values="value", aggfunc="first")
    w = w.dropna()
    cnt = w.groupby(level=0).size()
    keep = cnt.index[cnt == Y1 - Y0 + 1]
    w = w.loc[keep].reset_index()
    names = x.drop_duplicates("naics").set_index("naics").industry
    w["industry"] = w.naics.map(names)
    w["ln_out"] = np.log(w["Real sectoral output"])
    w["ln_hrs"] = np.log(w["Hours worked"])
    w["y"] = w.ln_out - w.ln_hrs
    emp19 = w[w.year == 2019].set_index("naics")["Employment"]
    w["w"] = w.naics.map(emp19)
    return w, dict(depth=depth, coverage=info)


def oews_4d() -> pd.DataFrame:
    z = zipfile.ZipFile(sorted((L.RAW / "p4_oews_2019_ind").glob("*/oesm19in4.zip"))[-1])
    d = pd.read_excel(_io.BytesIO(z.read("oesm19in4/nat4d_M2019_dl.xlsx")))
    d["naics"] = d.naics.astype(str)
    d["emp"] = pd.to_numeric(d.tot_emp, errors="coerce")
    return d


def staffing_map(d: pd.DataFrame, codes: list[str]) -> dict[str, str]:
    """BLS 4-digit code -> OEWS industry code: own row, else the published aggregate that contains it
    (a listed 4-digit group, or the 3-digit row the 4-digit file publishes in place of detail)."""
    tot = d[d.o_group == "total"].drop_duplicates("naics")
    own = {c[:4]: c for c in tot.naics if c.endswith("00")}
    agg = {}
    for c, t in zip(tot.naics, tot.naics_title):
        if not c.endswith("00"):
            for m in re.findall(r"\b(\d{4})\b", t):
                agg[m] = c
    three = {c[:3]: c for c in tot.naics if c.endswith("000")}  # 3-digit rows standing in for 4-digit detail
    pick = {i: own.get(i) or agg.get(i) or three.get(i[:3]) for i in codes}
    return {i: c for i, c in pick.items() if c}


def exposure(d: pd.DataFrame, smap: dict, level: str, score: pd.Series) -> pd.DataFrame:
    """E_i = sum_o w_io e_o, shares renormalized over scored occupations; covered share kept."""
    rows = []
    for i, oc in smap.items():
        x = d[d.naics == oc]
        tot = x[x.o_group == "total"].emp.iloc[0]
        o = x[x.o_group == level].dropna(subset=["emp"])
        key = o.occ_code.str[:2] if level == "major" else o.occ_code
        s = key.map(score)
        m = s.notna()
        rows.append((i, float((o.emp[m] * s[m]).sum() / o.emp[m].sum()), float(o.emp[m].sum() / tot)))
    return pd.DataFrame(rows, columns=["naics", "E", "covered"]).set_index("naics")


def wquant(x, w, p):
    o = np.argsort(x)
    cw = np.cumsum(w[o]) / w.sum()
    return x[o][np.searchsorted(cw, p)]


def wiqr(x, w):
    return float(wquant(x, w, 0.75) - wquant(x, w, 0.25))


# ---------------------------------------------------------------- estimation
class ES:
    """Balanced panel, weights constant within industry: weighted two-way demeaning is exact."""

    def __init__(self, df, ycol, xcols, wcol, ref, rng_seed=SEED):
        self.df = df.sort_values(["naics", "year"]).reset_index(drop=True)
        self.years = sorted(self.df.year.unique())
        self.G = self.df.naics.nunique()
        self.T = len(self.years)
        assert len(self.df) == self.G * self.T
        self.wi = self.df.groupby("naics", sort=True)[wcol].first().to_numpy()
        self.xcols = xcols
        self.X = np.stack([self._dm(self.df[c].to_numpy()) for c in xcols], axis=-1)  # G,T,K
        self.y = self._dm(self.df[ycol].to_numpy())
        Xf = self.X.reshape(-1, len(xcols))
        wv = np.repeat(self.wi, self.T)
        self.XtWX_inv = np.linalg.inv(Xf.T @ (Xf * wv[:, None]))
        self.A = (self.XtWX_inv @ (Xf * wv[:, None]).T).reshape(len(xcols), self.G, self.T)
        self.b = np.einsum("kgt,gt->k", self.A, self.y)
        self.u = self.y - self.X @ self.b
        N, K = self.G * self.T, self.G + self.T - 1 + len(xcols)
        self.c = self.G / (self.G - 1) * (N - 1) / (N - K)

    def _dm(self, v):
        m = v.reshape(*v.shape[:-1], self.G, self.T) if v.shape[-2:] != (self.G, self.T) else v
        wn = self.wi / self.wi.sum()
        rm = m.mean(axis=-1, keepdims=True)
        cm = np.einsum("g,...gt->...t", wn, m)[..., None, :]
        return m - rm - cm + np.einsum("g,...gk->...k", wn, rm)[..., None]

    def _se(self, u, Rs):
        """CRV1 SEs of the linear combos Rs (q,K) for residuals u (..., G, T)."""
        s = np.einsum("kgt,...gt->...gk", self.A, u)           # per-cluster influence
        v = np.einsum("qk,...gk->...gq", Rs, s)
        return np.sqrt(self.c * (v ** 2).sum(axis=-2))

    def boot(self, Rs, nb=B, seed=SEED, chunk=500):
        rng = np.random.default_rng(seed)
        est, se = Rs @ self.b, self._se(self.u, Rs)
        ts = []
        for s0 in range(0, nb, chunk):
            n = min(chunk, nb - s0)
            v = WEBB[rng.integers(0, 6, size=(n, self.G))]
            e = v[:, :, None] * self.u[None]
            e = self._dm(e)                                         # FE-transform
            db = np.einsum("kgt,ngt->nk", self.A, e)
            ub = e - np.einsum("gtk,nk->ngt", self.X, db)
            ts.append((db @ Rs.T) / self._se(ub, Rs))
        return est, se, np.concatenate(ts)


def pct(b):
    return 100 * (np.exp(b) - 1)


def event_xcols(df, E, years, ref, extra=None):
    cols = []
    for k in years:
        if k == ref:
            continue
        df[f"E_{k}"] = df[E] * (df.year == k)
        cols.append(f"E_{k}")
    for z in extra or []:
        for k in years:
            if k != ref:
                df[f"{z}_{k}"] = df[z] * (df.year == k)
                cols.append(f"{z}_{k}")
    return cols


def run_spec(df, E, ycol="y", wcol="w", ref=REF, extra=None, nb=B, simultaneous=True):
    df = df.copy()
    years = sorted(df.year.unique())
    cols = event_xcols(df, E, years, ref, extra)
    m = ES(df, ycol, cols, wcol, ref)
    ek = [k for k in years if k != ref]
    K = len(cols)
    R = np.zeros((len(ek) + 1, K))
    for j in range(len(ek)):
        R[j, j] = 1
    for k in HEAD:
        R[-1, ek.index(k)] = 1 / len(HEAD)
    est, se, t = m.boot(R, nb=nb)
    out = dict(n_ind=m.G, years=[int(y) for y in years], ref=ref, coefs={})
    for j, k in enumerate(ek + ["head"]):
        q90, q95 = np.quantile(np.abs(t[:, j]), [0.90, 0.95])
        out["coefs"][str(k)] = dict(b=float(est[j]), se=float(se[j]), pct=float(pct(est[j])),
                                    ci90=[float(pct(est[j] - q90 * se[j])), float(pct(est[j] + q90 * se[j]))],
                                    ci95=[float(pct(est[j] - q95 * se[j])), float(pct(est[j] + q95 * se[j]))])
    if simultaneous:
        ta = np.abs(t[:, :len(ek)])
        s90, s95 = np.quantile(ta.max(axis=1), [0.90, 0.95])
        for j, k in enumerate(ek):
            c = out["coefs"][str(k)]
            c["band90"] = [float(pct(est[j] - s90 * se[j])), float(pct(est[j] + s90 * se[j]))]
            c["band95"] = [float(pct(est[j] - s95 * se[j])), float(pct(est[j] + s95 * se[j]))]
        pre = [j for j, k in enumerate(ek) if k < ref]
        tpre = np.max(np.abs(est[pre] / se[pre]))
        out["pretrend"] = dict(sup_t=float(tpre), p=float((ta[:, pre].max(axis=1) >= tpre).mean()),
                               crit90=float(np.quantile(ta[:, pre].max(axis=1), 0.90)))
        out["crit_sim"] = dict(c90=float(s90), c95=float(s95))
    out["_b"] = m.b[:len(ek)]
    return out


def head_point(df, E, ycol="y", wcol="w", ref=REF):
    df = df.copy()
    years = sorted(df.year.unique())
    cols = event_xcols(df, E, years, ref)
    m = ES(df, ycol, cols, wcol, ref)
    ek = [k for k in years if k != ref]
    return float(np.mean([m.b[ek.index(k)] for k in HEAD]))


# ---------------------------------------------------------------- main
def main(out: Path, pilot: bool):
    out.mkdir(parents=True, exist_ok=True)
    nb = 199 if pilot else B
    panel, meta = bls_panel()
    codes = sorted(panel.naics.unique())
    d = oews_4d()
    smap = staffing_map(d, codes)
    h = L.rps_dose_occ(L.RPS_WAVES_2025).h
    elo = EXP.eloundou_soc(pd.read_csv(ELO)).set_index("soc").eloundou_human_beta
    expo = {"rps": exposure(d, smap, "major", h), "eloundou": exposure(d, smap, "detailed", elo)}
    tw_held = DN.exists()
    if tw_held:
        dn = pd.read_csv(DN)
        tw = dn.assign(soc=dn.onetsoccode.str[:7]).groupby("soc").teleworkable.mean()
        expo["telework"] = exposure(d, smap, "detailed", tw)
    dropped = [c for c in codes if c not in smap]
    panel = panel[panel.naics.isin(smap)].copy()
    w19 = panel[panel.year == 2019].set_index("naics").w
    scale = {}
    for k, e in expo.items():
        e = e.reindex(w19.index)
        scale[k] = wiqr(e.E.to_numpy(), w19.to_numpy())
        panel[f"E_{k}"] = panel.naics.map(e.E / scale[k])
    if pilot:
        rng = np.random.default_rng(1)
        a = rng.normal(size=panel.naics.nunique())
        panel["y"] = panel.naics.map(dict(zip(sorted(panel.naics.unique()), a))) + rng.normal(0, .05, len(panel))
        panel["ln_hrs"] = rng.normal(0, .05, len(panel))
        panel["ln_out"] = panel.y + panel.ln_hrs
    panel["one"] = 1.0
    res = dict(label=LABEL, spec="p18b_event_study_spec_v1.md", pilot=pilot, B=nb, seed=SEED,
               sample=dict(depth=meta["depth"], coverage=meta["coverage"],
                           n_industries=int(panel.naics.nunique()), dropped_no_oews=dropped,
                           shared_oews_aggregate={i: smap[i] for i in smap if smap[i][:4] != i}),
               exposure={k: dict(iqr_raw=scale[k],
                                 covered_wmean=float(np.average(expo[k].reindex(w19.index).covered, weights=w19)),
                                 corr_rps_eloundou=None) for k in expo},
               results={})
    ex1 = panel.groupby("naics")[["E_rps", "E_eloundou"]].first()
    res["exposure"]["rps"]["corr_rps_eloundou"] = float(np.corrcoef(ex1.E_rps, ex1.E_eloundou)[0, 1])
    ai = panel.naics.str.startswith(AI_PREFIX)
    res["sample"]["ai_producers_dropped"] = sorted(panel[ai].naics.unique().tolist())
    for ex in ("rps", "eloundou"):
        E = f"E_{ex}"
        r = {}
        r["main_wls"] = run_spec(panel, E, nb=nb)
        r["main_equal"] = run_spec(panel, E, wcol="one", nb=nb)
        r["out_wls"] = run_spec(panel, E, ycol="ln_out", nb=nb, simultaneous=False)
        r["hrs_wls"] = run_spec(panel, E, ycol="ln_hrs", nb=nb, simultaneous=False)
        diff = r["out_wls"]["_b"] - r["hrs_wls"]["_b"] - r["main_wls"]["_b"]
        r["identity_max_abs_diff"] = float(np.abs(diff).max())
        r["excl_ai"] = run_spec(panel[~ai], E, nb=nb, simultaneous=False)
        if tw_held:
            r["telework"] = run_spec(panel, E, extra=["E_telework"], nb=nb, simultaneous=False)
        r["ref2021"] = run_spec(panel[panel.year != 2022], E, ref=2021, nb=nb, simultaneous=False)
        loo = {i: head_point(panel[panel.naics != i], E) for i in sorted(panel.naics.unique())}
        lo, hi = min(loo, key=loo.get), max(loo, key=loo.get)
        r["loo"] = dict(min=float(pct(loo[lo])), min_drop=lo, max=float(pct(loo[hi])), max_drop=hi)
        for v in r.values():
            if isinstance(v, dict):
                v.pop("_b", None)
        res["results"][ex] = r
    res["telework_held"] = tw_held
    (out / "results.json").write_text(json.dumps(res, indent=1))
    write_tables(res, panel, out)
    figures(res, out)


def fmt(c, key="ci90"):
    return f"{c['pct']:+.2f} [{c[key][0]:+.2f}, {c[key][1]:+.2f}]"


def write_tables(res, panel, out):
    L_ = [f"# P18b national industry event study ({res['label']})", "",
          f"Spec: {res['spec']} (committed before estimation). BLS {res['sample']['depth']} industries, "
          f"N = {res['sample']['n_industries']}, {Y0}–{Y1}, reference {REF}. Wild cluster bootstrap by industry, "
          f"Webb weights, B = {res['B']:,}. Entries: 100(exp β − 1)% per weighted-IQR exposure contrast "
          "[pointwise 90% interval]; simultaneous 90% band in the last column of table 1.", ""]
    if res["pilot"]:
        L_.insert(1, "**PILOT ON SIMULATED NOISE — NOT RESULTS**")
    L_ += ["## Sample and exposure", ""]
    L_ += [f"- Dropped for no OEWS staffing match: {', '.join(res['sample']['dropped_no_oews']) or 'none'}",
           f"- Industries sharing an OEWS aggregate's staffing: {len(res['sample']['shared_oews_aggregate'])}",
           f"- AI-producer industries (companion drop): {', '.join(res['sample']['ai_producers_dropped'])}",
           f"- Correlation of RPS and Eloundou exposure across industries: {res['exposure']['rps']['corr_rps_eloundou']:.2f}"]
    for k, e in res["exposure"].items():
        L_.append(f"- {k}: weighted IQR (raw units) {e['iqr_raw']:.4f}; weighted mean OEWS covered share {e['covered_wmean']:.3f}")
    L_.append("")
    for ex in ("rps", "eloundou"):
        r = res["results"][ex]
        m, q = r["main_wls"], r["main_equal"]
        L_ += [f"## Exposure: {ex}", "", "### 1. Event-time coefficients, log output per hour", "",
               "| Year | WLS | Equal weight | WLS simultaneous 90% band |", "|---|---|---|---|"]
        for k in m["coefs"]:
            if k == "head":
                continue
            c = m["coefs"][k]
            L_.append(f"| {k} | {fmt(c)} | {fmt(q['coefs'][k])} | [{c['band90'][0]:+.2f}, {c['band90'][1]:+.2f}] |")
        L_.append(f"| **Avg 2023–25** | **{fmt(m['coefs']['head'])}** | {fmt(q['coefs']['head'])} | |")
        L_.append(f"| 95% (headline) | {fmt(m['coefs']['head'], 'ci95')} | {fmt(q['coefs']['head'], 'ci95')} | |")
        pt = m["pretrend"]
        L_ += ["", f"Pre-trend (WLS, leads 2015–2021): sup |t| = {pt['sup_t']:.2f}, bootstrap p = {pt['p']:.3f} "
               f"(90% critical value {pt['crit90']:.2f}). Equal weight: sup |t| = {q['pretrend']['sup_t']:.2f}, "
               f"p = {q['pretrend']['p']:.3f}.", "", "### 2. Companions (WLS; average 2023–25 and 2025)", "",
               "| Specification | Avg 2023–25 [90%] | 2025 [90%] |", "|---|---|---|"]
        comp = [("Main (log output per hour)", "main_wls"), ("Log output", "out_wls"), ("Log hours", "hrs_wls"),
                ("Excluding AI producers", "excl_ai"), ("Telework × year control", "telework"),
                ("Reference 2021, 2022 dropped", "ref2021")]
        for name, key in comp:
            if key in r:
                c = r[key]["coefs"]
                L_.append(f"| {name} (N = {r[key]['n_ind']}) | {fmt(c['head'])} | {fmt(c['2025'])} |")
        lo = r["loo"]
        L_ += ["", f"Output − hours − productivity coefficients, max |difference| = {r['identity_max_abs_diff']:.1e}.",
               f"Leave one industry out, headline range: {lo['min']:+.2f}% (dropping {lo['min_drop']}) to "
               f"{lo['max']:+.2f}% (dropping {lo['max_drop']}).", ""]
    (out / "tables.md").write_text("\n".join(L_) + "\n")


def figures(res, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    for ex in ("rps", "eloundou"):
        c = res["results"][ex]["main_wls"]["coefs"]
        ks = [int(k) for k in c if k != "head"]
        yrs = sorted(ks + [REF])
        b = [0.0 if k == REF else c[str(k)]["pct"] for k in yrs]
        lo = [0.0 if k == REF else c[str(k)]["ci90"][0] for k in yrs]
        hi = [0.0 if k == REF else c[str(k)]["ci90"][1] for k in yrs]
        slo = [0.0 if k == REF else c[str(k)]["band90"][0] for k in yrs]
        shi = [0.0 if k == REF else c[str(k)]["band90"][1] for k in yrs]
        fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
        ax.fill_between(yrs, slo, shi, color="#9ecae1", alpha=0.45, lw=0, label="Simultaneous 90% band")
        ax.errorbar(yrs, b, yerr=[np.subtract(b, lo), np.subtract(hi, b)], fmt="o", color="#08519c",
                    capsize=3, lw=1.2, label="Estimate, pointwise 90% interval")
        ax.axhline(0, color="#444", lw=0.8)
        ax.axvline(REF + 0.5, color="#888", lw=0.8, ls="--")
        name = {"rps": "RPS hours-saved exposure", "eloundou": "Eloundou human-rated beta exposure"}[ex]
        ax.set_title(f"Log output per hour gap, IQR contrast in {name}\n(reference {REF}; {LABEL.split(' (')[0]})",
                     fontsize=9)
        ax.set_ylabel("% difference vs 2022 (75th vs 25th pct)")
        ax.set_xticks(yrs)
        ax.tick_params(labelsize=8)
        ax.legend(fontsize=7, frameon=False, loc="upper left")
        ax.spines[["top", "right"]].set_visible(False)
        fig.tight_layout()
        fig.savefig(out / f"event_study_{ex}.png")
        plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--pilot", action="store_true")
    a = ap.parse_args()
    main(a.out, a.pilot)
