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
``counters``, ``workers`` and ``service`` (what runs now).

Imports nothing heavy: ``veyra lab search`` must answer in well under a second.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import re
import sqlite3
import time
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path

from veyra import config
from veyra.lab import guard

BUSY = 60.0  # seconds a write waits for its turn
VERSION = 1
MAX_ATTEMPTS = 3  # tries of a job that may have brought down the service or the memory
ALIVE = 15.0  # seconds since its last sign of life after which the service counts as gone

# what a list of tests shows of each
LINE = "t.id, t.name, t.author, t.created, t.verdict, t.sharpe, t.t, t.error, t.thesis"

SCHEMA = """
CREATE TABLE ideas (
  id INTEGER PRIMARY KEY, hash TEXT UNIQUE, created TEXT, author TEXT, file TEXT, code TEXT);
CREATE TABLE jobs (
  id INTEGER PRIMARY KEY, created TEXT, author TEXT, idea INTEGER, alpha TEXT,
  leak INTEGER, again INTEGER, state TEXT DEFAULT 'queued', worker INTEGER,
  started REAL, finished REAL, attempts INTEGER DEFAULT 0, tests TEXT DEFAULT '[]', error TEXT);
CREATE INDEX jobs_state ON jobs (state, id);
CREATE TABLE tests (
  id INTEGER PRIMARY KEY, job INTEGER, idea INTEGER, source TEXT, created TEXT, author TEXT,
  name TEXT, family TEXT DEFAULT '', thesis TEXT DEFAULT '', data TEXT DEFAULT '', status TEXT,
  error TEXT,
  config TEXT, panel TEXT, verdict TEXT, sharpe REAL, t REAL, sharpe_best REAL, result TEXT);
CREATE INDEX tests_config ON tests (config, status);
CREATE TABLE pnl (test INTEGER PRIMARY KEY, axis TEXT, gross_h0 BLOB, gross_best BLOB);
CREATE TABLE axes (axis TEXT PRIMARY KEY, days BLOB);
CREATE TABLE notes (id INTEGER PRIMARY KEY, test INTEGER, created TEXT, author TEXT, text TEXT);
CREATE TABLE counters (key TEXT PRIMARY KEY, n INTEGER);
CREATE TABLE workers (
  pid INTEGER PRIMARY KEY, started REAL, job INTEGER, alpha TEXT, stage TEXT, since REAL,
  done INTEGER DEFAULT 0, private_gb REAL);
CREATE TABLE service (
  id INTEGER PRIMARY KEY CHECK (id = 1), pid INTEGER, started REAL, seen REAL, target INTEGER,
  state TEXT, stop INTEGER DEFAULT 0);
CREATE VIRTUAL TABLE words USING fts5 (name, thesis, data, notes, verdict);
"""


def lab_dir() -> Path:
    """``lab/`` under ``panel.research_dir()``, computed here because importing the panel
    module takes longer than a client may take."""
    base = config.DATA_DIR / "research"
    size = config.UNIVERSE_SIZE
    return (base if size == 1000 else base / f"u{size}") / "lab"


def now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


class Store:
    """One connection to the database (made on first use). Not to be shared by threads."""

    def __init__(self, path: Path | None = None):
        self.path = Path(path) if path else lab_dir() / "lab.sqlite"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.path, timeout=BUSY, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA synchronous = NORMAL")  # a killed process loses nothing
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
                (h, now(), author, file, code),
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
            (now(), author, idea, alpha, int(leak), int(again)),
        ).lastrowid

    def claim(self, pid: int) -> dict | None:
        """The oldest waiting job, now this worker's; None when nothing waits."""
        if not self.db.execute("SELECT 1 FROM jobs WHERE state = 'queued' LIMIT 1").fetchone():
            return None
        with self.write():
            job = self.row("SELECT * FROM jobs WHERE state = 'queued' ORDER BY id LIMIT 1")
            if job is None:  # another worker was faster
                return None
            t = time.time()
            self.db.execute(
                "UPDATE jobs SET state = 'running', worker = ?, started = ?, error = NULL, "
                "attempts = attempts + 1 WHERE id = ?", (pid, t, job["id"]),
            )  # fmt: skip
            self.db.execute(
                "UPDATE workers SET job = ?, alpha = NULL, stage = 'load', since = ? WHERE pid = ?",
                (job["id"], t, pid),
            )
        return job

    def finish(self, job: int, tests: list[int], error: str | None = None) -> None:
        """The job's answer is ready: the tests it made (or found), or why there is none."""
        with self.write():
            self._finish(job, tests, error)

    def _finish(self, job: int, tests: list[int], error: str | None) -> None:
        self.db.execute(
            "UPDATE jobs SET state = ?, finished = ?, tests = ?, error = ? WHERE id = ?",
            ("failed" if error else "done", time.time(), json.dumps(tests), error, job),
        )
        self.db.execute(
            "UPDATE workers SET job = NULL, alpha = NULL, stage = 'idle', since = ?, "
            "done = done + 1 WHERE job = ?", (time.time(), job),
        )  # fmt: skip

    def requeue(self, job: int, why: str, blame: bool = False) -> None:
        """Back to the queue: its worker ended and the job is not known to be the cause. With
        ``blame`` it may be, and after ``MAX_ATTEMPTS`` of these it fails after all."""
        with self.write():
            j = self.row("SELECT * FROM jobs WHERE id = ? AND state = 'running'", job)
            if j is None:
                return
            if blame and j["attempts"] >= MAX_ATTEMPTS:
                self._lost(j, None, f"{why} ({j['attempts']} attempts)")
            else:
                self.db.execute(
                    "UPDATE jobs SET state = 'queued', worker = NULL, attempts = ? WHERE id = ?",
                    (j["attempts"] - (not blame), job),
                )

    def lost(self, job: int, alpha: str | None, why: str, stage: str) -> None:
        """The worker was stopped or died at ``stage`` of ``job``: record the alpha it was on as
        failed. During its look-ahead checks its test is already stored, and stands."""
        with self.write():
            j = self.row("SELECT * FROM jobs WHERE id = ? AND state = 'running'", job)
            if j is not None:
                self._lost(j, alpha, why, stage)

    def _lost(self, j: dict, alpha: str | None, why: str, stage: str = "") -> None:
        ids = [r["id"] for r in self.rows("SELECT id FROM tests WHERE job = ?", j["id"])]
        t = stage.startswith("look-ahead") and self.row(
            "SELECT id, result FROM tests WHERE name = ? AND status = 'ok' AND (job = ? OR idea = ?) "
            "ORDER BY id DESC LIMIT 1", alpha, j["id"], j["idea"],
        )  # fmt: skip
        if t:
            r = json.loads(t["result"])
            r["lookahead"]["stopped"] = why
            self.db.execute("UPDATE tests SET result = ? WHERE id = ?", (json.dumps(r), t["id"]))
            ids += [t["id"]] if t["id"] not in ids else []
        else:
            ids.append(self._failed(j, alpha, why))
        self._finish(j["id"], ids, why)

    def orphans(self) -> int:
        """Jobs left running by a service that is gone go back to the queue (call it holding
        the service's lock)."""
        jobs = [r["id"] for r in self.rows("SELECT id FROM jobs WHERE state = 'running'")]
        for j in jobs:
            self.requeue(j, "the service died while it ran", blame=True)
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
        thesis, data = guard.describe(idea["code"])
        return self._insert(
            {"job": job["id"], "idea": job["idea"], "author": job["author"],
             "name": alpha or job["alpha"] or idea["file"] or f"job {job['id']}",
             "source": "library" if job["alpha"] else "lab", "thesis": thesis, "data": data,
             "status": "failed", "error": error, "verdict": "failed"}
        )  # fmt: skip

    def _insert(self, test: dict) -> int:
        test = {"created": now()} | test
        i = self.db.execute(
            f"INSERT INTO tests ({', '.join(test)}) VALUES ({', '.join('?' * len(test))})",
            tuple(test.values()),
        ).lastrowid
        words = f"{test['verdict']} {test.get('error') or ''} {test.get('family') or ''}"
        self.db.execute(
            "INSERT INTO words (rowid, name, thesis, data, notes, verdict) VALUES (?,?,?,?,'',?)",
            (i, test["name"], test["thesis"], test["data"], words),
        )
        return i

    def add_test(self, test: dict, days, gross_h0, gross_best) -> int:
        """Store a finished test with its daily gross P&L (arrays over ``days``)."""
        d = days.astype("datetime64[D]").astype("int64").tobytes()
        axis = hashlib.sha1(d).hexdigest()[:12]
        with self.write():
            i = self._insert(test)
            self.db.execute("INSERT OR IGNORE INTO axes VALUES (?, ?)", (axis, d))
            self.db.execute(
                "INSERT INTO pnl VALUES (?, ?, ?, ?)",
                (i, axis, *(x.astype("float32").tobytes() for x in (gross_h0, gross_best))),
            )
        return i

    def update_result(self, test: int, result: dict) -> None:
        """Replace the result of a test once its look-ahead checks are done."""
        v = result["verdict"]
        with self.write():
            self.db.execute("UPDATE tests SET result = ?, verdict = ? WHERE id = ?",
                            (json.dumps(result), v, test))  # fmt: skip
            self.db.execute("UPDATE words SET verdict = ? WHERE rowid = ?", (v, test))

    def pnl(self, days, after: int = 0) -> tuple[list[dict], object]:
        """(tests, matrix): the daily gross P&L (float32, one row per test, no smoothing) of
        the lab's own ideas numbered above ``after``, on the sessions ``days``."""
        import numpy as np

        d = days.astype("datetime64[D]").astype("int64").tobytes()
        axis = hashlib.sha1(d).hexdigest()[:12]
        got = self.rows(
            "SELECT t.id, t.name, t.job, t.config, p.gross_h0 FROM pnl p JOIN tests t ON t.id = p.test "
            "WHERE p.test > ? AND p.axis = ? AND t.source = 'lab' ORDER BY p.test", after, axis,
        )  # fmt: skip
        blob = b"".join(r.pop("gross_h0") for r in got)
        return got, np.frombuffer(blob, dtype=np.float32).reshape(len(got), len(days))

    def test(self, i: int) -> dict | None:
        """A test with its code and notes; ``result`` decoded."""
        t = self.row("SELECT t.*, i.code, i.file FROM tests t LEFT JOIN ideas i "
                     "ON i.id = t.idea WHERE t.id = ?", i)  # fmt: skip
        if t is not None:
            t["result"] = json.loads(t["result"]) if t["result"] else None
            t["notes"] = self.rows("SELECT created, author, text FROM notes WHERE test = ?", i)
        return t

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
                            (test, now(), author, text))  # fmt: skip
            self.db.execute(
                "UPDATE words SET notes = notes || ' ' || ? WHERE rowid = ?", (text, test)
            )

    def search(self, text: str, limit: int = 20) -> list[dict]:
        """Tests whose name, thesis, data, notes or verdict hold all the words (word beginnings
        count), best match first; when none holds them all, those that hold some."""
        words = re.findall(r"\w+", text)
        if not words:
            return []
        for how in (" ", " OR "):
            q = how.join(f'"{x}"*' for x in words)
            hit = self.rows(
                f"SELECT {LINE} FROM words w JOIN tests t ON t.id = w.rowid WHERE words MATCH ? "
                "ORDER BY bm25(words, 4, 2, 2, 2, 1), t.id DESC LIMIT ?", q, limit,
            )  # fmt: skip
            if hit:
                return hit
        return []

    def top(self, family: str = "", data: str = "", limit: int = 20) -> list[dict]:
        """The best tests by gross Sharpe without smoothing, the latest of each
        configuration, without those whose look-ahead check found something."""
        return self.rows(
            f"SELECT {LINE} FROM tests t WHERE t.id IN (SELECT MAX(id) FROM tests "
            "WHERE status = 'ok' GROUP BY config) AND t.verdict NOT LIKE 'look-ahead%' "
            "AND (? = '' OR t.family = ? COLLATE NOCASE) AND instr(lower(t.data), lower(?)) > 0 "
            "ORDER BY t.sharpe DESC LIMIT ?", family, family, data, limit,
        )  # fmt: skip

    def count(self) -> dict:
        """How many tests so far. ``ideas``: distinct configurations of the lab that gave a
        result; ``library``: those of the library in its trial registry."""
        one = lambda sql: self.db.execute(sql).fetchone()[0]  # noqa: E731
        return {
            "tests": one("SELECT COUNT(*) FROM tests"),
            "failed": one("SELECT COUNT(*) FROM tests WHERE status = 'failed'"),
            "ideas": one("SELECT COUNT(DISTINCT config) FROM tests "
                         "WHERE status = 'ok' AND source = 'lab'"),
            "library": self.counter("library"),
            "sessions": self.counter("sessions"),
            "queued": one("SELECT COUNT(*) FROM jobs WHERE state = 'queued'"),
            "running": one("SELECT COUNT(*) FROM jobs WHERE state = 'running'"),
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
                "INSERT OR REPLACE INTO workers (pid, started, stage, since) VALUES (?,?,'start',?)",
                (pid, time.time(), time.time()),
            )

    def stage(self, pid: int, stage: str, alpha: str | None = None) -> None:
        with self.write():
            self.db.execute("UPDATE workers SET stage = ?, alpha = ?, since = ? WHERE pid = ?",
                            (stage, alpha, time.time(), pid))  # fmt: skip

    def service(self) -> dict | None:
        """The service's own row, with ``alive``; None when it never ran."""
        s = self.row("SELECT * FROM service")
        if s is not None:
            s["alive"] = s["state"] != "stopped" and time.time() - s["seen"] < ALIVE
        return s
