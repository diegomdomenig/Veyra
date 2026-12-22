"""F200 (round 4; PF25): a limit-on-close order fills only when the auction strays. Is it better on the side
from which the stock is already stretched (score at 15:40), or does the anchor not matter?"""

import numpy as np

from . import MAD, Spec, Variant, partial
from . import _r4night as N
from . import _r4score as S

T = N.T


def loc(D, k=1.5, side="against", top=600, z=1.0):
    """Cheap list, no news since the close before: a limit ``k`` units of the last 20 minutes' normal move
    from the 15:40 price. ``against``: sells above a stock stretched up by ``z`` and buys below one
    stretched down; ``with``: the other two orders; ``both``: both orders in names under half a ``z``."""
    s, p = S.score(D, T), D.price(T)
    v = k * MAD * D.vol(370, 390)
    ok = S.cheap(D, top) & ~N.news(D, T) & np.isfinite(p) & (v > 0) & ~D.early[:, None]
    B, out = N.beta_on(D), []
    for g in (1, -1):  # buy, sell
        with np.errstate(invalid="ignore"):
            q = {"against": -g * s > z, "with": g * s > z, "both": np.abs(s) < z / 2}[side]
        d, j = np.nonzero(ok & q)
        out.append(D.frame(d, j, T, np.full(d.size, g), limit=p[d, j] * (1 - g * v[d, j]), beta=B[d, j]))
    return N.concat(D, out)


NO, NC = Spec(entry="loc", exit="open", days=1), Spec(entry="loc", exit="close", days=1)
VARIANTS = [
    Variant("PF25", "main: 1.5 units, against the stretch, next open", loc, NO),
    Variant("PF25", "1.5 units, with the stretch, next open", partial(loc, side="with"), NO),
    Variant("PF25", "1.5 units, not stretched (control)", partial(loc, side="both"), NO),
    Variant("PF25", "2.5 units, against the stretch", partial(loc, k=2.5), NO),
    Variant("PF25", "2.5 units, not stretched (control)", partial(loc, k=2.5, side="both"), NO),
    Variant("PF25", "1.5 units, against, next close", loc, NC),
]  # fmt: skip
