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
  relationship types: competitors named in filings, fundamental similarity, ...).
- :func:`from_rows` - a graph rebuilt every ``every`` sessions by a function of the panel up
  to that session (statistical graphs: return correlation, cointegration, lead-lag).
  :func:`corr_graph` is the stock example.

Edges are always restricted to universe members of the session at both ends.

**Aggregates and transforms.** :func:`peer_mean` (weighted mean of a panel over each name's
peers, re-normalised over the peers with data), :func:`peer_spread`, :func:`hedged_residual`
(rolling-beta-hedged own-minus-peer return), :func:`ts_zscore`, :func:`ou_sscore`.

**Screen.** :func:`screen` measures a raw signal in the in-sample window in a few seconds:
rank IC at 1, 5 and 21 sessions, the same IC after removing the controls every peer signal
partly re-discovers (own 1/5/21-day reversal, 12-1 momentum, industry 1-month and 12-month
momentum), its correlation with each control, and its day-to-day rank autocorrelation (a
turnover proxy). :func:`log_screen` appends results to ``data/research/screens.parquet``.
Screens are not trials; a full ``veyra alpha eval`` is.

Point in time: a signal at row t may use data of row t (decisions are taken at the close of
session t and earn from t+1). Graph segments start at the session the edges become known.
The screen never looks past the in-sample end (forward returns are cut at 2019-12-31).
"""

from __future__ import annotations

import logging
import warnings
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.panel import IS_END, IS_START, Panel

log = logging.getLogger(__name__)

SCREENS_PATH = config.DATA_DIR / "research" / "screens.parquet"


# --------------------------------------------------------------------------- graphs


@dataclass
class Segment:
    """Edges valid for panel rows [row0, row1). ``src``/``dst`` are panel column indices,
    sorted by ``src``; ``starts`` are the first edge of each distinct source (``usrc``)."""

    row0: int
    row1: int
    src: np.ndarray
    dst: np.ndarray
    w: np.ndarray
    usrc: np.ndarray = field(init=False)
    starts: np.ndarray = field(init=False)

    def __post_init__(self) -> None:
        o = np.argsort(self.src, kind="stable")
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
) -> Graph:
    """Graph from an edge table (``src_id, dst_id, weight, period, known``).

    At session t the edges are those of the latest ``period`` with ``known`` <= t (by
    ``known``: periods are ordered by when they became known), unless that period became
    known more than ``max_age_days`` before t. Both ends must be universe members at t;
    each source keeps its ``k`` heaviest member peers (all if None)."""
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


def from_links(p: Panel, kind: str, k: int | None = 10, start_row: int = 0) -> Graph:
    """A firm-graph edge kind (``veyra.links.graph.KINDS``) as a panel graph."""
    from veyra.links import graph

    if kind not in graph.KINDS:
        raise ValueError(f"unknown kind {kind!r}; known: {graph.KINDS}")
    e = graph._edges(kind)
    return from_edges(p, e, kind, k=k, max_age_days=graph.MAX_AGE_DAYS.get(kind, 550),
                      start_row=start_row)  # fmt: skip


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
    if window != "is":
        raise PermissionError("the screen only reads the in-sample window")
    return p.index(IS_START), p.index(IS_END)


def _ic_stats(ic: np.ndarray, h: int) -> tuple[float, float]:
    """Mean IC and its t-stat. Overlapping h-session returns make neighbouring ICs
    correlated, so the standard error uses n / h effective observations."""
    ic = ic[np.isfinite(ic)]
    if ic.size < 50:
        return float("nan"), float("nan")
    se = ic.std(ddof=1) / np.sqrt(ic.size / h)
    return float(ic.mean()), float(ic.mean() / se) if se > 0 else float("nan")


def screen(raw: np.ndarray, ctx, name: str = "", horizons=(1, 5, 21), neutral: str = "industry",
           residual: bool = True) -> dict:  # fmt: skip
    """Fast in-sample read of a raw signal (no costs, no portfolio): rank IC of the
    neutralised score against forward 1/5/21-session returns, the IC of the part not
    explained by ``CONTROLS``, the mean cross-sectional correlation with each control, the
    rank autocorrelation (1 = no turnover), and coverage (names per session)."""
    from veyra.research import evaluate  # lazy: evaluate imports the alpha package

    p = ctx.p
    r0, r1 = _window_rows(p, "is")
    rows = slice(r0, r1 + 1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        m = ctx.univ & np.isfinite(raw)
        x = evaluate.neutralise(ops.cs_rank(raw, m), ctx, neutral)
        out: dict = {"alpha": name, "coverage": float(np.isfinite(x[rows]).sum(axis=1).mean())}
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
            fwd = evaluate._forward(fwd, h, r1)[rows]  # sum of the next h returns, cut at IS end
            ic, t = _ic_stats(evaluate.rank_ic(xr, fwd, ctx.univ[rows]), h)
            out[f"ic{h}"], out[f"t{h}"] = ic, t
            if xres is not None:
                ic, t = _ic_stats(evaluate.rank_ic(xres, fwd, ctx.univ[rows]), h)
                out[f"ric{h}"], out[f"rt{h}"] = ic, t
        out["autocorr"] = float(np.nanmean(_row_corr(xr[1:], xr[:-1])))
    return out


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

    from veyra.research import slots

    now = datetime.now(UTC).isoformat(timespec="seconds")
    df = pl.DataFrame([{**(tags or {}), **r, "screened": now} for r in rows])
    with slots.registry_lock():
        if SCREENS_PATH.exists():
            df = pl.concat([pl.read_parquet(SCREENS_PATH), df], how="diagonal_relaxed")
        SCREENS_PATH.parent.mkdir(parents=True, exist_ok=True)
        df.write_parquet(SCREENS_PATH)
    return df.tail(len(rows))


def session():
    """(panel, ctx) for interactive research, holding an evaluation slot (the same objects
    ``veyra alpha eval`` uses)."""
    from veyra.research import library

    p, ctx, _ = library._setup()
    return p, ctx
