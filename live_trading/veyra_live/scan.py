"""The session's scanner: which names came near a level of ``decide_market.py``, and their minutes so far.

Once a minute, some seconds after its end, it asks for the whole market in one request. Massive renews the high and the low of the
session in it once a minute too, so what a name did in any minute until then shows, also if a look was late or missed. The
few names that came near are then read from their minute bars, and how they opened from ``early.py``. **The snapshot only
finds names, it decides nothing**: the minute of a touch and the price after each five minutes come from the bars, from
09:30 on. So a look that came late, a new thread or a restart in the middle of the session end with the same picture.

How far the picture reaches (``Seen.until``) is told by SPY, which trades in every minute: by the minute of its last bar in the
same answer, whatever our clock says. When the whole market is halted, the picture stands still.

It runs in a thread of its own, like the feeds, whose loop and checks it uses: the program sees the last whole picture
(:attr:`Scanner.seen`), and ``check`` says when that is old. What a rule misses goes to :meth:`Scanner.ask`; it is there a few
seconds later. A name whose bars or opening could not be read is ``blind`` or has no opening, and is asked again every
two seconds.
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field, replace
from datetime import date, timedelta
from datetime import time as clock

from . import decide_market as rules
from . import early, prices
from .decide_market import GRID, Path, Seen
from .decide_news import Need
from .feeds import Feed, Picture
from .market import Market
from .model import Norm, now

EVERY = 2, 2  # seconds between two looks at the clock and at what is still missing
LATE = timedelta(seconds=4)  # after the end of a minute: by then it is in the snapshot
FIRST, LAST = rules.FALL_FROM + 1, max(rules.FALL_LAST, rules.RISE_LAST)  # minutes in which there is something to find
WITHIN = 6.0  # seconds for the bars of all names; what has not answered by then is asked again
LOST = 0.05  # of our names may be absent in a snapshot: their bars are read
MINUTE = timedelta(minutes=1)


@dataclass(frozen=True)
class Look(Picture):
    seen: Seen = field(default_factory=Seen)
    fell: frozenset[str] = frozenset()  # names that may have come near the level of SH-02
    rose: frozenset[str] = frozenset()  # and of LD-12


def paths(names: Iterable[Norm], session: date, until: int, within: float = WITHIN) -> dict[str, Path]:
    """The minutes of each name from the open to ``until``, as traded, by security. A name that failed or was too slow is missing."""
    a, bell = prices._ms(session, clock(9, 30)), prices._cut(session, 0)
    z = int((bell + until * MINUTE).timestamp() * 1000) - 1
    ids = {n.ticker: n.security_id for n in names}

    def one(ticker: str) -> Path:
        d = prices.get(f"/v2/aggs/ticker/{ticker}/range/1/minute/{a}/{z}",
                       {"adjusted": "false", "sort": "asc", "limit": 50_000}, 1, prices.ONE)  # fmt: skip
        return Path.of((((x["t"] - a) // 60_000, float(x["l"]), float(x["c"])) for x in d.get("results") or []), until)

    return {ids[t]: p for t, p in prices._each(one, ids, within).items()}


class _Eyes:
    """What the thread of a feed wants to open and to close: there is nothing here, each request ends by itself."""

    def __enter__(self) -> _Eyes:
        return self

    def __exit__(self, *_) -> None: ...

    def drop(self) -> None: ...


class Scanner(Feed):
    name, every, sources = "market's picture", EVERY, ("market",)

    def __init__(self, market: Market, names: Mapping[str, Norm], spy: Norm, session: date) -> None:
        """``names``: the norms of the day by security id. The thread begins at once and waits for 09:46."""
        self._market, self._names, self._spy, self._session = market, names, spy, session
        self._ours = {i: n for i, n in names.items() if rules.watched(n)}
        self._bell, self._asked = prices._cut(session, 0), set[str]()
        self._make = _Eyes
        super().__init__()

    def _start(self, picture: Picture):
        return super()._start(picture if isinstance(picture, Look) else Look())

    @property
    def seen(self) -> Seen:
        return self._reader.picture.seen

    def ask(self, missing: Iterable[Need]) -> None:
        """Read the minutes and the opening of these names too, up to where the picture reaches."""
        want = {n.symbol for n in missing if n.what in ("bars", "open")}
        if want:
            self._asked.update([i for i, n in self._names.items() if n.symbol in want])

    # ------------------------------------------------------------------- in the thread

    def _look(self, _: _Eyes, old: Look) -> Look:
        at = now()
        t = min(math.floor((at - self._bell - LATE) / MINUTE), LAST)
        try:
            new = self._whole(old) if FIRST <= t > old.seen.until else old
            new = self._read(replace(new, failing="")) if t >= FIRST else new
        except Exception as e:  # noqa: BLE001 - asked again in two seconds; the age of the picture tells
            new = replace(old, failing=f"{type(e).__name__}: {e}")
        missed = max(new.seen.until + 1, FIRST)  # the first minute that is not in it, and when it should have been
        return replace(new, fresh={"market": at if t < missed else self._bell + missed * MINUTE + LATE})

    def _whole(self, old: Look) -> Look:
        """The market until now. The same picture again if the answer is no newer."""
        board = self._market.snapshot(1.0).names
        spy = board.get(self._spy.symbol)
        until = min(math.floor((spy.bar.start - self._bell) / MINUTE) + 1, LAST) if spy and spy.bar else 0
        if until <= old.seen.until:
            return old
        lost = {i for i, n in self._ours.items() if n.symbol not in board}
        if len(lost) > LOST * len(self._ours):
            raise LookupError(f"{len(lost)} of {len(self._ours)} names are not in the snapshot")
        here = {i: x for i, n in self._ours.items() if (x := board.get(n.symbol))}
        fell = {i for i, x in here.items() if rules.may_fall(self._names[i], x.low)}
        rose, paths_ = set(), dict(old.seen.paths)
        opens = {i: o for i, o in old.seen.opens.items() if o.auction}  # a late auction may have come in place of the others
        if until >= rules.RISE_FROM:
            i = self._spy.security_id
            paths_ |= self._paths([self._spy], until)
            if i not in opens:
                opens |= self._openings([i])
            if i not in opens or i not in paths_ or paths_[i].until < until:
                raise LookupError("how SPY opened and went is not known")
            moves = [x for t in range(GRID, until + 1, GRID) if (x := rules.since_open(paths_[i], opens[i], t)) == x]
            ends = min(moves), max(moves)
            rose = {i for i, x in here.items() if rules.may_rise(self._names[i], x.high, x.low, ends)} | lost
        seen = replace(old.seen, until=until, paths=paths_, opens=opens)
        return replace(old, seen=seen, fell=frozenset(fell | lost), rose=frozenset(rose))

    def _read(self, x: Look) -> Look:
        """Bars and openings of the names that need them, and which could not be had."""
        s, asked = x.seen, self._asked.copy()
        near = x.fell | x.rose | asked
        need = {i for i in near if self._bars(x, i, asked)}
        got = self._paths([self._names[i] for i in need], s.until) if need else {}
        s = replace(s, paths={**s.paths, **got}, blind=frozenset(need - got.keys()))
        x = replace(x, seen=s)
        if shut := [i for i in near - s.opens.keys() if i in asked or self._counts(x, i)]:
            s = replace(s, opens={**s.opens, **self._openings(shut)})
        self._asked.difference_update([i for i in asked if i not in s.blind and i in s.opens])
        return replace(x, seen=s)

    def _bars(self, x: Look, i: str, asked: set[str]) -> bool:
        """Can newer bars of the name still change anything?"""
        n, s, p = self._names[i], x.seen, x.seen.paths.get(i)
        if p is None:
            return True
        if p.until >= s.until:
            return False
        if i in asked or (i in x.fell and rules.touch(n, p) is None):
            return True
        if i not in x.rose or p.until // GRID == s.until // GRID:
            return False
        o, spy = s.opens.get(i), self._spy.security_id
        return o is None or rules.rise(n, p, o, (s.paths[spy], s.opens[spy]), p.until) is None

    def _counts(self, x: Look, i: str) -> bool:
        """Does it matter how the name opened?"""
        p = x.seen.paths.get(i)
        return i in x.rose or (p is not None and (rules.touch(self._names[i], p) or 0) >= rules.FALL_FROM)

    def _paths(self, names: list[Norm], until: int) -> dict[str, Path]:
        return paths(names, self._session, until)

    def _openings(self, ids: Iterable[str]) -> dict[str, early.Opened]:
        back = {self._names[i].ticker: i for i in ids}
        return {back[t]: o for t, o in early.opened(back, self._session).items()}
