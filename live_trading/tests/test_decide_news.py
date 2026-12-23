"""The boundary cases of ``decide_news.py``. Each expectation is what the research code does (``rules/f124``,
``_events.py`` and ``r3_data.py``); no data is read. Items after 09:24 are ours alone."""

import sys
from dataclasses import replace
from datetime import date, datetime, timedelta
from math import inf, nan
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import decide_news as dn  # noqa: E402
from veyra_live.decide_news import Need, News, Stale  # noqa: E402
from veyra_live.model import Decision, NewsEvent, Norm  # noqa: E402
from veyra_live.settings import NY  # noqa: E402

DAY = date(2019, 6, 14)  # a Friday
DAYS = [date(2019, 6, d) for d in (6, 7, 10, 11, 12, 13, 14)]
EVE = DAYS[-2]


def ny(clock: str, day: date = DAY) -> datetime:
    h, m, s = (int(x) for x in clock.split(":"))
    return datetime(day.year, day.month, day.day, h, m, s, tzinfo=NY)


def ev(kind: str, clock: str = "08:00:00", day: date = DAY, name: str = "AAA", **kw) -> NewsEvent:
    return NewsEvent(kind, name, ny(clock, day), **kw)


def norm(symbol: str = "AAA", **kw) -> Norm:
    x = Norm(symbol, symbol, symbol, "", True, 500, 100.0, 0.0, "XLK", 1.0, 1.0, 0.5, 0.5, 1e6, False, 100.0)
    return replace(x, **kw)


ETF = {s: norm(s, member=False, rank=-1, sector=None) for s in ("XLK", "SPY")}
FLAT = {"XLK": 100.0, "SPY": 100.0}
GUIDE = ev("story", tag="guidance")


def told(events, since=None, to=None) -> News:
    return News(events, since or ny("15:59:00", DAYS[0]), to or ny("10:00:00"))


def guided(events, price=200.0, last=None, until=-5, current=None, **kw):
    n = norm(**kw)
    return dn.guidance(DAYS, told(events), {n.security_id: n}, ETF, last or {**FLAT, n.symbol: price}, until, current)


def yes(x: dn.Decided) -> bool:
    assert not x.missing and len(x.trades) < 2
    return bool(x.trades)


# --------------------------------------------------------------------------- the trade


def test_the_trade():
    (d,) = guided([GUIDE]).trades
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.exits[0].days) == ("EV39", 1, -5, "open", "XLK", 1)
    assert "late" not in d.inputs
    assert guided([GUIDE], sector=None).trades[0].hedge == "SPY"


def test_ranks():
    assert [yes(guided([GUIDE], rank=k)) for k in (-1, 0, 1999, 2000)] == [False, True, True, False]
    assert not yes(guided([GUIDE], member=False))


@pytest.mark.parametrize(
    ("clock", "counts"),
    [("09:23:00", True), ("09:24:00", True), ("09:24:01", False), ("09:25:00", False)],
)
def test_the_last_event_for_0925(clock, counts):
    assert yes(guided([replace(GUIDE, at=ny(clock))])) is counts  # known one minute after publication


def test_the_news_must_reach_to_the_last_minute_that_counts():
    n = norm()
    for to, enough in (("09:23:05", False), ("09:23:59", False), ("09:24:00", True)):
        try:
            got = dn.guidance(DAYS, told([GUIDE], to=ny(to)), {n.security_id: n}, ETF, {**FLAT, n.symbol: 200.0}, -5, None).trades
        except Stale:
            got = None
        assert bool(got) is enough, to


def test_which_items_are_news():
    assert not yes(guided([ev("story", tag="earnings")])) and not yes(guided([ev("article", tag="guidance")]))


def test_results_in_the_last_five_sessions():
    # the session of the 6th is the sixth before; its window ends at 16:00
    for day, clock, trades in ((DAYS[0], "15:58:59", True), (DAYS[0], "15:59:00", True),
                               (DAYS[0], "15:59:01", False), (DAYS[3], "12:00:00", False),
                               (EVE, "15:59:00", False), (EVE, "18:00:00", False), (DAY, "09:24:00", False),
                               (DAY, "09:24:01", True)):  # fmt: skip
        assert yes(guided([GUIDE, ev("release", clock, day)])) is trades, (day, clock)


def test_an_8k_with_results_counts_since_the_close_only():
    assert not yes(guided([GUIDE, ev("8-K", "18:00:00", EVE, flag=True)]))
    assert yes(guided([GUIDE, ev("8-K", "18:00:00", EVE)]))
    assert yes(guided([GUIDE, ev("8-K", "12:00:00", EVE, flag=True)]))


def test_guidance_needs_one_normal_night():
    # 150 from 100 is exactly one night of 0.5
    x = [yes(guided([GUIDE], p)) for p in (150.0, 149.9, 50.0, 50.1, nan)]
    assert x == [True, False, True, False, False]
    assert guided([GUIDE], 50.0).trades[0].side == -1


# --------------------------------------------------------------------------- news of the last minutes


def late(clock="09:26:40", price=200.0, until=-2, others=(), last=150.0, **kw):
    """An item of these minutes, with a price from after it."""
    now = {**FLAT, "AAA": price}
    return guided([replace(GUIDE, at=ny(clock)), *others], last, until=until, current=now, **kw)


def test_a_late_item_is_traded_and_marked():
    (d,) = late().trades
    assert d.inputs["late"] is True and (d.t, d.entry, d.side) == (-2, "open", 1)
    assert not yes(late(until=-5)) and not yes(late(until=-3))
    for clock, counts in (("09:27:00", True), ("09:27:01", False)):  # what the owner wants in the auction
        assert yes(late(clock)) is counts


def test_a_late_item_is_judged_by_a_price_from_after_it():
    assert not yes(late(price=140.0, last=200.0))  # the price before the news is no answer to it
    x = guided([replace(GUIDE, at=ny("09:26:40"))], until=-2)
    assert not x.trades and x.missing == {Need("current", s) for s in ("AAA", "XLK", "SPY")}


def test_a_later_look_does_not_change_the_earlier_decisions():
    """The price of 09:25 decides on an item of the night, whatever the price does until 09:27."""
    now = {**FLAT, "AAA": 200.0}
    assert guided([GUIDE], until=-2, current=now) == guided([GUIDE])
    assert not yes(guided([GUIDE], 149.0, until=-2, current=now))
    # the first item counts, so a second one makes no late trade of it
    again = replace(GUIDE, at=ny("09:26:00"))
    assert "late" not in guided([GUIDE, again], until=-2, current=now).trades[0].inputs


def test_results_of_the_last_minutes_rule_out_too():
    assert not yes(late(others=[ev("release", "09:26:50")]))
    assert not yes(late(others=[ev("8-K", "09:26:50", flag=True)]))


def test_a_later_look_needs_later_news():
    n, x = {"AAA": norm()}, [GUIDE]
    dn.guidance(DAYS, told(x, to=ny("09:26:30")), n, ETF, {**FLAT, "AAA": 200.0}, -2, {})
    with pytest.raises(Stale):
        dn.guidance(DAYS, told(x, to=ny("09:26:00")), n, ETF, {**FLAT, "AAA": 200.0}, -2, {})


# --------------------------------------------------------------------------- norms


def test_unknown_and_zero_norms():
    assert not yes(guided([GUIDE], sig_on=nan)) and not yes(guided([GUIDE], ref=nan))
    # a zero volatility makes every gap an infinite one
    assert yes(guided([GUIDE], 100.1, sig_on=0.0)) and not yes(guided([GUIDE], 100.0, sig_on=0.0))
    assert dn._over(1.0, 0.0) == inf


def test_an_unknown_beta_is_one_and_spy_stands_in_for_the_sector():
    last = {"AAA": 160.0, "XLK": 105.0, "SPY": 111.0}
    assert guided([GUIDE], last=last, beta_sec=nan).trades[0].inputs["z"] == pytest.approx(1.1)
    assert not yes(guided([GUIDE], last={**last, "XLK": nan}))  # 0.60 - 0.11


def test_a_dividend_is_not_a_gap():
    assert not yes(guided([GUIDE], 74.0, dps=50.0)) and yes(guided([GUIDE], 75.0, dps=50.0))


# --------------------------------------------------------------------------- missing is not "none"


def test_an_input_that_is_not_there_is_asked_for():
    n = {"AAA": norm()}
    x = dn.guidance(DAYS, told([GUIDE]), n, ETF, {})
    assert not x.trades and x.missing == {Need("last", s) for s in ("AAA", "XLK", "SPY")}
    x = dn.guidance(DAYS, told([GUIDE]), n, {}, FLAT)
    assert x.missing == {Need("norm", "XLK"), Need("norm", "SPY")}


def test_one_failed_name_does_not_stop_the_others():
    es = [GUIDE, ev("story", name="BBB", tag="guidance")]
    x = dn.guidance(DAYS, told(es), {s: norm(s) for s in ("AAA", "BBB")}, ETF, {**FLAT, "BBB": 200.0})
    assert [d.symbol for d in x.trades] == ["BBB"] and x.missing == {Need("last", "AAA")}


def test_news_has_to_cover_the_window():
    first, end = ny("15:59:00", DAYS[0]), ny("09:24:00")
    dn.guidance(DAYS, News([], first, end), {}, ETF, FLAT)
    for bad in (News([], first + timedelta(seconds=1), end), News([], first, end - timedelta(minutes=1))):
        with pytest.raises(Stale):
            dn.guidance(DAYS, bad, {}, ETF, FLAT)


# --------------------------------------------------------------------------- Rule 201


def test_rule_201_bars_shorts_only():
    short, long = (Decision("T", "AAA", "AAA", DAY, side, 5, "market", "", ()) for side in (-1, 1))
    assert dn.barred(short, norm(), 90.0) and not dn.barred(short, norm(), 90.1)
    assert dn.barred(short, norm(ssr_prev=True), nan) and not dn.barred(short, norm(), nan)
    assert not dn.barred(long, norm(ssr_prev=True), 50.0)
    assert not dn.barred(replace(short, t=-5), norm(), 50.0)  # before the open only yesterday counts
