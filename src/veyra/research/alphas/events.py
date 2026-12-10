"""Family E: events from data on disk (docs/research_ideas.md section E)."""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha


@alpha(
    "div_month", "E", "E8",
    "Predicted ex-dividend in the next ~10 sessions (an ex-date about 3, 6, 9 or 12 months "
    "ago) and none in the last 40 sessions",
    horizon="2w",
)  # fmt: skip
def div_month(p, c):
    ex = np.where(np.isfinite(p.div), (p.div > 0).astype(np.float64), np.nan)
    ex = np.where(np.isfinite(p.ret), np.nan_to_num(ex), np.nan)
    # Rows t+1-L-2 .. t+10-L+2 for each quarter lag L: a 14-row window ending 12 rows
    # after t-L.
    win = ops.ts_sum(ex, 14, 1)
    pred = np.zeros(ex.shape)
    for lag in (63, 126, 189, 252):
        pred += np.nan_to_num(ops.delay(win, lag - 12))
    recent = np.nan_to_num(ops.ts_sum(ex, 40, 1))
    out = ((pred > 0) & (recent == 0)).astype(np.float64)
    return np.where(np.isfinite(p.ret), out, np.nan)
