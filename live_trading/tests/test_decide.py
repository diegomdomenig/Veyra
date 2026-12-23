"""The boundary cases of ``decide.py`` and ``model.py``. Each expectation is what the research code does
(``r3_data._on_session``, ``rules/_events.py``, ``rules/f138_insider_buys.py``); no data is read."""

import sys
from dataclasses import replace
from datetime import date, datetime
from math import isnan, nan
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import decide  # noqa: E402
from veyra_live.model import InsiderBuy, Norm, minute_known, session_of  # noqa: E402
from veyra_live.settings import NY  # noqa: E402

DAY = date(2019, 6, 12)  # a Wednesday
CIK = "0000000001"


def ny(day: date, clock: str) -> datetime:
    h, m, s = (int(x) for x in clock.split(":"))
    return datetime(day.year, day.month, day.day, h, m, s, tzinfo=NY)


def buy(
    clock: str = "08:00:00",
    day: date = DAY,
    value: float = 60_000.0,
    accn: str = "a",
    cik: str = CIK,
):
    return InsiderBuy(accn, cik, "2", ny(day, clock), value, "director")


def norm(symbol: str = "AAA", **kw) -> Norm:
    x = Norm(
        symbol, symbol, symbol, CIK, True, 10, 100.0, 0.0, "XLK", 1.0, 1.0, 0.02, 0.01, 1e7, False
    )
    return replace(x, **kw)


ETF = {"XLK": norm("XLK", cik="", sector=None), "SPY": norm("SPY", cik="", sector=None)}
FLAT = {"XLK": 100.0, "SPY": 100.0}


def at_open(events, names=None, last=FLAT, etf=ETF):
    return decide.insider_open(DAY, events, {CIK: names or [norm()]}, etf, last)


def in_day(events, names=None):
    return decide.insider_day(DAY, events, {CIK: names or [norm()]})


# --------------------------------------------------------------------------- times


@pytest.mark.parametrize(
    ("clock", "minute"),
    [
        ("09:24:00", -5),  # known at 09:25:00 sharp: still in the opening decision
        ("09:24:01", -4),
        ("09:29:00", 0),
        ("09:34:00", 5),
        ("09:34:01", 6),
        ("15:29:00", 360),
        ("15:29:01", 361),
        ("15:59:00", 390),
    ],
)
def test_known_one_minute_later_rounded_up(clock, minute):
    assert minute_known(ny(DAY, clock), DAY) == minute


def test_minutes_are_wall_clock_over_a_clock_change():
    # the clocks went forward on Sunday 10 March 2019 and back on Sunday 3 November
    for friday, monday in (
        (date(2019, 3, 8), date(2019, 3, 11)),
        (date(2019, 11, 1), date(2019, 11, 4)),
    ):
        assert minute_known(ny(friday, "17:29:00"), monday) == 8 * 60 - 3 * 1440


def test_session_window_ends_at_16():
    days = [date(2019, 6, 12), date(2019, 6, 13), date(2019, 6, 14), date(2019, 6, 17)]
    assert session_of(ny(DAY, "15:59:00"), days) == DAY  # known at 16:00:00
    assert session_of(ny(DAY, "15:59:01"), days) == days[1]
    assert session_of(ny(date(2019, 6, 14), "18:00:00"), days) == date(
        2019, 6, 17
    )  # Friday evening
    assert session_of(ny(date(2019, 6, 16), "12:00:00"), days) == date(2019, 6, 17)  # Sunday
    assert session_of(ny(date(2019, 6, 17), "18:00:00"), days) is None  # after the last one


def test_the_afternoon_of_an_early_close_belongs_to_that_session():
    # so an item of 14:00 is traded neither that day nor at the next open
    days = [date(2019, 7, 3), date(2019, 7, 5)]
    assert session_of(ny(days[0], "14:00:00"), days) == days[0]
    assert session_of(ny(days[0], "16:30:00"), days) == days[1]


# --------------------------------------------------------------------------- which events


def test_which_rule_takes_an_event():
    def rules(clock):
        e = [buy(clock)]
        return [d.trade for d in at_open(e) + in_day(e)]

    assert rules("09:24:00") == ["EV111"]
    assert rules("09:24:01") == []  # from 09:25 to 09:34 neither
    assert rules("09:33:00") == []
    assert rules("09:33:01") == rules("09:34:00") == ["EV110"]
    assert rules("15:29:00") == ["EV110"]
    assert rules("15:29:01") == []


def test_least_dollars_is_inclusive():
    assert at_open([buy(value=50_000.0)]) and not at_open([buy(value=49_999.99)])


def test_filing_minute_side_hedge_and_exits():
    (a,), (b,) = at_open([buy()]), in_day([buy("11:00:30")])
    assert (a.side, a.t, a.entry, a.hedge) == (1, -5, "open", "XLK")
    assert (b.side, b.t, b.entry, b.hedge) == (1, 92, "market", "XLK")
    assert [(e.share, e.days) for e in a.exits] == [(1.0, 0)]
    assert [(e.share, e.days) for e in b.exits] == [(0.5, 0), (0.5, 3)]


def test_one_trade_per_name_at_the_first_large_enough_filing():
    es = [buy("12:00:00", accn="late"), buy("10:00:00", accn="b"), buy("10:00:00", accn="a"),
          buy("09:45:00", accn="small", value=1_000.0)]  # fmt: skip
    (d,) = in_day(es)
    assert d.t == 31 and d.inputs["accn"] == "a"
    assert in_day(es[:1])[0].id == d.id  # what is found out later does not make a second trade


def test_a_name_may_trade_at_the_open_and_again_in_the_session():
    es = [buy("08:00:00"), buy("11:00:00", accn="b")]
    assert len(at_open(es)) == len(in_day(es)) == 1


def test_every_share_class_trades():
    got = in_day([buy("11:00:00")], [norm("AAA"), norm("AAB")])
    assert [d.symbol for d in got] == ["AAA", "AAB"]


def test_members_of_the_top_2000_only():
    for bad in (norm(member=False), norm(rank=2000), norm(rank=-1)):
        assert not in_day([buy("11:00:00")], [bad]) and not at_open([buy()], [bad])
    assert in_day([buy("11:00:00")], [norm(rank=1999)])
    assert not in_day([buy("11:00:00", cik="0000000009")])  # an issuer we do not know


# --------------------------------------------------------------------------- the expected gap


def test_a_gap_over_3_percent_is_left_alone():
    assert at_open([buy()], last={**FLAT, "AAA": 102.9})
    assert not at_open([buy()], last={**FLAT, "AAA": 103.1})
    assert at_open([buy()], last={**FLAT, "AAA": 80.0})  # a fall never stops it


def test_the_gap_is_what_the_sector_does_not_explain():
    last = {**FLAT, "AAA": 105.0, "XLK": 103.0}
    assert at_open([buy()], last=last)
    assert not at_open([buy()], [norm(beta_sec=0.5)], last=last)
    assert decide.expected_gap(norm(beta_sec=nan), last, ETF) == pytest.approx(
        0.02
    )  # beta 1 if unknown


def test_spy_stands_in_for_a_missing_sector_or_sector_price():
    last = {"AAA": 105.0, "SPY": 102.0}
    assert decide.expected_gap(norm(beta=2.0), last, ETF) == pytest.approx(0.01)
    assert decide.expected_gap(norm(beta=nan, sector=None), last, ETF) == pytest.approx(0.03)
    (d,) = at_open([buy()], [norm(sector=None)])
    assert d.hedge == "SPY"


def test_without_a_pre_market_price_it_trades():
    # more than half of the research trades had none. That a failed request looks the same is for the
    # caller to prevent
    for last in ({}, FLAT, {"AAA": 110.0}):  # nothing, no price of the name, none of the ETFs
        assert isnan(decide.expected_gap(norm(), last, ETF))
        assert at_open([buy()], last=last)


def test_a_dividend_is_not_a_gap():
    n = norm(dps=5.0)
    assert decide.expected_gap(n, {**FLAT, "AAA": 95.0}, ETF) == pytest.approx(0.0)
    assert not at_open([buy()], [n], last={**FLAT, "AAA": 99.0})
