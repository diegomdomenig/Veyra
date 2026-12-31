"""Daily ideas, group FN, smaller sleeves (fundamental_alt.md CA11, CA12, SG3, GV3, AT3, HC8).
Grids fixed in ``GRID`` before evaluation (see ``fn_fund``).

**Dividends (CA11, CA12)** come from the panel's own ex-dividend cash amounts (``p.div``, per
share, made comparable across splits with ``p.split``), so each change is dated at its
ex-date, two to four weeks after the declaration that made it public: conservative (no
look-ahead) but later than the market saw it. Declaration dates exist for only ~70% of
Massive's rows, so they are not used. A payment is "regular" when it follows the previous one
by 40-100 sessions and is at most 3x its size; others are treated as specials and skipped.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _fn_data as D

YEAR = 252
CONSUMER_SIC = (20, 21, 22, 23, 25, 31, 39, 52, 53, 54, 55, 56, 57, 58, 59, 70, 72, 78, 79)

GRID: dict[str, dict] = {
    # CA11: sessions a dividend initiation / raise / cut is held
    "div_change_drift": {"param": "h", "values": (60, 120, 240), "base": 120},
    # CA12: sessions a missed (or beaten) habitual raise is held
    "div_raise_miss": {"param": "h", "values": (32, 63, 126), "base": 63},
    # SG3: sessions the major-customer change is held after the 10-K
    "customer_conc_change": {"param": "h", "values": (63, 126, 252), "base": 126},
    # GV3: sessions of federal obligations (annualised) against TTM revenue
    "gov_dependency": {"param": "w", "values": (126, 252, 504), "base": 252},
    # AT3: sessions of the year-on-year view growth window
    "wiki_demand_trend": {"param": "w", "values": (32, 63, 126), "base": 63},
    # HC8: sessions over which recalls are counted
    "recall_cluster": {"param": "w", "values": (126, 252, 504), "base": 252},
}


# --------------------------------------------------------------------------- dividends


INIT_GAP = 504  # sessions without any dividend before an initiation


def dividend_events(div: np.ndarray, split: np.ndarray,
                    bar: np.ndarray | None = None) -> dict[str, np.ndarray]:  # fmt: skip
    """(T, N) dividend event panels from ex-date amounts: ``raise`` (relative change of a
    regular payment against the previous regular one, split-adjusted; NaN elsewhere),
    ``init`` (1 at a payment with no dividend of any kind in the previous ``INIT_GAP`` (504)
    sessions, when the security had a bar (``bar``, (T, N) bool; every session when None)
    504 sessions earlier: a first in-panel payment of a new id, a spin-off or an identity
    re-cut is not an initiation), ``omit`` (1 at the session a regular quarterly payer passes
    1.5x its last gap + 10 sessions without paying)."""
    T, N = div.shape
    if bar is None:
        bar = np.ones((T, N), bool)
    sp = np.where(np.isfinite(split) & (split > 0), split, 1.0)
    cum = np.cumprod(sp, axis=0)  # shares per original share, incl. this session's split
    rz = np.full((T, N), np.nan)
    init = np.zeros((T, N))
    omit = np.zeros((T, N))
    for j in range(N):
        idx = np.flatnonzero(np.isfinite(div[:, j]) & (div[:, j] > 0))
        if idx.size == 0:
            continue
        amt = div[idx, j] * cum[idx, j]  # in current-share terms
        prev_t, prev_a = -(10**9), np.nan
        last = -(10**9)  # the previous payment of any kind (specials too)
        for t, a in zip(idx, amt, strict=True):
            gap = t - prev_t
            quiet = t - last >= INIT_GAP
            last = t
            if gap >= INIT_GAP:  # a new series (an initiation if long quiet and listed then)
                if quiet and t >= INIT_GAP and bar[t - INIT_GAP, j]:
                    init[t, j] = 1.0
                prev_t, prev_a = t, a
                continue
            regular = 40 <= gap <= 100 and np.isfinite(prev_a) and a <= 3 * prev_a
            if regular:
                rz[t, j] = a / prev_a - 1.0
                prev_t, prev_a = t, a
            elif gap > 100:  # irregular spacing restarts the series
                prev_t, prev_a = t, a
            # gap < 40 or > 3x: a special, skipped
        # omissions: a quarterly payer goes quiet
        pt, pg = None, None
        for k in range(len(idx)):
            t = idx[k]
            if pt is not None and 40 <= t - pt <= 100:
                pg = t - pt
            nxt = idx[k + 1] if k + 1 < len(idx) else T
            if pg is not None:
                due = t + int(1.5 * pg) + 10
                if due < nxt and due < T:
                    omit[due, j] = 1.0
            pt = t
    return {"raise": rz, "init": init, "omit": omit}


def _divs(p, c) -> dict[str, np.ndarray]:
    def f():
        e = dividend_events(
            p.div.astype(np.float64), p.split.astype(np.float64), np.isfinite(p.ret)
        )
        return np.stack([e["raise"], e["init"], e["omit"]])

    a = c.get("dx_fnm_div", lambda: D.cached(p, "div_events", f))
    return {"raise": a[0], "init": a[1], "omit": a[2]}


def div_change_drift(p, c, h: int) -> np.ndarray:
    d = _divs(p, c)
    r = d["raise"]
    ev = np.full(r.shape, np.nan)
    ev[np.isfinite(r) & (r > 0.15)] = 1.0
    ev[np.isfinite(r) & (r < -0.10)] = -1.0
    ev[np.isfinite(r) & (r >= -0.10) & (r <= 0.15)] = 0.0  # an ordinary payment ends the hold
    ev[d["init"] > 0] = 1.0
    ev[d["omit"] > 0] = -1.0
    return np.where(c.univ, E.hold(ev, h), np.nan)


def div_raise_miss(p, c, h: int) -> np.ndarray:
    r = _divs(p, c)["raise"]
    # the largest raise within +-25 sessions of 1, 2 and 3 years before
    lag = [ops.ts_max(ops.delay(r, YEAR * k - 25), 51, min_periods=1) for k in (1, 2, 3)]
    L = np.stack(lag)
    raised = (L > 0.005).sum(axis=0)
    with np.errstate(all="ignore"):
        expected = np.nanmedian(np.where(L > 0.005, L, np.nan), axis=0)
    ev = np.where(np.isfinite(r) & (raised >= 2), r - expected, np.nan)
    ev = np.where(np.isfinite(r) & ~np.isfinite(ev), 0.0, ev)  # other regular payments end the hold
    return np.where(c.univ, E.hold(ev, h), np.nan)


# --------------------------------------------------------------------------- SG3


def _customers() -> pl.DataFrame:
    m = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "text" / "major_customers.parquet")
    m = m.filter(
        pl.col("form").is_in(["10-K", "10-K/A", "10-KT"]) & ~pl.col("combined").fill_null(False)
    )
    f = (
        m.group_by("cik", "accn", "period", "known")
        .agg(pl.col("pct").max().alias("top"), (pl.col("pct") >= 10).sum().alias("n10"))
        .sort("cik", "known")
        .unique(["cik", "period"], keep="first", maintain_order=True)
    )
    f = f.with_columns(
        pl.col("top").shift(1).over("cik").alias("top_prev"),
        pl.col("period").shift(1).over("cik").alias("period_prev"),
    )
    # the previous filing must be about the previous fiscal year
    ok = (pl.col("period") - pl.col("period_prev")).dt.total_days().is_between(300, 430)
    return f.with_columns(
        pl.when(ok).then(pl.col("top") - pl.col("top_prev")).otherwise(None).alias("x"),
        pl.col("period").alias("end"), pl.col("known").alias("avail"),
    )  # fmt: skip


def customer_conc_change(p, c, h: int) -> np.ndarray:
    def f():
        v, s = D.lay(p, _customers())
        return np.stack([v, D.age(s)])

    a = c.get("dx_fnm_sg3", lambda: D.cached(p, "customers_sg3", f))
    return np.where(a[1] < h, a[0], np.nan)


# --------------------------------------------------------------------------- GV3, AT3, HC8


def gov_dependency(p, c, w: int) -> np.ndarray:
    from veyra.research.alphas.dx import fn_alt as A

    o = ops.ts_sum(A._oblig(p, c), w, min_periods=1) * (YEAR / w)
    with np.errstate(divide="ignore", invalid="ignore"):
        s = np.maximum(o, 0) / c.fund("revenue_ttm")
    return np.where(c.univ & np.isfinite(s), s, np.nan)


def wiki_demand_trend(p, c, w: int) -> np.ndarray:
    from veyra.research.alphas.dx import fn_alt as A

    lv = A._log_views(p, c)
    m = ops.ts_mean(lv, w, min_periods=max(w // 2, 5))
    g = m - ops.delay(m, YEAR)
    consumer = np.isin(c.sic, CONSUMER_SIC)
    return np.where(c.univ & consumer, g, np.nan)


def recall_cluster(p, c, w: int) -> np.ndarray:
    from veyra.research.alphas.dx import fn_alt as A

    def fr():
        r = pl.read_parquet(config.DATA_DIR / "clean" / "alt" / "fda" / "recalls.parquet",
                            columns=["security_id", "known", "classification", "event_id",
                                     "center_classification_date"])  # fmt: skip
        # classified after the report: from the day after the classification
        classed = pl.col("center_classification_date") + pl.duration(days=1)
        r = r.with_columns(pl.max_horizontal("known", classed).alias("known")).sort("known")
        r = r.unique(["security_id", "event_id", "classification"], keep="first",
                     maintain_order=True)  # fmt: skip
        return r.with_columns(
            pl.when(pl.col("classification") == "Class I").then(3.0)
            .when(pl.col("classification") == "Class II").then(1.0).otherwise(0.0).alias("wt")
        )  # fmt: skip

    x = A._place(p, c, "recalls", fr, "wt")
    s = ops.ts_sum(x, w, min_periods=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        v = s / (c.fund("revenue_ttm") / 1e9)
    recaller = ops.ts_sum(x, 3 * YEAR, min_periods=1) > 0
    return np.where(c.univ & recaller & np.isfinite(v), -v, np.nan)


for _id, _nm, _desc, _hz, _fn in [
    ("CA11", "div_change_drift",
     "Dividend changes at the ex-date: +1 for initiations (first payment in 504 sessions) and "
     "raises over 15%, -1 for cuts over 10% and for an omitted quarterly payment (1.5x the "
     "last gap + 10 sessions), held h sessions (a later ordinary payment ends it)",
     "3-6m", div_change_drift),
    ("CA12", "div_raise_miss",
     "Missed habitual raise: at a regular ex-date where the firm raised around the same date "
     "in at least 2 of the last 3 years, the raise minus the median of those raises; held h "
     "sessions", "1-3m", div_raise_miss),
    ("SG3", "customer_conc_change",
     "Major-customer change: change in the largest 10%-customer share (10-K text) against the "
     "previous fiscal year, held h sessions after the 10-K", "3-6m", customer_conc_change),
    ("GV3", "gov_dependency",
     "Government dependency: USAspending obligations known over the last w sessions "
     "(annualised) / TTM revenue", "6-12m", gov_dependency),
    ("AT3", "wiki_demand_trend",
     "Consumer demand trend: mean log Wikipedia desktop views over w sessions minus the same a "
     "year earlier, consumer-facing SIC2 only", "3-6m", wiki_demand_trend),
    ("HC8", "recall_cluster",
     "Recall cluster: minus FDA Class I (3) and Class II (1) recalls over w sessions per $bn "
     "of TTM revenue, firms with a recall in the last 3 years", "3-6m", recall_cluster),
]:  # fmt: skip
    D.register(GRID, _id, _nm, _desc, _hz, _fn)


# --------------------------------------------------------------------------- SG4 (a)

SEGMENTS = config.DATA_DIR / "clean" / "sec" / "fsds" / "segments.parquet"
GRID["segment_mix_shift"] = {"param": "h", "values": (63, 126, 252), "base": 126}  # SG4 hold


def segment_mix() -> pl.DataFrame:
    """Per 10-K (first filing of each fiscal year): change in the revenue share of the
    segment that had the highest operating margin in the prior year, both years read from the
    same filing (its comparative column), so a redefinition restated in that filing does not
    break the series. Segments need revenue > 0 in both years and operating income in the
    prior year; at least 2 such segments."""
    s = (
        pl.scan_parquet(SEGMENTS)
        .filter(
            (pl.col("axis") == "BusinessSegments")
            & (pl.col("qtrs") == 4)
            & pl.col("item").is_in(["revenue", "op_income"])
            & pl.col("axis2").is_null()
            & pl.col("consolidation").is_null()
            & pl.col("form").is_in(["10-K", "10-K/A", "10-KT"])
            & pl.col("value").is_not_null()
        )  # fmt: skip
        .select("cik", "accn", "item", "end", "member", "value", "period", "known")
        .collect()
        .unique(["accn", "item", "end", "member"], keep="first", maintain_order=True)
    )
    first = (
        s.group_by("cik", "period", "accn").agg(pl.col("known").min())
        .sort("known", "accn").unique(["cik", "period"], keep="first", maintain_order=True)
    )  # fmt: skip
    return mix_from_rows(s.join(first.select("accn"), on="accn"))


def mix_from_rows(s: pl.DataFrame) -> pl.DataFrame:
    """``segment_mix`` from segment rows (cik, accn, item, end, member, value, period, known)
    of one filing per fiscal year."""
    w = s.pivot(
        on="item", index=["cik", "accn", "period", "known", "end", "member"], values="value"
    )
    cur = w.filter(pl.col("end") == pl.col("period")).select(
        "cik", "accn", "period", "known", "member", pl.col("revenue").alias("rev1")
    )
    prev = w.filter((pl.col("period") - pl.col("end")).dt.total_days().is_between(300, 430)).select(
        "accn", "member", pl.col("revenue").alias("rev0"), pl.col("op_income").alias("oi0")
    )
    j = cur.join(prev, on=["accn", "member"]).filter((pl.col("rev1") > 0) & (pl.col("rev0") > 0))
    j = j.with_columns(
        (pl.col("rev1") / pl.col("rev1").sum().over("accn")).alias("sh1"),
        (pl.col("rev0") / pl.col("rev0").sum().over("accn")).alias("sh0"),
        (pl.col("oi0") / pl.col("rev0")).alias("m0"),
        pl.col("oi0").is_not_null().sum().over("accn").alias("n_oi"),
    ).filter((pl.col("n_oi") >= 2) & pl.col("m0").is_not_null())
    top = j.sort("accn", "m0", "member", descending=[False, True, False])
    top = top.unique("accn", keep="first", maintain_order=True)
    return top.select("cik", pl.col("period").alias("end"), (pl.col("sh1") - pl.col("sh0")).alias("x"),
                      pl.col("known").alias("avail"))  # fmt: skip


def segment_mix_shift(p, c, h: int) -> np.ndarray:
    def f():
        v, s = D.lay(p, segment_mix())
        return np.stack([v, D.age(s)])

    a = c.get("dx_fnm_sg4", lambda: D.cached(p, "segments_sg4", f))
    return np.where(c.univ & (a[1] < h), a[0], np.nan)


D.register(
    GRID, "SG4", "segment_mix_shift",
    "Segment mix shift (a): change in the revenue share of the prior year's highest-margin "
    "business segment, both years from the same 10-K, held h sessions after it", "3-6m",
    segment_mix_shift,
)  # fmt: skip


# --------------------------------------------------------------------------- GV5

GRID["congress_cluster"] = {"param": "w", "values": (30, 60, 120), "base": 60}  # GV5 window
CONGRESS = config.DATA_DIR / "clean" / "alt" / "gov" / "congress_trades.parquet"


def congress_signs() -> pl.DataFrame:
    """One row per (member, security, known day) of reported stock trades: +1 when the
    member's purchases that day outnumber sales, -1 for the reverse (ties and exchanges
    dropped). Private research only (5 U.S.C. app. 105(c))."""
    d = (
        pl.scan_parquet(CONGRESS)
        .filter(pl.col("security_id").is_not_null() & pl.col("known").is_not_null())
        .filter(
            ~pl.col("asset_type").is_in(
                ["Stock Option", "OP", "GS", "Municipal Security", "OT", "Other"]
            )
            | pl.col("asset_type").is_null()
        )  # fmt: skip
        .with_columns(
            pl.when(pl.col("type") == "Purchase")
            .then(1)
            .when(pl.col("type").str.starts_with("Sale"))
            .then(-1)
            .otherwise(0)
            .alias("s")
        )  # fmt: skip
        .group_by("member", "security_id", "known")
        .agg(pl.col("s").sum())
        .filter(pl.col("s") != 0)
        .select("security_id", "known", pl.col("s").sign().cast(pl.Float64).alias("s"))
        .collect()
    )
    return d


def congress_cluster(p, c, w: int) -> np.ndarray:
    def f():
        d = congress_signs()
        return D.event_counts(
            p, d["security_id"].to_list(), d["known"].to_numpy(), d["s"].to_numpy()
        )

    e = c.get("dx_fnm_gv5", lambda: D.cached(p, "congress_gv5", f))
    s = ops.ts_sum(e, w, min_periods=1)
    started = (p.dates >= np.datetime64("2014-06-01"))[:, None]  # reports start in 2014
    return np.where(c.univ & started, s, np.nan)


D.register(
    GRID, "GV5", "congress_cluster",
    "Congress cluster: net number of member-days with reported purchases minus sales of the "
    "stock (periodic transaction reports, dated the session after filing) over w sessions; "
    "no leadership weight (no committee/leadership table)", "1-3m", congress_cluster,
)  # fmt: skip


# --------------------------------------------------------------------------- AT4

GRID["attention_no_materiality"] = {"param": "w", "values": (2, 3, 6), "base": 3}  # AT4 window
JEV_ANON = config.DATA_DIR / "research" / "news_jev" / "v1" / "anon"
# Sessions the Jev v1 answers cover (articles published 2012-2021): a data-coverage fact,
# not a research window. AT4 is NaN outside it rather than reading "no material news".
JEV_FIRST, JEV_END = np.datetime64("2012-01-01"), np.datetime64("2022-01-01")


NEWS = config.DATA_DIR / "clean" / "benzinga" / "news.parquet"


def jev_articles(min_mat: int = 0) -> pl.DataFrame:
    """Cached Jev v1 answers (anonymised) with materiality >= ``min_mat``: security_id,
    materiality, ts (publication, New York), known (first date a 15:30 decision can use the
    article: ``published`` by the cutoff rule (15:30, 12:30 on an early close; a calendar date,
    callers roll it to a session), never before the article's ``known`` in ``news.parquet``,
    which waits for backdated articles (``id_lag_days``) to appear). Cached LLM answers only,
    no new calls."""
    import glob

    from veyra.qa.nyse_calendar import known_date_expr

    d = (
        pl.scan_parquet(glob.glob(str(JEV_ANON / "*.parquet")))
        .filter(pl.col("materiality") >= min_mat)
        .select(
            "id",
            "security_id",
            "materiality",
            pl.col("published").dt.convert_time_zone("America/New_York").alias("ts"),
        )  # fmt: skip
        .drop_nulls()
        .with_columns(known_date_expr(pl.col("ts")).alias("k_pub"))
        .collect()
    )
    nk = (pl.scan_parquet(NEWS).select("id", pl.col("known").alias("k_news"))
          .filter(pl.col("id").is_in(d["id"].unique().implode())).collect()
          .unique("id"))  # fmt: skip
    d = d.join(nk, on="id", how="left")
    return d.with_columns(pl.max_horizontal("k_pub", "k_news").alias("known")).select(
        "security_id", "materiality", "ts", "known"
    )


def jev_max_materiality(p) -> np.ndarray:
    """(T, N) maximum Jev v1 materiality (0-3) of articles about the security usable at each
    session (``jev_articles``: published before the cutoff that day, 15:30 New York or 12:30
    on an early close, else from the next session, and not before ``news.parquet``'s
    ``known``); 0 where none. Cached LLM answers only, no new calls."""
    d = jev_articles()
    col = {s: j for j, s in enumerate(p.ids)}
    j = np.array([col.get(s, -1) for s in d["security_id"].to_list()], dtype=np.int64)
    i = np.searchsorted(
        p.dates.astype("datetime64[D]"), d["known"].to_numpy().astype("datetime64[D]"), side="left"
    )
    ok = (j >= 0) & (i < len(p.dates))
    out = np.zeros((len(p.dates), len(p.ids)))
    np.maximum.at(out, (i[ok], j[ok]), d["materiality"].to_numpy()[ok])
    return out


def attention_no_materiality(p, c, w: int) -> np.ndarray:
    from veyra.research.alphas.dx import fn_alt as A

    m = c.univ
    n = A.news_count(p, c)
    base = ops.delay(ops.ts_mean(n, 60, min_periods=40), w)
    abn_n = np.log1p(ops.ts_sum(n, w, min_periods=1)) - np.log1p(w * base)
    av = A.abn_views(p, c, w)
    att = ops.cs_rank(abn_n, m & np.isfinite(abn_n)) + np.nan_to_num(
        ops.cs_rank(av, m & np.isfinite(av))
    )
    mat = c.get("dx_fnm_jevmax", lambda: D.cached(p, "jev_max_mat", lambda: jev_max_materiality(p)))
    mx = ops.ts_max(mat, w)
    quiet = 0.5 - ops.cs_rank(mx, m)  # 1 = least material news
    up = ops.ts_sum(c.lr, w) > 0
    s = np.where(up, -(att + 1.0) * quiet, 0.0)
    jev_years = (p.dates >= JEV_FIRST) & (p.dates < JEV_END)
    return np.where(m & jev_years[:, None] & np.isfinite(att), s, np.nan)


D.register(
    GRID, "AT4", "attention_no_materiality",
    "Attention without materiality: minus (rank of abnormal Benzinga article count + rank of "
    "abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality "
    "over w sessions), only after a positive w-session return (0 otherwise)", "3-10d",
    attention_no_materiality,
)  # fmt: skip


# --------------------------------------------------------------------------- HC5

GRID["generic_entry_anda"] = {"param": "h", "values": (30, 60, 120), "base": 60}  # HC5 hold
FDA = config.DATA_DIR / "clean" / "alt" / "fda"
MIN_WEIGHT = 0.05  # products with no FAERS reports matched


def _ingredient_key() -> pl.Expr:
    return (
        pl.col("active_ingredients")
        .list.eval(pl.element().str.to_uppercase().str.strip_chars())
        .list.sort()
        .list.join("+")
    )


def generic_entries() -> pl.DataFrame:
    """(security_id, known, weight): the first approved ANDA for an active-ingredient set,
    placed on every mapped holder of an NDA for the same set approved before it; weight = the
    NDA brands' share of the FAERS reports of all the holder's NDA brands over the 4 quarters
    known before the approval (at least MIN_WEIGHT). NDA holders are Drugs@FDA's current sponsors (a snapshot:
    products sold since are attributed to the buyer)."""
    d = pl.read_parquet(FDA / "approvals.parquet").filter(
        pl.col("active_ingredients").list.len() > 0
    )
    d = d.with_columns(_ingredient_key().alias("key"))
    anda = (
        d.filter((pl.col("application_type") == "AND") & (pl.col("submission_type") == "ORIG") & (pl.col("status") == "AP"))
        .group_by("key").agg(pl.col("known").min().alias("k_anda"))
    )  # fmt: skip
    nda = (
        d.filter((pl.col("application_type") == "NDA") & pl.col("security_id").is_not_null())
        .group_by("key", "security_id").agg(pl.col("known").min().alias("k_nda"), pl.col("brand_names").list.explode(keep_nulls=False, empty_as_null=False).unique())
    )  # fmt: skip
    ev = nda.join(anda, on="key").filter(pl.col("k_nda") < pl.col("k_anda"))
    ev = ev.with_columns(pl.col("brand_names").list.eval(pl.element().str.to_uppercase()))
    # FAERS counts by brand name (the FAERS sponsor mapping is incomplete, so brands are matched
    # by name to the holder's NDA portfolio as of the approval)
    fa = (
        pl.read_parquet(FDA / "faers_quarterly.parquet")
        .filter(pl.col("subset") == "all")
        .select(pl.col("brand").str.to_uppercase(), "reports", "known")
    )
    port = (
        d.filter((pl.col("application_type") == "NDA") & pl.col("security_id").is_not_null())
        .select("security_id", "known", pl.col("brand_names").list.eval(pl.element().str.to_uppercase()))
        .explode("brand_names").drop_nulls()
    )  # fmt: skip
    rows = []
    for sid, k, brands in ev.select("security_id", "k_anda", "brand_names").iter_rows():
        owned = port.filter((pl.col("security_id") == sid) & (pl.col("known") < k))[
            "brand_names"
        ].unique()
        f = fa.filter(
            (pl.col("known") < k)
            & (pl.col("known") >= k - pl.duration(days=365))
            & pl.col("brand").is_in(owned)
        )
        tot = f["reports"].sum()
        own = f.filter(pl.col("brand").is_in(brands or []))["reports"].sum()
        rows.append((sid, k, max(own / tot, MIN_WEIGHT) if tot else MIN_WEIGHT))
    return pl.DataFrame(rows, schema=["security_id", "known", "weight"], orient="row")


def generic_entry_anda(p, c, h: int) -> np.ndarray:
    def f():
        e = generic_entries()
        return D.event_counts(
            p, e["security_id"].to_list(), e["known"].to_numpy(), e["weight"].to_numpy()
        )

    e = c.get("dx_fnm_hc5", lambda: D.cached(p, "fda_generic_hc5", f))
    return np.where(c.univ, -ops.ts_sum(e, h, min_periods=1), np.nan)


D.register(
    GRID, "HC5", "generic_entry_anda",
    "Generic entry: minus the first ANDA approval for an ingredient set on the holder of the "
    "matching NDA, weighted by the brand's share of the holder's FAERS reports (min 0.05), "
    "summed over h sessions", "1-3m", generic_entry_anda,
)  # fmt: skip
