"""The scanner of the session against a market that is made up: what it finds, and that it does not matter when it looks."""

import threading
import time
from dataclasses import replace
from datetime import date, datetime, timedelta
from math import nan
from types import SimpleNamespace

import pytest
from veyra_live import decide_market as DM
from veyra_live import feeds, scan
from veyra_live.decide_news import Need, News
from veyra_live.early import Opened
from veyra_live.links import Link
from veyra_live.model import Norm
from veyra_live.settings import NY

EVE, DAY = DAYS = [date(2019, 6, 13), date(2019, 6, 14)]
BELL = datetime(2019, 6, 14, 9, 30, tzinfo=NY)
MINUTE = timedelta(minutes=1)


def norm(i: str, **kw) -> Norm:
    x = Norm(i, i, i, "", True, 500, 100.0, 0.0, "XLK", 1.0, 1.2, 0.01, 0.01, 1e6, False, sic="7372", fund="XLK", beta_fund=1.2)
    return replace(x, **kw)


SPY = norm("SPY", member=False, rank=-1, sector=None)


class Tape:
    """Prices by minute, and the time. ``dead``: names whose bars fail; ``lost``: not in the snapshot; ``stuck``: the minute at which
    the snapshot stands still."""

    def __init__(self, **prices: dict[int, float]) -> None:
        self.prices, self.at = {"SPY": {0: 100.0}} | prices, BELL
        self.opens = {i: Opened(100.0, 1, 1e3, True) for i in self.prices}
        self.dead, self.lost, self.stuck, self.down, self.bars, self.asked = set(), set(), None, False, [], []

    def minute(self, m: int, s: int = 5) -> None:
        self.at = BELL + m * MINUTE + timedelta(seconds=s)

    def _rows(self, name: str, until: int) -> list[tuple[int, float]]:
        out, p = [], None
        for m in range(until):
            p = self.prices[name].get(m, p)
            out.append((m, p))
        return [q for q in out if q[1] is not None]

    @property
    def now(self) -> int:
        """Minutes that are over."""
        return int((self.at - BELL) / MINUTE)

    def snapshot(self, age: float):
        if self.down:
            raise TimeoutError("slow")
        until, out = self.stuck or self.now, {}
        for i in self.prices.keys() - self.lost:
            x = self._rows(i, until)
            p = [q for _, q in x] or [nan]
            bar = SimpleNamespace(start=BELL + x[-1][0] * MINUTE) if x else None
            out[i] = SimpleNamespace(bar=bar, high=max(p), low=min(p))
        return SimpleNamespace(names=out)

    def get(self, path: str, params: dict, tries: int, longest: float) -> dict:
        name = path.split("/")[4]
        a, z = map(int, path.split("/")[-2:])
        self.bars.append(name)
        if name in self.dead:
            raise ConnectionError("down")
        zero = int(BELL.timestamp() * 1000)
        x = [{"t": zero + m * 60_000, "l": p, "c": p} for m, p in self._rows(name, self.now + 1)]  # and the running minute
        return {"results": [q for q in x if a <= q["t"] <= z]}

    def opened(self, tickers, session) -> dict[str, Opened]:
        self.asked += tickers
        return {t: self.opens[t] for t in tickers if t in self.opens}


@pytest.fixture
def tape(monkeypatch):
    t = Tape()
    monkeypatch.setattr(scan, "now", lambda: t.at)
    monkeypatch.setattr(feeds, "now", lambda: t.at)
    monkeypatch.setattr(scan.prices, "get", lambda *a: t.get(*a))
    monkeypatch.setattr(scan.early, "opened", lambda *a: t.opened(*a))
    return t


class ByHand(scan.Scanner):
    """Without its thread: it looks when it is told to."""

    def _start(self, picture):
        return SimpleNamespace(picture=scan.Look(), still=lambda: 0.0, is_alive=lambda: True)

    def look(self) -> DM.Seen:
        self._reader.picture = self._look(None, self._reader.picture)
        return self.seen


def scanner(tape: Tape, kind=ByHand, **norms) -> scan.Scanner:
    names = {i: norm(i) for i in tape.prices if i != "SPY"} | norms | {"SPY": SPY}
    return kind(SimpleNamespace(snapshot=tape.snapshot), names, SPY, DAY)


def flat(**prices) -> dict:
    return {i: {0: 100.0} | x for i, x in prices.items()}


def test_it_finds_the_few_and_reads_only_them(tape):
    tape.prices |= flat(A={20: 92.0}, B={20: 93.0}, C={20: 104.0}, D={20: 106.0})
    tape.opens = {i: Opened(100.0, 1, 1e3, True) for i in tape.prices}
    s = scanner(tape)
    tape.minute(31)
    seen = s.look()
    assert seen.until == 31 and set(seen.paths) == {"SPY", "A", "D"} == set(tape.bars) and not seen.blind
    assert DM.touch(norm("A"), seen.paths["A"]) == 20 and seen.opens.keys() == {"SPY", "A", "D"}


def test_it_waits_until_the_minute_is_out(tape):
    tape.prices |= flat(A={20: 92.0})
    tape.opens["A"] = Opened(100.0, 1, 1e3, True)
    s = scanner(tape)
    tape.minute(15, 59)
    assert s.look().until == 0 and s.fresh_at == tape.at  # nothing can have come yet, and nothing is wrong
    tape.minute(16, 3)
    assert s.look().until == 0
    tape.minute(16, 4)
    assert s.look().until == 16


def test_a_late_look_finds_the_same(tape):
    """Looking every minute, now and then, or for the first time in the afternoon."""
    tape.prices |= flat(A={20: 92.0, 25: 99.0}, B={21: 91.0, 22: 97.0}, C={22: 90.0}, D={40: 91.5, 41: 95.0},
                        E={50: 106.0, 61: 100.0}) | flat(**{i: {} for i in "PQRST"})  # fmt: skip
    tape.opens = {i: Opened(100.0, 1, 1e3, True) for i in tape.prices}
    text = {"E": tuple(Link(i, 1.0, ("text",)) for i in "PQRST")}
    names = {i: norm(i) for i in tape.prices} | {"SPY": SPY}
    news = News([], BELL - timedelta(hours=20), BELL + timedelta(hours=7))

    def run(minutes):
        s, out = scanner(tape), {}
        for m in minutes:
            tape.minute(m)
            for _ in range(2):  # what a rule misses is there after the next look
                s.look()
                got = [DM.falls(DAYS, news, names, s.seen, m), DM.risers(DAYS, news, names, SPY, text, (), s.seen, m)]
                s.ask(n for x in got for n in x.missing)
            assert not got[0].missing and not got[1].missing
            out |= {d.id: (d.t, d.inputs) for x in got for d in x.trades}
        return out

    every = run(range(10, 200))
    assert {k[9:]: v[0] for k, v in every.items()} == {"SH-02-D": 46, "LD-12-E": 55}
    assert every == run(range(10, 200, 7)) == run([199]) == run([330, 380])


def test_the_picture_reaches_as_far_as_the_snapshot(tape):
    s = scanner(tape)
    tape.minute(100)
    tape.stuck = 97  # Massive is behind, or the market is halted: our clock does not count
    assert s.look().until == 97
    tape.minute(101)
    n = len(tape.bars)
    assert s.look().until == 97 and len(tape.bars) == n
    assert s.fresh_at == BELL + 98 * MINUTE + scan.LATE and s.check(tape.at - timedelta(seconds=2)) == ""
    assert "market's picture not complete since 11:08:04" in s.check(tape.at)


def test_a_snapshot_that_fails_or_is_not_whole(tape):
    tape.prices |= flat(**{f"N{k}": {} for k in range(30)})
    s = scanner(tape)
    tape.minute(50)
    assert s.look().until == 50 and s.fresh_at == tape.at
    tape.minute(51)
    tape.down = True
    assert s.look().until == 50 and "TimeoutError" in s._reader.picture.failing and s.fresh_at == BELL + 51 * MINUTE + scan.LATE
    tape.down, tape.lost = False, {"N1", "N2"}
    assert s.look().until == 50 and "2 of 30 names" in s._reader.picture.failing
    tape.lost = set()
    assert s.look().until == 51 and s._reader.picture.failing == ""


def test_a_name_that_the_snapshot_lacks_is_read_by_itself(tape):
    tape.prices |= flat(**{f"N{k}": {} for k in range(30)}) | flat(A={20: 92.0})
    tape.opens["A"] = Opened(100.0, 1, 1e3, True)
    tape.lost = {"A"}
    s = scanner(tape)
    tape.minute(25)
    assert DM.touch(norm("A"), s.look().paths["A"]) == 20
    tape.lost = {"N1"}
    tape.minute(35)
    assert "N1" in s.look().paths  # it may have risen as well


def test_a_name_whose_bars_fail_is_blind_until_they_come(tape):
    tape.prices |= flat(A={20: 92.0})
    tape.dead, s = {"A"}, scanner(tape)
    tape.minute(25)
    assert s.look().blind == {"A"} and s.seen.until == 25
    tape.dead = set()
    tape.at += timedelta(seconds=2)
    seen = s.look()  # in the same minute, without a new snapshot
    assert not seen.blind and DM.touch(norm("A"), seen.paths["A"]) == 20 and "A" not in seen.opens
    tape.opens["A"] = Opened(100.0, 1, 1e3, True)
    assert s.look().opens["A"].price == 100.0


def test_a_name_that_fell_and_recovered_while_its_bars_failed(tape):
    """It had been read before without a touch: that must not pass for the answer."""
    tape.prices |= flat(A={20: 105.5, 33: 91.0, 34: 95.0})
    tape.opens["A"] = Opened(100.0, 1, 1e3, True)
    s = scanner(tape, A=norm("A", sigma=0.03))
    tape.minute(33)
    s._asked = {"A"}
    assert s.look().paths["A"].until == 33
    tape.minute(35)
    tape.dead = {"A"}
    assert s.look().blind == {"A"} and DM.touch(norm("A"), s.seen.paths["A"]) is None


def test_what_is_settled_is_not_asked_for_again(tape):
    tape.prices |= flat(A={20: 92.0}, D={20: 106.0}, E={20: 106.0})
    tape.opens = {i: Opened(100.0, 1, 1e3, True) for i in tape.prices} | {"E": Opened(104.0, 1, 1e3, True)}
    s = scanner(tape, F=norm("F"))
    tape.prices["F"] = {0: 100.0, 20: 105.5, 39: 111.0}  # with three volatilities it is enough at 39 only
    tape.opens["F"] = Opened(100.0, 1, 1e3, True)
    s._names["F"] = s._ours["F"] = norm("F", sigma=0.035)
    for m in range(31, 45):
        tape.minute(m)
        s.look()
    count = {i: tape.bars.count(i) for i in "ADEF"}
    assert count["A"] == count["D"] == count["E"] == 1 and s.seen.paths["F"].until == 40
    assert tape.asked.count("A") == 1


def test_an_opening_without_an_auction_is_asked_for_again(tape):
    tape.prices |= flat(A={20: 92.0})
    tape.opens["A"] = Opened(100.0, 1, 1e3, False)
    s = scanner(tape)
    tape.minute(25)
    assert not s.look().opens["A"].auction
    tape.opens["A"] = Opened(99.0, 26, 1e3, True)
    assert not s.look().opens["A"].auction
    tape.minute(26)
    assert s.look().opens["A"].auction


def test_nothing_is_asked_after_the_last_minute(tape):
    s = scanner(tape)
    tape.minute(331)
    assert s.look().until == 330
    tape.minute(380)
    n = len(tape.bars)
    assert s.look().until == 330 and len(tape.bars) == n and s.fresh_at == tape.at


def test_a_riser_needs_to_know_how_spy_went(tape):
    s = scanner(tape)
    tape.dead = {"SPY"}
    tape.minute(29)
    assert s.look().until == 29
    tape.minute(30)
    assert s.look().until == 29 and "SPY" in s._reader.picture.failing
    tape.dead = set()
    assert s.look().until == 30
    tape.dead = {"SPY"}
    tape.minute(31)
    assert s.look().until == 30 and "SPY" in s._reader.picture.failing  # its minutes until 30 are not enough now


def test_only_what_is_missing_is_asked_for(tape):
    tape.prices |= flat(P={}, Q={})
    tape.opens["P"] = Opened(100.0, 1, 1e3, True)
    s = scanner(tape)
    tape.minute(40)
    s.look()
    s.ask([Need("news", "Q"), Need("bars", "P"), Need("open", "P")])
    assert s.look().paths["P"].until == 40 and "P" in s.seen.opens and "Q" not in s.seen.paths
    n = len(tape.bars)
    tape.minute(41)
    s.look()
    assert "P" not in tape.bars[n:]  # once is enough


def test_the_thread(tape, monkeypatch):
    """It looks by itself, a slow answer holds up nobody, and after ``close`` it ends."""
    tape.prices |= flat(A={20: 92.0})
    tape.opens["A"] = Opened(100.0, 1, 1e3, True)
    tape.minute(25)
    monkeypatch.setattr(scan.Scanner, "every", (0.01, 0.01))
    s = scanner(tape, scan.Scanner)

    def until(f):
        end = time.monotonic() + 3
        while not f():
            assert time.monotonic() < end, "it did not happen"
            time.sleep(0.005)

    until(lambda: s.seen.until == 25 and "A" in s.seen.opens)
    go, was = threading.Event(), tape.snapshot
    s._market.snapshot = lambda age: go.wait(3) and was(age)
    tape.minute(26)
    time.sleep(0.05)
    began = time.monotonic()
    assert s.seen.until == 25 and s.check(tape.at) == "" and time.monotonic() - began < 0.1
    go.set()
    until(lambda: s.seen.until == 26)
    thread = s._reader
    s.close()
    thread.join(3)
    assert not thread.is_alive()


def test_a_new_thread_goes_on_from_the_picture(tape, monkeypatch):
    tape.minute(25)
    monkeypatch.setattr(scan.Scanner, "every", (0.01, 0.01))
    s = scanner(tape, scan.Scanner)
    s._reader.leave()
    s._reader.join(3)
    s._reader.picture = scan.Look(seen=DM.Seen(25))
    assert "a new one started" in s.check(tape.at) and s.seen.until == 25
    s.close()
