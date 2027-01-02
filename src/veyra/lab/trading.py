"""What the lab adds to an evaluation (``fast_eval``, ``opening``) about trading itself.

**No trade without a bar** (``stuck``). The evaluator values a stock that does not trade on a day at
its last close, and lets a score change the position there: an idea that learns from the news why a
stock was halted sells it at the price before (VVUS 2012-02-22: 96% in a day). Nobody can. In the
lab the position of the day before stays, through a halt of any length and into a delisting. This concerns
2 stocks in 1,000.

**The price at 09:35** (``at_0935``). The same book of an opening alpha, with every trade done five
minutes later: at the first trade from 09:35 on. An edge that is there in the auction and gone five
minutes later lives in the print: in the one price at which the least can be traded, and that
imbalances push about.

**Costs of a book of** ``BOOK`` ($1 million; ``costs`` assumes 100) **that trades in the auction**
(``costs_at``). The half spread is that of ``costs``. The impact follows the same square-root law, but
on the dollars of the auction itself, a mean of the last 21 sessions through the day before, where
``costs`` takes those of the whole day: an opening auction holds 0.75% of them. Strict, since volume
of the whole day stands ready to trade against a price that an auction has moved.

The arrays are made once from the trade tables and kept beside those of ``opening``.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.lab.guard import quiet
from veyra.research import backtest, costs, evaluate, fast_eval, opening, ops, stats
from veyra.research.alphas import Alpha
from veyra.research.panel import Panel

BOOK = 1e6  # dollars
DAYS = 21  # sessions of the mean auction
CLOSING = {"price": "close_auction_price", "shares": "close_auction_volume"}


def prepare(eng: fast_eval.Engine, at: str) -> fast_eval.Engine:
    """Give an engine (of the closing or the opening auction) what this module is about."""
    p = eng.ctx.src.p if at == "open" else eng.p
    eng.stuck, eng.aum = stuck(p, eng), BOOK
    eng.cost = {k: np.ascontiguousarray(v[eng.bt], dtype=np.float32)  # (maps stay maps)
                for k, v in costs_at(p, at).items()}  # fmt: skip
    ret = at_0935(p) if at == "open" else None
    eng.ret_0935 = None if ret is None else ret[eng.rows]
    return eng


def evaluated(eng: fast_eval.Engine, a: Alpha, raw: np.ndarray) -> tuple[evaluate.Evaluation, dict]:
    """The evaluation of a score, and its gross P&L when the trades are done at 09:35: empty at the
    close, and without the prices."""
    ev = eng.evaluate(a, raw, two_way=True)
    if getattr(eng, "ret_0935", None) is None:
        return ev, {}
    a = ev.alpha  # (with the headline's neutralisation)
    held = eng._prev(eng.book(eng.weights(eng.x, a.neutral, 0, a.scale, a.gated)))
    g = np.einsum("ij,ij->i", held, eng.ret_0935, dtype=np.float64)
    return ev, {"sharpe_0935": backtest.sharpe(g), "t_0935": stats.newey_west_t(g, 10),
                "ann_0935": float(g.mean() * evaluate.ANN)}  # fmt: skip


# --------------------------------------------------------------------------- no bar, no trade


def stuck(p: Panel, eng: fast_eval.Engine) -> list[tuple[int, np.ndarray]]:
    """(row of the backtest, columns) of the stocks that do not trade that day and had a place in a
    book the day before, in the order of the days; those that never earn anything again left out."""
    bar, member = np.isfinite(p.close[eng.bt]), p.primary[eng.bt]
    ahead = np.isfinite(eng.p.ret[eng.bt.start :])
    later = np.zeros(ahead.shape, dtype=bool)  # a return after this day, a delisting's too
    later[:-1] = np.logical_or.accumulate(ahead[:0:-1], axis=0)[::-1]
    out, before = [], np.zeros(bar.shape[1], dtype=bool)
    for t in range(1, len(bar)):
        before = ~bar[t] & later[t] & (member[t - 1] | before)
        if before.any():
            out.append((t, np.flatnonzero(before)))
    return out


# --------------------------------------------------------------------------- at 09:35


def _first_from_0935(p: Panel) -> pl.DataFrame:
    """The first price of every session from 09:35 on."""
    from veyra.intraday import trade_buckets

    a, z = (d.year for d in opening._span(p))
    lf = trade_buckets.scan(range(a, z + 1)).filter(opening._mine(p))
    lf = lf.filter(pl.col("bucket").is_between(1, trade_buckets.POST - 1) & (pl.col("first") > 0))
    return lf.group_by("security_id", "session_date").agg(
        price=pl.col("first").sort_by("bucket").first()
    ).collect()  # fmt: skip


def _files(p: Panel, product) -> list:
    if not opening._on_disk(p):
        return []
    from veyra.intraday import trades

    a, z = (d.year for d in opening._span(p))
    return sorted(f for y in range(a, z + 1) for f in trades.parts_dir(y, product.OUT_DIR).glob("*.parquet"))


def at_0935(p: Panel, prices: pl.DataFrame | None = None) -> np.ndarray | None:
    """(T, N) returns from 09:35 of the session before to 09:35, as ``opening.open_to_open`` but 0
    where there is none; the close stands in for a stock that did not trade after 09:35. None when
    there are no such prices at all."""
    from veyra.intraday import trade_buckets

    files = _files(p, trade_buckets)
    if prices is None and not files:
        return None

    def make():
        df = _first_from_0935(p) if prices is None else prices
        x = opening._grid(p, df, ["price"])["price"]
        bar = np.isfinite(p.close)
        x = np.where(bar, np.where(x > 0, x, p.close), np.nan)
        ret = np.nan_to_num(opening.open_to_open(p, x)[0])
        return {"ret": np.ascontiguousarray(ret, dtype=np.float32)}

    return opening._kept(p, "at0935", files, ["ret"], make)["ret"]


# --------------------------------------------------------------------------- costs


def _closing_dollars(p: Panel) -> np.ndarray:
    from veyra.intraday import trades

    a, z = (d.year for d in opening._span(p))
    lf = trades.scan(range(a, z + 1)).filter(opening._mine(p))
    df = lf.select("security_id", "session_date", **CLOSING).collect()
    g = opening._grid(p, df, tuple(CLOSING))
    return g["price"] * g["shares"]


def impact(p: Panel, auction: np.ndarray) -> np.ndarray:
    """``costs.impact_coef`` on the mean dollars of an auction (``DAYS`` sessions, a session without
    one is 0), known the day before. A stock without any gets the usual share of its volume."""
    sigma, adv = costs._inputs(p)
    dollars = np.where(np.isfinite(p.close), np.nan_to_num(auction), np.nan)
    mean = ops.delay(ops.ts_mean(dollars, DAYS), 1)
    with quiet():
        share = np.nanmedian(np.where(p.member & (mean > 0), mean / adv, np.nan), axis=1, keepdims=True)
        share = np.nan_to_num(ops.ffill(share), nan=0.0075)
        mean = np.where(mean > 0, mean, adv * share)
        out = costs.K_IMPACT * sigma / np.sqrt(mean)
    return out.astype(np.float32)


def costs_at(p: Panel, at: str) -> dict[str, np.ndarray]:
    """``spread`` and ``impact`` of a trade in the auction ``at``, for ``fast_eval``. Without the
    trade tables (made-up data) those of ``costs``."""
    from veyra.intraday import trades

    files = _files(p, trades)
    if not files:
        return costs.model(p)

    def make():
        out = {"spread": costs.half_spread(p), "close": impact(p, _closing_dollars(p)),
               "open": impact(p, opening.auction_dollars(p))}  # fmt: skip
        for k, x in out.items():  # unknown: the median stock of the session, as in ``costs``
            med = np.nanmedian(np.where(p.member, x, np.nan), axis=1, keepdims=True)
            med = np.nan_to_num(ops.ffill(med), nan=float(np.nanmedian(med)))
            x = np.where(np.isfinite(x), x, med)
            out[k] = np.ascontiguousarray(x, dtype=np.float32)
        return out

    with quiet():
        got = opening._kept(p, "costs", files, ["spread", "close", "open"], make)
    return {"spread": got["spread"], "impact": got[at]}
