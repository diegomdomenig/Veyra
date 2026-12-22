"""F143: a rating change that follows the recent move is a confession and bounces; one against it
takes conviction and drifts."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E


def action(D, stand=True, least=0.08, back=5, top=1000, many=False):
    """Rating changes known before the open by the residual return of the last ``back`` sessions.
    ``stand``: an upgrade after a fall or a downgrade after a rise beyond ``least``, followed from the
    opening auction. Else piling on, faded at 09:45 where the price went one more normal move
    the item's way (``many``: two or more brokers that morning)."""
    e = D.events("rating").filter((pl.col("t") <= -5) & (pl.col("side") != 0))
    e = e.with_columns(n=pl.len().over("d", "j", "side"))
    d, j, s, n = E.cols(E.once(e), "d", "j", "side", "n")
    h = D.history(d, j, back)
    r = np.where(np.isfinite(h).sum(axis=1) >= back - 1, np.nansum(h, axis=1), np.nan)
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top) & ((r * s <= -least) if stand else (r * s >= least))
        if not stand:
            k &= E.move(D, d, j, -1, 15)[1] * s >= 1
            if many:
                k &= n >= 2
    return D.frame(d[k], j[k], -5 if stand else 15, s[k] if stand else -s[k], before=r[k])


main, pile = sector(action), sector(partial(action, stand=False))


def moo(n):
    return Spec(entry="moo", exit="close", days=n)


VARIANTS = [
    Variant("EV124", "main: against the last 5 sessions, 3 sessions", main, moo(3)),
    Variant("EV124", "against, open to close", main, moo(0)),
    Variant("EV124", "against by 5%", sector(partial(action, least=0.05)), moo(3)),
    Variant("EV124", "against by 15%", sector(partial(action, least=0.15)), moo(3)),
    Variant("EV124", "against yesterday's move, 3 sessions", sector(partial(action, back=1, least=0.03)), moo(3)),
    Variant("EV124", "piling on, faded to the close", pile, Spec()),
    Variant("EV124", "piling on, faded 3 sessions", pile, Spec(exit="close", days=3)),
    Variant("EV124", "piling on by 5%, faded to the close", sector(partial(action, stand=False, least=0.05)), Spec()),
    Variant("EV124", "several brokers piling on", sector(partial(action, stand=False, least=0.05, many=True)), Spec()),
]  # fmt: skip
