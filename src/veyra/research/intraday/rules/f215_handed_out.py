"""F215: shares that funds hand out to their partners, and large owners that keep selling, have sold out, or may
sell again. Shorts carry the borrow cost of the model; none waits for Rule 201 (they start in auctions)."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _holders as H
from . import _more as M


def first(D, e, when):
    """The first event of a name in the session's window, known before the open (``night``) or from 09:35 to 15:30."""
    q = pl.col("t") <= -5 if when == "night" else pl.col("t").is_between(5, 360)
    return E.once(e.filter(q))


def given(D, tag="dist", days=0.5, share=0.0, ten=False, when="night", run=None, top=2000, lo=0):
    """A distribution (``tag`` ``other``: another transfer without a price, control; empty: any) of more than ``days`` normal
    days' volume, and ``share`` of the shares outstanding: short. ``run``: only up by that much in 120
    sessions."""
    e = M.ev(D, "+inkind", q=(pl.col("tag") == tag if tag else pl.lit(True)) & (pl.col("flag") if ten else pl.lit(True)))
    d, j, x, t = E.cols(first(D, e, when), "d", "j", "x", "t")
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top, lo) & (x >= days * H.normal(D)[d, j])
        k &= x < 0.6 * H.outstanding(D)[d, j]  # above it the count is of another class or wrong
        if share:
            k &= x >= share * H.outstanding(D)[d, j]
        if run is not None:
            k &= M.runup(D, d, j, 120) >= run
    return D.frame(d[k], j[k], -5 if when == "night" else t[k] + 3, -np.ones(k.sum()))


def later(D, k=10, **kw):
    """The other way ``k`` sessions after a distribution."""
    x = given(D, **kw)
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype)) + k
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()], dtype=np.int64)
    ok = d < D.D
    d, j = d[ok], j[ok]
    ok = D.pre["member"][d, j]
    return D.frame(d[ok], j[ok], -5, np.ones(ok.sum()))


def block(D, second=True, over=False, usd=2e7):
    """An owner of 10% that is no officer reports sales over ``usd``, its second such report in two weeks, and
    keeps over 1% of the company: short. ``over``: it has under 1% left (control)."""
    e = M.ev(D, "+hsale", q=(pl.col("value") >= usd) & (pl.col("flag") if second else ~pl.col("flag")))
    d, j, y = E.cols(first(D, e, "night"), "d", "j", "y")
    with np.errstate(invalid="ignore"):
        left = y / H.outstanding(D)[d, j]
        k = E.member(D, d, j) & ((left < 0.01) if over else (left >= 0.01))
    return D.frame(d[k], j[k], -5, -np.ones(k.sum()))


def gone(D, how="either", down=None, had=0.0, left=0.0, go=1):
    """The seller is through: an owner of 10% reports ``left`` of the company or less after sales on at least two
    dates in 85 days (``form4``), or files under 5% after 10% (``stake``). ``had``: it held that share of
    the company within the year. ``down``: the stock lost that much in 60 sessions."""
    out = H.outstanding(D)
    e = M.ev(D, "+hsale", "+hexit").filter(pl.col("t") <= -5)
    d, j, x, y = E.cols(e, "d", "j", "x", "y")
    own = e["kind"].to_numpy() == "+hexit"
    many = e["tag"].cast(pl.Int32, strict=False).fill_null(0).to_numpy() >= 2
    with np.errstate(invalid="ignore"):
        a = ~own & many & (y <= left * out[d, j] + 1) & ((x + y) >= had * out[d, j])
        b = own & (x >= 100 * had)
    k = {"form4": a, "stake": b, "either": a | b}[how] & E.member(D, d, j)
    if down is not None:
        k &= M.runup(D, d, j, 60) <= -down
    u = np.unique(np.column_stack([d[k], j[k]]), axis=0)
    return D.frame(u[:, 0], u[:, 1], -5, np.full(len(u), go))


def more(D, least=0.5, part=None, go=1):
    """The seller is not through: after sales on two dates over half of what it held a year ago (``part``: over
    that share of the company) is still there."""
    out = H.outstanding(D)
    e = M.ev(D, "+hsale", q=pl.col("t") <= -5)
    d, j, x, y = E.cols(e, "d", "j", "x", "y")
    many = e["tag"].cast(pl.Int32, strict=False).fill_null(0).to_numpy() >= 2
    with np.errstate(invalid="ignore"):
        k = many & E.member(D, d, j)
        k &= (y >= part * out[d, j]) if part is not None else (y > least * (x + y))
    u = np.unique(np.column_stack([d[k], j[k]]), axis=0)
    return D.frame(u[:, 0], u[:, 1], -5, np.full(len(u), go))


def lock(D, left=True, above=False):
    """Three sessions before the 60th day after a secondary: short if the sellers still hold over 1% of the
    company (``left`` False: under, control); ``above``: only where the price is above the deal's."""
    d, j, p, y = E.cols(E.once(M.ev(D, "+lock")), "d", "j", "value", "y")
    with np.errstate(invalid="ignore"):
        q = y / H.outstanding(D)[d, j]
        k = E.member(D, d, j) & ((q >= 0.01) if left else (q < 0.01))
        if above:
            k &= D.pre["pc"][d, j] > p
    return D.frame(d[k], j[k], 370, -np.ones(k.sum()))


def moo(n):
    return Spec(entry="moo", exit="close", days=n - 1)


def P(fn, **kw):
    return sector(partial(fn, **kw))


main, cf6 = sector(given), P(given, share=0.005, ten=True, days=0.0)
L = "60 days assumed: the length of the lock-up is not on disk"
VARIANTS = [
    Variant("NE28", "main: distribution over half a day's volume, short 5 sessions", main, moo(5)),
    Variant("NE28", "to the next close", main, moo(2)),
    Variant("NE28", "over two days' volume", P(given, days=2.0), moo(5)),
    Variant("NE28", "after a rise of 30% in 120 sessions", P(given, run=0.3), moo(5)),
    Variant("NE28", "transfer without such words (control)", P(given, tag="other"), moo(5)),
    Variant("NE28", "any transfer without a price", P(given, tag=""), moo(5), "added after the first run: the control did better than the thesis"),
    Variant("CF6", "main: 10% owner, over 0.5% of the company, short 5 sessions", cf6, moo(5)),
    Variant("CF6", "filed in the session, from 3 minutes after, 5 sessions", P(given, share=0.005, ten=True, days=0.0, when="day"), Spec(exit="close", days=4)),
    Variant("CF6", "bought 10 sessions later, 5 sessions", P(later, share=0.005, ten=True, days=0.0), moo(5)),
    Variant("CF7", "main: second large sale in two weeks, short 5 sessions", sector(block), moo(5)),
    Variant("CF7", "first large sale only", P(block, second=False), moo(5)),
    Variant("CF7", "second sale, under 1% left (control)", P(block, over=True), moo(5)),
    Variant("CF8", "main: the seller is gone, long 5 sessions", sector(gone), moo(5)),
    Variant("CF8", "10 sessions", sector(gone), moo(10)),
    Variant("CF8", "stock down over 5% in 60 sessions", P(gone, down=0.05), moo(5)),
    Variant("CF8", "over half the stake left (control)", sector(more), moo(5)),
]  # fmt: skip
