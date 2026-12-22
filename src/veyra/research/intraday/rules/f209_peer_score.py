"""F209, the score: everything linked to a quiet name that moved overnight, added up once a morning (NE60, LK39,
LK48). No fitted model: the weights are the number of graphs that hold a link, or equal ranks."""

import numpy as np
import polars as pl

from . import Variant, at
from . import _events as E
from . import _night4 as N
from . import f209_peer_links as K
from ._links4 import MOO, moo

C, P, RES = pl.col, K.P, K.RES
SLOPE = 0.1  # daily volatilities of the linked name per daily volatility of the source and graph


def _put(D, d, j, s, **c):
    b = np.clip(np.nan_to_num(D.pre["beta_sec"][d, j], nan=1.0), 0, 3)
    return D.frame(d, j, -5, np.sign(s), beta=b, **c)


def _ends(D, d, j, s, n, floor):
    """The ``n`` highest and lowest of a session, beyond ``floor``."""
    x = pl.DataFrame({"d": d, "j": j, "s": s}).filter(C("s").abs() >= floor)
    x = x.with_columns(u=C("s").sign()).sort(
        "d", "u", C("s").abs(), "j", descending=[False, False, True, False]
    )
    x = x.group_by("d", "u", maintain_order=True).head(n).sort("d", "j")
    return E.cols(x, "d", "j", "s")


def score(
    D, n=30, floor=0.25, only=None, own=True, least=1, swap=None, blind=False, top=2000, lo=0
):
    """NE60: per quiet name the sum over its linked sources of the number of graphs x the source's
    pre-market move (daily volatilities, cut at 5) x ``SLOPE``, less the name's own (``own``); the ``n``
    highest (1.5% of the universe) bought, the lowest sold. ``only``: sources; ``blind``: unweighted."""
    x = N.pairs(D)
    if only is not None:
        x = x.filter(only)
    if swap:
        x = N.swapped(D, x, swap == "size")
    w = pl.lit(1.0) if blind else C("n")
    x = x.filter(C("ok")).group_by("d", "j").agg(
        s=(w * C("zd").clip(-5, 5)).sum() * SLOPE, own=C("own").first(), k=pl.len()).filter(C("k") >= least)  # fmt: skip
    x = x.sort("d", "j")
    d, j, s, v = E.cols(x, "d", "j", "s", "own")
    ok = E.member(D, d, j, top, lo)
    return _put(D, *_ends(D, d[ok], j[ok], (s - v if own else s)[ok], n, floor))


def several(D, least=2, agree=0.7, split=False, **kw):
    """LK39: the implied moves (beta x move) of the linked reporters since the last close, weighted by the number
    of graphs: at least ``least`` of them, that agree. ``split``: those that do not (control)."""
    x = N.pairs(D).filter(RES & C("ok"))
    g = N.total(x, C("n")).filter(
        (C("k") >= least) & ((C("agree") < 0.4) if split else (C("agree") >= agree))
    )
    return N.trade(D, g, **{"floor": 0.05 if split else 0.25, **kw})


def ranks(D, n=10, only=None, swap=None, floor=0.2, parts=("y", "n", "k", "left", "still", "size")):
    """LK48 without fitting: every quiet name with an implied move of ``floor`` daily volatilities or more, less than
    a third of it made. The equal-weight mean of its ranks this morning on: the implied move times the
    agreement of the sources (``y``), graphs (``n``), sources (``k``), what the name has not made yet (``left``),
    little pre-market volume (``still``) and small size (``size``). The 2 x ``n`` highest."""
    x = N.pairs(D)
    if only is not None:
        x = x.filter(only)
    if swap:
        x = N.swapped(D, x, swap == "size")
    g = N.total(x.filter(C("ok")), C("n"))
    d, j, y, a, k, v, m = E.cols(g, "d", "j", "y", "agree", "k", "own", "n")
    left = 1 - v * np.sign(y) / np.abs(y)
    ok = (np.abs(y) >= floor) & (left > 2 / 3) & E.member(D, d, j)
    vol, norm = (q[d, j] for q in K.volume(D))
    with np.errstate(invalid="ignore", divide="ignore"):
        still = -np.where(norm > 0, vol / norm, 1.0)
    cols = {
        "y": np.abs(y) * a,
        "n": m,
        "k": k,
        "left": np.minimum(left, 3),
        "still": still,
        "size": D.pre["rank"][d, j],
    }
    f = pl.DataFrame(
        {"d": d, "j": j, "u": np.sign(y), **{c: cols[c].astype(float) for c in parts}}
    ).filter(pl.Series(ok))
    f = f.with_columns(
        s=pl.mean_horizontal(*[C(c).rank().over("d") / pl.len().over("d") for c in parts]), c=pl.len().over("d"))  # fmt: skip
    f = (
        f.filter(C("c") >= 20)
        .sort("d", "s", "j", descending=[False, True, False])
        .group_by("d", maintain_order=True)
        .head(2 * n)
    )
    d, j, u = E.cols(f, "d", "j", "u")
    return _put(D, d, j, u)


VARIANTS = [
    Variant("NE60", "main: every link, open to close", P(score), MOO),
    Variant("NE60", "to 10:30", P(score), at(60, entry="moo")),
    Variant("NE60", "next close", P(score), moo(1)),
    Variant("NE60", "three sources or more", P(score, least=3), MOO),
    Variant("NE60", "without evening results", P(score, only=K.REST), MOO),
    Variant("NE60", "without any results", P(score, only=K.CALM), MOO),
    Variant("NE60", "own move not taken off", P(score, own=False), MOO),
    Variant("NE60", "text peers only (best single graph)", P(score, only=C("tnic3")), MOO),
    Variant("NE60", "coverage only", P(score, only=C("cover")), MOO),
    Variant("NE60", "ranks 1001-2000", P(score, lo=1000), MOO),
    Variant("NE60", "links drawn at random in the sector (control)", P(score, swap="random"), MOO),
    Variant("NE60", "next in size, not linked (control)", P(score, swap="size"), MOO),
    Variant("LK39", "main: two reporters that agree, open to close", P(several), MOO),
    Variant("LK39", "three or more", P(several, least=3), MOO),
    Variant("LK39", "one reporter", P(K.follow, q=RES), MOO),
    Variant("LK39", "two reporters, next close", P(several), moo(1)),
    Variant("LK39", "reporters that disagree (control)", P(several, split=True, share=None), MOO),
    Variant("LK48", "main: equal ranks, 20 a day, open to close", P(ranks), MOO),
    Variant("LK48", "without evening results", P(ranks, only=K.REST), MOO),
    Variant("LK48", "next close", P(ranks), moo(1)),
    Variant("LK48", "implied move and agreement only (best single part)", P(ranks, parts=("y",)), MOO),
    Variant("LK48", "names drawn at random in the sector (control)", P(ranks, swap="random"), MOO),
]  # fmt: skip
