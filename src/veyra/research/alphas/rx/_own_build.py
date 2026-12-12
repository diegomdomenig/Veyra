"""Builders for the common-ownership ("own") relationship alphas (rx/own.py, idea B12).

**Positions cache.** :func:`build_positions` stacks the two 13F eras, text filings for report
quarters up to 2013-Q1 (``holdings13f_text``) and the XML data sets from 2013-Q2
(``holdings13f``), takes each filer's report as public on the quarter's snapshot date
(``veyra.links.ownership.snapshot_date``: the second session after the 45-day deadline;
``ownership.positions`` applies the amendment rules and drops option and ``suspect`` rows,
which removes the text era's ~3.7% bad rows) and writes, per quarter:

- ``positions.parquet``: dollar value per (filer, security) for securities that were ever
  universe members, with ``known`` = the snapshot session;
- ``filers.parquet``: per (filer, quarter) the number of positions (all securities), the
  reported total, the Herfindahl of portfolio weights and the turnover against the
  filer's previous quarter (half the sum of absolute weight changes).

Why not ``ownership.holdings_sources``: the XML table also holds a few dozen rows for
2004-2013 periods (late filers), and that function lets the XML table win whole periods, so
the text era would be dropped. Here the split is by period.

**Matrices.** For a quarter, :func:`quarter_mats` forms the filer x stock value matrix V over
the panel columns held in the quarter and returns stock x stock relation matrices for a set of
filers (``FILERS``):

- ``fcap``: Antón-Polk connectedness sum_f (V_fi + V_fj) / (MC_i + MC_j) over common holders;
- ``cos``: cosine of the stocks' ownership vectors (V_fi / MC_i over filers);
- ``ncom``: number of common holders;
- ``press``: holder-portfolio exposure, A_ij = sum_f (V_fi / MC_i) (V_fj / AUM_f): a stock's
  peers are its holders' other positions, weighted by how much of the stock each holder owns
  and how much of its portfolio the peer is (fire-sale / flow-pressure propagation).

Same-company pairs (equal CIK) are removed; ``exsic`` also removes same-SIC2 pairs.

:func:`segments` lays a matrix on the panel point in time: a quarter's matrix applies from
the first session on or after its snapshot until the next quarter's (at most ``MAX_AGE``
sessions), split at universe formations, restricted to that month's members.
"""

from __future__ import annotations

import logging
from collections.abc import Iterator
from datetime import date

import numpy as np
import polars as pl
from scipy import sparse

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.links import common, ownership
from veyra.research.relations import Graph, Segment

log = logging.getLogger(__name__)

CACHE = config.DATA_DIR / "research" / "rx_own"
POS_PATH = CACHE / "positions.parquet"
FILER_PATH = CACHE / "filers.parquet"
TEXT_LAST = date(2013, 3, 31)
LAST_PERIOD = date(2021, 9, 30)  # the panel ends 2021-12-31; 2021-Q4 is known in 2022
MAX_AGE = 130  # sessions a quarter's graph may be used without a newer one

ACTIVE_MAX_POS = 500
PASSIVE_MIN_POS = 1000
FILERS = ("active", "all", "passive", "hiturn", "loturn", "conc", "diffuse")
KINDS = ("fcap", "cos", "ncom", "press")


# --------------------------------------------------------------------------- positions


def _periods() -> list[date]:
    out = []
    for path in (ownership.TEXT_PATH, ownership.XML_PATH):
        ps = pl.scan_parquet(path).select(pl.col("period").unique()).collect()["period"]
        out += ps.to_list()
    out = sorted({q for q in out if q.month in (3, 6, 9, 12) and q.day >= 30})
    return [q for q in out if q <= LAST_PERIOD]


def _rows(q: date) -> pl.LazyFrame:
    path = ownership.TEXT_PATH if q <= TEXT_LAST else ownership.XML_PATH
    lf = pl.scan_parquet(path)
    have = lf.collect_schema().names()
    return lf.filter(pl.col("period") == q).select(
        [pl.col(c) if c in have else pl.lit(None).alias(c) for c in ownership.HOLDING_COLS]
    ).with_columns(
        pl.col("filer_cik").cast(pl.Int64), pl.col("value").cast(pl.Float64),
        pl.col("shares").cast(pl.Float64), pl.col("amendment_type").cast(pl.String),
        pl.col("put_call").cast(pl.String), pl.col("suspect").cast(pl.Boolean),
    )  # fmt: skip


def build_positions(refresh: bool = False) -> None:
    """Write ``POS_PATH`` and ``FILER_PATH`` (a few minutes, ~1-2 GB of memory)."""
    if POS_PATH.exists() and FILER_PATH.exists() and not refresh:
        return
    CACHE.mkdir(parents=True, exist_ok=True)
    nodes = set(common.ever_members())
    pos_out, fil_out, prev = [], [], None
    for q in _periods():
        asof = ownership.snapshot_date(q)
        pos = ownership.positions(_rows(q), q, asof).select("filer_cik", "security_id", "value")
        w = pos.with_columns((pl.col("value") / pl.col("value").sum().over("filer_cik")).alias("w"))
        st = w.group_by("filer_cik").agg(
            pl.len().alias("npos"), pl.col("value").sum().alias("aum"),
            (pl.col("w") ** 2).sum().alias("hhi"),
        )  # fmt: skip
        if prev is not None:
            j = (
                w.select("filer_cik", "security_id", "w")
                .join(prev, on=["filer_cik", "security_id"], how="full", coalesce=True)
                .filter(pl.col("filer_cik").is_in(prev["filer_cik"].unique().implode()))
            )
            tv = j.group_by("filer_cik").agg(
                (
                    0.5 * (pl.col("w").fill_null(0) - pl.col("w_prev").fill_null(0)).abs().sum()
                ).alias("turnover")
            )
            st = st.join(tv, on="filer_cik", how="left")
        else:
            st = st.with_columns(pl.lit(None, pl.Float64).alias("turnover"))
        prev = w.select("filer_cik", "security_id", pl.col("w").alias("w_prev"))
        st = st.with_columns(pl.lit(q).alias("period"), pl.lit(asof).alias("known"))
        fil_out.append(st)
        keep = pos.filter(pl.col("security_id").is_in(nodes)).with_columns(
            pl.lit(q).alias("period"), pl.lit(asof).alias("known")
        )
        pos_out.append(keep)
        log.info("rx_own positions %s: %d rows (%d kept), %d filers", q, pos.height,
                 keep.height, st.height)  # fmt: skip
    write_parquet_atomic(pl.concat(pos_out), POS_PATH)
    write_parquet_atomic(pl.concat(fil_out, how="diagonal_relaxed"), FILER_PATH)


_POS: dict[str, pl.DataFrame] = {}


def load() -> tuple[pl.DataFrame, pl.DataFrame]:
    if "pos" not in _POS:
        build_positions()
        _POS["pos"] = pl.read_parquet(POS_PATH)
        _POS["fil"] = pl.read_parquet(FILER_PATH)
    return _POS["pos"], _POS["fil"]


# --------------------------------------------------------------------------- matrices


def filer_sets(fil: pl.DataFrame) -> dict[str, set[int]]:
    """Filer classes of one quarter: active (<= 500 positions), all, passive (> 1000),
    active split at the median turnover (hiturn / loturn) and at the median Herfindahl
    (conc / diffuse)."""
    act = fil.filter(pl.col("npos") <= ACTIVE_MAX_POS)
    out = {
        "all": set(fil["filer_cik"].to_list()),
        "active": set(act["filer_cik"].to_list()),
        "passive": set(fil.filter(pl.col("npos") > PASSIVE_MIN_POS)["filer_cik"].to_list()),
    }
    a2 = act.filter(pl.col("turnover").is_not_null())
    med = a2["turnover"].median() if a2.height else None
    out["hiturn"] = (
        set(a2.filter(pl.col("turnover") > med)["filer_cik"].to_list()) if med else set()
    )
    out["loturn"] = (
        set(a2.filter(pl.col("turnover") <= med)["filer_cik"].to_list()) if med else set()
    )
    mh = act["hhi"].median()
    out["conc"] = set(act.filter(pl.col("hhi") > mh)["filer_cik"].to_list())
    out["diffuse"] = set(act.filter(pl.col("hhi") <= mh)["filer_cik"].to_list())
    return out


INST_SHARE = 0.7  # 13F value / market cap assumed where no quarter has both (before ~2010)


def with_mcap(pos: pl.DataFrame, mcap: pl.DataFrame) -> pl.DataFrame:
    """``ownership.with_mcap`` with a fallback: where fewer than 20 securities have a market
    cap (XBRL share counts start 2009-2011), every market cap is the security's total 13F
    value over ``INST_SHARE``."""
    inst = pos.group_by("security_id").agg(pl.col("value").sum().alias("inst"))
    m = inst.join(mcap.select("security_id", "mcap"), on="security_id", how="left")
    both = m.filter(pl.col("mcap").is_not_null() & (pl.col("mcap") > 0))
    ratio = float((both["inst"] / both["mcap"]).median()) if both.height >= 20 else INST_SHARE
    m = m.with_columns(pl.coalesce("mcap", pl.col("inst") / ratio).alias("mcap")).filter(
        pl.col("mcap") > 0
    )
    return pos.join(m.select("security_id", "mcap"), on="security_id")


class Quarter:
    """Filer x stock values of one report quarter over the panel columns ``cols``."""

    def __init__(self, p, q: date, pos: pl.DataFrame, fil: pl.DataFrame, mcap: pl.DataFrame,
                 cols: np.ndarray):  # fmt: skip
        idx = {s: i for i, s in enumerate(p.ids)}
        ids = [p.ids[c] for c in cols]
        pq = pos.filter((pl.col("period") == q) & pl.col("security_id").is_in(ids))
        pq = with_mcap(pq, mcap.filter(pl.col("period") == q))
        pq = pq.filter(pl.col("value") <= pl.col("mcap"))  # parse/scale errors the flags missed
        fq = fil.filter(pl.col("period") == q)
        self.sets = filer_sets(fq)
        aum = dict(zip(fq["filer_cik"].to_list(), fq["aum"].to_list(), strict=True))
        loc = {c: i for i, c in enumerate(cols)}
        ci = np.array([loc[idx[s]] for s in pq["security_id"].to_list()], dtype=np.int64)
        filers = sorted(pq["filer_cik"].unique().to_list())
        frow = {f: i for i, f in enumerate(filers)}
        fl = pq["filer_cik"].to_list()
        ri = np.array([frow[f] for f in fl], dtype=np.int64)
        n = cols.size
        self.cols = cols
        self.filers = np.array(filers)
        self.mc = np.full(n, np.nan)
        self.mc[ci] = pq["mcap"].to_numpy()
        self.held_any = np.isfinite(self.mc)
        self.V = sparse.csr_matrix((pq["value"].to_numpy(), (ri, ci)), shape=(len(filers), n))
        self.aum = np.array([aum.get(f, np.nan) for f in filers])
        self._cache: dict[tuple, np.ndarray] = {}

    def _rows_of(self, which: str) -> np.ndarray:
        s = self.sets[which]
        return np.flatnonzero(np.isin(self.filers, np.array(sorted(s)) if s else np.array([])))

    def mat(self, kind: str, which: str) -> np.ndarray:
        key = (kind, which)
        if key in self._cache:
            return self._cache[key]
        self._cache.clear()  # one matrix at a time: ~15 MB per quarter
        V = self.V[self._rows_of(which)]
        mc = np.where(np.isfinite(self.mc), self.mc, np.inf)
        if kind == "fcap":
            H = (V > 0).astype(np.float64)
            a = (V.T @ H).toarray()
            M = (a + a.T) / (mc[:, None] + mc[None, :])
        elif kind == "ncom":
            H = (V > 0).astype(np.float64)
            M = (H.T @ H).toarray()
        elif kind == "cos":
            Own = V @ sparse.diags(1.0 / mc)
            g = (Own.T @ Own).toarray()
            nrm = np.sqrt(np.diag(g))
            with np.errstate(invalid="ignore", divide="ignore"):
                M = g / np.outer(nrm, nrm)
        elif kind == "press":
            Own = V @ sparse.diags(1.0 / mc)  # fraction of the stock each filer owns
            aum = self.aum[self._rows_of(which)]
            W = sparse.diags(1.0 / np.where(aum > 0, aum, np.inf)) @ V  # portfolio weights
            M = (Own.T @ W).toarray()
        else:
            raise ValueError(kind)
        M = np.nan_to_num(M, nan=0.0, posinf=0.0, neginf=0.0)
        np.fill_diagonal(M, 0.0)
        self._cache[key] = M
        return M


def windows(p, periods: list[date]) -> list[tuple[date, int, int]]:
    """(period, row0, row1): the sessions each quarter's graph applies to."""
    dates = p.dates.astype("datetime64[D]")
    starts = []
    for q in periods:
        r0 = int(np.searchsorted(dates, np.datetime64(ownership.snapshot_date(q), "D")))
        if r0 < p.T:
            starts.append((q, r0))
    out = []
    for i, (q, r0) in enumerate(starts):
        nxt = starts[i + 1][1] if i + 1 < len(starts) else p.T
        out.append((q, r0, min(nxt, r0 + MAX_AGE, p.T)))
    return out


_Q: dict[date, Quarter] = {}


def quarters(p) -> Iterator[tuple[int, int, Quarter]]:
    """(row0, row1, Quarter) per quarter, the Quarter over every column that is a member in
    the window. Quarters are cached per process."""
    pos, fil = load()
    mcap = ownership.quarter_mcaps()
    periods = sorted(pos["period"].unique().to_list())
    for q, r0, r1 in windows(p, periods):
        if q not in _Q:
            cols = np.flatnonzero(p.member[r0:r1].any(axis=0))
            _Q[q] = Quarter(p, q, pos, fil, mcap, cols)
        yield r0, r1, _Q[q]


def segments(p, kind: str, which: str = "active", exsic: bool = False
             ) -> Iterator[tuple[int, int, np.ndarray, np.ndarray]]:  # fmt: skip
    """(row0, row1, member columns, dense relation matrix over them) per quarter x formation
    sub-window; same-company pairs zeroed, and same-SIC2 pairs with ``exsic``."""
    form = np.flatnonzero(p.formation)
    for r0, r1, Q in quarters(p):
        M = Q.mat(kind, which)
        cuts = [r0] + [int(f) + 1 for f in form if r0 <= f < r1 - 1] + [r1]
        for a, b in zip(cuts[:-1], cuts[1:], strict=True):
            if b <= a:
                continue
            m = p.member[a]
            sel = np.flatnonzero(m[Q.cols])
            if sel.size < 10:
                continue
            cm = Q.cols[sel]
            S = M[np.ix_(sel, sel)].copy()
            cik = np.array([p.cik[c] or f"_{c}" for c in cm])
            S[cik[:, None] == cik[None, :]] = 0.0
            if exsic:
                s2 = p.sic2[a, cm]
                S[(s2[:, None] == s2[None, :]) & (s2[:, None] >= 0)] = 0.0
            np.fill_diagonal(S, 0.0)
            yield a, b, cm, S


def dense_mean(p, X, kind: str, which: str = "active", exsic: bool = False,
               k: int | None = None):  # fmt: skip
    """(T, N) relation-weighted mean of X over each member's peers (all peers, or the top
    ``k`` by weight), re-normalised over peers with data. X may be a list of panels (one
    pass over the quarters); the result is then a list."""
    many = isinstance(X, (list, tuple))
    Xs_ = list(X) if many else [X]
    outs = [np.full(x.shape, np.nan) for x in Xs_]
    for a, b, cm, S in segments(p, kind, which, exsic):
        if k is not None:
            S = topk(S, k)
        for x, out in zip(Xs_, outs, strict=True):
            Xs = x[a:b][:, cm]
            ok = np.isfinite(Xs)
            num = np.where(ok, Xs, 0.0) @ S.T
            den = ok.astype(np.float64) @ S.T
            with np.errstate(invalid="ignore", divide="ignore"):
                out[a:b, cm] = np.where(den > 0, num / den, np.nan)
    return outs if many else outs[0]


def topk(S: np.ndarray, k: int) -> np.ndarray:
    if k >= S.shape[1] - 1:
        return S
    thr = -np.partition(-S, k - 1, axis=1)[:, k - 1 : k]
    return np.where((thr <= S) & (S > 0), S, 0.0)


def graph(p, kind: str, which: str = "active", k: int = 10, exsic: bool = False,
          name: str | None = None) -> Graph:  # fmt: skip
    """Top-``k`` relation graph as a ``relations.Graph`` (weights = relation values)."""
    segs = []
    for a, b, cm, S in segments(p, kind, which, exsic):
        S = topk(S, k)
        i, j = np.nonzero(S > 0)
        segs.append(Segment(a, b, cm[i], cm[j], S[i, j]))
    return Graph(name or f"own_{kind}_{which}_k{k}", p.N, segs)


def coverage(p, kind: str = "fcap", which: str = "active") -> pl.DataFrame:
    """Per quarter window: members, members with any edge, mean degree, density."""
    rows = []
    for a, _b, cm, S in segments(p, kind, which):
        deg = (S > 0).sum(axis=1)
        rows.append({"date": p.dates[a], "members": cm.size, "with_edges": int((deg > 0).sum()),
                     "mean_degree": float(deg.mean()),
                     "density": float((S > 0).mean())})  # fmt: skip
    return pl.DataFrame(rows)


# --------------------------------------------------------------------------- 13D/13G blocks

STAKES_PATH = config.DATA_DIR / "clean" / "sec" / "stakes_filings.parquet"
STAKE_MAX_DAYS = 400  # a 13G is amended at least yearly; a block not refreshed is dropped
BLOCK_MAX_STAKES = 100  # filers with more live blocks are the passive giants


def stake_edges(p, max_stakes: int = BLOCK_MAX_STAKES, schedule: str | None = None
                ) -> pl.DataFrame:  # fmt: skip
    """Month-end edge tables (``relations.from_edges`` format) linking securities that share a
    live 5% blockholder (13D/13G): at each month end m, a filer's block in a security is live
    if its latest filing known by m reports >= 5% and is at most ``STAKE_MAX_DAYS`` old.
    Filers with more than ``max_stakes`` live blocks are left out. Weight = sum over shared
    blockholders of sqrt(pct_i * pct_j) / n_blocks(filer). Known the session after m."""
    s = pl.read_parquet(STAKES_PATH, columns=["security_id", "schedule", "known", "filer_cik",
                                              "percent", "below5"])  # fmt: skip
    s = s.filter(pl.col("security_id").is_not_null() & pl.col("filer_cik").is_not_null()
                 & pl.col("known").is_not_null()).sort("known")  # fmt: skip
    ends = sorted({common.month_end(d) for d in p.dates.astype("datetime64[D]").astype(object)})
    out = []
    for m in ends:
        if m > date(2021, 11, 30):
            break
        lo = m.toordinal() - STAKE_MAX_DAYS
        last = (
            s.filter(pl.col("known") <= m)
            .group_by("filer_cik", "security_id")
            .agg(pl.all().sort_by("known").last())
            .filter(
                (pl.col("known") >= date.fromordinal(lo))
                & ~pl.col("below5").fill_null(False)
                & (pl.col("percent").fill_null(5.0) >= 5.0)
            )  # fmt: skip
        )
        if schedule is not None:
            last = last.filter(pl.col("schedule") == schedule)
        n = last.group_by("filer_cik").agg(pl.len().alias("nb"))
        last = last.join(n.filter((pl.col("nb") <= max_stakes) & (pl.col("nb") >= 2)),
                         on="filer_cik")  # fmt: skip
        e = last.select("filer_cik", "security_id", pl.col("percent").fill_null(5.0), "nb")
        pr = e.join(e, on="filer_cik", suffix="_d").filter(
            pl.col("security_id") != pl.col("security_id_d")
        )
        pr = pr.group_by("security_id", "security_id_d").agg(
            ((pl.col("percent") * pl.col("percent_d")).sqrt() / pl.col("nb")).sum().alias("weight")
        )
        known = common.session_after(m)
        out.append(pr.select(pl.col("security_id").alias("src_id"),
                             pl.col("security_id_d").alias("dst_id"), "weight",
                             pl.lit(m).alias("period"), pl.lit(known).alias("known")))  # fmt: skip
    return pl.concat(out)


# --------------------------------------------------------------------------- holder level


def holder_agg(p, X, which: str = "active", transform=None):
    """Two-step aggregation through the holders. For each filer f, its portfolio mean of X
    (weights V_fj / sum_j V_fj over the member stocks with data, the stock itself included:
    use ``press`` / ``dense_mean`` for the exact leave-one-out linear version), optionally transformed across filers per session
    (``transform(R) -> R``, R sessions x filers); then for each stock i the ownership-weighted
    mean over its holders (weights V_fi / MC_i). X may be a list; one pass over quarters."""
    many = isinstance(X, (list, tuple))
    Xs_ = list(X) if many else [X]
    outs = [np.full(x.shape, np.nan) for x in Xs_]
    form = np.flatnonzero(p.formation)
    for r0, r1, Q in quarters(p):
        rows = Q._rows_of(which)
        if rows.size == 0:
            continue
        V = Q.V[rows]
        mc = np.where(np.isfinite(Q.mc), Q.mc, np.inf)
        cuts = [r0] + [int(f) + 1 for f in form if r0 <= f < r1 - 1] + [r1]
        for a, b in zip(cuts[:-1], cuts[1:], strict=True):
            if b <= a:
                continue
            sel = np.flatnonzero(p.member[a][Q.cols])
            if sel.size < 10:
                continue
            cm = Q.cols[sel]
            Vs = V[:, sel].toarray()  # filers x stocks
            Own = Vs / mc[sel][None, :]  # ownership fractions
            on = Own.sum(axis=0)
            for x, out in zip(Xs_, outs, strict=True):
                Xs = x[a:b][:, cm]
                ok = np.isfinite(Xs)
                X0 = np.where(ok, Xs, 0.0)
                num = X0 @ Vs.T  # sessions x filers
                den = ok.astype(np.float64) @ Vs.T
                with np.errstate(invalid="ignore", divide="ignore"):
                    Rf = np.where(den > 0, num / den, np.nan)
                if transform is not None:
                    Rf = transform(Rf)
                Rf0 = np.where(np.isfinite(Rf), Rf, 0.0)
                okf = np.isfinite(Rf).astype(np.float64)
                agg = Rf0 @ Own
                w = okf @ Own
                with np.errstate(invalid="ignore", divide="ignore"):
                    out[a:b, cm] = np.where((w > 0) & (on[None, :] > 0), agg / w, np.nan)
    return outs if many else outs[0]
