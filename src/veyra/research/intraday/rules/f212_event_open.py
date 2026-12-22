"""F212 NE37 once more: the score in the opening auction beat the closing one on 2018-2021, years its weights never
saw. These variants, all written after that result and with its thresholds, ask why: a control with the
same entry, the horizon, only names with an event of their own, and each large group of events alone."""

import numpy as np

from . import Spec, Variant, extremes, partial, sector, sides
from . import _score as S

CUT = -5
GROUPS = {
    "insider purchases": ("buy",),
    "upgrades": ("rating+",),
    "outlook against the estimate": ("geps+", "grev0"),
    "results beats": ("res+",),
    "buybacks": ("buyback new", "buyback other"),
    "stories on stakes": ("stake+", "stake-", "stake0"),
    "legal news": ("legal other", "legal probe"),
    "other 8-Ks (8.01)": ("8k 8.01",),
    "officers' sales": ("sale free",),
    "option reports": ("opt+",),
}


def book(D, q=0.02, own=True, **kw):
    """As ``f212_event_score.book`` at 09:25; ``own``: only names whose own events point the way of the trade (the
    score is less the sector's mean, so a name without events can get into the bottom)."""
    s, _ = S.score(D, CUT, **kw)
    x = extremes(np.where(D.top(2000), s, np.nan), q).astype(float)
    x[np.abs(np.nan_to_num(s)) < 1e-6] = 0
    if own:
        x[np.sign(S.raw(D, CUT, **kw)) != x] = 0
    new = x.copy()
    new[1:][x[1:] == x[:-1]] = 0
    new[0] = 0
    return sides(D, new, CUT)


def fresh(D, labels):
    """Every name with one of the labels since the last session's 09:25, on the side of its weight."""
    x = S.live(D, CUT, only=labels)
    v = np.zeros((D.D, D.N))
    np.add.at(v, (x["at"].to_numpy(), x["j"].to_numpy()), x["w"].to_numpy())
    return sides(D, np.where(D.top(2000), v, 0.0), CUT)


def P(fn, **kw):
    return sector(partial(fn, **kw))


FOUR = Spec(entry="moo", exit="close", days=3)
F = "after the first run; signs and strengths from 2012-2017"
VARIANTS = [
    Variant("NE37", "opening auction, event dates moved 30-90 sessions later (control)", P(book, own=False, late=1), FOUR, F),
    Variant("NE37", "opening auction, own events point that way", P(book), FOUR, F),
    Variant("NE37", "opening auction, own events, same close", P(book), Spec(entry="moo"), F),
    Variant("NE37", "opening auction, own events, next close", P(book), Spec(entry="moo", exit="close", days=1), F),
    Variant("NE37", "opening auction, own events, checked kinds left out", P(book, skip=S.SPENT), FOUR, F),
    *[Variant("NE37", f"part alone: {k}, opening auction", P(fresh, labels=v), FOUR, F) for k, v in GROUPS.items()],
]  # fmt: skip
