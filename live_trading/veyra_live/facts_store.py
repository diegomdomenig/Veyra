"""The facts of results releases (LW-01, FI-13) and quarterly reports (FI-13), each filing read once.

    f = FilingFacts(ciks)                       # the members' companies, 10 digits
    f.catch_up()                                # once, the evening before: one request a company
    f.note(filings); f.poll()                   # as often as there is time: ``filings`` are ``news.py``'s 8-Ks
    f.releases(), f.reports(), f.unread(since)  # what is known, and who has a filing that is listed but not read yet

8-Ks come from ``news.py``, which lists them anyway; 10-Qs and 10-Ks from EDGAR's list of their form; what was filed before we
started from each company's own page (``data.sec.gov/submissions``), which has times and items. A release costs one request, the
whole submission; a report one, the company's table of figures, which is behind the filing by about a minute, for one in fifty by days: until the report is
in it, it stays unread; one that has none after a day never gets any. All requests go through ``edgar.shared()``. Kept in ``data/live/facts/filings.sqlite``: times, flags and
numbers, no text.
"""

from __future__ import annotations

import json
import logging
import math
import sqlite3
import time
from collections.abc import Callable, Collection, Iterable, Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Protocol

import httpx

from . import edgar
from . import facts_releases as FR
from . import facts_reports as FP
from .edgar import SEC, STEP
from .model import now
from .settings import LIVE

log = logging.getLogger(__name__)

RESULTS = "2.02"  # the 8-K item
RELEASES = timedelta(days=80)  # FI-13 looks back 75 days for the release, LW-01 60 days for a call
REPORTS = timedelta(days=130)  # there are ``FP.BEFORE`` reports of the members in any such time
ENOUGH = FP.BEFORE + 50  # older reports with figures: no more of them are read
DAY = timedelta(days=1)
TRIES = 20  # then a filing older than ``DAY`` counts as lost. Not sooner: seven minutes without the SEC are 20 tries
LOST = "tries >= ? AND at < ?"
COMPANY = "https://data.sec.gov/submissions/CIK{cik}.json"
TABLE = """CREATE TABLE IF NOT EXISTS filings (accn TEXT PRIMARY KEY, cik TEXT, form TEXT, at TEXT, tries INTEGER DEFAULT 0,
           facts TEXT)"""


class Replaced(RuntimeError):
    """This feed was replaced by another, and must not go on."""


class Filed(Protocol):
    """A line of one of EDGAR's lists, or a ``news.Filing``."""

    accn: str
    cik: str
    form: str
    at: datetime
    items: tuple[str, ...]


def read_company(cik: str, page: dict) -> list[tuple[str, str, str, datetime]]:
    """(number, CIK, form, accepted) of the releases and reports on a company's page."""
    r = page["filings"]["recent"]
    rows = zip(r["accessionNumber"], r["form"], r["acceptanceDateTime"], r["items"], strict=True)
    return [(a, cik, f, datetime.fromisoformat(t).astimezone(UTC)) for a, f, t, items in rows
            if f in FP.FORMS or f == "8-K" and RESULTS in items.split(",")]  # fmt: skip


def new_reports(sec: edgar.Sec, since: datetime) -> list[tuple[str, str, str, datetime]]:
    """The 10-Qs and 10-Ks accepted since then, from EDGAR's lists. A joint filing is listed once for each of its companies."""
    out = {}
    for form in FP.FORMS:
        url, start = edgar.ALL.replace("type=", f"type={form}"), 0
        while True:
            _, lines = edgar.page(sec, url, start)
            out |= {(x.accn, x.cik): (x.accn, x.cik.zfill(10), x.form, x.accepted) for x in lines
                    if x.form in FP.FORMS and x.accepted >= since}  # fmt: skip
            if not lines or lines[-1].accepted < since:
                break
            start += STEP
    return list(out.values())


class FilingFacts:
    def __init__(self, ciks: Collection[str], sec: edgar.Sec | None = None, folder: Path = LIVE / "facts",
                 at_once: int = 1) -> None:  # fmt: skip
        folder.mkdir(parents=True, exist_ok=True)
        self._ciks, self._sec = set(ciks), sec or edgar.shared()
        self.at_once = at_once  # requests under way
        self._db = sqlite3.connect(folder / "filings.sqlite", check_same_thread=False)
        self._db.execute(TABLE)
        self._db.execute("CREATE TABLE IF NOT EXISTS companies (cik TEXT PRIMARY KEY, read TEXT)")

    def close(self) -> None:
        self._db.close()

    # ---- what is there

    def catch_up(self, again: timedelta = timedelta(days=3650)) -> list[str]:
        """Read the page of every company that was not read within ``again``, and note its filings. The companies that did
        not answer are returned: until they do, what they filed before is not known."""
        done = {c for c, at in self._db.execute("SELECT cik, read FROM companies") if now() - datetime.fromisoformat(at) < again}
        failed = []

        def ask(cik: str) -> list | Exception:
            try:
                page = self._sec.get(COMPANY.format(cik=cik), lambda a: json.loads(a.text), edgar.INDEX_LONGEST)
                return read_company(cik, page)
            except edgar.Absent:  # no filer
                return []
            except (httpx.HTTPError, ValueError, KeyError) as e:
                return e

        for cik, x in self._several(ask, sorted(self._ciks - done), math.inf):
            if isinstance(x, Exception):
                log.warning("page of company %s: %s", cik, edgar.why(x))
                failed.append(cik)
                continue
            self._add(x)
            self._db.execute("INSERT OR REPLACE INTO companies VALUES (?, ?)", (cik, now().isoformat()))
            self._db.commit()
        return failed

    def _several(self, ask: Callable, items: Sequence, end: float) -> Iterator[tuple]:
        """(item, answer) of each, ``self.at_once`` at a time, until ``end``. The database stays with this thread."""
        with ThreadPoolExecutor(self.at_once) as pool:
            for i in range(0, len(items), self.at_once):
                if time.monotonic() > end:
                    return
                some = items[i : i + self.at_once]
                yield from zip(some, pool.map(ask, some), strict=True)

    def note(self, filings: Iterable[Filed]) -> None:
        """8-Ks of ``news.py``; only those with results matter."""
        self._add([(f.accn, f.cik, f.form, f.at) for f in filings if f.form == "8-K" and RESULTS in f.items])

    def note_reports(self, since: datetime) -> None:
        self._add(new_reports(self._sec, since))

    def _add(self, rows: list[tuple[str, str, str, datetime]]) -> None:
        old = {"8-K": now() - RELEASES}
        x = [(a, c, f, at.isoformat()) for a, c, f, at in rows if c in self._ciks and at >= old.get(f, now() - REPORTS)]
        self._db.executemany("INSERT OR IGNORE INTO filings (accn, cik, form, at) VALUES (?, ?, ?, ?)", x)
        self._db.commit()

    # ---- the filings themselves

    def _todo(self) -> list[tuple[str, str, str, str]]:
        """The newest first. Old reports only until there are enough with figures to compare with."""
        x = self._db.execute(f"SELECT accn, cik, form, at FROM filings WHERE facts IS NULL AND NOT ({LOST}) ORDER BY tries, at DESC",
                             (TRIES, _iso(now() - DAY))).fetchall()  # fmt: skip
        known = sorted((r.at for r in self.reports() if r.c is not None), reverse=True)
        yesterday = now() - DAY
        before = [t for t in known if t < yesterday]
        far = before[ENOUGH - 1] if len(before) >= ENOUGH else datetime.min.replace(tzinfo=UTC)
        return [q for q in x if q[2] == "8-K" or datetime.fromisoformat(q[3]) >= far]

    def poll(self, budget: float = 30.0) -> None:
        """Read what is pending, for so many seconds."""

        def ask(x: tuple[str, str, str, str]) -> FR.Release | FP.Report | Exception:
            try:
                return self._read(*x[:3], datetime.fromisoformat(x[3]))
            except Replaced:
                raise
            except (FP.NotYet, edgar.Absent) as e:
                at = datetime.fromisoformat(x[3])
                return FP.Report(x[0], x[1], x[2], at, None, None) if x[2] in FP.FORMS and at < now() - DAY else e
            except Exception as e:  # noqa: BLE001 - one odd filing must not keep the others from being read
                return e

        for (accn, cik, form, _), x in self._several(ask, self._todo(), time.monotonic() + budget):
            if isinstance(x, Exception):
                self._db.execute("UPDATE filings SET tries = tries + 1 WHERE accn = ?", (accn,))
                soon = isinstance(x, FP.NotYet)
                log.log(logging.INFO if soon else logging.WARNING, "%s %s of %s: %s", form, accn, cik, x if soon else edgar.why(x))
            else:
                self._db.execute("UPDATE filings SET facts = ? WHERE accn = ?",
                                 (json.dumps(asdict(x), default=lambda d: d.isoformat()), accn))  # fmt: skip
            self._db.commit()

    def wanted(self) -> int:
        """How many filings :meth:`poll` still wants to read."""
        return len(self._todo())

    def _read(self, accn: str, cik: str, form: str, at: datetime) -> FR.Release | FP.Report:
        if form in FP.FORMS:
            table = self._sec.get(FP.FIGURES.format(cik=cik), lambda a: json.loads(a.text), edgar.INDEX_LONGEST)
            return FP.read(accn, cik, form, at, table)

        def whole(a: edgar.Answer) -> bytes:
            if b"</SEC-DOCUMENT>" not in a.body[-200:]:
                raise ValueError("cut short")
            return a.body

        url = f"{SEC}/Archives/edgar/data/{int(cik)}/{accn}.txt"
        return FR.read(accn, cik, at, self._sec.get(url, whole, edgar.INDEX_LONGEST))

    # ---- what is known

    def _facts(self, reports: bool) -> list[dict]:
        x = self._db.execute(f"SELECT facts FROM filings WHERE facts IS NOT NULL AND form {'!=' if reports else '='} '8-K'")
        return [json.loads(t) for (t,) in x]

    def releases(self) -> list[FR.Release]:
        return [FR.Release(**x | {"at": datetime.fromisoformat(x["at"]), "start": x["start"] and datetime.fromisoformat(x["start"])})
                for x in self._facts(False)]  # fmt: skip

    def reports(self) -> list[FP.Report]:
        return [FP.Report(**x | {"at": datetime.fromisoformat(x["at"]), "end": x["end"] and date.fromisoformat(x["end"])})
                for x in self._facts(True)]  # fmt: skip

    def unread(self, since: datetime) -> frozenset[tuple[str, bool]]:
        """(CIK, is it a report) of what was filed since then and is still to be read: nothing can be said on these yet."""
        x = self._db.execute(f"SELECT cik, form FROM filings WHERE facts IS NULL AND at >= ? AND NOT ({LOST})",
                             (_iso(since), TRIES, _iso(now() - DAY)))  # fmt: skip
        return frozenset((c, f in FP.FORMS) for c, f in x)


def _iso(at: datetime) -> str:
    return at.astimezone(UTC).isoformat()
