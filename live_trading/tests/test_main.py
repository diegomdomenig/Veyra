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
    monkeypatch.setattr(M, "Filings", lambda since, sessions: Feed())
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
        def __init__(self, since, sessions):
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
    f = M.Filings(datetime(2021, 3, 1, tzinfo=UTC), [])
    for _ in range(200):
        if f.fresh_at:
            break
        time.sleep(0.01)
    f.close()
    assert f.fresh_at and "x (pending" in f.warning


@pytest.fixture
def d(monkeypatch, tmp_path):
    """``watch`` with a clock of its own. ``d.codes``: how each run ends (None: it hangs); ``d.took``: the
    seconds that building the norms takes, None: for ever."""

    class Day:
        at, codes, took, there, said, runs, built, killed = 0.0, [0], [60], False, [], [], [], []

    class Popen:
        def __init__(self, cmd, **k):
            self.norms = "veyra_live.norms" in cmd
            if not self.norms:
                d.runs.append((d.at, cmd))
                self.returncode = d.codes.pop(0)

        def wait(self, timeout):
            d.built.append(d.at)
            took = d.took.pop(0)
            d.at += min(took, timeout)
            if took > timeout:
                raise M.subprocess.TimeoutExpired("norms", timeout)
            d.there, self.returncode = True, 0
            return 0

        def poll(self): return self.returncode

        def kill(self):
            d.killed += [] if self.norms else [1]
            self.returncode = -9

    class Time:
        monotonic, time = staticmethod(lambda: d.at), staticmethod(lambda: d.at)
        @staticmethod
        def sleep(s): d.at += s

    class Thread:
        """Runs in the waiting time of who joins it; what takes longer goes on beside."""
        def __init__(self, target, args, **k): self.f = lambda: target(*args)
        def start(self): ...

        def join(self, most):
            a = d.at
            self.f()
            d.at = min(d.at, a + most)

    d = Day()
    d.said, d.runs, d.built, d.killed = [], [], [], []
    monkeypatch.setattr(M, "LIVE", tmp_path)
    monkeypatch.setattr(M, "awake", lambda on: None)
    monkeypatch.setattr(M, "alert", d.said.append)
    monkeypatch.setattr(M, "now", lambda: (ny(D, 0, 0) + timedelta(seconds=d.at)).astimezone(UTC))
    monkeypatch.setattr(M, "frozen", lambda out: tmp_path)
    monkeypatch.setattr(M.norms, "norms_path", lambda s: tmp_path / "there" if not d.there else tmp_path)
    monkeypatch.setattr(M.subprocess, "Popen", Popen)
    monkeypatch.setattr(M.threading, "Thread", Thread)
    monkeypatch.setattr(M, "time", Time)
    return d


def hour(h, m=0):
    return h * 3600 + m * 60


def test_the_watch_starts_it_again_until_it_ends_well(d):
    d.at, d.codes = hour(8), [1, -9, 0]
    M.watch(shadow=True)
    assert len(d.runs) == 3 and "--orders" not in d.runs[0][1] and len(d.built) == 1


def test_the_watch_stops_a_program_that_hangs(d):
    d.at, d.codes = hour(8), [None, 0]
    M.watch(shadow=False)
    assert d.killed == [1] and "--orders" in d.runs[1][1]


def test_norms_that_take_for_ever_do_not_hold_the_session_back(d):
    d.at, d.took = hour(8, 45), [9999] * 3
    M.watch(shadow=False)
    assert d.runs[0][0] <= hour(9, 6) and any("no new norms" in x for x in d.said)


def test_a_late_start_without_norms_builds_them_beside_the_session(d):
    d.at = hour(9, 20)
    M.watch(shadow=False)
    assert d.built and d.runs[0][0] == hour(9, 20)


def test_a_late_start_with_norms_builds_nothing(d):
    d.at, d.there = hour(9, 20), True
    M.watch(shadow=False)
    assert not d.built


def test_the_watch_stays_when_the_program_runs_already(d):
    d.at, d.codes = hour(8), [M.TWICE, M.TWICE, 0]
    M.watch(shadow=False)
    assert len(d.runs) == 3 and len([x for x in d.said if "already" in x]) == 1


def test_a_copy_that_does_not_load_is_not_run(monkeypatch, tmp_path):
    good, said = [], []
    monkeypatch.setattr(M, "LIVE", tmp_path)
    monkeypatch.setattr(M, "alert", said.append)
    monkeypatch.setattr(M.subprocess, "run", lambda c, cwd, **k: type("", (), {"returncode": cwd.name not in good}))
    monkeypatch.setattr(M, "now", lambda: ny(D, 8, 0))
    good.append(f"{D:%Y%m%d}-080000")
    first = M.frozen(None)
    assert (first / "veyra_live" / "engine.py").exists() and not said
    monkeypatch.setattr(M, "now", lambda: ny(D, 9, 0))
    assert M.frozen(None) == first and said


def test_a_start_after_the_close_still_settles_the_day(w):
    """It stopped at 15:59: the fills of the closing auction are not in the journal yet."""
    w.buys.append(buy(ny(D, 8, 0)))
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    w.run(ny(D, 15, 39), ny(D, 15, 59))
    assert w.journal.book()
    w.at = ny(D, 18, 0)
    M.run(shadow=False)
    assert M.Journal(w.path).book() == {} and (w.path.parent / "reports" / f"{D}.md").exists()


def test_a_report_that_fails_is_not_a_failed_day(w, monkeypatch):
    monkeypatch.setattr(M, "page", fail)
    w.at = ny(D, 15, 0)
    M.run(shadow=False)
    assert any("report" in x for x in w.said)


def test_news_that_must_not_be_trusted_go_stale(monkeypatch):
    trouble = ["no article since 06:35"]

    class Feed:
        def __init__(self, *a): ...
        def __enter__(self): return self
        def __exit__(self, *a): ...
        def poll(self): ...
        def events(self, back): return []
        def revised(self): return set()
        def health(self):
            return type("", (), {"problem": lambda s: trouble[0], "delay": 1.0, "last_poll": edgar.now()})()

    monkeypatch.setattr(M, "NewsFeed", Feed)
    monkeypatch.setattr(M, "POLL_NEWS", 0.01)
    s = M.Stories(edgar.now(), edgar.now(), {}, {}, [])
    time.sleep(0.2)
    assert s.fresh_at is None and "no article" in s.warning
    trouble[0] = None
    time.sleep(0.2)
    s.close()
    assert s.fresh_at


def test_the_status_does_not_need_time_servers(w, capsys, monkeypatch):
    w.offset = fail
    M.status()
    assert "broker:" in capsys.readouterr().out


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
