"""Round-3 intraday engine: turns a table of decisions into priced trades.

A rule produces a **trades frame**, one row per decision:

- ``security_id``, ``session`` (date), ``side`` (+1 / -1) and ``t``: minutes after 09:30 at which
  the decision is taken. It may use the minutes that *start* before ``t`` (0..t-1) and anything
  known by then; -5 is 09:25, the last decision for the opening auction;
- optional: ``weight`` (default 1), ``limit`` / ``stop`` / ``target`` (prices as traded that
  session), ``exit_t`` (minute after 09:30 at which a ``"minute"`` exit starts), ``expire`` (last
  minute a resting limit is live), ``hedge`` (an ETF ticker, null = none), ``beta``. Any other
  column is carried into the result.

``run(trades, Spec(...))`` prices them; the rules are ``docs/alpha_research/intraday3/
testing_rules.md``.

**Entry** (``Spec.entry``)

Every entry is cut to 10% of the dollar volume it trades in (``frac``); statistics are per dollar
traded.

- ``vwap``: VWAP of the ``width`` minutes from ``t + delay`` (from 09:30 for an earlier decision);
  no volume there drops the trade;
- ``moo`` / ``moc``: the opening / closing auction price. Decision by 09:25, or strictly before
  the name's closing cut-off;
- ``loo`` / ``loc``: the same with ``limit``: fills only when the auction price is strictly better,
  up to 5% of the auction's volume. The hedge follows once the fill is known: the minute after the
  stock's auction printed, or (``loc``) the ETF's close, at the cost of a trade outside the auction:
  SPY trades on after 16:00. ``Spec.loc_hedge="open"`` waits for the next open, which leaves the
  night unhedged (every result before 2026-12-22);
- ``limit``: rests at ``limit`` from minute ``t + 1`` to ``expire`` (default: the last minute) and
  fills in the first minute that trades strictly through it, at the limit, up to 10% of that
  minute's volume. Not filled: no trade, no cost, counted. An order the price had already passed
  before it was live is filled at the market: that minute's VWAP, never worse than the limit;

**Exit** (``Spec.exit``, ``days`` sessions after the entry session)

- ``hold``: ``hold`` minutes after the entry window starts (same session);
- ``minute``: from minute ``at`` (or the row's ``exit_t``); ``open`` (needs ``days`` >= 1);
  ``close``: the closing auction, or the 15:55-16:00 VWAP for a trade entered after the cut-off;
- continuous exits use the VWAP of ``width`` minutes. Without volume there, the next minute that
  trades; past the end of the session, the close;
- same-session trades may also have a stop (``stop`` or ``stop_bps``: triggers when a minute's low
  reaches it, filled at the next minute's VWAP) and a target (``target`` or ``target_bps``: a resting
  limit, filled when a minute trades strictly through it; at the market when the price had passed it
  before the position was open). Both in one minute counts as the stop.

**A name without a bar on the exit session** (halted, or gone) leaves at the close of its first bar
in the next 10 sessions (``x_flag`` = "late"), else at its last close times its delisting return
("gone"). It is never dropped for that: at the decision nobody knew. An exit after the window's
last session is never read; such trades are dropped and counted.

**Returns** over nights are total returns (splits, dividends), for the hedge as well. The hedge ETF
trades at the times the stock actually traded (after a limit fill: the next minute).

**Costs** (``costs.CostModel``, spread model ``quote2``; ETFs at measured spreads): half-spread by
half hour, impact and fees for marketable orders; ``auction_bps`` and fees in auctions; fees only for
resting limits. One hedge order per entry time for the batch's net exposure. Shorts held overnight
pay borrow by calendar day. ``cost`` is at ``CostModel.notional`` a trade, ``cost_100k`` at $100,000.

**Rule 201**: a short that would be marketable is dropped once the name has traded 10% below its
previous close that session (by minute lows before the decision), or did the session before.

``Result.drops`` counts every trade left out, by reason.
"""

from __future__ import annotations

import functools
import json
import logging
import re
from collections import Counter
from dataclasses import dataclass, field, replace
from datetime import UTC, date, datetime

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import minute as M
from veyra.research import borrow, ph
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

ANN = 252
NMIN, NMIN_EARLY = 390, 210
LAST_MOO = -5  # 09:25
AUCTION_CAP, MINUTE_CAP = 0.05, 0.10
TOL = 1e-6  # minute lows and highs are single precision: equal to a limit within this is a touch
LATE_EXIT = 10  # sessions a missing name's exit may slip
BIG = 100_000.0
CHUNK = 20_000  # trades priced at once
TIERS = ((500, "1-500"), (1000, "501-1000"), (10**9, "1001-2000"))
VWAP, OPEN, CLOSE, LIMIT, NONE = 0, 1, 2, 3, 4  # how a leg was filled
ENTRIES = ("vwap", "moo", "moc", "loo", "loc", "limit")
EXITS = ("hold", "minute", "open", "close")
RUNS = R.ROOT / "runs.parquet"
CUTS = R.ROOT / "cuts"


@dataclass(frozen=True)
class Spec:
    entry: str = "vwap"
    exit: str = "close"
    hold: int = 30
    at: int = 0
    days: int = 0
    width: int = 3
    delay: int = 0
    stop_bps: float | None = None
    target_bps: float | None = None
    hedge: str | None = "SPY"  # for rows without a ``hedge`` column
    early: bool = False  # trade 13:00 closes too
    cost: C.CostModel = field(default_factory=lambda: C.CostModel(spread_model="quote2"))
    loc_hedge: str = "close"  # when a limit-on-close fill is hedged: "close" or the next "open"

    def __post_init__(self) -> None:
        if self.loc_hedge not in ("close", "open"):
            raise ValueError(f"unknown loc_hedge {self.loc_hedge!r}")
        if self.entry not in ENTRIES or self.exit not in EXITS:
            raise ValueError(f"unknown entry / exit {self.entry!r} / {self.exit!r}")
        if self.exit == "open" and self.days < 1:
            raise ValueError("an exit at the open needs days >= 1")
        if self.entry in ("moc", "loc") and self.days < 1:
            raise ValueError("an entry in the closing auction needs days >= 1")
        if self.exit == "hold" and (self.days or self.hold < self.width):
            raise ValueError("hold: same session, and at least the entry window's width")
        if (self.stop_bps or self.target_bps) and self.days:
            raise ValueError("stops and targets are for same-session trades")
        if self.cost.spread_model != "quote2":
            raise ValueError("round 3 uses the quote2 spread model")

    def describe(self) -> str:
        d = {k: getattr(self, k) for k in ("entry", "exit", "days", "width", "delay", "hedge")}
        for k in ("hold", "at", "stop_bps", "target_bps", "early"):
            if getattr(self, k):
                d[k] = getattr(self, k)
        if self.entry == "loc" and self.hedge:
            d["loc_hedge"] = self.loc_hedge
        return ", ".join(f"{k}={v}" for k, v in d.items()) + "; " + self.cost.describe()


@dataclass
class Result:
    name: str
    spec: Spec
    window: str
    trades: pl.DataFrame
    drops: dict[str, int]
    sessions: np.ndarray
    cuts: pl.DataFrame

    def __repr__(self) -> str:
        n = self.trades.height
        if not n:
            return f"{self.name}: no trades; dropped {self.drops}"
        c = {r["value"]: r for r in self.cuts.filter(pl.col("cut") == "all").iter_rows(named=True)}
        h, u = c["hedged"], c["unhedged"]
        return (f"{self.name}: {n:,} trades on {h['days']} sessions; gross {h['bps']:.1f} bp "
                f"(t {h['t']:.1f}, day mean {h['day_bps']:.1f}), unhedged {u['bps']:.1f} "
                f"(t {u['t']:.1f}); cost {h['cost']:.1f} bp, {h['cost_100k']:.1f} at $100k; Sharpe "
                f"gross {h['sharpe']:.2f} net {h['sharpe_net']:.2f}; dropped {self.drops}")  # fmt: skip


# --------------------------------------------------------------------------- reference data


@functools.lru_cache(maxsize=3)
def days(year: int) -> pl.DataFrame:
    MP._check(year)
    x = pl.read_parquet(R.days_path(year))
    # whether the name fell 10% during the session itself (true when its next row is missing):
    # only those need their minutes read to see when. For the engine alone: it is the future
    nxt = pl.col("ssr_prev").shift(-1).over("security_id", order_by="s")
    return x.with_columns(nxt.fill_null(True).alias("ssr_day"))


@functools.lru_cache(maxsize=3)
def _hs(year: int) -> np.ndarray:
    MP._check(year)
    return np.load(R.hs_path(year), mmap_mode="r")


@functools.lru_cache(maxsize=3)
def _minutes(year: int) -> MP.Minutes:
    m = MP.load_year(year, MP.REGULAR)
    s = days(year).select("date").unique().sort("date")["date"].to_numpy()
    if not np.array_equal(s.astype("datetime64[D]"), m.dates):
        raise ValueError(f"{year}: the reference and minute panels have different sessions")
    return m


@functools.lru_cache(maxsize=1)
def calendar() -> pl.DataFrame:
    """Every session of the reference tables: ``s``, ``date``, ``early``, ``first`` (its
    year's first ``s``)."""
    fs = sorted((R.ROOT / "days").glob("????.parquet"))
    fs = [f for f in fs if int(f.stem) <= config.RESEARCH_END.year]
    c = pl.scan_parquet(fs).select("s", "date", "early").unique().sort("s").collect()
    return c.with_columns(pl.col("s").min().over(pl.col("date").dt.year()).alias("first"))


# --------------------------------------------------------------------------- pricing


class _Rows:
    """The minutes of the name-days ``(d, j)`` (repeats allowed) of one year."""

    def __init__(self, year: int, d: np.ndarray, j: np.ndarray) -> None:
        self._m = m = _minutes(year)
        key = d.astype(np.int64) * len(m.ids) + j
        u, self.inv = np.unique(key, return_inverse=True)
        self._d, self._j = u // len(m.ids), u % len(m.ids)

    # read when first used: trades between auctions need none of it
    @functools.cached_property
    def px(self) -> np.ndarray:
        return np.asarray(self._m.px[self._d, self._j], dtype=np.float64)

    @functools.cached_property
    def vol(self) -> np.ndarray:
        v = np.asarray(self._m.volume[self._d, self._j], np.float64)
        return np.where(np.isfinite(self.px), v, 0.0)

    @functools.cached_property
    def cv(self) -> np.ndarray:
        return np.hstack([np.zeros((len(self._d), 1)), np.cumsum(self.vol, axis=1)])

    @functools.cached_property
    def cpv(self) -> np.ndarray:
        x = np.cumsum(np.nan_to_num(self.px) * self.vol, axis=1)
        return np.hstack([np.zeros((len(self._d), 1)), x])

    @functools.cached_property
    def nxt(self) -> np.ndarray:
        n = np.where(self.vol > 0, np.arange(NMIN), NMIN)
        return np.minimum.accumulate(n[:, ::-1], axis=1)[:, ::-1]

    def low_of(self, i: np.ndarray) -> np.ndarray:
        """Minute lows of the trades ``i`` only."""
        u, inv = np.unique(self.inv[i], return_inverse=True)
        return np.asarray(self._m.low[self._d[u], self._j[u]])[inv]

    @functools.cached_property
    def low(self) -> np.ndarray:
        return np.asarray(self._m.low[self._d, self._j])

    @functools.cached_property
    def high(self) -> np.ndarray:
        return np.asarray(self._m.high[self._d, self._j])

    @functools.cached_property
    def prv(self) -> np.ndarray:
        """The last minute that traded, up to each one (-1: none yet)."""
        return np.maximum.accumulate(np.where(self.vol > 0, np.arange(NMIN), -1), axis=1)

    def last(self, a: np.ndarray) -> np.ndarray:
        """The price of the last minute that traded before minute ``a`` (NaN: none)."""
        r = self.inv
        k = np.where(a > 0, self.prv[r, np.clip(a - 1, 0, NMIN - 1)], -1)
        return np.where(k >= 0, self.px[r, np.maximum(k, 0)], np.nan)

    def vwap(self, a: np.ndarray, w: np.ndarray | int, end: np.ndarray, roll: bool,
             ) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
        """(price, dollar volume) of minutes [a, a + w) before ``end``. ``roll``: a window
        without volume takes the next minute that trades (NaN when none does)."""
        r = self.inv
        a = np.clip(a, 0, end)
        if (a >= end).all():
            return np.full(a.size, np.nan), np.zeros(a.size)
        b = np.minimum(a + w, end)
        v = self.cv[r, b] - self.cv[r, a]
        dv = self.cpv[r, b] - self.cpv[r, a]
        with np.errstate(invalid="ignore", divide="ignore"):
            p = np.where(v > 0, dv / v, np.nan)
        if roll:
            i = np.flatnonzero((v <= 0) & (a < end))
            n = self.nxt[r[i], a[i]]
            ok = n < end[i]
            p[i[ok]] = self.px[r[i[ok]], n[ok]]
        return p, dv


def _better(p: np.ndarray, lim: np.ndarray, side: np.ndarray) -> np.ndarray:
    """The better of price ``p`` and the limit for an order of this side."""
    return np.where(side * (lim - p) > 0, p, lim)


def _first(hit: np.ndarray, a: np.ndarray, e: np.ndarray) -> np.ndarray:
    """First minute in [a, e) where ``hit`` (n, 390) is true, else ``NMIN``."""
    i = np.arange(NMIN)
    h = hit & (i >= a[:, None]) & (i < e[:, None])
    return np.where(h.any(axis=1), h.argmax(axis=1), NMIN)


def _day_rows(keys: pl.DataFrame, years: list[int], cols: list[str]) -> pl.DataFrame:
    """The reference rows of ``keys`` (``security_id``, ``s``), in their order; nulls where the
    name has no bar."""
    parts = [
        days(y).select("security_id", "s", *cols).join(
            keys.select("security_id", "s").unique(), on=["security_id", "s"], how="semi")
        for y in years
    ]  # fmt: skip
    return keys.select("security_id", "s").join(
        pl.concat(parts), on=["security_id", "s"], how="left", maintain_order="left"
    )


EXIT_COLS = ["date", "j", "close", "open", "split", "div", "pc", "tr", "trp", "early", "dlret"]


def _exit_rows(ids: np.ndarray, s0: np.ndarray, s1: np.ndarray, years: list[int]) -> pl.DataFrame:
    """The bar each position leaves on: session ``s1``, else the first within ``LATE_EXIT``
    sessions ("late"), else the name's last bar from ``s0`` on ("gone")."""
    k = pl.DataFrame({"security_id": ids, "s": s1.astype(np.int32), "s0": s0.astype(np.int32)})
    k = k.with_row_index("_i")
    d = pl.concat([days(y).select("security_id", "s", *EXIT_COLS) for y in years])
    d = d.join(k.select("security_id").unique(), on="security_id", how="semi")
    d = d.with_columns(pl.col("s").alias("sx")).sort("s")
    k = k.sort("s")
    a = k.join_asof(d, on="s", by="security_id", strategy="forward", tolerance=LATE_EXIT,
                    check_sortedness=False)  # fmt: skip
    a = a.with_columns(pl.when(pl.col("sx") > pl.col("s")).then(pl.lit("late"))
                       .when(pl.col("sx") == pl.col("s")).then(pl.lit("")).alias("x_flag"))  # fmt: skip
    miss = a.filter(pl.col("sx").is_null()).select("_i", "security_id", "s", "s0")
    if miss.height:
        b = miss.join_asof(d, on="s", by="security_id", strategy="backward",
                           check_sortedness=False)  # fmt: skip
        b = b.filter(pl.col("sx") >= pl.col("s0")).with_columns(pl.lit("gone").alias("x_flag"))
        a = pl.concat([a.filter(pl.col("sx").is_not_null()), b.select(a.columns)])
    return k.select("_i").join(a, on="_i", how="left").sort("_i")


def _chain(pe, c0, tr0, px, x: dict, same: np.ndarray, gone: np.ndarray) -> np.ndarray:
    """Total return from ``pe`` on the entry session to ``px`` on the exit session."""
    with np.errstate(invalid="ignore", divide="ignore"):
        night = (c0 / pe) * (x["trp"] / tr0) * (px * x["split"] + x["div"]) / x["pc"] - 1
        # the name's last bar may be the entry session's own
        held = np.where(x["tr"] == tr0, c0 / pe, (c0 / pe) * (x["tr"] / tr0))
        out = np.where(same, px / pe - 1, night)
        return np.where(gone, held * (1 + np.nan_to_num(x["dlret"])) - 1, out)


def _arr(df: pl.DataFrame, c: str, dtype=np.float64) -> np.ndarray:
    x = df[c]
    if dtype is np.float64:
        return x.cast(pl.Float64).fill_null(np.nan).to_numpy().copy()
    if dtype is bool:
        return x.fill_null(False).to_numpy().copy()
    return x.fill_null(-1).to_numpy().astype(dtype)


def _half_spread(year: np.ndarray, d: np.ndarray, j: np.ndarray, minute: np.ndarray) -> np.ndarray:
    out = np.full(d.size, np.nan)
    hh = np.clip(minute, 0, NMIN - 1) // 30
    for y in np.unique(year):
        t = _hs(int(y))
        i = np.flatnonzero((year == y) & (j >= 0))
        out[i] = t[d[i], hh[i], j[i]]
        bad = i[~np.isfinite(out[i])]
        if bad.size:  # no estimate: that session's median name
            for q in bad:
                out[q] = np.nanmedian(t[d[q], hh[q]])
    return np.where(np.isfinite(out), out, 5e-4)


def _prepare(tr: pl.DataFrame, spec: Spec, window: str, drops: Counter) -> pl.DataFrame:
    """Checks the frame, fills the optional columns, adds the entry session's reference row and
    drops what may not trade."""
    need = {"security_id", "session", "t", "side"}
    if need - set(tr.columns):
        raise ValueError(f"trades lack {sorted(need - set(tr.columns))}")
    if tr.select(pl.any_horizontal(pl.col(sorted(need)).is_null()).any()).item():
        raise ValueError("null security_id / session / t / side")
    if not tr["side"].is_in([-1, 1]).all():
        raise ValueError("side must be +1 or -1")
    if spec.entry in ("loo", "loc", "limit") and "limit" not in tr.columns:
        raise ValueError(f"entry {spec.entry!r} needs a limit column")
    n = tr.height
    tr = tr.unique(["security_id", "session", "t", "side"], keep="first", maintain_order=True)
    drops["duplicate"] += n - tr.height
    fill = {"weight": 1.0, "limit": None, "stop": None, "target": None, "exit_t": None,
            "expire": None, "beta": 1.0}  # fmt: skip
    tr = tr.with_columns(
        *[pl.lit(v, dtype=pl.Float64).alias(k) for k, v in fill.items() if k not in tr.columns],
        *([] if "hedge" in tr.columns else [pl.lit(spec.hedge, dtype=pl.String).alias("hedge")]),
    )
    tr = tr.with_columns(pl.col("t").cast(pl.Int32), pl.col("side").cast(pl.Int8),
                         *[pl.col(c).cast(pl.Float64) for c in fill])  # fmt: skip
    a, z = ph.window(window)
    k = tr.height
    tr = tr.filter(pl.col("session").is_between(a, z))
    drops["outside window"] += k - tr.height
    ref = ["s", "j", "member", "etf", "close", "open", "open_ok", "open_vol", "open_t", "close_vol", "tr",
           "ref", "ssr_prev", "ssr_day", "sigma", "adv", "rank", "borrow", "cutoff", "early"]  # fmt: skip
    clash = set(ref) & set(tr.columns)
    if clash:
        raise ValueError(f"columns {sorted(clash)} are the engine's: rename them")
    out = []
    for y in sorted(tr["session"].dt.year().unique().to_list()):
        x = tr.filter(pl.col("session").dt.year() == y)
        d = days(y).select(pl.col("date").alias("session"), "security_id", *ref)
        x = x.join(d, on=["session", "security_id"], how="left", maintain_order="left")
        x = x.with_columns(pl.lit(y, dtype=pl.Int32).alias("_y"))
        ok = (pl.col("member") | pl.col("etf").is_not_null()) & (pl.col("j") >= 0)
        for why, keep in (("not a member", ok.fill_null(False)),
                          ("early close", pl.lit(spec.early) | ~pl.col("early"))):  # fmt: skip
            k = x.height
            x = x.filter(keep)
            drops[why] += k - x.height
        if spec.entry in ("loo", "loc"):  # most never fill: leave them before reading minutes
            px = pl.col("open" if spec.entry == "loo" else "close")
            hit = (pl.col("side") * (pl.col("limit") - px) > 0).fill_null(False)
            k = x.height
            x = x.filter(hit)
            drops["limit not filled"] += k - x.height
        out.append(x.sort("s", "security_id", "t", "side"))
    return pl.concat(out) if out else tr


def _entry(x: pl.DataFrame, spec: Spec, rows: _Rows, drops: Counter) -> dict:
    """Entry fills of one chunk: price, filled share, kind, first minute held, hedge window."""
    n = x.height
    side, t = _arr(x, "side", np.int64), _arr(x, "t", np.int64)
    end = np.where(_arr(x, "early", bool), NMIN_EARLY, NMIN)
    cut = _arr(x, "cutoff", np.int64) - M.REG_OPEN_MIN
    ok, why = np.ones(n, bool), []
    out = {"frac": np.ones(n), "dv": np.full(n, np.inf), "late_fill": np.zeros(n, bool)}

    def drop(mask, reason):
        nonlocal ok
        m = ok & mask
        if m.any():
            why.append((reason, int(m.sum())))
        ok = ok & ~mask

    if spec.entry in ("moo", "loo", "moc", "loc"):
        op = spec.entry in ("moo", "loo")
        printed = np.where(_arr(x, "open_t", np.int64) > 0, _arr(x, "open_t", np.int64), 5)
        drop(t > LAST_MOO if op else t >= cut, "too late for the auction")
        px = _arr(x, "open" if op else "close")
        dv = _arr(x, "open_vol" if op else "close_vol") * px
        if spec.entry in ("loo", "loc"):
            lim = _arr(x, "limit")
            drop(~np.isfinite(lim), "no limit price")
            drop(~(side * (lim - px) > 0), "limit not filled")
            with np.errstate(invalid="ignore"):
                out["frac"] = np.minimum(1.0, AUCTION_CAP * np.nan_to_num(dv) / spec.cost.notional)
            drop(out["frac"] <= 0, "no auction volume")
        out.update(px=px, dv=np.nan_to_num(dv) * AUCTION_CAP / spec.cost.max_participation,
                   kind=np.full(n, OPEN if op else CLOSE), start=np.where(op, 0, end),
                   held=np.where(op, printed, end), hw=np.full(n, spec.width))  # fmt: skip
        if spec.entry == "loo":  # a fill is known once the auction prints: hedged from then on
            out.update(hk=np.full(n, VWAP), hstart=printed, hw=np.ones(n, np.int64))
    elif spec.entry == "vwap":
        a = np.maximum(t, 0) + spec.delay
        drop(a >= end, "after the close")
        px, dv = rows.vwap(a, spec.width, end, roll=False)
        out.update(px=px, dv=dv, kind=np.full(n, VWAP), start=a, held=a + spec.width,
                   hw=np.full(n, spec.width))  # fmt: skip
        drop(~np.isfinite(px), "no volume at entry")
    else:
        lim = _arr(x, "limit")
        drop(~np.isfinite(lim), "no limit price")
        exp = x["expire"].fill_null(NMIN - 1).to_numpy().astype(np.int64)
        if spec.exit == "minute" and not spec.days:  # nothing to open once it is time to leave
            exp = np.minimum(exp, x["exit_t"].fill_null(spec.at).to_numpy().astype(np.int64) - 2)
        r = rows.inv
        with np.errstate(invalid="ignore"):
            hit = np.where(side[:, None] > 0, rows.low[r] < lim[:, None] * (1 - TOL),
                           rows.high[r] > lim[:, None] * (1 + TOL))  # fmt: skip
        f = _first(hit & (rows.vol[r] > 0), np.maximum(t + 1, 0), np.minimum(exp + 1, end))
        drop(f >= NMIN, "limit not filled")
        fc = np.minimum(f, NMIN - 1)
        dv = rows.vol[r, fc] * np.nan_to_num(lim)
        out["frac"] = np.minimum(1.0, MINUTE_CAP * dv / spec.cost.notional)
        # passed before it was live: not a resting order but one filled at the market
        live = np.maximum(t + 1, 0)
        gone = (f == live) & (side * (lim - rows.last(live)) > 0)
        px = np.where(gone, _better(rows.vwap(fc, 1, end, roll=False)[0], lim, side), lim)
        # the hedge follows the fill: the next minute (the fill's own when it is the last)
        out.update(px=px, dv=dv, kind=np.where(gone, VWAP, LIMIT), start=np.minimum(fc + 1, end - 1),
                   held=fc + 1, hw=np.ones(n, np.int64), fill_t=fc)  # fmt: skip
    drop(~(np.isfinite(out["px"]) & (out["px"] > 0)), "no entry price")
    with np.errstate(invalid="ignore"):  # never more than the cap of what traded there
        out["frac"] = np.minimum(out["frac"], spec.cost.max_participation * np.nan_to_num(out["dv"])
                                 / spec.cost.notional)  # fmt: skip
    drop(~(out["frac"] > 0), "no volume at entry")
    out.setdefault("hk", out["kind"])
    out.setdefault("hstart", out["start"])

    if spec.entry != "limit" and (side < 0).any():  # Rule 201: known by minute lows before t
        hit = _arr(x, "ssr_prev", bool) & (side < 0)
        lv = R.SSR_DROP * _arr(x, "ref")
        q = np.flatnonzero((side < 0) & (t > 0) & ~hit & _arr(x, "ssr_day", bool))
        if q.size:
            with np.errstate(invalid="ignore"):
                f = _first(rows.low_of(q) <= lv[q, None] * (1 + TOL), np.zeros(q.size, np.int64),
                           np.minimum(t[q], NMIN))  # fmt: skip
            hit[q] = f < NMIN
        drop(hit, "Rule 201")
    for reason, k in why:
        drops[reason] += k
    out.update(ok=ok, end=end, side=side, late=out["held"] >= cut)
    return out


def _same_day_exit(x: pl.DataFrame, spec: Spec, e: dict, rows: _Rows) -> dict:
    """Exit of same-session trades: kind, start minute, width, price."""
    n, end, side = x.height, e["end"], e["side"]
    w = np.full(n, spec.width)
    kind = np.full(n, VWAP)
    if spec.exit == "close":
        a, kind = end.copy(), np.where(e["late"], VWAP, CLOSE)
        a, w = np.where(e["late"], end - 5, a), np.where(e["late"], 5, w)
    elif spec.exit == "hold":
        a = e["start"] + spec.hold
    else:
        ex = x["exit_t"].fill_null(spec.at).to_numpy().astype(np.int64)
        a = ex
    if spec.entry in ("moo", "loo"):  # the auction came after the planned exit: out right away
        a = np.where(kind == VWAP, np.maximum(a, e["held"]), a)
    overlap = a < e["held"]  # the exit would start before the entry is done
    over = (kind == VWAP) & (a >= end)  # into the closing auction, if it can still be reached
    a, w = np.where(over & e["late"], end - 5, a), np.where(over & e["late"], 5, w)
    kind = np.where(over & ~e["late"], CLOSE, kind)
    px, _ = rows.vwap(a, w, end, roll=True)
    kind = np.where(np.isfinite(px), kind, CLOSE)
    px = np.where(kind == CLOSE, _arr(x, "close"), px)
    out = {"kind": kind, "start": a, "w": w, "px": px, "overlap": overlap,
           "why": np.zeros(n, np.int8)}  # fmt: skip
    pe = e["px"]
    stop, target = _arr(x, "stop"), _arr(x, "target")
    if spec.stop_bps:
        stop = np.where(np.isfinite(stop), stop, pe * (1 - side * spec.stop_bps / 1e4))
    if spec.target_bps:
        target = np.where(np.isfinite(target), target, pe * (1 + side * spec.target_bps / 1e4))
    if np.isfinite(stop).any() or np.isfinite(target).any():
        r = rows.inv
        long = side[:, None] > 0
        lo, hi = rows.low[r], rows.high[r]
        with np.errstate(invalid="ignore"):
            hs = np.where(long, lo <= stop[:, None] * (1 + TOL), hi >= stop[:, None] * (1 - TOL))
            ht = np.where(long, hi > target[:, None] * (1 + TOL), lo < target[:, None] * (1 - TOL))
        last = np.minimum(a, end)
        fs, ft = _first(hs, e["held"], last), _first(ht, e["held"], last)
        i = np.flatnonzero((fs < NMIN) & (fs <= ft))
        if i.size:
            out["start"][i], out["w"][i] = fs[i] + 1, 1
            p, _ = rows.vwap(out["start"], out["w"], end, roll=True)
            done = np.isfinite(p[i])
            out["px"][i] = np.where(done, p[i], _arr(x, "close")[i])
            out["kind"][i] = np.where(done, VWAP, CLOSE)
            out["why"][i] = 1
        i = np.flatnonzero((ft < NMIN) & (ft < fs))
        if i.size:
            was = rows.last(e["held"])[i]  # passed before the position was open: out at the market
            was = np.where(np.isfinite(was), was, pe[i])
            gone = (ft[i] == e["held"][i]) & (side[i] * (was - target[i]) > 0)
            p = _better(rows.vwap(ft, 1, end, roll=False)[0][i], target[i], -side[i])
            out["px"][i], out["why"][i] = np.where(gone, p, target[i]), 2
            out["kind"][i] = np.where(gone, VWAP, LIMIT)
            out["start"][i], out["w"][i] = np.minimum(ft[i] + 1, end[i] - 1), 1
    return out


def _later_exit(x: pl.DataFrame, spec: Spec, xr: pl.DataFrame) -> dict:
    """Exit ``spec.days`` sessions later, on the bars ``xr`` (:func:`_exit_rows`)."""
    n = x.height
    flag = xr["x_flag"].fill_null("gone").to_numpy()
    end = np.where(_arr(xr, "early", bool), NMIN_EARLY, NMIN)
    close = _arr(xr, "close")
    kind, a, px = np.full(n, CLOSE), end.copy(), close.copy()
    if spec.exit == "open":
        op = _arr(xr, "open")
        use = (flag == "") & np.isfinite(op)
        kind, a, px = np.where(use, OPEN, kind), np.where(use, 0, a), np.where(use, op, px)
    elif spec.exit == "minute":
        at = x["exit_t"].fill_null(spec.at).to_numpy().astype(np.int64)
        j, yr = _arr(xr, "j", np.int64), xr["date"].dt.year().fill_null(0).to_numpy()
        for y in np.unique(yr[(flag == "") & (j >= 0) & (at < end)]):
            i = np.flatnonzero((yr == y) & (flag == "") & (j >= 0) & (at < end))
            d = _arr(xr, "sx", np.int64)[i] - _first_s(int(y))
            p, _ = _Rows(int(y), d, j[i]).vwap(at[i], spec.width, end[i], roll=True)
            g = np.isfinite(p)
            px[i[g]], kind[i[g]], a[i[g]] = p[g], VWAP, at[i[g]]
    kind = np.where(flag == "gone", NONE, kind)
    return {"kind": kind, "start": a, "w": np.full(n, spec.width), "px": px,
            "overlap": np.zeros(n, bool), "why": np.zeros(n, np.int8)}  # fmt: skip


@functools.lru_cache(maxsize=32)
def _first_s(year: int) -> int:
    return int(calendar().filter(pl.col("date").dt.year() == year)["s"].min())


@functools.lru_cache(maxsize=1)
def known_etfs() -> frozenset[str]:
    """Every ETF of the engine's grids; one not listed yet in a year is replaced by SPY then."""
    fs = [R.days_path(y) for y in calendar()["date"].dt.year().unique().to_list()]
    e = pl.scan_parquet(fs).select(pl.col("etf").drop_nulls().unique()).collect()
    return frozenset(e["etf"].to_list())


def _etf_ids(year: int) -> dict[str, tuple[str, int]]:
    m = _minutes(year)
    return {k: (m.ids[j], j) for k, j in m.etf.items()}


def _etf_px(ids, s, kind, start, w, px_rows: pl.DataFrame) -> np.ndarray:
    """The hedge ETF's price for legs of ``kind`` at ``start`` on the sessions of ``px_rows``."""
    out = np.where(kind == OPEN, _arr(px_rows, "open"), _arr(px_rows, "close"))
    yr = px_rows["date"].dt.year().fill_null(0).to_numpy()
    j = _arr(px_rows, "j", np.int64)
    end = np.where(_arr(px_rows, "early", bool), NMIN_EARLY, NMIN)
    cont = ((kind == VWAP) | (kind == LIMIT)) & (j >= 0) & (start < end)
    for y in np.unique(yr[cont]):
        i = np.flatnonzero(cont & (yr == y))
        d = _arr(px_rows, "sx", np.int64)[i] - _first_s(int(y))
        p, _ = _Rows(int(y), d, j[i]).vwap(start[i], w[i], end[i], roll=True)
        g = np.isfinite(p)
        out[i[g]] = p[g]
    return out


def _leg_cost(kind, hs, imp, cm: C.CostModel) -> np.ndarray:
    fee = cm.fee_bps / 1e4
    return np.select(
        [kind == VWAP, (kind == OPEN) | (kind == CLOSE), kind == LIMIT],
        [hs * cm.spread_mult + imp + fee, np.full(hs.size, cm.auction_bps / 1e4 + fee), fee],
        0.0,
    )


def _price_chunk(x: pl.DataFrame, spec: Spec, z: date, drops: Counter) -> pl.DataFrame:
    y = int(x["_y"][0])
    cm = spec.cost
    d, j = _arr(x, "s", np.int64) - _first_s(y), _arr(x, "j", np.int64)
    rows = _Rows(y, d, j)
    e = _entry(x, spec, rows, drops)
    later = spec.days > 0
    s0 = _arr(x, "s", np.int64)
    s1 = s0 + spec.days
    cal = calendar()
    last_s = int(cal.filter(pl.col("date") <= z)["s"].max())
    past = s1 > last_s
    if (past & e["ok"]).any():
        drops["exit after the window"] += int((past & e["ok"]).sum())
    keep = e["ok"] & ~past
    ids = x["security_id"].to_numpy()
    yrs = [q for q in range(y, z.year + 1) if q <= y + 1]
    if later:
        xr = _exit_rows(ids, s0, np.minimum(s1, last_s), yrs)
        # a late exit may not read past the window either
        q = _later_exit(x, spec, xr)
    else:
        q = _same_day_exit(x, spec, e, rows)
        xr = _exit_rows(ids, s0, s0, [y])
    bad = keep & q["overlap"]
    if bad.any():
        drops["exit before the entry is done"] += int(bad.sum())
    keep &= ~q["overlap"]
    flag = xr["x_flag"].fill_null("gone").to_numpy()
    sx = np.where(_arr(xr, "sx", np.int64) >= 0, _arr(xr, "sx", np.int64), s0)
    xd = {c: _arr(xr, c) for c in ("trp", "tr", "split", "div", "pc", "dlret")}
    ret = _chain(e["px"], _arr(x, "close"), _arr(x, "tr"), q["px"], xd, ~np.full(len(ids), later),
                 flag == "gone")  # fmt: skip
    nan = keep & ~np.isfinite(ret)
    if nan.any():
        drops["no return"] += int(nan.sum())
    keep &= np.isfinite(ret)

    # ---- hedge
    side = e["side"].astype(np.float64)
    beta, tick = _arr(x, "beta"), x["hedge"].to_list()
    etf = _etf_ids(y)
    odd = {k for k in tick if k is not None} - known_etfs()
    if odd:
        raise ValueError(f"unknown hedge {sorted(odd)}")
    tick = [None if k is None else (k if k in etf else "SPY") for k in tick]  # not listed yet
    has = np.array([k is not None for k in tick])
    s0h = s0
    wait = spec.entry == "loc" and spec.loc_hedge == "open"
    if wait:
        s0h = s0 + 1
        has &= (sx > s0h) | ((sx == s0h) & (q["kind"] != OPEN))
        e["hk"], e["hstart"] = np.full(len(ids), OPEN), np.zeros(len(ids), np.int64)
    beta = np.where(has & np.isfinite(beta), beta, 0.0)
    rh, hs_e, hs_x = np.zeros(len(ids)), np.zeros(len(ids)), np.zeros(len(ids))
    yx = xr["date"].dt.year().fill_null(y).to_numpy()
    if has.any():
        hid = np.array([etf[k][0] if k else etf["SPY"][0] for k in tick], dtype=object)
        h0 = _exit_rows(hid, s0h, np.minimum(s0h, last_s), yrs if wait else [y])
        h1 = _exit_rows(hid, s0, sx, yrs) if later else h0
        pe = _etf_px(hid, s0h, e["hk"], e["hstart"], e["hw"], h0)
        kx = np.where(q["kind"] == NONE, CLOSE, q["kind"])
        px = _etf_px(hid, sx, kx, q["start"], q["w"], h1)
        hx = {c: _arr(h1, c) for c in ("trp", "tr", "split", "div", "pc", "dlret")}
        rh = _chain(pe, _arr(h0, "close"), _arr(h0, "tr"), px, hx, sx == s0h,
                    np.zeros(len(ids), bool))  # fmt: skip
        bad = keep & has & ~np.isfinite(rh)
        if bad.any():
            drops["no hedge price"] += int(bad.sum())
        keep &= ~has | np.isfinite(rh)
        rh = np.where(has, np.nan_to_num(rh), 0.0)
        # after a limit-on-close fill the hedge trades a session later, maybe in the next year
        yh = h0["date"].dt.year().fill_null(y).to_numpy()
        dh = np.maximum(_arr(h0, "sx", np.int64) - np.array([_first_s(int(v)) for v in yh]), 0)
        # a limit-on-close fill is known after the ETF's own auction: its close, but at a spread
        after = spec.entry == "loc" and not wait
        hs_e = _leg_cost(np.where((e["hk"] == LIMIT) | after, VWAP, e["hk"]),
                         _half_spread(yh, dh, _arr(h0, "j", np.int64), e["hstart"]), 0.0, cm)  # fmt: skip
        dx = sx - np.array([_first_s(int(v)) for v in yx])
        hs_x = _leg_cost(np.where(kx == LIMIT, VWAP, kx),
                         _half_spread(yx, dx, _arr(h1, "j", np.int64), q["start"]), 0.0, cm)  # fmt: skip

    # ---- costs
    imp = np.nan_to_num(C.impact(_arr(x, "sigma"), _arr(x, "adv"), cm), nan=0.0, posinf=0.0)
    he = _half_spread(np.full(len(ids), y), d, j, e["start"])
    dx = sx - np.array([_first_s(int(v)) for v in yx])
    jx = _arr(xr, "j", np.int64)
    hx_ = _half_spread(yx, dx, jx, q["start"])
    hx_ = np.where(jx >= 0, hx_, he)  # off the exit year's grid: the entry's
    ce, cx = _leg_cost(e["kind"], he, imp, cm), _leg_cost(q["kind"], hx_, imp, cm)
    marketable = (e["kind"] == VWAP).astype(float) + (q["kind"] == VWAP)
    s_date = x["session"].to_numpy().astype("datetime64[D]")
    x_date = xr["date"].to_numpy().astype("datetime64[D]")
    nights = np.where(np.isnat(x_date), 0, (x_date - s_date).astype(np.int64))
    b_rate = np.where(side < 0, _arr(x, "borrow"), 0.0) + np.where(side > 0, beta, 0.0) * (
        borrow.GC_RATE
    )
    # Rows without a hedge have beta 0, so an unhedged long pays nothing.
    out = x.with_columns(
        pl.Series("x_session", x_date), pl.Series("x_flag", flag),
        pl.Series("e_t", e.get("fill_t", e["start"])), pl.Series("x_t", q["start"]),
        pl.Series("x_kind", q["kind"].astype(np.int8)), pl.Series("x_why", q["why"]),
        pl.Series("px_e", e["px"]), pl.Series("px_x", q["px"]), pl.Series("frac", e["frac"]),
        pl.Series("ret", ret), pl.Series("hedge_ret", rh), pl.Series("beta", beta),
        pl.Series("gross_u", side * ret), pl.Series("gross", side * (ret - beta * rh)),
        pl.Series("cost_u", ce + cx + b_rate * nights / 365 * (side < 0)),
        pl.Series("cost_borrow", b_rate * nights / 365),
        pl.Series("cost_impact", imp * marketable),
        pl.Series("_ce", ce + cx), pl.Series("_hc", hs_e + hs_x),
        pl.Series("_hb", np.where(e["hk"] == LIMIT, 1000 + e["hstart"], e["hstart"])
                  + 10_000 * e["hk"]),
        pl.Series("capped", cm.notional > cm.max_participation * e["dv"]),
        pl.Series("hedge", tick, dtype=pl.String),
    )  # fmt: skip
    return out.filter(pl.Series(keep))


def _finish(t: pl.DataFrame, spec: Spec) -> pl.DataFrame:
    """Hedge cost per batch (one ETF order per entry time for the net exposure), totals."""
    g = ["s", "_hb", "hedge"]
    w = pl.col("weight") * pl.col("frac")
    share = (w * pl.col("side") * pl.col("beta")).sum().over(g).abs() / w.sum().over(g)
    big = np.sqrt(BIG / spec.cost.notional) - 1
    t = t.with_columns(
        pl.when(pl.col("hedge").is_null()).then(0.0).otherwise(share * pl.col("_hc"))
        .fill_nan(0.0).alias("cost_hedge")
    )  # fmt: skip
    t = t.with_columns(
        (pl.col("_ce") + pl.col("cost_borrow") + pl.col("cost_hedge")).alias("cost"),
    )
    tier = pl.when(pl.col("etf").is_not_null()).then(pl.lit("ETF"))
    for hi, name in TIERS:
        tier = tier.when(pl.col("rank") < hi).then(pl.lit(name))
    return t.with_columns(
        (pl.col("cost") + big * pl.col("cost_impact")).alias("cost_100k"),
        (pl.col("gross") - pl.col("cost")).alias("net"),
        (pl.col("gross_u") - pl.col("cost_u")).alias("net_u"),
        tier.alias("tier"),
    ).drop("_ce", "_hc", "_hb", "_y", "j", "tr", "early", "cutoff")


# --------------------------------------------------------------------------- statistics


def _long_run(u: np.ndarray, lag: int) -> float:
    """Newey-West variance of the sum of ``u`` (a series over consecutive sessions)."""
    v = float(u @ u)
    s = v + 2 * sum((1 - k / (lag + 1)) * float(u[k:] @ u[:-k]) for k in range(1, lag + 1))
    return s if s > 0 else v


def cut_stats(v: np.ndarray, net: np.ndarray, w: np.ndarray, s: np.ndarray, ns: int,
              lag: int) -> dict:  # fmt: skip
    """Statistics of trades with gross ``v`` and ``net`` on session numbers ``s`` (0..ns-1),
    weighted by ``w`` (weight x filled share: per dollar traded).
    ``t`` is clustered by session (and over ``lag`` sessions when holds overlap); the Sharpe
    ratios are of the daily sum of weight x return, booked on the entry session."""
    n = v.size
    if not n:
        return {"n": 0}
    mean = float(w @ v / w.sum())
    u = np.bincount(s, w * (v - mean), minlength=ns)
    cnt = np.bincount(s, w, minlength=ns)
    g = int((cnt > 0).sum())
    dm = np.bincount(s, w * v, minlength=ns)[cnt > 0] / cnt[cnt > 0]
    adj = np.sqrt(g / (g - 1)) if g > 1 else np.nan
    se = np.sqrt(_long_run(u, lag)) / w.sum() * adj
    ud = np.zeros(ns)
    ud[cnt > 0] = dm - dm.mean()
    sed = np.sqrt(_long_run(ud, lag)) / g * adj

    def sharpe(r):
        d = np.bincount(s, w * r, minlength=ns)
        sd = np.sqrt(_long_run(d - d.mean(), lag) / ns)
        return float(d.mean() / sd * np.sqrt(ANN)) if sd > 0 else np.nan

    return {
        "n": n, "days": g, "per_day": n / ns, "bps": mean * 1e4,
        "t": mean / se if se > 0 else np.nan,
        "day_bps": dm.mean() * 1e4, "day_t": dm.mean() / sed if sed > 0 else np.nan,
        "med_bps": float(np.median(v)) * 1e4, "hit": float((v > 0).mean()),
        "sharpe": sharpe(v), "net_bps": float(w @ net / w.sum()) * 1e4, "sharpe_net": sharpe(net),
    }  # fmt: skip


def cut_table(t: pl.DataFrame, sessions: np.ndarray, lag: int) -> pl.DataFrame:
    """The report of testing_rules section 5: all trades, by year, liquidity tier and side,
    hedged and unhedged."""
    if not t.height:
        return pl.DataFrame(schema={"value": pl.String, "cut": pl.String, "key": pl.String})
    ses = sessions.astype("datetime64[D]")
    yrs = ses.astype("datetime64[Y]").astype(int) + 1970
    si = np.searchsorted(ses, t["session"].to_numpy().astype("datetime64[D]"))
    w = (t["weight"] * t["frac"]).to_numpy()
    c25, c100 = t["cost"].to_numpy(), t["cost_100k"].to_numpy()
    year = yrs[si]
    tier, side = t["tier"].to_numpy(), t["side"].to_numpy()
    cuts = [("all", "", np.ones(t.height, bool))]
    cuts += [("year", str(y), year == y) for y in np.unique(yrs)]
    cuts += [("tier", k, tier == k) for k in [n for _, n in TIERS] + ["ETF"] if (tier == k).any()]
    cuts += [("side", k, side == v) for k, v in (("long", 1), ("short", -1)) if (side == v).any()]
    out = []
    for value, g, nt, cu in (("hedged", "gross", "net", c25),
                             ("unhedged", "gross_u", "net_u", t["cost_u"].to_numpy())):  # fmt: skip
        v, net = t[g].to_numpy(), t[nt].to_numpy()
        for cut, key, m in cuts:
            on = yrs == int(key) if cut == "year" else np.ones(ses.size, bool)
            first = int(np.argmax(on))
            r = cut_stats(v[m], net[m], w[m], si[m] - first, int(on.sum()), lag)
            if r["n"]:
                r.update(cost=float(np.average(cu[m], weights=w[m]) * 1e4),
                         cost_100k=float(np.average(cu[m] + c100[m] - c25[m], weights=w[m]) * 1e4))  # fmt: skip
            out.append({"value": value, "cut": cut, "key": key, **r})
    return pl.DataFrame(out, infer_schema_length=None)


# --------------------------------------------------------------------------- running


def run(trades: pl.DataFrame, spec: Spec | None = None, window: str = "ex", name: str = "",
        allow_cf: bool = False) -> Result:  # fmt: skip
    """Price ``trades`` over ``window`` (``ex`` = 2012-2021; ``cf`` = 2022-2023 needs
    ``allow_cf=True``, once per thesis, after its version is chosen)."""
    spec = spec or Spec()
    if window not in ("ex", "cf") and not (window == "ho" and config.HOLDOUT_OPEN):
        raise ValueError(f"round 3 runs on 'ex' or 'cf', not {window!r}")
    E.open_window(window, allow_cf)
    a, z = ph.window(window)
    if z > config.RESEARCH_END:
        raise PermissionError("the holdout is sealed")
    cal = calendar().filter(pl.col("date").is_between(a, z))
    sessions = cal["date"].to_numpy()
    if not spec.early:
        sessions = cal.filter(~pl.col("early"))["date"].to_numpy()
    if window == "cf":
        from veyra.research import views

        views.log_view("intraday.r3", name, window, a, z)
    drops: Counter = Counter()
    x = _prepare(trades, spec, window, drops)
    parts = []
    for i in range(0, x.height, CHUNK) if "_y" in x.columns else ():
        c = x[i : i + CHUNK]
        for y in c["_y"].unique().sort().to_list():
            parts.append(_price_chunk(c.filter(pl.col("_y") == y), spec, z, drops))
    t = _finish(pl.concat(parts), spec) if parts else pl.DataFrame()
    drops = {k: v for k, v in drops.items() if v}
    return Result(name, spec, window, t, drops, sessions, cut_table(t, sessions, 2 * spec.days))


def rehedge(r: Result, **kw) -> Spec:
    """``r``'s spec with changes."""
    return replace(r.spec, **kw)


def log_result(r: Result, family: str, thesis: str, variant: str, note: str = "",
               planned: frozenset = frozenset()) -> None:  # fmt: skip
    """Append the run to the ledger (``RUNS``: every variant tried is counted) and keep its
    cuts. One row per thesis, variant and window: a repeat replaces it and raises ``tries``.
    A second *different* variant of a thesis on ``cf`` is refused: it is checked once. Only
    variants fixed together before the look (``planned``: (thesis, variant) pairs, from
    ``r3_confirm.PLAN``) may both be logged."""
    from veyra.ingest.storage import write_parquet_atomic
    from veyra.research import slots

    key = {"family": family, "thesis": thesis, "variant": variant, "window": r.window}
    row = {**key, "note": note, "spec": r.spec.describe(), "drops": json.dumps(r.drops),
           "logged": datetime.now(UTC).isoformat(timespec="seconds"), "tries": 1}  # fmt: skip
    for c in r.cuts.filter(pl.col("cut") == "all").iter_rows(named=True):
        pre = "" if c["value"] == "hedged" else "u_"
        row.update({pre + k: v for k, v in c.items() if k not in ("value", "cut", "key")})
    if r.trades.height:
        row.update(capped=float(r.trades["capped"].mean()), frac=float(r.trades["frac"].mean()))
    miss = r.drops.get("limit not filled", 0)
    if r.spec.entry in ("limit", "loo", "loc"):
        row["fill_rate"] = r.trades.height / max(r.trades.height + miss, 1)
    with slots.registry_lock(name="r3"):
        old = pl.read_parquet(RUNS) if RUNS.exists() else None
        if old is not None:
            same = pl.all_horizontal(*[pl.col(k) == v for k, v in key.items()])
            if r.window == "cf":
                o = old.filter((pl.col("window") == "cf") & (pl.col("thesis") == thesis)
                               & (pl.col("family") == family) & (pl.col("variant") != variant))  # fmt: skip
                seen = {(thesis, v) for v in o["variant"].to_list()}
                if o.height and not (seen | {(thesis, variant)} <= planned):
                    raise PermissionError(f"{family}/{thesis} was already checked on 2022-2023")
            row["tries"] = 1 + int(old.filter(same)["tries"].sum())
            old = old.filter(~same)
        df = pl.DataFrame([row])
        df = df if old is None else pl.concat([old, df], how="diagonal_relaxed")
        RUNS.parent.mkdir(parents=True, exist_ok=True)
        write_parquet_atomic(df, RUNS)
        CUTS.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", "__".join(key.values()))
        write_parquet_atomic(
            r.cuts.with_columns(*[pl.lit(v).alias(k) for k, v in key.items()]),
            CUTS / f"{safe}.parquet",
        )
