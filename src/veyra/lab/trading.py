"""What the lab adds to an evaluation (``fast_eval``, ``opening``) about trading itself.

**No trade without a bar** (``stuck``). The evaluator values a stock that does not trade on a day at
its last close, and lets a score change the position there: an idea that learns from the news why a
stock was halted sells it at the price before (VVUS 2012-02-22: 96% in a day). Nobody can. In the
lab the position of the day before stays, through a halt of any length and into a delisting. This concerns
2 stocks in 1,000.

**The price at 09:35** (``at_0935``). The same book of an opening alpha, with every trade done five
minutes later: at the first trade from 09:35 on. An edge that is there in the auction and gone five
minutes later lives in the print: in the one price at which the least can be traded, and that
imbalances push about. ``until_1000`` takes the average price of 09:35 to 10:00 instead, which a
patient order can get, with what trading in those minutes costs.

**Costs of a book of** ``BOOK`` ($1 million; ``costs`` assumes 100) **by the time of the trade**
(``costs_at``). The half spread of ``costs`` goes by a stock's volatility and dollar volume and knows
no time of day. Measured on 144 days of 2012-2023 (``quote_spreads_u2000``, effective half spreads,
mean over stocks), a spread is 2.4 times that from 09:30 to 09:35 (20 bp), 1.1 times from 09:35 to
10:00 (9 bp) and 0.35 times from 15:55 to 16:00 (3 bp), in each third by liquidity nearly the same
multiple (2.4-2.5, 1.07-1.19, 0.34-0.43); in the first half hour it is 1.5 times wider for a stock that
has reported since the morning before. An auction has one price and no spread: half of the nearby half
spread stands for what it slips. That is an assumption, not a measurement. The multiples are constants
of the whole sample; what differs by stock and day is known before the trade.

The impact follows the square-root law of ``costs``, but on the dollars of the auction (or of 09:35 to
10:00) itself, a mean of the last 21 sessions through the day before, where ``costs`` takes those of
the whole day: an opening auction holds 0.75% of them. Strict, since volume of the whole day stands
ready to trade against a price that an auction has moved.

The arrays are made once from the trade tables and kept beside those of ``opening``.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.lab.guard import quiet
from veyra.research import backtest, costs, evaluate, fast_eval, opening, ops, stats
from veyra.research.alphas import Alpha
from veyra.research.alphas.base import Ctx
from veyra.research.panel import Panel

BOOK = 1e6  # dollars
DAYS = 21  # sessions of the mean auction
CLOSING = {"price": "close_auction_price", "shares": "close_auction_volume"}
# what a trade pays for the spread, in half spreads of ``costs`` (module docstring)
SPREAD = {"open": 2.4 / 2, "close": 0.35 / 2, "1000": 1.1}
REPORTED = 1.5  # times that in the morning after a report
REPORTS = "clean/benzinga/earnings.parquet"


def prepare(eng: fast_eval.Engine, at: str) -> fast_eval.Engine:
    """Give an engine (of the closing or the opening auction) what this module is about."""
    ctx = eng.ctx.src if at == "open" else eng.ctx
    p = ctx.p
    window = lambda cost: {k: np.ascontiguousarray(v[eng.bt], dtype=np.float32)  # noqa: E731
                           for k, v in cost.items()}  # (maps stay maps)  # fmt: skip
    eng.stuck, eng.aum, eng.cost = stuck(p, eng), BOOK, window(costs_at(ctx, at))
    eng.ret_0935 = eng.ret_1000 = None
    if at == "open" and (ret := at_0935(p)) is not None:
        eng.ret_0935, eng.ret_1000 = ret[eng.rows], until_1000(p)["ret"][eng.rows]
        eng.cost_1000 = window(costs_at(ctx, "1000"))
    return eng


def evaluated(eng: fast_eval.Engine, a: Alpha, raw: np.ndarray) -> tuple[evaluate.Evaluation, dict]:
    """The evaluation of a score, and what an opening alpha earns when its trades are done at 09:35,
    or at the average price until 10:00, there after costs too: without smoothing, and at the
    half-life with the best net result in the auction."""
    ev = eng.evaluate(a, raw, two_way=True)
    later = {"spread_part": SPREAD["open" if a.at == "open" else "close"]}
    if getattr(eng, "ret_0935", None) is None:
        return ev, later
    a = ev.alpha  # (with the headline's neutralisation)
    auction = eng.cost

    def traded(h: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        book = eng.book(eng.weights(eng.x, a.neutral, h, a.scale, a.gated))
        held = eng._prev(book)
        first, mean = (np.einsum("ij,ij->i", held, r, dtype=np.float64)
                       for r in (eng.ret_0935, eng.ret_1000))  # fmt: skip
        eng.cost = eng.cost_1000
        try:
            r = eng.run(book, model=True)
        finally:
            eng.cost = auction
        return first, mean, mean - (r["gross"] - r["net"])  # (costs and borrowing)

    first, mean, net = traded(0)
    for k, g in (("0935", first), ("1000", mean)):
        later |= {f"sharpe_{k}": backtest.sharpe(g), f"t_{k}": stats.newey_west_t(g, 10),
                  f"ann_{k}": float(g.mean() * evaluate.ANN)}  # fmt: skip
    h = ev.summary["halflife"]
    best = traded(h)[2] if h else net
    return ev, later | {"net_1000": backtest.sharpe(net), "net_best_1000": backtest.sharpe(best)}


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


# --------------------------------------------------------------------------- from 09:35 on


def _from_0935(p: Panel) -> pl.DataFrame:
    """The first ``price`` of every session from 09:35 on, and the ``dollars`` and ``shares`` traded
    until 10:00."""
    from veyra.intraday import trade_buckets

    early = pl.col("bucket") <= 5
    return pl.concat([  # (month by month: all at once takes more than 6 GB)
        pl.scan_parquet(f).filter(opening._mine(p))
        .filter(pl.col("bucket").is_between(1, trade_buckets.POST - 1) & (pl.col("first") > 0))
        .group_by("security_id", "session_date").agg(
            price=pl.col("first").sort_by("bucket").first(),
            dollars=pl.col("dollar_volume").filter(early).cast(pl.Float64).sum(),
            shares=pl.col("volume").filter(early).cast(pl.Float64).sum(),
        ).collect()
        for f in _files(p, trade_buckets)
    ])  # fmt: skip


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
        df = _from_0935(p) if prices is None else prices
        return {"ret": _returns(p, opening._grid(p, df, ["price"])["price"])}

    return opening._kept(p, "at0935", files, ["ret"], make)["ret"]


def _returns(p: Panel, x: np.ndarray) -> np.ndarray:
    """From one price of a session to that of the next, 0 where there is none."""
    x = np.where(np.isfinite(p.close), np.where(x > 0, x, p.close), np.nan)
    return np.ascontiguousarray(np.nan_to_num(opening.open_to_open(p, x)[0]), dtype=np.float32)


def until_1000(p: Panel, prices: pl.DataFrame | None = None) -> dict[str, np.ndarray]:
    """``ret``: as ``at_0935``, at the average price (by volume) of 09:35 to 10:00, or the first one
    after it for a stock that did not trade then; ``impact``: of a trade in those minutes."""
    from veyra.intraday import trade_buckets

    def make():
        g = opening._grid(p, _from_0935(p) if prices is None else prices, ["price", "dollars", "shares"])
        with quiet():
            x = np.where(g["shares"] > 0, g["dollars"] / g["shares"], g["price"])
        return {"ret": _returns(p, x), "impact": _filled(p, impact(p, g["dollars"]))}

    return opening._kept(p, "until1000", _files(p, trade_buckets), ["ret", "impact"], make)


# --------------------------------------------------------------------------- costs


def _closing_dollars(p: Panel) -> np.ndarray:
    from veyra.intraday import trades

    a, z = (d.year for d in opening._span(p))
    lf = trades.scan(range(a, z + 1)).filter(opening._mine(p))
    df = lf.select("security_id", "session_date", **CLOSING).collect()
    g = opening._grid(p, df, tuple(CLOSING))
    return g["price"] * g["shares"]


def impact(p: Panel, auction: np.ndarray) -> np.ndarray:
    """``costs.impact_coef`` on the mean dollars of an auction, or of other minutes (``DAYS``
    sessions, a session without any is 0), known the day before. A stock without any gets the usual
    share of its volume."""
    sigma, adv = costs._inputs(p)
    dollars = np.where(np.isfinite(p.close), np.nan_to_num(auction), np.nan)
    mean = ops.delay(ops.ts_mean(dollars, DAYS), 1)
    with quiet():
        share = np.nanmedian(np.where(p.member & (mean > 0), mean / adv, np.nan), axis=1, keepdims=True)
        share = np.nan_to_num(ops.ffill(share), nan=0.0075)
        mean = np.where(mean > 0, mean, adv * share)
        out = costs.K_IMPACT * sigma / np.sqrt(mean)
    return out.astype(np.float32)


def _filled(p: Panel, x: np.ndarray) -> np.ndarray:
    """Unknown ones get the median stock of the session, as in ``costs``."""
    with quiet():
        med = np.nanmedian(np.where(p.member, x, np.nan), axis=1, keepdims=True)
        med = np.nan_to_num(ops.ffill(med), nan=float(np.nanmedian(med)))
    return np.ascontiguousarray(np.where(np.isfinite(x), x, med), dtype=np.float32)


def half_spreads(ctx: Ctx, day: np.ndarray) -> dict[str, np.ndarray]:
    """What a trade pays for the spread at each time of ``SPREAD``, from that of the ``day``
    (``costs``): more in the morning for the stocks that have reported since 09:25 of the day before."""
    out = {k: day * np.float32(x) for k, x in SPREAD.items()}
    e = ctx.view("open").events(REPORTS, ["fiscal_period"])
    t, i = e.select("_t", "_i").unique().to_numpy().T
    for k in ("open", "1000"):
        out[k][t, i] *= np.float32(REPORTED)
    return out


def costs_at(ctx: Ctx, at: str) -> dict[str, np.ndarray]:
    """``spread`` and ``impact`` of a trade at ``at`` (one of ``SPREAD``), for ``fast_eval``. Without
    the trade tables (made-up data) those of ``costs``."""
    from veyra.intraday import trades

    p = ctx.p
    files = _files(p, trades)
    if not files:
        return costs.model(p)

    def make():
        with quiet():
            out = {"spread": costs.half_spread(p), "close": impact(p, _closing_dollars(p)),
                   "open": impact(p, opening.auction_dollars(p))}  # fmt: skip
        return {k: _filled(p, x) for k, x in out.items()}

    got = opening._kept(p, "costs", files, ["spread", "close", "open"], make)
    # (the multiples stand in the name: with others the arrays are made again)
    kind = "spreads" + "-".join(f"{x:g}" for x in (*SPREAD.values(), REPORTED))
    spread = opening._kept(p, kind, [config.DATA_DIR / REPORTS], list(SPREAD),
                           lambda: half_spreads(ctx, got["spread"]))  # fmt: skip
    return {"spread": spread[at], "impact": until_1000(p)["impact"] if at == "1000" else got[at]}
