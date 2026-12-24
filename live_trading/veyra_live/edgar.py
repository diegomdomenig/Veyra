"""New insider purchases (Form 4) from EDGAR, minutes after acceptance.

**Meaning.** ``parse`` turns one filing into an ``InsiderBuy`` by the research definition
(``insider_buys`` in ``r2_edgar.py`` on ``veyra.sec.insider``), except that it applies no dollar
threshold. Two things it follows on purpose: 10b5-1 plans are found in the text of footnotes and
remarks only, not in the checkbox added in 2023, and an owner with no role at all counts as a director.
Prices keep all their decimals; the research data has them rounded to cents.

**Sources.** The list of latest filings (``browse-edgar?action=getcurrent``) names every ownership
filing of about the last three business days, newest first, once per issuer and owner, 100 lines a
page. Its times are the acceptance times. Pages are asked for with an overlap and must share a line, or
a filing could fall between two of them. The daily index is the second source: it appears about 22:10
New York time and is compared with the list for every finished day since ``since``. It also covers what
the list no longer reaches; a day that neither covers is a *gap* in ``Health``, and the list is read down
to it again while it stands. EDGAR is closed on some days on which the exchange is open, and then there is no index.
A list can also stand still while its page looks new: ``Pulse`` compares it with the list of all forms.

**One request per filing.** The full submission (``<accession number>.txt``) holds the acceptance
time and the XML. It is stored under ``raw/<day>/``, and what became of each filing in
``index.sqlite``, so nothing is downloaded twice, also after a restart. What cannot be downloaded stays
pending and is tried again at the next poll.

**Every request to the SEC of this program goes through ``Sec``,** those for 8-Ks in ``news.py`` too.

    python -m veyra_live.edgar --since "2026-12-22 16:00"
"""

from __future__ import annotations

import argparse
import gzip
import json
import logging
import math
import os
import re
import sqlite3
import threading
import time
import xml.etree.ElementTree as ET
from collections.abc import Callable, Collection, Container
from concurrent.futures import Future, ThreadPoolExecutor, as_completed, wait
from dataclasses import asdict, dataclass, replace
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from email.utils import parsedate_to_datetime
from pathlib import Path

import httpx

from .model import InsiderBuy, now
from .settings import LIVE, NY, secret

log = logging.getLogger(__name__)

SEC = "https://www.sec.gov"
LIST = (
    SEC + "/cgi-bin/browse-edgar?action=getcurrent&type=4&company=&dateb=&owner=only"
    "&start={start}&count=100&output=atom"
)
ALL = LIST.replace("type=4", "type=").replace("owner=only", "owner=include")  # filings of every form
STEP = 90  # lines between the starts of two pages of 100
OVERLAP = timedelta(minutes=20)  # listed again at every poll, for filings that appear late
GIVE_UP = 10  # attempts to download a filing
INDEX_EVERY = timedelta(minutes=20)  # between attempts at a daily index that is not there yet
HOLE_EVERY = timedelta(minutes=1)  # between attempts to close a gap
NO_INDEX = timedelta(days=1)  # an index so late will not come: EDGAR was closed
MORNING = timedelta(hours=7)  # EDGAR opens at 06:00: a list that ends before this hour has that whole day

MAX_RPS = 5.0
LONGEST = 10.0  # seconds for an answer, a second request included
HEDGE = 3.0  # seconds after which the second request goes out: a quarter of the first ones can take longer
INDEX_LONGEST = 20.0  # a daily index has a megabyte
REFUSED = 10.0, 120.0  # seconds of silence after a 403 or 429: at first, and at most
OLD = timedelta(seconds=60)  # a list page made longer ago is refused

PULSE_EVERY = timedelta(minutes=1)
STILL = timedelta(minutes=20)  # without a filing of any kind while EDGAR is busy; 3.7 minutes is the most seen on two days, but
# between the holidays it may be quieter, and a wrong alarm costs all trades that need the news
LAG = timedelta(minutes=3)  # a filing that the list of all forms has, and the list of its own form after so long has not
BLIND = timedelta(minutes=5)  # without the list of all forms

_PLAN = re.compile(r"10\s*b\s*-?\s*5\s*-?\s*1", re.I)
_CXO = re.compile(
    r"\b(CEO|CFO|chief\s+executive|chief\s+financial|principal\s+executive|principal\s+financial)",
    re.I,
)
UNREADABLE = "unreadable"  # how the reason starts when the filing itself is broken


# --------------------------------------------------------------------------- one filing


def _tree(doc: bytes) -> ET.Element:
    """The ``ownershipDocument`` of a full submission or a bare XML file."""
    m = re.search(rb"<XML>\s*(.*?)\s*</XML>", doc, re.S)
    xml = m[1] if m else doc.strip()
    try:
        root = ET.fromstring(xml)
    except ET.ParseError:  # wrong encoding declared, or control characters
        s = re.sub(r"^\s*<\?xml.*?\?>", "", xml.decode("utf-8", "replace"), flags=re.S)
        root = ET.fromstring(re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", s))
    for e in root.iter():
        e.tag = e.tag.rpartition("}")[2]
    if root.tag != "ownershipDocument":
        raise ValueError(f"root is {root.tag[:40]}")
    return root


def _get(node: ET.Element, path: str) -> str:
    """Text of a field, which most sit in a ``value`` element and some do not."""
    return (node.findtext(path + "/value") or node.findtext(path) or "").strip()


def _num(s: str) -> float:
    """A product with a missing or malformed factor counts as zero dollars."""
    try:
        x = float(s)
    except ValueError:
        return 0.0
    return x if math.isfinite(x) else 0.0


def _day(s: str) -> date | None:
    try:
        return date.fromisoformat(s[:10])  # some carry a time zone: 2012-03-01-05:00
    except ValueError:
        return None


def header_time(doc: bytes) -> datetime | None:
    m = re.search(rb"<ACCEPTANCE-DATETIME>\s*(\d{14})", doc)
    try:
        at = datetime.strptime(m[1].decode(), "%Y%m%d%H%M%S") if m else None
    except ValueError:
        return None
    return at and at.replace(tzinfo=NY).astimezone(UTC)


def parse(
    doc: str | bytes, accn: str = "", accepted: datetime | None = None
) -> tuple[InsiderBuy | None, str]:
    """The purchases of one filing, or None and why there are none. ``doc`` is the full submission
    text, or the XML alone with ``accn`` and ``accepted`` given. A reason that starts with
    ``UNREADABLE`` means that the filing could not be judged."""
    doc = doc.encode() if isinstance(doc, str) else doc
    m = re.search(rb"ACCESSION NUMBER:\s*([\d-]+)", doc)
    accn = m[1].decode() if m else accn
    try:
        accepted = header_time(doc) or accepted
        root = _tree(doc)
    except (ET.ParseError, ValueError) as e:
        return None, f"{UNREADABLE}: {e}"
    form = _get(root, "documentType")
    if form != "4":
        return None, f"form {form or 'unknown'}"

    lines = [
        x for x in root.iter("nonDerivativeTransaction")
        if _get(x, "transactionCoding/transactionCode").upper() == "P"
    ]  # fmt: skip
    if not lines:
        return None, "no purchase"
    plans = {f.get("id") for f in root.iter("footnote") if _PLAN.search("".join(f.itertext()))}
    refs = {f.get("id") for x in lines for f in x.iter("footnoteId")}
    if plans & refs or _PLAN.search(_get(root, "remarks")):
        return None, "10b5-1 plan"

    owners = root.findall("reportingOwner")
    issuer = _get(root, "issuer/issuerCik")
    if not owners or not issuer or not accn or accepted is None:
        return None, f"{UNREADABLE}: no owner, issuer, accession number or acceptance time"

    def any_owner(role: str) -> bool:
        path = f"reportingOwnerRelationship/{role}"
        return any(_get(o, path).lower() in ("1", "true") for o in owners)

    director, officer = any_owner("isDirector"), any_owner("isOfficer")
    if any_owner("isTenPercentOwner") and not director and not officer:
        return None, "10% owner only"
    titles = [_get(o, "reportingOwnerRelationship/officerTitle") for o in owners]
    title = next((t for t in titles if t), "")
    amounts = [
        _num(_get(x, "transactionAmounts/transactionShares"))
        * _num(_get(x, "transactionAmounts/transactionPricePerShare"))
        for x in lines
    ]
    days = [d for x in lines if (d := _day(_get(x, "transactionDate")))]
    return InsiderBuy(
        accn=accn,
        issuer_cik=issuer.zfill(10),
        owner_cik=_get(owners[0], "reportingOwnerId/rptOwnerCik").zfill(10),
        accepted=accepted,
        value=math.fsum(amounts),
        role="cxo" if _CXO.search(title) else "officer" if officer else "director",
        trans_date=max(days, default=None),
    ), "purchase"


# --------------------------------------------------------------------------- asking


class Refused(httpx.HTTPError):
    """The SEC turned us away (403, 429), just now or a moment ago."""


class Absent(httpx.HTTPError):
    """There is no such file. An answer, not a failure."""


@dataclass(frozen=True)
class Answer:
    body: bytes
    asked: datetime  # when the request went out
    published: str | None  # the file's own time

    @property
    def text(self) -> str:
        return self.body.decode("utf-8", "replace")


def aside(f: Callable, *args) -> Future:
    """``f`` in a daemon thread. One that hangs holds up nobody, not even the end of the program, as one of a
    pool would."""
    out: Future = Future()

    def go() -> None:
        try:
            out.set_result(f(*args))
        except BaseException as e:  # noqa: BLE001 - it belongs to whoever asks for the result
            out.set_exception(e)

    threading.Thread(target=go, daemon=True).start()
    return out


def _final(e: BaseException) -> bool:
    """Asking again at once would bring the same."""
    return isinstance(e, Refused | Absent) or (
        isinstance(e, httpx.HTTPStatusError) and e.response.status_code < 500
    )


def first(ask: Callable, after: float | None = None, longest: float | None = None):
    """The first good answer of ``ask``. It is asked a second time if there is none after ``after`` seconds, or at once
    if it failed. No answer after ``longest`` seconds in all is an error, whatever hangs: httpx limits only the pause
    between two pieces of an answer, and not the search for the address."""
    after, longest = HEDGE if after is None else after, LONGEST if longest is None else longest
    end = time.monotonic() + longest
    jobs = [aside(ask)]
    wait(jobs, min(after, longest))
    if not jobs[0].done() or (e := jobs[0].exception()) and not _final(e):
        jobs.append(aside(ask))
    try:
        for job in as_completed(jobs, max(end - time.monotonic(), 0.0)):
            if not (e := job.exception()):
                return job.result()
            if _final(e):
                break
    except TimeoutError:
        raise httpx.ReadTimeout(f"no answer in {longest:g} s") from None
    raise e


def why(e: Exception) -> str:
    """Short, without the request: its headers hold the contact address."""
    if isinstance(e, httpx.HTTPStatusError):
        return f"HTTP {e.response.status_code}"
    known = isinstance(e, Refused | Absent) or not isinstance(e, httpx.HTTPError)
    return str(e) if known else type(e).__name__


def _client() -> httpx.Client:
    return httpx.Client(
        headers={"User-Agent": secret("SEC_USER_AGENT"), "Accept-Encoding": "gzip, deflate"},
        timeout=httpx.Timeout(LONGEST, connect=5.0),
    )


class Sec:
    """The way to sec.gov, one for the whole program: the SEC counts requests by address, not by feed. At most ``rps``
    a second, second requests included. After a refusal nothing is asked for a while."""

    def __init__(self, make: Callable[[], httpx.Client] = _client, rps: float = MAX_RPS):
        self._make, self._http = make, make()
        self._lock, self._next, self._wait = threading.Lock(), 0.0, 1.0 / rps
        self._shut = 0.0  # nothing is asked before this moment
        self._pause = REFUSED[0]  # after the next refusal
        self.refused = ""  # why nothing is asked, until something is answered again
        self.pulse = Pulse(self)

    def get(self, url: str, read: Callable[[Answer], object] = lambda a: a, longest: float | None = None):
        """What ``read`` makes of the answer. If it raises, that counts as a failure, and the second request goes out."""
        http, longest = self._http, longest or LONGEST

        def ask():
            self._turn()
            return read(self._ask(http, url, longest))

        try:
            return first(ask, longest=longest)
        except httpx.ReadTimeout:  # its connections may be dead, as after a change of network
            with self._lock:
                if self._http is http:
                    self._http = self._make()
            raise

    def _turn(self) -> None:
        with self._lock:
            at = max(time.monotonic(), self._next)
            if time.monotonic() >= self._shut:
                self._next = at + self._wait
        time.sleep(max(0.0, at - time.monotonic()))
        if time.monotonic() < self._shut:  # perhaps since a moment ago
            raise Refused(self.refused)

    def _ask(self, http: httpx.Client, url: str, longest: float) -> Answer:
        asked, began, body = now(), time.monotonic(), bytearray()
        with http.stream("GET", url) as r:
            for piece in r.iter_bytes():
                body += piece
                if time.monotonic() - began > longest:  # nobody waits for it any more
                    raise httpx.ReadTimeout("too slow")
        code = r.status_code
        if code == 404 or code == 403 and b"<Code>AccessDenied" in body:  # what the archive says of a missing file
            raise Absent("not there")
        if code in (403, 429):
            self._turned_away(code, r.headers.get("retry-after", ""), began)
            raise Refused(self.refused)
        if code >= 400:
            raise httpx.HTTPStatusError(f"HTTP {code}", request=r.request, response=r)
        with self._lock:
            if began >= self._shut:
                self._pause, self.refused = REFUSED[0], ""
        return Answer(bytes(body), asked, r.headers.get("last-modified"))

    def _turned_away(self, code: int, retry: str, began: float) -> None:
        with self._lock:
            again = began >= self._shut  # not one of several that were under way together
            pause = _seconds(retry) or (self._pause if again else 0.0)
            if again:
                self._pause = min(2 * self._pause, REFUSED[1])
            at = time.monotonic()
            self._shut = max(self._shut, at + pause)
            until = now() + timedelta(seconds=self._shut - at)
            self.refused = f"the SEC refuses our requests (HTTP {code}): silent until {until.astimezone(NY):%H:%M:%S}"
        log.warning(self.refused)


def _seconds(retry: str) -> float:
    """A ``Retry-After``, which is a number of seconds or a date; 0 if there is none."""
    if retry.strip().isdigit():
        return max(float(retry), 1.0)
    try:
        return max((parsedate_to_datetime(retry) - now()).total_seconds(), 1.0)
    except (TypeError, ValueError):
        return 0.0


_shared: list[Sec] = []
_sharing = threading.Lock()


def shared() -> Sec:
    """The ``Sec`` of this program. ``VEYRA_SEC_RPS``: a lower limit for a program that runs beside another one."""
    with _sharing:
        if not _shared:
            _shared.append(Sec(rps=float(os.environ.get("VEYRA_SEC_RPS") or MAX_RPS)))
        return _shared[0]


# --------------------------------------------------------------------------- lists and indexes


@dataclass(frozen=True)
class Listed:
    """One line of the list of latest filings."""

    accn: str
    cik: str
    form: str
    accepted: datetime


def made(atom: str) -> datetime | None:
    """When a list page was made. An empty one writes hours, minutes and seconds below ten with a single digit."""
    m = re.search(r"<updated>(.*?)</updated>", atom.partition("<entry>")[0])
    return datetime.fromisoformat(re.sub(r"([T:])(\d)(?!\d)", r"\g<1>0\2", m[1])).astimezone(UTC) if m else None


def read_list(atom: str) -> list[Listed]:
    out = []
    for e in re.findall(r"<entry>.*?</entry>", atom, re.S):
        accn = re.search(r"accession-number=([\d-]+)", e)
        cik = re.search(r"/data/(\d+)/", e)
        when = re.search(r"<updated>(.*?)</updated>", e)
        form = re.search(r'term="(.*?)"', e)
        if not (accn and cik and when and form):
            raise ValueError("list of latest filings: unknown layout")
        at = datetime.fromisoformat(when[1]).astimezone(UTC)
        out.append(Listed(accn[1], cik[1], form[1], at))
    return out


def page(sec: Sec, url: str, start: int, read: Callable[[str], list] = read_list) -> tuple[datetime, list]:
    """The lines of a list of latest filings from ``start`` on, and the time until which they are complete: when the page
    was made or asked for, whichever came first. An old page is refused. An empty one ends the list, and since one that is
    empty by mistake would hide what comes after it, it must be empty three times."""

    def good(a: Answer) -> tuple[datetime, list]:
        at, lines = made(a.text), read(a.text)
        if not at or abs(a.asked - at) > OLD:
            raise ValueError("list of latest filings is old")
        return min(at, a.asked), lines

    for i in range(3):
        if i:
            time.sleep(0.5)
        at, lines = sec.get(url.format(start=start), good)
        if lines:
            return at, lines
    if not start:
        raise ValueError("list of latest filings is empty")
    return at, []


def daily_index(sec: Sec, day: date, forms: Container[str]) -> list[Listed]:
    """The filings of some forms in the index of a finished day, without their times. ``Absent`` if there is none."""

    def read(a: Answer) -> list[Listed]:
        if "Form Type" not in a.text:
            raise ValueError("daily index: unknown layout")
        lines = re.findall(r"^(\S+) .*edgar/data/(\d+)/([\d-]+)\.txt", a.text, re.M)
        return [Listed(accn, cik, form, datetime.max) for form, cik, accn in lines if form in forms]

    url = f"{SEC}/Archives/edgar/daily-index/{day.year}/QTR{(day.month + 2) // 3}/form.{day:%Y%m%d}.idx"
    return sec.get(url, read, INDEX_LONGEST)


def due(day: date) -> datetime:
    """When the index of a day should be there; it appears about 22:08."""
    return datetime.combine(day, clock(22, 15), tzinfo=NY)


# Closed by order of the President, on days when the exchange is open: announced a week or two before on
# sec.gov/submit-filings/edgar-news-announcements. To be looked at every December.
CLOSED = {date(2024, 12, 24), date(2025, 12, 24), date(2025, 12, 26), date(2026, 12, 24)}


def shut(day: date, sessions: Collection[date] = ()) -> bool:
    """Whether EDGAR is known to be closed: at weekends, on federal holidays, two of which are sessions, and ``CLOSED``."""
    columbus = day.month == 10 and day.weekday() == 0 and 8 <= day.day <= 14
    veterans = day.month == 11 and (day.day == 11 or (day.day, day.weekday()) in ((10, 4), (12, 0)))
    return day.weekday() > 4 or day in CLOSED or columbus or veterans or bool(sessions) and day not in sessions


def no_index(day: date, sessions: Collection[date]) -> bool:
    """What it means that a finished day has no index: True if EDGAR was closed, False if it is late. After ``NO_INDEX`` it was
    closed on a day that ``CLOSED`` does not know."""
    if shut(day, sessions):
        return True
    if now() - due(day) < NO_INDEX:
        return False
    log.warning("no daily index for %s: EDGAR was closed, it seems", day)
    return True


def weekdays(lo: datetime, hi: datetime) -> set[date]:
    a, b = lo.astimezone(NY).date(), hi.astimezone(NY).date()
    days = (a + timedelta(days=i) for i in range((b - a).days + 1))
    return {d for d in days if d.weekday() < 5}


def near_open(at: datetime) -> bool:
    """The minutes in which the opening trades are decided."""
    return clock(9, 20) <= at.astimezone(NY).time() < clock(9, 28)


class Pulse:
    """The list of filings of every form, read once a minute. The page of a list is made when it is asked for, so it looks
    new also when nothing gets into the list any more. Two signs of that: no filing of any form for ``STILL``, or a
    filing here that the list of its own form does not show."""

    def __init__(self, sec: Sec):
        self._sec, self._lock = sec, threading.Lock()
        self._asked: datetime | None = None
        self._got: tuple[datetime | None, list[Listed]] = None, []

    def look(self) -> None:
        """Have it read if it is time, by a thread of its own."""
        with self._lock:
            if self._asked and now() - self._asked < PULSE_EVERY:
                return
            if not self._asked or now() - self._asked > BLIND:  # we were not looking: judge from now on
                self._got = now(), []
            self._asked = now()
        aside(self.ask)

    def ask(self) -> None:
        try:
            self._got = page(self._sec, ALL, 0)
        except (httpx.HTTPError, ValueError) as e:
            log.info("list of all forms not read: %s", why(e))

    def trouble(self, forms: Container[str], known: Container[str], read: datetime | None,
                sessions: Collection[date] = ()) -> tuple[str, datetime] | None:  # fmt: skip
        """Why the list of ``forms`` is not to be trusted, and since when. ``known``: what it has shown until ``read``."""
        wall = now().astimezone(NY)
        seen, lines = self._got
        if not seen or not clock(8) <= wall.time() < clock(17) or shut(wall.date(), sessions):
            return None
        if now() - seen > BLIND:
            return f"EDGAR's list of all forms was last read at {seen.astimezone(NY):%H:%M}", seen
        newest = max((x.accepted for x in lines), default=seen)
        if seen - newest > STILL:
            return f"EDGAR stands still: no filing of any form since {newest.astimezone(NY):%H:%M}", newest
        until = min(seen, read or seen) - LAG
        lost = [x for x in lines if x.form in forms and x.accn not in known and seen - OVERLAP < x.accepted < until]
        if lost:
            x = min(lost, key=lambda x: x.accepted)
            return f"EDGAR's list of Forms {x.form} lacks {x.accn} of {x.accepted.astimezone(NY):%H:%M}", x.accepted
        return None


# --------------------------------------------------------------------------- the feed


@dataclass(frozen=True)
class Health:
    last_poll: datetime | None  # the last time the list was read completely
    newest: datetime | None  # newest acceptance time in it
    pending: int  # listed, not downloaded yet
    unreadable: int  # downloaded since ``since``, but could not be judged
    missed: int  # in a daily index, but never seen in the list; downloaded from there
    gaps: tuple[date, ...]  # days that neither source covers
    doubt: tuple[str, datetime] | None = None  # why the list is not to be trusted though it is read, and since when
    failing: str = ""  # why the list could not be read the last time
    refused: str = ""  # by the SEC

    def problem(self, at: datetime | None = None, max_age: float = 180.0) -> str | None:
        """Why this feed should not be traded on, or None."""
        if self.last_poll is None:
            return "EDGAR has not been read yet"
        age = ((at or now()) - self.last_poll).total_seconds()
        if age > max_age:
            return f"EDGAR was last read {age:.0f} s ago"
        return self.trouble()

    def trouble(self) -> str | None:
        """The same apart from its age."""
        if self.gaps:
            return "Form 4 filings may be missing for " + ", ".join(map(str, self.gaps))
        return self.doubt and self.doubt[0]


class Form4Feed:
    """Call ``poll`` every few seconds, from one thread at a time. The first poll catches up."""

    def __init__(
        self,
        since: datetime,
        folder: Path = LIVE / "edgar",
        sec: Sec | None = None,
        workers: int = 4,
        sessions: Collection[date] = (),
    ):
        """``since``: the acceptance time from which filings count, usually the previous
        session's 16:00. ``sessions``: of the exchange, to tell a holiday from a missing index."""
        if since.tzinfo is None:
            raise ValueError("since needs a time zone")
        self.since, self.folder, self._sessions = since.astimezone(UTC), folder, sessions
        # listed from the start of that day, so that the whole day can be compared with its index
        day = since.astimezone(NY)
        self._start = day.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(UTC)
        self._floor = self._start  # the next listing goes back to here
        self._uncovered: set[date] = set()  # days neither the list nor an index covers
        self._hole: datetime | None = None  # while there are any: how far back the list must be read to cover them
        self._hole_at = self.since  # when that was tried
        self._checked: set[date] = set()  # days compared with their index
        self._again: dict[date, datetime] = {}  # when to try an index again
        self._last: datetime | None = None
        self._failing = ""
        self._newest: datetime | None = None
        self._first = True
        self._sec = sec or shared()
        self._pool, self._workers = ThreadPoolExecutor(workers), workers
        self.moved = time.monotonic()  # when the last request was over: how a feed that hangs is told from a busy one
        self._dropped = False
        folder.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(folder / "index.sqlite", check_same_thread=False)
        # Times are UTC in ISO format. published: when the file appeared on sec.gov; listed and got:
        # when we first saw it in the list, and had it. source: "list"; "index" where the list
        # should have had it; "index only" for a day that the list no longer reached.
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS filings (accn TEXT PRIMARY KEY, cik TEXT, source TEXT,"
            " accepted TEXT, published TEXT, listed TEXT, got TEXT, status TEXT, reason TEXT,"
            " tries INTEGER DEFAULT 0, buy TEXT)"
        )
        # every accession number listed, with those accepted before ``since``, which are not stored
        self._known = {a for (a,) in self._db.execute("SELECT accn FROM filings")}

    def close(self) -> None:
        self._pool.shutdown()
        self._db.close()

    def drop(self) -> None:
        """Another feed has taken over: should this one wake up again, it must not write any more."""
        self._dropped = True

    def _own(self) -> None:
        if self._dropped:
            raise RuntimeError("this feed was replaced")

    def __enter__(self) -> Form4Feed:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def poll(self, budget: float = 40.0) -> list[InsiderBuy]:
        """Purchases accepted since ``since`` that no earlier call returned, whatever their size.
        The first call also returns those stored by an earlier run. Downloads stop after ``budget``
        seconds and go on at the next call. Trouble with the network is logged and shows in
        ``health``; it does not raise."""
        end = time.monotonic() + budget
        out = self.events() if self._first else []
        self._first = False
        self._sec.pulse.look()
        try:
            self._list()
            self._failing = ""
        except (httpx.HTTPError, ValueError) as e:
            self._failing = why(e)
            log.warning("EDGAR list not read: %s", self._failing)
        out += self._download(end)
        if self._last and self._compare():  # before the first list everything would look missed
            out += self._download(end)
        self._give_up()
        return out

    def events(self) -> list[InsiderBuy]:
        """All stored purchases accepted since ``since``."""
        rows = self._db.execute(
            "SELECT buy FROM filings WHERE status = 'buy' AND accepted >= ? ORDER BY accepted",
            (self.since.isoformat(),),
        )
        return [_load(b) for (b,) in rows]

    def loose_ends(self) -> list[str]:
        """Filings since ``since`` that we could not judge: accession number and why."""
        return [f"{a} ({s}: {r or 'not downloaded yet'})" for a, s, r in self._db.execute(
            "SELECT accn, status, reason FROM filings WHERE (status = 'pending' AND tries > 1 OR status IN (?, 'lost'))"
            " AND COALESCE(accepted, listed) >= ? ORDER BY listed", (UNREADABLE, self.since.isoformat()))]  # fmt: skip

    def _give_up(self) -> None:
        """A filing that a day of attempts did not bring will not come: it must not block trading for ever."""
        self._own()
        self._db.execute("UPDATE filings SET status = 'lost' WHERE status = 'pending' AND tries >= ? AND listed < ?",
                         (GIVE_UP, (now() - timedelta(days=1)).isoformat()))  # fmt: skip
        self._db.commit()

    def health(self) -> Health:
        since = self.since.isoformat()
        n = dict(self._db.execute(
            "SELECT status, COUNT(*) FROM filings WHERE COALESCE(accepted, '9') >= ? GROUP BY status",
            (since,),
        ))  # fmt: skip
        (missed,) = self._db.execute(
            "SELECT COUNT(*) FROM filings WHERE source = 'index' AND COALESCE(accepted, '9') >= ?",
            (since,),
        ).fetchone()
        return Health(self._last, self._newest, n.get("pending", 0), n.get("unreadable", 0), missed,
                      tuple(sorted(self._uncovered)), self._sec.pulse.trouble(("4",), self._known, self._last, self._sessions),
                      self._failing, self._sec.refused)  # fmt: skip

    # ---- requests

    def _get(self, f: Callable, *args):
        try:
            return f(self._sec, *args)
        finally:
            self.moved = time.monotonic()

    def _page(self, start: int) -> tuple[datetime, list[Listed]]:
        return self._get(page, LIST, start)

    # ---- what is there

    def _list(self) -> None:
        """Read the list of latest filings back to ``_floor`` and note what is new; while there is a gap, back to its
        start every minute. After the first page several are asked for at once: some take seconds."""
        deep = self._hole and now() - self._hole_at >= HOLE_EVERY
        floor = self._hole if deep else self._floor
        if deep:
            self._hole_at = now()
        found: dict[str, Listed] = {}
        before: list[Listed] = []
        start, back, more, ends, complete = 0, 0, True, None, None
        while more:
            starts = range(start, start + (self._workers if before else 1) * STEP, STEP)
            for at, (until, lines) in zip(starts, self._pool.map(self._page, starts), strict=True):
                complete = complete or until  # the first page has the newest
                if not lines:
                    ends, more = before[-1].accepted, False
                    break
                if before and not {(x.accn, x.cik) for x in lines} & {
                    (x.accn, x.cik) for x in before
                }:
                    back += 1  # a server that is behind the one before, or a burst of filings
                    if back > 5:
                        raise ValueError("pages of the list do not join")
                    start = at - STEP // 2
                    break
                for x in lines:
                    found.setdefault(x.accn, x)
                before, start = lines, at + STEP
                if lines[-1].accepted < floor:
                    more = False
                    break
        self._own()
        for x in found.values():
            if x.form == "4" and x.accn not in self._known and x.accepted >= self.since:
                self._note(x.accn, x.cik, "list", x.accepted)
        self._db.commit()
        self._known |= found.keys()
        self._cover(floor, ends)
        newest = next(iter(found.values())).accepted
        self._newest = max(self._newest or newest, newest)
        self._floor = max(self._start, self._newest - OVERLAP)
        self._last = complete

    def _cover(self, floor: datetime, ends: datetime | None) -> None:
        """The list was read back to ``floor``, or it ended before that, at ``ends``."""
        hole = min(self._hole or floor, floor)
        if ends:
            self._uncovered |= weekdays(hole, ends - MORNING) - self._checked
            log.warning("EDGAR list ends at %s", ends.astimezone(NY))
        elif floor <= hole:
            self._uncovered.clear()
        self._hole = hole if self._uncovered else None

    def _compare(self) -> bool:
        """Compare each finished day with its daily index, and take from there what the list
        did not show. True if there was something."""
        at, some = now(), False
        if near_open(at) and not self._uncovered:
            return False  # it can wait, the opening trades cannot
        for day in sorted(weekdays(self._start, at) - self._checked):
            if at < due(day) or at < self._again.get(day, at):
                continue
            self._again[day] = at + INDEX_EVERY
            try:
                index = {x.accn: x.cik for x in self._get(daily_index, day, ("4",))}
            except Absent:
                if no_index(day, self._sessions):
                    self._checked.add(day)
                    self._uncovered.discard(day)
                continue
            except (httpx.HTTPError, ValueError) as e:
                log.warning("daily index of %s not read: %s", day, why(e))
                self._again[day] = at + HOLE_EVERY
                continue
            self._own()
            new = index.keys() - self._known
            source = "index only" if day in self._uncovered else "index"
            for a in new:
                self._note(a, index[a], source, None)
            self._db.commit()
            self._known |= new
            self._uncovered.discard(day)
            self._checked.add(day)
            some = some or bool(new)
            log.info("daily index %s: %d Forms 4, %d not in the list", day, len(index), len(new))
        self._hole = self._hole if self._uncovered else None
        return some

    def _note(self, accn: str, cik: str, source: str, accepted: datetime | None) -> None:
        self._db.execute(
            "INSERT OR IGNORE INTO filings (accn, cik, source, accepted, listed, status)"
            " VALUES (?, ?, ?, ?, ?, 'pending')",
            (accn, cik, source, accepted and accepted.isoformat(), now().isoformat()),
        )

    # ---- the filings themselves

    def _grab(self, accn: str, cik: str) -> tuple[bytes, str | None, datetime] | str:
        """The submission, when it was published and when we had it; or what went wrong."""
        try:
            r = self._get(Sec.get, f"{SEC}/Archives/edgar/data/{cik}/{accn}.txt")
        except httpx.HTTPError as e:
            return why(e)
        if b"</SEC-DOCUMENT>" not in r.body[-200:]:
            return "cut short"
        return r.body, r.published and parsedate_to_datetime(r.published).isoformat(), now()

    def _download(self, end: float) -> list[InsiderBuy]:
        """Pending filings, the newest first, those that failed before last."""
        todo = self._db.execute(
            "SELECT accn, cik FROM filings WHERE status = 'pending'"
            " AND COALESCE(accepted, '9') >= ? ORDER BY tries, accepted DESC",
            (self.since.isoformat(),),
        ).fetchall()
        out = []
        for i in range(0, len(todo), 2 * self._workers):
            if time.monotonic() > end:
                break
            part = todo[i : i + 2 * self._workers]
            failed = 0
            answers = list(self._pool.map(lambda x: self._grab(*x), part))  # all of them before the database is locked
            self._own()
            for (accn, _), got in zip(part, answers, strict=True):
                if isinstance(got, str):
                    failed += 1
                    log.warning("Form 4 %s not downloaded: %s", accn, got)
                    self._db.execute(
                        "UPDATE filings SET tries = tries + 1, reason = ? WHERE accn = ?",
                        (got, accn),
                    )
                    continue
                buy = self._store(accn, *got)
                if buy and buy.accepted >= self.since:
                    out.append(buy)
            self._db.commit()
            if failed == len(part):  # blocked or offline
                break
        return sorted(out, key=lambda b: (b.accepted, b.accn))

    def _store(
        self, accn: str, doc: bytes, published: str | None, got: datetime
    ) -> InsiderBuy | None:
        buy, reason = parse(doc, accn)
        buy = buy and replace(buy, seen=got)
        accepted = header_time(doc)
        if reason.startswith(UNREADABLE):
            log.warning("Form 4 %s: %s", accn, reason)
        day = f"{accepted.astimezone(NY):%Y-%m-%d}" if accepted else "unknown"
        raw = self.folder / "raw" / day / f"{accn}.txt.gz"
        try:  # for looking things up later, not for trading
            raw.parent.mkdir(parents=True, exist_ok=True)
            raw.write_bytes(gzip.compress(doc))
        except OSError as e:
            log.error("filing %s not kept: %s", accn, e)
        self._db.execute(
            "UPDATE filings SET accepted = COALESCE(?, accepted), published = ?, got = ?, status = ?,"
            " reason = ?, buy = ? WHERE accn = ?",
            (
                accepted and accepted.isoformat(),
                published,
                got.isoformat(),
                "buy" if buy else UNREADABLE if reason.startswith(UNREADABLE) else "none",
                reason,
                json.dumps(asdict(buy), default=lambda d: d.isoformat()) if buy else None,
                accn,
            ),
        )
        return buy


def _load(text: str) -> InsiderBuy:
    x = json.loads(text)
    for k in ("accepted", "seen"):
        x[k] = x[k] and datetime.fromisoformat(x[k])
    x["trans_date"] = x["trans_date"] and date.fromisoformat(x["trans_date"])
    return InsiderBuy(**x)


def main(argv: list[str] | None = None) -> None:
    """Catch up once and print what was found."""
    ap = argparse.ArgumentParser(description=main.__doc__)
    ap.add_argument("--since", required=True, help='New York time, "2026-12-22 16:00"')
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    t0 = time.monotonic()
    with Form4Feed(datetime.fromisoformat(args.since).replace(tzinfo=NY)) as feed:
        buys = feed.poll(budget=math.inf)
        for _ in range(3):
            if not feed.health().pending:
                break
            time.sleep(5)
            buys += feed.poll(budget=math.inf)
        for b in buys:
            print(f"{b.accepted.astimezone(NY):%m-%d %H:%M:%S}  {b.accn}  issuer {b.issuer_cik}"
                  f"  {b.role:8}  ${b.value:>14,.0f}")  # fmt: skip
        rows = feed._db.execute(
            "SELECT reason, COUNT(*) FROM filings WHERE COALESCE(accepted, '9') >= ?"
            " GROUP BY reason ORDER BY 2 DESC", (feed.since.isoformat(),)).fetchall()  # fmt: skip
        print(", ".join(f"{r or 'pending'}: {n}" for r, n in rows))
        big = sum(b.value >= 50_000 for b in buys)
        print(f"{len(buys)} purchases, {big} of at least $50,000; {time.monotonic() - t0:.0f} s")
        print(feed.health(), "problem:", feed.health().problem())


if __name__ == "__main__":
    main()
