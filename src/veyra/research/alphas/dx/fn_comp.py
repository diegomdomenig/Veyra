"""Daily ideas, group FN: competition centrality (market_relations.md L7). Grid fixed in
``GRID`` before evaluation (see ``fn_fund``).

The named-competitor graph is the one the rx round built from 10-K Items 1 and 1A
(``rx/_comp_build``): firm j -> i when j's 10-K names i in a competition context, known from
the 10-K's acceptance session. Each filer keeps the edges of its latest 10-K until they are
``max_age_days`` old (weekly snapshots, ``relations.per_source_snapshots``); both ends must
be universe members that session. The score is log(1 + in-degree): the number of member
firms whose latest 10-K names i as a competitor. Size and industry are left to the
evaluator's default neutralisation (industry + style, which includes size).
"""

from __future__ import annotations

import numpy as np

from veyra.research import relations as R
from veyra.research.alphas.dx import _fn_data as D

GRID: dict[str, dict] = {
    # L7: days a filer's 10-K edges stay in the graph
    "competition_centrality": {"param": "a", "values": (225, 450, 900), "base": 450},
}


def _indegree(p, c, max_age: int) -> np.ndarray:
    from veyra.research.alphas.rx import _comp_build as b

    def f():
        g = R.from_edges(p, b.snapshots(b.edges("comp"), max_age_days=max_age), "comp",
                         k=None, max_age_days=10)  # fmt: skip
        deg = g.transpose().degree(p.T).astype(np.float64)
        return deg

    return D.cached(p, f"comp_indegree_a{max_age}", f)


def competition_centrality(p, c, a: int) -> np.ndarray:
    deg = _indegree(p, c, a)
    return np.where(c.univ, np.log1p(deg), np.nan)


D.register(
    GRID, "L7", "competition_centrality",
    "Competition centrality: log(1 + number of member firms whose latest 10-K (edges kept a "
    "days) names the firm as a competitor)",
    "3-12m", competition_centrality,
)  # fmt: skip
