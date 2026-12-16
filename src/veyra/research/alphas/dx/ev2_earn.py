"""EV2 group, earnings ideas (docs/daily_ideas/fundamental_alt.md, section EA): EA16.

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Releases come from the EV group's Benzinga loader
(``_ev_earn``: ``known_best`` session, 15:30 ET rule); peers from the firm graph
(``relations.from_links``: each period used from its ``known`` session).
"""

from __future__ import annotations

import numpy as np

from veyra.research import relations as R
from veyra.research.alphas.dx import _ev2_common as C
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_earn as EE

GRAPH = ("tnic3", 10)  # text-based product-market peers, 10 nearest
SHRINK = 2.0  # coverage shrinkage: n / (n + SHRINK)


def nowcast(rs: np.ndarray, own_rel: np.ndarray, G: R.Graph, w: int) -> np.ndarray:
    """Mean over a name's peers that reported in the last ``w`` sessions of their mean revenue
    surprise there (``rs``: NaN except release sessions), times n / (n + SHRINK) for n such
    peers; 0 once the name itself has released in the last ``w`` sessions (``own_rel`` > 0)
    or when no peer has reported."""
    ev = np.isfinite(rs).astype(np.float64)
    s, n = R.event_window(ev, rs, w)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = s / n
    pm = R.peer_mean(G, m)
    cnt = R.peer_count(G, m).astype(np.float64)
    out = np.nan_to_num(pm * cnt / (cnt + SHRINK))
    done = E.box(np.nan_to_num(own_rel), w) > 0
    out[done] = 0.0
    return out


# ---------------------------------------------------------------------------- EA16


def _ea16_raw(p, w: int) -> np.ndarray:
    rs = EE.rev_surprise_panel(p)
    own = np.maximum(EE.release_rows(p), np.isfinite(rs).astype(np.float64))
    G = R.from_links(p, GRAPH[0], k=GRAPH[1])
    return nowcast(rs, own, G, w)


def _ea16(p, c, w):
    return E.bars(p, C.cached(p, f"ea16_nowcast_w{int(w)}_v1", lambda: _ea16_raw(p, int(w))))


C.register(
    "EA16", "ea_nowcast_links",
    "Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's "
    "TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n "
    "reporting peers; dropped once the name itself has released in the window",
    "w", (21, 42, 63), 42, _ea16, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.7: EA1 x FB6
# Catalogue section 4, interaction 7: surprises of opaque reporters are trusted less on the
# upside and more on the downside. EV's EA1 surprise (actual - consensus EPS over the prior
# close, at the release's known session) times (1.5 - o) when positive and (0.5 + o) when
# negative, o = the FB6 opacity percentile (0..1, k = 4 filings) known at the release; 0.5
# where unknown. Linear decay over h, the EA1 grid.


def opacity_tilt(s: np.ndarray, o: np.ndarray) -> np.ndarray:
    """Surprise ``s`` scaled by opacity ``o`` in [0, 1] (NaN -> 0.5): positive surprises by
    1.5 - o, negative ones by 0.5 + o."""
    o = np.where(np.isfinite(o), o, 0.5)
    return np.where(s > 0, s * (1.5 - o), s * (0.5 + o))


def _ea1_opq(p, c, h):
    from veyra.research.alphas.dx.ev2_filing import _fb6_raw

    def f():
        s = EE.surprise_panel(p)
        fb6 = C.cached(p, "fb6_opacity_k4_v1", lambda: _fb6_raw(p, 4))
        return opacity_tilt(s, 0.5 - fb6)

    ev = C.cached(p, "ea1_opacity_v1", f)
    return E.bars(p, E.decay(ev, int(h)))


C.register(
    "EA1x4.7", "ea_surprise_opacity",
    "EA1 consensus EPS surprise at the release, scaled by reporting opacity (FB6 percentile o): "
    "x (1.5 - o) for beats, x (0.5 + o) for misses; linear decay over h sessions (catalogue "
    "section 4, interaction 7)",
    "h", (20, 40, 80), 40, _ea1_opq, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.5: EA15 x 10-Q gap
# Catalogue section 4, interaction 5: when the 10-Q arrives with the release, the cash-flow
# statement is public at once and EA15 has nothing left to add; when it comes later, EA15 is a
# second event. EV's EA15 events (seasonal CFO surprise at the session the 10-Q/10-K value is
# available) kept only when the name's latest earnings release (``ea_any``) known by then was
# more than CONCURRENT sessions earlier; held h sessions, the EA15 grid.

CONCURRENT = 3  # sessions between the release and the CFO's availability counted as "with it"


def late_only(v: np.ndarray, rel: np.ndarray, gap: int = CONCURRENT) -> np.ndarray:
    """``v`` (NaN except event rows) with events dropped (NaN) when a release (``rel`` > 0) is
    known in the ``gap`` + 1 rows up to and including the event row."""
    near = E.box((np.nan_to_num(rel) > 0).astype(np.float64), gap + 1) > 0
    return np.where(near, np.nan, v)


def _ea15_late(p, c, h):
    from veyra.research.alphas.rx import _event_build as EB

    def f():
        v = EE.cfo_surprise_panel(p)
        return late_only(v, EB.ea_any(c))

    v = C.cached(p, "ea15_late_v2", f)
    return E.bars(p, E.hold(v, int(h)))


C.register(
    "EA15x4.5", "cfo_surprise_late10q",
    "EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is "
    "available, held h) kept only when the earnings release came more than 3 sessions earlier, "
    "i.e. the cash-flow statement is new information (catalogue section 4, interaction 5)",
    "h", (20, 40, 80), 40, _ea15_late, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.4: ea_return x busy day
# Catalogue section 4, interaction 4 (Hirshleifer, Lim & Teoh 2009): announcements on days
# with many other announcements are under-reacted to, so their drift is larger. The library's
# ea_return (2-session market-relative announcement return, held 63 sessions) times
# 1 + a x (b - 0.5), b = the percentile of the announcement session's count of universe
# announcements among the previous 252 sessions' counts (known at that session). Grid over a.


def busy_pct(age: np.ndarray, univ: np.ndarray, lookback: int = 252) -> np.ndarray:
    """(T,) percentile (0..1) of each session's number of universe names with a new
    announcement (``age`` == 0) among the previous ``lookback`` sessions' numbers (0.5 until
    there is history)."""
    n = ((age == 0) & univ).sum(axis=1).astype(np.float64)
    out = np.full(n.shape, 0.5)
    for t in range(20, n.size):
        h = n[max(0, t - lookback) : t]
        out[t] = (np.sum(h < n[t]) + 0.5 * np.sum(h == n[t])) / h.size
    return out


def _ea_busy(p, c, a):
    from veyra.research import ops
    from veyra.research.alphas import fundamental as FU

    def f():
        age = FU._age(c.fund("earnings_ann"))
        b = busy_pct(age, c.univ)
        w = np.where(age == 1, ops.delay(b[:, None] * np.ones((1, p.N)), 1), np.nan)
        return ops.ffill(w)

    w = c.get("dx_ev2_busy_w", f)
    x = FU.ea_return(p, c)
    return x * (1.0 + float(a) * (w - 0.5))


C.register(
    "EA1x4.4", "ea_return_busy",
    "Library ea_return (market-relative return of the announcement session and the next, held "
    "63 sessions) times 1 + a(b - 0.5), b = percentile of that session's number of universe "
    "announcements among the previous year's sessions (catalogue section 4, interaction 4)",
    "a", (0.5, 1.0, 2.0), 1.0, _ea_busy, horizon="1-3m",
)  # fmt: skip


# ---------------------------------------------------------------------------- 4.8: EA1 x 52-week high
# Catalogue section 4, interaction 8 (George, Hwang & Li 2018): good news near the 52-week
# high is under-reacted to, because holders anchor on the high. EV's EA1 surprise with beats
# scaled by 0.5 + q, q = the cross-sectional percentile of the distance to the 252-session
# high (log total-return price minus its 252-session max) at the close before the release;
# misses unchanged. Linear decay over h, the EA1 grid.


def high_tilt(s: np.ndarray, q: np.ndarray) -> np.ndarray:
    """Beats (``s`` > 0) scaled by 0.5 + ``q`` (NaN q -> 0.5); misses unchanged."""
    q = np.where(np.isfinite(q), q, 0.5)
    return np.where(s > 0, s * (0.5 + q), s)


def _ea1_hi(p, c, h):
    from veyra.research import ops

    def f():
        s = EE.surprise_panel(p)
        near = p.logp - ops.ts_max(p.logp, 252, 126)
        q = ops.delay(ops.cs_rank(near, c.univ) + 0.5, 1)
        return high_tilt(s, q)

    ev = C.cached(p, "ea1_hi52_v1", f)
    return E.bars(p, E.decay(ev, int(h)))


C.register(
    "EA1x4.8", "ea_surprise_high",
    "EA1 consensus EPS surprise at the release with beats scaled by 0.5 + q, q = percentile of "
    "nearness to the 52-week high at the prior close (misses unchanged); linear decay over h "
    "sessions (catalogue section 4, interaction 8)",
    "h", (20, 40, 80), 40, _ea1_hi, horizon="1m",
)  # fmt: skip
