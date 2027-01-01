"""The text of every Benzinga article as it arrives, with each later version of it: ``data/live/news/text.sqlite``.

For a later reader that measures sentiment, and its change, live and in the history alike. No trade reads this file.

**How it gets here.** Massive's answers that ``NewsFeed`` reads for the trades hold headline, summary and full text already, so
there is no request more. The feed hands each answer over as it came (``take``: a place in a short queue, microseconds) and goes on.
A thread of its own finds what is new in it and writes that down. Whatever happens there, a full disk, a locked or damaged file,
a slow write, the feed does not notice: texts wait in memory, and what gets lost is counted, logged and read again from
Massive's list. ``check``, once a minute in the session's rounds, tells the owner once if texts are not being saved.

**A version** is a set of contents (``FIELDS``) that differs from those before. One row each, never changed and never deleted.
Massive's list itself has two records for some articles, seconds apart in ``published``; both are kept. If a record goes back to
contents it had before, there is no new row in ``versions``, but one in ``returns``, with the time: ``known`` heeds it.

**Times of a version**

- ``got``     when this PC had it for the first time;
- ``live``    1: it came while we were watching, so ``got`` is the moment of first sight. **0: not seen live.** It was there when
              the program started or came with ``catch_up``, and ``got`` says only when that was;
- ``absent``  we had asked at this time, and it was not there yet: it appeared between ``absent`` and ``got``. Empty if not live.

**Gaps.** The first answer of a program covers three sessions. ``catch_up`` reads all since the last one that went through, and a week
before that for what was revised or entered late. It runs beside each session from its start (``start``), and every evening in
``supervise.prepare``. What was revised twice while nobody watched has only its last version, or those that the list still has.

    python -m veyra_live.newstext            catch up
    python -m veyra_live.newstext --count    what there is, without any text

For readers: ``known``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import queue
import shutil
import sqlite3
import threading
import time
from collections import Counter, deque
from collections.abc import Callable, Iterable, Mapping
from contextlib import closing, suppress
from datetime import UTC, datetime, timedelta
from datetime import time as clock
from pathlib import Path
from typing import NamedTuple

import polars as pl

from . import alerts, news, prices, sessions
from .alerts import alert
from .backup import LOW
from .model import now
from .settings import LIVE, NY, secret

log = logging.getLogger(__name__)

PATH = LIVE / "news" / "text.sqlite"
FIRST = datetime(2026, 12, 10, tzinfo=UTC)  # research's history ends on this day
FIELDS = ("published", "last_updated", "title", "teaser", "body", "author", "url", "channels", "tags", "tickers")
QUEUE = 60  # answers that wait for the thread; a minute near the open
MOST = 20_000  # versions that wait for the disk; the feed's whole window has 2,000 to 5,000
FLIPS = 50  # changes of one record in a session that are written down; a list that swings to and fro must not fill the disk
TICK = 1.0  # seconds after which the thread looks up though no answer came
PATIENCE = 2.0  # seconds for a lock on the file to go away
AGAIN = 15.0  # seconds after a failed write until the next try
TOLD = 900.0  # seconds without a good write after which the owner hears of it, once,
HUNG = 180.0  # and without a sign of life of the thread, which sits in one write then
LOOK = 60.0  # seconds between two looks at it
WATCHING = timedelta(minutes=2)  # without an answer for longer than this nobody was watching (as ``news.py`` has it)
WHOLE = timedelta(minutes=15)  # and this is the most between two looks at older articles: five minutes, and eight more near the open

BACK = timedelta(days=7)  # read again by each catch-up: of 244,000 articles of 2026, 19 were revised later than that
MARGIN = timedelta(minutes=15)  # the newest are left to the feed, which sees them live
PAGE = 1000  # articles in an answer, 4 MB
RETRY = 600.0  # seconds between two tries of a catch-up,
TRIES = 3  # of which the evening makes so many
COPY = timedelta(days=7)  # so often the evening copies the file: the times of first sight cannot be fetched again
COPIES = 2  # that stay
BUSY = clock(9, 10), clock(9, 45)  # New York time: no catch-up then,
CLOSING = timedelta(minutes=25), timedelta(minutes=5)  # nor so long before and after the close

_TABLES = """
CREATE TABLE IF NOT EXISTS versions (
    id INTEGER NOT NULL, hash TEXT NOT NULL, published TEXT, last_updated TEXT, title TEXT, teaser TEXT, body TEXT, author TEXT,
    url TEXT, channels TEXT, tags TEXT, tickers TEXT, got TEXT NOT NULL, absent TEXT, live INTEGER NOT NULL, UNIQUE (id, hash));
CREATE INDEX IF NOT EXISTS by_time ON versions (published);
CREATE TABLE IF NOT EXISTS returns (id INTEGER NOT NULL, hash TEXT NOT NULL, at TEXT NOT NULL, live INTEGER NOT NULL, PRIMARY KEY (id, at, hash));
CREATE TABLE IF NOT EXISTS marks (name TEXT PRIMARY KEY, at TEXT NOT NULL);
"""
_ADD = f"INSERT OR IGNORE INTO versions (id, hash, {', '.join(FIELDS)}, got, absent, live) VALUES ({', '.join('?' * (len(FIELDS) + 5))})"
# the contents of the record ``:id, :published`` at the time ``:at``
_CURRENT = """
SELECT hash FROM (
    SELECT hash, got AS at, 0 AS again, last_updated FROM versions WHERE id = :id AND published = :published AND got <= :at
    UNION ALL
    SELECT r.hash, r.at, 1, last_updated FROM returns r JOIN versions v USING (id, hash) WHERE r.id = :id AND published = :published AND r.at <= :at)
ORDER BY at DESC, again DESC, last_updated DESC, hash DESC LIMIT 1"""


# --------------------------------------------------------------------------- a version


class Version(NamedTuple):
    id: int
    hash: str
    published: datetime
    fields: tuple[str | None, ...]  # as in ``FIELDS``: times in UTC, lists as JSON


class Sight(NamedTuple):
    got: datetime
    absent: datetime | None
    live: bool


class Current(NamedTuple):
    """What a record of the list contains at a time."""

    version: Version
    at: datetime
    live: bool


def read(raw: Mapping) -> Version:
    """A record of Massive's. One without an id or a time raises; anything odd in the rest is kept as it is."""
    at = datetime.fromisoformat(raw["published"]).astimezone(UTC)
    later = raw.get("last_updated")
    x = (_stamp(at, "seconds"), _stamp(datetime.fromisoformat(later), "seconds") if later else None,
         *(_text(raw.get(k)) for k in FIELDS[2:7]), *(_list(raw.get(k)) for k in FIELDS[7:]))  # fmt: skip
    i = int(raw["benzinga_id"])
    if not 0 <= i < 2**63:
        raise ValueError("id")
    return Version(i, hashlib.blake2b(json.dumps(x).encode(), digest_size=16).hexdigest(), at, x)


def _text(x: object) -> str | None:
    """Half a surrogate pair, which JSON allows, would make the whole batch fail."""
    return None if x is None else (x if isinstance(x, str) else json.dumps(x)).encode("utf8", "replace").decode()


def _list(x: object) -> str:
    x = x if isinstance(x, list) else [x] if x else []
    return _text(json.dumps([e if isinstance(e, str) else json.dumps(e) for e in x if e is not None], ensure_ascii=False))


def _stamp(at: datetime, to: str = "milliseconds") -> str:
    """All of one length, so that they sort."""
    return at.astimezone(UTC).isoformat(timespec=to)


def _read(raw: Iterable) -> tuple[list[Version], int]:
    """And how many could not be read."""
    out, bad = [], 0
    for x in raw:
        try:
            out.append(read(x))
        except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
            bad += 1
    return out, bad


def _records(versions: Iterable[Version]) -> dict[tuple[int, str], Version]:
    """By id and time of publication. Should an answer have two contents for one of them, it is always the same that counts."""
    out: dict[tuple[int, str], Version] = {}
    for v in versions:
        k = v.id, v.fields[0]
        if k not in out or (v.fields[1] or "", v.hash) > (out[k].fields[1] or "", out[k].hash):
            out[k] = v
    return out


# --------------------------------------------------------------------------- the file


class Store:
    """The file, for one thread. After anything that went wrong it is opened anew."""

    def __init__(self, path: Path, patience: float) -> None:
        self.path, self._patience, self._db = path, patience, None

    def _open(self) -> sqlite3.Connection:
        if self._db is None:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            db = sqlite3.connect(self.path, timeout=self._patience)
            try:
                db.execute("PRAGMA journal_mode = WAL")  # readers and the writer do not wait for each other,
                db.execute("PRAGMA synchronous = NORMAL")  # and a power cut costs the last seconds only
                db.executescript(_TABLES)
            except BaseException:
                db.close()
                raise
            self._db = db
        return self._db

    def add(self, rows: Iterable[tuple[Version, Sight]], current: Iterable[Current] = (), mark: datetime | None = None) -> int:
        """All or none. A version that is there stays as it is. ``current``: in order of time; where the file says otherwise, the record
        went back to this version. ``mark``: all published before was read. Returns how many versions are new."""
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if (free := shutil.disk_usage(self.path.parent).free) < LOW:  # the journal needs what is left
                raise OSError(f"the disk has only {free / 1e9:.1f} GB left")
            db = self._open()
            with db:
                before = db.total_changes
                db.executemany(_ADD, [(v.id, v.hash, *v.fields, _stamp(s.got), s.absent and _stamp(s.absent), int(s.live))
                                      for v, s in rows])  # fmt: skip
                new = db.total_changes - before
                for v, at, live in current:
                    x = db.execute(_CURRENT, {"id": v.id, "published": v.fields[0], "at": _stamp(at)}).fetchone()
                    if x and x[0] != v.hash:
                        db.execute("INSERT OR IGNORE INTO returns VALUES (?, ?, ?, ?)", (v.id, v.hash, _stamp(at), int(live)))
                if mark:
                    db.execute("INSERT INTO marks VALUES ('complete', ?) ON CONFLICT (name) DO UPDATE SET at = max(at, excluded.at)", (_stamp(mark),))
            return new
        except BaseException as e:
            self.failed(e)
            raise

    def complete(self) -> datetime | None:
        """Everything published before this was read once."""
        try:
            x = self._open().execute("SELECT at FROM marks WHERE name = 'complete'").fetchone()
        except BaseException as e:
            self.failed(e)
            raise
        return datetime.fromisoformat(x[0]) if x else None

    def failed(self, e: BaseException) -> None:
        self.close()
        if isinstance(e, sqlite3.DatabaseError) and getattr(e, "sqlite_errorcode", 0) & 0xFF in (sqlite3.SQLITE_CORRUPT, sqlite3.SQLITE_NOTADB):
            to = self.path.with_name(f"text-damaged-{now().astimezone(NY):%Y%m%d-%H%M%S}.sqlite")
            try:
                for end in ("", "-wal", "-shm"):
                    if (p := Path(f"{self.path}{end}")).exists():
                        p.replace(f"{to}{end}")
            except OSError as x:  # somebody reads it: the next try
                return log.error("news text: the damaged file cannot be put aside: %s", type(x).__name__)
            alert(f"the file with the news texts was damaged and is now {to.name}: a new one begins, Massive's list fills it again, "
                  "without the times at which earlier articles were first seen", critical=False)  # fmt: skip

    def close(self) -> None:
        if self._db is not None:
            db, self._db = self._db, None
            try:
                db.close()
            except sqlite3.Error:
                log.warning("news text: the file did not close well")


# --------------------------------------------------------------------------- while we watch


class Keeper(threading.Thread):
    """Writes down what is new in the feed's answers. ``take`` is for the feed's threads, all else happens in this one."""

    def __init__(self, path: Path = PATH) -> None:
        super().__init__(name="news text", daemon=True)
        self._store = Store(path, PATIENCE)
        self._queue: queue.Queue = queue.Queue(QUEUE)
        self._over = threading.Event()
        self._looks: deque[tuple[datetime, datetime]] = deque(maxlen=2000)  # answers: when asked for, and from which time of publication
        self._sights: dict[tuple[int, str], Sight] = {}  # of every version since the start
        self._waiting: dict[tuple[int, str], Version] = {}  # not on the disk yet
        self._written: set[tuple[int, str]] = set()
        self._current: dict[tuple[int, str], str] = {}  # by record, what it contained in the last answer that had it
        self._changes: list[Current] = []  # not on the disk yet
        self._flips: Counter[tuple[int, str]] = Counter()
        self._next = 0.0  # no write before this
        self._since = 0.0  # of the first of the failures in a row
        self._why, self._told = "", 0
        self._beat, self.written = time.monotonic(), ""  # the last sign of life; when something was written last
        self.new = self.live = self.failures = self.dropped = self.unreadable = 0
        self.lost: set[tuple[int, str]] = set()  # versions that did not fit into the memory; later answers may bring them again

    def take(self, raw: list, asked: datetime, since: datetime, got: datetime) -> None:
        """An answer with everything published from ``since`` on. Never waits and never raises."""
        try:
            self._queue.put_nowait((raw, asked, since, got))
        except Exception:  # noqa: BLE001 - the queue is full, above all
            self.dropped += 1  # the next answer has it all again; ``absent`` stays true, for this look does not count

    def run(self) -> None:
        while True:
            x, self._beat = None, time.monotonic()
            try:
                over = self._over.is_set()
                try:
                    x = self._queue.get(timeout=0.01 if over else TICK)
                except queue.Empty:
                    if over:
                        break
                if self.dropped > self._told:
                    log.warning("news text: %d answers were left out, the disk or this PC is slow", self.dropped - self._told)
                    self._told = self.dropped
                if x:
                    self._note(*x)
                if (self._waiting or self._changes) and time.monotonic() >= self._next:
                    self._write()
            except Exception as e:  # noqa: BLE001 - nobody else would go on
                self._fail(e)
        try:
            if self._waiting or self._changes:
                self._write()
        except Exception as e:  # noqa: BLE001
            self._fail(e)
        self._store.close()

    def summary(self) -> str:
        return (f"{self.new} new versions written, {self.live} seen live; {len(self._waiting)} not written, {len(self.lost)} lost from "
                f"memory, {self.failures} writes failed, {self.dropped} answers left out, {self.unreadable} records not understood; last write {self.written or 'never'}")  # fmt: skip

    def _note(self, raw: list, asked: datetime, since: datetime, got: datetime) -> None:
        versions, bad = _read(raw)
        if bad > self.unreadable:  # the same ones come with every answer
            log.error("news text: %d records not understood", bad)
            self.unreadable = bad
        for v in versions:
            key = v.id, v.hash
            if key not in self._sights:
                before = self._before(v, got)
                self._sights[key] = Sight(got, before, before is not None)
                self.live += before is not None
            if key not in self._written:
                self._waiting.setdefault(key, v)
        for k, v in _records(versions).items():
            if (old := self._current.get(k)) != v.hash:
                self._current[k] = v.hash
                self._flips[k] += old is not None
                if self._flips[k] <= FLIPS:
                    self._changes.append(Current(v, got, self._before(v, got) is not None))
                elif self._flips[k] == FLIPS + 1:
                    log.error("news text: %d swings to and fro, what it goes back to is not written down any more", v.id)
        if len(self._changes) > MOST:
            self._changes.clear()
            self._current.clear()
        while len(self._waiting) > MOST:
            key = next(iter(self._waiting))
            del self._waiting[key]
            self.lost.add(key)
        if versions or not raw:  # an answer of which nothing is understood says nothing about what is not there
            while self._looks and self._looks[-1][1] >= since:
                self._looks.pop()
            self._looks.append((asked, since))

    def _before(self, v: Version, got: datetime) -> datetime | None:
        """When an answer last had no such thing, though it reached so far back; None: nobody was watching."""
        if not self._looks or got - self._looks[-1][0] > WATCHING:
            return None
        x = next((a for a, lo in reversed(self._looks) if lo <= v.published), None)
        return x if x and got - x <= WHOLE else None

    def _write(self) -> None:
        new = self._store.add([(v, self._sights[k]) for k, v in self._waiting.items()], self._changes)
        self.new += new
        self._written.update(self._waiting)
        self.lost.difference_update(self._waiting)
        self._waiting.clear()
        self._changes.clear()
        self.written = f"{now().astimezone(NY):%H:%M:%S}"
        if self._why:
            log.warning("news text: written again, %d new versions (%s)", new, self._why)
        self._why = ""

    def _fail(self, e: Exception) -> None:
        self.failures += 1
        self._next = time.monotonic() + AGAIN
        self._current.clear()
        self._written.clear()  # the next answers bring all of it again, in case the file is a new one then; what is there stays as it is
        if not self._why:
            self._since = time.monotonic()
        why = f"{type(e).__name__}: {e}"
        if why != self._why:  # once, not every few seconds
            log.error("news text: not written, %d versions wait: %s", len(self._waiting), why)
        self._why = why

    def trouble(self) -> str:
        """Why texts are not being saved, or "". For other threads: reads only, and waits for nothing."""
        t = time.monotonic()
        if not self.is_alive():
            return "the thread that saves them has ended"
        if (still := t - self._beat) > HUNG:
            return f"the thread that saves them has stood still for {still / 60:.0f} minutes, {self.dropped} answers were left out"
        if (why := self._why) and t - self._since > TOLD:
            return f"no write has worked for {(t - self._since) / 60:.0f} minutes: {why}"
        return ""

    def leave(self, patience: float = 5.0) -> None:
        """Write what waits, for at most so many seconds, and log what became of it all."""
        ended = not self.is_alive()
        self._over.set()
        with suppress(queue.Full):
            self._queue.put_nowait(None)  # wakes it
        self.join(patience)
        how = "; the thread had ended before" if ended else "; the end did not wait for the last write" if self.is_alive() else ""
        bad = how or self._waiting or self.dropped or self.failures or self.lost
        (log.warning if bad else log.info)("news text: %s%s", self.summary(), how)


# --------------------------------------------------------------------------- what nobody watched


def busy(at: datetime) -> bool:
    """On a session of our own calendar; in a year that it does not know, on any weekday."""
    wall = at.astimezone(NY)
    end = sessions.close(wall.date())
    return end is not None and (BUSY[0] <= wall.time() < BUSY[1] or end - CLOSING[0] <= wall < end + CLOSING[1])


def catch_up(path: Path = PATH, get: Callable[..., dict] = prices.get, over: threading.Event | None = None) -> tuple[int, int]:
    """Add what Massive's list has and we have not, as not seen live. Each page is kept at once. Returns how many articles were
    read, and how many versions are new. Raises if it does not get through."""
    over, end, n, new = over or threading.Event(), now().astimezone(UTC) - MARGIN, 0, 0
    with closing(Store(path, 30.0)) as store:
        done = store.complete()
        since = max(FIRST, done - BACK) if done else FIRST
        ask = ("/benzinga/v2/news", {"published.gte": f"{since:%Y-%m-%dT%H:%M:%SZ}", "published.lte": f"{end:%Y-%m-%dT%H:%M:%SZ}",
                                     "sort": "published.asc", "limit": PAGE})  # fmt: skip
        while ask:
            while busy(now()) and not over.is_set():
                over.wait(30)
            if over.is_set():
                raise InterruptedError("the program ends")
            d = get(*ask)
            got, raw = now(), d.get("results") or []
            versions, bad = _read(raw)
            if bad > len(raw) / 2 or not n and not raw and end - since > timedelta(days=4):
                raise ValueError(f"an answer that cannot be right: {len(raw)} records, {bad} not understood")
            if bad:
                log.error("news text: %d of %d records not understood", bad, len(raw))
            ask = (d["next_url"],) if d.get("next_url") else None
            mark = max((v.published for v in versions), default=None) if ask else end
            new += store.add([(v, Sight(got, None, False)) for v in versions], [Current(v, got, False) for v in _records(versions).values()], mark)
            n += len(raw)
    log.info("news text: caught up from %s to %s: %d articles read, %d versions new", f"{since:%Y-%m-%d}", f"{end:%Y-%m-%d %H:%M}", n, new)
    return n, new


def _catching(path: Path, over: threading.Event) -> None:
    """Until it has gone through once."""
    while not over.is_set():
        try:
            catch_up(path, over=over)
            return
        except InterruptedError:
            return
        except Exception as e:  # noqa: BLE001 - the evening tries again too
            log.warning("news text: not caught up: %s: %s", type(e).__name__, e)
        over.wait(RETRY)


# --------------------------------------------------------------------------- the session

_keeper: Keeper | None = None
_looked, _bad, _told = 0.0, False, False


def start() -> None:
    """From here on the feed's answers are kept, until ``stop``. Called by the session only, so that no test and no replay writes
    times that are not true. Nothing is opened or asked for in this thread."""
    global _keeper, _looked, _bad, _told
    if _keeper is None:
        _looked, _bad, _told = time.monotonic(), False, False
        _keeper = Keeper(PATH)
        _keeper.start()
        news.ANSWERS.append(_keeper.take)
        threading.Thread(target=_catching, args=(PATH, _keeper._over), name="news text, gaps", daemon=True).start()


def check() -> None:
    """Tell the owner, once a session, if the texts are not being saved. In each round of the session: mostly it does nothing.
    Two looks in a row have to find it: after a sleep of the PC the thread seems to have stood still until it has had its turn."""
    global _looked, _bad, _told
    if _keeper is None or _told or time.monotonic() - _looked < LOOK:
        return
    _looked = time.monotonic()
    before, why = _bad, _keeper.trouble()
    _bad = bool(why)
    if before and why:
        _told = True
        alert(f"the texts of the news are not saved ({why}). Trades are not affected", critical=False)


def stop() -> None:
    global _keeper
    if _keeper:
        k, _keeper = _keeper, None
        news.ANSWERS.remove(k.take)
        k.leave()


# --------------------------------------------------------------------------- for readers


def known(at: datetime, since: datetime | None = None, every: bool = False, path: Path = PATH) -> pl.DataFrame:
    """The articles published from ``since`` on, as this PC knew them at ``at``: of each the version that the list had when it was last
    read by then, or ``every`` version until then, in order of arrival (``version``), ``current`` the one that counted at ``at``. Sorted by
    time of publication; with ``every`` by article and version. Of two records of one article that with the later ``last_updated`` counts.

    As in the history (``data/clean/benzinga``; same names, types and contents): ``id``, ``published``, ``last_updated``, ``title``,
    ``teaser``, ``author``, ``url``, ``channels``, ``tags``, ``tickers``, ``n_tickers``, ``body_len`` of ``news.parquet`` and ``body`` of
    ``news_body/``. There too the latest version is the one with the latest ``last_updated``. The history's ``known``,
    ``id_lag_days`` and ``security_id`` are not here; ``news_tickers.parquet`` has ``tickers`` as ``common.norm_ticker`` writes them.

    Ours: ``seen``, when it appeared, EMPTY IF IT WAS NOT SEEN LIVE; ``absent``, the last time it was not there yet; ``got``, when this PC
    had it, by which ``at`` counts: for what was not seen live that is the program's start or a catch-up, perhaps days after the
    article. To compare a night or a gap with the history, take those by ``last_updated`` instead."""
    if at.tzinfo is None or since and since.tzinfo is None:
        raise ValueError("a time needs a time zone")
    with closing(sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True, timeout=10)) as db:
        db.execute("BEGIN")  # both tables of one moment
        ask = {"since": _stamp(since, "seconds") if since else "", "at": _stamp(at)}
        rows = db.execute(f"SELECT id, {', '.join(FIELDS)}, got, absent, live, hash FROM versions WHERE got <= :at"
                          " AND (:since = '' OR id IN (SELECT id FROM versions WHERE published >= :since))", ask).fetchall()  # fmt: skip
        back = db.execute("SELECT id, hash, max(at) FROM returns WHERE at <= :at GROUP BY id, hash", ask).fetchall()
    utc, words = pl.Datetime("us", "UTC"), pl.List(pl.String)
    c = pl.col
    x = pl.DataFrame(rows, orient="row", schema={"id": pl.Int64} | dict.fromkeys(FIELDS, pl.String) | {"got": pl.String, "absent": pl.String, "live": pl.Int64, "hash": pl.String})
    x = x.with_columns(c("published", "last_updated", "got", "absent").str.to_datetime(time_unit="us", time_zone="UTC").cast(utc),
                       c("channels", "tags", "tickers").str.json_decode(words), c("live") == 1).with_columns(
        n_tickers=c("tickers").list.len().cast(pl.Int16), body_len=c("body").str.len_chars().fill_null(0).cast(pl.Int32),
        seen=pl.when("live").then("got"))  # fmt: skip
    x = x.sort("id", "got", "last_updated", "hash", nulls_last=False).with_columns(version=pl.int_range(1, pl.len() + 1).over("id"))
    b = pl.DataFrame(back, orient="row", schema={"id": pl.Int64, "hash": pl.String, "back": pl.String})
    now_ = x.join(b.with_columns(c("back").str.to_datetime(time_unit="us", time_zone="UTC").cast(utc)), on=["id", "hash"], how="left")
    # a return counts before a version of the same moment (``_CURRENT``); then the contents of each record, then the record of each article
    now_ = now_.sort(pl.max_horizontal("got", "back"), c("back").is_not_null(), "last_updated", "hash", nulls_last=False)
    now_ = now_.unique(["id", "published"], keep="last", maintain_order=True)
    now_ = now_.sort("last_updated", "got", "published", nulls_last=False, maintain_order=True).unique("id", keep="last")
    x = x.join(now_.select("id", "hash", current=True), on=["id", "hash"], how="left").with_columns(c("current").fill_null(False))
    if not every:
        x = x.filter("current")
    if since:
        keep = x.filter("current", c("published") >= since)["id"]
        x = x.filter(c("id").is_in(keep.implode()))
    return x.sort(*(("id", "version") if every else ("published", "id"))).select(
        "id", "published", "last_updated", "title", "teaser", "author", "url", "channels", "tags", "tickers", "n_tickers", "body_len", "body",
        "version", "current", "live", "seen", "absent", "got")  # fmt: skip


def count(path: Path = PATH) -> str:
    with closing(sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True, timeout=10)) as db:
        n, ids, live, a, b = db.execute("SELECT count(*), count(DISTINCT id), sum(live), min(published), max(published) FROM versions").fetchone()
        mark = db.execute("SELECT at FROM marks").fetchone()
    return (f"{ids} articles in {n} versions, {live or 0} of them seen live; published {a} to {b}; "
            f"Massive's list read until {mark and mark[0]}; {path.stat().st_size / 1e6:.1f} MB")  # fmt: skip


def copies(path: Path = PATH) -> list[Path]:
    """The copies of the file, newest first."""
    return sorted((path.parents[1] / "backup").glob("news-text-*.sqlite"), reverse=True)


def copy(path: Path = PATH) -> Path | None:
    """Once a week a copy next to those of the journal. An old one goes only when the new one is known to be good."""
    old = copies(path)
    if not path.exists() or (old and now().timestamp() - old[0].stat().st_mtime < COPY.total_seconds()):
        return None
    (folder := path.parents[1] / "backup").mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(folder).free < LOW + 2 * path.stat().st_size:
        raise OSError("too little room for a copy")
    new = folder / f"news-text-{now().astimezone(NY):%Y%m%d-%H%M%S}.sqlite"
    tmp = new.with_suffix(".tmp")
    try:
        with closing(sqlite3.connect(path, timeout=10)) as a, closing(sqlite3.connect(tmp)) as b:
            a.backup(b)
            b.execute("PRAGMA journal_mode=DELETE")  # one file, not three
            if (said := b.execute("PRAGMA integrity_check").fetchone()[0]) != "ok":
                raise sqlite3.DatabaseError(f"the copy is not good: {said.splitlines()[0][:200]}")
        tmp.replace(new)
    finally:
        tmp.unlink(missing_ok=True)
    for x in copies(path)[COPIES:]:
        x.unlink(missing_ok=True)
    return new


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Add the articles that were not seen live.")
    ap.add_argument("--count", action="store_true", help="only say how many there are")
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if not a.count:
        alerts.start(lambda: secret("NTFY_TOPIC"))  # for a damaged file; that it did not get through, ``supervise`` tells
    for i in range(0 if a.count else TRIES):
        try:
            catch_up()
            break
        except Exception as e:  # noqa: BLE001
            log.error("news text: not caught up: %s: %s", type(e).__name__, e)
            if i + 1 == TRIES:
                return 1
            time.sleep(RETRY / 2)
    if not a.count:
        try:
            if new := copy():
                log.info("news text: copied to %s", new.name)
        except (OSError, sqlite3.Error) as e:
            alert(f"no weekly copy of the news texts: {type(e).__name__}: {e}. The texts themselves are saved", critical=False)
    print(count())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
