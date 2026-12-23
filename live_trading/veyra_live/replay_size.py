"""Does ``size.py`` give every trade the dollars of the backtest? An offline check on 2012-2021, sizes only, no returns.

``uv run python -m veyra_live.replay_size`` from ``live_trading/``: the strategy's trades with their quarterly weights through
``r3_book.sizes`` and through our functions, at the backtest's $1M and without the limit by the auction's volume, which is
another one live. Exit code 1 if any trade differs by a cent.
"""

from __future__ import annotations

import sys
from collections import defaultdict
from datetime import date

import polars as pl

from veyra.research.intraday import r3_book as B
from veyra.research.intraday import strategy_mvo as M

from . import size
from .replay import LAST
from .settings import ROOT, Sizing

FOLDER = ROOT / "data" / "research" / "intraday" / "r6" / "book" / "mvo"
CAPITAL = 1e6
C = pl.col


def clock(day: date, t: int) -> int:
    return day.toordinal() * 1440 + t


def ours(x: pl.DataFrame, m: pl.DataFrame) -> dict[int, float]:
    """Dollars by trade: all decisions of one minute together, against what is held then."""
    s = Sizing(capital=CAPITAL)
    peers = set(x.filter(C("trade") == "LL25").select("security_id", "session", "side").iter_rows())
    moments = defaultdict(list)
    y = x.join(m, on=["session", "trade"], how="left", maintain_order="left")
    for r in y.select("i", "trade", "security_id", "side", "session", "t", "x_session", "x_t", "sigma", "m").iter_rows():
        moments[r[4], r[5]].append(r)
    live, out = [], {}
    for (day, t), rows in sorted(moments.items()):
        live = [q for q in live if q[0] > clock(day, t)]
        held: dict[tuple[str, int], float] = defaultdict(float)
        for _, key, usd in live:
            held[key] += usd
        asks = [size.Ask(i, name, side, size.wanted(s, sigma, 0.5 if trade in B.HALF else 1.0, w))
                for i, trade, name, side, *_, sigma, w in rows
                if not (trade == "LL21" and (name, day, side) in peers)]  # fmt: skip
        got = size.shared(asks, held, s.capital - sum(held.values()), s.name)
        out |= {r[0]: got.get(r[0], 0.0) for r in rows}
        live += [(clock(r[6], min(r[7], 1000)), (r[2], r[3]), out[r[0]]) for r in rows if out[r[0]] > 0]
    return out


def main() -> int:
    x = pl.read_parquet(FOLDER / "trades.parquet").filter(C("session").dt.year() <= LAST)
    x = x.with_columns(C("sigma").fill_null(size.SIGMA), frac=pl.lit(1e9))
    w = pl.read_parquet(FOLDER / "weights_mvo__half_way.parquet")
    m = w.unpivot(index="date", variable_name="trade", value_name="m").rename({"date": "session"})
    z, got = B.sizes(M.weighted(x, w), M.RISK), ours(x, m)
    off = (z["usd"] - pl.Series([got[i] for i in z["i"]])).abs()
    print(f"{z.height:,} trades, ${z['usd'].sum() / 1e6:,.0f}M; the largest difference is ${off.max():.4f}")
    return int(off.max() >= 0.01)


if __name__ == "__main__":
    sys.exit(main())
