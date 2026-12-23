"""Places in the trading calendar, returns since a date, ownership and index estimates: what the
calendar and index families (F158 to F185) share. The calendar is public years ahead."""

from datetime import datetime
from functools import lru_cache
from zoneinfo import ZoneInfo

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.dx.fl_events import sp500_members_pit
from veyra.research.intraday import calendar as CAL
from veyra.research.intraday import r3
from veyra.research.intraday import r3_data as RD

from . import extremes

SEC = config.DATA_DIR / "clean" / "sec"
UNPLANNED = ("2012-10-26", "2018-12-04")  # sessions before a closure nobody had scheduled


@lru_cache(maxsize=1)
def sessions() -> np.ndarray:
    return r3.calendar()["date"].to_numpy().astype("datetime64[D]")


def where(D) -> np.ndarray:
    """(D,) number of each session in :func:`sessions`."""
    return np.searchsorted(sessions(), D.dates)


@lru_cache(maxsize=8)
def _places(freq: str) -> tuple[np.ndarray, np.ndarray]:
    s = r3.calendar()["date"].dt
    key = {"week": s.iso_year().cast(pl.Int64) * 100 + s.week().cast(pl.Int64),
           "month": s.year().cast(pl.Int64) * 100 + s.month().cast(pl.Int64),
           "quarter": s.year().cast(pl.Int64) * 100 + s.quarter().cast(pl.Int64),
           "year": s.year().cast(pl.Int64)}[freq].to_numpy()  # fmt: skip
    i = np.arange(key.size)
    return i - np.searchsorted(key, key), np.searchsorted(key, key, side="right") - 1 - i


def into(D, freq="month") -> np.ndarray:
    """(D,) sessions since the first one of the week, month, quarter or year (0: the first)."""
    return _places(freq)[0][where(D)]


def left(D, freq="month") -> np.ndarray:
    """(D,) sessions left in the period (0: its last)."""
    return _places(freq)[1][where(D)]


@lru_cache(maxsize=8)
def flagged(flag: str) -> np.ndarray:
    """Numbers of the sessions with a flag of ``calendar.calendar``."""
    return np.flatnonzero(CAL.calendar(sessions())[flag].to_numpy())


def until(D, flag: str) -> np.ndarray:
    """(D,) sessions until the next one with this flag (0: today)."""
    f, i = flagged(flag), where(D)
    return np.append(f, 10**6)[np.searchsorted(f, i)] - i


def month(D) -> np.ndarray:
    return D.dates.astype("datetime64[M]").astype(int) % 12 + 1


def cut(D) -> np.ndarray:
    """(D,) 15:40, or 12:40 on early closes: the last decision for every closing auction."""
    return np.where(D.early, 190, 370)


def place(D, x, t=None, **cols):
    """Trades from a signed (D, N) array, at minute ``t`` (one, or one per session; default: for
    the closing auction)."""
    x = np.nan_to_num(np.asarray(x, np.float64))
    d, j = np.nonzero(x)
    t = np.broadcast_to(cut(D) if t is None else t, (D.D,))
    return D.frame(d, j, t[d], np.sign(x[d, j]), **{k: v[d, j] for k, v in cols.items()})


def daily(D, d: int, w: int, what="ret") -> np.ndarray:
    """(<= w, N) daily values of the ``w`` sessions before session ``d``."""
    H = RD._history(D.year)
    s = int(np.searchsorted(H["dates"], D.dates[d]))
    return H[what][max(s - w, 0) : s]


def grown(D, d: int, base: int, least=0.8) -> np.ndarray:
    """(N,) total return from the close of session number ``base`` to the close before ``d``."""
    w = int(where(D)[d]) - base - 1
    if w <= 0:
        return np.zeros(D.N)
    x = daily(D, d, w)
    ok = np.isfinite(x)
    r = np.expm1(np.log1p(np.where(ok, x, 0).astype(np.float64)).sum(axis=0))
    return np.where(ok.sum(axis=0) >= max(least * w, 1), r, np.nan)


def period(D, d: int, freq: str) -> np.ndarray:
    """(N,) return of the week, month, quarter or year so far, to the close before ``d``."""
    return grown(D, d, int(where(D)[d] - into(D, freq)[d]) - 1)


def less_sector(D, d: int, r) -> np.ndarray:
    """``r`` (N,) less the return of the name's sector ETF (SPY where none)."""
    s = D.sector[d]
    return r - r[np.where(s >= 0, s, D.etf["SPY"])]


def sp500(D) -> np.ndarray:
    """(D, N) the point-in-time estimate of S&P 500 membership."""
    if "_sp500" not in D.__dict__:
        D.__dict__["_sp500"] = sp500_members_pit(D.dates, [str(s) for s in D.ids], D.pre["mcap"])
    return D.__dict__["_sp500"]


def caprank(D, ok=None) -> np.ndarray:
    """(D, N) rank by market value among the members (``ok``), 0 the largest."""
    if ok is None and "_caprank" in D.__dict__:
        return D.__dict__["_caprank"]
    use = (D.top(2000) if ok is None else ok) & np.isfinite(D.pre["mcap"])
    x = np.where(use, D.pre["mcap"], -1.0)
    r = np.argsort(np.argsort(-x, axis=1, kind="stable"), axis=1)
    r = np.where(x > 0, r, 10**6)
    if ok is None:
        D.__dict__["_caprank"] = r
    return r


def ids(D) -> dict[str, int]:
    return {str(s): i for i, s in enumerate(D.ids)}


def rel(D, d, j, w: int) -> np.ndarray:
    """Return of rows (d, j) over the ``w`` sessions before ``d``, less the sector ETF's."""
    s = D.sector[d, j]
    s = np.where(s >= 0, s, D.etf["SPY"])
    a, b = (np.nansum(D.history(d, c, w, "ret"), axis=1) for c in (j, s))
    return a - b


@lru_cache(maxsize=1)
def _holdings() -> pl.DataFrame:
    """Per quarter end and security, dollars held by 13F filers: all, the three big index managers,
    and the five largest others. Filings public within 60 days only."""
    big = pl.col("filer_name").str.contains("(?i)^(vanguard|blackrock|state street)")
    x = (
        pl.scan_parquet(SEC / "holdings_13f.parquet")
        .filter(pl.col("period").is_between(pl.date(2011, 9, 30), pl.date(config.RESEARCH_END.year, 9, 30)),
                pl.col("known") <= pl.col("period").dt.offset_by("60d"),
                pl.col("put_call").is_null(), pl.col("sh_prn") == "SH", ~pl.col("suspect"),
                pl.col("security_id").is_not_null(), pl.col("amendment_type").is_null())
        .group_by("period", "security_id", "filer_cik")
        .agg(pl.col("value").sum(), big.first().alias("big"))
        .group_by("period", "security_id")
        .agg(inst=pl.col("value").sum(), index=pl.col("value").filter(pl.col("big")).sum(),
             top5=pl.col("value").filter(~pl.col("big")).top_k(5).sum())
        .collect(engine="streaming")
    )  # fmt: skip
    return x.sort("period")


def held(D, d: int, what="inst") -> np.ndarray:
    """(N,) share of the company held by ``what`` at the last quarter end 61 or more days ago."""
    h = _holdings()
    p = h.filter(pl.col("period") < (D.dates[d] - 60).astype(object))["period"].max()
    out, pos = np.zeros(D.N), ids(D)
    x = h.filter((pl.col("period") == p) & pl.col("security_id").is_in(list(pos)))
    out[[pos[s] for s in x["security_id"]]] = x[what].to_numpy()
    base = int(np.searchsorted(sessions(), np.datetime64(p), side="right")) - 1
    with np.errstate(invalid="ignore", divide="ignore"):  # over the market value of that day
        return out / (D.pre["mcap"][d] / (1 + np.nan_to_num(grown(D, d, base))))


def pct(x) -> np.ndarray:
    """(N,) share of the finite values below, NaN kept."""
    y = np.where(np.isfinite(x), x, np.inf)
    r = np.argsort(np.argsort(y, kind="stable")).astype(float)
    return np.where(np.isfinite(x), r / max(np.isfinite(x).sum(), 1), np.nan)


def ends(x, q=0.1, least=20) -> np.ndarray:
    """(N,) +1 for the top ``q`` of the finite values, -1 for the bottom ``q``."""
    return extremes(np.asarray(x)[None], q, least)[0].astype(np.float64)


def by_day(D, days, fn) -> np.ndarray:
    """(D, N) ``fn(d)`` on the sessions ``days`` (a mask), 0 elsewhere."""
    out = np.zeros((D.D, D.N))
    for d in np.flatnonzero(days):
        out[d] = np.nan_to_num(fn(int(d)))
    return out


def clock_gap(D) -> np.ndarray:
    """(D,) True in the weeks when London and New York are four hours apart, not five."""

    def gap(d):
        t = datetime(d.year, d.month, d.day, 12, tzinfo=ZoneInfo("America/New_York"))
        uk = t.astimezone(ZoneInfo("Europe/London"))
        return (uk.utcoffset() - t.utcoffset()).total_seconds() / 3600

    return np.array([gap(d) for d in D.dates.astype(object)]) == 4
