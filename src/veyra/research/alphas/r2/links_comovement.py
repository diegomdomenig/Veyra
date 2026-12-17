"""Round-2 alphas from the links_comovement catalogue (docs/alpha_research/ideas/links_comovement.md).

LC59 ``corr_without_link_revert``: two stocks that co-move strongly with no economic link
are tied by flows (same baskets, same owners), so a gap between them is noise and closes
within days.

Price-only pilot (2026-12-16): the link graphs the catalogue names (TNIC, SIM, COMP, TP,
news co-mentions) are being rebuilt (decision 6) and were out of scope, so "no link" is
read as "not in the stock's SIC2 industry", the one link available from the panel. The
contrast set is the correlated peers inside the SIC2.

Timing (decision 1): everything from daily bars is delayed one session (row t uses closes
to t-1); the ``_1530`` variants add the close-of-(t-1) -> 15:30 return of t from the
snapshot for the stock and its peers. The correlation graph is rebuilt every 21 sessions on
returns to t-1.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops, relations
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import Panel

EVERY = 21  # sessions between correlation-graph rebuilds
CAND = 20  # correlation candidates per stock
K = 10  # peers kept per set
MIN_PEERS = 3


def _beta(c: Ctx) -> np.ndarray:
    """Shrunk 252-session beta, known at the close of t (use delayed)."""
    return 0.7 * c.beta + 0.3


def _e(c: Ctx) -> np.ndarray:
    """Market-residual log return of session t (full day; use delayed). float32 to keep the
    evaluation process small (the shared panels already take most of the memory)."""
    return c.get("lc_e", lambda: (c.lr - _beta(c) * np.log1p(c.mkt)[:, None]).astype(np.float32))


def _sig(c: Ctx) -> np.ndarray:
    """63-session std of e to t-1 (row t)."""
    return c.get("lc_sig_d", lambda: ops.delay(ops.ts_std(_e(c), 63, 40), 1).astype(np.float32))


def _u(c: Ctx) -> np.ndarray:
    """Standardised residual return of t-1 at row t."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(ops.delay(_e(c), 1) / _sig(c), -5, 5).astype(np.float32)

    return c.get("lc_u_d", f)


def _u1530(c: Ctx) -> np.ndarray:
    """Standardised residual return from the close of t-1 to 15:30 of t (row t)."""

    def f():
        x = np.log1p(c.r_1530)
        m = np.where(c.univ & np.isfinite(x), x, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            mk = np.nanmean(m, axis=1)
            e = x - ops.delay(_beta(c), 1) * mk[:, None]
            return np.clip(e / _sig(c), -5, 5).astype(np.float32)

    return c.get("lc_u1530", f)


def _S(c: Ctx, w: int) -> np.ndarray:
    """Sum of u over the w sessions ending at t-1."""
    return ops.ts_sum(_u(c), w, max(1, w - 1))  # cheap: not cached


def _graphs(p: Panel, c: Ctx) -> dict[str, relations.Graph]:
    """Correlation candidates (top 20 on residual returns to t-1, rebuilt every 21
    sessions), split into twins outside the SIC2 and correlated peers inside it."""
    key = "lc_graphs"
    if key not in c._cache:
        ed = ops.delay(_e(c), 1)
        start = max(c.start_row - 1, 0)
        G = relations.corr_graph(p, ed, window=252, k=CAND, every=EVERY, min_obs=200,
                                 start_row=start, name="lc_corr20")  # fmt: skip
        sic = c.sic
        twins = relations.topk_graph(relations.same_group(G, sic, same=False), K, "lc_twins")
        linked = relations.topk_graph(relations.same_group(G, sic, same=True), K, "lc_linked")
        allk = relations.topk_graph(G, K, "lc_all10")
        c._cache[key] = {"twins": twins, "linked": linked, "all": allk}
    return c._cache[key]


def _pm(p: Panel, c: Ctx, g: str, X: np.ndarray, tag: str = "") -> np.ndarray:
    """Peer mean over graph ``g`` (not cached: a peer mean takes seconds, a cached (T, N)
    array stays in memory for the whole evaluation run)."""
    return relations.peer_mean(_graphs(p, c)[g], X, min_peers=MIN_PEERS)


def _gap(p: Panel, c: Ctx, g: str, w: int, with1530: bool = False) -> np.ndarray:
    """Minus (own move - peer move) over w sessions to t-1, optionally plus today's partial."""
    own = _S(c, w)
    tag = f"S{w}"
    if with1530:
        own = own + _u1530(c)
        tag += "_1530"
        X = own
    else:
        X = own
    return -(own - _pm(p, c, g, X, tag))


def _shock_recent(c: Ctx) -> np.ndarray:
    """True where the stock had its own SHOCK (|e| > 3 sigma and dollar volume > 2x its
    63-session mean) in one of the 5 sessions to t-1."""

    def f():
        e = _e(c)
        sig = ops.ts_std(e, 63, 40)
        adv = ops.delay(c.dv_mean(63), 1)
        with np.errstate(invalid="ignore"):
            sh = (np.abs(e) > 3 * sig) & (c.p.dv > 2 * adv)
        sh = ops.delay(sh.astype(np.float64), 1)
        return ops.ts_sum(np.nan_to_num(sh), 5, 1) > 0

    return f()


H = "1w"
D = "LC59"


# ---- the thesis: pure-flow twins (correlated peers outside the SIC2)
@alpha("r2_lc59_flow_twin_rev__w3", "LC", D,
       "Minus own 3-session residual move vs its non-SIC2 correlation twins, bars to t-1",
       horizon=H)  # fmt: skip
def flow_twin_w3(p, c):
    return _gap(p, c, "twins", 3)


@alpha("r2_lc59_flow_twin_rev__w1", "LC", D,
       "Minus own 1-session residual move vs its non-SIC2 correlation twins, bars to t-1",
       horizon="1d")  # fmt: skip
def flow_twin_w1(p, c):
    return _gap(p, c, "twins", 1)


@alpha("r2_lc59_flow_twin_rev__w5", "LC", D,
       "Minus own 5-session residual move vs its non-SIC2 correlation twins, bars to t-1",
       horizon=H)  # fmt: skip
def flow_twin_w5(p, c):
    return _gap(p, c, "twins", 5)


@alpha("r2_lc59_flow_twin_rev__w3_1530", "LC", D,
       "As w3, plus today's close(t-1)->15:30 residual move for the stock and its twins",
       horizon=H)  # fmt: skip
def flow_twin_w3_1530(p, c):
    return _gap(p, c, "twins", 3, with1530=True)


@alpha(
    "r2_lc59_flow_twin_rev__d1530",
    "LC",
    D,
    "Minus today's close(t-1)->15:30 residual move vs the twins' same move",
    horizon="1d",
)
def flow_twin_d1530(p, c):
    x = _u1530(c)
    return -(x - _pm(p, c, "twins", x, "u1530"))


@alpha("r2_lc59_flow_twin_rev__w3_exj", "LC", D,
       "As w3, NaN for 5 sessions after the stock's own volume-confirmed 3-sigma shock",
       horizon=H)  # fmt: skip
def flow_twin_w3_exj(p, c):
    s = _gap(p, c, "twins", 3)
    return np.where(_shock_recent(c), np.nan, s)


@alpha("r2_lc59_flow_twin_catchup__w3", "LC", D,
       "Twins' 3-session move orthogonalised on own 3-session move (the peer half only)",
       horizon=H)  # fmt: skip
def flow_twin_catchup_w3(p, c):
    pm = _pm(p, c, "twins", _S(c, 3), "S3")
    return relations.cs_resid(pm, [_S(c, 3)], c.univ)


# ---- contrasts
@alpha("r2_lc59_linked_corr_rev__w3", "LC", D,
       "Contrast: minus own 3-session residual move vs correlated peers inside its SIC2",
       horizon=H)  # fmt: skip
def linked_corr_w3(p, c):
    return _gap(p, c, "linked", 3)


@alpha("r2_lc59_own_rev_ctrl__w3", "LC", D,
       "Control: minus own 3-session standardised residual move (no peers), same timing",
       horizon=H)  # fmt: skip
def own_rev_ctrl_w3(p, c):
    return -_S(c, 3)
