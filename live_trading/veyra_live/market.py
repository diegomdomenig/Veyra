"""``prices`` in the broker's symbols, for the engine: one price call for the opening, the whole market in one
request, and the last known price of everything.

Prices that fail stop new trades only. So :meth:`Market.latest` never raises and never waits long: without an answer it
gives the last known prices with their old times, and ``warning`` says so.

``python -m veyra_live.market`` measures all this on a market morning, best at 09:25.
"""

from __future__ import annotations

import logging
import math
import statistics
import threading
import time
from collections.abc import Iterable, Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace
from datetime import date, datetime, timedelta

from . import decide_news, prices
from .model import LAST_OPEN, Norm, now
from .prices import OpeningPrice, Snap
from .settings import NY

log = logging.getLogger(__name__)

EVERY = 5  # seconds for which the simulated broker's prices are kept
BACK_OFF = 1, 2, 5, 10  # seconds without a new request after the first, second, ... failure in a row
LATEST = 1.5  # seconds for the prices of a round
WHOLE = 2.0  # seconds for the whole market
OPENING = 3.0  # seconds for all prices of the opening
SAME = 3.0  # seconds: what the first prices make necessary is read from the same picture
FROM = timedelta(minutes=5)  # SPY trades every minute: a last bar that ended earlier than this before 09:25 is old
RECENT = 60.0  # seconds; an older snapshot cannot say that a stock did not fall or did not trade
QUIET = timedelta(minutes=3)  # without a bar at the end: is it the stock or the answer?


class Stale(RuntimeError):
    """The prices are not of now. Wait and ask again."""


@dataclass(frozen=True)
class Board:
    """The whole market at one moment, by symbol. A name the answer lacked is missing."""

    asked: datetime
    newest: datetime | None  # the newest quote in it
    names: Mapping[str, Snap]

    @property
    def age(self) -> float:
        """Seconds since the market looked like this."""
        return (now() - min(self.asked, self.newest)).total_seconds() if self.newest else math.inf


def _soon(f, within: float):
    """``f()``, or TimeoutError after ``within`` seconds: a request's own limits only count between two pieces."""
    pool = ThreadPoolExecutor(1)
    try:
        return pool.submit(f).result(within)
    finally:
        pool.shutdown(wait=False)


class Market:
    def __init__(self, names: Mapping[str, Norm]) -> None:
        """``names``: the norms of the day, ETFs included."""
        self.norm = {n.symbol: n for n in names.values()}
        self.ticker = {s: n.ticker for s, n in self.norm.items()}
        self.warning = ""  # why the prices are old, "" if they are not
        self._prices: dict[str, tuple[float, datetime]] = {}
        self._quotes: dict[str, tuple[float, float, datetime]] = {}
        self._board: Board | None = None
        self._asking = threading.Lock()  # one request for the whole market at a time
        self._fails, self._again = 0, -math.inf
        self._every, self._thread = 0.0, None
        self._simulated: set[str] = set()
        self._simulated_at = -math.inf

    def _by_ticker(self, symbols: Iterable[str]) -> dict[str, str]:
        return {self.ticker.get(s, s): s for s in symbols}

    # ------------------------------------------------------------------- what is known

    def _learn(self, got: Mapping[str, Snap]) -> None:
        for s, x in got.items():
            if (p := x.price) and p.at >= self._prices.get(s, (0.0, p.at))[1]:
                self._prices[s] = p.price, p.at
            if x.quoted:
                self._quotes[s] = x.bid, x.ask, x.quoted
        self._fails, self.warning = 0, ""

    def _failed(self, e: Exception) -> None:
        wait = BACK_OFF[min(self._fails, len(BACK_OFF) - 1)]
        self._fails += 1
        self._again = time.monotonic() + wait
        self.warning = f"no prices, {self._fails} requests in a row: {type(e).__name__}: {e}"
        log.error("%s; asked again in %d s", self.warning, wait)

    def seen(self, symbol: str) -> tuple[float, float, datetime] | None:
        """Bid, ask and their time as last seen (NaN: no such side). No request."""
        return self._quotes.get(symbol)

    def latest(self, symbols: Iterable[str]) -> dict[str, tuple[float, datetime]]:
        """Current prices with their times, in one small request; the last known ones if it fails or failed a moment
        ago, so look at the time before buying. Missing: a name of which no price is known."""
        back = self._by_ticker(symbols)
        if back and time.monotonic() >= self._again:
            try:
                few = list(back) if len(back) <= 200 else None
                got = _soon(lambda: prices.snapshot(now().astimezone(NY).date(), few, LATEST), LATEST)
                self._learn({back[t]: x for t, x in got.items() if t in back})
            except Exception as e:  # noqa: BLE001 - getting out must not depend on it
                self._failed(e)
        return {s: self._prices[s] for s in back.values() if s in self._prices}

    # ------------------------------------------------------------------- the whole market

    def snapshot(self, age: float = 0.0, within: float = WHOLE) -> Board:
        """Our names and the ETFs, from a request made at most ``age`` seconds ago. Raises if none is to be had within
        ``within`` seconds. The market behind it can be older than the request: see ``Board.age``."""
        oldest, end = now() - timedelta(seconds=age), time.monotonic() + within
        if (b := self._board) and b.asked >= oldest:
            return b
        if not self._asking.acquire(timeout=within):
            raise TimeoutError("the market's snapshot is slow")
        try:
            if (b := self._board) and b.asked >= oldest:  # another thread has just asked
                return b
            asked = now()
            got = _soon(lambda: prices.snapshot(asked.astimezone(NY).date(), None, within), max(end - time.monotonic(), 0))
            if not got:
                raise ConnectionError("the market's snapshot is empty")
            names = {s: got[t] for s, t in self.ticker.items() if t in got}
            newest = max((x.quoted for x in got.values() if x.quoted), default=None)
            self._board = Board(asked, newest, names)
            self._learn(names)
            return self._board
        finally:
            self._asking.release()

    def refresh(self, every: float) -> None:
        """Ask for the snapshot every ``every`` seconds in a thread; 0: no more. May be called in every round: a thread
        that is gone is started again."""
        self._every = every
        if every and not (self._thread and self._thread.is_alive()):
            self._thread = threading.Thread(target=self._refresh, name="market", daemon=True)
            self._thread.start()

    def _refresh(self) -> None:
        while self._every:
            began = time.monotonic()
            try:
                self.snapshot()
            except Exception as e:  # noqa: BLE001 - the next one may work; the board's age shows it
                self._failed(e)
            time.sleep(max(self._every - (time.monotonic() - began), self._again - time.monotonic(), 0.1))

    def barred(self, symbol: str) -> bool | None:
        """Does Rule 201 forbid to short it now: did it fall 10% from the previous close yesterday or today? None:
        unknown. The low is that of the regular session, against our norms' close."""
        if not (n := self.norm.get(symbol)):
            return None
        if n.ssr_prev:
            return True
        try:
            b = self.snapshot(RECENT)
        except Exception as e:  # noqa: BLE001
            log.error("Rule 201 of %s unknown: %s", symbol, type(e).__name__)
            return None
        x = b.names.get(symbol)
        if x and x.low <= decide_news.SSR * n.ref:
            return True  # whatever the age: a low is not taken back
        return False if x and b.age <= RECENT and math.isfinite(n.ref) else None

    # ------------------------------------------------------------------- the opening

    def opening(self, symbols: Iterable[str], session: date, until: int = LAST_OPEN) -> dict[str, OpeningPrice]:
        """The prices to decide on for the opening auction, of stocks and ETFs alike: one call, at most ``OPENING``
        seconds. A name without an answer is missing, one without a pre-market trade has a NaN price, and one whose bar
        does not fit the market of now says so in ``doubtful``. Raises :class:`Stale` while SPY has no bar from
        09:20 or later. ``until``: bars that start before 09:30 + this; later than 09:25 only for news of these minutes.

        The snapshot holds each name's last minute bar, the same that the bars' own address gives (55 of 55 names on
        2026-12-23, 15 of them with pre-market bars). Only names it cannot answer are asked for one by one: those with
        a newer bar already, and the doubtful ones, for a second opinion.

        Once the session has begun, the market of now says nothing about a price of before it, and none is doubtful."""
        symbols = set(symbols)
        began, back = time.monotonic(), self._by_ticker({*symbols, "SPY"})
        end, over = prices._cut(session, until), now() >= prices._cut(session, 0)
        try:
            board = self.snapshot(SAME, OPENING * 2 / 3)  # the rest of the time is enough for 500 names
            if board.age > RECENT and not over:  # it stands still: a bar that fits its quote proves nothing
                raise Stale(f"the market's snapshot is {board.age:.0f} s old")
            snaps = board.names
        except Exception as e:  # noqa: BLE001 - then every name is asked for, and all are doubtful
            log.error("opening: no snapshot: %s: %s", type(e).__name__, e)
            snaps = {}
        out: dict[str, OpeningPrice] = {}
        for s in back.values():
            if (x := snaps.get(s)) and not (x.bar and x.bar.start >= end):
                bar = prices.Price(x.bar.close, x.bar.start + prices.MINUTE) if x.bar else prices.Price(math.nan, None)
                out[s] = prices.opening_price(bar, x, end)
        ask = [t for t, s in back.items() if s not in out or out[s].doubtful]
        for t, bar in prices.premarket_last(ask, session, until, OPENING - (time.monotonic() - began)).items():
            s = back[t]
            if s not in out or (bar.at and (out[s].at is None or bar.at >= out[s].at)):
                out[s] = prices.opening_price(bar, snaps.get(s), end)
        spy = out.get("SPY")
        if not (spy and spy.at and spy.at > prices._cut(session, LAST_OPEN) - FROM):
            raise Stale(f"SPY's last pre-market bar ended at {spy.at.astimezone(NY):%H:%M}" if spy and spy.at
                        else "no pre-market bar of SPY")  # fmt: skip
        return {s: replace(o, doubtful="") if over else o for s, o in out.items() if s in symbols}

    # ------------------------------------------------------------------- volume

    def recent_volume(self, symbol: str, at: datetime) -> float:
        """Shares a minute over the last half hour of the session; 0: it did not trade. Raises if that is not known: a
        minute without a bar can also be a bar that did not come."""
        at = at.astimezone(NY)
        a = max(at - timedelta(minutes=30), at.replace(hour=9, minute=31, second=0, microsecond=0))  # not the auction
        if at <= a:
            return 0.0  # there was no such minute yet, and Massive refuses to be asked for one
        got = prices.minute_volume(self.ticker.get(symbol, symbol), a, at)
        last = max(got, default=a - prices.MINUTE)
        if at - last > QUIET:
            b = self.snapshot(RECENT)
            x = b.names.get(symbol)
            if x is None or b.age > RECENT or (x.bar and last < x.bar.start < at):
                raise LookupError(f"the volume of {symbol} is not known since {last.astimezone(NY):%H:%M}")
        return sum(got.values()) / max((at - a).total_seconds() / 60, 1.0)

    # ------------------------------------------------------------------- the simulated broker

    def price(self, symbol: str) -> float:
        """For the simulated broker, which asks for one name at a time: all it asked for at once. It raises while the
        prices are old, so that nothing fills at them."""
        if symbol not in self._simulated or time.monotonic() - self._simulated_at > EVERY:
            self._simulated = self._simulated | {symbol}
            self.latest(self._simulated)
            self._simulated_at = time.monotonic()
        if self.warning:
            raise ConnectionError(self.warning)
        return self._prices[symbol][0]


def check() -> None:
    """Times and gaps of the calls above, now. No order, no decision."""
    from . import norms

    session = now().astimezone(NY).date()
    names = norms.load(session)
    m, members = Market(names), [n.symbol for n in names.values() if n.member]
    print(f"{now().astimezone(NY):%H:%M:%S} New York, {len(members)} names")
    for _ in range(3):
        t = time.monotonic()
        b = m.snapshot()
        print(f"snapshot: {time.monotonic() - t:.2f} s, {len(b.names)} of {len(names)} names, {b.age:.1f} s old")
    if now() < prices._cut(session, LAST_OPEN):
        return print("the prices of the opening can be had from 09:25 on")
    t = time.monotonic()
    got = m.opening(members, session)
    print(f"opening: {time.monotonic() - t:.2f} s, {len(got)} names, "
          f"{sum(math.isnan(o.price) for o in got.values())} without a trade")  # fmt: skip
    odd = {s: o.doubtful for s, o in got.items() if o.doubtful}
    print(f"doubtful: {len(odd)}", *(f"  {s}: {why}" for s, why in list(odd.items())[:20]), sep="\n")
    some = members[::20]
    bars = prices.premarket_last([m.ticker[s] for s in some], session)
    same = [got[s].at == b.at for s in some if s in got and (b := bars.get(m.ticker[s]))]
    print(f"the same bar from the bars' own address: {sum(same)} of {len(same)}")
    age = [(now() - q[2]).total_seconds() for s in members if (q := m.seen(s))]
    print(f"quotes: median age {statistics.median(age):.1f} s, largest {max(age):.0f} s")


if __name__ == "__main__":
    check()
