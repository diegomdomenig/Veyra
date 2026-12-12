"""Supply-chain relationship alphas (family B, idea B6: Cohen-Frazzini customer momentum and
upstream/downstream propagation generally).

**Graph.** The stored ``customer`` graph (10%-customer disclosures) gives about two universe
names a day with a peer, too sparse to trade. ``_supply_build`` reads every 10-K (items 1, 1A,
7) and 10-Q (MD&A, risk factors) section of the ``filing_text`` dataset and keeps mentions of
other universe companies in sentences about customers, suppliers, partners and competitors,
point in time (a filing is known from its acceptance session). Monthly snapshots hold every
pair named in a filing known in the last 15 months, weighted by the number of filings naming
it. Relations:

- ``sc``: supplier -> customer (the filer names a customer, or the filer names a supplier,
  reversed): a supplier's peers are its customers. ~1,280 edges a day in-sample, ~455
  universe names with at least one customer in the universe.
- ``cs``: its transpose (a customer's peers are its suppliers), ~405 names.
- ``part``: partners (alliance, collaboration, joint venture, co-promotion), symmetric.
- ``tp``: all trading partners, the union of ``sc``, ``cs`` and ``part``.

Suffix ``x`` keeps only cross-industry edges (different 2-digit SIC), the Cohen-Frazzini
setting where the link is not already priced through the industry.

The builder must have been run (``uv run python -m veyra.research.alphas.rx._supply_build``
for the text scan, then ``_supply_build.build_snapshots()``); the snapshots live in
``data/research/rx_supply``.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research import relations as R
from veyra.research.alphas.base import alpha
from veyra.research.alphas.rx import _supply_build as B


def _filter(G: R.Graph, p, cross: bool) -> R.Graph:
    segs = []
    for s in G.segments:
        a, b = p.sic2[s.row0, s.src], p.sic2[s.row0, s.dst]
        k = (a != b) if cross else (a == b)
        segs.append(R.Segment(s.row0, s.row1, s.src[k], s.dst[k], s.w[k]))
    return R.Graph(G.name + ("x" if cross else "s"), G.N, segs)


def _union(gs: list[R.Graph], name: str) -> R.Graph:
    """Union of graphs (weights added), segment boundaries merged."""
    N = gs[0].N
    bounds = sorted({r for g in gs for s in g.segments for r in (s.row0, s.row1)})
    segs = []
    for r0, r1 in zip(bounds[:-1], bounds[1:], strict=False):
        parts = [s for g in gs for s in g.segments if s.row0 <= r0 and r1 <= s.row1]
        if not parts:
            continue
        src = np.concatenate([s.src for s in parts])
        dst = np.concatenate([s.dst for s in parts])
        w = np.concatenate([s.w for s in parts])
        u, inv = np.unique(src.astype(np.int64) * N + dst, return_inverse=True)
        segs.append(R.Segment(r0, r1, u // N, u % N, np.bincount(inv, weights=w)))
    return R.Graph(name, N, segs)


def graph(p, c, kind: str) -> R.Graph:
    """Supply-chain graph ``kind`` (cached on the context): sc, cs, part, part39 (39-month
    window), tp, sib (co-suppliers: suppliers of a common customer), cocust (co-customers of
    a common supplier), comp (competitors named in the same filing sentences, a by-product);
    an ``x`` suffix keeps cross-industry edges only."""

    def f():
        if kind.endswith("x"):
            return _filter(graph(p, c, kind[:-1]), p, cross=True)
        if kind == "sc":
            e = pl.read_parquet(B.OUT / "snap_sc.parquet")
            return R.from_edges(p, e, "sc", k=None, max_age_days=60)
        if kind == "cs":
            return graph(p, c, "sc").transpose("cs")
        if kind in ("part", "part39", "comp"):
            e = pl.read_parquet(B.OUT / f"snap_{kind}.parquet")
            return R.from_edges(p, e, kind, k=None, max_age_days=60).symmetric(kind)
        if kind in ("sib", "cocust"):
            e = pl.read_parquet(B.OUT / f"snap_{kind}.parquet")
            return R.from_edges(p, e, kind, k=None, max_age_days=60)
        if kind == "tp":
            return _union([graph(p, c, "sc"), graph(p, c, "cs"), graph(p, c, "part")], "tp")
        raise ValueError(kind)

    return c.get(f"rx_supply_graph_{kind}", f)


def peer_rel(p, c, kind: str) -> np.ndarray:
    """Mean industry-relative daily log return of each name's peers in ``kind``."""
    return c.get(f"rx_supply_pmrel_{kind}", lambda: R.peer_mean(graph(p, c, kind), c.rel_lr))


def has_peers(p, c, kind: str) -> np.ndarray:
    """(T, N) True where the name has at least one peer in ``kind`` with a return today."""
    return c.get(f"rx_supply_has_{kind}", lambda: R.peer_count(graph(p, c, kind), c.lr) > 0)


def _masked_ewm(p, c, kind: str, hl: float) -> np.ndarray:
    x = ops.ewm(np.nan_to_num(peer_rel(p, c, kind)) * has_peers(p, c, kind), hl)
    return np.where(has_peers(p, c, kind), x, np.nan)


# --------------------------------------------------------------------------- alphas


@alpha(
    "rx_supply_cust_1d", "B", "B6",
    "Supply chain from filing text (sc): customers' industry-relative return today -> "
    "supplier tomorrow (1-day upstream propagation)",
    horizon="1d",
)  # fmt: skip
def rx_supply_cust_1d(p, c):
    return peer_rel(p, c, "sc")


@alpha(
    "rx_supply_tp_1d", "B", "B6",
    "All trading partners named in filings (customers, suppliers, partners): their "
    "industry-relative return today -> the name tomorrow (1-day propagation)",
    horizon="1d",
)  # fmt: skip
def rx_supply_tp_1d(p, c):
    return peer_rel(p, c, "tp")


@alpha(
    "rx_supply_supp_ewm10", "B", "B6",
    "Suppliers named in filings (cs): EWM (halflife 10) of their industry-relative daily "
    "return -> customer (downstream propagation, 1-4 weeks)",
    horizon="2w",
)  # fmt: skip
def rx_supply_supp_ewm10(p, c):
    return _masked_ewm(p, c, "cs", 10)


@alpha(
    "rx_supply_part_mom63", "B", "B6",
    "Partners named in filings (alliances, collaborations, JVs): their 63-session return "
    "-> the name (slow partner momentum)",
    horizon="1m",
)  # fmt: skip
def rx_supply_part_mom63(p, c):
    return R.peer_mean(graph(p, c, "part"), ops.ts_sum(c.lr, 63))


def _spread1(p, c, kind: str) -> np.ndarray:
    """Minus the 1-day own-minus-peer log return spread (reversion of the link)."""
    return -R.peer_spread(c.lr, graph(p, c, kind), 1)


@alpha(
    "rx_supply_custx_1d", "B", "B6",
    "Cross-industry customers named in filings (scx): their log return today -> supplier "
    "tomorrow (1-day upstream propagation, links outside the industry)",
    horizon="1d",
)  # fmt: skip
def rx_supply_custx_1d(p, c):
    return R.peer_mean(graph(p, c, "scx"), c.lr)


@alpha(
    "rx_supply_sib_1d", "B", "B6",
    "Co-suppliers (suppliers of a common customer, from filings): their industry-relative "
    "return today -> the name tomorrow (1-day propagation)",
    horizon="1d",
)  # fmt: skip
def rx_supply_sib_1d(p, c):
    return peer_rel(p, c, "sib")


@alpha(
    "rx_supply_part_1d", "B", "B6",
    "Partners named in filings (alliances, collaborations, JVs): their log return today -> "
    "the name tomorrow (1-day propagation)",
    horizon="1d",
)  # fmt: skip
def rx_supply_part_1d(p, c):
    return R.peer_mean(graph(p, c, "part"), c.lr)


@alpha(
    "rx_supply_part_ewm10", "B", "B6",
    "Partners named in filings: EWM (halflife 10) of their industry-relative daily return, "
    "only while the name has partners (propagation over 1-3 weeks)",
    horizon="2w",
)  # fmt: skip
def rx_supply_part_ewm10(p, c):
    return _masked_ewm(p, c, "part", 10)


@alpha(
    "rx_supply_cust_sprev1", "B", "B6",
    "Supplier vs its customers named in filings (sc): minus today's own-minus-customers "
    "log return spread (1-day reversion of the supply-chain spread)",
    horizon="1d",
)  # fmt: skip
def rx_supply_cust_sprev1(p, c):
    return _spread1(p, c, "sc")


@alpha(
    "rx_supply_sib_sprev1", "B", "B6",
    "Name vs its co-suppliers (suppliers of a common customer, from filings): minus today's "
    "own-minus-peers log return spread (1-day reversion)",
    horizon="1d",
)  # fmt: skip
def rx_supply_sib_sprev1(p, c):
    return _spread1(p, c, "sib")


@alpha(
    "rx_supply_cocust_sprev1", "B", "B6",
    "Name vs its co-customers (customers of a common supplier, from filings): minus today's "
    "own-minus-peers log return spread (1-day reversion)",
    horizon="1d",
)  # fmt: skip
def rx_supply_cocust_sprev1(p, c):
    return _spread1(p, c, "cocust")


@alpha(
    "rx_supply_comptext_sprev1", "B", "B5",
    "Competitors named in the same filing sentences (by-product of the supply-chain text "
    "scan): minus today's own-minus-competitors log return spread (1-day reversion)",
    horizon="1d",
)  # fmt: skip
def rx_supply_comptext_sprev1(p, c):
    return _spread1(p, c, "comp")


@alpha(
    "rx_supply_part39_mom63", "B", "B6",
    "Partners named in filings over the last 39 months (denser graph): their 63-session log "
    "return -> the name (slow partner momentum)",
    horizon="1m",
)  # fmt: skip
def rx_supply_part39_mom63(p, c):
    return R.peer_mean(graph(p, c, "part39"), ops.ts_sum(c.lr, 63))


def _rank_mean(p, c, xs: list[np.ndarray]) -> np.ndarray:
    """Mean of cross-sectional ranks over the inputs with data (NaN where none has)."""
    rs = np.stack([ops.cs_rank(x, c.univ & np.isfinite(x)) for x in xs])
    with np.errstate(invalid="ignore"):
        return np.nanmean(rs, axis=0)


@alpha(
    "rx_supply_prop1d_combo", "B", "B6",
    "1-day propagation over four filing-text links: mean rank of today's return of "
    "cross-industry customers, co-suppliers, partners and co-customers -> the name tomorrow",
    horizon="1d",
)  # fmt: skip
def rx_supply_prop1d_combo(p, c):
    return _rank_mean(p, c, [
        R.peer_mean(graph(p, c, "scx"), c.lr), peer_rel(p, c, "sib"),
        R.peer_mean(graph(p, c, "part"), c.lr), peer_rel(p, c, "cocust"),
    ])  # fmt: skip
