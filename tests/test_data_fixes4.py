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
                                (date(2015, 3, 11), date(2020, 1, 1))), c, q)
                          for s, _, _, c, q in rows]  # fmt: skip
    days = [date(2015, 3, 1) + timedelta(days=i) for i in range(31)]
    fwd = m.match_many(["Novex Inc"] * 31, days)
    back = m.match_many(["Novex Inc"] * 31, days[::-1])[::-1]
    assert fwd == back
    assert [x.security_id for x in fwd] == ["OLD"] * 10 + ["NEW"] * 21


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
