"""F102: items that bring attention rather than facts are bought (or sold) by latecomers, and the last leg
comes back: stories after the move, repeats, movers lists, trade ideas, retail-crowd stories.

A story's age is measured on its words (likeness to the name's previous ten). The social-media channel
has no articles before 2022, so words in the title stand for it. The short interest behind EV49 starts
in 2018; before that a name counts as not heavily shorted."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial, sector
from . import _events as E
from . import _more as M


def retail(D):
    """(D, N) retail share of the volume over the previous 20 sessions."""
    if "_retail" not in D.__dict__:
        w, x = 20, []
        for f in ("rbuy", "rsell", "buy", "sell"):
            now = np.asarray(D.flow[f]).sum(axis=1, dtype=np.float64)
            x.append(np.nan_to_num(np.concatenate([M.RD._flow_tail(D.year, f, 0, 78, w), now])))
        s = [
            np.cumsum(np.concatenate([np.zeros((1, D.N)), a]), axis=0)
            for a in (x[0] + x[1], x[2] + x[3])
        ]
        i = np.arange(w, w + D.D)
        a, b = (c[i] - c[i - w] for c in s)
        D.__dict__["_retail"] = np.where(b > 0, a / np.where(b > 0, b, 1), np.nan)
    return D.__dict__["_retail"]


def chase(D, wait=10, back=90, crowd=True, only=0, stop=False, z=3.0, top=2000):
    """Stories that follow a residual move beyond ``z`` in the ``back`` minutes before, where the price goes
    on the same way on twice the normal volume in the ``wait`` minutes after: against the move.
    ``crowd``: names in the top third by retail share; ``stop``: out if the price goes on by 1.5
    normal sizes of the move before."""
    e = E.once(E.session(D.events("story"), wait, lo=35))
    d, j, t0, t1 = E.cols(e, "d", "j", "t0", "t1")
    r, before, _ = E.move(D, d, j, np.maximum(t0 - back, 0), t0)
    _, after, v = E.move(D, d, j, t0, t1)
    with np.errstate(invalid="ignore"):
        k = (np.abs(before) >= z) & (after * before > 0) & (v >= 2) & E.member(D, d, j, top)
        if crowd:
            x = np.where(D.top(top), retail(D), np.nan)
            k &= retail(D)[d, j] >= np.nanquantile(x, 2 / 3, axis=1)[d]
    s = -np.sign(before)
    if only:
        k &= -s == only
    more = {}
    if stop:
        last = D.px[d, t1 // 5 - 1, j].astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            more["stop"] = (last * (1 - s * 1.5 * np.abs(r / before)))[k]
    return D.frame(d[k], j[k], t1[k], s[k], z=before[k], **more)


def listed(D, wait=20, least=0.04, only=0, cont=True, against=True, own=True):
    """Names in a mid-session movers list, ``least`` away from their opening price, ``wait`` minutes after it:
    against the move if it went on since the list (``cont``), without an event of their own
    (``own``). ``against`` False: with it, whatever happened since."""
    e = M.ev(D, "+mid", q=pl.col("t").is_between(30, 300))
    e = E.once(E.session(e, wait, lo=30, hi=300))
    d, j, t0, t1 = E.cols(e, "d", "j", "t0", "t1")
    return _listed(D, d, j, t0, t1, least, only, cont, against, own)


def _listed(D, d, j, t0, t1, least, only=0, cont=True, against=True, own=True):
    p0 = D.px[d, np.maximum(t0, 5) // 5 - 1, j].astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = p0 / np.where(D.at_open["open_t"][d, j] <= t0, D.at_open["open"][d, j], np.nan) - 1
        k = (np.abs(m) >= least) & E.member(D, d, j)
        if cont:
            k &= E.move(D, d, j, t0, t1)[0] * m > 0
    if own:
        k &= ~E.own_news(D, d, j, t1)
    s = np.sign(np.nan_to_num(m)) * (-1 if against else 1)
    if only:
        k &= np.sign(m) == only
    return D.frame(d[k], j[k], t1[k], s[k], move=m[k])


def unlisted(D, wait=20, least=0.04):
    """The control: at the first list of the session, names that moved as much and are in no list."""
    e = M.ev(D, "+mid", q=pl.col("t").is_between(30, 300))
    seen = E.mask(D, M.ev(D, "+mid", q=pl.col("t") <= 30))
    f = (
        E.session(e, wait, lo=30, hi=300)
        .group_by("d")
        .agg(pl.col("t").min(), pl.col("t0").min(), pl.col("t1").min())
    )
    on = E.mask(
        D, e.join(f.select("d", first="t"), on="d").filter(pl.col("t") <= pl.col("first") + wait)
    )
    f = f.sort("d")
    d0, a, b = E.cols(f, "d", "t0", "t1")
    d, j = np.repeat(d0, D.N), np.tile(np.arange(D.N), d0.size)
    k = E.member(D, d, j) & ~on[d, j] & ~seen[d, j]
    return _listed(D, d[k], j[k], np.repeat(a, D.N)[k], np.repeat(b, D.N)[k], least)


def alone(D, x):
    """No filing, results, rating or offering of the company since the previous close."""
    return ~E.own_news(
        D, *E.cols(x, "d", "j", "at"), kinds=("8-K", "release", "rating", "offering", "13D")
    )


def light(D, x, least=None, most=0.10):
    s = M.shorted(D)[x["d"].to_numpy(), x["j"].to_numpy()]
    return s >= least if least else ~(s >= most)


def stale(field="value", lo=0.8, hi=1.01, **kw):
    return M.A(
        "+stale", q=pl.col(field).is_between(lo, hi), go="fade", when="day", wait=15, z=2.0, **kw
    )


def P(fn, **kw):
    return sector(partial(fn, **kw))


idea = {"go": "fade", "when": "day", "wait": 15, "z": 2.0, "extra": alone}
crowd = {"when": "day", "wait": 15, "r": 0.02}
NOTE = "no language model: likeness of the words to earlier stories; bodies are thin before 2019"
VARIANTS = [
    Variant("EV3", "main: after a 90-minute move, retail names, close", P(chase, stop=True), Spec()),
    Variant("EV3", "no stop", P(chase), Spec()),
    Variant("EV3", "20 minutes after", P(chase, wait=20), Spec()),
    Variant("EV3", "all names", P(chase, crowd=False), Spec()),
    Variant("EV3", "after a rise", P(chase, only=1), Spec()),
    Variant("EV3", "30-minute move before", P(chase, back=30), Spec()),
    Variant("EV5", "main: most repetitive fifth, close", stale(), Spec(), NOTE),
    Variant("EV5", "next close", stale(), M.NEXT, NOTE),
    Variant("EV5", "words covered by earlier stories", stale("x"), Spec(), NOTE),
    Variant("EV5", "least repetitive fifth (control)", stale(lo=0, hi=0.2), Spec(), NOTE),
    Variant("EV45", "main: listed, went on, close", P(listed), Spec()),
    Variant("EV45", "90 minutes", P(listed), hold(90)),
    Variant("EV45", "gainers", P(listed, only=1), Spec()),
    Variant("EV45", "with the move, 5 to 20 minutes after", P(listed, wait=5, cont=False, against=False), hold(15)),
    Variant("EV45", "similar movers not listed (control)", P(unlisted), Spec()),
    Variant("EV47", "main: after 15 minutes, close", M.A("+idea", lo=300, **idea), Spec()),
    Variant("EV47", "60 minutes", M.A("+idea", lo=300, **idea), hold(60)),
    Variant("EV47", "ranks 1-300", M.A("+idea", top=300, **idea), Spec()),
    Variant("EV47", "next open", M.A("+idea", lo=300, **idea), Spec(exit="open", days=1)),
    Variant("EV49", "main: up 2%, not heavily shorted, short to the close", M.A("+social", go="fade", only=-1, extra=light, **crowd), Spec(), "title keywords: the channel is empty before 2022"),
    Variant("EV49", "60 minutes", M.A("+social", go="fade", only=-1, extra=light, **crowd), hold(60), "title keywords"),
    Variant("EV49", "short interest over 20%, long to the next close", M.A("+social", go="move", only=1, extra=partial(light, least=0.2), **crowd), M.NEXT, "title keywords; from 2018"),
]  # fmt: skip
