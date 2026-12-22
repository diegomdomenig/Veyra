"""F214 (NE19, NE20, NE21, NE61, NE62): filings that few people read. The rarity of a filing is a count (``r4_rare``):
how seldom this company filed this form or item in five years, drawn towards its industry. The hour,
the crowd and the silence were seen to matter in round 3 (F130, F133, F129) on 2012-2021; the rarity was not."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _more as M
from . import _r4f as R
from ._more import A

BAD = r"^(8-K (1\.03|2\.04|2\.05|2\.06|3\.01|4\.01|4\.02)|NT .*)$"  # bad by their meaning
BAD8 = ("1.03", "2.04", "2.05", "2.06", "3.01", "4.01", "4.02")
rare = ~pl.col("flag") & (pl.col("x") >= 0.98)
some = ~pl.col("flag") & pl.col("x").is_between(0.80, 0.98)
dull = ~pl.col("flag") & (pl.col("x") <= 0.5)


def unread(D, x):
    """No story from half an hour before the filing to the decision."""
    d, j, t, at = E.cols(x, "d", "j", "t", "at")
    return D.news_count(d, j, t - 30, at, kinds=("story",)) == 0


def read(D, x):
    return ~unread(D, x)


def F(q, **kw):
    """NE19: ``~filing`` of the session, half an hour later, over one normal move, no story: with it."""
    return A("~filing", q=q, **{"go": "move", "when": "day", "wait": 30, "z": 1.0, "extra": unread, **kw})


def late(D, lo=20, hi=22, items=False, z=0.5, long=False, top=2000, low=0):
    """NE20: 8-Ks without results, late notices and new 13Ds accepted between ``lo`` and ``hi`` o'clock the evening
    before: in the opening auction with the pre-market move, or (``items``) by the plain sign of bad items.
    ``long``: only after two or more days without a session."""
    e = D.events("~8k", "+nt", "13D").filter((pl.col("kind") != "~8k") | ~pl.col("flag")).filter(R.slot(lo, hi))
    if items:
        e = e.filter((pl.col("kind") == "+nt") | (pl.col("kind") == "~8k") & M.items(*BAD8))
    e = E.once(e.filter(pl.col("t") <= -5))
    d, j = E.cols(e, "d", "j")
    s = E.gap_seen(D)[1][d, j]
    k = E.member(D, d, j, top, low)
    if long:
        k &= np.r_[False, np.diff(D.dates.astype("datetime64[D]")).astype(int) > 1][d]
    side = np.full(d.size, -1.0) if items else np.nan_to_num(np.sign(s))
    if not items:
        with np.errstate(invalid="ignore"):
            k &= np.abs(s) >= z
    return D.frame(d[k], j[k], -5, side[k], z=s[k])


def crowd(a, b, slot=(16, 17.5)):
    return ~pl.col("flag") & pl.col("x").is_between(a, b) & R.slot(*slot)


def Q(a, b, **kw):
    """NE21: silent 8-Ks accepted 16:00-17:30, by the crowd at that minute, with the pre-market move."""
    return A("~8k", q=crowd(a, b), **{"go": "move", "when": "night", "z": 0.5, "silent": True, **kw})


def evening(D, z=1.5, quiet=True, day=False, unusual=False):
    """NE61: an 8-K of the session that nobody has written about by 15:40, the residual move since it (``day``: since
    the close before) over ``z``: with it in the closing auction."""
    q = (pl.col("x") >= 0.5) & ~pl.col("flag") if unusual else ~pl.col("flag")
    e = E.once(E.session(D.events("~filing" if unusual else "~8k").filter(q), 5, lo=5, hi=340))
    d, j, t0 = E.cols(e, "d", "j", "t0")
    k = ~D.early[d] & E.member(D, d, j)
    d, j, t0 = d[k], j[k], t0[k]
    if not d.size:
        return D.frame([], [], 0, [])
    _, s, _ = E.move(D, d, j, -1 if day else t0, 370)
    n = D.news_count(d, j, None, 370, kinds=("story",))
    with np.errstate(invalid="ignore"):
        k = (np.abs(s) >= z) & ((n == 0) == quiet)
    return D.frame(d[k], j[k], 370, np.sign(s[k]), z=s[k])


def moved(D, x):
    """The first reaction was large, either way."""
    with np.errstate(invalid="ignore"):
        return np.abs(x["z"].to_numpy()) >= 2


def still(D, x):
    """No reaction of a normal night before the open; no pre-market trade is none."""
    with np.errstate(invalid="ignore"):
        return ~(np.abs(x["z"].to_numpy()) >= 1)


def closing(D, calm=1.0, least=None):
    """NE62: results found only in the 10-Q or 10-K, filed in the session before 15:15: surprise of both kinds, no
    story, first reaction small: in the closing auction."""
    x = A("+norelease", when="day", wait=15, last=340, calm=calm, silent=True,
          extra=moved if least else None)(D)  # fmt: skip
    return x.with_columns(t=pl.lit(370, x.schema["t"])) if x.height else x


NEXT, MOO, MN = M.NEXT, M.MOO, Spec(entry="moo", exit="close", days=1)
MOC, MOO3 = Spec(entry="moc", exit="close", days=1), Spec(entry="moo", exit="close", days=3)
MOC3 = Spec(entry="moc", exit="close", days=3)
N19 = "the time of the fiscal year is not in the score"
VARIANTS = [
    Variant("NE19", "main: rarest 2% in the session, no story, next close", F(rare), NEXT, N19),
    Variant("NE19", "ordinary half (control), next close", F(dull), NEXT, N19),
    Variant("NE19", "80th to 98th percentile, next close", F(some), NEXT, N19),
    Variant("NE19", "rarest 2%, same close", F(rare), Spec(), N19),
    Variant("NE19", "rarest 2%, with a story, next close", F(rare, extra=read), NEXT, N19),
    Variant("NE19", "rarest 2%, overnight, open to close", F(rare, when="night", extra=None, silent=True), MOO, N19),
    Variant("NE19", "ordinary half, overnight (control), open to close", F(dull, when="night", extra=None, silent=True), MOO, N19),
    Variant("NE19", "rare and bad by type, short whatever the move, next close",
            F(rare & pl.col("tag").str.contains(BAD), when="any", go=-1, z=None, extra=None), NEXT, N19),
    Variant("NE20", "main: accepted 20:00-22:00, with the pre-market move, open to close", sector(late), MOO),
    Variant("NE20", "accepted 16:00-17:00 (control), open to close", sector(partial(late, lo=16, hi=17)), MOO),
    Variant("NE20", "accepted 17:30-20:00, open to close", sector(partial(late, lo=17.5, hi=20)), MOO),
    Variant("NE20", "20:00-22:00, next close", sector(late), MN),
    Variant("NE20", "20:00-22:00 before a weekend or holiday, open to close", sector(partial(late, long=True)), MOO),
    Variant("NE20", "bad items and late notices after 17:30, short, open to close", sector(partial(late, lo=17.5, items=True)), MOO),
    Variant("NE21", "main: silent, crowded fifth, next close", Q(0.8, 1.01), MN),
    Variant("NE21", "silent, quiet fifth (control), next close", Q(-0.01, 0.2), MN),
    Variant("NE21", "silent, crowded, open to close", Q(0.8, 1.01), MOO),
    Variant("NE21", "silent, quiet fifth (control), open to close", Q(-0.01, 0.2), MOO),
    Variant("NE21", "silent, crowded, ranks 1001-2000, next close", Q(0.8, 1.01, lo=1000), MN),
    Variant("NE61", "main: unread 8-K, over 1.5 units, close to close", sector(evening), MOC),
    Variant("NE61", "with a story (control), close to close", sector(partial(evening, quiet=False)), MOC),
    Variant("NE61", "unread, 3 sessions", sector(evening), MOC3),
    Variant("NE61", "unread, whole day's move, close to close", sector(partial(evening, day=True)), MOC),
    Variant("NE61", "unread and rarer than most, close to close", sector(partial(evening, unusual=True)), MOC),
    Variant("NE62", "main: overnight, small reaction, from the open, 3 sessions", A("+norelease", when="night", extra=still, silent=True), MOO3),
    Variant("NE62", "in the session, small reaction, from the close, 3 sessions", sector(closing), MOC3),
    Variant("NE62", "overnight, large reaction (control), 3 sessions", A("+norelease", when="night", silent=True, extra=moved), MOO3),
    Variant("NE62", "overnight, small reaction, 10 sessions", A("+norelease", when="night", extra=still, silent=True), Spec(entry="moo", exit="close", days=10)),
    Variant("NE62", "overnight, small reaction, ranks 1001-2000, 3 sessions", A("+norelease", when="night", extra=still, silent=True, lo=1000), MOO3),
]  # fmt: skip

