"""The boundary cases of ``decide_market.py``. Each expectation is what the research code does (``rules/_falls6``, ``_jumps6``,
``f453``, ``f458``); no data is read, and all names are invented."""

import time
from dataclasses import replace
from datetime import date, datetime
from math import nan
from types import SimpleNamespace

import pytest
from veyra_live import decide_market as DM
from veyra_live.decide_news import Need, News, Stale
from veyra_live.early import Opened
from veyra_live.links import Link
from veyra_live.model import LAST_OPEN, NewsEvent, Norm
from veyra_live.settings import NY

EVE, DAY = DAYS = [date(2019, 6, 13), date(2019, 6, 14)]


def ny(clock: str, day: date = DAY) -> datetime:
    return datetime.combine(day, datetime.strptime(clock, "%H:%M:%S").time(), tzinfo=NY)


def ev(name: str, clock: str, kind: str = "article", day: date = DAY) -> NewsEvent:
    return NewsEvent(kind, name, ny(clock, day), ref="1")


def news(*events, to="16:00:00") -> News:
    return News(events, ny("15:59:00", EVE), ny(to))


def norm(i: str, **kw) -> Norm:
    x = Norm(i, i, i, "", True, 500, 100.0, 0.0, "XLK", 1.0, 1.2, 0.01, 0.01, 1e6, False, sic="7372", fund="XLK", beta_fund=1.2)
    return replace(x, **kw)


SPY = norm("SPY", member=False, rank=-1, sector=None)


def path(prices: dict[int, float], until: int = 390) -> DM.Path:
    """``prices``: the price from a minute on, until the next one given."""
    out, p = [], nan
    for m in range(until):
        p = prices.get(m, p)
        out.append((m, p, p))
    return DM.Path.of(out, until)


def opened(price=100.0, t=1, auction=True) -> Opened:
    return Opened(price, t, 1000.0, auction)


def test_a_path_out_of_minute_bars():
    p = DM.Path.of([(0, 9.0, 9.5), (3, 8.0, 8.5), (5, 9.9, 10.0), (12, 1.0, 1.0)], 12)
    assert p.at(5) == 8.5 and p.at(10) == 10.0 and len(p.price) == 2  # carried on; what starts later is not in it
    assert p.under(8.0) == 3 and p.under(7.99) is None
    assert DM.Path.of([(7, 5.0, 5.0)], 10).at(5) != DM.Path.of([(7, 5.0, 5.0)], 10).at(5)  # nan: no trade yet


# --------------------------------------------------------------------------- SH-02


def herd(*touches: int, names=None, until=390, **kw) -> tuple[dict, DM.Seen]:
    """Names A, B, ... that are first down 8% in these minutes."""
    ids = "ABCDEFGH"[: len(touches)]
    here = {i: norm(i) for i in ids} | (names or {})
    paths = {i: path({0: 100.0, k: 92.0}, until) for i, k in zip(ids, touches, strict=True)}
    return here, DM.Seen(until, paths, {i: opened() for i in ids}, **kw)


def falls(x, at=390, events=(), to="16:00:00"):
    return DM.falls(DAYS, news(*events, to=to), *x, at)


def who(x):
    assert not x.missing, x.missing
    return [d.symbol for d in x.trades]


def test_the_fourth_of_an_industry_is_bought():
    (d,) = falls(herd(20, 21, 22, 40)).trades
    assert (d.trade, d.symbol, d.side, d.t, d.entry, d.hedge, d.ratio) == ("SH-02", "D", 1, 46, "market", "XLK", 1.2)
    assert (d.exits[0].label, d.exits[0].days, d.exits[0].at) == ("SH-02", 0, None)
    assert d.inputs == {"touched": 40, "herd": 3, "edge": 57.5}


def test_only_earlier_minutes_count():
    assert who(falls(herd(20, 21, 40, 40))) == []
    assert who(falls(herd(20, 21, 22, 40, 40))) == ["D", "E"]


def test_who_is_in_the_herd():
    def with_(**kw):
        return who(falls(herd(20, 21, 22, 40, names={"C": norm("C", **kw)})))

    assert with_(rank=1999) == with_(sic="7379") == ["D"]  # three digits
    assert with_(rank=2000) == with_(sic="7389") == with_(sic="") == with_(ref=10.0) == with_(member=False) == []
    x = herd(20, 21, 22, 40)
    assert who(falls((x[0], replace(x[1], opens=x[1].opens | {"C": opened(96.0)})))) == []  # opened 4% down
    assert who(falls(x, events=[ev("C", "09:00:00")])) == ["D"]  # news do not matter there


def test_who_is_bought():
    def with_(**kw):
        return who(falls(herd(20, 21, 22, 40, names={"D": norm("D", **kw)})))

    assert with_(rank=999) == ["D"] and with_(rank=1000) == []
    (d,) = falls(herd(20, 21, 22, 40, names={"D": norm("D", sector=None, beta_sec=nan)})).trades
    assert (d.hedge, d.ratio) == ("SPY", 1.0)


def test_a_touch_before_0945_rules_out_the_day():
    assert who(falls(herd(14, 21, 22, 40, 50))) == ["E"]  # D has only two before it, E three
    assert who(falls(herd(20, 21, 22, 14))) == []
    assert who(falls(herd(15, 16, 17, 40))) == ["D"]


def test_the_last_touch_and_the_level():
    assert who(falls(herd(20, 21, 22, 324))) == ["D"] and who(falls(herd(20, 21, 22, 325))) == []
    names, seen = herd(20, 21, 22, 40)
    seen.paths["D"] = path({0: 100.0, 40: 92.01})
    assert who(falls((names, seen))) == []


def test_the_open_has_to_be_known_by_the_touch():
    names, seen = herd(20, 21, 22, 40)
    for t, out in ((41, ["D"]), (42, [])):
        assert who(falls((names, replace(seen, opens=seen.opens | {"D": opened(t=t)})))) == out
    assert who(falls((names, replace(seen, opens=seen.opens | {"D": Opened()})))) == []


def test_news_since_the_last_close():
    def with_(*a, **kw):
        return who(falls(herd(20, 21, 22, 40), events=[ev("D", *a, **kw)]))

    assert with_("10:15:00") == [] and with_("10:15:01") == ["D"]  # known at 10:16, minute 46
    assert with_("10:00:00", "8-K") == [] and with_("10:00:00", "rating") == ["D"]
    assert with_("15:59:00", day=EVE) == ["D"] and with_("15:59:01", day=EVE) == []


def test_a_fall_waits_for_its_minute():
    x = herd(20, 21, 22, 40, until=46)
    assert who(falls(x, 45)) == [] and who(falls(x, 46)) == ["D"]


def test_what_is_not_known_is_missing():
    names, seen = herd(20, 21, 22, 40)
    less = replace(seen, opens={i: o for i, o in seen.opens.items() if i != "B"})
    assert falls((names, less)) == ([], {Need("open", "B")})
    assert falls((names, replace(less, blind=frozenset("B"), paths={i: p for i, p in seen.paths.items() if i != "B"}))) == (
        [], {Need("bars", "B")})  # fmt: skip
    assert falls((names, seen), to="10:14:00") == ([], {Need("news", "D")})
    assert falls((names, seen), to="10:14:00", events=[ev("D", "10:00:00")]) == ([], set())  # there are news anyway
    # what cannot matter is not asked for: three others are certain
    more = herd(20, 21, 22, 23, 40)
    less = replace(more[1], opens={i: o for i, o in more[1].opens.items() if i != "B"})
    assert [d.symbol for d in falls((more[0], less)).trades] == ["E"]
    alone = herd(20, 40)
    assert falls((alone[0], replace(alone[1], opens={}))) == ([], set())


def test_a_blind_name_of_a_falling_industry():
    names, seen = herd(20, 21, 22)
    names["D"] = norm("D")
    assert falls((names, replace(seen, blind=frozenset("D")))).missing == {Need("bars", "D")}


def test_an_old_picture_is_no_quiet_market():
    names, seen = herd(20, 21, 22, 40, until=100)
    with pytest.raises(Stale):
        falls((names, seen), 104)
    assert who(falls((names, seen), 103)) == ["D"]
    assert who(falls((names, DM.Seen()), 20)) == []  # nothing is due before 09:51
    assert who(falls(herd(20, 21, 22, 40, until=330), 389)) == ["D"]  # nor new after 15:00
    with pytest.raises(Stale):
        DM.falls(DAYS, News([], ny("15:59:01", EVE), ny("16:00:00")), names, seen, 100)


# --------------------------------------------------------------------------- LD-12


PEERS = "PQRST"


def market(rises=None, peers=100.0, until=390, spy=None, **kw):
    """A stock and its five peers. ``rises``: its prices by minute."""
    names = {i: norm(i) for i in ("A", *PEERS)} | {"SPY": SPY}
    names["A"] = replace(names["A"], **kw)
    paths = {i: path({0: peers}, until) for i in PEERS} | {
        "A": path(rises or {0: 100.0, 58: 106.0}, until), "SPY": path(spy or {0: 100.0}, until)}  # fmt: skip
    return names, DM.Seen(until, paths, {i: opened() for i in names})


LINKS = {"A": tuple(Link(i, 1.0, ("text",)) for i in PEERS)}


def risers(x, at=390, events=(), text=LINKS, listed=(), to="16:00:00"):
    names, seen = x
    return DM.risers(DAYS, news(*events, to=to), names, SPY, text, listed, seen, at)


def test_a_riser_is_sold():
    (d,) = risers(market()).trades
    assert (d.trade, d.symbol, d.side, d.t, d.entry, d.hedge, d.ratio) == ("LD-12", "A", -1, 60, "market", "XLK", 1.2)
    assert (d.exits[0].label, d.exits[0].days, d.exits[0].at) == ("LD-12", 0, None)
    assert d.inputs["rose"] == pytest.approx(0.06) and d.inputs["lone"] and d.inputs["peers"] == 0 and d.inputs["edge"] == 34.2
    (d,) = risers(market(fund="XBI", beta_fund=nan)).trades
    assert (d.hedge, d.ratio) == ("XBI", 1.0)


def test_a_riser_among_risers_is_sold_too():
    (d,) = risers(market(peers=100.0 * 1.0)).trades
    names, seen = market()
    for i in PEERS:
        seen.paths[i] = path({0: 100.0, 50: 101.6})
    (e,) = risers((names, seen)).trades
    assert d.inputs["lone"] and not e.inputs["lone"] and e.t == 60


def test_the_minutes_of_a_riser():
    def t(**kw):
        return [d.t for d in risers(market(**kw)).trades]

    assert t(rises={0: 100.0, 5: 106.0}) == [30]  # from 10:00 on
    assert t(rises={0: 100.0, 59: 106.0}) == [60] and t(rises={0: 100.0, 60: 106.0}) == [65]
    assert t(rises={0: 100.0, 329: 106.0}) == [330] and t(rises={0: 100.0, 330: 106.0}) == []


def test_how_much_is_enough():
    def n(price, **kw):
        return len(risers(market(rises={0: 100.0, 58: price}, **kw)).trades)

    assert n(105.01) == 1 and n(104.99) == 0
    assert n(105.9, sigma=0.02) == 0 and n(106.01, sigma=0.02) == 1
    # net of beta x SPY since its own opening
    assert n(106.0, spy={0: 100.0, 40: 101.5}) == 0 and n(106.0, spy={0: 100.0, 40: 101.5}, beta=0.5) == 1
    assert n(104.0, spy={0: 100.0, 40: 98.0}) == 1 and n(104.0, spy={0: 100.0, 40: 98.0}, beta=nan) == 1


def test_where_a_riser_opened():
    def n(price, t=1, **kw):
        names, seen = market(rises={0: price, 58: price * 1.06}, **kw)
        return [d.t for d in risers((names, replace(seen, opens=seen.opens | {"A": opened(price, t)}))).trades]

    assert n(102.9) == n(97.1) == [60] and n(103.1) == n(96.9) == []
    assert n(102.0, dps=1.5) == []  # with the dividend it opened 3.5% up
    assert n(100.0, t=62) == [65]  # known from there on


def test_who_can_be_sold():
    def n(**kw):
        return len(risers(market(**kw)).trades)

    assert n(rank=1499) == 1 and n(rank=1500) == n(member=False) == n(ssr_prev=True) == 0
    names, seen = market(rises={0: 5.0, 58: 5.3}, ref=5.0)
    cheap = replace(seen, opens=seen.opens | {"A": opened(5.0)})
    assert risers((names, cheap)).trades == []
    assert risers(market(), listed={"A"}).trades == []


def test_no_short_after_a_fall_of_a_tenth():
    assert risers(market(rises={0: 100.0, 10: 90.0, 12: 100.0, 58: 106.0})).trades == []
    assert [d.t for d in risers(market(rises={0: 100.0, 58: 106.0, 60: 90.0})).trades] == [60]  # the fall came later


def test_a_riser_with_news_is_done_for_the_day():
    assert risers(market(), events=[ev("A", "10:29:00")]) == ([], set())
    assert len(risers(market(), events=[ev("A", "10:29:01"), ev("P", "09:00:00")]).trades) == 1
    assert risers(market(), events=[ev("A", "10:29:01")], to="10:28:00").missing == {Need("news", "A")}


def test_four_peers_need_a_price():
    names, seen = market()
    late = seen.opens | {"P": Opened(), "Q": opened(t=61)}
    assert risers((names, replace(seen, opens=seen.opens | {"P": Opened()}))).trades
    assert risers((names, replace(seen, opens=late))) == ([], set())
    names["P"], names["Q"] = norm("P", member=False), norm("Q", member=False)
    assert risers((names, seen)) == ([], set())
    assert risers(market(), text={}) == ([], set())


def test_what_a_riser_misses():
    names, seen = market()

    def without(*ids, what="paths", **kw):
        return risers((names, replace(seen, **{what: {i: v for i, v in getattr(seen, what).items() if i not in ids}})), **kw).missing

    assert without("P") == {Need("bars", "P")} and without("P", what="opens") == {Need("open", "P")}
    assert without("A", what="opens") == {Need("open", "A")}
    assert without("SPY") == {Need("bars", "SPY")} and without("SPY", what="opens") == {Need("open", "SPY")}
    short = replace(seen, paths=seen.paths | {"P": path({0: 100.0}, 55)})
    assert risers((names, short)).missing == {Need("bars", "P")}
    assert risers((names, replace(seen, blind=frozenset(["Q"])))).missing == {Need("bars", "Q")}
    behind = replace(seen, paths=seen.paths | {"A": path({0: 100.0}, 55)})
    assert risers((names, behind)).missing == {Need("bars", "A")}


def test_a_riser_is_the_same_whenever_it_is_seen():
    early_, late = risers(market(until=61), 61).trades, risers(market(until=200), 201).trades
    assert early_ == late and early_[0].inputs == late[0].inputs and risers(market(until=59), 60) == ([], set())
    with pytest.raises(Stale):
        risers(market(until=60), 64)
    assert risers((market()[0], DM.Seen()), 29) == ([], set())


def test_the_scanner_never_leaves_out_what_the_rule_takes():
    n = norm("A", sigma=0.02)
    assert DM.may_rise(n, 106.0, 100.0, (0.0, 0.0)) and not DM.may_rise(n, 105.0, 100.0, (0.0, 0.0))
    assert DM.may_rise(n, 104.0, 97.5, (0.0, 0.0))  # it may have opened at its low
    assert not DM.may_rise(n, 100.0, 50.0, (0.0, 0.0))  # but no lower than 3% down
    assert DM.may_rise(n, 104.0, 100.0, (-0.02, 0.01)) and DM.may_rise(replace(n, beta=-1.0), 105.0, 100.0, (-0.02, 0.01))
    assert not DM.may_rise(n, nan, nan, (0.0, 0.0)) and not DM.may_rise(replace(n, ssr_prev=True), 110.0, 100.0, (0.0, 0.0))
    assert DM.may_fall(n, 92.0) and not DM.may_fall(n, 92.01) and not DM.may_fall(n, nan)


def test_a_riser_leaves_on_the_next_item():
    names = {i: norm(i) for i in "AB"}
    lots = [SimpleNamespace(id=f"{i}/{k}", label=k, symbol=i) for i in "AB" for k in ("LD-12", "ST-02")]

    def out(*events, at=100):
        return DM.leaving(DAYS, events, names, lots, at)

    assert out(ev("A", "11:09:00")) == {"A/LD-12"} and out(ev("A", "11:09:01")) == set()  # known at 11:10, minute 100
    assert out(ev("A", "11:00:00", "8-K"), ev("B", "08:00:00")) == {"A/LD-12", "B/LD-12"}  # also one that reached us late
    assert out(ev("A", "11:00:00", "rating")) == out(ev("A", "15:59:00", day=EVE)) == out(ev("X", "11:00:00")) == set()


# --------------------------------------------------------------------------- ST-02


def crowd(n=40, **kw):
    """Names that gap down by 2.1%, 2.2%, ..., the later the deeper; all are household names."""
    names = {f"N{k:02}": norm(f"N{k:02}", rank=k, **kw) for k in range(n)}
    names |= {f"O{k:03}": norm(f"O{k:03}", rank=199 - k, member=True) for k in range(200 - n)}
    last = {i: 100 * (1 - 0.021 - 0.001 * int(i[1:])) if i[0] == "N" else nan for i in names}
    share = {i: 0.9 if i[0] == "N" else 0.1 for i in names}
    return names, last, share


def deepest(x, listed=()):
    return DM.deepest(DAYS, *x, listed)


def test_the_twenty_deepest_of_the_market():
    got = deepest(crowd())
    assert not got.missing and [d.symbol for d in got.trades] == [f"N{k}" for k in range(39, 19, -1)]
    d = got.trades[0]
    assert (d.trade, d.side, d.t, d.entry, d.hedge, d.ratio, d.limit) == ("ST-02", -1, LAST_OPEN, "open", "XLK", 1.2, None)
    assert (d.exits[0].label, d.exits[0].days, d.exits[0].at) == ("ST-02", 0, None)
    assert d.inputs["place"] == 1 and d.inputs["gap"] == pytest.approx(-0.06) and d.inputs["edge"] == 49.9


def test_the_others_keep_their_place():
    names, last, share = crowd()
    share |= {"N39": 0.0, "N38": nan}
    del share["N37"]
    got = [d.inputs["place"] for d in deepest((names, last, share)).trades]
    assert got == list(range(4, 21))  # nobody moves up for the three that private investors leave alone, or may


def test_which_gaps():
    def n(**kw):
        names, last, share = crowd(1, **kw)
        return len(deepest((names, last, share)).trades)

    assert n() == 1 and n(dps=0.2) == 0  # the price a quiet night would give is lower then: 1.9% down
    names, last, share = crowd(1)
    assert deepest((names, last | {"N00": 98.01}, share)).trades == [] and len(deepest((names, last | {"N00": 98.0}, share)).trades) == 1
    assert deepest((names, last | {"N00": nan}, share)) == ([], set())
    assert deepest((names, last, share), {"N00"}).trades == []


def test_a_place_among_names_of_like_size():
    names = {f"{k}": norm(f"{k}", rank=k) for k in (*range(199), 200, 201, 1500)}
    places = DM._places(names, {i: float(i) for i in names})
    assert places["0"] == 0 and places["198"] == 1 and places["99"] == 0.5
    assert (places["200"], places["201"]) == (0, 1) and "1500" not in places
    assert DM._places(names, dict.fromkeys(names, 1.0))["7"] == 0.5  # all equal: all in the middle
    assert DM._places({"0": norm("0", rank=0)}, {"0": 1.0}) == {}  # nobody to compare with


def test_unanswered_prices_may_all_be_deeper():
    names, last, share = crowd()
    first = deepest((names, {}, share))
    assert first.trades == [] and first.missing == {Need("last", i) for i in names}
    lost = {"N00", "O000", "N39"}
    some = deepest((names, {i: p for i, p in last.items() if i not in lost}, share))
    assert some.missing == {Need("last", i) for i in lost}
    assert [d.symbol for d in some.trades] == [f"N{k}" for k in range(38, 21, -1)]  # 17 are in, whatever the three did
    assert {d.symbol for d in some.trades} < {d.symbol for d in deepest((names, last, share)).trades}


# --------------------------------------------------------------------------- speed


def test_a_round_is_not_held_up():
    """A day on which 1,500 names fell and 150 rose, asked as every five seconds."""
    names = {f"{k}": norm(f"{k}", rank=k, sic=f"{1000 + k % 700}") for k in range(2000)} | {"SPY": SPY}
    fell, rose, flat = path({0: 100.0, 200: 91.0}), path({0: 100.0, 300: 104.9}), path({0: 100.0})
    paths = {str(k): fell for k in range(1500)} | {str(k): rose for k in range(1500, 1650)} | {"SPY": flat}
    seen = DM.Seen(390, paths, {i: opened() for i in paths})
    told = news(*(ev(str(k % 2000), "10:00:00") for k in range(8000)))
    began = time.perf_counter()
    DM.falls(DAYS, told, names, seen, 390)
    DM.risers(DAYS, told, names, SPY, {}, (), seen, 390)
    assert time.perf_counter() - began < 1.5
