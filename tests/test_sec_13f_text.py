"""Tests for veyra.sec.holdings13f_text (no network: synthetic filings, MockTransport)."""

from __future__ import annotations

import gzip
import json
from datetime import UTC, date, datetime

import httpx
import polars as pl
import pytest

from veyra.sec import holdings13f_text as t
from veyra.sec.client import SecClient

HEADER = """<SEC-DOCUMENT>{acc}.txt : 20090514
<SEC-HEADER>{acc}.hdr.sgml : 20090514
<ACCEPTANCE-DATETIME>{accepted}
ACCESSION NUMBER:		{acc}
CONFORMED SUBMISSION TYPE:	{form}
PUBLIC DOCUMENT COUNT:		1
CONFORMED PERIOD OF REPORT:	20090331
FILED AS OF DATE:		20090514
FILER:
	COMPANY DATA:
		COMPANY CONFORMED NAME:			EXAMPLE CAPITAL MANAGEMENT LLC
		CENTRAL INDEX KEY:			0001234567
	FILING VALUES:
		FORM TYPE:		{form}
		SEC FILE NUMBER:	028-99999
</SEC-HEADER>
"""

COVER = """
Check here if Amendment [{amend}]; Amendment Number: {amend_no}
This Amendment (Check only one.):       [{restate}]   is a restatement.
                                        [{new}]   adds new holdings entries.
Report Type (Check only one.):
[X]   13F HOLDINGS REPORT.
[ ]   13F NOTICE.
Report Summary:
Number of Other Included Managers:                    0
Form 13F Information Table Entry Total:              {entries}
Form 13F Information Table Value Total:           $ {total}
                                                 (thousands)
List of Other Included Managers:
None
"""

TEXT_TABLE = """<TABLE>
<CAPTION>
                                                  VALUE    SHRS OR  SH/ PUT/ INVESTMENT OTHER     VOTING AUTHORITY
NAME OF ISSUER          TITLE OF CLASS   CUSIP     (X$1000) PRN AMT  PRN CALL DISCRETION MANAGERS  SOLE  SHARED  NONE
<S>                     <C>              <C>       <C>      <C>      <C> <C>  <C>        <C>       <C>   <C>     <C>
APPLE INC               COM              037833100     1000    10000 SH       SOLE                 10000      0      0
                                                         500     5000 SH       DEFINED    01         5000      0      0
MICROSOFT CORP          COM              594918 10 4    2000   100000 SH       SOLE                100000      0      0
MBNA CORP SEE CUSIP 060505104 OPT        88579Y101       300     1000 SH  CALL SOLE                  1000      0      0
EXXON MOBIL CORP        COM              30231G102
                                                       4000    50000 SH       SOLE                 50000      0      0
3 COM CORP              CMN              885535904        49     9400 SH  CALL SOLE                  9400      0      0
                                                       7849
</TABLE>
"""


def submission(table: str, total: int, entries: int, form: str = "13F-HR",
               accepted: str = "20090514153012", restate: str = " ", new: str = " ",
               amend: str = " ", amend_no: str = "__", html: str | None = None) -> str:  # fmt: skip
    acc = "0001234567-09-000001"
    docs = (
        "<DOCUMENT>\n<TYPE>"
        + form
        + "\n<SEQUENCE>1\n<FILENAME>a.txt\n<TEXT>\n"
        + COVER.format(
            entries=entries,
            total=f"{total:,}",
            restate=restate,
            new=new,
            amend=amend,
            amend_no=amend_no,
        )  # fmt: skip
        + table
        + "</TEXT>\n</DOCUMENT>\n"
    )
    if html is not None:
        docs += (
            "<DOCUMENT>\n<TYPE>INFORMATION TABLE\n<SEQUENCE>2\n<FILENAME>b.htm\n<TEXT>\n"
            + html
            + "</TEXT>\n</DOCUMENT>\n"
        )
    return HEADER.format(acc=acc, accepted=accepted, form=form) + docs + "</SEC-DOCUMENT>\n"


# --------------------------------------------------------------------------------------------
# CUSIPs and rows
# --------------------------------------------------------------------------------------------


def test_cusip_valid_needs_check_digit_and_digits():
    assert t.cusip_valid("037833100")
    assert not t.cusip_valid("037833101")
    assert not t.cusip_valid("ABCDEFGH0")  # too few digits even if it checked out


def test_find_cusip_forms():
    assert t.find_cusip("APPLE INC COM 037833100 1,000 10,000 SH")[0] == "037833100"
    assert t.find_cusip("MICROSOFT COM 594918 10 4 2,000 SH")[0] == "594918104"
    assert t.find_cusip("MICROSOFT COM 594918-10-4 2,000 SH")[0] == "594918104"
    # a CUSIP in the name loses to the one followed by the value
    line = "MBNA CORP SEE CUSIP 060505104 OPTIONS 88579Y101 679 25000 SH CALL"
    assert t.find_cusip(line)[0] == "88579Y101"
    # spreadsheet dropped the leading zeros: only in an HTML cell
    cells = ["AT&T INC", "COM", "206R102", "237", "7,060", "SH"]
    assert t.find_cusip(" | ".join(cells), cells)[0] == "00206R102"
    assert t.find_cusip("AT&T INC COM 206R102 237 7,060 SH") is None


def test_row_fields_split_glued_value_and_shares():
    toks = ["185921725426941SH", "DEFINED", "01", "25426941", "0", "0"]
    f = t._row_fields(toks)
    assert (f["n1"], f["n2"]) == (1859217.0, 25426941.0)
    assert f["discretion"] == "DFND" and f["vote_sole"] == 25426941
    # no voting evidence: dropped rather than guessed
    assert t._row_fields(["185921725426941SH", "SOLE"]) is None


def test_parse_text_table():
    raw = submission(TEXT_TABLE, total=7849, entries=6)
    rec, rows = t.parse_submission(raw)
    by = {(r["cusip"], r["value_filed"]): r for r in rows}
    assert rec["table_value_filed"] == 7849 and rec["table_entries"] == 6
    assert rec["cover_unit"] == "thousands"
    assert rec["report_type"] == "13F HOLDINGS REPORT"
    assert rec["accepted_et"] == datetime(2009, 5, 14, 15, 30, 12)
    assert rec["period"] == date(2009, 3, 31)
    # continuation line under APPLE is a second row of the same security
    assert by[("037833100", 500.0)]["discretion"] == "DFND"
    assert by[("037833100", 500.0)]["issuer"] == "APPLE INC"
    # spaced CUSIP, wrapped numbers
    assert by[("594918104", 2000.0)]["shares"] == 100000
    assert by[("30231G102", 4000.0)]["shares"] == 50000
    # option row with a made-up CUSIP is kept for totals but flagged
    opt = by[("885535904", 49.0)]
    assert opt["put_call"] == "CALL" and not opt["cusip_checked"]
    assert by[("88579Y101", 300.0)]["put_call"] == "CALL"
    assert rec["rows_parsed"] == 6
    assert rec["parse_ratio"] == pytest.approx(1.0)


def test_short_cusips_without_check_digit_when_systematic():
    lines = "\n".join(
        f"{n:<30}COMMON   {c}  {v:>10}          {s:<11} defined     1,2         {s}      0"
        for n, c, v, s in [
            ("AAR CORP", "00036110", "24920", "875"),
            ("AFLAC INC", "00105510", "1088535.6", "24120"),
            ("AT&T INC", "00206R10", "2186887.04", "80876"),
            ("ABBOTT LABS", "00282410", "297290", "7000"),
        ]
    )
    rec, rows = t.parse_submission(submission(lines + "\n", total=3597633, entries=4))
    assert [r["cusip"] for r in rows] == ["000361105", "001055102", "00206R102", "002824100"]
    assert rows[1]["value_filed"] == pytest.approx(1088535.6)
    # a single such line is not enough evidence
    rec, rows = t.parse_submission(submission(lines.splitlines()[0] + "\n", 24920, 1))
    assert rows == []


HTML = """<html><body><p>Form 13F Information Table</p>
<table>
<tr><th>Name</th><th>Class</th><th>CUSIP</th><th>Value</th><th>Shares</th><th>SH/PRN</th>
<th>Disc</th><th>Sole</th><th>Shared</th><th>None</th></tr>
<tr><td>APPLE INC</td><td>COM</td><td>037833100</td><td>1,000</td><td>10,000</td><td>SH</td>
<td>SOLE</td><td>10,000</td><td>0</td><td>0</td></tr>
<tr><td>AT&amp;T INC</td><td>COM</td><td>206R102</td><td>$ 237</td><td>7,060</td><td>SH</td>
<td>SOLE</td><td>7,060</td><td>0</td><td>0</td></tr>
</table></body></html>
"""


def test_parse_html_table():
    raw = submission("", total=1237, entries=2, html=HTML)
    rec, rows = t.parse_submission(raw)
    assert rec["doc_format"] == "html+text"
    assert [(r["cusip"], r["value_filed"], r["shares"]) for r in rows] == [
        ("037833100", 1000.0, 10000),
        ("00206R102", 237.0, 7060),
    ]
    assert rows[1]["issuer"] == "AT&T INC" and rows[1]["title"] == "COM"
    assert rec["parse_ratio"] == pytest.approx(1.0)


def test_same_table_in_text_and_html_counted_once():
    table = (
        "APPLE INC     COM   037833100   1,000   10,000 SH  SOLE   10,000  0  0\n"
        "AT&T INC      COM   00206R102     237    7,060 SH  SOLE    7,060  0  0\n"
    )
    rec, rows = t.parse_submission(submission(table, total=1237, entries=2, html=HTML))
    assert rec["rows_parsed"] == 2 and rec["parse_ratio"] == pytest.approx(1.0)


def test_swapped_columns_detected_from_cover_total():
    table = (
        "APPLE INC     COM   037833100   10,000   1,000 SH  SOLE\n"
        "AT&T INC      COM   00206R102    7,060     237 SH  SOLE\n"
    )
    rec, rows = t.parse_submission(submission(table, total=1237, entries=2))
    assert rec["swapped"] and rows[0]["value_filed"] == 1000.0 and rows[0]["shares"] == 10000


def test_amendment_cover_and_cover_unit_annotation():
    table = "APPLE INC  COM  037833100  1,000  10,000 SH SOLE\n"
    raw = submission(table, 1000, 1, form="13F-HR/A", amend="X", amend_no="1", new="X")
    rec, _ = t.parse_submission(raw)
    assert rec["amendment_type"] == "NEW HOLDINGS" and rec["amendment_no"] == 1
    raw = submission(table, 1000, 1, form="13F-HR/A", amend="X", amend_no="2", restate="x")
    assert t.parse_submission(raw)[0]["amendment_type"] == "RESTATEMENT"
    # "(x$1000)" before the number is a unit, not the total
    rec = t._cover("FORM 13F INFORMATION TABLE VALUE TOTAL (X$1000): 323,311\n")
    assert rec["table_value_filed"] == 323311 and rec["cover_unit"] == "thousands"
    rec = t._cover("VALUE TOTAL:\n\nLIST OF OTHER INCLUDED MANAGERS: 9\n")
    assert "table_value_filed" not in rec


# --------------------------------------------------------------------------------------------
# Listing, plan, fetch
# --------------------------------------------------------------------------------------------

MASTER = b"""Description:           Master Index of EDGAR Dissemination Feed
CIK|Company Name|Form Type|Date Filed|Filename
--------------------------------------------------------------------------------
1000097|KINGDON CAPITAL MANAGEMENT LLC|13F-HR|2004-02-13|edgar/data/1000097/0000919574-04-000574.txt
1000097|KINGDON CAPITAL MANAGEMENT LLC|10-K|2004-02-13|edgar/data/1000097/0000919574-04-000575.txt
1000242|GABRIEL CAPITAL CORP|13F-HR/A|20040217|edgar/data/1000242/0001125282-04-000549.txt
"""


def test_parse_index():
    df = t.parse_index(MASTER)
    assert df["accession"].to_list() == ["0000919574-04-000574", "0001125282-04-000549"]
    assert df["filed"].to_list() == [date(2004, 2, 13), date(2004, 2, 17)]
    assert df["form"].to_list() == ["13F-HR", "13F-HR/A"]


def _paths(monkeypatch, tmp_path):
    monkeypatch.setattr(t, "RAW", tmp_path)
    monkeypatch.setattr(t, "INDEX_DIR", tmp_path / "full-index")
    monkeypatch.setattr(t, "DOCS_DIR", tmp_path / "filings")
    monkeypatch.setattr(t, "MISSING_LOG", tmp_path / "missing.jsonl")


def test_download_index_falls_back_to_daily(monkeypatch, tmp_path):
    _paths(monkeypatch, tmp_path)
    monkeypatch.setattr(t, "quarters", lambda: iter([(2012, 2)]))
    stub = MASTER.split(b"\n1000097")[0] + b"\n"
    day = MASTER.replace(b"2004-02-13", b"20120515")
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(req.url.path)
        if req.url.path.endswith("full-index/2012/QTR2/master.gz"):
            return httpx.Response(200, content=gzip.compress(stub))
        if req.url.path.endswith("index.json"):
            items = [{"name": "master.20120515.idx"}, {"name": "form.20120515.idx"}]
            return httpx.Response(200, json={"directory": {"item": items}})
        if req.url.path.endswith("master.20120515.idx"):
            return httpx.Response(200, content=day)
        return httpx.Response(404)

    with SecClient(user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler)) as c:
        t.download_index(c)
        n = len(calls)
        t.download_index(c)  # on disk: nothing fetched again
    assert len(calls) == n == 3
    df = pl.concat(
        [t.parse_index(gzip.decompress(p.read_bytes())) for p in sorted(t.INDEX_DIR.iterdir())]
    )
    assert df.height == 2 and date(2012, 5, 15) in df["filed"].to_list()


def test_plan_orders_probes_then_largest(monkeypatch):
    lst = pl.DataFrame(
        {
            "filer_cik": [1, 1, 2, 3, 3],
            "filer_name": ["a", "a", "b", "c", "c"],
            "form": ["13F-HR", "13F-HR", "13F-HR", "13F-HR", "13F-HR/A"],
            "filed": [
                date(2005, 2, 1),
                date(2005, 5, 1),
                date(2006, 2, 1),
                date(2007, 2, 1),
                date(2007, 3, 1),
            ],  # fmt: skip
            "accession": ["a1", "a2", "b1", "c1", "c2"],
            "path": ["p"] * 5,
        }
    ).with_columns(pl.col("filer_cik").cast(pl.Int32))
    xml = pl.DataFrame(
        {
            "filer_cik": [1, 2],
            "form": ["13F-HR"] * 2,
            "scale_suspect": [False] * 2,
            "period": [date(2013, 6, 30)] * 2,
            "value_total": [1e9, 5e9],
        }  # fmt: skip
    )
    empty = pl.DataFrame(schema=t.FILING_SCHEMA)
    sizes = t.filer_sizes(lst, xml, empty)
    q = t.plan(lst, sizes, top=1)
    # probe: the latest original of the unsized filer 3; then filer 2 (largest), then 1
    assert q.filter(pl.col("step") == 1)["accession"].to_list() == ["c1"]
    assert q.filter(pl.col("step") == 2)["accession"].to_list() == ["b1"]
    assert q.filter(pl.col("step") == 3)["accession"].to_list() == ["a1", "a2"]
    assert q.filter(pl.col("step") == 4)["accession"].to_list() == ["c2"]


def test_fetch_resumable_and_records_missing(monkeypatch, tmp_path):
    _paths(monkeypatch, tmp_path)
    q = pl.DataFrame(
        {
            "accession": ["x-1", "x-2", "x-3"],
            "filed": [date(2009, 5, 14)] * 3,
            "path": [f"edgar/data/1/x-{i}.txt" for i in (1, 2, 3)],
        }  # fmt: skip
    )
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(req.url.path)
        if req.url.path.endswith("x-1.txt"):
            return httpx.Response(200, content=b"<SEC-DOCUMENT>hello")
        if req.url.path.endswith("x-3.txt"):
            return httpx.Response(403)  # not retried, not recorded: asked again next run
        return httpx.Response(404)

    with SecClient(user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler)) as c:
        s = t.fetch(q, client=c)
        assert (s["fetched"], s["missing"], s["failed"]) == (1, 1, 1)
        s = t.fetch(q, client=c)
        assert (s["fetched"], s["missing"], s["failed"]) == (0, 0, 1)
    assert len(calls) == 4
    p = t.raw_path("x-1", date(2009, 5, 14))
    assert p.parent.name == "2009Q2" and gzip.decompress(p.read_bytes()) == b"<SEC-DOCUMENT>hello"
    assert json.loads(t.MISSING_LOG.read_text().strip())["accession"] == "x-2"


# --------------------------------------------------------------------------------------------
# Point in time
# --------------------------------------------------------------------------------------------


def _sessions() -> pl.Series:
    from veyra.qa.nyse_calendar import is_session

    days = pl.date_range(date(2005, 11, 1), date(2005, 11, 30), eager=True)
    return pl.Series([d for d in days if is_session(d)], dtype=pl.Date)


def test_known_dates_from_acceptance():
    f = pl.DataFrame(
        {
            "accepted_et": [
                datetime(2005, 11, 9, 15, 29),  # before 15:30 ET: same session
                datetime(2005, 11, 9, 15, 31),  # after: next session
                datetime(2005, 11, 10, 18, 50),  # Veterans Day next: EDGAR filing date 14th
                datetime(2005, 11, 4, 18, 0),  # Friday evening: Monday
                None,  # no acceptance time: first session after the filing date
            ],
            "filed": [
                date(2005, 11, 9),
                date(2005, 11, 9),
                date(2005, 11, 14),
                date(2005, 11, 7),
                date(2005, 11, 9),
            ],  # fmt: skip
        }
    )
    out = t.known_dates(f, _sessions())
    assert out["known"].to_list() == [
        date(2005, 11, 9), date(2005, 11, 10), date(2005, 11, 14), date(2005, 11, 7),
        date(2005, 11, 10),
    ]  # fmt: skip
    assert out["accepted"][0] == datetime(2005, 11, 9, 20, 29, tzinfo=UTC)
    assert out["known_source"].to_list()[-1] == "filing_date"


def test_infer_amendment_types():
    f = pl.DataFrame(
        {
            "accession": ["o", "a1", "a2", "a3"],
            "filer_cik": [1, 1, 1, 1],
            "period": [date(2008, 3, 31)] * 4,
            "form": ["13F-HR", "13F-HR/A", "13F-HR/A", "13F-HR/A"],
            "known": [date(2008, 5, 15), date(2008, 6, 1), date(2008, 7, 1), date(2008, 8, 1)],
            "rows_parsed": [100, 90, 3, 5],
            "amendment_type": [None, None, None, "RESTATEMENT"],
        }
    )
    out = t.infer_amendment_types(f).sort("accession")
    got = dict(zip(out["accession"], out["amendment_type"], strict=True))
    assert got == {"a1": "RESTATEMENT", "a2": "NEW HOLDINGS", "a3": "RESTATEMENT", "o": None}
    src = dict(zip(out["accession"], out["amendment_type_source"], strict=True))
    assert src == {"a1": "inferred", "a2": "inferred", "a3": "cover", "o": None}


def test_parse_quality_classes():
    f = pl.DataFrame(
        {
            "error": [None, None, None, None, None, "boom"],
            "rows_parsed": [10, 10, 10, 10, 0, 0],
            "table_value_filed": [100, 100, 100, 100, 100, None],
            "parse_ratio": [1.0, 0.97, 1000.0, 0.5, 0.0, None],
        }
    )
    assert f.select(t.parse_quality().alias("q"))["q"].to_list() == [
        "match", "close", "unit_mismatch", "partial", "no_rows", "error",
    ]  # fmt: skip


def test_report_periods_never_after_filing():
    f = pl.DataFrame(
        {
            "period": [
                date(2008, 12, 31),
                date(2005, 2, 14),
                date(2009, 10, 30),
                date(2005, 3, 31),
                date(2013, 6, 30),
            ],
            "period_cover": [None, None, None, date(2004, 12, 31), None],
            "filed": [
                date(2009, 2, 10),
                date(2005, 2, 15),
                date(2009, 11, 24),
                date(2005, 2, 10),
                date(2013, 6, 1),
            ],
        },  # fmt: skip
        schema_overrides={"period_cover": pl.Date},
    )
    out = t.report_periods(f)
    assert out["period"].to_list() == [
        date(2008, 12, 31), date(2004, 12, 31), date(2009, 9, 30), date(2004, 12, 31),
        date(2013, 3, 31),
    ]  # fmt: skip
    assert out["period_source"].to_list() == [
        "header", "header_rolled_back", "header_rolled_back", "cover", "before_filing",
    ]  # fmt: skip
    assert out["period_filed"][1] == date(2005, 2, 14)


def test_cover_period():
    assert t._cover("REPORT FOR THE CALENDAR YEAR OR QUARTER ENDED: DECEMBER 31, 2004\n")[
        "period_cover"
    ] == date(2004, 12, 31)
    assert t._cover("QUARTER ENDED: 9/30/2008\n")["period_cover"] == date(2008, 9, 30)


def test_row_fields_drops_run_together_numbers():
    big = "1" + "0" * 79
    assert t._row_fields([big, "100", "SH", "SOLE", "100", "0", "0"]) is None
    assert t._row_fields(["5", "100", "SH", "SOLE", big, "0", "0"]) is None
    assert t._row_fields(["5", "100", "SH", "SOLE", "100", "0", "0"]) is not None
