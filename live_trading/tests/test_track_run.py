"""The evening job over the turn of a year: which sessions it calculates, what a run that fails or is stopped leaves behind, and trades worked
out by hand. Massive, the SEC and the phone are made up."""

import contextlib
import json
import os
import subprocess
import sys
from datetime import date, datetime, timedelta
from types import SimpleNamespace

import httpx
import polars as pl
import pytest
import test_track as TT
from test_track import frame
from veyra_live import track as T
from veyra_live import track_build as TB
from veyra_live import track_inputs as I
from veyra_live import track_price as P
from veyra_live.settings import NY

DAYS = [date(2026, 12, d) for d in (22, 23, 28, 29, 30, 31)] + [date(2027, 1, d) for d in (4, 5, 6, 7)]
CLOSE = {"AAA": (50.0, 51.0, 52.0, 50.0, 53.0, 54.0, 40.0, 44.0, 45.0, 46.0, 46.0), "BBB": (20.0, 19.0, 19.5, 20.0, *[21.0] * 7),
         "SPY": (100.0, 101.0, 100.0, 102.0, *[103.0] * 7), "XLF": (40.0, 40.4, 40.0, 41.0, *[41.2] * 7)}  # fmt: skip
c = pl.col
nan = float("nan")


def moment(day: date, hour: int = 17, minute: int = 0) -> datetime:
    return datetime(day.year, day.month, day.day, hour, minute, tzinfo=NY)


@pytest.fixture
def w(tmp_path, monkeypatch):
    """A folder of its own. ``w.evening(day)`` is the job of that evening: what it decides is ``w.says``, by session; ``w.fails`` are sessions
    it cannot calculate."""
    monkeypatch.setattr(TT, "DAYS", DAYS)
    for m, k, v in ((T, "HERE", tmp_path), (T, "WORK", tmp_path / "work"), (I, "WORK", tmp_path / "work"), (T, "FIRST", DAYS[0])):
        monkeypatch.setattr(m, k, v)
    rows, opens, closes, bars = TT.tables(len(DAYS), close=CLOSE)
    seed = tmp_path / "work" / "seed"
    seed.mkdir(parents=True)
    pl.DataFrame(schema=P.AR).write_parquet(seed / "ar.parquet")
    pl.DataFrame(schema={"security_id": pl.String, "date": pl.Date, "last": pl.Float64}).write_parquet(seed / "last.parquet")
    pl.DataFrame({"security_id": ["AAA"], "borrow": [0.01]}).write_parquet(seed / "names.parquet")
    pl.DataFrame({"SPY": [1e-5] * 13, "XLF": [2e-5] * 13}).write_parquet(seed / "funds.parquet")
    (seed / "READY").write_text("x")
    x = SimpleNamespace(rows=rows, opens=opens, closes=closes, bars=bars, now=moment(DAYS[0]), halted=set(), actions={}, lacks={}, source="file",
                        says={}, fails=set(), ran=[], left=set(), lost=set(), takes=timedelta(0), path=tmp_path)  # fmt: skip

    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return cls.fromtimestamp(x.now.timestamp(), tz or NY)

    of = lambda q, d: q.filter(c("date") == d).drop("date")  # noqa: E731
    monkeypatch.setattr(T, "datetime", Clock)
    monkeypatch.setattr(I, "polite", contextlib.nullcontext)
    monkeypatch.setattr(I, "openings", lambda d, t: of(x.opens, d).filter(c("security_id").is_in([i for i in t if (i, d) not in x.lost])))
    monkeypatch.setattr(I, "closings", lambda d, t: of(x.closes, d).filter(c("security_id").is_in(list(t))))
    monkeypatch.setattr(T, "_actions", lambda d: x.actions.get(d, ({}, {})))
    monkeypatch.setattr(I, "calendar", lambda day, back=400: [d for d in [date(2026, 12, 18), date(2026, 12, 21), *DAYS] if d <= day])

    def daily(d):
        y = dict(x.rows.filter(c("date") == d).select("ticker", "close").iter_rows()) or {i: q[0] for i, q in CLOSE.items()}
        return {k: v for k, v in y.items() if (k, d) not in x.halted}

    def decide(d, insiders=True, again=False):
        x.ran.append(d)
        x.now += x.takes
        if d in x.fails:
            raise ConnectionError("Massive is away: https://secret")
        b = x.bars.filter(c("date") == d, ~c("security_id").is_in([k for k, q in x.halted if q == d]))
        I._write(b, tmp_path / "work" / "bars" / f"{d}.parquet", names=json.dumps(list(CLOSE)), source=x.source)
        I._write(x.rows.filter(c("date") == d, ~c("security_id").is_in([i for i in x.left if d > DAYS[3]])).drop("close"), T._file("rows", d))
        T.keep_sums(d, b)
        T.keep(d, x.says.get(d, frame()), x.lacks.get(d, {}))

    def evening(day, *args, at=(17, 0)):
        x.now, x.ran = moment(day, *at), []
        return T.main(list(args))

    def read():
        return (pl.read_parquet(tmp_path / "trades.parquet"), pl.read_parquet(tmp_path / "daily.parquet"),
                json.loads((tmp_path / "status.json").read_text("utf-8")))  # fmt: skip

    monkeypatch.setattr(I, "daily", daily)
    monkeypatch.setattr(T, "decide", decide)
    x.decide, x.evening, x.read = decide, evening, read
    return x


def one(name, day, trade="LL25"):
    return frame((trade, name, day, 1, -5))


# ---- which sessions


def test_every_evening_the_new_session_and_the_one_before(w):
    assert w.evening(DAYS[0]) == 0 and w.ran == [DAYS[0]]
    assert w.evening(DAYS[1]) == 0 and w.ran == DAYS[:2]
    assert w.evening(DAYS[2]) == 0 and w.ran == DAYS[1:3]
    s = w.read()[2]
    assert [x["final"] for x in s["sessions"].values()] == [True, True, False] and s["missing"] == [] and s["failed"] == {}
    assert w.evening(DAYS[2] - timedelta(days=1)) == 0 and w.ran == []  # a Sunday: nothing is new, and the last one is final


def test_a_correction_that_fails_is_made_later(w):
    w.says = {DAYS[0]: one("AAA", DAYS[0])}
    w.evening(DAYS[0])
    w.says, w.fails = {d: one("BBB", d) for d in DAYS}, {DAYS[0]}
    assert w.evening(DAYS[1]) == 1
    t, _, s = w.read()
    assert t["security_id"].to_list() == ["AAA", "BBB"] and s["missing"] == [] and list(s["failed"]) == [str(DAYS[0])] and not s["sessions"][str(DAYS[0])]["final"]
    w.fails = set()
    assert w.evening(DAYS[2]) == 0 and w.ran == [DAYS[1], DAYS[2], DAYS[0]]  # the last two first
    t, _, s = w.read()
    assert t["security_id"].to_list() == ["BBB"] * 3 and s["failed"] == {} and s["sessions"][str(DAYS[0])]["final"]


@pytest.mark.parametrize("why", ["a lack", "no file of the day", "a price"])
def test_what_is_not_whole_is_tried_a_few_evenings_and_no_more(w, why):
    w.says = {DAYS[0]: one("AAA", DAYS[0])}
    w.lacks = {DAYS[0]: {"EV39": "no news"}} if why == "a lack" else {}
    w.source = "names" if why == "no file of the day" else "file"
    w.lost = {("AAA", DAYS[0])} if why == "a price" else set()
    w.evening(DAYS[0])
    n = 0
    for d in DAYS[1:]:
        w.source = "file" if d > DAYS[6] else w.source
        assert w.evening(d) == 0
        n += w.ran.count(DAYS[0])
    assert n == T.TRIES and not w.read()[2]["sessions"][str(DAYS[0])]["final"]
    assert w.ran == DAYS[-2:]


def test_the_sessions_of_the_insiders_alone_are_final_too(w):
    w.lacks = {DAYS[0]: {"EV39": I.OLDER}}
    w.evening(DAYS[1], "--session", str(DAYS[0]))
    w.evening(DAYS[1])
    assert w.ran == [DAYS[1]] and w.read()[2]["sessions"][str(DAYS[0])] == {"made_at": moment(DAYS[1]).isoformat(), "final": True, "incomplete": {"EV39": I.OLDER}}


def test_a_gap_is_filled(w):
    w.evening(DAYS[0])
    w.fails = {DAYS[1]}
    w.evening(DAYS[1])
    w.fails = set()
    w.evening(DAYS[3])
    assert set(w.ran) == {DAYS[1], DAYS[2], DAYS[3]} and w.read()[2]["missing"] == []


@pytest.mark.parametrize(("day", "clock", "is_over"), [(date(2026, 12, 23), (16, 14), False), (date(2026, 12, 23), (16, 16), True), (date(2026, 12, 23), (9, 0), False),
                                                       (date(2026, 12, 24), (13, 16), True), (date(2026, 12, 24), (13, 14), False), (date(2026, 12, 25), (18, 0), False)])  # fmt: skip
def test_a_session_is_over_a_quarter_of_an_hour_after_its_close(w, day, clock, is_over):
    w.now = moment(day, *clock)
    assert T.over(day) == is_over
    w.now = moment(day - timedelta(days=1), 23)
    assert not T.over(day)


def test_a_session_that_goes_on_is_not_calculated(w):
    w.evening(DAYS[0])
    w.evening(DAYS[1], "--force", at=(15, 0))
    assert DAYS[1] not in w.ran and w.read()[2]["last"] == str(DAYS[0])
    assert w.evening(DAYS[1], "--session", str(DAYS[1]), "--force", at=(15, 0)) == 2


# ---- the hours


@pytest.mark.parametrize(("day", "clock", "free"), [(DAYS[1], (8, 59), True), (DAYS[1], (9, 0), False), (DAYS[1], (16, 15), False), (DAYS[1], (16, 16), True),
                                                    (DAYS[1], (19, 49), True), (DAYS[1], (19, 50), False), (DAYS[1], (22, 49), False), (DAYS[1], (22, 50), True),
                                                    (date(2026, 12, 25), (12, 0), True), (date(2026, 12, 24), (14, 0), True)])  # fmt: skip
def test_when_it_may_run(w, day, clock, free):
    assert (T.busy(moment(day, *clock)) == "") == free


def test_it_does_not_run_beside_the_program_that_trades(w):
    assert w.evening(DAYS[0], at=(10, 0)) == w.evening(DAYS[0], at=(20, 30)) == w.evening(DAYS[0], "--session", str(DAYS[0]), at=(21, 0)) == 4
    assert w.ran == [] and not (w.path / "status.json").exists()
    assert w.evening(DAYS[0], "--force", at=(20, 30)) == 0 and w.ran == [DAYS[0]]


def test_no_session_is_begun_after_1950(w):
    w.evening(DAYS[0])
    w.fails = {DAYS[1], DAYS[2]}
    w.evening(DAYS[1])
    w.evening(DAYS[2])
    w.fails, w.takes = set(), timedelta(minutes=3)
    assert w.evening(DAYS[3], at=(19, 45)) == 0
    assert w.ran == [DAYS[2], DAYS[3]]  # the last two; the next would begin at 19:51
    t, d, s = w.read()
    assert s["missing"] == [str(DAYS[1])] and set(d["date"]) == {DAYS[0], DAYS[2], DAYS[3]}  # what was decided is priced
    w.takes = timedelta(0)
    w.evening(DAYS[4])
    assert DAYS[1] in w.ran and w.read()[2]["missing"] == []


def test_an_outage_uses_up_no_tries(w):
    w.evening(DAYS[0])
    w.fails = set(DAYS)
    for d in DAYS[1:7]:
        assert w.evening(d) == 1
    w.fails = set()
    assert w.evening(DAYS[7]) == 0 and w.read()[2]["missing"] == []


def test_an_alpha_that_is_lacking_later_keeps_its_first_result(w):
    w.says = {DAYS[0]: pl.concat([one("AAA", DAYS[0]), one("BBB", DAYS[0], "LW-01")])}
    w.evening(DAYS[0])
    w.says[DAYS[0]], w.lacks = one("AAA", DAYS[0], "LW-01"), {DAYS[0]: {"LL25": "the SEC is away"}}
    w.evening(DAYS[1])
    t, d, s = w.read()
    assert sorted(t.select("trade", "security_id").iter_rows()) == [("LL25", "AAA"), ("LW-01", "AAA")]  # the other one is corrected
    assert s["sessions"][str(DAYS[0])]["incomplete"] == {} and not s["sessions"][str(DAYS[0])]["final"]
    w.says[DAYS[0]], w.lacks = one("BBB", DAYS[0]), {}
    w.evening(DAYS[2])
    t, _, s = w.read()
    assert list(t.select("trade", "security_id").iter_rows()) == [("LL25", "BBB")] and s["sessions"][str(DAYS[0])]["final"]


# ---- a run that breaks


def test_a_run_stopped_after_the_first_stretch_is_repaired(w, monkeypatch):
    monkeypatch.setattr(T, "AT_ONCE", 3)
    w.says = {d: frame(("EV34", "AAA", d, 1, 30)) for d in DAYS[:8]}
    for d in DAYS[:8]:
        w.evening(d)
    w.says[DAYS[2]], w.now = frame(("EV34", "BBB", DAYS[2], 1, 30)), moment(DAYS[8], 8)
    w.decide(DAYS[2])
    price, n = T.price, []

    def stopped(*a):
        n.append(a)
        if len(n) == 2:
            raise KeyboardInterrupt
        return price(*a)

    monkeypatch.setattr(T, "price", stopped)
    with pytest.raises(KeyboardInterrupt):
        T.update([DAYS[2]])
    monkeypatch.setattr(T, "price", price)
    w.evening(DAYS[8])
    w.evening(DAYS[9])
    t, d, _ = w.read()
    assert d["gross"].sum() == pytest.approx((t["gross"] * t["usd"]).sum(), abs=0.01)


def test_sessions_that_were_decided_and_never_priced_are_priced_by_the_next_run(w):
    for k, d in enumerate(DAYS[:7]):  # a run that was stopped before the prices
        w.says[d], w.now = one("AAA", d), moment(DAYS[min(k + 1, 6)])
        w.decide(d)
    assert w.evening(DAYS[7]) == 0
    t, d, s = w.read()
    assert w.ran == [DAYS[6], DAYS[7]] and t.height == 7 and d["date"].n_unique() == 8 and s["missing"] == []


def test_a_run_stopped_between_the_two_files_is_repaired(w, monkeypatch):
    w.says = {d: one("AAA", d) for d in DAYS}
    w.evening(DAYS[0])
    write = I._write

    def stopped(x, path, **meta):
        if path.name == "daily.parquet":
            raise KeyboardInterrupt
        write(x, path, **meta)

    monkeypatch.setattr(I, "_write", stopped)
    with pytest.raises(KeyboardInterrupt):
        w.evening(DAYS[1])
    assert pl.read_parquet(w.path / "trades.parquet").height == 2 and not any(T.priced(d) for d in DAYS[:2])
    monkeypatch.setattr(I, "_write", write)
    w.now = moment(DAYS[1])
    T.update([])  # asked for nothing, it finds them itself
    t, d, s = w.read()
    assert t.height == 2 and d.height == 2 * len(P.SPECS) and s["missing"] == [] and all(T.priced(d) for d in DAYS[:2])
    assert d["gross"].sum() == pytest.approx((t["gross"] * t["usd"]).sum())


def test_sessions_that_were_only_priced_again_are_repaired_too(w, monkeypatch):
    """The decisions of the first session are final; only what it holds is priced with the third one."""
    w.says = {DAYS[0]: frame(("EV34", "AAA", DAYS[0], 1, 30))}
    for d in DAYS[:2]:
        w.evening(d)
    right, write = w.read(), I._write
    monkeypatch.setattr(I, "_write", lambda x, path, **k: write(x.head(0), path) if path.name == "trades.parquet" else (_ for _ in ()).throw(KeyboardInterrupt))
    with pytest.raises(KeyboardInterrupt):
        T.update([DAYS[1]])
    assert pl.read_parquet(w.path / "trades.parquet").height == 0 and not T.priced(DAYS[0])
    monkeypatch.setattr(I, "_write", write)
    T.update([])
    assert w.read()[0].equals(right[0]) and w.read()[1].equals(right[1])


def test_when_the_prices_cannot_be_had_the_status_says_so(w, monkeypatch):
    w.says = {d: one("AAA", d) for d in DAYS}
    w.evening(DAYS[0])
    daily = I.daily

    def away(d):
        if d == DAYS[1]:
            raise ConnectionError("no closes")
        return daily(d)

    monkeypatch.setattr(I, "daily", away)
    assert w.evening(DAYS[1]) == 1
    t, _, s = w.read()
    assert s["missing"] == [str(DAYS[1])] and str(DAYS[1]) in s["failed"] and str(DAYS[1]) not in s["sessions"] and t.height == 1
    monkeypatch.setattr(I, "daily", daily)
    assert w.evening(DAYS[2]) == 0
    assert w.read()[1]["date"].n_unique() == 3 and w.read()[2]["missing"] == []


def test_a_fault_with_nothing_new_is_told_too(w, monkeypatch):
    w.evening(DAYS[0])
    w.evening(DAYS[0] + timedelta(days=1), "--since", str(DAYS[0]), at=(8, 0))
    w.evening(DAYS[1])
    w.evening(DAYS[1] + timedelta(days=1))  # all is final
    monkeypatch.setattr(T, "update", lambda *a: (_ for _ in ()).throw(OSError("disk")))
    assert w.evening(DAYS[1] + timedelta(days=2)) == 1 and w.ran == [] and list(w.read()[2]["failed"]) == [str(DAYS[1])]


def test_a_newest_session_that_fails_is_missing_and_moves_no_prices(w, monkeypatch):
    w.evening(DAYS[0])
    seen, update = [], T.update
    monkeypatch.setattr(T, "update", lambda changed, *a: seen.append(list(changed)) or update(changed, *a))
    w.fails = {DAYS[1]}
    assert w.evening(DAYS[1]) == 1
    s = w.read()[2]
    assert seen == [[DAYS[0]]] and s["missing"] == [str(DAYS[1])] and s["last"] == str(DAYS[0]) and list(s["failed"]) == [str(DAYS[1])]


def test_the_very_first_run_may_fail(w):
    w.fails = {DAYS[0]}
    assert w.evening(DAYS[0]) == 1
    s = json.loads((w.path / "status.json").read_text("utf-8"))
    assert s["missing"] == [str(DAYS[0])] and s["sessions"] == {} and s["last"] is None


# ---- the message


@pytest.fixture
def phone(w, monkeypatch):
    sent = []
    monkeypatch.delenv(T.SILENT)
    monkeypatch.setattr(T.alerts, "start", lambda topic: None)
    monkeypatch.setattr(T.alerts, "alert", lambda text, critical=None: sent.append((text, critical)))
    return sent


def test_one_message_when_the_evening_job_fails(w, phone, monkeypatch):
    w.evening(DAYS[0])
    assert phone == []
    w.fails = {DAYS[0], DAYS[1]}
    w.evening(DAYS[1])
    ((text, critical),) = phone
    assert critical is False and "2026-12-23: no results" in text and "2026-12-22: could not be calculated again" in text and "secret" not in text
    phone.clear()
    w.evening(DAYS[1], "--no-alert")
    w.evening(DAYS[1], "--session", str(DAYS[1]))
    w.evening(DAYS[1], "--since", str(DAYS[0]))
    monkeypatch.setenv(T.SILENT, "1")
    w.evening(DAYS[1])
    monkeypatch.delenv(T.SILENT)
    monkeypatch.setenv("VEYRA_TRACKED", "a folder for a trial")
    w.evening(DAYS[1])
    assert phone == []


def test_an_alpha_that_stays_away_is_told_once(w, phone):
    w.lacks = {d: {"NE65": "no articles"} for d in DAYS[1:6]}
    told = []
    for d in DAYS[:7]:
        w.evening(d)
        told.append(len(phone))
    assert told == [0, 0, 0, 1, 1, 1, 1] and "NE65 for 3 sessions" in phone[0][0] and "tries again" not in phone[0][0]


def test_the_last_try_is_told(w, phone):
    w.evening(DAYS[0])
    w.fails = {DAYS[0]}
    for d in DAYS[1:7]:
        w.evening(d)
    assert len(phone) == T.TRIES and all("any more" not in text for text, _ in phone[:-1]) and "but not 2026-12-22 any more" in phone[-1][0]


def test_a_message_when_the_run_breaks_or_the_prices_do(w, phone, monkeypatch):
    def broken(*a):
        raise RuntimeError("https://secret")

    monkeypatch.setattr(T, "price", broken)
    assert w.evening(DAYS[0]) == 1 and len(phone) == 1 and "no results" in phone[0][0]
    monkeypatch.setattr(T, "status", broken)
    assert w.evening(DAYS[1]) == 1 and len(phone) == 2 and "the evening run broke (RuntimeError)" in phone[1][0] and "secret" not in str(phone)
    with pytest.raises(RuntimeError):
        w.evening(DAYS[1], "--session", str(DAYS[1]))
    assert len(phone) == 2


def test_two_runs_at_once(w, phone):
    with T.alone():
        assert w.evening(DAYS[0]) == 1
    assert w.ran == [] and "another run is under way" in phone[0][0]


# ---- what is kept


def test_an_auction_that_was_not_there_is_asked_for_again_until_the_day_is_final(tmp_path, monkeypatch):
    day, clock, asked, tape = DAYS[0], [None], [], {"A": (50.0, 0, 1e5), "B": (20.0, 3, nan), "C": (nan, 0, nan)}
    monkeypatch.setattr(I, "WORK", tmp_path)
    monkeypatch.setattr(I, "datetime", SimpleNamespace(now=lambda tz: clock[0], combine=datetime.combine, fromtimestamp=lambda t, tz: clock[1]))

    def ask(at, written=None):
        clock[:] = [at, written]
        asked.clear()
        x = I._kept("opens", day, I.OPENS, {t: t for t in tape}, lambda t: asked.append(t) or tape[t])
        return sorted(asked), {i: v for i, _, _, v in x.iter_rows()}

    eve, later = moment(day), moment(day + timedelta(days=1))
    assert ask(eve)[0] == ["A", "B", "C"]
    tape["B"] = (20.5, 0, 2e4)
    again, got = ask(eve, eve)
    assert again == ["B", "C"] and got["B"] == 2e4
    assert ask(later, eve)[0] == ["C"]  # the last time
    assert ask(later, later) == ([], got | {"C": pytest.approx(nan, nan_ok=True)})
    # a file of an evening that kept them, as an earlier version did
    I._write(pl.DataFrame([("A", *tape["A"]), ("B", 20.0, 3, nan)], schema=I.OPENS, orient="row"), tmp_path / "opens" / f"{day}.parquet")
    assert ask(later, eve) == (["B", "C"], got | {"C": pytest.approx(nan, nan_ok=True)})


def test_the_requests_of_the_builders_count(monkeypatch):
    monkeypatch.setattr(I.COUNT, "sec", 5)
    monkeypatch.setattr(I.COUNT, "massive", 1)
    out = json.dumps({"norms": {"ok": True, "said": "x"}, "requests": {"massive": 7, "sec": 3}})
    monkeypatch.setattr(I.subprocess, "run", lambda *a, **k: SimpleNamespace(stdout=f"talk\n{out}\n", stderr=""))
    assert I._run({}, "norms", "2026-12-31") == {"norms": {"ok": True, "said": "x"}} and (I.COUNT.massive, I.COUNT.sec) == (8, 8)
    monkeypatch.setattr(httpx.Client, "send", httpx.Client.send)  # put back at the end
    n = TB._count()
    with httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200))) as http:
        for url in ("https://data.sec.gov/x", "https://www.sec.gov/y", "https://api.massive.com/z", "https://elsewhere.org/"):
            http.get(url)
    assert n == {"massive": 1, "sec": 2}


def test_a_trial_in_another_folder_leaves_ours_alone(tmp_path):
    """Also what the builders keep, which are programs of their own."""
    env = os.environ | {"VEYRA_TRACKED": str(tmp_path)}
    say = "from veyra_live import freeze, track as T, track_build as B, track_inputs as I; print(T.HERE, T.WORK, I.WORK, B.WORK, freeze.env(None)['VEYRA_TRACKED'])"
    out = subprocess.run([sys.executable, "-c", say], env=env, cwd=I.HERE, capture_output=True, text=True, check=True).stdout.split()
    assert out == [str(tmp_path), *[str(tmp_path / "work")] * 3, str(tmp_path)]


def test_the_task_of_windows(tmp_path, monkeypatch):
    (tmp_path / ".venv-live" / "Scripts").mkdir(parents=True)
    (tmp_path / ".venv-live" / "Scripts" / "pythonw.exe").write_text("")
    (tmp_path / "live_trading").mkdir()
    monkeypatch.setattr(T, "ROOT", tmp_path)
    monkeypatch.setattr(I, "HERE", tmp_path / "live_trading")
    monkeypatch.setattr(T, "datetime", SimpleNamespace(now=lambda tz=NY: datetime(2026, 12, 31, tzinfo=NY)))
    ran = []
    monkeypatch.setattr(T.subprocess, "run", lambda args, **k: ran.append(args) or SimpleNamespace(returncode=0))
    assert T.main(["--task"]) == 0
    text = ran[0][-1]
    assert "-Hours 3)" in text and "pythonw.exe' -Argument '-m veyra_live.track --log'" in text and "= '2026-12-31T17:00:00'" in text and "Monday,Tuesday,Wednesday,Thursday,Friday" in text
    (tmp_path / ".git").write_text("gitdir: elsewhere")
    with pytest.raises(SystemExit, match="worktree"):
        T.main(["--task"])
    assert len(ran) == 1


# ---- by hand


def nightly(w, x, last=None):
    w.says = {x["session"][0]: x}
    for d in DAYS[: last or len(DAYS)]:
        assert w.evening(d) == 0
    return w.read()


def test_a_trade_over_the_new_year_evening_by_evening(w):
    t, d, _ = nightly(w, frame(("EV34", "AAA", DAYS[3], 1, 30)))
    fund = 41.2 / ((41.0 + 41.2) / 2) - 1
    assert t["x_session"].to_list() == [DAYS[6]] and t["gross"][0] == pytest.approx(44 / 51.5 - 1 - fund, abs=1e-6)
    marks = dict(d.filter(c("gross") != 0).select("date", "gross").iter_rows())
    usd = t["usd"][0]
    assert marks == pytest.approx({DAYS[3]: usd * (53 / 51.5 - 1 - fund), DAYS[4]: usd * 1 / 51.5, DAYS[5]: usd * -14 / 51.5, DAYS[6]: usd * 4 / 51.5}, abs=0.05)
    assert d.filter(c("date") == DAYS[3], c("trade") == "EV34")["cost"][0] == pytest.approx(d["cost"].sum())  # all of it on the first day


def halve(w, day):
    """Two new shares of AAA for an old one from ``day`` on."""
    half = lambda k: pl.when((c("security_id") == "AAA") & (c("date") >= day)).then(c(k) / 2).otherwise(c(k)).alias(k)  # noqa: E731
    w.bars, w.opens = w.bars.with_columns(half(k) for k in ("high", "low", "close")), w.opens.with_columns(half("open"))
    me, on = c("security_id") == "AAA", c("date")
    w.rows = w.rows.with_columns(half("close"), half("ref")).with_columns(split=pl.when(me & (on == day)).then(2.0).otherwise(1.0),
                                                                          div=pl.when(me & (on == DAYS[5])).then(1.0).otherwise(0.0))  # fmt: skip


@pytest.mark.parametrize("left", [False, True])
def test_a_split_and_a_dividend_while_it_is_held(w, left):
    """In at 51.50. The next day one share is two at 27, and the day after each has a dividend of $1, for which more are bought at the close of 20: 2.1
    shares. Out at 22. ``left``: the name has left the universe by then, and Massive's list of the day is asked."""
    halve(w, DAYS[4])
    if left:
        w.left = {"AAA"}
        w.actions = {DAYS[4]: ({"AAA": 2.0}, {}), DAYS[5]: ({}, {"AAA": 1.0})}
    t, d, _ = nightly(w, frame(("EV34", "AAA", DAYS[3], 1, 30)))
    fund = 41.2 / 41.1 - 1
    assert t["ret"][0] == pytest.approx(2.1 * 22 / 51.5 - 1, abs=1e-6) and t["gross"][0] == pytest.approx(2.1 * 22 / 51.5 - 1 - fund, abs=1e-6)
    assert d["gross"].sum() == pytest.approx(t["gross"][0] * t["usd"][0], rel=1e-6)


def test_a_dividend_on_the_day_of_the_split_for_a_name_that_left(w):
    """In at 51.50; the next day $1 on each old share, which buys more at the close, and two for one: two shares at 27 for one of 53."""
    halve(w, DAYS[4])
    w.left, w.actions = {"AAA"}, {DAYS[4]: ({"AAA": 2.0}, {"AAA": 1.0})}
    t, _, _ = nightly(w, frame(("EV34", "AAA", DAYS[3], 1, 30)))
    assert t["ret"][0] == pytest.approx((2 + 1 / 27) * 22 / 51.5 - 1, abs=1e-6)


def test_a_split_while_it_is_halted(w):
    """AAA stands still at 40 from 4 January, is split two for one that day, and comes back on the 6th at 23."""
    halve(w, DAYS[6])
    w.halted, w.left, w.actions = {("AAA", DAYS[6]), ("AAA", DAYS[7])}, {"AAA"}, {DAYS[6]: ({"AAA": 2.0}, {})}
    t, _, _ = nightly(w, frame(("EV34", "AAA", DAYS[3], 1, 30)), 9)
    assert t["x_session"].to_list() == [DAYS[8]] and t["ret"][0] == pytest.approx(2 * 23 / 51.5 - 1, abs=1e-6)


def test_the_dividend_of_a_split_day_is_as_research_has_it(w, monkeypatch):
    """The norms have it as Massive announced it, and so has research's table: CBSH on 2026-12-01, $0.275 with 1.05 for one."""
    kept = {}
    monkeypatch.setattr(I, "_write", lambda x, path, **k: kept.update({path.parent.name: x}))
    x = w.rows.filter(c("date") == DAYS[0]).drop("div", "etf").with_columns(dps=pl.lit(0.5), split=pl.lit(2.0), sector=pl.lit("XLF"))
    T.keep_prices(DAYS[0], x, w.bars.filter(c("date") == DAYS[0]))
    assert kept["rows"]["div"].unique().to_list() == [0.5]


@pytest.mark.parametrize("left", [False, True])
def test_a_stock_that_does_not_trade_on_its_last_day_leaves_on_the_next_one(w, left):
    """AAA is halted on 4 January, when it should leave, and trades again on the 6th at 46."""
    w.halted = {("AAA", DAYS[6]), ("AAA", DAYS[7])}
    w.left = {"AAA"} if left else set()
    w.rows = w.rows.with_columns(ref=pl.when((c("security_id") == "AAA") & (c("date") == DAYS[8])).then(40.0).otherwise("ref"))  # its last close
    x = frame(("EV34", "AAA", DAYS[3], 1, 30))
    t, _, _ = nightly(w, x, 8)
    assert t["open"].to_list() == [True] and t["ret"][0] == pytest.approx(40 / 51.5 - 1, abs=1e-6)
    w.evening(DAYS[8])
    w.evening(DAYS[9])
    t, d, _ = w.read()
    assert t["open"].to_list() == [False] and t["x_session"].to_list() == [DAYS[8]] and t["x_flag"].to_list() == ["late"]
    assert t["ret"][0] == pytest.approx(46 / 51.5 - 1, abs=1e-6)
    assert d["gross"].sum() == pytest.approx(t["gross"][0] * t["usd"][0], rel=1e-6)


def test_a_stock_that_never_trades_again_ends_with_its_last_price(w, monkeypatch):
    monkeypatch.setattr(P.r3, "LATE_EXIT", 3)
    monkeypatch.setattr(P, "LATE", 3)
    monkeypatch.setattr(T, "SPAN", 6)
    w.halted = {("AAA", d) for d in DAYS[3:]}
    x = frame(("EV34", "AAA", DAYS[0], 1, 30))
    assert nightly(w, x, 6)[0]["open"].to_list() == [True]
    for d in DAYS[6:9]:
        w.evening(d)
    t, d, _ = w.read()
    assert t["open"].to_list() == [False] and t["x_session"].to_list() == [DAYS[2]] and t["x_flag"].to_list() == ["gone"]
    assert t["ret"][0] == pytest.approx(50 / 50.5 - 1, abs=1e-6) and d["gross"].sum() == pytest.approx(t["gross"][0] * t["usd"][0], rel=1e-6)


def test_a_price_that_came_later_completes_the_session_before(w):
    """LW-01 goes in at the close and out at the next opening, which could not be had at first."""
    w.says = {DAYS[0]: frame(("LW-01", "AAA", DAYS[0], 1, 370))}
    w.evening(DAYS[0])
    w.evening(DAYS[1])
    w.lost = {("AAA", DAYS[2])}
    w.says[DAYS[1]] = frame(("LW-01", "AAA", DAYS[1], 1, 370))
    w.evening(DAYS[1])
    w.evening(DAYS[2])
    t, _, s = w.read()
    assert t["session"].to_list() == [DAYS[0]] and "opening of AAA" in s["sessions"][str(DAYS[1])]["incomplete"]["LW-01"]
    w.lost = set()
    w.now = moment(DAYS[3])
    T.update([DAYS[2]])
    t, _, s = w.read()
    assert t["session"].to_list() == DAYS[:2] and s["sessions"][str(DAYS[1])]["incomplete"] == {}


def one_trade(x, rank=500, funds=2e-5, wide=False):
    """Priced in the small world of ``test_track``, with other ranks, spreads of the funds, or highs."""
    rows, opens, closes, bars = TT.tables(4)
    if wide:
        bars = bars.with_columns(high=pl.when(c("m") < 389).then(c("close") * 1.006).otherwise("high"), low=pl.when(c("m") < 389).then("close").otherwise("low"))
    rows = rows.with_columns(rank=pl.when(c("etf").is_null()).then(rank).otherwise(None))
    ar = pl.concat([P.ar_sums(g) for g in bars.partition_by("date")])
    last = bars.filter(c("m") == 389).select("security_id", "date", last="close")
    names = pl.DataFrame({"security_id": ["AAA"], "borrow": [0.01], "etf": [None]}, schema_overrides={"etf": pl.String})
    world = P.World(rows, opens, closes, bars, ar, last, names, pl.DataFrame({"SPY": [1e-5] * 13, "XLF": [funds] * 13}))
    with world():
        t, _ = P.priced(x, world.days[-1])
    return t.row(0, named=True)


def hedged(name, side, ratio):
    return frame(("EV34", name, TT.DAYS[0], side, 30)).with_columns(beta=pl.lit(ratio))


def test_costs_by_hand():
    """BBB is sold short at 10:00 and bought back at the close three nights later; half as much of the fund goes the other way."""
    cm = P.SPECS["EV34"].cost
    auction, fee = cm.auction_bps / 1e4, cm.fee_bps / 1e4
    t = one_trade(hedged("BBB", -1, 0.5))
    stock, fund = 21 / 19.5 - 1, 41.2 / 40.2 - 1
    assert t["gross"] == pytest.approx(-(stock - 0.5 * fund), abs=1e-6)
    assert t["cost_borrow"] == pytest.approx(0.005 * 3 / 365)  # the usual rate: nothing is known of BBB
    assert one_trade(hedged("AAA", -1, 0.5))["cost_borrow"] == pytest.approx(0.01 * 3 / 365)
    assert one_trade(hedged("AAA", 1, 0.5))["cost_borrow"] == pytest.approx(0.5 * 0.005 * 3 / 365)  # the fund is short here
    # the fund: in at its spread, out in the auction, on half the dollars
    bare = one_trade(hedged("BBB", -1, 0.0))
    assert t["cost"] - bare["cost"] == pytest.approx(0.5 * (2e-5 * cm.spread_mult + fee + auction + fee), abs=1e-9)
    assert one_trade(hedged("BBB", -1, 0.5), funds=8e-5)["cost"] - t["cost"] == pytest.approx(0.5 * 6e-5 * cm.spread_mult, abs=1e-9)


def test_a_large_stock_has_a_smaller_spread():
    assert one_trade(hedged("BBB", 1, 1.0), rank=50)["cost"] < one_trade(hedged("BBB", 1, 1.0), rank=500)["cost"] < one_trade(hedged("BBB", 1, 1.0), rank=1900)["cost"]


def test_the_price_of_a_minute_is_the_mean_of_its_high_low_and_close():
    t = one_trade(hedged("AAA", 1, 0.0), wide=True)
    assert t["px_e"] == pytest.approx(50.5 * 1.002, rel=1e-6) and t["gross"] == pytest.approx(53 / (50.5 * 1.002) - 1, abs=1e-6)


def test_the_hedge_ratio_counts():
    a, b = (one_trade(hedged("AAA", 1, q)) for q in (1.0, 2.0))
    assert a["gross"] - b["gross"] == pytest.approx(41.2 / 40.2 - 1, abs=1e-6)
