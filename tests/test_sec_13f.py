"""Form 13F holdings: parsing, units, amendments, CUSIP mapping by prices, known dates."""

from __future__ import annotations

import zipfile
from datetime import date, timedelta

import polars as pl
import pytest

from veyra.sec import holdings13f as H

Q = [date(2019, 3, 31), date(2019, 6, 30), date(2019, 9, 30), date(2019, 12, 31),
     date(2020, 3, 31), date(2020, 6, 30)]  # fmt: skip


# ------------------------------------------------------------------------------- CUSIPs


def test_cusip_check_digit_and_repairs():
    assert H.cusip_valid("037833100")  # Apple
    assert H.cusip_valid("30303M102")  # Facebook / Meta
    assert not H.cusip_valid("037833101")
    assert H.normalize_cusip("37833100") == "037833100"  # leading zero dropped
    assert H.normalize_cusip("4225108  ") == "004225108"  # two zeros dropped, padded
    assert H.normalize_cusip("03783310") == "037833100"  # check digit left out
    assert H.normalize_cusip(" 30303m102 ") == "30303M102"
    assert H.normalize_cusip("") is None


def test_option_flag_from_title_and_cusip():
    df = pl.DataFrame(
        {
            "put_call": [None, None, "PUT", None, None, None],
            "title": ["COM", "CALL", "COM", "PUTS", "OPTION", "COM"],
            "cusip": ["037833100"] * 5 + ["037833950"],  # 95x: a put CUSIP made up by filers
        }
    )
    out = df.select(H.option_flag().alias("f"))["f"].to_list()
    assert out == [None, "CALL", "PUT", "PUT", "OPT", "OPT"]


# ------------------------------------------------------------------------------- parsing


def _write_zip(path, filing_date: str, value: str):
    tables = {
        "SUBMISSION.tsv": "ACCESSION_NUMBER\tFILING_DATE\tSUBMISSIONTYPE\tCIK\tPERIODOFREPORT\n"
        f"0000000001-23-000001\t{filing_date}\t13F-HR/A\t0000001234\t31-DEC-2022\n",
        "COVERPAGE.tsv": "ACCESSION_NUMBER\tREPORTCALENDARORQUARTER\tISAMENDMENT\tAMENDMENTNO\t"
        "AMENDMENTTYPE\tCONFDENIEDEXPIRED\tDATEDENIEDEXPIRED\tDATEREPORTED\t"
        "REASONFORNONCONFIDENTIALITY\tFILINGMANAGER_NAME\tREPORTTYPE\tFORM13FFILENUMBER\n"
        "0000000001-23-000001\t31-DEC-2022\tY\t1\tNEW HOLDINGS\tY\t15-FEB-2023\t14-FEB-2023\t"
        "Expired\tSOME CAPITAL LLC\t13F HOLDINGS REPORT\t028-00001\n",
        "SUMMARYPAGE.tsv": "ACCESSION_NUMBER\tOTHERINCLUDEDMANAGERSCOUNT\tTABLEENTRYTOTAL\t"
        "TABLEVALUETOTAL\tISCONFIDENTIALOMITTED\n0000000001-23-000001\t0\t1\t1500\tN\n",
        "INFOTABLE.tsv": "ACCESSION_NUMBER\tINFOTABLE_SK\tNAMEOFISSUER\tTITLEOFCLASS\tCUSIP\tFIGI\t"
        "VALUE\tSSHPRNAMT\tSSHPRNAMTTYPE\tPUTCALL\tINVESTMENTDISCRETION\tOTHERMANAGER\t"
        "VOTING_AUTH_SOLE\tVOTING_AUTH_SHARED\tVOTING_AUTH_NONE\n"
        f'0000000001-23-000001\t1\tApple Inc "new"\tCOM\t37833100\t\t{value}\t10000\tSH\t\tSOLE'
        "\t\t10000\t0\t0\n",
    }
    with zipfile.ZipFile(path, "w") as z:
        for name, text in tables.items():
            z.writestr(name, text)


def test_parse_zip(tmp_path):
    p = tmp_path / "2023q1_form13f.zip"
    _write_zip(p, "16-FEB-2023", "1500000")
    subs, rows = H.parse_zip(p)
    s = subs.row(0, named=True)
    assert s["filer_cik"] == 1234 and s["form"] == "13F-HR/A"
    assert s["period"] == date(2022, 12, 31) and s["filed"] == date(2023, 2, 16)
    assert s["amendment_type"] == "NEW HOLDINGS"
    assert s["date_reported"] == date(2023, 2, 14)  # confidential treatment ended
    assert s["table_value_filed"] == 1500
    r = rows.row(0, named=True)
    assert r["cusip"] == "037833100"
    assert r["issuer"] == 'APPLE INC "NEW"'  # quotes are data, not quoting
    assert r["value_filed"] == 1_500_000 and r["shares"] == 10_000


def test_zip_period_names():
    assert H._zip_period("2013q3_form13f.zip") == ("2013-07-01", "2013-09-30")
    assert H._zip_period("01mar2024-31may2024_form13f.zip") == ("2024-03-01", "2024-05-31")


# ------------------------------------------------------------------------------- units


def test_unit_fix_per_filing():
    cases = {
        "ok": [1.0, 1.01, 0.99],
        "dollars_as_000": [1000.0, 998.0, 1.0],
        "000_as_dollars": [0.001, 0.0011],
        "millions_off": [1e6, 1.02e6],
        "tenfold_two_rows": [10.0, 10.0],  # too few rows for a non-1000 power
        "tenfold": [10.0, 10.1, 9.9],
        "noisy": [1.0, 1.4, 30.0],
    }
    ratios = pl.DataFrame(
        {"accession": [k for k, v in cases.items() for _ in v],
         "ratio": [x for v in cases.values() for x in v]}
    )  # fmt: skip
    fix = dict(H.unit_fix(ratios).select("accession", "unit_fix").iter_rows())
    assert fix == pytest.approx(
        {"ok": 1.0, "dollars_as_000": 0.001, "000_as_dollars": 1000.0, "millions_off": 1e-6,
         "tenfold_two_rows": 1.0, "tenfold": 0.1, "noisy": 1.0}
    )  # fmt: skip


def test_scale_suspects_flags_inflated_filing():
    periods = [date(2020, 3, 31), date(2020, 6, 30), date(2020, 9, 30), date(2020, 12, 31),
               date(2021, 3, 31)]  # fmt: skip
    f = pl.DataFrame(
        {
            "accession": ["a", "b", "c", "d", "e", "big"],
            "filer_cik": [1, 1, 1, 1, 1, 2],
            "period": periods + [periods[0]],
            "known": [d + timedelta(days=45) for d in periods + [periods[0]]],
            "form": ["13F-HR"] * 6,
            # filer 1 reported shares and values x1000 in Q3 (prices still look right)
            "value_total": [2e9, 2.2e9, 2.1e12, 2.3e9, 2.4e9, 9e12],
        }
    )
    s = dict(H.scale_suspects(f).select("accession", "scale_suspect").iter_rows())
    # judged against earlier reports only: d and e still look normal next to a, b and c
    assert s == {"a": False, "b": False, "c": True, "d": False, "e": False, "big": True}


def _reports(totals: list[float], kinds: list[str | None]) -> pl.DataFrame:
    n = len(totals)
    periods = [date(2015 + i // 4, *((3, 31), (6, 30), (9, 30), (12, 31))[i % 4]) for i in range(n)]
    return pl.DataFrame(
        {
            "accession": [str(i) for i in range(n)], "filer_cik": [7] * n, "period": periods,
            "known": [d + timedelta(days=45) for d in periods], "form": ["13F-HR"] * n,
            "amendment_type": kinds, "value_total": totals,
        },
        schema_overrides={"amendment_type": pl.String},
    )  # fmt: skip


def test_scale_suspects_new_holdings_are_no_yardstick():
    add = "NEW HOLDINGS"
    # small additions outnumber the full reports: neither side is suspect
    f = _reports([9e10, 2e8, 1e8, 2e8, 1e8, 9e10], [None, add, add, add, add, None])
    assert not H.scale_suspects(f)["scale_suspect"].any()
    # but an addition far above the filer's usual total is
    f = _reports([1e9, 5e11], [None, add])
    assert H.scale_suspects(f)["scale_suspect"].to_list() == [False, True]
    # also where the filer has only ever filed additions
    f = _reports([2e9, 3e12], [add, add])
    assert H.scale_suspects(f)["scale_suspect"].to_list() == [False, True]


def test_scale_suspects_accepts_a_consolidated_book():
    f = _reports([7e10, 7e10, 1.9e12, 7.1e12], [None] * 4)
    assert H.scale_suspects(f)["scale_suspect"].to_list() == [False, False, True, True]
    assert H.large_jumps(f) == ["2"]  # 101 times is past what a sound book can clear
    fits = pl.DataFrame({"accession": ["2", "3"], "book_fits": [True, True]})
    assert H.scale_suspects(f, fits=fits)["scale_suspect"].to_list() == [False, False, False, True]


def test_book_checks():
    n = 600
    ids = [f"S{i}" for i in range(n)]
    q = date(2017, 3, 31)
    mcap = pl.DataFrame({"security_id": ids, "period": [q] * n, "mcap": [1e9] * n})

    def book(acc, value, px=1.0, k=n):
        return pl.DataFrame({
            "accession": [acc] * k, "security_id": ids[:k], "period": [q] * k,
            "value": [value] * k, "sh_prn": ["SH"] * k, "px_ratio": [px] * k,
            "put_call": [None] * k,
        }, schema_overrides={"put_call": pl.String})  # fmt: skip

    h = pl.concat([book("sound", 6e7), book("scaled", 1.6e9), book("mispriced", 6e7, 30.0),
                   book("narrow", 6e7, k=100)])  # fmt: skip
    got = dict(H.book_checks(h, mcap).iter_rows())
    assert got == {"sound": True, "scaled": False, "mispriced": False, "narrow": False}


def test_consensus_units_and_one_vote_per_filer():
    filings = pl.DataFrame(
        {
            "accession": ["a", "b", "c", "d"],
            "filer_cik": [1, 2, 3, 3],
            "period": [date(2022, 9, 30)] * 3 + [date(2022, 9, 30)],
            "scale": [1000.0, 1000.0, 1.0, 1.0],  # c and d: one filer's two filings, dollars
        }
    )
    rows = pl.DataFrame(
        {
            "accession": ["a", "b", "c", "d", "a"],
            "cusip": ["X"] * 4 + ["X"],
            "issuer": ["XCO"] * 5,
            "title": ["COM"] * 5,
            "value_filed": [5_000, 5_050, 5_000_000, 9_000_000, 50_000],
            "shares": [100_000, 100_000, 100_000, 100_000, 100_000],
            "sh_prn": ["SH"] * 5,
            "put_call": [None, None, None, None, "CALL"],
        }
    )
    cq = H.consensus(rows, filings)
    r = cq.row(0, named=True)
    assert r["n_filers"] == 3  # the option row and filer 3's second filing add no vote
    assert r["price"] == pytest.approx(50.5)  # median of filer medians 50, 50.5, 70


# ------------------------------------------------------------------------------- mapping


def _closes(sid: str, prices: list[float], periods=Q) -> pl.DataFrame:
    return pl.DataFrame({"security_id": sid, "period": periods, "close": prices,
                         "session": periods, "ticker": sid.split("@")[0]})  # fmt: skip


def _cq(cusip: str, issuer: str, prices: list[float], periods=Q) -> pl.DataFrame:
    n = len(periods)
    return pl.DataFrame({"cusip": cusip, "period": periods, "price": prices,
                         "n_filers": [50] * n, "value": [1e9] * n, "issuer": issuer,
                         "title": "COM"})  # fmt: skip


def test_build_map_validates_with_prices():
    closes = pl.concat(
        [
            _closes("ACME@2004", [10.0, 11.0, 12.0, 13.0, 14.0, 15.0]),
            # same name word, prices nowhere near
            _closes("ACMB@2010", [40.0, 41.0, 42.0, 43.0, 44.0, 45.0]),
            # an unrelated stock that happens to trade at ACME's price twice
            _closes("ZZZ@2004", [10.0, 11.0, 20.0, 20.0, 20.0, 20.0]),
        ]
    )
    names = pl.DataFrame({"security_id": ["ACME@2004", "ACMB@2010", "ZZZ@2004"],
                          "names": [["ACME CORP"], ["ACME BRANDS INC"], ["ZETA ZULU"]]})  # fmt: skip
    cq = pl.concat(
        [
            _cq("000000AA1", "ACME CORP", [10.0, 11.0, 12.05, 13.0, 14.0, 15.0]),
            # a CUSIP filers keep using after its issuer was absorbed: prices diverge later
            _cq("000000BB2", "ACME CORP OLD", [10.0, 11.0, 12.0, 30.0, 31.0, 32.0]),
        ]
    )
    m = H.build_map(cq, closes, names)
    ok = m.filter(pl.col("status") == "ok")
    aa = ok.filter(pl.col("cusip") == "000000AA1").row(0, named=True)
    assert aa["security_id"] == "ACME@2004"
    assert (aa["from_period"], aa["to_period"]) == (Q[0], Q[-1])
    bb = ok.filter(pl.col("cusip") == "000000BB2")
    # the run of agreeing quarters is kept, the later quarters are not
    assert bb.select("security_id", "from_period", "to_period").rows() == [
        ("ACME@2004", Q[0], Q[2])
    ]
    assert "ZZZ@2004" not in ok["security_id"].to_list()  # no name, too few quarters
    assert "ACMB@2010" not in ok["security_id"].to_list()  # name only
    # ...and neither is even a candidate: no name in common / never priced alike
    assert m.filter(pl.col("security_id").is_in(["ZZZ@2004", "ACMB@2010"])).height == 0

    # on prices alone, a long enough agreeing run is accepted but flagged
    m2 = H.build_map(cq, closes, names, price_only_quarters=2)
    z = m2.filter(pl.col("security_id") == "ZZZ@2004")
    assert z["status"].to_list() == ["lost_to_other"] * z.height  # ACME is the better match

    # holding rows get the security only inside the validated interval
    rows = pl.DataFrame({"cusip": ["000000BB2"] * 2 + ["000000AA1"],
                         "period": [Q[1], Q[4], Q[4]]})  # fmt: skip
    got = H.assign(rows.lazy(), H.map_intervals(m)).collect()["security_id"].to_list()
    assert got == ["ACME@2004", None, "ACME@2004"]


def test_build_map_share_classes_by_name():
    # two classes trading within the tolerance of each other: the name decides
    closes = pl.concat(
        [
            _closes("GOOGL@2014", [100.0, 101.0, 102.0, 103.0, 104.0, 105.0]),
            _closes("GOOG@2014", [99.6, 100.6, 101.6, 102.6, 103.6, 104.6]),
        ]
    )
    names = pl.DataFrame({"security_id": ["GOOGL@2014", "GOOG@2014"],
                          "names": [["ALPHABET INC CLASS A"], ["ALPHABET INC CLASS C CAPITAL"]]})  # fmt: skip
    cq = _cq("02079K305", "ALPHABET INC", [100.0, 101.0, 102.0, 103.0, 104.0, 105.0])
    m = H.build_map(cq, closes, names, figi=pl.DataFrame({"cusip": ["02079K305"],
                                                          "security_id": ["GOOGL@2014"]}))  # fmt: skip
    ok = m.filter(pl.col("status") == "ok")
    assert ok["security_id"].to_list() == ["GOOGL@2014"]
    assert ok["method"].to_list() == ["figi+price"]
    assert m.filter(pl.col("security_id") == "GOOG@2014")["status"].to_list() == ["lost_to_other"]


def test_build_map_openfigi_contradiction_rejects():
    # a fund whose NAV happens to track a stock's price, with a word in common
    closes = _closes("CENT@2004", [10.0, 11.0, 12.0, 13.0, 14.0, 15.0])
    names = pl.DataFrame({"security_id": ["CENT@2004"], "names": [["CENTURY CORP"]]})
    cq = _cq("000000CC3", "CENTURY ETF TR", [10.0, 11.0, 12.0, 13.0, 14.0, 15.0])
    assert H.build_map(cq, closes, names)["status"].to_list() == ["ok"]  # prices + a word
    answers = pl.DataFrame({"cusip": ["000000CC3"], "composite_figi": ["BBG0FUND"],
                            "figi_ticker": ["CETF"], "figi_name": ["CENTY ETF"],
                            "security_type": ["ETP"]})  # fmt: skip
    m = H.build_map(cq, closes, names, figi_answers=answers)
    assert m["status"].to_list() == ["figi_conflict"]


def test_name_score():
    assert H.name_score("INTERNATIONAL BUSINESS MACHS", ["INTERNATIONAL BUSINESS MACHINES"]) > 0
    assert H.name_score("PHARMA INC", ["PHARMACYCLICS"]) > 0  # prefix
    assert H.name_score("APPLE INC", ["APPLIED MATERIALS"]) == 0
    assert H.name_score("INC CORP", ["ANYTHING"]) == 0  # nothing distinctive


# ------------------------------------------------------------------------------- point in time


def test_known_is_next_session_after_filing():
    sess = pl.Series([date(2024, 2, 13), date(2024, 2, 14), date(2024, 2, 16), date(2024, 2, 20)])
    df = pl.DataFrame({"filed": [date(2024, 2, 13), date(2024, 2, 14), date(2024, 2, 17),
                                 date(2024, 2, 20)]})  # fmt: skip
    got = df.select(H.known_after(pl.col("filed"), sess))["filed"].to_list()
    # filed Tuesday -> Wednesday; Wednesday -> Friday (Thursday closed); Saturday -> Tuesday
    assert got == [date(2024, 2, 14), date(2024, 2, 16), date(2024, 2, 20), None]


def _filings() -> pl.DataFrame:
    rows = [
        # accession, form, amendment type, known
        ("orig", "13F-HR", None, date(2020, 2, 14)),
        ("conf", "13F-HR/A", "NEW HOLDINGS", date(2020, 11, 16)),  # confidential, later public
        ("rest", "13F-HR/A", "RESTATEMENT", date(2020, 3, 2)),
        ("late", "13F-HR/A", "NEW HOLDINGS", date(2020, 2, 20)),  # before the restatement
        ("nt", "13F-NT", None, date(2020, 2, 14)),
    ]
    return pl.DataFrame(
        {
            "accession": [r[0] for r in rows],
            "filer_cik": [7, 7, 7, 7, 8],
            "period": [date(2019, 12, 31)] * 5,
            "form": [r[1] for r in rows],
            "amendment_type": [r[2] for r in rows],
            "known": [r[3] for r in rows],
            "filed": [r[3] for r in rows],
        }
    )


def test_amendments_point_in_time():
    f = _filings()
    acc = lambda d: sorted(H.effective_filings(f, d)["accession"].to_list())  # noqa: E731
    assert acc(date(2020, 2, 13)) == []  # nothing public yet
    assert acc(date(2020, 2, 14)) == ["orig"]  # notices carry no holdings
    assert acc(date(2020, 2, 25)) == ["late", "orig"]  # new holdings add to the original
    assert acc(date(2020, 3, 2)) == ["rest"]  # a restatement replaces everything before it
    assert acc(date(2020, 12, 1)) == ["conf", "rest"]  # later confidential rows are added


def test_holdings_asof_uses_latest_period_per_filer():
    f = _filings().filter(pl.col("accession") == "orig")
    f = pl.concat(
        [
            f,
            f.with_columns(
                pl.lit("next").alias("accession"),
                pl.lit(date(2020, 3, 31)).alias("period"),
                pl.lit(date(2020, 5, 15)).alias("known"),
            ),
        ]
    )
    h = pl.DataFrame({"accession": ["orig", "next"], "security_id": ["A", "A"], "shares": [1, 2]})
    assert H.holdings_asof(date(2020, 5, 14), h, f)["shares"].to_list() == [1]
    assert H.holdings_asof(date(2020, 5, 15), h, f)["shares"].to_list() == [2]


# ------------------------------------------------------------------------------- batching


def _multi_period_fixture() -> tuple[pl.DataFrame, pl.DataFrame]:
    """Filings over four report periods (one an odd date), plus one with no period; holding
    rows with plain shares, options, small rows and a row of an unknown accession."""
    periods = [date(2019, 3, 31), date(2019, 6, 30), date(2019, 9, 30), date(2019, 5, 15)]
    acc, cik, per, scale = [], [], [], []
    for i, p in enumerate(periods):
        for f in range(3):
            acc.append(f"p{i}f{f}")
            cik.append(f + 1)
            per.append(p)
            scale.append(1000.0 if f < 2 else 1.0)
    acc.append("nop")
    cik.append(9)
    per.append(None)
    scale.append(1000.0)
    filings = pl.DataFrame(
        {"accession": acc, "filer_cik": cik, "period": per, "scale": scale},
        schema_overrides={"period": pl.Date},
    )
    rows = []
    for j, (a, s) in enumerate(zip(acc, scale, strict=True)):
        k = 1.0 if s == 1000.0 else 1000.0  # same dollars whatever the unit
        m = 1.0 + 0.01 * j  # prices differ by filer and period
        for cusip, px in (("X", 50.0), ("Y", 20.0)):
            rows.append((a, cusip, px * m * 10 * k, 10_000.0, "SH", None, "COM"))
        # options: on X (with plain rows) and on Z (options only, but one period)
        rows.append((a, "X", 3_000.0 * k, 5_000.0, "SH", "CALL", "COM"))
        rows.append((a, "Z", 4_000.0 * m * k, 10_000.0, "SH", None, "CALL"))
        if a.startswith("p1"):
            rows.append((a, "Z", 300.0 * m * k, 10_000.0, "SH", None, "COM"))
        rows.append((a, "Y", 1.0 * k, 10.0, "SH", None, "COM"))  # too small to price
        rows.append((a, "X", 100.0 * k, 1_000.0, "PRN", None, "NOTE"))
    rows.append(("ghost", "X", 5_000.0, 10_000.0, "SH", None, "COM"))
    holdings = pl.DataFrame(
        rows,
        schema=["accession", "cusip", "value_filed", "shares", "sh_prn", "put_call", "title"],
        orient="row",
    ).with_columns(pl.lit("ISSUER").alias("issuer"))
    return holdings, filings


def _same(a: pl.DataFrame, b: pl.DataFrame) -> None:
    cols = a.columns
    assert sorted(cols) == sorted(b.columns)
    a, b = a.sort(cols), b.select(cols).sort(cols)
    assert a.height > 0
    assert a.equals(b), (a, b)


@pytest.mark.parametrize("n", [1, 2, 8])
def test_by_periods_equals_one_pass(n):
    rows, filings = _multi_period_fixture()
    lf = rows.lazy()
    _same(H.by_periods(H.consensus, lf, filings, n=n), H.consensus(lf, filings))
    tot = H.by_periods(H.filing_totals, lf, filings, n=n)
    _same(tot, H.filing_totals(lf, filings))
    assert "nop" in tot["accession"].to_list()  # the filing with no period is kept once
    assert tot["accession"].is_unique().all()
    intervals = pl.DataFrame(
        {
            "cusip": ["X", "Y"],
            "security_id": ["X@1", "Y@1"],
            "from_period": [date(2019, 3, 31)] * 2,
            "to_period": [date(2019, 9, 30)] * 2,
        }
    )
    closes = pl.DataFrame(
        {
            "security_id": ["X@1"] * 3 + ["Y@1"] * 3,
            "period": [date(2019, 3, 31), date(2019, 6, 30), date(2019, 9, 30)] * 2,
            "close": [50.0, 51.0, 49.0, 20.0, 21.0, 19.0],
        }
    )
    one = H.price_ratios(lf, filings, intervals, closes)
    _same(H.by_periods(H.price_ratios, lf, filings, intervals, closes, n=n), one)


def test_known_of_a_missing_date_is_null_not_the_first_session():
    from veyra.sec.holdings13f_text import first_session_on_or_after

    sess = pl.Series([date(2020, 2, 13), date(2020, 2, 14)])
    df = pl.DataFrame({"d": [None, date(2020, 2, 13)]}, schema={"d": pl.Date})
    assert df.select(H.known_after(pl.col("d"), sess))["d"].to_list() == [None, date(2020, 2, 14)]
    got = df.select(first_session_on_or_after(pl.col("d"), sess))["d"].to_list()
    assert got == [None, date(2020, 2, 13)]
