"""What keeps the session alive: the start, the watch, the build of the norms and the evening before."""

import os
import sys
import time
from datetime import UTC, date, timedelta
from types import SimpleNamespace

import pytest
from veyra_live import backup, borrow_list, sessions
from veyra_live import supervise as S
from world import ny

D = date(2026, 12, 28)  # a Monday
SAT = date(2026, 12, 26)


def hour(h, m=0):
    return h * 3600 + m * 60


@pytest.fixture
def d(monkeypatch, tmp_path):
    """A clock of its own. ``d.codes``: how each run ends (None: it hangs); ``d.builds``: seconds and exit code of each
    build, the last one for ever. ``d.evening``: last evening's norms are there."""

    class Day:
        at, session = 0.0, D

        def norms(self, morning):
            p = tmp_path / "norms" / f"{self.session}.parquet"
            p.parent.mkdir(exist_ok=True)
            p.write_text("x")
            t = ny(self.session, 7, 0) if morning else ny(self.session - timedelta(days=1), 20, 40)
            os.utime(p, (t.timestamp(), t.timestamp()))

    d = Day()
    d.extras, d.extra_code, d.next = [], 0, None
    d.texts, d.texts_code, d.critical = [], 0, []
    d.codes, d.builds, d.said, d.loud, d.runs, d.built, d.killed, d.versions = [0], [(60, 0)], [], [], [], [], [], []

    class Popen:
        def __init__(self, cmd, env, **k):
            self.norms, self.returncode = "veyra_live.norms" in cmd, None
            self.extra = next((x for x in S.EXTRAS if x[1] in cmd), None)
            self.texts = "veyra_live.newstext" in cmd
            if self.texts:
                d.texts.append(d.at)
                if isinstance(d.texts_code, Exception):
                    raise d.texts_code
            elif self.extra:
                d.extras.append((d.at, self.extra[0]))
            elif self.norms:
                d.versions.append(env.get("PYTHONPATH"))
            else:
                d.runs.append((d.at, cmd))
                self.returncode = d.codes.pop(0)

        def wait(self, timeout):
            if self.texts:
                if d.texts_code is None:
                    raise S.subprocess.TimeoutExpired("texts", timeout)
                return d.texts_code
            if self.extra:
                d.at += 300
                self.returncode = d.extra_code
                if not d.extra_code:
                    (p := tmp_path / self.extra[2].format(d.next or d.session)).parent.mkdir(parents=True, exist_ok=True)
                    p.write_text("x")
                return self.returncode
            if not self.norms:
                return self.returncode
            d.built.append(d.at)
            took, code = d.builds.pop(0) if len(d.builds) > 1 else d.builds[0]
            d.at += min(took, timeout)
            if took > timeout:
                raise S.subprocess.TimeoutExpired("norms", timeout)
            self.returncode = code
            if code == 0:
                d.norms(morning=True)
            return code

        def poll(self):
            return self.returncode

        def kill(self):
            d.killed.append("norms" if self.norms else d.at)
            self.returncode = -9

    class Time:
        monotonic, time = staticmethod(lambda: d.at), staticmethod(lambda: ny(d.session, 0, 0).timestamp() + d.at)

        @staticmethod
        def sleep(s):
            d.at += s

    class Thread:
        """Runs in the waiting time of who joins it; what takes longer goes on beside."""

        def __init__(self, target, args, **k):
            self.f = lambda: target(*args)

        def start(self): ...

        def join(self, most):
            a = d.at
            self.f()
            d.ended, d.at = d.at, min(d.at, a + most)

    def alert(text, critical=None):
        d.said.append(text)
        d.critical.append(critical)
        d.loud += [text] if critical else []

    for m in (S, backup):
        monkeypatch.setattr(m, "LIVE", tmp_path)
        monkeypatch.setattr(m, "now", lambda: (ny(d.session, 0, 0) + timedelta(seconds=d.at)).astimezone(UTC))
    monkeypatch.setattr(S, "awake", lambda on: None)
    monkeypatch.setattr(borrow_list, "keep", lambda day: lists.append(day))
    lists = Day.lists = []
    monkeypatch.setattr(S, "alert", alert)
    monkeypatch.setattr(S, "WATCH", 0)
    monkeypatch.setattr(S, "frozen", lambda out: tmp_path)
    monkeypatch.setattr(S.freeze, "usable", lambda cwd: (tmp_path / "research", ""))
    monkeypatch.setattr(S.subprocess, "Popen", Popen)
    monkeypatch.setattr(S.threading, "Thread", Thread)
    monkeypatch.setattr(S, "time", Time)
    monkeypatch.setattr(S.Path, "touch", lambda p: p.write_text("") or os.utime(p, (Time.time(),) * 2))
    return d


# ---- the watch


def test_the_watch_starts_it_again_until_it_ends_well(d, tmp_path):
    d.at, d.codes = hour(8), [1, -9, 0]
    assert S.watch(shadow=True) == 0
    assert len(d.runs) == 3 and "--orders" not in d.runs[0][1] and len(d.built) == 1 and len(d.loud) == 2
    assert S.is_over(tmp_path / "shadow", D) and not S.is_over(tmp_path / "shadow", SAT)


@pytest.mark.parametrize("at, most", [((12, 0), 200), ((9, 24), 125), ((15, 40), 125)])
def test_the_watch_stops_a_program_that_hangs(d, at, most):
    d.at, d.codes = hour(*at), [None, 0]
    d.norms(morning=True)
    S.watch(shadow=False)
    (t,) = d.killed
    assert t - hour(*at) <= most and "--orders" in d.runs[1][1]


def test_less_patience_around_the_auctions(d):
    c = S.clock
    assert [S.patience(x) for x in (c(9, 23), c(9, 24), c(9, 31, 59), c(9, 32), c(15, 39), c(15, 59), c(16))] == [120, 45, 45, 120, 45, 45, 120]


def test_a_program_that_never_ends_well_is_given_up_at_the_end_of_the_day(d):
    d.at, d.codes = hour(19, 58), [1] * 500
    assert S.watch(shadow=False) == 1 and d.at < hour(20, 3) and "failed to the last" in d.loud[-1]


def test_a_program_that_windows_does_not_start_is_tried_again(d, monkeypatch):
    real, n = S.subprocess.Popen, []

    def popen(cmd, **k):
        if "run" in cmd and not n:
            n.append(1)
            raise OSError(1455, "The paging file is too small")
        return real(cmd, **k)

    monkeypatch.setattr(S.subprocess, "Popen", popen)
    d.at = hour(10)
    d.norms(morning=True)
    assert S.watch(shadow=False) == 0 and "OSError" in d.loud[0] and len(d.runs) == 1


def test_a_program_that_gives_signs_is_left_alone(d, tmp_path, monkeypatch):
    beat, n = tmp_path / "heartbeat", []

    class P:
        returncode = 0

        def poll(self):
            n.append(1)
            beat.touch()
            return 0 if len(n) > 500 else None

    d.at = hour(9, 20)
    assert S._follow(P(), beat) == 0 and not d.said


def test_a_pc_that_slept_does_not_look_like_a_program_that_hangs(d, tmp_path):
    n = []

    class P:
        returncode = 0

        def poll(self):
            n.append(1)
            if len(n) == 3:
                d.at += 3600
            return 0 if len(n) > 10 else None

    d.at = hour(12)
    assert S._follow(P(), tmp_path / "none") == 0 and not d.said


def test_the_watch_stays_when_the_program_runs_already(d):
    d.at, d.codes = hour(8), [S.TWICE, S.TWICE, 0]
    S.watch(shadow=False)
    assert len(d.runs) == 3 and len([x for x in d.said if "already" in x]) == 1


def test_a_port_that_is_free_a_moment_later_costs_seconds_only(d):
    d.at, d.codes = hour(9, 25), [-9, S.TWICE, 0]
    d.norms(morning=True)
    S.watch(shadow=False)
    assert d.runs[2][0] - d.runs[0][0] < 15 and not any("already" in x for x in d.said)


def test_only_one_watch(d, monkeypatch):
    lock = S.hold(0)
    monkeypatch.setattr(S, "WATCH", lock.getsockname()[1])
    assert S.watch(shadow=True) == S.TWICE and not d.runs
    lock.close()


# ---- the norms


def test_a_morning_without_data_is_tried_until_twenty_past_nine(d):
    d.at, d.builds = hour(7, 5), [(20, sessions.NOT_READY)]
    d.norms(morning=False)
    S.watch(shadow=False)
    assert len(d.built) > 20 and hour(9, 15) < d.built[-1] <= hour(9, 21)
    assert d.runs[0][0] == hour(9, 5)  # the session does not wait for it
    assert len(d.loud) == 2 and "last evening" in d.loud[0]


def test_a_late_success_ends_the_tries(d):
    d.at, d.builds = hour(7, 5), [(20, sessions.NOT_READY)] * 9 + [(60, 0)]
    S.watch(shadow=False)
    assert len(d.built) == 10 and d.runs[0][0] <= hour(8) and S.norms_from(D) == "morning"


def test_without_any_norms_it_goes_on_after_the_opening(d):
    d.at, d.builds = hour(9), [(20, sessions.NOT_READY)]
    S.watch(shadow=False)
    assert not any(hour(9, 25) < t < hour(9, 40) for t in d.built)
    assert hour(14, 50) < d.built[-1] < hour(15, 10)


def test_frozen_research_that_fails_is_left_for_the_code_there_is(d):
    d.at, d.builds = hour(7, 5), [(20, 1), (60, 0)]
    S.watch(shadow=False)
    assert d.versions[0] and d.versions[1] is None and any("frozen research" in x for x in d.said)


def test_norms_that_take_for_ever_do_not_hold_the_session_back(d):
    d.at, d.builds = hour(8, 45), [(9999, 0)]
    S.watch(shadow=False)
    assert d.runs[0][0] <= hour(9, 6) and any("no new norms" in x for x in d.loud) and "norms" in d.killed


def test_a_build_ends_before_the_opening_when_there_are_others(d):
    d.at, d.builds = hour(9, 15), [(9999, 0)]
    d.norms(morning=False)
    S.watch(shadow=False)
    assert d.killed[0] == "norms" and all(at >= hour(9, 40) for at, _ in d.extras)


def test_a_late_start(d):
    d.at = hour(9, 21)
    S.watch(shadow=False)
    assert d.built and d.runs[0][0] == hour(9, 21)


@pytest.mark.parametrize("morning, at, built", [(True, (8, 0), 0), (False, (8, 0), 1), (False, (9, 21), 0)])
def test_which_norms_are_built_again(d, morning, at, built):
    d.at = hour(*at)
    d.norms(morning)
    S.watch(shadow=False)
    assert len(d.built) == built


# ---- the evening before


def test_the_evening_builds_the_next_session(d):
    d.at, d.session = hour(20, 35), SAT - timedelta(days=2)  # the 24th, a Thursday; the 25th is closed
    seen = []
    build = S._build
    S._build = lambda session, *a: seen.append(session) or build(session, *a)
    try:
        assert S.prepare() == 0
    finally:
        S._build = build
    assert seen == [D]
    evening = [n for n, *_, at in S.EXTRAS if at >= S.EVENING]  # the trades of the day are there in the morning only
    assert [n for _, n in d.extras] == evening == ["links", "tables of the event trades"]
    assert d.extras[0][0] == hour(22, 20)  # EDGAR's index is there


def test_the_list_of_what_can_be_shorted_is_kept_and_nothing_waits_for_it(d, monkeypatch):
    d.at = hour(20, 35)
    assert S.prepare() == 0 and d.lists == [D] and not d.said
    monkeypatch.setattr(borrow_list, "keep", lambda day: 1 / 0)
    d.at = hour(20, 35)
    assert S.prepare() == 0 and len(d.said) == 1 and d.critical == [False] and len(d.built) == 2


@pytest.mark.parametrize("code, said", [(0, ""), (1, "(1)"), (None, "too long"),
                                        (OSError("no memory"), "did not start"), (ValueError("anything"), "did not start")])
def test_the_texts_of_the_news_are_read_beside_the_builds(d, code, said):
    d.at, d.texts_code = hour(20, 35), code
    assert S.prepare() == 0
    assert d.texts == [hour(20, 35)] and d.built[0] == hour(20, 35) and len(d.extras) == 2  # nothing waited for them
    assert len(d.said) == bool(said) and said in "".join(d.said) and not d.loud
    assert d.critical == [False] * bool(said)  # not left to the wording
    assert len(d.killed) == (code is None)


def test_links_and_tables_follow_the_norms_once(d):
    d.at = hour(7, 5)
    S.watch(shadow=False)
    assert [n for _, n in d.extras] == [x[0] for x in S.EXTRAS] and d.runs[0][0] > d.extras[-1][0]
    d.codes, d.at = [0], hour(8, 30)
    S.watch(shadow=False)
    assert len(d.extras) == len(S.EXTRAS) and len(d.built) == 1


def test_a_table_that_fails_is_told_tried_again_and_holds_nothing_up(d, tmp_path):
    d.at, d.extra_code = hour(7, 5), 1
    (f := tmp_path / S.EXTRAS[0][2].format(D)).parent.mkdir()
    f.write_text("half of it")  # what there is does not count as whole
    S.watch(shadow=False)
    assert len([x for x in d.said if "not built" in x and "links" in x]) == 1 and d.runs[0][0] <= hour(9, 5)
    assert len(d.extras) >= 6 and d.extras[-1][0] < hour(9, 20) and not S.whole(D)


def test_a_list_that_waits_for_the_new_month_is_no_news_in_the_evening_and_is_tried_again(d):
    d.at, d.session, d.extra_code = hour(20, 35), SAT - timedelta(days=2), S.NOT_READY
    S.prepare()
    assert len(d.extras) == 2 and not d.said and not S.whole(D)
    d.at, d.session = hour(7, 5), D
    S.watch(shadow=False)
    assert len(d.extras) > 4 and any("something in it is lacking" in x for x in d.said)


def test_what_ends_the_builds_is_told(d, monkeypatch):
    monkeypatch.setattr(S, "extras", lambda *a, **k: 1 / 0)
    d.at = hour(7, 5)
    assert S.watch(shadow=False) == 0 and any("ZeroDivisionError" in x for x in d.loud)


def test_after_the_opening_nobody_is_promised_another_try(d):
    d.at, d.extra_code = hour(9, 41), 1
    S.watch(shadow=False)
    (x,) = [x for x in d.said if "not built" in x]
    assert "again" not in x


def test_the_morning_builds_only_what_the_evening_did_not_finish(d):
    d.at = hour(7, 5)
    (m := S._mark(D, "links")).parent.mkdir()
    m.write_text("")
    S.watch(shadow=False)
    assert [n for _, n in d.extras] == [x[0] for x in S.EXTRAS[1:]] and S.whole(D) == {x[0] for x in S.EXTRAS}


def test_only_one_build_of_a_kind(monkeypatch):
    monkeypatch.setattr(S, "_held", [])
    lock = S.hold(0)
    with pytest.raises(SystemExit) as e:
        S.alone(lock.getsockname()[1])
    assert e.value.code == S.TWICE
    lock.close()


def test_what_was_built_before_the_new_list_of_the_month_is_built_again(d):
    for name, *_ in S.EXTRAS:
        (m := S._mark(D, name)).parent.mkdir(exist_ok=True)
        m.touch()
    assert S.whole(D) == {x[0] for x in S.EXTRAS}
    f = S.LIVE / "norms" / "universe" / "2026-12-31.parquet"
    f.parent.mkdir(parents=True)
    f.touch()
    at = S._mark(D, "links").stat().st_mtime
    os.utime(f, (at + 60, at + 60))
    os.utime(S._mark(D, "links"), (at + 120, at + 120))
    assert S.whole(D) == {"links"}


def test_nothing_is_built_around_the_opening(d):
    d.at = hour(9, 17)
    d.builds = [(240, 0)]
    S.watch(shadow=False)
    assert d.runs[0][0] <= hour(9, 21) and all(t >= hour(9, 40) for t, _ in d.extras)


def test_the_evening_does_nothing_by_day(d):
    d.at = hour(15)
    assert S.prepare() == 0 and not d.built


def test_an_evening_that_fails_says_so(d):
    d.at, d.builds = hour(20, 35), [(20, sessions.NOT_READY)]
    assert S.prepare() == 1 and len(d.built) > 10 and len(d.loud) == 1


# ---- the start


@pytest.fixture
def s(d, monkeypatch, tmp_path):
    """``start`` with a watch that comes up at once (``s.up``), or not."""
    s = SimpleNamespace(d=d, started=[], held=False, up=True, where=tmp_path / "paper")

    def detached(cmd, cwd, out):
        s.started.append(cmd)
        s.held = s.up
        return SimpleNamespace(poll=lambda: None if s.up else 1)

    monkeypatch.setattr(S, "_detached", detached)
    monkeypatch.setattr(S, "held", lambda port: s.held)
    d.at = hour(8)
    return s


def test_start_starts_once(s):
    assert S.start(shadow=False) == 0 and S.start(shadow=False) == 0
    assert len(s.started) == 1 and s.started[0][-2:] == ["watch", "--orders"] and not s.d.said


def test_start_leaves_other_hours_and_days_alone(s, capsys):
    for day, at in ((D, hour(3, 59)), (D, hour(20, 1)), (SAT, hour(10))):
        s.d.session, s.d.at = day, at
        assert S.start(shadow=False) == 0
        assert capsys.readouterr().out.strip()  # whoever called it by hand is told why nothing happens
    assert not s.started


def test_start_does_not_begin_a_finished_day_again(s):
    s.d.at = hour(16, 25)
    s.where.mkdir()
    S._over(s.where, D)
    assert S.start(shadow=False) == 0 and not s.started


def test_a_start_that_fails_is_loud(s):
    s.up = False
    assert S.start(shadow=False) == 1 and "did not start" in s.d.loud[0]


def test_start_notices_a_watch_that_does_nothing(s):
    s.held, s.d.at = True, hour(11)
    S.start(shadow=False)
    assert "hangs" in s.d.loud[0]
    s.d.said.clear()
    s.d.at = hour(8)  # the norms are being built
    S.start(shadow=False)
    s.d.at = hour(11)
    s.where.mkdir(exist_ok=True)
    (s.where / "heartbeat").touch()  # by a watch that has just begun
    S.start(shadow=False)
    assert not s.d.said


def test_the_watch_gives_a_first_sign(d, tmp_path):
    d.at = hour(8)
    S.watch(shadow=False)
    assert (tmp_path / "paper" / "heartbeat").exists()


def test_a_detached_program_lives_on_and_a_stopped_one_is_gone(tmp_path):
    """With real programs: the Python of a virtual environment on Windows is two processes."""
    code = "import sys, time\nfor i in range(200): open(sys.argv[1], 'a').write(str(i)); time.sleep(0.05)"
    f = tmp_path / "sign"
    p = S._detached([sys.executable, "-c", code, str(f)], tmp_path, S.subprocess.DEVNULL)
    for _ in range(100):
        time.sleep(0.1)
        if f.exists() and f.read_text():
            break
    p.kill()
    p.wait(10)
    time.sleep(0.5)
    a = f.read_text()
    time.sleep(0.5)
    assert a and f.read_text() == a


# ---- the copy of the program


@pytest.fixture
def copy(monkeypatch, tmp_path):
    c = SimpleNamespace(at=ny(D, 8, 0), good=set(), bare=set(), said=[], code=tmp_path / "code")
    for m in (S, backup):
        monkeypatch.setattr(m, "LIVE", tmp_path)
    monkeypatch.setattr(S, "alert", lambda text, critical=None: c.said.append(text))
    monkeypatch.setattr(S, "_loads", lambda cwd, out, what: cwd.name in c.good or "strategy" not in what and cwd.name in c.bare)
    monkeypatch.setattr(S, "now", lambda: c.at)
    return c


def test_a_copy_that_does_not_load_is_not_run(copy):
    copy.good.add(f"{D:%Y%m%d}-080000")
    first = S.frozen(None)
    assert (first / "veyra_live" / "engine.py").exists() and not copy.said
    copy.at = ny(D, 9, 0)
    assert S.frozen(None) == first and "does not load" in copy.said[0]


def test_a_strategy_that_does_not_load_gives_way_to_an_earlier_copy(copy):
    copy.good.add(f"{D:%Y%m%d}-080000")
    first = S.frozen(None)
    copy.at = ny(D, 9, 0)
    copy.bare.add(f"{D:%Y%m%d}-090000")
    assert S.frozen(None) == first
    copy.good.clear()  # none has a strategy that loads: one that can sell at least
    copy.at = ny(D, 9, 1)
    assert S.frozen(None).name == f"{D:%Y%m%d}-090000"


def test_a_full_disk_leaves_the_last_copy(copy, monkeypatch):
    copy.good.add(f"{D:%Y%m%d}-080000")
    first = S.frozen(None)

    def full(*a, **k):
        raise OSError(28, "No space left on device")

    monkeypatch.setattr(S.shutil, "copytree", full)
    copy.at = ny(D, 9, 0)
    assert S.frozen(None) == first and "could not be copied" in copy.said[0]


def test_without_any_copy_the_folder_itself_is_run(copy, monkeypatch):
    here = S.Path(S.__file__).resolve().parents[1]
    copy.good.add(here.name)
    assert S.frozen(None) == here
    copy.good.clear()
    with pytest.raises(SystemExit):
        S.frozen(None)


def test_a_log_that_cannot_be_written_stops_nothing(copy, monkeypatch, tmp_path):
    (tmp_path / "file").write_text("x")
    with S._log(tmp_path / "file" / "paper") as f:
        f.write("nowhere")
    assert "no log" in copy.said[0]
