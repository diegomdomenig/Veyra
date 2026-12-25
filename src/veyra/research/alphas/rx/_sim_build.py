"""Builders for the similarity relationship alphas (``rx/sim.py``): 10-K text similarity
and pseudo-conglomerates (docs/research_ideas.md B5, B9, B10).

- :func:`build_text_edges` - point-in-time 10-K text-similarity edges. Item 1 (business),
  Item 1A (risk factors) and the R&D / technology paragraphs of Item 1 (a cheap proxy for
  patent-class technology links, B9) are tokenised into words (``[a-z]{3,25}``). At every
  calendar month end m, each CIK's latest 10-K known on or before m (and at most 15 months
  old) enters; document frequencies come from that cross-section only (words in at least 3
  and at most 25% of documents are kept), weights are ``(1 + log tf) * log(n / df)``
  (``binary``: Hoberg-Phillips style word presence), rows are L2-normalised and each CIK
  keeps its ``K`` most cosine-similar CIKs. CIKs map to security ids valid at m
  (``security_ciks``). Edges are ``known`` at m. Cached in ``CACHE`` (``rx.cache_dir``).
- :func:`text_graph` - a text-edge kind as a panel graph, optionally without peers sharing
  the source's 2- or 3-digit SIC (``outside``): Hoberg-Phillips find the less visible peers
  outside the SIC industry drive text-industry momentum.
- :func:`pseudo_conglomerate` - returns-based style analysis (Cohen-Lou B10 without segment
  data): every ``every`` sessions, each member's trailing market-residual returns are
  regressed with non-negative weights on leave-one-out SIC2 industry residual-return
  portfolios; the fitted weights give the firm's "pseudo-conglomerate".
"""

from __future__ import annotations

import logging
from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import relations as R
from veyra.research import sources
from veyra.research.alphas.rx import TEXT, cache_dir
from veyra.research.panel import Panel

log = logging.getLogger(__name__)

CACHE = cache_dir("rx_sim", __name__, TEXT)
SECTIONS = config.DATA_DIR / "clean" / "sec" / "text" / "sections"
SECURITY_CIKS = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
RD_RE = (r"(?i)(research and development|research & development|r&d|technolog|patent|"
         r"intellectual property|engineering|innovat|proprietary)")  # fmt: skip
KINDS = ("bus", "busbin", "risk", "rd")
FIRST_MONTH, LAST_MONTH = date(2009, 12, 31), P.DEV_END


# --------------------------------------------------------------------------- text


DOCS = 250  # filings whose words are counted together: a year's words at once take many GB


def _words(d: pl.DataFrame) -> pl.DataFrame:
    """(doc, h, cnt): how often each word of ``text`` stands in it, by the hash of the word, in
    the order of doc and h (so that the sums made over them come out the same every time)."""
    parts = [
        s.select("doc", pl.col("text").str.to_lowercase().str.extract_all(r"[a-z]{3,25}")
                 .alias("tok"))
        .explode("tok").drop_nulls()
        .with_columns(pl.col("tok").hash(seed=7).alias("h"))
        .group_by("doc", "h").agg(pl.len().cast(pl.UInt32).alias("cnt"))
        for s in d.iter_slices(DOCS)
    ]  # fmt: skip
    return pl.concat(parts).sort("doc", "h")


def _year_tokens(f, nxt: int) -> tuple[pl.DataFrame, dict[str, pl.DataFrame]]:
    """Filings (numbered from ``nxt``) and their words of one file of 10-K sections."""
    df = (
        pl.scan_parquet(f).filter(pl.col("section").is_in(["1", "1A"]))
        .select("cik", "accn", "known", "section", "text").collect()
    )  # fmt: skip
    df = (df.with_columns(pl.col("text").str.len_chars().alias("_n"))
          .sort("_n", descending=True).unique(["accn", "section"], keep="first").drop("_n"))  # fmt: skip
    bus = df.filter(pl.col("section") == "1").drop("section")
    risk = df.filter(pl.col("section") == "1A").drop("section")
    del df
    acc = (pl.concat([bus.select("cik", "accn", "known"), risk.select("cik", "accn", "known")])
           .unique("accn").sort("accn"))  # fmt: skip
    acc = acc.with_columns((pl.int_range(pl.len()) + nxt).cast(pl.Int32).alias("doc"))
    ids = acc.select("accn", "doc")
    out = {"risk": _words(risk.join(ids, on="accn"))}
    del risk
    out["bus"] = _words(bus.join(ids, on="accn"))
    rd = bus.with_columns(
        pl.col("text").str.split("\n")
        .list.eval(pl.element().filter(pl.element().str.contains(RD_RE)))
        .list.join("\n").alias("text")
    )  # fmt: skip
    del bus
    out["rd"] = _words(rd.join(ids, on="accn"))
    return acc, out


def _tokens(year0: int = 2004, year1: int = LAST_MONTH.year) -> None:
    """(doc, token-hash, count) tables of 10-K Items 1, 1A and the R&D paragraphs."""
    docs, parts = [], {"bus": [], "risk": [], "rd": []}
    nxt = 0
    for year in range(year0, year1 + 1):
        f = SECTIONS / f"year={year}" / "10-K.parquet"
        if not f.exists():
            continue
        acc, words = _year_tokens(f, nxt)
        nxt += acc.height
        docs.append(acc)
        for name, w in words.items():
            parts[name].append(w)
    CACHE.mkdir(parents=True, exist_ok=True)
    sources.write_table(pl.concat(docs), CACHE / "docs.parquet")
    for k in list(parts):
        sources.write_table(pl.concat(parts.pop(k)), CACHE / f"tok_{k}.parquet")


def _cik_map() -> pl.DataFrame:
    sc = pl.read_parquet(SECURITY_CIKS)
    return sc.select(
        "security_id", "cik",
        pl.when(pl.col("master")).then(pl.lit(date(1990, 1, 1)))
        .otherwise(pl.col("first") - timedelta(days=92)).alias("lo"),
        pl.when(pl.col("master")).then(pl.lit(date(2100, 1, 1)))
        .otherwise(pl.col("last") + timedelta(days=120)).alias("hi"),
    )  # fmt: skip


def _token_arrays(path) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    """A word table (``_words``) as arrays: the words of filing d are rows ``bounds[d]`` to
    ``bounds[d + 1]`` of the word numbers (in the order of the hashes) and the counts; and the
    number of words. One column at a time: the tables have near 100 million rows."""

    def column(name: str) -> pl.Series:
        return pl.read_parquet(path, columns=[name])[name]

    doc = column("doc").to_numpy()
    if (doc[1:] < doc[:-1]).any():
        raise ValueError(f"{path} is not in the order of its filings")
    bounds = np.searchsorted(doc, np.arange(doc[-1] + 2))
    del doc
    h = column("h")
    words = h.unique().sort().to_numpy()
    h = h.to_numpy()
    number = np.empty(h.size, np.int32)
    for i in range(0, h.size, 1 << 22):
        number[i : i + (1 << 22)] = np.searchsorted(words, h[i : i + (1 << 22)])
    del h
    return bounds, number, column("cnt").to_numpy(), words.size


def build_text_edges(kind: str, K: int = 60) -> pl.DataFrame:
    """Monthly text-similarity edges of ``kind`` (``KINDS``); see the module docstring."""
    import scipy.sparse as sp

    src = "bus" if kind.startswith("bus") else kind
    binary = kind.endswith("bin")
    min_nnz = 100 if kind == "rd" else 200
    if not (CACHE / f"tok_{src}.parquet").exists():
        _tokens()
    bounds, ttid, tcnt, V = _token_arrays(CACHE / f"tok_{src}.parquet")
    nnz = pl.DataFrame({"doc": np.arange(bounds.size - 1, dtype=np.int32), "nnz": np.diff(bounds)})
    docs = pl.read_parquet(CACHE / "docs.parquet")
    docs = docs.join(nnz, on="doc").filter(pl.col("nnz") >= min_nnz)
    scm_all = _cik_map()
    months = pl.date_range(FIRST_MONTH, LAST_MONTH, "1mo", eager=True).dt.month_end().to_list()
    out = []
    for m in months:
        d = (docs.filter((pl.col("known") <= m) & (pl.col("known") > m - timedelta(days=456)))
             .sort("known").unique("cik", keep="last").sort("cik"))  # fmt: skip
        n = d.height
        if n < 2:  # a month without reports yet: the data end before the calendar
            continue
        ids = d["doc"].to_numpy()
        rows = np.concatenate([np.full(bounds[i + 1] - bounds[i], r, np.int32)
                               for r, i in enumerate(ids)])  # fmt: skip
        cols = np.concatenate([ttid[bounds[i] : bounds[i + 1]] for i in ids])
        vals = np.concatenate([tcnt[bounds[i] : bounds[i + 1]] for i in ids]).astype(np.float64)
        X = sp.csr_matrix((vals, (rows, cols)), shape=(n, V))
        df = np.bincount(X.indices, minlength=V)
        keep = (df >= 3) & (df <= 0.25 * n)
        X = X[:, np.flatnonzero(keep)]
        if binary:
            X.data = np.ones_like(X.data)
        else:
            X.data = 1.0 + np.log(X.data)
            X = sp.csr_matrix(X @ sp.diags(np.log(n / df[keep])))
        norm = np.sqrt(np.asarray(X.multiply(X).sum(axis=1)).ravel())
        X = sp.diags(1.0 / np.where(norm > 0, norm, 1.0)) @ X
        S = (X @ X.T).toarray()
        np.fill_diagonal(S, -np.inf)
        kk = min(K, n - 1)
        nb = np.argpartition(-S, kk - 1, axis=1)[:, :kk]
        r = np.repeat(np.arange(n), kk)
        ciks = d["cik"].to_numpy()
        e = pl.DataFrame({"src_cik": ciks[r], "dst_cik": ciks[nb.ravel()],
                          "weight": S[r, nb.ravel()]})  # fmt: skip
        scm = scm_all.filter((pl.col("lo") <= m) & (pl.col("hi") >= m)).select("security_id", "cik")
        e = (e.join(scm.rename({"cik": "src_cik", "security_id": "src_id"}), on="src_cik")
             .join(scm.rename({"cik": "dst_cik", "security_id": "dst_id"}), on="dst_cik"))  # fmt: skip
        out.append(e.with_columns(pl.lit(m).alias("period"), pl.lit(m).alias("known")))
    res = pl.concat(out)
    CACHE.mkdir(parents=True, exist_ok=True)
    sources.write_table(res, CACHE / f"edges_{kind}.parquet")
    return res


def text_edges(kind: str) -> pl.DataFrame:
    f = CACHE / f"edges_{kind}.parquet"
    return pl.read_parquet(f) if f.exists() else build_text_edges(kind)


def _period_sic(e: pl.DataFrame, digits: int) -> pl.DataFrame:
    """Adds ``ss``/``sd``: the first ``digits`` SIC digits of source and peer at the latest
    universe formation on or before the edge period."""
    from veyra.links import sic as S

    ms = S.member_sics().select("formation_date", "security_id", "sic")
    fd = ms.select("formation_date").unique().sort("formation_date")
    mp = e.select("period").unique().sort("period").join_asof(
        fd, left_on="period", right_on="formation_date")  # fmt: skip
    s = ms.select("formation_date", "security_id", pl.col("sic").str.slice(0, digits).alias("s"))
    e = e.join(mp, on="period")
    e = e.join(s.rename({"security_id": "src_id", "s": "ss"}), on=["formation_date", "src_id"])
    return e.join(s.rename({"security_id": "dst_id", "s": "sd"}), on=["formation_date", "dst_id"])


def text_graph(p: Panel, kind: str, k: int = 10, outside: str | None = None,
               name: str | None = None) -> R.Graph:  # fmt: skip
    """Top-``k`` text peers; ``outside`` = "sic2" / "sic3" keeps only peers in another
    2- / 3-digit SIC industry than the source."""
    e = text_edges(kind)
    if outside:
        e = _period_sic(e, 2 if outside == "sic2" else 3).filter(pl.col("ss") != pl.col("sd"))
    e = e.select("src_id", "dst_id", "weight", "period", "known")
    return R.from_edges(p, e, name or f"{kind}_k{k}_{outside}", k=k, max_age_days=45)


# --------------------------------------------------------------------------- B10


def pseudo_conglomerate(p: Panel, X: np.ndarray, start: int, window: int = 252,
                        every: int = 21, min_obs: int = 200, min_ind: int = 5
                        ) -> dict[str, np.ndarray]:  # fmt: skip
    """Returns-based style weights of each primary member on leave-one-out SIC2 portfolios of
    X (market-residual returns), estimated every ``every`` sessions on the ``window`` sessions
    before and held fixed until the next estimate. Returns (T, N) daily series: ``fit`` (the
    pseudo-conglomerate return sum_k w_k X_k), ``other`` (the same without the own
    industry) and ``own_w`` (the weight on the own industry)."""
    from scipy.optimize import nnls

    T, N = X.shape
    other = np.full((T, N), np.nan)
    allfit = np.full((T, N), np.nan)
    wown = np.full((T, N), np.nan)
    t0 = max(start, window)
    for t in range(t0, T, every):
        cols = np.flatnonzero(p.primary[t])
        s2 = p.sic2[t, cols].astype(np.int64)
        inds = [g for g in np.unique(s2) if g >= 0 and (s2 == g).sum() >= min_ind]
        if len(inds) < 5:
            continue
        gi = {g: j for j, g in enumerate(inds)}
        t1 = min(t + every, T)
        Xw = X[t - window : t1, cols]  # estimation rows t-window..t-1, then t..t1-1
        Xf = np.where(np.isfinite(Xw), Xw, 0.0)
        cnt_ok = np.isfinite(Xw)
        J = len(inds)
        M = np.zeros((cols.size, J))
        for c, g in enumerate(s2):
            if g in gi:
                M[c, gi[g]] = 1.0
        S = Xf @ M  # (rows, J) sums
        Cn = cnt_ok.astype(np.float64) @ M  # counts
        est = window
        for c in range(cols.size):
            y = Xw[:est, c]
            okr = np.isfinite(y)
            if okr.sum() < min_obs:
                continue
            g = s2[c]
            Sc, Cc = S.copy(), Cn.copy()
            if g in gi:  # leave the firm out of its own industry
                j = gi[g]
                Sc[:, j] -= Xf[:, c]
                Cc[:, j] -= cnt_ok[:, c]
            with np.errstate(invalid="ignore", divide="ignore"):
                P = Sc / Cc
            P = np.nan_to_num(P)
            w, _ = nnls(P[:est][okr], y[okr], maxiter=200)
            fit = P[est:] @ w
            allfit[t:t1, cols[c]] = fit
            if g in gi:
                j = gi[g]
                wown[t:t1, cols[c]] = w[j]
                wo = w.copy()
                wo[j] = 0.0
                other[t:t1, cols[c]] = P[est:] @ wo
            else:
                wown[t:t1, cols[c]] = 0.0
                other[t:t1, cols[c]] = fit
    return {"other": other, "fit": allfit, "own_w": wown}
