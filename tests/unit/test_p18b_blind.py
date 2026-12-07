"""P18b blind rule: outcome loaders never return a year after 2022 (author, 2026-12-07).

Assertions only; no outcome value is printed. Tests needing raw files skip when they are absent.
"""
import io
import zipfile

import pandas as pd
import pytest

from ailabor.analysis import p18b_load as L


def _have(source, base=L.P18B):
    try:
        L.io.latest_pull(source, base)
        return True
    except FileNotFoundError:
        return False


def test_year_filter_drops_post_2022_columns():
    for c in ("2022", "2022:Q4", "GeoFIPS", "LineCode", "Description"):
        assert L._year_ok(c)
    for c in ("2023", "2025", "2023:Q1", "2026:Q2"):
        assert not L._year_ok(c)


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


def test_blind_helper():
    d = pd.DataFrame({"year": [2021, 2022, 2023, 2025], "v": [1, 2, 3, 4]})
    assert L._blind(d).year.max() <= 2022


@pytest.mark.skipif(not _have("bea_sagdp"), reason="SAGDP raw file not present")
def test_sagdp_loader_returns_no_year_after_2022():
    assert L.sagdp_real().year.max() <= 2022


@pytest.mark.skipif(not _have("bea_sqgdp"), reason="SQGDP raw file not present")
def test_sqgdp_loader_returns_no_year_after_2022():
    assert L.sqgdp_real_private().year.max() <= 2022


@pytest.mark.skipif(not _have("ces_state"), reason="CES raw files not present")
def test_ces_loader_returns_no_year_after_2022():
    assert L.ces_state().year.max() <= 2022


@pytest.mark.skipif(not (L.INTERIM / "qcew_state_private.parquet").exists() and
                    not _have("qcew_annual"), reason="QCEW files not present")
def test_qcew_loader_returns_no_year_after_2022():
    assert L.qcew_state_private().year.max() <= 2022
