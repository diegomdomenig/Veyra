"""F214 (FT8, FT9): twelve phrases that matter for months the first time a company writes them, and outlook
statements in filings that are not results. Phrases and signs were fixed from their meaning; the
reader is ``r4_ft_text.eightk`` (patterns, no language model). First uses are known from 2013 on."""

import numpy as np
import polars as pl

from . import Spec, Variant
from . import _events as E
from . import _more as M
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A

new, plain = pl.col("flag"), pl.col("value") == 0  # value 1: results filings


def one_way(D, x):
    """The session's phrases of the name so far do not contradict each other."""
    e = D.events("~phrase")
    up, dn = (np.full((D.D, D.N), 9999) for _ in range(2))
    for a, s in ((up, 1), (dn, -1)):
        f = E.once(e.filter(pl.col("side") == s))
        a[f["d"].to_numpy(), f["j"].to_numpy()] = f["t"].to_numpy()
    d, j, at = E.cols(x, "d", "j", "at")
    return ~((up[d, j] <= at) & (dn[d, j] <= at))


def no_guidance(D, x):
    """No story filed under guidance since the previous close."""
    e = E.once(D.events("story").filter(pl.col("tag") == "guidance"))
    t = np.full((D.D, D.N), 9999)
    t[e["d"].to_numpy(), e["j"].to_numpy()] = e["t"].to_numpy()
    d, j, at = E.cols(x, "d", "j", "at")
    return t[d, j] > at


def P(q, **kw):
    return A("~phrase", q=q, **{"extra": one_way, **kw})


def G(*tags, kind="~outlook", q=None, **kw):
    f = pl.col("tag").is_in(tags)
    return A(kind, q=f if q is None else f & q, **{"extra": no_guidance, **kw})


NEXT, MOO, MN = M.NEXT, M.MOO, Spec(entry="moo", exit="close", days=1)
D3 = Spec(entry="moo", exit="close", days=3)
NIGHT, DAY = {"when": "night"}, {"when": "day"}
VARIANTS = [
    Variant("FT8", "main: first use, overnight, by the phrase's sign, open to close", P(new & plain, **NIGHT), MOO),
    Variant("FT8", "later uses (control), open to close", P(~new & plain, **NIGHT), MOO),
    Variant("FT8", "first use in the session, after 5 minutes, next close", P(new & plain, **DAY), NEXT),
    Variant("FT8", "later uses in the session (control), next close", P(~new & plain, **DAY), NEXT),
    Variant("FT8", "first use, no story, overnight, open to close", P(new & plain, silent=True, **NIGHT), MOO),
    Variant("FT8", "first use, overnight, 3 sessions", P(new & plain, **NIGHT), D3),
    Variant("FT8", "good phrases only, overnight, open to close", P(new & plain, only=1, **NIGHT), MOO),
    Variant("FT8", "bad phrases only, overnight, open to close", P(new & plain, only=-1, **NIGHT), MOO),
    Variant("FT8", "bad phrases, later uses (control), overnight, open to close", P(~new & plain, only=-1, **NIGHT), MOO),
    Variant("FT8", "first use, move against the phrase in the pre-market, open to close",
            P(new & plain, extra=lambda D, x: one_way(D, x) & (np.nan_to_num(x["z"].to_numpy()) * x["side"].to_numpy() < -0.25), **NIGHT), MOO),
    Variant("FT9", "main: raised or kept, no guidance story, overnight, next close", G("raise", "keep", go=1, **NIGHT), MN),
    Variant("FT9", "year's range raised in a results release (control), overnight, next close",
            A("~guide", q=pl.col("side") * pl.coalesce("value", "x").abs() > 0.001, go=1, **NIGHT), MN),
    Variant("FT9", "in the session, after 5 minutes, next close", G("raise", "keep", go=1, **DAY), NEXT),
    Variant("FT9", "kept only, any hour, next close", G("keep", go=1), NEXT),
    Variant("FT9", "raised only, any hour, next close", G("raise", go=1), NEXT),
    Variant("FT9", "raised or kept, overnight, 3 sessions", G("raise", "keep", go=1, **NIGHT), D3),
    Variant("FT9", "cut, no guidance story, short, any hour, next close", G("cut", go=-1), NEXT),
]  # fmt: skip

