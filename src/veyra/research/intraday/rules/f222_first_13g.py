"""F222 (FT16): a manager who rarely files crosses 5% of a company: its first Schedule 13G is a choice, an index
house's is not. 1-16 February, when every yearly filing arrives, is left out of the main variant."""

import polars as pl

from . import Spec, Variant
from . import _more as M
from . import _r4f as R  # noqa: F401 - adds the events

few, many = pl.col("value") <= 60, pl.col("value") > 200
off = pl.col("y") == 0


def G(q, when="day", **kw):
    return M.A("~13g", q=q, go=1, when=when, wait=2, last=360, **kw)


MOO3 = Spec(entry="moo", exit="close", days=3)
VARIANTS = [
    Variant("FT16", "main: rare filer, in the session, close", G(few & off), Spec()),
    Variant("FT16", "frequent filer (control), in the session, close", G(many & off), Spec()),
    Variant("FT16", "rare filer, evening, open to close", G(few & off, when="night"), M.MOO),
    Variant("FT16", "frequent filer (control), evening, open to close", G(many & off, when="night"), M.MOO),
    Variant("FT16", "rare filer, in the session, 3 sessions", G(few & off), M.to(3)),
    Variant("FT16", "rare filer, evening, 3 sessions", G(few & off, when="night"), MOO3),
    Variant("FT16", "hedge fund adviser, in the session, close", G(few & off & pl.col("flag")), Spec()),
    Variant("FT16", "rare filer, ranks 1001-2000, in the session, close", G(few & off, lo=1000), Spec()),
    Variant("FT16", "rare filer, 1-16 February, evening, open to close", G(few & ~off, when="night"), M.MOO),
]
