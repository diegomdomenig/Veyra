"""What our own system says the trades should have made, against what the paper account really made with them.

``python -m veyra_live.compare [--session D | --since D] [--out FOLDER]`` writes a page (``D.md``), one row per lot
(``lots.parquet``) and prints one line for the phone. It reads the journal without ever writing to it. A *lot* is one exit of one decision.

**Model**: the shares the lot wanted, priced as research's engine prices them (``research/intraday/r3.py``), from Massive's tape:

- entry "open": the opening auction of the listing exchange, the hedge in its own opening auction. With a limit only if the auction was strictly
  better than the limit; the hedge then trades in the minute after the stock's auction printed (at the latest in the next one with a trade);
- entry "market": the average price (VWAP) of the 3 minutes from the decision, or from 09:30 for an earlier one; the hedge in the same minutes;
- entry "close": the closing auction, the hedge at its own;
- exit: the closing auction, the opening auction, or the 3 minutes from the minute of the event; the hedge at the same moment.

A stock without an opening auction, or without a trade in those minutes, is not traded by the model, as in research. The hedge is ``ratio`` dollars
for a dollar of stock, set once. Splits and dividends count.

**Paper**: the fills in the journal, shared out over the lots as the journal does it. The hedge ETFs are bought net for all lots, so a lot's own hedge
is valued at its target: from the ETF's price written down with it to the price at which that ETF was really traded when the lot left (without such a
trade: the ETF's price of that minute). What the real ETF orders made beyond that is the *hedge remainder*; stray shares that belong to no trade have
a line of their own. Lots + remainder + stray shares = the account's result from its fills, to the cent (``Result.account`` is computed on its own).

**Difference** (paper - model) in four parts that add up, with f shares filled of w wanted, m of the model (w or 0), side s:

- entry: s f (model's entry - ours); exit: s f (our exit - the model's);
- shares: (f - m) / w x what the model makes on w shares with their hedge;
- hedge: our hedge - f / w x the model's hedge of w shares.

A price that cannot be had makes the lot *unknown*: it is listed and counted, and in no sum."""

from __future__ import annotations

import argparse
import logging
import math
import re
import sqlite3
import threading
import time
from collections import Counter, defaultdict
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from datetime import time as clock
from pathlib import Path

import httpx
import polars as pl

from . import norms, prices, sessions
from .journal import FIX, HEDGE, SPLIT, share_out
from .model import LAST_OPEN, now
from .report import _table
from .settings import LIVE, NY

log = logging.getLogger("veyra_live")

THREADS = 4  # requests at a time
WIDTH = 3  # minutes of an order at the market in research (``Spec.width``)
FINAL = timedelta(minutes=15)  # after the close: then the closing auctions are on the tape
COMES = timedelta(minutes=1)  # after its end a minute's bar needs a moment
BEFORE, AFTER = timedelta(minutes=4), timedelta(minutes=5)  # around a lot's exit: the ETF orders that took its hedge off
HEDGE_OUT = 387  # 15:57, when the hedges of the closing auction go (``TIMES.hedges_close``)

# Research's costs one way, in bp: ``costs.CostModel`` as ``r3.Spec`` uses it. In auctions 1.0 and fees of 0.2; at the market half the spread, the
# impact 0.5 x volatility x sqrt($25,000 / the day's dollars) and the fees; short over night 0.5% a year (``borrow.GC_RATE``).
AUCTION, FEE, IMPACT, NOTIONAL, BORROW = 1.0, 0.2, 0.5, 25_000.0, 0.005
AUCTION_CAP, MINUTE_CAP = 0.05, 0.10  # of the auction, of the minutes: more than that research would not have traded
RANKS = 100, 300, 600, 1000, 1500
# Half the spread by rank and half hour: medians of research's table of 2023 (``r3/hs/2023.npy``, model "quote2"), its last year. Research takes each
# stock's own; that needs its minute bars of the month before, which the live program does not keep.
SPREAD = (
    (3.7, 1.9, 1.4, 1.3, 1.2, 1.2, 1.2, 1.1, 1.1, 1.1, 1.0, 0.9, 0.8),
    (5.1, 2.6, 1.9, 1.9, 1.7, 1.6, 1.6, 1.5, 1.5, 1.6, 1.4, 1.3, 1.2),
    (5.9, 3.0, 2.3, 2.3, 2.1, 2.0, 2.0, 1.9, 1.9, 1.9, 1.8, 1.6, 1.4),
    (7.8, 4.2, 3.4, 3.2, 3.0, 2.9, 2.9, 2.7, 2.7, 2.8, 2.5, 2.3, 2.1),
    (10.6, 6.0, 4.8, 4.7, 4.3, 4.2, 4.1, 4.0, 3.9, 4.0, 3.6, 3.3, 3.0),
    (16.1, 9.2, 7.6, 7.3, 6.9, 6.6, 6.6, 6.4, 6.3, 6.3, 5.9, 5.4, 4.7),
)
ETF_SPREAD = {"SPY": 0.2, "XLK": 0.4, "XLV": 0.4, "XLY": 0.4, "XLI": 0.5, "XLE": 0.6, "XLP": 0.6, "XLB": 0.6, "XOP": 0.6, "XLC": 0.7,
              "XLU": 0.7, "XBI": 0.8, "XLRE": 1.2, "XLF": 1.3}  # fmt: skip

OWN_REASON = re.compile(r"Rule 201")  # research leaves these out too
SCHEMA = {
    "lot": pl.String, "trade": pl.String, "symbol": pl.String, "side": pl.Int64, "session": pl.Date, "exit_session": pl.Date,
    "closed": pl.Date, "state": pl.String, "why": pl.String, "late": pl.Boolean, "wanted": pl.Int64, "filled": pl.Int64, "model_shares": pl.Int64,
    "model_entry": pl.Float64, "paper_entry": pl.Float64, "model_exit": pl.Float64, "paper_exit": pl.Float64,
    "model_stock": pl.Float64, "model_hedge": pl.Float64, "model": pl.Float64, "paper_stock": pl.Float64, "paper_hedge": pl.Float64,
    "paper": pl.Float64, "difference": pl.Float64, "entry": pl.Float64, "exit": pl.Float64, "shares": pl.Float64, "hedge": pl.Float64,
    "value": pl.Float64, "cost": pl.Float64, "over_cap": pl.Boolean,
}  # fmt: skip
PARTS = "entry", "exit", "shares", "hedge"
CLOSED, OPEN, NONE, UNKNOWN = "closed", "open", "neither", "unknown"


class Missing(Exception):
    """A price that is not to be had; the text says why."""


class NotYet(Missing):
    """Its moment has not come."""


@dataclass(frozen=True)
class Auction:
    price: float  # NaN: there was none
    shares: float = math.nan
    minute: int = 1  # after 09:30 by which it had printed


class Tape:
    """Massive's prices, each asked for once and kept in ``folder`` when it is final. The methods that begin with ``ask`` are the requests."""

    def __init__(self, folder: Path | None = None, within: float = math.inf, beat: Callable[[], object] = lambda: None) -> None:
        """``within``: seconds after which nothing is asked any more; ``beat``: called with every request."""
        self.at, self.end, self.beat = now().astimezone(NY), time.monotonic() + within, beat
        self.path = folder / "prices.parquet" if folder else None
        self.kept: dict[tuple, tuple[float, float, int]] = {}
        self._new = False
        self._memo: dict[tuple, object] = {}
        self._locks: dict[tuple, threading.Lock] = defaultdict(threading.Lock)
        self._lock = threading.Lock()
        if self.path and self.path.exists():
            self.kept = {tuple(r[:5]): tuple(r[5:]) for r in pl.read_parquet(self.path).iter_rows()}

    def save(self) -> None:
        if not (self.path and self._new):
            return
        rows = [(*k, *v) for k, v in sorted(self.kept.items())]
        names = ["what", "ticker", "day", "a", "width", "price", "shares", "minute"]
        tmp = self.path.with_suffix(".tmp")
        pl.DataFrame(rows, schema=names, orient="row", infer_schema_length=None).write_parquet(tmp)
        prices.swap(tmp, self.path)

    # ------------------------------------------------------------------- requests

    def ask_opening(self, ticker: str, day: date) -> Auction:
        if not (venue := prices._venue(ticker)):
            raise Missing(f"the exchange of {ticker} is unknown")
        o = prices._opening(ticker, day, venue)
        minute = math.ceil((o.at - self.bell(day)).total_seconds() / 60) if o.at else 1
        return Auction(o.price, o.shares, max(minute, 1))

    def ask_closing(self, ticker: str, day: date) -> float:
        """The price of the closing print of the listing exchange, else its official close; NaN without either."""
        if not (venue := prices._venue(ticker)):
            raise Missing(f"the exchange of {ticker} is unknown")
        a = int(self.shut(day).timestamp()) * 10**9
        rows = prices.get(f"/v3/trades/{ticker}", {"timestamp.gte": a, "timestamp.lt": a + 30 * 60 * 10**9, "order": "asc",
                                                   "limit": 50_000}).get("results") or []  # fmt: skip
        for codes in (norms.CLOSING_PRINT, norms.OFFICIAL_CLOSE):
            if own := [x for x in rows if x["exchange"] == venue and not x.get("correction") and codes & set(x.get("conditions") or ())]:
                return float(max(own, key=lambda x: x["size"])["price"])
        return math.nan

    def ask_minutes(self, ticker: str, day: date) -> dict[int, tuple[float, float]]:
        """Price and shares of every minute of the session with a trade, by minutes after 09:30. The price is research's
        (``bars.minute_price``): the bar's VWAP where it lies in the bar, else the mean of high, low and close."""
        a = int(self.bell(day).timestamp() * 1000)
        d = prices.get(f"/v2/aggs/ticker/{ticker}/range/1/minute/{a}/{a + self.length(day) * 60_000 - 1}",
                       {"adjusted": "false", "sort": "asc", "limit": 50_000})  # fmt: skip
        out = {}
        for x in d.get("results") or []:
            vw = x.get("vw") or 0.0
            ok = x["l"] * (1 - 1e-6) <= vw <= x["h"] * (1 + 1e-6)
            out[(x["t"] - a) // 60_000] = float(vw if ok else (x["h"] + x["l"] + x["c"]) / 3), float(x["v"])
        return out

    def ask_day(self, ticker: str, day: date) -> tuple[float, float]:
        """First and last price of the daily bar, as traded."""
        r = prices.get(f"/v2/aggs/ticker/{ticker}/range/1/day/{day}/{day}", {"adjusted": "false"}).get("results") or []
        return (float(r[0]["o"]), float(r[0]["c"])) if r else (math.nan, math.nan)

    def ask_actions(self, day: date) -> dict[str, tuple[float, float]]:
        """By ticker: new shares for an old one, and the dividend in dollars, that take effect on ``day``."""
        out: dict[str, tuple[float, float]] = {}
        for r in prices.pages("/stocks/v1/splits", {"execution_date": str(day), "limit": 5000}):
            out[r["ticker"]] = r["split_to"] / r["split_from"], 0.0
        for r in prices.pages("/stocks/v1/dividends", {"ex_dividend_date": str(day), "limit": 5000}):
            if r.get("currency") == "USD" and r.get("cash_amount"):
                k, d = out.get(r["ticker"], (1.0, 0.0))
                out[r["ticker"]] = k, d + float(r["cash_amount"])
        return out

    def ask_names(self, day: date) -> dict[str, dict]:
        """By symbol what the norms of ``day`` know: Massive's ticker, rank, volatility and dollar volume. {} without a file."""
        try:
            x = pl.read_parquet(norms.norms_path(day), columns=["symbol", "ticker", "rank", "sigma", "adv"])
        except (OSError, pl.exceptions.PolarsError):
            return {}
        return {r["symbol"]: r for r in x.iter_rows(named=True) if r["symbol"]}

    # ------------------------------------------------------------------- times

    @staticmethod
    def bell(day: date) -> datetime:
        return datetime.combine(day, clock(9, 30), tzinfo=NY)

    @staticmethod
    def shut(day: date) -> datetime:
        return (sessions.close(day) if sessions.known(day) else None) or datetime.combine(day, clock(16), tzinfo=NY)

    def length(self, day: date) -> int:
        """Minutes of the session."""
        return int((self.shut(day) - self.bell(day)).total_seconds() // 60)

    def over(self, day: date) -> bool:
        return self.at >= self.shut(day) + FINAL

    # ------------------------------------------------------------------- answers

    def _once(self, f: Callable, *key):
        """``f(*key)``, asked for once; a failure is a :class:`Missing`, the same for all who ask."""
        k = (f.__name__, *key)
        with self._lock:
            lock = self._locks[k]
        with lock:
            if k not in self._memo:
                try:
                    if time.monotonic() > self.end:
                        raise Missing("there was no time left to ask for the price")
                    self.beat()
                    self._memo[k] = f(*key)
                except Missing as e:
                    self._memo[k] = e
                except (OSError, httpx.HTTPError, httpx.InvalidURL, KeyError, TypeError, ValueError) as e:
                    log.warning("compare: %s: %s", k, type(e).__name__)
                    self._memo[k] = Missing(f"no answer for {key[0]} ({type(e).__name__})")
            x = self._memo[k]
        if isinstance(x, Missing):
            raise x
        return x

    def _keep(self, key: tuple, f: Callable[[], tuple[float, float, int]]) -> tuple[float, float, int]:
        if (x := self.kept.get(key)) is None:
            x = f()
            if self.over(key[2]) and (math.isfinite(x[0]) or key[2] < self.at.date()):
                with self._lock:
                    self.kept[key], self._new = x, True
        return x

    def opening(self, ticker: str, day: date) -> Auction:
        """The opening auction; a price of NaN when the day is over and there was none."""

        def f():
            if self.at < self.bell(day) + COMES:
                raise NotYet("the market is not open yet")
            o = self._once(self.ask_opening, ticker, day)
            if math.isnan(o.price) and not self.over(day):
                raise NotYet(f"{ticker} has not opened yet")
            return o.price, o.shares, o.minute

        return Auction(*self._keep(("open", ticker, day, 0, 0), f))

    def first(self, ticker: str, day: date) -> float:
        """The opening auction, else the first trade of the day: research's opening price where a position is held already."""
        p = self.opening(ticker, day).price
        return p if math.isfinite(p) else self._bar(ticker, day, 0)

    def close(self, ticker: str, day: date) -> float:
        """The closing auction, else the last price of the daily bar."""
        if not self.over(day):
            raise NotYet("the closing auction is not known yet")

        def f():
            p = self._once(self.ask_closing, ticker, day)
            return (p if math.isfinite(p) else self._bar(ticker, day, 1)), math.nan, 0

        return self._keep(("close", ticker, day, 0, 0), f)[0]

    def _bar(self, ticker: str, day: date, i: int) -> float:
        p = self._once(self.ask_day, ticker, day)[i]
        if not math.isfinite(p):
            raise Missing(f"{ticker} has no trade on {day}")
        return p

    def vwap(self, ticker: str, day: date, a: int, width: int = WIDTH, roll: bool = False) -> tuple[float, float]:
        """Price and shares of the minutes [a, a + width). ``roll``: without a trade there the next minute that has one. NaN: none."""
        a, end = max(a, 0), self.length(day)

        def f():
            if self.at < min(self.bell(day) + timedelta(minutes=a + width), self.shut(day)) + COMES:
                raise NotYet("its minutes have not passed yet")
            m = self._once(self.ask_minutes, ticker, day)
            x = [m[i] for i in range(a, min(a + width, end)) if i in m and m[i][1] > 0]
            if not x and roll:
                x = [m[i] for i in sorted(m) if a <= i < end and m[i][1] > 0][:1]
                if not x and not self.over(day):
                    raise NotYet(f"{ticker} has not traded since")
            n = sum(v for _, v in x)
            return (sum(p * v for p, v in x) / n if n else math.nan), n, 0

        return self._keep(("roll" if roll else "vwap", ticker, day, a, width), f)[:2]

    def mark(self, ticker: str, day: date) -> float:
        """What a share is worth at the end of ``day``, or now while it lasts."""
        if self.over(day):
            return self.close(ticker, day)
        if not (m := self._once(self.ask_minutes, ticker, day)):
            raise NotYet(f"{ticker} has not traded yet")
        return m[max(m)][0]

    def actions(self, ticker: str, day: date) -> tuple[float, float]:
        return self._once(self.ask_actions, day).get(ticker, (1.0, 0.0))

    def name(self, symbol: str, day: date) -> dict:
        return self._once(self.ask_names, day).get(symbol) or {"ticker": symbol, "rank": None, "sigma": None, "adv": None}


# --------------------------------------------------------------------------- the journal


@dataclass(frozen=True)
class Fill:
    """Shares of one lot in one order. ``price`` None: the order has none."""

    session: date
    at: datetime
    way: str  # in / out / split / hand: left without an order of ours
    qty: int  # for a split: what it added, signed
    price: float | None


@dataclass
class Records:
    """The journal as it was at one moment."""

    decisions: dict[str, dict]
    lots: dict[str, dict]
    orders: list[dict]
    parts: dict[str, dict[str, int]]
    hedges: dict[str, float]

    @property
    def days(self) -> list[date]:
        return sorted({x["session"] for x in (*self.decisions.values(), *self.orders)})


def read(path: Path) -> Records:
    """Everything, in one reading transaction: the session's program may be writing at the same time."""
    db = sqlite3.connect(f"{Path(path).resolve().as_uri()}?mode=ro", uri=True, isolation_level=None, timeout=10)
    db.row_factory = sqlite3.Row
    try:
        db.execute("begin")
        rows = {t: [dict(r) for r in db.execute(f"select * from {t}")] for t in ("decisions", "lots", "orders", "parts", "hedges")}
    finally:
        db.close()
    for r in (*rows["decisions"], *rows["orders"]):
        r["session"] = date.fromisoformat(r["session"])
    for r in rows["lots"]:
        r["exit_session"] = date.fromisoformat(r["exit_session"])
    parts: dict[str, dict[str, int]] = defaultdict(dict)
    for r in sorted(rows["parts"], key=lambda r: r["lot"]):  # the journal shares out in this order
        parts[r["order_id"]][r["lot"]] = r["qty"]
    orders = sorted((o for o in rows["orders"] if o["filled"]), key=lambda o: (o["made_at"], o["id"]))
    return Records({r["id"]: r for r in rows["decisions"]}, {r["id"]: r for r in rows["lots"]}, orders, dict(parts),
                   {r["lot"]: r["price"] for r in rows["hedges"]})  # fmt: skip


def _time(o: dict) -> datetime:
    return datetime.fromisoformat(o["filled_at"] or o["updated_at"] or o["made_at"]).astimezone(NY)


def fills(j: Records) -> dict[str, list[Fill]]:
    """By lot, as ``Journal.lots`` counts them."""
    out: dict[str, list[Fill]] = defaultdict(list)
    for o in j.orders:
        p = j.parts.get(o["id"], {})
        for (lot, _), n in zip(p.items(), share_out(o["filled"], list(p.values())) if p else (), strict=True):
            grows = o["side"] == j.lots[lot]["side"]
            if not n:
                continue
            if o["purpose"] == SPLIT:
                out[lot].append(Fill(o["session"], _time(o), "split", n if grows else -n, None))
            elif o["purpose"] == FIX:
                out[lot].append(Fill(o["session"], _time(o), "hand", -n if grows else n, None))
            else:
                out[lot].append(Fill(o["session"], _time(o), "in" if grows else "out", n, o["price"]))
    return out


# --------------------------------------------------------------------------- one lot


@dataclass
class Model:
    """Research's trade of a lot, for a share of the entry session."""

    trades: bool
    why: str = ""
    entry: float = math.nan
    exit: float = math.nan  # with splits and dividends since the entry
    hedge: float = 0.0  # return of the ETF
    done: bool = False
    over_cap: bool = False
    legs: tuple = ()  # minute of entry and exit, None in an auction, and the same of the hedge's entry: for the costs


class Compare:
    def __init__(self, j: Records, tape: Tape) -> None:
        self.j, self.tape, self.fills = j, tape, fills(j)
        self.etf_orders = [o for o in j.orders if o["purpose"] == HEDGE]

    def _days(self, a: date, z: date) -> list[date]:
        """The sessions after ``a`` until ``z``."""
        return [a + timedelta(days=i) for i in range(1, (z - a).days + 1)
                if (d := a + timedelta(days=i)).weekday() < 5 and (not sessions.known(d) or sessions.close(d))]  # fmt: skip

    def _worth(self, ticker: str, a: date, z: date, price: float) -> float:
        """What a share of session ``a`` is at ``price`` on session ``z``, with splits and dividends."""
        k, paid = 1.0, 0.0
        for d in self._days(a, z):
            ratio, dividend = self.tape.actions(ticker, d)
            paid, k = paid + k * dividend, k * ratio
        return price * k + paid

    def model(self, lot: dict, s: date) -> Model:
        """As of the end of session ``s``, or of now."""
        d, x = self.j.decisions[lot["decision"]], self.tape
        day, side, etf, lim = d["session"], lot["side"], lot["hedge"], lot["lim"]
        t = x.name(lot["symbol"], day)["ticker"]
        if lot["entry"] == "open":
            o = x.opening(t, day)
            if not (math.isfinite(o.price) and math.isfinite(o.shares)):
                return Model(False, "no opening auction")
            m = Model(True, entry=o.price, over_cap=lot["want"] > AUCTION_CAP * o.shares)
            start = None if lim is None else o.minute
            if lim is not None and not side * (lim - o.price) > 0:
                m.trades, m.why = False, "the auction was not better than the limit"
            h0 = lambda e: x.first(e, day) if lim is None else x.vwap(e, day, o.minute, 1, roll=True)[0]  # noqa: E731
            legs, held = (None, start), 1
        elif lot["entry"] == "close":
            m = Model(True, entry=x.close(t, day))
            h0 = lambda e: x.close(e, day)  # noqa: E731
            legs, held = (None, None), 0
        else:
            a = max(d["t"], 0)
            p, n = x.vwap(t, day, a)
            if not math.isfinite(p):
                return Model(False, "no trade in its three minutes")
            m = Model(True, entry=p, over_cap=lot["want"] > MINUTE_CAP * n)
            h0 = lambda e: x.vwap(e, day, a, roll=True)[0]  # noqa: E731
            legs, held = (a, a), a + WIDTH
        if not m.trades and not self._sum(lot, s)["in"]:
            return m  # neither has traded: no other price is needed

        out, at = lot["exit_session"], lot["exit_at"]
        if at is not None and at != LAST_OPEN and out == day:
            at = max(at, held)
        at = None if at is not None and at >= x.length(out) else at
        try:
            if out > s:
                raise NotYet
            if at is None:
                price = lambda e: x.close(e, out)  # noqa: E731
            elif at == LAST_OPEN:
                price = lambda e: x.first(e, out)  # noqa: E731
            else:
                p = x.vwap(t, out, at, roll=True)[0]
                gone = not math.isfinite(p)  # no trade any more: the closing auction
                price = (lambda e: x.close(e, out)) if gone else (lambda e: x.vwap(e, out, at, roll=True)[0])
            last, end, m.done = price(t), out, True
        except NotYet:
            end = min(s, x.at.date())
            price = lambda e: x.mark(e, end)  # noqa: E731
            last = price(t)
        m.exit = self._worth(t, day, end, last)
        if etf:
            e0, e1 = h0(etf), price(etf)
            if not (math.isfinite(e0) and math.isfinite(e1)):
                raise Missing(f"{etf} has no price at that moment")
            m.hedge = self._worth(etf, day, end, e1) / e0 - 1
        if not math.isfinite(m.exit):
            raise Missing(f"{t} has no price at its exit")
        m.legs = (legs[0], None if at == LAST_OPEN else at, legs[1])
        return m

    def _sum(self, lot: dict, s: date) -> dict:
        """What our fills until session ``s`` did with a lot."""
        x = dict.fromkeys(("in", "out", "split", "hand"), 0) | {"paid": 0.0, "got": 0.0, "bad": "", "last": None}
        for f in self.fills.get(lot["id"], ()):
            if f.session > s:
                continue
            x[f.way] += f.qty
            if f.way in ("in", "out"):
                if f.price is None:
                    x["bad"] = "a fill without a price"
                x["paid" if f.way == "in" else "got"] += f.qty * (f.price or 0.0)
            if f.way == "hand":
                x["bad"] = "it left without an order of ours, at a price we do not know"
                x["got"] += f.qty * self.anchor(lot["symbol"], f.session, f.at)
            if f.way in ("out", "hand"):
                x["last"] = f.session
        x["left"] = x["in"] + x["split"] - x["out"] - x["hand"]
        return x

    def anchor(self, symbol: str, day: date, at: datetime) -> float:
        """The market's price when shares came or went without an order of ours."""
        t, minute = self.tape.name(symbol, day)["ticker"], int((at - self.tape.bell(day)).total_seconds() // 60)
        if minute < 0:
            return self.tape.first(t, day)
        if minute >= self.tape.length(day):
            return self.tape.close(t, day)
        p = self.tape.vwap(t, day, minute, 1, roll=True)[0]
        return p if math.isfinite(p) else self.tape.close(t, day)

    def _hedge_exit(self, etf: str, at: datetime) -> tuple[float, date]:
        """At what price the ETF was traded when a lot left at ``at``."""
        near = [o for o in self.etf_orders if o["symbol"] == etf and o["price"] and at - BEFORE <= _time(o) <= at + AFTER]
        if n := sum(o["filled"] for o in near):
            return sum(o["filled"] * o["price"] for o in near) / n, at.date()
        day, minute = at.date(), int((at - self.tape.bell(at.date())).total_seconds() // 60)
        last = self.tape.length(day) - (390 - HEDGE_OUT)
        p = self.tape.vwap(etf, day, min(max(minute, 0), last), 1, roll=True)[0]
        if not math.isfinite(p):
            raise Missing(f"{etf} has no price at that moment")
        return p, day

    def paper(self, lot: dict, x: dict, s: date) -> tuple[float, float, float]:
        """Result of the stock, of the lot's own hedge, and what a share of the entry session brought."""
        day, end = self.j.decisions[lot["decision"]]["session"], min(s, self.tape.at.date())
        t = self.tape.name(lot["symbol"], day)["ticker"]
        got = x["got"] + (x["left"] * self.tape.mark(t, end) if x["left"] else 0.0)
        for d in self._days(day, min(end, x["last"] or end) if not x["left"] else end):
            if (paid := self.tape.actions(t, d)[1]) and (had := self._sum(lot, d - timedelta(days=1))["left"]):
                got += had * paid
        stock, hedge, etf = lot["side"] * (got - x["paid"]), 0.0, lot["hedge"]
        if etf and (p0 := self.j.hedges.get(lot["id"])):
            for o in self.j.orders:  # a split changed the price that was written down; back to what it was
                if o["purpose"] == SPLIT and o["symbol"] == etf and day < o["session"]:
                    p0 *= self.tape.actions(etf, o["session"])[0]
            pieces = [(f.qty, *self._hedge_exit(etf, f.at)) for f in self.fills[lot["id"]] if f.way in ("out", "hand") and f.session <= s]
            if x["left"]:
                pieces.append((x["left"], self.tape.mark(etf, end), end))
            n = sum(q for q, _, _ in pieces)
            back = sum(q / n * (self._worth(etf, day, d, p) / p0 - 1) for q, p, d in pieces) if n else 0.0
            hedge = -lot["side"] * lot["ratio"] * x["paid"] * back
        return stock, hedge, got / x["in"]

    def row(self, lot: dict, s: date) -> dict:
        """One lot as of session ``s``."""
        d = self.j.decisions[lot["decision"]]
        r = dict.fromkeys(SCHEMA) | {
            "lot": lot["id"], "trade": lot["label"], "symbol": lot["symbol"], "side": lot["side"], "session": d["session"],
            "exit_session": lot["exit_session"], "late": '"late": true' in d["inputs"], "wanted": lot["want"], "why": "", "state": UNKNOWN,
        }  # fmt: skip
        try:
            x = self._sum(lot, s)
        except Missing as e:
            return r | {"why": str(e)}
        r["filled"] = f = x["in"]
        w, side = lot["want"], lot["side"]
        problem: Missing | None = None
        try:
            stock, hedge, brought = self.paper(lot, x, s) if f else (0.0, 0.0, math.nan)
            if x["bad"] != "a fill without a price":
                r |= {"paper_stock": stock, "paper_hedge": hedge, "paper": stock + hedge}
                r |= {"paper_entry": x["paid"] / f, "paper_exit": brought} if f else {}
        except Missing as e:
            problem = e
            r["paper_stock"] = self._stock_alone(lot, x, s)
        try:
            m = self.model(lot, s)
        except NotYet as e:
            return r | {"state": UNKNOWN if problem and not isinstance(problem, NotYet) else OPEN, "why": str(problem or e)}
        except Missing as e:
            return r | {"why": str(e)}
        if problem or x["bad"]:
            return r | {"why": x["bad"] or str(problem)}

        r |= {"why": m.why, "over_cap": m.over_cap, "model_shares": w if m.trades else 0}
        if math.isfinite(m.entry):
            r["model_entry"] = m.entry
        until = datetime.fromisoformat(lot["until"]) <= self.tape.at or s < self.tape.at.date()
        if not m.trades and not f:
            r |= dict.fromkeys(("model_stock", "model_hedge", "model", "difference", *PARTS, "value", "cost"), 0.0)
            return r | {"state": NONE if until else OPEN, "closed": d["session"] if until else None}
        if math.isfinite(m.entry):  # on w shares, whether the model trades them or not
            whole, whole_hedge = side * w * (m.exit - m.entry), -side * lot["ratio"] * w * m.entry * m.hedge
            parts = {
                "entry": side * f * (m.entry - r["paper_entry"]) if f else 0.0,
                "exit": side * f * (r["paper_exit"] - m.exit) if f else 0.0,
                "shares": (f - r["model_shares"]) / w * (whole + whole_hedge),
                "hedge": hedge - f / w * whole_hedge,
            }
            r |= {"model_exit": m.exit, "value": (w if m.trades else f) * m.entry}
        else:  # nothing to compare a price with
            whole = whole_hedge = 0.0
            parts = dict.fromkeys(PARTS, 0.0) | {"shares": stock + hedge}
            r["value"] = x["paid"]
        a, b = (whole, whole_hedge) if m.trades else (0.0, 0.0)
        r |= {"model_stock": a, "model_hedge": b, "model": a + b, "difference": stock + hedge - a - b, **parts, "_model": m}
        away = m.done or not math.isfinite(m.entry)
        if x["left"] or not away or not until:
            return r | {"state": OPEN}
        return r | {"state": CLOSED, "closed": max(x["last"] or lot["exit_session"], lot["exit_session"] if m.trades else x["last"])}

    def _stock_alone(self, lot: dict, x: dict, s: date) -> float | None:
        """The stock's result where the price of the hedge is what is missing."""
        try:
            return self.paper(lot | {"hedge": ""}, x, s)[0]
        except Missing:
            return None

    # ------------------------------------------------------------------- costs

    def costs(self, rows: list[dict]) -> None:
        """Research's costs of the model's trades, in dollars. The hedges of one ETF and moment pay for their net amount, as in research."""
        net: dict[tuple, list[float]] = defaultdict(lambda: [0.0, 0.0])
        todo = []
        for r in rows:
            if (m := r.pop("_model", None)) and m.trades:
                lot = self.j.lots[r["lot"]]
                key = r["session"], lot["entry"], m.legs[0], m.legs[2], lot["hedge"]
                net[key][0] += r["side"] * lot["ratio"] * r["value"]
                net[key][1] += r["value"]
                todo.append((r, m, lot, key))
            elif r["model"] is not None:
                r["cost"] = 0.0
        for r, m, lot, key in todo:
            n = self.tape.name(r["symbol"], r["session"])
            nights = (r["exit_session"] - r["session"]).days
            legs = [self._leg(k, n) for k in m.legs[:2]]
            bp = sum(legs) if None not in legs else None
            if bp is not None and lot["hedge"]:
                s = ETF_SPREAD.get(lot["hedge"], 1.0) + FEE
                bp += abs(net[key][0]) / net[key][1] * sum(AUCTION + FEE if k is None else s for k in (m.legs[2], m.legs[1]))
            if bp is not None:
                bp += 1e4 * BORROW * nights / 365 * (1.0 if r["side"] < 0 else lot["ratio"] if lot["hedge"] else 0.0)
            r["cost"] = None if bp is None else r["value"] * bp / 1e4

    @staticmethod
    def _leg(minute: int | None, n: dict) -> float | None:
        if minute is None:
            return AUCTION + FEE
        if n["rank"] is None or not n["sigma"] or not n["adv"]:
            return None
        group = sum(n["rank"] >= k for k in RANKS)
        return SPREAD[group][min(minute // 30, 12)] + 1e4 * IMPACT * n["sigma"] * math.sqrt(NOTIONAL / n["adv"]) + FEE

    # ------------------------------------------------------------------- the account

    def ledger(self, s: date, orders: list[dict]) -> float:
        """The result of ``orders`` until ``s``: the money of the fills, and what they left at its price of then. Dividends are added, which the paper
        account does not book. Shares that came or went without an order of ours count from the market's price of that moment."""
        cash, held = 0.0, Counter()
        end = min(s, self.tape.at.date())
        by: dict[date, list[dict]] = defaultdict(list)
        for o in orders:
            if o["session"] <= s:
                by[o["session"]].append(o)
        if not by:
            return 0.0
        for d in [min(by), *self._days(min(by), end)]:
            for k in [k for k in held if held[k]]:
                cash += held[k] * self.tape.actions(self.tape.name(k, d)["ticker"], d)[1]
            for o in by.pop(d, ()):
                held[o["symbol"]] += o["side"] * o["filled"]
                if o["purpose"] == SPLIT:
                    continue
                p = self.anchor(o["symbol"], d, _time(o)) if o["purpose"] == FIX else o["price"]
                if p is None:
                    raise Missing(f"the fill of {o['id']} has no price")
                cash -= o["side"] * o["filled"] * p
        if by:
            raise Missing(f"orders on days that are no sessions: {sorted(by)}")
        return cash + sum(n * self.tape.mark(self.tape.name(k, end)["ticker"], end) for k, n in held.items() if n)


@dataclass
class Result:
    session: date
    since: date
    lots: pl.DataFrame  # as of ``session``: SCHEMA
    days: list[dict]  # by session: ``remainder`` and ``stray``, each day's own; None: unknown
    account: float | None  # the result of all fills since the first day, computed from the orders alone
    explained: float | None  # the same as the sum of lots, remainder and stray shares
    refused: list[dict]  # decisions that were not traded
    at: datetime
    notes: list[str] = field(default_factory=list)


def _maybe(f: Callable[[], float], notes: list[str], what: str) -> float | None:
    try:
        return f()
    except Missing as e:
        notes.append(f"{what}: {e}")
        return None


def compare(j: Records, tape: Tape, session: date | None = None, since: date | None = None) -> Result:
    """Everything until ``session`` (the journal's last); ``since``: only decisions from then on are in the tables."""
    if not j.days:
        raise SystemExit("the journal holds no session")
    session = session or j.days[-1]
    c, done, days, before, notes = Compare(j, tape), [], [], (0.0, 0.0), []
    live = sorted(j.lots.values(), key=lambda x: (j.decisions[x["decision"]]["session"], x["label"], x["id"]))
    # an ETF's shares that a split added or took belong with its orders, those of a fix to nobody
    loose = [o for o in j.orders if o["id"] not in j.parts]
    hedges, stray = [o for o in loose if o["purpose"] in (HEDGE, SPLIT)], [o for o in loose if o["purpose"] not in (HEDGE, SPLIT)]
    rows: list[dict] = []
    first = j.days[0]
    with ThreadPoolExecutor(THREADS) as pool:
        for s in [first, *c._days(first, session)] if session >= first else ():
            now_ = [x for x in live if j.decisions[x["decision"]]["session"] <= s]
            rows = list(pool.map(lambda x, s=s: c.row(x, s), now_))
            over = {r["lot"] for r in rows if r["state"] in (CLOSED, NONE) and tape.over(s)}
            done += [r for r in rows if r["lot"] in over]
            live = [x for x in live if x["id"] not in over]
            ours = sum(r["paper_hedge"] or 0.0 for r in (*done, *(r for r in rows if r["lot"] not in over)))
            a = _maybe(lambda s=s: c.ledger(s, hedges) - ours, notes, f"hedge remainder of {s}")  # noqa: B023
            b = _maybe(lambda s=s: c.ledger(s, stray), notes, f"stray shares of {s}")
            step = [None if x is None or y is None else x - y for x, y in zip((a, b), before, strict=True)]
            days.append({"session": s, "remainder": step[0], "stray": step[1]})
            before = a, b
    ended = {r["lot"] for r in done}
    rows = [*done, *(r for r in rows if r["lot"] not in ended)]
    c.costs(rows)
    account = _maybe(lambda: c.ledger(session, j.orders), notes, "the account")
    known = [r["paper_stock"] for r in rows]
    explained = None if None in (*before, *known) else sum(known) + sum(r["paper_hedge"] or 0.0 for r in rows) + sum(before)
    since = max(since or first, first)
    df = pl.DataFrame(rows, schema=SCHEMA).sort("session", "trade", "lot").filter(pl.col("session") >= since)
    refused = [d for d in j.decisions.values() if d["status"] != "traded" and since <= d["session"] <= session]
    return Result(session, since, df, [d for d in days if d["session"] >= since], account, explained, refused, tape.at, notes)


# --------------------------------------------------------------------------- the page


def _usd(x: float | None) -> str:
    return "unknown" if x is None else f"{'-' if round(x, 2) < 0 else '+'}${abs(x):,.2f}"


def _bp(x: float | None, value: float) -> str:
    return "" if x is None or not value else f"{round(1e4 * x / value):+d}"


def totals(x: pl.DataFrame) -> dict[str, float]:
    return {c: float(x[c].sum()) for c in ("model", "paper", "difference", *PARTS, "value")} | {
        "n": x.height, "cost": None if x["cost"].null_count() else float(x["cost"].sum())}  # fmt: skip


def _line(name: str, x: pl.DataFrame) -> list:
    t = totals(x)
    v = t["value"]
    net = None if t["cost"] is None else t["model"] - t["cost"]
    return [name, t["n"], f"${v:,.0f}", _usd(t["model"]), _bp(t["model"], v), _usd(t["paper"]), _bp(t["paper"], v),
            f"**{_usd(t['difference'])}**", _bp(t["difference"], v), *(_usd(t[k]) for k in PARTS), _usd(net)]  # fmt: skip


HEAD = ["", "trades", "dollars in stock", "our system", "bp", "paper account", "bp", "difference", "bp",
        "from the entry price", "from the exit price", "from other share numbers", "from the hedge", "our system after its costs"]  # fmt: skip


def _reason(d: dict) -> str:
    """The reason without its numbers and names, so that alike ones count together."""
    why = re.sub(r"\(.*?\)", "", d["why"] or "no reason written down")
    return re.sub(r"\s+", " ", re.sub(r"[-+]?\$?\d[\d,.]*%?", "some", why)).strip()


def refusals(r: Result) -> list[list]:
    """Decisions that were not traded, by reason; whether research would have traded them."""
    n = Counter()
    for d in r.refused:
        theirs = not OWN_REASON.search(d["why"] or "") and '"late": true' not in d["inputs"]
        n[d["status"], _reason(d), d["trade"], "yes" if theirs else "no"] += 1
    by: dict[tuple, list] = defaultdict(list)
    for (status, why, trade, theirs), k in sorted(n.items()):
        by[theirs, status, why].append((trade, k))
    rows = [[sum(k for _, k in x), status, why, ", ".join(f"{t} {k}" for t, k in x), theirs] for (theirs, status, why), x in by.items()]
    return sorted(rows, key=lambda x: (x[4] == "no", -x[0]))


def page(r: Result) -> str:
    c, day = pl.col, r.session
    shut, open_, un = (r.lots.filter(c("state") == k) for k in (CLOSED, OPEN, UNKNOWN))
    neither, today = r.lots.filter(c("state") == NONE), shut.filter(c("closed") == day)
    valued = open_.filter(c("difference").is_not_null())
    out = [f"# Our system against the paper account, {day}", ""]
    out += [f"Written {r.at:%Y-%m-%d %H:%M} New York time. *Our system* is what the trades should have made: the shares we wanted, at the prices that our "
            "backtests use (the real opening and closing auctions and the real average price of a few minutes, from Massive). *Paper account* is what the "
            "orders at Alpaca made with the same trades. Difference = paper account - our system, so minus means that the paper account did worse. "
            "1 bp is 0.01% of the money our system puts into the stocks.", ""]  # fmt: skip
    rows = [_line("finished on this day", today), _line(f"finished since {r.since}", shut)]
    if valued.height:
        rows.append(_line("still open, at the last price", valued))
    out += _table(HEAD, rows)
    out += [f"- Neither traded, for the opening auction was not better than the limit, or there was none: {neither.height}.",
            f"- Without a comparison because a price is missing: **{un.height or 'none'}**." + (" They are in no sum, see below." if un.height else "")]  # fmt: skip
    if n := open_.height - valued.height:
        out.append(f"- Decided, but its moment has not come yet: {n}.")
    if n := int((r.lots["filled"].fill_null(0) > r.lots["model_shares"].fill_null(0)).sum()):
        out.append(f"- The paper account traded {n} that our system would not have, for the real auction was not better than the limit or there was none.")
    if n := int(r.lots["late"].sum()):
        out.append(f"- {n} were decided on news after 09:25, which the backtests do not have.")
    if n := int(r.lots["over_cap"].fill_null(False).sum()):
        out.append(f"- {n} wanted more than the backtests take of an auction ({AUCTION_CAP:.0%}) or of a few minutes ({MINUTE_CAP:.0%}). The comparison takes all shares.")
    if n := int((r.lots["cost"].is_null() & r.lots["model"].is_not_null()).sum()):
        out.append(f"- The backtests' costs of {n} are unknown.")
    out += ["", "**What the parts mean.** *Entry price*: we got in at another price than our system. *Exit price*: the same on the way out. *Other share "
            "numbers*: what our system made on shares that we did not get (or the paper account on shares that our system would not have). *Hedge*: the "
            "fund we hold the other way against the market moved differently between our times and those of our system.", ""]  # fmt: skip

    out += ["## The whole account", ""]
    rem, stray = (None if any(d[k] is None for d in r.days) else sum(d[k] for d in r.days) for k in ("remainder", "stray"))
    paper = r.lots["paper_stock"].fill_null(0.0).sum() + r.lots["paper_hedge"].fill_null(0.0).sum()
    out += _table([f"since {r.since}", "dollars"], [
        ["all trades of the paper account, open and unknown ones too", _usd(paper)],
        ["hedge remainder: hedges are bought in one order for all trades, a little later and in whole shares", _usd(rem)],
        ["stray shares that belong to no trade", _usd(stray)],
        ["**together**", f"**{_usd(None if None in (rem, stray) else paper + rem + stray)}**"]])  # fmt: skip
    if r.account is None or r.explained is None:
        out += ["The check against the account's fills is **not possible**: a price is missing.", ""]
    else:
        ok = abs(r.account - r.explained) < 0.005
        out += [f"Check since the first day: the fills alone give {_usd(r.account)}, trades + remainder + stray shares give {_usd(r.explained)}: "
                + ("**they agree**." if ok else f"**THEY DIFFER by {_usd(r.account - r.explained)}: a mistake in this program**."),
                "Dividends are counted in both columns; Alpaca's paper account does not pay them.", ""]  # fmt: skip

    out += ["## By trade", "", "Finished trades.", ""]
    out += _table(["trade", *HEAD[1:]], [_line(k, g) for (k,), g in sorted(shut.group_by("trade"))])
    if valued.height:
        out += ["Still open, both at the last price.", ""]
        out += _table(["trade", *HEAD[1:]], [_line(k, g) for (k,), g in sorted(valued.group_by("trade"))])
    out += ["## By day", "", "A trade counts on the day it is finished. The hedge remainder and stray shares are added to the paper account here.", ""]
    rows, a, b = [], 0.0, 0.0
    for d in r.days:
        t = totals(shut.filter(c("closed") == d["session"]))
        rest = None if d["remainder"] is None or d["stray"] is None else d["remainder"] + d["stray"]
        a, b = a + t["model"], None if b is None or rest is None else b + t["paper"] + rest
        rows.append([d["session"], t["n"], _usd(t["model"]), _bp(t["model"], t["value"]), _usd(t["paper"]), _bp(t["paper"], t["value"]),
                     _usd(rest), _usd(None if rest is None else t["difference"] + rest), _usd(a), _usd(b), _usd(None if b is None else b - a)])  # fmt: skip
    out += _table(["day", "finished", "our system", "bp", "paper account", "bp", "remainder and stray", "difference",
                   "our system so far", "paper account so far", "difference so far"], rows)  # fmt: skip

    out += ["## Not traded", "", "Decisions that were missed or skipped. \"Yes\": the backtests would have traded them, so the comparison above is too "
            "kind to the paper account.", ""]  # fmt: skip
    out += _table(["number", "", "reason", "trades", "in the backtests?"], refusals(r))
    if un.height:
        out += ["## Unknown", ""]
        out += _table(["stock", "trade", "day", "shares filled", "why", "paper account"], [
            [x["symbol"], x["trade"], x["session"], x["filled"], x["why"], _usd(x["paper"])] for x in un.iter_rows(named=True)])  # fmt: skip
    out += ["## Every trade", "", "Largest differences first. Exit prices contain splits and dividends. Prices of open trades are the last ones.", ""]
    x = r.lots.filter(c("state").is_in([CLOSED, OPEN])).sort(c("difference").abs(), descending=True, nulls_last=True)
    px = lambda p: "" if p is None else f"{p:,.4g}" if p < 1 else f"{p:,.2f}"  # noqa: E731
    out += _table(["stock", "trade", "day", "side", "state", "wanted", "filled", "our system's entry", "paper entry", "our system's exit", "paper exit",
                   "our system", "paper account", "difference", *HEAD[9:13], "remark"], [
        [q["symbol"], q["trade"], q["session"], "long" if q["side"] > 0 else "short", q["state"], q["wanted"], q["filled"], px(q["model_entry"]),
         px(q["paper_entry"]), px(q["model_exit"]), px(q["paper_exit"]), *(_usd(q[k]) if q[k] is not None else "" for k in ("model", "paper", "difference", *PARTS)),
         q["why"]] for q in x.iter_rows(named=True)])  # fmt: skip
    if r.notes:
        out += ["## Missing prices", "", *(f"- {n}" for n in dict.fromkeys(r.notes)), ""]
    return "\n".join(out)


def phone(r: Result) -> str:
    """One line without dollars or numbers of shares: it goes over somebody else's computer (``alerts.public``)."""
    c = pl.col
    x = r.lots.filter((c("state") == CLOSED) & (c("closed") == r.session))
    un, open_ = (r.lots.filter(c("state") == k).height for k in (UNKNOWN, OPEN))
    rest = f"; {open_} still open" * bool(open_) + f"; {un} without a price" * bool(un)
    t = totals(x)
    if not (v := t["value"]):
        return f"{r.session}: no trade finished to compare with our own system{rest}"
    q = {k: _bp(t[k], v) for k in ("model", "paper", "difference", *PARTS)}
    line = (f"{r.session}, paper against our own system, {t['n']} finished trades: our system {q['model']} bp, paper {q['paper']} bp, difference {q['difference']} bp"
            f" (entry price {q['entry']}, exit price {q['exit']}, orders not filled {q['shares']}, hedge {q['hedge']})")  # fmt: skip
    d = r.days[-1]["remainder"] if r.days else None
    return line + (f"; hedges bought together {_bp(d, v)} bp" if d is not None else "") + rest


def make(journal: Path, out: Path, session: date | None = None, since: date | None = None, tape: Tape | None = None) -> tuple[Path, str]:
    """Write the page and ``lots.parquet`` to ``out``: the page's path and the line for the phone."""
    out.mkdir(parents=True, exist_ok=True)
    tape = tape or Tape(out)
    r = compare(read(journal), tape, session, since)
    tape.save()
    p = out / f"{r.session}.md"
    p.write_text(page(r), encoding="utf8")
    tmp = out / "lots.tmp"
    r.lots.write_parquet(tmp)
    prices.swap(tmp, out / "lots.parquet")
    return p, phone(r)


def summary(session: date, where: Path | None = None, within: float = 240.0, beat: Callable[[], object] = lambda: None) -> str:
    """After the close: page and table beside the session's journal, which is in ``where``, and the line for the phone. Prices that are not there after
    ``within`` seconds are reported as unknown; the next run asks for them again."""
    where = where or LIVE / "paper"
    out = where / "compare"
    out.mkdir(parents=True, exist_ok=True)
    p, line = make(where / "journal.sqlite", out, session, tape=Tape(out, within, beat))
    log.info("comparison: %s", p)
    return line


def main() -> None:
    p = argparse.ArgumentParser(prog="veyra_live.compare", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--session", type=date.fromisoformat, help="everything until this day (else until the last one)")
    g.add_argument("--since", type=date.fromisoformat, help="only trades decided from this day on")
    p.add_argument("--out", type=Path, help="folder for page, table and the prices that were fetched")
    p.add_argument("--shadow", action="store_true", help="of the shadow journal")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    where = LIVE / ("shadow" if a.shadow else "paper")
    path, line = make(where / "journal.sqlite", a.out or where / "compare", a.session, a.since)
    print(path, line, sep="\n")


if __name__ == "__main__":
    main()
