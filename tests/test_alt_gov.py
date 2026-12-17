"""Tests for the government datasets (veyra.alt.contracts, lobbying, congress, names).
No network: synthetic pages and httpx.MockTransport."""

from __future__ import annotations

import io
import zipfile
import zlib
from datetime import date, datetime

import httpx
import polars as pl
import pytest

from veyra.alt import congress as cg
from veyra.alt import contracts as ct
from veyra.alt import lobbying as lb
from veyra.alt import names as nm

# --------------------------------------------------------------------------------------
# names


def test_key_words_drop_legal_forms_and_dots():
    assert nm.name_key("The Boeing Company") == "BOEING"
    assert nm.name_key("Lockheed Martin Corp.") == "LOCKHEED MARTIN"
    assert nm.name_key("Acme Widgets, L.L.C.") == "ACME WIDGETS"
    assert nm.name_key("Amazon.com, Inc.") == "AMAZON"
    assert nm.name_key("Foo Bar Inc dba Baz Co") == "FOO BAR"
    assert nm.core_words(["AMERICAN", "AIRLINES", "GROUP"]) == ["AMERICAN", "AIRLINES"]
    # a lone generic word is not a company
    assert nm.core_words(["UNITED", "GROUP"]) == ["UNITED", "GROUP"]


def _matcher() -> nm.NameMatcher:
    idx = pl.DataFrame(
        {
            "security_id": ["BA@1", "LMT@1", "XYZ@1", "XYZ@2", "ACME@1", "AAL@1"],
            "key": [
                "BOEING",
                "LOCKHEED MARTIN",
                "XYZ WIDGETS",
                "XYZ WIDGETS",
                "ACME",
                "AMERICAN AIRLINES GROUP",
            ],  # fmt: skip
            "first": [date(2004, 1, 1)] * 2
            + [date(2004, 1, 1), date(2015, 1, 1)]
            + [date(2004, 1, 1)] * 2,
            "last": [date(2026, 1, 1)] * 2
            + [date(2012, 1, 1), date(2026, 1, 1)]
            + [date(2026, 1, 1)] * 2,
            "company": ["c1", "c2", "c3", "c4", "c5", "c6"],
            "liquidity": [1.0] * 6,
        }
    )
    tickers = pl.DataFrame(
        {
            "security_id": ["UTX@1", "LMT@1"],
            "ticker": ["UTX", "LMT"],
            "start_date": [date(2004, 1, 1)] * 2,
            "end_date": [date(2020, 4, 2), date(2026, 1, 1)],
        }
    )
    return nm.NameMatcher(idx, tickers)


def test_matcher_exact_prefix_core_alias_and_dates():
    m = _matcher()
    assert m.match("The Boeing Co.", date(2015, 1, 1)).how == "exact"
    r = m.match("Boeing Defense Space and Security", date(2015, 1, 1))
    assert (r.security_id, r.how) == ("BA@1", "prefix")
    assert m.match("American Airlines Inc", date(2015, 1, 1)).how == "core"
    # alias with ownership dates: Sikorsky was UTX's until 2015-11-05, then LMT's
    assert m.match("Sikorsky Aircraft Corp.", date(2014, 6, 1)).security_id == "UTX@1"
    assert m.match("Sikorsky Aircraft Corp.", date(2016, 6, 1)).security_id == "LMT@1"
    # the same name on two companies: each only in its own period (with slack), never both
    assert m.match("XYZ Widgets Inc", date(2008, 1, 1)).security_id == "XYZ@1"
    assert m.match("XYZ Widgets Inc", date(2020, 1, 1)).security_id == "XYZ@2"
    assert m.match("XYZ Widgets Inc", date(2013, 6, 1)) is None  # both within slack
    # a short single word is not used as a prefix
    assert m.match("Acme Construction Partners", date(2015, 1, 1)) is None
    assert m.match(None, date(2015, 1, 1)) is None


def test_known_is_next_session():
    assert nm.session_after(date(2015, 4, 2)) == date(2015, 4, 6)  # Good Friday
    assert nm.known_from_timestamp(datetime(2015, 4, 1, 15, 29)) == date(2015, 4, 1)
    assert nm.known_from_timestamp(datetime(2015, 4, 1, 15, 30)) == date(2015, 4, 2)
    # half day (2015-11-27): the cutoff is 12:30
    assert nm.known_from_timestamp(datetime(2015, 11, 27, 12, 29)) == date(2015, 11, 27)
    assert nm.known_from_timestamp(datetime(2015, 11, 27, 12, 30)) == date(2015, 11, 30)
    df = nm.add_known(pl.DataFrame({"d": [date(2015, 7, 3), None]}), "d")
    assert df["known"].to_list() == [date(2015, 7, 6), None]


def test_get_retries_then_gone(monkeypatch):
    monkeypatch.setattr(nm.time, "sleep", lambda s: None)
    calls = {"n": 0}

    def handler(req: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        if req.url.path == "/missing":
            return httpx.Response(404)
        if calls["n"] < 3:
            return httpx.Response(503)
        return httpx.Response(200, text="ok")

    c = httpx.Client(transport=httpx.MockTransport(handler))
    assert nm.get(c, "https://x/ok").text == "ok"
    with pytest.raises(nm.Gone):
        nm.get(c, "https://x/missing")


# --------------------------------------------------------------------------------------
# DoD announcements

OLD_PAGE = """<html><body><table><tr><td><strong>FOR RELEASE AT<BR>5 p.m. ET</strong></td>
<td><strong>No. 029-10<br>January 14, 2010</strong></td></tr></table>
<div><div align="center"><strong>CONTRACTS</strong></div>
<div align="center"><strong>NAVY</strong></div>
<div><span>ViaSat, Carlsbad, Calif., is being awarded a $14,351,804 firm-fixed-price order for
terminals. Space and Naval Warfare Systems Command is the contracting activity
(N00039-00-D-2101).</span></div>
<div><span>Candelaria Corp.*, Glendale, Ariz. (N62473-10-D-4802); and Hal Hays Construction,
Inc.*, Yuma, Ariz. (N62473-10-D-4804), are each being awarded a contract. The maximum value
for all contracts combined is $60,000,000.</span></div>
</div></body></html>"""

NEW_PAGE = """<html><head><meta property='og:title' content='Contracts for November 9, 2016'>
</head><body><h1 class="maintitle">Contracts For Nov. 9, 2016</h1><div class="body">
<p style="text-align: center;"><strong>ARMY</strong></p>
<p>NetCentrics Corp.,* Herndon, Virginia, was awarded an $8,832,051 modification (ZW0109) to
contract W91QUZ-11-D-0011 for services.</p>
<p>Lockheed Martin Corp., Rotary and Mission Systems, Owego, New York, has been awarded a
$1.2 billion contract (N00019-17-C-0001).</p>
<p>CORRECTION: The contract announced on Oct. 21, 2016, to Foo Inc. was awarded $9,000,000.</p>
</div></body></html>"""


def test_parse_old_dod_page():
    d, rows = ct.parse_page(OLD_PAGE.encode("cp1252"))
    assert d == date(2010, 1, 14)
    assert [r["company"] for r in rows] == [
        "ViaSat",
        "Candelaria Corp.",
        "Hal Hays Construction, Inc.",
    ]
    assert rows[0]["amount"] == 14_351_804 and rows[0]["agency"] == "Navy"
    assert rows[1]["n_awardees"] == 2 and rows[1]["small_business"] and rows[1]["multiple_award"]
    assert rows[1]["amount"] == 60_000_000


def test_parse_new_dod_page_skips_corrections():
    d, rows = ct.parse_page(NEW_PAGE)
    assert d == date(2016, 11, 9)
    assert [r["company"] for r in rows] == ["NetCentrics Corp.", "Lockheed Martin Corp."]
    assert rows[0]["modification"] and rows[0]["small_business"] and rows[0]["agency"] == "Army"
    assert rows[1]["amount"] == 1.2e9


def test_fetch_one_writes_first_parsable_capture(tmp_path, monkeypatch):
    monkeypatch.setattr(ct, "DOD_PAGES", tmp_path)
    monkeypatch.setattr(ct, "WAYBACK_PAUSE", 0.0)

    def handler(req: httpx.Request) -> httpx.Response:
        if "2015" in str(req.url):
            return httpx.Response(200, text="<html>redirect stub</html>")
        return httpx.Response(200, text=NEW_PAGE)

    c = httpx.Client(transport=httpx.MockTransport(handler))
    st = ct._fetch_one(c, "new", 1000857, ["20150101", "20160101"], ["u1", "u2"])
    assert st == "ok"
    assert nm.read_gz(ct._page_path("new", 1000857)).decode() == NEW_PAGE


def test_usaspending_quarters():
    q = ct._quarters(date(2008, 4, 1))
    assert q[0] == (date(2007, 10, 1), date(2007, 12, 31))
    assert q[-1] == (date(2008, 4, 1), date(2008, 6, 30))


# --------------------------------------------------------------------------------------
# Lobbying

LD2 = """<?xml version="1.0" encoding="utf-8"?>
<LOBBYINGDISCLOSURE2><organizationName>{reg}</organizationName><firstName></firstName>
<lastName></lastName><state>DC</state><selfSelect>{self}</selfSelect>
<clientName>{client}</clientName><clientGovtEntity>N</clientGovtEntity>
<senateID>{sid}</senateID><houseID>1</houseID><reportYear>2015</reportYear>
<reportType>{rt}</reportType><terminationDate></terminationDate><noLobbying></noLobbying>
<income>{inc}</income><expenses>{exp}</expenses><expensesMethod></expensesMethod>
<signedDate>{signed}</signedDate>
<alis><ali_info><issueAreaCode>DEF</issueAreaCode><specific_issues><description>Defense
appropriations</description></specific_issues><federal_agencies>U.S. SENATE, DOD</federal_agencies>
<lobbyists><lobbyist><lobbyistFirstName>Jane</lobbyistFirstName><lobbyistLastName>Doe
</lobbyistLastName><coveredPosition>Former staff</coveredPosition></lobbyist></lobbyists>
</ali_info><ali_info><issueAreaCode>TAX</issueAreaCode><specific_issues><description>
</description></specific_issues><federal_agencies></federal_agencies></ali_info></alis>
</LOBBYINGDISCLOSURE2>"""


def _ld2(**kw) -> bytes:
    base = {"reg": "Firm LLP", "self": "N", "client": "The Boeing Company", "sid": "1-2",
            "rt": "Q1", "inc": "30000.00", "exp": "", "signed": "4/13/2015 4:23:34 PM"}  # fmt: skip
    base.update(kw)
    return LD2.format(**base).encode()


def test_parse_filing_fields():
    r = lb.parse_filing(_ld2(), "300001")
    assert r["client"] == "The Boeing Company" and r["income"] == 30000.0
    assert r["signed"] == datetime(2015, 4, 13, 16, 23, 34)
    assert r["issue_codes"] == ["DEF", "TAX"]
    assert r["covered_lobbyists"] == ["Jane Doe"]
    assert r["agencies"] == ["DOD", "U.S. SENATE"]
    assert lb.parse_filing(b"<not xml", "x") is None


def test_parse_zip_and_quarterly_amendment_replaces_original():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("1.xml", _ld2())
        z.writestr("2.xml", _ld2(rt="1A", inc="50000.00", signed="6/1/2015 10:00:00 AM"))
        z.writestr("3.xml", _ld2(reg="Boeing", self="Y", sid="9-9", inc="", exp="1000000"))
    df = lb.parse_zip(buf.getvalue())
    assert df.height == 3
    df = df.with_columns(
        pl.col("signed").dt.date().alias("filing_date"),
        pl.lit(1).alias("quarter"),
        pl.lit("BA@1").alias("security_id"),
        pl.when(pl.col("self_select") == "Y")
        .then(pl.col("expenses"))
        .otherwise(pl.col("income"))
        .alias("amount"),
        (pl.col("self_select") == "Y").alias("self_filer"),
        pl.col("covered_lobbyists").list.len().alias("n_covered"),
    )
    df = nm.add_known(df, "filing_date")
    early = lb.quarterly(asof=date(2015, 5, 1), df=df)
    # the in-house expenses already include the outside firm's fee: not added again
    assert early["amount"].to_list() == [1_000_000.0]
    assert early["outside_amount"].to_list() == [30_000.0]
    late = lb.quarterly(df=df)
    assert late["amount"].to_list() == [1_000_000.0]
    assert late["outside_amount"].to_list() == [50_000.0]  # the amendment replaced 30,000
    assert late["known"].to_list() == [date(2015, 6, 2)]


def test_quarterly_takes_the_larger_of_inhouse_and_outside():
    rows = [  # (senate_id, self_filer, amount): in-house below its outside firms' sum
        ("9-9", True, 40_000.0), ("1-2", False, 30_000.0), ("3-4", False, 20_000.0),
    ]  # fmt: skip
    df = pl.DataFrame(
        {
            "security_id": ["BA@1"] * 3,
            "report_year": [2015] * 3,
            "quarter": [1] * 3,
            "senate_id": [r[0] for r in rows],
            "self_filer": [r[1] for r in rows],
            "amount": [r[2] for r in rows],
            "registrant": ["Boeing", "Firm A", "Firm B"],
            "issue_codes": [["DEF"], ["TAX"], []],
            "n_covered": [1, 2, 0],
            "signed": [datetime(2015, 4, 10)] * 3,
            "known": [date(2015, 4, 13)] * 3,
        }
    )
    q = lb.quarterly(df=df)
    assert q["amount"].to_list() == [50_000.0]
    assert (q["inhouse_amount"][0], q["outside_amount"][0]) == (40_000.0, 50_000.0)
    # a pure outside-firm client is unaffected
    q = lb.quarterly(df=df.filter(~pl.col("self_filer")))
    assert q["amount"].to_list() == [50_000.0] and q["inhouse_amount"].to_list() == [0.0]


# --------------------------------------------------------------------------------------
# Congress

SENATE_PTR = """<html><body><h1>Periodic Transaction Report for 12/02/2026</h1>
<p class="muted"><strong> Filed  12/02/2026 @ 11:32 PM</strong></p>
<table class="table"><thead><tr class="header"><th>#</th><th>Transaction Date</th>
<th>Owner</th><th>Ticker</th><th>Asset Name</th><th>Asset Type</th><th>Type</th>
<th>Amount</th><th>Comment</th></tr></thead><tbody>
<tr><td>1</td><td> 11/16/2026 </td><td>Spouse</td><td> -- </td><td> PENNSYLVANIA ST GO
<div class="text-muted"><em>Rate/Coupon:</em> 5%</div></td><td>Municipal Security</td>
<td>Purchase</td><td>$100,001 - $250,000</td><td>--</td></tr>
<tr><td>2</td><td>01/29/2014</td><td>Self</td><td><a href="#">MSFT</a></td>
<td>Microsoft Corporation (NASDAQ)</td><td>Stock</td><td>Sale (Partial)</td>
<td>Over $50,000,000</td><td>--</td></tr>
</tbody></table></body></html>"""


def test_parse_senate_ptr():
    filed, rows = cg.parse_senate_ptr(SENATE_PTR)
    assert filed == datetime(2026, 12, 2, 23, 32)
    assert rows[0]["asset_name"] == "PENNSYLVANIA ST GO" and rows[0]["ticker"] is None
    assert (rows[0]["amount_low"], rows[0]["amount_high"]) == (100_001, 250_000)
    assert rows[1]["ticker"] == "MSFT" and rows[1]["type"] == "Sale (Partial)"
    assert rows[1]["transaction_date"] == date(2014, 1, 29)
    assert (rows[1]["amount_low"], rows[1]["amount_high"]) == (50_000_001, None)


def test_efd_session_agrees_then_searches():
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append((req.method, req.url.path))
        if req.url.path == "/search/home/" and req.method == "GET":
            return httpx.Response(
                200,
                text='<input name="csrfmiddlewaretoken" value="tok123">',
                headers={"Set-Cookie": "csrftoken=abc; Path=/"},
            )
        if req.url.path == "/search/home/":
            assert b"prohibition_agreement=1" in req.content
            assert req.headers["Referer"].endswith("/search/home/")
            return httpx.Response(200, text="ok")
        if req.url.path == "/search/report/data/":
            assert req.headers["X-CSRFToken"] == "abc"
            row = ["Ann", "Smith", "Smith, Ann (Senator)",
                   '<a href="/search/view/ptr/u-1/">Periodic Transaction Report for 01/02/2015'
                   " (Amendment)</a>", "01/02/2015"]  # fmt: skip
            return httpx.Response(200, json={"recordsTotal": 1, "data": [row]})
        return httpx.Response(200, text="search")

    orig = nm.client
    nm.client = lambda **kw: httpx.Client(transport=httpx.MockTransport(handler))
    try:
        efd = cg.Efd(pause=0)
        res = efd.search(0)
    finally:
        nm.client = orig
    r = cg._row(res["data"][0])
    assert r["doc_id"] == "u-1" and r["electronic"] and r["amendment"]
    assert r["filing_date"] == date(2015, 1, 2)
    assert ("POST", "/search/home/") in seen


HOUSE_TEXT = """Periodic Transaction Report
transaction
type
Date
notification
Date
amount
DC
Berkshire hathaway Inc. New (BRK.B)
P
02/27/2015
02/27/2015
$25,000,001 -
$50,000,000
F
ILINg
S
TATUS
:
New
D
ESCRIPTION
:
250 shares.
apple Inc. (aaPL) [ST]
S (partial)
1/2/2015 1/5/2015
$1,001 - $15,000
Filing ID #20002776"""


def test_parse_house_text():
    rows = cg.parse_house_text(HOUSE_TEXT)
    assert len(rows) == 2
    assert rows[0]["owner"] == "Dependent Child" and rows[0]["ticker"] == "BRK.B"
    assert rows[0]["amount_low"] == 25_000_001 and rows[0]["type"] == "Purchase"
    assert rows[1]["owner"] == "Self" and rows[1]["ticker"] == "AAPL"
    assert rows[1]["asset_type"] == "ST" and rows[1]["type"] == "Sale (Partial)"
    assert rows[1]["transaction_date"] == date(2015, 1, 2)
    assert cg.parse_house_text("#MISSING") == []


def _pdf(content: bytes, cmap: bytes, form: bool = False) -> bytes:
    """A tiny unencrypted PDF with one Type0 font and a ToUnicode map; with ``form`` the
    page only draws a Form XObject holding ``content`` (as House PTRs do from 2022)."""
    page = b"<< /Type /Page /Parent 2 0 R /Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>"
    if form:
        page = b"<< /Type /Page /Parent 2 0 R /Resources << /XObject << /X0 7 0 R >> >> /Contents 4 0 R >>"
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        page,
        None,  # content stream
        b"<< /Type /Font /Subtype /Type0 /Encoding /Identity-H /ToUnicode 6 0 R >>",
        None,  # cmap stream
    ] + ([None] if form else [])
    out = bytearray(b"%PDF-1.4\n")
    for i, o in enumerate(objs, 1):
        if i == 4:
            z = zlib.compress(b"q /X0 Do Q" if form else content)
            body = b"<< /Filter /FlateDecode /Length %d >>\nstream\n" % len(z) + z + b"\nendstream"
        elif i == 7:
            z = zlib.compress(content)
            body = (
                b"<< /Type /XObject /Subtype /Form /Resources << /Font << /F1 5 0 R >> >> "
                b"/Filter /FlateDecode /Length %d >>\nstream\n" % len(z) + z + b"\nendstream"
            )
        elif i == 6:
            body = b"<< /Length %d >>\nstream\n" % len(cmap) + cmap + b"\nendstream"
        else:
            body = o
        out += b"%d 0 obj\n" % i + body + b"\nendobj\n"
    out += b"trailer\n<< /Root 1 0 R >>\n%%EOF\n"
    return bytes(out)


def test_pdf_text_cmap_and_mac_glyph_fallback():
    cmap = b"beginbfrange\n<0033><0033><0050>\nendbfrange\nbeginbfchar\n<0044><0061>\nendbfchar"
    # "P" and "a" from the map; "e" (glyph 0x48) and "1" (0x14) from the glyph-order fallback
    content = b"BT /F1 12 Tf <00330044> Tj 0 -14 Td <00480014> Tj ET"
    assert cg.pdf_text(_pdf(content, cmap)) == "Pa\ne1"
    assert cg.pdf_text(_pdf(content, cmap, form=True)) == "Pa\ne1"


def test_rc4_known_vector():
    assert cg._rc4(b"Key", b"Plaintext").hex() == "bbf316e8d940af0ad3"


def test_amount_range():
    assert cg.amount_range("$1,001 - $15,000") == (1001.0, 15000.0)
    assert cg.amount_range("Spouse/DC Over $1,000,000") == (1_000_001.0, None)
    assert cg.amount_range(None) == (None, None)


def test_map_tickers_point_in_time(monkeypatch):
    tm = pl.DataFrame(
        {
            "security_id": ["WM@old", "WM@new", "BRK.B@1"],
            "ticker": ["WM", "WM", "BRK.B"],
            "start_date": [date(2004, 1, 1), date(2009, 1, 1), date(2004, 1, 1)],
            "end_date": [date(2008, 9, 30), date(2026, 1, 1), date(2026, 1, 1)],
        }
    )
    monkeypatch.setattr(cg, "_ticker_map", lambda: tm)
    df = pl.DataFrame(
        {
            "ticker": ["WM", "WM", "BRK/B"],
            "asset_name": ["a", "b", "c"],
            "transaction_date": [date(2008, 1, 2), date(2015, 1, 2), date(2015, 1, 2)],
            "filing_date": [date(2008, 2, 1), date(2015, 2, 1), date(2015, 2, 1)],
        }
    )
    out = cg.map_tickers(df.filter(pl.col("ticker").is_not_null()), matcher=_matcher())
    assert out["security_id"].to_list() == ["WM@old", "WM@new", "BRK.B@1"]
