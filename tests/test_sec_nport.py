"""Form N-PORT: staging the data set tables, flows, CUSIP/ISIN mapping, known dates, FIT."""

from __future__ import annotations

import io
import zipfile
from datetime import date

import polars as pl
import pytest

from veyra.sec import nport as N

A1, A2 = "0000000001-20-000001", "0000000001-20-000002"


def _tsv(header: list[str], rows: list[list[str]]) -> str:
    return "\n".join("\t".join(r) for r in [header, *rows]) + "\n"


@pytest.fixture
def dataset_zip(tmp_path):
    flows = [f"{k}_FLOW_MON{m}" for m in (1, 2, 3) for k in ("SALES", "REINVESTMENT", "REDEMPTION")]
    info_cols = ["ACCESSION_NUMBER", "SERIES_NAME", "SERIES_ID", "SERIES_LEI", "TOTAL_ASSETS",
                 "NET_ASSETS", *flows]  # fmt: skip
    tables = {
        "SUBMISSION.tsv": _tsv(
            [
                "ACCESSION_NUMBER",
                "FILING_DATE",
                "FILE_NUM",
                "SUB_TYPE",
                "REPORT_ENDING_PERIOD",
                "REPORT_DATE",
                "IS_LAST_FILING",
            ],
            [
                [A1, "27-MAY-2020", "", "NPORT-P", "31-DEC-2020", "31-MAR-2020", "N"],
                [A2, "28-AUG-2020", "", "NPORT-P", "31-DEC-2020", "30-JUN-2020", "N"],
            ],
        ),  # fmt: skip
        "REGISTRANT.tsv": _tsv(
            ["ACCESSION_NUMBER", "CIK", "REGISTRANT_NAME"],
            [[A1, "0000000001", "Trust"], [A2, "0000000001", "Trust"]],
        ),
        "FUND_REPORTED_INFO.tsv": _tsv(
            info_cols,
            [
                [A1, "Fund", "S000000001", "", "1100", "1000", *["10", "0", "5"] * 3],
                [
                    A2,
                    "Fund",
                    "S000000001",
                    "",
                    "1300",
                    "1200",
                    "100",
                    "10",
                    "10",
                    "0",
                    "0",
                    "100",
                    "50",
                    "0",
                    "0",
                ],
            ],
        ),  # fmt: skip
        "MONTHLY_TOTAL_RETURN.tsv": _tsv(
            [
                "ACCESSION_NUMBER",
                "MONTHLY_TOTAL_RETURN_ID",
                "CLASS_ID",
                "MONTHLY_TOTAL_RETURN1",
                "MONTHLY_TOTAL_RETURN2",
                "MONTHLY_TOTAL_RETURN3",
            ],
            [[A2, "1", "C1", "1.0", "2.0", "3.0"], [A2, "2", "C2", "3.0", "2.0", "1.0"]],
        ),  # fmt: skip
        "FUND_REPORTED_HOLDING.tsv": _tsv(
            [
                "ACCESSION_NUMBER",
                "HOLDING_ID",
                "ISSUER_NAME",
                "ISSUER_TITLE",
                "ISSUER_CUSIP",
                "BALANCE",
                "UNIT",
                "CURRENCY_CODE",
                "CURRENCY_VALUE",
                "PERCENTAGE",
                "PAYOFF_PROFILE",
                "ASSET_CAT",
                "INVESTMENT_COUNTRY",
            ],
            [
                [
                    A1,
                    "1",
                    "Apple",
                    "COM",
                    "37833100",
                    "10",
                    "NS",
                    "USD",
                    "2500",
                    "2.5",
                    "Long",
                    "EC",
                    "US",
                ],
                [
                    A1,
                    "2",
                    "Apple",
                    "COM",
                    "000000000",
                    "4",
                    "NS",
                    "USD",
                    "1000",
                    "1.0",
                    "Long",
                    "EC",
                    "US",
                ],
                [
                    A1,
                    "3",
                    "UST",
                    "BOND",
                    "912828XX1",
                    "100",
                    "PA",
                    "USD",
                    "100",
                    "0.1",
                    "Long",
                    "DBT",
                    "US",
                ],
                [
                    A2,
                    "4",
                    "Apple",
                    "COM",
                    "037833100",
                    "12",
                    "NS",
                    "USD",
                    "3600",
                    "3.0",
                    "Long",
                    "EC",
                    "US",
                ],
            ],
        ),  # fmt: skip
        "IDENTIFIERS.tsv": _tsv(
            ["HOLDING_ID", "IDENTIFIERS_ID", "IDENTIFIER_ISIN", "IDENTIFIER_TICKER"],
            [["2", "1", "US0378331005", "AAPL"], ["3", "2", "US912828XX10", ""]],
        ),
    }
    path = tmp_path / "2020q2_nport.zip"
    with zipfile.ZipFile(path, "w") as z:
        for name, text in tables.items():
            z.writestr(name, text)
    return path


@pytest.fixture
def staged(dataset_zip, tmp_path, monkeypatch):
    for name, sub in [("RAW_DIR", "raw"), ("STAGE_DIR", "stage")]:
        monkeypatch.setattr(N, name, tmp_path / sub)
    for name, f in [("FUNDS_PATH", "funds"), ("FLOWS_PATH", "flows")]:
        monkeypatch.setattr(N, name, tmp_path / f"{f}.parquet")
    monkeypatch.setattr(N, "HOLDINGS_DIR", tmp_path / "holdings")
    (tmp_path / "raw").mkdir()
    dataset_zip.rename(tmp_path / "raw" / dataset_zip.name)
    assert N.stage() == ["2020q2"]
    assert not (tmp_path / "raw" / dataset_zip.name).exists()  # zip removed once staged
    assert N.stage() == []  # idempotent
    return tmp_path


def test_stage_tables(staged):
    info = pl.read_parquet(staged / "stage" / "2020q2_info.parquet").sort("accn")
    assert info["report_date"].to_list() == [date(2020, 3, 31), date(2020, 6, 30)]
    assert info["filed"][0] == date(2020, 5, 27)
    assert info.filter(pl.col("accn") == A2)["ret_mon1"][0] == 2.0  # median over classes
    h = pl.read_parquet(staged / "stage" / "2020q2_holdings.parquet").sort("holding_id")
    assert h["holding_id"].to_list() == ["1", "2", "4"]  # the bond is not EC/NS
    assert h["cusip"].to_list() == ["037833100", "000000000", "037833100"]
    assert h["isin_cusip"].to_list() == [None, "037833100", None]


def test_funds_flows_known(staged):
    sess = pl.Series([date(2020, 5, 27), date(2020, 5, 28), date(2020, 8, 28), date(2020, 8, 31)])
    f = N.build_funds(sess)
    assert f.sort("accn")["known"].to_list() == [date(2020, 5, 28), date(2020, 8, 31)]
    fl = N.build_flows(f).sort("month")
    assert fl["month"].to_list() == [date(2020, m, d) for m, d in
                                     [(1, 31), (2, 29), (3, 31), (4, 30), (5, 31), (6, 30)]]  # fmt: skip
    q2 = fl.filter(pl.col("accn") == A2)
    assert q2["net_flow"].to_list() == [100.0, -100.0, 50.0]
    # flows of Q2 are scaled by the previous report's (March) net assets
    assert q2["prev_net_assets"].to_list() == [1000.0] * 3
    assert q2["flow_rate"].to_list() == pytest.approx([0.1, -0.1, 0.05])
    assert fl.filter(pl.col("accn") == A1)["flow_rate"].null_count() == 3  # no earlier report
    assert q2["net_assets"].to_list() == [None, None, 1200.0]


def test_known_after_beyond_bars():
    sess = pl.Series([date(2020, 1, 2), date(2020, 1, 3)])
    out = pl.DataFrame({"d": [date(2020, 1, 2), date(2020, 1, 3), date(2020, 1, 10)]}).select(
        N.known_after(pl.col("d"), sess)
    )
    # 2020-01-03 is the last bar: the calendar takes over (Monday 6 January)
    assert out["d"].to_list() == [date(2020, 1, 3), date(2020, 1, 6), date(2020, 1, 13)]


def test_map_holdings_by_cusip_then_isin():
    h = pl.DataFrame(
        {
            "cusip": ["037833100", "000000000", "037833100"],
            "isin_cusip": [None, "037833100", None],
            "report_date": [date(2020, 3, 31), date(2020, 3, 31), date(2021, 3, 31)],
        }
    )
    iv = pl.DataFrame(
        {"cusip": ["037833100"], "security_id": ["AAPL@2004-01-02"],
         "from_period": [date(2013, 6, 30)], "to_period": [date(2020, 12, 31)]}
    )  # fmt: skip
    m = N.map_holdings(h, iv)
    assert m["map_key"].to_list() == ["cusip", "isin_cusip"]  # 2021 is outside the interval


def test_effective_filings_and_flow_pressure(staged, monkeypatch):
    sess = pl.Series([date(2020, 5, 28), date(2020, 8, 31), date(2020, 9, 1)])
    f = N.build_funds(sess)
    N.build_flows(f)
    # holdings of the March report, already mapped
    hold = pl.DataFrame(
        {
            "accn": [A1] * 2, "series_id": ["S000000001"] * 2,
            "report_date": [date(2020, 3, 31)] * 2, "known": [date(2020, 5, 28)] * 2,
            "filed": [date(2020, 5, 27)] * 2, "security_id": ["AAPL"] * 2,
            "shares": [10.0, 5.0], "value": [2500.0, 1250.0], "payoff": ["Long"] * 2,
        }
    )  # fmt: skip
    (staged / "holdings").mkdir()
    hold.write_parquet(staged / "holdings" / "2020q2.parquet")
    fit = N.flow_pressure(min_funds=1).sort("month")
    assert fit["month"].to_list() == [date(2020, 4, 30), date(2020, 5, 31), date(2020, 6, 30)]
    assert fit["fit"].to_list() == pytest.approx([0.1, -0.1, 0.05])
    assert fit["known"].to_list() == [date(2020, 8, 31)] * 3
    assert fit["fund_shares"].to_list() == [15.0] * 3  # two lots of one stock are summed
    assert N.flow_pressure(asof=date(2020, 8, 28), min_funds=1).height == 0  # Q2 not known yet
    eff = N.effective_filings(f, date(2020, 6, 1))
    assert eff["accn"].to_list() == [A1]


# ------------------------------------------------------------------------------- downloads


def _corrupt_zip() -> bytes:
    """A complete zip with one flipped byte inside a stored member: only the CRC tells."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr("a.tsv", "x" * 100)
    body = buf.getvalue()
    i = body.index(b"x" * 100) + 50
    return body[:i] + b"y" + body[i + 1 :]


def test_check_zip_raises_on_a_bad_member_or_a_cut_file():
    from veyra.sec.client import check_zip

    bad = _corrupt_zip()
    assert zipfile.ZipFile(io.BytesIO(bad)).testzip() == "a.tsv"  # returned, not raised
    with pytest.raises(zipfile.BadZipFile, match="CRC error in u: a.tsv"):
        check_zip(io.BytesIO(bad), "u")
    with pytest.raises(zipfile.BadZipFile):
        check_zip(io.BytesIO(bad[:-40]), "u")


def _client(handler, **kw):
    import httpx

    from veyra.sec.client import SecClient

    return SecClient(user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler), **kw)


def test_stream_zip_never_keeps_a_corrupt_file(tmp_path):
    import httpx

    path = tmp_path / "2020q1.zip"
    with (
        _client(lambda r: httpx.Response(200, content=_corrupt_zip()), max_retries=0) as c,
        pytest.raises(zipfile.BadZipFile),
    ):
        c.stream_zip("https://x/u.zip", path)
    assert list(tmp_path.iterdir()) == []  # ``download`` skips a quarter whose zip exists


def test_stream_zip_asks_again_for_a_corrupt_file(tmp_path, monkeypatch):
    import httpx

    from veyra.sec.client import SecClient

    monkeypatch.setattr(SecClient, "_sleep", staticmethod(lambda *a: None))
    good = io.BytesIO()
    with zipfile.ZipFile(good, "w") as z:
        z.writestr("a.tsv", "x")
    answers = [httpx.Response(200, content=_corrupt_zip()), httpx.Response(503),
               httpx.Response(200, content=good.getvalue())]  # fmt: skip
    path = tmp_path / "2020q1.zip"
    with _client(lambda r: answers.pop(0)) as c:
        assert c.stream_zip("https://x/u.zip", path) == len(good.getvalue())
    assert [p.name for p in tmp_path.iterdir()] == ["2020q1.zip"]


def test_get_bytes_stops_at_max_bytes_and_retries_a_broken_read(monkeypatch):
    import httpx

    from veyra.sec.client import NotFound, SecClient

    monkeypatch.setattr(SecClient, "_sleep", staticmethod(lambda *a: None))
    sent = []

    class Body(httpx.SyncByteStream):
        def __init__(self, broken):
            self.broken = broken

        def __iter__(self):
            for i in range(100):
                if self.broken and i == 1:
                    raise httpx.ReadError("dropped")
                sent.append(i)
                yield b"x" * 10

    bodies = [Body(True), Body(False)]
    with _client(lambda r: httpx.Response(200, stream=bodies.pop(0))) as c:
        assert c.get_bytes("https://x/a", max_bytes=25) == b"x" * 25
    assert sent == [0, 0, 1, 2]  # the rest of the document is never read
    with _client(lambda r: httpx.Response(404)) as c, pytest.raises(NotFound):
        c.get_bytes("https://x/a", max_bytes=25)
