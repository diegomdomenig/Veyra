"""The broker's list of what can be shorted, kept once a day: ``data/live/borrow/<day>.parquet``.

Nobody sells its history, and a backtest of short positions needs one. ``prepare`` calls ``keep`` in the evening;
nothing that trades reads these files.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import polars as pl

from .broker import Alpaca
from .norms import _write
from .settings import LIVE

COLUMNS = {
    "symbol": pl.String, "exchange": pl.String, "tradable": pl.Boolean, "shortable": pl.Boolean, "easy_to_borrow": pl.Boolean,
    "borrow_status": pl.String, "marginable": pl.Boolean, "margin_requirement_short": pl.String, "fractionable": pl.Boolean,
}  # fmt: skip


def keep(day: date, broker: Alpaca | None = None) -> Path:
    """Save today's list. A day that is there stays as it is."""
    path = LIVE / "borrow" / f"{day}.parquet"
    if not path.exists():
        rows = (broker or Alpaca())._get("/v2/assets", status="active", asset_class="us_equity")
        if len(rows) < 1000:
            raise ValueError(f"only {len(rows)} stocks in the broker's list")
        _write(pl.DataFrame([{k: a.get(k) for k in COLUMNS} for a in rows], schema=COLUMNS), path)
    return path
