"""Earnings event tables for the EV earnings alphas (``dx/ev_earn.py``).

Sources and dating:

- Benzinga releases (``data/clean/benzinga/earnings.parquet``): placed at ``known_best``, the
  first session a 15:30 ET decision can use the release. Consensus values are not strictly
  point in time (bulk edits years later; see the README).
- SEC fundamentals (``data/clean/sec/fundamentals.parquet``): first-reported values,
  ``avail`` = the day after the filing (10-Q/10-K) or, for the items the pipeline dates from
  the 8-K item 2.02 release, the release. Everything here that uses a 10-Q/10-K figure is
  dated by its ``avail`` (rolled to the next session).
- Earnings reaction paths (``data/research/intraday/r2_earnings/paths.parquet``, from the
  intraday round): VWAPs of the headline, call and pre-open windows of each release.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ahead
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.panel import LOOKBACK_SESSIONS

BZ_PATH = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
FUND_PATH = config.DATA_DIR / "clean" / "sec" / "fundamentals.parquet"
PATHS_PATH = config.DATA_DIR / "research" / "intraday" / "r2_earnings" / "paths.parquet"


@lru_cache(maxsize=1)
def bz() -> pl.DataFrame:
    """Benzinga releases mapped to securities, released by ``known_best``."""
    return (
        pl.scan_parquet(BZ_PATH)
        .filter(
            pl.col("security_id").is_not_null()
            & pl.col("known_best").is_not_null()
            & (pl.col("date") <= pl.col("known_best"))
        )  # fmt: skip
        .select(
            "benzinga_id",
            "security_id",
            "cik",
            "date",
            "known_best",
            "fiscal_period",
            "fiscal_year",
            "actual_eps_raw",
            "estimated_eps_raw",
            "revenue_surprise_percent",
            "actual_revenue",
            "estimated_revenue",
        )  # fmt: skip
        .collect()
    )


@lru_cache(maxsize=4)
def fund(item: str) -> pl.DataFrame:
    return (
        pl.scan_parquet(FUND_PATH)
        .filter(pl.col("item") == item)
        .select("cik", "end", "value", "filed", "avail")
        .collect()
    )


def qmonth(end: pl.Expr) -> pl.Expr:
    """Fiscal-quarter key of a period end: year * 12 + month of (end - 15 days), so 52/53-week
    ends (Dec 28 .. Jan 3) fall in the same month."""
    d = end - pl.duration(days=15)
    return d.dt.year().cast(pl.Int32) * 12 + d.dt.month().cast(pl.Int32)


# --------------------------------------------------------------------------- EA1


def surprise_panel(p) -> np.ndarray:
    """(T, N) EPS surprise (actual - consensus, release-date share basis) over the close
    before the release session, clipped at +-10%, at the ``known_best`` session; 0 elsewhere
    (several releases in a session: the last)."""
    e = bz().drop_nulls(["actual_eps_raw", "estimated_eps_raw"])
    r = E.rows(p, e["known_best"].to_numpy())
    c = E.cols(p, e["security_id"].to_list())
    ok = (r < p.T) & (r >= 1) & (c >= 0)
    r, c, e = r[ok], c[ok], e.filter(pl.Series(ok))
    prev = p.close.astype(np.float64)[r - 1, c]
    with np.errstate(invalid="ignore", divide="ignore"):
        s = (e["actual_eps_raw"].to_numpy() - e["estimated_eps_raw"].to_numpy()) / prev
    s = np.clip(s, -0.1, 0.1)
    return E.scatter(p, r, c, s, "last")


# --------------------------------------------------------------------------- EA13


def gaap_match(e: pl.DataFrame) -> pl.DataFrame:
    """Benzinga releases joined to the SEC quarterly GAAP EPS of the quarter they report
    (a quarter ending in the 120 days before the release date, filed between 3 days before and
    75 days after it) with that value's ``avail`` date. Of two such quarters the one public
    first: a late filer's release of April is about the year whose report comes with it, not
    about the March quarter, which nobody can know of before its report in May."""
    q = fund("eps_q").rename({"value": "gaap", "avail": "gaap_avail"})
    return (
        e.drop_nulls("cik")
        .join(q, on="cik")
        .filter(
            (pl.col("end") < pl.col("date"))
            & (pl.col("end") >= pl.col("date") - pl.duration(days=120))
            & (pl.col("filed") >= pl.col("date") - pl.duration(days=3))
            & (pl.col("filed") <= pl.col("date") + pl.duration(days=75))
        )
        .sort("gaap_avail", "end", descending=[False, True])
        .unique("benzinga_id", keep="first", maintain_order=True)
    )


def nongaap_events(p) -> pl.DataFrame:
    """EA13 per release: gap = (street EPS - GAAP EPS) / close before the release, known at
    the later of the release session and the GAAP figure's ``avail`` session (``row``);
    ``first`` is the earliest row it reads (the earlier of the close before the release and
    the GAAP figure's ``avail`` session). Mismatched share bases (street and GAAP of opposite
    magnitude by > 5x with both above 5 cents) are dropped."""
    e = gaap_match(bz().drop_nulls("actual_eps_raw"))
    r_rel = E.rows(p, e["known_best"].to_numpy())
    r_av = E.rows(p, e["gaap_avail"].to_numpy())
    c = E.cols(p, e["security_id"].to_list())
    ok = (r_rel >= 1) & (r_rel < p.T) & (c >= 0)
    e = e.filter(pl.Series(ok))
    r_rel, r_av, c = r_rel[ok], r_av[ok], c[ok]
    prev = p.close.astype(np.float64)[r_rel - 1, c]
    st, ga = e["actual_eps_raw"].to_numpy(), e["gaap"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        ratio = np.abs(st) / np.abs(ga)
        bad = (np.abs(st) > 0.05) & (np.abs(ga) > 0.05) & ((ratio > 5) | (ratio < 0.2)) \
            & (np.sign(st) == np.sign(ga))  # fmt: skip
        gap = np.clip((st - ga) / prev, -0.1, 0.1)
    return pl.DataFrame(
        {
            "col": c,
            "row": np.maximum(r_rel, r_av),
            "gap": gap,
            "date": e["date"].to_numpy(),
            "first": np.minimum(r_rel - 1, r_av),
            "id": e["benzinga_id"],
        }
    ).filter(  # fmt: skip
        pl.Series(~bad & np.isfinite(gap)) & (pl.col("row") < p.T)
    )


def nongaap_panel(p, q: int, hold: int = 126) -> np.ndarray:
    """(T, N) NaN except at each release's known row: the mean gap over the security's last
    ``q`` releases (at least max(1, q // 2) of them) known by then. Releases are ordered by
    the row they are known on (the later of the release and its GAAP figure), then by
    release date: an earlier release whose GAAP figure came late enters only the means from
    its own row on.

    Look-back cap (decision 12), by date: the mean placed on row r is held up to ``hold``
    sessions (``ev_earn``: until the next release, at most 126), so only releases whose
    oldest input (``first``) is at most ``LOOKBACK_SESSIONS - (hold - 1)`` sessions before r
    enter it; a gap in a name's releases never reaches further back. Two releases known on
    the same row: the later release's mean (which includes both) is the one placed; of two of one date
    (a quarter and a year) the one with the higher id."""
    ev = nongaap_events(p).sort("col", "row", "date", "id")
    lo = pl.col("row") - (LOOKBACK_SESSIONS - (hold - 1))
    gaps, oks = [], []
    for k in range(q):  # the k-th release before (0: this one), within the cap
        g = pl.col("gap").shift(k).over("col")
        ok = g.is_not_null() & (pl.col("first").shift(k).over("col") >= lo)
        gaps.append(pl.when(ok).then(g).otherwise(0.0))
        oks.append(ok.cast(pl.Int64))
    n = pl.sum_horizontal(oks)
    ev = ev.with_columns(pl.when(n >= max(1, q // 2)).then(pl.sum_horizontal(gaps) / n).alias("m"))
    ev = ev.drop_nulls("m").sort("row", maintain_order=True)
    return E.scatter_nan(p, ev["row"].to_numpy(), ev["col"].to_numpy(), ev["m"].to_numpy())


# --------------------------------------------------------------------------- EA4


def seasonality_events(p, w: int, n_hist: int = 16, min_hist: int = 10) -> np.ndarray:
    """EA4/C6: (T, N) score in each session of the window [x - w, x + 2] around the expected
    announcement x of a quarter (the same quarter's last release, ``net_income_q`` avail,
    plus 364 days). Score = mean percentile rank (0 smallest .. 1 largest, minus 0.5) of the
    same fiscal quarter's net income among the fiscal quarters known before the window opens
    of the ``n_hist`` before the expected one (at least ``min_hist`` of them and two
    same-quarter values). 16 quarters: the 4-year cap of decision 12 (it was the last 20
    known, which a gap in the filings could stretch further back)."""
    # of two values for one quarter the one published first
    ni = fund("net_income_q").with_columns(qmonth(pl.col("end")).alias("qm")).sort("avail", "end")
    ni = ni.unique(["cik", "qm"], keep="first").sort("cik", "qm")
    ni = E.with_security(ni.with_columns(pl.col("avail").alias("known")), "cik")
    out = np.zeros((p.T, p.N))
    ses = p.dates.astype("datetime64[D]")
    later = ahead.sessions(p)
    for (sid,), g in ni.group_by(["security_id"]):
        j = E.cols(p, [sid])[0]
        if j < 0:
            continue
        g = g.sort("avail", "cik").unique("qm", keep="first").sort("qm")
        qm = g["qm"].to_numpy()
        val = g["value"].to_numpy().astype(np.float64)
        av = g["avail"].to_numpy().astype("datetime64[D]")
        for i in range(len(qm)):
            x = av[i] + np.timedelta64(364, "D")
            rx = int(np.searchsorted(later, x))  # may lie after the last session
            lo = rx - w
            if lo < 1 or lo >= p.T:
                continue
            cut = ses[lo]
            known = av < cut
            # the quarter being expected must not be known yet
            if np.any(known & (qm == qm[i] + 12)):
                continue
            # the n_hist fiscal quarters before the expected one (qm[i] + 12), not the last
            # n_hist known: a gap in the filings never reaches further back
            idx = np.nonzero(known & (qm > qm[i] + 12 - 3 * n_hist - 1))[0]
            idx = idx[np.argsort(qm[idx])][-n_hist:]
            if idx.size < min_hist:
                continue
            v = val[idx]
            if not np.all(np.isfinite(v)):
                keep = np.isfinite(v)
                idx, v = idx[keep], v[keep]
                if idx.size < min_hist:
                    continue
            pr = np.argsort(np.argsort(v)) / (v.size - 1)
            same = (qm[idx] - (qm[i] + 12)) % 12 == 0
            if same.sum() < 2:
                continue
            s = pr[same].mean() - 0.5
            hi = min(rx + 2, p.T - 1)
            out[lo : hi + 1, j] = s
    return out


# --------------------------------------------------------------------------- EA15


def cfo_surprise_panel(p, n_std: int = 8, min_std: int = 4) -> np.ndarray:
    """EA15: (T, N) NaN except at the session a quarter's operating cash flow and its assets
    and the year-ago one are all available (the latest ``avail``): (CFO_q - CFO_{q-4}) / assets, over the std of
    the previous ``n_std`` such seasonal differences (at least ``min_std``). A difference public
    only after a later quarter's is left out (``_fn_data.in_order``): the later quarter's spread
    was taken without it."""
    from veyra.research.alphas.dx._fn_data import in_order

    cf = fund("cfo_q").with_columns(qmonth(pl.col("end")).alias("qm"))
    cf = cf.sort("avail", "end").unique(["cik", "qm"], keep="first")
    at = fund("assets").with_columns(qmonth(pl.col("end")).alias("qm")).sort("avail", "end") \
        .unique(["cik", "qm"], keep="first") \
        .select("cik", "qm", pl.col("value").alias("at"), pl.col("avail").alias("at_avail"))  # fmt: skip
    prev = cf.select("cik", (pl.col("qm") + 12).alias("qm"), pl.col("value").alias("v4"),
                     pl.col("avail").alias("a4"))  # fmt: skip
    d = cf.join(prev, on=["cik", "qm"], how="inner").join(at, on=["cik", "qm"], how="left")
    d = (
        d.filter(pl.col("at") > 0)
        .with_columns(((pl.col("value") - pl.col("v4")) / pl.col("at")).alias("ds"),
                      pl.max_horizontal("avail", "at_avail", "a4").alias("known"))
    )  # fmt: skip
    d = in_order(d, "known").sort("cik", "qm")
    d = d.with_columns(
        pl.col("ds").shift(1).rolling_std(n_std, min_samples=min_std).over("cik").alias("sd")
    )
    d = d.with_columns((pl.col("ds") / pl.col("sd").clip(1e-4)).alias("z")).drop_nulls("z")
    d = E.with_security(d, "cik")
    r = E.rows(p, d["known"].to_numpy())
    c = E.cols(p, d["security_id"].to_list())
    return E.scatter_nan(p, r, c, np.clip(d["z"].to_numpy(), -10, 10))


# --------------------------------------------------------------------------- EA11


def reaction_split_panel(p, c) -> np.ndarray:
    """EA11: (T, N) at each release's reaction session d (known at its close): the call
    window's move (VWAP after the call over VWAP after the headline, SPY-adjusted) plus the
    open-to-close log return of d (minus the equal-weighted member mean), over the 63-session
    volatility through d-1; 0 elsewhere. Releases without a call window use the open-to-close
    part only."""
    pa = pl.read_parquet(PATHS_PATH, columns=["security_id", "session", "h_px", "c_px",
                                              "spy_h_px", "spy_c_px"])  # fmt: skip
    E.require_through(pa, "session", p, "r2_earnings paths.parquet")
    pa = pa.unique(["security_id", "session"], keep="first")
    r = E.rows(p, pa["session"].to_numpy())
    j = E.cols(p, pa["security_id"].to_list())
    ok = (
        (j >= 0) & (r < p.T) & (E.date_of(p, r) == pa["session"].to_numpy().astype("datetime64[D]"))
    )
    pa, r, j = pa.filter(pl.Series(ok)), r[ok], j[ok]
    with np.errstate(invalid="ignore", divide="ignore"):
        cs = np.log(pa["c_px"].to_numpy() / pa["h_px"].to_numpy()) - np.log(
            pa["spy_c_px"].to_numpy() / pa["spy_h_px"].to_numpy()
        )
    cs = np.nan_to_num(np.asarray(cs, dtype=np.float64))
    lid = np.asarray(c.lr_id, dtype=np.float64)  # a float32 row mean depends on the layout
    mid = np.nanmean(np.where(p.member, lid, np.nan), axis=1)
    oc = lid[r, j] - mid[r]
    from veyra.research import ops

    sd = ops.delay(c.vol63, 1)[r, j]
    with np.errstate(invalid="ignore", divide="ignore"):
        s = (cs + oc) / sd
    return E.scatter(p, r, j, np.clip(s, -10, 10), "last")


# --------------------------------------------------------------------------- EA2 / EA3 inputs


def rev_surprise_panel(p) -> np.ndarray:
    """(T, N) NaN except at each release's ``known_best`` session: Benzinga revenue surprise
    in percent of the estimate, clipped at +-50%."""
    e = bz().drop_nulls("revenue_surprise_percent")
    r = E.rows(p, e["known_best"].to_numpy())
    c = E.cols(p, e["security_id"].to_list())
    v = np.clip(e["revenue_surprise_percent"].to_numpy().astype(np.float64), -0.5, 0.5)
    return E.scatter_nan(p, r, c, v)


def release_rows(p) -> np.ndarray:
    """(T, N) 1 at each Benzinga release's ``known_best`` session (with an EPS actual)."""
    e = bz().drop_nulls("actual_eps_raw")
    return E.scatter(p, E.rows(p, e["known_best"].to_numpy()),
                     E.cols(p, e["security_id"].to_list()), 1.0, "max")  # fmt: skip


def resid_reaction_panel(p, c, train: int = 504, min_train: int = 500) -> np.ndarray:
    """EA3: (T, N) at row a+1 of each release (known session a): the 2-session
    industry-relative log return over sessions a and a+1 minus its prediction from the EPS and
    revenue surprise percentile ranks. The OLS is refitted each month on releases whose
    reaction was complete before the month began (the previous ``train`` sessions), those of
    universe members of the session; ranks are against that training sample. 0 elsewhere."""
    ev = np.nan_to_num(release_rows(p)) > 0
    es = surprise_panel(p)
    rs = rev_surprise_panel(p)
    rel = np.nan_to_num(c.rel_lr)
    r, j = np.nonzero(ev)
    keep = r + 1 < p.T
    r, j = r[keep], j[keep]
    y = rel[r, j] + rel[r + 1, j]
    x1 = es[r, j]
    x2 = rs[r, j]
    out = np.zeros((p.T, p.N))
    months = p.dates.astype("datetime64[M]")
    m_ev = months[r + 1]
    member = np.asarray(p.member)[r, j]
    for m in np.unique(m_ev):
        cur = m_ev == m
        start = int(np.searchsorted(months, m))
        tr = (r + 1 < start) & (r + 1 >= start - train) & np.isfinite(y) & member
        if tr.sum() < min_train:
            continue

        def prank(v, ref):
            ref = np.sort(ref[np.isfinite(ref)])
            if ref.size < 50:
                return np.zeros(v.size)
            q = np.searchsorted(ref, v, side="right") / ref.size - 0.5
            return np.where(np.isfinite(v), q, 0.0)

        a1t, a2t = prank(x1[tr], x1[tr]), prank(x2[tr], x2[tr])
        X = np.column_stack([np.ones(tr.sum()), a1t, a2t])
        b, *_ = np.linalg.lstsq(X, y[tr], rcond=None)
        a1c, a2c = prank(x1[cur], x1[tr]), prank(x2[cur], x2[tr])
        pred = b[0] + b[1] * a1c + b[2] * a2c
        res = y[cur] - pred
        out[r[cur] + 1, j[cur]] = np.where(np.isfinite(res), res, 0.0)
    return out


def concord_panel(p) -> np.ndarray:
    """EA2: at each release's known session, +1 EPS and revenue both beat, -1 both miss,
    -0.25 EPS beat with a revenue miss, +0.25 EPS miss with a revenue beat; 0 when either is
    missing or zero."""
    es = surprise_panel(p)
    rs = np.nan_to_num(rev_surprise_panel(p))
    a, b = np.sign(es), np.sign(rs)
    s = np.where((a > 0) & (b > 0), 1.0, 0.0) + np.where((a < 0) & (b < 0), -1.0, 0.0) \
        + np.where((a > 0) & (b < 0), -0.25, 0.0) + np.where((a < 0) & (b > 0), 0.25, 0.0)  # fmt: skip
    return s


# --------------------------------------------------------------------------- EA5 / EA17


def accel_panel(p, mcap: np.ndarray) -> np.ndarray:
    """EA5: (T, N) NaN except where a quarter's net income becomes available: [(NI_q -
    NI_q-4) - (NI_q-1 - NI_q-5)] / market cap at that session (the latest quarter's, when
    several become available at once)."""
    ni = fund("net_income_q").with_columns(qmonth(pl.col("end")).alias("qm"))
    ni = ni.sort("avail", "end").unique(["cik", "qm"], keep="first")
    base = ni.select("cik", "qm", "value", "avail")
    for k in (1, 4, 5):
        base = base.join(ni.select("cik", (pl.col("qm") + 3 * k).alias("qm"),
                                   pl.col("value").alias(f"v{k}"),
                                   pl.col("avail").alias(f"a{k}")),
                         on=["cik", "qm"], how="inner")  # fmt: skip
    base = base.with_columns(
        ((pl.col("value") - pl.col("v4")) - (pl.col("v1") - pl.col("v5"))).alias("acc"),
        pl.max_horizontal("avail", "a1", "a4", "a5").alias("known"),
    )
    base = E.with_security(base, "cik").sort("cik", "qm")
    r = E.rows(p, base["known"].to_numpy())
    c = E.cols(p, base["security_id"].to_list())
    ok = (r < p.T) & (c >= 0)
    r, c = r[ok], c[ok]
    mc = mcap[r, c]
    with np.errstate(invalid="ignore", divide="ignore"):
        v = base["acc"].to_numpy()[ok] / mc
    return E.scatter_nan(p, r, c, np.clip(v, -0.2, 0.2))


def gm_surprise_panel(p, n_std: int = 8, min_std: int = 4) -> np.ndarray:
    """EA17: (T, N) NaN except where a quarter's gross profit becomes available (and the
    year-ago one is): the seasonal
    difference of gross margin (gross profit / revenue) over the std of the previous
    ``n_std`` seasonal differences (as ``cfo_surprise_panel``, without a difference public only
    after a later quarter's)."""
    from veyra.research.alphas.dx._fn_data import in_order

    gp = fund("gross_profit_q").with_columns(qmonth(pl.col("end")).alias("qm")).sort("avail", "end") \
        .unique(["cik", "qm"], keep="first")  # fmt: skip
    rv = fund("revenue_q").with_columns(qmonth(pl.col("end")).alias("qm")).sort("avail", "end") \
        .unique(["cik", "qm"], keep="first").select("cik", "qm", pl.col("value").alias("rev"),
                                                    pl.col("avail").alias("ra"))  # fmt: skip
    d = (
        gp.join(rv, on=["cik", "qm"], how="inner")
        .filter(pl.col("rev") > 0)
        .with_columns(
            (pl.col("value") / pl.col("rev")).clip(-2, 1).alias("gm"),
            pl.max_horizontal("avail", "ra").alias("known"),
        )
    )
    prev = d.select("cik", (pl.col("qm") + 12).alias("qm"), pl.col("gm").alias("gm4"),
                    pl.col("known").alias("k4"))  # fmt: skip
    d = (
        d.join(prev, on=["cik", "qm"], how="inner").with_columns(
            (pl.col("gm") - pl.col("gm4")).alias("ds"),
            pl.max_horizontal("known", "k4").alias("known"),
        )  # fmt: skip
    )
    d = in_order(d, "known").sort("cik", "qm")
    d = d.with_columns(
        pl.col("ds").shift(1).rolling_std(n_std, min_samples=min_std).over("cik").alias("sd")
    )
    d = d.with_columns((pl.col("ds") / pl.col("sd").clip(1e-3)).alias("z")).drop_nulls("z")
    d = E.with_security(d, "cik")
    return E.scatter_nan(p, E.rows(p, d["known"].to_numpy()),
                         E.cols(p, d["security_id"].to_list()),
                         np.clip(d["z"].to_numpy(), -10, 10))  # fmt: skip


# --------------------------------------------------------------------------- EA7 / EA8


def expected_ahead(ea: np.ndarray, p, lo: int, hi: int, slack: int = 10) -> np.ndarray:
    """(T, N) bool: row t has an expected release date x in [t + lo, t + hi] (x = the first
    session on or after a release's date + 364 days) and the name has not released in rows
    x - ``slack`` .. min(x - 1, t). Only releases known by t's close cancel an expected date:
    an early release after t must not (that would read the future)."""
    e = np.nan_to_num(ea) > 0
    T, N = e.shape
    ses = p.dates.astype("datetime64[D]")
    end = T + max(hi, 0)  # expected dates after the last session count for the last rows
    marks = np.zeros((end, N), bool)
    r, j = np.nonzero(e)
    x = ahead.rows(p, ses[r] + np.timedelta64(364, "D"))
    ok = x < end
    marks[x[ok], j[ok]] = True
    cum = np.vstack([np.zeros((1, N), np.int64), np.cumsum(e, axis=0)])  # releases in rows < i
    t = np.arange(T)
    out = np.zeros(e.shape, bool)
    for d in range(lo, hi + 1):
        ts = t[t + d >= 0]
        xs = ts + d
        a = np.minimum(np.maximum(xs - slack, 0), ts + 1)
        b = np.maximum(np.minimum(xs, ts + 1), a)  # rows a .. b-1
        out[ts] |= marks[xs] & (cum[b] == cum[a])
    return out


def expected_rows(ea: np.ndarray, p, slack: int = 10) -> np.ndarray:
    """(T, N) bool: session t is the expected date of a release, i.e. the first session on or
    after (a release's date + 364 days), unless the name already released in the ``slack``
    sessions before t."""
    return expected_ahead(ea, p, 0, 0, slack)


def overdue_panel(p, ea: np.ndarray, k: int, cap: int = 30) -> np.ndarray:
    """EA7: (T, N) -1 from the k-th session after an expected date until the name releases
    (at most ``cap`` sessions after the expected date); 0 elsewhere."""
    exp = expected_rows(ea, p)
    e = np.nan_to_num(ea) > 0
    T, N = e.shape
    out = np.zeros((T, N))
    age = np.full(N, 10**6)
    for t in range(T):
        age = np.where(exp[t], 0, age + 1)
        age = np.where(e[t], 10**6, age)  # a release ends the episode
        live = (age >= k) & (age <= cap)
        out[t, live] = -1.0
    return out


def premium_panel(p, ea: np.ndarray, w: int) -> np.ndarray:
    """EA8: (T, N) +1 from w sessions before an expected date through the session after it
    (until a release in the ``slack`` sessions before the date is known; the window stops at
    the session after the actual release)."""
    live = expected_ahead(ea, p, -1, w)  # an expected date in [t - 1, t + w]
    e = (np.nan_to_num(ea) > 0).astype(np.float64)
    # stop from the second session after a release (a release in rows t-w-3 .. t-2)
    sh = np.zeros_like(e)
    sh[2:] = e[:-2]
    done = E.box(sh, w + 2) > 0
    return np.where(live & ~done, 1.0, 0.0)


# --------------------------------------------------------------------------- EA6 / EA14


def streak_panel(p, cap: int) -> np.ndarray:
    """EA6: (T, N) at each release's known session: the EPS surprise over the previous close
    (as ``surprise_panel``) times 1 + the number of immediately preceding releases with a
    surprise of the same sign (at most ``cap``)."""
    e = bz().drop_nulls(["actual_eps_raw", "estimated_eps_raw"])
    r = E.rows(p, e["known_best"].to_numpy())
    c = E.cols(p, e["security_id"].to_list())
    ok = (r < p.T) & (r >= 1) & (c >= 0)
    e = e.filter(pl.Series(ok)).with_columns(pl.Series("r", r[ok]), pl.Series("c", c[ok]))
    prev = p.close.astype(np.float64)[e["r"].to_numpy() - 1, e["c"].to_numpy()]
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.clip((e["actual_eps_raw"].to_numpy() - e["estimated_eps_raw"].to_numpy()) / prev,
                    -0.1, 0.1)  # fmt: skip
    e = e.with_columns(pl.Series("s", s)).filter(pl.col("s").is_finite())
    e = e.sort("c", "r").unique(["c", "r"], keep="last").sort("c", "r")
    sg = np.sign(e["s"].to_numpy())
    cc = e["c"].to_numpy()
    k = np.zeros(e.height)
    for i in range(1, e.height):
        if cc[i] == cc[i - 1] and sg[i] != 0 and sg[i] == sg[i - 1]:
            k[i] = k[i - 1] + 1
    mult = 1 + np.minimum(k, cap)
    return E.scatter(p, e["r"].to_numpy(), cc, e["s"].to_numpy() * mult, "last")


def penny_panel(p, accr_pct: np.ndarray) -> np.ndarray:
    """EA14: (T, N) at each release's known session: -1 for a beat of 0-1 cent with
    accruals in the top tercile (``accr_pct`` >= 2/3 at the session before), +1 for a miss
    of up to 1 cent with accruals in the bottom tercile; 0 otherwise."""
    e = bz().drop_nulls(["actual_eps_raw", "estimated_eps_raw"])
    r = E.rows(p, e["known_best"].to_numpy())
    c = E.cols(p, e["security_id"].to_list())
    ok = (r < p.T) & (r >= 1) & (c >= 0)
    r, c, e = r[ok], c[ok], e.filter(pl.Series(ok))
    d = np.round(e["actual_eps_raw"].to_numpy() - e["estimated_eps_raw"].to_numpy(), 4)
    a = accr_pct[r - 1, c]
    s = np.where((d >= 0) & (d <= 0.01) & (a >= 2 / 3), -1.0,
                 np.where((d < 0) & (d >= -0.01) & (a <= 1 / 3), 1.0, 0.0))  # fmt: skip
    return E.scatter(p, r, c, s, "last")
