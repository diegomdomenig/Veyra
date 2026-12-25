"""EDGAR event calendar and index-change parsing: synthetic fixtures, no network."""

from __future__ import annotations

import gzip
from datetime import UTC, date, datetime

import httpx
import polars as pl
import pytest

from veyra.sec import events as ev
from veyra.sec import index_changes as ic

MASTER = b"""Description:           Master Index of EDGAR Dissemination Feed
Last Data Received:    March 31, 2015




CIK|Company Name|Form Type|Date Filed|Filename
--------------------------------------------------------------------------------
320193|APPLE INC|SC 13G/A|2015-02-02|edgar/data/320193/0001086364-15-001457.txt
1364742|BlackRock Inc.|SC 13G/A|2015-02-02|edgar/data/1364742/0001086364-15-001457.txt
320193|APPLE INC|10-Q|2015-01-28|edgar/data/320193/0001193125-15-023697.txt
1364742|BlackRock Inc.|10-K|2015-02-27|edgar/data/1364742/0001364742-15-000006.txt
1364742|BlackRock Inc.|13F-HR|2015-02-12|edgar/data/1364742/0001086364-15-001000.txt
99|SMITH JOHN|SC 13D|2015-03-02|edgar/data/99/0000000099-15-000001.txt
320193|APPLE INC|SC 13D|2015-03-02|edgar/data/320193/0000000099-15-000001.txt
"""


def test_parse_master_gzip_and_plain():
    a = ev.parse_master(gzip.compress(MASTER))
    b = ev.parse_master(MASTER)
    assert a.equals(b)
    assert a.height == 7
    assert a["cik"][0] == "0000320193"
    assert a["accn"][0] == "0001086364-15-001457"
    assert a["filed"][0] == date(2015, 2, 2)


def test_parse_master_empty_quarter():
    head = MASTER.split(b"320193|", 1)[0]
    assert ev.parse_master(head).height == 0


def test_event_type_and_amendments():
    df = pl.DataFrame({"form": ["SC 13G/A", "10-K/A", "SCHEDULE 13D", "8-K", "424B5", "S-1/A"]})
    et, am = ev.event_type_expr(pl.col("form"))
    out = df.select(et.alias("t"), am.alias("a"))
    assert out["t"].to_list() == [
        "stake_13g", "periodic_amendment", "stake_13d", None, "offering", "registration"
    ]  # fmt: skip
    assert out["a"].to_list() == [True, False, False, False, False, True]


def _index() -> pl.DataFrame:
    return ev.parse_master(MASTER)


def test_roles_periodic_and_manager():
    idx = _index()
    p = ev.parties(idx, {"0000320193"}, headers=pl.DataFrame(schema=ev.HEADER_SCHEMA))
    r = {(a, c): (role, b) for a, c, role, b in p.select("accn", "cik", "role", "basis").rows()}
    # both file 10-K/10-Q; BlackRock files 13F -> the filer
    assert r[("0001086364-15-001457", "0000320193")] == ("subject", "manager")
    assert r[("0001086364-15-001457", "0001364742")] == ("filer", "manager")
    # a person (no periodic reports) filing a 13D
    assert r[("0000000099-15-000001", "0000320193")] == ("subject", "periodic")
    assert r[("0000000099-15-000001", "0000000099")] == ("filer", "periodic")


def test_roles_unresolved_then_header_overrides():
    rows = MASTER.replace(b"13F-HR", b"8-K")  # BlackRock no longer looks like a manager
    idx = ev.parse_master(rows)
    p = ev.parties(idx, {"0000320193"}, headers=pl.DataFrame(schema=ev.HEADER_SCHEMA))
    assert set(p.filter(pl.col("accn") == "0001086364-15-001457")["role"]) == {"party"}
    assert ev.unresolved(p, {"0000320193"}) == [("0000320193", "0001086364-15-001457")]
    hdr = pl.DataFrame(
        {"accn": ["0001086364-15-001457"] * 2, "cik": ["0000320193", "0001364742"],
         "role": ["subject", "filer"],
         "accepted": [datetime(2015, 2, 2, 17, 12, 47, tzinfo=UTC)] * 2},
        schema=ev.HEADER_SCHEMA,
    )  # fmt: skip
    p = ev.parties(idx, {"0000320193"}, headers=hdr)
    got = dict(p.filter(pl.col("accn") == "0001086364-15-001457").select("cik", "role").rows())
    assert got == {"0000320193": "subject", "0001364742": "filer"}


HEADER = """<SEC-HEADER>0001086364-15-001457.hdr.sgml : 20150202
<ACCEPTANCE-DATETIME>20150202121247
<TYPE>SC 13G/A
<SUBJECT-COMPANY>
<COMPANY-DATA>
<CONFORMED-NAME>APPLE INC
<CIK>0000320193
</COMPANY-DATA>
</SUBJECT-COMPANY>
<FILED-BY>
<COMPANY-DATA>
<CONFORMED-NAME>BlackRock Inc.
<CIK>0001364742
</COMPANY-DATA>
</FILED-BY>
</SEC-HEADER>"""


def test_parse_header_roles_and_acceptance_in_new_york_time():
    h = ev.parse_header("0001086364-15-001457", HEADER)
    assert dict(h.select("cik", "role").rows()) == {"0000320193": "subject",
                                                    "0001364742": "filer"}  # fmt: skip
    # 12:12:47 EST = 17:12:47 UTC
    assert h["accepted"][0] == datetime(2015, 2, 2, 17, 12, 47, tzinfo=UTC)


def test_fetch_headers_with_mock_transport(tmp_path, monkeypatch):
    from veyra.sec.client import SecClient

    monkeypatch.setattr(ev, "HEADERS_PATH", tmp_path / "headers.parquet")
    monkeypatch.setattr(ev, "RAW_EVENTS", tmp_path)
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(str(req.url))
        if "missing" in str(req.url) or "0000000000-15-000000" in str(req.url):
            return httpx.Response(404)
        return httpx.Response(200, text=HEADER)

    client = SecClient(user_agent="test", max_rps=1000, transport=httpx.MockTransport(handler))
    pairs = [("320193", "0001086364-15-001457"), ("1", "0000000000-15-000000")]
    assert ev.fetch_headers(pairs, client=client) == 2
    assert ev.load_headers().height == 2
    assert ev.fetch_headers(pairs, client=client) == 0  # resumable: nothing left
    assert len(calls) == 2


def test_known_rule():
    df = pl.DataFrame(
        {
            "filed": [date(2015, 2, 2), date(2015, 2, 2), date(2015, 2, 6), date(2015, 2, 9)],
            "accepted": [
                datetime(2015, 2, 2, 20, 29, tzinfo=UTC),  # 15:29 ET -> same day
                datetime(2015, 2, 2, 20, 31, tzinfo=UTC),  # 15:31 ET -> next day
                datetime(2015, 2, 6, 22, 0, tzinfo=UTC),  # Friday 17:00 -> Monday
                None,  # date only -> next session
            ],
        }
    )
    k = df.select(ev.known_expr().alias("k"))["k"].to_list()
    assert k == [date(2015, 2, 2), date(2015, 2, 3), date(2015, 2, 9), date(2015, 2, 10)]


def test_item_events_new_and_legacy():
    rows = pl.DataFrame(
        {"cik": ["1", "1"], "accn": ["a", "b"], "form": ["8-K", "8-K"],
         "filed": [date(2015, 1, 5), date(2003, 5, 1)],
         "items": ["2.02,5.02,9.01", "5,7,12"]}
    )  # fmt: skip
    it = ev.item_events(rows).sort("accn")
    assert it["event_type"].to_list() == ["8k_5.02", "8k_8.01"]
    assert it["detail"].to_list() == [None, "legacy item 5"]


def test_lockup_days_parsing():
    text = (
        "<p>Lock-up Agreements</p><p>We and our officers have agreed, for a period of "
        "one hundred eighty (180) days after the date of this prospectus, not to sell.</p>"
        "<p>Our directors are subject to lock-up agreements for 180 days after the date of "
        "this prospectus</p><p>Unrelated: 90 days after the date of this prospectus.</p>"
    )
    assert ev.lockup_days(text)[0] == 180  # the mode wins over the stray 90
    snap = "subject to a lock-up ... 150 days after the date of this prospectus ..."
    assert ev.lockup_days(snap) == (150, 1)
    assert ev.lockup_days("no restrictions here") == (None, 0)


def test_ipos_and_lockup_events():
    rows = pl.DataFrame(
        {"cik": ["9"] * 3, "accn": ["r", "p", "x"], "form": ["S-1", "424B4", "8-K"],
         "filed": [date(2019, 4, 11), date(2019, 5, 13), date(2019, 6, 1)],
         "accepted": [None, None, None]},
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    smap = pl.DataFrame({"security_id": ["UBER@2019-05-10"], "issuer_cik": ["9"],
                         "lo": [None], "hi": [None]},
                        schema_overrides={"lo": pl.Date, "hi": pl.Date})  # fmt: skip
    first = pl.DataFrame({"security_id": ["UBER@2019-05-10"], "first_date": [date(2019, 5, 10)]})
    ipo = ev.ipos(rows, smap, first)
    assert ipo["kind"].to_list() == ["ipo"]
    e = ev.ipo_events(ipo, lockups=pl.DataFrame(schema=ev.DOC_SCHEMA))
    lk = e.filter(pl.col("event_type") == "lockup_expiry").row(0, named=True)
    # priced 2019-05-09, +180 days = 2019-11-05, tradable 2019-11-06 (Uber's actual date)
    assert lk["event_date"] == date(2019, 11, 6)
    # the prospectus came after the first trade (filed 05-13, no acceptance time): known 05-14
    assert lk["known"] == date(2019, 5, 14) and lk["estimated"]
    e2 = ev.ipo_events(
        ipo,
        lockups=pl.DataFrame(
            {"accn": ["p"], "lockup_days": [150]}, schema_overrides={"lockup_days": pl.Int32}
        ),
    )
    lk2 = e2.filter(pl.col("event_type") == "lockup_expiry").row(0, named=True)
    assert not lk2["estimated"] and lk2["event_date"] == date(2019, 10, 7)
    assert lk2["known"] == date(2019, 5, 14)
    assert e2.filter(pl.col("event_type") == "ipo")["known"].item() == date(2019, 5, 14)


@pytest.mark.parametrize(
    ("accepted", "known"),
    [
        (datetime(2019, 5, 9, 12, tzinfo=UTC), date(2019, 5, 10)),  # before the first trade
        (datetime(2019, 5, 10, 13, tzinfo=UTC), date(2019, 5, 10)),  # 09:00 New York that day
        (datetime(2019, 5, 10, 21, tzinfo=UTC), date(2019, 5, 13)),  # after the close: Monday
    ],
)
def test_ipo_rows_are_not_known_before_the_prospectus(accepted, known):
    rows = pl.DataFrame(
        {"cik": ["9"], "accn": ["p"], "form": ["424B4"], "filed": [accepted.date()],
         "accepted": [accepted]},
        schema_overrides={"accepted": pl.Datetime("us", "UTC")},
    )  # fmt: skip
    smap = pl.DataFrame({"security_id": ["UBER@2019-05-10"], "issuer_cik": ["9"]})
    first = pl.DataFrame({"security_id": ["UBER@2019-05-10"], "first_date": [date(2019, 5, 10)]})
    e = ev.ipo_events(ev.ipos(rows, smap, first), lockups=pl.DataFrame(schema=ev.DOC_SCHEMA))
    got = dict(e.select("event_type", "known").iter_rows())
    assert got == {"ipo": known, "lockup_expiry": known}


def test_of_two_prospectuses_of_a_day_the_first_accepted_is_taken():
    t = [datetime(2019, 5, 10, h, tzinfo=UTC) for h in (15, 13, 14)]
    rows = pl.DataFrame({"cik": ["9"] * 3, "accn": ["a", "b", "c"], "form": ["424B4"] * 3,
                         "filed": [date(2019, 5, 10)] * 3, "accepted": t})  # fmt: skip
    smap = pl.DataFrame({"security_id": ["UBER@2019-05-10"], "issuer_cik": ["9"]})
    first = pl.DataFrame({"security_id": ["UBER@2019-05-10"], "first_date": [date(2019, 5, 10)]})
    assert ev.ipos(rows, smap, first)["pricing_accn"].to_list() == ["b"]


def test_note_programs():
    idx = pl.DataFrame(
        {
            "cik": ["b"] * 60 + ["c"],
            "form": ["424B2"] * 61,
            "filed": [date(2015, 3, 1)] * 61,
            "accn": [str(i) for i in range(61)],
        }
    )
    np_ = ev.note_programs(idx)
    assert np_["cik"].to_list() == ["b"]


SP_HTML = """<html><body>
<table class="wikitable sortable" id="changes"><tbody>
<tr><th>Effective Date</th><th colspan=2>Added</th><th colspan=2>Removed</th><th>Reason</th>
<th>Refs</th></tr>
<tr><th>Ticker</th><th>Security</th><th>Ticker</th><th>Security</th></tr>
<tr><td>December 21, 2020</td><td>TSLA</td><td>Tesla</td><td>AIV</td><td>Apartment Inv</td>
<td>Market cap.</td><td><a href="#cite_note-1">[1]</a></td></tr>
<tr><td>March 18, 2024</td><td>SMCI</td><td>Super Micro</td><td></td><td></td>
<td>Market cap.</td><td><a href="#cite_note-2">[2]</a></td></tr>
</tbody></table>
<ol class="references">
<li id="cite_note-1">"Tesla Set to Join S&amp;P 500" (PDF). S&amp;P Dow Jones Indices. December 11,
2020. Retrieved December 12, 2020.</li>
<li id="cite_note-2">"Old story". Reuters. January 2, 2023. Retrieved March 2, 2024.</li>
</ol></body></html>"""


def test_sp500_changes():
    tm = pl.DataFrame(
        {"security_id": ["TSLA@2010", "AIV@2004", "SMCI@2007"], "ticker": ["TSLA", "AIV", "SMCI"],
         "start_date": [date(2010, 6, 29), date(2004, 1, 2), date(2007, 3, 29)],
         "end_date": [date(2026, 12, 8)] * 3}
    )  # fmt: skip
    df = ic.sp500_changes(SP_HTML, ticker_map=tm)
    t = df.filter(pl.col("ticker") == "TSLA").row(0, named=True)
    assert t["action"] == "add" and t["security_id"] == "TSLA@2010"
    assert t["announced"] == date(2020, 12, 11) and t["known"] == date(2020, 12, 14)
    assert t["last_before"] == date(2020, 12, 18)
    assert df.filter(pl.col("ticker") == "AIV")["action"].to_list() == ["delete"]
    s = df.filter(pl.col("ticker") == "SMCI").row(0, named=True)
    # the citation is older than the window: known only on the effective date
    assert s["announced"] is None and s["known"] == date(2024, 3, 18)
    assert s["announce_basis"] == "none"


def test_russell_calendar_rules():
    cal = ic.russell_calendar(2004, 2026)
    eff = dict(cal.select("recon", "effective").rows())
    assert eff["2007-06"] == date(2007, 6, 22)  # last Friday the 29th -> previous Friday
    assert eff["2013-06"] == date(2013, 6, 28)
    assert eff["2024-06"] == date(2024, 6, 28)  # fourth Friday
    assert eff["2026-12"] == date(2026, 12, 11)
    r = cal.filter(pl.col("recon") == "2026-06").row(0, named=True)
    assert r["rank_day"] == date(2026, 4, 30) and r["preliminary"] == date(2026, 5, 22)


def test_russell_calendar_runs_to_this_year_and_says_what_it_lacks(monkeypatch, caplog):
    class Today(date):
        @classmethod
        def today(cls):
            return date(2028, 3, 1)

    monkeypatch.setattr(ic, "date", Today)
    cal = ic.russell_calendar()
    assert sorted(cal["recon"])[-3:] == ["2026-12", "2027-06", "2028-06"]
    assert "December reconstitutions after 2026" in caplog.text


def test_form_events_roles_sides_and_filters():
    idx = _index()
    ours = {"0000320193", "0001364742"}
    part = ev.parties(idx, ours, headers=pl.DataFrame(schema=ev.HEADER_SCHEMA))
    rows = idx.filter(pl.col("cik").is_in(sorted(ours))).with_columns(
        pl.lit(None, pl.Datetime("us", "UTC")).alias("accepted"),
        pl.lit(None, pl.String).alias("items"),
    )
    out = ev.form_events(rows, part, ev.note_programs(idx))
    got = {(r["cik"], r["form"]): r for r in out.iter_rows(named=True)}
    # Apple is the subject of BlackRock's 13G; BlackRock's own filer-side 13G row is dropped
    assert got[("0000320193", "SC 13G/A")]["role"] == "subject"
    assert got[("0000320193", "SC 13G/A")]["counterparty_cik"] == "0001364742"
    assert ("0001364742", "SC 13G/A") not in got
    assert got[("0000320193", "SC 13D")]["counterparty"] == "SMITH JOHN"
    assert ev.header_queue(part, ours) == []
