"""F205 (round 4; PF8, PF9, FT28): retail attention that pushed the pre-market or the evening, or that shows
first in Wikipedia views."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_data as RD

from . import MAD, Spec, Variant, at, extremes, partial, ratio, sector, sides
from . import _events as E
from . import _levels as L
from . import _r4flow as X
from . import _r4night as N


def early_retail(D, sign=1, balanced=False, news=None, t=5, q=0.02):
    """At 09:35: net retail buys before the open over the normal number of pre-market trades (20 sessions) in the
    session's top 2% and the price up over one unit: sold. ``sign`` -1: net selling into a gap
    down, bought. ``balanced``: as much volume before the open, but retail bought what it sold (control)."""
    rb, rs, v = (np.asarray(D.flow[f"pm_{k}"][:, 0], np.float64) for k in ("rbn", "rsn", "n"))
    m = RD._roll(np.concatenate([X.front(D, "pm_n", 20), v]), 20, 10)[20:]
    ok = D.top(1000) & (D.pre["pc"] > 10) & ~D.early[:, None]
    g = ratio(D.resid(D.ret(None, 5), "SPY"), D.pre["sig_on"])
    x = np.where(ok & (m > 0), ratio(sign * (rb - rs), m), np.nan)
    vol = np.where(ok & (m > 0), ratio(v, m), np.nan)
    with np.errstate(invalid="ignore"):
        if balanced:
            f = (extremes(vol, 0.05) > 0) & (np.abs(rb - rs) < 0.1 * (rb + rs))
        else:
            f = (extremes(x, q) > 0) & (x > 0)
        f &= sign * g > MAD
    if news is not None:
        f &= N.news(D, 5) == news
    return sides(D, np.where(f, -sign, 0), t)


def evening(D, part="high", news=None, side=-1, limit=True, z=1.5):
    """At 09:25: the last session's evening moved the price over ``z`` units from the official close, on a
    retail share of trades (50 or more) in the top (bottom) fifth of the evening, net with the move: against it (``side`` -1),
    in the opening auction, at the evening's last price or better (``limit``)."""
    c = np.asarray(D.m.ext_close[:, :, MP.NPRE :], np.float64)
    last = np.full(c.shape[:2], np.nan)
    for k in range(c.shape[2]):
        last = np.where(np.isfinite(c[:, :, k]), c[:, :, k], last)
    r = ratio(last, D.after["close"]) - 1
    rb, rs, v = (np.asarray(D.after[f"ev_{k}"], np.float64) for k in ("rbn", "rsn", "n"))
    one = np.full((1, D.N), np.nan)
    r, rb, rs, v = (np.concatenate([one, y[:-1]]) for y in (r, rb, rs, v))
    s = ratio(r, D.pre["sig_on"])
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (v >= 50) & np.isfinite(r)
        share = np.where(ok, ratio(rb + rs, v), np.nan)
        e = extremes(share, 0.2)
        f = ok & (np.abs(s) > z * MAD)
        if part == "high":
            f &= (e > 0) & ((rb - rs) * s > 0)
        elif part == "low":
            f &= e < 0
        else:
            f &= e == 0
    if news is not None:
        f &= N.news(D, -5) == news
    cols = {"limit": (1 + r) * D.pre["pc"]} if limit else {}
    return sides(D, np.where(f, side * np.sign(s), 0), -5, **cols)


@lru_cache(maxsize=1)
def _views():
    """Views over the median of the 28 days before, by security and the session from which it is used (two
    days' lag). Pages change source in 2015-16; those 28 days are left out."""
    x = pl.scan_parquet(config.DATA_DIR / "clean" / "alt" / "wikipedia" / "pageviews.parquet")
    x = x.filter(pl.col("known_lag2") <= pl.date(2021, 12, 31))
    x = x.select("security_id", "date", "page_id", "source", "known_lag2", "views_desktop").collect()
    x = x.sort("security_id", "date")
    g = ["security_id", "page_id", "source"]
    m = pl.col("views_desktop").cast(pl.Float64).rolling_median(28, min_samples=20).shift(1).over(g)
    x = x.with_columns(value=pl.col("views_desktop") / m).filter(pl.col("value").is_finite())
    # the last full day of those that become usable on one session
    return x.group_by("security_id", "known_lag2").agg(pl.col("value").sort_by("date").last())


def looked(D):
    """(D, N) that ratio as known before each session, NaN without a page."""
    if "_looked" not in D.__dict__:
        x = _views().filter(pl.col("known_lag2").dt.year() == D.year)
        x = x.join(pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id")
        d = np.searchsorted(D.dates, x["known_lag2"].to_numpy().astype(D.dates.dtype))
        k = d < D.D
        k[k] &= D.dates[d[k]] == x["known_lag2"].to_numpy().astype(D.dates.dtype)[k]
        out = np.full((D.D, D.N), np.nan)
        out[d[k], x["j"].to_numpy()[k]] = x["value"].to_numpy()[k]
        D.__dict__["_looked"] = out
    return D.__dict__["_looked"]


def readers(D, lo=3.0, hi=np.inf, sign=1, quiet_before=False):
    """At 09:25: Wikipedia views ``lo`` to ``hi`` times normal, no news, and the pre-market price up over half a
    normal night: sold in the opening auction. ``sign`` -1: down, bought."""
    v, z = looked(D), E.gap_seen(D, "SPY")[1]
    with np.errstate(invalid="ignore"):
        f = D.top(1000) & (v > lo) & (v <= hi) & (sign * z > 0.5) & ~N.news(D, -5)
        if quiet_before:
            f &= np.abs(L.yesterday(D).z) < 1
    return sides(D, np.where(f, -sign, 0), -5)


LOO, OC = Spec(entry="loo"), Spec(entry="moo")
OUT = Spec(entry="loo", exit="minute", at=60)
S = sector
VARIANTS = [
    Variant("PF8", "main: retail bought before the open, 09:35 to the close", S(early_retail), Spec()),
    Variant("PF8", "as much volume, retail balanced (control)", S(partial(early_retail, balanced=True)), Spec()),
    Variant("PF8", "out at 10:30", S(early_retail), at(60)),
    Variant("PF8", "no news", S(partial(early_retail, news=False)), Spec()),
    Variant("PF8", "retail sold a gap down, bought", S(partial(early_retail, sign=-1)), Spec()),
    Variant("PF9", "main: evening move on retail prints, faded at the open to 10:30", S(evening), OUT),
    Variant("PF9", "bottom fifth of retail share, faded too (control)", S(partial(evening, part="low")), OUT),
    Variant("PF9", "middle of retail share, faded too (control)", S(partial(evening, part="mid")), OUT),
    Variant("PF9", "main, to the close", S(evening), LOO),
    Variant("PF9", "main, any opening price", S(partial(evening, limit=False)), Spec(entry="moo", exit="minute", at=60)),
    Variant("PF9", "main, no news", S(partial(evening, news=False)), OUT),
    Variant("FT28", "main: views over 3x, gap up, sold open to close", S(readers), OC),
    Variant("FT28", "views under 1.5x, same gap (control)", S(partial(readers, lo=0.0, hi=1.5)), OC),
    Variant("FT28", "no move the day before", S(partial(readers, quiet_before=True)), OC),
    Variant("FT28", "gap down, bought", S(partial(readers, sign=-1)), OC),
]  # fmt: skip
