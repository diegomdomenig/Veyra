"""The first minutes: how a name opened, the last trade and low before a minute, pre-market dollars."""

import math
import sys
import time
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from veyra_live import decide_news as DN
from veyra_live import early as E
from veyra_live.model import Norm

DAY = date(2021, 6, 15)  # New York is UTC-4
OPEN = datetime(2021, 6, 15, 13, 30, tzinfo=UTC)
NYSE, NASDAQ, ARCA = 10, 12, 11
NYSE_NAMES = {"A": NYSE, "B": NYSE, "C": NYSE}


def ns(seconds):
    return int(OPEN.timestamp()) * 10**9 + round(seconds * 1e9)


def trade(seconds, price=10.0, size=100, codes=(), exchange=NYSE, **kw):
    seq = kw.pop("seq", round(seconds * 1000))
    return {"sip_timestamp": ns(seconds), "sequence_number": seq, "price": price, "size": size,
            "conditions": list(codes), "exchange": exchange, **kw}  # fmt: skip


def bar(minute, low=9.0, high=11.0, close=10.0, vwap=10.0, volume=100):
    return {"t": ns(minute * 60) // 10**6, "l": low, "h": high, "c": close, "vw": vwap, "v": volume}


class Massive:
    """The tape, bars and snapshot at ``now``; a ticker in ``down`` fails."""

    def __init__(self):
        self.tape, self.bars, self.day, self.down = {}, {}, {}, set()
        self.now, self.asked = OPEN + timedelta(minutes=5, seconds=10), []

    def get(self, path, params=None, tries=3, longest=10.0):
        self.asked.append((path, params))
        if "reference" in path:
            return {}
        name = path.split("/")[4 if "/aggs/" in path else 3]
        if name in self.down or "snapshot" in path and "snapshot" in self.down:
            raise ConnectionError("down")
        if "snapshot" in path:
            return {"tickers": [{"ticker": t, **x} for t, x in self.day.items()]}
        if "/aggs/" in path:
            return {"results": self.bars.get(name, [])}
        end = min(params["timestamp.lt"], int(self.now.timestamp() * 1e9))
        x = [q for q in self.tape.get(name, []) if params["timestamp.gte"] <= q["sip_timestamp"] < end]
        x.sort(key=lambda q: (q["sip_timestamp"], q["sequence_number"]), reverse=params["order"] == "desc")
        more = {"next_url": "x"} if len(x) > params["limit"] else {}
        return {"results": x[: params["limit"]], **more}


@pytest.fixture
def m(monkeypatch):
    x = Massive()
    monkeypatch.setattr(E.px, "get", x.get)
    monkeypatch.setattr(E, "now", lambda: x.now)
    monkeypatch.setattr(E, "listing", lambda session: NYSE_NAMES | {"SPY": ARCA, "XLF": ARCA})
    monkeypatch.setattr(E, "_known", {})
    return x


# ---- openings


def test_an_opening_is_all_prints_of_the_listing_exchange(m):
    m.tape["A"] = [
        trade(0.3, 9.0, 5, [17], NASDAQ), trade(0.3, 9.0, 5, [16], NASDAQ),
        trade(90.0, 10.0, 100, [17, 41]), trade(90.001, 11.0, 300, [17]), trade(90.002, 10.75, 400, [16]),
        trade(90.003, 50.0, 1000, [17], correction=1), trade(91, 10.5),
    ]  # fmt: skip
    assert E.opened(["A"], DAY, NYSE_NAMES) == {"A": DN.Opened(10.75, 2, 400.0, True)}


def test_the_minute_of_a_print_is_rounded_up_from_milliseconds(m):
    m.tape = {"A": [trade(-0.01, codes=[17])], "B": [trade(60.0004, codes=[25])], "C": [trade(60.001, codes=[17])]}
    assert {t: o.t for t, o in E.opened("ABC", DAY).items()} == {"A": 1, "B": 1, "C": 2}


def test_not_open_yet_is_an_answer_and_is_asked_again(m):
    m.tape["A"] = [trade(5, exchange=NASDAQ), trade(-0.5), trade(311, codes=[17])]
    assert E.opened(["A", "B"], DAY) == {"A": DN.Opened(), "B": DN.Opened()}
    m.now += timedelta(seconds=2)
    assert E.opened(["A"], DAY)["A"].auction
    assert not E._known  # a second piece of the auction may follow for a moment
    m.now += timedelta(seconds=5)
    a = E.opened(["A"], DAY)
    n = len(m.asked)
    assert E.opened(["A"], DAY) == a and len(m.asked) == n and a["A"].t == 6


def test_an_opening_without_a_print(m):
    first = trade(302, 10.5, 200, [14])
    m.tape["A"] = [trade(301, 7.0, 10, [37]), trade(301, 7.0, 10, [32]), first]
    m.tape["B"] = [trade(0.5, 10.0, 700, [16]), first]
    m.tape["C"] = [trade(0.5, 10.0, 700, [16])]
    m.now = OPEN + timedelta(seconds=306)
    assert set(E.opened("ABC", DAY).values()) == {DN.Opened()}  # the print may be under way
    m.now += timedelta(seconds=2)
    got = E.opened("ABC", DAY)
    assert got["A"] == DN.Opened(10.5, 6, 200.0, False)
    assert got["B"] == DN.Opened(10.0, 6, 700.0, True)  # the official open, known from the first trade
    assert got["C"] == DN.Opened()
    assert not E._known
    m.tape["A"].append(trade(309, 10.6, 5000, [17]))  # it did come later
    m.now += timedelta(seconds=9)
    assert E.opened(["A"], DAY)["A"] == DN.Opened(10.6, 6, 5000.0, True)


def test_a_failed_name_and_one_without_a_venue_are_missing(m):
    m.tape = {t: [trade(1, codes=[17])] for t in "ABCD"}
    m.down = {"B"}
    assert set(E.opened("ABCD", DAY)) == {"A", "C"}
    m.tape["D"].append(trade(0.01, size=700, codes=[17], exchange=E.TEXAS))
    assert E.opened(["D"], DAY)["D"].shares == 700


def test_a_slow_name_does_not_hold_the_others(monkeypatch):
    def f(x):
        time.sleep(x)
        return x

    t = time.monotonic()
    assert E._each(f, [0.0, 1.5], within=0.3) == {0.0: 0.0}
    assert time.monotonic() - t < 1


@pytest.mark.parametrize("order", ["asc", "desc"])
def test_pages_lose_and_double_nothing(m, order):
    """Also where a page ends between trades with one time stamp."""
    x = [trade(i // 7, seq=i) for i in range(2500)]
    m.now += timedelta(hours=1)
    m.tape["A"] = x
    got = E._tape("A", ns(0), ns(9999), lambda r: False, order)
    assert got == (x if order == "asc" else x[::-1]) and len(m.asked) == 3


def test_an_auction_in_pieces_across_two_pages(m):
    m.tape["A"] = [trade(1 + i / 1e4, size=10, codes=[17], seq=i) for i in range(330)] + [trade(2, seq=999)]
    assert E.opened(["A"], DAY)["A"].shares == 3300


# ---- LL58


def norm(t, rank=1, sector="XLF", member=True):
    return Norm(t, t + "!", t, "", member, rank, 100.0, 1.0, sector, 1.0, 1.0, 0.02, 0.01, 1e8, False, 100.0)


ETF = {t: norm(t, -1, None, False) for t in ("SPY", "XLF")}


def fade_day(m):
    """The ETFs open 1% up (dividend included). A: up 7%, 3 volatilities more; B: 1%; C: not open."""
    m.tape = {"SPY": [trade(0.1, 100.0, codes=[17], exchange=ARCA)], "XLF": [trade(0.1, 100.0, codes=[17], exchange=ARCA)],
              "A": [trade(200, 106.0, 900, [17])], "B": [trade(1, 100.0, 900, [17])]}  # fmt: skip
    up = m.now.timestamp() * 1e9
    m.day = {"A": {"day": {"o": 106.0, "l": 104.5, "h": 106.0}, "updated": up},
             "B": {"day": {"o": 100.0, "l": 98.0, "h": 100.0}, "updated": up},
             "C": {"day": {"o": 0, "l": 0, "h": 0}, "updated": up}}  # fmt: skip
    return {t: norm(t) for t in "ABC"} | {"D": norm("D", 1000), "E": norm("E", member=False)}


def decide(norms, got):
    days = [DAY - timedelta(days=1), DAY]
    news = DN.News([], OPEN - timedelta(days=2), OPEN + timedelta(minutes=5))
    by = {n.symbol: got[n.ticker] for n in [*norms.values(), *ETF.values()] if n.ticker in got}
    return DN.fade(days, news, norms, ETF, by)


def test_only_large_gaps_are_read_from_the_tape(m):
    norms = fade_day(m)
    got = E.openings_for_fade(norms, ETF, DAY)
    assert set(got) == {"SPY", "XLF", "A", "B", "C"}
    assert got["A"] == DN.Opened(106.0, 4, 900.0, True) and got["C"] == DN.Opened()
    assert isinstance(got["B"], E.SmallGap) and got["B"].most == pytest.approx(1.0)
    assert not any("/trades/B" in p for p, _ in m.asked)
    d = decide(norms, got)
    assert [(x.symbol, x.side) for x in d.trades] == [("A!", -1)] and not d.missing
    m.now = OPEN + timedelta(minutes=5, seconds=1)
    assert E.openings_for_fade(norms, ETF, DAY) == {}


@pytest.mark.parametrize("what", ["snapshot", "stale", "XLF"])
def test_without_a_good_snapshot_or_hedge_the_tape_is_asked(m, what):
    norms = fade_day(m)
    if what == "stale":
        m.day["B"]["updated"] -= 200e9
    else:
        m.down.add(what)
    got = E.openings_for_fade(norms, ETF, DAY)
    assert got["B"] == DN.Opened(100.0, 1, 900.0, True)
    assert ("XLF" in got) == (what != "XLF")  # and then the rule says what is missing
    assert bool(decide(norms, got).missing) == (what == "XLF")


# ---- prices and dollars


def test_dollars_by_the_definition_of_the_research(m):
    m.now = OPEN + timedelta(minutes=15)
    m.bars["A"] = [bar(-330), bar(-30, vwap=11.5), bar(-6, low=9, high=12, close=12, vwap=None), bar(-5)]
    keys = [("A", -330), ("A", -30), ("A", -10), ("A", -5), ("B", -330)]
    got = E.dollars(keys, DAY)
    assert got == {("A", -330): 3100.0, ("A", -30): 2100.0, ("A", -10): 1100.0, ("A", -5): 0.0, ("B", -330): 0.0}
    m.down = {"A"}
    assert set(E.dollars(keys, DAY)) == {("B", -330)}
    m.now = OPEN - timedelta(minutes=5)
    assert E.dollars(keys, DAY) == {}


def test_last_trade_before_a_minute(m):
    m.now = OPEN + timedelta(minutes=15, seconds=4)
    m.tape["A"] = [trade(100, 9.0), trade(899.9, 10.0, seq=1), trade(899.9, 10.1, seq=2),
                   trade(899.95, 7.0, codes=[37]), trade(900.0, 8.0)]  # fmt: skip
    m.tape["B"] = [trade(-1, 9.0, codes=[12]), trade(30, 9.0, 1, [37])]
    m.down = {"C"}
    got = E.last_before("ABC", DAY, 15)
    assert got["A"] == 10.0 and math.isnan(got["B"]) and "C" not in got
    m.now -= timedelta(seconds=3)
    assert E.last_before("AB", DAY, 15) == {}  # too early: the last second may not be complete


def test_low_before_a_minute_reads_what_has_no_bar_yet_from_the_tape(m):
    m.bars = {"A": [bar(0, low=9.5), bar(3, low=9.0)], "B": [bar(4, low=8.0)]}
    m.tape["A"] = [trade(200, 1.0), trade(289, 8.5, codes=[32]), trade(290, 8.6), trade(291, 2.0, codes=[37]),
                   trade(300, 3.0)]  # fmt: skip
    m.tape["C"] = [trade(200, 5.0, codes=[32])]  # this alone makes no bar
    m.down = {"D"}
    got = E.low_before("ABCD", DAY, 5)
    assert got["A"] == 8.5 and got["B"] == 8.0 and math.isnan(got["C"]) and "D" not in got
    assert not any("/trades/B" in p for p, _ in m.asked)
    m.now = OPEN + timedelta(minutes=5, seconds=1)
    assert E.low_before("A", DAY, 5) == {}


def test_what_did_not_answer_is_asked_last_the_next_time(monkeypatch):
    monkeypatch.setattr(E, "_failed", set())
    monkeypatch.setattr(E.px, "WORKERS", 1)
    asked, down = [], {"A"}

    def f(x):
        asked.append(x)
        if x in down:
            raise ConnectionError("down")
        return x

    assert set(E._each(f, "ABC")) == {"B", "C"}
    down.clear()
    assert set(E._each(f, "ABC")) == {"A", "B", "C"} and asked == [*"ABC", *"BCA"]
