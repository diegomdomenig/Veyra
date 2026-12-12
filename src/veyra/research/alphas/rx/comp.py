"""Competitor-graph relationship alphas (family B; report ``reports/relations/comp.md``).

The graph: firm i -> j when i's latest 10-K (Item 1 business or Item 1A risk factors) names j
in a competition context (a sentence about competition, the list that follows one, or the
"Competition" subsection), matched to our securities by name; see ``_comp_build``. Edges
are known from the 10-K's acceptance session and dropped 450 days after it. ``mut`` keeps
pairs that name each other, ``sym`` the union of both directions.

Returns are market-residual log returns, ``lr - beta * log(1 + mkt)`` (252-session beta).
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research import relations as R
from veyra.research.alphas.base import alpha


def _res(c) -> np.ndarray:
    return c.get("rx_comp_res", lambda: c.lr - c.beta * np.log1p(c.mkt)[:, None])


def _graph(p, c, kind: str = "comp") -> R.Graph:
    """``comp`` (i names j), ``sym``, ``mut`` (both name each other), ``xsic`` (comp edges
    across 2-digit SICs), ``any`` (any universe firm named anywhere in Item 1 / 1A)."""
    from veyra.research.alphas.rx import _comp_build as b

    def base():
        return R.from_edges(p, b.snapshots(b.edges("comp")), "comp", k=None, max_age_days=10)

    def f():
        if kind == "comp":
            return base()
        if kind == "sym":
            return _graph(p, c, "comp").symmetric("comp_sym")
        if kind == "mut":
            S = b.mutual(b.snapshots(b.edges("comp")))
            return R.from_edges(p, S, "comp_mut", k=None, max_age_days=10)
        if kind == "any":
            return R.from_edges(p, b.snapshots(b.edges("any")), "any", k=None, max_age_days=10)
        if kind == "xsic":  # named competitors in another 2-digit SIC (at the segment start)
            g, sic = _graph(p, c, "comp"), c.sic
            segs = []
            for s in g.segments:
                m = sic[s.row0, s.src] != sic[s.row0, s.dst]
                segs.append(R.Segment(s.row0, s.row1, s.src[m], s.dst[m], s.w[m]))
            return R.Graph("comp_xsic", g.N, segs)
        raise ValueError(kind)

    return c.get(f"rx_comp_graph_{kind}", f)


def _peer(p, c, kind: str, w: int) -> np.ndarray:
    return c.get(f"rx_comp_peer_{kind}_{w}",
                 lambda: R.peer_mean(_graph(p, c, kind), ops.ts_sum(_res(c), w)))  # fmt: skip


@alpha(
    "rx_comp_leadlag_1d", "B", "B*",
    "Named-competitor graph (10-K): today's mean market-residual return of the firms i names "
    "as competitors (propagation, 1 day)",
    horizon="1d",
)  # fmt: skip
def rx_comp_leadlag_1d(p, c):
    return _peer(p, c, "comp", 1)


@alpha(
    "rx_comp_xsic_leadlag_1d", "B", "B*",
    "Named competitors in another 2-digit SIC (10-K): today's mean residual return of the "
    "cross-industry firms i names (propagation, 1 day)",
    horizon="1d",
)  # fmt: skip
def rx_comp_xsic_leadlag_1d(p, c):
    return _peer(p, c, "xsic", 1)


@alpha(
    "rx_comp_bad_leadlag_1d", "B", "B14",
    "Named-competitor graph (10-K): today's mean of min(residual return, 0) of i's named "
    "competitors (bad-news contagion, 1 day)",
    horizon="1d",
)  # fmt: skip
def rx_comp_bad_leadlag_1d(p, c):
    return R.peer_mean(_graph(p, c, "comp"), np.minimum(_res(c), 0.0))


@alpha(
    "rx_comp_spread_1d", "B", "B*",
    "Named-competitor graph (10-K): mean residual return of i's named competitors minus i's "
    "own, today (reversion of the gap, 1 day)",
    horizon="1d",
)  # fmt: skip
def rx_comp_spread_1d(p, c):
    return _peer(p, c, "comp", 1) - _res(c)


@alpha(
    "rx_comp_any_leadlag_1d", "B", "B*",
    "Any-mention graph (contrast; every universe firm named in i's 10-K Item 1/1A): today's "
    "mean residual return of the named firms (propagation, 1 day)",
    horizon="1d",
)  # fmt: skip
def rx_comp_any_leadlag_1d(p, c):
    return _peer(p, c, "any", 1)


@alpha(
    "rx_comp_any_mom_12_1", "B", "B5",
    "Any-mention graph (contrast): 12-1 month residual return of the firms named anywhere "
    "in i's 10-K Item 1/1A (slow propagation)",
    horizon="1m",
)  # fmt: skip
def rx_comp_any_mom_12_1(p, c):
    return _peer(p, c, "any", 252) - _peer(p, c, "any", 21)


@alpha(
    "rx_comp_mut_mom_6m", "B", "B5",
    "Mutual named competitors (10-K): 126-session mean residual return of the firms that i "
    "names and that name i (slow propagation)",
    horizon="1m",
)  # fmt: skip
def rx_comp_mut_mom_6m(p, c):
    return _peer(p, c, "mut", 126)


@alpha(
    "rx_comp_sym_mom_12_1", "B", "B5",
    "Named-competitor graph, both directions (10-K): mean residual return of i's competitors "
    "over 12 months skipping the last month (slow propagation)",
    horizon="1m",
)  # fmt: skip
def rx_comp_sym_mom_12_1(p, c):
    return _peer(p, c, "sym", 252) - _peer(p, c, "sym", 21)


def _xown(p, c, x: np.ndarray) -> np.ndarray:
    """x without the part explained by own 12-1 momentum (per-session cross-sectional OLS)."""
    lr = c.lr
    own = ops.ts_sum(lr, 252) - ops.ts_sum(lr, 21)
    return R.cs_resid(c.rank(x), [c.rank(own)], c.univ & np.isfinite(x))


@alpha(
    "rx_comp_sym_mom_12_1_xown", "B", "B5",
    "Named-competitor graph, both directions (10-K): competitors' 12-1 month residual return, "
    "orthogonalised to own 12-1 momentum each session",
    horizon="1m",
)  # fmt: skip
def rx_comp_sym_mom_12_1_xown(p, c):
    return _xown(p, c, _peer(p, c, "sym", 252) - _peer(p, c, "sym", 21))
