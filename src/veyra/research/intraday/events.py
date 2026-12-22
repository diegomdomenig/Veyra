"""Event backtester for sparse, triggered intraday trades.

A strategy is a function ``fn(b, p) -> sig`` from one year of 5-minute bars (``bars.Bars``) and
the daily panel to an int8 array ``sig`` (D, 78, N) of +1 (buy), -1 (sell) or 0. A nonzero
``sig[d, k, j]`` is a decision taken at the *end* of bucket k (it may use bars up to and
including bucket k, and daily data up to session d-1, plus session d's official open).

**Execution.** Each signal is one trade of ``CostModel.notional`` dollars:

- entry during bucket k+1 at its VWAP (``entry="vwap"``), its first trade (``"open"``,
  i.e. as soon as possible after the signal) or its last price (``"close"``); no trade in
  bucket k+1, or no return over the holding period (an unknown overnight return, say) -> the
  signal is dropped (counted). Intraday exits use the bucket's VWAP (``"close"`` entries: its
  last price);
- exit (``Spec.exit``): an int H -> during bucket k+1+H at its VWAP (or its last price if
  it has no trade; a bucket past the session's end -> the official close); ``"close"`` -> the
  official close (closing auction, the daily panel's ``close``); ``"next_open"`` -> the next
  session's official open (overnight with splits and dividends); ``"next_close"``. A next
  session after the window's end is never read: such trades are dropped;
- **per-trade exits**: ``fn`` may return ``(sig, exit_bucket)``, with ``exit_bucket`` an int
  array of ``sig``'s shape holding each signal's exit bucket (absolute, >= its entry bucket
  k+1): the trade exits during that bucket as an int exit would (past the session's end -> the
  official close); -1 keeps ``Spec.exit`` for that signal.

**Closing-auction cut-off** (``Spec.close_exit``). An exit at the official close needs an MOC
order entered before the name's cut-off (``calendar.moc_cutoff``: NYSE 15:45 until
2019-03-29 then 15:50, Nasdaq 15:50 / 15:55, Arca 15:59, by the listing exchange of the trade
summary; three hours earlier on early closes). ``"moc"`` (the original behaviour) always
exits at the close. ``"auto"`` (the default): a trade whose entry bucket ends after its name's
cut-off exits instead in continuous trading at the session's last bucket (15:55-16:00 VWAP,
hedge likewise), costed by the cost model; the log flags it (``moc_late``). Overnight
exits (``next_open`` / ``next_close``) hold through the close and are not affected.

Trades overlap freely. Only universe members of session d trade (``suspect`` bars dropped).

**Hedge.** With ``hedge="SPY"`` (or any ETF in ``bars.etf``) each trade is paired with an
opposite ETF trade of ``beta`` times the notional over the same interval, at the same price
types (the ETF's last 5-minute close stands in for its official close). The ETF is traded
once per entry bucket for the net exposure of the trades entered in it (a balanced long-short
batch needs almost no hedge); that cost is shared by the batch. **Overnight, the ETF's own
dividends and splits are ignored by default**: a hedge held into an ex-date is off by the
dividend (SPY: about 47 bp four times a year, every time on a quarterly-expiry Friday) and
one held into a split by the whole split (OIH, 20-for-1 reverse split, 2020-04-15).
``Spec(hedge_total_return=True)`` adds both (:func:`etf_actions`); it is off by default so that
results from before 2026-12-21 reproduce.

**Output.** ``run`` returns a :class:`Result` with a trade log (one row per trade: session,
entry bucket, security, side, gross and net returns, cost split, ``dv_rank``: the liquidity
rank of ``costs.liquidity_rank``, 0 = most liquid, and ``dv_entry``: the entry bucket's dollar
volume) and the summary: trades per day, mean gross / cost / net bps per trade, the
**day-weighted** means (the mean over trading days of each day's mean trade, ``*_bps_day``:
what the day-clustered t-stat tests; ``sign_flip`` flags a per-trade and a day-weighted gross
of opposite signs), a t-stat that treats each day's average as one observation, hit rate,
the Sharpe ratio of the daily P&L sum (gross and net), the share of gross P&L from the best
5% of days, and a by-year table.

**Scattering event rows into arrays.** NumPy's ``a[idx] = v`` does not say which of several
rows that share a cell is kept; :func:`first_per_cell` picks one row per cell explicitly.
"""

from __future__ import annotations

import logging
import warnings
from collections.abc import Callable
from dataclasses import dataclass, field

import numpy as np
import polars as pl

from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C

log = logging.getLogger(__name__)

ANN = 252


@dataclass(frozen=True)
class Spec:
    exit: int | str = "close"  # buckets after entry, "close", "next_open" or "next_close"
    entry: str = "vwap"  # "vwap", "open" or "close" of bucket k+1
    hedge: str | None = "SPY"
    cost: C.CostModel = field(default_factory=C.CostModel)
    close_exit: str = "auto"  # "auto" (default: after the MOC cut-off, last bucket's VWAP) or "moc"
    hedge_total_return: bool = False  # overnight: the hedge ETF's dividends and splits

    def __post_init__(self) -> None:
        if self.close_exit not in ("moc", "auto"):
            raise ValueError(f"close_exit must be 'moc' or 'auto', not {self.close_exit!r}")

    def describe(self) -> str:
        ex = (
            f"{self.exit} buckets ({5 * self.exit} min)"
            if isinstance(self.exit, int)
            else self.exit
        )
        if self.close_exit == "auto":
            ex += " (after the MOC cut-off: last bucket's VWAP)"
        tr = " (total return)" if self.hedge and self.hedge_total_return else ""
        return (f"entry: bucket k+1 {self.entry}; exit: {ex}; hedge: {self.hedge or 'none'}{tr}; "
                f"costs: {self.cost.describe()}")  # fmt: skip


@dataclass
class Result:
    name: str
    spec: Spec
    trades: pl.DataFrame
    daily: pl.DataFrame  # session, n, gross, net (sums of per-trade returns)
    summary: dict
    by_year: pl.DataFrame

    def __repr__(self) -> str:
        s = self.summary
        flip = " [per-trade and day-weighted gross disagree in sign]" if s.get("sign_flip") else ""
        return (f"{self.name}: {s['n_trades']} trades ({s['trades_per_day']:.1f}/day), gross "
                f"{s['gross_bps']:.2f} bp (day-weighted {s.get('gross_bps_day', float('nan')):.2f}, "
                f"t {s['t_gross']:.1f}), cost {s['cost_bps']:.2f} bp, net "
                f"{s['net_bps']:.2f} bp; Sharpe gross {s['sharpe_gross']:.2f} net "
                f"{s['sharpe_net']:.2f}{flip}")  # fmt: skip


def _window_years(window: str) -> tuple[np.datetime64, np.datetime64, list[int]]:
    a, z = ph.window(window)  # ValueError for an unknown window; never reaches ph.HARD_STOP
    return np.datetime64(a, "D"), np.datetime64(z, "D"), list(range(a.year, z.year + 1))


def open_window(window: str, allow_ph: bool = False) -> None:
    """``ph.require``, except that the exploration window ``"ex"`` (2012-2021, inside ``"is"``)
    needs no permission. ``"is"`` runs to 2023 and so shows the confirmation years; ``"cf"``
    (2022-2023) and ``"ho"`` need ``allow_ph=True``."""
    if window != "ex":
        ph.require(window, allow_ph)


def _session_end(b: B.Bars) -> np.ndarray:
    return np.where(b.early, B.NB_EARLY, B.NB)  # buckets in each session


def first_per_cell(idx: tuple[np.ndarray, ...], shape: tuple[int, ...],
                   order: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """Rows to write when scattering rows into an array of ``shape`` at ``idx`` (one index
    array per axis), one row per cell: the first in ``order`` (a permutation of the rows; row
    order when None), returned in ascending row position. Pass a reversed or score-sorted
    ``order`` for "last" or "largest" rules. ``a[idx] = v`` alone keeps an unspecified row."""
    n = np.asarray(idx[0]).size
    o = np.arange(n) if order is None else np.asarray(order, dtype=np.int64)
    if not o.size:
        return o
    flat = np.ravel_multi_index(tuple(np.asarray(i, dtype=np.int64)[o] for i in idx), shape)
    _, first = np.unique(flat, return_index=True)
    return np.sort(o[first])


_CUTOFF_CACHE: dict[tuple, np.ndarray] = {}


def moc_cutoff(b: B.Bars) -> np.ndarray:
    """(D, N) minute of day of each name's closing-auction (MOC) cut-off on ``b``'s grid, from
    its listing exchange in the trade summary (``calendar.moc_cutoff``; unknown listings and
    ETFs without a row get the earliest NYSE / Nasdaq cut-off). Cached per year."""
    key = (b.year, b.D, tuple(b.ids[:3]), b.N)
    if key not in _CUTOFF_CACHE:
        from veyra.intraday import trades as TR
        from veyra.research.intraday import calendar as CAL

        t = (
            TR.scan([b.year]).filter(pl.col("security_id").is_in(b.ids))
            .select("security_id", "session_date", "listing_exchange").collect()
        )  # fmt: skip
        dates = np.asarray(b.dates).astype("datetime64[D]")
        pos = {s: i for i, s in enumerate(b.ids)}
        di = np.searchsorted(dates, t["session_date"].to_numpy().astype("datetime64[D]"))
        dc = np.minimum(di, b.D - 1)
        ok = np.flatnonzero((di < b.D) & (dates[dc] == t["session_date"].to_numpy()
                                         .astype("datetime64[D]")))  # fmt: skip
        ji = np.array([pos[s] for s in t["security_id"].to_list()], dtype=np.int64)
        lx = np.zeros((b.D, b.N), np.int64)
        ok = ok[first_per_cell((di[ok], ji[ok]), lx.shape)]
        lx[di[ok], ji[ok]] = t["listing_exchange"].fill_null(0).to_numpy()[ok]
        _CUTOFF_CACHE.clear()
        _CUTOFF_CACHE[key] = CAL.moc_cutoff(dates, lx, b.early)
    return _CUTOFF_CACHE[key]


def _late_for_moc(b: B.Bars, d: np.ndarray, j: np.ndarray, ke: np.ndarray) -> np.ndarray:
    """Trades whose entry bucket ``ke`` ends after the name's MOC cut-off."""
    from veyra.intraday import minute as M

    end = M.REG_OPEN_MIN + B.BUCKET_MIN * (ke + 1)
    return end > moc_cutoff(b)[d, j]


def simulate(b: B.Bars, p: P.Panel, sig: np.ndarray, spec: Spec, hs: np.ndarray,
             risk: tuple[np.ndarray, np.ndarray], d0: np.datetime64, d1: np.datetime64,
             beta: np.ndarray | None = None, next_bars: B.Bars | None = None,
             exit_bucket: np.ndarray | None = None) -> tuple[pl.DataFrame, int]:  # fmt: skip
    """Trade log of one year's signals (sessions in [d0, d1]). Returns (log, dropped).
    ``exit_bucket``: per-signal exit buckets (see the module docstring)."""
    cm = spec.cost
    rows = b.rows_in(p)
    inwin = (b.dates >= d0) & (b.dates <= d1)
    member = b.daily(p, p.member, False) & ~b.daily(p, p.suspect, True)
    ok = (sig != 0) & member[:, None, :] & inwin[:, None, None]
    ok &= (b.col >= 0)[None, None, :]
    d, k, j = np.nonzero(ok)
    side = sig[d, k, j].astype(np.float64)
    nb = _session_end(b)
    ke = k + 1  # entry bucket
    valid = ke < nb[d]
    px_e = np.full(d.size, np.nan)
    src = _price(b, spec.entry)
    px_e[valid] = np.asarray(src[d[valid], ke[valid], j[valid]], dtype=np.float64)
    has_trade = np.zeros(d.size, bool)
    has_trade[valid] = np.asarray(b.trades[d[valid], ke[valid], j[valid]]) > 0
    keep = valid & has_trade & np.isfinite(px_e) & (px_e > 0)
    dropped = int((~keep).sum())
    d, k, j, side, ke, px_e = d[keep], k[keep], j[keep], side[keep], ke[keep], px_e[keep]
    pc = b.col[j]
    prow = rows[d]

    # ---- exit bucket per trade (-1: the spec's auction exit)
    kx = np.full(d.size, -1, np.int64)
    if isinstance(spec.exit, int):
        kx[:] = ke + spec.exit
    elif spec.exit not in ("close", "next_open", "next_close"):
        raise ValueError(f"unknown exit {spec.exit!r}")
    if exit_bucket is not None:
        if exit_bucket.shape != sig.shape:
            raise ValueError(f"exit_bucket shape {exit_bucket.shape} != {sig.shape}")
        xk = np.asarray(exit_bucket[d, k, j], dtype=np.int64)
        if ((xk >= 0) & (xk < ke)).any():
            raise ValueError("an exit bucket precedes its entry bucket")
        kx = np.where(xk >= 0, xk, kx)
    bucket = kx >= 0
    late = None
    if spec.close_exit == "auto":  # official-close exits that an MOC order could not reach
        to_close = np.where(bucket, kx >= nb[d], spec.exit == "close")
        late = to_close & _late_for_moc(b, d, j, ke)
        kx = np.where(late, nb[d] - 1, kx)
        bucket = kx >= 0
    kxi = np.maximum(kx, 0)

    # ---- exit price and stock return
    close_d = p.close[prow, pc].astype(np.float64)
    r = np.full(d.size, np.nan)
    if not bucket.all():
        if spec.exit in ("next_open", "next_close"):
            nxt = p.r_on if spec.exit == "next_open" else p.ret
            pn = np.minimum(prow + 1, p.T - 1)
            in_win = (prow + 1 < p.T) & (p.dates[pn] <= d1)  # never read past the window
            rn = np.where(in_win, nxt[pn, pc], np.nan)
            r = (close_d / px_e) * (1 + rn) - 1
        else:
            r = close_d / px_e - 1
    intraday = np.zeros(d.size, bool)
    if bucket.any():
        intraday = bucket & (kx < nb[d])
        kxc = np.minimum(kxi, B.NB - 1)
        vx = np.asarray(b.vwap[d, kxc, j], dtype=np.float64)
        cx = np.asarray(b.close[d, kxc, j], dtype=np.float64)
        px_x = np.where(np.isfinite(vx), vx, cx) if spec.entry != "close" else cx
        px_x = np.where(intraday, px_x, close_d)
        r = np.where(bucket, px_x / px_e - 1, r)
    auction_exit = ~intraday

    # ---- costs (one-way, return units)
    floor = C.tick_floor(b)[d, j]
    hh = np.minimum(ke // 6, B.NH - 1)
    fallback = _fallback(hs) * cm.spread_mult
    spread_e = _spread(hs[d, hh, j] * cm.spread_mult, floor, fallback[d, hh])
    sig_d, adv_d = risk
    imp = C.impact(sig_d[prow, pc], adv_d[prow, pc], cm)
    imp = np.where(np.isfinite(imp), imp, 0.0)
    fee = cm.fee_bps / 1e4
    if bucket.any():
        hx = np.minimum(np.minimum(kxi, B.NB - 1) // 6, B.NH - 1)
        spread_x = _spread(hs[d, hx, j] * cm.spread_mult, floor, fallback[d, hx])
    else:
        spread_x = np.zeros(d.size)
    spread_x = np.where(auction_exit, 0.0, spread_x)
    imp_x = np.where(auction_exit, 0.0, imp)
    cost_entry = spread_e + imp + fee
    cost_exit = np.where(auction_exit, cm.auction_bps / 1e4, spread_x + imp_x + fee)
    dv_bucket = np.asarray(b.volume[d, ke, j], dtype=np.float64) * px_e
    capped = cm.notional > cm.max_participation * dv_bucket
    dv_rank = C.liquidity_rank(b, p, adv=adv_d)[d, j]

    # ---- hedge leg
    rh = np.zeros(d.size)
    cost_h = np.zeros(d.size)
    bet = np.ones(d.size) if beta is None else np.nan_to_num(beta[prow, pc], nan=1.0)
    if spec.hedge:
        if spec.hedge not in b.etf:
            raise ValueError(f"no bars for hedge {spec.hedge}")
        h = b.etf[spec.hedge]
        hsrc = _price(b, spec.entry)
        he = np.asarray(hsrc[d, ke, h], dtype=np.float64)
        last_k = nb[d] - 1
        hclose = np.asarray(b.close[d, last_k, h], dtype=np.float64)
        rh = np.full(d.size, np.nan)
        if not bucket.all():
            if spec.exit == "close":
                rh = hclose / he - 1
            else:
                nopen, nclose = _etf_next(b, next_bars, spec.hedge)
                hn = nopen if spec.exit == "next_open" else nclose
                if spec.hedge_total_return:
                    split, div = etf_actions(b, spec.hedge, d1)
                    hn = hn * split + div
                rh = hn[d] / he - 1
        if bucket.any():
            kxc = np.minimum(kxi, B.NB - 1)
            # the stock's exit price type: the VWAP, unless entries are at the last price
            xsrc = b.close if spec.entry == "close" else b.vwap
            hv = np.asarray(xsrc[d, kxc, h], dtype=np.float64)
            hv = np.where(np.isfinite(hv), hv, np.asarray(b.close[d, kxc, h]))
            hx = np.where(kx < nb[d], hv, hclose)
            rh = np.where(bucket, hx / he - 1, rh)
        h_hs = np.nan_to_num(hs[d, hh, h] * cm.spread_mult, nan=0.5e-4)
        # one ETF order per entry bucket for the batch's net exposure, shared by its trades
        key = d.astype(np.int64) * B.NB + ke
        _, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
        net = np.bincount(inv, weights=side * bet)
        cost_h = np.abs(net)[inv] / cnt[inv] * (h_hs + fee) * 2
        rh = np.nan_to_num(rh)
    gross = side * (r - bet * rh)
    cost = cost_entry + cost_exit + cost_h
    df = pl.DataFrame({
        "session": b.dates[d], "bucket": k.astype(np.int16), "security_id": np.asarray(b.ids)[j],
        "col": pc, "side": side.astype(np.int8), "ret": r, "hedge_ret": rh, "beta": bet,
        "gross": gross, "cost": cost, "cost_spread": spread_e + spread_x,
        "cost_impact": imp + imp_x, "cost_hedge": cost_h, "net": gross - cost, "capped": capped,
        "dv_rank": dv_rank.astype(np.int32), "dv_entry": dv_bucket,
    })  # fmt: skip
    if exit_bucket is not None:
        df = df.with_columns(pl.Series("exit_bucket", np.where(bucket, kx, -1).astype(np.int16)))
    if late is not None:
        df = df.with_columns(pl.Series("moc_late", late))
    ok_ret = df["gross"].is_finite()
    return df.filter(ok_ret), dropped + int((~ok_ret).sum())


def _price(b: B.Bars, how: str) -> np.ndarray:
    if how not in ("vwap", "open", "close"):
        raise ValueError(f"entry must be vwap, open or close, not {how!r}")
    return getattr(b, how)


def _fallback(hs: np.ndarray) -> np.ndarray:
    """(D, 13) cross-sectional median half-spread, for names without an estimate."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        f = np.nanmedian(np.where(hs > 0, hs, np.nan), axis=2)
    return np.where(np.isfinite(f), f, 5e-4)


def _spread(est: np.ndarray, floor: np.ndarray, fallback: np.ndarray) -> np.ndarray:
    """The estimate, else the session's median; never below half a tick."""
    x = np.where(np.isfinite(est) & (est > 0), est, fallback)
    return np.fmax(x, floor)


def _etf_next(b: B.Bars, nb: B.Bars | None, ticker: str) -> tuple[np.ndarray, np.ndarray]:
    """(D,) the ETF's next-session first open and last close (from the next year's bars on
    the last session)."""
    h = b.etf[ticker]
    o = np.asarray(b.open[:, 0, h], dtype=np.float64)
    end = _session_end(b) - 1
    c = np.asarray(b.close[np.arange(b.D), end, h], dtype=np.float64)
    no, nc = np.append(o[1:], np.nan), np.append(c[1:], np.nan)
    if nb is not None and ticker in nb.etf:
        h2 = nb.etf[ticker]
        no[-1] = nb.open[0, 0, h2]
        nc[-1] = nb.close[0, (B.NB_EARLY if nb.early[0] else B.NB) - 1, h2]
    return no, nc


def etf_actions(b: B.Bars, ticker: str, end: np.datetime64) -> tuple[np.ndarray, np.ndarray]:
    """(D,) split factor and cash dividend taking effect on the session *after* each of
    ``b``'s sessions (1 and 0 when there is none or it is after ``end``): a holder of one share
    at the close of session d has ``split * price + dividend`` at the next session's price."""
    from veyra.clean import prices

    dates = np.asarray(b.dates).astype("datetime64[D]")
    last = min(np.datetime64(end, "D"), dates[-1] + np.timedelta64(10, "D")).astype(object)
    t = (
        prices.scan_research()
        .filter((pl.col("security_id") == b.ids[b.etf[ticker]])
                & pl.col("date").is_between(dates[0].astype(object), last))
        .select("date", "split_factor", "dividend").collect().sort("date")
    )  # fmt: skip
    split, div = np.ones(b.D), np.zeros(b.D)
    if t.height:
        td = t["date"].to_numpy().astype("datetime64[D]")
        i = np.searchsorted(td, dates, side="right")  # the first ETF bar after each session
        ok = i < td.size
        split[ok] = t["split_factor"].fill_null(1.0).to_numpy()[i[ok]]
        div[ok] = t["dividend"].fill_null(0.0).to_numpy()[i[ok]]
    return split, div


TRADE_SCHEMA = {"session": pl.Date, "bucket": pl.Int16, "security_id": pl.String,
                "side": pl.Int8, "gross": pl.Float64, "cost": pl.Float64, "net": pl.Float64,
                "capped": pl.Boolean}  # fmt: skip


def summarise(name: str, spec, trades: pl.DataFrame, sessions: np.ndarray,
              dropped: int) -> Result:  # fmt: skip
    """Summary of a trade log (``session``, ``side``, ``gross``, ``cost``, ``net``, ``capped``)
    over the calendar ``sessions``. An empty log (no columns) gives a summary of 0 trades.
    ``spec``: anything with ``describe()``."""
    if not {"session", "gross", "cost", "net"} <= set(trades.columns):
        if trades.height:
            raise ValueError("trade log lacks session / gross / cost / net columns")
        trades = pl.DataFrame(schema=TRADE_SCHEMA)
    cal = pl.DataFrame({"session": sessions})
    daily = cal.join(
        trades.group_by("session").agg(pl.len().alias("n"), pl.col("gross").sum(),
                                       pl.col("net").sum(), pl.col("gross").mean().alias("gm"),
                                       pl.col("cost").mean().alias("cm"),
                                       pl.col("net").mean().alias("nm")),
        on="session", how="left",
    ).with_columns(pl.col("n").fill_null(0), pl.col("gross").fill_null(0.0),
                   pl.col("net").fill_null(0.0)).sort("session")  # fmt: skip

    def sharpe(x):
        x = np.asarray(x, dtype=np.float64)
        sd = x.std(ddof=1)
        return float(x.mean() / sd * np.sqrt(ANN)) if sd > 0 else float("nan")

    def day_mean(c: str) -> float:
        x = daily[c].drop_nulls().to_numpy()
        return float(x.mean() * 1e4) if x.size else float("nan")

    gm = daily["gm"].drop_nulls().to_numpy()
    t = float(gm.mean() / (gm.std(ddof=1) / np.sqrt(gm.size))) if gm.size > 2 else float("nan")
    g = daily["gross"].to_numpy()
    top = np.sort(g)[::-1][: max(1, len(g) // 20)].sum()
    n = trades.height
    gross_bps = float(trades["gross"].mean() * 1e4) if n else float("nan")
    gross_day = day_mean("gm")
    summ = {
        "name": name,
        "n_trades": n,
        "trades_per_day": n / max(len(sessions), 1),
        "days_with_trades": float((daily["n"] > 0).mean()),
        "gross_bps": gross_bps,
        "cost_bps": float(trades["cost"].mean() * 1e4) if n else float("nan"),
        "net_bps": float(trades["net"].mean() * 1e4) if n else float("nan"),
        "gross_bps_day": gross_day,
        "cost_bps_day": day_mean("cm"),
        "net_bps_day": day_mean("nm"),
        "sign_flip": bool(n and np.sign(gross_bps) * np.sign(gross_day) < 0),
        "t_gross": t,
        "hit_rate": float((trades["gross"] > 0).mean()) if n else float("nan"),
        "sharpe_gross": sharpe(g),
        "sharpe_net": sharpe(daily["net"].to_numpy()),
        "top5pct_days_share": float(top / g.sum()) if g.sum() > 0 else float("nan"),
        "capped_share": (
            float(trades["capped"].mean()) if n and "capped" in trades.columns else float("nan")
        ),
        "dropped": dropped,
        "spec": spec.describe(),
    }
    if summ["sign_flip"]:
        log.warning("%s: per-trade gross %.2f bp and day-weighted gross %.2f bp disagree in sign",
                    name, gross_bps, gross_day)  # fmt: skip
    by_year = (
        daily.with_columns(pl.col("session").dt.year().alias("year"))
        .group_by("year")
        .agg(pl.col("n").sum(), (pl.col("gross").sum() / pl.col("n").sum() * 1e4).alias(
            "gross_bps"), (pl.col("net").sum() / pl.col("n").sum() * 1e4).alias("net_bps"),
            (pl.col("gm").mean() * 1e4).alias("gross_bps_day"),
            (pl.col("gross").mean() / pl.col("gross").std() * np.sqrt(ANN)).alias("sharpe_gross"))
        .sort("year")
    )  # fmt: skip
    return Result(name, spec, trades, daily.drop("gm", "cm", "nm"), summ, by_year)


def _signal_and_exits(out) -> tuple[np.ndarray, np.ndarray | None]:
    if isinstance(out, tuple):
        sig, ex = out
        return np.asarray(sig, dtype=np.int8), np.asarray(ex)
    return np.asarray(out, dtype=np.int8), None


SignalFn = Callable[[B.Bars, P.Panel], np.ndarray | tuple[np.ndarray, np.ndarray]]


def run(fn: SignalFn, spec: Spec | None = None, window: str = "is", name: str = "",
        beta: np.ndarray | None = None, p: P.Panel | None = None,
        allow_ph: bool = False) -> Result:  # fmt: skip
    """Backtest ``fn`` over the window's years (in-sample by default). ``fn`` returns the
    signal, or ``(signal, exit_bucket)`` for per-trade exits. Bars after the window's last year
    are never loaded. Round 3 explores on ``window="ex"`` (2012-2021) and confirms on ``"cf"``
    (2022-2023, ``allow_ph=True``); the default ``"is"`` covers both. See :func:`open_window`.
    Several rules or specs: :func:`run_many`."""
    return run_many([(name, fn, spec or Spec())], window, beta, p, allow_ph)[0]


def run_many(variants: list[tuple[str, SignalFn, Spec]], window: str = "is",
             beta: np.ndarray | None = None, p: P.Panel | None = None,
             allow_ph: bool = False) -> list[Result]:  # fmt: skip
    """:func:`run` for several ``(name, fn, spec)`` variants, one :class:`Result` each, in
    order. Each year's bars and spread tables (most of a run's time) are prepared once for all
    of them, and a function that appears in consecutive variants (the same rule under several
    specs) is called once a year."""
    open_window(window, allow_ph)
    p = p or P.cached()
    d0, d1, years = _window_years(window)
    risk = C.daily_risk(p)
    logs: list[list[pl.DataFrame]] = [[] for _ in variants]
    dropped, sessions = [0] * len(variants), []
    models = {s.cost.spread_model for _, _, s in variants}
    overnight = any(s.exit in ("next_open", "next_close") for _, _, s in variants)
    built = set(B.years_built())
    prev = B.load_year(years[0] - 1) if years[0] - 1 in built else None
    for y in years:
        b = B.load_year(y)
        nxt = B.load_year(y + 1) if overnight and y + 1 in years and y + 1 in built else None
        rank = C.liquidity_rank(b, p, adv=risk[1])
        tables = {m: C.spread_table(b, prev, p, m, rank=rank) for m in models}
        last_fn, sig, ex = None, None, None
        for i, (name, fn, spec) in enumerate(variants):
            if fn is not last_fn:
                sig, ex = _signal_and_exits(fn(b, p))
                last_fn = fn
                if sig.shape != (b.D, B.NB, b.N):
                    raise ValueError(f"signal shape {sig.shape} != {(b.D, B.NB, b.N)}")
            hs = tables[spec.cost.spread_model]
            df, dr = simulate(b, p, sig, spec, hs, risk, d0, d1, beta, nxt, ex)
            logs[i].append(df)
            dropped[i] += dr
            log.info("%s %d: %d trades", name, y, df.height)
        sessions.append(b.dates[(b.dates >= d0) & (b.dates <= d1)])
        prev = b
    ses = np.concatenate(sessions)
    return [
        summarise(name, spec, pl.concat(logs[i], how="diagonal_relaxed"), ses, dropped[i])
        for i, (name, _, spec) in enumerate(variants)
    ]


def runs_path(window: str = "is"):
    """The run log: ``data/research/intraday/runs.parquet`` (each row carries its window).
    Raises for an unknown window."""
    from veyra import config

    ph.window(window)
    return config.DATA_DIR / "research" / "intraday" / "runs.parquet"


def log_run(r: Result, family: str, idea: str = "", params: dict | None = None,
            window: str = "is") -> None:  # fmt: skip
    """Append the run's summary to the run log (``runs_path``): every in-sample intraday
    trial is counted (for deflating the best Sharpe later), kept or not. Each row carries its
    ``window`` (rows logged before the column existed are in-sample). A run whose sessions
    reach 2022-2023 is also logged as a confirmation view (``veyra.research.views``). Safe
    across processes (``slots.registry_lock``)."""
    import json
    from datetime import UTC, datetime

    from veyra.ingest.storage import write_parquet_atomic
    from veyra.research import slots, views

    path = runs_path(window)
    daily = r.daily if r.daily is not None and "session" in r.daily.columns else None
    if daily is not None and daily.height:
        ph.guard(daily["session"], "run sessions")
        views.log_view("intraday.log_run", r.name, window, daily["session"].min(),
                       daily["session"].max(), family=family)  # fmt: skip
        if "n" in daily.columns:
            daily = daily.filter(pl.col("n") > 0)  # sessions with trades
        last = ph.as_date(daily["session"].max()) if daily.height else None
        if window == "is" and last is not None and last > ph.IS_END:
            raise ValueError(f"{r.name}: trades up to {last}, after the in-sample window, "
                             "logged as an in-sample run")  # fmt: skip
    row = {k: v for k, v in r.summary.items() if not isinstance(v, (dict, list))}
    row.update({"family": family, "idea": idea, "params": json.dumps(params or {}, default=str),
                "logged": datetime.now(UTC).isoformat(timespec="seconds"),
                "window": window})  # fmt: skip
    df = pl.DataFrame([row])
    with slots.registry_lock():
        if path.exists():
            df = pl.concat([pl.read_parquet(path), df], how="diagonal_relaxed")
        write_parquet_atomic(df, path)
