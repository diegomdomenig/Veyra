"""The faults of the 2026-12-21 code review, fixed on 2026-12-22."""

from datetime import date, timedelta
from types import SimpleNamespace

import numpy as np
import polars as pl
import pytest

from veyra.alt import congress, names
from veyra.research import ahead
from veyra.sec import events, fundamentals, stakes


def _q(values, start=2012):
    ends = [date(y, m, 28) for y in range(start, start + 4) for m in (3, 6, 9, 12)][: len(values)]
    return pl.DataFrame({
        "cik": "1", "item": "eps", "end": ends, "value": [float(v) for v in values],
        "filed": [date(e.year + (e.month == 12), e.month % 12 + 1, 20) for e in ends],
    })  # fmt: skip


def test_the_seasonal_surprise_ignores_a_stock_split():
    base = [1.0, 1.1, 1.2, 1.3, 1.2, 1.2, 1.5, 1.4, 1.5, 1.4, 1.8, 1.7]
    split = pl.DataFrame({"cik": ["1"], "date": [date(2014, 1, 2)], "split": [7.0]})
    after = _q(base).with_columns(
        pl.when(pl.col("filed") >= date(2014, 1, 2)).then(pl.col("value") / 7)
        .otherwise(pl.col("value")).alias("value")
    )  # fmt: skip
    want = fundamentals.surprises(_q(base))
    got = fundamentals.surprises(fundamentals.adjust_eps(after, split))
    assert want.height > 0
    assert got["end"].to_list() == want["end"].to_list()
    assert np.allclose(got["value"], want["value"])
    assert fundamentals.surprises(after)["value"].min() < want["value"].min() - 1  # the old fault


def test_a_split_after_the_filing_changes_no_surprise():
    q = _q([1.0, 1.1, 1.2, 1.3, 1.2, 1.2, 1.5, 1.4, 1.5, 1.4])
    late = pl.DataFrame({"cik": ["1"], "date": [date(2030, 1, 2)], "split": [2.0]})
    assert fundamentals.adjust_eps(q, late)["value"].to_list() == q["value"].to_list()


def _panel(first="2016-08-01", last="2016-08-24"):
    d = np.arange(np.datetime64(first), np.datetime64(last) + np.timedelta64(1, "D"))
    d = d[np.is_busday(d)]
    return SimpleNamespace(dates=d, T=len(d), N=1)


def test_dates_after_the_panel_get_their_own_row():
    p = _panel()
    r = ahead.rows(p, ["2016-08-24", "2016-08-25", "2016-08-27", "2016-09-06"])
    assert r.tolist() == [p.T - 1, p.T, p.T + 2, p.T + 7]  # a weekend; Labor Day
    days = np.array([np.datetime64("2016-08-26").astype(int), np.nan], float)
    assert ahead.rows_of_days(p, days).tolist() == [p.T + 1, len(ahead.sessions(p))]


def test_the_last_row_can_be_the_eve_of_a_release(monkeypatch):
    from veyra.research.alphas.r2 import macro_etf as M

    cal = {k: np.array([], "datetime64[D]") for k in M.CAL_KINDS}
    cal["cpi"] = np.array(["2016-08-10", "2016-08-25", "2016-08-26"], "datetime64[D]")
    monkeypatch.setattr(M, "_cal_dates", lambda: cal)
    p = _panel()
    eve = M._cal_load(p)[:, M.CAL_KINDS.index("cpi")]
    assert np.flatnonzero(eve).tolist() == [6, p.T - 1]


def test_of_two_owners_the_copy_filed_first_is_kept():
    from veyra.research.alphas.r2 import insider_trades as IT

    t = pl.DataFrame({
        "k": ["a", "a", "a", "b", "b"], "owner_cik": ["1", "2", "2", "1", "2"],
        "known": [date(2020, 1, 9), date(2020, 1, 3), date(2020, 1, 3)] + [date(2020, 1, 3)] * 2,
    })  # fmt: skip
    kept = t.filter(IT._first_owner(["k"]))
    assert kept.rows() == [("a", "2", date(2020, 1, 3))] * 2 + [("b", "1", date(2020, 1, 3))]


@pytest.mark.parametrize("text, value", [
    (": less than 5%", 4.99), ("<5%", 4.99), ("< 5.0%", 4.99), ("Under 5%", 4.99),
    ("5%", 5.0), ("5.0 %", 5.0), ("5.1%", 5.1), ("less than 1%", 1.0),
])  # fmt: skip
def test_less_than_five_percent_is_below_five(text, value):
    assert stakes.parse_percent(text) == value


def _matcher(rows):
    idx = pl.DataFrame([
        {"security_id": s, "key": k, "first": date(2010, 1, 1), "last": date(2020, 1, 1),
         "company": s, "liquidity": 1.0, "name": k, "sources": "x"} for s, k in rows
    ])  # fmt: skip
    tm = pl.DataFrame({"security_id": ["OA"], "ticker": ["OA"],
                       "start_date": [date(2015, 2, 10)], "end_date": [date(2018, 6, 5)]})  # fmt: skip
    return names.NameMatcher(idx, tm)


def test_an_open_cik_row_does_not_keep_a_dead_companys_name_alive():
    s, e = date(2006, 4, 28), date(2009, 9, 30)
    assert names._cik_window(date(2000, 1, 1), date(2099, 12, 31), s, e) == (s, e)
    assert names._cik_window(None, None, s, e) == (s, e)
    a, b = date(2007, 6, 26), date(2008, 5, 1)  # a hand-over inside the life stays as it is
    assert names._cik_window(a, date(2099, 12, 31), s, e) == (a, e)
    assert names._cik_window(date(2000, 1, 1), b, s, e) == (s, b)


def test_a_match_does_not_depend_on_the_order_of_the_rows():
    # the name changes hands on 2015-03-11, inside a 30-day block
    m = _matcher([("OLD", "NOVEX"), ("NEW", "NOVEX")])
    rows = m._by_key["NOVEX"]
    m._by_key["NOVEX"] = [(s, *((date(2010, 1, 1), date(2015, 3, 10)) if s == "OLD" else
                                (date(2015, 3, 11), date(2020, 1, 1))), c, q,
                           date(2010, 1, 1), date(2020, 1, 1), date(2010, 1, 1))
                          for s, _, _, c, q, *_ in rows]  # fmt: skip
    days = [date(2015, 3, 1) + timedelta(days=i) for i in range(31)]
    fwd = m.match_many(["Novex Inc"] * 31, days)
    back = m.match_many(["Novex Inc"] * 31, days[::-1])[::-1]
    assert fwd == back
    assert [x.security_id for x in fwd] == ["OLD"] * 10 + ["NEW"] * 21


D = date
_LIFE = (D(2004, 1, 2), D(2026, 12, 8))


def _gov(rows, tickers=()):
    """A matcher as ``names.build_index`` makes it, from (security, name, first, last, source,
    CIK's first filing, CIK's first day on the line)."""
    df = pl.DataFrame(rows, orient="row", schema={
        "security_id": pl.String, "name": pl.String, "first": pl.Date, "last": pl.Date,
        "source": pl.String, "since": pl.Date, "cik_from": pl.Date})  # fmt: skip
    df = df.with_columns(key=pl.col("name").map_elements(names.name_key, return_dtype=pl.String))
    ix = names._held_dates(df).with_columns(
        company=pl.col("security_id"), liquidity=pl.lit(1.0),
        life_from=pl.lit(_LIFE[0]), life_to=pl.lit(_LIFE[1]),
    )  # fmt: skip
    tm = pl.DataFrame(list(tickers), orient="row", schema={
        "security_id": pl.String, "ticker": pl.String, "start_date": pl.Date,
        "end_date": pl.Date})  # fmt: skip
    return names.NameMatcher(names._match_windows(ix), tm)


def test_a_later_name_counts_earlier_only_as_the_whole_name():
    old, lo, hi = D(1995, 1, 1), *_LIFE
    m = _gov([
        ("LLY", "LILLY ELI & CO", lo, hi, "edgar", old, lo),
        ("LLY", "Eli Lilly and Company", lo, hi, "ticker_map", None, None),
        ("TPC", "Perini Corp", lo, D(2009, 9, 7), "edgar", old, lo),
        ("TPC", "Tutor Perini Corp", D(2009, 9, 8), hi, "edgar", old, lo),
        ("TPC", "Tutor Perini Corp", lo, hi, "ticker_map", None, None),
        ("AYI", "Acuity Brands Inc", lo, D(2025, 4, 16), "edgar", old, lo),
        ("AYI", "Acuity Inc.", D(2025, 4, 17), hi, "edgar", old, lo),
        ("AYI", "Acuity Inc.", lo, hi, "ticker_map", None, None),
        ("BRCM", "Broadcom Corp", lo, D(2016, 1, 31), "edgar", old, lo),
        ("AVGO", "Avago Technologies", lo, D(2016, 1, 31), "edgar", old, lo),
        ("AVGO", "Broadcom Ltd", D(2016, 2, 1), hi, "edgar", old, lo),
    ])  # fmt: skip
    d = D(2006, 5, 2)
    assert m.match("Eli Lilly & Co.", d).security_id == "LLY"  # another order of the words
    assert m.match("Tutor Perini Corporation", d).security_id == "TPC"
    assert m.match("Tutor Perini Building", d) is None  # a guess: only near the name's own days
    assert m.match("Tutor Perini Building", D(2012, 1, 3)).security_id == "TPC"
    for n in ("Acuity, Inc.", "Acuity Consulting, Inc."):  # a word of many firms
        assert m.match(n, d) is None
    assert m.match("Acuity, Inc.", D(2025, 9, 2)).security_id == "AYI"
    assert m.match("Broadcom", D(2012, 1, 3)).security_id == "BRCM"  # never against its holder
    assert m.match("Broadcom", D(2018, 1, 3)).security_id == "AVGO"


def test_a_name_does_not_count_before_the_merger_that_brought_it():
    lo, hi = _LIFE
    m = _gov([
        ("SPAC", "Gores Holdings III", D(2018, 10, 31), D(2020, 2, 10), "ticker_map", None, None),
        ("SPAC", "PAE Inc", D(2020, 2, 11), hi, "edgar", D(2017, 10, 1), lo),
        ("PX", "Praxair Inc", lo, D(2018, 10, 31), "edgar", D(1992, 1, 1), lo),
        ("PX", "Linde plc", D(2018, 11, 1), hi, "edgar", D(2017, 6, 1), D(2018, 11, 1)),
    ])  # fmt: skip
    assert m.match("PAE Holding Corporation", D(2019, 6, 3)) is None
    assert m.match("PAE Holding Corporation", D(2020, 6, 3)).security_id == "SPAC"
    assert m.match("Linde AG", D(2018, 6, 1)) is None


def test_whole_raw_names_and_firms_of_the_same_name():
    lo, hi = _LIFE
    m = _gov(
        [("CVC", "Cablevision Systems Corp", lo, D(2016, 6, 20), "edgar", D(1998, 1, 1), lo),
         ("CSC", "Computer Sciences Corp", lo, D(2017, 3, 31), "edgar", D(1994, 1, 1), lo),
         ("NVMI", "Nova Ltd", D(2021, 8, 2), hi, "edgar", D(2001, 1, 1), lo),
         ("ISYS", "Integral Systems Inc", lo, D(2011, 7, 27), "edgar", D(1995, 1, 1), lo),
         ("YHOO", "Yahoo Inc", lo, D(2017, 6, 16), "edgar", D(1996, 1, 1), lo)],
        [("CVC", "CVC", lo, D(2016, 6, 20)), ("ATUS", "ATUS", D(2017, 6, 22), hi),
         ("VZ", "VZ", lo, hi)],
    )  # fmt: skip
    assert m.match("CSC Holdings, LLC", D(2012, 1, 3)).security_id == "CVC"
    assert m.match("CSC Holdings, LLC", D(2019, 1, 3)).security_id == "ATUS"
    assert m.match("Cablevision S.A.", D(2010, 1, 4)) is None
    assert m.match("Cablevision", D(2010, 1, 4)).security_id == "CVC"
    assert m.match("NOVA Corporation", D(2022, 1, 3)) is None
    assert m.match("Integral Consulting Services", D(2010, 1, 4)) is None
    assert m.match("Yahoo! Inc.", D(2015, 1, 5)).security_id == "YHOO"
    assert m.match("Yahoo! Inc.", D(2018, 7, 20)).security_id == "VZ"


def test_an_owner_that_took_its_new_name_days_before_the_merger_is_still_another_company(
    monkeypatch,
):
    edgar = {"H": [("JANUS HENDERSON GROUP PLC", D(2017, 5, 25), None),
                   ("HENDERSON GROUP PLC", D(2005, 5, 11), D(2017, 5, 25))],
             "R": [("ACME HOLDINGS INC", D(2017, 5, 25), None),
                   ("ACME WIDGETS INC", D(2005, 5, 11), D(2017, 5, 25))]}  # fmt: skip
    monkeypatch.setattr(names, "_edgar_names", edgar.__getitem__)
    seen = {"JNS": [("H", D(2017, 5, 31))], "ACM": [("R", D(2017, 5, 31))]}
    listed = {"JNS": [("Janus Capital Group Inc", D(2004, 1, 2))],
              "ACM": [("Acme Widgets Inc", D(2004, 1, 2))]}  # fmt: skip
    assert names._took_over("JNS", "H", seen, listed, D(2004, 1, 2)) == D(2017, 5, 31)
    assert names._took_over("ACM", "R", seen, listed, D(2004, 1, 2)) is None


def test_an_alias_without_a_ticker_is_a_firm_that_is_none_of_ours():
    lo, hi = _LIFE
    m = _gov(
        [("MAN", "ManpowerGroup Inc", lo, hi, "edgar", D(1995, 1, 1), lo),
         ("CLMT", "Calumet Inc", D(2024, 7, 10), hi, "edgar", D(2005, 1, 1), lo)],
        [("VZ", "VZ", lo, hi), ("CLMT", "CLMT", D(2006, 1, 26), hi)],
    )  # fmt: skip
    assert m.match("MANPOWER DEMONSTRATION RESEARC", D(2018, 1, 3)) is None
    assert m.match("ManpowerGroup Public Sector Inc", D(2018, 1, 3)).security_id == "MAN"
    assert m.match("Yahoo Japan Corp", D(2018, 7, 20)) is None
    assert m.match("Calumet Montana Refining LLC", D(2016, 1, 4)).security_id == "CLMT"
    assert m.match("Calumet Heritage Partnership", D(2025, 1, 6)) is None


def test_the_oldest_name_of_an_old_line_leads_back_to_the_first_session():
    lo, hi = _LIFE
    m = _gov(
        [("ORCL", "Oracle Corp", D(2005, 1, 3), hi, "edgar", D(2005, 10, 19), lo),
         ("PX", "Praxair Inc", lo, D(2018, 10, 30), "edgar", D(1992, 1, 1), lo),
         ("PX", "Linde PLC", D(2018, 10, 31), hi, "edgar", D(2017, 6, 1), D(2018, 10, 31))],
        [("ORCL", "ORCL", lo, hi), ("PX", "PX", lo, hi), ("SR", "SR", D(2016, 4, 29), hi),
         ("AAPL", "AAPL", lo, hi)],
    )  # fmt: skip
    assert m.match("Oracle Corporation", D(2004, 5, 3)).security_id == "ORCL"
    assert m.match("Linde AG", D(2017, 10, 2)) is None
    assert m.match("Spire Missouri Inc.", D(2018, 2, 23)).security_id == "SR"
    assert m.match("Spire Global Inc", D(2018, 2, 12)) is None
    assert m.match("Apple, Inc", D(2004, 3, 17)).security_id == "AAPL"
    assert m.match("Apple Valley Unified School District", D(2004, 3, 17)) is None


def test_an_alias_goes_to_the_line_that_has_the_ticker_on_the_day():
    lo, hi = _LIFE
    m = _gov(
        [("OLD", "Ingersoll Rand Plc", lo, D(2020, 2, 28), "edgar", D(1995, 1, 1), lo)],
        [("OLD", "IR", lo, D(2020, 2, 28)), ("GDI", "IR", D(2020, 3, 2), hi)],
    )  # fmt: skip
    assert m.match("Trane U.S. Inc.", D(2020, 2, 20)).security_id == "OLD"


def test_no_match_more_than_a_year_from_the_trading_life():
    ix = pl.DataFrame({
        "security_id": ["X"], "key": ["NOVEX WIDGETS"], "first": [D(2006, 1, 2)],
        "last": [D(2012, 6, 29)], "company": ["X"], "liquidity": [1.0], "sources": ["edgar"],
        "since": [D(1999, 1, 1)], "cik_from": [D(2006, 1, 2)], "life_from": [D(2006, 1, 2)],
        "life_to": [D(2011, 6, 30)]})  # fmt: skip
    m = names.NameMatcher(names._match_windows(ix))
    hit = [d for d in (D(2004, 12, 1), D(2005, 2, 1), D(2012, 6, 1), D(2012, 8, 1))
           if m.match("Novex Widgets", d)]  # fmt: skip
    assert hit == [D(2005, 2, 1), D(2012, 6, 1)]


def test_a_common_word_alone_does_not_name_a_company():
    m = _matcher([("EXPR", "EXPRESS"), ("LNT", "ALLIANT ENERGY"), ("ZEB", "ZEBRA TECHNOLOGIES")])
    d = date(2016, 1, 4)
    assert m.match("Express Scripts Inc", d) is None
    assert m.match("Alliant Food Service", d) is None
    assert m.match("Express, Inc.", d).security_id == "EXPR"  # the whole name still counts
    assert m.match("Alliant Energy Corp", d).security_id == "LNT"
    assert m.match("Zebra Imaging", d).security_id == "ZEB"  # other single words as before
    assert m.match("Alliant Techsystems Operations LLC", d).security_id == "OA"


def test_a_repeated_congress_trade_counts_once():
    def row(doc, day, ticker, amount="$1"):
        return {"chamber": "senate", "doc_id": doc, "member": "A B", "filing_date": day,
                "owner": None, "ticker": ticker, "asset_name": ticker, "type": "Purchase",
                "transaction_date": date(2020, 1, 2), "amount": amount}  # fmt: skip

    a, b = date(2020, 2, 3), date(2020, 3, 3)
    t = pl.DataFrame([row("2", a, "X"), row("2", a, "X"), row("1", b, "X"), row("1", b, "Y"),
                      row("1", b, "X", "$2")])  # fmt: skip
    got = congress.drop_repeats(t).select("doc_id", "ticker", "amount").rows()
    assert got == [("2", "X", "$1"), ("2", "X", "$1"), ("1", "Y", "$1"), ("1", "X", "$2")]


def test_a_later_s4_does_not_make_a_merger_proxy_the_acquirers():
    ev = pl.DataFrame({
        "accn": ["p1", "s1", "p2", "s2"], "cik": ["1", "1", "2", "2"],
        "event_type": ["merger_proxy", "merger_registration"] * 2,
        "filed": [date(2020, 5, 1), date(2020, 5, 10), date(2020, 5, 1), date(2020, 4, 1)],
        "side": pl.Series([None] * 4, dtype=pl.String),
    })  # fmt: skip
    side = dict(events._merger_proxy_side(ev).select("accn", "side").rows())
    assert (side["p1"], side["p2"]) == ("target", "acquirer")
