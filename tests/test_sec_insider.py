"""Insider transactions: parsing the SEC data set tables, known dates, amendments, mapping."""

from __future__ import annotations

import zipfile
from datetime import date, datetime

import polars as pl
import pytest

from veyra.sec import insider as I

ISSUER = "0000000042"


def _tsv(rows: list[dict]) -> str:
    cols = list(rows[0])
    return "\n".join(["\t".join(cols)] + ["\t".join(r.get(c, "") for c in cols) for r in rows])


SUBMISSION = [
    # original Form 4: two owners (joint filing), 2023 checkbox ticked
    {"ACCESSION_NUMBER": "0001-24-000001", "FILING_DATE": "05-MAR-2024",
     "PERIOD_OF_REPORT": "01-MAR-2024", "DATE_OF_ORIG_SUB": "", "NO_SECURITIES_OWNED": "",
     "NOT_SUBJECT_SEC16": "0", "FORM3_HOLDINGS_REPORTED": "", "FORM4_TRANS_REPORTED": "",
     "DOCUMENT_TYPE": "4", "ISSUERCIK": "42", "ISSUERNAME": "Acme Corp",
     "ISSUERTRADINGSYMBOL": "acme", "REMARKS": "", "AFF10B5ONE": "true"},
    # its amendment, filed a week later
    {"ACCESSION_NUMBER": "0001-24-000002", "FILING_DATE": "12-MAR-2024",
     "PERIOD_OF_REPORT": "01-MAR-2024", "DATE_OF_ORIG_SUB": "05-MAR-2024",
     "NOT_SUBJECT_SEC16": "0", "DOCUMENT_TYPE": "4/A", "ISSUERCIK": "0000000042",
     "ISSUERNAME": "Acme Corp", "ISSUERTRADINGSYMBOL": "ACME", "REMARKS": "",
     "AFF10B5ONE": "0"},
    # a Form 3 with holdings only, remarks mention a plan, no checkbox column value
    {"ACCESSION_NUMBER": "0001-24-000003", "FILING_DATE": "06-MAR-2024",
     "PERIOD_OF_REPORT": "04-MAR-2024", "DOCUMENT_TYPE": "3", "ISSUERCIK": "0000000099",
     "ISSUERNAME": "Other Inc", "ISSUERTRADINGSYMBOL": "OTH",
     "REMARKS": "Sales under a Rule 10b5-1 trading plan"},
]  # fmt: skip

REPORTINGOWNER = [
    {"ACCESSION_NUMBER": "0001-24-000001", "RPTOWNERCIK": "111", "RPTOWNERNAME": "DOE JANE",
     "RPTOWNER_RELATIONSHIP": "Officer", "RPTOWNER_TITLE": "Chief Executive Officer",
     "RPTOWNER_TXT": ""},
    {"ACCESSION_NUMBER": "0001-24-000001", "RPTOWNERCIK": "222", "RPTOWNERNAME": "DOE TRUST",
     "RPTOWNER_RELATIONSHIP": "Director,TenPercentOwner", "RPTOWNER_TITLE": "",
     "RPTOWNER_TXT": ""},
    {"ACCESSION_NUMBER": "0001-24-000002", "RPTOWNERCIK": "0000000111",
     "RPTOWNERNAME": "DOE JANE", "RPTOWNER_RELATIONSHIP": "Officer",
     "RPTOWNER_TITLE": "Chief Executive Officer", "RPTOWNER_TXT": ""},
    {"ACCESSION_NUMBER": "0001-24-000003", "RPTOWNERCIK": "333", "RPTOWNERNAME": "ROE RICK",
     "RPTOWNER_RELATIONSHIP": "OfficerOther", "RPTOWNER_TITLE": "CFO",
     "RPTOWNER_TXT": "Advisor"},
]  # fmt: skip

_NT = dict.fromkeys(
    ["SECURITY_TITLE_FN", "TRANS_DATE_FN", "DEEMED_EXECUTION_DATE", "DEEMED_EXECUTION_DATE_FN",
     "EQUITY_SWAP_TRANS_CD_FN", "TRANS_TIMELINESS", "TRANS_TIMELINESS_FN", "TRANS_SHARES_FN",
     "TRANS_PRICEPERSHARE_FN", "TRANS_ACQUIRED_DISP_CD_FN", "SHRS_OWND_FOLWNG_TRANS_FN",
     "VALU_OWND_FOLWNG_TRANS", "VALU_OWND_FOLWNG_TRANS_FN", "DIRECT_INDIRECT_OWNERSHIP_FN",
     "NATURE_OF_OWNERSHIP", "NATURE_OF_OWNERSHIP_FN"],
    "",
)  # fmt: skip


def _nt(accn, sk, code, ad, shares, price, after, fn="", di="D") -> dict:
    return {**_NT, "ACCESSION_NUMBER": accn, "NONDERIV_TRANS_SK": sk,
            "SECURITY_TITLE": "Common Stock", "TRANS_DATE": "01-MAR-2024",
            "TRANS_FORM_TYPE": "4", "TRANS_CODE": code, "EQUITY_SWAP_INVOLVED": "0",
            "TRANS_SHARES": shares, "TRANS_PRICEPERSHARE": price, "TRANS_ACQUIRED_DISP_CD": ad,
            "SHRS_OWND_FOLWNG_TRANS": after, "DIRECT_INDIRECT_OWNERSHIP": di,
            "TRANS_SHARES_FN": fn}  # fmt: skip


NONDERIV_TRANS = [
    _nt("0001-24-000001", "1", "S", "D", "1000.0", "50.25", "9000.0", fn="F1"),
    _nt("0001-24-000001", "2", "F", "D", "200.0", "50.0", "8800.0", fn="F2"),
    _nt("0001-24-000002", "3", "S", "D", "1000.0", "50.25", "9000.0", fn="F1"),
]
DERIV_TRANS = [
    {"ACCESSION_NUMBER": "0001-24-000001", "DERIV_TRANS_SK": "7",
     "SECURITY_TITLE": "Stock Option (Right to Buy)", "CONV_EXERCISE_PRICE": "20.0",
     "TRANS_DATE": "01-MAR-2024", "TRANS_FORM_TYPE": "4", "TRANS_CODE": "M",
     "EQUITY_SWAP_INVOLVED": "false", "TRANS_SHARES": "500.0", "TRANS_PRICEPERSHARE": "",
     "TRANS_ACQUIRED_DISP_CD": "D", "EXCERCISE_DATE": "01-JAN-2020",
     "EXPIRATION_DATE": "01-JAN-2030", "UNDLYNG_SEC_TITLE": "Common Stock",
     "UNDLYNG_SEC_SHARES": "500.0", "SHRS_OWND_FOLWNG_TRANS": "1500.0",
     "DIRECT_INDIRECT_OWNERSHIP": "D", "NATURE_OF_OWNERSHIP": "", "TRANS_SHARES_FN": ""},
]  # fmt: skip
NONDERIV_HOLDING = [
    {"ACCESSION_NUMBER": "0001-24-000003", "NONDERIV_HOLDING_SK": "5",
     "SECURITY_TITLE": "Common Stock", "TRANS_FORM_TYPE": "", "SHRS_OWND_FOLWNG_TRANS": "2500.0",
     "DIRECT_INDIRECT_OWNERSHIP": "I", "NATURE_OF_OWNERSHIP": "By Trust"},
]  # fmt: skip
FOOTNOTES = [
    {"ACCESSION_NUMBER": "0001-24-000001", "FOOTNOTE_ID": "F1",
     "FOOTNOTE_TXT": "Sold pursuant to a Rule 10b5-1 trading plan adopted on June 1, 2023."},
    {"ACCESSION_NUMBER": "0001-24-000001", "FOOTNOTE_ID": "F2",
     "FOOTNOTE_TXT": "Shares withheld to cover taxes on vesting."},
    {"ACCESSION_NUMBER": "0001-24-000002", "FOOTNOTE_ID": "F1",
     "FOOTNOTE_TXT": "Amended to correct the price."},
]  # fmt: skip

RAW = {
    "SUBMISSION": SUBMISSION, "REPORTINGOWNER": REPORTINGOWNER, "NONDERIV_TRANS": NONDERIV_TRANS,
    "DERIV_TRANS": DERIV_TRANS, "NONDERIV_HOLDING": NONDERIV_HOLDING, "FOOTNOTES": FOOTNOTES,
}  # fmt: skip


def _tables() -> dict[str, pl.DataFrame]:
    out = {}
    for name, rows in RAW.items():
        cols = list(dict.fromkeys(c for r in rows for c in r))
        out[name] = pl.DataFrame(
            {c: [r.get(c, "") or None for r in rows] for c in cols},
            schema=dict.fromkeys(cols, pl.String),
        )
    return out


@pytest.fixture
def quarter(tmp_path):
    path = tmp_path / "2024q1_form345.zip"
    with zipfile.ZipFile(path, "w") as z:
        for name, rows in RAW.items():
            cols = list(dict.fromkeys(c for r in rows for c in r))
            z.writestr(f"{name}.tsv", _tsv([{c: r.get(c, "") for c in cols} for r in rows]))
    return path


def test_parse_lines_and_filing_fields():
    t = I.parse_tables(_tables())["trades"].sort("accn", "derivative", "line_sk")
    assert t.height == 4
    s = t.row(0, named=True)
    assert s["accn"] == "0001-24-000001" and s["code"] == "S" and s["acq_disp"] == "D"
    assert s["shares"] == 1000.0 and s["price"] == 50.25 and s["shares_after"] == 9000.0
    assert s["trans_date"] == date(2024, 3, 1) and s["filed"] == date(2024, 3, 5)
    assert s["issuer_cik"] == ISSUER and s["issuer_ticker"] == "ACME"
    assert s["form"] == "4" and not s["amendment"] and s["aff10b5one"] is True
    assert s["ownership"] == "D" and s["derivative"] is False
    d = t.filter(pl.col("derivative")).row(0, named=True)
    assert d["code"] == "M" and d["exercise_price"] == 20.0 and d["price"] is None
    assert d["underlying_title"] == "Common Stock" and d["underlying_shares"] == 500.0
    assert d["expiration_date"] == date(2030, 1, 1) and d["exercisable_date"] == date(2020, 1, 1)
    assert d["equity_swap"] is False


def test_joint_filing_is_one_row_per_line_with_any_owner_roles():
    out = I.parse_tables(_tables())
    t = out["trades"].filter(pl.col("accn") == "0001-24-000001", ~pl.col("derivative"))
    assert t.height == 2  # not repeated per owner
    r = t.row(0, named=True)
    assert r["owner_cik"] == "0000000111" and r["owner_name"] == "DOE JANE"
    assert r["n_owners"] == 2
    assert r["is_officer"] and r["is_director"] and r["is_ten_pct"] and not r["is_other"]
    assert r["officer_title"] == "Chief Executive Officer"
    o = out["owners"].filter(pl.col("accn") == "0001-24-000001")
    assert sorted(o["owner_cik"].to_list()) == ["0000000111", "0000000222"]


def test_old_style_relationship_without_comma():
    o = I.parse_tables(_tables())["owners"].filter(pl.col("owner_cik") == "0000000333")
    r = o.row(0, named=True)
    assert r["is_officer"] and r["is_other"] and not r["is_director"]
    assert r["other_text"] == "Advisor"


def test_plan_flags_by_line_footnote_and_remarks():
    out = I.parse_tables(_tables())
    t = out["trades"].filter(~pl.col("derivative")).sort("line_sk")
    assert t["plan_fn"].to_list() == [True, False, False]  # F1 says 10b5-1; F2 does not;
    # the amendment's own F1 does not mention a plan
    assert t.filter(pl.col("amendment"))["aff10b5one"].to_list() == [False]


def test_holdings_table():
    h = I.parse_tables(_tables())["holdings"]
    assert h.height == 1
    r = h.row(0, named=True)
    assert r["form"] == "3" and r["shares_after"] == 2500.0 and r["ownership"] == "I"
    assert r["nature"] == "By Trust" and r["aff10b5one"] is None
    assert "code" not in h.columns


def test_plan_pattern_variants():
    s = pl.Series(["10b5-1 plan", "Rule 10b-5-1", "10b5 1", "10B51", "Rule 10b-5", "16b-3"])
    assert s.str.contains(I._PLAN).to_list() == [True, True, True, True, False, False]


def _utc(*a) -> datetime:
    return datetime(*a)


def test_known_date_rule():
    df = pl.DataFrame(
        {
            "accn": ["a", "b", "c", "d", "e"],
            "filed": [date(2024, 3, 5), date(2024, 3, 5), date(2024, 3, 5), date(2024, 1, 9),
                      date(2024, 3, 8)],
        }
    )  # fmt: skip
    acc = pl.DataFrame(
        {
            "accn": ["a", "b", "c", "d"],
            "accepted": [
                _utc(2024, 3, 5, 20, 29, 59),  # 15:29:59 EST -> same day
                _utc(2024, 3, 5, 20, 30, 0),  # 15:30 EST -> next day
                _utc(2024, 3, 6, 2, 0, 0),  # 21:00 EST on the 5th -> the 6th
                _utc(2024, 1, 5, 14, 0, 0),  # accepted the 5th but filed (disseminated) the 9th
            ],
        },
        schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")},
    )
    out = I.add_known(df, acc).sort("accn")
    assert out["known"].to_list() == [
        date(2024, 3, 5), date(2024, 3, 6), date(2024, 3, 6), date(2024, 1, 9),
        date(2024, 3, 9),  # no acceptance time: filed + 1 (weekends roll forward later)
    ]  # fmt: skip
    assert out.filter(pl.col("accn") == "e")["accepted"].to_list() == [None]


def test_known_date_uses_daylight_time():
    # 19:45 UTC in July is 15:45 EDT: after the cutoff, though before it in EST terms
    df = pl.DataFrame({"accn": ["x"], "filed": [date(2024, 7, 10)]})
    acc = pl.DataFrame(
        {"accn": ["x"], "accepted": [_utc(2024, 7, 10, 19, 45)]},
        schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")},
    )
    assert I.add_known(df, acc)["known"].to_list() == [date(2024, 7, 11)]


@pytest.fixture
def built(quarter, tmp_path, monkeypatch):
    for name in ("TRADES_PATH", "HOLDINGS_PATH", "OWNERS_PATH"):
        monkeypatch.setattr(I, name, tmp_path / "clean" / f"{name.lower()}.parquet")
    acc = pl.DataFrame(
        {"accn": ["0001-24-000001"], "accepted": [_utc(2024, 3, 5, 21, 10)]},
        schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")},
    )
    monkeypatch.setattr(I, "_acceptance", lambda: acc)
    monkeypatch.setattr(I, "universe_ciks", lambda: {ISSUER})
    return I.build([quarter, quarter])  # the same quarter twice: rows must not duplicate


def test_build_keeps_amendments_separately(built):
    t = built["trades"]
    assert t.height == 4
    sales = t.filter(pl.col("code") == "S").sort("known")
    assert sales["form"].to_list() == ["4", "4/A"]
    assert sales["amendment"].to_list() == [False, True]
    # the original keeps its own (earlier) known date; the amendment has its own
    assert sales["known"].to_list() == [date(2024, 3, 6), date(2024, 3, 13)]
    assert sales["accepted"].null_count() == 1
    assert t["in_universe"].all()
    assert I.TRADES_PATH.exists() and I.OWNERS_PATH.exists() and I.HOLDINGS_PATH.exists()
    assert built["holdings"]["in_universe"].to_list() == [False]


def test_with_security_mapping_respects_cik_bounds(built):
    smap = pl.DataFrame(
        {
            "security_id": ["ACME@2004-01-02", "ACMEB@2010-01-04", "OLD@2004-01-02"],
            "issuer_cik": [ISSUER, ISSUER, ISSUER],
            "lo": [None, None, date(2020, 1, 1)],
            "hi": [None, None, date(2024, 3, 10)],  # predecessor CIK: only until the 10th
        },
        schema={"security_id": pl.String, "issuer_cik": pl.String, "lo": pl.Date, "hi": pl.Date},
    )
    m = I.with_security(built["trades"], smap)
    by = m.group_by("security_id").len().sort("security_id")
    # both share classes get all 4 lines; the bounded CIK only the original's 3
    assert by.rows() == [("ACME@2004-01-02", 4), ("ACMEB@2010-01-04", 4), ("OLD@2004-01-02", 3)]
