"""The boundary cases of ``decide_news.py``. Each expectation is what the research code does (``rules/f142``,
``f124``, ``f103``, ``f02``, ``_events.py`` and ``r3_data.py``); no data is read."""

import sys
from dataclasses import replace
from datetime import date, datetime, timedelta
from math import inf, nan
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import decide_news as dn  # noqa: E402
from veyra_live.decide_news import Need, News, Opened, Stale  # noqa: E402
from veyra_live.model import NewsEvent, Norm  # noqa: E402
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
    x = Norm(
        symbol,
        symbol,
        symbol,
        "",
        True,
        500,
        100.0,
        0.0,
        "XLK",
        1.0,
        1.0,
        0.5,
        0.5,
        1e6,
        False,
        100.0,
    )
    return replace(x, **kw)


ETF = {s: norm(s, member=False, rank=-1, sector=None) for s in ("XLK", "SPY")}
FLAT = {"XLK": 100.0, "SPY": 100.0}


def told(events, since=None, to=None) -> News:
    return News(events, since or ny("15:59:00", DAYS[0]), to or ny("10:00:00"))


def at_open(rule, events, price=nan, n=None, last=None):
    n = n or norm()
    return rule(DAYS, told(events), {n.security_id: n}, ETF, last or {**FLAT, n.symbol: price})


def rating(events, price=101.0, **kw):
    return at_open(dn.ratings, events, price, norm(rank=1500, **kw))


def guided(events, price=200.0, **kw):
    return at_open(dn.guidance, events, price, norm(**kw))


GUIDE = ev("story", tag="guidance")


def quiet(events, open_=Opened(175.0, 1, 100.0, True), price=176.0, dollars=0.0, **kw):  # noqa: B008
    n = norm(**kw)
    f = Opened(100.0, 1, 100.0, True)
    names, open_ = {n.security_id: n}, {"AAA": open_, "SPY": f}
    keys = {("AAA", t): dollars for t in range(dn.PRE, 0, 5)}
    return dn.quiet_news(DAYS, told(events), names, ETF, keys, open_, {"AAA": price, "SPY": 100.0})


FRESH = ev("story", flag=True)


def faded(open_=Opened(230.0, 5, 150.0, True), events=(), **kw):  # noqa: B008
    n = norm(**kw)
    f = Opened(100.0, 1, 100.0, True)
    return dn.fade(DAYS, told(events), {n.security_id: n}, ETF, {"AAA": open_, "SPY": f, "XLK": f})


def yes(x: dn.Decided) -> bool:
    assert not x.missing and len(x.trades) < 2
    return bool(x.trades)


# --------------------------------------------------------------------------- the trades


def test_the_four_trades():
    (a,), (b,) = rating([ev("rating", side=1)]).trades, guided([GUIDE]).trades
    (c,), (d,) = quiet([FRESH]).trades, faded().trades
    seen = [(x.trade, x.side, x.t, x.entry, x.hedge, x.exits[0].days) for x in (a, b, c, d)]
    assert seen == [("EV122", 1, -5, "open", "XLK", 0), ("EV39", 1, -5, "open", "XLK", 1),
                    ("EV12", 1, 15, "market", "SPY", 0), ("LL58", -1, 5, "market", "XLK", 0)]  # fmt: skip
    assert d.exits[0].at == 60 and not hasattr(c.exits[0], "at")
    assert rating([ev("rating", side=1)], sector=None).trades[0].hedge == "SPY"


def test_ranks():
    r = [ev("rating", side=1)]
    assert [yes(at_open(dn.ratings, r, 101.0, norm(rank=k))) for k in (999, 1000, 1999, 2000)] == [
        False,
        True,
        True,
        False,
    ]
    for rule, first_out in ((lambda k: guided([GUIDE], rank=k), 2000), (lambda k: quiet([FRESH], rank=k), 2000),
                            (lambda k: faded(rank=k), 1000)):  # fmt: skip
        assert [yes(rule(k)) for k in (-1, 0, first_out - 1, first_out)] == [
            False,
            True,
            True,
            False,
        ]
    assert not yes(faded(member=False)) and not yes(quiet([FRESH], member=False))


# --------------------------------------------------------------------------- when an event counts


@pytest.mark.parametrize(
    ("clock", "counts"),
    [("09:23:00", True), ("09:24:00", True), ("09:24:01", False), ("09:25:00", False)],
)
def test_the_last_event_for_0925(clock, counts):
    # known one minute after publication; EV12 enters at 09:45 but also takes news up to 09:25 only
    assert yes(rating([ev("rating", clock, side=1)])) is counts
    assert yes(guided([replace(GUIDE, at=ny(clock))])) is counts
    assert yes(quiet([ev("story", clock, flag=True)])) is counts


@pytest.mark.parametrize(
    ("clock", "counts"),
    [("19:58:00", False), ("19:58:01", True), ("20:00:00", True), ("23:30:00", True)],
)
def test_ev12_news_starts_at_20(clock, counts):
    assert yes(quiet([ev("8-K", clock, EVE)])) is counts


def test_ev12_after_a_weekend_starts_on_sunday_evening():
    days = [date(2019, 6, 14), date(2019, 6, 17)]
    f = Opened(100.0, 1)
    for day, counts in ((date(2019, 6, 14), False), (date(2019, 6, 16), True)):
        x = dn.quiet_news(days, News([ev("8-K", "21:00:00", day)], ny("12:00:00", days[0]), ny("10:00:00", days[1])),
                          {"AAA": norm()}, ETF, {("AAA", -330): 0.0}, {"AAA": Opened(175.0, 1), "SPY": f},
                          {"AAA": 176.0, "SPY": 100.0})  # fmt: skip
        assert yes(x) is counts


def test_an_event_after_the_first_does_not_count():
    # the first one decides from when the dollars are counted; an earlier one before 20:00 does not
    es = [ev("8-K", "19:00:00", EVE), ev("8-K", "08:02:00"), ev("8-K", "09:00:00")]
    x = dn.quiet_news(DAYS, told(es), {"AAA": norm()}, ETF, {}, {}, {})
    assert x.missing == {Need("dollars", "AAA", -90)}  # known at 08:03: from 08:00


@pytest.mark.parametrize(
    ("clock", "start"),
    [
        ("20:30:00", -330),
        ("03:59:00", -330),
        ("04:04:00", -325),
        ("09:18:00", -15),
        ("09:18:01", -10),
    ],
)
def test_dollars_count_from_the_five_minutes_in_which_the_news_is_known(clock, start):
    es = [ev("8-K", clock, EVE if clock > "16" else DAY)]
    assert dn.quiet_news(DAYS, told(es), {"AAA": norm()}, ETF, {}, {}, {}).missing == {
        Need("dollars", "AAA", start)
    }


def test_news_known_at_0925_has_no_pre_market_left():
    x = dn.quiet_news(DAYS, told([ev("8-K", "09:24:00")]), {"AAA": norm()}, ETF, {}, {}, {})
    assert Need("opened", "AAA") in x.missing and not any(q.what == "dollars" for q in x.missing)


def test_which_items_are_news():
    assert not yes(quiet([ev("story")]))  # not the first in 24 hours
    assert yes(quiet([ev("8-K")]))  # any item, flag or not
    for kind in ("8-K/A", "article", "list", "rating", "release"):
        assert not yes(quiet([ev(kind, flag=True, side=1)]))
    assert not yes(guided([ev("story", tag="earnings")])) and not yes(
        guided([ev("article", tag="guidance")])
    )


# --------------------------------------------------------------------------- EV122


def test_the_first_of_two_ratings_decides():
    up, down = ev("rating", "07:00:00", side=1, ref="9"), ev("rating", "08:00:00", side=-1, ref="1")
    assert rating([down, up], 101.0).trades[0].side == 1
    assert not yes(
        rating([down, up], 99.0)
    )  # the second one agrees with the gap, but does not count
    # in the same minute: the smaller article id, compared as text
    a, b = replace(up, at=ny("08:00:10"), ref="10"), replace(down, at=ny("08:00:05"), ref="9")
    assert rating([b, a], 101.0).trades[0].side == 1
    assert (
        rating([ev("rating", "07:00:00"), down], 99.0).trades[0].side == -1
    )  # neither up nor down


def test_a_rating_needs_a_gap_of_its_sign():
    up, down = [ev("rating", side=1)], [ev("rating", side=-1)]
    assert yes(rating(up, 100.01)) and yes(rating(down, 99.99))
    for price in (100.0, 99.99, nan):  # no gap, the other way, no pre-market trade
        assert not yes(rating(up, price))


def test_results_since_the_close_rule_a_rating_out():
    up = ev("rating", side=1)
    for clock, day, trades in (("15:59:00", EVE, True), ("16:05:00", EVE, False), ("23:30:00", EVE, False),
                               ("09:24:00", DAY, False), ("09:25:00", DAY, True)):  # fmt: skip
        assert yes(rating([up, ev("release", clock, day)])) is trades
    assert yes(rating([up, ev("8-K", flag=True)]))  # an 8-K with results is no "release" here


# --------------------------------------------------------------------------- EV39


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
    assert [yes(guided([GUIDE], p)) for p in (150.0, 149.9, 50.0, 50.1, nan)] == [
        True,
        False,
        True,
        False,
        False,
    ]
    assert guided([GUIDE], 50.0).trades[0].side == -1


# --------------------------------------------------------------------------- EV12


def test_quiet_is_below_a_fifth_of_a_percent():
    assert yes(quiet([FRESH], dollars=1_999.0)) and not yes(quiet([FRESH], dollars=2_000.0))


def test_ev12_gap_and_first_quarter_hour():
    # 175 from 100 is exactly 1.5 nights of 0.5
    assert not yes(quiet([FRESH], Opened(174.9, 1), 176.0))
    for price in (175.0, 174.0, nan):  # has to go on, not stand still; no trade by 09:45
        assert not yes(quiet([FRESH], price=price))
    (d,) = quiet([FRESH], Opened(25.0, 1), 24.0).trades
    assert d.side == -1


def test_ev12_opens_by_0945():
    assert yes(quiet([FRESH], Opened(175.0, 15))) and not yes(quiet([FRESH], Opened(175.0, 16)))
    assert not yes(quiet([FRESH], Opened()))
    assert yes(quiet([FRESH], Opened(175.0, 5)))  # without an auction the first trade will do


# --------------------------------------------------------------------------- LL58


def test_ll58_gap_and_auction():
    # 225 from 100 is exactly 2.5 days of 0.5: not enough
    assert not yes(faded(Opened(225.0, 1, 150.0, True))) and yes(
        faded(Opened(225.1, 1, 150.0, True))
    )
    assert not yes(faded(Opened(230.0, 1, 149.0, True)))  # 1.5 times is
    assert faded(Opened(10.0, 1, 150.0, True), sigma=0.3).trades[0].side == 1


def test_ll58_opens_by_0935():
    assert not yes(faded(Opened(230.0, 6, 150.0, True))) and not yes(faded(Opened()))
    assert not yes(faded(Opened(230.0, 1, 150.0, False)))  # a first trade is no auction
    assert not yes(faded(Opened(230.0, 1, nan, True)))


@pytest.mark.parametrize("kind", ["article", "story", "list", "rating", "8-K", "8-K/A"])
def test_ll58_wants_no_news_at_all(kind):
    for clock, day, trades in (("15:59:00", EVE, True), ("15:59:01", EVE, False), ("09:34:00", DAY, False),
                               ("09:34:01", DAY, True)):  # fmt: skip
        assert yes(faded(events=[ev(kind, clock, day)])) is trades
    assert yes(faded(events=[ev(kind, name="BBB")]))


def test_a_result_without_an_article_is_no_news():
    assert yes(faded(events=[ev("release")]))  # odd, but so it was tested


# --------------------------------------------------------------------------- norms


def test_unknown_norms_mean_no_trade():
    assert not yes(guided([GUIDE], sig_on=nan)) and not yes(quiet([FRESH], sig_on=nan))
    assert (
        not yes(quiet([FRESH], adv=nan))
        and not yes(faded(sigma=nan))
        and not yes(faded(open_vol20=nan))
    )
    for x in (
        rating([ev("rating", side=1)], ref=nan),
        guided([GUIDE], ref=nan),
        quiet([FRESH], ref=nan),
        faded(ref=nan),
    ):
        assert not yes(x)


def test_zero_norms():
    # a zero volatility makes every gap an infinite one, a zero volume nothing
    assert yes(guided([GUIDE], 100.1, sig_on=0.0)) and not yes(guided([GUIDE], 100.0, sig_on=0.0))
    assert yes(quiet([FRESH], sig_on=0.0)) and yes(faded(sigma=0.0))
    assert not yes(quiet([FRESH], adv=0.0)) and not yes(quiet([FRESH], adv=0.0, dollars=5.0))
    assert not yes(faded(open_vol20=0.0)) and dn._over(1.0, 0.0) == inf


def test_an_unknown_beta_is_one_and_spy_stands_in_for_the_sector():
    last = {"AAA": 160.0, "XLK": 105.0, "SPY": 111.0}
    assert at_open(dn.guidance, [GUIDE], n=norm(beta_sec=nan), last=last).trades[0].inputs[
        "z"
    ] == pytest.approx(1.1)
    assert not yes(
        at_open(dn.guidance, [GUIDE], n=norm(), last={**last, "XLK": nan})
    )  # 0.60 - 0.11


def test_a_dividend_is_not_a_gap():
    n = {"dps": 50.0, "sigma": 0.1}
    assert not yes(faded(Opened(60.0, 1, 150.0, True), **n)) and yes(
        faded(Opened(80.0, 1, 150.0, True), **n)
    )
    assert not yes(guided([GUIDE], 74.0, dps=50.0)) and yes(guided([GUIDE], 75.0, dps=50.0))


# --------------------------------------------------------------------------- missing is not "none"


def test_an_input_that_is_not_there_is_asked_for():
    up = [ev("rating", side=1)]
    n = {"AAA": norm(rank=1500)}
    x = dn.ratings(DAYS, told(up), n, ETF, {})
    assert not x.trades and x.missing == {Need("last", s) for s in ("AAA", "XLK", "SPY")}
    assert dn.ratings(DAYS, told(up), n, {}, FLAT).missing == {
        Need("norm", "XLK"),
        Need("norm", "SPY"),
    }
    x = dn.fade(
        DAYS, told([]), {"AAA": norm()}, ETF, {"SPY": Opened(100.0, 1), "XLK": Opened(100.0, 1)}
    )
    assert not x.trades and x.missing == {Need("opened", "AAA")}


def test_one_failed_name_does_not_stop_the_others():
    es = [ev("story", tag="guidance"), ev("story", name="BBB", tag="guidance")]
    x = dn.guidance(
        DAYS, told(es), {s: norm(s) for s in ("AAA", "BBB")}, ETF, {**FLAT, "BBB": 200.0}
    )
    assert [d.symbol for d in x.trades] == ["BBB"] and x.missing == {Need("last", "AAA")}


def test_news_has_to_cover_the_window():
    ok, eve = ny("15:59:00", EVE), timedelta(seconds=1)
    for rule, t, args in ((dn.ratings, "09:24:00", [FLAT]), (dn.guidance, "09:24:00", [FLAT]),
                          (dn.quiet_news, "09:24:00", [{}, {}, {}]), (dn.fade, "09:34:00", [{}])):  # fmt: skip
        first = ny("15:59:00", DAYS[0]) if rule is dn.guidance else ok
        rule(DAYS, News([], first, ny(t)), {}, ETF, *args)
        for bad in (News([], first + eve, ny(t)), News([], first, ny(t) - timedelta(minutes=1))):
            with pytest.raises(Stale):
                rule(DAYS, bad, {}, ETF, *args)


# --------------------------------------------------------------------------- Rule 201


def test_rule_201_bars_shorts_only():
    (short,), (long,) = faded().trades, faded(Opened(10.0, 1, 150.0, True), sigma=0.3).trades
    assert dn.barred(short, norm(), 90.0) and not dn.barred(short, norm(), 90.1)
    assert dn.barred(short, norm(ssr_prev=True), nan) and not dn.barred(short, norm(), nan)
    assert not dn.barred(long, norm(ssr_prev=True), 50.0)
