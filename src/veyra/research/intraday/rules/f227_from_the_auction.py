"""F227 (FT1), the cost lever: the same comparison with the pre-market gap at 09:25, traded from the opening auction. The first
run (``f227_expected_open``, 2012-2021) showed gaps over twice the expected one going on, not turning: the
``over`` variants here take that sign from it."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _events as E
from . import _more as M
from .f227_expected_open import expected


def seen(D, how="under", least=0.5, small=0.25, mixed=False, top=2000, lo=0):
    """At 09:25: ``under``: the gap to come has the expected sign, is at least ``small`` normal nights and under half of the
    expected one; ``met``: up to twice; ``over``: more: with it. ``none``: under ``small`` (or no trade yet)."""
    d, j, m = expected(D)
    if not d.size:
        return D.frame([], [], 0, [])
    if mixed:
        rng = np.random.default_rng(D.year)
        m = m[np.lexsort((rng.random(d.size), d))]
    g = E.gap_seen(D)[1][d, j]
    with np.errstate(invalid="ignore"):
        k = (np.abs(m) >= least) & E.member(D, d, j, top, lo)
        c, far = g / m, np.abs(g) >= small
        k &= {"under": far & (c > 0) & (c < 0.5), "over": far & (c > 2), "met": far & (c >= 0.5) & (c <= 2),
              "none": ~far, "wrong": far & (c < 0)}[how]  # fmt: skip
    return D.frame(d[k], j[k], -5, np.sign(m)[k])


def V(name, spec=M.MOO, **kw):
    return Variant("FT1", name, sector(partial(seen, **kw)), spec, "expected gaps from earlier years only; none in 2012")


VARIANTS = [
    V("auction: under half of the expected gap at 09:25, open to close"),
    V("auction: another event's expectation (control), under half, open to close", mixed=True),
    V("auction: no gap to speak of, open to close", how="none"),
    V("auction: about as expected, open to close", how="met"),
    V("auction: over twice the expected gap, with it, open to close", how="over"),
    V("auction: over twice, next close", Spec(entry="moo", exit="close", days=1), how="over"),
    V("auction: over twice, ranks 1001-2000, open to close", how="over", lo=1000),
    V("auction: under half, ranks 1001-2000, open to close", lo=1000),
]  # fmt: skip
