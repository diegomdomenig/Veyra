import json
from datetime import date

import httpx
import polars as pl
import pytest

from veyra import finra
from veyra.finra import ats, short_interest, short_volume


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(finra.FinraHttp, "_sleep", staticmethod(lambda *a, **k: None))


# --------------------------------------------------------------------------- short volume

OLD = b"Date|Symbol|ShortVolume|TotalVolume|Market\n20090803|A|193221|671062|Q\n20090803|BF.B|10|20|Q\n6700"
NEW = (
    b"Date|Symbol|ShortVolume|ShortExemptVolume|TotalVolume|Market\r\n"
    b"20261208|A|317916.038584|4501|619611.863860|B,Q,N\r\n"
    b"20261208|BF/B|392067.5|244|655332.8|B,Q,N\r\n"
)


def test_parse_old_format_without_exempt_column_and_trailer():
    df = short_volume.parse(OLD)
    assert df.height == 2
    assert df["date"].to_list() == [date(2009, 8, 3)] * 2
    assert df["short_exempt_volume"].is_null().all()
    assert df.row(0, named=True)["total_volume"] == 671062.0


def test_parse_new_format_fractional():
    df = short_volume.parse(NEW)
    r = df.row(1, named=True)
    assert r["symbol"] == "BF/B" and r["short_volume"] == pytest.approx(392067.5)
    assert r["short_exempt_volume"] == 244.0 and r["markets"] == "B,Q,N"


def test_parse_header_only_and_empty():
    hdr = b"Date|Symbol|ShortVolume|ShortExemptVolume|TotalVolume|Market\n0"
    assert short_volume.parse(hdr).height == 0
    assert short_volume.parse(b"").height == 0


def test_consolidate_prefers_cnms_and_sums_facilities():
    d1, d2 = date(2018, 7, 31), date(2018, 8, 1)
    fac = pl.DataFrame(
        {
            "date": [d1, d1, d1, d2],
            "symbol": ["A", "A", "B", "A"],
            "short_volume": [1.0, 2.0, 5.0, 100.0],
            "short_exempt_volume": [None, 1.0, None, 0.0],
            "total_volume": [10.0, 20.0, 50.0, 1000.0],
            "markets": ["Q", "N", "Q", "Q"],
        }
    )
    cnms = pl.DataFrame(
        {
            "date": [d2],
            "symbol": ["A"],
            "short_volume": [7.0],
            "short_exempt_volume": [0.0],
            "total_volume": [70.0],
            "markets": ["B,Q,N"],
        }
    )
    out = short_volume.consolidate(cnms, fac).sort("date", "symbol")
    assert out.height == 3
    a1 = out.row(0, named=True)
    assert (a1["short_volume"], a1["total_volume"], a1["markets"], a1["source"]) == (
        3.0,
        30.0,
        "N,Q",
        "FAC",
    )
    assert a1["short_exempt_volume"] == 1.0
    assert out.row(1, named=True)["short_exempt_volume"] is None  # B: all null stays null
    a2 = out.row(2, named=True)
    assert (a2["short_volume"], a2["source"]) == (7.0, "CNMS")  # facility row ignored


def test_prefixes_switch_to_consolidated():
    assert short_volume.prefixes_for(date(2018, 7, 31)) == ("FNSQ", "FNYX", "FNRA")
    assert short_volume.prefixes_for(date(2018, 8, 1)) == ("CNMS",)


def test_build_year_sums_every_fallback_facility(tmp_path, monkeypatch):
    """A later session without a CNMS file is the sum of all four NMS facilities, Chicago
    (FNQC) included: download fetches it, so the build must read it."""
    monkeypatch.setattr(short_volume, "DIR", tmp_path / "raw")
    monkeypatch.setattr(short_volume, "CLEAN", tmp_path / "clean")
    d = date(2022, 1, 3)
    for prefix, (sv, tv, mk) in {"FNSQ": (1, 10, "Q"), "FNQC": (2, 20, "B"),
                                 "FNYX": (3, 30, "N"), "FNRA": (4, 40, "D")}.items():  # fmt: skip
        body = f"Date|Symbol|ShortVolume|ShortExemptVolume|TotalVolume|Market\n{d:%Y%m%d}|A|{sv}|0|{tv}|{mk}\n"
        finra.write_gz(short_volume.raw_path(prefix, d), body.encode())
    tm = pl.DataFrame({"security_id": ["S"], "ticker": ["A"], "start_date": [date(2020, 1, 1)],
                       "end_date": [date(2025, 1, 1)]})  # fmt: skip
    r = short_volume.build_year(2022, tm).row(0, named=True)
    assert (r["short_volume"], r["total_volume"], r["markets"]) == (10.0, 100.0, "B,D,N,Q")
    assert r["source"] == "FAC" and r["security_id"] == "S"


# --------------------------------------------------------------------------- short interest


@pytest.mark.parametrize(
    "settle,pub",
    [
        # FINRA's published schedule
        (date(2026, 11, 13), date(2026, 11, 24)),
        (date(2026, 11, 30), date(2026, 12, 9)),
        (date(2026, 12, 15), date(2026, 12, 24)),
        (date(2026, 12, 31), date(2027, 1, 12)),
        (date(2027, 6, 15), date(2027, 6, 25)),  # across Juneteenth (observed Fri 18th)
        (date(2027, 12, 15), date(2027, 12, 27)),  # across Christmas (observed Fri 24th)
        # Nasdaq releases
        (date(2018, 11, 15), date(2018, 11, 27)),
        (date(2019, 1, 15), date(2019, 1, 25)),
    ],
)
def test_publication_is_seventh_business_day(settle, pub):
    assert short_interest.publication_date(settle) == pub
    assert short_interest.known_date(settle) > pub


def test_targets_and_candidates():
    t = short_interest.targets(date(2024, 3, 1), date(2024, 4, 30))
    assert t == [date(2024, 3, 15), date(2024, 3, 31), date(2024, 4, 15), date(2024, 4, 30)]
    # March 31 2024 is a Sunday and the 29th Good Friday: the 28th is tried first
    assert short_interest.candidates(date(2024, 3, 31))[0] == date(2024, 3, 28)
    assert short_interest.candidates(date(2026, 11, 15))[0] == date(2026, 11, 13)


SI_HDR = (
    "accountingYearMonthNumber|symbolCode|issueName|issuerServicesGroupExchangeCode|"
    "marketClassCode|currentShortPositionQuantity|previousShortPositionQuantity|stockSplitFlag|"
    "averageDailyVolumeQuantity|daysToCoverQuantity|revisionFlag|changePercent|"
    "changePreviousNumber|settlementDate"
)


def test_parse_si_plain_and_quoted():
    plain = (
        SI_HDR
        + "\n20171229|BFB|Brown-forman Class B|A|NYSE|4007596|4336249||546471|7.33||-7.58|-328653|2017-12-29\n"
    ).encode()
    quoted_hdr = "|".join(f'"{c}"' for c in SI_HDR.split("|"))
    quoted = (
        quoted_hdr
        + '\n"20260915"|"A"|"Agilent | Co"|"A"|"NYSE"|"5078629"|"5677007"||"2001064"|"2.54"|"R"|"-10.54"|"-598378"|"2026-09-15"\n'
    ).encode()
    a = short_interest._tidy(short_interest.parse_cdn(plain), "cdn").row(0, named=True)
    assert a["symbol"] == "BFB" and a["short_interest"] == 4007596
    assert a["days_to_cover"] == 7.33 and a["revision_flag"] is None
    assert a["settlement_date"] == date(2017, 12, 29)
    b = short_interest._tidy(short_interest.parse_cdn(quoted), "cdn").row(0, named=True)
    assert b["issue_name"] == "Agilent | Co" and b["revision_flag"] == "R"
    assert b["avg_daily_volume"] == 2001064


# --------------------------------------------------------------------------- symbol mapping


def _tm():
    return pl.DataFrame(
        {
            "security_id": ["BRK.B@1", "WM@old", "WM@new", "AB@1", "A.B@2"],
            "ticker": ["BRK.B", "WM", "WM", "AB", "A.B"],
            "start_date": [date(2004, 1, 2), date(2004, 1, 2), date(2010, 1, 4)]
            + [date(2004, 1, 2)] * 2,
            "end_date": [date(2026, 12, 8), date(2008, 9, 25), date(2026, 12, 8)]
            + [date(2026, 12, 8)] * 2,
        }
    )


def test_map_security_exact_collapsed_reuse_and_grace():
    df = pl.DataFrame(
        {
            "d": [date(2020, 1, 2)] * 3 + [date(2008, 9, 30), date(2009, 6, 1), date(2015, 1, 2)],
            "symbol": ["BRK/B", "BRKB", "BRK.B", "WM", "WM", "WM"],
        }
    )
    out = finra.map_security(df, "d", "symbol", _tm())
    got = {
        (r["symbol"], r["d"]): (r["security_id"], r["map_how"]) for r in out.iter_rows(named=True)
    }
    assert got[("BRK/B", date(2020, 1, 2))] == ("BRK.B@1", "collapsed")
    assert got[("BRKB", date(2020, 1, 2))] == ("BRK.B@1", "collapsed")
    assert got[("BRK.B", date(2020, 1, 2))] == ("BRK.B@1", "exact")
    assert got[("WM", date(2008, 9, 30))] == ("WM@old", "exact")  # 5 days after: grace
    assert got[("WM", date(2009, 6, 1))] == (None, None)  # between the two lives
    assert got[("WM", date(2015, 1, 2))] == ("WM@new", "exact")


def test_map_security_exact_wins_and_ambiguity_is_unmapped():
    tm = _tm()
    df = pl.DataFrame({"d": [date(2020, 1, 2)] * 2, "symbol": ["AB", "A/B"]})
    out = finra.map_security(df, "d", "symbol", tm).sort("symbol")
    # "AB" exact-matches AB@1 even though A.B collapses to AB as well
    assert out.filter(pl.col("symbol") == "AB")["security_id"].item() == "AB@1"
    # "A/B" collapses to AB, which matches both AB@1 and A.B@2: left unmapped
    assert out.filter(pl.col("symbol") == "A/B")["security_id"].item() is None


# --------------------------------------------------------------------------- HTTP


def test_http_403_is_none_and_5xx_retried():
    calls = {"n": 0}

    def handler(req: httpx.Request) -> httpx.Response:
        if "missing" in str(req.url):
            return httpx.Response(403, text="AccessDenied")
        calls["n"] += 1
        if calls["n"] < 3:
            return httpx.Response(503)
        return httpx.Response(200, content=b"ok")

    with finra.FinraHttp(transport=httpx.MockTransport(handler), max_rps=1000) as h:
        assert h.get("https://cdn.finra.org/missing.txt") is None
        assert h.get("https://cdn.finra.org/x.txt") == b"ok"
    assert calls["n"] == 3


def test_api_pages_follows_offsets():
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        body = json.loads(req.content)
        seen.append(body["offset"])
        assert body["compareFilters"][0]["fieldValue"] == "2026-11-30"
        return httpx.Response(
            200, content=f"page{body['offset']}".encode(), headers={"record-total": "12000"}
        )

    with finra.FinraHttp(transport=httpx.MockTransport(handler), max_rps=1000) as h:
        pages = finra.api_pages(h, "consolidatedShortInterest", {"settlementDate": "2026-11-30"})
    assert seen == [0, 5000, 10000]
    assert pages == [b"page0", b"page5000", b"page10000"]


def test_api_pages_empty():
    def handler(req):
        return httpx.Response(200, content=b"", headers={"record-total": "0"})

    with finra.FinraHttp(transport=httpx.MockTransport(handler), max_rps=1000) as h:
        assert finra.api_pages(h, "weeklySummary", {"weekStartDate": "2014-01-06"}) == []


# --------------------------------------------------------------------------- calendar, ATS


def test_add_sessions_skips_weekends_and_holidays():
    assert finra.add_sessions(date(2026, 12, 24), 1) == date(2026, 12, 28)
    assert finra.add_sessions(date(2026, 12, 5), 1) == date(2026, 12, 7)  # from a Saturday


def test_ats_weeks_are_mondays():
    w = ats.weeks(date(2021, 12, 8), date(2021, 12, 31))
    assert w == [date(2021, 12, 6), date(2021, 12, 13), date(2021, 12, 20), date(2021, 12, 27)]


def test_api_pages_raises_when_the_pages_stop_early():
    def handler(req):
        if json.loads(req.content)["offset"]:
            return httpx.Response(404)
        return httpx.Response(200, content=b"p", headers={"record-total": "12000"})

    with (
        finra.FinraHttp(transport=httpx.MockTransport(handler), max_rps=1000) as h,
        pytest.raises(RuntimeError, match="offset 5000"),
    ):
        finra.api_pages(h, "weeklySummary", {"weekStartDate": "2022-01-03"})


def test_pages_count_as_complete_only_when_all_are_written(tmp_path, monkeypatch):
    finra.write_pages(tmp_path, "2022-01-03", [b"a", b"b", b"c"])
    assert finra.pages_complete(tmp_path, "2022-01-03")
    finra.write_pages(tmp_path, "2022-01-03", [b"d", b"e"])  # a shorter answer
    left = sorted(p.name for p in tmp_path.glob("*.gz"))
    assert left == ["2022-01-03_p000.csv.gz", "2022-01-03_p001.csv.gz"]
    assert finra.read_gz(tmp_path / left[0]) == b"d"

    write = finra.write_gz

    def crash(path, body):
        if "_p001" in path.name:
            raise OSError("disk full")
        write(path, body)

    monkeypatch.setattr(finra, "write_gz", crash)
    with pytest.raises(OSError):
        finra.write_pages(tmp_path, "2022-01-10", [b"a", b"b", b"c"])
    assert not finra.pages_complete(tmp_path, "2022-01-10")
