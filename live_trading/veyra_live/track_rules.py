"""What our rules decide on a session of which everything is known: for ``track.py``.

The rules are the live ones, asked by the live ``Strategy``. What it is given here is not a feed that grows but the whole session
at once (:class:`Facts`), so it doesn't matter whether the program that trades was running, was slow, or had no money left. Three
things differ from the program on purpose, and each is as research has it:

- LL21 keeps the stocks that LL25 trades too: each alpha stands on its own;
- nothing published after 09:24 counts for the opening auction (the program takes it until 09:27 and marks it ``late``);
- Rule 201 is not asked here: research's engine leaves those shorts out itself.

NE65 is tracked only and has no orders, so the strategy does not know it: its decisions come ready from ``track_calls.py``.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Collection, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from datetime import time as clock
from types import SimpleNamespace

import polars as pl

from . import decide_market as DM
from . import decide_peers
from .decide_news import Decided, News
from .decide_peers import Morning
from .early import Opened
from .engine import Found, window
from .facts_tables import Tables
from .flow import Flow
from .links import Links
from .model import LAST_OPEN, Decision, Norm
from .prices import OpeningPrice
from .settings import NY
from .strategy import Strategy

ALPHAS = {  # by the name under which ``Strategy`` says what waits
    "EV111": ("EV111",), "EV39": ("EV39",), "LL25/LL21/L-04": ("LL25", "LL21", "L-04"), "EV129": ("EV129",), "UD-03": ("UD-03",),
    "ST-02": ("ST-02",), "EV34": ("EV34",), "EV110": ("EV110", "EV110 3d"), "SH-02": ("SH-02",), "LD-12": ("LD-12",),
    "LW-01": ("LW-01",), "FI-13": ("FI-13",)}  # fmt: skip
OVER = 390
AT_CLOSE = 370  # 15:40


@dataclass
class Facts:
    """All that was known of a session by its end."""

    session: date
    days: Sequence[date]  # in a row, the last one is ``session``
    names: Mapping[str, Norm]
    by_cik: Mapping[str, list[Norm]]
    buys: list  # ``InsiderBuy``
    events: list  # ``NewsEvent``
    evening: Mapping[str, object]
    links: Links | None
    tables: Tables
    flow: Flow
    releases: list
    reports: list
    last: Mapping[str, float]  # by symbol, the last price before 09:25; NaN: none
    seen: DM.Seen  # the names that came near a level
    path: Callable[[str], DM.Path | None]  # by security; None: its minutes are not known
    opened: Callable[[Collection[str]], Mapping[str, Opened]]  # by security
    lacks: dict[str, str] = field(default_factory=dict)  # by alpha, what else was missing
    calls: list[Decision] = field(default_factory=list)  # of ``track_calls``


class _Whole:
    """In place of a feed: all is there."""

    def __init__(self, x: list, at: str, end: datetime) -> None:
        self._x, self._at, self.fresh_at = sorted(x, key=lambda e: getattr(e, at)), at, end

    def fresh(self, source: str) -> datetime:
        return self.fresh_at

    def events(self, since: datetime | None = None) -> list:
        return [e for e in self._x if since is None or getattr(e, self._at) > since]


class _Eye:
    """In place of the scanner."""

    def __init__(self, f: Facts, symbols: Mapping[str, Norm]) -> None:
        self._f, self._symbols, self.seen = f, symbols, f.seen

    def ask(self, missing: Collection) -> None:
        ids = {k: [self._symbols[n.symbol].security_id for n in missing if n.what == k] for k in ("bars", "open")}
        paths = {i: p for i in ids["bars"] if (p := self._f.path(i))}
        opens = self._f.opened([i for i in {*ids["open"], *ids["bars"]} if i not in self.seen.opens])
        self.seen = DM.Seen(self.seen.until, {**self.seen.paths, **paths}, {**self.seen.opens, **opens}, self.seen.blind - paths.keys())


class _Market:
    """In place of the prices of now."""

    warning = ""

    def __init__(self, f: Facts, symbols: Mapping[str, Norm]) -> None:
        self._f, self._symbols = f, symbols

    def barred(self, symbol: str) -> bool:
        return False

    def seen(self, symbol: str) -> None:
        return None

    def opening(self, symbols: Collection[str], session: date, until: int = LAST_OPEN) -> dict[str, OpeningPrice]:
        return {s: OpeningPrice(self._f.last[s], None, math.nan) for s in symbols if s in self._f.last}

    def snapshot(self, age: float = 0.0, within: float = 0.0) -> SimpleNamespace:
        return SimpleNamespace(names={s: SimpleNamespace(before=1.0) for s in self._symbols})  # only that they are there: ``_Evening`` has the closes

    def latest(self, symbols: Collection[str]) -> dict[str, tuple[float, datetime]]:
        """The last price before 15:40."""
        bell, out = datetime.combine(self._f.session, clock(9, 30), tzinfo=NY), {}
        for s in symbols:
            if p := self._f.path(self._symbols[s].security_id):
                x = p.at(AT_CLOSE)
                out[s] = x, bell + timedelta(minutes=AT_CLOSE if x == x else -1)
        return out


class Whole(Strategy):
    """The strategy with a session that is over."""

    def _peers(self, until: int, now_: Mapping[str, float]) -> Decided:
        """The rule, and what LL21 leaves to LL25 there."""
        got = super()._peers(until, now_)
        if self.links is None:
            return got
        since = window(self.days[-3])
        m = Morning(self.days, News(self.stories.events(since), since, self.stories.fresh_at), self.names, self.etf["SPY"], self.links,
                    self._last, self.evenings.of({}), until)  # fmt: skip
        told, missing = decide_peers._known(self.days, m.news, until, 1), set()
        return Decided([*got.trades, *decide_peers._after_hours(m, told, missing)], got.missing | missing)  # ``decide`` counts each once


def decide(f: Facts) -> tuple[list[Decision], dict[str, str]]:
    """Every decision of the session; and by alpha, why it cannot be told what it did."""
    end = datetime.combine(f.session, clock(20), tzinfo=NY)
    symbols = {n.symbol: n for n in f.names.values() if n.symbol}
    stories = _Whole(f.events, "at", end)
    papers = SimpleNamespace(releases=f.releases, reports=f.reports, unread=frozenset(), fresh_at=end) if f.tables.papers else None
    x = Whole(f.names, f.by_cik, f.session, f.days, _Market(f, symbols), {}, _Whole(f.buys, "accepted", end), stories,
              SimpleNamespace(of=lambda _: f.evening), f.links, f.tables, papers, f.flow, _Eye(f, symbols))  # fmt: skip
    opening = x._opening(LAST_OPEN, end)
    found = Found()
    while True:
        found.waits = {}
        before = x.scanner.seen
        day = x.session_trades(found, end)
        if not found.waits or (len(x.scanner.seen.paths), len(x.scanner.seen.opens)) == (len(before.paths), len(before.opens)):
            break
    closing = x.closing(end)
    out = {d.id: d for d in (*opening.trades, *(d for _, d in day), *closing.trades, *f.calls)}
    skipped = [(d.id, why) for d, why in (*opening.skipped, *closing.skipped)]
    assert not skipped, skipped
    lacks = {}
    for k, why in (opening.waits | found.waits | closing.waits).items():
        for a in ALPHAS.get(k, sum(ALPHAS.values(), ())):  # "prices" is of all
            lacks[a] = f"{lacks[a]}; {why}" if a in lacks else why
    return list(out.values()), lacks | _off(f) | f.lacks


def _off(f: Facts) -> dict[str, str]:
    """The alphas whose tables are not there. The strategy says nothing of these: for it they are off."""
    out = {}
    for lost, why, alphas in (
        (f.links is None, "the table of linked companies could not be made", ("LL25", "LL21", "L-04", "LD-12")),
        (f.tables.brokers is None, "the table of brokers could not be made", ("EV129",)),
        (f.tables.pins is None, "the table of pinned stocks could not be made", ("UD-03",)),
        (f.tables.paid is None, "the table of last dividends could not be made", ("EV34",)),
        (not f.tables.papers, "the results releases and reports of the weeks before are not all read", ("LW-01", "FI-13")),
        (f.flow.listed is None, "the threshold list could not be had", ("LD-12", "ST-02")),
        (f.flow.share is None, "the share of private investors is not known", ("ST-02",)),
    ):
        if lost:
            out |= dict.fromkeys(alphas, why)
    return out


def frame(f: Facts, decisions: Collection[Decision]) -> pl.DataFrame:
    """The decisions as the engine of ``track_price`` wants them, one row for each exit."""
    from .track_price import FRAME

    told, rows = [e for e in f.events if e.kind in ("article", "8-K")], []
    for d in decisions:
        gone = None
        if d.trade == "LD-12":  # it leaves at the next news, which the rule is asked about minute by minute
            lot = [SimpleNamespace(id=d.id, label=d.trade, symbol=d.symbol)]
            own = [e for e in told if e.security_id == d.security_id]
            gone = next((k for k in range(d.t, OVER) if own and DM.leaving(f.days, own, f.names, lot, k)), None)
        rows += [(x.label, d.security_id, d.session, d.side, d.t, d.limit, gone, d.hedge or None, d.ratio) for x in d.exits]
    return pl.DataFrame(rows, schema=FRAME, orient="row")


def near(names: Mapping[str, Norm], low: Mapping[str, float], high: Mapping[str, float], spy: str, path: Callable[[str], DM.Path | None],
         opened: Callable[[Collection[str]], Mapping[str, Opened]]) -> DM.Seen:  # fmt: skip
    """The picture of the whole session, as ``scan.py`` makes it minute by minute. ``low`` and ``high`` of the regular minutes, ``path``
    and ``opened`` by security; ``spy``: its id."""
    index, o = path(spy), opened([spy]).get(spy)
    if index is None or o is None:
        raise ValueError("no prices of SPY")
    moves = [x for t in range(DM.GRID, OVER + 1, DM.GRID) if (x := DM.since_open(index, o, t)) == x] or [math.nan]
    ends = min(moves), max(moves)
    ids = [spy, *(i for i, n in names.items() if i in low and i != spy and (DM.may_fall(n, low[i]) or DM.may_rise(n, high[i], low[i], ends)))]
    return DM.Seen(OVER, {i: p for i in ids if (p := path(i))}, opened(ids))
