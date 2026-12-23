"""Prices for the engine: the opening's one call, the whole market, and what happens when nothing answers."""

import math
import sys
import threading
import time
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from veyra_live import market as M  # noqa: E402
from veyra_live import prices as P  # noqa: E402
from veyra_live.model import Norm  # noqa: E402

DAY = date(2021, 6, 15)  # New York is UTC-4


def at(h, m, s=0):
    return datetime(2021, 6, 15, h + 4, m, s, tzinfo=UTC)


def ns(when):
    return int(when.timestamp()) * 10**9


def norm(s, ref=100.0, **kw):
    x = {"member": True, "rank": 1, "ref": ref, "dps": 0.0, "sector": "XLF", "beta": 1.0, "beta_sec": 1.0, "sigma": 0.02,
         "sig_on": 0.01, "adv": 1e8, "ssr_prev": False} | kw  # fmt: skip
    return Norm(s, s, s.replace(".", ""), "", **x)


NORMS = {s: norm(s) for s in ("SPY", "A", "B", "C", "BRK.B")} | {"OLD": norm("OLD", ssr_prev=True)}


class Massive:
    """Answers at the time ``now``. ``mins``: each ticker's minute bars, (start, close). A path with a word of ``down``
    in it fails, one with a word of ``slow`` takes ``slow[word]`` seconds. ``ahead``: bars only the snapshot has."""

    def __init__(self):
        self.now, self.asked, self.down, self.slow = at(9, 25, 10), [], set(), {}
        self.mins = {t: [(at(9, 20), 100.0), (at(9, 24), 100.0)] for t in ("SPY", "A", "B", "C", "BRKB", "OLD")}
        self.quote: dict[str, tuple[float, float]] = {}
        self.day: dict[str, tuple[float, float]] = {}  # low, volume
        self.ahead: dict[str, tuple] = {}
        self.left_out: set[str] = set()

    def get(self, path, params=None, tries=3, longest=10.0):
        self.asked.append(path)
        for word, s in self.slow.items():
            if word in path:
                time.sleep(s)
        if any(word in path for word in self.down):
            raise ConnectionError("down")
        if path == P.SNAPSHOT:
            want = params["tickers"].split(",") if params else list(self.mins)
            return {"tickers": [self._one(t) for t in want if t in self.mins and t not in self.left_out]}
        t, (a, b) = path.split("/")[4], (int(x) for x in path.split("/")[-2:])
        r = [{"t": ns(s) // 10**6, "c": c, "v": 100} for s, c in self.mins[t] if a <= ns(s) // 10**6 <= b and s <= self.now]
        return {"results": sorted(r, key=lambda x: x["t"], reverse=params["sort"] == "desc")[: params["limit"]]}

    def _one(self, t):
        bars = [*(b for b in self.mins[t] if b[0] < self.now), *([self.ahead[t]] if t in self.ahead else [])]
        start, close = bars[-1] if bars else (at(0, 0) - timedelta(days=1), 100.0)
        bid, ask = self.quote.get(t, (99.95, 100.05))
        low, volume = self.day.get(t, (0, 0))
        return {"ticker": t, "lastQuote": {"p": bid, "P": ask, "t": ns(self.now)}, "lastTrade": {"p": close, "t": ns(start) + 30 * 10**9},
                "min": {"t": ns(start) // 10**6, "o": close, "h": close, "l": close, "c": close, "v": 100},
                "day": {"o": low, "h": low, "l": low, "c": low, "v": volume}, "prevDay": {"c": 77.0}}  # fmt: skip

    def count(self, word):
        return sum(word in p for p in self.asked)


@pytest.fixture
def x(monkeypatch):
    x = Massive()
    monkeypatch.setattr(P, "get", x.get)
    monkeypatch.setattr(P, "_failed", set())
    monkeypatch.setattr(M, "now", lambda: x.now)
    return x


@pytest.fixture
def m(x):
    m = M.Market(NORMS)
    yield m
    m.refresh(0)


# ---- the opening


def test_the_opening_is_one_request(x, m):
    x.mins["A"] = [(at(8, 0), 100.5)]
    x.mins["B"] = []
    got = m.opening(["A", "B", "BRK.B"], DAY)
    assert set(got) == {"A", "B", "BRK.B"} and x.asked == [P.SNAPSHOT, *x.asked[1:]]
    assert got["BRK.B"] == P.OpeningPrice(100.0, at(9, 25), 100.0) and not x.count("BRKB")
    assert math.isnan(got["B"].price) and got["B"].at is None and not got["B"].doubtful  # it has not traded
    assert got["A"].price == 100.5 and got["A"].at == at(8, 1)  # old, and still what research takes
    assert len(x.asked) == 1


def test_an_old_price_that_the_market_has_left_is_doubtful(x, m):
    """A stock at +10% was once bought by a trade with a limit of 3%, on a bar of 07:02."""
    x.mins["A"], x.quote["A"] = [(at(7, 2), 100.0)], (109.9, 110.1)
    a = m.opening(["A", "B"], DAY)["A"]
    assert a.doubtful and (a.price, a.quote, a.at) == (100.0, 110.0, at(7, 3))
    assert x.count("/A/") == 1 and not x.count("/B/")  # a second opinion on this one only


def test_the_newer_of_two_bars_counts(x, m):
    x.mins["A"], x.quote["A"] = [(at(7, 2), 100.0)], (109.9, 110.1)
    real = x._one
    x._one = lambda t: real(t)  # the snapshot is asked before the bar of 09:24 is there
    late = [(at(7, 2), 100.0), (at(9, 24), 110.0)]
    get = x.get

    def then(path, *a, **k):
        out = get(path, *a, **k)
        x.mins["A"] = late
        return out

    P.get = then
    a = m.opening(["A"], DAY)["A"]
    assert (a.price, a.at, a.doubtful) == (110.0, at(9, 25), "")


def test_a_market_that_stands_still_decides_nothing(x, m):
    """Bar and quote come from the same frozen picture, so that they agree proves nothing."""
    real = x._one
    x._one = lambda t: real(t) | {"lastQuote": {"p": 99.95, "P": 100.05, "t": ns(at(9, 21))}}
    assert m.opening(["A"], DAY)["A"].doubtful


def test_after_the_session_an_old_price_is_what_it_was(x, m):
    """On 2026-12-23 two of three missed trades were left out of the list, for their stocks had risen 4% by the close."""
    x.mins["A"], x.quote["A"] = [(at(9, 20), 100.0)], (103.9, 104.1)
    assert m.opening(["A"], DAY)["A"].doubtful
    x.now = at(16, 0, 5)
    x.mins["SPY"] = [(at(9, 24), 100.0)]
    a = m.opening(["A"], DAY)["A"]
    assert a.price == 100.0 and not a.doubtful


def test_a_name_that_trades_after_the_cut_off_is_asked_for_its_bar(x, m):
    x.now = at(9, 27, 5)
    x.mins["A"] = [(at(9, 24), 101.0), (at(9, 26), 103.0)]
    x.quote["A"] = 102.95, 103.05
    a = m.opening(["A"], DAY)["A"]
    assert a.price == 101.0 and a.at == at(9, 25)
    assert not m.opening(["A"], DAY, -2)["A"].doubtful and m.opening(["A"], DAY, -2)["A"].price == 103.0


def test_old_prices_of_spy_stop_everything(x, m):
    x.mins["SPY"] = [(at(9, 19), 100.0)]
    with pytest.raises(M.Stale, match="09:20"):
        m.opening(["A"], DAY)
    x.mins["SPY"] = []
    x.now += timedelta(seconds=5)
    with pytest.raises(M.Stale):
        m.opening(["A"], DAY)
    x.mins["SPY"] = [(at(9, 20), 100.0)]
    x.now += timedelta(seconds=5)
    assert set(m.opening(["A"], DAY)) == {"A"}


def test_a_name_without_an_answer_is_missing(x, m):
    x.left_out = {"A", "B"}
    x.down = {"/A/"}
    got = m.opening(["A", "B", "C"], DAY)
    assert set(got) == {"B", "C"} and got["B"].price == 100.0 and got["B"].doubtful  # nothing to compare it with


def test_without_a_snapshot_every_name_is_asked_and_doubtful(x, m):
    x.down = {"snapshot"}
    got = m.opening(["A", "B"], DAY)
    assert set(got) == {"A", "B"} and all(o.doubtful and o.price == 100.0 for o in got.values())


def test_one_slow_name_does_not_hold_up_the_opening(x, m, monkeypatch):
    monkeypatch.setattr(M, "OPENING", 0.6)
    x.left_out, x.slow = {"A", "B"}, {"/A/": 2.0}
    t = time.monotonic()
    assert set(m.opening(["A", "B", "C"], DAY)) == {"B", "C"} and time.monotonic() - t < 1.2
    x.left_out, x.slow = set(), {"snapshot": 2.0}
    t = time.monotonic()
    assert set(m.opening(["A", "B", "C"], DAY)) == {"A", "B", "C"} and time.monotonic() - t < 1.2


# ---- prices of a round


def test_latest_gives_the_last_known_prices_when_nothing_answers(x, m, monkeypatch):
    clock = [0.0]
    monkeypatch.setattr(M, "time", SimpleNamespace(monotonic=lambda: clock[0]))
    first = m.latest(["A", "BRK.B"])
    assert first == {"A": (100.0, x.now), "BRK.B": (100.0, x.now)} and not m.warning
    assert m.seen("A") == (99.95, 100.05, x.now) and m.seen("B") is None
    then, x.now = x.now, at(9, 40)
    x.down, x.asked = {"snapshot"}, []
    waits = []
    for _ in range(5):
        n = len(x.asked)
        assert m.latest(["A", "C"]) == {"A": (100.0, then)}  # the old time shows that it is old
        assert len(x.asked) == n + 1 and "ConnectionError" in m.warning
        m.latest(["A"])
        assert len(x.asked) == n + 1  # not asked again at once
        waits.append(m._again - clock[0])
        clock[0] = m._again
    assert waits == [1, 2, 5, 10, 10]
    x.down = set()
    assert m.latest(["C"]) == {"C": (100.0, x.now)} and not m.warning


def test_latest_does_not_wait_for_a_slow_answer(x, m, monkeypatch):
    monkeypatch.setattr(M, "LATEST", 0.2)
    x.slow = {"snapshot": 1.0}
    t = time.monotonic()
    assert m.latest(["A"]) == {} and time.monotonic() - t < 0.6


def test_nothing_is_simulated_at_an_old_price(x, m):
    assert m.price("A") == 100.0
    x.down = {"snapshot"}
    m._simulated_at = -math.inf
    with pytest.raises(ConnectionError):
        m.price("A")


# ---- the whole market


def test_the_snapshot_is_kept_and_says_how_old_it_is(x, m):
    b = m.snapshot()
    assert set(b.names) == set(NORMS) and b.age == 0
    x.now += timedelta(seconds=4)
    assert m.snapshot(5) is b and b.age == 4 and len(x.asked) == 1
    assert m.snapshot(3) is not b
    x.now += timedelta(seconds=4)
    x.down = {"snapshot"}
    with pytest.raises(ConnectionError):
        m.snapshot(3)
    frozen = M.Board(x.now, x.now - timedelta(minutes=3), {})
    assert frozen.age == 180  # it came just now, and the market in it is old
    assert M.Board(x.now, None, {}).age == math.inf


def test_many_askers_share_a_request(x, m):
    x.slow = {"snapshot": 0.2}
    ts = [threading.Thread(target=lambda: m.snapshot(60)) for _ in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert len(x.asked) == 1


def test_the_refresh_survives_failures(x, m, monkeypatch):
    monkeypatch.setattr(M, "BACK_OFF", (0.05,))
    monkeypatch.setattr(M, "now", lambda: x.now + timedelta(seconds=time.monotonic()))
    x.down = {"snapshot"}
    m.refresh(0.05)
    time.sleep(0.4)
    assert len(x.asked) > 1 and m.warning and m._board is None
    x.down = set()
    time.sleep(0.4)
    assert m._board and not m.warning
    m.refresh(0)
    m._thread.join(2)
    assert not m._thread.is_alive()
    n = len(x.asked)
    m.refresh(0.05)  # a thread that is gone comes back
    time.sleep(0.3)
    assert len(x.asked) > n


def test_rule_201_by_our_own_close(x, m):
    x.now = at(11, 0)
    for t in x.mins:
        x.mins[t] = [(at(10, 59), 95.0)]
    x.day = {"A": (90.0, 1e6), "B": (90.1, 1e6)}
    assert m.barred("A") is True and m.barred("B") is False and m.barred("OLD") is True and m.barred("XYZ") is None
    x.now, x.down = at(11, 5), {"snapshot"}
    assert m.barred("B") is None and m.barred("OLD") is True


# ---- volume


def test_no_volume_and_unknown_volume_are_two_things(x, m):
    now = x.now = at(11, 0)
    x.mins["A"] = [(at(10, 40), 100.0), (at(10, 58), 100.0)]
    x.mins["B"] = [(at(9, 40), 100.0)]
    assert m.recent_volume("A", now) == pytest.approx(200 / 30)
    assert m.recent_volume("B", now) == 0.0  # the snapshot knows no trade either
    x.ahead["B"] = (at(10, 57), 100.0)
    x.now += timedelta(minutes=2)
    with pytest.raises(LookupError):
        m.recent_volume("B", now)
    x.down = {"/A/"}
    with pytest.raises(ConnectionError):
        m.recent_volume("A", now)


def test_there_is_no_volume_before_the_first_minute(x, m):
    """Massive answers HTTP 400 when the end is before the start. The trades of the bell once waited for it until 09:31."""
    assert m.recent_volume("A", at(9, 30, 4)) == 0.0 and not x.asked


def test_volume_is_unknown_when_nothing_can_confirm_that_there_was_none(x, m):
    x.now, x.mins["B"], x.down = at(11, 0), [], {"snapshot"}
    with pytest.raises(ConnectionError):
        m.recent_volume("B", x.now)
