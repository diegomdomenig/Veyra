"""The news trades of a session for the loop: what each rule needs is fetched as it is asked for, and kept.

Everything here is by symbol. ``Data`` answers questions about the market; like everywhere, a name
that is missing in an answer has failed and is asked for again, "nothing there" is a value.
"""

from __future__ import annotations

import logging
import math
from collections.abc import Iterable, Mapping, Sequence
from datetime import date, datetime
from typing import Protocol

from . import decide_news as rules
from .decide_news import Decided, Need, News, Opened
from .engine import window
from .model import Decision, NewsEvent, Norm

log = logging.getLogger(__name__)

PASSES = 5  # one answer can show that another is needed: volumes first, then prices


class Stories(Protocol):
    def events(self, since: datetime | None = None) -> list[NewsEvent]: ...
    @property
    def fresh_at(self) -> datetime | None: ...
    def revised(self) -> set[str]: ...


class Data(Protocol):
    def last(self, symbols: list[str]) -> dict[str, float]: ...  # before 09:25
    def dollars(self, keys: list[tuple[str, int]]) -> dict[tuple[str, int], float]: ...  # from that minute to 09:25
    def opened(self, symbols: list[str]) -> dict[str, Opened]: ...
    def openings(self) -> dict[str, Opened]: ...  # for LL58: of all names it looks at
    def before(self, symbols: list[str], minute: int) -> dict[str, float]: ...  # the last trade
    def low(self, symbols: list[str], minute: int) -> dict[str, float]: ...


class Desk:
    """``days``: the sessions up to today's, at least seven. ``since``: when the feed's news begin."""

    def __init__(self, feed: Stories, data: Data, norms: Mapping[str, Norm], etf: Mapping[str, Norm],
                 days: Sequence[date]):  # fmt: skip
        self.feed, self.data, self.etf, self.days = feed, data, etf, days
        self.names = {n.security_id: n for n in norms.values() if n.member}
        self.norm = {n.symbol: n for n in self.names.values()}
        self.got: dict[str, dict] = {"last": {}, "dollars": {}, "opened": {}, "price": {}}
        self._now: dict[str, Opened] = {}  # not open yet, or no auction so far: true for the moment only
        self._fade: dict[str, Opened] = {}  # LL58's own: some are only good enough to turn a name down
        self.lows: dict[tuple[str, int], float] = {}

    def _news(self, back: int = 0) -> News:
        """``back``: sessions further back, for which the feed has the results only."""
        if self.feed.fresh_at is None:
            raise rules.Stale("the news have not been read yet")
        since = window(self.days[-2 - back])
        return News(self.feed.events(window(self.days[-2 - rules.REPORTED])), since, self.feed.fresh_at)

    def _rule(self, name: str) -> list[Decided]:
        g, x = self.got, (self.names, self.etf)
        opened = self._now | g["opened"]
        if name == "open":
            return [rules.ratings(self.days, self._news(), *x, g["last"]),
                    rules.guidance(self.days, self._news(rules.REPORTED), *x, g["last"])]  # fmt: skip
        if name == "fade":
            return [rules.fade(self.days, self._news(), *x, self._fade | opened)]
        return [rules.quiet_news(self.days, self._news(), *x, g["dollars"], opened, g["price"])]

    def decide(self, name: str) -> Decided:
        """The decisions of "open" (EV122, EV39), "fade" (LL58) or "quiet" (EV12) and what is still missing after
        asking for it. Raises ``Stale`` if the news are too old."""
        self._now = {}
        if name == "fade" and not self._fade:
            self._fade = self.data.openings()
            if not self._fade:  # not one answer, or a few seconds too early
                return Decided([], {Need("opened", "SPY")})
        before: set[Need] = set()
        for _ in range(PASSES):
            x = self._rule(name)
            missing = set().union(*(d.missing for d in x))
            if not missing or missing == before:
                break
            self._ask(missing)
            before = missing
        else:
            x = self._rule(name)
        return Decided([t for d in x for t in d.trades], set().union(*(d.missing for d in x)))

    def _keep(self, opened: dict[str, Opened]) -> None:
        for k, v in opened.items():
            (self.got["opened"] if v.auction else self._now)[k] = v

    def _ask(self, missing: Iterable[Need]) -> None:
        by: dict[str, set] = {}
        for n in missing:
            by.setdefault(n.what, set()).add((n.symbol, n.t) if n.what == "dollars" else n.symbol)
        ask = {"last": self.data.last, "dollars": self.data.dollars, "opened": self.data.opened,
               "price": lambda s: self.data.before(s, rules.QUIET_AT)}  # fmt: skip
        for what, f in ask.items():
            if what in by:
                got = f(sorted(by[what]))
                if what == "opened":
                    self._keep(got)
                else:
                    self.got[what] |= got

    def prepare(self) -> None:
        """Ask early for what EV12 can know before 09:45."""
        x = self._rule("quiet")[0].missing
        if ask := {n for n in x if n.what == "dollars"}:
            self._ask(ask)

    def barred(self, ds: list[Decision]) -> dict[str, bool | None]:
        """By decision: does Rule 201 forbid the short? None: unknown, ask again."""
        ask = sorted({d.symbol for d in ds if d.side < 0 and d.t > 0 and (d.symbol, d.t) not in self.lows})
        if ask:
            t = max(d.t for d in ds)
            self.lows |= {(s, t): v for s, v in self.data.low(ask, t).items()}
        out: dict[str, bool | None] = {}
        for d in ds:
            low = self.lows.get((d.symbol, d.t)) if d.side < 0 and d.t > 0 else math.nan
            out[d.id] = None if low is None else rules.barred(d, self.norm[d.symbol], low)
        return out

    def audit(self, taken: set[str], refs: dict[str, str]) -> list[str]:
        """After the close: which decisions would differ with the news as they are known now? Late articles and
        late corrections show here. ``taken``: ids decided today; ``refs``: their articles, by id."""
        out = []
        for name in ("open", "fade", "quiet"):
            x = {d.id for d in self.decide(name).trades}
            trades = {"open": ("EV122", "EV39"), "fade": ("LL58",), "quiet": ("EV12",)}[name]
            ours = {i for i in taken if i.split("-")[1] in trades}
            if x - ours:
                out.append(f"{name}: with late news also {sorted(x - ours)}")
            if ours - x:
                out.append(f"{name}: without late news not {sorted(ours - x)}")
        # not EV122: research keeps ratings that were changed
        if late := sorted(i for i, r in refs.items() if r in self.feed.revised() and "-EV122-" not in i):
            out.append(f"their article was changed later, research would not have traded: {late}")
        return out
