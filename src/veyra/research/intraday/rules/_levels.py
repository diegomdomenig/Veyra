"""Daily highs, lows and other levels of past sessions on the grid of ``Data``, a walk through the
session bucket by bucket, and short interest and short volume as known before the open.

``hist(D, what, w)`` puts ``w`` sessions of the previous year in front of the year's own (rows ``w + d``
is session ``d``). Prices are as traded; ``past(D, what, w)`` restates them in shares of session ``d``.
"""

import warnings
from functools import lru_cache
from types import SimpleNamespace

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_data as RD

NOISE = "ignore"
FINRA = config.DATA_DIR / "clean" / "finra"
BARS = {"high": ("high", np.fmax), "low": ("low", np.fmin)}


def _reduce(b, what: str) -> np.ndarray:
    """(D, N) the session's ``high``, ``low``, dollar volume ``dv`` or last regular price ``last``."""
    if what in BARS:
        name, f = BARS[what]
        return f.reduce(np.asarray(b.data[name]), axis=1).astype(np.float64)
    if what == "last":
        x = np.asarray(b.data["close"])
        return np.where(np.isfinite(x[:, -1]), x[:, -1], x[:, B.NB_EARLY - 1]).astype(np.float64)
    v = np.asarray(b.data["volume"], np.float32) * np.asarray(b.data["vwap"], np.float32)
    return np.where(np.isfinite(v).any(axis=1), np.nansum(v, axis=1, dtype=np.float64), np.nan)


@lru_cache(maxsize=12)
def _year(year: int, what: str) -> np.ndarray:
    """A whole finished year of :func:`_reduce`, or of a column of the daily table."""
    if what in ("high", "low", "last", "dv"):
        return _reduce(B.load_year(year, fields=("high", "low", "close", "volume", "vwap")), what)
    b = B.load_year(year, fields=())
    x = RD._days(year).filter(pl.col("j") >= 0)
    return RD._dense(x, [what], len(b.dates), len(b.ids), RD.r3._first_s(year))[what].astype(float)


def _front(D, x: np.ndarray, w: int) -> np.ndarray:
    """The last ``w`` rows of last year's (D', N') array on this year's columns."""
    out = np.full((w, D.N), np.nan)
    pos = {s: i for i, s in enumerate(B.load_year(D.year - 1, fields=()).ids)}
    take = np.array([pos.get(s, -1) for s in D.ids])
    k = min(w, len(x))
    out[w - k :, take >= 0] = x[len(x) - k :][:, take[take >= 0]]
    return out


def hist(D, what: str, w: int) -> np.ndarray:
    """(w + D, N) ``high``, ``low``, ``last``, ``dv`` (regular session), or a daily column (``close``, ``ret``,
    ``r_on``, ``split``). Only rows before ``w + d`` are known before session ``d``, but for ``split``
    and ``ref``, which are known before its open."""
    key = f"_hist_{what}_{w}"
    if key not in D.__dict__:
        if what in ("high", "low", "last", "dv"):
            now = _reduce(D.b, what)
        elif what in D.after:
            now = D.after[what].astype(float)
        elif what in D.pre:
            now = D.pre[what].astype(float)
        elif what in D.at_open:
            now = D.at_open[what].astype(float)
        else:  # split: published ahead
            now = _year(D.year, what)[np.searchsorted(MP.load_year(D.year, ()).dates, D.dates)]
        D.__dict__[key] = np.concatenate([_front(D, _year(D.year - 1, what), w), now])
    return D.__dict__[key]


def shares(D, w: int) -> np.ndarray:
    """(w + D, N) cumulated split factor: price x this / the row's own = price in the row's shares."""
    s = hist(D, "split", w)
    return np.cumprod(np.where(np.isfinite(s) & (s > 0), s, 1.0), axis=0)


def past(D, what: str, w: int, how: str, skip: int = 0) -> np.ndarray:
    """(D, N) ``max`` or ``min`` of ``what`` over the ``w`` sessions before (leaving out the last
    ``skip``), in the shares of the session. NaN with under half of them."""
    key = f"_past_{what}_{w}_{how}_{skip}"
    if key not in D.__dict__:
        W, c = w + skip, shares(D, w + skip)
        x = hist(D, what, W) * c
        f = np.fmax if how == "max" else np.fmin
        out = np.full((D.D, D.N), np.nan)
        for d in range(D.D):
            y = x[d : d + w]
            out[d] = np.where(
                np.isfinite(y).sum(axis=0) >= max(w // 2, 1), f.reduce(y, axis=0), np.nan
            )
        D.__dict__[key] = out / c[W:]
    return D.__dict__[key]


def atr(D, w: int = 20) -> np.ndarray:
    """(D, N) average true range of the ``w`` sessions before, as a share of the previous close."""
    key = f"_atr_{w}"
    if key not in D.__dict__:
        c = hist(D, "ref", w)
        with np.errstate(invalid=NOISE, divide=NOISE):
            tr = (np.fmax(hist(D, "high", w), c) - np.fmin(hist(D, "low", w), c)) / c
        D.__dict__[key] = RD._roll(tr, w, w // 2)[w:]
    return D.__dict__[key]


def yesterday(D) -> SimpleNamespace:
    """(D, N) of the previous session, as known before the open: its return over the volatility known
    then ``z``, ``ret``, where it closed in its range ``loc`` (0 low, 1 high), dollar volume over
    the median of the 20 sessions before ``rvol``."""
    if "_yest" not in D.__dict__:
        c, h, lo = (hist(D, k, 1)[:-1] for k in ("last", "high", "low"))
        r, s = hist(D, "ret", 1)[:-1], hist(D, "sigma", 1)[:-1]
        v = hist(D, "dv", 21)
        med = np.full((D.D, D.N), np.nan)
        with warnings.catch_warnings(), np.errstate(invalid=NOISE, divide=NOISE):
            warnings.simplefilter("ignore", RuntimeWarning)
            for d in range(D.D):
                med[d] = np.nanmedian(v[d : d + 20], axis=0)
            D.__dict__["_yest"] = SimpleNamespace(
                ret=r, z=r / s, loc=(c - lo) / (h - lo), rvol=v[20:-1] / med)  # fmt: skip
    return D.__dict__["_yest"]


def walk(D, first: int = 0, last: int = 77):
    """Buckets ``first``..``last`` in turn: ``k``, ``t`` (its end), the bucket's ``o h l c v p`` and
    relative volume ``rv``; the session's ``hi`` / ``lo`` through it and ``hi0`` / ``lo0`` before it, and
    its running ``vwap`` (NaN prices where nothing traded) and volume over normal ``rv0``."""
    b = D.b
    hi, lo = (np.full((D.D, D.N), np.nan) for _ in "ab")
    cv, cpv, dv, dn = (np.zeros((D.D, D.N)) for _ in "abcd")
    for k in range(last + 1):
        h, lw, v, p = (
            np.asarray(b.data[f][:, k], np.float64) for f in ("high", "low", "volume", "vwap")
        )
        hi0, lo0 = hi, lo
        hi, lo = np.fmax(hi, h), np.fmin(lo, lw)
        on = np.isfinite(p) & (v > 0)
        cv, cpv = cv + np.where(on, v, 0), cpv + np.where(on, v * np.where(on, p, 0), 0)
        n = np.asarray(D.dv20[:, k], np.float64)
        dv, dn = dv + np.where(on, v * p, 0), dn + np.where(np.isfinite(n), n, 0)
        if k < first:
            continue
        with np.errstate(invalid=NOISE, divide=NOISE):
            yield SimpleNamespace(
                k=k, t=5 * k + 5, o=np.asarray(b.data["open"][:, k], np.float64), h=h, l=lw,
                c=np.asarray(b.data["close"][:, k], np.float64), v=v, p=p, hi=hi, lo=lo, hi0=hi0, lo0=lo0,
                rv=np.where(on, v * p, 0) / n, rv0=dv / dn, vwap=cpv / cv)  # fmt: skip


def quiet(D, d, j, t, back=None) -> np.ndarray:
    """Rows without any news of the name since the previous close (or for ``back`` minutes)."""
    return D.news_count(d, j, None if back is None else np.asarray(t) - back, t) == 0


def split_news(D, d, j, t, news) -> np.ndarray:
    """Rows with (True), without (False) or whatever (None) news since the previous close."""
    q = np.ones(np.size(d), bool)
    return q if news is None else quiet(D, d, j, t) != news


def rvol_at(D, d, j, t, w: int = 15) -> np.ndarray:
    """Dollar volume over normal of the complete buckets in the last ``w`` minutes before ``t`` (rows)."""
    n = w // 5
    k = np.asarray(t)[:, None] // 5 - np.arange(1, n + 1)
    ok, k = k >= 0, np.maximum(k, 0)
    v = (
        np.asarray(D.b.volume)[d[:, None], k, j[:, None]]
        * np.asarray(D.b.vwap)[d[:, None], k, j[:, None]]
    )
    m = np.asarray(D.dv20)[d[:, None], k, j[:, None]]
    with np.errstate(invalid=NOISE, divide=NOISE):
        return np.where(ok, np.nan_to_num(v), 0).sum(axis=1) / np.where(
            ok, np.nan_to_num(m), 0
        ).sum(axis=1)


def concat(D, out: list) -> pl.DataFrame:
    out = [x for x in out if x.height]
    return pl.concat(out, how="diagonal_relaxed") if out else D.frame([], [], 0, [])


# --------------------------------------------------------------------------- shorts


@lru_cache(maxsize=4)
def _short_volume(year: int, w: int) -> pl.DataFrame:
    x = pl.concat([
        pl.scan_parquet(FINRA / "short_volume" / f"{y}.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("total_volume") > 0))
        .group_by("security_id", "known")
        .agg((pl.col("short_volume").sum() / pl.col("total_volume").sum()).alias("x")).collect()
        for y in (year - 1, year)
    ]).sort("security_id", "known")  # fmt: skip
    m = pl.col("x").rolling_mean(w, min_samples=w // 2)
    x = x.with_columns(m.over("security_id").alias("m"))
    mu, sd = (getattr(pl.col("m"), f)(60, min_samples=30) for f in ("rolling_mean", "rolling_std"))
    return x.with_columns(((pl.col("m") - mu) / sd).over("security_id").alias("z")).drop("x")


def _lay(D, x: pl.DataFrame, cols, age: int) -> list[np.ndarray]:
    """The latest values known (``known`` <= the session) on each session, up to ``age`` days old."""
    grid = pl.DataFrame(
        {"known": np.repeat(D.dates, D.N), "security_id": np.tile(D.ids.astype(str), D.D)}
    )
    grid = grid.with_columns(pl.col("known").cast(pl.Date))
    y = grid.with_row_index("i").sort("known").join_asof(
        x.sort("known"), on="known", by="security_id", strategy="backward",
        tolerance=f"{age}d", check_sortedness=False).sort("i")  # fmt: skip
    return [y[c].cast(pl.Float64).fill_null(np.nan).to_numpy().reshape(D.D, D.N) for c in cols]


def short_volume(D, w: int = 20) -> tuple[np.ndarray, np.ndarray]:
    """(D, N) short share of the volume reported off exchange, mean of the last ``w`` sessions before
    this one, and its distance from its own 60 sessions in deviations."""
    key = f"_svr_{w}"
    if key not in D.__dict__:
        D.__dict__[key] = _lay(D, _short_volume(D.year, w), ("m", "z"), 7)
    return D.__dict__[key]


@lru_cache(maxsize=1)
def _short_interest() -> pl.DataFrame:
    return (
        pl.scan_parquet(FINRA / "short_interest.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= config.RESEARCH_END))
        .group_by("security_id", "known").agg(pl.col("short_interest").sum()).collect()
    )  # fmt: skip


def short_interest(D) -> np.ndarray:
    """(D, N) short interest over shares outstanding, by its publication date (from January 2018)."""
    if "_si" not in D.__dict__:
        si = _lay(D, _short_interest(), ("short_interest",), 45)[0]
        with np.errstate(invalid=NOISE, divide=NOISE):
            D.__dict__["_si"] = si * D.pre["pc"] / D.pre["mcap"]
    return D.__dict__["_si"]


def pct_rank(x: np.ndarray) -> np.ndarray:
    """(D, N) rank within the session, 0..1; NaN stays."""
    ok = np.isfinite(x)
    r = np.argsort(np.argsort(np.where(ok, x, np.inf), axis=1, kind="stable"), axis=1)
    with np.errstate(invalid=NOISE, divide=NOISE):
        return np.where(ok, r / np.maximum(ok.sum(axis=1, keepdims=True) - 1, 1), np.nan)


def crowding(D, top: int = 2000, w: int = 20) -> np.ndarray:
    """(D, N) rank among members of short interest over shares outstanding; before it exists (January
    2018), of the short share of off-exchange volume, a weak stand-in."""
    key = f"_crowd_{top}_{w}"
    if key not in D.__dict__:
        ok = D.top(top)
        a, b = (
            pct_rank(np.where(ok, x, np.nan)) for x in (short_interest(D), short_volume(D, w)[0])
        )
        use = np.isfinite(a).sum(axis=1, keepdims=True) > 200
        D.__dict__[key] = np.where(use, a, b)
    return D.__dict__[key]


def crowded(
    D, q: float = 0.9, level: float | None = None, top: int = 2000, w: int = 20
) -> np.ndarray:
    """(D, N) the top ``1 - q`` by :func:`crowding`; with ``level``, short interest above it instead
    where it is published."""
    with np.errstate(invalid=NOISE):
        x = crowding(D, top, w) >= q
        if level is not None:
            s = np.where(D.top(top), short_interest(D), np.nan)
            x = np.where(np.isfinite(s).sum(axis=1, keepdims=True) > 200, s > level, x)
    return x
