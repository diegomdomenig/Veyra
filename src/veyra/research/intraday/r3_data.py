"""What a round-3 rule reads: one year of prices, norms and news on one grid (``Data``).

A rule is a function ``fn(D) -> trades`` (the frame of ``r3.run``). ``D`` holds arrays of
sessions x names, in three groups by when they are known:

- ``D.pre["x"]`` (D, N): known before 09:30 of the session: ``pc`` (previous close in this
  session's shares, less the dividend it goes ex: the price a quiet night would give), ``dps``
  (that dividend), ``ref`` (the same close with it, what Rule 201 uses), ``sigma``, ``sig_on``, ``sig_id``, ``beta``, ``beta_sec``, ``adv``, ``rank``,
  ``member``, ``borrow``, ``cutoff``, ``sic2``, ``ssr_prev``, ``open_vol20``, ``close_vol20``;
- ``D.opening(x, t)``: ``open``, ``open_ok``, ``open_vol``, ``r_on``, NaN / False where the opening
  auction had not printed by minute t (many NYSE names open minutes late, big gaps most of all).
  ``D.at_open`` holds them raw, with ``open_t``, the minute from which they are known;
- ``D.after["x"]``: after the close: ``close``, ``close_vol``, ``ret``. **For another session's
  decisions only.**

and by minute: ``D.b`` (``bars.Bars``, 5-minute buckets; bucket k is known at t = 5(k + 1)),
``D.m`` (``minute_panel.Minutes``; minute i is known at t = i + 1, extended-hours bucket k at its
end), the norms ``D.dv20`` (D, 78, N) and ``D.rv`` / ``D.rvr`` (D, 13, N), which end with the previous
session, and the news events (``D.news_count``), known at their ``t``.

``D.flow`` (``r3_flow``) holds the signed volume per bucket, read through ``D.ofi`` / ``D.ofi_z``.

For look-backs over more sessions: ``D.back(field, k)`` puts the last ``k`` sessions of the previous
year in front of a 5-minute field, ``D.trailing(col, w, how)`` gives a trailing daily statistic,
``D.vix`` the previous close of the VIX, ``D.cal`` the calendar flags of each session.

``check_lookahead(fn, year)`` tests a rule: everything after a moment is replaced by noise, and
the trades decided up to it must not change.

``build()`` writes the norms (``r3/norms/<year>``) and ``build_news()`` the events
(``r3/news.parquet``):

- ``dv20`` / ``tr20``: mean dollar volume / trades of the bucket over the previous 20 full
  sessions (at least 10);
- ``rv`` / ``rvr``: variance of 5-minute returns, and of returns less beta x SPY, by half hour over
  the previous 21 full sessions;
- news: Benzinga articles (``story``) and 8-K filings (``8-K``), each at the minute it is known
  (one minute after publication or acceptance, rounded up), on the session whose window
  (previous 16:00, 16:00] holds it. No text.
"""

from __future__ import annotations

import logging
import warnings
from collections.abc import Callable
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from datetime import date
from functools import cached_property, lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import bars as B
from veyra.research.intraday import calendar as CAL
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3, r3_flow
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

NEWS = R.ROOT / "news.parquet"
EVENTS = R.ROOT / "events.parquet"
PRE = ("ref", "sigma", "sig_on", "sig_id", "beta", "beta_sec", "adv", "rank", "member", "borrow",
       "cutoff", "sic2", "ssr_prev", "open_vol20", "close_vol20", "mcap")  # fmt: skip
AT_OPEN = ("open", "open_ok", "open_vol", "r_on", "open_t")
AFTER = ("close", "close_vol", "ret")
NEVER = 10_000
_days = r3.days  # the look-ahead test closes ``r3.days`` to rules
T_OFF, T_MUL = 8_000, 10_000  # news keys: (cell * T_MUL) + t + T_OFF
MAD = 0.6745  # a normal return's median absolute value over its standard deviation: the
# time-series theses state thresholds in median absolute returns, ``Data.vol`` is a deviation
BAR_FIELDS = ("open", "high", "low", "close", "vwap", "volume", "trades")


def norms_dir(year: int):
    return R.ROOT / "norms" / str(year)


@dataclass
class Data:
    year: int
    dates: np.ndarray  # (D,)
    ids: np.ndarray  # (N,)
    etf: dict[str, int]
    early: np.ndarray  # (D,)
    pre: dict[str, np.ndarray]
    at_open: dict[str, np.ndarray]
    after: dict[str, np.ndarray]
    sector: np.ndarray  # (D, N) column of the sector ETF, -1 if none
    b: B.Bars = field(repr=False)
    m: MP.Minutes = field(repr=False)
    dv20: np.ndarray = field(repr=False)
    tr20: np.ndarray = field(repr=False)
    rv: np.ndarray = field(repr=False)
    rvr: np.ndarray = field(repr=False)
    news_keys: dict[str, np.ndarray] = field(repr=False)  # kind -> sorted keys
    ev: pl.DataFrame | None = field(default=None, repr=False)  # ``r3_events`` of the year
    flow: dict[str, np.ndarray] = field(default_factory=dict, repr=False)  # ``r3_flow`` fields
    testing: bool = False  # inside the look-ahead test

    @property
    def D(self) -> int:
        return len(self.dates)

    @property
    def N(self) -> int:
        return len(self.ids)

    @cached_property
    def px(self) -> np.ndarray:
        """(D, 78, N) last price at the end of each bucket (carried forward within the
        session; NaN before the first trade and after an early close)."""
        x = np.array(self.b.close, dtype=np.float32)
        for k in range(1, x.shape[1]):
            miss = ~np.isfinite(x[:, k])
            x[:, k][miss] = x[:, k - 1][miss]
        x[self.early, B.NB_EARLY :] = np.nan
        return x

    def price(self, t: int) -> np.ndarray:
        """(D, N) last price before minute ``t`` (a multiple of 5, 5..390)."""
        if t % 5 or not 5 <= t <= 390:
            raise ValueError("t must be a multiple of 5 in 5..390")
        return self.px[:, t // 5 - 1].astype(np.float64)

    def ret(self, t0: int | None, t1: int) -> np.ndarray:
        """(D, N) return from minute ``t0`` (0: the opening price, once it has printed; None: the
        previous close, dividends and splits included) to ``t1``."""
        p = self.price(t1)
        with np.errstate(invalid="ignore", divide="ignore"):
            if t0 is None:
                return (p + self.pre["dps"]) / (self.pre["pc"] + self.pre["dps"]) - 1
            return p / (self.price(t0) if t0 else self.opening("open", t1)) - 1

    def opening(self, name: str, t: int) -> np.ndarray:
        """(D, N) ``open``, ``open_vol``, ``r_on`` (NaN) or ``open_ok`` (False) as known at minute
        ``t``: only of names whose opening auction has printed."""
        x = self.at_open[name]
        return np.where(self.at_open["open_t"] <= t, x, False if x.dtype == bool else np.nan)

    def resid(self, r: np.ndarray, to: str = "sector") -> np.ndarray:
        """``r`` (D, N) less beta x the return of SPY, or of the sector ETF (SPY where a name
        has no sector)."""
        spy = r[:, [self.etf["SPY"]]]
        out = r - np.nan_to_num(self.pre["beta"], nan=1.0) * spy
        if to == "sector":
            s = np.take_along_axis(r, np.maximum(self.sector, 0), axis=1)
            y = r - np.nan_to_num(self.pre["beta_sec"], nan=1.0) * s
            out = np.where((self.sector >= 0) & np.isfinite(y), y, out)
        return out

    def vol(self, t0: int | None, t1: int, resid: bool = False) -> np.ndarray:
        """(D, N) normal volatility of the return from ``t0`` to ``t1`` (None: from the previous
        close), from the previous sessions."""
        v = self.rvr if resid else self.rv
        a = 0 if t0 is None else t0
        out = np.zeros((self.D, self.N))
        for h in range(13):
            w = max(0, min(t1, 30 * h + 30) - max(a, 30 * h)) / 5
            if w:
                out += w * v[:, h]
        if t0 is None:
            out += self.pre["sig_on"] ** 2
        return np.sqrt(out)

    def rvol(self, t0: int, t1: int) -> np.ndarray:
        """(D, N) dollar volume of minutes [t0, t1) over its normal amount."""
        k = slice(t0 // 5, t1 // 5)
        v, p = np.asarray(self.b.volume[:, k]), np.asarray(self.b.vwap[:, k])
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.nansum(v * p, axis=1) / np.nansum(self.dv20[:, k], axis=1)

    def rtrades(self, t0: int, t1: int) -> np.ndarray:
        """(D, N) number of trades in minutes [t0, t1) over its normal number."""
        k = slice(t0 // 5, t1 // 5)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.nansum(np.asarray(self.b.trades[:, k]), axis=1) / np.nansum(
                np.asarray(self.tr20[:, k]), axis=1)  # fmt: skip

    def top(self, n: int = 1000, lo: int = 0) -> np.ndarray:
        """(D, N) members with liquidity rank in [lo, n)."""
        r = self.pre["rank"]
        return self.pre["member"] & (r >= lo) & (r < n)

    def etfs(self, *names: str) -> np.ndarray:
        """Columns of these ETFs (all when none is named) that exist this year."""
        return np.array([j for k, j in self.etf.items() if not names or k in names], np.int64)

    def back(self, name: str, k: int = 60) -> np.ndarray:
        """(k + D, 78, N) the 5-minute field ``name`` with the previous year's last ``k``
        sessions in front (NaN for names without a column then, and when no earlier year is
        built). For a part of a year the rows in front are still the previous year's."""
        return np.concatenate([_tail(self.year, name, k), np.asarray(self.b.data[name])])

    def ofi(self, t0: int, t1: int, back: int = 0) -> tuple[np.ndarray, np.ndarray]:
        """(back + D, N) signed shares (buys less sells by the tick rule) and signed volume of
        minutes [t0, t1), with ``back`` sessions of the previous year in front."""
        k = slice(t0 // 5, t1 // 5)
        b, s = (np.nansum(np.asarray(self.flow[f][:, k]), axis=1) for f in ("buy", "sell"))
        n = np.isfinite(self.flow["buy"][:, k.start])
        x, v = np.where(n, b - s, np.nan), np.where(n, b + s, np.nan)
        if back:
            p, q = (_flow_tail(self.year, f, k.start, k.stop, back) for f in ("buy", "sell"))
            x, v = np.concatenate([p - q, x]), np.concatenate([p + q, v])
        return x.astype(np.float64), v.astype(np.float64)

    def ofi_z(self, t0: int, t1: int, w: int = 60) -> tuple[np.ndarray, np.ndarray]:
        """(D, N) the imbalance (signed over total volume) of minutes [t0, t1), and its distance
        from the name's mean over the previous ``w`` sessions in their standard deviations."""
        x, v = self.ofi(t0, t1, w)
        r = np.where(v > 0, x / np.where(v > 0, v, 1), np.nan)
        m, sd = _past_moments(r, w)
        with np.errstate(invalid="ignore", divide="ignore"):
            return r[w:], (r[w:] - m[w:]) / sd[w:]

    def trailing(self, col: str, w: int, how: str = "mean", least: int | None = None) -> np.ndarray:
        """(D, N) ``how`` (mean, sum, std, median, max, min) of the daily column ``col`` of
        ``r3_ref`` over the name's previous ``w`` sessions, ending with the one before."""
        full, dates = _trailing(self.year, col, w, how, least or max(w // 2, 2))
        return full[np.searchsorted(dates, self.dates)]

    @property
    def retail_ok(self) -> np.ndarray:
        """(D, N) the name's retail marks can be trusted that session (``r3_retail``: many small
        stocks lost theirs in the tick pilot, October 2016 to September 2018)."""
        from veyra.research.intraday import r3_retail

        full = np.asarray(MP.load_year(self.year, ()).dates).astype("datetime64[D]")
        return r3_retail.load(self.year)[np.searchsorted(full, self.dates.astype("datetime64[D]"))]

    def locked(self, t: int) -> np.ndarray:
        """(D, N) under Rule 201 at minute ``t``: the session after a 10% fall, or from such a fall
        on. Short sales then trade above the bid only, so the signs of ``flow`` (tick rule and
        retail alike) lean to the buy side and don't say who was in a hurry."""
        low = np.asarray(self.b.low[:, : max(t, 0) // 5], np.float64)
        out = np.asarray(self.pre["ssr_prev"]).astype(bool)
        if low.shape[1]:
            with np.errstate(invalid="ignore"):
                out = out | (np.nanmin(np.where(np.isfinite(low), low, np.inf), axis=1)
                             <= R.SSR_DROP * self.pre["ref"])  # fmt: skip
        return out

    @cached_property
    def vix(self) -> np.ndarray:
        """(D,) VIX close of the previous session."""
        v = _vix()
        i = np.searchsorted(v["date"].to_numpy().astype("datetime64[D]"), self.dates) - 1
        return v["close"].to_numpy()[i]

    @cached_property
    def cal(self) -> pl.DataFrame:
        """Calendar flags per session (``calendar.calendar``)."""
        c = CAL.calendar(r3.calendar()["date"].to_list())
        s = pl.DataFrame({"session": self.dates})
        return s.join(c, on="session", how="left", maintain_order="left")

    def news_count(self, d, j, t0, t1, kinds: tuple[str, ...] = ("story", "8-K")) -> np.ndarray:
        """Events of names ``j`` on sessions ``d`` known in (t0, t1]; ``t0=None``: since the
        previous close."""
        d, j = np.asarray(d, np.int64), np.asarray(j, np.int64)
        cell = (d * self.N + j) * T_MUL + T_OFF
        lo = cell - T_OFF if t0 is None else cell + np.asarray(t0) + 1
        hi = cell + np.asarray(t1) + 1
        return sum(
            np.searchsorted(k, hi) - np.searchsorted(k, lo)
            for q, k in self.news_keys.items() if q in kinds
        )  # fmt: skip

    def events(self, *kinds: str) -> pl.DataFrame:
        """The year's events of these kinds (``r3_events``) of names on the grid, by time: ``d``,
        ``j`` (indexes), ``t`` (known from this minute on), ``side``, ``value``, ``flag``, ``tag``."""
        return self.ev.filter(pl.col("kind").is_in(list(kinds)))

    def linked(self, d, j, kind: str, k: int = 10) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Neighbours of names ``j`` on sessions ``d`` in the firm graph ``kind`` (``links.graph``;
        ``corr``: the most correlated daily residuals of the year before): the row of the input,
        the neighbour's column and the link's weight. As known the session before, looked up
        every fifth session."""
        d, j = np.asarray(d, np.int64), np.asarray(j, np.int64)
        starts, segs = _peers(self.year, kind, k)
        g = np.searchsorted(starts, self.dates[d], side="right") - 1
        out = []
        for q in np.unique(g[g >= 0]):
            ptr, dst, w = segs[q]
            i = np.flatnonzero(g == q)
            n = ptr[j[i] + 1] - ptr[j[i]]
            pos = np.repeat(ptr[j[i]], n) + (np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n))
            out.append((np.repeat(i, n), dst[pos], w[pos]))
        if not out:
            z = np.zeros(0, np.int64)
            return z, z, np.zeros(0)
        r, o, w = (np.concatenate(x) for x in zip(*out, strict=True))
        keep = self.pre["member"][d[r], o]
        return r[keep], o[keep], w[keep]

    def history(self, d, j, w: int, name: str = "resid") -> np.ndarray:
        """(n, w) daily values of names ``j`` over the ``w`` sessions before sessions ``d``: ``resid``
        (close-to-close return less beta x SPY), ``ret`` or ``z`` (``resid`` over sigma)."""
        H = _history(self.year)
        s = np.searchsorted(H["dates"], self.dates[np.asarray(d)])
        row = s[:, None] + np.arange(-w, 0)
        out = H[name][np.maximum(row, 0), H["col"][np.asarray(j)][:, None]]
        return np.where(row >= 0, out, np.nan)

    def pair_beta(self, d, j, i, w: int = 60) -> np.ndarray:
        """Slope of name ``j``'s daily residual returns on name ``i``'s over the previous ``w``
        sessions (at least half of them)."""
        y, x = self.history(d, j, w), self.history(d, i, w)
        ok = np.isfinite(x) & np.isfinite(y)
        with np.errstate(invalid="ignore", divide="ignore"):
            b = np.where(ok, x * y, 0).sum(axis=1) / np.where(ok, x * x, 0).sum(axis=1)
        return np.where(ok.sum(axis=1) >= w // 2, b, np.nan)

    def lag_betas(self, to: str, w: int = 120, lags: int = 3, resid: bool = True) -> np.ndarray:
        """(lags + 1, D, N) slopes of each name's 5-minute returns on those of the ETF ``to``
        (``sector``: the name's own sector ETF) 0..lags buckets earlier, one lag at a time, over
        the previous ``w`` sessions (at least a third of them). ``resid``: both less beta x SPY.
        Returns are cut at 5%."""
        with np.errstate(invalid="ignore", divide="ignore"):
            c = self.back("close", w)
            r = np.clip(c[:, 1:] / c[:, :-1] - 1, -0.05, 0.05)
            del c
            if resid:
                b = np.nan_to_num(self.pre["beta"], nan=1.0).astype(np.float32)
                b = np.concatenate([np.repeat(b[:1], w, axis=0), b])
                r -= b[:, None] * r[:, :, [self.etf["SPY"]]]
        out = np.full((lags + 1, self.D, self.N), np.nan)
        for e in np.unique(self.sector[self.sector >= 0]) if to == "sector" else [self.etf[to]]:
            use = self.sector == e if to == "sector" else np.ones((self.D, self.N), bool)
            cols = np.flatnonzero(use.any(axis=0))
            y, x = r[:, :, cols], r[:, :, e]
            for k in range(lags + 1):
                xk, yk = x[:, : x.shape[1] - k, None], y[:, k:]
                ok = np.isfinite(xk) & np.isfinite(yk)
                xy = np.where(ok, xk * yk, 0).sum(axis=1, dtype=np.float64)
                xx = np.where(ok, xk * xk, 0).sum(axis=1, dtype=np.float64)
                n = np.cumsum(ok.sum(axis=1) > 20, axis=0)
                a, b = np.cumsum(xy, axis=0), np.cumsum(xx, axis=0)
                i = np.arange(w, w + self.D) - 1  # the session before
                lo = i - w

                def span(q, i=i, lo=lo):
                    return q[i] - np.where(lo[:, None] >= 0, q[np.maximum(lo, 0)], 0)

                with np.errstate(invalid="ignore", divide="ignore"):
                    v = np.where(span(n) >= w // 3, span(a) / span(b), np.nan)
                out[k][:, cols] = np.where(use[:, cols], v, out[k][:, cols])
        return out

    def touched(self, d, j, t: int, expire: int, side, limit) -> np.ndarray:
        """Which resting orders the 5-minute lows and highs up to ``expire`` can fill. The others
        may be left out of a trades frame **to save memory only**: the engine would drop them.
        In the look-ahead test every order is kept."""
        if self.testing:
            return np.ones(np.size(d), bool)
        k = slice(max(t + 1, 0) // 5, min(expire, 389) // 5 + 1)
        with np.errstate(invalid="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            lo = np.nanmin(np.asarray(self.b.low[:, k]), axis=1)[d, j]
            hi = np.nanmax(np.asarray(self.b.high[:, k]), axis=1)[d, j]
            tol = 1e-6 * np.asarray(limit)  # the panels are single precision
            return np.where(np.asarray(side) > 0, lo < limit + tol, hi > limit - tol)

    def frame(self, d, j, t, side, **cols) -> pl.DataFrame:
        """A trades frame from session and name indexes."""
        d, j = np.asarray(d, np.int64), np.asarray(j, np.int64)
        base = {"security_id": self.ids[j].astype(str), "session": self.dates[d],
                "t": np.broadcast_to(np.asarray(t, np.int32), d.shape),
                "side": np.asarray(side).astype(np.int8)}  # fmt: skip
        return pl.DataFrame({**base, **cols})

    def sector_names(self, d, j) -> list[str]:
        """Sector ETF tickers (SPY where none) for a ``hedge`` column."""
        name = {v: k for k, v in self.etf.items()}
        return [name.get(int(c), "SPY") for c in self.sector[d, j]]


@lru_cache(maxsize=6)
def _tail(year: int, name: str, k: int) -> np.ndarray:
    ids = MP.load_year(year, ()).ids
    out = np.full((k, B.NB, len(ids)), np.nan, np.float32)
    if not B.year_dir(year - 1).exists():
        return out
    b = B.load_year(year - 1, fields=(name,))
    pos = {s: i for i, s in enumerate(b.ids)}
    take = np.array([pos.get(s, -1) for s in ids])
    out[:, :, take >= 0] = np.asarray(b.data[name][-k:])[:, :, take[take >= 0]]
    return out


@lru_cache(maxsize=48)
def _flow_tail(year: int, name: str, a: int, z: int, k: int) -> np.ndarray:
    """(k, N) shares of buckets [a, z) in the previous year's last ``k`` sessions."""
    ids = MP.load_year(year, ()).ids
    out = np.full((k, len(ids)), np.nan)
    f = r3_flow.load(year - 1)
    if not f:
        return out
    pos = {s: i for i, s in enumerate(MP.load_year(year - 1, ()).ids)}
    take = np.array([pos.get(s, -1) for s in ids])
    x = np.asarray(f[name][-k:, a:z]).sum(axis=1)  # NaN on sessions without trade data
    out[:, take >= 0] = x[:, take[take >= 0]]
    return out


def _past_moments(r: np.ndarray, w: int) -> tuple[np.ndarray, np.ndarray]:
    """Mean and standard deviation of the previous ``w`` rows (at least half of them)."""
    ok = np.isfinite(r)
    y = np.where(ok, r, 0.0)

    def roll(q):
        c = np.concatenate([np.zeros((1, q.shape[1])), np.cumsum(q, axis=0)])[:-1]
        return c - np.concatenate([np.zeros((w, q.shape[1])), c[:-w]])

    n = roll(ok.astype(float))
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n >= w // 2, roll(y) / n, np.nan)
        return m, np.sqrt(np.maximum(roll(y * y) / n - m * m, 0))


@lru_cache(maxsize=12)
def _trailing(year: int, col: str, w: int, how: str, least: int):
    x = pl.concat(
        [_days(y).select("security_id", "s", "j", "date", col) for y in (year - 1, year)
         if R.days_path(y).exists()]
    ).sort("security_id", "s")  # fmt: skip
    f = getattr(pl.col(col), f"rolling_{how}")(w, min_samples=least).shift(1).over("security_id")
    x = x.with_columns(f.alias("_v")).filter(
        (pl.col("date").dt.year() == year) & (pl.col("j") >= 0)
    )
    dates = MP.load_year(year, ()).dates
    g = _dense(x, ["_v"], len(dates), len(MP.load_year(year, ()).ids), r3._first_s(year))["_v"]
    return g, dates


@lru_cache(maxsize=1)
def _vix() -> pl.DataFrame:
    return (
        pl.read_parquet(config.DATA_DIR / "clean" / "macro" / "cboe.parquet")
        .filter((pl.col("index") == "VIX") & (pl.col("date") <= config.RESEARCH_END)).sort("date")
    )  # fmt: skip


HIST = 1300  # sessions of history kept in front of a year


@lru_cache(maxsize=1)
def _history(year: int) -> dict[str, np.ndarray]:
    """Daily residual returns of the year's names, from about five years before it."""
    ids = pl.DataFrame({"security_id": MP.load_year(year, ()).ids}).with_row_index("c")
    parts = []
    for y in range(max(R.FIRST_YEAR, year - 5), year + 1):
        x = _days(y).select("security_id", "date", "ret", "beta", "sigma", "etf")
        spy = x.filter(pl.col("etf") == "SPY").select("date", pl.col("ret").alias("m"))
        parts.append(x.join(ids, on="security_id").join(spy, on="date"))
    x = pl.concat(parts)
    dates = np.unique(x["date"].to_numpy().astype("datetime64[D]"))
    s, c = np.searchsorted(dates, x["date"].to_numpy().astype("datetime64[D]")), x["c"].to_numpy()
    e = x["ret"] - x["beta"].fill_nan(1.0).fill_null(1.0) * x["m"]
    out = {"dates": dates, "col": np.arange(ids.height)}
    for k, v in (("resid", e), ("ret", x["ret"]), ("z", e / x["sigma"])):
        a = np.full((dates.size, ids.height), np.nan, np.float32)
        a[s, c] = v.cast(pl.Float64).fill_null(np.nan).to_numpy()
        out[k] = a
    return out


@lru_cache(maxsize=8)
def _peers(year: int, kind: str, k: int) -> tuple[np.ndarray, list]:
    """Start dates and, per start, the graph as (pointer by source column, neighbour columns,
    weights) from the session before."""
    from veyra.links import graph

    m = MP.load_year(year, ())
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    pos = pl.DataFrame({"id": m.ids, "c": np.arange(len(m.ids))})
    starts, segs = [], []
    for i in range(0, len(m.dates), 5 if kind != "corr" else 21):
        before = int(np.searchsorted(cal, m.dates[i])) - 1
        if before < 0:
            continue
        if kind == "corr":
            e = _most_correlated(year, m.dates[i], k)
        else:
            e = graph.neighbors(cal[before].astype(object), kind, k)
            e = (e.select("src_id", "dst_id", "weight", "rank")
                 .join(pos.rename({"id": "src_id", "c": "a"}), on="src_id")
                 .join(pos.rename({"id": "dst_id", "c": "b"}), on="dst_id").sort("a", "rank"))  # fmt: skip
        a = e["a"].to_numpy()
        ptr = np.searchsorted(a, np.arange(len(m.ids) + 1))
        starts.append(m.dates[i])
        segs.append((ptr, e["b"].to_numpy().astype(np.int64), e["weight"].to_numpy()))
    return np.array(starts), segs


def _most_correlated(year: int, day, k: int) -> pl.DataFrame:
    """Each member's ``k`` most correlated names, daily residuals of the previous 252 sessions."""
    from veyra.links import common

    H = _history(year)
    s = int(np.searchsorted(H["dates"], day))
    x = H["resid"][max(s - 252, 0) : s]
    ids = MP.load_year(year, ()).ids
    mem = {a for a in common.members_on(np.datetime64(day, "D").astype(object))["security_id"]}
    c = np.flatnonzero((np.isfinite(x).sum(axis=0) >= 126) & np.array([a in mem for a in ids]))
    if c.size <= k:
        return pl.DataFrame({"a": [], "b": [], "weight": []}, schema_overrides={"a": pl.Int64})
    y = np.nan_to_num(x[:, c] - np.nanmean(x[:, c], axis=0))
    y = np.clip(y / y.std(axis=0), -5, 5)
    q = (y.T @ y) / len(y)
    np.fill_diagonal(q, -9)
    pairs = common.company_pairs([ids[i] for i in c])
    at = {ids[i]: n for n, i in enumerate(c)}
    q[[at[v] for v in pairs["a"]], [at[v] for v in pairs["b"]]] = -9
    top = np.argpartition(-q, k, axis=1)[:, :k]
    w = np.take_along_axis(q, top, axis=1)
    return pl.DataFrame({"a": np.repeat(c, k), "b": c[top].ravel(), "weight": w.ravel()})


def _dense(x: pl.DataFrame, cols, D: int, N: int, s0: int) -> dict[str, np.ndarray]:
    d, j = x["s"].to_numpy() - s0, x["j"].to_numpy()
    out = {}
    for c in cols:
        if x[c].dtype == pl.Boolean:
            a = np.zeros((D, N), bool)
            a[d, j] = x[c].fill_null(False).to_numpy()
        elif x[c].dtype.is_integer():
            a = np.full((D, N), -1, np.int32)
            a[d, j] = x[c].fill_null(-1).to_numpy()
        else:
            a = np.full((D, N), np.nan)
            a[d, j] = x[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
        out[c] = a
    return out


# functions that add to a year's Data, called at the end of :func:`load` (rule helpers register
# theirs on import), so that the look-ahead test cuts and scrambles their data like the rest
MORE: list = []


def load(year: int, news: bool = True, norms: bool = True) -> Data:
    """The year's :class:`Data` (big arrays stay on disk until read)."""
    m = MP.load_year(year)
    b = B.load_year(year, fields=BAR_FIELDS)
    x = _days(year).filter(pl.col("j") >= 0)
    D, N, s0 = len(m.dates), len(m.ids), r3._first_s(year)
    x = x.with_columns(pl.col("sic").cast(pl.Int32, strict=False))
    pre = _dense(x, (*PRE, "sic"), D, N, s0)
    d, j = x["s"].to_numpy() - s0, x["j"].to_numpy()
    pre["dps"] = np.zeros((D, N))
    pre["dps"][d, j] = (x["div"] / x["split"]).fill_null(0).to_numpy()
    pre["pc"] = pre["ref"] - pre["dps"]
    sec = np.full((D, N), -1, np.int32)
    code = x["sector"].replace_strict(m.etf, default=-1, return_dtype=pl.Int32).fill_null(-1)
    sec[x["s"].to_numpy() - s0, x["j"].to_numpy()] = code.to_numpy()
    ids = np.array(m.ids, dtype=object)
    q = {}
    if news:
        e = pl.read_parquet(NEWS, columns=["security_id", "session", "t", "kind"])
        e = e.filter(pl.col("session").dt.year() == year)
        pos = pl.DataFrame({"security_id": m.ids, "_j": np.arange(N)})
        di = pl.DataFrame({"session": m.dates, "_d": np.arange(D)})
        e = e.join(pos, on="security_id").join(di, on="session")
        for k in ("story", "8-K"):
            f = e.filter(pl.col("kind") == k)
            cell = f["_d"].to_numpy() * N + f["_j"].to_numpy()
            q[k] = np.sort(cell * T_MUL + T_OFF + f["t"].to_numpy())
    ev = None
    if news and EVENTS.exists():
        pos = pl.DataFrame({"security_id": m.ids, "j": np.arange(N)})
        di = pl.DataFrame({"session": m.dates, "d": np.arange(D)})
        ev = pl.read_parquet(EVENTS).filter(pl.col("session").dt.year() == year)
        ev = ev.join(pos, on="security_id").join(di, on="session").drop("security_id", "session")
        ev = ev.sort("d", "t", "j", "kind", "ref")
    nd = norms_dir(year)
    dv, tr, rv, rvr = (
        (np.load(nd / f"{f}.npy", mmap_mode="r") for f in ("dv20", "tr20", "rv", "rvr"))
        if norms else (None,) * 4
    )  # fmt: skip
    op = _dense(x, AT_OPEN, D, N, s0)
    if (op["open_t"] < 0).any():  # no time stamp: from the end of the first 5 minutes that trade
        vol = np.nan_to_num(np.asarray(b.volume)) > 0
        first = np.where(vol.any(axis=1), 5 * vol.argmax(axis=1) + 5, NEVER)
        op["open_t"] = np.where(op["open_t"] < 0, first, op["open_t"]).astype(np.int32)
    data = Data(year, m.dates, ids, dict(m.etf), m.early, pre, op,
                _dense(x, AFTER, D, N, s0), sec, b, m, dv, tr, rv, rvr, q, ev, r3_flow.load(year))  # fmt: skip
    for add in MORE:
        add(data)
    return data


# --------------------------------------------------------------------------- look-ahead test


def part(D: Data, a: int, z: int, minutes: bool = True) -> Data:
    """Sessions a..z-1 of ``D``, in memory (arrays may be changed). Without ``minutes`` the
    regular-session minutes are left out: a rule that reads them fails."""
    s = slice(a, z)

    def cp(x):
        return np.array(x[s])

    lo, hi = a * D.N * T_MUL, z * D.N * T_MUL
    news = {k: v[(v >= lo) & (v < hi)] - lo for k, v in D.news_keys.items()}
    return Data(
        D.year, cp(D.dates), D.ids, D.etf, cp(D.early), {k: cp(v) for k, v in D.pre.items()},
        {k: cp(v) for k, v in D.at_open.items()}, {k: cp(v) for k, v in D.after.items()},
        cp(D.sector),
        replace(D.b, dates=cp(D.b.dates), early=cp(D.b.early),
                data={k: cp(v) for k, v in D.b.data.items()}),
        replace(D.m, dates=cp(D.m.dates), early=cp(D.m.early),
                data={k: cp(v) for k, v in D.m.data.items() if minutes or k in MP.EXTENDED}),
        cp(D.dv20), cp(D.tr20), cp(D.rv), cp(D.rvr), news,
        None if D.ev is None else D.ev.filter(pl.col("d").is_between(a, z - 1)).with_columns(
            pl.col("d") - a), {k: cp(v) for k, v in D.flow.items()}, testing=True,
    )  # fmt: skip


def scramble_after(D: Data, d: int, t: int, seed: int = 0) -> None:
    """Replace in place everything known after minute ``t`` of session ``d`` by noise."""
    rng = np.random.default_rng(seed)

    def noise(x, sl):
        v = x[sl]
        if v.dtype.kind == "b":
            x[sl] = rng.random(v.shape) < 0.5
        elif v.dtype.kind == "i":  # other names' values
            x[sl] = v[..., rng.permutation(v.shape[-1])]
        elif v.dtype.kind == "f":  # other names' values, rescaled, and new gaps
            y = v[..., ::-1] if v.ndim < 3 else v[:, ::-1]
            y = y * rng.uniform(0.5, 2.0, v.shape).astype(v.dtype)
            y[rng.random(v.shape) < 0.05] = np.nan
            x[sl] = y

    for x in D.pre.values():
        noise(x, slice(d + 1, None))
    noise(D.sector, slice(d + 1, None))
    late = np.flatnonzero(D.at_open["open_t"][d] > t)  # auctions still to come
    for k, x in D.at_open.items():
        noise(x, slice(d + 1, None))
        if k == "open_t":
            x[d, late] = rng.integers(max(t, 0) + 1, max(t, 0) + 60, late.size)
        elif x.dtype == bool:
            x[d, late] = rng.random(late.size) < 0.5
        else:
            x[d, late] = x[d, rng.permutation(late)] * rng.uniform(0.5, 2.0, late.size)
    for x in D.after.values():
        noise(x, slice(d, None))
    for x in (D.dv20, D.tr20, D.rv, D.rvr):
        noise(x, slice(d + 1, None))
    kb = max(t, 0) // 5  # buckets that end by t are known
    for x in (*D.b.data.values(), *D.flow.values()):
        noise(x, slice(d + 1, None))
        noise(x, (slice(d, d + 1), slice(kb, None)))
    ke = min(max((t + 330) // 5, 0), MP.NPRE) if t < 390 else MP.NPRE + min((t - 390) // 5, 48)
    for f, x in D.m.data.items():
        first = ke if f in MP.EXTENDED else max(t, 0)
        noise(x, slice(d + 1, None))
        x[d, :, first:] = np.where(
            rng.random(x[d, :, first:].shape) < 0.05, np.nan,
            x[d, ::-1, first:] * rng.uniform(0.5, 2.0, x[d, :, first:].shape))  # fmt: skip
    for k, q in D.news_keys.items():
        cell, tt = q // T_MUL, q % T_MUL - T_OFF
        dd = cell // D.N
        late = (dd > d) | ((dd == d) & (tt > t))
        q2 = np.concatenate([q[~late], q[late & (rng.random(q.size) < 0.5)]])
        j = rng.integers(0, D.N, 3 * D.N)
        new = (d * D.N + j) * T_MUL + T_OFF + rng.integers(t + 1, max(t + 2, 391), j.size)
        D.news_keys[k] = np.sort(np.concatenate([q2, new]))
    if D.ev is not None:  # later events: half vanish, the others move to other names, new ones
        late = (pl.col("d") > d) | ((pl.col("d") == d) & (pl.col("t") > t))
        a, b = D.ev.filter(~late), D.ev.filter(late)
        x = b.with_columns(pl.Series("j", rng.integers(0, D.N, b.height)), side=-pl.col("side"))
        D.ev = pl.concat([a, b.filter(pl.Series(rng.random(b.height) < 0.5)), x]).sort(
            "d", "t", "j", "kind", "ref")  # fmt: skip
    D.__dict__.pop("px", None)


@contextmanager
def _closed():
    """While a rule is tested the engine's reference tables, which hold the future, are shut: a
    rule may only read ``Data``."""

    def shut(year):
        raise AssertionError("a rule read r3.days itself: it may only use Data")

    r3.days = shut
    try:
        yield
    finally:
        r3.days = _days


def check_rules(fns: dict[str, Callable[[Data], pl.DataFrame]], whole: Data, start: int = 60,
                n: int = 40, cuts: int = 4, minutes: bool = True) -> dict[str, int]:  # fmt: skip
    """The look-ahead test of several rules: rule -> trades covered.

    Each rule runs on ``n`` sessions as they are. Then, for up to ``cuts`` moments (d, t) at
    which it decided a trade, spread over the sessions, everything known only after minute t of
    session d is replaced by noise and the later sessions but two are cut off: the trades
    decided up to that moment must be identical. A rule without a trade on those sessions
    gets 0: nothing was shown."""
    with _closed():
        base = {k: fn(part(whole, start, start + n, minutes)) for k, fn in fns.items()}
    dates = whole.dates[start : start + n]
    want: dict[tuple[int, int], list[str]] = {}
    for k, x in base.items():
        d = np.searchsorted(dates, x["session"].to_numpy().astype("datetime64[D]"))
        at = sorted({(int(a), int(b)) for a, b in zip(d, x["t"].to_numpy(), strict=True)
                     if 3 <= a < n - 2})  # fmt: skip
        if not at:
            continue
        mine = {at[int(i)] for i in np.linspace(0, len(at) - 1, min(cuts, len(at)))}
        for c in mine:
            want.setdefault(c, []).append(k)
    covered = dict.fromkeys(fns, 0)
    key = ["session", "security_id", "t", "side"]
    for i, ((d, t), who) in enumerate(sorted(want.items())):
        D = part(whole, start, start + d + 3, minutes)
        scramble_after(D, d, t, seed=i)
        day = pl.lit(dates[d]).cast(pl.Date)
        keep = (pl.col("session") < day) | ((pl.col("session") == day) & (pl.col("t") <= t))
        for k in who:
            cols = sorted(base[k].columns)
            with _closed():
                got = fns[k](D)
            a, b = (x.filter(keep).select(cols).sort(key) for x in (base[k], got))
            if "exit_t" in cols:  # an exit after the moment may depend on what came after it
                known = (pl.col("session") < day) | (pl.col("exit_t") <= t)
                a, b = (x.with_columns(pl.when(known).then("exit_t")) for x in (a, b))
            if not a.equals(b):
                raise AssertionError(
                    f"{k}: decisions up to minute {t} of {dates[d]} changed when only later data "
                    f"did: {a.height} trades, then {b.height}; "
                    f"{a.join(b, on=cols, how='anti').head(3).to_dicts()}"
                )
            covered[k] += a.filter(pl.col("session") == day).height
    return covered


def check_lookahead(fn: Callable[[Data], pl.DataFrame], year: int = 2016,
                    whole: Data | None = None, **kw) -> int:  # fmt: skip
    """:func:`check_rules` for one rule; raises when it decided no trade to test."""
    n = check_rules({"rule": fn}, whole or load(year), **kw)["rule"]
    if not n:
        raise AssertionError("no trade was decided on a tested session: nothing was checked")
    return n


# --------------------------------------------------------------------------- builders


def _roll(x: np.ndarray, w: int, least: int) -> np.ndarray:
    """Mean over the previous ``w`` rows (not the row's own), NaN skipped."""
    ok = np.isfinite(x)
    c = np.concatenate([np.zeros_like(x[:1], np.float64), np.cumsum(np.where(ok, x, 0.0), axis=0)])
    n = np.concatenate([np.zeros_like(x[:1], np.int32), np.cumsum(ok, axis=0, dtype=np.int32)])
    hi = np.arange(len(x))
    lo = np.maximum(hi - w, 0)
    s, k = c[hi] - c[lo], n[hi] - n[lo]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(k >= least, s / k, np.nan)


def _year_inputs(year: int) -> tuple[list[np.ndarray], list[str]]:
    """Dollar volume and trades (D, 78, N), and the half-hour mean squared 5-minute return, total
    and less beta x SPY (D, 13, N); NaN on early closes."""
    b = B.load_year(year, fields=("open", "close", "vwap", "volume", "trades"))
    N = b.N
    c = np.array(b.close, dtype=np.float32)
    first = np.array(b.open[:, 0], dtype=np.float32)
    for k in range(1, B.NB):
        miss = ~np.isfinite(c[:, k])
        c[:, k][miss] = c[:, k - 1][miss]
    with np.errstate(invalid="ignore", divide="ignore"):
        r = c / np.concatenate([first[:, None], c[:, :-1]], axis=1) - 1
    x = _days(year).filter(pl.col("j") >= 0)
    beta = _dense(x, ["beta"], b.D, N, r3._first_s(year))["beta"]
    e = r - np.nan_to_num(beta, nan=1.0)[:, None].astype(np.float32) * r[:, :, [b.etf["SPY"]]]
    dead = ~np.isfinite(r).any(axis=1)  # no trade that session
    out = [np.nan_to_num(np.asarray(b.volume, np.float32) * np.asarray(b.vwap, np.float32)),
           np.nan_to_num(np.asarray(b.trades, np.float32))]  # fmt: skip
    out += [np.nan_to_num(q * q).reshape(b.D, 13, 6, N).mean(axis=2) for q in (r, e)]
    for a in out:
        a[dead[:, None].repeat(a.shape[1], 1)] = np.nan
        a[b.early] = np.nan
    return out, b.ids


NORMS = (("dv20", 20), ("tr20", 20), ("rv", 21), ("rvr", 21))
LEAD = 25


def build(years: list[int] | None = None, again: bool = False) -> None:
    """The norms of every year whose bars and reference table exist (``again``: also those
    already written). A year that has grown since is built again."""
    tail = None
    for y in years or [y for y in B.years_built() if R.days_path(y).exists()]:
        d = norms_dir(y)
        todo = [k for k, _ in NORMS if again or not MP.built(d / f"{k}.npy", y)]
        if not todo:
            tail = None
            continue
        if tail is None and B.year_dir(y - 1).exists() and R.days_path(y - 1).exists():
            q, prev = _year_inputs(y - 1)
            tail = [a[-LEAD:].copy() for a in q], prev
            del q
        now, ids = _year_inputs(y)
        d.mkdir(parents=True, exist_ok=True)
        take = None
        if tail is not None:
            pos = {s: i for i, s in enumerate(tail[1])}
            take = np.array([pos.get(s, -1) for s in ids])
        for i, (name, w) in enumerate(NORMS):
            a, n = now[i], 0
            if take is not None:
                p = tail[0][i][:, :, np.maximum(take, 0)].copy()
                p[:, :, take < 0] = np.nan
                a, n = np.concatenate([p, a]), LEAD
            if name in todo:
                np.save(d / f"{name}.npy", _roll(a, w, 10)[n:].astype(np.float32))
        tail = [a[-LEAD:].copy() for a in now], ids
        log.info("r3 norms %d: %s", y, todo)


def _on_session(e: pl.DataFrame) -> pl.DataFrame:
    """Add ``session`` and ``t`` to events with a UTC time ``ts`` (when it is public)."""
    cal = r3.calendar().select("date")
    # a session's window ends at 16:00, early closes too: a 13:00-16:00 item on one is unusable
    # that day and still counts as news of it
    end = cal.with_columns(
        (pl.col("date").cast(pl.Datetime("us")) + pl.duration(hours=16))
        .dt.replace_time_zone("America/New_York").alias("end")
    )  # fmt: skip
    e = e.with_columns(
        (pl.col("ts") + pl.duration(minutes=1)).dt.convert_time_zone("America/New_York").alias("k")
    )
    e = e.sort("k").join_asof(end.sort("end"), left_on="k", right_on="end", strategy="forward")
    e = e.drop_nulls("date")
    # wall-clock minutes from 09:30 of the session (a daylight-saving change over a weekend
    # shifts only how long ago the item was, by an hour)
    wall = pl.col("k").dt.replace_time_zone(None)
    zero = pl.col("date").cast(pl.Datetime("us")) + pl.duration(minutes=570)
    mins = (wall - zero).dt.total_microseconds() / 60e6
    return e.with_columns(
        mins.ceil().clip(-T_OFF + 1, None).cast(pl.Int32).alias("t"),
        pl.col("date").alias("session"),
    ).drop("k", "end", "date")


def build_news() -> None:
    last = config.RESEARCH_END
    lim = pl.lit(date(R.FIRST_YEAR - 1, 12, 25)), pl.lit(last)
    d = config.DATA_DIR / "clean"
    n = (
        pl.scan_parquet(d / "benzinga" / "news_tickers.parquet")
        .filter(pl.col("published").dt.date().is_between(*lim) & pl.col("security_id").is_not_null())
        .select("security_id", pl.col("published").alias("ts"), pl.col("id").alias("ref"),
                "n_tickers")
        .unique(["security_id", "ref"])
        .collect()
        .with_columns(pl.lit("story").alias("kind"), pl.col("ref").cast(pl.String))
    )  # fmt: skip
    c = pl.read_parquet(d / "sec" / "security_ciks.parquet").select(
        "security_id", "cik", "first", "last")  # fmt: skip
    f = (
        pl.scan_parquet(d / "sec" / "filings.parquet")
        .filter(pl.col("form").is_in(["8-K", "8-K/A"]) & pl.col("accepted").is_not_null()
                & pl.col("accepted").dt.date().is_between(*lim))
        .select("cik", "accn", "accepted").collect()
        .join(c, on="cik")
        # one company code can have had several securities: the one live around the filing
        .filter(pl.col("accepted").dt.date().is_between(
            pl.col("first") - pl.duration(days=400), pl.col("last") + pl.duration(days=100)))
        .select("security_id", pl.col("accepted").alias("ts"), pl.col("accn").alias("ref"),
                pl.lit(1, pl.Int16).alias("n_tickers"), pl.lit("8-K").alias("kind"))
        .unique(["security_id", "ref"])
    )  # fmt: skip
    e = _on_session(pl.concat([n.select(f.columns), f]))
    e = e.filter(pl.col("session") <= last).sort("session", "security_id", "t")
    write_parquet_atomic(e, NEWS)
    log.info("r3 news: %d events, %s", e.height, dict(e["kind"].value_counts().iter_rows()))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if not NEWS.exists():
        build_news()
    build()
