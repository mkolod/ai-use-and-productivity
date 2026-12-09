"""Blind rule: outcome loaders never return a year after 2022 (author, 2026-12-07).

Assertions only; no outcome value is printed. Tests needing raw files skip when they are absent.
"""
import io
import zipfile

import numpy as np
import pandas as pd
import pytest

from ailabor.analysis import ai_use_load as L


def _have(source, base=L.AI_USE_RAW):
    try:
        L.io.latest_pull(source, base)
        return True
    except FileNotFoundError:
        return False


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
def test_year_filter_drops_post_2022_columns():
    for c in ("2022", "2022:Q4", "GeoFIPS", "LineCode", "Description"):
        assert L._year_ok(c)
    for c in ("2023", "2025", "2023:Q1", "2026:Q2"):
        assert not L._year_ok(c)


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
def test_bea_reader_never_parses_post_2022(tmp_path):
    csv = ("GeoFIPS,GeoName,Region,TableName,LineCode,IndustryClassification,Description,Unit,"
           "2021,2022,2023,2024\n"
           '"01000",Alabama,5,SAGDP9,2,...,Private,x,1,2,999,999\n')
    z = tmp_path / "t.zip"
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("SAGDP9__ALL_AREAS_1997_2025.csv", csv)
    d = L._bea_wide(z, "SAGDP9__ALL_AREAS_1997_2025.csv")
    assert "2023" not in d.columns and "2024" not in d.columns
    assert "2022" in d.columns


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
def test_blind_helper():
    d = pd.DataFrame({"year": [2021, 2022, 2023, 2025], "v": [1, 2, 3, 4]})
    assert L._blind(d).year.max() <= 2022


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
@pytest.mark.skipif(not _have("bea_sagdp"), reason="SAGDP raw file not present")
def test_sagdp_loader_returns_no_year_after_2022():
    assert L.sagdp_real().year.max() <= 2022


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
@pytest.mark.skipif(not _have("bea_sqgdp"), reason="SQGDP raw file not present")
def test_sqgdp_loader_returns_no_year_after_2022():
    assert L.sqgdp_real_private().year.max() <= 2022


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
@pytest.mark.skipif(not _have("ces_state"), reason="CES raw files not present")
def test_ces_loader_returns_no_year_after_2022():
    assert L.ces_state().year.max() <= 2022


@pytest.mark.skipif(not (L.INTERIM / "qcew_state_private.parquet").exists() and
                    not _have("qcew_annual"), reason="QCEW files not present")
@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
def test_qcew_loader_returns_no_year_after_2022():
    assert L.qcew_state_private().year.max() <= 2022


# ---- freeze-commit marker (2026-12-07): rows from 2023 on stay unread until it exists ----

def test_marker_absent_or_invalid_keeps_blind(tmp_path):
    m = tmp_path / "FREEZE_COMMIT"
    assert L.blind_max_year(m) == 2022
    m.write_text("not-a-commit\n")
    assert L.blind_max_year(m) == 2022
    d = pd.DataFrame({"year": [2022, 2023, 2025], "v": [1, 2, 3]})
    assert L._blind(d, marker=m).year.max() == 2022


def test_marker_present_unblinds(tmp_path):
    m = tmp_path / "FREEZE_COMMIT"
    m.write_text("0123456789abcdef0123456789abcdef01234567\n")
    assert L.blind_max_year(m) > 2025
    d = pd.DataFrame({"year": [2022, 2023, 2025], "v": [1, 2, 3]})
    assert L._blind(d, marker=m).year.max() == 2025


def test_marker_with_timestamp_line_unblinds(tmp_path):
    m = tmp_path / "FREEZE_COMMIT"
    m.write_text("0123456789abcdef0123456789abcdef01234567\n2026-12-08T04:00:00Z\n")
    assert L.frozen(m)


def test_repo_marker_names_the_freeze_commit():
    # written after commit 4c491d9 (plan v1.6 freeze), 2026-12-07 PT
    assert L.FREEZE_MARKER.read_text().splitlines()[0] == "4c491d94e91fc44e472c479f03149aafcb24a32c"


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
def test_bls_industry_drops_post_2022(tmp_path):
    rows = [dict(Sector="x", NAICS="511", Industry="Publishing", Digit="3-Digit", Basis="All workers",
                 Measure=m, Units="u", Year=y, Value=1.0)
            for m in ("Hours worked", "Employment", "Capital input") for y in (2019, 2022, 2023, 2025)]
    f = tmp_path / "lp.xlsx"
    with pd.ExcelWriter(f) as w:
        pd.DataFrame(rows).to_excel(w, sheet_name="MachineReadable", index=False)
    d = L.bls_industry(path=f)
    assert d.year.max() <= 2022
    assert set(d.measure) == {"Hours worked", "Employment"}


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
@pytest.mark.skipif(not L.BLS_HOURS_XLSX.exists(), reason="BLS hours file not present")
def test_bls_hours_loader_returns_no_year_after_2022():
    assert L.bls_industry().year.max() <= 2022


@pytest.mark.skipif(L.frozen(), reason="pre-freeze blind rule; the freeze marker exists since 2026-12-08 (look 1)")
def test_qcew_file_map_stops_at_blind_year():
    try:
        files = L._qcew_files(2009)
    except FileNotFoundError:
        pytest.skip("QCEW pulls not present")
    assert max(files) <= 2022
    # the held 2019 vintage stays the one read
    assert "qcew_annual_2019" in str(files[2019])


@pytest.mark.skipif(not (L.INTERIM / "oews_state_2019_major.parquet").exists() and
                    not L.OEWS_STATE_XLSX.exists(), reason="OEWS research file not present")
def test_state_staffing_shares_sum_to_one():
    s = L.oews_state_staffing()
    g = s.groupby(["state", "line"])
    assert np.allclose(g.w.sum(), 1.0)
    assert ((g.covered.first() >= 0) & (g.covered.first() <= 1)).all()


def test_qcew_naics2022_codes_keep_line_code_counts():
    """QCEW switched to NAICS 2022 in 2022 (511 -> 513, 515 -> 516); the extra codes keep each BEA
    line's code count, so the all-codes-present rule in cells() still applies year by year."""
    for line, codes in L.QCEW_NAICS2022_CODES.items():
        assert len(codes) == len(L.LINES[line][1])
    assert L.QCEW_NAICS2022_CODES[46] == ["513"] and L.QCEW_NAICS2022_CODES[48] == ["516", "517"]


@pytest.mark.skipif(not (L.frozen() and (L.INTERIM / "qcew_state_private_post.parquet").exists()),
                    reason="needs the post-freeze QCEW cache")
def test_qcew_naics2022_codes_never_overlap_2017_codes_and_lines_survive():
    q = L.qcew_state_private(2009)
    yrs = lambda code: set(q.year[q.industry_code == code])
    assert max(yrs("511")) <= 2021 and max(yrs("515")) <= 2021
    assert min(yrs("513")) >= 2022 and min(yrs("516")) >= 2022
    c, _ = L.cells(first_year=2009, last_year=2025, mask_last=2025)
    n = c.line.value_counts()
    assert n.get(46, 0) >= 45 and n.get(48, 0) >= 45


@pytest.mark.skipif(not (L.frozen() and _have("ces_state_post")), reason="needs the post-freeze CES pull")
def test_ces_post_pull_covers_quarterly_window_and_seasonals_use_2014_19():
    c = L.ces_state()
    assert c.year.min() == 2014 and (c.year.max(), c[c.year == c.year.max()].month.max()) >= (2025, 9)
    p = L.quarterly_state_panel()
    have = set(zip(p.year, p.quarter))
    assert all((y, q) in have for y, q in [(2023, 4), (2024, 1), (2024, 2), (2024, 3), (2024, 4),
                                           (2025, 1), (2025, 2), (2025, 3)])
