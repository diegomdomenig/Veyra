"""The live feeds, each in a thread of its own: a slow answer there must not hold up orders. The loop sees the last
complete picture only.

The loop calls ``check`` in every round. It never waits. It says what is wrong, and it replaces a thread that is
dead or hangs. The new one starts from the last picture; the old one keeps its own, at which nobody looks any more.
"""

from __future__ import annotations

import logging
import math
import threading
import time
from collections.abc import Callable, Collection, Mapping
from dataclasses import dataclass, field, replace
from datetime import UTC, date, datetime

import httpx

from .edgar import Form4Feed, near_open
from .facts_reports import FORMS
from .facts_store import TRIES, FilingFacts
from .model import InsiderBuy, NewsEvent, Norm, now
from .news import SOURCES, Filing, NewsFeed
from .settings import NY

log = logging.getLogger(__name__)

POLL = 15, 3  # seconds from one look at EDGAR to the next; the second number is for 09:20 to 09:28
POLL_NEWS = 5, 1  # and at the news
POLL_PAPERS = 20, 20  # and for releases and reports, which are not read near the open
REPORTS_EVERY = 60  # seconds between two looks at EDGAR's lists of 10-Qs and 10-Ks
PENDING = 3  # filings listed but not downloaded: with more than this the picture is not complete
AGED = 60  # seconds without a complete picture that are logged,
OLD = 180, 45  # and those that are told
HUNG = 40, 20  # seconds without a finished step: longer than the longest pause and the longest request
TOLD = 315  # seconds for which something new stays in the warning; the engine may pass on one warning in five minutes


@dataclass(frozen=True)
class Picture:
    """What a feed knew at one moment. It is replaced as a whole."""

    events: list = field(default_factory=list)
    fresh: Mapping[str, datetime] = field(default_factory=dict)  # by source: all that came before this is there
    warning: str = ""  # as long as it is true
    notes: Mapping[str, str] = field(default_factory=dict)  # to be told once each
    failing: str = ""  # why it could not be read the last time
    revised: frozenset[str] = frozenset()
    filings: tuple[Filing, ...] = ()  # 8-Ks with results
    delay: float = math.nan


class Reader(threading.Thread):
    def __init__(self, name: str, make: Callable, look: Callable, every: tuple[float, float], picture: Picture):
        """``make``: the feed, to be used in this thread only. ``look``: asks it once -> the next picture."""
        super().__init__(name=name, daemon=True)
        self._make, self._look, self._every, self.picture = make, look, every, picture
        self._over, self._feed, self._beat = threading.Event(), None, time.monotonic()

    def run(self) -> None:
        while not self._over.is_set():
            try:
                with self._make() as self._feed:
                    while not self._over.is_set():
                        began = self._beat = time.monotonic()
                        self.picture = self._look(self._feed, self.picture)
                        self._beat = time.monotonic()
                        self._over.wait(max(self._pause() - (self._beat - began), 0.05))
            except Exception:  # noqa: BLE001 - goes stale by itself if it lasts
                if not self._over.is_set():  # else it was replaced, and found out just now
                    log.exception(self.name)
                self._beat = time.monotonic()
                self._over.wait(self._pause())

    def _pause(self) -> float:
        return self._every[near_open(now())]

    def still(self) -> float:
        """Seconds since it last got something done."""
        return time.monotonic() - max(self._beat, getattr(self._feed, "moved", 0.0))

    def leave(self) -> None:
        self._over.set()
        if self._feed:
            self._feed.drop()


class Feed:
    name: str
    every: tuple[float, float]
    sources: tuple[str, ...]

    def __init__(self) -> None:
        self._born, self._closed, self._aged = now(), False, False
        self._notes: dict[str, tuple[str, float]] = {}  # by what it is about: the text, and when we first had it
        self._reader = self._start(Picture())

    def _start(self, picture: Picture) -> Reader:
        r = Reader(self.name, self._make, self._look, self.every, picture)
        r.start()
        return r

    def fresh(self, source: str) -> datetime | None:
        """All that this source had before this time is there."""
        return self._reader.picture.fresh.get(source)

    @property
    def fresh_at(self) -> datetime | None:
        """The same for all sources."""
        fresh = self._reader.picture.fresh
        return min(fresh.values()) if len(fresh) == len(self.sources) else None

    @property
    def warning(self) -> str:
        """What the feed itself has to say; ``check`` has this too."""
        p, t = self._reader.picture, time.monotonic()
        for k, text in p.notes.items():
            self._notes.setdefault(k, (text, t))
        return "; ".join(filter(None, [p.warning, *(x for x, at in list(self._notes.values()) if t - at < TOLD)]))

    def check(self, at: datetime) -> str:
        """To be called in every round: what is wrong, or "". The text stays the same while the trouble does."""
        r, near = self._reader, near_open(at)
        still = r.still()
        if not self._closed and (not r.is_alive() or still > HUNG[near]):
            what = f"has hung for {still:.0f} s" if r.is_alive() else "is dead"
            text = f"the thread for the {self.name} {what}: a new one started at {at.astimezone(NY):%H:%M:%S}"
            log.error(text)
            self._notes[text] = text, time.monotonic()
            r.leave()
            self._reader = self._start(r.picture)
        out, fresh = [], self.fresh_at
        age = (at - (fresh or self._born)).total_seconds()
        if age > OLD[near]:
            late = [s for s in self.sources if (at - (self.fresh(s) or self._born)).total_seconds() > OLD[near]]
            since = f"not complete since {fresh.astimezone(NY):%H:%M:%S}" if fresh else "not read yet"
            out.append(f"{self.name} {since} ({r.picture.failing or ', '.join(late)})")
        if age > AGED and not self._aged:
            log.warning("%s: no complete picture for %.0f s", self.name, age)
        self._aged = age > AGED
        return "; ".join(filter(None, [*out, self.warning]))

    def close(self) -> None:
        self._closed = True
        self._reader.leave()


class Filings(Feed):
    """The insider purchases."""

    name, every, sources = "filings", POLL, ("filings",)

    def __init__(self, since: datetime, sessions: list[date]) -> None:
        self._make = lambda: Form4Feed(since, sessions=sessions)
        super().__init__()

    @staticmethod
    def _look(f: Form4Feed, old: Picture) -> Picture:
        f.poll(5.0 if near_open(now()) else 40.0)
        h, fresh = f.health(), dict(old.fresh)
        if h.doubt:
            _back(fresh, "filings", h.doubt[1])
        elif h.last_poll and not h.trouble() and h.pending <= PENDING:
            fresh["filings"] = h.last_poll
        notes = {x.partition(" ")[0]: f"Form 4 not judged: {x}" for x in f.loose_ends()}
        if h.missed:
            notes[_about("missed", h.missed)] = f"{h.missed} Forms 4 were never on EDGAR's list and came from the daily index"
        return Picture(f.events(), fresh, "; ".join(filter(None, [h.trouble(), h.refused])), notes, h.failing)

    def poll(self) -> None: ...

    def events(self, since: datetime) -> list[InsiderBuy]:
        return [e for e in self._reader.picture.events if e.accepted > since]


class Stories(Feed):
    """The news. ``fresh`` knows "articles" (stories, ratings, lists), "filings" (8-Ks) and "earnings" (results)."""

    name, every, sources = "news", POLL_NEWS, SOURCES

    def __init__(self, since: datetime, back: datetime, names: dict[str, Norm], by_cik: dict, days: list[date],
                 **more) -> None:  # fmt: skip
        """``back``: results are kept from here on, everything else from ``since``. ``more``: for ``NewsFeed``."""
        self._back = back
        self._make = lambda: NewsFeed(since, names, by_cik, days, **more)
        super().__init__()

    def _look(self, f: NewsFeed, old: Picture) -> Picture:
        f.poll()
        h, fresh, told = f.health(), dict(old.fresh), []
        for s in self.sources:
            if x := h.trouble(s):
                told.append(x[0])
                _back(fresh, s, x[1])
            elif s in h.good:
                fresh[s] = h.good[s]
        notes = {}
        if h.missed:
            notes[_about("missed", h.missed)] = f"{h.missed} 8-Ks were never on EDGAR's list and came from the daily index"
        if h.unreadable:
            notes[_about("unreadable", h.unreadable)] = f"{h.unreadable} news records in a form we do not know"
        if h.late:
            notes[_about("late", h.late)] = f"{h.late} articles reached us more than 5 minutes after their time"
        return Picture(f.events(self._back), fresh, "; ".join(filter(None, [*told, h.refused])), notes,
                       ", ".join(f"{k}: {v}" for k, v in h.failing.items()), frozenset(f.revised()), tuple(f.results()), h.delay)  # fmt: skip

    def events(self, since: datetime | None = None) -> list[NewsEvent]:
        return [e for e in self._reader.picture.events if since is None or e.at > since]

    def filings(self) -> tuple[Filing, ...]:
        """The 8-Ks with results."""
        return self._reader.picture.filings

    def revised(self) -> set[str]:
        return set(self._reader.picture.revised)

    @property
    def delay(self) -> float:
        return self._reader.picture.delay


class Papers(Feed):
    """What stands in results releases and quarterly reports: ``releases``, ``reports``, and ``unread``, the companies with
    a filing of today that is listed but not read yet. The releases are those on the news feed's list of 8-Ks."""

    name, every, sources = "releases and reports", POLL_PAPERS, ("papers",)

    def __init__(self, since: datetime, ciks: Collection[str], stories: Stories) -> None:
        self._since, self._stories, self._listed = since, stories, -math.inf
        self._make = lambda: _Papers(ciks)
        super().__init__()

    def _look(self, f: _Papers, old: Picture) -> Picture:
        until, fresh = self._stories.fresh("filings"), dict(old.fresh)
        if near_open(now()) or until is None:  # EDGAR's requests are for the insiders then
            return replace(old, fresh=fresh | ({"papers": now()} if fresh else {}))
        at, failing = now(), ""
        f.note(self._stories.filings())
        if time.monotonic() - self._listed >= REPORTS_EVERY:
            try:
                f.note_reports(self._since)
                self._listed = time.monotonic()
            except (httpx.HTTPError, ValueError) as e:
                at, failing = fresh.get("papers", self._born), f"{type(e).__name__}: {e}"
                log.warning("list of reports: %s", failing)
        f.poll(15.0)
        fresh["papers"] = min(at, until)
        return Picture([f.releases(), f.reports(), f.unread(self._since)], fresh, "", {}, failing)

    def _part(self, i: int, none):
        x = self._reader.picture.events
        return x[i] if x else none

    releases = property(lambda s: s._part(0, []))
    reports = property(lambda s: s._part(1, []))
    unread = property(lambda s: s._part(2, frozenset()))


class _Papers(FilingFacts):
    """``FilingFacts`` as ``Reader`` wants a feed."""

    moved = 0.0
    dropped = False

    def __enter__(self) -> _Papers:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def drop(self) -> None:
        self.dropped = True

    def _read(self, accn: str, cik: str, form: str, at: datetime):
        if self.dropped:
            raise RuntimeError("this feed was replaced")
        try:
            return super()._read(accn, cik, form, at)
        finally:
            self.moved = time.monotonic()

    def unread(self, since: datetime) -> frozenset[tuple[str, bool]]:
        """(CIK, is it a report) of what was filed since then and is still to be read."""
        x = self._db.execute("SELECT cik, form FROM filings WHERE facts IS NULL AND at >= ? AND tries < ?",
                             (since.astimezone(UTC).isoformat(), TRIES))  # fmt: skip
        return frozenset((c, f in FORMS) for c, f in x)


def _back(fresh: dict[str, datetime], source: str, to: datetime) -> None:
    """A source that is in doubt was not complete after ``to`` either, whatever we thought then."""
    if source in fresh:
        fresh[source] = min(fresh[source], to)


def _about(what: str, n: int) -> str:
    """The key of a note about a count: told at 1, 2, 4, 8 and so on, not each time it grows."""
    return f"{what} {n.bit_length()}"
