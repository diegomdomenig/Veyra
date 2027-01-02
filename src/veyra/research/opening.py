"""Data and evaluation of daily alphas that trade the opening auction (docs/lab/open_close.md).

Row t of such a score is decided at 09:25 of day t, traded in the opening auction of t and earns
the return from there to the opening auction of t+1. What an idea reads is the ordinary panel
``p``, here are the three things it lacks.

**The opening price** (``open_price``). The daily bar's ``open`` is the first trade at or after
09:30 on any exchange (equal to the open of the first regular minute bar on 99.9% of stock-days),
not the auction, which NYSE often holds seconds or minutes later. In 2012-2023 it is within half a
basis point of the auction price on 78% (2012) to 92% (2019) of stock-days, more than 10 bp off on
5-15% and more than 50 bp on 1-3%. Where they are far apart (200 bp and more, 14 months looked at)
the auction price is 1.2% from the median price of the five minutes after it, the daily open 2.8%,
and 99.9% of the auction prices lie inside the day's range: the auction is right, and an order for
the auction gets its price. So the trade
tables' ``open_auction_price`` is used, unless it fails one of these tests:

- at least ``MIN_SHARES`` (100) shares: the official open of a stock without an auction can be one
  odd lot, far off (OFIX 2019-02-26: 1 share at 74.44, all other trades near 57);
- inside the day's low and high (``RANGE_TOL``): only odd lots print outside;
- a whole or half cent from $1 up: any other price is the mean of two prints, the opening and a
  reopening after a halt (MLM 2012-05-16: 65.273, trades at 75 then).

Else the daily open stands in, also where the trade tables lack the stock (2.2% of stock-days).
Prices more than 10% from the daily open are kept (226 in 2012-2023, 82 of them in 2020, mostly
NYSE openings after the market-wide halts of March; looked at by hand, nearly all are real).

**The trading panel** (``trading_panel``): ``p`` with ``ret`` from open to open,

    ret[t] = (close[t-1] / open[t-1]) * ((open[t] * split[t] + div[t]) / close[t-1]) - 1

(the open of a day is after its split and without its dividend, which goes to who held it the
evening before). A day without a bar is valued at the last close, so the day after the last bar
earns what the stock did from its last open to its last close, times its delisting return, once;
a return that ``p`` does not know (``ret_unknown``) counts as 0, as in the close panel, and the
part of the day before it stays. Where nothing is earned ``ret`` is NaN.

**The state at 09:25** (``snapshot_arrays``, ``etf_series``), from ``veyra.intraday.premarket``.

``engine`` evaluates open alphas with ``fast_eval`` unchanged: it gets the trading panel and a
``TradingCtx``, which takes returns from the trading panel and everything known at the decision
from the ordinary context, through t-1.

Arrays of the cached panel are kept as memory maps under ``panel.research_dir()/opening``, in
folders named by the panel's contents and the tables they come from. Those of any other panel
(tests) are made in memory.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import shutil
import time
import weakref
from collections.abc import Callable, Mapping, Sequence
from dataclasses import replace
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import premarket as PM
from veyra.research import derived, evaluate, fast_eval, ops, panel, risk, snapshot
from veyra.research.alphas import Alpha, Ctx
from veyra.research.panel import Panel

log = logging.getLogger(__name__)

VERSION = 1  # bump when the arrays change
ROOT = panel.research_dir() / "opening"
KEEP = 3  # folders of each kind
MIN_SHARES = 100.0
RANGE_TOL = 1e-3
BLOCK = 512  # columns at a time
PRICES = ("open_price", "from_auction", "auction_dollars", "ret", "suspect")
RAW = PM.FIELDS
DERIVED = ("r_0925", "logp_0925")
FIELDS = RAW + DERIVED


# --------------------------------------------------------------------------- kept on disk


def _on_disk(p: Panel) -> bool:
    """Whether ``p`` is a panel file's memory map: what is made from it is worth keeping."""
    return isinstance(p.ret.base, np.memmap)


def _stamp(files: Sequence[Path]) -> str:
    h = hashlib.blake2b(f"v{VERSION}".encode(), digest_size=5)
    for f in files:
        st = f.stat()
        h.update(f"{f.name}|{st.st_size}|{st.st_mtime_ns}\n".encode())
    return h.hexdigest()


def _kept(
    p: Panel, kind: str, files: Sequence[Path], names: Sequence[str],
    make: Callable[[], Mapping[str, np.ndarray]],
) -> dict[str, np.ndarray]:  # fmt: skip
    """``make()``, read from disk when it was made before from the same panel and ``files``."""
    if not _on_disk(p):
        return dict(make())
    d = ROOT / f"{kind}_{snapshot._content_tag(p)}_{_stamp(files)}"
    if not (d / "meta.json").exists():
        t0 = time.time()
        tmp = d.with_name(f"{d.name}.{os.getpid()}.tmp")  # one per process
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        for k, v in make().items():
            np.save(tmp / f"{k}.npy", v)
        (tmp / "meta.json").write_text(json.dumps({"T": p.T, "N": p.N, "last": str(p.dates[-1])}))
        try:
            os.replace(tmp, d)
        except OSError:  # another process was first, and may be reading it
            shutil.rmtree(tmp, ignore_errors=True)
        _prune(kind, d)
        log.info("opening: made %s in %.0f s", d.name, time.time() - t0)
    return {k: derived._map(d / f"{k}.npy") for k in names}


def _prune(kind: str, current: Path) -> None:
    """Keep the ``KEEP`` newest of this module's folders of a kind (a folder in use stays)."""
    dirs = [d for d in ROOT.glob(f"{kind}_*") if d.is_dir() and d != current]
    day = time.time() - 86400
    made = sorted((d for d in dirs if d.suffix != ".tmp"), key=lambda d: d.stat().st_mtime)
    left = [d for d in dirs if d.suffix == ".tmp" and d.stat().st_mtime < day]
    for d in made[: max(len(made) - KEEP + 1, 0)] + left:
        shutil.rmtree(d, ignore_errors=True)


def _grid(p: Panel, df: pl.DataFrame, names: Sequence[str]) -> dict[str, np.ndarray]:
    """(T, N) float32 arrays of the columns ``names`` of ``df`` (security_id, session_date, ...),
    NaN without a row, in the panel's memory order."""
    ids = pl.DataFrame({"security_id": p.ids, "_i": np.arange(p.N)})
    df = df.join(ids, on="security_id").join(snapshot._session_frame(p.dates), on="session_date")
    t, i = df["_t"].to_numpy(), df["_i"].to_numpy()
    out = {}
    for c in names:
        out[c] = np.full((p.T, p.N), np.nan, dtype=np.float32, order="F")
        out[c][t, i] = df[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
    return out


def _span(p: Panel) -> tuple:
    return tuple(p.dates[k].astype("datetime64[D]").item() for k in (0, -1))


def _mine(p: Panel) -> pl.Expr:
    sel = pl.Series(list(p.ids), dtype=pl.String).implode()
    return pl.col("security_id").is_in(sel) & pl.col("session_date").is_between(*_span(p))


# --------------------------------------------------------------------------- the opening price


AUCTION = {"price": "open_auction_price", "shares": "open_auction_volume"}


def auctions(p: Panel) -> pl.DataFrame:
    """Price and shares of every opening auction of the panel's stocks (the tick-trade summary)."""
    from veyra.intraday import trades as TR

    lf = TR.scan(range(p.dates[0].item().year, p.dates[-1].item().year + 1)).filter(_mine(p))
    return lf.select("security_id", "session_date", **AUCTION).collect()


def _auction_files(p: Panel) -> list[Path]:
    from veyra.intraday import trades as TR

    a, z = (d.year for d in _span(p))
    last = z if config.HOLDOUT_OPEN else min(z, TR.HOLDOUT_START_YEAR - 1)
    return sorted(f for y in range(a, last + 1) for f in TR.parts_dir(y, TR.OUT_DIR).glob("*.parquet"))


def _prices(p: Panel, df: pl.DataFrame | None = None) -> dict[str, np.ndarray]:
    g = _grid(p, auctions(p) if df is None else df, tuple(AUCTION))
    price, shares = g["price"], g["shares"]
    with np.errstate(invalid="ignore"):
        cents = price.astype(np.float64) * 200  # (float32 holds a price to a few 1e-8 of it)
        whole = np.abs(cents - np.round(cents)) <= np.maximum(1e-3, 2e-7 * cents)
        good = (
            (price > 0)
            & (shares >= MIN_SHARES)
            & (price >= p.low * (1 - RANGE_TOL))
            & (price <= p.high * (1 + RANGE_TOL))
            & (whole | (price < 1))
        )
        daily = np.where(p.open > 0, p.open, np.nan)
    used = np.where(good, price, daily)
    used[~np.isfinite(p.close)] = np.nan
    ret, sus = open_to_open(p, used)
    return {
        "open_price": used, "from_auction": good,
        "auction_dollars": np.where(good, price * shares, np.nan).astype(np.float32),
        "ret": ret, "suspect": sus,
    }  # fmt: skip


def _last_bar(bar: np.ndarray) -> np.ndarray:
    """Row of the last True before each row, -1 when there is none."""
    at = np.where(bar, np.arange(bar.shape[0], dtype=np.int32)[:, None], -1)
    np.maximum.accumulate(at, axis=0, out=at)
    return np.concatenate([np.full((1, bar.shape[1]), -1, dtype=at.dtype), at[:-1]])


def _before(x: np.ndarray, at: np.ndarray) -> np.ndarray:
    return np.where(at >= 0, np.take_along_axis(x, np.maximum(at, 0), axis=0), np.nan)


def _overnight(p: Panel, j: slice, price: np.ndarray) -> np.ndarray:
    """Total return, in double precision, from the close of the last bar before each row to
    ``price`` of that row (columns ``j``). NaN where the panel cannot value the day's return."""
    close = p.close[:, j].astype(np.float64)
    bar = np.isfinite(close)
    split = np.where(bar, p.split[:, j], 1.0) if p.split is not None else 1.0
    div = np.where(bar, p.div[:, j], 0.0) if p.div is not None else 0.0
    r = (price.astype(np.float64) * split + div) / _before(close, _last_bar(bar)) - 1
    r[bar & ~np.isfinite(p.ret[:, j])] = np.nan
    return r


def open_to_open(p: Panel, price: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(return from open to open, suspect) for the opening prices ``price`` (module docstring)."""
    ret = np.empty(p.ret.shape, dtype=p.ret.dtype, order="F")
    sus = np.asfortranarray(p.suspect.copy())
    sus[1:] |= p.suspect[:-1]
    with np.errstate(invalid="ignore", divide="ignore"):
        for a in range(0, p.N, BLOCK):
            j = slice(a, a + BLOCK)
            bar = np.isfinite(p.close[:, j])
            on = _overnight(p, j, price[:, j])
            on = np.where(bar, on, p.ret[:, j])  # (a delisting return: no bar that day)
            day = np.full(on.shape, np.nan)  # open to close of the session before
            day[1:] = (p.close[:-1, j].astype(np.float64) / price[:-1, j]) - 1
            r = (1 + np.nan_to_num(day)) * (1 + np.nan_to_num(on)) - 1
            ret[:, j] = np.where(np.isfinite(day) | np.isfinite(on), r, np.nan)
    return ret, sus


def prices(p: Panel) -> dict[str, np.ndarray]:
    """``PRICES`` on the panel's grid: the opening price used, whether it is an auction's, the
    dollars traded in that auction (NaN where there is none), and ``ret`` and ``suspect`` of the
    trading panel."""
    return _kept(p, "prices", _auction_files(p) if _on_disk(p) else (), PRICES, lambda: _prices(p))


def auction_dollars(p: Panel) -> np.ndarray:
    """(T, N) dollars traded in the opening auction, NaN without one: how much an open alpha could
    trade. It is known after the auction, so an idea may use it through t-1 only."""
    return prices(p)["auction_dollars"]


_TRADING: dict[int, tuple[weakref.ref, Panel]] = {}


def trading_panel(p: Panel) -> Panel:
    """``p`` with open-to-open returns (module docstring), for evaluation only. Dates, members and
    prices are those of ``p``; ``suspect`` also flags the day after a suspect bar, whose return
    holds a part of it. The close-based ``r_on``, ``r_id`` and ``r_vwap`` are left out."""
    hit = _TRADING.get(id(p))
    if hit is not None and hit[0]() is p:
        return hit[1]
    for k in [k for k, (ref, _) in _TRADING.items() if ref() is None]:
        del _TRADING[k]
    got = prices(p)
    out = replace(p, ret=got["ret"], suspect=got["suspect"], close=p.close.view(),
                  r_on=None, r_id=None, r_vwap=None)  # fmt: skip
    # (``close`` as an array object of its own: ``price_tag`` remembers a panel by it)
    _TRADING[id(p)] = (weakref.ref(p), out)
    return out


# --------------------------------------------------------------------------- the state at 09:25


def _snapshot(p: Panel, df: pl.DataFrame | None = None) -> dict[str, np.ndarray]:
    if df is None:
        df = PM.scan().filter(_mine(p)).select("security_id", "session_date", *RAW).collect()
    out = _grid(p, df.filter(pl.col("last_0925") > 0), RAW)
    r = np.empty(p.ret.shape, dtype=p.ret.dtype, order="F")
    lp = np.empty(p.ret.shape, dtype=np.float64, order="F")
    with np.errstate(invalid="ignore", divide="ignore"):
        for a in range(0, p.N, BLOCK):
            j = slice(a, a + BLOCK)
            on = _overnight(p, j, out["last_0925"][:, j])
            r[:, j] = on
            at = _last_bar(np.isfinite(p.close[:, j]))
            lp[:, j] = _before(p.logp[:, j].astype(np.float64), at) + np.log1p(on)
    return out | {"r_0925": r, "logp_0925": lp}


def snapshot_arrays(p: Panel) -> dict[str, np.ndarray]:
    """``FIELDS`` on the panel's grid, NaN where the stock did not trade between 04:00 and 09:25
    (most do not: see ``coverage``). ``RAW`` as traded (``premarket``); ``r_0925``: total return
    from the last close to ``last_0925``, with the split and dividend of the day; ``logp_0925``:
    log total-return index at 09:25, so ``logp_0925[t] - logp[t-k]`` is the log return from the
    close of t-k. Raw values are not cleaned: with few bars or shares the price may be far off."""
    files = PM.files() if _on_disk(p) else ()
    return _kept(p, "snapshot", files, FIELDS, lambda: _snapshot(p))


def etf_series(
    p: Panel, ids: Mapping[str, str] | Sequence[str] | None = None
) -> dict[str, dict[str, np.ndarray]]:
    """The ETFs at 09:25 on the panel's sessions: {label: {field: (T,) float64}} with ``RAW``,
    ``r_0925`` (last close to ``last_0925``, with dividends), and of the whole day ``ret``,
    ``close`` and ``open`` (through t-1 for a decision of t). ``ids`` as in
    ``snapshot.etf_series``: {label: security_id}, a list of ids, or None for all by ticker."""
    from veyra.clean import prices as bars

    if ids is None:
        ids = snapshot.etf_ids()
    elif not isinstance(ids, Mapping):
        ids = {s: s for s in ids}
    sel = pl.col("security_id").is_in(pl.Series(sorted(set(ids.values())), dtype=pl.String).implode())
    daily = (
        bars.scan_research()
        .filter(sel & (pl.col("date") <= _span(p)[1]))
        .select("security_id", pl.col("date").alias("session_date"), "ret", "open",
                pl.col("close_clean").alias("close"), "split_factor", "dividend")
        .collect()
    )  # fmt: skip
    pre = PM.scan().filter(sel & pl.col("session_date").is_between(*_span(p)))
    pre = pre.select("security_id", "session_date", *RAW).collect()
    worth = pl.col("last_0925").cast(pl.Float64) * pl.col("split_factor") + pl.col("dividend")
    at = ["security_id", "session_date"]
    # before the open nobody knows whether there will be a bar of the day: its price of 09:25 counts
    alone = pre.join(daily, on=at, how="anti").select(
        *at, pl.lit(1.0).alias("split_factor"), pl.lit(0.0).alias("dividend"))  # fmt: skip
    df = (
        pl.concat([daily, alone], how="diagonal_relaxed")
        .sort(at)
        .with_columns(pl.col("close").forward_fill().shift(1).over("security_id").alias("_pc"))
        .join(pre, on=at, how="left")
        .with_columns((worth / pl.col("_pc") - 1).alias("r_0925"))
        .join(snapshot._session_frame(p.dates), on="session_date")
    )
    out = {}
    for label, sid in ids.items():
        s = df.filter(pl.col("security_id") == sid)
        out[label] = {}
        for c in (*RAW, "r_0925", "ret", "close", "open"):
            a = out[label][c] = np.full(p.T, np.nan)
            a[s["_t"].to_numpy()] = s[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
    return out


def coverage(p: Panel, rank: np.ndarray | None = None) -> pl.DataFrame:
    """Share of the tradable stocks with a trade before 09:25, by year and third of liquidity
    (``rank``: ``ctx.liq_rank(63)``, 63-session dollar volume)."""
    last = snapshot_arrays(p)["last_0925"]
    n = snapshot_arrays(p)["n_minutes_0925"]
    rank = ops.cs_rank(ops.ts_mean(p.dv, 63), p.primary) if rank is None else rank
    years = p.dates.astype("datetime64[Y]").astype(int) + 1970
    rows = []
    for y in np.unique(years):
        s = years == y
        u, has, five = p.primary[s], np.isfinite(last[s]), n[s] >= 5
        row = {"year": int(y), "stock_days": int(u.sum()), "all": float(has[u].mean())}
        for name, (a, b) in evaluate.SIZE_BUCKETS.items():
            m = u & (rank[s] >= a) & (rank[s] < b)
            row |= {name: float(has[m].mean()), f"{name}_5min": float(five[m].mean())}
        rows.append(row)
    return pl.DataFrame(rows)


# --------------------------------------------------------------------------- evaluation


class TradingCtx(Ctx):
    """What the evaluator reads, for a trade in the opening auction. ``p`` is the trading panel, so
    forward returns, the market and the factor returns run from open to open; what a decision at
    09:25 of t knows comes from the ordinary context ``src``, as of the close of t-1: row t of
    this context is the state at 09:25, so ``style_lag`` is 0 and lag k here is lag k+1 there.
    Nothing else can be read from it: an idea gets ``src``."""

    style_lag = 0
    _STYLE = re.compile(r"style_([a-z]+)(?:_lag(\d+))?$")
    _FROM_RETURNS = ("mkt", "factor_returns", "mrfactor_", "fwd")

    def __init__(self, p: Panel, src: Ctx):
        super().__init__(p, start_row=src.start_row)
        self.src = src
        self._folder: Path | None = None
        if src._persist and _on_disk(src.p):
            # the factors hang on the styles too: on the fundamentals and the code behind them
            sig = hashlib.blake2b(digest_size=8)
            sig.update(f"v{VERSION}|{derived.signature(src)}|{snapshot._content_tag(p)}".encode())
            self._folder = ROOT / f"factors_{sig.hexdigest()}"
            _prune("factors", self._folder)

    def get(self, key, fn, double=False):
        if m := self._STYLE.match(key):
            return risk.exposure(self.src, m[1], int(m[2] or 0) + 1)
        if key.startswith("inverse_vol"):
            return evaluate.inverse_vol(self.src)
        if key == "univ_packed" or key.startswith("rows_"):
            return self.src.get(key, fn, double)
        if not key.startswith(self._FROM_RETURNS):
            raise KeyError(f"{key!r} is not for the evaluation of open alphas: ask the ordinary "
                           "context")  # fmt: skip
        if key not in self._cache:
            keep = self._folder is not None and derived.persistent(key)
            self._cache[key] = self._stored(key, fn) if keep else fn()
        return self._cache[key]

    def _stored(self, key: str, fn) -> np.ndarray:
        path = self._folder / f"{key}.npy"
        if not path.exists():
            value = fn()
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_name(f"{key}.{os.getpid()}.tmp.npy")
            np.save(tmp, value)
            try:
                os.replace(tmp, path)
            except OSError:  # another process wrote it first
                tmp.unlink(missing_ok=True)
        return derived._map(path)

    @property
    def sic(self) -> np.ndarray:
        return self.src.sic

    @property
    def lr(self) -> np.ndarray:
        """Close to close: what the momentum and reversal factors rank on, through t-1."""
        return self.src.lr

    def liq_rank(self, w: int = 63) -> np.ndarray:
        """As of t-1 (made anew on each call: the engine asks once)."""
        return ops.delay(self.src.liq_rank(w), 1)


def trading(p: Panel, ctx: Ctx) -> tuple[Panel, TradingCtx]:
    """The (panel, context) that ``evaluate.evaluate`` or ``fast_eval.Engine`` take for an open
    alpha's score; the score itself is made from ``p`` and ``ctx``."""
    tp = trading_panel(p)
    return tp, TradingCtx(tp, ctx)


class OpenEngine(fast_eval.Engine):
    """``fast_eval.Engine`` on the trading panel; an alpha's score comes from the ordinary one."""

    # the same in both kinds (universe, industries, exposures through t-1, costs, one buffer)
    SHARED = ("lay", "n", "cols", "W", "grp", "lay_w", "_styles", "cost", "_book")

    def __init__(self, p, ctx, cost_model, window, threads, whole, close):
        tp, tctx = trading(p, ctx)
        super().__init__(tp, tctx, None if close else cost_model, window, threads, whole)
        if close is not None:
            if close.p is not p or (close.b0, close.rows, close.all) != (
                self.b0, self.rows, self.all):  # fmt: skip
                raise ValueError("the other engine is of another panel, window or extent")
            for k in self.SHARED:
                setattr(self, k, getattr(close, k))

    def evaluate(self, a: Alpha, raw: np.ndarray | None = None, **kw) -> evaluate.Evaluation:
        raw = a.fn(self.ctx.src.p, self.ctx.src) if raw is None else raw
        return super().evaluate(a, raw, **kw)


def engine(
    p: Panel, ctx: Ctx, cost_model: dict | None = None, window: str = "ex",
    threads: int | None = None, *, whole: bool = False, close: fast_eval.Engine | None = None,
) -> OpenEngine:  # fmt: skip
    """The engine of alphas that trade the opening auction; equal to ``evaluate.evaluate`` on
    ``trading(p, ctx)``. ``p`` and ``ctx`` are the ordinary ones. ``close``: the engine of the same
    panel and window for the closing auction; the two then hold one copy of what they have in
    common (and its cost model), and must be used one at a time.

    Costs are those of the closing auction: 5 basis points a side in the headline, and the same
    model by spread and impact on the whole day's volume. An auction has one price and no spread,
    but the opening one is small: 0.7-0.8% of the median stock's volume of the day ($60,000 in the
    least liquid third in 2023, $1.5 million in the most liquid), a quarter of its closing
    auction in 2012 and 7% of it in 2023 (``auction_dollars``). For a large book the 5 bp are too
    kind, above all in small stocks: they rank the alphas, they do not say what a book can hold."""
    return OpenEngine(p, ctx, cost_model, window, threads, whole, close)
