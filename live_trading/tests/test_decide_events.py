"""The boundary cases of ``decide_events.py``. Each expectation is what the research code does (``rules/f114``, ``f144``, ``f426``,
``f454``, ``f451``); no data is read, and all names are invented."""

from dataclasses import replace
from datetime import date, datetime, timedelta
from math import nan

import pytest
from veyra_live import decide_events as DE
from veyra_live.decide_news import Need, News, Stale
from veyra_live.facts_pinned import Pin
from veyra_live.facts_releases import Release
from veyra_live.model import LAST_OPEN, NewsEvent, Norm
from veyra_live.settings import NY

EVE, DAY = DAYS = [date(2019, 6, 13), date(2019, 6, 14)]


def ny(clock: str, day: date = DAY) -> datetime:
    return datetime.combine(day, datetime.strptime(clock, "%H:%M:%S").time(), tzinfo=NY)


def ev(kind: str, clock: str = "08:00:00", day: date = DAY, name: str = "AAA", **kw) -> NewsEvent:
    return NewsEvent(kind, name, ny(clock, day), **{"ref": "1"} | kw)


def norm(symbol: str = "AAA", **kw) -> Norm:
    x = Norm(symbol, symbol, symbol, "", True, 500, 100.0, 0.0, "XLK", 1.0, 1.0, 0.02, 0.01, 1e6, False, 100.0)
    return replace(x, **kw)


ETF = {s: norm(s, member=False, rank=-1, sector=None) for s in ("XLK", "SPY")}


def news(*events, to="16:00:00") -> News:
    return News(events, ny("15:59:00", EVE), ny(to))


# --------------------------------------------------------------------------- EV34


def paid(*events, at=340, **kw):
    return DE.dividends(DAYS, news(*events), {"AAA": norm(**kw)}, at)


RAISE = dict(tag="raise", side=1, value=0.10)


def test_a_dividend_over_night():
    (d,) = paid(ev("dividend", **RAISE))
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.ratio, d.limit) == ("EV34", 1, LAST_OPEN, "market", "XLK", 1.0, None)
    assert (d.exits[0].days, d.exits[0].at, d.inputs["edge"]) == (3, None, 42.5)
    assert paid(ev("dividend", **RAISE), sector=None)[0].hedge == "SPY"


def test_which_dividends():
    def n(**kw):
        return len(paid(ev("dividend", **RAISE | kw)))

    assert (n(value=0.0999), n(value=nan), n(tag="same", value=0.5), n(tag="special")) == (0, 0, 0, 0)
    assert n(tag="init", value=nan) == n(tag="cut", value=nan) == 1
    assert paid(ev("dividend", tag="cut", side=-1))[0].side == -1


def test_when_a_dividend_is_traded():
    def t(clock):
        return [d.t for d in paid(ev("dividend", clock, **RAISE))]

    assert t("09:24:00") == [-5]
    assert t("09:24:01") == t("09:38:00") == []  # known from 09:26 to 09:39: left out, as in research
    assert t("09:39:00") == [15] and t("09:39:01") == [20]  # five minutes later, on the next multiple of five
    assert t("14:59:00") == [335] and t("14:59:01") == []


def test_a_dividend_waits_for_its_minute():
    e = ev("dividend", "10:00:00", **RAISE)  # known at 31, due at 40
    assert paid(e, at=39) == [] and len(paid(e, at=40)) == 1


def test_one_dividend_a_name_the_first():
    a, b = ev("dividend", **RAISE), ev("dividend", "10:00:00", tag="cut", side=-1)
    assert [(d.side, d.t) for d in paid(a, b)] == [(1, -5)]
    assert paid(ev("dividend", tag="same"), b)[0].side == -1  # one that does not count takes no place


# --------------------------------------------------------------------------- EV129


def covered(*events, brokers=(), until=DE.LAST_OPEN, **kw):
    names = {k: norm(k, **kw) for k in ("AAA", "BBB", "CCC", "DDD")}
    return DE.coverage(DAYS, news(*events), names, {"AAA": set(brokers)}, until)


def new(name="AAA", broker="oak", **kw) -> NewsEvent:
    return ev("coverage", name=name, **{"tag": broker, "side": 0, "flag": True} | kw)


def test_new_coverage():
    (d,) = covered(new())
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.exits[0].days, d.inputs["edge"]) == ("EV129", -1, -5, "open", "XLK", 3, 67.6)
    assert covered(new(side=-1)) and not covered(new(side=1)) and not covered(new(flag=False))
    assert not covered(new(clock="09:24:01")) and not covered(new(), rank=299) and covered(new(), rank=300)


def test_few_brokers_only():
    assert covered(new(), brokers=("a", "b", "c")) and not covered(new(), brokers=("a", "b", "c", "d"))


def test_a_batch_of_one_broker():
    batch = [new(k, ref=str(i)) for i, k in enumerate(("AAA", "BBB", "CCC", "DDD"))]
    assert len(covered(*batch[:3])) == 3 and covered(*batch) == []
    assert len(covered(*batch[:3], new("ZZZ"))) == 3  # a stock outside the universe does not count
    assert len(covered(*batch[:3], new("DDD", "elm"))) == 4


def test_the_first_coverage_of_a_name_decides():
    assert covered(new(side=1, clock="07:00:00"), new(broker="elm")) == []
    assert covered(new(side=1, ref="9"), new(broker="elm", ref="10")) == []  # in one minute the lower number, not the text


def test_coverage_after_the_first_pass():
    late = new(clock="09:25:30")
    (d,) = covered(late, until=-3)
    assert (d.t, d.inputs["late"]) == (-3, True) and covered(late) == covered(late, until=-4) == []
    assert covered(late, until=-3, brokers=("a", "b", "c", "d")) == []
    (d,) = covered(new(), until=-3)
    assert d.t == -5 and "late" not in d.inputs
    # who had coverage by 09:25 was judged then, whatever comes after
    assert covered(new(side=1), new(broker="elm", clock="09:25:30"), until=-3) == []


def test_a_late_batch_leaves_what_is_traded():
    early = [new(k, ref=str(i)) for i, k in enumerate(("AAA", "BBB", "CCC"))]
    late = new("DDD", ref="7", clock="09:25:30")
    assert [d.security_id for d in covered(*early, late, until=-3)] == ["AAA", "BBB", "CCC"]  # the fourth is one of a batch
    # AAA stays although its broker has a batch now, and is not sold again for the next broker's word
    batch = [new(k, ref=str(i), clock="09:25:20") for i, k in enumerate(("BBB", "CCC", "DDD"), 4)]
    assert [d.t for d in covered(new(ref="1"), *batch, new("AAA", "elm", clock="09:25:40"), until=-3)] == [-5]


# --------------------------------------------------------------------------- UD-03


def bid(*events, pin=None, last=None, **kw):
    return DE.pinned(DAYS, news(*events), {"AAA": norm(**kw)}, {"AAA": pin or Pin("paper", 0.001, 0.0)}, {"AAA": nan} if last is None else last)


def test_a_bid_under_the_fair_start():
    (d,) = bid().trades
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.exits[0].days) == ("UD-03", 1, -5, "open", "", 0)
    assert d.limit == pytest.approx(100 * (1 - 0.0012)) and d.inputs["edge"] == 12.6
    assert bid(pin=Pin("tape", 0.02, -0.002)).trades[0].limit == pytest.approx(99.9 * (1 - 0.0012))  # half the way
    assert bid(dps=0.5).trades[0].limit == pytest.approx(99.5 * (1 - 0.0012))


def test_no_bid():
    assert bid(pin=Pin("paper", 0.001, nan)).trades == []  # no last half hour yesterday
    assert bid(last={"AAA": 99.87}).trades == [] and bid(last={"AAA": 99.89}).trades
    assert bid(ev("article")).trades == bid(ev("8-K")).trades == []
    assert bid(ev("article", "09:24:01")).trades and bid(ev("story")).trades  # after 09:25; every story is an article too
    assert bid(rank=2000).trades == bid(member=False).trades == []


def test_a_price_nobody_asked_for_is_no_price():
    x = bid(last={})
    assert x.trades == [] and x.missing == {Need("last", "AAA")}


# --------------------------------------------------------------------------- LW-01

FLAT = {"XLK": 100.0, "SPY": 100.0}


def spoke(*events, calls=(), price=103.0, to="16:00:00", current=None, **kw):
    now = {**FLAT, "AAA": price} if current is None else current
    return DE.last_word(DAYS, news(*events, to=to), {"AAA": norm(**kw)}, ETF, {"AAA": list(calls)}, now)


def said(start: str, filed: str = "07:00:00", day=DAY, sure=True, on=DAY) -> Release:
    return Release("x-1", "1", ny(filed, day), ny(start, on).replace(tzinfo=None), sure, None)


def test_the_last_word():
    (d,) = spoke(ev("release")).trades
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.ratio) == ("LW-01", 1, 370, "close", "XLK", 1.0)
    assert (d.exits[0].days, d.exits[0].at, d.inputs["edge"]) == (1, LAST_OPEN, 13.1)
    assert spoke(ev("release"), price=97.0).trades[0].side == -1
    assert spoke(ev("8-K", flag=True)).trades and not spoke(ev("8-K")).trades and not spoke(ev("story")).trades


def test_the_move():
    assert spoke(ev("release"), price=102.0).trades and not spoke(ev("release"), price=101.99).trades  # one daily volatility
    assert spoke(ev("release"), price=101.0, dps=1.0).trades  # with the dividend
    up = {"AAA": 103.0, "XLK": 102.0, "SPY": 100.0}
    assert not spoke(ev("release"), current=up).trades  # less the sector's
    assert spoke(ev("release"), current=up | {"XLK": nan}).trades  # else SPY's
    assert not spoke(ev("release"), price=nan).trades


def test_results_of_the_evening():
    assert spoke(ev("release", "23:29:00", EVE)).trades  # known at 23:30
    assert not spoke(ev("release", "23:28:00", EVE)).trades
    assert not spoke(ev("release", "17:00:00", EVE), ev("8-K", flag=True)).trades  # the first word counts, not the filing after it
    assert spoke(ev("release", "17:00:00", EVE), calls=[said("08:30:00")]).trades  # but the call is today
    assert spoke(ev("release", "15:39:00")).trades and not spoke(ev("release", "15:39:01")).trades


def test_calls():
    def ok(*a, **kw):
        return bool(spoke(calls=[said(*a, **kw)]).trades)

    assert ok("08:30:00") and ok("15:30:00") and not ok("15:31:00") and not ok("08:30:00", sure=False)
    assert ok("23:30:00", day=EVE, on=EVE) and not ok("23:29:00", day=EVE, on=EVE)
    assert not ok("08:30:00", on=EVE, day=EVE)
    assert ok("08:30:00", "08:27:59") and not ok("08:30:00", "08:28:00")  # filed two minutes before, as research counts
    d = spoke(calls=[said("08:30:00")]).trades[0]
    assert (d.inputs["kind"], d.inputs["ref"], d.inputs["call"]) == ("call", "x-1", "2019-06-14T08:30:00")


def test_prices_at_1540_are_asked_for_only_where_somebody_spoke():
    assert spoke(current={}).missing == set()
    assert spoke(ev("release"), current={}).missing == {Need("current", s) for s in ("AAA", "XLK", "SPY")}


# --------------------------------------------------------------------------- FI-13


def filed(*events, **kw):
    return DE.late_table(DAYS, news(*events), {"AAA": norm(**kw)})


def test_the_late_table():
    (d,) = filed(ev("report", "10:00:00", value=0.2))
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.exits[0].days, d.exits[0].at) == ("FI-13", -1, 370, "close", "XLK", 3, None)
    assert d.inputs["edge"] == 59.6
    assert filed(ev("report", "10:00:00", value=0.8))[0].side == 1
    assert filed(ev("report", "10:00:00", value=0.201)) == filed(ev("report", "10:00:00", value=0.799)) == []
    assert filed(ev("report", "10:00:00", value=0.1, flag=True)) == []  # the release had it


def test_when_the_report_came():
    def ok(clock, day=DAY):
        return bool(filed(ev("report", clock, day, value=0.1)))

    assert ok("09:29:01") and not ok("09:29:00") and ok("15:34:00") and not ok("15:34:01") and not ok("17:00:00", EVE)


def test_the_first_report_of_a_name_counts():
    assert filed(ev("report", "10:00:00", value=0.5), ev("report", "11:00:00", value=0.1)) == []


# --------------------------------------------------------------------------- all


def test_news_that_is_not_complete():
    old = news(to="09:20:00")
    names = {"AAA": norm()}
    for f in (lambda: DE.dividends(DAYS, old, names, 0), lambda: DE.coverage(DAYS, old, names, {}),
              lambda: DE.pinned(DAYS, old, names, {}, {}), lambda: DE.last_word(DAYS, old, names, ETF, {}, FLAT),
              lambda: DE.late_table(DAYS, old, names)):  # fmt: skip
        with pytest.raises(Stale):
            f()
    late = News((), ny("16:01:00", EVE) + timedelta(minutes=1), ny("16:00:00"))
    with pytest.raises(Stale):
        DE.pinned(DAYS, late, names, {}, {})
