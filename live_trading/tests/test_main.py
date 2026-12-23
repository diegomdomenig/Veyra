"""The program around the loop: outages must not end it or keep it from starting."""

import sqlite3
import sys
import threading
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import veyra_live.__main__ as M  # noqa: E402
from test_engine import DAYS, NAMES, NORMS, SESSIONS, World, buy, held, ny  # noqa: E402
from veyra_live import edgar  # noqa: E402
from veyra_live.guard import Guard  # noqa: E402

D = DAYS[1]


@pytest.fixture
def w(monkeypatch, tmp_path):
    """``run`` with the engine tests' world: each pause of the loop moves the clock ``w.pace`` seconds."""
    w = World(monkeypatch, tmp_path)
    w.pace, w.offset, w.norms, w.starts = 20, lambda: 0.01, lambda s: NORMS, 0
    folder = tmp_path / "live"
    (folder / "paper").mkdir(parents=True)
    w.path = folder / "paper" / "journal.sqlite"
    w.journal = M.Journal(w.path)

    class Feed:
        warning = ""
        def poll(self): ...
        def close(self): ...
        events = staticmethod(w.events)
        fresh_at = property(lambda s: w.at)

    class Market(World):
        def __init__(self, names): ...
        def __getattribute__(self, k): return getattr(w, k)

    class Time:
        monotonic, time = staticmethod(time.monotonic), staticmethod(time.time)

        @staticmethod
        def sleep(s):
            if threading.current_thread() is threading.main_thread():
                w.at += timedelta(seconds=w.pace)
            else:
                time.sleep(0.05)

    monkeypatch.setattr(M, "LIVE", folder)
    monkeypatch.setattr(M, "PORT", 0)
    monkeypatch.setattr(M, "Alpaca", lambda: w.sim)
    monkeypatch.setattr(M, "now", lambda: w.at.astimezone(UTC))
    monkeypatch.setattr(M, "Filings", lambda since: Feed())
    monkeypatch.setattr(M, "Market", Market)
    monkeypatch.setattr(M, "awake", lambda on: None)
    monkeypatch.setattr(M, "alert", w.said.append)
    monkeypatch.setattr(M, "time", Time)
    monkeypatch.setattr(M.timing, "offset", lambda: w.offset())
    monkeypatch.setattr(M.norms, "load", lambda s: w.norms(s))
    monkeypatch.setattr(M.norms, "names_by_cik", lambda s: NAMES)
    monkeypatch.setattr(M.norms, "norms_path", lambda s: tmp_path / "norms")
    monkeypatch.setattr(M.guard, "Guard", lambda b: Guard(b, M.guard.LIMITS, fresh=0.0))
    return w


def fail(*a):
    raise RuntimeError("no answer")


def test_a_whole_session(w):
    w.buys.append(buy(ny(D, 8, 0)))
    w.at = ny(D, 9, 20)
    M.run(shadow=False)
    assert held(w) == {} and (w.path.parent / "reports" / f"{D}.md").exists()
    assert (w.path.parent / "heartbeat").exists()


@pytest.mark.parametrize("missing", ["norms", "clock"])
def test_a_start_without_norms_or_clock_still_closes_positions(w, missing):
    w.buys.append(buy(ny(D, 8, 0)))
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert set(held(w)) == {"AAA", "XLF"}
    if missing == "norms":
        w.norms = fail
    else:
        w.offset = fail
    w.buys.append(buy(ny(D, 14, 0), cik="0000000002", accn="b"))
    w.at = ny(D, 14, 5)
    M.run(shadow=False)
    assert held(w) == {}
    assert not [r for r in w.journal._all("select * from decisions where symbol='BBB' and status='traded'")]


def test_time_servers_that_stop_answering_do_not_end_the_program(w):
    n = []
    w.offset = lambda: 0.0 if not n and not n.append(1) else fail()
    w.at = ny(D, 9, 20)
    M.run(shadow=False)
    assert w.at > SESSIONS[D]


def test_a_round_that_breaks_does_not_end_the_program(w, monkeypatch):
    real, n = M.Engine.step, []

    def step(self, at):
        n.append(at)
        if len(n) % 3 == 0:
            raise sqlite3.OperationalError("database is locked")
        real(self, at)

    monkeypatch.setattr(M.Engine, "step", step)
    w.buys.append(buy(ny(D, 8, 0)))
    w.at = ny(D, 9, 20)
    M.run(shadow=False)
    assert held(w) == {}


def test_a_closed_day_ends_at_once(w):
    w.at = datetime(2021, 3, 6, 9, 0, tzinfo=UTC)  # a Saturday
    M.run(shadow=False)
    assert w.said == []


def test_the_filings_thread_starts_again(monkeypatch):
    made = []

    class Form4Feed:
        def __init__(self, since):
            made.append(1)
            if len(made) < 3:
                raise sqlite3.OperationalError("database is locked")

        def __enter__(self): return self
        def __exit__(self, *a): ...
        def poll(self): ...
        def events(self): return []
        def loose_ends(self): return ["x (pending: HTTP 404)"]
        def health(self): return edgar.Health(edgar.now(), None, 1, 0, 0, ())

    monkeypatch.setattr(M, "Form4Feed", Form4Feed)
    monkeypatch.setattr(M, "POLL", 0.01)
    f = M.Filings(datetime(2021, 3, 1, tzinfo=UTC))
    for _ in range(200):
        if f.fresh_at:
            break
        time.sleep(0.01)
    f.close()
    assert f.fresh_at and "x (pending" in f.warning


def test_the_watch_starts_it_again_until_it_ends_well(monkeypatch, tmp_path):
    codes, began = [1, -9, 0], []

    class Popen:
        def __init__(self, *a, **k):
            began.append(a[0])
            self.returncode = codes.pop(0)

        def poll(self): return self.returncode

    monkeypatch.setattr(M, "LIVE", tmp_path)
    monkeypatch.setattr(M, "awake", lambda on: None)
    monkeypatch.setattr(M, "now", lambda: datetime(2021, 3, 2, 20, 0, tzinfo=UTC))
    monkeypatch.setattr(M.subprocess, "Popen", Popen)
    monkeypatch.setattr(M.time, "sleep", lambda s: None)
    M.watch(shadow=True)
    assert len(began) == 3 and "--orders" not in began[0]


def test_the_watch_stops_a_program_that_hangs(monkeypatch, tmp_path):
    killed, at = [], [time.time()]

    class Popen:
        returncode = None
        def __init__(self, *a, **k): self.returncode = 0 if killed else None
        def poll(self): return self.returncode

        def kill(self):
            killed.append(1)
            self.returncode = -9

    class Time:
        time = staticmethod(lambda: at[0])
        @staticmethod
        def sleep(s): at[0] += s

    monkeypatch.setattr(M, "LIVE", tmp_path)
    monkeypatch.setattr(M, "awake", lambda on: None)
    monkeypatch.setattr(M, "now", lambda: datetime(2021, 3, 2, 20, 0, tzinfo=UTC))
    monkeypatch.setattr(M.subprocess, "Popen", Popen)
    monkeypatch.setattr(M, "time", Time)
    M.watch(shadow=False)
    assert killed == [1]


def test_exits_do_not_wait_long_for_a_price_source_that_is_down(monkeypatch):
    n = []

    def latest(symbols):
        n.append(1)
        raise ConnectionError("down")

    monkeypatch.setattr(M.prices, "latest", latest)
    m = M.Market(NORMS)
    for _ in range(5):
        with pytest.raises(ConnectionError):
            m.latest(["AAA"])
    assert len(n) == 1
