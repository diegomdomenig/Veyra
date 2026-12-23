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
the list no longer reaches; a day that neither covers is a *gap* in ``Health``.

**One request per filing.** The full submission (``<accession number>.txt``) holds the acceptance
time and the XML. It is stored under ``raw/<day>/``, and what became of each filing in
``index.sqlite``, so nothing is downloaded twice, also after a restart. What cannot be downloaded stays
pending and is tried again at the next poll.

    python -m veyra_live.edgar --since "2026-12-22 16:00"
"""

from __future__ import annotations

import argparse
import gzip
import json
import logging
import math
import re
import sqlite3
import threading
import time
import xml.etree.ElementTree as ET
from collections.abc import Collection
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, replace
from datetime import UTC, date, datetime, timedelta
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
STEP = 90  # lines between the starts of two pages of 100
OVERLAP = timedelta(minutes=20)  # listed again at every poll, for filings that appear late
GIVE_UP = 10  # attempts to download a filing
INDEX_EVERY = timedelta(minutes=20)  # between attempts at a daily index that is not there yet
MAX_RPS = 5.0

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


# --------------------------------------------------------------------------- the feed


@dataclass(frozen=True)
class Listed:
    """One line of the list of latest filings."""

    accn: str
    cik: str
    form: str
    accepted: datetime


def read_list(atom: str) -> tuple[datetime | None, list[Listed]]:
    """When the page was made, and its lines."""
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
        out.append(Listed(accn[1], cik[1], form[1], at))
    return (datetime.fromisoformat(made[1]).astimezone(UTC) if made else None), out


def read_index(text: str) -> dict[str, str]:
    """Accession number -> CIK of the original Forms 4 in a daily index (``form.YYYYMMDD.idx``)."""
    if "Form Type" not in text:
        raise ValueError("daily index: unknown layout")
    return {a: c for c, a in re.findall(r"^4 .*edgar/data/(\d+)/([\d-]+)\.txt", text, re.M)}


@dataclass(frozen=True)
class Health:
    last_poll: datetime | None  # the last time the list was read completely
    newest: datetime | None  # newest acceptance time in it
    pending: int  # listed, not downloaded yet
    unreadable: int  # downloaded since ``since``, but could not be judged
    missed: int  # in a daily index, but never seen in the list; downloaded from there
    gaps: tuple[date, ...]  # days that neither source covers

    def problem(self, at: datetime | None = None, max_age: float = 180.0) -> str | None:
        """Why this feed should not be traded on, or None."""
        if self.last_poll is None:
            return "EDGAR has not been read yet"
        age = ((at or now()) - self.last_poll).total_seconds()
        if age > max_age:
            return f"EDGAR was last read {age:.0f} s ago"
        if self.gaps:
            return "Form 4 filings may be missing for " + ", ".join(map(str, self.gaps))
        return None


class Form4Feed:
    """Call ``poll`` about once a minute, from one thread at a time. The first poll catches up."""

    def __init__(
        self,
        since: datetime,
        folder: Path = LIVE / "edgar",
        client: httpx.Client | None = None,
        rps: float = MAX_RPS,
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
        self._checked: set[date] = set()  # days compared with their index
        self._tried: dict[date, datetime] = {}  # last attempt at an index
        self._last: datetime | None = None
        self._newest: datetime | None = None
        self._first = True
        self._http = client or httpx.Client(
            headers={"User-Agent": secret("SEC_USER_AGENT"), "Accept-Encoding": "gzip, deflate"},
            timeout=httpx.Timeout(10.0, connect=5.0),
        )
        self._pool, self._workers = ThreadPoolExecutor(workers), workers
        self._lock, self._next, self._wait = threading.Lock(), 0.0, 1.0 / rps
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
        self._http.close()
        self._db.close()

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
        try:
            self._list()
        except (httpx.HTTPError, ValueError) as e:
            log.warning("EDGAR list not read: %s", _why(e))
        if self._last:  # before the first list everything would look missed
            self._compare()
        self._give_up()
        return out + self._download(end)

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
                      tuple(sorted(self._uncovered)))  # fmt: skip

    # ---- requests

    def _fetch(self, url: str) -> httpx.Response:
        with self._lock:
            at = max(time.monotonic(), self._next)
            self._next = at + self._wait
        time.sleep(max(0.0, at - time.monotonic()))
        r = self._http.get(url)
        r.raise_for_status()
        return r

    def _page(self, start: int) -> tuple[datetime | None, list[Listed]]:
        url = LIST.format(start=start)
        try:
            return read_list(self._fetch(url).text)
        except httpx.HTTPError:  # once more: a long listing should not fail on one hiccup
            time.sleep(1.0)
            return read_list(self._fetch(url).text)

    # ---- what is there

    def _list(self) -> None:
        """Read the list of latest filings back to ``_floor`` and note what is new. After the
        first page several are asked for at once: some take seconds."""
        found: dict[str, Listed] = {}
        before: list[Listed] = []
        start, back, more = 0, 0, True
        while more:
            starts = range(start, start + (self._workers if before else 1) * STEP, STEP)
            for at, (made, page) in zip(starts, self._pool.map(self._page, starts), strict=True):
                if not before and (
                    not page or not made or abs(now() - made) > timedelta(minutes=5)
                ):
                    raise ValueError("list of latest filings is empty or old")
                if not page:
                    self._uncovered |= _weekdays(self._floor, before[-1].accepted) - self._checked
                    log.warning("EDGAR list ends at %s", before[-1].accepted.astimezone(NY))
                    more = False
                    break
                if before and not {(x.accn, x.cik) for x in page} & {
                    (x.accn, x.cik) for x in before
                }:
                    back += 1  # a server that is behind the one before, or a burst of filings
                    if back > 5:
                        raise ValueError("pages of the list do not join")
                    start = at - STEP // 2
                    break
                for x in page:
                    found.setdefault(x.accn, x)
                before, start = page, at + STEP
                if page[-1].accepted < self._floor:
                    more = False
                    break
        for x in found.values():
            if x.form == "4" and x.accn not in self._known and x.accepted >= self.since:
                self._note(x.accn, x.cik, "list", x.accepted)
        self._db.commit()
        self._known |= found.keys()
        newest = next(iter(found.values())).accepted
        self._newest = max(self._newest or newest, newest)
        self._floor = max(self._start, self._newest - OVERLAP)
        self._last = now()

    def _compare(self) -> None:
        """Compare each finished day with its daily index, and take from there what the list
        did not show."""
        at = now()
        done = at - timedelta(hours=22, minutes=15)  # an index appears about 22:08 New York time
        for day in sorted(_weekdays(self._start, done) - self._checked):
            if at - self._tried.get(day, self._start) < INDEX_EVERY:
                continue
            self._tried[day] = at
            url = f"{SEC}/Archives/edgar/daily-index/{day.year}/QTR{(day.month + 2) // 3}/form.{day:%Y%m%d}.idx"
            try:
                index = read_index(self._fetch(url).text)
            except (httpx.HTTPError, ValueError) as e:  # a holiday, or late
                log.info("no daily index for %s: %s", day, _why(e))
                if isinstance(e, httpx.HTTPStatusError) and self._sessions and day not in self._sessions:
                    self._uncovered.discard(day)  # nobody files on a holiday
                continue
            new = index.keys() - self._known
            source = "index only" if day in self._uncovered else "index"
            for a in new:
                self._note(a, index[a], source, None)
            self._db.commit()
            self._known |= new
            self._uncovered.discard(day)
            self._checked.add(day)
            log.info("daily index %s: %d Forms 4, %d not in the list", day, len(index), len(new))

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
            r = self._fetch(f"{SEC}/Archives/edgar/data/{cik}/{accn}.txt")
        except httpx.HTTPError as e:
            return _why(e)
        if b"</SEC-DOCUMENT>" not in r.content[-200:]:
            return "cut short"
        when = r.headers.get("last-modified")
        return r.content, when and parsedate_to_datetime(when).isoformat(), now()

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
            for (accn, _), got in zip(
                part, self._pool.map(lambda x: self._grab(*x), part), strict=True
            ):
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


def _why(e: Exception) -> str:
    """Short, without the request: its headers hold the contact address."""
    if isinstance(e, httpx.HTTPStatusError):
        return f"HTTP {e.response.status_code}"
    return type(e).__name__ if isinstance(e, httpx.HTTPError) else str(e)


def _load(text: str) -> InsiderBuy:
    x = json.loads(text)
    for k in ("accepted", "seen"):
        x[k] = x[k] and datetime.fromisoformat(x[k])
    x["trans_date"] = x["trans_date"] and date.fromisoformat(x["trans_date"])
    return InsiderBuy(**x)


def _weekdays(lo: datetime, hi: datetime) -> set[date]:
    a, b = lo.astimezone(NY).date(), hi.astimezone(NY).date()
    days = (a + timedelta(days=i) for i in range((b - a).days + 1))
    return {d for d in days if d.weekday() < 5}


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
