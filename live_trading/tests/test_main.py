"""The session's program: outages must not end it or keep it from starting."""

import sqlite3
import sys
import threading
import time
import types
from datetime import UTC, date, datetime, timedelta

import pytest
import veyra_live
from veyra_live import __main__ as M
from veyra_live import alerts, backup, hands, report, sessions, supervise, weights
from veyra_live import run as R
from veyra_live.broker import Account, BrokerError
from veyra_live.model import Exit
from veyra_live.outbox import Outbox
from world import DAYS, NORMS, SESSIONS, World, ny, trade

D = DAYS[1]
LATER = (Exit("X", 1.0, 0, 270),)  # leaves at 14:00


class Rules:
    """What the strategy gives the session's program, with the world's trades."""

    warning, closed, remarks = "", 0, ("no links",)

    def __init__(self, w):
        self.w = w

    def __getattr__(self, k):
        return getattr(self.w, k)

    def check(self, at):
        return self.warning

    def close(self):
        self.closed += 1


@pytest.fixture
def w(monkeypatch, tmp_path):
    """``run`` with the engine tests' world: each pause of the loop moves the clock, faster at noon."""
    w = World(monkeypatch, tmp_path)
    live = tmp_path / "live"
    w.path = live / "paper" / "journal.sqlite"
    w.path.parent.mkdir(parents=True)
    w.journal.db.close()
    w.journal = hands.Journal(w.path)
    w.offset, w.norms, w.fresh, w.rules, w.told = lambda: 0.01, lambda s: NORMS, True, [], []

    class Time:
        monotonic, time = staticmethod(time.monotonic), staticmethod(time.time)

        @staticmethod
        def sleep(s):
            if threading.current_thread() is threading.main_thread():
                w.at += timedelta(seconds=120 if ny(D, 9, 50) < w.at < ny(D, 15, 30) else 20)
            else:
                time.sleep(0.05)

    class Engine(R.Engine):
        def __init__(self, b, *a, **k):
            super().__init__(b, *a, outbox=Outbox(b, threads=0), **k)
            w.e = self

        def step(self, at):
            super().step(at)
            self.out.pump()

    def start(names, by_cik, session, days, market, weight, early):
        w.rules.append(Rules(w))
        return w.rules[-1]

    fake = types.ModuleType("veyra_live.strategy")
    fake.start = start
    monkeypatch.setitem(sys.modules, "veyra_live.strategy", fake)
    monkeypatch.setattr(veyra_live, "strategy", fake, raising=False)
    for m in (supervise, hands, backup):
        monkeypatch.setattr(m, "LIVE", live)
    monkeypatch.setattr(weights, "PATH", live / "weights.json")
    monkeypatch.setattr(weights.load, "__defaults__", ((), None))  # the world's trades have names of their own
    monkeypatch.setattr(R, "PORT", 0)
    monkeypatch.setattr(R, "KILL", tmp_path / "KILL")
    monkeypatch.setattr(R, "Alpaca", lambda *a: w.sim)
    monkeypatch.setattr(hands, "Alpaca", lambda: w.sim)
    monkeypatch.setattr(R, "Engine", Engine)
    monkeypatch.setattr(R, "Market", lambda names: w)
    for m in (R, backup):
        monkeypatch.setattr(m, "now", lambda: w.at.astimezone(UTC))
    monkeypatch.setattr(R, "awake", lambda on: None)
    monkeypatch.setattr(R, "alert", lambda text, critical=None: w.said.append(text))
    monkeypatch.setattr(R, "tell", lambda text, critical=False: w.told.append(text))
    monkeypatch.setattr(R, "time", Time)
    monkeypatch.setattr(R.timing, "offset", lambda: w.offset())
    monkeypatch.setattr(R.norms, "load", lambda s: w.norms(s))
    monkeypatch.setattr(R.norms, "names_by_cik", lambda s: {})
    monkeypatch.setattr(R.norms, "fresh", lambda s: w.fresh)
    monkeypatch.setattr(R.norms, "built", lambda s: None)
    monkeypatch.setattr(R.norms, "notes", lambda s: {})
    weights.PATH.write_text(
        '{"plan": "x", "quarters": ["2021-01-01"], "weights": {"X": [1.0]}, "next": ""}', encoding="utf8")
    return w


def fail(*a):
    raise RuntimeError("no answer")


def test_a_whole_session(w):
    w.trades = [trade()]
    w.at = ny(D, 9, 5)
    assert R.run(shadow=False) == 0
    assert w.held == {} and (w.path.parent / "reports" / f"{D}.md").exists() and w.said == []
    assert (w.path.parent / "heartbeat").exists() and w.rules[0].closed == 1
    assert len(backup.copies(w.path)) == 2  # before and after
    ready, done = w.told
    assert "ready" in ready and "norms built this morning" in ready and "Nothing left over" in done and "no links" in ready


@pytest.mark.parametrize("broken", [(), ("start",), ("stop",), ("check",), ("start", "check", "stop")])
def test_the_texts_of_the_news_are_kept_all_day_or_not_and_the_day_goes_on(w, monkeypatch, broken):
    from veyra_live import newstext

    calls = []
    for k in ("start", "check", "stop"):
        monkeypatch.setattr(newstext, k, lambda k=k: calls.append((k, len(w.rules), len(w.told))) or (k in broken and fail()))
    w.trades = [trade()]
    w.at = ny(D, 9, 5)
    assert R.run(shadow=False) == 0
    assert w.held == {} and len(w.told) == 2
    looks = [c for c in calls if c[0] == "check"]
    assert [c for c in calls if c not in looks] == [("start", 0, 0), ("stop", 1, 2)]  # before the feeds begin; and when all else is done
    assert len(looks) > 20 if not broken or broken == ("stop",) else len(looks) == ("start" not in broken)
    assert len(w.said) == bool(broken) and all("Trades are not affected" in x for x in w.said)


@pytest.mark.parametrize("cmd", ["start", "watch", "prepare", "run"])
def test_a_command_that_crashes_says_so(monkeypatch, cmd):
    said = []
    monkeypatch.setattr(alerts, "start", lambda t: None)
    monkeypatch.setattr(alerts, "alert", lambda text, critical=None: said.append((text, critical)))
    monkeypatch.setattr(R if cmd == "run" else supervise, cmd, lambda *a: 1 / 0)
    monkeypatch.setattr(sys, "argv", ["x", cmd])
    with pytest.raises(ZeroDivisionError):
        M.main()
    assert said == [(f"the program stops ({cmd}): ZeroDivisionError: division by zero", True)]


def test_a_report_that_fails_does_not_hide_what_is_still_held(w, monkeypatch):
    w.trades = [trade(exits=LATER)]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.held
    monkeypatch.setattr(R.Engine, "trade", lambda self, at: None)  # nothing leaves
    monkeypatch.setattr(report, "write", fail)
    w.at = ny(D, 15, 0)
    R.run(shadow=False)
    assert any("STILL HELD" in x for x in w.said) and any("report could not" in x for x in w.said)


def test_the_last_message_names_what_the_broker_holds_and_we_do_not(w):
    w.sim.held["BBB"] = -500
    w.at = ny(D, 9, 5)
    R.run(shadow=False)
    (x,) = [x for x in w.said if "done" in x]
    assert "positions differ in BBB" in x and not any("Nothing left over" in x for x in w.told)


def test_the_message_at_ten_past_nine_comes_whatever_is_wrong_with_its_remarks(w, monkeypatch):
    monkeypatch.setattr(R.report, "changes", fail)
    w.at = ny(D, 9, 5)
    R.run(shadow=False)
    assert "ready" in w.told[0] and "no links" in w.told[0] and "cannot be said" in w.told[0]


@pytest.mark.parametrize("part", ["check", "newer"])
def test_a_part_of_the_round_that_always_fails_keeps_nothing_in(w, monkeypatch, part):
    w.trades = [trade(exits=LATER)]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert w.held
    monkeypatch.setattr(Rules if part == "check" else R.Session, part, fail)
    w.at = ny(D, 13, 50)
    R.run(shadow=False)
    assert not w.held and any("failed: RuntimeError" in x for x in w.said)


def test_the_shadow_mode_never_touches_the_account(w, monkeypatch):
    class Real:
        """Answers questions, and counts what would change the account."""

        changed = []

        def __getattr__(self, k):
            if k in ("submit", "cancel", "cancel_all", "close_all", "suspend"):
                return lambda *a: self.changed.append(k)
            return getattr(w.sim, k)

    monkeypatch.setattr(R, "Alpaca", lambda *a: Real())
    monkeypatch.setattr(w, "price", w.px.__getitem__, raising=False)
    w.trades = [trade(exits=(Exit("X", 1.0, 1),))]
    for d, held in ((D, 50), (DAYS[2], None)):  # the second day begins with what stands in the shadow journal
        w.at = ny(d, 9, 5)
        assert R.run(shadow=True) == 0
        j = hands.journal(True)
        assert j.book().get("AAA") == held
        j.db.close()
    assert not Real.changed and not w.journal.orders(D) and not w.sim.all


def test_the_practice_of_a_day_that_closes_early(w, monkeypatch):
    """In the shadow mode the openings are decided and simulated; with orders nothing is opened."""
    monkeypatch.setitem(SESSIONS, D, ny(D, 13, 0))
    monkeypatch.setattr(w, "price", w.px.__getitem__, raising=False)
    w.trades = [trade()]
    for shadow in (True, False):
        w.at = ny(D, 9, 5)
        w.told.clear()
        assert R.run(shadow) == 0
        assert "closes at 13:00" in w.told[0] and ("practice" in w.told[0]) is shadow and "Nothing left over" in w.told[1]
        j = hands.journal(shadow)
        assert [r["status"] for r in j._all("select status from decisions")] == (["traded"] if shadow else [])
        assert not j.book() and not j.lots()
        j.db.close()


def test_the_ready_message_says_what_is_missing(w, monkeypatch):
    w.at = ny(D, 9, 5)
    w.fresh = False
    monkeypatch.setattr(Rules, "warning", "the news are old")
    monkeypatch.setattr(w.sim, "account", lambda: Account(1.0, 1.0, 1.0, True))
    monkeypatch.setattr(R.norms, "notes", lambda s: {"unusable": {"AAA": "no bar"}} if s == D else {"unusable": {"BBB": "no bar"}})
    R.run(shadow=False)
    (x,) = [t for t in w.said if "NOT READY" in t]
    assert all(s in x for s in ("the news are old", "blocked", "ON AN EARLIER DAY", "AAA (no bar)", "tradable again"))
    assert w.at > SESSIONS[D] and "the news are old" in w.said


@pytest.mark.parametrize("missing", ["norms", "clock", "strategy"])
def test_a_start_without_something_still_closes_positions(w, missing, monkeypatch):
    w.trades = [trade(exits=LATER)]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    assert set(w.held) == {"AAA", "XLF"}
    if missing == "norms":
        w.norms = fail
    elif missing == "clock":
        w.offset = fail
    else:
        monkeypatch.setattr(veyra_live.strategy, "start", fail)
    w.trades.append(trade("BBB", entry="market", t=275))
    w.at = ny(D, 13, 50)
    R.run(shadow=False)
    assert w.held == {} and any("no new trades" in x or "clock" in x for x in w.said)
    assert not w.journal._all("select * from decisions where symbol='BBB' and status='traded'")


def test_time_servers_that_stop_answering_do_not_end_the_program(w):
    n = []
    w.offset = lambda: 0.0 if not n and not n.append(1) else fail()
    w.at = ny(D, 9, 20)
    R.run(shadow=False)
    assert w.at > SESSIONS[D]


def test_a_round_that_breaks_does_not_end_the_program(w, monkeypatch):
    real, n = R.Engine.step, []

    def step(self, at):
        n.append(at)
        if len(n) % 3 == 0:
            raise sqlite3.OperationalError("database is locked")
        real(self, at)

    monkeypatch.setattr(R.Engine, "step", step)
    w.trades = [trade()]
    w.at = ny(D, 9, 20)
    R.run(shadow=False)
    assert w.held == {}


def test_a_closed_day_ends_at_once(w):
    w.at = datetime(2021, 3, 6, 9, 0, tzinfo=UTC)  # a Saturday
    assert R.run(shadow=False) == 0 and w.said == [] and not w.rules


def test_a_second_one_does_not_start(w, monkeypatch):
    lock = supervise.hold(0)
    monkeypatch.setattr(R, "PORT", lock.getsockname()[1])
    assert R.run(shadow=False) == sessions.TWICE
    lock.close()


def test_a_start_after_the_close_still_settles_the_day(w):
    """It stopped at 15:59: the fills of the closing auction are not in the journal yet."""
    w.auction()
    w.trades = [trade()]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    w.run(ny(D, 15, 39), ny(D, 15, 59))
    assert w.journal.book()
    w.at = ny(D, 18, 0)
    R.run(shadow=False)
    assert hands.Journal(w.path).book() == {} and (w.path.parent / "reports" / f"{D}.md").exists()


def test_a_report_that_fails_is_not_a_failed_day(w, monkeypatch):
    monkeypatch.setattr(R, "page", fail)
    w.at = ny(D, 15, 0)
    assert R.run(shadow=False) == 0
    assert any("report" in x for x in w.said) and len(backup.copies(w.path)) == 2


def test_fresh_norms_replace_last_evenings_before_the_opening_only(w, monkeypatch):
    w.trades, w.fresh = [trade()], False
    monkeypatch.setattr(R.norms, "fresh", lambda s: w.at >= ny(D, 9, 15))
    w.at = ny(D, 9, 5)
    R.run(shadow=False)
    assert len(w.rules) == 2 and [r.closed for r in w.rules] == [1, 1] and w.held == {}


def test_norms_that_come_late_are_not_swapped_in(w, monkeypatch):
    monkeypatch.setattr(R.norms, "fresh", lambda s: w.at >= ny(D, 9, 26))
    w.at = ny(D, 9, 5)
    R.run(shadow=False)
    assert len(w.rules) == 1


def test_a_session_without_norms_takes_them_whenever_they_come(w, monkeypatch):
    monkeypatch.setattr(R.norms, "built", lambda s: w.at if w.at >= ny(D, 10, 0) else None)
    w.norms = lambda s: NORMS if w.at >= ny(D, 10, 0) else fail()
    w.trades = [trade(entry="market", t=90)]
    w.at = ny(D, 9, 20)
    R.run(shadow=False)
    assert len(w.rules) == 1 and w.journal._all("select * from decisions where status='traded'")


# ---- the calendar

XMAS = date(2026, 12, 28)


def _ask(w, theirs):
    w.at = ny(XMAS, 9, 5)
    w.sim.sessions = theirs
    return R.Session(False, XMAS)


def test_an_empty_or_failing_calendar_does_not_end_the_day(w):
    def down(a, b):
        raise BrokerError("HTTP 500")

    for theirs in (lambda a, b: {}, down):
        s = _ask(w, theirs)
        assert s.cal[XMAS] == ny(XMAS, 16, 0) and not s.doubt and any("ours is used" in x for x in w.said)


def test_a_day_only_the_broker_calls_closed_opens_nothing(w):
    s = _ask(w, lambda a, b: {d: c for d, c in sessions.ours(a, b).items() if d != XMAS})
    assert XMAS in s.cal and s.doubt and any(f"{XMAS}" in x for x in w.said)


def test_a_close_moved_forward_during_the_day(w, monkeypatch):
    made = []

    class Hours:
        problem = ""

        def __init__(self, ask, close):
            made.append(self)

        close = property(lambda s: ny(D, 13, 0) if w.at >= ny(D, 11, 0) else ny(D, 16, 0))

        def stop(self): ...

    monkeypatch.setattr(R.sessions, "Hours", Hours)
    monkeypatch.setitem(SESSIONS, D, SESSIONS[D])
    w.trades = [trade()]
    w.at = ny(D, 9, 20)
    R.run(shadow=False)
    assert w.held == {} and w.at < ny(D, 13, 25) and any("closes at 13:00" in x for x in w.said)
    out = [o for o in w.journal.orders(D) if o["symbol"] == "AAA" and o["side"] < 0]
    assert [o["kind"] for o in out] == ["market"] and out[0]["status"] == "filled"


# ---- the journal and the disk


def test_a_damaged_journal_is_replaced_before_the_day_begins(w):
    w.trades = [trade(exits=(Exit("X", 1.0, 1),))]
    w.engine(D)
    w.run(ny(D, 9, 20), ny(D, 9, 40))
    book = w.journal.book()
    backup.save(w.path)
    w.journal.db.close()
    w.path.write_bytes(b"\0" * 5000)
    w.at = ny(D, 10, 0)
    R.run(shadow=False)
    assert book and hands.Journal(w.path).book() == book and any("damaged" in x for x in w.said)


def test_a_full_disk_stops_neither_the_copy_nor_the_sign_of_life(w, monkeypatch):
    def full(*a, **k):
        raise OSError(28, "No space left on device")

    monkeypatch.setattr(R.backup, "save", full)
    monkeypatch.setattr(R.logging, "FileHandler", full)
    monkeypatch.setattr(R.Path, "touch", full)
    w.trades = [trade()]
    w.at = ny(D, 9, 20)
    assert R.run(shadow=False) == 0
    assert w.held == {} and any("no log" in x for x in w.said) and any("could not be copied" in x for x in w.said)


def test_every_request_of_the_loop_is_a_sign_of_life(monkeypatch):
    n = []
    monkeypatch.setattr(R.httpx.HTTPTransport, "handle_request", lambda s, r: "answer")
    t = R.Living(lambda: n.append(1))
    assert t.handle_request(None) == "answer" and len(n) == 1
    x = threading.Thread(target=t.handle_request, args=(None,))  # an order that is sent beside a loop that hangs
    x.start()
    x.join()
    assert len(n) == 1


# ---- by hand


def test_the_status_does_not_need_time_servers(w, capsys):
    w.offset = fail
    hands.status()
    assert "broker:" in capsys.readouterr().out


def test_the_page_knows_what_was_filled(w):
    w.trades = [trade(), trade("BBB", name="U"), trade("CCC", name="V")]
    w.sim.known.pop("BBB")
    w.day()
    x = report.text(w.journal, D, {}, None)
    lines = [y for y in x.splitlines() if y.startswith("| 09:") and "traded |" in y or "skipped |" in y]
    assert len(lines) == 3 and not any("nothing filled" in y for y in lines)
    w.journal.db.execute("update orders set filled=0 where symbol='AAA'")
    assert "nothing filled" in report.text(w.journal, D, {}, None)


def test_the_result_of_a_day_that_ends_flat():
    def fill(symbol, side, filled, price): return {"symbol": symbol, "side": side, "filled": filled, "price": price}
    flat = [fill("A", -1, 10, 20.0), fill("A", 1, 10, 19.0), fill("B", 1, 0, None)]
    assert report._result(flat) == 10.0
    assert report._result([*flat, fill("B", 1, 5, 3.0)]) is None  # something is kept overnight
    assert report._result([fill("B", 1, 0, None)]) is None


def test_the_commands(monkeypatch):
    done, phone = [], []
    monkeypatch.setattr(alerts, "start", phone.append)
    monkeypatch.setattr(supervise, "start", lambda shadow: done.append(("start", shadow)) or 0)
    monkeypatch.setattr(R, "run", lambda shadow: done.append(("run", shadow)) or 3)
    monkeypatch.setattr(hands, "status", lambda: done.append("status"))
    for args, code in ((["start", "--orders"], 0), (["run"], 3), (["status"], None)):
        monkeypatch.setattr(sys, "argv", ["x", *args])
        with pytest.raises(SystemExit) as e:
            M.main()
        assert e.value.code == code
    assert done == [("start", False), ("run", True), "status"] and len(phone) == 2
    monkeypatch.setattr(sys, "argv", ["x", "watch", "--news"])
    with pytest.raises(SystemExit):
        M.main()


def test_the_supervisor_loads_without_the_engine():
    import subprocess

    code = ("import sys\nfor m in ('engine', 'market', 'news', 'edgar', 'polars'): sys.modules['veyra_live.' + m] = None\n"
            "sys.modules['polars'] = None\nimport veyra_live.__main__")  # fmt: skip
    subprocess.run([sys.executable, "-c", code], check=True, cwd=supervise.Path(supervise.__file__).parents[1])


def test_changes_of_the_norms():
    a = {"unusable": {"AAA": "no bar", "BBB": "unclear split today"}, "unclear_splits_today": ["BBB"],
         "spinoff_list": "not available (X): a spinoff today is not seen", "etfs_missing": ["XOP"]}  # fmt: skip
    x = "\n".join(report.changes(a, {"unusable": {"AAA": "no bar", "CCC": "no bar"}}))
    assert "BBB (unclear" in x and "AAA" not in x and "CCC" in x and "XOP" in x and "list of spinoffs" in x
    assert report.changes({"unusable": {"AAA": "no bar"}}, {"unusable": {"AAA": "no bar"}}) == []


def test_old_frozen_research_is_named():
    n = {"built_at": "2026-12-28T12:00:00+00:00", "research": "C:/x/data/live/research/20260701-120000"}
    assert "frozen 180 days ago" in report.norms_line(n, 5, True, XMAS)
    assert "not frozen" in report.norms_line({"research": "C:/x"}, 5, True, XMAS)


