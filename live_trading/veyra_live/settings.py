"""Paths, limits and clock times. Nothing here is a secret; keys are read from ``.env`` when used."""

from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import time
from pathlib import Path
from zoneinfo import ZoneInfo

from dotenv import dotenv_values

ROOT = Path(os.environ.get("VEYRA_ROOT") or Path(__file__).resolve().parents[2])  # ``watch`` runs a copy
LIVE = ROOT / "data" / "live"  # everything this system writes (gitignored)
KILL = LIVE / "KILL"  # while this file exists no order is sent
NY = ZoneInfo("America/New_York")

# The only trading address the code knows. Real money needs a deliberate change here by the owner.
PAPER_URL = "https://paper-api.alpaca.markets"
MASSIVE_URL = "https://api.massive.com"

ETFS = ("SPY", "XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY")


@dataclass(frozen=True)
class Sizing:
    """The backtest's sizes (``r3_book.py``)."""

    unit: float = 25_000.0  # dollars a trade
    name: float = 50_000.0  # one stock and side
    book: float = 1_000_000.0  # all open stock positions
    auction_share: float = 0.05  # of the normal opening auction
    minute_share: float = 0.10  # of the volume of the minutes traded in


@dataclass(frozen=True)
class Limits:
    """Hard limits, checked on every order outside the strategy code (``guard.py``)."""

    stock_order: float = 50_000.0
    stock_position: float = 50_000.0
    etf_order: float = 500_000.0
    etf_position: float = 1_200_000.0
    stock_total: float = 1_000_000.0
    orders_per_minute: int = 100  # more than that wait; exits may use a further half
    day_loss: float = 20_000.0  # stops new positions; exits go on
    clock_offset: float = 2.0  # seconds


@dataclass(frozen=True)
class Times:
    """New York time."""

    decide_open: time = time(9, 25, 10)  # the 09:24 bar needs a moment to arrive
    last_open_order: time = time(9, 27, 30)  # Alpaca rejects opening-auction orders after 09:28
    ask_until: time = time(9, 26, 30)  # what has not answered by then is left out of the opening
    send_close: time = time(15, 40)
    last_close_order: time = time(15, 49, 30)  # rejected after 15:50


SIZING, LIMITS, TIMES = Sizing(), Limits(), Times()


def secret(name: str) -> str:
    """A value of ``.env``, never logged. Read from the file, so the environment stays clean."""
    v = (dotenv_values(ROOT / ".env").get(name) or "").strip()
    if not v:
        raise RuntimeError(f"{name} is not set in .env")
    return v
