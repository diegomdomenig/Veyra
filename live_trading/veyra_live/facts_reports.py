"""The figures of quarterly reports that FI-13 trades on: how a company's cash came in against its profit, and how that compares
with the reports of the others.

``C`` of a 10-Q or 10-K: operating cash flow less net income of its quarter, less the same a year before, over total assets. The
quarter is what the year to date has gained since the report before. ``_accruals`` in research's ``rules/_filings6b.py`` is
followed exactly. Its place is the share of the 250 reports accepted before it that have a smaller one.

**Source.** The SEC's own table of everything a company has ever tagged, one request a company:
``data.sec.gov/api/xbrl/companyfacts/CIK##########.json``, about a minute behind the filing, now and then by days. It names each figure's filing, so
a report's figures are found by its accession number, and what later filings changed is left out here as well.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timedelta

from .facts_releases import Release
from .model import NewsEvent

FORMS = ("10-Q", "10-K")
FIGURES = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
# the tags of each figure, the best first (``fundamentals.ITEMS``)
TAGS = {
    "cfo": ("NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"),
    "net_income": ("NetIncomeLoss", "ProfitLoss", "NetIncomeLossAvailableToCommonStockholdersBasic"),
    "assets": ("Assets",),
}
FIRST = date(2009, 6, 1)  # tagged figures begin here
BEFORE = 250  # reports that a place is counted among
AFTER = 10.0, 75.0  # days from the results release to the report

Span = tuple[date, date]


class NotYet(RuntimeError):
    """The table does not have the filing yet."""


@dataclass(frozen=True)
class Report:
    """One 10-Q or 10-K."""

    accn: str
    cik: str  # 10 digits
    form: str
    at: datetime  # accepted, UTC
    end: date | None  # of its quarter
    c: float | None  # None: its figures do not give it


def _near(store: Mapping[Span, float], s: date, e: date) -> float | None:
    """The value of the period from ``s`` to ``e``, each within ten days."""
    if (s, e) in store:
        return store[s, e]
    return next((v for (a, b), v in store.items() if abs((a - s).days) <= 10 and abs((b - e).days) <= 10), None)


def _quarter(store: Mapping[Span, float], s: date, e: date) -> float | None:
    """The last quarter of the year to date from ``s`` to ``e``."""
    v = _near(store, s, e)
    if v is None or (e - s).days <= 110:
        return v if (e - s).days >= 70 else None
    return next((v - w for (a, b), w in store.items() if abs((a - s).days) <= 10 and 75 <= (e - b).days <= 110), None)


def _figures(table: Mapping) -> dict[str, dict[str, list[tuple[int, str, str, float]]]]:
    """By filing and figure: (rank of the tag, start, end, value). Also the filings' own days, under ``filed``."""
    out: dict[str, dict] = {}
    tags = (table.get("facts") or {}).get("us-gaap") or {}
    for item, names in TAGS.items():
        for rank, name in enumerate(names):
            for f in ((tags.get(name) or {}).get("units") or {}).get("USD") or ():
                if f.get("form") in FORMS and f.get("val") is not None and f["filed"] >= str(FIRST):
                    x = out.setdefault(f["accn"], {"filed": f["filed"], "form": f["form"]})
                    x.setdefault(item, []).append((rank, f.get("start") or "", f["end"], float(f["val"])))
    return out


def accruals(table: Mapping, order: Mapping[str, datetime] | None = None) -> dict[str, tuple[date, float]]:
    """(end of the quarter, ``C``) by accession number, of each report in a company's table whose figures give it. ``order``: when
    the filings were accepted, if known; the day of filing and the number put them in the same order but for a few."""
    filings = _figures(table)
    if order is not None:
        filings = {a: x for a, x in filings.items() if a in order}
    store: dict[str, dict[Span, float]] = {"cfo": {}, "net_income": {}}
    out, year = {}, timedelta(days=365)
    for accn in sorted(filings, key=lambda a: ((order[a] if order else filings[a]["filed"]), a)):
        x, now = filings[accn], {}
        for item in ("cfo", "net_income", "assets"):
            for _, s, e, v in sorted(x.get(item, ()), key=lambda q: (q[0], q[2], q[1])):
                span = (date.fromisoformat(s) if s else None, date.fromisoformat(e))
                now.setdefault(item, {}).setdefault(span, v)  # the best tag of a period counts
        for item in store:
            store[item].update({k: v for k, v in now.get(item, {}).items() if k[0]})
        assets = max(now.get("assets", {}).items(), key=lambda q: q[0][1], default=(None, 0.0))[1]
        spans = [k for k in now.get("cfo", {}) if k[0]]
        if not spans or assets <= 0:
            continue
        e = max(b for _, b in spans)
        s = min(a for a, b in spans if b == e)
        if (e - s).days > 380:
            continue
        q = [_quarter(store[i], s - d, e - d) for d in (timedelta(0), year) for i in ("cfo", "net_income")]
        if None not in q:
            out[accn] = e, ((q[0] - q[1]) - (q[2] - q[3])) / assets
    return out


def read(accn: str, cik: str, form: str, at: datetime, table: Mapping) -> Report:
    """The report out of its company's table. ``NotYet``: ask again in a minute."""
    if accn not in _figures(table):
        raise NotYet(f"{accn} is not in the figures of {cik}")
    end, c = accruals(table).get(accn, (None, None))
    return Report(accn, cik, form, at, end, c)


def place(c: float, before: Sequence[float]) -> float:
    """The share of the values before it that are smaller; equal ones count half."""
    return (sum(x < c for x in before) + sum(x <= c for x in before)) / 2 / len(before)


def late_events(reports: Iterable[Report], releases: Iterable[Release], owns: Mapping[str, Sequence[str]]) -> list[NewsEvent]:
    """Kind ``report``: a 10-Q or 10-K 10 to 75 days after the company's last results release, if that came after the end of the
    quarter and its text can say whether it had a cash flow statement (``flag``). ``value``: the place of its ``C``. ``owns``: the
    securities of each CIK. ``reports``: every one of the companies in ``owns``, also of days before: the first ``BEFORE`` get
    no place and so no event."""
    told: dict[str, list[Release]] = {}
    for r in sorted(releases, key=lambda r: r.at):
        told.setdefault(r.cik, []).append(r)
    out, before = [], []
    for x in sorted((r for r in reports if r.c is not None and r.cik in owns), key=lambda r: (r.at, r.accn)):
        last = next((r for r in reversed(told.get(x.cik, ())) if r.at <= x.at), None)
        if len(before) >= BEFORE and last and last.table is not None:
            days = (x.at - last.at) // timedelta(hours=1) / 24
            if AFTER[0] <= days <= AFTER[1] and last.at.date() > x.end:
                p = place(x.c, before[-BEFORE:])
                out += [NewsEvent("report", i, x.at, value=p, flag=last.table, tag=x.form, ref=x.accn) for i in owns[x.cik]]
        before.append(x.c)
    return out
