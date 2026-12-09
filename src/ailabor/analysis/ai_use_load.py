"""Loaders for the design simulation (plan v1.2 section 9).

BLIND RULE (author, 2026-12-07): outcome rows (GDP, employment, productivity) for 2023 and later
are dropped HERE, at read time, before any value can be printed or plotted. For the BEA files the
year columns after BLIND_MAX_YEAR are never parsed (`usecols`); the QCEW and CES pulls stop in
2019 anyway and are filtered again. tests/unit/test_blind_analysis.py asserts that no loader returns a
year after 2022. Dose data (RPS, BTOS, OEWS) are not outcomes and are read in full.

Cells are BEA SAGDP9 leaf industries (private, excluding farms, mining, real estate and
government) in the 50 states and DC; sector clusters are two-digit NAICS sectors.
"""
from __future__ import annotations

import io as _io
import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from ailabor.utils import io

BLIND_MAX_YEAR = 2022
RAW = io.paths()["raw"]
AI_USE_RAW = RAW / "ai_use"
INTERIM = io.paths()["interim"] / "ai_use"
# Freeze-commit marker: a file holding the 40-hex commit of the frozen plan. Until it exists,
# every outcome loader drops rows from 2023 on at read time (blind_max_year() == BLIND_MAX_YEAR).
FREEZE_MARKER = io.ROOT / "plans" / "FREEZE_COMMIT"
BLS_HOURS_XLSX = AI_USE_RAW / "bls_hours" / "labor-productivity-detailed-industries.xlsx"
BLS_HOURS_SHA256 = "9c1213923977e6dcefd20b6185537434e9057428cb9a16b3329a8ccb4dd117dd"
OEWS_STATE_XLSX = AI_USE_RAW / "oews" / "oes_research_2019_allsectors.xlsx"
OEWS_STATE_SHA256 = "0fb9a57e02b3f22570ac73725116ee961e92f9acdfc1f2d68e91036619a30d10"


def frozen(marker: Path | None = None) -> bool:
    """Marker format: first line the 40-hex freeze commit; an optional second line holds the UTC
    time the marker was written."""
    m = marker or FREEZE_MARKER
    if not m.exists():
        return False
    lines = m.read_text().strip().splitlines()
    return bool(lines) and re.fullmatch(r"[0-9a-f]{40}", lines[0].strip()) is not None


def blind_max_year(marker: Path | None = None) -> int:
    """Last outcome year a loader may return: 2022 until the freeze-commit marker exists."""
    return 9999 if frozen(marker) else BLIND_MAX_YEAR

STATES = ["01", "02", "04", "05", "06", "08", "09", "10", "11", "12", "13", "15", "16", "17", "18",
          "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33",
          "34", "35", "36", "37", "38", "39", "40", "41", "42", "44", "45", "46", "47", "48", "49",
          "50", "51", "53", "54", "55", "56"]
STATE_ABBR = dict(zip(STATES, "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI "
                               "MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT "
                               "VA WA WV WI WY".split()))

# BEA SAGDP9 leaf line -> (two-digit sector cluster, NAICS codes as QCEW/OEWS write them).
# Excluded by the plan: farms (4), mining (6-9), real estate (57), government (83-86).
LINES = {
    5: ("11", ["113", "114", "115"]), 10: ("22", ["22"]), 11: ("23", ["23"]),
    14: ("31-33", ["321"]), 15: ("31-33", ["327"]), 16: ("31-33", ["331"]),
    17: ("31-33", ["332"]), 18: ("31-33", ["333"]), 19: ("31-33", ["334"]),
    20: ("31-33", ["335"]), 21: ("31-33", ["3361", "3362", "3363"]),
    22: ("31-33", ["3364", "3365", "3366", "3369"]), 23: ("31-33", ["337"]),
    24: ("31-33", ["339"]), 26: ("31-33", ["311", "312"]), 27: ("31-33", ["313", "314"]),
    28: ("31-33", ["315", "316"]), 29: ("31-33", ["322"]), 30: ("31-33", ["323"]),
    31: ("31-33", ["324"]), 32: ("31-33", ["325"]), 33: ("31-33", ["326"]),
    34: ("42", ["42"]), 35: ("44-45", ["44-45"]), 37: ("48-49", ["481"]), 38: ("48-49", ["482"]),
    39: ("48-49", ["483"]), 40: ("48-49", ["484"]), 41: ("48-49", ["485"]),
    42: ("48-49", ["486"]), 43: ("48-49", ["487", "488", "492"]), 44: ("48-49", ["493"]),
    46: ("51", ["511"]), 47: ("51", ["512"]), 48: ("51", ["515", "517"]),
    49: ("51", ["518", "519"]), 52: ("52", ["521", "522"]), 53: ("52", ["523"]),
    54: ("52", ["524"]), 55: ("52", ["525"]), 58: ("53", ["532", "533"]),
    61: ("54", ["5411"]), 62: ("54", ["5415"]),
    63: ("54", ["5412", "5413", "5414", "5416", "5417", "5418", "5419"]),
    64: ("55", ["55"]), 66: ("56", ["561"]), 67: ("56", ["562"]), 69: ("61", ["61"]),
    71: ("62", ["621"]), 72: ("62", ["622"]), 73: ("62", ["623"]), 74: ("62", ["624"]),
    77: ("71", ["711", "712"]), 78: ("71", ["713"]), 80: ("72", ["721"]), 81: ("72", ["722"]),
    82: ("81", ["81"]),
}
# QCEW codes NAICS 2022 from reference year 2022: 511 became 513 and 515 became 516 (BEA SAGDP9
# lines stay on NAICS 2017). Extra QCEW codes per BEA line, same count per line as the 2017 list;
# these codes do not exist in QCEW files before 2022. Used only by cells() for QCEW employment.
QCEW_NAICS2022_CODES = {46: ["513"], 48: ["516", "517"]}
AI_PRODUCING = {19: "computer_electronic", 46: "publishing_software", 49: "data_processing",
                62: "computer_systems_design"}
# 22 RPS occupation groups in workbook order = SOC major groups 11..53.
SOC_MAJOR = ["11", "13", "15", "17", "19", "21", "23", "25", "27", "29", "31", "33", "35", "37",
             "39", "41", "43", "45", "47", "49", "51", "53"]
RPS_XLSX = RAW / "stlfed_rps_genai/2026-12-01/genai_tracker_All_Results.xlsx"
RPS_WAVES_2025 = ["02/25", "05/25", "08/25", "11/25"]     # reference dates in calendar 2025
RPS_WAVES_2026 = ["02/26", "05/26", "08/26"]              # look-2 refresh (annual 2026 average)
BTOS_CORE = RAW / "btos_ai/2026-11-05/AI_Core_Questions.xlsx"
OEWS_IN4 = RAW / "oews_2019_ind/2026-11-05/oesm19in4.zip"


BLIND_LOG = INTERIM / "blind_load_log.jsonl"


def _blind(df: pd.DataFrame, col: str = "year", marker: Path | None = None) -> pd.DataFrame:
    ymax = blind_max_year(marker)
    out = df[df[col] <= ymax].copy()
    assert out.empty or out[col].max() <= ymax
    if marker is None:          # real loads only (tests pass their own marker): audit log
        import datetime as _dt
        import inspect as _insp
        try:
            BLIND_LOG.parent.mkdir(parents=True, exist_ok=True)
            with open(BLIND_LOG, "a") as fh:
                fh.write(json.dumps(dict(
                    utc=_dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
                    loader=_insp.stack()[1].function, marker_present=frozen(),
                    max_year_returned=None if out.empty else int(out[col].max()))) + "\n")
        except OSError:
            pass
    return out


def _year_ok(c: str) -> bool:
    """Column filter for BEA wide files: metadata columns and years <= BLIND_MAX_YEAR only."""
    c = str(c).strip()
    m = re.match(r"^(\d{4})(:Q\d)?$", c)
    return (m is None) or int(m.group(1)) <= blind_max_year()


def _bea_wide(zip_path: Path, member: str) -> pd.DataFrame:
    with zipfile.ZipFile(zip_path) as z, z.open(member) as f:
        d = pd.read_csv(f, usecols=_year_ok, encoding="latin1", dtype=str)
    d = d[d["GeoFIPS"].notna() & d["LineCode"].notna()]
    d["state"] = d["GeoFIPS"].str.strip().str.strip('"').str[:2]
    return d[d["state"].isin(STATES) & d["GeoFIPS"].str.strip().str.strip('"').str.endswith("000")]


def sagdp_real() -> pd.DataFrame:
    """Real GDP (millions of chained 2017 dollars) by state x SAGDP9 line x year, years <= 2022.
    Suppressed or missing entries are NaN."""
    z = io.latest_pull("bea_sagdp", AI_USE_RAW) / "SAGDP.zip"
    member = [n for n in zipfile.ZipFile(z).namelist() if n.startswith("SAGDP9__ALL_AREAS")][0]
    d = _bea_wide(z, member)
    d["line"] = d["LineCode"].astype(float).astype(int)
    years = [c for c in d.columns if re.fullmatch(r"\d{4}", str(c).strip())]
    long = d.melt(id_vars=["state", "line"], value_vars=years, var_name="year", value_name="v")
    long["year"] = long["year"].astype(int)
    long["gdp"] = pd.to_numeric(long["v"], errors="coerce")
    return _blind(long.drop(columns="v"))


def sagdp_real_us() -> pd.DataFrame:
    """Real GDP by SAGDP9 line x year for the United States row (GeoFIPS 00000); same blind rule."""
    z = io.latest_pull("bea_sagdp", AI_USE_RAW) / "SAGDP.zip"
    member = [n for n in zipfile.ZipFile(z).namelist() if n.startswith("SAGDP9__ALL_AREAS")][0]
    with zipfile.ZipFile(z) as zz, zz.open(member) as f:
        d = pd.read_csv(f, usecols=_year_ok, encoding="latin1", dtype=str)
    d = d[d["GeoFIPS"].notna() & d["LineCode"].notna()]
    d = d[d["GeoFIPS"].str.strip().str.strip('"') == "00000"].copy()
    d["line"] = d["LineCode"].astype(float).astype(int)
    years = [c for c in d.columns if re.fullmatch(r"\d{4}", str(c).strip())]
    long = d.melt(id_vars=["line"], value_vars=years, var_name="year", value_name="v")
    long["year"] = long["year"].astype(int)
    long["gdp"] = pd.to_numeric(long["v"], errors="coerce")
    return _blind(long.drop(columns="v"))


def sqgdp_real_private() -> pd.DataFrame:
    """Quarterly real GDP of private industries (SQGDP9 line 2) by state, through 2022Q4."""
    z = io.latest_pull("bea_sqgdp", AI_USE_RAW) / "SQGDP.zip"
    member = [n for n in zipfile.ZipFile(z).namelist() if n.startswith("SQGDP9__ALL_AREAS")][0]
    d = _bea_wide(z, member)
    d = d[d["LineCode"].astype(float).astype(int) == 2]
    qs = [c for c in d.columns if re.fullmatch(r"\d{4}:Q\d", str(c).strip())]
    long = d.melt(id_vars=["state"], value_vars=qs, var_name="q", value_name="v")
    long["year"] = long["q"].str[:4].astype(int)
    long["quarter"] = long["q"].str[-1].astype(int)
    long["gdp"] = pd.to_numeric(long["v"], errors="coerce")
    return _blind(long[["state", "year", "quarter", "gdp"]])


def _qcew_files(first_year: int = 2009) -> dict[int, Path]:
    out = {2009: io.latest_pull("qcew_annual_2001_2009") / "2009_annual_singlefile.zip",
           2019: io.latest_pull("qcew_annual_2019") / "2019_annual_singlefile.zip"}
    for f in sorted(io.latest_pull("qcew_annual", AI_USE_RAW).glob("*_annual_singlefile.zip")):
        out[int(f.name[:4])] = f
    # earlier years (supplementary 6-3-3 blocks, author-approved 2026-12-07): same QCEW source
    for f in sorted(io.latest_pull("qcew_annual_2001_2009").glob("*_annual_singlefile.zip")):
        y = int(f.name[:4])
        if first_year <= y < 2009:
            out[y] = f
    # 2019-2025 pull (qcew_annual_post): only years not already held, and never past the blind
    # year before the freeze marker exists
    try:
        for f in sorted(io.latest_pull("qcew_annual_post", AI_USE_RAW).glob("*_annual_singlefile.zip")):
            out.setdefault(int(f.name[:4]), f)
    except FileNotFoundError:
        pass
    return {y: f for y, f in sorted(out.items()) if first_year <= y <= blind_max_year()}


def _qcew_read(files: dict[int, Path]) -> pd.DataFrame:
    parts = []
    cols = ["area_fips", "own_code", "industry_code", "agglvl_code", "year", "disclosure_code",
            "annual_avg_emplvl"]
    for y, f in files.items():
        with zipfile.ZipFile(f) as z, z.open(z.namelist()[0]) as fh:
            for ch in pd.read_csv(fh, usecols=cols, dtype=str, chunksize=1_000_000):
                ch = ch[(ch.own_code == "5") & ch.agglvl_code.isin(["54", "55", "56"])
                        & ch.area_fips.str.endswith("000")]
                parts.append(ch)
    d = pd.concat(parts)
    d["state"] = d.area_fips.str[:2]
    d = d[d.state.isin(STATES)]
    d["year"] = d.year.astype(int)
    d["emp"] = pd.to_numeric(d.annual_avg_emplvl, errors="coerce")
    d.loc[d.disclosure_code.fillna("").str.strip() == "N", "emp"] = np.nan
    return d[["state", "industry_code", "year", "emp"]].reset_index(drop=True)


def qcew_state_year(y: int) -> pd.DataFrame:
    """One early QCEW year (before 2009), cached to data/interim/ai_use/qcew_state_private_y<y>.parquet
    (lets the years be built in parallel)."""
    cache = INTERIM / f"qcew_state_private_y{y}.parquet"
    if cache.exists():
        return pd.read_parquet(cache)
    d = _qcew_read({y: _qcew_files(y)[y]})
    INTERIM.mkdir(parents=True, exist_ok=True)
    d.to_parquet(cache)
    return d


def qcew_state_private(first_year: int = 2009) -> pd.DataFrame:
    """QCEW annual average private employment, statewide, NAICS sector/3-/4-digit rows
    (agglvl 54-56, own_code 5), first_year-2019. Suppressed rows (disclosure 'N') are NaN.
    2009-2019 cached to data/interim/ai_use/qcew_state_private.parquet; earlier years per year."""
    cache = INTERIM / "qcew_state_private.parquet"
    if cache.exists():
        d = pd.read_parquet(cache)
    else:
        d = _qcew_read({y: f for y, f in _qcew_files().items() if y >= 2009})
        INTERIM.mkdir(parents=True, exist_ok=True)
        d.to_parquet(cache)
    if first_year < 2009:
        d = pd.concat([qcew_state_year(y) for y in range(first_year, 2009)] + [d],
                      ignore_index=True)
    if blind_max_year() > 2019:
        # after the freeze-commit marker: 2020-2025 from the qcew_annual_post pull (cached apart)
        post = INTERIM / "qcew_state_private_post.parquet"
        if post.exists():
            dp = pd.read_parquet(post)
        else:
            dp = _qcew_read({y: f for y, f in _qcew_files().items() if y > 2019})
            dp.to_parquet(post)
        d = pd.concat([d, dp[dp.year > 2019]], ignore_index=True)
    return _blind(d)


def ces_state() -> pd.DataFrame:
    """CES private employment (SA, thousands) and average weekly hours of all employees (NSA),
    monthly by state, 2014-2019 (ces_state); after the freeze marker, 2014-2025 from the single
    ces_state_post pull when it exists."""
    rows = []
    src = "ces_state"
    if frozen():
        # after the freeze: the 2014-2025 pull (author OK 2026-12-07), one vintage for all years
        try:
            io.latest_pull("ces_state_post", AI_USE_RAW)
            src = "ces_state_post"
        except FileNotFoundError:
            pass
    for f in sorted(io.latest_pull(src, AI_USE_RAW).glob("*.json")):
        for s in json.loads(f.read_text())["Results"]["series"]:
            sid = s["seriesID"]
            for d in s["data"]:
                if d["period"].startswith("M") and d["period"] != "M13":
                    rows.append((sid[3:5], sid[2], sid[-2:], int(d["year"]), int(d["period"][1:]),
                                 pd.to_numeric(d["value"], errors="coerce")))
    d = pd.DataFrame(rows, columns=["state", "sa", "dt", "year", "month", "value"]).drop_duplicates(
        ["state", "sa", "dt", "year", "month"])
    emp = d[(d.dt == "01") & (d.sa == "S")].rename(columns={"value": "emp"})
    hrs = d[(d.dt == "02") & (d.sa == "U")].rename(columns={"value": "awh"})
    out = emp[["state", "year", "month", "emp"]].merge(hrs[["state", "year", "month", "awh"]],
                                                       on=["state", "year", "month"])
    return _blind(out)


def quarterly_state_panel() -> pd.DataFrame:
    """ln(real private GDP / private hours) by state x quarter, 2014Q1-2019Q4. Hours = SA
    employment x NSA weekly hours x 13 weeks; the state-specific quarter-of-year mean of log
    weekly hours (2014-2019) is removed, because state hours are published NSA only. Weights:
    2019 hours."""
    c = ces_state()
    c["quarter"] = (c.month - 1) // 3 + 1
    c["hours"] = c.emp * c.awh * 52 / 12
    h = c.groupby(["state", "year", "quarter"], as_index=False).agg(hours=("hours", "sum"),
                                                                     awh=("awh", "mean"))
    h["lawh"] = np.log(h.awh)
    # seasonal means over 2014-2019 only, as documented (identical before the freeze, when no
    # later year was read); later years get the same state x quarter-of-year factors
    base = h[h.year.between(2014, 2019)]
    mq = base.groupby(["state", "quarter"]).lawh.mean().rename("mq")
    ms = base.groupby("state").lawh.mean().rename("ms")
    h = h.join(mq, on=["state", "quarter"]).join(ms, on="state")
    h["lawh_sa"] = h.lawh - h.mq + h.ms
    h["hours_sa"] = h.hours * np.exp(h.lawh_sa - h.lawh)
    g = sqgdp_real_private()
    p = g.merge(h, on=["state", "year", "quarter"])
    p["lny"] = np.log(p.gdp) - np.log(p.hours_sa)
    w = p[p.year == 2019].groupby("state").hours_sa.sum().rename("w2019")
    return _blind(p.merge(w, on="state")[["state", "year", "quarter", "lny", "w2019"]])


# ------------------------------- doses (not outcomes; read in full) --------------------------

BLS_HOURS_MEASURES = ("Hours worked", "Employment", "Real sectoral output", "Labor productivity")


def bls_industry(measures=BLS_HOURS_MEASURES, path: Path | None = None) -> pd.DataFrame:
    """BLS labor productivity for detailed industries (manual download, released 2026-09-24),
    sheet MachineReadable, Basis 'All workers'. Long: naics, industry, digit, measure, units,
    year, value. Rows from 2023 on are dropped at read time until the freeze marker exists."""
    cols = ["Sector", "NAICS", "Industry", "Digit", "Basis", "Measure", "Units", "Year", "Value"]
    d = pd.read_excel(path or BLS_HOURS_XLSX, "MachineReadable", usecols=cols,
                      dtype={"NAICS": str, "Year": int})
    d = _blind(d.rename(columns={"Year": "year"}))
    d = d[(d.Basis == "All workers") & d.Measure.isin(measures)]
    d = d.rename(columns={"NAICS": "naics", "Industry": "industry", "Digit": "digit",
                          "Measure": "measure", "Units": "units", "Value": "value"})
    return d[["naics", "industry", "digit", "measure", "units", "year", "value"]].reset_index(drop=True)


def rps_occupation() -> pd.DataFrame:
    """Hours saved (% of work hours, all workers) by SOC major group and wave, with SEs."""
    if not RPS_XLSX.exists():
        raise FileNotFoundError(f"{RPS_XLSX} not found: the St. Louis Fed RPS tracker workbook is not redistributed; "
                                "download it as described in README.md (Data) and WITHHELD.json")
    d = pd.read_excel(RPS_XLSX, "GenAI_TimeSavings_Occ", header=None)
    body = d.iloc[3:].set_index(0)
    rows = []
    for i, soc in enumerate(SOC_MAJOR):
        for wave, r in body.iterrows():
            rows.append((soc, str(wave), pd.to_numeric(r.iloc[2 * i], errors="coerce"),
                         pd.to_numeric(r.iloc[2 * i + 1], errors="coerce")))
    return pd.DataFrame(rows, columns=["soc", "wave", "h", "se"]).dropna()


def rps_dose_occ(waves: list[str]) -> pd.DataFrame:
    """Pooled h_o over the given waves (equal weights: the workbook gives no wave sample sizes)
    and the SE of that mean (waves independent samples)."""
    r = rps_occupation()
    r = r[r.wave.isin(waves)]
    g = r.groupby("soc").agg(h=("h", "mean"), v=("se", lambda s: (s ** 2).sum()), n=("h", "size"))
    g["se"] = np.sqrt(g.v) / g.n
    return g[["h", "se"]]


def rps_national(waves: list[str]) -> float:
    d = pd.read_excel(RPS_XLSX, "GenAI_TimeSavings_Summary")
    d.columns = ["wave", "h", "se"]
    return float(pd.to_numeric(d[d.wave.isin(waves)].h).mean())


def oews_staffing() -> pd.DataFrame:
    """May 2019 national employment shares of SOC major groups within each BEA line (OEWS
    national 3- and 4-digit industry files; the plan's pre-set fallback for missing state
    detail). Shares renormalized over covered groups; covered share reported."""
    with zipfile.ZipFile(OEWS_IN4) as z:
        d3 = pd.read_excel(_io.BytesIO(z.read("oesm19in4/nat3d_M2019_dl.xlsx")))
        d4 = pd.read_excel(_io.BytesIO(z.read("oesm19in4/nat4d_M2019_dl.xlsx")))
    d = pd.concat([d3, d4])
    d = d[d.o_group.isin(["major", "total"])]          # one ownership code per industry row
    d["naics6"] = d.naics.astype(str)
    d["emp"] = pd.to_numeric(d.tot_emp, errors="coerce")
    rows = []
    for line, (_, codes) in LINES.items():
        sel = []
        for c in codes:
            if "-" in c:                       # sector ranges, e.g. 44-45
                lo, hi = c.split("-")
                m = d.naics6.str[:2].astype(int).between(int(lo), int(hi)) & (d.i_group == "3-digit")
            elif len(c) in (2, 3):
                m = (d.naics6.str[:len(c)] == c) & (d.i_group == "3-digit")
            else:
                m = (d.naics6.str[:4] == c) & (d.i_group == "4-digit")
            sel.append(d[m])
        x = pd.concat(sel)
        tot = x[x.o_group == "total"].emp.sum()
        maj = x[x.o_group == "major"].assign(soc=lambda t: t.occ_code.str[:2]) \
            .groupby("soc").emp.sum()
        maj = maj[maj.index.isin(SOC_MAJOR)]
        for soc, e in maj.items():
            rows.append((line, soc, e, tot))
    s = pd.DataFrame(rows, columns=["line", "soc", "emp", "tot"])
    s["covered"] = s.groupby("line").emp.transform("sum") / s.tot
    s["w"] = s.emp / s.groupby("line").emp.transform("sum")
    return s


def oews_state_raw() -> pd.DataFrame:
    """OEWS May 2019 state-by-industry research file (manual download, sha256 checked), rows
    o_group total/major only: state, naics, i_group, soc (2-digit, '00' = total), emp.
    Cached to data/interim/ai_use/oews_state_2019_major.parquet."""
    cache = INTERIM / "oews_state_2019_major.parquet"
    if cache.exists():
        return pd.read_parquet(cache)
    import hashlib
    import openpyxl
    h = hashlib.sha256(OEWS_STATE_XLSX.read_bytes()).hexdigest()
    assert h == OEWS_STATE_SHA256, f"OEWS research file checksum {h}"
    wb = openpyxl.load_workbook(OEWS_STATE_XLSX, read_only=True)
    rows = []
    it = wb["state_industry_M2019"].iter_rows(values_only=True)
    hdr = next(it)
    ix = {k: hdr.index(k) for k in ("area", "naics", "occ code", "o_group", "i_group", "tot_emp")}
    for r in it:
        if r[ix["o_group"]] in ("total", "major"):
            rows.append((str(r[ix["area"]]).zfill(2), str(r[ix["naics"]]), str(r[ix["i_group"]]),
                         str(r[ix["occ code"]])[:2], r[ix["tot_emp"]]))
    d = pd.DataFrame(rows, columns=["state", "naics", "i_group", "soc", "emp"])
    d["emp"] = pd.to_numeric(d.emp, errors="coerce")          # '**' etc. = suppressed -> NaN
    INTERIM.mkdir(parents=True, exist_ok=True)
    d.to_parquet(cache)
    return d


COVER_MIN = 0.80      # plan v1.5: cells below 80% covered mass leave the within-industry regression


def oews_state_staffing() -> pd.DataFrame:
    """State x BEA-line staffing shares from the OEWS May 2019 state-by-industry research file
    (plan v1.5 section 3 rule). For each state and line: covered mass = published major-group
    employment of the line's NAICS codes / the codes' total employment (sector rows for two-digit
    codes, 3-/4-digit rows otherwise); suppressed groups are filled with the national industry
    mix (oews_staffing) scaled to the uncovered mass, w_o = M_o / T + (1 - covered) w_nat_o.
    A state-line whose published code totals include a suppressed one gets covered = 0
    (national mix); codes with no row for the state are treated as absent there.
    Returns state, line, soc, w, covered."""
    d = oews_state_raw()
    nat = oews_staffing().pivot_table(index="line", columns="soc", values="w", fill_value=0) \
        .reindex(columns=SOC_MAJOR, fill_value=0)
    def rows_for(code):
        if "-" in code or len(code) == 2:
            return d[(d.i_group == "sector") & (d.naics == code)]
        lvl = "3-digit" if len(code) == 3 else "4-digit"
        return d[(d.i_group == lvl) & (d.naics.str[:len(code)] == code)]
    out = []
    for line, (_, codes) in LINES.items():
        parts = [p for p in (rows_for(c) for c in codes) if len(p)]   # codes the file publishes
        x = pd.concat(parts)
        tot = x[x.soc == "00"].groupby("state").emp.agg(lambda v: v.sum(min_count=len(v)))
        maj = x[x.soc.isin(SOC_MAJOR)].pivot_table(index="state", columns="soc", values="emp",
                                                   aggfunc="sum").reindex(columns=SOC_MAJOR)
        for st in STATES:
            T = tot.get(st, np.nan)
            # codes without any row for the state are treated as absent there (e.g. 521, the
            # Federal Reserve, has rows in 3 areas); a present but suppressed total gives covered 0
            ok = np.isfinite(T) and T > 0
            M = maj.loc[st].fillna(0).to_numpy(float) if (ok and st in maj.index) else np.zeros(len(SOC_MAJOR))
            cov = min(M.sum() / T, 1.0) if ok else 0.0
            sh = (M / M.sum() * cov) if M.sum() > 0 else M
            w = sh + (1 - cov) * nat.loc[line].to_numpy(float)
            for soc, wo in zip(SOC_MAJOR, w):
                out.append((st, line, soc, wo, cov))
    return pd.DataFrame(out, columns=["state", "line", "soc", "w", "covered"])


def rps_dose_lines(h: pd.Series) -> pd.Series:
    """D^RPS_j = sum_o w_{o|j} h_o for every BEA line (industry-only fallback)."""
    s = oews_staffing()
    s["h"] = s.soc.map(h)
    return s.groupby("line").apply(lambda t: (t.w * t.h).sum() / t.w[t.h.notna()].sum())


def _btos_long(sheet: str, unit_col: str) -> pd.DataFrame:
    est = pd.read_excel(BTOS_CORE, sheet_name=f"{sheet} Estimates")
    se = pd.read_excel(BTOS_CORE, sheet_name=f"{sheet} SE")
    out = []
    for frame, name in ((est, "pct"), (se, "se")):
        f = frame[(frame["Question ID"] == 7) & (frame["Answer ID"] == 1)]
        per = [c for c in f.columns if str(c).isdigit()]
        l = f.melt(id_vars=[unit_col], value_vars=per, var_name="period", value_name=name)
        l[name] = pd.to_numeric(l[name].astype(str).str.rstrip("%"), errors="coerce")
        out.append(l.set_index([unit_col, "period"]))
    d = out[0].join(out[1]).reset_index()
    d["period"] = d.period.astype(int)
    dates = pd.read_excel(BTOS_CORE, sheet_name="Collection and Reference Dates")
    dates = dates[pd.to_numeric(dates.Smpdt, errors="coerce").notna()]
    dates["period"] = dates.Smpdt.astype(int)
    rs, re_ = pd.to_datetime(dates["Ref Start"]), pd.to_datetime(dates["Ref End"])
    # quarter with more of the reference period's days (ties impossible for 14-day windows)
    days = pd.date_range("2023-01-01", "2026-12-31")
    qmap = {}
    for p, a, b in zip(dates.period, rs, re_):
        span = days[(days >= a) & (days <= b)]
        qmap[p] = pd.Series(span.to_period("Q")).value_counts().idxmax()
    d["q"] = d.period.map(qmap)
    return d


def btos_quarterly(sheet: str = "State", unit_col: str = "State") -> pd.DataFrame:
    """Original-question BTOS AI-use share (%), averaged to quarters 2023Q4-2025Q3, with the
    quarter SE (waves treated as independent)."""
    d = _btos_long(sheet, unit_col)
    d = d[(d.q >= pd.Period("2023Q4")) & (d.q <= pd.Period("2025Q3"))]
    g = d.groupby([unit_col, "q"]).agg(pct=("pct", "mean"), v=("se", lambda s: (s ** 2).sum()),
                                       n=("pct", "count"))
    g["se"] = np.sqrt(g.v) / g.n
    return g[["pct", "se"]].reset_index()


def btos_dose_lines() -> pd.Series:
    """Industry-only BTOS dose: mean of 2025Q1-Q3 quarterly shares; subsector where Census
    publishes it, sector otherwise; multi-code lines average their codes."""
    sub = btos_quarterly("Subsector", "Subsector")
    sec = btos_quarterly("Sector", "Sector")
    w = lambda t: t[(t.q >= pd.Period("2025Q1")) & (t.q <= pd.Period("2025Q3"))]
    sub = w(sub).groupby("Subsector").pct.mean()
    sec = w(sec).groupby("Sector").pct.mean()
    sub.index, sec.index = sub.index.astype(str), sec.index.astype(str)
    out = {}
    for line, (sector, codes) in LINES.items():
        vals = []
        for c in codes:
            c3 = c[:3]
            if len(c) >= 3 and c3 in sub.index and pd.notna(sub[c3]):
                vals.append(sub[c3])
            else:
                key = {"31-33": "31", "44-45": "44", "48-49": "48"}.get(sector, sector)
                vals.append(sec.get(key, sec.get(sector, np.nan)))
        out[line] = np.nanmean(vals)
    return pd.Series(out)


# ------------------------------------ combined-panel cells ------------------------------------

def cells(first_year: int = 2009, last_year: int = 2019,
          drop_lines: tuple = (), mask_last: int = BLIND_MAX_YEAR) -> tuple[pd.DataFrame, dict]:
    """State x BEA-line cells with log real value added per worker (x100) for first_year..last_year.

    Availability mask (metadata only, coordinator item 4): a cell is kept if BEA real GDP is
    published (not suppressed) in every year first_year-2022 and QCEW employment is disclosed in
    every year first_year-2019 and positive in 2019 (first_year = 2009 in the primary; 2001 for the
    supplementary 6-3-3 blocks). drop_lines: BEA lines left out (no comparable NAICS crosswalk). No 2023+ value or flag is read. Returns the wide panel
    and a coverage summary (share of 2019 employment lost)."""
    g = sagdp_real()
    lines = {k: v for k, v in LINES.items() if k not in drop_lines}
    g = g[g.line.isin(lines)]
    # mask_last: last year BEA must be published (2022 pre-freeze; the look's last year after)
    avail = g[g.year.between(min(first_year, 2009), mask_last)].groupby(["state", "line"]).gdp \
        .apply(lambda s: s.notna().all() and (s > 0).all())
    q = qcew_state_private(min(first_year, 2009))
    code_line = {c: line for line, (_, codes) in lines.items() for c in codes}
    # NAICS 2022 codes (QCEW 2022+): 513 -> line 46, 516 -> line 48 (517 already mapped)
    code_line.update({c: line for line, codes in QCEW_NAICS2022_CODES.items() if line in lines
                      for c in codes if c not in code_line})
    q = q[q.industry_code.isin(code_line)]
    q["line"] = q.industry_code.map(code_line)
    e = q.groupby(["state", "line", "year"]).emp.apply(lambda s: s.sum(min_count=len(s))
                                                       if s.notna().all() else np.nan)
    n_codes = {line: len(codes) for line, (_, codes) in lines.items()}
    cnt = q.groupby(["state", "line", "year"]).emp.size()
    e[cnt.reindex(e.index).values != np.array([n_codes[l] for l in e.index.get_level_values(1)])] = np.nan
    e = e.unstack("year")
    full = pd.MultiIndex.from_product([STATES, list(lines)], names=["state", "line"])
    e = e.reindex(full)
    years = list(range(first_year, last_year + 1))
    eok = e[years].notna().all(axis=1) & (e[2019] > 0)
    ok = eok & avail.reindex(full).fillna(False).astype(bool)
    gw = g.set_index(["state", "line", "year"]).gdp.unstack("year").reindex(full)
    lp = 100 * (np.log(gw[years]) - np.log(e[years]))
    out = lp[ok].copy()
    out.columns = [f"lp{y}" for y in years]
    out["emp2019"] = e.loc[ok, 2019]
    if last_year > 2019:          # look-1/2 cells: employment levels for EmpShock and companions
        for y in years:
            if y != 2019:
                out[f"emp{y}"] = e.loc[ok, y]
    out = out.reset_index()
    out["sector"] = out.line.map(lambda l: LINES[l][0])
    for l, name in AI_PRODUCING.items():
        out[f"ai_{name}"] = (out.line == l).astype(float)
    tot = e[2019].sum()
    cov = {"cells_possible": len(full), "cells_kept": int(ok.sum()),
           "emp2019_kept": float(e.loc[ok, 2019].sum()), "emp2019_universe": float(tot),
           "emp2019_share_lost": float(1 - e.loc[ok, 2019].sum() / tot),
           "lost_bea_suppressed": float(1 - e.loc[avail.reindex(full).fillna(False).astype(bool), 2019].sum() / tot),
           "lost_qcew_undisclosed": float(1 - e.loc[eok, 2019].sum() / tot)}
    return out, cov
