"""F216b (round 4, CF11): buyers of a new convertible bond short the stock while it is priced, on the day after
the launch. Launches: a title that names convertible notes and an offer (keywords), or an evening 8-K
whose text proposes one; both public before the open."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _r4dated as R4
from . import _supply4 as S

BOND = r"(?i)convertible (senior |subordinated |senior subordinated |unsecured )*(notes|debt|debentures|bonds)"
PLAN = r"(?i)propos|offer|plans? |intend|announce|launch|to sell|private placement"
DONE = r"(?i)clos(es|ed|ing) of|complet|redemption|redeem|conversion|repurchase of|exchange"
STRAIGHT = r"(?i)(senior|unsecured|secured)[ a-z]* notes"


@lru_cache(maxsize=1)
def _titles() -> tuple[frozenset, frozenset, frozenset]:
    """Article ids: convertible launches, their pricings, offers of straight notes."""
    n = (pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
         .filter(pl.col("published").dt.year().is_between(2011, 2021),
                 pl.col("title").str.contains("(?i)notes|debentures|convertible"))
         .select(pl.col("id").cast(pl.String), "title").collect())  # fmt: skip
    c, t = pl.col("title").str.contains(BOND), pl.col("title")
    price = t.str.contains(r"(?i)pric(es|ed|ing)")
    a = n.filter(c & t.str.contains(PLAN) & ~t.str.contains(DONE) & ~price)
    b = n.filter(c & price & ~t.str.contains(DONE))
    s = n.filter(~t.str.contains("(?i)convertible") & t.str.contains(STRAIGHT) & t.str.contains(PLAN) & ~t.str.contains(DONE) & ~price)
    return tuple(frozenset(x["id"].to_list()) for x in (a, b, s))


def _first(D, x, w=5):
    """Only the first of ``w`` sessions."""
    return x & ~E.lately(x, w)


def launched(D, what=0, filings=True, side=-1, t=-5, top=2000, fell=None):
    """Names with a launch (``what`` 0), a pricing (1) or an offer of straight notes (2) public before the open.
    ``fell``: only if the last pre-market price is down more than this against the sector."""
    e = D.events("story").filter(pl.col("ref").is_in(list(_titles()[what])), pl.col("t") <= -5)
    x = E.mask(D, e)
    if filings and what < 2:
        f = S.texts("conv_plan", "conv_priced") if what == 0 else S.texts("conv_priced")
        f = f.filter(pl.col("t") <= -5)
        x |= R4.mark(D, f["security_id"], f["s"].to_numpy())
    x = _first(D, x) & D.top(top)
    if fell is not None:
        with np.errstate(invalid="ignore"):
            x &= E.gap_seen(D)[0] < -fell
    d, j = np.nonzero(x)
    return D.frame(d, j, t if t is not None else 370, np.full(d.size, side))


P = sector
OC, C3 = Spec(entry="moo"), Spec(entry="moc", exit="close", days=3)
VARIANTS = [
    Variant("CF11", "main: launch public before the open, short open to close", P(launched), OC),
    Variant("CF11", "launch in a title only", P(partial(launched, filings=False)), OC),
    Variant("CF11", "launch, down over 3% before the open", P(partial(launched, fell=0.03)), OC),
    Variant("CF11", "from the launch day's close, long 3 sessions", P(partial(launched, side=1, t=None)), C3),
    Variant("CF11", "pricing public before the open, short open to close", P(partial(launched, what=1)), OC),
    Variant("CF11", "from the pricing day's close, long 3 sessions", P(partial(launched, what=1, side=1, t=None)), C3),
    Variant("CF11", "straight notes, short open to close (control)", P(partial(launched, what=2)), OC),
    Variant("CF11", "straight notes, long 3 sessions (control)", P(partial(launched, what=2, side=1, t=None)), C3),
]  # fmt: skip
