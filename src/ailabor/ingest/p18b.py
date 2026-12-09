"""Paper 18b raw inputs for the design simulation (plan v1.2 section 9; downloads approved by the
author 2026-12-07). Files go to data/raw/p18b/<source>/<date>/ and are never edited or deleted.

- bea_sagdp:  BEA regional bulk file SAGDP.zip (annual GDP by state and industry; SAGDP9 = real).
- bea_sqgdp:  BEA regional bulk file SQGDP.zip (quarterly GDP by state; SQGDP9 = real).
- qcew_annual: BLS QCEW annual-average single files 2010-2018 (2009 and 2019 are already held as
  p7_qcew_annual and p7_v9_qcew2019). data.bls.gov/cew serves scripts with the project User-Agent.
- qcew_annual_post: QCEW annual single files 2019-2025 (approved 2026-12-07; blind loader keeps
  2023+ rows unread until the freeze-commit marker exists).
- bls_hours (manual, author 2026-12-07): BLS labor productivity for detailed industries xlsx,
  released 2026-09-24; never scripted.
- oews (manual, author 2026-12-07): OEWS May 2019 state-by-industry research file.
- btos_state: Census BTOS state and subsector files, current and earlier-wording (_v1).
  (Sector and size-class files are already held: btos_ai, p7_v9_btos_size.)
- ces_state: BLS CES state series (private-sector all-employee employment and average weekly
  hours, seasonally adjusted) via the public API v2 with BLS_API_KEY, years 2014-2019 ONLY: the
  design simulation never needs post-2019 outcomes, so they are not requested.

NOT pulled: the OEWS May 2019 state-by-industry research file (www.bls.gov returned 403 on
2026-12-07 even with the contact-email User-Agent); it needs a manual download by the author:
https://www.bls.gov/oes/special-requests/oes_research_2019_allsectors.xlsx ->
data/raw/manual/p18b/. Until then the dose uses the plan's pre-set fallback (national industry
staffing weights, p4_oews_2019_ind).

BLIND RULE: outcome rows for 2023 and later are dropped inside the loaders
(ailabor.analysis.p18b_load); nothing here reads file contents.

Run: python -m ailabor.ingest.p18b [source ...]
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import time

from ailabor.utils import io

# state FIPS codes (50 states and DC)
STATE_FIPS = (1, 2, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26,
              27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48,
              49, 50, 51, 53, 54, 55, 56)

RAW = io.paths()["raw"] / "p18b"
CES_YEARS = (2014, 2019)
QCEW_YEARS = range(2010, 2019)
QCEW_YEARS_POST = range(2019, 2026)     # approved 2026-12-07 (blind: 2023+ unread until freeze)
BLS_API_V2 = "https://api.bls.gov/publicAPI/v2/timeseries/data/"


def _fetch(source, url, fname):
    return io.fetch(source, url, fname, raw_dir=RAW)


def bea_sagdp():
    return [_fetch("bea_sagdp", "https://apps.bea.gov/regional/zip/SAGDP.zip", "SAGDP.zip")]


def bea_sqgdp():
    return [_fetch("bea_sqgdp", "https://apps.bea.gov/regional/zip/SQGDP.zip", "SQGDP.zip")]


def qcew_annual():
    return [_fetch("qcew_annual", f"https://data.bls.gov/cew/data/files/{y}/csv/{y}_annual_singlefile.zip",
                   f"{y}_annual_singlefile.zip") for y in QCEW_YEARS]


def qcew_annual_post():
    """QCEW annual single files 2019-2025, same server and User-Agent as 2010-2018, in their own
    source directory (qcew_annual_post) so the held 2019 vintage (p7_v9_qcew2019) stays the one
    the simulation reads. Contents are not opened here."""
    return [_fetch("qcew_annual_post", f"https://data.bls.gov/cew/data/files/{y}/csv/{y}_annual_singlefile.zip",
                   f"{y}_annual_singlefile.zip") for y in QCEW_YEARS_POST]


def btos_state():
    base = "https://www.census.gov/hfp/btos/downloads/"
    return [_fetch("btos_state", base + f, f) for f in
            ("State.xlsx", "State_v1.xlsx", "Subsector.xlsx", "Subsector_v1.xlsx")]


def ces_series() -> list[str]:
    """<SMS|SMU><ff>00000 05000000 <dt>: private sector, statewide; 01 = all employees
    (thousands), 02 = average weekly hours of all employees. Employment is seasonally adjusted
    (SMS); state hours of all employees are published not seasonally adjusted only (SMU), so the
    SMS ...02 ids in the first pull returned "Series does not exist" and SMU ...02 is pulled."""
    return ([f"SMS{f:02d}00000050000000{d}" for f in STATE_FIPS for d in ("1", "2")]
            + [f"SMU{f:02d}000000500000002" for f in STATE_FIPS])


def ces_state():
    key = os.environ.get("BLS_API_KEY", "").strip()
    if not key:
        raise SystemExit("BLS_API_KEY not set")
    http = io.http_session()
    # files from the first pulls (ces_state_b0..b3) are kept; the SMU hours pull is named apart
    # because the block layout of the first pull shifted when SMU ids were added
    series = [x for x in ces_series() if x.startswith("SMU")]
    out = []
    for b in range(0, len(series), 50):
        fname = f"ces_state_smu_hours_b{b // 50}_{CES_YEARS[0]}-{CES_YEARS[1]}.json"
        dest = RAW / "ces_state" / dt.date.today().isoformat() / fname
        if dest.exists():
            out.append(dest)
            continue
        body = {"seriesid": series[b:b + 50], "startyear": str(CES_YEARS[0]),
                "endyear": str(CES_YEARS[1])}
        r = http.post(BLS_API_V2, json={**body, "registrationkey": key}, timeout=io.TIMEOUT)
        r.raise_for_status()
        j = r.json()
        if j.get("status") != "REQUEST_SUCCEEDED":
            raise RuntimeError(f"BLS status {j.get('status')!r}: {j.get('message')!r}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(r.content)
        io.record_pull("p18b_ces_state", f"{BLS_API_V2} POST {json.dumps(body)} (key not logged)",
                       dest, bls_status=j["status"])
        out.append(dest)
        time.sleep(1.0)
    return out


CES_YEARS_POST = (2014, 2025)      # approved 2026-12-07 (after the look-1 freeze): quarterly panel


def ces_state_post():
    """CES state private employment (SMS ...01, SA) and average weekly hours (SMU ...02, NSA),
    2014-2025 in one pull (source ces_state_post), so the quarterly panel reads one vintage for
    the baseline and the look-1 quarters 2023Q4-2025Q3. Same API, key and User-Agent as ces_state."""
    key = os.environ.get("BLS_API_KEY", "").strip()
    if not key:
        raise SystemExit("BLS_API_KEY not set")
    http = io.http_session()
    series = [x for x in ces_series() if x.endswith("01") and x.startswith("SMS")] + \
             [x for x in ces_series() if x.startswith("SMU")]
    out = []
    for b in range(0, len(series), 50):
        fname = f"ces_state_post_b{b // 50}_{CES_YEARS_POST[0]}-{CES_YEARS_POST[1]}.json"
        dest = RAW / "ces_state_post" / dt.date.today().isoformat() / fname
        if dest.exists():
            out.append(dest)
            continue
        body = {"seriesid": series[b:b + 50], "startyear": str(CES_YEARS_POST[0]),
                "endyear": str(CES_YEARS_POST[1])}
        r = http.post(BLS_API_V2, json={**body, "registrationkey": key}, timeout=io.TIMEOUT)
        r.raise_for_status()
        j = r.json()
        if j.get("status") != "REQUEST_SUCCEEDED":
            raise RuntimeError(f"BLS status {j.get('status')!r}: {j.get('message')!r}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(r.content)
        io.record_pull("p18b_ces_state_post", f"{BLS_API_V2} POST {json.dumps(body)} (key not logged)",
                       dest, bls_status=j["status"])
        out.append(dest)
        time.sleep(1.0)
    return out


FETCHERS = {"bea_sagdp": bea_sagdp, "ces_state_post": ces_state_post, "bea_sqgdp": bea_sqgdp, "btos_state": btos_state,
            "ces_state": ces_state, "qcew_annual": qcew_annual,
            "qcew_annual_post": qcew_annual_post}


def main(names):
    for n in names or FETCHERS:
        files = FETCHERS[n]()
        print(f"{n}: {len(files)} file(s) in {files[-1].parent}")


if __name__ == "__main__":
    main(sys.argv[1:])
