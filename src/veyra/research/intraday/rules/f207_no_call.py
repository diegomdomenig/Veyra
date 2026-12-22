"""F207: results of firms that hold no call, and calls nobody planned."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calls as C
from . import _events as E
from . import _head as H
from . import _more as M


def silent(D, who="never", calm=1.0, top=2000, lo=500):
    """Results before 09:25 whose text speaks of no call. ``never``: nor did at least three of the last four; the
    side of EPS and sales against the headline's estimate (none against; without a headline the
    vendor's surprise), where the gap to expect is under ``calm`` normal nights or nothing traded.
    ``call``: with a call (control). ``dropped``: all of the last four had one: short, whatever the figures."""
    if who == "call":
        e = M.ev(D, "+call", q=(pl.col("t") <= -5) & (pl.col("t") > -1_100))
        e = e.join(C.reported(D).select("d", "j"), on=["d", "j"], how="semi")
    else:
        e = M.ev(D, "+nocall", q=pl.col("t") <= -5)
        n, y = pl.col("value"), pl.col("y")
        e = e.filter((y >= 3) & (n == 0) if who == "never" else (y == 4) & (n == 4))
    d, j = E.cols(E.once(e), "d", "j")
    if who == "dropped":
        s = -np.ones(d.size)
    else:
        q = H.signs(D, d, j, -5)[:, :2]
        s = H.agree(q, 1)[0].astype(float)
        v = np.zeros((D.D, D.N))
        r = E.releases(D)
        v[r["d"].to_numpy(), r["j"].to_numpy()] = r["side"].to_numpy()
        s = np.where(np.isfinite(q).any(axis=1), s, v[d, j])
    z = E.gap_seen(D)[1][d, j]
    with np.errstate(invalid="ignore"):
        k = (s != 0) & E.member(D, d, j, top, lo)
        if calm is not None:
            k &= ~(np.abs(z) >= calm)
    return D.frame(d[k], j[k], -5, s[k])


def surprise(D, call=True, z=1.0, items=None, deals=True):
    """8-Ks without results that invite to a call on the same session's clock: half an hour into it (09:25 for
    calls before the open) with the move since the filing, once over ``z``. ``call`` False: filings with the
    usual items of such calls and no call, an hour after the filing (control)."""
    tag = pl.col("tag")
    e = M.ev(D, "+ucall", q=~tag.str.contains("2.02", literal=True))
    if not deals:
        e = e.filter(~tag.str.contains("1.01", literal=True))
    if call:
        e = e.filter((pl.col("y") == 1) & pl.col("flag") & (pl.col("x") > pl.col("t")) & (pl.col("x") <= 330))
        e = e.with_columns(at=pl.when(pl.col("x") <= -35).then(-5).otherwise(((pl.col("x") + 34) // 5 * 5).clip(5)))
    else:
        e = e.filter((pl.col("y") == 0) & tag.str.contains(r"1\.01|2\.01|5\.02|7\.01|8\.01"))
        e = e.with_columns(at=pl.when(pl.col("t") <= -5).then(-5).otherwise((pl.col("t") + 64) // 5 * 5))
    e = e.filter(pl.col("at") <= 360).with_columns(pl.col("at").cast(pl.Int64)).sort("d", "at", "j")
    e = e.unique(["d", "j"], keep="first", maintain_order=True)
    r0 = E.mask(D, C.reported(D))
    d, j, t, at = E.cols(e, "d", "j", "t", "at")
    k = E.member(D, d, j) & ~r0[d, j]
    d, j, t, at = d[k], j[k], t[k], at[k]
    s, now = np.full(d.size, np.nan), at < 0
    g = E.gap_seen(D)[1]
    s[now] = g[d[now], j[now]]
    o = ~now
    t0 = np.where(t[o] < 1, -1, (t[o] - 1) // 5 * 5)
    s[o] = E.move(D, d[o], j[o], t0, at[o])[1]
    with np.errstate(invalid="ignore"):
        k = np.abs(s) >= z
    return D.frame(d[k], j[k], at[k], np.sign(s[k]), z=s[k])


def one(D, call, night):
    x = surprise(D, call)
    return x.filter((pl.col("t") < 0) == night)


THREE, NEXT = Spec(entry="moo", exit="close", days=2), Spec(exit="close", days=1)
N = "about 1,900 firms have their 8-K text on disk"
VARIANTS = [
    Variant("NE7", "main: never a call, small reaction, side of the figures, 3 sessions", sector(silent), THREE),
    Variant("NE7", "5 sessions", sector(silent), Spec(entry="moo", exit="close", days=4)),
    Variant("NE7", "whatever the reaction", sector(partial(silent, calm=None)), THREE),
    Variant("NE7", "dropped the call, short, 3 sessions", sector(partial(silent, who="dropped", calm=None)), THREE),
    Variant("NE7", "with a call (control)", sector(partial(silent, who="call")), THREE),
    Variant("NE8", "main: unplanned call in the session, 30 min in, next close", sector(partial(one, call=True, night=False)), NEXT, N),
    Variant("NE8", "unplanned call before the open, auction to next close", sector(partial(one, call=True, night=True)), Spec(entry="moo", exit="close", days=1), N),
    Variant("NE8", "in the session, no call (control)", sector(partial(one, call=False, night=False)), NEXT, N),
    Variant("NE8", "before the open, no call (control)", sector(partial(one, call=False, night=True)), Spec(entry="moo", exit="close", days=1), N),
]  # fmt: skip
