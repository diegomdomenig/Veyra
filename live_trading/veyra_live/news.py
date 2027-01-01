"""Benzinga articles, 8-Ks and results times, seconds after they appear, as ``NewsEvent``s.

**Meaning.** The functions of the first half are pure and follow ``r3_events.py`` and ``build_news`` in
``r3_data.py`` (research): which article is a story, a list or a rating, whether a story is the first on
its name in 24 hours, when results came out, whose 8-K a joint one is. Kind ``article`` is every
article (``value``: tickers) and every 8-K, amended ones too (``tag`` "8-K"), for "no news at all".

**What research knew and we cannot.** It has every article in its last version, and leaves out as a
trigger what was revised more than 30 minutes after publication. We use the latest version there is
*now*: a revision that has already happened counts as in research, a later one cannot.
In the same way results have the time and the numbers that Benzinga gives now; before the numbers are in,
``side`` is 0 and ``value`` NaN.

**Sources.** Massive's ``/benzinga/v2/news`` can be asked by publication time only (it ignores other
filters without saying so), so every poll reads the last two hours again, and now and then the whole
window: that finds articles entered late, revised ones, and all that a break of ours missed.
Some articles are on the list twice, mostly seconds apart in their time of publication and with different words: as in research the
record with the latest ``last_updated`` counts (``latest``).
``/benzinga/v1/earnings`` is read again whole. 8-Ks come from EDGAR's list of latest filings, which has
their items. **One accepted after 17:30 is published at about 06:00 of the next business day** and then
enters the list below newer ones, so each poll also reads one page further down, in turn. Finished days are compared
with EDGAR's daily index, which also closes a gap that the list leaves at its old end.

**An answer is not believed just because it came.** ``Health.doubts`` names a source whose answers look wrong: an earnings
calendar that shrank, articles without tickers or channels, a list of 8-Ks that stands still.

``data/live/news/index.sqlite`` holds ids, times, tickers and what was derived, so that a restart still knows when something
was first seen. No text is kept here: ``newstext.py`` does that, out of the same answers (``ANSWERS``).

    python -m veyra_live.news --since "2026-12-22 16:00" [--watch 30]
"""

from __future__ import annotations

import argparse
import html
import json
import logging
import math
import re
import sqlite3
import statistics
import time
from collections import Counter, defaultdict
from collections.abc import Callable, Collection, Iterable, Mapping, Sequence
from concurrent.futures import Future, wait
from dataclasses import asdict, dataclass, field, fields, replace
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from pathlib import Path

import httpx

from . import edgar, facts, prices
from .edgar import SEC, Absent, Sec, aside, first, near_open, why
from .facts import BROKER, RATED, REVISED, Who
from .model import NewsEvent, Norm, now, session_of
from .settings import LIVE, NY

log = logging.getLogger(__name__)

ANALYST = RATED | {"analyst color"}
PREVIEWS = {"movers", "pre-market outlook"}
LISTS = PREVIEWS | {"after-hours center", "intraday update", "markets", "movers & shakers"}
TAGS = ("guidance", "offerings", "earnings", "m&a", "fda")  # the first that fits
QUIET = timedelta(hours=24)  # without a story before the next one is a "first"
RESULTS = "2.02"  # the 8-K item
FORMS = ("8-K", "8-K/A")  # EDGAR's list has rarer kinds too
TIMES_GOOD = date(2015, 1, 1)  # before, an 8-K's time beats Benzinga's (for the check on old years)

LIST = edgar.ALL.replace("type=", "type=8-K")
STEP = 90  # lines between the starts of two pages of 100
SOURCES = ("articles", "filings", "earnings")
AGAIN = timedelta(hours=2)  # of articles read again at every poll
WHOLE = timedelta(minutes=5)  # between two readings of the whole window
EVERY = {"articles": timedelta(0), "filings": timedelta(seconds=3), "earnings": timedelta(seconds=4)}  # if polled so often
WHOLE_TAKES = 60.0  # seconds for all articles, at most
BACK = timedelta(days=12)  # of results: more than the five sessions EV39 looks back
SILENCE = timedelta(minutes=45)  # without any article on a weekday from 07:00 to 16:00: a fault,
BUSY = timedelta(minutes=15)  # and until 10:00, when the trades are decided, already after this
FEWER, FROM = 0.05, 20  # an earnings calendar of at least 20 records that loses more than this share is refused,
FEWER_FOR = timedelta(minutes=15)  # unless it stays so
GONE = 3  # answers in a row without a record before it is believed to be gone
LATELY = 20  # of so many articles that we know, an answer must have half
# who else gets each answer with articles that is believed (``_judge``), as it came, with the times when it was asked for, from which its articles were published, and
# when it was here. Called in the feed's thread: must not wait, raise or change anything
ANSWERS: list[Callable[[list[dict], datetime, datetime, datetime], None]] = []
NEWEST, LEARN = 30, 100  # articles whose tickers and channels are compared with those of at least so many before


# --------------------------------------------------------------------------- what is kept of an item


@dataclass(frozen=True)
class Article:
    """What the rules need of an article. No text."""

    id: int
    at: datetime  # published
    updated: datetime
    tickers: tuple[str, ...]  # US ones, written as Massive does
    n: int  # all tickers
    analyst: bool
    listed: bool  # in one of the list channels
    preview: bool  # in those that make a ``list`` event
    tag: str
    side: int  # an upgrade or downgrade
    broker: str
    seen: datetime | None = None  # when we first had it with this meaning
    first: datetime | None = None  # when we first had it at all
    channels: int | None = None  # how many; None: kept before this was counted
    # what the headline says about a dividend or a rating (``facts.headline``)
    dividend: str = ""
    ratio: float | None = None
    amount: float | None = None
    action: int | None = None
    level: int | None = None


@dataclass(frozen=True)
class Filing:
    """One 8-K under one of its filers."""

    accn: str
    cik: str  # 10 digits
    form: str
    at: datetime  # accepted
    items: tuple[str, ...]
    seen: datetime | None = None


@dataclass(frozen=True)
class Release:
    """One record of the earnings calendar."""

    id: str
    ticker: str
    day: date
    at: datetime | None  # None: time unknown
    surprise: float | None  # percent of the expected EPS, None until the numbers are in
    seen: datetime | None = None


_DROP = {"and", "co", "company", "securities", "capital", "markets", "group", "research",
         "partners", "llc", "inc", "ltd", "the", "update", "llp", "lp"}  # fmt: skip


def rating(title: str) -> tuple[int, str]:
    """(+1 upgrade / -1 downgrade / 0 anything else, broker) of an analyst headline."""
    m = BROKER.search(title.replace("&amp;", "&"))
    if not m:
        return 0, ""
    words = re.sub(r"&amp;|&", " and ", m["b"].lower()).replace(".", "").split()
    words = [w for x in words if (w := re.sub(r"[^a-z]", "", x)) not in _DROP]
    v = m["v"].lower()
    side = 1 if v.startswith("upgrade") else -1 if v.startswith("downgrade") else 0
    return side, "".join(words)[:8]


def norm_ticker(t: str) -> str:
    return t.strip().upper().replace("-", ".")


def read_article(raw: Mapping, seen: datetime | None = None) -> Article:
    """An article as Massive delivers it. One without an id or a time raises."""
    # some labels come escaped ("m&amp;a")
    channels = {html.unescape(c) for c in raw.get("channels") or () if c}
    given = [t for t in raw.get("tickers") or () if t]
    side, broker = 0, ""
    if channels & RATED and len(given) == 1:
        side, broker = rating(raw.get("title") or "")
    at = datetime.fromisoformat(raw["published"])
    return Article(
        id=int(raw["benzinga_id"]),
        at=at,
        updated=datetime.fromisoformat(raw["last_updated"]) if raw.get("last_updated") else at,
        tickers=tuple(dict.fromkeys(t for x in given if ":" not in (t := norm_ticker(x)))),
        n=len(given),
        analyst=bool(channels & ANALYST),
        listed=bool(channels & LISTS),
        preview=bool(channels & PREVIEWS),
        tag=next((t for t in TAGS if t in channels), "other"),
        side=side,
        broker=broker,
        seen=seen,
        first=seen,
        channels=len(channels),
        **facts.headline(raw),
    )


def latest(articles: Iterable[Article]) -> list[Article]:
    """One record of each article, the one updated last; of two updated at the same time the later one in the list."""
    out: dict[int, Article] = {}
    for a in articles:
        if a.id not in out or a.updated >= out[a.id].updated:
            out[a.id] = a
    return list(out.values())


def read_filings(atom: str) -> list[Filing]:
    """The lines of a page of EDGAR's list, the newest first."""
    items = [tuple(dict.fromkeys(re.findall(r"\bItem (\d+\.\d+)", e))) for e in re.findall(r"<entry>.*?</entry>", atom, re.S)]
    return [Filing(x.accn, x.cik.zfill(10), x.form, x.accepted, i, now())
            for x, i in zip(edgar.read_list(atom), items, strict=True)]  # fmt: skip


def read_cover(page: str) -> tuple[datetime, tuple[str, ...]]:
    """When a filing was accepted, and its items, from its own index page."""
    at = re.search(r'Accepted</div>\s*<div class="info">([\d-]+ [\d:]+)<', page)
    if not at:
        raise ValueError("page of a filing: unknown layout")
    return (datetime.fromisoformat(at[1]).replace(tzinfo=NY).astimezone(UTC),
            tuple(dict.fromkeys(re.findall(r"\bItem (\d+\.\d+)", page))))  # fmt: skip


def read_release(raw: Mapping, seen: datetime | None = None) -> Release:
    """A record of the earnings calendar. Its times are New York's; midnight means unknown, and so does a time that was only
    expected, as long as there are no figures: such a date passes without any results."""
    day, t = date.fromisoformat(raw["date"]), raw.get("time") or "00:00:00"
    at = None
    told = raw.get("actual_eps") is not None or raw.get("actual_revenue") is not None
    if t != "00:00:00" and (told or raw.get("date_status") != "projected"):
        at = datetime.combine(day, clock.fromisoformat(t), tzinfo=NY).astimezone(UTC)
    x = raw.get("eps_surprise_percent")
    return Release(str(raw["benzinga_id"]), norm_ticker(raw["ticker"]), day, at,
                   None if x is None else float(x), seen)  # fmt: skip


# --------------------------------------------------------------------------- items to events

def article_events(articles: Iterable[Article], who: Who) -> list[NewsEvent]:
    """Kinds ``article``, ``story``, ``list`` and ``rating``. To know which stories are the first in 24 hours,
    the articles must begin 24 hours before the first event that matters."""
    out = []
    last: dict[str, datetime] = {}  # the story before, by name
    for a in sorted(articles, key=lambda a: (a.at, a.id)):
        day, late = a.at.astimezone(NY).date(), a.updated - a.at > REVISED
        for i in dict.fromkeys(filter(None, (who(t, day) for t in a.tickers))):

            def add(kind: str, i=i, a=a, **kw) -> None:
                out.append(NewsEvent(kind, i, a.at, ref=str(a.id), seen=a.seen, **kw))

            add("article", value=a.n)
            if a.n <= 2 and not a.analyst and not a.listed:
                # one revised late is a story, but no trigger
                if not late:
                    add("story", value=a.n, tag=a.tag, flag=i not in last or a.at - last[i] > QUIET)
                last[i] = a.at
            if a.preview and not late:
                add("list", value=a.n, tag=a.tag)
            if a.side:
                add("rating", side=a.side, tag=a.broker)
    return out


def filing_events(filings: Iterable[Filing], ciks: Mapping[str, Sequence[str]],
                  own: Iterable[str]) -> list[NewsEvent]:  # fmt: skip
    """Kind ``8-K`` (original ones: ``tag`` items, ``flag`` results among them) and ``article``. A joint
    filing counts for one filer: one whose CIK is in ``own`` (the main CIK of a security), else one of
    ``ciks`` (all CIKs -> securities), else the one who filed it (``owners`` in ``sec/filings.py``)."""
    own, joint = set(own), defaultdict(list)
    for f in filings:
        joint[f.accn].append(f)
    out = []
    for x in joint.values():
        f = min(x, key=lambda f: (f.cik not in own, f.cik not in ciks, f.cik != f.accn[:10], f.cik))
        for i in dict.fromkeys(ciks.get(f.cik, ())):
            if f.form in FORMS:
                out.append(NewsEvent("article", i, f.at, value=1, tag="8-K", ref=f.accn, seen=f.seen))
            if f.form == "8-K":
                out.append(NewsEvent("8-K", i, f.at, flag=RESULTS in f.items, tag=",".join(f.items),
                                     ref=f.accn, seen=f.seen))  # fmt: skip
    return out


def release_events(releases: Iterable[Release], filings: Iterable[Filing], who: Who,
                   ciks: Mapping[str, Sequence[str]]) -> list[NewsEvent]:  # fmt: skip
    """Kind ``release``: results at Benzinga's time; if it has none, at that of the nearest 8-K with
    results, if filed within a day (``earnings_releases`` in ``alphas/news.py``). Neither: left out."""
    told = defaultdict(list)
    for f in filings:
        if RESULTS in f.items and f.form in FORMS:
            for i in ciks.get(f.cik, ()):
                told[i].append(f)
    out = []
    for r in sorted(releases, key=lambda r: (r.day, r.ticker, r.id)):
        i = who(r.ticker, r.day)
        if not i:
            continue
        at, source, seen = r.at, "bz", r.seen
        if not at or r.day < TIMES_GOOD:
            source = "bz_early"
            ref = at or datetime.combine(r.day, clock(12), tzinfo=NY)
            f = min(told[i], key=lambda f: (abs(f.at - ref), f.form != "8-K"), default=None)
            if f and abs((f.at.astimezone(NY).date() - r.day).days) <= 1:
                at, source, seen = f.at, "sec", f.seen
        if at:
            x = math.nan if r.surprise is None else r.surprise
            out.append(NewsEvent("release", i, at, (x > 0) - (x < 0), x, tag=source, ref=r.id,
                                 seen=seen and max(seen, at)))  # fmt: skip
    return out


def once(events: Iterable[NewsEvent], sessions: Sequence[date]) -> list[NewsEvent]:
    """In order of time, with one rating per name, broker, direction and session, and one release
    per name and session, the first of each. ``sessions``: sorted."""
    done, out = set(), []
    for e in sorted(events, key=lambda e: e.at):
        if e.kind in ("rating", "release"):
            key = (e.kind, e.security_id, session_of(e.at, sessions),
                   *((e.tag, e.side) if e.kind == "rating" else ()))  # fmt: skip
            if key in done:
                continue
            done.add(key)
        out.append(e)
    return out


# --------------------------------------------------------------------------- the feed


class Doubtful(ValueError):
    """An answer that looks wrong. ``since``: what came later than this may be missing."""

    def __init__(self, text: str, since: datetime):
        super().__init__(text)
        self.since = since


@dataclass(frozen=True)
class Health:
    last_poll: datetime | None  # everything there was at this time has been read
    newest: Mapping[str, datetime]  # by source, the time of the newest item
    failing: Mapping[str, str]  # by source, why it could not be read the last time
    late: int  # articles that appeared more than 5 minutes after their time, while we watched
    delay: float  # median seconds from publication to us of the articles that came while we watched
    unreadable: int  # records in a form we do not know
    missed: int = 0  # 8-Ks in a daily index, but never seen in the list; read from there
    good: Mapping[str, datetime] = field(default_factory=dict)  # by source, until when it has been read
    doubts: Mapping[str, tuple[str, datetime]] = field(default_factory=dict)  # why a source is not believed, and since when
    refused: str = ""  # by the SEC

    def trouble(self, source: str, at: datetime | None = None) -> tuple[str, datetime] | None:
        """Why no trade should rest on this source though it answers, and since when; or None."""
        at = at or now()
        wall, n = at.astimezone(NY), self.newest.get("articles")
        busy = wall.weekday() < 5 and clock(7) <= wall.time() < clock(16)
        if source == "articles" and busy and (not n or at - n > (BUSY if wall.time() < clock(10) else SILENCE)):
            return f"no article since {n and n.astimezone(NY):%H:%M}", n or at
        return self.doubts.get(source)

    def problem(self, at: datetime | None = None, max_age: float = 180.0) -> str | None:
        """Why no trade should rest on this feed, or None."""
        at = at or now()
        if self.last_poll is None:
            return f"news has not been read yet {dict(self.failing) or ''}".strip()
        if (age := (at - self.last_poll).total_seconds()) > max_age:
            return f"news was last complete {age:.0f} s ago {dict(self.failing) or ''}".strip()
        return next((x[0] for s in SOURCES if (x := self.trouble(s, at))), None)


class NewsFeed:
    """Call ``poll`` every few seconds, from one thread. The first call catches up."""

    def __init__(self, since: datetime, norms: Mapping[str, Norm], by_cik: Mapping[str, list[Norm]],
                 sessions: Sequence[date], folder: Path = LIVE / "news",
                 fetch: Callable[[str, dict], list[dict]] = prices.pages,
                 sec: Sec | None = None, paid: facts.Paid = lambda name, at: None):  # fmt: skip
        """``since``: items published from then on count, usually the previous session's 15:59 (results
        go back ``BACK`` further). ``paid``: each name's last dividend, for the change in a new one. ``norms`` and ``by_cik``: ``norms.load`` and ``norms.names_by_cik``;
        only those names have events. ``sessions``: sorted, from before ``since`` to today."""
        if since.tzinfo is None:
            raise ValueError("since needs a time zone")
        self.since, self.sessions = since.astimezone(UTC), sorted(sessions)
        self._names = {n.ticker: n.security_id for n in norms.values() if n.ticker}
        self._ciks = {c: [n.security_id for n in x] for c, x in by_cik.items()}
        self._own = {n.cik for n in norms.values() if n.cik}
        self._fetch, self._sec, self._paid = fetch, sec or edgar.shared(), paid
        self._jobs: dict[str, Future] = {}
        self._good: dict[str, datetime] = {}  # by source, when the last complete reading was asked for
        self._failing: dict[str, str] = {}
        self._doubts: dict[str, tuple[str, datetime]] = {}
        self._whole: datetime | None = None  # the last reading of all articles
        self._deep = STEP  # the further page of 8-Ks that is next
        self._deep_read = self.since  # when one was read
        # the list ended here, though 8-Ks before may count; the days whose index can make up for it; when we last looked
        self._gap: datetime | None = None
        self._need: set[date] = set()
        self._gap_at = self.since
        self._checked: set[date] = set()  # days compared with their index
        self._again: dict[date, datetime] = {}  # when to try an index again
        self._missed = 0
        self._gone: Counter[str] = Counter()  # by record of the earnings calendar, answers in a row without it
        self._size = 0  # records in the last answer that was accepted
        self._fewer: datetime | None = None  # since when that calendar has been too short
        self._raw: tuple = ()  # the last answer with articles: as it came, when it was asked for, from when on, and when it was here
        self._dropped = False
        self._told: set[tuple[str, str, str]] = set()
        self._delays: list[float] = []
        self._bad: set[str] = set()  # ids of records that could not be read
        folder.mkdir(parents=True, exist_ok=True)
        # ``at`` and ``first`` in UTC; ``watched``: it came while we were polling, so that
        # ``first`` - ``at`` is a true delay
        self._db = sqlite3.connect(folder / "index.sqlite", check_same_thread=False)
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS items (source TEXT, id TEXT, at TEXT, first TEXT,"
            " watched INTEGER, data TEXT, PRIMARY KEY (source, id))"
        )
        lo = (self.since - BACK).isoformat()
        self._items: dict[str, dict] = {k: {} for k in _TYPES}
        for source, key, data in self._db.execute("SELECT source, id, data FROM items WHERE at >= ?", (lo,)):
            self._items[source][key] = _load(_TYPES[source], data)

    def close(self) -> None:
        self._db.close()

    def drop(self) -> None:
        """Another feed has taken over: should this one wake up again, it must not write any more."""
        self._dropped = True

    def __enter__(self) -> NewsFeed:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def poll(self, budget: float | None = None) -> list[NewsEvent]:
        """Events since ``since`` that no earlier call returned. Waits at most ``budget`` seconds (1.5; near the open
        0.5, until everything was read once 10) for the sources; one that takes longer is taken in by a later call.
        Trouble is logged and shows in ``health``; it does not raise."""
        at = now()
        self._sec.pulse.look()
        filings = set(self._items["filings"])
        read = {"articles": self._articles, "filings": lambda new: self._filings(new, filings), "earnings": self._earnings}
        for k, f in read.items():
            if k not in self._jobs and (k not in self._good or at - self._good[k] >= EVERY[k]):
                self._jobs[k] = aside(f, k not in self._good)
        days = [d for d in edgar.weekdays(self.since, at) - self._checked if edgar.due(d) <= at >= self._again.get(d, at)]
        # before the first list everything would look missed; and near the open this can wait
        if days and "index" not in self._jobs and "filings" in self._good and (self.gap or not near_open(at)):
            self._again |= dict.fromkeys(days, at + edgar.INDEX_EVERY)
            self._jobs["index"] = aside(self._index, sorted(days), {k.split("/")[0] for k in filings})
        budget = budget or (10.0 if len(self._good) < 3 else 0.5 if near_open(at) else 1.5)
        wait([j for k, j in self._jobs.items() if k in SOURCES], budget)
        for k, job in list(self._jobs.items()):
            if not job.done():
                continue
            del self._jobs[k]
            if self._dropped:
                raise RuntimeError("this feed was replaced")
            try:
                asked, got = job.result()
                if k == "index":
                    self._take_index(asked, got)
                else:
                    self._judge(k, got)
                    for take in ANSWERS if k == "articles" else ():
                        take(*self._raw)
                    self._take(k, got)
            except Exception as e:  # noqa: BLE001 - the other sources go on, this one is tried again
                if self._failing.get(k) != why(e):  # once, not every few seconds
                    log.warning("news: %s not read: %s", k, why(e))
                self._failing[k] = why(e)
                if isinstance(e, Doubtful):
                    self._doubts[k] = str(e), e.since
                continue
            if k in SOURCES:
                self._good[k] = asked
            self._failing.pop(k, None)
            self._doubts.pop(k, None)
        new = [e for e in self.events() if (e.kind, e.security_id, e.ref) not in self._told]
        self._told |= {(e.kind, e.security_id, e.ref) for e in new}
        return new

    def events(self, since: datetime | None = None) -> list[NewsEvent]:
        """All events published from ``since`` (default: the feed's) until now, in order. Before the feed's
        ``since`` only results are complete, for ``BACK``."""
        at, lo, who = now(), since or self.since, lambda t, _: self._names.get(t)
        a, f, r = (self._items[k].values() for k in ("articles", "filings", "earnings"))
        x = article_events(a, who) + filing_events(f, self._ciks, self._own)
        x += release_events(r, f, who, self._ciks)
        x += facts.dividend_events(a, who, self._paid) + facts.coverage_events(a, who)
        return [e for e in once((e for e in x if e.at <= at), self.sessions) if e.at >= lo]

    def results(self) -> list[Filing]:
        """The 8-Ks with results, one line for each filer."""
        return [f for f in self._items["filings"].values() if f.form == "8-K" and RESULTS in f.items]

    @property
    def fresh_at(self) -> datetime | None:
        """Everything published before this was read, as far as the sources had it."""
        return min(self._good.values()) if len(self._good) == 3 else None

    @property
    def gap(self) -> datetime | None:
        """8-Ks accepted before this time may be missing."""
        return self._gap if self._need - self._checked else None

    def health(self) -> Health:
        d, doubts = self._delays, dict(self._doubts)
        newest = {k: max(t) for k, x in self._items.items() if (t := [i.at for i in x.values() if i.at and i.at <= now()])}
        known = {f.accn for f in self._items["filings"].values()}
        if self.gap:
            doubts["filings"] = f"8-Ks before {self.gap.astimezone(NY):%Y-%m-%d %H:%M} may be missing", now()
        elif x := self._sec.pulse.trouble(FORMS, known, self._good.get("filings"), self.sessions):
            doubts["filings"] = x
        return Health(self.fresh_at, newest, dict(self._failing), sum(x > 300 for x in d),
                      statistics.median(d) if d else math.nan, len(self._bad), self._missed, dict(self._good),
                      doubts, self._sec.refused)  # fmt: skip

    # ---- requests, each in a thread of its own; ``new``: the source was not read yet. They return until when
    # their answer is complete, and the answer

    def _articles(self, new: bool) -> tuple[datetime, list[Article]]:
        at, lo = now(), self.since - QUIET  # for the stories before
        if whole := new or not self._whole or at - self._whole >= WHOLE and not near_open(at):
            frm = lo
            self._whole = at  # if it fails, the next polls read the last two hours all the same
        else:
            frm = max(lo, self._good["articles"] - AGAIN)
        asked, raw = self._massive("/benzinga/v2/news", {"published.gte": f"{frm:%Y-%m-%dT%H:%M:%SZ}",
                                                         "sort": "published.asc", "limit": 10_000}, whole)  # fmt: skip
        came = now()
        if whole and not raw:
            raise ValueError("no article at all")
        got = latest(self._read(read_article, raw))
        ids, known = {a.id for a in got}, sorted(self._items["articles"].values(), key=lambda a: a.at)
        due = [a for a in known if frm <= a.at][-LATELY:]
        if len(due) >= 4 and sum(a.id not in ids for a in due) > len(due) / 2:  # a few can be withdrawn
            raise ValueError("the answer lacks articles that we have")
        self._raw = raw, asked, frm, came
        return asked, got

    def _earnings(self, new: bool) -> tuple[datetime, list[Release]]:
        lo, hi = (self.since - BACK).date(), now().astimezone(NY).date()
        asked, raw = self._massive("/benzinga/v1/earnings", {"date.gte": str(lo), "date.lte": str(hi),
                                                             "limit": 10_000}, new)  # fmt: skip
        if not raw:
            raise ValueError("no results at all")
        return asked, self._read(read_release, raw)

    def _massive(self, path: str, params: dict, large: bool) -> tuple[datetime, list[dict]]:
        def ask() -> tuple[datetime, list[dict]]:
            return now(), self._fetch(path, params)

        return first(ask, WHOLE_TAKES / 2, WHOLE_TAKES) if large else first(ask)

    def _read(self, read: Callable, raw: list[dict]) -> list:
        """One broken record must not cost the others; it is logged and counted."""
        seen, out, bad = now(), [], []
        for x in raw:
            try:
                out.append(read(x, seen))
            except (AttributeError, KeyError, TypeError, ValueError):
                bad.append(str(x.get("benzinga_id")))
        if len(bad) > len(raw) / 2:
            raise ValueError("unknown layout")
        if fresh := set(bad) - self._bad:
            log.error("news: unreadable records %s", sorted(fresh))
            self._bad |= fresh
        return out

    def _filings(self, new: bool, have: Collection[str]) -> tuple[datetime, list[Filing]]:
        """From the newest down to one we have; at first, and every minute while there is a gap, to the start of the day
        of ``since``, so that the whole day can be compared with its index. Then one page further down."""
        whole = new or bool(self.gap and now() - self._gap_at >= edgar.HOLE_EVERY)
        if whole:
            self._gap_at = now()
        day = self.since.astimezone(NY).replace(hour=0, minute=0, second=0, microsecond=0)
        out: list[Filing] = []
        page: list[Filing] = []
        start, complete = 0, None
        while True:
            before = page
            until, page = self._page(start)
            complete = complete or until  # the first page has the newest
            if not page:
                self._end(min(f.at for f in before))
                break
            if before and not {(f.accn, f.cik) for f in before} & {(f.accn, f.cik) for f in page}:
                raise ValueError("pages of the list of latest filings do not join")
            out += page
            if whole and max(f.at for f in page) < day:
                self._gap = None
                break
            if not whole and any(_key(f) in have for f in page):
                break
            start += STEP
        if whole:
            self._deep_read = now()
            return complete, out
        try:
            _, page = self._page(self._deep)
        except (httpx.HTTPError, ValueError):  # keep what is new; it matters only if it lasts
            if now() - self._deep_read > timedelta(minutes=2):
                raise
            return complete, out
        self._deep_read = now()
        more = page and max(f.at for f in page) >= self.since
        self._deep = self._deep + STEP if more else STEP
        return complete, out + page

    def _end(self, at: datetime) -> None:
        """The list went back to ``at`` only."""
        self._need = edgar.weekdays(self.since, at - edgar.MORNING) if at > self.since else set()
        self._gap = at if self._need else None

    def _page(self, start: int) -> tuple[datetime, list[Filing]]:
        return edgar.page(self._sec, LIST, start, read_filings)

    def _index(self, days: list[date], known: Collection[str]) -> tuple[set[date], list[Filing]]:
        """The 8-Ks of our names that the daily indexes of ``days`` have and we do not, each from its own page, and
        the days for which that is all."""
        done, out = set(), []
        for day in days:
            try:
                lost: dict[str, list[edgar.Listed]] = defaultdict(list)
                for x in edgar.daily_index(self._sec, day, FORMS):
                    if x.accn not in known:
                        lost[x.accn].append(x)
                for accn, filers in lost.items():
                    if any(x.cik.zfill(10) in self._ciks for x in filers):
                        url = f"{SEC}/Archives/edgar/data/{filers[0].cik}/{accn.replace('-', '')}/{accn}-index.htm"
                        at, items = self._sec.get(url, lambda a: read_cover(a.text))
                        out += [Filing(accn, x.cik.zfill(10), x.form, at, items, now()) for x in filers]
            except Absent:
                if edgar.no_index(day, self.sessions):
                    done.add(day)
            except (httpx.HTTPError, ValueError) as e:  # what was found of the day counts all the same
                log.warning("news: daily index of %s not read: %s", day, why(e))
                self._again[day] = now() + edgar.HOLE_EVERY
            else:
                done.add(day)
        return done, out

    # ---- keeping

    def _judge(self, source: str, got: list) -> None:
        """Refuse an answer that looks wrong, before anything of it is kept."""
        have = self._items[source]
        if source == "articles":
            x = sorted({**have, **{str(a.id): a for a in got}}.values(), key=lambda a: a.at)
            x, old = x[-NEWEST:], sorted(have.values(), key=lambda a: a.at)[:-NEWEST]
            for name in ("tickers", "channels"):
                share, usual = _share(x, name), _share(old if len(old) >= LEARN else got[:-NEWEST], name)
                if share is not None and usual is not None and share <= usual / 2:
                    raise Doubtful(f"only {share:.0%} of the latest articles have {name}, usually {usual:.0%}", x[0].at)
        if source == "earnings":
            lo = (self.since - BACK).date()
            last = self._size or sum(r.day >= lo for r in have.values())  # of an earlier run
            if last >= FROM and len(got) < (1 - FEWER) * last:
                self._fewer = self._fewer or now()
                if now() - self._fewer < FEWER_FOR:
                    raise Doubtful(f"the earnings calendar has {len(got)} records, it had {last}", self._fewer)
                log.warning("news: the shorter earnings calendar is believed now")
            self._fewer, self._size = None, len(got)

    def _take(self, source: str, got: list) -> None:
        have, last = self._items[source], self._good.get(source)
        watched = last is not None and now() - last < timedelta(minutes=2)
        rows = []
        for x in got:
            key = _key(x)
            old = have.get(key)
            if old and source == "articles" and x.at != old.at:  # the other of two records
                if x.updated < old.updated:  # the one that counts has just left the two hours
                    continue
                # Until January 2027 the older one was kept: it gives way at the first reading, and what was there then is not new now
                x = replace(_merge(old, x), seen=old.seen) if last is None and old.seen and x.updated <= old.seen else _merge(old, x)
            elif old:
                x = _merge(old, x)
            if old:
                if x == old:
                    continue
            elif source == "articles" and watched:
                self._delays.append((x.seen - x.at).total_seconds())
            have[key] = x
            at = x.at or datetime.combine(x.day, clock(12), tzinfo=NY).astimezone(UTC)
            rows.append((source, key, at.isoformat(), x.seen.isoformat(), watched and not old, _dump(x)))
        gone = []
        if source == "earnings":  # what moved out of the window, or was withdrawn; one answer without it says little
            away = have.keys() - {_key(x) for x in got} - self._bad
            self._gone = Counter({k: self._gone[k] + 1 for k in away})
            gone = [k for k, n in self._gone.items() if n >= GONE]
            for k in gone:
                del have[k]
        self._db.executemany(
            "INSERT INTO items VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT (source, id)"
            " DO UPDATE SET at = excluded.at, data = excluded.data",
            rows,
        )
        self._db.executemany("DELETE FROM items WHERE source = ? AND id = ?", [(source, k) for k in gone])
        self._db.commit()

    def _take_index(self, done: set[date], got: list[Filing]) -> None:
        new = {f.accn for f in got if _key(f) not in self._items["filings"] and f.at >= self.since}
        self._missed += len(new)
        self._take("filings", got)
        self._checked |= done
        if done:
            log.info("daily index of 8-Ks compared: %s, %d not in the list", sorted(map(str, done)), len(new))


def _key(x: Article | Filing | Release) -> str:
    return f"{x.accn}/{x.cik}" if isinstance(x, Filing) else str(x.id)


def _share(x: list[Article], name: str) -> float | None:
    """Of the articles, how many have tickers or channels. None: too few to say."""
    n = [a.n if name == "tickers" else a.channels for a in x]
    n = [k for k in n if k is not None]
    return sum(k > 0 for k in n) / len(n) if len(n) >= NEWEST else None


_TYPES = {"articles": Article, "filings": Filing, "earnings": Release}


def _merge(old, new):
    """The new version, with the time at which we first had this meaning."""
    if isinstance(new, Filing):
        return old  # never changes
    if isinstance(new, Release):
        same = (old.day, old.at, old.ticker) == (new.day, new.at, new.ticker)
        return replace(new, seen=old.seen if same else new.seen)
    same = replace(new, updated=old.updated, seen=old.seen, first=old.first, channels=old.channels) == old
    return replace(new, first=old.first, seen=old.seen if same else new.seen)


def _dump(x) -> str:
    return json.dumps(asdict(x), default=lambda d: d.isoformat())


def _load(kind: type, text: str):
    known = {f.name for f in fields(kind)}
    x = {k: v for k, v in json.loads(text).items() if k in known}  # another version of this program may have written it
    for k, v in x.items():
        if isinstance(v, list):
            x[k] = tuple(v)
        elif k in ("at", "updated", "seen", "first") and v:
            x[k] = datetime.fromisoformat(v)
        elif k == "day":
            x[k] = date.fromisoformat(v)
    return kind(**x)


def main(argv: list[str] | None = None) -> None:
    """Catch up, perhaps watch for a while, and print what was found, by kind."""
    from . import norms

    ap = argparse.ArgumentParser(description=main.__doc__)
    ap.add_argument("--since", required=True, help='New York time, "2026-12-22 16:00"')
    ap.add_argument("--watch", type=float, default=0, help="minutes to go on polling, every 5 seconds")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    since = datetime.fromisoformat(args.since).replace(tzinfo=NY)
    files = sorted(norms.NORMS.glob("*.parquet"))
    if not files:
        raise SystemExit("no norms yet: python -m veyra_live.norms")
    day = date.fromisoformat(files[-1].stem)
    # weekdays will do here: sessions only decide which of two results or ratings is the first
    days = [d for i in range(-30, 8) if (d := since.date() + timedelta(days=i)).weekday() < 5]
    with NewsFeed(since, norms.load(day), norms.names_by_cik(day), days) as feed:
        t0 = time.monotonic()
        found = feed.poll(budget=60)
        print(f"caught up in {time.monotonic() - t0:.1f} s, names of {day}")
        took, end = [], time.monotonic() + 60 * args.watch
        while time.monotonic() < end:
            time.sleep(5)
            t0 = time.monotonic()
            found += feed.poll()
            took.append(time.monotonic() - t0)
        if took:
            print(f"{len(took)} polls: median {statistics.median(took):.2f} s, longest {max(took):.2f} s")
        h = feed.health()
        for kind, n in sorted(Counter(e.kind for e in found).items()):
            names = len({e.security_id for e in found if e.kind == kind})
            print(f"{kind:8} {n:6}  on {names} names")
        print("tags of stories:", dict(Counter(e.tag for e in found if e.kind == "story")))
        for k, t in h.newest.items():
            print(f"newest of {k}: {t.astimezone(NY):%Y-%m-%d %H:%M:%S}")
        print(f"failing: {dict(h.failing)}; late: {h.late}; unreadable: {h.unreadable};"
              f" delay {h.delay:.0f} s; problem: {h.problem()}")


if __name__ == "__main__":
    main()
