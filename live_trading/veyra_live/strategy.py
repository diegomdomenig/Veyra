"""The strategy as the engine sees it: joins feeds, norms, links and prices to the rules, and says what they decide now.

Every rule is asked on its own. One that lacks a feed, a price or a file is named in ``Found.waits`` and does not hold up the
others; if it fails, only its own trades are off. Nothing here knows of orders, sizes or the broker.

**The opening.** All trades of the auction are decided together at 09:25 by the last prices before it, which are then kept:
asked again, a rule gives the same decisions and only adds what later news bring. A name with news after 09:24 is judged by its
price of now. These decisions carry ``late`` in their inputs, since research has none like them.
"""

from __future__ import annotations

import logging
import math
from collections.abc import Callable, Iterable, Mapping, Sequence
from datetime import date, datetime, timedelta

from . import decide, decide_news, decide_peers, links
from .decide_news import Decided, Need, News, Stale
from .decide_peers import Morning
from .desk import Desk
from .engine import Found, window
from .evening import Evenings
from .feeds import Filings, Stories
from .journal import Lot
from .market import Market
from .market import Stale as OldPrices
from .model import LAST_OPEN, Decision, Norm, minute_known
from .settings import ETFS, NY

log = logging.getLogger(__name__)

LATEST = -2  # 09:28: news published by 09:27:00 still count for the opening
ROUNDS = 4  # of asking for prices that the answer to the last ones made necessary
QUOTE_AGE = timedelta(minutes=3)  # of a stock that is about to be traded in the session: older in a halt
MINUTES = 3  # over which an order at the market may take its share of the volume
PEERS = ("LL25", "LL21", "L-04")
EDGE = {"EV111": 23.0, "EV39": 31.0, "EV110": 40.0}  # gross bp of a trade, roughly: by it the most valuable orders go first


class Strategy:
    def __init__(self, names: Mapping[str, Norm], by_cik: Mapping[str, list[Norm]], session: date, days: Sequence[date],
                 market: Market, weight: Mapping[str, float], filings: Filings, stories: Stories,
                 evenings: Evenings | None = None, linked: links.Links | None = None) -> None:  # fmt: skip
        """``days``: sessions in a row that end with ``session``."""
        self.names, self.by_cik, self.today, self.days, self.market = names, by_cik, session, list(days), market
        self.weight, self.filings, self.stories, self.evenings, self.links = weight, filings, stories, evenings, linked
        self.norm = {n.symbol: n for n in names.values()}
        self.etf = {n.ticker: n for n in names.values() if n.ticker in ETFS and not n.member}
        self.desk = Desk(stories, names, self.etf, self.days)
        self.bell = datetime(session.year, session.month, session.day, 9, 30, tzinfo=NY)
        self.known: Callable[[str], bool] = lambda decision_id: False  # the engine puts the journal's here
        self.remarks: list[str] = list(linked.alerts) if linked else []  # to be told once
        self._last: dict[str, float] = {}  # prices before 09:25, for the whole morning
        self._doubt: dict[str, str] = {}
        self._given: dict[str, Decision] = {}

    def check(self, at: datetime) -> str:
        """What is wrong with the feeds and the prices now, "" if nothing."""
        return "; ".join(filter(None, (self.filings.check(at), self.stories.check(at), self.market.warning)))

    def close(self) -> None:
        for x in (self.filings, self.stories, self.evenings):
            if x:
                x.close()

    # ------------------------------------------------------------------- the opening auction

    def opening(self, at: datetime) -> Found:
        fresh = self.stories.fresh_at
        until = min(max(minute_known(fresh, self.today), LAST_OPEN), LATEST) if fresh else LAST_OPEN
        return self._opening(until, at)

    def _opening(self, until: int, at: datetime) -> Found:
        x, now_ = Found(), {}  # prices of now, for what news after 09:24 have moved
        rules = {
            "EV111": lambda: self._insiders(until, now_),
            "EV39": lambda: self.desk.decide(self._last, until, now_),
            "/".join(PEERS): lambda: self._peers(until, now_),
        }
        found: dict[str, list[Decision]] = {}
        for _ in range(ROUNDS):
            x.waits, need, new = {}, set(), set()
            for trade, rule in rules.items():
                if (got := self._try(x, trade, rule)) is None:
                    continue
                found[trade] = got.trades
                need |= {n.symbol for n in got.missing if n.what == "last"}
                new |= {n.symbol for n in got.missing if n.what == "current"}
                if got.missing:
                    x.waits[trade] = self._why(got.missing)
            if not (need or new) or not self._ask(x, need, new, now_, until):
                break
        for trade, ds in found.items():
            for d in ds:
                self._offer(x, trade, d, self._last.get(d.symbol, math.nan))
        return x

    def _ask(self, x: Found, need: set[str], new: set[str], now_: dict[str, float], until: int) -> bool:
        """Prices for the rules. False: there is nothing more to be had now."""
        try:
            got = self.market.opening(need, self.today) if need else {}
            cur = self.market.opening(new, self.today, until) if new else {}
        except OldPrices as e:
            x.waits["prices"] = str(e)
            return False
        except Exception as e:  # noqa: BLE001 - asked again in the next round
            log.exception("prices")
            x.waits["prices"] = f"{type(e).__name__}: {e}"
            return False
        self._doubt = {s: p.doubtful for s, p in (got | cur).items() if p.doubtful}
        fine = {s: p.price for s, p in got.items() if not p.doubtful}
        self._last |= fine
        now_ |= (more := {s: p.price for s, p in cur.items() if not p.doubtful})
        return bool(fine or more)

    def _why(self, missing: set[Need]) -> str:
        some = ", ".join(sorted(f"{n.what} {n.symbol}" for n in missing)[:5])
        some += f" and {len(missing) - 5} more" if len(missing) > 5 else ""
        doubt = "; ".join(f"{s}: {self._doubt[s]}" for s in sorted({n.symbol for n in missing} & self._doubt.keys())[:3])
        return f"no {some}" + (f" ({doubt})" if doubt else "")

    def _insiders(self, until: int, now_: Mapping[str, float]) -> Decided:
        """EV111. Without a price it takes a name; so one that was not asked for, or did not answer, must wait."""
        events, out = self.filings.events(window(self.days[-2])), Decided([], set())
        for what, prices in (("last", self._last), ("current", now_)):
            for p in ({}, prices):
                for d in decide.insider_open(self.today, events, self.by_cik, self.etf, p, until):
                    lack = {Need(what, s) for s in (d.symbol, d.hedge, "SPY") if s not in prices}
                    if d.inputs.get("late", False) != (what == "current"):
                        continue
                    if lack:
                        out.missing.update(lack)
                    elif p is prices:
                        out.trades.append(d)
        return out

    def _peers(self, until: int, now_: Mapping[str, float]) -> Decided:
        """LL25, LL21, L-04."""
        if self.links is None:
            return Decided([], set())
        fresh = self.stories.fresh_at
        if fresh is None:
            raise Stale("the news have not been read yet")
        evening = {}
        try:
            board = self.market.snapshot(60).names if self.evenings else {}
            evening = self.evenings.of({s: q.before for s, q in board.items() if q.before > 0}) if board else {}
        except Exception as e:  # noqa: BLE001 - only LL21 needs it, and says so
            log.error("evenings: %s: %s", type(e).__name__, e)
        since = window(self.days[-3])
        made = [d for d in self._given.values() if d.trade in PEERS and self.known(d.id)]
        m = Morning(self.days, News(self.stories.events(since), since, fresh), self.names, self.etf["SPY"], self.links,
                    self._last, evening, until, now_)  # fmt: skip
        return decide_peers.decide(m, made)

    # ------------------------------------------------------------------- the session

    def session_trades(self, at: datetime) -> dict[str, list[Decision]]:
        return {"EV110": decide.insider_day(self.today, self.filings.events(window(self.days[-2])), self.by_cik)}

    def session(self, at: datetime) -> Found:
        x, t = Found(), (at - self.bell).total_seconds() / 60
        ds = [(k, d) for k, v in self.session_trades(at).items() for d in v if d.t <= t and not self.known(d.id)]
        if not ds:
            return x
        price = self.market.latest({d.symbol for _, d in ds})
        for trade, d in ds:
            p, when = price.get(d.symbol, (math.nan, None))
            if when is None or at - when > QUOTE_AGE:
                x.waits[d.id] = "no price of now" + (f", {self.market.warning}" if self.market.warning else ": a halt?")
                continue
            try:
                x.volume[d.symbol] = MINUTES * self.market.recent_volume(d.symbol, at)
            except Exception as e:  # noqa: BLE001 - asked again in the next round
                x.waits[d.id] = f"volume: {type(e).__name__}: {e}"
                continue
            self._offer(x, trade, d, p)
        return x

    # ------------------------------------------------------------------- the closing auction

    def closing(self, at: datetime) -> Found:
        return Found()

    def leaving(self, lots: list[Lot], at: datetime) -> set[str]:
        """No trade of today's list leaves on an event."""
        return set()

    # ------------------------------------------------------------------- after the close

    def missed(self, at: datetime) -> list[tuple[Decision, str]]:
        """What the rules say with all that is known now, and did not say in time."""
        why = "its news or its price came too late"
        x = self._opening(LAST_OPEN, at)
        ds = [*x.trades, *(d for v in self.session_trades(at).values() for d in v)]
        return [(d, why) for d in ds if not self.known(d.id)]

    # ------------------------------------------------------------------- shared steps

    def _try(self, x: Found, trade: str, rule: Callable):
        try:
            return rule()
        except Stale as e:
            x.waits[trade] = str(e)
        except Exception as e:  # noqa: BLE001 - the other trades go on
            log.exception(trade)
            x.waits[trade] = f"{type(e).__name__}: {e}"
        return None

    def _about(self, n: Norm) -> float:
        """The price a quiet night would give, moved into the quote of now: one far away shows that a split was missed."""
        bid, ask, _ = self.market.seen(n.symbol) or (math.nan, math.nan, None)
        p = max(n.pc, bid) if bid > 0 else n.pc
        return min(p, ask) if ask > 0 else p

    def _offer(self, x: Found, trade: str, d: Decision, price: float) -> None:
        """Hand a decision over with the price for its size and the volume; a short that Rule 201 forbids is skipped."""
        n = self.norm[d.symbol]
        if d.side < 0 and not self.known(d.id):
            bar = self.market.barred(d.symbol)
            if bar is None:
                x.waits[trade] = f"is {d.symbol} open to shorts?"
                return
            if bar:
                x.skipped.append((d, "Rule 201: it fell 10%"))
                return
        d.inputs.setdefault("edge", EDGE.get(d.trade, 0.0))
        x.price[d.symbol] = price if math.isfinite(price) else self._about(n)
        if d.entry != "market":
            x.volume[d.symbol] = n.open_vol20 if d.entry == "open" else n.close_vol20
        self._given[d.id] = d
        x.trades.append(d)


def start(names: Mapping[str, Norm], by_cik: Mapping[str, list[Norm]], session: date, days: Iterable[date], market: Market,
          weight: Mapping[str, float]) -> Strategy:  # fmt: skip
    """The feeds begin to read at once, each in its thread. A file that is not there switches off the trades that need it."""
    days = [d for d in sorted(days) if d <= session]
    off = []
    try:
        linked = links.load(session)
    except Exception as e:  # noqa: BLE001 - the other trades go on
        log.exception("links")
        linked, off = None, [f"no LL25, LL21, L-04: {e}"]
    s = Strategy(names, by_cik, session, days, market, weight, Filings(window(days[-2]), days),
                 Stories(window(days[-3]), window(days[-2 - decide_news.REPORTED]), dict(names), dict(by_cik), days),
                 Evenings(names.values(), days[-2]) if linked else None, linked)  # fmt: skip
    s.remarks += off
    return s


