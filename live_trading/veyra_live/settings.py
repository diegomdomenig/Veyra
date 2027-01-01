"""Paths, limits and clock times. Nothing here is a secret; keys are read from ``.env`` when used."""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date, datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import dotenv_values, load_dotenv

ROOT = Path(os.environ.get("VEYRA_ROOT") or Path(__file__).resolve().parents[2])  # ``watch`` runs a copy
LIVE = ROOT / "data" / "live"  # everything this system writes (gitignored)
KILL = LIVE / "KILL"  # while this file exists no order is sent
NY = ZoneInfo("America/New_York")

# The only trading address the code knows. Real money needs a deliberate change here by the owner.
PAPER_URL = "https://paper-api.alpaca.markets"
MASSIVE_URL = "https://api.massive.com"

ETFS = ("SPY", "XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY", "XBI", "XOP")


CAPITAL = 100_000.0  # dollars the strategy works with; every size and limit below follows from it


@dataclass(frozen=True)
class Sizing:
    """The backtest's sizes (``r3_book.py``), which were made for $1M, as shares of the capital."""

    capital: float = CAPITAL
    auction_share: float = 0.05  # of the normal auction
    minute_share: float = 0.10  # of the volume of the minutes traded in
    vol: float = 0.02  # a stock with this daily volatility gets the full unit, a wilder one less
    fills: float = 0.80  # of the dollars of a limit order, as it counts when the room is shared out
    late: float = 0.05  # of the capital, on top, for what is decided after the first pass of the opening

    @property
    def unit(self) -> float:
        """The most dollars of one trade."""
        return 0.025 * self.capital

    @property
    def least(self) -> float:
        """What the wildest stock still gets, before the weight of the trade."""
        return 0.005 * self.capital

    @property
    def name(self) -> float:
        """One stock and side."""
        return 0.05 * self.capital


@dataclass(frozen=True)
class Limits:
    """Hard limits, checked on every order outside the strategy code (``guard.py``), a little wider than the sizes:
    they are there for our mistakes, not for a price that moves."""

    capital: float = CAPITAL
    clock_offset: float = 2.0  # seconds
    requests: int = 190  # a minute, of all kinds: Alpaca allows 200
    keep: int = 40  # of them only for orders that get out, for hedges and for late events

    stock_order = property(lambda s: 0.055 * s.capital)
    stock_position = property(lambda s: 0.06 * s.capital)
    # orders with a limit count with 80% when the room is shared out, and what comes late may take 5% more
    stock_total = property(lambda s: 1.35 * s.capital)
    etf_order = property(lambda s: 0.5 * s.capital)
    etf_position = property(lambda s: 1.2 * s.capital)
    day_loss = property(lambda s: 0.02 * s.capital, doc="Stops new positions; the backtest had no such day in 15 years.")


@dataclass(frozen=True)
class Times:
    """New York time."""

    decide_open: time = time(9, 25, 10)  # the 09:24 bar needs a moment to arrive
    ask_until: time = time(9, 25, 45)  # until then the first pass waits for a feed or a price that is missing
    last_open: time = time(9, 27, 40)  # nothing new is decided for the opening auction after this
    send_open: time = time(9, 27, 52)  # and nothing is sent: Alpaca refuses such orders from 09:28
    decide_close: time = time(15, 40)
    exits_close: time = time(15, 43)  # what leaves in the closing auction waits this long to be netted with what enters
    send_close: time = time(15, 49, 45)  # Alpaca refuses closing orders from 15:50
    out_close: time = time(15, 50)  # what the auction refused goes at limits near the bid or ask from here on
    # The backtest leaves in the closing auction. The paper account has no real one: on 2026-12-31 12 of 15 opening orders without a limit
    # came back unfilled, and at the close that is seen after 16:00 only, when the hedges are gone. So on paper (the owner's word,
    # 2027-01-01) what leaves at the close is sold at limits from ``out_close`` on, unless something enters the same stock in the auction.
    # True for an account with real auctions: then all of it goes through the auction, as in the backtest.
    exits_auction: bool = False
    # The paper account fills no ETF in the closing auction (2 of 2 expired on 2026-12-23, while 2 of 2 stocks filled), so the
    # hedges are set at the market a little before it. None, for an account with real auctions: they go through the auction.
    hedges_close: time | None = time(15, 57)


@dataclass(frozen=True)
class Paying:
    """No order leaves without a limit: the owner's rule since 2026-12-31, when the market took 1.8% more than the opening
    auction. How far from the price it may be: a share of the stock's normal day, not less than the second number and not more
    than the third. What enters is never sent after the price; what leaves, and a hedge, is sent again at a new one."""

    # From the price it was decided at, in the auction and after it. The backtest pays the auction's price whatever it is, so the
    # limit is wide: on 2012-2021 a quarter of a normal day's move would lose 16-36% of the six trades' profit, a whole one
    # up to 12% (EV39 12%, EV129 and LL21 8%, the others under 2%).
    opening: tuple[float, float, float] = (1.0, 0.0100, 0.0400)
    # In the session, three orders over three minutes, from the price it was decided at. On 2012-2021 within 2 bp of the backtest's
    # VWAP for EV110, SH-02 and LD-12, and 5 bp below it for EV34; half as wide loses 2-9 bp of EV110, EV34 and SH-02.
    enter: tuple[float, float, float] = (0.25, 0.0025, 0.0100)
    leave: tuple[float, float, float] = (0.10, 0.0010, 0.0050)  # beyond the bid or ask, and twice as far with each new try
    leave_most: tuple[float, float, float] = (1.0, 0.01, 0.05)  # from the mid, whatever the bid and ask say
    # A hedge pays the bid or ask, however far beyond it its limit is: this only says how far the price may run before it is sent
    # again. Twice as far with each new try, and four times in the last minutes, when there is no time for many.
    hedge: float = 0.0010
    hedge_most: float = 0.01
    closing: tuple[float, float, float] = (1.0, 0.0100, 0.0400)
    # Against a price that makes no sense only: the backtest pays the auction, and what it leaves is held over night. With 6% at most
    # a short in AMC would have stayed on 2021-02-24, with 10% one in CTL on 2021-01-26.
    auction_out: tuple[float, float, float] = (3.0, 0.20, 0.50)


SIZING, LIMITS, TIMES, PAYING = Sizing(), Limits(), Times(), Paying()

# The owner's word for these days only (2026-12-31, paper account): what leaves at the close goes at limits from ``out_close`` on, not in
# the auction, and what is still held at ``LAST_CALL`` goes at the market. On all other days no order without a limit is ever sent.
LAST_CALL_DAYS = frozenset({date(2026, 12, 31)})
LAST_CALL = time(15, 58)


def last_call(at: datetime) -> bool:
    """May an order that only makes a position smaller go without a limit now?"""
    at = at.astimezone(NY)
    return at.date() in LAST_CALL_DAYS and LAST_CALL <= at.time() < time(16)


def secret(name: str) -> str:
    """A value of ``.env``, never logged. Read from the file, so the environment stays clean."""
    v = (dotenv_values(ROOT / ".env").get(name) or "").strip()
    if not v:
        raise RuntimeError(f"{name} is not set in .env")
    return v


def research_keys() -> None:
    """For a program that calls research's own fetchers: they take their keys from the environment, and a kept copy of research
    (``freeze.extras_env``) has no ``.env`` of its own."""
    load_dotenv(ROOT / ".env")
