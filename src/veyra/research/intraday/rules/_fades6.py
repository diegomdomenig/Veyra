"""Round 6, "fades": the 13:00 trades of PF23 (``f200_reversal_score``) as the base of every cut, and what is
known about each of them at 13:00.

All trades of f409-f413 enter one minute later than PF23 (``delay=1``), because their last bucket ends at the
decision. Two forms: ``DAY`` to the closing auction with the sector ETF at the name's beta, as PF23; ``NIGHT``
to the next opening auction with SPY at the daily beta. The engine nets the hedge over the batch, so a
balanced book pays next to nothing for it, and a cut that leans to one side pays for its lean."""

import numpy as np

from . import Spec, demean, partial, ratio
from . import _r4night as N
from . import _r4score as S
from .f35_residual_reversion import own
from .f200_reversal_state import chosen

T = 210
DAY, NIGHT = Spec(delay=1), Spec(delay=1, exit="open", days=1)
GROUPS = (0, 200, 500, 1000, 2000)  # size groups by rank


def unit(D, t, to="sector"):
    """(D, N) the residual move since the open over its normal size."""
    return ratio(D.resid(D.ret(0, t), to), D.vol(0, t, resid=True))


def flow(D, t):
    """(D, N) net bought shares since the open over the signed volume; NaN under Rule 201."""
    x, v = D.ofi(0, t)
    return np.where((v > 0) & ~D.locked(t), ratio(x, v), np.nan)


def pushed(D, t):
    """(D, N) the part of today's residual that the net flow explains: slope x sign(f) sqrt|f| over the
    residual in units, ``f`` in dollars over the 21-day dollar volume. The slope is the size group's over
    the sessions of the year before this one (at most 60); 1 in the first five."""
    key = f"_f6_push_{t}"
    if key in D.__dict__:
        return D.__dict__[key]
    u = np.clip(unit(D, t), -6, 6)
    x = ratio(D.ofi(0, t)[0] * D.price(t), D.pre["adv"])
    x = np.where(D.locked(t), np.nan, np.sign(x) * np.sqrt(np.abs(x)))
    ok = np.isfinite(u) & np.isfinite(x) & ~D.early[:, None]
    P = np.full(u.shape, np.nan)
    for a, z in zip(GROUPS[:-1], GROUPS[1:], strict=True):
        g = D.top(z, a)
        xy, xx = (np.where(ok & g, q, 0).sum(axis=1) for q in (x * u, x * x))
        k = np.ones(D.D)
        for d in range(5, D.D):
            k[d] = xy[max(d - 60, 0) : d].sum() / xx[max(d - 60, 0) : d].sum()
        P[g] = (np.maximum(k, 0)[:, None] * x)[g]
    D.__dict__[key] = ratio(P, u)
    return D.__dict__[key]


def upper(x, v, q):
    """(D, N) of the positions ``x`` those whose ``v`` is in the top ``q`` of the session's, each side
    for itself."""
    out = np.zeros(x.shape, bool)
    for sg in (1, -1):
        y = np.where((x == sg) & np.isfinite(v), -v, np.inf)
        r = np.argsort(np.argsort(y, axis=1, kind="stable"), axis=1)
        n = np.isfinite(y).sum(axis=1, keepdims=True)
        out |= np.isfinite(y) & (r < np.ceil(q * n))
    return out


def tags(D, t=T):
    """What is written beside each trade, to compare cuts at equal depth and volume."""
    key = f"_f6_tags_{t}"
    if key not in D.__dict__:
        s = S.score(D, t)
        out = {"score": s, "unit": unit(D, t), "share": pushed(D, t), "nflow": flow(D, t),
               "rvol": D.rvol(0, t), "pc": D.pre["pc"],
               "mkt": np.repeat(ratio(D.ret(0, t), D.vol(0, t))[:, [D.etf["SPY"]]], D.N, axis=1)}  # fmt: skip
        D.__dict__[key] = {k: np.round(v.astype(np.float64), 3) for k, v in out.items()}
    return D.__dict__[key]


def put(D, x, t=T, **cols):
    """Trades of the signed (D, N) array ``x`` at ``t`` with their tags and the daily beta."""
    x = np.nan_to_num(x)
    d, j = np.nonzero(x)
    c = {k: v[d, j] for k, v in (tags(D, t) | cols).items()}
    return D.frame(d, j, t, np.sign(x[d, j]), beta=N.beta_day(D)[d, j], **c)


def base(D, t=T):
    """(D, N) PF23's positions at ``t``."""
    key = f"_f6_base_{t}"
    if key not in D.__dict__:
        D.__dict__[key] = chosen(D, t)
    return D.__dict__[key]


def day(fn, **kw):
    """The rule with PF23's hedge: the sector ETF at the name's beta to it."""
    return partial(own, fn=partial(fn, **kw))


def night(fn, **kw):
    return partial(fn, **kw)


__all__ = [
    "DAY",
    "NIGHT",
    "T",
    "base",
    "day",
    "demean",
    "flow",
    "night",
    "pushed",
    "put",
    "unit",
    "upper",
]
