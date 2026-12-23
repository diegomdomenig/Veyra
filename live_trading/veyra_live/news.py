"""Benzinga articles, 8-Ks and results times, seconds after they appear, as ``NewsEvent``s.

**Meaning.** The functions of the first half are pure and follow ``r3_events.py`` and ``build_news`` in
``r3_data.py`` (research): which article is a story, a list or a rating, whether a story is the first on
its name in 24 hours, when results came out, whose 8-K a joint one is. Kind ``article`` is every
article (``value``: tickers) and every 8-K, amended ones too (``tag`` "8-K"), for "no news at all".

**What research knew and we cannot.** It has every article in its last version, and leaves out as a
trigger what was revised more than 30 minutes after publication. We use the latest version there is
*now*: a revision that has already happened counts as in research, a later one shows in ``revised``.
In the same way results have the time and the numbers that Benzinga gives now; before the numbers are in,
``side`` is 0 and ``value`` NaN.

**Sources.** Massive's ``/benzinga/v2/news`` can be asked by publication time only (it ignores other
filters without saying so), so every poll reads the last two hours again, and now and then the whole
window: that finds articles entered late, revised ones, and all that a break of ours missed.
``/benzinga/v1/earnings`` is read again whole. 8-Ks come from EDGAR's list of latest filings, which has
their items. **One accepted after 17:30 is published at about 06:00 of the next business day** and then
enters the list below newer ones, so each poll also reads one page further down, in turn.

No text is kept: ``data/live/news/index.sqlite`` holds ids, times, tickers and what was derived, so that
a restart still knows when something was first seen.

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
from collections.abc import Callable, Iterable, Mapping, Sequence
from concurrent.futures import Future, ThreadPoolExecutor, wait
from dataclasses import asdict, dataclass, replace
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from pathlib import Path

import httpx

from . import prices
from .model import NewsEvent, Norm, now, session_of
from .settings import LIVE, NY, secret

log = logging.getLogger(__name__)

RATED = {"analyst ratings", "price target", "upgrades", "downgrades", "initiation", "reiteration"}
ANALYST = RATED | {"analyst color"}
PREVIEWS = {"movers", "pre-market outlook"}
LISTS = PREVIEWS | {"after-hours center", "intraday update", "markets", "movers & shakers"}
TAGS = ("guidance", "offerings", "earnings", "m&a", "fda")  # the first that fits
REVISED = timedelta(minutes=30)  # an article changed later than this is no trigger
QUIET = timedelta(hours=24)  # without a story before the next one is a "first"
RESULTS = "2.02"  # the 8-K item
FORMS = ("8-K", "8-K/A")  # EDGAR's list has rarer kinds too
TIMES_GOOD = date(2015, 1, 1)  # before, an 8-K's time beats Benzinga's (for the check on old years)

LIST = (
    "https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type=8-K&company=&dateb="
    "&owner=include&start={start}&count=100&output=atom"
)
STEP = 90  # lines between the starts of two pages of 100
SEC_WAIT = 0.5  # seconds between requests to the SEC, which others here use too
AGAIN = timedelta(hours=2)  # of articles read again at every poll
WHOLE = timedelta(minutes=5)  # between two readings of the whole window
EARNINGS = timedelta(seconds=4)  # between two readings of the earnings calendar: every poll
BACK = timedelta(days=12)  # of results: more than the five sessions EV39 looks back
SILENCE = timedelta(minutes=45)  # without any article on a weekday from 07:00 to 16:00: a fault,
BUSY = timedelta(minutes=15)  # and until 10:00, when the trades are decided, already after this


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


# "<Broker> Upgrades <Company> to <Rating>": copied from ``parse_rating`` in ``r2_earnings.py``
_VERB = (
    r"Upgrades|Downgrades|Maintains|Maitnains|Reiterates|Initiates|Resumes|Assumes|"
    r"Reinstates|Raises|Lowers|Lifts|Cuts|Boosts|Upgraded|Downgraded|Reduces|Trims|Ups"
)
_BROKER = re.compile(rf"^(?:UPDATE:\s*)?(?P<b>[A-Z][^,:;]{{1,40}}?)\s+(?P<v>{_VERB})\b")
_DROP = {"and", "co", "company", "securities", "capital", "markets", "group", "research",
         "partners", "llc", "inc", "ltd", "the", "update", "llp", "lp"}  # fmt: skip


def rating(title: str) -> tuple[int, str]:
    """(+1 upgrade / -1 downgrade / 0 anything else, broker) of an analyst headline."""
    m = _BROKER.search(title.replace("&amp;", "&"))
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
    )


def read_filings(atom: str, seen: datetime | None = None) -> tuple[datetime | None, list[Filing]]:
    """When a page of EDGAR's list was made, and its lines, the newest first."""
    made = re.search(r"<updated>(.*?)</updated>", atom.partition("<entry>")[0])
    out = []
    for e in re.findall(r"<entry>.*?</entry>", atom, re.S):
        accn = re.search(r"accession-number=([\d-]+)", e)
        cik = re.search(r"/data/(\d+)/", e)
        when = re.search(r"<updated>(.*?)</updated>", e)
        form = re.search(r'term="(.*?)"', e)
        if not (accn and cik and when and form):
            raise ValueError("list of latest filings: unknown layout")
        at = datetime.fromisoformat(when[1]).astimezone(UTC)
        items = tuple(dict.fromkeys(re.findall(r"\bItem (\d+\.\d+)", e)))
        out.append(Filing(accn[1], cik[1].zfill(10), form[1], at, items, seen))
    return (datetime.fromisoformat(made[1]).astimezone(UTC) if made else None), out


def read_release(raw: Mapping, seen: datetime | None = None) -> Release:
    """A record of the earnings calendar. Its times are New York's; midnight means unknown."""
    day, t = date.fromisoformat(raw["date"]), raw.get("time") or "00:00:00"
    at = None
    if t != "00:00:00":
        at = datetime.combine(day, clock.fromisoformat(t), tzinfo=NY).astimezone(UTC)
    x = raw.get("eps_surprise_percent")
    return Release(str(raw["benzinga_id"]), norm_ticker(raw["ticker"]), day, at,
                   None if x is None else float(x), seen)  # fmt: skip


# --------------------------------------------------------------------------- items to events

Who = Callable[[str, date], str | None]  # ticker, New York date -> security_id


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


@dataclass(frozen=True)
class Health:
    last_poll: datetime | None  # everything there was at this time has been read
    newest: Mapping[str, datetime]  # by source, the time of the newest item
    failing: Mapping[str, str]  # by source, why it could not be read the last time
    gap: datetime | None  # 8-Ks accepted before this time may be missing
    late: int  # articles that appeared more than 5 minutes after their time, while we watched
    delay: float  # median seconds from publication to us of the articles that came while we watched
    unreadable: int  # records in a form we do not know

    def problem(self, at: datetime | None = None, max_age: float = 180.0) -> str | None:
        """Why no trade should rest on this feed, or None."""
        at = at or now()
        if self.last_poll is None:
            return f"news has not been read yet {dict(self.failing) or ''}".strip()
        if (age := (at - self.last_poll).total_seconds()) > max_age:
            return f"news was last complete {age:.0f} s ago {dict(self.failing) or ''}".strip()
        if self.gap:
            return f"8-Ks before {self.gap.astimezone(NY):%Y-%m-%d %H:%M} may be missing"
        wall = at.astimezone(NY)
        n = self.newest.get("articles")
        busy = wall.weekday() < 5 and clock(7) <= wall.time() < clock(16)
        if busy and (not n or at - n > (BUSY if wall.time() < clock(10) else SILENCE)):
            return f"no article since {n and n.astimezone(NY):%H:%M}"
        return None


class NewsFeed:
    """Call ``poll`` every few seconds, from one thread. The first call catches up."""

    def __init__(self, since: datetime, norms: Mapping[str, Norm], by_cik: Mapping[str, list[Norm]],
                 sessions: Sequence[date], folder: Path = LIVE / "news",
                 fetch: Callable[[str, dict], list[dict]] = prices.pages,
                 sec: httpx.Client | None = None):  # fmt: skip
        """``since``: items published from then on count, usually the previous session's 15:59 (results
        go back ``BACK`` further). ``norms`` and ``by_cik``: ``norms.load`` and ``norms.names_by_cik``;
        only those names have events. ``sessions``: sorted, from before ``since`` to today."""
        if since.tzinfo is None:
            raise ValueError("since needs a time zone")
        self.since, self.sessions = since.astimezone(UTC), sorted(sessions)
        self._names = {n.ticker: n.security_id for n in norms.values() if n.ticker}
        self._ciks = {c: [n.security_id for n in x] for c, x in by_cik.items()}
        self._own = {n.cik for n in norms.values() if n.cik}
        self._fetch = fetch
        self._sec = sec or httpx.Client(
            headers={"User-Agent": secret("SEC_USER_AGENT"), "Accept-Encoding": "gzip, deflate"},
            timeout=httpx.Timeout(10.0, connect=5.0),
        )
        self._pool = ThreadPoolExecutor(3, "news")
        self._jobs: dict[str, tuple[datetime, Future]] = {}
        self._good: dict[str, datetime] = {}  # by source, the start of the last complete reading
        self._failing: dict[str, str] = {}
        self._whole: datetime | None = None  # the last reading of all articles
        self._deep, self._sec_next = STEP, 0.0  # the further page of 8-Ks that is next
        self._deep_read = self.since  # when one was read
        self._gap: datetime | None = None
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
        self._pool.shutdown()
        self._sec.close()
        self._db.close()

    def __enter__(self) -> NewsFeed:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def poll(self, budget: float | None = None) -> list[NewsEvent]:
        """Events since ``since`` that no earlier call returned. Waits at most ``budget`` seconds (1.5; at first
        60) for the sources; one that takes longer is taken in by a later call. Trouble is logged and
        shows in ``health``; it does not raise."""
        at = now()
        due = {"articles": self._articles, "filings": self._filings}
        if at - self._good.get("earnings", self.since - BACK) >= EARNINGS:
            due["earnings"] = self._earnings
        for k, read in due.items():
            if k not in self._jobs:
                self._jobs[k] = at, self._pool.submit(read, k not in self._good)
        wait([j for _, j in self._jobs.values()], budget or (1.5 if len(self._good) == 3 else 60.0))
        for k, (began, job) in list(self._jobs.items()):
            if not job.done():
                continue
            del self._jobs[k]
            try:
                self._take(k, job.result())
            except Exception as e:  # noqa: BLE001 - the other sources go on, this one is tried again
                if self._failing.get(k) != (why := _why(e)):  # once, not every few seconds
                    log.warning("news: %s not read: %s", k, why)
                self._failing[k] = why
                continue
            self._good[k] = began
            self._failing.pop(k, None)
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
        return [e for e in once((e for e in x if e.at <= at), self.sessions) if e.at >= lo]

    def revised(self) -> set[str]:
        """Refs of the articles changed more than 30 minutes after publication: research would not have
        traded on them. Ask at the end of the day, to mark the trades that were."""
        return {str(a.id) for a in self._items["articles"].values() if a.updated - a.at > REVISED}

    @property
    def fresh_at(self) -> datetime | None:
        """Everything published before this was read, as far as the sources had it."""
        return min(self._good.values()) if len(self._good) == 3 else None

    def health(self) -> Health:
        d = self._delays
        newest = {k: max(t) for k, x in self._items.items() if (t := [i.at for i in x.values() if i.at])}
        return Health(self.fresh_at, newest, dict(self._failing), self._gap, sum(x > 300 for x in d),
                      statistics.median(d) if d else math.nan, len(self._bad))  # fmt: skip

    # ---- requests, each in a thread of its own; ``first``: the source was not read yet

    def _articles(self, first: bool) -> list[Article]:
        at, lo = now(), self.since - QUIET  # for the stories before
        if whole := first or not self._whole or at - self._whole >= WHOLE:
            frm = lo
            self._whole = at  # if it fails, the next polls read the last two hours all the same
        else:
            frm = max(lo, self._good["articles"] - AGAIN)
        raw = self._fetch("/benzinga/v2/news", {"published.gte": f"{frm:%Y-%m-%dT%H:%M:%SZ}",
                                                "sort": "published.asc", "limit": 10_000})  # fmt: skip
        if whole and not raw:
            raise ValueError("no article at all")
        return self._read(read_article, raw)

    def _earnings(self, first: bool) -> list[Release]:
        lo, hi = (self.since - BACK).date(), now().astimezone(NY).date()
        raw = self._fetch("/benzinga/v1/earnings", {"date.gte": str(lo), "date.lte": str(hi),
                                                    "limit": 10_000})  # fmt: skip
        if not raw:
            raise ValueError("no results at all")
        return self._read(read_release, raw)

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
        if new := set(bad) - self._bad:
            log.error("news: unreadable records %s", sorted(new))
            self._bad |= new
        return out

    def _filings(self, first: bool) -> list[Filing]:
        """From the newest down to one we have, or at first to ``since``; then one page further down."""
        have = {f.accn for f in self._items["filings"].values()}
        out: list[Filing] = []
        page: list[Filing] = []
        start, self._gap = 0, self._gap if not first else None
        while True:
            before, page = page, self._page(start)
            if not page:
                self._gap = min(f.at for f in before)
                break
            if before and not {(f.accn, f.cik) for f in before} & {(f.accn, f.cik) for f in page}:
                raise ValueError("pages of the list of latest filings do not join")
            out += page
            if max(f.at for f in page) < self.since:
                break
            if not first and any(f.accn in have for f in page):
                break
            start += STEP
        if first:
            self._deep_read = now()
        else:
            try:
                page = self._page(self._deep)
            except httpx.HTTPError:  # keep what is new; it matters only if it lasts
                if now() - self._deep_read > timedelta(minutes=2):
                    raise
                return out
            self._deep_read = now()
            out += page
            more = page and max(f.at for f in page) >= self.since
            self._deep = self._deep + STEP if more else STEP
        return out

    def _page(self, start: int) -> list[Filing]:
        time.sleep(max(0.0, self._sec_next - time.monotonic()))
        self._sec_next = time.monotonic() + SEC_WAIT
        r = self._sec.get(LIST.format(start=start))
        r.raise_for_status()
        made, page = read_filings(r.text, now())
        if start == 0 and (not page or not made or abs(now() - made) > timedelta(minutes=5)):
            raise ValueError("list of latest filings is empty or old")
        return page

    # ---- keeping

    def _take(self, source: str, got: list) -> None:
        have, last = self._items[source], self._good.get(source)
        watched = last is not None and now() - last < timedelta(minutes=2)
        rows = []
        for x in got:
            key = f"{x.accn}/{x.cik}" if source == "filings" else str(x.id)
            old = have.get(key)
            if old:
                x = _merge(old, x)
                if x == old:
                    continue
            elif source == "articles" and watched:
                self._delays.append((x.seen - x.at).total_seconds())
            have[key] = x
            at = x.at or datetime.combine(x.day, clock(12), tzinfo=NY).astimezone(UTC)
            rows.append((source, key, at.isoformat(), x.seen.isoformat(), watched and not old, _dump(x)))
        if source == "earnings":  # what moved out of the window, or is gone
            for key in have.keys() - {str(x.id) for x in got}:
                del have[key]
        self._db.executemany(
            "INSERT INTO items VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT (source, id)"
            " DO UPDATE SET at = excluded.at, data = excluded.data",
            rows,
        )
        self._db.commit()


_TYPES = {"articles": Article, "filings": Filing, "earnings": Release}


def _merge(old, new):
    """The new version, with the time at which we first had this meaning."""
    if isinstance(new, Filing):
        return old  # never changes
    if isinstance(new, Release):
        same = (old.day, old.at, old.ticker) == (new.day, new.at, new.ticker)
        return replace(new, seen=old.seen if same else new.seen)
    same = replace(new, updated=old.updated, seen=old.seen, first=old.first) == old
    return replace(new, first=old.first, seen=old.seen if same else new.seen)


def _dump(x) -> str:
    return json.dumps(asdict(x), default=lambda d: d.isoformat())


def _load(kind: type, text: str):
    x = json.loads(text)
    for k, v in x.items():
        if isinstance(v, list):
            x[k] = tuple(v)
        elif k in ("at", "updated", "seen", "first") and v:
            x[k] = datetime.fromisoformat(v)
        elif k == "day":
            x[k] = date.fromisoformat(v)
    return kind(**x)


def _why(e: Exception) -> str:
    """Short, without the request: its headers hold the contact address."""
    if isinstance(e, httpx.HTTPStatusError):
        return f"HTTP {e.response.status_code}"
    return type(e).__name__ if isinstance(e, httpx.HTTPError) else str(e)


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
        found = feed.poll()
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
