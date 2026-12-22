"""F185: a scheduled event passes and the price hardly moves: those who had stayed out come back."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import bars as B
from veyra.research.intraday import r3_data as RD

from . import Spec, Variant, partial, ratio, sector
from . import _events as E
from ._macro import CPI, fomc, last_ext, release_day


@lru_cache(maxsize=1)
def _released() -> pl.DataFrame:
    e = pl.scan_parquet(RD.EVENTS).filter(
        (pl.col("kind") == "release") & (pl.col("session").dt.year() < 2024))  # fmt: skip
    return e.select("security_id", "session").unique().collect().sort("security_id", "session")


def usual(D) -> dict:
    """(d, j) of each release session -> the median absolute residual return of the name's last 8
    release sessions before it (at least 4)."""
    if "_usual" not in D.__dict__:
        H = RD._history(D.year)
        pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
        e = _released().filter(pl.col("session").dt.year() <= D.year).join(pos, on="security_id")
        q = e["session"].to_numpy().astype("datetime64[D]")
        s = np.searchsorted(H["dates"], q)
        ok = s < H["dates"].size
        ok[ok] = H["dates"][s[ok]] == q[ok]
        e, s = e.filter(pl.Series(ok)), s[ok]
        r = np.abs(H["resid"][s, e["j"].to_numpy()]).astype(np.float64)
        e = e.with_columns(r=pl.Series(r).fill_nan(None)).sort("j", "session").with_columns(
            m=pl.col("r").rolling_median(8, min_samples=4).shift(1).over("j"))  # fmt: skip
        out = np.full((D.D, D.N), np.nan)
        d = np.searchsorted(D.dates, e["session"].to_numpy().astype(D.dates.dtype))
        here = (d < D.D) & (e["session"].to_numpy().astype(D.dates.dtype) >= D.dates[0])
        out[d[here], e["j"].to_numpy()[here]] = (
            e["m"].cast(pl.Float64).fill_null(np.nan).to_numpy()[here]
        )
        D.__dict__["_usual"] = out
    return D.__dict__["_usual"]


def quiet(D, t=60, lo=0.0, hi=0.3, busy=1.5, wide=False, top=1000):
    """Results since the last close, a residual move to 10:30 of ``lo`` to ``hi`` times the usual one, on
    ``busy`` times normal volume: long. ``wide``: after 5 sessions with ranges over their norm."""
    d, j = E.cols(E.releases(D), "d", "j")
    r = np.abs(D.resid(D.ret(None, t)))[d, j]
    with np.errstate(invalid="ignore"):
        s = ratio(r, usual(D)[d, j])
        k = (s >= lo) & (s < hi) & (D.rvol(0, t)[d, j] >= busy) & E.member(D, d, j, top)
        if wide:
            a = D.trailing("ret", 5, "std", 4)[d, j]
            k &= a > D.pre["sigma"][d, j]
    return D.frame(d[k], j[k], t, np.ones(k.sum()))


@lru_cache(maxsize=2)
def _past_fomc(year: int) -> np.ndarray:
    """Absolute 14:00-14:30 returns of SPY and TLT on the statement days of a year, by session."""
    b = B.load_year(year, fields=("close",))
    c = np.asarray(b.close[:, :, [b.etf["SPY"], b.etf["TLT"]]], np.float64)

    class Y:
        dates, D = np.asarray(b.dates).astype("datetime64[D]"), len(b.dates)

    m = fomc(Y)
    i = np.flatnonzero((m > 0) & (m <= 330))
    return np.array([np.abs(c[d, (m[d] + 30) // 5 - 1] / c[d, m[d] // 5 - 1] - 1) for d in i])


def fed(D, share=0.3, big=False):
    """Half an hour after the FOMC statement, SPY long when it and TLT moved less than ``share`` of their
    median on the statement days of the year before (``big``: more than the median)."""
    m = fomc(D)
    old = _past_fomc(D.year - 1)
    med = np.nanmedian(old, axis=0)
    k = [D.etf["SPY"], D.etf["TLT"]]
    x, t = np.zeros((D.D, D.N)), np.full(D.D, 300)
    for d in np.flatnonzero((m > 0) & (m <= 330)):
        t[d] = m[d] + 30
        r = np.abs(D.ret(int(m[d]), int(m[d]) + 30)[d, k]) / med
        x[d, k[0]] = float((r > 1).any() if big else (r < share).all())
    d, j = np.nonzero(x)
    return D.frame(d, j, t[d], x[d, j])


def prints(D, share=0.3, big=False):
    """At the open of CPI days, SPY long when it and TLT moved from 08:25 to 09:00 less than ``share`` of the
    median size of that move on the last 12 such days (at least 6)."""
    on = np.flatnonzero(release_day(D, (CPI,)))
    a, b = last_ext(D, 40, 53), last_ext(D, 54, 60)
    k = [D.etf["SPY"], D.etf["TLT"]]
    r = np.abs(ratio(b, a) - 1)[:, k]
    x = np.zeros((D.D, D.N))
    old = _past_cpi(D.year - 1)
    hist = np.concatenate([old, r[on]])
    for i, d in enumerate(on):
        q = hist[: old.shape[0] + i][-12:]
        q = q[np.isfinite(q).all(axis=1)]
        if len(q) >= 6:
            s = r[d] / np.median(q, axis=0)
            x[d, k[0]] = float((s > 1).any() if big else (s < share).all())
    d, j = np.nonzero(x)
    return D.frame(d, j, -5, x[d, j])


@lru_cache(maxsize=2)
def _past_cpi(year: int) -> np.ndarray:
    """That move on the CPI days of a year (none before 2012, where the minute panel starts)."""
    from veyra.research.intraday import minute_panel as MP

    if year < 2012:
        return np.zeros((0, 2))

    class Y:
        m = MP.load_year(year, ("ext_close",))
        dates = m.dates

    a, b = last_ext(Y, 40, 53), last_ext(Y, 54, 60)
    k = [Y.m.etf["SPY"], Y.m.etf["TLT"]]
    return np.abs(ratio(b, a) - 1)[:, k][release_day(Y, (CPI,))]


P = sector
own = Spec(hedge=None)
VARIANTS = [
    Variant("EV158", "main: results, no move by 10:30, to the close", P(quiet), Spec()),
    Variant("EV158", "to the next close", P(quiet), Spec(exit="close", days=1)),
    Variant("EV158", "ranks 1001-2000 too, next close", P(partial(quiet, top=2000)), Spec(exit="close", days=1)),
    Variant("EV158", "after a volatile week, next close", P(partial(quiet, wide=True)), Spec(exit="close", days=1)),
    Variant("EV158", "large moves, long (control)", P(partial(quiet, lo=1.0, hi=99.0)), Spec()),
    Variant("EV158", "main: FOMC, no move by 14:30, SPY", fed, own),
    Variant("EV158", "FOMC, large move, SPY (control)", partial(fed, big=True), own),
    Variant("EV158", "CPI, no move by 09:00, SPY from the open", prints, Spec(entry="moo", hedge=None)),
    Variant("EV158", "CPI, large move, SPY (control)", partial(prints, big=True), Spec(entry="moo", hedge=None)),
]  # fmt: skip
