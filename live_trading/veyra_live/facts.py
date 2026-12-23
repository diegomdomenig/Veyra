"""Facts that the event trades (``decide_events.py``) need, out of Benzinga headlines: dividend changes for EV34,
analyst coverage for EV129. Facts out of SEC filings are in ``facts_releases.py`` and
``facts_reports.py`` (kept by ``facts_store.py``), the pinned stocks in ``facts_pinned.py``.

The patterns are research's, moved and not rewritten: ``_dividends`` in ``r3_events_more.py``, ``parse_rating`` in
``r2_earnings.py`` and ``level`` in ``rules/_ratings.py``. ``replay_events.py`` compares the results on 2012-2021.

:func:`headline` reads a raw article; ``news.read_article`` keeps what it returns as fields of the same names.
They are flags and numbers, no text. The functions that make events take any object with those fields and with
``id``, ``at``, ``updated``, ``tickers``, ``n``, ``analyst``, ``listed``, ``broker`` and ``seen`` of ``news.Article``.
"""

from __future__ import annotations

import html
import math
import re
from collections import defaultdict
from collections.abc import Callable, Iterable, Mapping, Sequence
from datetime import UTC, date, datetime, timedelta
from typing import Protocol

from .model import NewsEvent
from .settings import NY

REVISED = timedelta(minutes=30)  # an article changed later than this is no trigger
RATED = {"analyst ratings", "price target", "upgrades", "downgrades", "initiation", "reiteration"}
BACK = 252  # sessions before today in which a broker counts as one who covers the name

# ---- dividends (``r3_events_more._dividends``)


def _rx(words: str) -> re.Pattern[str]:
    return re.compile(words, re.I)


_ABOUT = _rx("dividend|distribution")
_OFF = _rx(
    r"ex-dividend|ex-date|\bdate\b|stock dividend|stocks (with|to)|highest|yield|analyz|insight|"
    r"how (much|to)|\beps\b|earnings"
)
_FROM_TO = _rx(r"from \$?\s?(?P<a>\d*\.?\d+)\s?(?:c|/\w+)?\s*to \$?\s?(?P<b>\d*\.?\d+)")
_DOLLARS = re.compile(r"\$\s?(\d*\.\d+)")
# the first that fits is the class of the story
_CLASSES = (
    ("special", _rx(r"special|one-time|\bextra\b")),
    ("cut", _rx(r"\bcuts?\b|\breduc|\blower|suspend|eliminat|\bomit|slash|halv|decreas|discontinu")),
    ("init", _rx(r"initiat|reinstat|resum|first(-| )ever|inaugural|\bfirst (quarterly|dividend|cash|regular)")),
    ("raise", _rx(r"\brais|increas|boost|\bhike|\blift|\bups\b")),
)  # fmt: skip
RISE = 0.001  # more than this over the last dividend is a raise even if no word says so
LIMITS = -0.95, 3.0  # a change outside is a misread number

# ---- ratings (``parse_rating``, ``level``)

ACTIONS = {"upgrades": 1, "upgraded": 1, "downgrades": -1, "downgraded": -1, "maintains": 0, "maitnains": 0,
           "reiterates": 0, "initiates": 2, "resumes": 2, "assumes": 2, "reinstates": 2}  # fmt: skip
BEGINS = 2
_VERB = (
    r"Upgrades|Downgrades|Maintains|Maitnains|Reiterates|Initiates|Resumes|Assumes|"
    r"Reinstates|Raises|Lowers|Lifts|Cuts|Boosts|Upgraded|Downgraded|Reduces|Trims|Ups"
)
# "<Broker> Upgrades <Company> to <Rating>"
BROKER = re.compile(rf"^(?:UPDATE:\s*)?(?P<b>[A-Z][^,:;]{{1,40}}?)\s+(?P<v>{_VERB})\b")
_BUY = "strong buy|buy|overweight|outperform|sector outperform|market outperform|accumulate|positive|add|top pick|conviction buy"
_SELL = "strong sell|sell|underweight|underperform|sector underperform|market underperform|reduce|negative"
_HOLD = ("hold|neutral|equal[- ]weight|market perform|sector perform|perform|in[- ]line|peer perform|sector weight|"
         "market weight|fair value|mixed")  # fmt: skip
_ANY = _rx(rf"\b(?:(?P<h>{_HOLD})|(?P<s>{_SELL})|(?P<b>{_BUY}))\b")
_TO = _rx(rf"\bto (?:an? )?(?:(?P<h>{_HOLD})|(?P<s>{_SELL})|(?P<b>{_BUY}))\b")
_BEST_BUY = _rx("best buy")  # the company


def level(title: str) -> int | None:
    """1 buy, 0 hold, -1 sell: the rating after "to", else the first one named."""
    t = _BEST_BUY.sub(" ", title)
    m = _TO.search(t) or _ANY.search(t)
    return None if m is None else 0 if m["h"] else -1 if m["s"] else 1


def headline(raw: Mapping) -> dict:
    """What the headline of an article, as Massive delivers it, says about dividends and ratings:

    - ``dividend``: classes of the words in it, joined by commas, the first counts; ``same`` without any; empty:
      not about a dividend. ``ratio``: new over old, if both are in it; ``amount``: the first amount in dollars;
    - ``action`` of a broker on the one stock it is about: 1 upgrade, -1 downgrade, 0 kept, 2 coverage begins or
      resumes; ``level`` of the rating: 1 buy, 0 hold, -1 sell. None: not said.
    """
    title = raw.get("title") or ""
    channels = {html.unescape(c) for c in raw.get("channels") or () if c}
    out = {"dividend": "", "ratio": None, "amount": None, "action": None, "level": None}
    if "dividends" in channels and _ABOUT.search(title) and not _OFF.search(title):
        out["dividend"] = ",".join(k for k, rx in _CLASSES if rx.search(title)) or "same"
        if (m := _FROM_TO.search(title)) and float(m["a"]) > 0:
            out["ratio"] = float(m["b"]) / float(m["a"])
        if m := _DOLLARS.search(title):
            out["amount"] = float(m[1])
    if channels & RATED and len([t for t in raw.get("tickers") or () if t]) == 1:
        if m := BROKER.search(title.replace("&amp;", "&")):
            out["action"] = ACTIONS.get(m["v"].lower())
        out["level"] = level(title)
    return out


# --------------------------------------------------------------------------- events


class Told(Protocol):
    """An article with its headline's facts: ``news.Article`` with the fields of :func:`headline`."""

    id: int
    at: datetime
    updated: datetime
    tickers: tuple[str, ...]
    n: int
    analyst: bool
    listed: bool
    broker: str
    seen: datetime | None
    dividend: str
    ratio: float | None
    amount: float | None
    action: int | None
    level: int | None


Who = Callable[[str, date], str | None]  # ticker, New York date -> security_id
Paid = Callable[[str, datetime], float | None]  # the last dividend that a name had paid by then


def _names(a: Told, who: Who) -> list[str]:
    day = a.at.astimezone(NY).date()
    return list(dict.fromkeys(filter(None, (who(t, day) for t in a.tickers))))


def paid_by(dividends: Iterable[tuple[str, date, float]]) -> Paid:
    """``Paid`` from (security, ex-date, dollars as traded that day). One counts from 13:00 UTC of its ex-date.
    All sessions since the last one matter, however long ago it was."""
    by = defaultdict(list)
    for name, day, usd in dividends:
        by[name].append((datetime(day.year, day.month, day.day, 13, tzinfo=UTC), usd))
    for x in by.values():
        x.sort(reverse=True)
    return lambda name, at: next((usd for day, usd in by.get(name, ()) if day <= at), None)


def dividend_events(articles: Iterable[Told], who: Who, paid: Paid) -> list[NewsEvent]:
    """Kind ``dividend``: a story on at most two stocks outside the analyst and list channels. ``tag``: ``raise``,
    ``cut``, ``init``, ``special`` or ``same``; ``side``: -1 where a cut is mentioned, else 1; ``value``: new over
    old less 1, by the headline, else against the last dividend paid (NaN: unknown)."""
    out = []
    for a in articles:
        if not a.dividend or a.n > 2 or a.analyst or a.listed or a.updated - a.at > REVISED:
            continue
        said = a.dividend.split(",")
        for i in _names(a, who):
            change = None if a.ratio is None else a.ratio - 1
            if change is None and a.amount is not None and (last := paid(i, a.at)):
                change = a.amount / last - 1
            if change is None or not LIMITS[0] <= change <= LIMITS[1]:
                change = math.nan
            tag = "raise" if said == ["same"] and change > RISE else said[0]
            out.append(NewsEvent("dividend", i, a.at, -1 if "cut" in said else 1, change, tag=tag,
                                 ref=str(a.id), seen=a.seen))  # fmt: skip
    return out


def coverage_events(articles: Iterable[Told], who: Who) -> list[NewsEvent]:
    """Kind ``coverage``: a broker begins or resumes coverage of the one stock an article is about. ``tag``: the
    broker; ``side``: the level of the rating, known only with ``flag``."""
    return [
        NewsEvent("coverage", i, a.at, a.level or 0, flag=a.level is not None, tag=a.broker, ref=str(a.id),
                  seen=a.seen)
        for a in articles
        if a.action == BEGINS and a.broker and a.updated - a.at <= REVISED
        for i in _names(a, who)
    ]  # fmt: skip


def brokers(articles: Iterable[Told], who: Who, days: Sequence[date]) -> dict[str, set[str]]:
    """The brokers with any analyst headline on each name in the ``BACK`` sessions before the last of ``days``
    (sessions in a row, at least ``BACK`` + 2). Here articles revised late count as well."""
    if len(days) < BACK + 2:
        raise ValueError(f"{BACK + 2} sessions are needed, not {len(days)}")
    # known after the first of these closes and by the last one
    first, last = (datetime(d.year, d.month, d.day, 16, tzinfo=NY) for d in (days[-BACK - 2], days[-2]))
    out = defaultdict(set)
    for a in articles:
        if a.broker and first < a.at + timedelta(minutes=1) <= last:
            for i in _names(a, who):
                out[i].add(a.broker)
    return dict(out)
