"""The strategy as the engine sees it: joins feeds, norms, links and prices to the rules, and says what they decide now.

Every rule is asked on its own. One that lacks a feed, a price or a file is named in ``Found.waits`` and does not hold up the
others; if it fails, only its own trades are off. Nothing here knows of orders, sizes or the broker.

**The opening.** All trades of the auction are decided together at 09:25 by the last prices before it, which are then kept:
asked again, a rule gives the same decisions and only adds what later news bring. A name with news after 09:24 is judged by its
price of now. These decisions carry ``late`` in their inputs, since research has none like them.

ST-02 looks at the twenty deepest gaps of 1,500 names. Only those are asked for their price before 09:25 that can be among them
by their quote of now: see ``_shallow``.

**The session.** EV110, EV34, and SH-02 and LD-12, for which ``scan.py`` watches the whole market.

**The closing auction** is decided at 15:40 by the last prices before it, which are kept too.
"""

from __future__ import annotations

import logging
import math
from collections.abc import Callable, Iterable, Mapping, Sequence
from datetime import date, datetime, timedelta

from . import (
    decide,
    decide_events,
    decide_market,
    decide_news,
    decide_peers,
    facts,
    facts_reports,
    facts_tables,
    flow,
    links,
)
from .decide_news import Decided, Need, News, Stale
from .decide_peers import Morning
from .desk import Desk
from .engine import Found, window
from .evening import Evenings
from .facts_tables import Tables
from .feeds import Filings, Papers, Stories
from .flow import Flow
from .journal import Lot
from .market import Market
from .market import Stale as OldPrices
from .model import LAST_OPEN, Decision, Norm, minute_known
from .scan import Scanner
from .settings import ETFS, NY

log = logging.getLogger(__name__)

LATEST = -2  # 09:28: news published by 09:27:00 still count for the opening
ROUNDS = 4  # of asking for prices that the answer to the last ones made necessary
QUOTE_AGE = timedelta(minutes=3)  # of a stock that is about to be traded in the session: older in a halt
AT_BELL = 5  # minutes after the bell in which the volume so far says little: a normal minute of the day counts
CALLS = timedelta(days=60)  # LW-01: a call was announced in this time
MINUTES = 3  # over which an order at the market may take its share of the volume
PEERS = ("LL25", "LL21", "L-04")
NOTHING = Tables()  # no table of the event trades
NO_FLOW = Flow()
MOVED = 0.015  # ST-02: by so much, of its price, a quote of now may differ from the last price before 09:25
SPREAD = 0.03  # a wider quote says nothing,
NIGHT_QUOTE = timedelta(hours=1)  # nor does one from long before the bell
EDGE = {"EV111": 23.0, "EV39": 31.0, "EV110": 40.0}  # gross bp of a trade, roughly: by it the most valuable orders go first


class Strategy:
    def __init__(self, names: Mapping[str, Norm], by_cik: Mapping[str, list[Norm]], session: date, days: Sequence[date],
                 market: Market, weight: Mapping[str, float], filings: Filings, stories: Stories,
                 evenings: Evenings | None = None, linked: links.Links | None = None, tables: Tables = NOTHING,
                 papers: Papers | None = None, traded: Flow = NO_FLOW, scanner: Scanner | None = None) -> None:  # fmt: skip
        """``days``: sessions in a row that end with ``session``."""
        self.names, self.by_cik, self.today, self.days, self.market = names, by_cik, session, list(days), market
        self.weight, self.filings, self.stories, self.evenings, self.links = weight, filings, stories, evenings, linked
        self.tables, self.papers, self.flow, self.scanner = tables, papers, traded, scanner
        self.norm = {n.symbol: n for n in names.values()}
        self.etf = {n.ticker: n for n in names.values() if n.ticker in ETFS and not n.member}
        self.desk = Desk(stories, names, self.etf, self.days)
        self.bell = datetime(session.year, session.month, session.day, 9, 30, tzinfo=NY)
        self.known: Callable[[str], bool] = lambda decision_id: False  # the engine puts the journal's here
        self.remarks: list[str] = list(linked.alerts) if linked else []  # to be told once
        self.owns = {c: [n.security_id for n in x] for c, x in by_cik.items()}  # securities by company
        self._last: dict[str, float] = {}  # prices before 09:25, for the whole morning
        self._end: dict[str, float] = {}  # and those before 15:40
        self._gaps: Decided | None = None  # ST-02, once it is decided
        self._doubt: dict[str, str] = {}
        self._given: dict[str, Decision] = {}

    def check(self, at: datetime) -> str:
        """What is wrong with the feeds and the prices now, "" if nothing."""
        return "; ".join(filter(None, (*(x.check(at) for x in (self.filings, self.stories, self.papers, self.scanner) if x), self.market.warning)))

    def close(self) -> None:
        for x in (self.filings, self.stories, self.papers, self.scanner, self.evenings):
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
            "EV129": lambda: self._coverage(until),
            "UD-03": lambda: self._pinned(until),
            "ST-02": self._deepest,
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
        # as in the backtest, a dividend change of the night has its share of the money, though it is bought after the bell
        x.later = [d for d in self._try(x, "EV34", lambda: self._dividends(LAST_OPEN)) or () if d.symbol in self.norm]
        return x

    def _ask(self, x: Found, need: set[str], new: set[str], now_: dict[str, float], until: int) -> bool:
        """Prices for the rules. False: there is nothing more to be had now. For news after 09:24 it is the quote of now, for the
        last bar can be from before them; the last bar only where there is no quote."""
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
        self._doubt = {s: p.doubtful for s, p in (cur | got).items() if p.doubtful}
        fine = {s: p.price for s, p in got.items() if not p.doubtful}
        self._last |= fine
        now_ |= (more := {s: p.quote if math.isfinite(p.quote) else p.price for s, p in cur.items()
                         if math.isfinite(p.quote) or not p.doubtful})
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

    def _news(self, source: str = "") -> News:
        """The news since the previous close, complete until ``source`` was read, or all sources."""
        fresh = self.stories.fresh(source) if source else self.stories.fresh_at
        if fresh is None:
            raise Stale("the news have not been read yet")
        since = window(self.days[-2])
        return News(self.stories.events(since), since, fresh)

    def _coverage(self, until: int) -> Decided:
        """EV129."""
        if self.tables.brokers is None:
            return Decided([], set())
        return Decided(decide_events.coverage(self.days, self._news("articles"), self.names, self.tables.brokers, until), set())

    def _pinned(self, until: int) -> Decided:
        """UD-03."""
        if self.tables.pins is None:
            return Decided([], set())
        return decide_events.pinned(self.days, self._news(), self.names, self.tables.pins, self._last, until)

    def _deepest(self) -> Decided:
        """ST-02. News do not matter, so what was decided with all prices stays."""
        f = self.flow
        if f.share is None or f.listed is None:
            return Decided([], set())
        if self._gaps:
            return self._gaps
        x = decide_market.deepest(self.days, self.names, self._shallow() | self._last, f.share, f.listed)
        if not x.missing:
            self._gaps = x
        return x

    def _shallow(self) -> dict[str, float]:
        """Quotes of now of the names whose gap is so far from the deepest that another half percent would not matter. The line
        is drawn by twice as many names as the rule takes, for some of them have a quote and no trade."""
        gap = {}
        for n in self.names.values():
            bid, ask, when = self.market.seen(n.symbol) or (math.nan, math.nan, None)
            if n.member and when and timedelta(0) <= self.bell - when < NIGHT_QUOTE and 0 < bid <= ask <= (1 + SPREAD) * bid and n.pc > 0:
                gap[n.symbol] = (bid + ask) / 2 / n.pc - 1
        deep = sorted(gap.values())[: 2 * decide_market.DEEPEST]
        line = min([*deep[-1:], -decide_market.GAP]) + MOVED
        return {s: (1 + g) * self.norm[s].pc for s, g in gap.items() if g > line}

    # ------------------------------------------------------------------- the session

    def session_trades(self, x: Found, at: datetime) -> list[tuple[str, Decision]]:
        """All of the session until now, by trade."""
        t = math.floor((at - self.bell).total_seconds() / 60)
        rules = {
            "EV110": lambda: decide.insider_day(self.today, self.filings.events(window(self.days[-2])), self.by_cik),
            "EV34": lambda: self._dividends(t),
        }
        out = [(k, d) for k, rule in rules.items() for d in self._try(x, k, rule) or ()]
        if self.scanner is None:
            return out
        for k, rule in (("SH-02", self._falls), ("LD-12", self._risers)):
            if (got := self._try(x, k, lambda: rule(t))) is None:  # noqa: B023 - called at once
                continue
            out += [(k, d) for d in got.trades]
            if got.missing:
                x.waits[k] = self._why(got.missing)
                self.scanner.ask(got.missing)
        return out

    def _falls(self, t: int) -> Decided:
        """SH-02."""
        return decide_market.falls(self.days, self._news(), self.names, self.scanner.seen, t)

    def _risers(self, t: int) -> Decided:
        """LD-12."""
        if self.links is None or self.flow.listed is None:
            return Decided([], set())
        return decide_market.risers(self.days, self._news(), self.names, self.etf["SPY"], self.links.text, self.flow.listed,
                                    self.scanner.seen, t)  # fmt: skip

    def _dividends(self, t: int) -> list[Decision]:
        """EV34."""
        return decide_events.dividends(self.days, self._news("articles"), self.names, t)

    def _volume(self, n: Norm, at: datetime) -> float:
        """Shares of the minutes over which an order at the market is spread."""
        usual = n.adv / n.pc / 390 if at - self.bell < timedelta(minutes=AT_BELL) else 0.0
        return MINUTES * max(usual, self.market.recent_volume(n.symbol, at))

    def session(self, at: datetime) -> Found:
        x, t = Found(), (at - self.bell).total_seconds() / 60
        ds = [(k, d) for k, d in self.session_trades(x, at) if d.t <= t and not self.known(d.id)]
        if not ds:
            return x
        price = self.market.latest({d.symbol for _, d in ds})
        for trade, d in ds:
            p, when = price.get(d.symbol, (math.nan, None))
            if when is None or at - when > QUOTE_AGE:
                x.waits[d.id] = "no price of now" + (f", {self.market.warning}" if self.market.warning else ": a halt?")
                continue
            try:
                x.volume[d.symbol] = self._volume(self.norm[d.symbol], at)
            except Exception as e:  # noqa: BLE001 - asked again in the next round
                x.waits[d.id] = f"volume: {type(e).__name__}: {e}"
                continue
            self._offer(x, trade, d, p)
        return x

    # ------------------------------------------------------------------- the closing auction

    def closing(self, at: datetime) -> Found:
        """LW-01 and FI-13. A filing that is listed but not read yet is waited for; when the engine cannot wait any longer, it
        takes what there is."""
        x = Found()
        if self.papers is None:
            return x
        unread, decided = self.papers.unread, []
        for trade, rule, report in (("LW-01", self._last_word, False), ("FI-13", self._late_table, True)):
            if (got := self._try(x, trade, rule)) is None:
                continue
            decided += [(trade, d) for d in got.trades]
            if got.missing:
                x.waits[trade] = self._why(got.missing)
            elif n := len({c for c, r in unread if (report or not r) and c in self.owns}):
                x.waits[trade] = f"filings of {n} companies are not read yet"
        for trade, d in decided:
            self._offer(x, trade, d, self._end.get(d.symbol) or math.nan)
        return x

    def _last_word(self) -> Decided:
        """LW-01: asks for its prices itself."""
        news, calls = self._news(), {}
        self._read_by(decide_events.AT_CLOSE)
        for r in self.papers.releases:
            if self.bell - r.at <= CALLS:
                for i in self.owns.get(r.cik, ()):
                    calls.setdefault(i, []).append(r)
        for _ in range(2):
            got = decide_events.last_word(self.days, news, self.names, self.etf, calls, self._end)
            need = {n.symbol for n in got.missing if n.what == "current"} - self._end.keys()
            if not need:
                break
            for s, (p, when) in self.market.latest(need).items():
                if not self.market.warning:
                    self._end[s] = p if when >= self.bell else math.nan  # not traded today
        return got

    def _late_table(self) -> Decided:
        """FI-13."""
        self._read_by(decide_events.READ)
        since = window(self.days[-2])
        events = facts_reports.late_events(self.papers.reports, self.papers.releases, self.owns)
        news = News([e for e in events if e.at > since], since, self.papers.fresh_at)
        return Decided(decide_events.late_table(self.days, news, self.names), set())

    def _read_by(self, t: int) -> None:
        if (fresh := self.papers.fresh_at) is None or minute_known(fresh, self.today) < t:
            raise Stale(f"releases and reports read until {fresh and fresh.astimezone(NY):%H:%M:%S}" if fresh
                        else "releases and reports have not been read yet")  # fmt: skip

    def leaving(self, lots: list[Lot], at: datetime) -> set[str]:
        """LD-12 leaves when there is news on its stock."""
        since, t = window(self.days[-2]), math.floor((at - self.bell).total_seconds() / 60)
        return decide_market.leaving(self.days, self.stories.events(since), self.names, lots, t)

    # ------------------------------------------------------------------- after the close

    def missed(self, at: datetime) -> list[tuple[Decision, str]]:
        """What the rules say with all that is known now, and did not say in time."""
        why = "its news or its price came too late"
        x = self._opening(LAST_OPEN, at)
        end = self.closing(at)
        ds = [*x.trades, *(d for _, d in self.session_trades(x, at)), *end.trades]
        if waits := x.waits | end.waits:
            log.warning("what else was missed is not known: %s", waits)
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
          weight: Mapping[str, float], early: bool = False) -> Strategy:  # fmt: skip
    """The feeds begin to read at once, each in its thread. A file that is not there switches off the trades that need it.
    ``early``: the session closes at 13:00 and opens nothing, so the market is not scanned."""
    days = [d for d in sorted(days) if d <= session]
    off = []
    try:
        linked = links.load(session)
    except Exception as e:  # noqa: BLE001 - the other trades go on
        log.exception("links")
        linked, off = None, [f"no LL25, LL21, L-04, LD-12: {e}"]
    tables, traded = facts_tables.load(session), flow.load(session)
    paid = {} if tables.paid is None else {"paid": facts.paid_by(tables.paid)}
    stories = Stories(window(days[-3]), window(days[-2 - decide_news.REPORTED]), dict(names), dict(by_cik), days, **paid)
    s = Strategy(names, by_cik, session, days, market, weight, Filings(window(days[-2]), days), stories,
                 Evenings(names.values(), days[-2]) if linked else None, linked, tables,
                 Papers(window(days[-2]), by_cik, stories) if tables.papers else None, traded)  # fmt: skip
    if not early:
        s.scanner = Scanner(market, names, s.etf["SPY"], session)
    s.remarks += [*off, *tables.remarks, *traded.remarks]
    return s


