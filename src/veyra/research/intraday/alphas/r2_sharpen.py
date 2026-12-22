"""Round 2, batch "sharpen": make the working intraday edges cheaper and sharper.

Ideas (specs in ``reports/intraday/ideas_round2_information.md`` and ``..._mechanics.md``;
results in ``reports/intraday/r2_sharpen.md``):

- **I1** Jev-confirmed gap at the opening auction: the J-B trade (Jev conf >= 0.8, not earnings
  or price commentary, article published from the previous session's close to 09:20, a
  pre-market gap at 09:25 agreeing with Jev at |z| >= 2) entered at the opening auction and
  exited at the close (or the next open). **I17** / **I27** are slices of its trade log.
- **I3** fresh against confirmed: J-C intraday trades split by the side-signed move in the 30
  minutes before publication, exit at the closing auction.
- **I4 + M31** the overextension fades (``liq`` C1/C2/C3): Jev-defined "no news", an 8-K
  filter, a news stop, and gating by the fade book's recent state.
- **I5 + M5** gap anatomy (where overnight the gap was made) and opening participation.
- **M6** retail-attention MOO fade against the plain tug-of-war short-intraday leg.

**Point in time.** Every decision uses only data public at its decision time:

- opening-auction trades decide at 09:25 (before the 09:28 MOO cut-off): articles published
  before 09:20, pre-market minute bars that *start* before 09:25, daily data through d-1, the
  previous session's tick summary (``known`` = d), FINRA short volume of d-1 (posted by
  18:00 of d-1), Wikipedia views whose ``known`` session is <= d;
- 09:35 / bucket decisions (C1-C3 style) may also use the opening print and bars to the end
  of the decision bucket; news and 8-K filters count items published before the end of the
  previous bucket (one bucket of latency, as ``liq``);
- intraday article trades (I3) enter with a 3-minute VWAP from 1 minute after publication;
  the "before publication" move uses only minute bars that end before the publication minute.

Data built here (``build_premarket``, ``build_extra``) are (T, N) float32 arrays aligned to
the auction dataset (``_auction_data``: sessions from 2010 to the end of the in-sample window,
its securities), stored under ``data/research/intraday/r2_sharpen/``. Nothing after the
in-sample window is read.
"""

from __future__ import annotations

import json
import logging
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import _auction_data as AD
from veyra.research.intraday.alphas import auction as AU

log = logging.getLogger(__name__)

FAMILY = "r2_sharpen"
ROOT = config.DATA_DIR / "research" / "intraday" / "r2_sharpen"
JEV_NEWS = config.DATA_DIR / "research" / "intraday" / "jev_news"
FILINGS = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
WIKI = config.DATA_DIR / "clean" / "alt" / "wikipedia" / "pageviews.parquet"
LAST = ph.IS_END  # research window end: never read later sessions

OPEN_MIN = 570  # 09:30, minutes after midnight New York
CLOSE_MIN, EARLY_CLOSE_MIN = 960, 780
MOO_NEWS_CUT = 560  # 09:20: last article time for an opening-auction decision
PM_CUT = 565  # 09:25: pre-market bars must start before this minute
EARLY_SPLIT = 480  # 08:00
PM_START = 240  # 04:00

J_EXCLUDE = ("earnings", "price_commentary")  # I1 article categories left out
JC_EXCLUDE = ("earnings", "price_commentary", "clinical", "macro")  # J-C's exclusions


# --------------------------------------------------------------------------- time helpers


def ny_minute(col: str = "published") -> pl.Expr:
    """Minutes after midnight, New York, of a tz-aware datetime column."""
    ny = pl.col(col).dt.convert_time_zone("America/New_York")
    return ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)


def assign_open_session(day: np.ndarray, mod: np.ndarray, dates: np.ndarray,
                        early: np.ndarray, cut: int = MOO_NEWS_CUT) -> np.ndarray:  # fmt: skip
    """Index of the session whose opening decision (at ``cut`` minutes, New York) may use an
    item published on calendar ``day`` at minute ``mod``; -1 when the item falls inside a
    session's [cut, close) window (it belongs to no opening decision). Items published after a
    session's close (16:00, 13:00 on early closes) and on non-session days roll to the next
    session."""
    T = len(dates)
    di = np.searchsorted(dates, day, side="left")  # first session on or after the day
    dc = np.minimum(di, T - 1)
    same = (di < T) & (dates[dc] == day)
    close = np.where(early[dc], EARLY_CLOSE_MIN, CLOSE_MIN)
    out = np.where(same & (mod >= close), di + 1, di)
    inside = same & (mod >= cut) & (mod < close)
    out = np.where(inside | (out >= T), -1, out)
    return out.astype(np.int64)


# --------------------------------------------------------------------------- pre-market snapshot

PM_FIELDS = ("post_last", "post_vol", "early_last", "early_vol", "late_last", "late_vol")


def premarket_windows(bars: pl.DataFrame | pl.LazyFrame) -> pl.DataFrame:
    """Per (security_id, session_date): last price and shares of the extended-hours windows of
    minute bars (``ts`` New York, the bar's start; ``regular`` flag):

    - ``post``: after the session's close (bars of that session, 12:00 or later, not regular);
    - ``early``: 04:00-08:00 before the session (bars starting in [04:00, 08:00));
    - ``late``: 08:00-09:25 (bars starting in [08:00, 09:25), complete by 09:25).
    """
    lf = bars.lazy() if isinstance(bars, pl.DataFrame) else bars
    mod = pl.col("ts").dt.hour().cast(pl.Int32) * 60 + pl.col("ts").dt.minute().cast(pl.Int32)
    win = (
        pl.when(mod >= 720).then(pl.lit("post"))
        .when((mod >= PM_START) & (mod < EARLY_SPLIT)).then(pl.lit("early"))
        .when((mod >= EARLY_SPLIT) & (mod < PM_CUT)).then(pl.lit("late"))
        .otherwise(pl.lit(None, pl.String))
    )  # fmt: skip
    x = (
        lf.filter(~pl.col("regular"), pl.col("ts").dt.date() == pl.col("session_date"))
        .with_columns(win.alias("win"))
        .filter(pl.col("win").is_not_null() & (pl.col("volume") > 0))
        .sort("security_id", "session_date", "ts")
        .group_by("security_id", "session_date", "win")
        .agg(pl.col("close").last().alias("last"), pl.col("volume").sum().alias("vol"))
        .collect()
    )
    out = x.pivot("win", index=["security_id", "session_date"], values=["last", "vol"])
    for w in ("post", "early", "late"):
        for k in ("last", "vol"):
            c = f"{k}_{w}"
            if c not in out.columns:
                out = out.with_columns(pl.lit(None, pl.Float64).alias(c))
    return out.select(
        "security_id", "session_date",
        *[pl.col(f"{k}_{w}").cast(pl.Float64).alias(f"{w}_{k}") for w in ("post", "early", "late")
          for k in ("last", "vol")],
    )  # fmt: skip


def build_premarket(years=None, root: Path = ROOT) -> None:
    """(T, N) ``PM_FIELDS`` arrays aligned to the auction dataset, plus SPY's (T,), from the flat
    minute files, month by month. ``years``: default 2011 to the end of the in-sample window."""
    years = list(range(2011, LAST.year + 1)) if years is None else list(years)
    if max(years) > LAST.year:
        raise PermissionError("in-sample years only")
    ad = AD.load()
    ids = list(ad.ids)
    spy_id = "SPY@2004-01-02"
    pos = {s: i for i, s in enumerate(ids)}
    T, N = ad.T, ad.N
    arr = {f: np.full((T, N), np.nan, np.float32) for f in PM_FIELDS}
    spy = {f: np.full(T, np.nan) for f in PM_FIELDS}
    want = [*ids, spy_id]
    for y in years:
        for f in sorted((AD.FLAT / str(y)).glob("*.parquet")):
            lf = pl.scan_parquet(f).filter(pl.col("security_id").is_in(want))
            df = premarket_windows(lf)
            r, c = AD._index(df.with_columns(pl.col("security_id")), ad.dates, pos)
            for fld in PM_FIELDS:
                v = df[fld].to_numpy()
                ok = (r >= 0) & (c >= 0)
                arr[fld][r[ok], c[ok]] = v[ok]
            s = df.filter(pl.col("security_id") == spy_id)
            rs, _ = AD._index(s, ad.dates, {spy_id: 0})
            for fld in PM_FIELDS:
                v = s[fld].to_numpy()
                spy[fld][rs[rs >= 0]] = v[rs >= 0]
            log.info("premarket %s: %d rows", f.name, df.height)
    root.mkdir(parents=True, exist_ok=True)
    for f, v in arr.items():
        np.save(root / f"pm_{f}.npy", v)
    for f, v in spy.items():
        np.save(root / f"spy_pm_{f}.npy", v)
    (root / "pm_meta.json").write_text(json.dumps({"years": list(years), "fields": PM_FIELDS}))


def build_extra(root: Path = ROOT) -> None:
    """(T, N) arrays for M6 / I27 aligned to the auction dataset: ``retail_share`` (BJZZ retail
    volume share of session d, from the tick summary), ``short_ratio`` (FINRA off-exchange short
    volume over total volume, session d) and ``wiki_jump`` (log Wikipedia desktop views of the
    latest day known at session d over the median of the 28 days before it)."""
    from veyra.intraday import trades as TR

    ad = AD.load()
    pos = {s: i for i, s in enumerate(ad.ids)}
    T, N = ad.T, ad.N
    tr = (
        TR.scan(range(2010, LAST.year + 1))
        .filter(pl.col("session_date").is_between(AD.FIRST, LAST))
        .select("security_id", "session_date", "retail_volume_share")
        .collect()
    )
    r, c = AD._index(tr, ad.dates, pos)
    np.save(
        root / "retail_share.npy",
        AD._fill(r, c, tr["retail_volume_share"].cast(pl.Float64).to_numpy(), (T, N)),
    )
    del tr
    files = [config.DATA_DIR / "clean" / "finra" / "short_volume" / f"{y}.parquet"
             for y in range(2010, LAST.year + 1)]  # fmt: skip
    sv = (
        pl.scan_parquet(files)
        .filter(pl.col("security_id").is_not_null(), pl.col("date") <= LAST)
        .group_by("security_id", "date")
        .agg(pl.col("short_volume").sum(), pl.col("total_volume").sum())
        .collect()
    )
    r, c = AD._index(sv.rename({"date": "session_date"}), ad.dates, pos)
    with np.errstate(invalid="ignore", divide="ignore"):
        ratio = (sv["short_volume"] / sv["total_volume"]).to_numpy()
    np.save(root / "short_ratio.npy", AD._fill(r, c, ratio, (T, N)))
    del sv
    w = (
        pl.scan_parquet(WIKI)
        .filter(pl.col("known") <= LAST, pl.col("date") >= date(2009, 11, 1))
        .select("security_id", "date", "page_id", "views_desktop", "known")
        .sort("security_id", "date")
        .collect()
    )
    lv = pl.col("views_desktop").cast(pl.Float64).clip(1.0).log()
    w = w.with_columns(
        (lv - lv.shift(1).rolling_median(28, min_samples=20)
         .over(["security_id", "page_id"])).alias("jump"),
    ).drop_nulls("jump")  # fmt: skip
    # the latest day known at each session: known is the session it becomes usable
    w = w.sort("security_id", "known", "date").unique(["security_id", "known"], keep="last")
    r, c = AD._index(w.rename({"known": "session_date"}), ad.dates, pos)
    np.save(root / "wiki_jump.npy", AD._fill(r, c, w["jump"].to_numpy(), (T, N)))


def load_arrays(root: Path = ROOT) -> dict[str, np.ndarray]:
    """The arrays of ``build_premarket`` and ``build_extra``; refused when they were built on
    another auction dataset (rebuild them)."""
    out = {f: np.load(root / f"pm_{f}.npy", mmap_mode="r") for f in PM_FIELDS}
    ad = AD.load(build_missing=False)
    if out[PM_FIELDS[0]].shape != (ad.T, ad.N):
        raise ValueError(f"r2_sharpen arrays at {root} {out[PM_FIELDS[0]].shape} do not match the "
                         f"auction dataset {(ad.T, ad.N)}: rebuild them")  # fmt: skip
    out.update({f"spy_{f}": np.load(root / f"spy_pm_{f}.npy") for f in PM_FIELDS})
    for f in ("retail_share", "short_ratio", "wiki_jump"):
        if (root / f"{f}.npy").exists():
            out[f] = np.load(root / f"{f}.npy", mmap_mode="r")
    return out


# --------------------------------------------------------------------------- Jev articles


def jev_scores(lo: date = date(2011, 12, 1), hi: date = LAST) -> pl.DataFrame:
    """Benzinga Jev scores (anonymised run) published in [lo, hi] (New York date), with
    ``side`` = sign(P(up) - P(down)) when max(P(up), P(down)) >= 0.5 (else 0), as in J-A..J-C."""
    from veyra.news import jev

    f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
    a = jev.cached(False)
    ny_date = pl.col("published").dt.convert_time_zone("America/New_York").dt.date()
    a = a.filter(ny_date.is_between(lo, hi)).select(
        "id", "security_id", "published", "category", "novelty", "materiality",
        "direction_conf", "direction_p_up", "direction_p_down",
    )  # fmt: skip
    p_max = pl.max_horizontal(f("direction_p_up"), f("direction_p_down"))
    s = f("direction_p_up") - f("direction_p_down")
    side = pl.when((p_max >= 0.5) & (s > 0)).then(1).when((p_max >= 0.5) & (s < 0)).then(-1)
    return a.with_columns(side.otherwise(0).cast(pl.Int8).alias("side"), p_max.alias("p_max"))


def overnight_articles(dates: np.ndarray, early: np.ndarray, conf: float = 0.8,
                       exclude=J_EXCLUDE, cut: int = MOO_NEWS_CUT,
                       a: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """Jev articles usable by session d's opening decision: published from the previous
    session's close to ``cut`` (09:20) of d, ``direction_conf >= conf``, category not in
    ``exclude``, with a direction. Adds ``d`` (row in ``dates``) and ``session``."""
    a = jev_scores() if a is None else a
    a = a.filter((pl.col("direction_conf") >= conf) & (pl.col("side") != 0)
                 & ~pl.col("category").is_in(list(exclude)))  # fmt: skip
    day = a["published"].dt.convert_time_zone("America/New_York").dt.date()
    d = assign_open_session(day.to_numpy().astype("datetime64[D]"),
                            a.select(ny_minute()).to_series().to_numpy(), dates, early, cut)  # fmt: skip
    a = a.with_columns(pl.Series("d", d)).filter(pl.col("d") >= 0)
    return a.with_columns(pl.Series("session", dates[a["d"].to_numpy()]).cast(pl.Date))


def name_days(a: pl.DataFrame) -> pl.DataFrame:
    """One row per (security_id, session): the net Jev side of its articles (days whose articles
    cancel out are dropped), the article count, the modal category and the top materiality."""
    return (
        a.group_by("security_id", "session", "d")
        .agg(pl.col("side").sum().alias("net"), pl.len().alias("n_art"),
             pl.col("category").mode().first().alias("category"),
             pl.col("materiality").max().alias("materiality"),
             pl.col("published").min().alias("first_pub"))
        .filter(pl.col("net") != 0)
        .with_columns(pl.col("net").sign().cast(pl.Int8).alias("side"))
        .sort("session", "security_id")
    )  # fmt: skip


# --------------------------------------------------------------------------- auction trades


def spy_premarket_gap(v: AU.View, arrs: dict) -> np.ndarray:
    """(T,) SPY's last pre-market trade before 09:25 over its previous close, minus 1."""
    last = np.where(np.isfinite(arrs["spy_late_last"]), arrs["spy_late_last"],
                    arrs["spy_early_last"])  # fmt: skip
    with np.errstate(invalid="ignore", divide="ignore"):
        return last / AU._lag(v.ad.spy["close"]) - 1


def premarket_z(v: AU.View, arrs: dict, sigma: str = "cc") -> np.ndarray:
    """(T, N) pre-market gap at 09:25 (``pm_gap``: previous close -> last trade of a bar
    starting before 09:25, splits and dividends) minus SPY's, over the 63-session volatility
    through d-1 of daily (``"cc"``, J-B's scale) or overnight (``"on"``) returns."""
    g = np.asarray(v.ad.pm_gap, dtype=np.float64) - spy_premarket_gap(v, arrs)[:, None]
    s = v.sig_cc if sigma == "cc" else v.sig_on
    with np.errstate(invalid="ignore", divide="ignore"):
        return g / s


def nd_signal(v: AU.View, nd: pl.DataFrame, keep: np.ndarray | None = None) -> np.ndarray:
    """(T, N) int8 signal from a name-day table (``d``, ``security_id``, ``side``), optionally
    masked by a (T, N) bool array. The first row wins when several share a cell (``name_days``
    has one row per cell)."""
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    j = np.array([pos.get(s, -1) for s in nd["security_id"].to_list()], dtype=np.int64)
    d = nd["d"].to_numpy().astype(np.int64)
    sig = np.zeros((v.ad.T, v.ad.N), np.int8)
    ok = np.flatnonzero(j >= 0)
    ok = ok[E.first_per_cell((d[ok], j[ok]), sig.shape)]
    sig[d[ok], j[ok]] = nd["side"].to_numpy()[ok]
    if keep is not None:
        sig = np.where(keep, sig, 0).astype(np.int8)
    return sig


def i1_signal(v: AU.View, nd: pl.DataFrame, arrs: dict, z: float | None = 2.0,
              sigma: str = "cc", min_late_vol: float = 2000.0) -> np.ndarray:  # fmt: skip
    """I1: Jev name-days whose pre-market gap at 09:25 agrees with Jev's side by at least ``z``
    (``premarket_z``), with at least ``min_late_vol`` shares traded 08:00-09:25. ``z=None``:
    no gap filter (J-A at the auctions)."""
    sig = nd_signal(v, nd)
    if z is None:
        return sig
    gz = premarket_z(v, arrs, sigma)
    late = np.nan_to_num(np.asarray(arrs["late_vol"], dtype=np.float64))
    with np.errstate(invalid="ignore"):
        keep = (sig * gz >= z) & (late >= min_late_vol)
    return np.where(keep, sig, 0).astype(np.int8)


def auction_trades(v: AU.View, sig: np.ndarray, exit: str = "close",
                   cm: C.CostModel | None = None, window: str = "is") -> pl.DataFrame:  # fmt: skip
    """Trade log of MOO d -> MOC d (``exit="close"``, ``auction.trade_log`` leg "id") or MOO d ->
    MOO d+1 (``"next_open"``), SPY-hedged at its auctions, ``auction_bps`` a side; adds
    ``security_id``."""
    cm = cm or C.CostModel()
    if exit == "close":
        tl = AU.trade_log(v, sig, "id", True, cm, window=window)
    elif exit == "next_open":
        r_nx = np.vstack([v.r_on[1:], np.full((1, v.ad.N), np.nan)])  # MOO d -> MOO d+1
        spy_nx = np.append(v.spy_on[1:], np.nan)
        r2 = (1 + v.r_id) * (1 + r_nx) - 1
        s2 = (1 + v.spy_id) * (1 + spy_nx) - 1
        a0, a1 = ph.window(window)
        inwin = (v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))
        ok = (sig != 0) & inwin[:, None] & v.member & ~v.suspect & np.isfinite(r2)
        ok &= np.isfinite(s2)[:, None]
        d, j = np.nonzero(ok)
        side = sig[d, j].astype(np.float64)
        with np.errstate(invalid="ignore"):
            oa_vol = np.asarray(v.ad.oa_vol)
            dn = np.minimum(d + 1, v.ad.T - 1)
            cap_dv = np.fmin(oa_vol[d, j] * v.oa[d, j], oa_vol[dn, j] * v.oa[dn, j])
        capped = ~(cm.notional <= cm.max_participation * np.nan_to_num(cap_dv))
        cost = np.full(d.size, 2 * cm.auction_bps / 1e4)
        cost_h = np.zeros(d.size)
        if d.size:
            _, inv, cnt = np.unique(d, return_inverse=True, return_counts=True)
            net = np.bincount(inv, weights=side)
            cost_h = np.abs(net)[inv] / cnt[inv] * 2 * cm.auction_bps / 1e4
        gross = side * (r2[d, j] - s2[d])
        tl = pl.DataFrame({
            "session": v.dates[d], "col": j.astype(np.int32), "side": side.astype(np.int8),
            "ret": r2[d, j], "hedge_ret": s2[d], "gross": gross, "cost": cost + cost_h,
            "cost_hedge": cost_h, "net": gross - cost - cost_h, "capped": capped,
            "dv_rank": v.dv_rank[d, j],
        })  # fmt: skip
    else:
        raise ValueError(exit)
    ids = np.asarray(v.ad.ids)
    return tl.with_columns(pl.Series("security_id", ids[tl["col"].to_numpy()]),
                           pl.col("session").cast(pl.Date))  # fmt: skip


def in_sessions(v: AU.View, window: str = "is") -> np.ndarray:
    a0, a1 = ph.window(window)
    return v.dates[(v.dates >= np.datetime64(a0)) & (v.dates <= np.datetime64(a1))]


def summarise(name: str, tl: pl.DataFrame, sessions: np.ndarray, spec: E.Spec | None = None,
              idea: str = "", params: dict | None = None, log_it: bool = True) -> E.Result:  # fmt: skip
    """``events.summarise`` of a trade log (``session`` as Date) and one ``log_run`` entry."""
    spec = spec or E.Spec(exit="close", entry="auction")
    tl = tl.with_columns(pl.col("session").cast(pl.Date))
    sess = np.asarray(sessions).astype("datetime64[D]")
    r = E.summarise(name, spec, tl, sess, 0)
    if log_it:
        E.log_run(r, FAMILY, idea or name, params or {})
    return r


def restress(tl: pl.DataFrame, bps: float = 3.0, base: float = 1.0) -> pl.DataFrame:
    """An auction trade log re-costed at ``bps`` a side (auction sides and the hedge)."""
    k = bps / base
    return tl.with_columns((pl.col("cost") * k).alias("cost")).with_columns(
        (pl.col("gross") - pl.col("cost")).alias("net"))  # fmt: skip


# --------------------------------------------------------------------------- reporting


def row(r: E.Result, label: str | None = None) -> dict:
    """The report's candidate-table metrics of a result."""
    s = r.summary
    by = r.by_year
    return {
        "candidate": label or r.name, "n": s["n_trades"], "per_day": round(s["trades_per_day"], 2),
        "gross": round(s["gross_bps"], 2), "t": round(s["t_gross"], 2),
        "cost": round(s["cost_bps"], 2), "net": round(s["net_bps"], 2),
        "hit": round(s["hit_rate"], 3), "sh_g": round(s["sharpe_gross"], 2),
        "sh_n": round(s["sharpe_net"], 2), "yrs": int((by["gross_bps"] > 0).sum()),
        "capped": round(s["capped_share"], 3), "top5": round(s["top5pct_days_share"], 2),
        **{str(y): round(g, 1) for y, g in zip(by["year"], by["gross_bps"], strict=True)},
    }  # fmt: skip


def group_t(t: pl.DataFrame, label: str) -> pl.DataFrame:
    """Per group of ``label``: trades, gross / cost / net bp and the day-clustered t of gross."""
    daily = t.group_by(label, "session").agg(pl.col("gross").mean().alias("gm"))
    tt = daily.group_by(label).agg(
        (pl.col("gm").mean() / pl.col("gm").std() * pl.col("gm").count().sqrt()).alias("t")
    )
    return (
        t.group_by(label)
        .agg(pl.len().alias("n"), (pl.col("gross").mean() * 1e4).alias("gross"),
             (pl.col("cost").mean() * 1e4).alias("cost"), (pl.col("net").mean() * 1e4).alias("net"))
        .join(tt, on=label, how="left").sort(label)
        .with_columns(pl.col("gross", "cost", "net", "t").round(2))
    )  # fmt: skip


def liq_label(rank_col: str = "dv_rank") -> pl.Expr:
    r = pl.col(rank_col)
    return (pl.when(r < 100).then(pl.lit("1-100")).when(r < 300).then(pl.lit("101-300"))
            .when(r < 600).then(pl.lit("301-600")).otherwise(pl.lit("601+")))  # fmt: skip


def spread_test(t: pl.DataFrame, mask: pl.Expr) -> dict:
    """Gross bp inside and outside ``mask`` and the Welch t of the difference (per trade)."""
    a = t.filter(mask)["gross"].to_numpy()
    b = t.filter(~mask)["gross"].to_numpy()
    if a.size < 3 or b.size < 3:
        return {"n_in": a.size, "n_out": b.size}
    se = np.sqrt(a.var(ddof=1) / a.size + b.var(ddof=1) / b.size)
    return {"n_in": a.size, "in": round(a.mean() * 1e4, 2), "n_out": b.size,
            "out": round(b.mean() * 1e4, 2), "spread": round((a.mean() - b.mean()) * 1e4, 2),
            "t": round((a.mean() - b.mean()) / se, 2)}  # fmt: skip


def overlap(t: pl.DataFrame, other: pl.DataFrame) -> dict:
    """Share of ``t``'s name-days that ``other`` also trades (and on the same side), and the
    correlation of the two books' daily gross P&L over days when both trade."""
    o = other.select("session", "security_id", pl.col("side").alias("o_side"),
                     pl.col("gross").alias("o_gross"))  # fmt: skip
    o1 = o.unique(["session", "security_id"], keep="first")
    j = t.join(o1, on=["session", "security_id"], how="left")
    share = j["o_side"].is_not_null().mean()
    same = (j["o_side"] == j["side"]).fill_null(False).mean()
    da = t.group_by("session").agg(pl.col("gross").sum().alias("a"))
    db = o.group_by("session").agg(pl.col("o_gross").sum().alias("b"))
    dd = da.join(db, on="session", how="inner")
    corr = float(np.corrcoef(dd["a"], dd["b"])[0, 1]) if dd.height > 10 else float("nan")
    return {"share": round(float(share), 3), "same_side": round(float(same), 3),
            "daily_corr": round(corr, 2), "common_days": dd.height}  # fmt: skip


# --------------------------------------------------------------------------- reference books

LIQ_RUNS = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq"
                r"\cache\final_runs.pkl")  # fmt: skip
NEWS_TRADES = config.DATA_DIR / "research" / "intraday" / "ix_news" / "trades"


def jb_book(v: AU.View, z: float = 2.0) -> pl.DataFrame:
    """J-B as built in ``reports/intraday/jev_news.md``: overnight articles (to 09:30), conf >= 0.8,
    not earnings, one name-day (net side; days whose first article disagrees with the net side
    dropped), official open gap ``r_on`` agreeing with Jev beyond ``z`` 63-session daily sigmas;
    09:35 3-minute VWAP to about 15:35 (bar-model costs)."""
    t = pl.read_parquet(JEV_NEWS / "trades_open_d5_h360.parquet").filter(
        (pl.col("direction_conf") >= 0.8) & (pl.col("category") != "earnings")
    )
    t = t.filter(pl.col("session") <= LAST).sort("published")
    d = (t.group_by("security_id", "session")
         .agg(pl.col("side").sum().alias("ss"), pl.col("side").first().alias("s0"),
              pl.col("gross").first(), pl.col("net").first(), pl.col("cost").first(),
              pl.col("capped").first())
         .filter((pl.col("ss") != 0) & (pl.col("ss").sign() == pl.col("s0"))))  # fmt: skip
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    j = np.array([pos.get(s, -1) for s in d["security_id"].to_list()])
    di = np.searchsorted(v.dates, d["session"].to_numpy().astype("datetime64[D]"))
    ok = (j >= 0) & (di < v.ad.T)
    gz = np.full(d.height, np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        gz[ok] = np.asarray(v.ad.r_on)[di[ok], j[ok]] / v.sig_cc[di[ok], j[ok]]
    d = d.with_columns(pl.Series("gapz", gz))
    return d.filter((pl.col("gapz").sign() == pl.col("s0")) & (pl.col("gapz").abs() > z)).select(
        "session", "security_id", pl.col("s0").cast(pl.Int8).alias("side"), "gross", "cost",
        "net", "capped")  # fmt: skip


def reference_books(v: AU.View) -> dict[str, pl.DataFrame]:
    """Existing candidates' trade logs (session, security_id, side, gross): J-B, the earnings
    open book, the auction earnings gap (C, |z| > 4), liq C1 / C2 / C3, news C and the tug of
    war (both legs; ``tug_id`` the short-intraday leg's trades)."""
    import pickle

    cols = ("session", "security_id", "side", "gross")
    out = {"J-B": jb_book(v).select(*cols)}
    for k, f in (
        ("earnings open book", "c6_earn_open_book__close"),
        ("news C", "c5_novel_gap__close"),
    ):
        out[k] = pl.read_parquet(NEWS_TRADES / f"{f}.parquet").select(*cols)
    ids = np.asarray(v.ad.ids)

    def logs(legs):
        tl = []
        for leg, s in legs:
            x = AU.trade_log(v, s, leg)
            tl.append(x.with_columns(pl.Series("security_id", ids[x["col"].to_numpy()]),
                                     pl.lit(leg).alias("leg")))  # fmt: skip
        return pl.concat(tl).with_columns(pl.col("session").cast(pl.Date))

    out["auction earnings gap C"] = logs(AU.cand_earnings_gap(v, 4.0)).select(*cols)
    tug = logs(AU.cand_tug_of_war(v, 0.01))
    out["tug of war"] = tug.select(*cols)
    out["tug_id"] = tug.filter(pl.col("leg") == "id").select(*cols)
    if LIQ_RUNS.exists():
        runs = pickle.load(LIQ_RUNS.open("rb"))
        for k, name in (("liq C1", "C1 overextension fade, close"),
                        ("liq C2", "C2 overextension fade, sigma>=1.8%, close"),
                        ("liq C3", "C3 no-news gap fade z3 09:35, close")):  # fmt: skip
            out[k] = runs[name][2].select(*cols)
    return {k: x.with_columns(pl.col("session").cast(pl.Date), pl.col("side").cast(pl.Int8))
            for k, x in out.items()}  # fmt: skip


# --------------------------------------------------------------------------- I17 / I27 slices

MACRO_0830 = ("Employment Situation", "Consumer Price Index", "Producer Price Index",
              "Gross Domestic Product", "Advance Monthly Sales for Retail and Food Services",
              "Personal Income and Outlays")  # fmt: skip


def macro_days(lo: date = date(2012, 1, 1), hi: date = LAST) -> set[date]:
    """Sessions with a major 08:30 US release (scheduled, so known in advance)."""
    r = pl.read_parquet(config.DATA_DIR / "clean" / "macro" / "releases.parquet")
    r = r.filter(pl.col("release").is_in(list(MACRO_0830)), pl.col("time_et") == "08:30",
                 pl.col("date").is_between(lo, hi))  # fmt: skip
    return set(r["date"].to_list())


def _z_trailing(x: np.ndarray, w: int = 21) -> np.ndarray:
    """(x[d] - mean(x[d-w..d-1])) / std(x[d-w..d-1])."""
    m = AU._lag(AU.ts_mean(x, w, w // 2))
    s = AU._lag(AU.ts_mean(x, w, w // 2, std=True))
    with np.errstate(invalid="ignore", divide="ignore"):
        return (x - m) / s


def trade_features(v: AU.View, arrs: dict, tl: pl.DataFrame) -> pl.DataFrame:
    """Context known before an opening-auction decision at session d, per trade (``col``):

    - I17: ``n_earn`` (members with an earnings release known at d's open), ``n_earn_ind``
      (same 2-digit SIC, excluding the name), ``macro`` (major 08:30 release), ``friday``,
      ``earn_day`` (the name itself reports);
    - I27: ``runup`` (side-signed return over d-5..d-1 over sigma sqrt 5), ``short_z`` (d-1's
      FINRA short-volume ratio against d-22..d-2), ``rofi_prev`` (d-1's BJZZ retail imbalance).
    """
    earn = np.asarray(v.ad.earn) > 0
    mem = v.member
    n_earn = (earn & mem).sum(axis=1)
    sic = np.asarray(v.ad.sic2)
    d = np.searchsorted(v.dates, tl["session"].to_numpy().astype("datetime64[D]"))
    j = tl["col"].to_numpy().astype(np.int64)
    n_ind = np.zeros(d.size)
    for i, (dd, jj) in enumerate(zip(d, j, strict=True)):
        n_ind[i] = ((sic[dd] == sic[dd, jj]) & earn[dd] & mem[dd]).sum() - earn[dd, jj]
    md = macro_days()
    sess = tl["session"].to_list()
    ret5 = AU._lag(AU.ts_mean(v.ret, 5, 5)) * 5
    with np.errstate(invalid="ignore", divide="ignore"):
        runup = tl["side"].to_numpy() * ret5[d, j] / (v.sig_cc[d, j] * np.sqrt(5))
    sz = AU._lag(_z_trailing(np.asarray(arrs["short_ratio"], dtype=np.float64)))
    rofi = AU._lag(np.asarray(v.ad.rofi, dtype=np.float64))
    return tl.with_columns(
        pl.Series("n_earn", n_earn[d]), pl.Series("n_earn_ind", n_ind),
        pl.Series("macro", [s in md for s in sess]),
        pl.Series("friday", [s.weekday() == 4 for s in sess]),
        pl.Series("earn_day", earn[d, j]), pl.Series("runup", runup),
        pl.Series("short_z", sz[d, j]), pl.Series("rofi_prev", rofi[d, j]),
    )  # fmt: skip


# --------------------------------------------------------------------------- I3: minute trades to the close


def jc_events(conf: float = 0.8, window: str = "is", path: Path | None = None) -> pl.DataFrame:
    """J-C's events (``reports/intraday/jev_news.md``): intraday articles with conf >= ``conf``,
    not earnings / price commentary / clinical / macro, the first per name-day, from the
    ``trades_d1_w3_h60`` log (which also carries the 60-minute-hold outcome, bar costs).
    ``window``: sessions kept (another window than ``"is"``: pass its log as ``path``, built
    with ``minute_events.run(..., MSpec(1, 3, 60), window=...)``)."""
    a, z = ph.window(window)
    if path is None:
        if window != "is":
            raise ValueError("jc_events: pass the window's trades_d1_w3_h60 log as path")
        path = JEV_NEWS / "trades_d1_w3_h60.parquet"
    lo = pl.col("session") >= a if window != "is" else pl.lit(True)
    t = pl.read_parquet(path).filter(
        (pl.col("direction_conf") >= conf) & ~pl.col("category").is_in(list(JC_EXCLUDE))
        & (pl.col("session") <= z) & lo)  # fmt: skip
    ph.guard(t["session"], "J-C sessions")
    t = t.sort("published").unique(["security_id", "session"], keep="first", maintain_order=True)
    return t.select("id", "security_id", "published", "ts", "session", "side", "category",
                    "materiality", "novelty", pl.col("gross").alias("g_h60"),
                    pl.col("net").alias("n_h60"), pl.col("cost").alias("c_h60"))  # fmt: skip


def pre_window(m: np.ndarray, pre: int = 30) -> tuple[np.ndarray, np.ndarray]:
    """First and last 1-minute bars (index from 09:30) of the window before an event at ``m``
    minutes after 09:30: the ``pre`` minutes ending with the minute *before* the publication
    minute (so every bar in it ends at or before the publication time); clipped at 09:30. The
    last index is -1 when the event is in the session's first minute."""
    i0 = np.floor(np.round(m, 9)).astype(np.int64)
    hi = i0 - 1
    lo = np.maximum(i0 - pre - 1, 0)
    return lo, hi


def _tod_sigma30(b, prev) -> np.ndarray:
    """(D, 78, N) RMS over the previous 60 sessions of the 30-minute log return to the end of
    bucket k (from the session's first trade for k < 6) minus SPY's, per stock and bucket."""
    from veyra.research.intraday import features as F

    def ab(bb):
        with np.errstate(invalid="ignore", divide="ignore"):
            c = np.log(np.asarray(bb.close, dtype=np.float64))
            o = np.log(np.asarray(bb.open[:, 0, :], dtype=np.float64))
        r = np.empty_like(c)
        r[:, 6:] = c[:, 6:] - c[:, :-6]
        r[:, :6] = c[:, :6] - o[:, None, :]
        return r - r[:, :, [bb.etf["SPY"]]]

    return F.slot_profile(ab(b), b, "rms", 60, prev, ab(prev))


def minute_close_trades(ev: pl.DataFrame, p: P.Panel, cm: C.CostModel | None = None,
                        delay: float = 1.0, width: int = 3, pre: int = 30,
                        window: str = "is") -> pl.DataFrame:  # fmt: skip
    """Trade each event (``security_id``, ``ts``, ``side``) with a ``width``-minute VWAP entry
    from ``delay`` minutes after ``ts`` and an exit at the official close (closing auction),
    SPY-hedged (SPY's entry VWAP to its closing auction). Adds the side-signed, SPY-hedged
    return over ``pre_window`` (``m_ret``) and the same in time-of-day sigma units (``m_z``,
    ``_tod_sigma30`` at the window's last bucket). Costs: entry half-spread (``cm``'s spread
    model) + impact + fee, the closing auction (``auction_bps``), SPY's half-spread and fees
    on both sides. ``capped``: notional above ``max_participation`` of the entry window's
    dollar volume. ``window``: sessions kept; in-sample SPY's close comes from the auction
    dataset, otherwise from ``minute_events.official_prints`` (trade summary; the dataset
    ends with the in-sample window)."""
    from veyra.intraday import flat as FL
    from veyra.research.intraday import bars as B
    from veyra.research.intraday import minute_events as ME

    cm = cm or C.CostModel(spread_model="quote")
    w0, w1 = ph.window(window)
    spy_close: dict = {}
    if window == "is":
        ad = AD.load()
        spy_close = dict(zip(ad.dates.astype("datetime64[D]").astype(object), ad.spy["close"],
                             strict=True))  # fmt: skip
    risk = C.daily_risk(p)
    sig_d, adv_d = risk
    ev = ME._minutes(ev.filter(pl.col("side") != 0)).filter(pl.col("session") <= w1)
    if window != "is":
        ev = ev.filter(pl.col("session") >= w0)
    out = []
    for y in sorted(set(ev["session"].dt.year().to_list())):
        ph.guard(y, "minute_close_trades year")
        b, prev = B.load_year(y), B.load_year(y - 1)
        if window != "is":
            sc_y = ME.official_prints(b, "SPY")[0]
            spy_close.update(zip(np.asarray(b.dates).astype("datetime64[D]").astype(object),
                                 sc_y, strict=True))  # fmt: skip
        e = ev.filter(pl.col("session").dt.year() == y)
        di = {
            dd: i for i, dd in enumerate(np.asarray(b.dates).astype("datetime64[D]").astype(object))
        }
        ci = {s: i for i, s in enumerate(b.ids)}
        e = e.filter(pl.col("session").is_in(list(di)) & pl.col("security_id").is_in(list(ci)))
        d = np.array([di[s] for s in e["session"].to_list()], dtype=np.int64)
        j = np.array([ci[s] for s in e["security_id"].to_list()], dtype=np.int64)
        m = e["_m"].to_numpy()
        nbm = np.where(b.early, B.NB_EARLY, B.NB) * 5
        a = ME._entry_minute(m, ME.MSpec(delay=delay, width=width))
        member = b.daily(p, p.member, False)[d, j] & ~b.daily(p, p.suspect, True)[d, j]
        ok = (m >= 0) & (a + width <= nbm[d]) & member & (b.col[j] >= 0)
        e, d, j, m, a = e.filter(pl.Series(ok)), d[ok], j[ok], m[ok], a[ok]
        if e.is_empty():
            continue
        lo, hi = pre_window(m, pre)
        px = {k: np.full(e.height, np.nan) for k in ("e", "lo", "hi", "spy_e", "spy_lo", "spy_hi",
                                                      "vol_e")}  # fmt: skip
        spy_id = b.ids[b.etf["SPY"]]
        month = e["session"].dt.month().to_numpy()
        for mo in np.unique(month):
            sel = np.nonzero(month == mo)[0]
            es = e[sel]
            pairs = es.select("security_id", "session").unique(maintain_order=True)
            pairs = pl.concat([pairs, es.select(pl.lit(spy_id).alias("security_id"), "session")
                               .unique()]).unique(maintain_order=True)  # fmt: skip
            raw = FL.month_bars(y, int(mo), columns=ME.BAR_COLS,
                                pairs=pairs.rename({"session": "session_date"}))  # fmt: skip
            cpv, cv = ME._cum(raw, pairs)
            pmap = {k: i for i, k in enumerate(zip(pairs["security_id"], pairs["session"],
                                                    strict=True))}  # fmt: skip
            pid = np.array([pmap[k] for k in zip(es["security_id"], es["session"], strict=True)])
            hp = np.array([pmap[(spy_id, s)] for s in es["session"]])
            aa, ll, hh = a[sel], lo[sel], hi[sel]
            px["e"][sel] = ME._vwap(cpv, cv, pid, aa, width)
            px["vol_e"][sel] = cv[pid, np.clip(aa + width, 0, 390)] - cv[pid, np.clip(aa, 0, 390)]
            px["spy_e"][sel] = ME._vwap(cpv, cv, hp, aa, width)
            good = hh > ll
            for k, pp in (("lo", ll), ("hi", hh)):
                px[k][sel] = np.where(good, ME._vwap(cpv, cv, pid, pp, 1), np.nan)
                px["spy_" + k][sel] = np.where(good, ME._vwap(cpv, cv, hp, pp, 1), np.nan)
            del raw, cpv, cv
        tod = _tod_sigma30(b, prev)
        kq = np.clip(hi // 5, 0, B.NB - 1)
        sig_tod = np.where(hi >= 0, tod[d, kq, j], np.nan)
        del tod
        hs = C.spread_table(b, prev, p, cm.spread_model)
        rows = b.rows_in(p)
        prow, pc = rows[d], b.col[j]
        close_d = p.close[prow, pc].astype(np.float64)
        sc = np.array([spy_close.get(s, np.nan) for s in e["session"].to_list()], dtype=np.float64)
        side = e["side"].to_numpy().astype(np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = close_d / px["e"] - 1
            rh = sc / px["spy_e"] - 1
            m_ret = side * ((px["hi"] / px["lo"] - 1) - (px["spy_hi"] / px["spy_lo"] - 1))
            m_z = m_ret / sig_tod
        hh_ = np.minimum(a // 30, B.NH - 1)
        floor = C.tick_floor(b)[d, j]
        fb = E._fallback(hs) * cm.spread_mult
        spread_e = E._spread(hs[d, hh_, j] * cm.spread_mult, floor, fb[d, hh_])
        imp = C.impact(sig_d[prow, pc], adv_d[prow, pc], cm)
        imp = np.where(np.isfinite(imp), imp, 0.0)
        fee = cm.fee_bps / 1e4
        h_hs = np.nan_to_num(hs[d, hh_, b.etf["SPY"]] * cm.spread_mult, nan=0.5e-4)
        cost_h = 2 * (h_hs + fee)
        gross = side * (r - rh)
        cost = spread_e + imp + fee + cm.auction_bps / 1e4 + cost_h
        capped = cm.notional > cm.max_participation * px["vol_e"] * px["e"]
        keep = [c for c in e.columns if not c.startswith("_")]
        t = e.select(keep).with_columns(
            pl.Series("entry_min", a, pl.Int32), pl.Series("col", pc), pl.Series("ret", r),
            pl.Series("hedge_ret", rh), pl.Series("gross", gross), pl.Series("cost", cost),
            pl.Series("cost_spread", spread_e), pl.Series("cost_impact", imp),
            pl.Series("cost_hedge", cost_h), pl.Series("net", gross - cost),
            pl.Series("capped", capped), pl.Series("m_ret", m_ret), pl.Series("m_z", m_z),
            pl.Series("sig_tod", sig_tod),
        )  # fmt: skip
        out.append(t.filter(pl.col("gross").is_finite()))
        del hs
        log.info("minute_close_trades %d: %d trades", y, out[-1].height)
    return pl.concat(out, how="diagonal_relaxed") if out else pl.DataFrame()


def i3_cell() -> pl.Expr:
    """I3's cells of ``m_z`` (pre-registered): fresh |m| < 0.5, confirmed m > 2, contradicted
    m < -1, else "other" (NaN: "no window")."""
    m = pl.col("m_z")
    return (pl.when(m.is_nan() | m.is_null()).then(pl.lit("no window"))
            .when(m.abs() < 0.5).then(pl.lit("fresh")).when(m > 2).then(pl.lit("confirmed"))
            .when(m < -1).then(pl.lit("contradicted")).otherwise(pl.lit("other")))  # fmt: skip


# --------------------------------------------------------------------------- I4: news items on the bucket grid

NONINF_CATS = ("price_commentary", "macro", "other")


def place_bucket(day: np.ndarray, mod: np.ndarray, dates: np.ndarray,
                 early: np.ndarray) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(session index, bucket) of items published on calendar ``day`` at minute ``mod`` (New
    York): inside a session's regular hours the 5-minute bucket (0 = 09:30-09:35); before the
    open (bucket -1) that session; after the close or on a non-session day the next session
    (bucket -1, "since the previous close"). Session index -1 past the last date."""
    T = len(dates)
    di = np.searchsorted(dates, day, side="left")
    dc = np.minimum(di, T - 1)
    same = (di < T) & (dates[dc] == day)
    close = np.where(early[dc], EARLY_CLOSE_MIN, CLOSE_MIN)
    in_reg = same & (mod >= OPEN_MIN) & (mod < close)
    k = np.where(in_reg, (mod - OPEN_MIN) // 5, -1)
    s = np.where(same & (mod >= close), di + 1, di)
    s = np.where(s >= T, -1, s)
    return s.astype(np.int64), k.astype(np.int64)


def article_flags(ids: list[str], lo: date = date(2011, 12, 1), hi: date = LAST) -> pl.DataFrame:
    """Every Benzinga article naming one of ``ids`` (any number of tickers), with its Jev
    labels when scored (articles naming at most two tickers) and:

    - ``informative``: False for Jev-scored articles that are price commentary, macro or
      other, or follow-up / commentary with materiality <= 1 (I4 (a)); True otherwise,
      including unscored articles;
    - ``informative_wide``: as ``informative``, but unscored articles naming three or more
      tickers (lists, round-ups, sector wraps) also count as not informative;
    - ``material``: Jev materiality >= 2 (I4 (c), the news stop).
    """
    ny = pl.col("published").dt.convert_time_zone("America/New_York")
    nt = (
        pl.scan_parquet(NEWS_TICKERS)
        .filter(pl.col("security_id").is_in(ids), ny.dt.date().is_between(lo, hi))
        .select("id", "security_id", "published", "n_tickers")
        .collect()
    )
    j = jev_scores(lo, hi).select("id", "security_id", "category", "novelty", "materiality")
    a = nt.join(j, on=["id", "security_id"], how="left")
    scored = pl.col("category").is_not_null()
    noninf = scored & (pl.col("category").is_in(list(NONINF_CATS))
                       | (pl.col("novelty").is_in(["followup", "commentary"])
                          & (pl.col("materiality") <= 1)))  # fmt: skip
    multi = ~scored & (pl.col("n_tickers") >= 3)
    return a.with_columns((~noninf).alias("informative"), (~noninf & ~multi).alias("informative_wide"),
                          (scored & (pl.col("materiality") >= 2)).alias("material"))  # fmt: skip


def eightk_items(ids: list[str], lo: date = date(2011, 12, 1), hi: date = LAST) -> pl.DataFrame:
    """8-K and 8-K/A filings of ``ids`` (CIK mapped inside its validity window,
    ``veyra.sec.ciks.for_ids``) with their EDGAR acceptance time as ``published``."""
    from veyra.sec import ciks as K

    rows = [(sid, c, a, b) for sid, lst in zip(ids, K.for_ids(ids), strict=True)
            for c, a, b in lst]  # fmt: skip
    m = pl.DataFrame(rows, schema=["security_id", "cik", "lo", "hi"], orient="row")
    fl = pl.read_parquet(FILINGS).filter(
        pl.col("form").is_in(["8-K", "8-K/A"]),
        pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date().is_between(lo, hi),
    )
    return (
        fl.join(m, on="cik")
        .filter((pl.col("lo").is_null() | (pl.col("filed") >= pl.col("lo")))
                & (pl.col("hi").is_null() | (pl.col("filed") <= pl.col("hi"))))
        .select("security_id", "accn", "items", pl.col("accepted").alias("published"))
        .unique(["security_id", "accn"])
    )  # fmt: skip


def item_grid(items: pl.DataFrame, dates: np.ndarray, early: np.ndarray, ids: list[str],
              mask: str | None = None) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(D, 78, N) items per bucket and (D, N) items since the previous close up to the open
    (``liq.news_grid``'s layout) for timestamped ``items`` (``security_id``, ``published``),
    optionally only rows where boolean column ``mask`` is True."""
    from veyra.research.intraday import bars as B

    if mask is not None:
        items = items.filter(pl.col(mask))
    pos = {s: i for i, s in enumerate(ids)}
    items = items.filter(pl.col("security_id").is_in(ids))
    j = np.array([pos[s] for s in items["security_id"].to_list()], dtype=np.int64)
    day = (items["published"].dt.convert_time_zone("America/New_York").dt.date()
           .to_numpy().astype("datetime64[D]"))  # fmt: skip
    mod = items.select(ny_minute()).to_series().to_numpy()
    s, k = place_bucket(day, mod, dates, early)
    D, N = len(dates), len(ids)
    intra = np.zeros((D, B.NB, N), np.int16)
    over = np.zeros((D, N), np.int16)
    ok = s >= 0
    i = ok & (k >= 0)
    np.add.at(intra, (s[i], np.minimum(k[i], B.NB - 1), j[i]), 1)
    o = ok & (k < 0)
    np.add.at(over, (s[o], j[o]), 1)
    return intra, over


def before_counts(intra: np.ndarray, over: np.ndarray, d: np.ndarray, k: np.ndarray,
                  j: np.ndarray) -> np.ndarray:  # fmt: skip
    """Items from the previous close to the end of bucket k-1 (one bucket of latency, as
    ``liq``) for decisions at the end of bucket ``k``."""
    cum = np.cumsum(intra, axis=1, dtype=np.int32)
    return over[d, j] + np.where(k >= 1, cum[d, np.maximum(k - 1, 0), j], 0)


def first_after(intra: np.ndarray, d: np.ndarray, k: np.ndarray, j: np.ndarray) -> np.ndarray:
    """First bucket >= ``k`` with an item (for a news stop after a decision at the end of
    bucket k, whose items from bucket k on were unknown at the decision); -1 if none."""
    from veyra.research.intraday import bars as B

    x = intra[d, :, j] > 0  # (n, 78)
    x &= np.arange(B.NB)[None, :] >= k[:, None]
    return np.where(x.any(axis=1), x.argmax(axis=1), -1)


# --------------------------------------------------------------------------- I4: end-to-end signals


def _year_items(b, news: str, no_8k: bool, window: str = "is"):
    """(intra, over) grids on ``b``'s sessions of the items that block a no-news trade:
    ``news="any"`` every Benzinga article (``liq``), ``"jev"`` informative ones, ``"jev_wide"``
    informative ones with multi-ticker unscored articles ignored; plus 8-Ks when ``no_8k``.
    Items are read up to the end of ``window`` (never past it)."""
    lo = (b.dates[0] - np.timedelta64(10, "D")).astype(object)
    hi = min(b.dates[-1].astype(object), ph.window(window)[1])
    ids = list(b.ids)
    a = article_flags(ids, lo, hi)
    mask = {"any": None, "jev": "informative", "jev_wide": "informative_wide"}[news]
    intra, over = item_grid(a, b.dates, b.early, ids, mask)
    if no_8k:
        i8, o8 = item_grid(eightk_items(ids, lo, hi), b.dates, b.early, ids)
        intra, over = intra + i8, over + o8
    return intra, over


def overextension_r2(tot: float = 2.0, min_sd: float | None = None, news: str = "jev_wide",
                     no_8k: bool = True, window: str = "is"):  # fmt: skip
    """``liq.overextension`` (C1; C2 with ``min_sd=0.018``) with I4's "no news": no blocking item
    (``_year_items``) from the previous close to the end of bucket k-1, and no earnings
    release known by the decision. Everything else is ``liq.overextension``'s rule.
    ``window``: the run's window (``events.run``'s), so the news filter reads its items; with
    ``"is"`` items stop at the in-sample end and a later run would silently lose the filter."""
    from veyra.research.intraday import bars as B
    from veyra.research.intraday import calibrate as CAL
    from veyra.research.intraday import features as F
    from veyra.research.intraday.alphas import liq as L

    def fn(b, p):
        prev = B.load_year(b.year - 1)
        sig_d, _, _ = L._risk(p)
        spy = b.etf["SPY"]
        member = CAL._members(b, p) & ~b.early[:, None]
        member[:, b.col < 0] = False
        c, cp = L._logc(b), L._logc(prev)
        r, rp = L._rw(c, 3), L._rw(cp, 3)
        ab3 = r - r[:, :, [spy]]
        abp = rp - rp[:, :, [prev.etf["SPY"]]]
        z3 = F.ztod(ab3, L._prof(ab3, b, prev, abp))
        del r, rp, abp
        az = np.nan_to_num(np.abs(z3), nan=0.0)
        az[:, : L.K_FIRST] = 0.0
        az[:, L.K_LAST + 1 :] = 0.0
        prior = np.zeros_like(az)
        prior[:, 1:] = np.maximum.accumulate(az, axis=1)[:, :-1]
        cand = (az >= L.ZMIN) & (az > prior)
        sd = b.daily(p, sig_d)
        abc = CAL._abnormal(b, 3)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            big = np.abs(abc) > 3 * (sd * np.sqrt(15 / 390))[:, None, :]
        big[:, :3] = False
        big[:, B.bucket_of("15:00") + 1 :] = False
        kc = big.argmax(axis=1)
        dd, jj = np.nonzero(big.any(axis=1))
        cand[dd, kc[dd, jj], jj] = True
        cand &= member[:, None, :]
        d, k, j = np.nonzero(cand)
        intra, over = _year_items(b, news, no_8k, window)
        before = before_counts(intra, over, d, k, j)
        em = L.earnings_minute(b)
        ok = (before == 0) & ~(em[d, j] < L.REG_OPEN + 5 * (k + 1) - 5)
        d, k, j = d[ok], k[ok], j[ok]
        s = np.sign(ab3[d, k, j])
        rows = b.rows_in(p)
        prow, pc = rows[d], b.col[j]
        sdv = sd[d, j]
        with np.errstate(invalid="ignore", divide="ignore"):
            o = np.log(b.daily(p, p.open))
            kb = np.maximum(k - 3, 0)
            pre_ab = (c[d, kb, j] - o[d, j]) - (c[d, kb, spy] - np.log(b.open[d, 0, spy]))
            tot_s = (s * p.r_on[prow, pc] + s * pre_ab + np.abs(ab3[d, k, j])) / sdv
            r1 = s * p.ret[prow - 1, pc] / sdv
            r5 = (
                s
                * np.nansum(np.stack([p.ret[prow - i, pc] for i in range(1, 6)]), 0)
                / (sdv * np.sqrt(5))
            )
        keep = (s != 0) & (tot_s >= tot) & (r1 > 0) & (r5 > 0)
        if min_sd is not None:
            keep &= sdv >= min_sd
        d, k, j, s = d[keep], k[keep], j[keep], s[keep]
        order = np.lexsort((k, j, d))
        d, k, j, s = d[order], k[order], j[order], s[order]
        first = np.ones(d.size, bool)
        first[1:] = (d[1:] != d[:-1]) | (j[1:] != j[:-1])
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        out[d[first], k[first], j[first]] = (-s[first]).astype(np.int8)
        return out

    return fn


def gap_fade_r2(z: float = 3.0, news: str = "jev_wide", no_8k: bool = True,
                keep: np.ndarray | None = None, keep_ids: list[str] | None = None,
                keep_dates: np.ndarray | None = None, follow: bool = False):  # fmt: skip
    """``liq.gap_fade`` (C3: |r_on| >= ``z`` overnight sigmas, decided at 09:35, entered at the
    09:35-09:40 VWAP) with I4's "no news" from the previous close to the open, optionally
    restricted to a (T, N) bool ``keep`` mask on (``keep_dates``, ``keep_ids``) (I5 / M5
    classes, known by 09:30). ``news=None`` drops the news filter, ``news="has_any"`` keeps
    only names *with* an article since the previous close (``liq.news_grid``); ``follow`` trades with the
    gap instead of against it (news gaps)."""
    from veyra.research.intraday import bars as B
    from veyra.research.intraday import calibrate as CAL
    from veyra.research.intraday.alphas import liq as L

    def fn(b, p):
        _, _, sd_on = L._risk(p)
        member = CAL._members(b, p) & ~b.early[:, None]
        member[:, b.col < 0] = False
        ron = b.daily(p, p.r_on)
        with np.errstate(invalid="ignore", divide="ignore"):
            gz = ron / b.daily(p, sd_on)
        em = L.earnings_minute(b)
        hit = member & np.isfinite(gz) & (np.abs(gz) >= z) & (em >= L.REG_OPEN)
        if news == "has_any":
            _, over = L.news_grid(b, None)
            hit &= over > 0
        elif news is not None:
            _, over = _year_items(b, news, no_8k)
            hit &= over == 0
        if keep is not None:
            pos = {s: i for i, s in enumerate(keep_ids)}
            cc = np.array([pos.get(s, -1) for s in b.ids])
            rr = np.searchsorted(keep_dates, np.asarray(b.dates).astype("datetime64[D]"))
            m = np.zeros((b.D, b.N), bool)
            ok = cc >= 0
            m[:, ok] = keep[rr][:, cc[ok]]
            hit &= m
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        d, j = np.nonzero(hit)
        sgn = np.sign(ron[d, j]) if follow else -np.sign(ron[d, j])
        out[d, 0, j] = sgn.astype(np.int8)
        return out

    return fn


# --------------------------------------------------------------------------- I5 / M5: gap anatomy and participation


def anatomy(v: AU.View, arrs: dict) -> dict[str, np.ndarray]:
    """(T, N) where session d's opening-auction gap was made, all SPY-relative log returns from
    d-1's close, known at d's opening print (09:30):

    - ``a_post``: to d-1's last after-hours trade; ``a_early``: to the last trade 04:00-08:00 of d;
      ``a_late``: to the last trade 08:00-09:25; ``a_oa``: to the opening-auction print (a window
      without trades carries the previous level);
    - shares of ``a_oa``: ``post_sh``, ``early_sh``, ``late_sh`` (08:00-09:25) and ``jump_sh``
      (09:25 -> the print); ``ext_sh`` = 1 - ``jump_sh`` (made in extended hours);
    - ``oa_part`` / ``pm_part``: log opening-auction / pre-market (04:00-09:25) shares over their
      mean of d-21..d-1.
    """
    a = v.ad
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        c0 = AU._lag(np.asarray(a.close, dtype=np.float64))
        adj = (1 + np.asarray(a.r_on, dtype=np.float64)) * c0 / np.asarray(a.open, dtype=np.float64)
        post = AU._lag(np.asarray(arrs["post_last"], dtype=np.float64))
        l_post = np.where(np.isfinite(post), np.log(post / c0), 0.0)
        e = np.asarray(arrs["early_last"], dtype=np.float64)
        l_early = np.where(np.isfinite(e), np.log(e * adj / c0), l_post)
        la = np.asarray(arrs["late_last"], dtype=np.float64)
        l_late = np.where(np.isfinite(la), np.log(la * adj / c0), l_early)
        l_oa = np.log1p(v.r_on)
        s0 = AU._lag(a.spy["close"])
        sp = AU._lag(arrs["spy_post_last"])
        s_post = np.where(np.isfinite(sp), np.log(sp / s0), 0.0)
        s_early = np.where(np.isfinite(arrs["spy_early_last"]),
                           np.log(arrs["spy_early_last"] / s0), s_post)  # fmt: skip
        s_late = np.where(np.isfinite(arrs["spy_late_last"]), np.log(arrs["spy_late_last"] / s0),
                          s_early)  # fmt: skip
        s_oa = np.log(a.spy["oa"] / s0)
        out = {"a_post": l_post - s_post[:, None], "a_early": l_early - s_early[:, None],
               "a_late": l_late - s_late[:, None], "a_oa": l_oa - s_oa[:, None]}  # fmt: skip
        tot = out["a_oa"]
        out["post_sh"] = out["a_post"] / tot
        out["early_sh"] = (out["a_early"] - out["a_post"]) / tot
        out["late_sh"] = (out["a_late"] - out["a_early"]) / tot
        out["jump_sh"] = (tot - out["a_late"]) / tot
        out["ext_sh"] = 1 - out["jump_sh"]
        lo = np.log(np.maximum(np.asarray(a.oa_vol, dtype=np.float64), 1.0))
        lo = np.where(np.asarray(a.oa_vol) > 0, lo, np.nan)
        out["oa_part"] = lo - AU._lag(AU.ts_mean(lo, 21, 10))
        lp = np.log1p(np.nan_to_num(np.asarray(a.pm_vol, dtype=np.float64)))
        out["pm_part"] = lp - AU._lag(AU.ts_mean(lp, 21, 10))
    return out


def attach(t: pl.DataFrame, v: AU.View, arrays: dict[str, np.ndarray]) -> pl.DataFrame:
    """Add (T, N) arrays' values at each row's (``session``, ``security_id``)."""
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    d = np.searchsorted(v.dates, t["session"].to_numpy().astype("datetime64[D]"))
    j = np.array([pos.get(s, -1) for s in t["security_id"].to_list()], dtype=np.int64)
    ok = (j >= 0) & (d < v.ad.T)
    cols = {}
    for k, x in arrays.items():
        val = np.full(t.height, np.nan)
        val[ok] = x[d[ok], j[ok]]
        cols[k] = val
    return t.with_columns([pl.Series(k, x) for k, x in cols.items()])


# --------------------------------------------------------------------------- M6: retail-attention MOO fade


def attention_parts(v: AU.View, arrs: dict) -> dict[str, np.ndarray]:
    """(T, N) parts of M6's attention score at session d, all known before 09:25 of d: d-1's
    retail-share shock (against d-22..d-2) and BJZZ retail imbalance, the Wikipedia view jump
    known at d, d-1's absolute return over sigma and log dollar-volume surprise, and the
    tug-of-war signal (mean opening-auction overnight return over d-252..d-1)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        rs = np.asarray(arrs["retail_share"], dtype=np.float64)
        ldv = np.log(np.maximum(np.asarray(v.ad.dv, dtype=np.float64), 1.0))
        return {
            "retail_shock": AU._lag(_z_trailing(rs)),
            "retail_oib": AU._lag(np.asarray(v.ad.rofi, dtype=np.float64)),
            "wiki_jump": np.asarray(arrs["wiki_jump"], dtype=np.float64),
            "abs_ret": AU._lag(np.abs(v.ret)) / v.sig_cc,
            "vol_surprise": AU._lag(ldv - AU._lag(AU.ts_mean(ldv, 21, 10))),
            "tug": AU.trailing(v, "on", 252),
        }


def m6_signal(v: AU.View, arrs: dict, z: float = 1.5, q: float = 0.1,
              parts: dict | None = None, use: tuple[str, ...] | None = None) -> np.ndarray:  # fmt: skip
    """M6: short (MOO -> MOC) names with no earnings release known at the open, a pre-market gap
    (SPY-relative, over overnight sigma) above ``z`` and an attention score (mean cross-sectional
    percentile of ``use`` parts, at least 3 present) in the top ``q`` of members."""
    parts = parts or attention_parts(v, arrs)
    use = use or tuple(parts)
    score = AU.composite([(parts[k], 1.0) for k in use], v.member, min(3, len(use)))
    top = AU.pct_rank(score, v.member) >= 0.5 - q
    gz = premarket_z(v, arrs, "on")
    earn = np.asarray(v.ad.earn) > 0
    with np.errstate(invalid="ignore"):
        hit = v.member & top & (gz > z) & ~earn
    return np.where(hit, -1, 0).astype(np.int8)


def matched_tug(v: AU.View, sig: np.ndarray) -> np.ndarray:
    """The plain tug-of-war short-intraday leg at ``sig``'s count: each session, short the k
    members with the highest tug-of-war signal, k = that session's number of ``sig`` trades."""
    s = AU.trailing(v, "on", 252)
    s = np.where(v.member & np.isfinite(s), s, -np.inf)
    k = (sig != 0).sum(axis=1)
    out = np.zeros(sig.shape, np.int8)
    for d in np.nonzero(k)[0]:
        top = np.argsort(-s[d])[: k[d]]
        top = top[np.isfinite(s[d, top])]
        out[d, top] = -1
    return out


# --------------------------------------------------------------------------- M31: capital-state gates


def trailing_book(t: pl.DataFrame, sessions: np.ndarray, w: int = 5) -> pl.DataFrame:
    """Per session: the book's summed gross P&L over the previous ``w`` sessions (d-w..d-1; trades
    exit at the close, so it is known before session d opens). ``t``: the ungated (shadow)
    book's trade log (``session``, ``gross``)."""
    cal = pl.DataFrame({"session": np.asarray(sessions).astype("datetime64[D]")}).with_columns(
        pl.col("session").cast(pl.Date)
    )
    daily = cal.join(t.group_by("session").agg(pl.col("gross").sum().alias("dg")), on="session",
                     how="left").fill_null(0.0).sort("session")  # fmt: skip
    return daily.with_columns(pl.col("dg").shift(1).rolling_sum(w).alias(f"book{w}")).drop("dg")


def trigger_count(t: pl.DataFrame) -> pl.DataFrame:
    """Adds ``trig``: the session's number of triggers decided at or before each trade's bucket
    (known at its decision)."""
    c = (t.group_by("session", "bucket").agg(pl.len().alias("_n")).sort("session", "bucket")
         .with_columns(pl.col("_n").cum_sum().over("session").alias("trig")).drop("_n"))  # fmt: skip
    return t.join(c, on=["session", "bucket"], how="left")
