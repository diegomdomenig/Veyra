"""The lab's memory: one SQLite database that clients, workers and the supervisor share.

Everything goes through this file, so a client needs no connection to the service: it writes a
job and reads the answer. Write-ahead logging lets readers go on while one process writes;
every write is one short ``BEGIN IMMEDIATE`` transaction that waits its turn (``BUSY``
seconds), so a hundred clients queue instead of failing, and a process killed at any moment
leaves the last finished transaction. The daily P&L is kept here too, one float32 blob per
test: it is committed together with the test it belongs to, and 10,000 of them load as a
matrix in about a second.

Tables: ``ideas`` (a file sent, once per code), ``jobs`` (the queue: an
idea file or a library alpha by name), ``tests`` (one row per alpha tested, failures with
their reason included), ``pnl``, ``notes``, ``words`` (full-text search, one row per test),
``library`` (names and descriptions of the library's alphas, for the search),
``counters``, ``workers`` and ``service`` (what runs now).

A job keeps its own progress: ``left`` names the alphas of the file that are not finished, with
the number of the test when only its look-ahead checks are missing. It changes in the
transaction that stores a test, so a worker may end at any moment: whoever takes the job next
goes on where it stopped, and nothing is tested twice or forgotten.

Numbers come first. A job is ``queued``, ``running`` while its alphas are tested, and ``to check``
when it has all its numbers and look-ahead checks are left: those go behind every queued job, one
alpha at a time (``checking``), so that the next numbers never wait for more than one check. Then it
is ``done``, or ``failed`` when none of its alphas has a result.

What is stored of a test are facts. Its verdict rests on the luck bar too, which rises with every
idea, and on whether its neighbours have turned out to see the future: so it is made when somebody
asks (``_judge``), and the first test and the last are held against the same bar.

Imports nothing heavy: ``veyra lab search`` must answer in well under a second.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import logging
import os
import re
import sqlite3
import time
from collections.abc import Callable, Iterator
from datetime import datetime
from pathlib import Path

from veyra import config
from veyra.lab import answer, guard
from veyra.research import slots

log = logging.getLogger("veyra.lab.store")

BUSY = 60.0  # seconds a write waits for its turn
VERSION = 4  # of the tables below: a database of another layout is refused
MAX_ATTEMPTS = 3  # tries of a job that may have brought down its worker or the memory
MAX_RETURNS = 10  # times a job may come back that did nothing wrong
WAIT = 60.0  # seconds before a job that ran short of memory is tried again; then four times that
LATE = 300.0  # seconds after which a check goes before new numbers, when there is another worker for these
AHEAD = ("queued", "running")  # states of a job whose numbers are not all there yet
ALIVE = 15.0  # seconds without a sign of life after which we ask whether the service exists
LOCK = "lab_service.lock"  # held by the service as long as it lives
WAL_LIMIT = 64 << 20  # bytes the write-ahead log keeps on disk once it is empty again
ERROR = 2000  # characters of an error that are kept

# what a list of tests shows of each (``result`` only for the verdict)
LINE = ("t.id, t.source, t.name, t.author, t.created, t.at, t.sharpe, t.t, t.error, t.thesis, "
        "t.status, t.result")  # fmt: skip
# ``n`` is a repeat of ``t``: the same configuration, from whatever file, or the same alpha of a file
REPEAT = "(n.config = t.config OR (n.idea IS t.idea AND n.name = t.name))"
NEWEST = f"NOT EXISTS (SELECT 1 FROM tests n WHERE n.id > t.id AND {REPEAT})"

SCHEMA = """
CREATE TABLE ideas (
  id INTEGER PRIMARY KEY, hash TEXT UNIQUE, created TEXT, author TEXT, file TEXT, code TEXT);
CREATE TABLE jobs (
  id INTEGER PRIMARY KEY, created TEXT, author TEXT, idea INTEGER, alpha TEXT,
  leak INTEGER, again INTEGER, state TEXT DEFAULT 'queued', worker INTEGER,
  started REAL, finished REAL, attempts INTEGER DEFAULT 0, tests TEXT DEFAULT '[]', error TEXT,
  left TEXT, kinds TEXT, after REAL DEFAULT 0, returns INTEGER DEFAULT 0);
CREATE INDEX jobs_state ON jobs (state, id);
CREATE TABLE tests (
  id INTEGER PRIMARY KEY, job INTEGER, idea INTEGER, source TEXT, created TEXT, author TEXT,
  name TEXT, at TEXT, family TEXT DEFAULT '', thesis TEXT DEFAULT '', data TEXT DEFAULT '', status TEXT,
  error TEXT,
  config TEXT, panel TEXT, suspect INTEGER DEFAULT 0, sharpe REAL, t REAL, sharpe_best REAL,
  result TEXT);
CREATE INDEX tests_config ON tests (config, status);
CREATE INDEX tests_idea ON tests (idea, name);
CREATE INDEX tests_suspect ON tests (suspect) WHERE suspect;
CREATE TABLE pnl (test INTEGER PRIMARY KEY, axis TEXT, gross_h0 BLOB, gross_best BLOB);
CREATE TABLE axes (axis TEXT PRIMARY KEY, days BLOB);
CREATE TABLE notes (id INTEGER PRIMARY KEY, test INTEGER, created TEXT, author TEXT, text TEXT);
CREATE TABLE counters (key TEXT PRIMARY KEY, n INTEGER);
CREATE TABLE workers (
  pid INTEGER PRIMARY KEY, started REAL, job INTEGER, alpha TEXT, stage TEXT, since REAL,
  done INTEGER DEFAULT 0, private_gb REAL);
CREATE TABLE service (
  id INTEGER PRIMARY KEY CHECK (id = 1), pid INTEGER, started REAL, seen REAL, target INTEGER,
  state TEXT, stop INTEGER DEFAULT 0, hold INTEGER DEFAULT 0);
CREATE VIRTUAL TABLE words USING fts5 (name, thesis, data, notes, more);
CREATE VIRTUAL TABLE library USING fts5 (name, family, thesis, at UNINDEXED, sharpe UNINDEXED);
"""


def lab_dir() -> Path:
    """``lab/`` under ``panel.research_dir()``, computed here because importing the panel
    module takes longer than a client may take; ``VEYRA_LAB_DIR`` names another folder."""
    if other := os.environ.get("VEYRA_LAB_DIR"):
        return Path(other)
    base = config.DATA_DIR / "research"
    size = config.UNIVERSE_SIZE
    return (base if size == 1000 else base / f"u{size}") / "lab"


def now(ago: float = 0.0) -> str:
    """The time, or that of ``ago`` seconds before, as ``created`` holds it."""
    return datetime.fromtimestamp(time.time() - ago, config.NY).isoformat(timespec="seconds")


def clean(x):
    """Text that the database can hold: half of an emoji (a lone surrogate) becomes "?"."""
    return x.encode("utf-8", "replace").decode() if isinstance(x, str) else x


def short(error: str | None) -> str | None:
    """The beginning of an error that is too long to keep."""
    return f"{error[:ERROR]} ..." if error and len(error) > ERROR else error


def _checks_left(left: str | None) -> bool:
    """Whether all that a job has left are look-ahead checks."""
    tests = json.loads(left or "{}").values()
    return bool(tests) and None not in tests


class Store:
    """One connection to the database (made on first use). Not to be shared by threads."""

    def __init__(self, path: Path | None = None):
        self.path = Path(path) if path else lab_dir() / "lab.sqlite"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.path, timeout=BUSY, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA synchronous = NORMAL")  # a killed process loses nothing
        self.db.execute(f"PRAGMA journal_size_limit = {WAL_LIMIT}")
        if self._version() != VERSION:
            self._create()

    def _version(self) -> int:
        return self.db.execute("PRAGMA user_version").fetchone()[0]

    def _create(self) -> None:
        end = time.monotonic() + BUSY
        while True:  # switching to WAL does not wait for other connections by itself
            try:
                self.db.execute("PRAGMA journal_mode = WAL")
                break
            except sqlite3.OperationalError:
                if time.monotonic() > end:
                    raise
                time.sleep(0.05)
        with self.write():
            if (v := self._version()) == VERSION:
                return  # another process made it meanwhile
            if v:
                raise RuntimeError(f"{self.path} has layout {v}, this code expects {VERSION}")
            for statement in SCHEMA.split(";\n"):
                if statement.strip():
                    self.db.execute(statement)
            # which database this is: files derived from it carry the number in their name
            self.db.execute("INSERT OR IGNORE INTO counters VALUES ('born', ?)", (time.time_ns(),))
            self.db.execute(f"PRAGMA user_version = {VERSION}")

    def close(self) -> None:
        self.db.close()

    @contextlib.contextmanager
    def write(self) -> Iterator[None]:
        """One transaction: all of it is stored, or nothing."""
        self.db.execute("BEGIN IMMEDIATE")
        try:
            yield
        except BaseException:
            self.db.execute("ROLLBACK")
            raise
        self.db.execute("COMMIT")

    def rows(self, sql: str, *args) -> list[dict]:
        return [dict(r) for r in self.db.execute(sql, args)]

    def row(self, sql: str, *args) -> dict | None:
        r = self.db.execute(sql, args).fetchone()
        return dict(r) if r is not None else None

    # ------------------------------------------------------------------- the queue

    def submit(self, code: str, author: str, file: str = "", leak: bool = False,
               again: bool = False) -> int:  # fmt: skip
        """Queue an idea file; the job's number. The same code is stored once."""
        h = hashlib.sha256(code.encode()).hexdigest()
        with self.write():
            self.db.execute(
                "INSERT OR IGNORE INTO ideas (hash, created, author, file, code) VALUES (?,?,?,?,?)",
                (h, now(), clean(author), clean(file), code),
            )
            idea = self.db.execute("SELECT id FROM ideas WHERE hash = ?", (h,)).fetchone()[0]
            return self._queue(author, leak, again, idea=idea)

    def submit_name(self, alpha: str, author: str, leak: bool = False, again: bool = False) -> int:
        """Queue an alpha of the library; the job's number."""
        with self.write():
            return self._queue(author, leak, again, alpha=alpha)

    def _queue(self, author, leak, again, idea=None, alpha=None) -> int:
        return self.db.execute(
            "INSERT INTO jobs (created, author, idea, alpha, leak, again) VALUES (?,?,?,?,?,?)",
            (now(), clean(author), idea, clean(alpha), int(leak), int(again)),
        ).lastrowid

    def claim(self, pid: int, fits: Callable[[int], bool] = lambda test: True) -> dict | None:
        """The next job, now this worker's; None when nothing waits: the oldest one without its
        numbers, else the oldest with a check left, when nobody is checking. Of its alphas the one
        with the highest Sharpe ratio is checked (``check`` of the job: its name and test), if it
        ``fits`` into the memory there is."""
        if self._next(fits) is None:
            return None
        with self.write():
            job = self._next(fits)
            if job is None:  # another worker was faster
                return None
            t, check = time.time(), job["check"]
            self.db.execute(
                "UPDATE jobs SET state = ?, worker = ?, started = ?, error = NULL, "
                "attempts = attempts + 1 WHERE id = ?",
                ("checking" if check else "running", pid, t, job["id"]),
            )
            self.db.execute(
                "UPDATE workers SET job = ?, alpha = ?, stage = 'load', since = ? WHERE pid = ?",
                (job["id"], check and check[0], t, pid),
            )
        return job

    def _next(self, fits: Callable[[int], bool]) -> dict | None:
        t = time.time()
        waiting = "SELECT * FROM jobs WHERE state = ? AND after <= ? ORDER BY "
        job = self.row(f"{waiting} id LIMIT 1", "queued", t)
        if job:
            job["check"] = None
            others = self.row("SELECT COUNT(*) n FROM workers WHERE stage != 'start'")["n"] > 1
            if not others or not self.row(f"{waiting} id LIMIT 1", "to check", t - LATE):
                return job
        if self.row("SELECT id FROM jobs WHERE state = 'checking'"):
            return job
        for j in self.rows(f"{waiting} after, id LIMIT 5", "to check", t):
            best = self._promising(j)
            if fits(best[1]):
                return j | {"check": best}
        return job

    def _promising(self, job: dict) -> tuple[str, int]:
        """(name, test) of the alpha with the highest Sharpe ratio among those left to check."""
        left = {test: name for name, test in json.loads(job["left"]).items()}
        ids = ", ".join(map(str, left))
        best = self.row(f"SELECT id FROM tests WHERE id IN ({ids}) ORDER BY sharpe DESC, id LIMIT 1")
        return left[best["id"]], best["id"]

    def needs(self, test: int) -> float | None:
        """GB a worker held at most in earlier look-ahead checks of this idea file, or, when there
        was none, in the last ones of the same author, whose ideas mostly read the same tables."""
        for like in ("idea = (SELECT idea FROM tests WHERE id = ?1)",
                     "id > ?1 - 300 AND author = (SELECT author FROM tests WHERE id = ?1)"):  # fmt: skip
            gb = self.row(f"SELECT MAX(gb) gb FROM (SELECT json_extract(result, '$.check.gb') gb FROM tests "
                          f"WHERE {like} AND status = 'ok' AND gb > 0 ORDER BY id DESC LIMIT 10)", test)["gb"]  # fmt: skip
            if gb:
                return gb
        return None

    def too_little(self, test: int, gb: float) -> None:
        """A look-ahead check of ``test`` ran out of memory: it needs ``gb`` at least (``needs``)."""
        with self.write():
            self.db.execute("UPDATE tests SET result = json_set(result, '$.check', json_object('gb', ?)) "
                            "WHERE id = ?", (gb, test))  # fmt: skip

    def loaded(self, job: int, kinds: dict[str, str]) -> dict[str, int | None]:
        """The alphas of the job's file still to do, as said at the top; all of ``kinds`` (name:
        auction) when the job is new."""
        with self.write():
            left = self.row("SELECT left FROM jobs WHERE id = ?", job)["left"]
            if left is None:
                left = json.dumps(dict.fromkeys(kinds))
                self.db.execute("UPDATE jobs SET left = ?, kinds = ? WHERE id = ?",
                                (left, json.dumps(kinds), job))  # fmt: skip
        return json.loads(left)

    def tested(self, job: int, name: str, test: int, check: bool = False) -> None:
        """The job's alpha ``name`` has its answer; with ``check`` the look-ahead checks follow."""
        with self.write():
            self._tested(job, name, test, check)
            if check:  # (also of a test that a job before this one left unchecked)
                r = json.loads(self.row("SELECT result FROM tests WHERE id = ?", test)["result"])
                r["lookahead"]["pending"] = True
                self._judged(test, r)

    def _tested(self, job: int, name: str, test: int, check: bool) -> None:
        j = self.job(job)
        left = json.loads(j["left"] or "{}")
        left.pop(name, None)
        if check:
            left[name] = test
        tests = j["tests"] + [test] * (test not in j["tests"])
        self.db.execute("UPDATE jobs SET left = ?, tests = ? WHERE id = ?",
                        (json.dumps(left), json.dumps(tests), job))  # fmt: skip

    def finish(self, job: int, error: str | None = None) -> None:
        """The worker is through with the job: it is done when one of its alphas has a result, else it
        failed (``error``). With checks left it goes behind the jobs that want numbers."""
        with self.write():
            j = self.row("SELECT * FROM jobs WHERE id = ?", job)
            if error is None and _checks_left(j["left"]):
                self._back(j, attempts=0)
            else:
                self._finish(job, error)

    def _finish(self, job: int, error: str | None = None) -> None:
        self.db.execute(
            "UPDATE jobs SET finished = ?, error = ?, state = CASE WHEN EXISTS ("
            "SELECT 1 FROM tests WHERE status = 'ok' AND id IN (SELECT value FROM json_each(jobs.tests))"
            ") THEN 'done' ELSE 'failed' END WHERE id = ?",
            (time.time(), clean(short(error)), job),
        )
        self.db.execute(
            "UPDATE workers SET job = NULL, alpha = NULL, stage = 'idle', since = ?, "
            "done = done + 1 WHERE job = ?", (time.time(), job),
        )  # fmt: skip

    def requeue(self, job: int, why: str, blame: bool = False, wait: bool = False,
                forget: int | None = None) -> None:  # fmt: skip
        """Back to the queue: its worker ended and the job is not known to be the cause. With
        ``blame`` it may be, and after ``MAX_ATTEMPTS`` of these the alpha it was on fails, and the
        others of the file are tried without it; without, the job fails after ``MAX_RETURNS``.
        ``wait``: not at once, the PC is short of memory. ``forget``: a test of the job that is to be
        done anew; until then its check counts as stopped."""
        with self.write():
            j = self.row("SELECT * FROM jobs WHERE id = ? AND state IN ('running', 'checking')", job)
            if j is None:
                return
            left = json.loads(j["left"] or "{}")
            for name in [n for n, t in left.items() if t == forget and forget is not None]:
                self._close(j, name, forget, why)
                left[name] = None
                tests = [t for t in json.loads(j["tests"]) if t != forget]
                j |= {"left": json.dumps(left), "tests": json.dumps(tests)}
                self.db.execute("UPDATE jobs SET left = ?, tests = ? WHERE id = ?",
                                (j["left"], j["tests"], job))  # fmt: skip
            if blame and j["attempts"] >= MAX_ATTEMPTS:
                self._blame(j, f"{why} ({j['attempts']} attempts)")
            elif not blame and j["returns"] >= MAX_RETURNS:
                self._give_up(j, f"{why} (for the {MAX_RETURNS + 1}th time)")
            else:
                delay = wait * WAIT * 4 ** (j["attempts"] - 1)
                self._back(j, delay, attempts=j["attempts"] - (not blame),
                           returns=j["returns"] + (not blame))  # fmt: skip

    def _blame(self, j: dict, why: str) -> None:
        """The alpha that the job's worker was on fails; the rest of the file goes back to the
        queue as if new. While the file was loaded, all of it fails."""
        left = json.loads(j["left"] or "{}")
        on = (self.row("SELECT alpha FROM workers WHERE job = ?", j["id"]) or {}).get("alpha")
        if on not in left:
            self._give_up(j, why)
            return
        self._close(j, on, left.pop(on), why)
        if left:
            self._back(j, attempts=0)
        else:
            self._finish(j["id"], why)

    def _back(self, j: dict, delay: float = 0.0, **changes: int) -> None:
        left = self.row("SELECT left FROM jobs WHERE id = ?", j["id"])["left"]
        new = {"state": "to check" if _checks_left(left) else "queued", "worker": None,
               "after": time.time() + delay} | changes  # fmt: skip
        self.db.execute(f"UPDATE jobs SET {', '.join(f'{k} = ?' for k in new)} WHERE id = ?",
                        (*new.values(), j["id"]))  # fmt: skip
        self.db.execute("UPDATE workers SET job = NULL, alpha = NULL, stage = 'idle' WHERE job = ?",
                        (j["id"],))  # fmt: skip

    def lost(self, job: int, alpha: str | None, why: str, stage: str) -> None:
        """The worker was stopped or died at ``stage`` of ``job``: record the alpha it was on as
        failed (during its look-ahead checks its test is already stored, and stands). The rest
        of the file goes back to the queue, unless this happened ``MAX_ATTEMPTS`` times."""
        with self.write():
            j = self.row("SELECT * FROM jobs WHERE id = ? AND state IN ('running', 'checking')", job)
            if j is None:
                return
            left = json.loads(j["left"]) if j["left"] else None
            if left is None or alpha is None:  # while loading the file
                self._give_up(j, why)
                return
            if alpha in left and (left[alpha] is None or stage.startswith("look-ahead")):
                self._close(j, alpha, left.pop(alpha), why)
            if not left:
                self._finish(job, why)
            elif j["attempts"] < MAX_ATTEMPTS:
                self._back(j)
            else:
                j["left"] = json.dumps(left)
                self._give_up(j, f"not tested: workers on this file were stopped or died "
                                 f"{j['attempts']} times, the last time: {why}")  # fmt: skip

    def _give_up(self, j: dict, why: str) -> None:
        """Everything the job has left fails because of ``why``."""
        for name, test in (json.loads(j["left"] or "{}") or {None: None}).items():
            self._close(j, name, test, why)
        self._finish(j["id"], why)

    def _close(self, j: dict, name: str | None, test: int | None, why: str) -> None:
        if test is None:
            self._failed(j, name, why)
            return
        r = json.loads(self.row("SELECT result FROM tests WHERE id = ?", test)["result"])
        r["lookahead"]["stopped"] = clean(short(why))
        r["lookahead"].pop("pending", None)
        self._judged(test, r)
        self._tested(j["id"], name, test, check=False)

    def abandon(self, job: int, why: str) -> None:
        """End a job whose failure cannot even be recorded, so that nobody waits for it."""
        with self.write():
            self.db.execute("UPDATE jobs SET state = 'failed', finished = ?, error = ? WHERE id = ?",
                            (time.time(), clean(short(why)), job))  # fmt: skip

    def orphans(self) -> int:
        """Jobs left running by a service that is gone go back to the queue (call it holding
        the service's lock)."""
        jobs = [r["id"] for r in self.rows("SELECT id FROM jobs WHERE state IN ('running', 'checking')")]
        for j in jobs:
            why = "the service died while it ran"
            try:
                self.requeue(j, why, blame=True)
            except Exception:  # one bad job must not keep the service from starting
                log.exception("job %d is given up", j)
                self.abandon(j, why)
        with self.write():
            self.db.execute("DELETE FROM workers")
        return len(jobs)

    # ------------------------------------------------------------------- results

    def known(self, config_: str, panel: str) -> int | None:
        """The finished test of the same configuration on the same panel."""
        r = self.row("SELECT id FROM tests WHERE config = ? AND panel = ? AND status = 'ok' "
                     "ORDER BY id DESC LIMIT 1", config_, panel)  # fmt: skip
        return r and r["id"]

    def failed(self, job: dict, alpha: str | None, error: str) -> int:
        """Record that a job's alpha (None: the whole file) could not be tested, and why."""
        with self.write():
            return self._failed(job, alpha, error)

    def _failed(self, job: dict, alpha: str | None, error: str) -> int:
        idea = self.row("SELECT * FROM ideas WHERE id = ?", job["idea"]) or {"code": "", "file": ""}
        try:
            thesis, data = guard.describe(idea["code"])
        except Exception:  # whatever is wrong with the file: its failure must be recorded
            thesis = data = ""
        kinds = json.loads(self.row("SELECT kinds FROM jobs WHERE id = ?", job["id"])["kinds"] or "{}")
        i = self._insert(
            {"job": job["id"], "idea": job["idea"], "author": job["author"], "at": kinds.get(alpha),
             "name": alpha or job["alpha"] or idea["file"] or f"job {job['id']}",
             "source": "library" if job["alpha"] else "lab", "thesis": thesis, "data": data,
             "status": "failed", "error": short(error)}
        )  # fmt: skip
        self._tested(job["id"], alpha, i, check=False)
        return i

    def _insert(self, test: dict) -> int:
        test = {"created": now()} | {k: clean(v) for k, v in test.items()}
        i = self.db.execute(
            f"INSERT INTO tests ({', '.join(test)}) VALUES ({', '.join('?' * len(test))})",
            tuple(test.values()),
        ).lastrowid
        failed = "failed" if test["status"] == "failed" else ""
        words = f"{failed} {test.get('error') or ''} {test.get('family') or ''}"
        notes = " ".join(n["text"] for n in self._notes(i))  # of earlier tests of the same
        self.db.execute(
            "INSERT INTO words (rowid, name, thesis, data, notes, more) VALUES (?,?,?,?,?,?)",
            (i, test["name"], test["thesis"], test["data"], notes, words),
        )
        return i

    def add_test(self, test: dict, days, gross_h0, gross_best, check: bool = False) -> int:
        """Store a finished test with its daily gross P&L (arrays over ``days``). ``check``: its
        look-ahead checks follow."""
        d = days.astype("datetime64[D]").astype("int64").tobytes()
        axis = hashlib.sha1(d).hexdigest()[:12]
        with self.write():
            i = self._insert(test)
            self.db.execute("INSERT OR IGNORE INTO axes VALUES (?, ?)", (axis, d))
            self.db.execute(
                "INSERT INTO pnl VALUES (?, ?, ?, ?)",
                (i, axis, *(x.astype("float32").tobytes() for x in (gross_h0, gross_best))),
            )
            if self.job(test["job"]):
                self._tested(test["job"], test["name"], i, check)
        return i

    def update_result(self, test: int, result: dict) -> None:
        """Replace the result of a test once its look-ahead checks are done."""
        with self.write():
            self._judged(test, result)

    def _judged(self, test: int, result: dict) -> None:
        found = answer.suspected(result)
        self.db.execute("UPDATE tests SET result = ?, suspect = ? WHERE id = ?",
                        (json.dumps(result), found, test))  # fmt: skip
        if found:
            self.db.execute("UPDATE words SET more = more || ' look-ahead suspected' "
                            "WHERE rowid = ?", (test,))  # fmt: skip

    def pnl(self, days, at: str = "close", after: int = 0, limit: int = 1000
            ) -> tuple[list[int], object]:  # fmt: skip
        """(tests, matrix): the daily gross P&L (float32, one row per test, no smoothing) of
        the lab's own ideas traded at the auction ``at`` and numbered above ``after``, on the
        sessions ``days``; the first ``limit`` of them."""
        import numpy as np

        d = days.astype("datetime64[D]").astype("int64").tobytes()
        axis = hashlib.sha1(d).hexdigest()[:12]
        got = self.rows(
            "SELECT t.id, p.gross_h0 FROM pnl p JOIN tests t ON t.id = p.test WHERE p.test > ? "
            "AND p.axis = ? AND t.at = ? AND t.source = 'lab' ORDER BY p.test LIMIT ?",
            after, axis, at, limit,
        )  # fmt: skip
        x = np.frombuffer(b"".join(r["gross_h0"] for r in got), dtype=np.float32)
        return [r["id"] for r in got], x.reshape(len(got), len(days))

    def test(self, i: int) -> dict | None:
        """A test with its code, its ``verdict`` of today and the ``luck`` it rests on, the notes on it
        and its repeats, and its ``twin``, the last test of the same idea at the other auction (None
        without one); ``result`` decoded."""
        t = self.row("SELECT t.*, i.code, i.file FROM tests t LEFT JOIN ideas i "
                     "ON i.id = t.idea WHERE t.id = ?", i)  # fmt: skip
        if t is not None:
            twin = self.rows(
                f"SELECT {LINE} FROM tests t WHERE t.config = ? AND t.status = 'ok' "
                "ORDER BY t.id DESC LIMIT 1", guard.twin(t["config"]),
            ) if t["config"] else []  # fmt: skip
            t["luck"] = self.luck()
            self._judge([t, *twin], t["luck"])
            t["twin"] = self._lines(twin)[0] if twin else None
            t["notes"] = self._notes(i)
        return t

    def _notes(self, i: int) -> list[dict]:
        return self.rows("SELECT o.created, o.author, o.text FROM notes o JOIN tests n ON n.id = o.test "
                         f"JOIN tests t ON t.id = ? WHERE {REPEAT} ORDER BY o.id", i)  # fmt: skip

    def luck(self) -> dict:
        """Today's luck bar, for the ideas of the lab and the library together (``bar``) and for the
        lab's alone (``bar_lab``), with the numbers behind it."""
        c = self.count()
        return {k: c[k] for k in ("ideas", "library")} | {
            "bar": answer.luck_bar(c["ideas"] + c["library"], c["sessions"]),
            "bar_lab": answer.luck_bar(c["ideas"], c["sessions"]),
        }

    def _judge(self, tests: list[dict], luck: dict | None = None) -> None:
        """Decode the results and put the ``verdict`` of today and the Sharpe ratios of the
        ``periods`` beside them."""
        luck = luck or self.luck()
        near = set()
        for t in tests:
            t["result"] = json.loads(t["result"]) if t["result"] else None
            near |= {n["id"] for n in (t["result"] or {}).get("nearest", ()) if n["id"]}
        ids = ", ".join(map(str, sorted(near)))
        bad = {r["id"] for r in self.rows(f"SELECT id FROM tests WHERE suspect AND id IN ({ids})")}
        for t in tests:
            pnl = self.row("SELECT days, gross_h0 FROM pnl JOIN axes USING (axis) WHERE test = ?", t["id"])
            t["periods"] = answer.by_period(pnl["days"], pnl["gross_h0"]) if pnl else {}
            for n in (t["result"] or {}).get("nearest", ()):
                n["suspect"] = n["id"] in bad
            t["verdict"] = (answer.verdict(t["result"], luck["bar"]) if t["result"]
                            else "failed" if t["status"] == "failed" else "")  # fmt: skip

    def _lines(self, rows: list[dict]) -> list[dict]:
        """Judged tests as lines of a list: without their results."""
        return [{k: v for k, v in r.items() if k not in ("result", "status")} for r in rows]

    def job(self, i: int) -> dict | None:
        j = self.row("SELECT * FROM jobs WHERE id = ?", i)
        if j is not None:
            j["tests"] = json.loads(j["tests"])
        return j

    # ------------------------------------------------------------------- knowledge

    def note(self, test: int, text: str, author: str) -> None:
        with self.write():
            if self.row("SELECT id FROM tests WHERE id = ?", test) is None:
                raise KeyError(f"no test {test}")
            self.db.execute("INSERT INTO notes (test, created, author, text) VALUES (?,?,?,?)",
                            (test, now(), clean(author), clean(text)))  # fmt: skip
            self.db.execute(
                "UPDATE words SET notes = notes || ' ' || ? WHERE rowid IN (SELECT n.id FROM tests n "
                f"JOIN tests t ON t.id = ? WHERE {REPEAT})", (clean(text), test),
            )  # fmt: skip

    def search(self, text: str, limit: int = 20, at: str = "") -> list[dict]:
        """Tests whose name, thesis, data, notes, family or error hold all the words (word
        beginnings count), best match first; when none holds them all, those that hold some. Of
        repeats only the newest. ``at``: only those traded at this auction (so below)."""
        found = self._match(
            f"SELECT {LINE} FROM words w JOIN tests t ON t.id = w.rowid WHERE words MATCH ? "
            f"AND ? IN ('', t.at) AND {NEWEST} ORDER BY bm25(words, 4, 2, 2, 2, 1), t.id DESC LIMIT ?",
            text, limit, at,
        )  # fmt: skip
        self._judge(found)
        return self._lines(found)

    def search_library(self, text: str, limit: int = 20, at: str = "") -> list[dict]:
        """The same among the alphas of the library: their Sharpe is that of the lab's window."""
        return self._match(
            "SELECT NULL id, 'library' source, name, 'library' author, '' created, at, '' verdict, "
            "sharpe, NULL t, NULL error, thesis FROM library WHERE library MATCH ? "
            "AND ? IN ('', at) ORDER BY bm25(library, 4, 1, 2), name LIMIT ?", text, limit, at,
        )  # fmt: skip

    def _match(self, sql: str, text: str, limit: int, at: str) -> list[dict]:
        words = re.findall(r"\w+", clean(text))
        for how in (" ", " OR ") if words else ():
            if hit := self.rows(sql, how.join(f'"{x}"*' for x in words), at, limit):
                return hit
        return []

    def set_library(self, alphas: list[tuple[str, str, str, str, float | None]]) -> None:
        """(name, family, description, auction, Sharpe) of every alpha of the library."""
        state = int(hashlib.sha1(json.dumps(alphas).encode()).hexdigest()[:12], 16)
        if self.counter("library_text") != state:
            with self.write():
                self.db.execute("DELETE FROM library")
                self.db.executemany(
                    "INSERT INTO library (name, family, thesis, at, sharpe) VALUES (?,?,?,?,?)",
                    [tuple(map(clean, x)) for x in alphas],
                )
            self.set_counter("library_text", state)

    def top(self, family: str = "", data: str = "", limit: int = 20, at: str = "") -> list[dict]:
        """The best tests by gross Sharpe without smoothing, the latest of each
        configuration, without those whose look-ahead check found something."""
        best = self.rows(
            f"SELECT {LINE} FROM tests t WHERE t.id IN (SELECT MAX(id) FROM tests "
            "WHERE status = 'ok' GROUP BY config) AND NOT t.suspect "
            "AND (? = '' OR t.family = ? COLLATE NOCASE) AND instr(lower(t.data), lower(?)) > 0 "
            "AND ? IN ('', t.at) ORDER BY t.sharpe DESC LIMIT ?", family, family, data, at, limit,
        )  # fmt: skip
        self._judge(best)
        return self._lines(best)

    def count(self) -> dict:
        """How many tests so far. ``ideas``: distinct configurations of the lab that gave a
        result, of which ``close`` and ``open`` at each auction; ``library``: those of the
        library in its trial registry."""
        one = lambda sql, *args: self.db.execute(sql, args).fetchone()[0]  # noqa: E731
        ideas = {at: one("SELECT COUNT(DISTINCT config) FROM tests WHERE status = 'ok' "
                         "AND source = 'lab' AND at = ?", at) for at in ("close", "open")}  # fmt: skip
        return {
            "tests": one("SELECT COUNT(*) FROM tests"),
            "failed": one("SELECT COUNT(*) FROM tests WHERE status = 'failed'"),
            "ideas": sum(ideas.values()), **ideas,
            "library": self.counter("library"),
            "sessions": self.counter("sessions"),
            "queued": one("SELECT COUNT(*) FROM jobs WHERE state = 'queued'"),
            "running": one("SELECT COUNT(*) FROM jobs WHERE state = 'running'"),
            "checks": one("SELECT COUNT(*) FROM jobs, json_each(jobs.left) "
                          "WHERE state IN ('to check', 'checking')"),
        }  # fmt: skip

    def counter(self, key: str) -> int:
        r = self.db.execute("SELECT n FROM counters WHERE key = ?", (key,)).fetchone()
        return r[0] if r else 0

    def set_counter(self, key: str, n: int) -> None:
        if self.counter(key) != n:
            with self.write():
                self.db.execute("INSERT OR REPLACE INTO counters VALUES (?, ?)", (key, n))

    # ------------------------------------------------------------------- what runs now

    def register(self, pid: int) -> None:
        with self.write():
            self.db.execute(
                "INSERT OR IGNORE INTO workers (pid, started, stage, since) VALUES (?,?,'start',?)",
                (pid, time.time(), time.time()),
            )

    def stage(self, pid: int, stage: str, alpha: str | None = None) -> None:
        t = time.time()
        with self.write():
            self.db.execute(
                "INSERT INTO workers (pid, started, stage, alpha, since) VALUES (?,?,?,?,?) "
                "ON CONFLICT (pid) DO UPDATE SET stage = excluded.stage, alpha = excluded.alpha, "
                "since = excluded.since", (pid, t, stage, alpha, t),
            )  # fmt: skip

    def service(self) -> dict | None:
        """The service's own row, with ``alive``; None when it never ran. A service that waits
        behind a long write, or that slept with the PC, gives no sign of life but has its lock."""
        s = self.row("SELECT * FROM service")
        if s is not None:
            s["alive"] = s["state"] != "stopped" and (time.time() - s["seen"] < ALIVE or _locked())
        return s


def _locked() -> bool:
    """Whether a service holds its lock."""
    with slots._open(slots.LOCK_DIR / LOCK) as fh:
        if not slots._try_lock(fh):
            return True
        slots._unlock(fh)
        return False
