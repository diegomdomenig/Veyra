"""EV group, more earnings ideas (docs/daily_ideas/fundamental_alt.md: EA6, EA9, EA10,
EA14).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank. Event tables and dating: ``_ev_earn``;
announcement sessions for EA9 are the 8-K / Benzinga union (``rx._event_build.ea_any``).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_earn as R
from veyra.research.alphas.dx import _ev_filing as F


def _ea(c):
    from veyra.research.alphas.rx import _event_build as EB

    return EB.ea_any(c)


# ---------------------------------------------------------------------------- EA6


def _ea6(p, c, cap):
    s = E.cached(p, f"ea6_streak_c{cap}_v1", lambda: R.streak_panel(p, int(cap)))
    return E.bars(p, E.decay(s, 40))


E.register(
    "EA6", "ea_streak",
    "Consensus EPS surprise (as EA1) times 1 + the length of the run of same-sign surprises "
    "before it (at most `cap`), linear decay over 40 sessions",
    "cap", (2, 4, 8), 4, _ea6, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA10


def _ea10(p, c, h):
    def f():
        s = R.surprise_panel(p)
        per = F.form_panel(p, ["10-K", "10-Q"]) > 0
        # the periodic report known the release's session or the one before (a report the
        # session after is not known at the release's close, so it is not used)
        same = per | np.r_[np.zeros((1, p.N), bool), per[:-1]]
        return np.where(same, 1.5, 1.0) * s

    s = E.cached(p, "ea10_conc_v1", f)
    return E.bars(p, E.decay(s, int(h)))


E.register(
    "EA10", "ea_concurrent_filing",
    "Consensus EPS surprise (as EA1) x 1.5 when the 10-Q/10-K was known the same session as "
    "the release or the one before (concurrent filing), linear decay over h sessions",
    "h", (20, 40, 80), 40, _ea10, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA14


def _ea14(p, c, h):
    def f():
        at = c.fund("assets")
        with np.errstate(invalid="ignore", divide="ignore"):
            acc = np.where(at > 0, (c.fund("net_income_ttm") - c.fund("cfo_ttm")) / at, np.nan)
        pct = ops.cs_rank(acc, c.univ) + 0.5
        return R.penny_panel(p, pct)

    s = E.cached(p, "ea14_penny_v1", f)
    return E.bars(p, E.box(s, int(h)))


E.register(
    "EA14", "penny_beat_quality",
    "Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, "
    "+1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the "
    "last h sessions",
    "h", (126, 252, 504), 252, _ea14, horizon="6m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EA9


def _ea9(p, c, top):
    def f():
        from veyra.research.alphas.dx._ev_earn import expected_rows

        ea = _ea(c)
        exp = expected_rows(ea, p).astype(np.float64)
        T = exp.shape[0]
        pre = np.zeros_like(exp)  # rows t with an expected date in [t+1, t+5]
        for k in range(1, 6):
            pre[: T - k] += exp[k:]
        e = (np.nan_to_num(ea) > 0).astype(np.float64)
        post = E.box(e, 5) > 0  # rows t with a release in [t-4, t]
        return np.stack([(pre > 0).astype(np.float64), post.astype(np.float64)])

    w = E.cached(p, "ea9_windows_v1", f)
    r12 = ops.ts_sum(c.lr, 252)
    pct = ops.cs_rank(r12, c.univ) + 0.5
    win = pct >= 1 - top / 100
    s = np.where(win & (w[0] > 0), 1.0, 0.0) - np.where(win & (w[1] > 0), 1.0, 0.0)
    return E.bars(p, s)


E.register(
    "EA9", "ea_winner_runup",
    "Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 "
    "sessions before the expected release date, -1 in the 5 sessions from the release",
    "top", (2.5, 5, 10), 5, _ea9, horizon="1w",
)  # fmt: skip
