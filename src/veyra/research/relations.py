"""Toolkit for relationship ("peer") alphas: point-in-time graphs on the panel, peer
aggregates, spread and mean-reversion transforms, and a fast screen with controls.

**Graphs.** A :class:`Graph` lays a relationship on the panel: for every session t, a set of
directed edges i -> j with weights (i's peer j). It is stored as segments of sessions over
which the edges do not change (a month, a quarter, a rebalance period), so a graph that is
rebuilt monthly costs ~100 small edge lists, not T dense N x N matrices. Builders:

- :func:`from_links` - an edge kind of the firm graph (``veyra.links``): ``sic``, ``tnic3``,
  ``fic``, ``news_bz``, ``news_massive``, ``own13f``, ``customer``, ``supplier``. Point in
  time: the latest period whose ``known`` session is on or before t, dropped when stale.
- :func:`from_edges` - any edge table with ``src_id, dst_id, weight, period, known`` (new
  relationship types: competitors named in filings, fundamental similarity, ...). By
  default each ``period`` is a full snapshot of the graph; with ``per_source=True`` each
  source keeps the edges of its own latest filing (10-K mentions, filed on different days).
- :func:`from_rows` - a graph rebuilt every ``every`` sessions by a function of the panel up
  to that session (statistical graphs: return correlation, cointegration, lead-lag).
  :func:`corr_graph` is the stock example; :func:`knn_edges` gives the nearest neighbours in
  a feature space (fundamental, macro-beta or style similarity).

Edges are always restricted to universe members of the session at both ends. Graphs combine
with :func:`union`, :func:`intersect`, :func:`filter_graph` (e.g. :func:`same_group` to keep
or drop same-industry edges) and :func:`topk_graph` (re-cut to each source's k heaviest).

**Aggregates and transforms.** :func:`peer_mean` (weighted mean of a panel over each name's
peers, re-normalised over the peers with data), :func:`peer_spread`, :func:`hedged_residual`
(rolling-beta-hedged own-minus-peer return), :func:`ts_zscore`, :func:`ou_sscore`, and
:func:`event_window` (a value summed over a name's event sessions in the last w rows).

**Screen.** :func:`screen` measures a raw signal in an in-sample window (``ex``, 2012-2021, by
default; ``is`` adds 2022-2023 and is logged as a confirmation view) in a few seconds:
rank IC at 1, 5 and 21 sessions, the same IC after removing the controls every peer signal
partly re-discovers (own 1/5/21-day reversal, 12-1 momentum, industry 1-month and 12-month
momentum), its correlation with each control, and its day-to-day rank autocorrelation (a
turnover proxy). :func:`log_screen` appends results to ``SCREENS_PATH``.
Screens are not trials; a full ``veyra alpha eval`` is. A signal that is (nearly) constant
within an industry - an industry-level feature spread to its members - must be screened with
``neutral="market"``: industry neutralisation removes it and leaves noise (the screen warns).

Point in time: a signal at row t may use data of row t (decisions are taken at the close of
session t and earn from t+1). Graph segments start at the session the edges become known.
The screen never looks past its window's end (forward returns are cut at ``panel.EX_END`` for
``ex``, ``panel.IS_END`` for ``is``).
"""

from __future__ import annotations

import logging
import warnings
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date

import numpy as np
import polars as pl

from veyra.research import ops, views
from veyra.research import panel as P
from veyra.research.panel import EX_END, IS_END, IS_START, Panel

log = logging.getLogger(__name__)

SCREENS_PATH = P.research_dir() / "screens.parquet"


# --------------------------------------------------------------------------- graphs


@dataclass
class Segment:
    """Edges valid for panel rows [row0, row1). ``src``/``dst`` are panel column indices,
    sorted by ``src`` then ``dst`` (a fixed order, so peer sums do not depend on the row
    order of the edge table, which polars joins do not guarantee); ``starts`` are the first
    edge of each distinct source (``usrc``)."""

    row0: int
    row1: int
    src: np.ndarray
    dst: np.ndarray
    w: np.ndarray
    usrc: np.ndarray = field(init=False)
    starts: np.ndarray = field(init=False)

    def __post_init__(self) -> None:
        o = np.lexsort((self.dst, self.src))
        self.src, self.dst, self.w = self.src[o], self.dst[o], self.w[o].astype(np.float64)
        if self.src.size:
            self.usrc, self.starts = np.unique(self.src, return_index=True)
        else:
            self.usrc, self.starts = np.empty(0, np.int64), np.empty(0, np.int64)


@dataclass
class Graph:
    name: str
    N: int
    segments: list[Segment]

    def n_edges(self) -> np.ndarray:
        """Edges per session (T,), for coverage checks."""
        T = max((s.row1 for s in self.segments), default=0)
        out = np.zeros(T, dtype=np.int64)
        for s in self.segments:
            out[s.row0 : s.row1] = s.src.size
        return out

    def degree(self, T: int) -> np.ndarray:
        """(T, N) number of peers of each name."""
        out = np.zeros((T, self.N), dtype=np.int32)
        for s in self.segments:
            if s.src.size:
                out[s.row0 : s.row1, s.usrc] = np.diff(np.append(s.starts, s.src.size))
        return out

    def transpose(self, name: str | None = None) -> Graph:
        """Reverse every edge (i's peers become the names that list i as a peer)."""
        segs = [Segment(s.row0, s.row1, s.dst.copy(), s.src.copy(), s.w.copy())
                for s in self.segments]  # fmt: skip
        return Graph(name or self.name + "_T", self.N, segs)

    def symmetric(self, name: str | None = None) -> Graph:
        """Union of the graph and its transpose (weights of both directions added)."""
        segs = []
        for s in self.segments:
            src = np.concatenate([s.src, s.dst])
            dst = np.concatenate([s.dst, s.src])
            w = np.concatenate([s.w, s.w])
            key = src.astype(np.int64) * self.N + dst
            u, inv = np.unique(key, return_inverse=True)
            ww = np.bincount(inv, weights=w)
            segs.append(Segment(s.row0, s.row1, u // self.N, u % self.N, ww))
        return Graph(name or self.name + "_sym", self.N, segs)

    def map_weights(self, fn: Callable[[np.ndarray], np.ndarray], name: str | None = None) -> Graph:
        """Transform the weights (e.g. ``np.ones_like`` for equal weights)."""
        segs = [Segment(s.row0, s.row1, s.src.copy(), s.dst.copy(), fn(s.w))
                for s in self.segments]  # fmt: skip
        return Graph(name or self.name, self.N, segs)


def _member_cols(p: Panel, t: int) -> np.ndarray:
    return np.flatnonzero(p.member[t])


def _date(d) -> date:
    return d if isinstance(d, date) else date.fromisoformat(str(d)[:10])


def from_edges(
    p: Panel,
    edges: pl.DataFrame,
    name: str,
    k: int | None = 10,
    max_age_days: int = 550,
    start_row: int = 0,
    min_weight: float | None = None,
    per_source: bool = False,
    every_days: int = 7,
) -> Graph:
    """Graph from an edge table (``src_id, dst_id, weight, period, known``).

    At session t the edges are those of the latest ``period`` with ``known`` <= t (by
    ``known``: periods are ordered by when they became known), unless that period became
    known more than ``max_age_days`` before t. Both ends must be universe members at t;
    each source keeps its ``k`` heaviest member peers (all if None).

    ``per_source=True``: the table holds per-filing edges (``known`` = the filing's
    session; ``period`` is ignored) and each source keeps the edges of its own latest
    filing until it is ``max_age_days`` old, refreshed every ``every_days`` calendar days
    (:func:`per_source_snapshots`)."""
    if per_source:
        d0, d1 = _date(p.dates[0]), _date(p.dates[-1])
        edges = per_source_snapshots(edges, every_days, max_age_days, d0, d1)
        max_age_days = every_days + 3
    pos = {s: i for i, s in enumerate(p.ids)}
    e = edges.select("src_id", "dst_id", "weight", "period", "known").filter(
        pl.col("src_id").is_in(list(pos)) & pl.col("dst_id").is_in(list(pos))
        & (pl.col("src_id") != pl.col("dst_id"))
    )  # fmt: skip
    if min_weight is not None:
        e = e.filter(pl.col("weight") >= min_weight)
    if e.is_empty():
        return Graph(name, p.N, [])
    per = e.group_by("period").agg(pl.col("known").max()).sort("known", "period")
    pk = per["known"].to_numpy().astype("datetime64[D]")
    pp = per["period"].to_list()
    # the latest period known by t: running max of period over periods sorted by known
    run_period, best = [], None
    for x in pp:
        best = x if best is None or x > best else best
        run_period.append(best)
    known_of = dict(zip(pp, per["known"].to_list(), strict=True))
    dates = p.dates.astype("datetime64[D]")
    idx = np.searchsorted(pk, dates, side="right") - 1  # last period with known <= t
    form = np.flatnonzero(p.formation)
    keys = []
    for t in range(p.T):
        if t < start_row or idx[t] < 0:
            keys.append(None)
            continue
        per_t = run_period[idx[t]]
        age = (_date(dates[t]) - known_of[per_t]).days
        if age > max_age_days:
            keys.append(None)
            continue
        f = np.searchsorted(form, t, side="left") - 1  # last formation strictly before t
        keys.append((per_t, int(f)))
    segs: list[Segment] = []
    by_period = {k_: g for (k_,), g in e.group_by("period")}
    t = 0
    while t < p.T:
        key = keys[t]
        t1 = t + 1
        while t1 < p.T and keys[t1] == key:
            t1 += 1
        if key is not None:
            g = by_period[key[0]]
            mem = set(np.asarray(p.ids)[_member_cols(p, t)].tolist())
            g = g.filter(pl.col("src_id").is_in(mem) & pl.col("dst_id").is_in(mem))
            if k is not None and not g.is_empty():
                g = (
                    g.sort(["src_id", "weight", "dst_id"], descending=[False, True, False])
                    .with_columns(pl.int_range(1, pl.len() + 1).over("src_id").alias("_r"))
                    .filter(pl.col("_r") <= k)
                )
            src = np.array([pos[s] for s in g["src_id"].to_list()], dtype=np.int64)
            dst = np.array([pos[s] for s in g["dst_id"].to_list()], dtype=np.int64)
            segs.append(Segment(t, t1, src, dst, g["weight"].to_numpy()))
        t = t1
    return Graph(name, p.N, segs)


def per_source_snapshots(e: pl.DataFrame, every_days: int = 7, max_age_days: int = 450,
                         start: date = date(2004, 1, 2), end: date = P.DEV_END
                         ) -> pl.DataFrame:  # fmt: skip
    """Per-filing edges (``src_id, dst_id, weight, known``) as dated full snapshots for
    :func:`from_edges`: every ``every_days`` days from ``start`` to ``end``, each source's
    edges from its latest filing known on or before the snapshot date (dropped once older
    than ``max_age_days``). ``period`` = ``known`` = the snapshot date, so a snapshot is used
    from that session on and holds nothing known later."""
    snaps = pl.DataFrame({"snap": pl.date_range(start, end, f"{every_days}d", eager=True)})
    fil = e.select("src_id", "known").unique().sort("known")
    grid = (
        snaps.join(fil.select("src_id").unique(), how="cross")
        .sort("snap")
        .join_asof(fil, left_on="snap", right_on="known", by="src_id", strategy="backward")
        .filter(pl.col("known").is_not_null()
                & ((pl.col("snap") - pl.col("known")).dt.total_days() <= max_age_days))
    )  # fmt: skip
    return (
        grid.join(e.select("src_id", "dst_id", "weight", "known"), on=["src_id", "known"])
        .select("src_id", "dst_id", "weight", pl.col("snap").alias("period"),
                pl.col("snap").alias("known"))
    )  # fmt: skip


def from_links(p: Panel, kind: str, k: int | None = 10, start_row: int = 0) -> Graph:
    """A firm-graph edge kind (``veyra.links.graph.KINDS``) as a panel graph. The customer and
    supplier edges have a fiscal year of their own per filing firm (the supplier), so there each
    firm's latest filing counts, not the latest period of all."""
    from veyra.links import graph

    if kind not in graph.KINDS:
        raise ValueError(f"unknown kind {kind!r}; known: {graph.KINDS}")
    e = graph._edges(kind)
    age = graph.MAX_AGE_DAYS.get(kind, 550)
    if kind in graph.FILER:
        swap = {"src_id": "dst_id", "dst_id": "src_id"} if kind == "supplier" else {}
        # snapshots go by filing firm: supplier edges are turned round for them and back
        e = per_source_snapshots(e.rename(swap), 7, age, _date(p.dates[0]), _date(p.dates[-1]))
        e, age = e.rename(swap), 10
    return from_edges(p, e, kind, k=k, max_age_days=age, start_row=start_row)


def from_rows(
    p: Panel,
    name: str,
    fn: Callable[[int, np.ndarray], tuple[np.ndarray, np.ndarray, np.ndarray]],
    every: int = 21,
    start_row: int = 0,
    first_row: int = 0,
) -> Graph:
    """Graph rebuilt every ``every`` sessions. ``fn(t, cols)`` gets the session row t and the
    member columns of t and returns (src, dst, weight) as panel column indices; it may use
    panel rows up to and including t. The edges apply from row t to the next rebuild."""
    segs = []
    t0 = max(start_row, first_row)
    for t in range(t0, p.T, every):
        cols = _member_cols(p, t)
        if cols.size < 10:
            continue
        src, dst, w = fn(t, cols)
        segs.append(Segment(t, min(t + every, p.T), np.asarray(src, np.int64),
                            np.asarray(dst, np.int64), np.asarray(w, np.float64)))  # fmt: skip
    return Graph(name, p.N, segs)


def topk_from_matrix(S: np.ndarray, cols: np.ndarray, k: int, largest: bool = True,
                     min_value: float | None = None) -> tuple[np.ndarray, np.ndarray, np.ndarray]:  # fmt: skip
    """Edges to each row's ``k`` largest (or smallest) entries of a square similarity matrix
    over ``cols`` (diagonal and NaN excluded). Returns panel-indexed (src, dst, weight)."""
    S = np.array(S, dtype=np.float64, copy=True)
    np.fill_diagonal(S, np.nan)
    fill = -np.inf if largest else np.inf
    S2 = np.where(np.isfinite(S), S if largest else S, fill)
    kk = min(k, S.shape[1] - 1)
    if largest:
        nb = np.argpartition(-S2, kk - 1, axis=1)[:, :kk]
    else:
        nb = np.argpartition(S2, kk - 1, axis=1)[:, :kk]
    rows = np.repeat(np.arange(S.shape[0]), kk)
    nbf = nb.ravel()
    w = S[rows, nbf]
    ok = np.isfinite(w)
    if min_value is not None:
        ok &= w >= min_value if largest else w <= min_value
    return cols[rows[ok]], cols[nbf[ok]], w[ok]


def corr_graph(p: Panel, R: np.ndarray, window: int = 252, k: int = 10, every: int = 21,
               min_obs: int = 200, start_row: int = 0, name: str | None = None) -> Graph:  # fmt: skip
    """Each member's ``k`` most correlated members over the last ``window`` sessions of R
    (e.g. residual returns), rebuilt every ``every`` sessions; weight = correlation."""

    def fn(t, cols):
        X = R[t - window + 1 : t + 1, cols]
        ok = np.isfinite(X).sum(axis=0) >= min_obs
        c = cols[ok]
        X = X[:, ok]
        mu = np.nanmean(X, axis=0)
        Z = np.where(np.isfinite(X), X - mu, 0.0)
        sd = np.sqrt((Z * Z).sum(axis=0))
        Z = Z / np.where(sd > 0, sd, np.nan)
        C = Z.T @ Z
        return topk_from_matrix(C, c, k)

    return from_rows(p, name or f"corr{window}_k{k}", fn, every=every, start_row=start_row,
                     first_row=window)  # fmt: skip


def rank_features(X: np.ndarray, min_frac: float = 0.6) -> tuple[np.ndarray, np.ndarray]:
    """Rank each column of a feature matrix X (n, d) into [-0.5, 0.5], NaN -> 0, so features
    of any scale weigh the same in :func:`knn_edges`. Returns (ranked X, valid rows: at
    least ``min_frac`` of the features finite)."""
    ok = np.isfinite(X)
    R = np.zeros_like(X)
    for j in range(X.shape[1]):
        m = ok[:, j]
        if m.sum() < 3:
            continue
        r = np.argsort(np.argsort(X[m, j], kind="stable"), kind="stable")
        R[m, j] = r / (m.sum() - 1) - 0.5
    valid = ok.mean(axis=1) >= min_frac
    return R, valid


def knn_edges(F: np.ndarray, cols: np.ndarray, k: int, valid: np.ndarray | None = None,
              groups: np.ndarray | None = None, scope: str = "all"
              ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:  # fmt: skip
    """Edges to each row's ``k`` nearest neighbours in the feature space F (n, d) over the
    panel columns ``cols`` (use inside a :func:`from_rows` builder). Distance is RMS over the
    features; weight exp(-d / median d). ``scope``: "all", "in" (same ``groups`` value, e.g.
    SIC2) or "out" (another group). Rows outside ``valid`` get no edges."""
    if valid is not None:
        F, cols = F[valid], cols[valid]
        groups = None if groups is None else groups[valid]
    if cols.size < k + 2:
        return np.empty(0, np.int64), np.empty(0, np.int64), np.empty(0)
    sq = (F * F).sum(axis=1)
    D2 = np.clip(sq[:, None] + sq[None, :] - 2 * F @ F.T, 0, None)
    D = np.sqrt(D2 / F.shape[1])
    if scope != "all":
        if groups is None:
            raise ValueError(f"scope {scope!r} needs groups")
        same = groups[:, None] == groups[None, :]
        D = np.where(same if scope == "in" else ~same, D, np.nan)
    src, dst, d = topk_from_matrix(D, cols, k, largest=False)
    med = np.median(d) if d.size else 1.0
    return src, dst, np.exp(-d / max(med, 1e-9))


# --------------------------------------------------------------------------- graph algebra


def _bounds(*gs: Graph) -> list[int]:
    return sorted({r for g in gs for s in g.segments for r in (s.row0, s.row1)})


def _seg_at(G: Graph) -> Callable[[int], Segment | None]:
    """Lookup of the segment of G covering a row (None if none does)."""
    starts = np.array([s.row0 for s in G.segments])
    ends = np.array([s.row1 for s in G.segments])

    def f(r: int) -> Segment | None:
        i = np.searchsorted(starts, r, side="right") - 1
        if i < 0 or ends[i] <= r:
            return None
        return G.segments[i]

    return f


def union(gs: list[Graph], name: str) -> Graph:
    """Union of graphs on the same panel (weights of shared edges added); segment
    boundaries are merged."""
    N = gs[0].N
    segs = []
    b = _bounds(*gs)
    for r0, r1 in zip(b[:-1], b[1:], strict=False):
        parts = [s for g in gs for s in g.segments if s.row0 <= r0 and r1 <= s.row1]
        if not parts:
            continue
        src = np.concatenate([s.src for s in parts])
        dst = np.concatenate([s.dst for s in parts])
        w = np.concatenate([s.w for s in parts])
        u, inv = np.unique(src.astype(np.int64) * N + dst, return_inverse=True)
        segs.append(Segment(r0, r1, u // N, u % N, np.bincount(inv, weights=w)))
    return Graph(name, N, segs)


def intersect(G: Graph, H: Graph, name: str | None = None) -> Graph:
    """Edges of G that are also edges of H at the same session (G's weights)."""
    b = _bounds(G, H)
    gi, hi = _seg_at(G), _seg_at(H)
    segs = []
    for r0, r1 in zip(b[:-1], b[1:], strict=False):
        g, h = gi(r0), hi(r0)
        if g is None or h is None or g.src.size == 0 or h.src.size == 0:
            continue
        kg = g.src.astype(np.int64) * G.N + g.dst
        kh = h.src.astype(np.int64) * G.N + h.dst
        k = np.isin(kg, kh)
        segs.append(Segment(r0, r1, g.src[k], g.dst[k], g.w[k]))
    return Graph(name or f"{G.name}&{H.name}", G.N, segs)


def filter_graph(G: Graph, keep: Callable[[int, np.ndarray, np.ndarray], np.ndarray],
                 name: str | None = None) -> Graph:  # fmt: skip
    """Keep the edges where ``keep(row0, src, dst)`` (a boolean array) is true; ``row0`` is
    the first row of the segment."""
    segs = []
    for s in G.segments:
        k = keep(s.row0, s.src, s.dst) if s.src.size else np.zeros(0, bool)
        segs.append(Segment(s.row0, s.row1, s.src[k], s.dst[k], s.w[k]))
    return Graph(name or G.name, G.N, segs)


def same_group(G: Graph, groups: np.ndarray, same: bool = True, name: str | None = None
               ) -> Graph:  # fmt: skip
    """Keep the edges whose ends share (``same=True``) or do not share a group at the
    segment's first row; ``groups`` is (T, N), e.g. ``ctx.sic`` (SIC2)."""
    if same:
        return filter_graph(G, lambda t, a, b: groups[t, a] == groups[t, b], name)
    return filter_graph(G, lambda t, a, b: groups[t, a] != groups[t, b], name)


def topk_graph(G: Graph, k: int, name: str | None = None) -> Graph:
    """Keep each source's ``k`` heaviest edges (re-cut after a union or a filter)."""
    segs = []
    for s in G.segments:
        if s.src.size == 0:
            segs.append(s)
            continue
        o = np.lexsort((-s.w, s.src))
        src, dst, w = s.src[o], s.dst[o], s.w[o]
        first = np.searchsorted(src, src, side="left")
        keep = (np.arange(src.size) - first) < k
        segs.append(Segment(s.row0, s.row1, src[keep], dst[keep], w[keep]))
    return Graph(name or G.name, G.N, segs)


# --------------------------------------------------------------------------- aggregates


def peer_mean(G: Graph, X: np.ndarray, min_weight: float = 1e-12, normalize: bool = True,
              min_peers: int = 1) -> np.ndarray:  # fmt: skip
    """(T, N) weighted mean of X over each name's peers at each session (NaN peers skipped
    and the weights re-normalised; ``normalize=False`` gives the weighted sum). NaN where a
    name has no peer with data (or fewer than ``min_peers``)."""
    out = np.full(X.shape, np.nan)
    for s in G.segments:
        if s.src.size == 0:
            continue
        V = X[s.row0 : s.row1][:, s.dst]
        ok = np.isfinite(V)
        num = np.add.reduceat(np.where(ok, V * s.w, 0.0), s.starts, axis=1)
        den = np.add.reduceat(np.where(ok, np.broadcast_to(s.w, V.shape), 0.0), s.starts, axis=1)
        cnt = np.add.reduceat(ok.astype(np.int32), s.starts, axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            val = num / den if normalize else num
        val = np.where((den > min_weight) & (cnt >= min_peers), val, np.nan)
        out[s.row0 : s.row1, s.usrc] = val
    return out


def peer_count(G: Graph, X: np.ndarray) -> np.ndarray:
    """(T, N) number of peers with finite X."""
    out = np.zeros(X.shape, dtype=np.int32)
    for s in G.segments:
        if s.src.size == 0:
            continue
        ok = np.isfinite(X[s.row0 : s.row1][:, s.dst])
        out[s.row0 : s.row1, s.usrc] = np.add.reduceat(ok.astype(np.int32), s.starts, axis=1)
    return out


def peer_spread(lr: np.ndarray, G: Graph, w: int) -> np.ndarray:
    """Own ``w``-session log return minus the peer mean of the same (positive when the name
    has outrun its peers). Mean reversion trades minus this; propagation trades the peer
    leg alone (``peer_mean(G, ts_sum(lr, w))``)."""
    cum = ops.ts_sum(lr, w)
    return cum - peer_mean(G, cum)


def hedged_residual(own: np.ndarray, peer: np.ndarray, window: int = 126,
                    min_periods: int | None = None) -> np.ndarray:  # fmt: skip
    """Daily residual of own on peer returns with a rolling beta (estimated through t):
    e_t = own_t - beta_t * peer_t."""
    beta = ops.ts_beta(own, peer, window, min_periods)
    return own - beta * peer


def ts_zscore(x: np.ndarray, w: int, min_periods: int | None = None) -> np.ndarray:
    mu = ops.ts_mean(x, w, min_periods)
    sd = ops.ts_std(x, w, min_periods)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (x - mu) / np.where(sd > 0, sd, np.nan)


def ou_sscore(resid: np.ndarray, window: int = 60, max_halflife: float | None = None
              ) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Avellaneda-Lee style s-score of a residual return series: the cumulative residual X
    is fitted as AR(1) over the last ``window`` sessions (X_t = a + b X_{t-1} + e); s =
    (X_t - m) / sigma_eq with m = a / (1 - b), sigma_eq = sd(e) / sqrt(1 - b^2). Returns (s,
    half-life in sessions); s is NaN where b is not in (0, 1) or the half-life exceeds
    ``max_halflife``. Trade minus s."""
    X = np.nancumsum(np.where(np.isfinite(resid), resid, 0.0), axis=0)
    X = np.where(np.isfinite(resid), X, np.nan)
    Xl = ops.delay(X, 1)
    b = ops.ts_beta(X, Xl, window)
    my = ops.ts_mean(X, window)
    mx = ops.ts_mean(Xl, window)
    a = my - b * mx
    e = X - (a + b * Xl)
    sd_e = ops.ts_std(e, window)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = a / (1 - b)
        seq = sd_e / np.sqrt(1 - b * b)
        s = (X - m) / seq
        hl = -np.log(2) / np.log(b)
    bad = ~((b > 0) & (b < 1))
    if max_halflife is not None:
        bad |= ~(hl <= max_halflife)
    s[bad] = np.nan
    hl[bad] = np.nan
    return s, hl


def event_window(ev: np.ndarray, val: np.ndarray, w: int) -> tuple[np.ndarray, np.ndarray]:
    """(sum of ``val`` over the event sessions (``ev`` > 0) in the last w rows, number of
    events) per name; the sum is NaN where there was no event. E.g. a peer's abnormal
    return summed over its earnings days in the last month."""
    e = np.nan_to_num(ev)
    s = ops.ts_sum(np.where(e > 0, np.nan_to_num(val), 0.0), w, 1)
    n = ops.ts_sum(e, w, 1)
    with np.errstate(invalid="ignore"):
        return np.where(n > 0, s, np.nan), n


def cs_resid(y: np.ndarray, xs: list[np.ndarray], mask: np.ndarray) -> np.ndarray:
    """Per-session cross-sectional OLS residual of y on the columns ``xs`` (with intercept)
    over names where everything is finite."""
    out = np.full(y.shape, np.nan)
    for t in range(y.shape[0]):
        m = mask[t] & np.isfinite(y[t])
        for x in xs:
            m &= np.isfinite(x[t])
        if m.sum() < len(xs) + 20:
            continue
        A = np.column_stack([np.ones(m.sum())] + [x[t, m] for x in xs])
        coef, *_ = np.linalg.lstsq(A, y[t, m], rcond=None)
        out[t, m] = y[t, m] - A @ coef
    return out


# --------------------------------------------------------------------------- screen


CONTROLS = ("rev1", "rev5", "rev21", "mom12_1", "ind1m", "ind12m")


def controls(ctx) -> dict[str, np.ndarray]:
    """The signals a peer alpha must beat: own reversal (1, 5, 21 sessions), 12-1 momentum,
    industry (SIC2) momentum over 1 and 12 months. Signs as traded (reversal = minus return)."""

    def f():
        lr = ctx.lr
        c21, c252 = ops.ts_sum(lr, 21), ops.ts_sum(lr, 252)
        ind = ctx.ind_lr
        return np.stack([
            -lr, -ops.ts_sum(lr, 5), -c21, c252 - c21,
            ops.ts_sum(ind, 21), ops.ts_sum(ind, 252),
        ])  # fmt: skip

    arr = ctx.get("relations_controls", f)
    return dict(zip(CONTROLS, arr, strict=True))


def _window_rows(p: Panel, window: str) -> tuple[int, int]:
    bounds = {"ex": (IS_START, EX_END), "is": (IS_START, IS_END)}
    if window not in bounds:
        raise PermissionError("the screen only reads the in-sample windows ex and is")
    a, z = bounds[window]
    return p.index(a), p.index(z)


def _ic_stats(ic: np.ndarray, h: int) -> tuple[float, float]:
    """Mean IC and its t-stat. Overlapping h-session returns make neighbouring ICs
    correlated, so the standard error uses n / h effective observations."""
    ic = ic[np.isfinite(ic)]
    if ic.size < 50:
        return float("nan"), float("nan")
    se = ic.std(ddof=1) / np.sqrt(ic.size / h)
    return float(ic.mean()), float(ic.mean() / se) if se > 0 else float("nan")


def screen(raw: np.ndarray, ctx, name: str = "", horizons=(1, 5, 21), neutral: str = "industry",
           residual: bool = True, window: str = "ex") -> dict:  # fmt: skip
    """Fast in-sample read of a raw signal (no costs, no portfolio) on ``window`` (``ex``, the
    default, or ``is``, which shows 2022-2023 and is logged as a confirmation view): rank IC of the
    neutralised score against forward 1/5/21-session returns, the IC of the part not
    explained by ``CONTROLS``, the mean cross-sectional correlation with each control, the
    rank autocorrelation (1 = no turnover), coverage (names per session) and ``ind_share``,
    the share of the signal's cross-sectional variance that is between industries (SIC2).

    A signal with ``ind_share`` near 1 is an industry-level signal: industry neutralisation
    (the default) leaves only noise, so screen it with ``neutral="market"`` (a warning is
    logged when ``ind_share`` > ``IND_SHARE_WARN`` under industry neutralisation)."""
    from veyra.research import evaluate  # lazy: evaluate imports the alpha package

    p = ctx.p
    r0, r1 = _window_rows(p, window)
    rows = slice(r0, r1 + 1)
    # a screen on "is" reads 2022-2023: a confirmation view, logged before anything is
    # computed (one on "ex" logs nothing)
    views.log_view("relations.screen", name, window, p.dates[r0], p.dates[r1])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        m = ctx.univ & np.isfinite(raw)
        ind = industry_share(raw, p.sic2, m, range(r0, r1 + 1, 21))
        if neutral == "industry" and ind > IND_SHARE_WARN:
            log.warning("%s: %.0f%% of the signal's variance is between industries; industry "
                        "neutralisation removes it - screen with neutral='market'",
                        name or "signal", 100 * ind)  # fmt: skip
        x = evaluate.neutralise(ops.cs_rank(raw, m), ctx, neutral)
        out: dict = {"alpha": name, "coverage": float(np.isfinite(x[rows]).sum(axis=1).mean()),
                     "ind_share": ind}  # fmt: skip
        ctrl = controls(ctx)
        cr = {k: evaluate.neutralise(ops.cs_rank(v, ctx.univ & np.isfinite(v)), ctx, neutral)
              for k, v in ctrl.items()}  # fmt: skip
        xr = x[rows]
        for k, v in cr.items():
            out[f"corr_{k}"] = float(np.nanmean(_row_corr(xr, v[rows])))
        xres = None
        if residual:
            xres = cs_resid(xr, [v[rows] for v in cr.values()], ctx.univ[rows])
        for h in horizons:
            fwd = ops.ts_sum(np.log1p(p.ret), h)
            fwd = evaluate._forward(fwd, h, r1)[rows]  # sum of the next h returns, cut at the end
            ic, t = _ic_stats(evaluate.rank_ic(xr, fwd, ctx.univ[rows]), h)
            out[f"ic{h}"], out[f"t{h}"] = ic, t
            if xres is not None:
                ic, t = _ic_stats(evaluate.rank_ic(xres, fwd, ctx.univ[rows]), h)
                out[f"ric{h}"], out[f"rt{h}"] = ic, t
        out["autocorr"] = float(np.nanmean(_row_corr(xr[1:], xr[:-1])))
    return out


IND_SHARE_WARN = 0.9


def industry_share(x: np.ndarray, groups: np.ndarray, mask: np.ndarray, rows) -> float:
    """Median over ``rows`` of the between-group share of x's cross-sectional variance over
    ``mask`` (1 = x is constant within each group, 0 = group means are all equal). Names
    without a group (< 0) are left out."""
    shares = []
    for t in rows:
        m = mask[t] & (groups[t] >= 0)
        if m.sum() < 30:
            continue
        v, g = x[t, m].astype(np.float64), groups[t, m].astype(np.int64)
        tot = ((v - v.mean()) ** 2).sum()
        if tot <= 0:
            continue
        cnt = np.bincount(g)
        mu = np.bincount(g, weights=v) / np.where(cnt > 0, cnt, 1)
        shares.append(((mu[g] - v.mean()) ** 2).sum() / tot)
    return float(np.median(shares)) if shares else float("nan")


def _row_corr(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    m = np.isfinite(a) & np.isfinite(b)
    a = np.where(m, a, np.nan)
    b = np.where(m, b, np.nan)
    a = a - np.nanmean(a, axis=1, keepdims=True)
    b = b - np.nanmean(b, axis=1, keepdims=True)
    num = np.nansum(a * b, axis=1)
    den = np.sqrt(np.nansum(a * a, axis=1) * np.nansum(b * b, axis=1))
    with np.errstate(invalid="ignore", divide="ignore"):
        r = num / den
    r[m.sum(axis=1) < 30] = np.nan
    return r


def log_screen(rows: list[dict], tags: dict | None = None) -> pl.DataFrame:
    """Append screen results (with optional ``tags``: graph, bet, expression, ...) to
    ``SCREENS_PATH`` and return them as a frame."""
    from datetime import UTC, datetime

    from veyra.research import evaluate, slots

    now = datetime.now(UTC).isoformat(timespec="seconds")
    df = pl.DataFrame([{**(tags or {}), **r, "screened": now} for r in rows])
    with slots.registry_lock():
        evaluate.append_rows(SCREENS_PATH, df)  # temp file + rename: a kill leaves it whole
    return df.tail(len(rows))


def session():
    """(panel, ctx) for interactive research, holding an evaluation slot (the same objects
    ``veyra alpha eval`` uses)."""
    from veyra.research import library

    p, ctx, _ = library._setup()
    return p, ctx
