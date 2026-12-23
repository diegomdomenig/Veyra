"""Schedule 13D/13G: candidate lists, download, header and cover-page parsing, flags, PIT."""

from __future__ import annotations

import gzip
import json
from datetime import UTC, date, datetime

import httpx
import polars as pl
import pytest

from veyra.sec import stakes as S
from veyra.sec.client import SecClient

HEADER = """<SEC-DOCUMENT>0000921895-20-000001.txt : 20200102
<SEC-HEADER>0000921895-20-000001.hdr.sgml : 20200102
<ACCEPTANCE-DATETIME>20200102163012
ACCESSION NUMBER:\t\t0000921895-20-000001
CONFORMED SUBMISSION TYPE:\t{form}
PUBLIC DOCUMENT COUNT:\t\t2
FILED AS OF DATE:\t\t20200102
GROUP MEMBERS:\t\tJEFFREY C. SMITH
GROUP MEMBERS:\t\tSTARBOARD VALUE LP

SUBJECT COMPANY:\t

\tCOMPANY DATA:\t
\t\tCOMPANY CONFORMED NAME:\t\t\tWIDGET CORP
\t\tCENTRAL INDEX KEY:\t\t\t0000012345

FILED BY:\t\t

\tCOMPANY DATA:\t
\t\tCOMPANY CONFORMED NAME:\t\t\tStarboard Value LP
\t\tCENTRAL INDEX KEY:\t\t\t0001517137
</SEC-HEADER>
"""

TEXT_13D = """<DOCUMENT>
<TYPE>SC 13D
<SEQUENCE>1
<TEXT>
                                  SCHEDULE 13D
                               (Amendment No. 2)*
                                  Widget Corp
                                (Name of Issuer)
                          Common Stock, $0.01 par value
                         (Title of Class of Securities)
                                    037833100
                                 (CUSIP Number)
                                December 23, 2019
             (Date of Event which Requires Filing of this Statement)
<PAGE>
1)   Names of Reporting Persons. I.R.S. Identification Nos. of above persons
     (entities only):  STARBOARD VALUE LP
2)   Check the Appropriate Box if a Member of a Group
6)   Citizenship or Place of Organization:   Delaware
     Number of                     7)  Sole Voting Power:            1,000,000
11)  Aggregate Amount Beneficially Owned by Each Reporting Person:   1,000,000
12)  Check if the Aggregate Amount in Row (11) Excludes Certain Shares
13)  Percent of Class Represented by Amount in Row (11):      9.9%
14)  Type of Reporting Person (See Instructions):  PN
1)   Names of Reporting Persons.
     JEFFREY C. SMITH
11)  Aggregate Amount Beneficially Owned by Each Reporting Person:   None (Item 5)
13)  Percent of Class Represented by Amount in Row (11) (See Item 5):  0%
14)  Type of Reporting Person:  IN
Item 4.   Purpose of Transaction.
The Reporting Persons intend to nominate a slate of director candidates for election at
the 2020 annual meeting. The Reporting Persons believe the Issuer should explore strategic
alternatives, including a sale of the Company. Except as set forth herein, the Reporting
Persons have no present plans or proposals which relate to any of the actions specified in
clauses (a) through (j) of Item 4 of Schedule 13D, including a change in management.
Item 5.   Interest in Securities of the Issuer.
(a) The Reporting Persons beneficially own 1,000,000 Shares.
</TEXT>
</DOCUMENT>
"""

HTML_13G = """<DOCUMENT>
<TYPE>SC 13G/A
<SEQUENCE>1
<TEXT>
<html><body>
<p>SCHEDULE 13G</p><p>(Amendment No. 11)</p>
<p>CUSIP No. 037833 10 0</p>
<table>
<tr><td>1</td><td>NAMES OF REPORTING PERSONS<br>I.R.S. IDENTIFICATION NO.</td></tr>
<tr><td></td><td>The Vanguard Group</td></tr>
<tr><td>9</td><td>AGGREGATE AMOUNT BENEFICIALLY OWNED BY EACH REPORTING PERSON</td>
<td>12,345,678</td></tr>
<tr><td>10</td><td>CHECK BOX IF THE AGGREGATE AMOUNT IN ROW (9) EXCLUDES</td></tr>
<tr><td>11</td><td>PERCENT OF CLASS REPRESENTED BY AMOUNT IN ROW 9</td><td>7.12&nbsp;%</td></tr>
<tr><td>12</td><td>TYPE OF REPORTING PERSON</td><td>IA</td></tr>
</table></body></html>
</TEXT>
</DOCUMENT>
"""

XML_13D = """<DOCUMENT>
<TYPE>SCHEDULE 13D/A
<SEQUENCE>1
<FILENAME>primary_doc.xml
<TEXT>
<XML>
<?xml version="1.0" encoding="UTF-8"?><edgarSubmission xmlns="http://www.sec.gov/edgar/schedule13D">
<formData><coverPageHeader><amendmentNo>3</amendmentNo><dateOfEvent>03/04/2025</dateOfEvent>
<issuerInfo><issuerCUSIP>037833100</issuerCUSIP></issuerInfo></coverPageHeader>
<reportingPersons><reportingPersonInfo><reportingPersonName>Fund LP</reportingPersonName>
<aggregateAmountOwned>2584047.00</aggregateAmountOwned><percentOfClass>6.7</percentOfClass>
<typeOfReportingPerson>IA</typeOfReportingPerson><typeOfReportingPerson>PN</typeOfReportingPerson>
</reportingPersonInfo></reportingPersons>
<items1To7><item4><transactionPurpose>The Reporting Persons have engaged in discussions with
the Board regarding board representation.</transactionPurpose></item4></items1To7>
</formData></edgarSubmission>
</XML>
</TEXT>
</DOCUMENT>
"""


def _sub(form: str, body: str) -> str:
    return HEADER.format(form=form) + body + "</SEC-DOCUMENT>\n"


# ------------------------------------------------------------------------------- parsing


def test_header_subject_and_filers():
    h = S.parse_header(HEADER.format(form="SC 13D"))
    assert h["form"] == "SC 13D"
    assert h["filed"] == date(2020, 1, 2)
    assert h["accepted_et"] == "20200102163012"
    assert (h["subject_name"], h["subject_cik"]) == ("WIDGET CORP", "0000012345")
    assert h["filer_ciks"] == ["0001517137"]
    assert h["group_members"] == ["JEFFREY C. SMITH", "STARBOARD VALUE LP"]


def test_text_13d_cover_pages_item4_and_flags():
    row, persons = S.parse_filing(_sub("SC 13D/A", TEXT_13D))
    assert row["schedule"] == "13D" and row["amendment"] and row["amendment_no"] == 2
    assert row["cusip"] == "037833100"
    assert row["event_date"] == date(2019, 12, 23)
    assert row["percent"] == pytest.approx(9.9) and row["shares"] == 1_000_000
    assert [p["percent"] for p in persons] == [9.9, 0.0]
    assert persons[1]["shares"] == 0.0  # "None (Item 5)" is zero, not 5
    assert persons[0]["name"] == "STARBOARD VALUE LP" and persons[0]["type"] == "PN"
    assert row["person_types"] == ["PN", "IN"]
    assert row["item4"].startswith("The Reporting Persons intend to nominate")
    assert row["flag_board"] and row["flag_strategic"] and row["flag_sale"]
    # "change in management" sits only in the (a)-(j) boilerplate sentence
    assert row["flag_management"] is False
    assert row["known_activist"]  # Starboard Value


def test_html_13g_cover_page():
    row, persons = S.parse_filing(_sub("SC 13G/A", HTML_13G))
    assert row["schedule"] == "13G" and row["amendment_no"] == 11
    assert row["percent"] == pytest.approx(7.12)
    assert row["shares"] == 12_345_678
    assert row["cusip"] == "037833100"
    assert persons[0]["name"].startswith("The Vanguard Group")
    assert row["flag_board"] is None  # flags are for 13D only


def test_xml_schedule():
    row, persons = S.parse_filing(_sub("SCHEDULE 13D/A", XML_13D))
    assert row["parse_method"] == "xml"
    assert row["percent"] == pytest.approx(6.7) and row["shares"] == 2_584_047
    assert row["person_types"] == ["IA", "PN"]
    assert row["amendment_no"] == 3 and row["event_date"] == date(2025, 3, 4)
    assert row["flag_board"] and row["flag_engagement"]


def test_value_parsers():
    assert S.parse_percent(" (See Item 5) 12.5 % 14") == 12.5
    assert S.parse_percent(": less than 1%") == 1.0
    assert S.parse_percent("None") == 0.0
    assert S.parse_percent("250") is None
    assert S.parse_shares(": 2,383,100 (Item 5) 12") == 2_383_100
    assert S.parse_shares(" -0- ") == 0
    assert S.parse_type("(See Instructions) IA, HC") == ["IA", "HC"]
    assert S.parse_date_text("filed 12/31/2019 for event of January 5, 2020") == date(2020, 1, 5)


def test_activist_flags_ignore_reservation_boilerplate():
    text = (
        "The Reporting Persons may, from time to time, seek a sale of the Company or board "
        "representation. The Reporting Persons acquired the Shares for investment."
    )
    flags = S.activist_flags(text)
    assert not any(flags.values())
    assert all(v is None for v in S.activist_flags(None).values())


def test_trim_submission_drops_binary_documents():
    text = (
        "<SEC-HEADER>h</SEC-HEADER>\n<DOCUMENT>\n<TYPE>SC 13D\n<TEXT>body</TEXT>\n</DOCUMENT>\n"
        "<DOCUMENT>\n<TYPE>GRAPHIC\n<TEXT>\nbegin 644 x.jpg\nM9876\n</TEXT>\n</DOCUMENT>\n"
        "<DOCUMENT>\n<TYPE>EX-99.1\n<TEXT>" + "x" * (S.EXHIBIT_CHARS + 10) + "</TEXT>\n"
    )
    out = S.trim_submission(text)
    assert "begin 644" not in out and "[binary document dropped]" in out
    assert "[truncated]" in out and "body" in out


# ------------------------------------------------------------------------------- targets


def test_form_index_rows():
    text = (
        "Form Type   Company Name   CIK   Date Filed  File Name\n"
        "-----------\n"
        "SC 13D/A         WIDGET CORP                          12345   2005-03-01  "
        "edgar/data/12345/0000950123-05-001234.txt\n"
        "10-K             WIDGET CORP                          12345   2005-03-01  "
        "edgar/data/12345/0000950123-05-001235.txt\n"
    )
    df = S.parse_form_index(text)
    assert df.to_dicts() == [
        {"accn": "0000950123-05-001234", "cik": "0000012345", "filed": date(2005, 3, 1),
         "form": "SC 13D/A"}
    ]  # fmt: skip


def test_targets_drop_self_filed_and_rank():
    cands = pl.DataFrame(
        {
            "accn": ["0001364742-15-000001", "0001364742-15-000002", "0001364742-15-000002",
                     "0000950123-15-000003", "0000950123-15-000004", "0000950123-03-000005"],
            "cik": ["0001364742", "0001364742", "0000320193", "0000320193", "0000320193",
                    "0000320193"],
            "filed": [date(2015, 2, 1), date(2015, 2, 2), date(2015, 2, 2), date(2015, 3, 1),
                      date(2015, 3, 2), date(2003, 3, 2)],
            "accepted": [None] * 6,
            "form": ["SC 13G", "SC 13G/A", "SC 13G/A", "SC 13D", "SC 13G", "SC 13D"],
        },
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    windows = pl.DataFrame(
        {"issuer_cik": ["0000320193", "0001364742"],
         "start": [date(2004, 1, 1), date(2004, 1, 1)], "end": [date(2030, 1, 1)] * 2}
    )  # fmt: skip
    t = S.targets(cands, windows)
    # BlackRock's own-page rows are filer rows; the Apple subject row survives
    assert "0001364742-15-000001" not in t["accn"].to_list()
    row = t.filter(pl.col("accn") == "0001364742-15-000002").row(0, named=True)
    assert row["cik"] == "0000320193" and row["priority"] == 2
    order = t["accn"].to_list()
    assert order[:2] == ["0000950123-15-000003", "0000950123-15-000004"]  # 13D, 13G original
    assert "0000950123-03-000005" in order  # 2003: within a year of membership -> tier 1


# ------------------------------------------------------------------------------- download


def test_download_is_resumable(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "DOCS_DIR", tmp_path / "docs")
    monkeypatch.setattr(S, "MANIFEST", tmp_path / "manifest.jsonl")
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(str(req.url))
        if "000002" in str(req.url):
            return httpx.Response(404)
        return httpx.Response(200, content=_sub("SC 13D", TEXT_13D).encode())

    tg = pl.DataFrame(
        {"accn": ["0000921895-20-000001", "0000921895-20-000002"], "cik": ["12345"] * 2}
    )
    client = SecClient(user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler))
    assert S.doc_url("12345", "0000921895-20-000001").endswith(
        "/data/12345/000092189520000001/0000921895-20-000001.txt"
    )
    counts = S.download(tg, client=client, workers=1)
    assert counts["ok"] == 1 and counts["missing"] == 1
    assert S.doc_path("0000921895-20-000001").exists()
    assert S.doc_path("0000921895-20-000001").parent.name == "2020"
    lines = [json.loads(x) for x in (tmp_path / "manifest.jsonl").read_text().splitlines()]
    assert {x["status"] for x in lines} == {"ok", "missing"}
    S.download(tg, client=client, workers=1)
    assert len(calls) == 2  # nothing fetched twice
    with gzip.open(S.doc_path("0000921895-20-000001"), "rb") as fh:
        assert b"Purpose of Transaction" in fh.read()


# ------------------------------------------------------------------------------- PIT


def test_known_dates():
    f = pl.DataFrame(
        {
            "accn": ["a", "b", "c", "d"],
            "filed": [date(2020, 1, 2), date(2020, 1, 3), date(2020, 1, 6), date(2005, 6, 3)],
            "accepted_et": ["20200102151000", "20200103170000", "20200103190000", None],
        }
    )
    cands = pl.DataFrame(
        {"accn": ["a"], "accepted": [datetime(2020, 1, 2, 20, 10, tzinfo=UTC)]}
    )  # 15:10 ET
    out = S.add_known(f, cands).sort("accn")
    assert out["known"].to_list() == [
        date(2020, 1, 2),  # before 15:30 ET: same day
        date(2020, 1, 6),  # 17:00 ET Friday -> Saturday -> next session Monday
        date(2020, 1, 6),  # accepted Friday evening, filing date Monday: never before filing
        date(2005, 6, 6),  # no time: the day after filing, rolled to a session
    ]
    assert out["accepted"][1] == datetime(2020, 1, 3, 22, 0, tzinfo=UTC)


def _stakes_frame() -> pl.DataFrame:
    rows = [
        # security, filer, schedule, percent, known
        ("X", "F1", "13G", 6.0, date(2015, 2, 10)),
        ("X", "F1", "13D", 8.0, date(2016, 5, 2)),
        ("X", "F1", "13D", None, date(2016, 6, 1)),  # items-only amendment
        ("X", "F2", "13G", 5.5, date(2015, 2, 10)),
        ("X", "F2", "13G", 4.0, date(2016, 2, 10)),  # exit below 5%
        ("Y", "F3", "13G", 9.0, date(2010, 2, 10)),  # stale
    ]
    df = pl.DataFrame(
        rows, schema=["security_id", "filer_cik", "schedule", "percent", "known"], orient="row"
    ).with_columns(
        pl.col("known").alias("filed"),
        pl.lit(None, pl.Datetime("us", "UTC")).alias("accepted"),
        pl.format("acc{}", pl.int_range(pl.len())).alias("accn"),
        pl.col("percent").alias("shares"),
        pl.lit("name").alias("filer_name"),
        pl.col("schedule").alias("form"),
        pl.lit(False).alias("known_activist"),
    )
    return S.add_switches(df)


def test_switches_and_holders_asof():
    df = _stakes_frame()
    sw = df.filter(pl.col("switch").is_not_null())
    assert sw["switch"].to_list() == ["G_to_D"] and sw["known"][0] == date(2016, 5, 2)
    h = S.holders_asof(date(2016, 7, 1), df=df)
    assert h.select("security_id", "filer_cik", "percent").rows() == [("X", "F1", 8.0)]
    h15 = S.holders_asof(date(2015, 6, 1), df=df)
    assert sorted(h15["filer_cik"].to_list()) == ["F1", "F2"]
    assert S.holders_asof(date(2011, 1, 3), df=df)["filer_cik"].to_list() == ["F3"]
    assert S.holders_asof(date(2016, 7, 1), max_age_days=None, df=df).height == 2  # Y stays


def test_combined_tender_offer_filing_reads_the_schedule_form():
    header = (
        "<SEC-HEADER>\nCONFORMED SUBMISSION TYPE:\tSC TO-T/A\nFILED AS OF DATE:\t20120501\n"
        "SUBJECT COMPANY:\n\tCOMPANY DATA:\n\t\tCOMPANY CONFORMED NAME:\tTARGET INC\n"
        "\t\tCENTRAL INDEX KEY:\t0000000042\n\tFILING VALUES:\n\t\tFORM TYPE:\tSC TO-T/A\n"
        "FILED BY:\n\tCOMPANY DATA:\n\t\tCOMPANY CONFORMED NAME:\tBIDDER\n"
        "\t\tCENTRAL INDEX KEY:\t0000000043\n\tFILING VALUES:\n\t\tFORM TYPE:\tSC 13D/A\n"
        "</SEC-HEADER>\n"
    )
    h = S.parse_header(header)
    assert h["form"] == "SC 13D/A" and h["subject_cik"] == "0000000042"


def test_missing_names_current_targets_that_were_never_fetched(tmp_path, monkeypatch, caplog):
    monkeypatch.setattr(S, "DOCS_DIR", tmp_path / "docs")
    monkeypatch.setattr(S, "MANIFEST", tmp_path / "manifest.jsonl")
    monkeypatch.setattr(S, "TARGETS_PATH", tmp_path / "targets.parquet")
    a, b, c = (f"0000921895-20-00000{i}" for i in (1, 2, 3))
    cands = pl.DataFrame(
        {
            "accn": [a, b, c],
            "cik": ["0000012345", "0000012345", "0000067890"],
            "filed": [date(2020, 1, 2)] * 3,
            "accepted": [None] * 3,
            "form": ["SC 13D"] * 3,
        },
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )
    windows = pl.DataFrame(
        {"issuer_cik": ["0000012345", "0000067890"], "start": [date(2015, 1, 1)] * 2,
         "end": [date(2022, 1, 1)] * 2}
    )  # fmt: skip
    monkeypatch.setattr(S, "candidates_from_submissions", lambda: cands)
    monkeypatch.setattr(S, "membership_windows", lambda: windows)
    # The last ranking is from before company 67890 joined; ``a`` was fetched, ``b`` was not.
    pl.DataFrame({"accn": [a, b]}).write_parquet(S.TARGETS_PATH)
    (tmp_path / "manifest.jsonl").write_text(json.dumps({"accn": a, "status": "ok"}) + "\n")
    m = S.warn_missing().sort("accn")
    assert m.select("accn", "ranked").rows() == [(b, True), (c, False)]
    assert "2 current target filings of 2 companies are not on disk, 1 of them not in" in (
        caplog.text
    )
    assert pl.read_parquet(S.TARGETS_PATH)["accn"].to_list() == [a, b]  # nothing written
