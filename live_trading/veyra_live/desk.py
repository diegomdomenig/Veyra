"""The news trades of a session for the loop: the news and norms that the rule needs, put together.

It fetches nothing: the engine asks for the prices of all trades of the opening at once (``Market.opening``). What
the rule wants is in ``Decided.missing``, so call :meth:`Desk.decide` with what there is, ask, and call it again.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import date, datetime
from typing import Protocol

from . import decide_news as rules
from .decide_news import Decided, News
from .engine import window
from .model import LAST_OPEN, NewsEvent, Norm


class Stories(Protocol):
    def events(self, since: datetime | None = None) -> list[NewsEvent]: ...
    @property
    def fresh_at(self) -> datetime | None: ...
    def revised(self) -> set[str]: ...


class Desk:
    """``days``: the sessions up to today's, at least seven."""

    def __init__(self, feed: Stories, norms: Mapping[str, Norm], etf: Mapping[str, Norm], days: Sequence[date]):
        self.feed, self.etf, self.days = feed, etf, days
        self.names = {n.security_id: n for n in norms.values() if n.member}

    def decide(self, last: Mapping[str, float], until: int = LAST_OPEN,
               current: Mapping[str, float] | None = None) -> Decided:  # fmt: skip
        """EV39 for the opening auction, by the prices there are, and which are missing. Raises ``Stale`` if the
        news are too old. ``until`` and ``current``: see :func:`decide_news.guidance`. A later ``until`` gives the earlier
        decisions again, under the same ids, as long as ``last`` is the same."""
        fresh = self.feed.fresh_at  # before the events: what comes in between is not counted as read
        if fresh is None:
            raise rules.Stale("the news have not been read yet")
        # before the previous close the feed has the results only
        since = window(self.days[-2 - rules.REPORTED])
        news = News(self.feed.events(since), since, fresh)
        return rules.guidance(self.days, news, self.names, self.etf, last, until, current)

    def audit(self, last: Mapping[str, float], taken: Mapping[str, Mapping]) -> list[str]:
        """After the close: which decisions would differ with the news as they are known now? Late articles and
        late corrections show here. ``taken``: the inputs of today's decisions, by id. Those on news after 09:24 are
        left out: the research has no such trades."""
        ours = {i: x for i, x in taken.items() if "-EV39-" in i}
        on_time = {i for i, x in ours.items() if not x.get("late")}
        x = self.decide(last)
        now, out = {d.id for d in x.trades}, []
        if x.missing:
            out.append(f"not judged for want of a pre-market price: {sorted(n.symbol for n in x.missing)}")
        if now - on_time:
            out.append(f"with late news also {sorted(now - on_time)}")
        if on_time - now:
            out.append(f"without late news not {sorted(on_time - now)}")
        if late := sorted(i for i, y in ours.items() if y.get("ref") in self.feed.revised()):
            out.append(f"their article was changed later, research would not have traded: {late}")
        return out
