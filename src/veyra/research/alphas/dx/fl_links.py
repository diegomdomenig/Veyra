"""Link daily-idea alphas (docs/daily_ideas/market_relations.md, theme L).

- L6 ``two_hop_peers``: peers of peers. From the top-10 business-description text graph
  (rx ``text_graph("bus")``), the two-hop graph A^2 with the first-order peers and the stock
  itself removed, cut to the 10 heaviest paths; signal = the two-hop peers' mean w-session
  SIC2-relative return, orthogonalised to the stock's own w- and 5-session returns and to
  its first-order peers' mean.

Return-day convention: the score on row t is the position held from close t to close t+1.
"""

from __future__ import annotations

import numpy as np
from scipy import sparse

from veyra.research import ops
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _fl_data as D

GRIDS: dict[str, dict] = {}


def two_hop(G, k: int = 10):
    """Graph of second-order neighbours of G (paths a->b->c weighted by the product of the
    edge weights, summed), first-order edges and self-loops removed, top ``k`` per source."""
    from veyra.research import relations as R

    segs = []
    N = G.N
    for s in G.segments:
        if s.src.size == 0:
            segs.append(s)
            continue
        A = sparse.csr_matrix((s.w.astype(float), (s.src, s.dst)), shape=(N, N))
        B = (A @ A).tocoo()
        src, dst, w = B.row, B.col, B.data
        key = src.astype(np.int64) * N + dst
        keep = (src != dst) & ~np.isin(key, s.src.astype(np.int64) * N + s.dst)
        segs.append(R.Segment(s.row0, s.row1, src[keep].astype(s.src.dtype),
                              dst[keep].astype(s.dst.dtype), w[keep]))  # fmt: skip
    return R.topk_graph(R.Graph(f"{G.name}_2hop", N, segs), k)


def _graphs(p):
    from veyra.research.alphas.rx import _sim_build as B

    g1 = D.memo(p, "text_bus_k10", lambda: B.text_graph(p, "bus", k=10))
    return g1, D.memo(p, "text_bus_k10_2hop", lambda: two_hop(g1, 10))


def _l6(p, c, w):
    def f():
        from veyra.research import relations as R

        g1, g2 = _graphs(p)
        x = ops.ts_sum(c.rel_lr, w)
        two = R.peer_mean(g2, x)
        one = R.peer_mean(g1, x)
        return R.cs_resid(two, [x, ops.ts_sum(c.lr, 5), one], c.univ)

    return c.get(f"fl_l6_{w}", lambda: D.cached(p, f"l6_{w}_{price_tag(p)}", f))


GRIDS["two_hop_peers"] = D.grid(
    "two_hop_peers", "L6",
    lambda w: "Two-hop business-text peers (A^2 minus first-order peers and self, top 10): "
    f"their mean {w}-session SIC2-relative return, orthogonalised to own w/5-session return "
    "and the first-order peers' mean",
    _l6, (63, 126, 252), 126, "w", horizon="1-3m")  # fmt: skip
