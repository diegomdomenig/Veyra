"""F37: small names that gap 10% on a press release, or rose 20% yesterday, give it back.

Takeovers are recognised by Benzinga's channel; shelves by S-3 and 424B filings of the last 90 days."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import Spec, Variant, at, partial, ratio, sides
from . import _events as E
from . import _levels as L


def _deal(D):
    """(D, N) a takeover story in this session's window before 09:25, or yesterday."""
    e = D.events("story").filter(pl.col("tag") == "m&a")
    a = E.mask(D, e.filter(pl.col("t") <= -5))
    b = E.mask(D, e)
    return a | np.vstack([np.zeros((1, D.N), bool), b[:-1]])


@lru_cache(maxsize=1)
def _shelves() -> pl.DataFrame:
    """Shelf registrations and takedowns per security, by the session that can use them."""
    d = config.DATA_DIR / "clean" / "sec"
    c = pl.read_parquet(d / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    day = pl.col("accepted").dt.date()
    f = (
        pl.scan_parquet(d / "filings.parquet")
        .filter(pl.col("form").is_in(["S-3", "S-3ASR", "424B1", "424B2", "424B3", "424B4", "424B5"])
                & pl.col("accepted").is_not_null()
                & (day >= pl.date(R.FIRST_YEAR - 1, 6, 1)) & (day <= config.SEALED_END))
        .select("cik", "accepted").collect().join(c, on="cik")
        .filter(day.is_between(pl.col("first") - pl.duration(days=400), pl.col("last")))
        .select("security_id", pl.col("accepted").alias("ts"))
    )  # fmt: skip
    return RD._on_session(f).select("security_id", "session", "t")


def shelf(D, days=90):
    """(D, N) a shelf or takedown filed in the ``days`` before, public by 09:25."""
    f = _shelves().filter(pl.col("session").dt.year().is_between(D.year - 1, D.year))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos.get(s, -1) for s in f["security_id"].to_list()], np.int64)
    s, t = f["session"].to_numpy().astype(D.dates.dtype), f["t"].to_numpy()
    out = np.zeros((D.D, D.N), bool)
    for d in range(D.D):
        k = (
            (j >= 0)
            & (s > D.dates[d] - days)
            & ((s < D.dates[d]) | ((s == D.dates[d]) & (t <= -5)))
        )
        out[d, j[k]] = True
    return out


def promo(D, gap=0.10, vol=0.05, t=-5, on_file=None, news=True, hi=30.0):
    """Ranks 501-2000 at $5-30 whose pre-market price is 10% above the close on 5% of a normal day's volume,
    with a story that is neither earnings nor a takeover: short. ``t`` 15: at 09:45 only if under
    the opening price. ``news`` False: without any story (control)."""
    g = ratio(E.premarket(D), D.pre["pc"]) - 1
    c, v = np.asarray(D.m.ext_close[:, :, :65]), np.asarray(D.m.ext_volume[:, :, :65])
    dv = np.nansum(np.where(np.isfinite(c), c * v, 0), axis=2)
    p = D.pre["pc"]
    with np.errstate(invalid="ignore"):
        ok = D.top(2000, 500) & (p >= 5) & (p <= hi) & (g > gap) & (dv > vol * D.pre["adv"])
    ok &= ~E.mask(D, D.events("release").filter(pl.col("t") <= -5)) & ~_deal(D)
    if on_file is not None:
        ok &= shelf(D) == on_file
    if t > 0:
        with np.errstate(invalid="ignore"):
            ok &= D.price(t) < D.opening("open", t)
    d, j = np.nonzero(ok)
    k = L.quiet(D, d, j, -5) != news
    return D.frame(d[k], j[k], t, -np.ones(k.sum()))


def day_two(D, up=0.20, side=1, stop=True):
    """A stock up 20% yesterday on 5 times the volume, no takeover: 09:45-11:30, the first 5-minute close
    below the VWAP after it traded above yesterday's close: short, stop at the day's high. ``side`` -1:
    the mirror after a 20% fall."""
    y, s = L.yesterday(D), side
    ok = D.top(2000) & (s * y.ret > up) & (y.rvol > 5) & ~_deal(D) & ~D.early[:, None]
    seen, out = np.zeros((D.D, D.N), bool), []
    for b in L.walk(D, 2, 23):
        ext = b.hi if s > 0 else b.lo
        with np.errstate(invalid="ignore"):
            x = ok & ~seen & (s * (b.c - b.vwap) < 0) & (s * (ext - D.pre["pc"]) > 0)
        d, j = np.nonzero(x)
        seen[d, j] = True
        c = {"stop": ext[d, j]} if stop else {}
        out.append(D.frame(d, j, b.t, np.full(d.size, -s), **c))
    return L.concat(D, out)


def gap_again(D):
    """The same stocks indicated another 5% up at 09:25: short in the opening auction."""
    y = L.yesterday(D)
    g = ratio(E.premarket(D), D.pre["pc"]) - 1
    ok = D.top(2000) & (y.ret > 0.2) & (y.rvol > 5) & ~_deal(D) & (g > 0.05)
    return sides(D, -1.0 * ok, -5)


O = Spec(entry="moo", hedge=None)  # noqa: E741
VARIANTS = [
    Variant("TS39", "main: gap 10% on news, open to close", promo, O),
    Variant("TS39", "09:45, below the open", partial(promo, t=15), Spec(hedge=None)),
    Variant("TS39", "cover at 11:00", promo, at(90, entry="moo", hedge=None)),
    Variant("TS39", "a shelf or offering on file", partial(promo, on_file=True), O),
    Variant("TS39", "none on file (control)", partial(promo, on_file=False), O),
    Variant("TS39", "stop 10% above", promo, Spec(entry="moo", hedge=None, stop_bps=1000)),
    Variant("TS39", "no news (control)", partial(promo, news=False), O),
    Variant("TS40", "main: below the VWAP on day two, to the close", day_two, Spec()),
    Variant(
        "TS40",
        "3 sessions",
        partial(day_two, stop=False),
        Spec(exit="close", days=3),
        "without the stop: it exists only for same-session trades",
    ),
    Variant("TS40", "gap up 5% more, open to close", gap_again, Spec(entry="moo")),
    Variant("TS40", "after 30%", partial(day_two, up=0.30), Spec()),
    Variant("TS40", "mirror after a 20% fall, bought", partial(day_two, side=-1), Spec()),
]
