"""F222 (FT12): a word erupts in the headlines. The names in the headlines move at once; those that only
describe the subject in their annual report follow. Words, bursts and exposures come from ``r4_ft_text.bursts``
(no hand-picked words: title words with five or more headlines that day, four times their 20-day norm)."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _more as M
from . import _r4f as R  # noqa: F401 - adds its events to each year


def lagging(D, control=False, first=False, least=1.0, part=1 / 3, top=2000, lo=0, when="any", few=3):
    """At the half hour after a burst (10:00 for one before the open): the tagged names' mean residual move since
    the previous close is over ``least`` normal sizes: its direction, for exposed untagged names that moved less than
    ``part`` of it. ``control``: names of the exposed names' industries that do not use the word. ``first``: no burst
    of the word in the 60 sessions before (this year's)."""
    e = D.events("~word", "~wordtag")
    if not e.height:
        return D.frame([], [], 0, [])
    out, last, taken = [], {}, set()
    live = D.top(top, lo)
    sic = D.pre["sic2"]
    for (d, w), g in e.sort("d", "t", "tag").group_by("d", "tag", maintain_order=True):
        t = int(g["t"].min())
        old = last.get(w, -99)
        last[w] = d
        if first and d - old <= 60:
            continue
        at = 30 if t <= 0 else -(-(t + 5) // 30) * 30
        if at > 330 or (when == "night" and t > 0) or (when == "day" and t <= 0) or (D.early[d] and at > 150):
            continue
        k = g["kind"].to_numpy() == "~wordtag"
        a, b = np.unique(g["j"].to_numpy()[k]), np.unique(g["j"].to_numpy()[~k])
        if at not in D.__dict__.setdefault("_since", {}):
            r = D.resid(D.ret(None, at), "sector")
            with np.errstate(invalid="ignore", divide="ignore"):
                D.__dict__["_since"][at] = r, r / D.vol(None, at, resid=True)
        r, z = (x[d] for x in D.__dict__["_since"][at])
        a = a[D.pre["member"][d, a] & np.isfinite(z[a])]
        if a.size < few or abs(z[a].mean()) < least:
            continue
        m = np.clip(r[a], -0.2, 0.2).mean()
        if m * z[a].mean() <= 0:
            continue
        if control:
            s = np.unique(sic[d, b[D.pre["member"][d, b]]])
            c = np.flatnonzero(np.isin(sic[d], s[s >= 0]) & live[d])
            b = np.setdiff1d(c, np.r_[a, b])
        b = b[live[d, b]]
        with np.errstate(invalid="ignore"):
            b = b[np.sign(m) * r[b] < part * abs(m)]
        b = np.array([j for j in b if (d, j) not in taken], np.int64)
        taken |= {(d, j) for j in b}
        out.append((np.full(b.size, d), b, np.full(b.size, at), np.full(b.size, np.sign(m))))
    if not out:
        return D.frame([], [], 0, [])
    return D.frame(*(np.concatenate([x[i] for x in out]) for i in range(4)))


main = sector(lagging)
VARIANTS = [
    Variant("FT12", "main: exposed names that lag, close", main, Spec()),
    Variant("FT12", "same industries without the word (control), close", sector(partial(lagging, control=True)), Spec()),
    Variant("FT12", "next open", main, Spec(exit="open", days=1)),
    Variant("FT12", "next close", main, M.NEXT),
    Variant("FT12", "same industries without the word (control), next close", sector(partial(lagging, control=True)), M.NEXT),
    Variant("FT12", "first burst in 60 sessions, close", sector(partial(lagging, first=True)), Spec()),
    Variant("FT12", "ranks 1001-2000, close", sector(partial(lagging, lo=1000)), Spec()),
    Variant("FT12", "tagged names moved over 2 sizes, close", sector(partial(lagging, least=2.0)), Spec()),
]  # fmt: skip

