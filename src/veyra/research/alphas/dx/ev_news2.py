"""EV group, news ideas beyond the shortlist (docs/daily_ideas/fundamental_alt.md, section
NW: NW3, NW4, NW5, NW9). Jev scores from the existing cache only (no LLM calls).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables and dating: ``_ev_news``.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_news as N
from veyra.research.alphas.dx.ev_news import _resid

# ---------------------------------------------------------------------------- NW4


def _nw4(p, c, w):
    sp = E.cached(p, "nw4_sent_v1", lambda: N.sentiment_panels(p))
    s, n = E.box(sp[0], int(w)), E.box(sp[1], int(w))
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n > 0, s / n, 0.0)
    m = E.bars(p, m)
    ret = ops.ts_sum(c.lr, int(w))
    rk = ops.cs_rank(ret, c.univ)
    mask = c.univ & np.isfinite(rk)
    out = ops.cs_neutralize(np.where(mask, m, np.nan), [rk], mask)
    return out


E.register(
    "NW4", "news_sent_mom",
    "Mean Jev sentiment (P(positive) - P(negative)) of articles with materiality >= 2 over "
    "the last w sessions (0 without such articles), residualised each session on the rank "
    "of the w-session return",
    "w", (21, 63, 126), 63, _nw4, horizon="2m",
)  # fmt: skip


def _nw4b(p, c, w):
    sp = E.cached(p, "nw4_sent_v1", lambda: N.sentiment_panels(p))
    s, n = E.box(sp[0], int(w)), E.box(sp[1], int(w))
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n > 0, s / n, 0.0)
    m = E.bars(p, m)
    rk = ops.cs_rank(ops.ts_sum(c.lr, int(w)), c.univ)
    return E.resid_events(m, rk, c.univ)


# NW4b: NW4 rebuilt after its evaluation showed the construction flaw (the whole-universe
# residual made names without news a dense bet on the w-session return rank). Same idea and
# grid; the return part is removed on names with news only.
E.register(
    "NW4b", "news_sent_mom_ev",
    "NW4 with the w-session-return part removed on names with material news only (others 0): "
    "mean Jev sentiment of articles with materiality >= 2 over the last w sessions",
    "w", (21, 63, 126), 63, _nw4b, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- NW9


def _nw9(p, c, h):
    g = E.cached(p, "nw9_guide_v1", lambda: N.guidance_panel(p))
    return E.bars(p, E.decay(g, int(h)))


E.register(
    "NW9", "guide_own_drift",
    "Own guidance news: Jev guidance-category articles scored by the mean of direction "
    "(P(up) - P(down)) and centred surprise, from the known session, linear decay over h "
    "sessions",
    "h", (10, 20, 40), 20, _nw9, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- NW3


def _nw3(p, c, n):
    nv = E.cached(p, "nw3_nov_v1", lambda: N.novelty_panels(p))
    cnt, new = nv[0], nv[1]
    r = _resid(c)
    stale = (cnt >= n) & (new < 0.5 * cnt)
    return E.bars(p, np.nan_to_num(np.where(stale, -r, 0.0)))


E.register(
    "NW3", "jev_stale_fade",
    "Fade stale-news moves: minus the market-model residual on sessions with at least n "
    "articles known and fewer than half of them new information by Jev's novelty answer "
    "(all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day)",
    "n", (1, 2, 3), 1, _nw3, horizon="1w",
)  # fmt: skip


# ---------------------------------------------------------------------------- NW5


def _nw5(p, c, w):
    x = E.cached(p, "nw1_flow_v1", lambda: N.news_drift_panel(p))
    news = E.bars(p, E.box(x, int(w)))
    ret = ops.ts_sum(_resid(c), int(w))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        a = ops.cs_rank(news, c.univ)
        b = ops.cs_rank(ret, c.univ)
    return a - b


E.register(
    "NW5", "news_price_divergence",
    "News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 "
    "flow) minus the rank of the w-session market-model residual return",
    "w", (5, 10, 20), 10, _nw5, horizon="2w",
)  # fmt: skip
