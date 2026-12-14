"""EV group, analyst ideas beyond AN1 (docs/daily_ideas/fundamental_alt.md, section AN: AN2,
AN3, AN4), from the parsed analyst headlines of the intraday round (structured fields only;
headline text is never read). Placement by the 15:30 rule on the New York publication time.

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_news as N

# ---------------------------------------------------------------------------- AN2


def _an2(p, c, w):
    pt = E.cached(p, "an2_pt_v2", lambda: N.pt_change_panels(p))
    s, n = E.box(pt[0], int(w)), E.box(pt[1], int(w))
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n > 0, s / n, np.nan)
    own = np.nan_to_num(ops.ts_sum(c.lr, int(w)))
    return E.bars(p, np.where(n > 0, m - own, 0.0))


E.register(
    "AN2", "pt_rev_mom",
    "Price-target revision momentum: mean log(new / old target) over target changes in the "
    "last w sessions minus the stock's own w-session log return (0 without changes)",
    "w", (10, 21, 42), 21, _an2, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- AN3


def _an3(p, c, lag):
    cov = E.cached(p, "an3_cov_v1", lambda: N.coverage_panel(p))
    return E.bars(p, cov - ops.delay(cov, int(lag)))


E.register(
    "AN3", "coverage_change",
    "Change in the number of distinct brokers with an analyst headline on the name in the "
    "trailing 252 sessions, over `lag` sessions",
    "lag", (63, 126, 252), 126, _an3, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- AN4


def _an4(p, c, age):
    tp = E.cached(p, f"an4_tp_a{age}_v2", lambda: N.target_panels(p, p.split, int(age)))
    s, n = tp[0], tp[1]
    cum = np.cumprod(np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0), axis=0)
    px = p.close.astype(np.float64) / cum
    with np.errstate(invalid="ignore", divide="ignore"):
        imp = np.where((n >= 1) & (px > 0), (s / n) / px - 1, np.nan)
    imp = np.clip(imp, -0.9, 3.0)
    return E.bars(p, np.where(np.isfinite(imp), imp, np.nan))


E.register(
    "AN4", "pt_implied_ret",
    "Target-implied return: mean of each broker's latest price target (at most `age` "
    "sessions old, split-adjusted) over the close, minus 1; names without a live target are "
    "left out",
    "age", (126, 252, 504), 252, _an4, horizon="2m",
)  # fmt: skip
