"""Point-in-time firm graph (research_ideas.md §2.8): edges between universe securities.

One file per edge kind, ``data/clean/links/edges_<kind>.parquet``, with columns src_id,
dst_id, weight, period (end of the data window), known (first session a 15:30 decision can
use the edge), rank (1 = heaviest edge of the source in that period) and kind-specific
extras. Edges are directed rows; symmetric kinds list both directions. Nodes are every
security that was ever a universe member; ``graph.neighbors`` restricts both ends to the
members of the query session. Two lines of one company (shared CIK) are never linked.

Modules: ``news`` (Benzinga and Massive co-mentions), ``ownership`` (13F common ownership),
``hp`` (Hoberg-Phillips TNIC-3 and FIC), ``sic`` (SIC peers), ``customers`` (10-K major
customers, once sec-text has extracted them), ``graph`` (neighbour queries), ``validate``
(report), ``rdata`` (reader for the R file holding the gvkey-CIK bridge).
"""

from __future__ import annotations

import logging

log = logging.getLogger(__name__)

STEPS = ("sic", "news_bz", "news_massive", "tnic3", "fic", "own13f", "customer")


def build(steps: list[str] | tuple[str, ...] = STEPS) -> dict[str, int]:
    """Build the edge files of ``steps`` (each step rewrites its file; all are idempotent).
    Returns edge counts."""
    from veyra.links import customers, hp, news, ownership, sic

    out: dict[str, int] = {}
    for s in steps:
        if s == "sic":
            e = sic.build()
        elif s in ("news_bz", "news_massive"):
            e = news.build(s)
        elif s == "tnic3":
            e = hp.build_tnic()
        elif s == "fic":
            e = hp.build_fic()
        elif s == "own13f":
            e = ownership.build()
        elif s == "customer":
            e = customers.build()
        else:
            raise ValueError(f"unknown step {s}")
        out[s] = 0 if e is None else e.height
        log.info("links: %s done (%d edges)", s, out[s])
    return out
