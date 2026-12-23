"""The boundary cases of ``decide_peers.py``. Each expectation is what the research code does (``rules/f67``, ``f301``,
``_night4``, ``_links4``, ``_events``); no data is read. ``replay_peers.py`` compares whole years."""

from dataclasses import replace
from datetime import date, datetime
from math import nan

import pytest
from veyra_live import decide_peers as dp
from veyra_live.decide_news import Need, News, Stale
from veyra_live.links import Link, Links
from veyra_live.model import LAST_OPEN, NewsEvent, Norm
from veyra_live.settings import NY

DAY, EVE, OLD, OLDER = (date(2019, 6, d) for d in (14, 13, 12, 11))
DAYS = [OLDER, OLD, EVE, DAY]


def ny(clock: str, day: date = DAY) -> datetime:
    return datetime.combine(day, datetime.strptime(clock, "%H:%M:%S").time(), tzinfo=NY)


def ev(kind: str, name: str = "SRC", clock: str = "08:00:00", day: date = DAY, **kw) -> NewsEvent:
    return NewsEvent(kind, name, ny(clock, day), **kw)


EVENING = {"clock": "17:00:00", "day": EVE}


def norm(name: str, **kw) -> Norm:
    x = Norm(name, name, name, "", True, 700, 100.0, 0.0, "XLK", 1.0, 1.0, 0.02, 0.01, 1e6, False, mcap=1e9)
    return replace(x, **kw)


NAMES = {k: norm(k) for k in ("PEER", "OTHER")} | {k: norm(k, mcap=5e9, rank=100) for k in ("SRC", "TWO")}
SPY = norm("SPY", member=False, rank=-1, sector=None)
KINDS = ("text", "corr")
PRICES = {"SPY": 100.0, "SRC": 110.0, "TWO": 100.0}
CALM = {k: dp.Evening(100.0, 100.0, 40) for k in NAMES}


def morning(events=(), last=None, evening=CALM, t=LAST_OPEN, names=NAMES, beta=0.5, kinds=KINDS, pairs=None, to="10:00:00",
            current=()):  # fmt: skip
    pairs = pairs or {"SRC": ("PEER",)}
    rows = {s: tuple(Link(p, beta, kinds) for p in ps) for s, ps in pairs.items()}
    both = rows if len(kinds) > 1 else {}
    news = News(events, ny("15:00:00", OLDER), ny(to))
    return dp.Morning(DAYS, news, names, SPY, Links(DAY, rows, both), PRICES if last is None else last, evening, t, dict(current))


def trades(m, made=()):
    x = dp.decide(m, made)
    assert not x.missing
    return {(d.trade, d.security_id): d for d in x.trades}


def only(m, trade):
    return [d for (k, _), d in trades(m).items() if k == trade]


# ---- LL25


def test_ll25_follows_a_larger_company_that_reported_last_evening():
    (d,) = only(morning([ev("release", **EVENING, ref="r1")]), "LL25")
    assert (d.security_id, d.side, d.t, d.entry, d.hedge, d.ratio, d.limit) == ("PEER", 1, -5, "open", "XLK", 1.0, None)
    assert [(e.share, e.days, e.at) for e in d.exits] == [(1.0, 0, None)]
    assert d.inputs["implied"] == pytest.approx(0.05) and d.inputs["edge"] == 23.2
    assert d.inputs["from"][0]["ref"] == "r1" and d.inputs["from"][0]["move"] == pytest.approx(0.10)


@pytest.mark.parametrize("clock,day,n", [("23:28:00", EVE, 1), ("23:28:01", EVE, 0), ("06:00:00", DAY, 0)])
def test_ll25_takes_results_known_before_2330(clock, day, n):
    # known a minute after, rounded up
    assert len(only(morning([ev("release", clock=clock, day=day)]), "LL25")) == n


@pytest.mark.parametrize("price,n", [(104.0, 1), (103.9, 0), (96.0, 1), (nan, 0)])
def test_ll25_needs_two_daily_volatilities(price, n):
    assert len(only(morning([ev("release", **EVENING)], PRICES | {"SRC": price}), "LL25")) == n


def test_ll25_move_is_less_beta_times_spy():
    names = NAMES | {"SRC": norm("SRC", mcap=5e9, beta=2.0)}
    assert not only(morning([ev("release", **EVENING)], PRICES | {"SPY": 104.0}, names=names), "LL25")
    names = NAMES | {"SRC": norm("SRC", mcap=5e9, beta=nan)}  # unknown: 1
    (d,) = only(morning([ev("release", **EVENING)], PRICES | {"SPY": 104.0}, names=names), "LL25")
    assert d.inputs["from"][0]["move"] == pytest.approx(0.06)


@pytest.mark.parametrize("peer", [{"mcap": 5e9}, {"mcap": 6e9}, {"mcap": nan}, {"rank": 2000}, {"member": False}, {"sigma": nan}])
def test_ll25_leaves_out_peers_that_are_not_smaller_or_not_traded(peer):
    assert not only(morning([ev("release", **EVENING)], names=NAMES | {"PEER": norm("PEER", **peer)}), "LL25")


def test_ll25_peer_must_be_smaller_than_every_reporter_that_moved():
    names = NAMES | {"TWO": norm("TWO", mcap=5e8)}
    events, pairs = [ev("release", k, **EVENING) for k in ("SRC", "TWO")], {"SRC": ("PEER",), "TWO": ("PEER",)}
    assert not only(morning(events, PRICES | {"TWO": 110.0}, names=names, pairs=pairs), "LL25")
    assert only(morning(events, PRICES | {"TWO": 100.0}, names=names, pairs=pairs), "LL25")


@pytest.mark.parametrize("own,n", [({"clock": "09:23:59"}, 0), ({"clock": "09:24:01"}, 1), ({"clock": "10:00:00", "day": EVE}, 0),
                                   ({"clock": "17:00:00", "day": OLD}, 0), ({"clock": "15:00:00", "day": OLD}, 1)])  # fmt: skip
def test_ll25_peer_without_results_in_this_session_or_the_last(own, n):
    assert len(only(morning([ev("release", **EVENING), ev("release", "PEER", **own)]), "LL25")) == n


def test_ll25_average_of_the_reporters_and_least_implied_move():
    events, pairs = [ev("release", k, **EVENING) for k in ("SRC", "TWO")], {"SRC": ("PEER",), "TWO": ("PEER",)}
    (d,) = only(morning(events, PRICES | {"TWO": 96.0}, pairs=pairs), "LL25")
    assert d.side == 1 and d.inputs["implied"] == pytest.approx((0.05 - 0.02) / 2)
    assert not only(morning(events, PRICES | {"TWO": 91.8}, pairs=pairs), "LL25")  # 0.0045 of 0.005


@pytest.mark.parametrize("beta", [-0.5, 0.0, nan])
def test_pairs_that_do_not_move_together_are_left_out(beta):
    assert not trades(morning([ev("release", **EVENING)], beta=beta))


# ---- LL21


def moved(last=105.0, close=100.0, active=8):
    return CALM | {"SRC": dp.Evening(last, close, active)}


@pytest.mark.parametrize("evening,price,n", [(moved(), 110.0, 1), (moved(active=7), 110.0, 0), (moved(103.9), 110.0, 0),
                                             (moved(), 99.0, 0), (moved(95.0), 90.0, 1), (moved(nan, 100.0, 0), 110.0, 0)])  # fmt: skip
def test_ll21_follows_a_large_name_that_moved_after_hours(evening, price, n):
    x = only(morning(last=PRICES | {"SRC": price}, evening=evening), "LL21")
    assert [d.side for d in x] == ([1 if price > 100 else -1] if n else [])


def test_ll21_only_the_300_most_traded_and_no_peer_with_results_today():
    assert not only(morning(evening=moved(), names=NAMES | {"SRC": norm("SRC", rank=300)}), "LL21")
    assert not only(morning([ev("release", "PEER")], evening=moved()), "LL21")
    assert only(morning([ev("release", "PEER", "12:00:00", EVE)], evening=moved()), "LL21")  # the last session does not matter


def test_ll21_gives_way_to_ll25_on_the_same_side_only():
    m = morning([ev("release", **EVENING)], evening=moved())
    assert {k for k, _ in trades(m)} == {"LL25", "L-04"}
    first = trades(morning(evening=moved()))
    assert set(first) == {("LL21", "PEER")}
    assert ("LL25", "PEER") not in trades(m, first.values())  # and LL25 to an LL21 that has been sent


# ---- L-04


def test_l04_limit_ratio_and_exit():
    names = NAMES | {"PEER": norm("PEER", ref=51.0, dps=1.0, beta=1.5, beta_sec=4.0)}
    (d,) = only(morning([ev("story", flag=True)], PRICES | {"SPY": 101.0}, names=names), "L-04")
    y = 0.5 * 0.09
    assert d.side == 1 and d.ratio == 3.0 and d.limit == pytest.approx(50 * (1 + 1.5 * 0.01 + y / 3))
    assert d.inputs["implied"] == pytest.approx(y) and d.inputs["edge"] == pytest.approx(28.5 * 0.89)
    for beta_sec, ratio in ((-1.0, 0.0), (nan, 1.0), (0.7, 0.7)):
        names = NAMES | {"PEER": norm("PEER", beta_sec=beta_sec)}
        assert only(morning([ev("rating")], names=names), "L-04")[0].ratio == ratio


@pytest.mark.parametrize("event,why", [
    (ev("release", **EVENING), "results last evening"), (ev("8-K", flag=True), "results this morning"), (ev("story", tag="guidance"), "guidance"),
    (ev("rating"), "rating"), (ev("story", tag="fda"), "FDA"), (ev("story", tag="m&a"), "deal"), (ev("8-K", tag="1.01,9.01"), "deal"),
    (ev("8-K", tag="5.02"), "other news"), (ev("story", flag=True), "other news"),
    (ev("story"), None), (ev("story", tag="earnings", flag=True), None), (ev("list"), None), (ev("article"), None), (ev("13D"), None),
    (ev("rating", clock="09:24:01"), None), (ev("rating", clock="15:00:00", day=EVE), None),
])  # fmt: skip
def test_l04_news_of_a_source(event, why):
    x = only(morning([event]), "L-04")
    assert [d.inputs["from"][0]["why"] for d in x] == ([why] if why else [])


def test_l04_needs_two_lists_and_counts_a_pair_once_for_each():
    assert not only(morning([ev("rating")], kinds=("corr",)), "L-04")
    m = morning([ev("rating"), ev("rating", "TWO")], PRICES | {"TWO": 90.0})
    both = {"SRC": (Link("PEER", 0.5, KINDS),), "TWO": (Link("PEER", 0.5, ("text", "corr", "news", "tech")),)}
    (d,) = only(replace(m, links=Links(DAY, {}, both)), "L-04")
    assert d.side == -1 and d.inputs["implied"] == pytest.approx((2 * 0.05 - 4 * 0.05) / 6)


@pytest.mark.parametrize("source", [{"sig_on": 0.07}, {"sigma": 0.051}, {"rank": 2000}, {"member": False}])
def test_l04_source_moved_enough_and_is_in_the_universe(source):
    assert not only(morning([ev("rating")], names=NAMES | {"SRC": norm("SRC", **source)}), "L-04")


@pytest.mark.parametrize("kind", ["article", "story", "8-K", "rating", "offering", "13D", "release"])
def test_l04_peer_has_no_news_of_its_own(kind):
    assert not only(morning([ev("rating"), ev(kind, "PEER")]), "L-04")
    before = ev(kind, "PEER", "12:00:00", EVE)  # in the last session only results matter
    assert len(only(morning([ev("rating"), before]), "L-04")) == (kind != "release")


# ---- missing prices, later news


def test_a_missing_price_is_asked_for_and_holds_back_only_the_peers_of_that_name():
    events, pairs = [ev("rating"), ev("rating", "TWO")], {"SRC": ("PEER",), "TWO": ("OTHER",)}
    x = dp.decide(morning(events, {"SPY": 100.0, "SRC": 110.0}, pairs=pairs))
    assert x.missing == {Need("last", "TWO")} and [d.security_id for d in x.trades] == ["PEER"]
    both = {"SRC": ("PEER",), "TWO": ("PEER",)}
    x = dp.decide(morning(events, {"SPY": 100.0, "SRC": 110.0}, pairs=both))
    assert x.missing and not x.trades
    assert dp.decide(morning(events, {}, pairs=pairs)).missing == {Need("last", k) for k in ("SPY", "SRC", "TWO")}
    x = dp.decide(morning(evening={}))
    assert x.missing == {Need("evening", "SRC")} and not x.trades


def test_stale_news_and_links_of_another_day_are_refused():
    with pytest.raises(Stale):
        dp.decide(morning(to="09:20:00"))
    with pytest.raises(ValueError):
        dp.decide(replace(morning(), links=Links(EVE)))


def test_decisions_that_are_made_stay_as_they_are_when_news_arrives():
    pairs = {"SRC": ("PEER",), "TWO": ("PEER", "OTHER")}
    first = dp.decide(morning([ev("rating")], pairs=pairs)).trades
    assert [(d.trade, d.security_id) for d in first] == [("L-04", "PEER")] and "late" not in first[0].inputs
    # a second source the other way, and news of the peer itself: its order cannot be taken back
    late = [ev("rating"), ev("rating", "TWO", "09:25:30"), ev("story", "PEER", "09:25:30")]
    m = morning(late, pairs=pairs, t=-3, current={"TWO": 90.0, "SPY": 101.0})
    x = dp.decide(m, first)
    assert x.trades[0] is first[0] and not x.missing
    (new,) = x.trades[1:]
    assert (new.trade, new.security_id, new.side, new.t, new.inputs["late"]) == ("L-04", "OTHER", -1, -3, True)
    # one that was not ordered yet and has news of its own by then gets none
    assert [d.security_id for d in dp.decide(m).trades] == ["OTHER"]


def test_news_after_0924_is_judged_by_current_prices():
    m = morning([ev("rating", clock="09:24:30")], PRICES | {"SRC": 100.0}, t=-4)
    x = dp.decide(m)
    assert not x.trades and x.missing == {Need("current", "SRC"), Need("current", "SPY")}
    (d,) = dp.decide(replace(m, current={"SRC": 110.0, "SPY": 101.0})).trades
    assert d.t == -4 and d.inputs["spy"] == pytest.approx(0.01) and d.inputs["from"][0]["move"] == pytest.approx(0.09)
