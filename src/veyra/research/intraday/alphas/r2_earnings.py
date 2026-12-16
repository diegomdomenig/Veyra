"""Round 2, batch 5: earnings and analysts at the auctions (ideas I16 + M30, I19, I20, I18).

Report: ``reports/intraday/r2_earnings.md``. Every trade is auction to auction (the auction
family's evaluator, ``alphas.auction.evaluate``): MOO -> MOC of session d ("id") or MOC of
d-1 -> MOO of d ("on"), SPY-hedged, ``auction_bps`` a side. In-sample window only.

**Earnings path (I16 + M30).** For every earnings release whose reaction session d is
reached through the extended-hours tape (after the close of d-1 or before the open of d), the
move from the previous official close to 09:25 of d is split at three extended-hours VWAP
points (1-minute bars, both sessions' extended hours; ``ext_bars``):

- ``p_h``: the headline point, VWAP of the bars starting in [t_r + H0, t_r + H1) minutes;
- ``p_c``: the end of the call window, VWAP of [t_r + C0, t_r + C1);
- ``p_p``: the pre-open point, VWAP of [P0, P1) of d (08:55-09:25).

``t_r`` is the release time (``release_anchor``): Benzinga's time (mostly rounded to the
hour: 16:00 / 08:00), refined by the 8-K item 2.02 acceptance time when one was accepted the
same day near it. No window ends after 09:25 of d, so the moves are known before the 09:28
MOO cut-off. A window needs ``MIN_TRADES`` trades, else its point is missing. Moves are log
returns minus SPY's over the same windows, in overnight sigmas (63-session std of the
overnight auction return through d-1): ``h`` (close -> p_h), ``c`` (p_h -> p_c), ``r``
(p_c -> p_p). When the call window would run into the pre-open window (most before-open
releases), ``c`` is missing and ``r`` runs from p_h.

**Analyst actions (I19, I20).** Benzinga analyst-channel headlines are parsed locally into
structured fields (``parse_rating`` / ``parse_target``: broker, action, old and new price
target); nothing of the text is stored or printed. An article is usable at d's open when it
was published in (15:45 of d-1, 09:20 of d] (``open_window``).
"""

from __future__ import annotations

import logging
import re
from datetime import date, datetime, time, timedelta

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ph
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import auction as A

log = logging.getLogger(__name__)

FAMILY = "r2_earnings"
ROOT = config.DATA_DIR / "research" / "intraday" / "r2_earnings"
IX_NEWS = config.DATA_DIR / "research" / "intraday" / "ix_news"
RAW_MIN = config.RAW_DIR / "minute"
BZ = config.DATA_DIR / "clean" / "benzinga"
YEARS = ph.years("is")  # never past the in-sample window
NY = "America/New_York"

H0, H1 = 5, 30  # headline VWAP window, minutes after t_r
C0, C1 = 90, 120  # end-of-call VWAP window
P0, P1 = time(8, 55), time(9, 25)  # pre-open VWAP window of d
MIN_TRADES = 3
CM1 = C.CostModel(auction_bps=1.0)
CM3 = C.CostModel(auction_bps=3.0)


# --------------------------------------------------------------------------- extended hours


def ext_bars(year: int, ids: list[str] | None = None, root=RAW_MIN) -> pl.DataFrame:
    """Extended-hours 1-minute bars of ``year`` (REST files, which carry Massive's VWAP; the
    flat files fill (security, session) pairs REST lacks): security_id, ts (naive New York,
    the minute's start), session_date, px (``bars.minute_price``), volume, trades."""
    from veyra.research.intraday import bars as B

    cols = ["security_id", "ts", "session_date", "open", "high", "low", "close", "volume",
            "vwap", "trades"]  # fmt: skip

    def scan(files):
        lf = pl.scan_parquet(files).filter(~pl.col("regular")).select(cols)
        if ids is not None:
            lf = lf.filter(pl.col("security_id").is_in(ids))
        return lf.collect().with_columns(pl.col("vwap").cast(pl.Float32))

    rest_files = sorted((root / str(year)).glob("*.parquet"))
    flat_files = sorted((root / "flat" / str(year)).glob("*.parquet"))
    flat = scan(flat_files)
    if rest_files:
        rest = scan(rest_files)
        keys = rest.select("security_id", "session_date").unique()
        df = pl.concat([rest, flat.join(keys, on=["security_id", "session_date"], how="anti")])
    else:
        df = flat
    return df.select(
        "security_id",
        pl.col("ts").dt.replace_time_zone(None).dt.cast_time_unit("us").alias("ts"),
        "session_date",
        B.minute_price().cast(pl.Float64).alias("px"),
        "volume",
        "trades",
    ).sort("security_id", "ts")


def spy_id(year: int) -> str:
    from veyra.research.intraday import bars as B

    return B._etf_ids(year)["SPY"]


# --------------------------------------------------------------------------- release anchor


def release_anchor(rel_ny: datetime, timing: str, sec_ny: datetime | None) -> datetime:
    """The release time used to place the headline window. Benzinga's time is mostly rounded
    to the hour; the same-day 8-K acceptance (usually minutes after the wire) refines it:
    when the 8-K came at most 30 minutes after Benzinga's time, or before it (up to 3 hours),
    the release is taken as min(Benzinga, 8-K); when it came 30-180 minutes after, as the
    8-K time minus 15 minutes. After-close releases on a session day start no earlier than
    16:00."""
    t = rel_ny
    if sec_ny is not None:
        dm = (sec_ny - rel_ny).total_seconds() / 60
        if -180 <= dm <= 30:
            t = min(rel_ny, sec_ny)
        elif 30 < dm <= 180:
            t = sec_ny - timedelta(minutes=15)
    if timing == "amc" and t.time() < time(16) and t.date() == rel_ny.date() \
            and rel_ny.time() >= time(16):  # fmt: skip
        t = datetime.combine(t.date(), time(16))
    return t


def path_windows(ev: pl.DataFrame) -> pl.DataFrame:
    """Adds the VWAP windows (naive New York datetimes) to events with ``t_r`` (release
    anchor), ``session`` (reaction session d) and ``timing``:

    h_a..h_b (headline), c_a..c_b (end of call), p_a..p_b (``P0``-``P1`` of d). Every window
    ends by 09:25 of d. The call window is dropped (null) when it would end after ``P0`` of d;
    the headline window is dropped when it would end after ``P0`` as well (then the release is
    too close to the open to split)."""
    d = pl.col("session").cast(pl.Datetime("us"))
    p_a = d + pl.duration(hours=P0.hour, minutes=P0.minute)
    p_b = d + pl.duration(hours=P1.hour, minutes=P1.minute)
    tr = pl.col("t_r")
    h_a, h_b = tr + pl.duration(minutes=H0), tr + pl.duration(minutes=H1)
    c_a, c_b = tr + pl.duration(minutes=C0), tr + pl.duration(minutes=C1)
    return ev.with_columns(
        pl.when(h_b <= p_a).then(h_a).alias("h_a"),
        pl.when(h_b <= p_a).then(h_b).alias("h_b"),
        pl.when(c_b <= p_a).then(c_a).alias("c_a"),
        pl.when(c_b <= p_a).then(c_b).alias("c_b"),
        p_a.alias("p_a"),
        p_b.alias("p_b"),
    )


def _cum_at(cum: pl.DataFrame, pts: pl.DataFrame, col: str, sid: str) -> pl.DataFrame:
    """Cumulative pv / volume / trades of the bars that start strictly before ``pts[col]``."""
    q = pts.select("_k", sid, pl.col(col).alias("_t")).drop_nulls("_t").sort("_t")
    j = q.join_asof(cum, left_on="_t", right_on="ts", by_left=sid, by_right="security_id",
                    strategy="backward", allow_exact_matches=False)  # fmt: skip
    return j.select("_k", *[pl.col(c).fill_null(0.0).alias(f"{c}@{col}")
                            for c in ("cpv", "cv", "cn")])  # fmt: skip


def window_vwaps(bars: pl.DataFrame, win: pl.DataFrame, key: str = "eid",
                 sid: str = "security_id") -> pl.DataFrame:  # fmt: skip
    """VWAP (``<w>_px``) and trade count (``<w>_n``) of ``bars`` (security_id, ts, px,
    volume, trades) inside each window of ``win`` (key, security_id, and ``<w>_a`` /
    ``<w>_b`` for w in h, c, p), and the dollar volume from the end of the headline window
    to the end of the call window (``cv_dv``). Bars count when they *start* in [a, b). A
    point with fewer than ``MIN_TRADES`` trades is null. Uses as-of joins on cumulative sums
    (no event x bar product)."""
    cum = (
        bars.sort("security_id", "ts")
        .with_columns(
            (pl.col("px") * pl.col("volume")).cum_sum().over("security_id").alias("cpv"),
            pl.col("volume").cum_sum().over("security_id").alias("cv"),
            pl.col("trades").cast(pl.Float64).cum_sum().over("security_id").alias("cn"),
        )
        .select("security_id", "ts", "cpv", "cv", "cn")
    )
    pts = win.select(pl.col(key).alias("_k"), pl.col(sid), "h_a", "h_b", "c_a", "c_b", "p_a",
                     "p_b").with_columns(pl.col(sid).cast(pl.String))  # fmt: skip
    out = win.select(pl.col(key).alias("_k"))
    for c in ("h_a", "h_b", "c_a", "c_b", "p_a", "p_b"):
        out = out.join(_cum_at(cum, pts, c, sid), on="_k", how="left")
    exprs = []
    for w in ("h", "c", "p"):
        dpv = pl.col(f"cpv@{w}_b") - pl.col(f"cpv@{w}_a")
        dv = pl.col(f"cv@{w}_b") - pl.col(f"cv@{w}_a")
        dn = pl.col(f"cn@{w}_b") - pl.col(f"cn@{w}_a")
        exprs += [pl.when((dn >= MIN_TRADES) & (dv > 0)).then(dpv / dv).alias(f"{w}_px"),
                  dn.alias(f"{w}_n")]  # fmt: skip
    exprs.append(
        pl.when(pl.col("cpv@c_b").is_not_null())
        .then(pl.col("cpv@c_b") - pl.col("cpv@h_b"))
        .otherwise(0.0)
        .alias("cv_dv")
    )
    return out.select(pl.col("_k").alias(key), *exprs)


def earnings_events(years=YEARS, earn: pl.DataFrame | None = None) -> pl.DataFrame:
    """Earnings releases (``news.earnings_releases`` cache, or the frame ``earn`` from it)
    reached through the extended-hours tape ("bmo" / "amc"), reaction sessions in ``years``,
    with the 8-K acceptance time and the release anchor ``t_r``."""
    ph.guard(list(years), "earnings years")
    src = pl.read_parquet(IX_NEWS / "earnings.parquet") if earn is None else earn
    e = src.filter(
        pl.col("timing").is_in(["bmo", "amc"]),
        pl.col("session").dt.year().is_between(min(years), max(years)),
    )
    sec = (
        pl.scan_parquet(BZ / "earnings.parquet")
        .filter(pl.col("sec_accepted").is_not_null(), pl.col("sec_gap_days").is_between(-1, 1))
        .select("benzinga_id", "security_id",
                pl.col("sec_accepted").dt.convert_time_zone(NY).dt.replace_time_zone(None)
                .alias("sec_ny"))
        .collect()
        .unique(["benzinga_id", "security_id"])
    )  # fmt: skip
    e = e.join(sec, on=["benzinga_id", "security_id"], how="left")
    tr = [release_anchor(r, t, s) for r, t, s in
          zip(e["rel_ny"].to_list(), e["timing"].to_list(), e["sec_ny"].to_list(), strict=True)]  # fmt: skip
    e = e.with_columns(pl.Series("t_r", tr, dtype=pl.Datetime("us")))
    # the anchor must stay before the decision: never after 09:10 of d
    lim = pl.col("session").cast(pl.Datetime("us")) + pl.duration(hours=9, minutes=10)
    e = e.with_columns(pl.min_horizontal("t_r", lim).alias("t_r"))
    return e.with_row_index("eid").with_columns(pl.col("eid").cast(pl.Int64))


def build_paths(years=YEARS, root=ROOT, earn: pl.DataFrame | None = None) -> pl.DataFrame:
    """Per earnings event: the extended-hours VWAP points (``window_vwaps``) for the stock and
    for SPY. Cached as ``root/paths.parquet``. Years after the in-sample window go only to a
    root other than ``ROOT``, with ``earn`` that window's ``news.earnings_releases`` frame."""
    from pathlib import Path

    if max(years) > YEARS[-1] and Path(root).resolve() == ROOT.resolve():
        raise PermissionError("r2_earnings: paths after the in-sample window never go to ROOT")
    root.mkdir(parents=True, exist_ok=True)
    ev = path_windows(earnings_events(years, earn))
    outs = []
    for y in sorted(set(years) | {min(years) - 1}):
        # the windows of reaction sessions in year y (and early January's after-close windows
        # in year y - 1) use bars of sessions y - 1 .. y
        lo = datetime(y, 1, 1)
        hi = datetime(y + 1, 1, 1)
        sub = ev.filter((pl.col("p_b") >= lo) & (pl.min_horizontal("h_a", "c_a", "p_a") < hi))
        if sub.is_empty():
            continue
        ids = sub["security_id"].unique().to_list()
        spy = spy_id(y)
        bars = ext_bars(y, ids + [spy])
        w = window_vwaps(bars.filter(pl.col("security_id") != spy), sub)
        sw = window_vwaps(bars.filter(pl.col("security_id") == spy),
                          sub.with_columns(pl.lit(spy).alias("security_id")))  # fmt: skip
        sw = sw.rename({c: f"spy_{c}" for c in sw.columns if c != "eid"})
        outs.append(w.join(sw, on="eid", how="left").with_columns(pl.lit(y).alias("bar_year")))
        log.info("paths %d: %d events, %d bars", y, sub.height, bars.height)
        del bars
    got = pl.concat(outs)
    # an event spanning two bar years appears twice: combine the halves per window
    agg = []
    for w in ("h", "c", "p"):
        for pre in ("", "spy_"):
            agg.append(pl.col(f"{pre}{w}_px").drop_nulls().first().alias(f"{pre}{w}_px"))
            agg.append(pl.col(f"{pre}{w}_n").fill_null(0).sum().alias(f"{pre}{w}_n"))
    agg.append(pl.col("cv_dv").sum())
    got = got.group_by("eid").agg(agg)
    out = ev.join(got, on="eid", how="left")
    out.write_parquet(root / "paths.parquet")
    return out


def load_paths(root=ROOT) -> pl.DataFrame:
    return pl.read_parquet(root / "paths.parquet")


# --------------------------------------------------------------------------- event tables


def _cells(v: A.View, df: pl.DataFrame, dcol: str = "session") -> tuple[np.ndarray, np.ndarray]:
    """Row (session) and column (security) of each event in the auction dataset (-1 if
    absent)."""
    d = df[dcol].to_numpy().astype("datetime64[D]")
    r = np.searchsorted(v.dates, d)
    rc = np.minimum(r, len(v.dates) - 1)
    r = np.where((r < len(v.dates)) & (v.dates[rc] == d), r, -1)
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    c = np.array([pos.get(s, -1) for s in df["security_id"].to_list()], dtype=np.int64)
    return r, c


def to_signal(v: A.View, df: pl.DataFrame, side: str = "side", dcol: str = "session"
              ) -> np.ndarray:  # fmt: skip
    """(T, N) int8 from event rows (``dcol`` = the trade's session d, security_id, side);
    the first row wins when several share a cell."""
    out = np.zeros((len(v.dates), len(v.ad.ids)), np.int8)
    if df.is_empty():
        return out
    r, c = _cells(v, df, dcol)
    s = df[side].fill_null(0).to_numpy().astype(np.int8)
    ok = (r >= 0) & (c >= 0) & (s != 0)
    r, c, s = r[ok], c[ok], s[ok]
    _, first = np.unique(r * out.shape[1] + c, return_index=True)
    out[r[first], c[first]] = s[first]
    return out


def open_book_cells(years=YEARS) -> pl.DataFrame:
    """The news family's earnings open book (``news.earnings_open_book``, both legs): session,
    security_id, book_side, book_leg."""
    from veyra.research.intraday.alphas import news as NW

    b = NW.earnings_open_book(NW.opens_with_context(years))
    return b.select("session", "security_id", pl.col("side").alias("book_side"),
                    pl.col("leg").alias("book_leg")).unique(["session", "security_id"])  # fmt: skip


def path_table(v: A.View, paths: pl.DataFrame | None = None,
               book: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """One row per member earnings event with a reaction session in the in-sample window:

    - ``h``, ``c``, ``r`` (moves in overnight sigmas, SPY-adjusted; see the module docstring),
      ``later`` (= c + r, or r alone when c is missing: everything after the headline point),
      ``g_p`` (previous close -> the pre-open point);
    - ``pmz``: the auction family's pre-market gap z at 09:25 (candidate C's signal);
    - ``cv_adv``: dollar volume from the headline point to the end of the call window over
      the 21-session ADV through d-1;
    - ``in_c`` (|pmz| > 4: candidate C trades it), ``in_book`` (the open book trades it);
    - ``y_id``: the MOO -> MOC return minus SPY's (for diagnostics; trades are evaluated by
      ``auction.evaluate``)."""
    p = load_paths() if paths is None else paths
    r, c = _cells(v, p)
    ok = (r >= 0) & (c >= 0)
    p = p.filter(pl.Series(ok))
    r, c = r[ok], c[ok]
    mem = v.member[r, c]
    p, r, c = p.filter(pl.Series(mem)), r[mem], c[mem]
    a = v.ad
    with np.errstate(invalid="ignore", divide="ignore"):
        base = np.asarray(a.open, dtype=np.float64)[r, c] / (
            1 + np.asarray(a.r_on, np.float64)[r, c]
        )
        spy_prev = np.r_[np.nan, a.spy["close"][:-1]][r]
        adv = A._lag(A.ts_mean(np.asarray(a.dv, dtype=np.float64), 21, 5))[r, c]
    pmz = A.premarket_gap(v)[r, c]
    sig_c = A.cand_earnings_gap(v, 4.0)[0][1][r, c]
    p = p.with_columns(
        pl.Series("d", r), pl.Series("j", c), pl.Series("base", base),
        pl.Series("spy_prev", spy_prev), pl.Series("sig", v.sig_on[r, c]),
        pl.Series("pmz", pmz).fill_nan(None), pl.Series("adv", adv),
        pl.Series("y_id", v.r_id[r, c] - v.spy_id[r]).fill_nan(None),
        pl.Series("dv_rank", v.dv_rank[r, c]).fill_nan(None),
        pl.Series("pm_last", np.asarray(a.pm_last, np.float64)[r, c]).fill_nan(None),
    )  # fmt: skip

    def lr(x, y):
        return (pl.col(x) / pl.col(y)).log()

    hs = lr("h_px", "base") - lr("spy_h_px", "spy_prev")
    cs = lr("c_px", "h_px") - lr("spy_c_px", "spy_h_px")
    pre = pl.coalesce("c_px", "h_px")
    spre = pl.coalesce("spy_c_px", "spy_h_px")
    rs = (pl.col("p_px") / pre).log() - (pl.col("spy_p_px") / spre).log()
    gp = lr("p_px", "base") - lr("spy_p_px", "spy_prev")
    p = p.with_columns(
        (hs / pl.col("sig")).alias("h"),
        pl.when(pl.col("c_px").is_not_null()).then(cs / pl.col("sig")).alias("c"),
        (rs / pl.col("sig")).alias("r"),
        (gp / pl.col("sig")).alias("g_p"),
        (pl.col("cv_dv") / pl.col("adv")).alias("cv_adv"),
    ).with_columns(
        (pl.col("g_p") - pl.col("h")).alias("later"),
        pl.Series("in_c", sig_c != 0),
    )
    for col in ("h", "c", "r", "g_p", "later"):
        p = p.with_columns(pl.col(col).fill_nan(None))
    bk = open_book_cells() if book is None else book
    p = p.join(bk, on=["session", "security_id"], how="left").with_columns(
        pl.col("book_side").is_not_null().alias("in_book")
    )
    return p.unique(["session", "security_id"], keep="first").sort("session", "security_id")


def path_class(t: pl.DataFrame, confirm: float = 0.25, reject: float = 0.5) -> pl.DataFrame:
    """M30's classes of the later path against the headline move: "confirmed" (same sign,
    at least ``confirm`` x |h|), "rejected" (retraces at least ``reject`` x |h|), "middle",
    or "na" (no headline or pre-open point)."""
    s = pl.col("h").sign()
    lat = pl.col("later") * s
    return t.with_columns(
        pl.when(pl.col("h").is_null() | pl.col("later").is_null()).then(pl.lit("na"))
        .when(lat >= confirm * pl.col("h").abs()).then(pl.lit("confirmed"))
        .when(lat <= -reject * pl.col("h").abs()).then(pl.lit("rejected"))
        .otherwise(pl.lit("middle")).alias("path")
    )  # fmt: skip


def call_disagree(t: pl.DataFrame, frac: float = 0.5, min_c: float = 1.0,
                  min_vol: float = 0.002) -> pl.DataFrame:  # fmt: skip
    """I16: the call-window move goes against the headline move, is at least ``frac`` of it
    and ``min_c`` overnight sigmas, on call-window dollar volume of at least ``min_vol`` of
    ADV. Side = the call's direction."""
    return t.filter(
        pl.col("c").is_not_null() & pl.col("h").is_not_null()
        & (pl.col("c").sign() != pl.col("h").sign())
        & (pl.col("c").abs() >= frac * pl.col("h").abs()) & (pl.col("c").abs() >= min_c)
        & (pl.col("cv_adv") >= min_vol)
    ).with_columns(pl.col("c").sign().cast(pl.Int8).alias("side"))  # fmt: skip


def evaluate_set(v: A.View, df: pl.DataFrame, name: str, idea: str, params: dict | None = None,
                 cm: C.CostModel = CM1, log: bool = True, leg: str = "id", window: str = "is",
                 allow_ph: bool = False) -> E.Result:  # fmt: skip
    """Auction evaluation (``auction.evaluate``) of an event set with a ``side`` column and
    the trade's session in ``session``; logged under ``FAMILY`` (the window's run log)."""
    sig = to_signal(v, df)
    res = A.evaluate(v, sig, leg, name, idea, params, log=False, cm=cm, window=window,
                     allow_ph=allow_ph)  # fmt: skip
    if log:
        E.log_run(res, FAMILY, idea, {"leg": leg, "auction_bps": cm.auction_bps, **(params or {})},
                  window=window)  # fmt: skip
    return res


def tape_active(t: pl.DataFrame, min_trades: int = 30) -> pl.Expr:
    """At least ``min_trades`` trades in the 08:55-09:25 pre-open window of d (known at 09:25)."""
    return pl.col("p_n").fill_null(0) >= min_trades


def earnings_sets(t: pl.DataFrame) -> dict[str, tuple[pl.DataFrame, dict]]:
    """The earnings-path event sets of the report (each with ``side``), keyed by name."""
    t = path_class(t) if "path" not in t.columns else t
    gs = pl.col("pmz").sign().cast(pl.Int8).alias("side")
    hs = pl.col("h").sign().cast(pl.Int8).alias("side")
    c = t.filter("in_c").with_columns(gs)
    out: dict[str, tuple[pl.DataFrame, dict]] = {}
    for k in ("confirmed", "middle", "rejected", "na"):
        out[f"m30_c_{k}"] = (c.filter(pl.col("path") == k), {"path": k, "within": "C"})
    for k in ("confirmed", "rejected"):
        out[f"m30_h2_{k}"] = (t.filter(pl.col("h").abs() >= 2, pl.col("path") == k)
                              .with_columns(hs), {"path": k, "h_min": 2})  # fmt: skip
    base = call_disagree(t)
    out["i16_call"] = (base, {"frac": 0.5, "min_c": 1.0, "min_vol": 0.002})
    out["i16_call_outside"] = (base.filter(~pl.col("in_c"), ~pl.col("in_book")),
                               {"frac": 0.5, "min_c": 1.0, "min_vol": 0.002, "outside": True})  # fmt: skip
    for lo in (1, 2):  # post hoc: follow everything after the headline point
        out[f"m30_later{lo}"] = (t.filter(pl.col("later").abs() >= lo).with_columns(
            pl.col("later").sign().cast(pl.Int8).alias("side")), {"later_min": lo, "post_hoc": True})  # fmt: skip
    out["c_tape30"] = (c.filter(tape_active(c, 30)), {"min_trades": 30})
    out["c_tape100"] = (c.filter(tape_active(c, 100)), {"min_trades": 100})
    out["c_thin"] = (c.filter(~tape_active(c, 30)), {"max_trades": 30})
    return out


def liq_table(res: E.Result) -> dict[str, float]:
    """Gross bp by liquidity group (rank of the 21-day dollar volume among members)."""
    df = A.by_liquidity(res)
    return {r["liq"]: r["gross_bps"] for r in df.iter_rows(named=True)}


def row(res: E.Result, res3: E.Result | None = None) -> dict:
    """The report's summary fields for one evaluated set (``res3``: the same at 3 bp a side)."""
    s = res.summary
    out = {
        "name": res.name, "n": s["n_trades"], "per_day": s["trades_per_day"],
        "gross": s["gross_bps"], "t": s["t_gross"], "cost": s["cost_bps"], "net": s["net_bps"],
        "hit": s["hit_rate"], "sh_g": s["sharpe_gross"], "sh_n": s["sharpe_net"],
        "yrs_pos": A.years_positive(res), "top5": s["top5pct_days_share"],
        "capped": s["capped_share"],
    }  # fmt: skip
    if res3 is not None:
        out["net3"] = res3.summary["net_bps"]
        out["sh_n3"] = res3.summary["sharpe_net"]
    return out


# --------------------------------------------------------------------------- analyst headlines
#
# Benzinga's analyst headlines are formulaic: "<Broker> Upgrades <Company> to <Rating>, Raises
# PT to $X", "<Broker> Maintains <Company> at <Rating>, Lowers PT from $A to $B", ... The
# parser keeps only structured fields; no text leaves this function.

ANALYST_CHANNELS = ("analyst ratings", "price target", "upgrades", "downgrades", "initiation",
                    "reiteration")  # fmt: skip
_VERB = (
    r"Upgrades|Downgrades|Maintains|Maitnains|Reiterates|Initiates|Resumes|Assumes|"
    r"Reinstates|Raises|Lowers|Lifts|Cuts|Boosts|Upgraded|Downgraded|Reduces|Trims|Ups"
)
_BROKER = re.compile(rf"^(?:UPDATE:\s*)?(?P<b>[A-Z][^,:;]{{1,40}}?)\s+(?P<v>{_VERB})\b")
_FROM_TO = re.compile(r"from\s+\$\s?(?P<a>\d[\d,]*(?:\.\d+)?)\s+to\s+\$\s?(?P<b>\d[\d,]*(?:\.\d+)?)",
                      re.IGNORECASE)  # fmt: skip
_TO_FROM = re.compile(r"to\s+(?:[A-Za-z-]+\s+){0,3}\$\s?(?P<b>\d[\d,]*(?:\.\d+)?)\s+from\s+\$\s?"
                      r"(?P<a>\d[\d,]*(?:\.\d+)?)", re.IGNORECASE)  # fmt: skip
_PT_NEW = re.compile(
    r"(?:\b(?:PT|Price\s+Target|Target)\b[^$;]{0,25}?\$\s?(?P<x>\d[\d,]*(?:\.\d+)?))|"
    r"(?:\$\s?(?P<y>\d[\d,]*(?:\.\d+)?)\s+(?:PT|Price\s+Target|Target)\b)|"
    r"(?:\b(?:Raises|Lowers|Lifts|Cuts|Boosts|Reduces|Trims)\s+to\s+\$\s?(?P<z>\d[\d,]*(?:\.\d+)?))|"
    r"(?:\bAnnounces\s+\$\s?(?P<w>\d[\d,]*(?:\.\d+)?))",
    re.IGNORECASE,
)
_PT_UP = re.compile(r"\b(?:Raises|Lifts|Boosts|Ups|Increases|Bumps)\b[^;]{0,30}?(?:PT|Price\s+"
                    r"Target|Target|\bto\s+\$)", re.IGNORECASE)  # fmt: skip
_PT_DOWN = re.compile(r"\b(?:Lowers|Cuts|Reduces|Trims|Slashes)\b[^;]{0,30}?(?:PT|Price\s+"
                      r"Target|Target|\bto\s+\$)", re.IGNORECASE)  # fmt: skip
_BROKER_DROP = {"and", "co", "company", "securities", "capital", "markets", "group", "research",
                "partners", "llc", "inc", "ltd", "the", "update", "llp", "lp"}  # fmt: skip


def broker_key(name: str) -> str:
    """Normalised broker id: lower-case letters of the name without corporate suffix words,
    first 8 characters ("JP Morgan", "J.P. Morgan" and "JPMorgan" -> "jpmorgan")."""
    toks = re.sub(r"&amp;|&", " and ", name.lower()).replace(".", "").split()
    s = "".join(re.sub(r"[^a-z]", "", t) for t in toks if re.sub(r"[^a-z]", "", t)
                not in _BROKER_DROP)  # fmt: skip
    return s[:8]


def _f(x: str | None) -> float:
    return float(x.replace(",", "")) if x else float("nan")


def parse_rating(title: str) -> dict:
    """Structured fields of one analyst headline: ``broker`` (``broker_key``, "" if none),
    ``action`` (+1 upgrade, -1 downgrade, 0 maintain / reiterate, 2 initiate or resume, None
    if no rating verb), ``pt_dir`` (+1 raised, -1 lowered, 0 none / maintained), ``pt_old``
    and ``pt_new`` (dollars, NaN if absent)."""
    out = {"broker": "", "action": None, "pt_dir": 0, "pt_old": float("nan"),
           "pt_new": float("nan")}  # fmt: skip
    if not title:
        return out
    t = title.replace("&amp;", "&")
    m = _BROKER.search(t)
    if m:
        out["broker"] = broker_key(m.group("b"))
        v = m.group("v").lower()
        if v.startswith("upgrade"):
            out["action"] = 1
        elif v.startswith("downgrade"):
            out["action"] = -1
        elif v in ("maintains", "maitnains", "reiterates"):
            out["action"] = 0
        elif v in ("initiates", "resumes", "assumes", "reinstates"):
            out["action"] = 2
    m = _FROM_TO.search(t) or _TO_FROM.search(t)
    if m:
        out["pt_old"], out["pt_new"] = _f(m.group("a")), _f(m.group("b"))
    else:
        m = _PT_NEW.search(t)
        if m:
            out["pt_new"] = _f(m.group("x") or m.group("y") or m.group("z") or m.group("w"))
    if _PT_UP.search(t):
        out["pt_dir"] = 1
    elif _PT_DOWN.search(t):
        out["pt_dir"] = -1
    elif np.isfinite(out["pt_old"]) and np.isfinite(out["pt_new"]) and out["pt_old"] > 0:
        out["pt_dir"] = int(np.sign(out["pt_new"] - out["pt_old"]))
    return out


def analyst_articles(lo: date, hi: date) -> pl.DataFrame:
    """Single-ticker Benzinga analyst-channel articles published in [lo, hi] (New York dates),
    parsed into structured fields (``parse_rating``): id, security_id, ny (naive New York
    time), broker, action, pt_dir, pt_old, pt_new. The headline itself is not kept."""
    nt = (
        pl.scan_parquet(BZ / "news_tickers.parquet")
        .filter(pl.col("security_id").is_not_null(), pl.col("n_tickers") == 1)
        .with_columns(pl.col("published").dt.convert_time_zone(NY).dt.replace_time_zone(None)
                      .alias("ny"))
        .filter(pl.col("ny").dt.date().is_between(lo, hi))
        .select("id", "security_id", "ny")
    )  # fmt: skip
    art = (
        pl.scan_parquet(BZ / "news.parquet")
        .filter(pl.col("channels").list.eval(pl.element().is_in(list(ANALYST_CHANNELS)))
                .list.any().fill_null(False))
        .select("id", "title")
    )  # fmt: skip
    df = nt.join(art, on="id", how="inner").collect()
    parsed = [parse_rating(s or "") for s in df["title"].to_list()]
    p = pl.DataFrame(parsed, schema={"broker": pl.String, "action": pl.Int8, "pt_dir": pl.Int8,
                                     "pt_old": pl.Float64, "pt_new": pl.Float64})  # fmt: skip
    return pl.concat([df.drop("title"), p], how="horizontal").sort("ny", "id")


def open_session(ny: pl.Series, dates: np.ndarray, early: np.ndarray,
                 cut_prev: time = time(15, 45), cut_open: time = time(9, 20)) -> np.ndarray:  # fmt: skip
    """Index of the session d whose open-auction decision may use an article published at
    ``ny`` (naive New York): published in (``cut_prev`` of d-1, ``cut_open`` of d]. -1 when
    the article falls inside d's session window (``cut_open`` .. ``cut_prev``: not an
    overnight article). On early-close days ``cut_prev`` is 12:45."""
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    sec = ny.dt.second().cast(pl.Int32).to_numpy()
    i = np.searchsorted(dates, day, side="left")  # first session on/after the date
    ic = np.minimum(i, len(dates) - 1)
    same = (i < len(dates)) & (dates[ic] == day)
    cp = np.where(early[ic], 12 * 60 + 45, cut_prev.hour * 60 + cut_prev.minute)
    co = cut_open.hour * 60 + cut_open.minute
    after = same & ((mod > cp) | ((mod == cp) & (sec > 0)))  # after d's cut: next session
    before = (~same) | (mod < co) | ((mod == co) & (sec == 0))  # pre-open (or non-session day)
    out = np.where(after, i + 1, np.where(before, i, -1))
    return np.where(out < len(dates), out, -1)


def day_session(ny: pl.Series, dates: np.ndarray, early: np.ndarray,
                cut: time = time(15, 45)) -> np.ndarray:  # fmt: skip
    """Index of the session d for a decision at ``cut`` of d that may use the article:
    published from ``cut`` of d-1 to before ``cut`` of d, at minute resolution (12:45 on
    early closes). -1 if none."""
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    i = np.searchsorted(dates, day, side="left")
    ic = np.minimum(i, len(dates) - 1)
    same = (i < len(dates)) & (dates[ic] == day)
    cp = np.where(early[ic], 12 * 60 + 45, cut.hour * 60 + cut.minute)
    out = np.where(same & (mod >= cp), i + 1, i)
    return np.where(out < len(dates), out, -1)


def _cum_log_ret(v: A.View) -> np.ndarray:
    """(T, N) cumulative log close-to-close total return (NaN returns count as 0)."""
    r = np.log1p(np.where(np.isfinite(v.ret), v.ret, 0.0))
    return np.cumsum(r, axis=0)


def last_close_index(ny: pl.Series, dates: np.ndarray, early: np.ndarray) -> np.ndarray:
    """Index of the last session whose official close came before ``ny`` (-1 if none)."""
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    i = np.searchsorted(dates, day, side="right") - 1  # last session on/before the date
    ic = np.maximum(i, 0)
    close = np.where(early[ic], 13 * 60, 16 * 60)
    same = (i >= 0) & (dates[ic] == day)
    return np.where(same & (mod < close), i - 1, i)


def pt_events(v: A.View, arts: pl.DataFrame, max_age_days: int = 400,
              skill_k: float = 30.0) -> pl.DataFrame:  # fmt: skip
    """I20: price-target events usable at an opening auction (``open_session``), one per
    (session, security) (the article with the largest |innovation| wins), with

    - ``pt_chg``: log(new / old target); old = the headline's "from" target, else the same
      broker's previous target on the stock (at most ``max_age_days`` old);
    - ``innov``: pt_chg minus the stock's log return from the last close before the broker's
      previous target to d-1's close (requires that previous target);
    - ``skill``: the broker's shrunk mean signed MOO -> MOC outcome (sign of pt_chg x the
      SPY-hedged return) over its calls with sessions before d: sum / (n + ``skill_k``);
    - ``pmz`` (09:25 pre-market gap z) and ``y_id`` (MOO -> MOC minus SPY)."""
    a = arts.filter(pl.col("broker") != "", pl.col("pt_new").is_finite(), pl.col("pt_new") > 0)
    a = a.sort("security_id", "broker", "ny").with_columns(
        pl.col("pt_new").shift(1).over("security_id", "broker").alias("prev_pt"),
        pl.col("ny").shift(1).over("security_id", "broker").alias("prev_ny"),
    )
    age = (pl.col("ny") - pl.col("prev_ny")).dt.total_days()
    a = a.with_columns(
        pl.when(age <= max_age_days).then(pl.col("prev_pt")).alias("prev_pt"),
        pl.when(age <= max_age_days).then(pl.col("prev_ny")).alias("prev_ny"),
    ).with_columns(
        pl.when(pl.col("pt_old").is_finite() & (pl.col("pt_old") > 0)).then(pl.col("pt_old"))
        .otherwise(pl.col("prev_pt")).alias("old")
    ).with_columns((pl.col("pt_new") / pl.col("old")).log().alias("pt_chg"))  # fmt: skip
    a = a.filter(pl.col("pt_chg").is_finite(), pl.col("pt_chg").abs() < np.log(3))
    sess = open_session(a["ny"], v.dates, v.ad.early)
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    col = np.array([pos.get(s, -1) for s in a["security_id"].to_list()], dtype=np.int64)
    a = a.with_columns(pl.Series("d", sess), pl.Series("j", col)).filter(
        (pl.col("d") >= 1) & (pl.col("j") >= 0))  # fmt: skip
    d, j = a["d"].to_numpy(), a["j"].to_numpy()
    L = _cum_log_ret(v)
    pv = a["prev_ny"]
    has_prev = pv.is_not_null().to_numpy()
    lp = last_close_index(pv.fill_null(a["ny"]), v.dates, v.ad.early)
    ret_since = np.where(has_prev & (lp >= 0), L[d - 1, j] - L[np.maximum(lp, 0), j], np.nan)
    pmz = A.premarket_gap(v)[d, j]
    a = a.with_columns(
        pl.Series("ret_since", ret_since).fill_nan(None),
        pl.Series("session", v.dates[d]).cast(pl.Date),
        pl.Series("pmz", pmz).fill_nan(None),
        pl.Series("y_id", v.r_id[d, j] - v.spy_id[d]).fill_nan(None),
        pl.Series("member", v.member[d, j]),
        pl.Series("dv_rank", v.dv_rank[d, j]).fill_nan(None),
    ).with_columns((pl.col("pt_chg") - pl.col("ret_since")).alias("innov"))
    a = a.filter("member")
    # broker skill from strictly earlier sessions
    a = a.with_columns((pl.col("pt_chg").sign() * pl.col("y_id")).alias("outcome"))
    a = a.sort("broker", "d", "ny")
    per = a.group_by("broker", "d").agg(pl.col("outcome").sum().alias("s"),
                                        pl.col("outcome").count().alias("n")).sort("broker", "d")  # fmt: skip
    per = per.with_columns(
        (pl.col("s").cum_sum().over("broker") - pl.col("s")).alias("s_prev"),
        (pl.col("n").cum_sum().over("broker") - pl.col("n")).alias("n_prev"),
    ).with_columns((pl.col("s_prev") / (pl.col("n_prev") + skill_k)).alias("skill"))
    a = a.join(per.select("broker", "d", "skill", "n_prev"), on=["broker", "d"], how="left")
    return a


def trailing_cut(ev: pl.DataFrame, col: str, q: float, months: int = 12) -> pl.Series:
    """Per event, the ``q`` quantile of ``col`` over the events of the previous ``months``
    calendar months (the event's own month excluded: point in time)."""
    m = ev.with_columns(pl.col("session").dt.truncate("1mo").alias("_m"))
    months_u = m["_m"].unique().sort().to_list()
    cuts = {}
    for mo in months_u:
        lo = (pl.lit(mo).cast(pl.Date) - pl.duration(days=31 * months)).alias("lo")
        x = m.filter((pl.col("_m") < mo) & (pl.col("_m") >= m.select(lo)["lo"][0]))[
            col
        ].drop_nulls()
        cuts[mo] = float(x.quantile(q)) if x.len() >= 200 else float("nan")
    return m["_m"].replace_strict(cuts, return_dtype=pl.Float64)


# --------------------------------------------------------------------------- analyst echo (I19)


def jev_scores(lo: date, hi: date, source: str = "benzinga") -> pl.DataFrame:
    """Cached Jev answers (anonymised) on articles published in [lo, hi]: id, security_id, ny,
    p_up, p_down, materiality, category, chars (length of the text Jev saw)."""
    from veyra.news import jev

    j = jev.cached(False, source)
    return (
        j.with_columns(pl.col("published").dt.convert_time_zone(NY).dt.replace_time_zone(None)
                       .alias("ny"))
        .filter(pl.col("ny").dt.date().is_between(lo, hi))
        .select("id", "security_id", "ny", pl.col("direction_p_up").alias("p_up"),
                pl.col("direction_p_down").alias("p_down"), "materiality", "category", "chars")
    )  # fmt: skip


def _grid(v: A.View, df: pl.DataFrame, dcol: str = "d") -> np.ndarray:
    """(T, N) bool: cells (row ``dcol``, security) present in ``df``."""
    out = np.zeros((len(v.dates), len(v.ad.ids)), bool)
    if df.is_empty():
        return out
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    c = np.array([pos.get(s, -1) for s in df["security_id"].to_list()], dtype=np.int64)
    r = df[dcol].to_numpy().astype(np.int64)
    ok = (c >= 0) & (r >= 0)
    out[r[ok], c[ok]] = True
    return out


def echo_panels(v: A.View, arts: pl.DataFrame, jv: pl.DataFrame, z: float = 3.0,
                min_mat: int = 2, p_min: float = 0.5) -> dict[str, np.ndarray]:  # fmt: skip
    """(T, N) panels for the analyst echo (I19), row = session:

    - ``neg_day`` / ``pos_day``: at 15:45 of d, a Jev article published since 15:45 of d-1
      says down (up) with P >= ``p_min`` and materiality >= ``min_mat``, and the return from
      d-1's close to 15:45 of d (minus SPY, over the close-to-close sigma) is <= -z (>= z);
    - ``dn_open`` / ``up_open``: a downgrade (upgrade) headline is usable at d's open
      (published from 15:45 of d-1 to 09:20 of d); ``cut_open`` / ``raise_open``: a price
      target cut (raise) likewise;
    - ``dsf``: the 15:45 return z itself; ``z_cc``: the full close-to-close return z of d
      (known after d's close)."""
    dsf = A.day_so_far(v, "close")
    jd = day_session(jv["ny"], v.dates, v.ad.early)
    jv = jv.with_columns(pl.Series("d", jd))
    mat = pl.col("materiality") >= min_mat
    neg = _grid(v, jv.filter(mat, pl.col("p_down") >= p_min))
    pos = _grid(v, jv.filter(mat, pl.col("p_up") >= p_min))
    with np.errstate(invalid="ignore"):
        neg_day = neg & (dsf <= -z) & v.member
        pos_day = pos & (dsf >= z) & v.member
        z_cc = (v.ret - v.spy_cc[:, None]) / v.sig_cc
    od = open_session(arts["ny"], v.dates, v.ad.early)
    ar = arts.with_columns(pl.Series("d", od))
    return {
        "neg_day": neg_day, "pos_day": pos_day, "dsf": dsf, "z_cc": z_cc,
        "jneg": neg, "jpos": pos,
        "dn_open": _grid(v, ar.filter(pl.col("action") == -1)),
        "up_open": _grid(v, ar.filter(pl.col("action") == 1)),
        "cut_open": _grid(v, ar.filter(pl.col("pt_dir") == -1)),
        "raise_open": _grid(v, ar.filter(pl.col("pt_dir") == 1)),
    }  # fmt: skip


def echo_signals(v: A.View, P: dict[str, np.ndarray], gap_z: float = 1.0,
                 calm_z: float = 2.0) -> dict[str, tuple[str, np.ndarray]]:  # fmt: skip
    """The I19 legs as (leg, (T, N) int8 signal), row = the trade's session:

    - ``e1_down``: short MOC d0 -> MOO d0+1 after a negative trigger day d0 (row d0+1, "on");
      ``e1_up`` the mirror (long);
    - ``e2_down``: a downgrade echo arrived for the open of d0+1 and the 09:25 gap is a
      further -``gap_z`` sigma: buy MOO -> MOC at d0+1; ``e2_up`` mirror (short);
    - ``e3_down``: an unprompted downgrade at d's open (d-1 not a trigger day, |z_cc(d-1)| <
      ``calm_z``, no earnings at d-1's or d's open): short MOO -> MOC at d; ``e3_up`` mirror."""
    earn = np.asarray(v.ad.earn) > 0
    pmz = A.premarket_gap(v)
    nd, pd_ = A._lag(P["neg_day"].astype(np.int8)) > 0, A._lag(P["pos_day"].astype(np.int8)) > 0
    zprev = A._lag(P["z_cc"])
    calm = (np.abs(zprev) < calm_z) & ~earn & ~(A._lag(earn.astype(np.int8)) > 0)
    with np.errstate(invalid="ignore"):
        e2d = nd & P["dn_open"] & (pmz <= -gap_z)
        e2u = pd_ & P["up_open"] & (pmz >= gap_z)
    i8 = lambda m, s: (m.astype(np.int8) * s).astype(np.int8)  # noqa: E731
    return {
        "e1_down": ("on", i8(nd, -1)), "e1_up": ("on", i8(pd_, 1)),
        "e2_down": ("id", i8(e2d, 1)), "e2_up": ("id", i8(e2u, -1)),
        "e3_down": ("id", i8(P["dn_open"] & calm & ~nd & v.member, -1)),
        "e3_up": ("id", i8(P["up_open"] & calm & ~pd_ & v.member, 1)),
    }  # fmt: skip


def pt_sets(ev: pl.DataFrame) -> dict[str, tuple[pl.DataFrame, dict]]:
    """I20 event sets (one trade per session x security, MOO -> MOC at the article's open
    session): the innovation deciles (cut-offs from the previous 12 months' events), with the
    pre-registered filters (broker skill above the trailing median, 09:25 gap agreeing)."""
    e = ev.filter(pl.col("session").dt.year().is_between(min(YEARS), max(YEARS)))
    tails = e.filter((pl.col("innov") > pl.col("q90")) | (pl.col("innov") < pl.col("q10")))
    tails = tails.with_columns(pl.col("innov").sign().cast(pl.Int8).alias("side"))
    tails = tails.sort(pl.col("innov").abs(), descending=True).unique(
        ["session", "security_id"], keep="first")  # fmt: skip
    sk = (pl.col("skill") > pl.col("skill_med")).fill_null(False)
    ga = (pl.col("pmz").sign() == pl.col("innov").sign()).fill_null(False)
    return {
        "i20_decile": (tails, {"cut": "10/90 trailing 12m"}),
        "i20_decile_skill": (tails.filter(sk), {"skill": "above trailing median"}),
        "i20_decile_gap": (tails.filter(ga), {"gap": "agrees"}),
        "i20_decile_skill_gap": (tails.filter(sk & ga), {"skill": "above median", "gap": "agrees"}),
    }


def build_pt(v: A.View, arts: pl.DataFrame) -> pl.DataFrame:
    """``pt_events`` with the trailing innovation deciles and skill median; cached."""
    ev = pt_events(v, arts)
    ev = ev.with_columns(trailing_cut(ev, "innov", 0.9).alias("q90"),
                         trailing_cut(ev, "innov", 0.1).alias("q10"),
                         trailing_cut(ev, "skill", 0.5).alias("skill_med"))  # fmt: skip
    ROOT.mkdir(parents=True, exist_ok=True)
    ev.write_parquet(ROOT / "pt_events.parquet")
    return ev


# --------------------------------------------------------------------------- typed read-through (I18)

DRIVER_SOURCE = "r2_driver"  # Jev cache: data/research/news_jev/v1/r2_driver/anon
DRIVER_Q: dict = {
    "driver": {
        "type": "choice",
        "instructions": "What mainly drives the news in `news` for Company A's results or "
                        "outlook?",
        "criteria": {
            "industry_demand": "Demand or pricing across Company A's whole industry or end "
                               "market (would affect competitors the same way)",
            "costs": "Input costs, commodity prices, wages, rates or other costs shared with "
                     "the industry",
            "execution": "Company A's own execution, management or operations",
            "share_shift": "Company A winning or losing market share or customers from "
                           "competitors",
            "one_off": "One-off items: accounting, legal, tax, M&A, write-downs",
            "unclear": "Not clear from the text",
        },
    }
}  # fmt: skip
DRIVER_SIGN = {"industry_demand": 1, "costs": 1, "share_shift": -1}


LABEL_CATS = ("earnings", "guidance", "analyst", "price_commentary", "product", "other")


def driver_sources(v: A.View, jv: pl.DataFrame, z: float = 4.0, min_chars: int = 300
                   ) -> pl.DataFrame:  # fmt: skip
    """I18 source events: member names whose 09:25 pre-market gap is beyond ``z`` sigmas with
    an earnings release at d's open or a Jev earnings / guidance article usable at d's open
    (published from 15:45 of d-1 to 09:20 of d). ``id`` is the article to label: the longest
    Jev-scored text (at least ``min_chars``) among the window's articles in ``LABEL_CATS``
    (null when none: such sources stay unlabelled). Columns: session, d, j, security_id, id,
    pmz, earn, chars."""
    od = open_session(jv["ny"], v.dates, v.ad.early)
    pos = {s: i for i, s in enumerate(v.ad.ids)}
    a = jv.with_columns(
        pl.Series("d", od), pl.Series("j", [pos.get(s, -1) for s in jv["security_id"].to_list()])
    )
    a = a.filter(pl.col("d") >= 0, pl.col("j") >= 0)  # fmt: skip
    pmz = A.premarket_gap(v)
    earn = np.asarray(v.ad.earn) > 0
    eg = a.filter(pl.col("category").is_in(["earnings", "guidance"])).select("d", "j").unique()
    has = np.zeros(v.member.shape, bool)
    has[eg["d"].to_numpy(), eg["j"].to_numpy()] = True
    with np.errstate(invalid="ignore"):
        cell = v.member & (np.abs(pmz) > z) & (earn | has)
    d, j = np.nonzero(cell)
    src = pl.DataFrame({"d": d.astype(np.int64), "j": j.astype(np.int64)}).with_columns(
        pl.Series("pmz", pmz[d, j]), pl.Series("earn", earn[d, j]),
        pl.Series("session", v.dates[d]).cast(pl.Date),
        pl.Series("security_id", [v.ad.ids[x] for x in j], dtype=pl.String))  # fmt: skip
    best = (a.filter(pl.col("category").is_in(list(LABEL_CATS)), pl.col("chars") >= min_chars)
            .sort("d", "j", "chars", descending=[False, False, True]).unique(["d", "j"], keep="first")
            .select("d", "j", "id", "chars", "category"))  # fmt: skip
    return src.join(best, on=["d", "j"], how="left").sort("d", "j")


def label_drivers(src: pl.DataFrame, budget: float = 1.0, workers: int = 4,
                  chunk: int = 400) -> pl.DataFrame:  # fmt: skip
    """Jev's driver label (``DRIVER_Q``) for each source article, from its **anonymised**
    text (``jev._texts``: headline, teaser and body with Company A / B masks). Cached under
    ``jev.cache_dir(False, DRIVER_SOURCE)``; stops once ``budget`` dollars are spent."""
    import threading
    from concurrent.futures import ThreadPoolExecutor, as_completed

    from veyra.news import jev

    d = jev.cache_dir(False, DRIVER_SOURCE)
    d.mkdir(parents=True, exist_ok=True)
    done = jev.cached(False, DRIVER_SOURCE)
    u = src.filter(pl.col("id").is_not_null()).select("id", "security_id").unique()
    if done.height:
        u = u.join(done.select("id", "security_id"), on=["id", "security_id"], how="anti")
    spent, lock, stop = 0.0, threading.Lock(), threading.Event()
    for c0 in range(0, u.height, chunk):
        if stop.is_set():
            break
        part = jev.units(u.slice(c0, chunk)["id"].to_list())
        part = part.join(u.slice(c0, chunk), on=["id", "security_id"], how="inner")
        texts = jev._texts(part, named=False)
        rows: list[dict] = []

        def one(i: int, text: str, part: pl.DataFrame = part) -> dict | None:
            nonlocal spent
            if stop.is_set():
                return None
            r = part.row(i, named=True)
            try:
                f = jev._flatten(jev.decide(text, DRIVER_Q))
            except RuntimeError as e:
                log.warning("driver %s: %s", r["id"], str(e)[:80])
                return None
            with lock:
                spent += f.get("cost") or 0.0
                if spent >= budget:
                    stop.set()
            return {"id": r["id"], "security_id": r["security_id"], "published": r["published"],
                    "chars": len(text), **f}  # fmt: skip

        with ThreadPoolExecutor(workers) as ex:
            for fu in as_completed([ex.submit(one, i, t) for i, t in enumerate(texts)]):
                x = fu.result()
                if x is not None:
                    rows.append(x)
        if rows:
            stamp = datetime.now().strftime("%Y%m%dT%H%M%S%f")
            pl.DataFrame(rows).write_parquet(d / f"part-{stamp}.parquet")
        log.info("drivers: %d/%d units, $%.4f spent", min(c0 + chunk, u.height), u.height, spent)
    return jev.cached(False, DRIVER_SOURCE)


def peer_lists(v: A.View, graphs=("txt10", "comp"), k_txt: int = 5) -> dict[str, list]:
    """Per graph, a list over the auction dataset's sessions of {source col: [peer cols]}
    segments: (row0, row1, dict). Graphs are the lead-lag family's cached panel graphs
    (``leadlag.get_graph`` pickles: 10-K business-text peers, top ``k_txt`` by weight;
    10-K named competitors, all)."""
    import pickle

    from veyra.research import panel as P
    from veyra.research.intraday.alphas import leadlag as LL

    pdates = np.load(config.DATA_DIR / "research" / f"panel_v{P.CACHE_VERSION}_"
                     f"{P.DEV_END.isoformat()}.npz")["dates"]  # fmt: skip
    inv = {int(pc): i for i, pc in enumerate(v.ad.pcol)}
    out: dict[str, list] = {}
    for g in graphs:
        G = pickle.loads((LL.CACHE / f"graph_{g}.pkl").read_bytes())
        segs = []
        for s in G.segments:
            r0 = int(np.searchsorted(v.dates, pdates[min(s.row0, len(pdates) - 1)]))
            r1 = int(np.searchsorted(v.dates, pdates[min(s.row1, len(pdates) - 1)]))
            if s.row1 >= len(pdates):  # open-ended last segment: through the last session
                r1 = len(v.dates)  # (mapping it to 2021-12-31 would drop that session)
            if r1 <= r0 or s.src.size == 0:
                continue
            m: dict[int, list[tuple[float, int]]] = {}
            for a, b, w in zip(s.src.tolist(), s.dst.tolist(), s.w.tolist(), strict=True):
                ia, ib = inv.get(a), inv.get(b)
                if ia is not None and ib is not None and ia != ib:
                    m.setdefault(ia, []).append((w, ib))
            k = k_txt if g.startswith("txt") else None
            segs.append((r0, r1, {a: [b for _, b in sorted(x, reverse=True)[:k]]
                                  for a, x in m.items()}))  # fmt: skip
        out[g] = segs
    return out


def readthrough_trades(v: A.View, src: pl.DataFrame, peers: dict[str, list],
                       beta: float = 0.25, max_follow: float = 0.5) -> pl.DataFrame:  # fmt: skip
    """Peer trades for labelled sources (``driver`` column). For each source (session d, col
    j, pre-market gap g_s) and each peer i (member, no earnings release at d's open, not a
    source itself), with sign s = ``DRIVER_SIGN`` (+1 industry demand / costs, -1 share shift,
    0 otherwise; ``s_untyped`` = +1 for every driver): the implied peer move is
    s x ``beta`` x g_s (returns, cross-sectionally demeaned); trade when the peer's own
    09:25 gap has made less than ``max_follow`` of it: side = sign(s x g_s), MOO -> MOC at
    d. One row per (session, peer): the largest |g_s| wins."""
    g = np.asarray(v.ad.pm_gap, dtype=np.float64)
    gz = A.xs_demean(g, v.member & np.isfinite(g))
    earn = np.asarray(v.ad.earn) > 0
    src_cells = set(zip(src["d"].to_list(), src["j"].to_list(), strict=True))
    rows = []
    for r in src.iter_rows(named=True):
        d, j = r["d"], r["j"]
        gs = gz[d, j]
        if not np.isfinite(gs):
            continue
        ps: dict[int, str] = {}
        for gname, segs in peers.items():
            for r0, r1, m in segs:
                if r0 <= d < r1:
                    for i in m.get(j, []):
                        ps.setdefault(i, gname)
        for i, gname in ps.items():
            if not v.member[d, i] or earn[d, i] or (d, i) in src_cells:
                continue
            gp = gz[d, i]
            if not np.isfinite(gp):
                gp = 0.0  # no pre-market trade: the peer has not moved
            st = DRIVER_SIGN.get(r["driver"], 0)
            for typ, s in (("typed", st), ("untyped", 1)):
                if s == 0:
                    continue
                imp = s * beta * gs
                if np.sign(imp) * gp < max_follow * abs(imp):
                    rows.append({"session": r["session"], "d": d, "j_src": j, "j": i,
                                 "security_id": v.ad.ids[i], "graph": gname, "driver": r["driver"],
                                 "kind": typ, "side": int(np.sign(imp)), "g_src": gs, "g_peer": gp})  # fmt: skip
    df = pl.DataFrame(rows)
    if df.is_empty():
        return df
    return (df.with_columns(pl.col("g_src").abs().alias("_a"))
            .sort("_a", descending=True).unique(["session", "security_id", "kind"], keep="first")
            .drop("_a").with_columns(pl.col("side").cast(pl.Int8)))  # fmt: skip
