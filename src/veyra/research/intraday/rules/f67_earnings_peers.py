"""F67: a company's results move its peers, whose prices take only part of it at first."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _events as E


def carry(D, t=15, when="any", z=2.0, share=0.5, kind="tnic3", floor=0.25, bigger=False, fresh=1, top=2000,
          moved=False):  # fmt: skip
    """At ``t`` (-5: 09:25, from pre-market prices): companies that reported since the previous close
    with a residual move beyond ``z`` daily volatilities; their ten closest peers that have not
    reported in the last ``fresh`` sessions, whose own move is under ``share`` of what beta x the
    reporter's implies (at least ``floor`` of their own daily volatility): the reporter's way. ``share``
    None: whatever the peer did. ``moved``: those that moved more (control)."""
    d, j = E.cols(E.releases(D, when), "d", "j")
    r = E.gap_seen(D, "SPY")[0] if t < 0 else D.resid(D.ret(None, t), "SPY")
    with np.errstate(invalid="ignore", divide="ignore"):
        k = np.abs(r / D.pre["sigma"])[d, j] >= z
    d, j = d[k], j[k]
    rel = E.mask(D, D.events("release").filter(pl.col("t") <= max(t, -5)))
    if bigger:  # only peers smaller than the reporter
        a, o, _ = D.linked(d, j, kind, 10)
        cap = D.pre["mcap"]
        small = {(x, y) for x, y in zip(d[a], o, strict=True)}
        keep = cap[d[a], o] < cap[d[a], j[a]]
        small -= {(x, y) for x, y, q in zip(d[a], o, keep, strict=True) if not q}
    d, j, want = E.spill(D, d, j, r[d, j], kind)
    if not d.size:
        return D.frame([], [], 0, [])
    own = r[d, j] * np.sign(want)
    rec = E.lately(E.mask(D, D.events("release")), fresh) | rel
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top) & ~rec[d, j] & (np.abs(want) >= floor * D.pre["sigma"][d, j])
        if share is not None:
            k &= (own >= share * np.abs(want)) if moved else (own < share * np.abs(want))
    if bigger:
        k &= np.array([(x, y) in small for x, y in zip(d, j, strict=True)], bool)
    return D.frame(d[k], j[k], t, np.sign(want[k]), want=want[k] * 1e4)


def evening(D, how="under", least=0.04, top=300, t=5, active=8):
    """Peers of a large name that moved over ``least`` after hours (at least ``active`` buckets with
    trades): at 09:35 with it where the peer's gap is under half of beta x its move to 09:25
    (``under``), or against the peer's gap where it is over 1.5 times that (``over``)."""
    x = np.asarray(D.m.ext_close[:, :, 66:])
    n = np.isfinite(x).sum(axis=2)
    last = np.full(n.shape, np.nan)
    for k in range(48):
        last = np.where(np.isfinite(x[:, :, k]), x[:, :, k], last)
    with np.errstate(invalid="ignore", divide="ignore"):
        a = np.where(n >= active, last / D.after["close"] - 1, np.nan)
        a = np.concatenate([np.full((1, D.N), np.nan), a[:-1]])
        d, j = np.nonzero((np.abs(a) >= least) & D.top(top))
        g = E.gap_seen(D, "SPY")[0][d, j]
        k = g * a[d, j] > 0
    d, j, want = E.spill(D, d[k], j[k], g[k])
    if not d.size:
        return D.frame([], [], 0, [])
    r = D.resid(D.opening("r_on", 5), "SPY")[d, j] * np.sign(want)
    has = E.mask(D, E.releases(D))[d, j]
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & ~has & (np.abs(want) >= 0.25 * D.pre["sigma"][d, j])
        if t > 0:
            k &= (r < np.abs(want) / 2) if how == "under" else (r > 1.5 * np.abs(want))
    return D.frame(
        d[k], j[k], t, np.sign(want[k]) * (1 if how == "under" else -1), want=want[k] * 1e4
    )


def sympathy(D, z=2.5, top=1000, t=5, light=False):
    """Names without news that gap beyond ``z`` daily volatilities while a neighbour with news gaps
    the same way at least twice as far, and beta x its gap explains under half: faded."""
    g = D.resid(D.opening("r_on", t))
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = (np.abs(g / D.pre["sigma"]) >= z) & D.top(top)
        if light:
            ok &= D.opening("open_vol", t) / D.pre["open_vol20"] < 2
    d, j = np.nonzero(ok)
    k = D.news_count(d, j, None, t) == 0
    d, j = d[k], j[k]
    hit = np.zeros(d.size, bool)
    for kind in ("tnic3", "corr"):
        r, o, _ = D.linked(d, j, kind, 10)
        if not r.size:
            continue
        a, b = g[d[r], j[r]], g[d[r], o]
        with np.errstate(invalid="ignore"):
            m = (a * b > 0) & (np.abs(b) >= 2 * np.abs(a)) & (D.news_count(d[r], o, None, t) > 0)
            m &= np.abs(D.pair_beta(d[r], j[r], o) * b) < np.abs(a) / 2
        hit[r[m]] = True
    return D.frame(d[hit], j[hit], t, -np.sign(g[d[hit], j[hit]]))


def P(fn=carry, **kw):
    return sector(partial(fn, **kw))


NC, MOO = Spec(exit="close", days=1), Spec(entry="moo")
VARIANTS = [
    Variant("LL23", "main: 09:45, peers behind, close", P(), Spec()),
    Variant("LL23", "next close", P(), NC),
    Variant("LL23", "3 sessions", P(), Spec(exit="close", days=3)),
    Variant("LL23", "at 10:30", P(t=60), Spec()),
    Variant("LL23", "reporter larger than the peer", P(bigger=True), Spec()),
    Variant("LL23", "peers that already moved (control)", P(moved=True), Spec()),
    Variant("LL23", "every peer", P(share=None), Spec()),
    Variant("LL23", "correlated names", P(kind="corr"), Spec()),
    Variant("LL25", "main: evening reports, open to close", P(t=-5, when="post", share=None), MOO),
    Variant("LL25", "evening reports, open to 10:30", P(t=-5, when="post", share=None), Spec(entry="moo", exit="minute", at=60)),
    Variant("LL25", "evening reports, 09:35, peers behind", P(t=5, when="post"), Spec()),
    Variant("LL25", "evening reports, larger reporter", P(t=-5, when="post", share=None, bigger=True), MOO),
    Variant("EV64", "main: 10:00, z3, peers under a third, close", P(t=30, z=3.0, share=1 / 3, fresh=20, top=1000), Spec()),
    Variant("EV64", "next close", P(t=30, z=3.0, share=1 / 3, fresh=20, top=1000), NC),
    Variant("EV64", "larger reporter, next close", P(t=30, z=3.0, share=1 / 3, fresh=20, top=1000, bigger=True), NC),
    Variant("LL21", "main: peers behind at 09:35, close", P(evening), Spec()),
    Variant("LL21", "peers behind, next close", P(evening), NC),
    Variant("LL21", "peers ahead, faded, close", P(evening, how="over"), Spec()),
    Variant("LL21", "opening auction, blind", P(evening, t=-5), MOO),
    Variant("LL26", "main: sympathy gap faded, close", P(sympathy), Spec()),
    Variant("LL26", "to 10:30", P(sympathy), Spec(exit="minute", at=60)),
    Variant("LL26", "auction under twice normal", P(sympathy, light=True), Spec()),
]  # fmt: skip
