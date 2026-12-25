"""Round-2 alphas from the news catalogue (docs/alpha_research/ideas/news.md).

Benzinga news is licensed for individual use: nothing here keeps, prints or quotes headline or
article text. Article ids, timestamps, ticker links and channel labels are used (counts); NW41
reads title and teaser in memory only to set a keyword flag (W_DEAL) and drops the text at once.
NW73 reads title and teaser (and the body, for its body variant) in memory only to compute token-
overlap numbers, keeping nothing of the text.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import companies, company_at, company_spread_df

FAMILY = "NW"


# =========================================================================== NW1
# NW1 ``nonews_reversal``: a move on a day with no article is mostly liquidity or noise
# trading and reverts; news days carry information and revert less. Report:
# docs/alpha_research/reports/news/NW1.md.
#
# Data: Benzinga article x ticker links (``clean/benzinga/news_tickers.parquet``) joined to the
# article's channels (``news.parquet``: ``id``, ``channels``, ``id_lag_days`` only). An article
# about one share class counts for every line of the same CIK. Articles with ``id_lag_days``
# > 7 are dropped. LIST (N1): 6+ tickers or a WRAP channel.
# Two alignments (catalogue N2), both on the New York publication time:
# - K-window of row t: published from the 15:30 cut-off of t-1 up to the cut-off of t (12:30 on
#   early closes); never earlier than Benzinga's own ``known`` session. Known at 15:30 of t.
# - R-window of session k: published in (close of k-1, close of k] (16:00, 13:00 on early
#   closes), matching the close-to-close return of k. These are "event rows": an R-window
#   array at row k contains articles published after the 15:30 cut-off of k, so it is used
#   from row k+1 only (every score below delays it).
# Returns (N5): ar = ret (``ret_suspect`` bars dropped) minus the equal-weighted mean of the
# members of the same 2-digit SIC (8+ names, else all members); sigma = std of ar over the 63
# sessions before; z = ar / sigma clipped at +-6 (event rows). The 15:30 move of t uses
# ``r_1530`` the same way, with sigma through t-1.

D1 = "NW1"
H1 = "days"
_WRAP = ("markets", "movers", "pre-market outlook", "after-hours center")
_CORP = (
    "earnings", "guidance", "m&a", "m\\u0026a", "asset sales", "offerings", "financing",
    "buybacks", "dividends", "stock split", "management", "contracts", "fda", "legal",
)  # fmt: skip
_ANA = (
    "analyst ratings", "price target", "upgrades", "downgrades", "initiation", "reiteration",
    "analyst color",
)  # fmt: skip


def _nw_links(c: Ctx):
    """Article x panel column links, one row per (article, column), with the share-class
    spread applied: polars frame ``kr`` (K-window row), ``rr`` (R-window row), ``col``, ``n``
    (tickers on the article), ``lst`` (LIST), ``corp`` (a CORP channel), ``ana`` (an analyst
    channel), ``ern`` (the earnings channel). Only articles published before the day after
    the panel's last session."""
    import datetime as dt

    import polars as pl

    from veyra import config
    from veyra.qa.nyse_calendar import early_closes

    key = "nw_links"
    if key in c._cache:
        return c._cache[key]
    p = c.p
    dts = p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    root = config.DATA_DIR / "clean" / "benzinga"
    hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
    lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
    nt = (
        pl.scan_parquet(root / "news_tickers.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("published") < hi)
                & (pl.col("published") >= lo))
        .select("id", "security_id", "published", "known", "n_tickers")
        .unique(["id", "security_id"])
        .collect()
    )  # fmt: skip
    ch = (
        pl.scan_parquet(root / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select(
            "id", "id_lag_days",
            pl.col("channels").list.eval(pl.element().is_in(list(_WRAP))).list.any().alias("wrap"),
            pl.col("channels").list.eval(pl.element().is_in(list(_CORP))).list.any().alias("corp"),
            pl.col("channels").list.eval(pl.element().is_in(list(_ANA))).list.any().alias("ana"),
            pl.col("channels").list.contains("earnings").alias("ern"),
        )
        .collect()
    )  # fmt: skip
    nt = nt.join(ch, on="id", how="inner").filter(pl.col("id_lag_days").fill_null(0) <= 7)
    # New York wall time of publication
    ny = nt["published"].dt.convert_time_zone("America/New_York")
    pdate = ny.dt.date().to_numpy().astype("datetime64[D]")
    mins = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    early = early_closes(d0.year - 1, d1.year + 1)
    is_early = np.isin(pdate, np.array(sorted(early), dtype="datetime64[D]"))
    cut = np.where(is_early, 12 * 60 + 30, 15 * 60 + 30)
    close = np.where(is_early, 13 * 60, 16 * 60)
    one = np.timedelta64(1, "D")
    # K-window: published at or after the cut-off -> the next session
    kkey = np.where(mins >= cut, pdate + one, pdate)
    kr = np.searchsorted(dts, kkey, side="left")
    kr_bz = np.searchsorted(dts, nt["known"].to_numpy().astype("datetime64[D]"), side="left")
    kr = np.maximum(kr, kr_bz)
    # R-window: published after the close -> the next session
    rkey = np.where(mins > close, pdate + one, pdate)
    rr = np.searchsorted(dts, rkey, side="left")
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in nt["security_id"].to_list()], dtype=np.int64)
    n = nt["n_tickers"].cast(pl.Int64).to_numpy()
    df = pl.DataFrame({
        "id": nt["id"], "kr": kr.astype(np.int64), "rr": rr.astype(np.int64), "col": col,
        "n": n, "lst": (n >= 6) | nt["wrap"].to_numpy(), "corp": nt["corp"].to_numpy(),
        "ana": nt["ana"].to_numpy(), "ern": nt["ern"].to_numpy(),
    }).filter(pl.col("col") >= 0)  # fmt: skip
    # share classes: an article on one line counts for every line of the same company on
    # its publication row (``Panel.company``)
    df = company_spread_df(p, df, "rr").unique(["id", "col"])
    c._cache[key] = df
    return df


def _count(c: Ctx, key: str, window: str, expr) -> np.ndarray:
    """(T, N) number of articles matching ``expr`` placed at their ``window`` row ("kr" or
    "rr"), as a ``ctx.get`` array under ``key`` (so a leak test can seed it)."""

    def f():
        L = _nw_links(c).filter(expr)
        r, k = L[window].to_numpy(), L["col"].to_numpy()
        ok = (r >= 0) & (r < c.p.T)
        out = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(out, (r[ok], k[ok]), np.float32(1.0))
        return out

    return c.get(key, f)


def _kx(c: Ctx) -> np.ndarray:
    """Non-LIST articles known by 15:30 of row t (K-window)."""
    import polars as pl

    return _count(c, "r2nw_kx", "kr", ~pl.col("lst"))


def _kl(c: Ctx) -> np.ndarray:
    """LIST articles known by 15:30 of row t (K-window)."""
    import polars as pl

    return _count(c, "r2nw_kl", "kr", pl.col("lst"))


def _rx(c: Ctx) -> np.ndarray:
    """Non-LIST articles in the R-window of session k, at row k (event rows: delay to use)."""
    import polars as pl

    return _count(c, "r2nw_rx", "rr", ~pl.col("lst"))


def _rl(c: Ctx) -> np.ndarray:
    """LIST articles in the R-window of k, at row k (event rows)."""
    import polars as pl

    return _count(c, "r2nw_rl", "rr", pl.col("lst"))


def _rc(c: Ctx) -> np.ndarray:
    """Non-LIST CORP articles in the R-window of k, at row k (event rows)."""
    import polars as pl

    return _count(c, "r2nw_rc", "rr", ~pl.col("lst") & pl.col("corp"))


def _r_ana_only(c: Ctx) -> np.ndarray:
    """Non-LIST articles that are not analyst items, R-window of k at row k (event rows); a
    news day with this at 0 is ANAONLY."""
    import polars as pl

    return _count(c, "r2nw_rxa", "rr", ~pl.col("lst") & ~pl.col("ana"))


def _rern(c: Ctx) -> np.ndarray:
    """NARROW (1-2 tickers) earnings-channel articles in the R-window of k, at row k."""
    import polars as pl

    return _count(c, "r2nw_rern", "rr", (pl.col("n") <= 2) & pl.col("ern"))


# ---- returns


def _grp_demean(c: Ctx, r: np.ndarray, mask: np.ndarray, min_n: int = 8) -> np.ndarray:
    """r minus the equal-weighted mean of the ``mask`` names of its 2-digit SIC that session
    (groups of ``min_n``+; otherwise the mean of all ``mask`` names). float32 out."""
    sic = c.sic
    out = np.full(r.shape, np.nan, dtype=np.float32)
    for t in range(r.shape[0]):
        ok = mask[t] & np.isfinite(r[t])
        if ok.sum() < 2:
            continue
        rt = r[t].astype(np.float64)
        g = np.clip(sic[t].astype(np.int64), 0, None)
        okg = ok & (sic[t] >= 0)
        s = np.bincount(g[okg], weights=rt[okg], minlength=100)
        n = np.bincount(g[okg], minlength=100)
        allm = rt[ok].mean()
        with np.errstate(invalid="ignore", divide="ignore"):
            gm = np.where(n >= min_n, s / n, allm)
        mu = np.where(sic[t] >= 0, gm[g], allm)
        out[t] = (rt - mu).astype(np.float32)
    return out


def _ar(c: Ctx) -> np.ndarray:
    """Industry-adjusted return of session k at row k (event rows)."""

    def f():
        p = c.p
        r = np.where(p.suspect, np.nan, p.ret)
        return _grp_demean(c, r, p.member)

    return c.get("r2nw_ar", f)


def _sig(c: Ctx) -> np.ndarray:
    """sigma63 of row t: std of ``ar`` over t-63 .. t-1 (known at the open of t)."""
    return c.get("r2nw_sig", lambda: ops.delay(ops.ts_std(_ar(c), 63, 40), 1))


def _z(c: Ctx) -> np.ndarray:
    """z[k] = ar[k] / sigma63[k], clipped at +-6, at row k (event rows: delay to use)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(_ar(c) / _sig(c), -6, 6).astype(np.float32)

    return c.get("r2nw_z", f)


def _z1530(c: Ctx) -> np.ndarray:
    """Industry-adjusted close(t-1) -> 15:30 move of t over sigma63 (through t-1), clipped at
    +-6; usable at row t."""

    def f():
        p = c.p
        r = c.r_1530
        a = _grp_demean(c, r, p.member)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / _sig(c), -6, 6).astype(np.float32)

    return c.get("r2nw_z1530", f)


def _av(c: Ctx) -> np.ndarray:
    """dv[k] / mean dv over k-63 .. k-1, at row k (event rows)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return (c.p.dv / ops.delay(c.dv_mean(63), 1)).astype(np.float32)

    return c.get("r2nw_av", f)


def _small(c: Ctx) -> np.ndarray:
    """Small half at row t: universe rank by market cap at the close of t-1 above 1,000."""

    def f():
        mc = ops.delay(c.fund("mcap"), 1)
        u = c.univ
        out = np.zeros(mc.shape, dtype=bool)
        for t in range(mc.shape[0]):
            ok = u[t] & np.isfinite(mc[t])
            if ok.sum() < 10:
                continue
            idx = np.flatnonzero(ok)
            order = idx[np.argsort(-mc[t, idx], kind="stable")]
            out[t, order[min(1000, len(idx) // 2) :]] = True  # half of a small test panel
        return out

    return c.get("r2nw_small", f)


# ---- masks (row t; every R-window quantity delayed one session)


def _nonews_r(c: Ctx) -> np.ndarray:
    """NONEWS of session k at row k (event rows): no non-LIST and no LIST article."""
    return (_rx(c) == 0) & (_rl(c) == 0)


def _quiet_k(c: Ctx, lists: bool = False) -> np.ndarray:
    """No non-LIST article known by 15:30 of t (``lists``: no LIST article either)."""
    q = _kx(c) == 0
    return q & (_kl(c) == 0) if lists else q


def _d1(x: np.ndarray, fill=False) -> np.ndarray:
    """Event-row array delayed one session (bool arrays keep ``fill`` in row 0)."""
    if x.dtype == bool:
        out = np.full(x.shape, fill, dtype=bool)
        out[1:] = x[:-1]
        return out
    return ops.delay(x, 1)


def _nw1(c: Ctx, *, mask: str = "nonews", zmin: float = 0.0, small: bool = False,
         av_min: float | None = None, quiet: int = 0) -> np.ndarray:  # fmt: skip
    """-z[t-1] on names whose session t-1 passes ``mask`` and with no non-LIST article known
    on t; NaN elsewhere (gated). ``mask``: "nonews" (NONEWS, catalogue), "news" (NEWS: the
    contrast), "all" (every name, the plain-reversal control), "nohard" (no non-LIST CORP
    article: soft and analyst items allowed), "anaonly" (NONEWS or every non-LIST article an
    analyst item). ``zmin``: |z| floor. ``small``: small half only. ``av_min``: dollar volume
    of t-1 over its 63-session mean at least this. ``quiet``: also no non-LIST article in the
    R-windows of t-1-quiet .. t-2."""
    z = _d1(_z(c))
    if mask == "nonews":
        m = _d1(_nonews_r(c))
    elif mask == "news":
        m = _d1(_rx(c) >= 1)
    elif mask == "nohard":
        m = _d1(_rc(c) == 0)
    elif mask == "anaonly":
        m = _d1(_nonews_r(c) | ((_rx(c) >= 1) & (_r_ana_only(c) == 0)))
    else:
        m = np.ones(z.shape, dtype=bool)
    if mask != "all":
        m &= _quiet_k(c)
    if zmin > 0:
        m &= np.abs(z) >= zmin
    if small:
        m &= _small(c)
    if av_min is not None:
        m &= _d1(_av(c)) >= av_min
    if quiet:
        rx = _rx(c)
        busy = ops.ts_sum((rx >= 1).astype(np.float32), quiet, 1)
        m &= ops.delay(busy, 2) == 0
    return ops.gate(-z, m & np.isfinite(z))


def _reg1(suffix: str, desc: str, *, transform: str = "z", gated: bool = True, **kw):
    name = "r2_nw1_nonews_reversal" + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _nw1(c, **kw)

    alpha(name, FAMILY, D1, desc, horizon=H1, transform=transform, gated=gated)(f)


_reg1("", "Minus the industry-adjusted standardised move of t-1 (z, clipped +-6) where t-1 had "
      "no article (NONEWS: no non-LIST and no LIST article in its close-to-close window) and "
      "no non-LIST article is known by 15:30 of t; 0 elsewhere (catalogue variant a)")  # fmt: skip
_reg1("z1", "Main, only |z| >= 1 (catalogue variant b)", zmin=1.0)
_reg1("small", "Main, small half only (market-cap rank > 1,000 at the close of t-1)",
      small=True)  # fmt: skip
_reg1("small_z1", "Main, small half and |z| >= 1 (the catalogue's expected best)", small=True,
      zmin=1.0)  # fmt: skip
_reg1("av", "Main, only where dollar volume of t-1 is at least 1.5x its 63-session mean "
      "(volume without news)", av_min=1.5)  # fmt: skip
_reg1("quiet5", "Main, and no non-LIST article in the 5 sessions before t-1 either "
      "(a longer silence, NWC3)", quiet=5)  # fmt: skip
_reg1("nohard", "As main with 'news' meaning a non-LIST CORP (hard corporate event) article: "
      "moves on soft, analyst or list-only days count as no-news", mask="nohard")  # fmt: skip
_reg1("ctrl_all", "Control: minus z of t-1 for every name (plain 1-day industry-adjusted "
      "reversal, same z)", mask="all")  # fmt: skip
_reg1("ctrl_news", "Contrast: minus z of t-1 only where t-1 was a NEWS day (a non-LIST "
      "article); the thesis says this reverts less", mask="news")  # fmt: skip


@alpha("r2_nw1_nonews_reversal__spread", FAMILY, D1,
       "Full spread (catalogue variant d): -z[t-1] x (1 - 2 NEWS[t-1]) for every name: "
       "reversal on no-news days, continuation on news days", horizon=H1, transform="z")  # fmt: skip
def nw1_spread(p, c):
    z = _d1(_z(c))
    news = _d1(_rx(c) >= 1)
    return np.where(news, z, -z).astype(np.float32)


@alpha("r2_nw1_nonews_reversal__d3", FAMILY, D1,
       "Three-day (catalogue variant c): minus the sum of z over t-3 .. t-1 where all three "
       "sessions were NONEWS and no non-LIST article is known by 15:30 of t", horizon=H1,
       transform="z", gated=True)  # fmt: skip
def nw1_d3(p, c):
    z = _z(c)
    nn = _nonews_r(c).astype(np.float32)
    s = ops.delay(ops.ts_sum(z, 3, 3), 1)
    m = (ops.delay(ops.ts_sum(nn, 3, 3), 1) == 3) & _quiet_k(c) & np.isfinite(s)
    return ops.gate(-s, m)


@alpha("r2_nw1_nonews_reversal__half", FAMILY, D1,
       "Main standardised within size half (catalogue variant e): z-scored separately among "
       "the live names of each half", horizon=H1, transform="z", gated=True)  # fmt: skip
def nw1_half(p, c):
    x = _nw1(c)
    sm = _small(c)
    out = np.full(x.shape, np.nan, dtype=np.float32)
    for part in (sm, ~sm):
        m = part & np.isfinite(x)
        out = np.where(m, ops.cs_zscore(x, m & c.univ, clip=None), out)
    return out


def _nw1_1530(c: Ctx, two_day: bool = False, lists: bool = True) -> np.ndarray:
    """Minus the 15:30 move of t (close t-1 -> 15:30 t, industry-adjusted, over sigma63)
    where no article (``lists``: of any kind; else non-LIST) is known by 15:30 of t.
    ``two_day``: minus (z1530[t] + z[t-1]), with t-1 also NONEWS."""
    x = _z1530(c)
    m = _quiet_k(c, lists=lists)
    if two_day:
        x = x + _d1(_z(c))
        m &= _d1(_nonews_r(c))
    return ops.gate(-x, m & np.isfinite(x))


@alpha("r2_nw1_nonews_reversal__1530", FAMILY, D1,
       "[1530] minus today's industry-adjusted close(t-1)->15:30 move over sigma63, where no "
       "article at all is known by 15:30 of t (published since 15:30 of t-1)", horizon=H1,
       transform="z", gated=True)  # fmt: skip
def nw1_1530(p, c):
    return _nw1_1530(c)


@alpha("r2_nw1_nonews_reversal__1530_d2", FAMILY, D1,
       "[1530] minus (z1530[t] + z[t-1]) where t-1 was NONEWS and no article is known by "
       "15:30 of t", horizon=H1, transform="z", gated=True)  # fmt: skip
def nw1_1530_d2(p, c):
    return _nw1_1530(c, two_day=True)


# ---- NW1 round 2: multi-day quiet moves, volume without news, controls


def _dsum(c: Ctx, w: int, mode: str = "allquiet", with1530: bool = False) -> np.ndarray:
    """Minus a w-session sum of z over t-w .. t-1 (``with1530``: plus today's z1530).
    ``mode`` "allquiet": all w sessions NONEWS, no non-LIST article known on t (``with1530``:
    no article at all); "part": only the NONEWS sessions' z (news days add 0), no non-LIST
    article known on t; "all": every name and session (the plain w-day reversal control)."""
    z = _z(c)
    if mode == "part":
        z = np.where(_nonews_r(c), z, np.float32(0.0)).astype(np.float32)
    s = ops.delay(ops.ts_sum(z, w, w), 1)
    if with1530:
        s = s + _z1530(c)
    if mode == "all":
        return (-s).astype(np.float32)
    m = _quiet_k(c, lists=with1530) & np.isfinite(s)
    if mode == "allquiet":
        nn = _nonews_r(c).astype(np.float32)
        m &= ops.delay(ops.ts_sum(nn, w, w), 1) == w
    return ops.gate(-s, m)


def _regd(suffix: str, desc: str, w: int, mode: str = "allquiet", with1530: bool = False):
    name = f"r2_nw1_nonews_reversal__{suffix}"

    def f(p, c):
        return _dsum(c, w, mode, with1530)

    alpha(name, FAMILY, D1, desc, horizon=H1, transform="z", gated=mode != "all")(f)


_regd("ctrl_d3", "Control: minus the sum of z over t-3 .. t-1 for every name (3-day "
      "industry-adjusted reversal)", 3, "all")  # fmt: skip
_regd("d5", "Minus the sum of z over t-5 .. t-1 where all five sessions were NONEWS and no "
      "non-LIST article is known by 15:30 of t", 5)  # fmt: skip
_regd("ctrl_d5", "Control: minus the sum of z over t-5 .. t-1 for every name", 5, "all")
_regd("d5part", "Minus the sum over t-5 .. t-1 of z on NONEWS sessions only (news-day moves "
      "left out of the sum); no non-LIST article known by 15:30 of t", 5, "part")  # fmt: skip
_regd("d2", "Minus z[t-2] + z[t-1], both sessions NONEWS, no non-LIST article known on t", 2)
_regd("1530_d4", "[1530] minus (z1530[t] + sum of z over t-3 .. t-1), t-3 .. t-1 NONEWS and "
      "no article known by 15:30 of t", 3, with1530=True)  # fmt: skip


@alpha("r2_nw1_nonews_reversal__av2", FAMILY, D1,
       "Main, only where dollar volume of t-1 is at least 2x its 63-session mean",
       horizon=H1, transform="z", gated=True)  # fmt: skip
def nw1_av2(p, c):
    return _nw1(c, av_min=2.0)


@alpha("r2_nw1_nonews_reversal__ctrl_av", FAMILY, D1,
       "Control for __av: minus z of t-1 where dollar volume of t-1 is at least 1.5x its "
       "63-session mean, news or not", horizon=H1, transform="z", gated=True)  # fmt: skip
def nw1_ctrl_av(p, c):
    z = _d1(_z(c))
    m = (_d1(_av(c)) >= 1.5) & np.isfinite(z)
    return ops.gate(-z, m)


@alpha("r2_nw1_nonews_reversal__avw", FAMILY, D1,
       "Main weighted by volume without news: -z[t-1] x ln(dollar volume of t-1 over its "
       "63-session mean), floored at 0, on NONEWS names", horizon=H1, transform="z",
       gated=True)  # fmt: skip
def nw1_avw(p, c):
    x = _nw1(c)
    with np.errstate(invalid="ignore", divide="ignore"):
        w = np.maximum(np.log(_d1(_av(c))), 0)
    return (x * w).astype(np.float32)


@alpha("r2_nw1_nonews_reversal__rank", FAMILY, D1,
       "Main with the rank transform (the z transform puts most weight on the largest moves)",
       horizon=H1, transform="rank", gated=True)  # fmt: skip
def nw1_rank(p, c):
    return _nw1(c)


# ---- NW1 round 3: around the 15:30 + quiet-days score


_regd("ctrl_1530_d4", "Control for __1530_d4: minus (z1530[t] + sum of z over t-3 .. t-1) for "
      "every name, news or not", 3, "all", with1530=True)  # fmt: skip
_regd("1530_d6", "[1530] minus (z1530[t] + sum of z over t-5 .. t-1), t-5 .. t-1 NONEWS and "
      "no article known by 15:30 of t", 5, with1530=True)  # fmt: skip


@alpha("r2_nw1_nonews_reversal__1530_d4_nl", FAMILY, D1,
       "As __1530_d4, but LIST articles allowed on every day (only non-LIST articles count as "
       "news)", horizon=H1, transform="z", gated=True)  # fmt: skip
def nw1_1530_d4_nl(p, c):
    z = _z(c)
    s = ops.delay(ops.ts_sum(z, 3, 3), 1) + _z1530(c)
    q = (_rx(c) == 0).astype(np.float32)
    m = (ops.delay(ops.ts_sum(q, 3, 3), 1) == 3) & _quiet_k(c) & np.isfinite(s)
    return ops.gate(-s, m)


@alpha("r2_nw1_nonews_reversal__1530_d4_vol", FAMILY, D1,
       "__1530_d4 sized by inverse volatility (scale='vol')", horizon=H1, transform="z",
       scale="vol", gated=True)  # fmt: skip
def nw1_1530_d4_vol(p, c):
    return _dsum(c, 3, "allquiet", True)


@alpha("r2_nw1_nonews_reversal__d3_av", FAMILY, D1,
       "__d3 only where the mean dollar volume of t-3 .. t-1 over its 63-session mean is at "
       "least 1.25 (volume without news over the quiet days)", horizon=H1, transform="z",
       gated=True)  # fmt: skip
def nw1_d3_av(p, c):
    x = _dsum(c, 3, "allquiet")
    a = ops.delay(ops.ts_mean(_av(c), 3, 3), 1)
    return np.where(a >= 1.25, x, np.nan).astype(np.float32)


# =========================================================================== NW2
# NW2 ``news_day_continuation``: investors under-react to firm news, so the move on a day with
# a hard corporate article continues for several days. Report:
# docs/alpha_research/reports/news/NW2.md. Data and windows as NW1 (above).
# Flags (catalogue N4, R-window of session k, used from row k+1):
# - HARDF[k]: a FOC (one ticker) non-LIST article with a CORP channel; HARD[k]: any non-LIST
#   CORP article; NEWS[k]: any non-LIST article.
# - ERNX[k]: a NARROW (1-2 tickers) earnings-channel article in the R-window of k or k-1.
# Event construction (N6): x placed at row s = k+1; DECAY(x, s, H) = x (1 - (t-s)/H) on rows
# s .. s+H-1; a newer event of the same name replaces the older one. Names with no live event
# get 0 (gated); a session with fewer than 30 live universe names is NaN for every name.
# 15:30 versions: the event is a FOC CORP article known by 15:30 of t (K-window) and the move
# is the close(t-1) -> 15:30 move of t (z1530); entered at the close of t itself.

D2 = "NW2"
H2 = "weeks"
MIN_LIVE = 30


def _rfc(c: Ctx) -> np.ndarray:
    """FOC (one ticker) non-LIST CORP articles in the R-window of k, at row k (event rows)."""
    import polars as pl

    return _count(c, "r2nw_rfc", "rr", (pl.col("n") == 1) & ~pl.col("lst") & pl.col("corp"))


def _kfc(c: Ctx) -> np.ndarray:
    """FOC non-LIST CORP articles known by 15:30 of row t (K-window)."""
    import polars as pl

    return _count(c, "r2nw_kfc", "kr", (pl.col("n") == 1) & ~pl.col("lst") & pl.col("corp"))


def _kern(c: Ctx) -> np.ndarray:
    """NARROW earnings-channel articles known by 15:30 of row t (K-window)."""
    import polars as pl

    return _count(c, "r2nw_kern", "kr", (pl.col("n") <= 2) & pl.col("ern"))


def _ernx(c: Ctx) -> np.ndarray:
    """ERNX[k] at row k (event rows): a NARROW earnings article in the R-window of k or k-1."""
    e = _rern(c) >= 1
    return e | _d1(e)


def _ernx_k(c: Ctx) -> np.ndarray:
    """Earnings flag for a K-window event at row t: a NARROW earnings article known by 15:30
    of t, or in the R-window of t-1."""
    return (_kern(c) >= 1) | _d1(_rern(c) >= 1)


def _zpart(c: Ctx, part: str) -> np.ndarray:
    """g[k] (``part`` "on": overnight) or zi[k] ("id": open -> close), industry-adjusted
    over its own 63-session std (through k-1), clipped at +-6; event rows."""

    def f():
        p = c.p
        r = np.where(p.suspect, np.nan, p.r_on if part == "on" else p.r_id)
        a = _grp_demean(c, r, p.member)
        s = ops.delay(ops.ts_std(a, 63, 40), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / s, -6, 6).astype(np.float32)

    return c.get(f"r2nw_z{part}", f)


def _events(x: np.ndarray, ev: np.ndarray, H: int, start: int = 1, shape: str = "decay",
            skip: int = 0) -> np.ndarray:  # fmt: skip
    """Event score: ``x`` at the event rows ``ev`` (row k), placed from row k+``start``+``skip``
    for H rows; ``shape`` "decay" weights it 1 - a/H at age a (counted from k+``start``, so
    ``skip`` drops the first rows of the same decay), "hold" weights 1. A newer event of a
    name replaces the older one. NaN where no event is live."""
    ev = ev & np.isfinite(x)
    rows = np.arange(x.shape[0], dtype=np.float32)[:, None]
    last = ops.ffill(np.where(ev, rows, np.float32(np.nan)))
    val = ops.ffill(np.where(ev, x, np.float32(np.nan)))
    if start:
        last, val = ops.delay(last, start), ops.delay(val, start)
    age = rows - last - start
    live = (age >= skip) & (age < H)
    w = np.float32(1.0) - age / np.float32(H) if shape == "decay" else np.float32(1.0)
    with np.errstate(invalid="ignore"):
        return np.where(live, val * w, np.float32(np.nan)).astype(np.float32)


def _min_live(c: Ctx, s: np.ndarray, n: int = MIN_LIVE) -> np.ndarray:
    """NaN for every name on sessions with fewer than ``n`` live universe names."""
    k = (np.isfinite(s) & c.univ).sum(axis=1)
    return np.where((k >= n)[:, None], s, np.float32(np.nan)).astype(np.float32)


def _nw2(c: Ctx, *, ev: str = "hardf", ern: bool = False, zmin: float = 0.5, H: int = 5,
         x: str = "z", shape: str = "decay", skip: int = 0, small: bool | None = None,
         zmax: float | None = None) -> np.ndarray:  # fmt: skip
    """NW2 on R-window events of session k, scored from row k+1. ``ev``: "hardf" (HARDF,
    catalogue), "news" (NEWS), "hardnf" (HARD but not HARDF), "nonews" (NONEWS: contrast),
    "all" (every name: the same-score control). ``ern``: earnings days allowed. ``zmin``:
    |z[k]| floor; ``zmax``: |z[k]| cap. ``x``: "z", "sign", "on" (g[k]), "id" (zi[k]).
    ``small``: True small half, False large half (at row k+1)."""
    z = _z(c)
    if ev == "hardf":
        m = _rfc(c) >= 1
    elif ev == "news":
        m = _rx(c) >= 1
    elif ev == "hardnf":
        m = (_rc(c) >= 1) & (_rfc(c) == 0)
    elif ev == "nonews":
        m = _nonews_r(c)
    else:
        m = np.ones(z.shape, dtype=bool)
    if not ern and ev != "all":
        m = m & ~_ernx(c)
    m = m & (np.abs(z) >= zmin)
    if zmax is not None:
        m &= np.abs(z) < zmax
    if small is not None:
        sm = np.zeros(z.shape, dtype=bool)
        sm[:-1] = _small(c)[1:]  # size half at the close of k (row k+1's rule), event rows
        m &= sm if small else ~sm
    if x == "z":
        v = z
    elif x == "sign":
        v = np.sign(z).astype(np.float32)
    else:
        v = _zpart(c, x)
    return _min_live(c, _events(v, m, H, 1, shape, skip))


def _reg2(suffix: str, desc: str, *, transform: str = "z", **kw):
    name = "r2_nw2_news_day_continuation" + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _nw2(c, **kw)

    alpha(name, FAMILY, D2, desc, horizon=H2, transform=transform, gated=True)(f)


_reg2("", "z[k] (industry-adjusted move over sigma63) of a session k with a focused hard "
      "corporate article (HARDF: one-ticker non-LIST CORP article in its close-to-close "
      "window), no NARROW earnings article on k or k-1, |z| >= 0.5; decayed linearly over "
      "rows k+1 .. k+5 (catalogue variant a)")  # fmt: skip
_reg2("news", "As main on any NEWS day (a non-LIST article), not earnings (variant b)",
      ev="news")  # fmt: skip
_reg2("hardnf", "As main on HARD days without a focused CORP article (variant c)",
      ev="hardnf")  # fmt: skip
_reg2("ern", "As main with earnings days included (variant d)", ern=True)
_reg2("h3", "As main, H = 3 (variant e)", H=3)
_reg2("h10", "As main, H = 10 (variant e)", H=10)
_reg2("h21", "As main, H = 21", H=21)
_reg2("ctrl_all", "Control: the same score on every name (z[k], |z| >= 0.5, decayed over "
      "k+1 .. k+5), news or not", ev="all")  # fmt: skip
_reg2("ctrl_nonews", "Contrast: the same score on NONEWS days (no article of any kind)",
      ev="nonews")  # fmt: skip
_reg2("sign", "As main with x = sign(z[k]) (direction of the news day only)", x="sign")
_reg2("on", "As main with x = g[k], the industry-adjusted overnight move of k over its own "
      "sigma63", x="on")  # fmt: skip
_reg2("id", "As main with x = zi[k], the industry-adjusted open -> close move of k over its "
      "own sigma63", x="id")  # fmt: skip
_reg2("small", "As main, small half only (market-cap rank > 1,000)", small=True)
_reg2("large", "As main, large half only (market-cap rank <= 1,000)", small=False)


def _nw2_1530(c: Ctx, *, ev: str = "hardf", ern: bool = False, zmin: float = 0.5,
              H: int = 5, x: str = "z") -> np.ndarray:  # fmt: skip
    """[1530] event at row t: ``ev`` "hardf" a FOC CORP article known by 15:30 of t (K-window)
    and no earnings article (K-window of t or R-window of t-1), "news" (a non-LIST article
    known by 15:30 of t, not earnings), "hard" (a non-LIST CORP article known by 15:30 of t,
    not earnings), "nonews" (no article of any kind known by 15:30 of t: the contrast) or
    "all" (every name); |z1530[t]| >= zmin. Row t
    scores z1530[t]; rows t+1 .. t+H-1 score the full-day z[t] decayed as DECAY(., t, H).
    ``x`` "id": the open -> 15:30 move of t (row t) and open -> close zi[t] (later rows)
    instead, each over its own sigma63."""
    z15 = _z1530(c)
    m = np.abs(z15) >= zmin
    if ev == "hardf":
        m &= _kfc(c) >= 1
    elif ev == "news":
        m &= _kx(c) >= 1
    elif ev == "hard":
        m &= _kc(c) >= 1
    elif ev == "nonews":
        m &= _quiet_k(c, lists=True)
    if ev not in ("all", "nonews") and not ern:
        m &= ~_ernx_k(c)
    x15, xl = (z15, _z(c)) if x == "z" else (_zid1530(c), _zpart(c, "id"))
    today = np.where(m & np.isfinite(x15), x15, np.float32(np.nan))
    # rows t+a (a = 1 .. H-1) continue the same decay, 1 - a/H, counted from the event row
    later = _events(xl, m, H - 1, start=1, shape="decay") * ((H - 1) / np.float32(H))
    s = np.where(np.isfinite(today), today, later).astype(np.float32)
    return _min_live(c, s)


@alpha("r2_nw2_news_day_continuation__1530", FAMILY, D2,
       "[1530] a focused hard corporate article known by 15:30 of t (not earnings) and "
       "|z1530[t]| >= 0.5: z1530[t] at row t, then the full-day z[t] decayed over t+1 .. t+4 "
       "(H = 5 counted from t)", horizon=H2, transform="z", gated=True)  # fmt: skip
def nw2_1530(p, c):
    return _nw2_1530(c)


@alpha("r2_nw2_news_day_continuation__ctrl_1530_all", FAMILY, D2,
       "Control for __1530: the same score on every name with |z1530[t]| >= 0.5",
       horizon=H2, transform="z", gated=True)  # fmt: skip
def nw2_ctrl_1530_all(p, c):
    return _nw2_1530(c, ev="all")


# ---- NW2 round 2: the tails (the event study put the news-day drift in |z| >= 2-3)

_reg2("z2_h10", "As main with |z[k]| >= 2, decayed over 10 sessions", zmin=2.0, H=10)
_reg2("z3_h21", "As main with |z[k]| >= 3, decayed over 21 sessions", zmin=3.0, H=21)
_reg2("news_z2_h10", "Any NEWS day (not earnings), |z[k]| >= 2, decayed over 10 sessions",
      ev="news", zmin=2.0, H=10)  # fmt: skip
_reg2("ctrl_all_z2_h10", "Control for __z2_h10: every name with |z[k]| >= 2, decayed over 10 "
      "sessions", ev="all", zmin=2.0, H=10)  # fmt: skip


@alpha("r2_nw2_news_day_continuation__1530_z2_h10", FAMILY, D2,
       "[1530] as __1530 with |z1530[t]| >= 2 and H = 10", horizon=H2, transform="z",
       gated=True)  # fmt: skip
def nw2_1530_z2_h10(p, c):
    return _nw2_1530(c, zmin=2.0, H=10)


@alpha("r2_nw2_news_day_continuation__ctrl_1530_all_z2_h10", FAMILY, D2,
       "Control for __1530_z2_h10: every name with |z1530[t]| >= 2", horizon=H2,
       transform="z", gated=True)  # fmt: skip
def nw2_ctrl_1530_all_z2_h10(p, c):
    return _nw2_1530(c, ev="all", zmin=2.0, H=10)


# ---- NW2 round 3: 15:30 entry with short holds; the slow drift of the intraday reaction


def _zid1530(c: Ctx) -> np.ndarray:
    """Industry-adjusted open -> 15:30 move of t over the 63-session std of the open -> close
    move (through t-1), clipped at +-6; usable at row t."""

    def f():
        p = c.p
        a = _grp_demean(c, c.r_id_1530, p.member)
        r = np.where(p.suspect, np.nan, p.r_id)
        s = ops.delay(ops.ts_std(_grp_demean(c, r, p.member), 63, 40), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / s, -6, 6).astype(np.float32)

    return c.get("r2nw_zid1530", f)


def _reg2k(suffix: str, desc: str, **kw):
    name = f"r2_nw2_news_day_continuation__{suffix}"

    def f(p, c):
        return _nw2_1530(c, **kw)

    alpha(name, FAMILY, D2, desc, horizon=H2, transform="z", gated=True)(f)


_reg2k("1530_h2", "[1530] as __1530 held two sessions: z1530[t] at row t, z[t]/2 at t+1",
       H=2)  # fmt: skip
_reg2k("1530_z1", "[1530] as __1530 with |z1530[t]| >= 1", zmin=1.0)
_reg2k("1530_z2_h5", "[1530] as __1530 with |z1530[t]| >= 2 (H = 5)", zmin=2.0)
_reg2k("1530_z2_h3", "[1530] as __1530 with |z1530[t]| >= 2 and H = 3", zmin=2.0, H=3)
_reg2k("1530_news_z2_h5", "[1530] any non-LIST article known by 15:30 of t (not earnings), "
       "|z1530[t]| >= 2, H = 5", ev="news", zmin=2.0)  # fmt: skip
_reg2k("ctrl_1530_all_z2_h5", "Control for __1530_z2_h5: every name with |z1530[t]| >= 2, "
       "H = 5", ev="all", zmin=2.0)  # fmt: skip
_reg2k("1530_id", "[1530] as __1530 scoring the intraday part: the open -> 15:30 move of t "
       "(row t), then the open -> close move zi[t] (later rows), each over its own sigma63",
       x="id")  # fmt: skip
_reg2("id_hold63", "zi[k] (open -> close part of the news-day move) on HARDF, non-earnings "
      "days with |z[k]| >= 0.5, held flat over k+1 .. k+63 (the slow drift)", x="id", H=63,
      shape="hold")  # fmt: skip
_reg2("sign_hold63", "sign(z[k]) on HARDF, non-earnings days with |z[k]| >= 0.5, held flat "
      "over k+1 .. k+63", x="sign", H=63, shape="hold")  # fmt: skip
_reg2("ctrl_all_id_hold63", "Control for __id_hold63: zi[k] on every name with |z[k]| >= 0.5, "
      "held 63 sessions (the newest such day replaces older ones)", ev="all", x="id", H=63,
      shape="hold")  # fmt: skip


# ---- NW2 round 4: around the 15:30 big-move news score


def _kc(c: Ctx) -> np.ndarray:
    """Non-LIST CORP articles known by 15:30 of row t (K-window)."""
    import polars as pl

    return _count(c, "r2nw_kc", "kr", ~pl.col("lst") & pl.col("corp"))


_reg2k("1530_news_z1_h5", "[1530] any non-LIST article known by 15:30 of t (not earnings), "
       "|z1530[t]| >= 1, H = 5", ev="news", zmin=1.0)  # fmt: skip
_reg2k("1530_news_z15_h5", "[1530] as __1530_news_z2_h5 with |z1530[t]| >= 1.5", ev="news",
       zmin=1.5)  # fmt: skip
_reg2k("1530_news_z3_h5", "[1530] as __1530_news_z2_h5 with |z1530[t]| >= 3", ev="news",
       zmin=3.0)  # fmt: skip
_reg2k("1530_news_z2_h3", "[1530] as __1530_news_z2_h5 with H = 3", ev="news", zmin=2.0, H=3)
_reg2k("1530_news_z2_h10", "[1530] as __1530_news_z2_h5 with H = 10", ev="news", zmin=2.0,
       H=10)  # fmt: skip
_reg2k("1530_news_z2_h5_ern", "[1530] as __1530_news_z2_h5 with earnings days included",
       ev="news", zmin=2.0, ern=True)  # fmt: skip
_reg2k("1530_nonews_z2_h5", "Contrast: as __1530_news_z2_h5 on names with no article of any "
       "kind known by 15:30 of t", ev="nonews", zmin=2.0)  # fmt: skip
_reg2k("1530_hard_z2_h5", "[1530] a non-LIST CORP article known by 15:30 of t (not earnings, "
       "any number of tickers up to 5), |z1530[t]| >= 2, H = 5", ev="hard", zmin=2.0)  # fmt: skip
_reg2k("1530_news_id", "[1530] as __1530_id on any non-LIST article known by 15:30 of t (not "
       "earnings)", ev="news", x="id")  # fmt: skip
_reg2k("ctrl_1530_all_id", "Control for __1530_id: the same intraday-part score on every name "
       "with |z1530[t]| >= 0.5", ev="all", x="id")  # fmt: skip


# =========================================================================== NW3
# NW3 ``bad_news_drift_asymmetry``: bad news travels slowly (holders are reluctant to sell,
# shorting is costly), good news draws attention buying that overshoots; so negative hard-news
# moves continue and positive ones partly reverse. Report:
# docs/alpha_research/reports/news/NW3.md. Data, windows, z and HARD as NW1/NW2 (above).
# Event (catalogue): HARD[k] (a non-LIST CORP article in the R-window of k), not ERNX[k],
# |z[k]| >= 1. x = z[k] if z[k] < 0, -lambda z[k] if z[k] > 0 (lambda 0.5); HOLD(x, k+1, 10):
# x on rows k+1 .. k+10, a newer event replacing the older one. Sessions with fewer than 30
# live names are NaN for every name.
# Two book shapes:
# - gated (catalogue N6): the live event names are standardised among themselves; names with
#   no event get 0 (no position). With lambda >= 0 every live x is negative, so the gated book
#   is long the smaller and short the larger asymmetric scores among the event names.
# - "vs all" (``__vsall``, ``__neg``, ``__pos``): ungated, every other universe name scores 0
#   and is in the book, so the event names are traded against the rest of the market (the
#   negative leg is a short of the bad-news names, as the thesis states it).
# 15:30 versions (``__1530*``): the event is a non-LIST CORP article known by 15:30 of t
# (K-window, no earnings article known on t or in the R-window of t-1) and the move is
# z1530[t]; row t scores asym(z1530[t]), rows t+1 .. t+H-1 asym(z[t]).

D3 = "NW3"
H3 = "weeks"
B3 = "r2_nw3_bad_news_drift_asymmetry"


def _asym_mask(z: np.ndarray, legs: str) -> np.ndarray:
    """Events kept by ``legs``: "both", "neg" (z < 0 only) or "pos" (z > 0 only)."""
    if legs == "neg":
        return z < 0
    if legs == "pos":
        return z > 0
    return np.ones(z.shape, dtype=bool)


def _asym(z: np.ndarray, lam: float) -> np.ndarray:
    """z where z < 0, -lam z where z > 0 (lam = -1: z on both sides, the symmetric
    continuation control; lam = 1: -|z|)."""
    return np.where(z < 0, z, np.float32(-lam) * z).astype(np.float32)


def _vs_all(c: Ctx, s: np.ndarray) -> np.ndarray:
    """Ungated book: on sessions with a live score, every universe name without one scores 0;
    sessions with none stay NaN."""
    live = np.isfinite(s).any(axis=1, keepdims=True)
    out = np.where(np.isfinite(s), s, np.where(live & c.univ, np.float32(0.0), np.nan))
    return out.astype(np.float32)


def _nw3(c: Ctx, *, ev: str = "hard", lam: float = 0.5, legs: str = "both", zmin: float = 1.0,
         zmax: float | None = None, H: int = 10, x: str = "z", small: bool | None = None,
         vs_all: bool = False) -> np.ndarray:  # fmt: skip
    """NW3 on R-window events of session k, scored from row k+1 for H rows (HOLD).
    ``ev``: "hard" (HARD, catalogue), "hardf" (HARDF), "news" (NEWS), "nonews" (NONEWS: the
    contrast), "all" (every name: control); not earnings except for "nonews" and "all".
    ``lam``: weight of the positive leg (x = -lam z for z > 0). ``legs``: "neg" / "pos" keep
    one sign's events only. ``x``: "z", "sign" (x = asym(sign z)) or "id" (asym of the
    open -> close part zi[k]; events still selected on the sign and size of z). ``small``: size half at the close
    of k. ``vs_all``: ungated book (see ``_vs_all``)."""
    z = _z(c)
    if ev == "hard":
        m = _rc(c) >= 1
    elif ev == "hardf":
        m = _rfc(c) >= 1
    elif ev == "news":
        m = _rx(c) >= 1
    elif ev == "nonews":
        m = _nonews_r(c)
    else:
        m = np.ones(z.shape, dtype=bool)
    if ev not in ("nonews", "all"):
        m = m & ~_ernx(c)
    m = m & (np.abs(z) >= zmin) & _asym_mask(z, legs)
    if zmax is not None:
        m &= np.abs(z) < zmax
    if small is not None:
        sm = np.zeros(z.shape, dtype=bool)
        sm[:-1] = _small(c)[1:]
        m &= sm if small else ~sm
    if x == "z":
        v = _asym(z, lam)
    elif x == "sign":
        v = _asym(np.sign(z).astype(np.float32), lam)
    else:
        v = _asym(_zpart(c, "id"), lam)
    s = _min_live(c, _events(v, m, H, 1, "hold"))
    return _vs_all(c, s) if vs_all else s


def _reg3(suffix: str, desc: str, *, gated: bool = True, fn=None, **kw):
    name = B3 + (f"__{suffix}" if suffix else "")
    g = fn or _nw3

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D3, desc, horizon=H3, transform="z", gated=gated)(f)


_reg3("", "Asymmetric drift on hard news (catalogue variant a): a session k with a non-LIST "
      "CORP article (HARD), no NARROW earnings article on k or k-1 and |z[k]| >= 1 scores "
      "x = z[k] if negative, -0.5 z[k] if positive, held over rows k+1 .. k+10; standardised "
      "among the live event names")  # fmt: skip
_reg3("vsall", "Main score traded against the market: ungated, every other universe name "
      "scores 0", gated=False, vs_all=True)  # fmt: skip
_reg3("neg", "Negative leg only (catalogue variant b, lambda 0): z[k] of negative HARD "
      "non-earnings days with z <= -1 held 10 sessions, against every other name at 0 "
      "(a short of the bad-news names)", gated=False, legs="neg", vs_all=True)  # fmt: skip
_reg3("neg_g", "Negative leg only, gated: z[k] standardised among the live bad-news names "
      "(do bigger bad-news moves drift more?)", legs="neg")  # fmt: skip
_reg3("pos", "Positive leg only: -z[k] of positive HARD non-earnings days with z >= 1 held 10 "
      "sessions, against every other name at 0 (a short of the good-news names)",
      gated=False, legs="pos", vs_all=True)  # fmt: skip
_reg3("l1", "Main with lambda = 1 (catalogue variant c): x = -|z[k]| on both signs, the "
      "sign-free part of the asymmetry", lam=1.0)  # fmt: skip
_reg3("h5", "Main, H = 5 (variant d)", H=5)
_reg3("h21", "Main, H = 21 (variant d)", H=21)
_reg3("small", "Main, small half only (market-cap rank > 1,000, variant e)", small=True)
_reg3("large", "Main, large half only (market-cap rank <= 1,000)", small=False)
_reg3("ctrl_sym", "Symmetric control: the same events and size with both signs treated alike, "
      "x = z[k] (continuation on both sides), gated", lam=-1.0)  # fmt: skip
_reg3("ctrl_nonews", "No-news contrast: the main's asymmetric score on NONEWS days (no article "
      "of any kind), gated", ev="nonews")  # fmt: skip
_reg3("ctrl_all", "Control: the main's asymmetric score on every name with |z| >= 1, news or "
      "not, gated", ev="all")  # fmt: skip
_reg3("ctrl_neg_nonews", "Contrast for __neg: the negative leg on NONEWS days, against every "
      "other name at 0", gated=False, ev="nonews", legs="neg", vs_all=True)  # fmt: skip
_reg3("ctrl_neg_all", "Control for __neg: the negative leg on every name with z <= -1, against "
      "every other name at 0", gated=False, ev="all", legs="neg", vs_all=True)  # fmt: skip


def _nw3_1530(c: Ctx, *, ev: str = "hard", lam: float = 0.5, legs: str = "both",
              zmin: float = 1.0, H: int = 10, vs_all: bool = False) -> np.ndarray:  # fmt: skip
    """[1530] NW3 entered on the news day: event at row t when ``ev`` "hard" (a non-LIST CORP
    article known by 15:30 of t, no earnings article known on t or in the R-window of t-1),
    "news" (any non-LIST article, not earnings), "nonews" (no article of any kind known by
    15:30 of t: the contrast) or "all" (every name), with |z1530[t]| >= zmin and the sign
    kept by ``legs``. Row t scores asym(z1530[t]); rows t+1 .. t+H-1 score asym(z[t])
    (HOLD). ``vs_all``: ungated book."""
    z15 = _z1530(c)
    m = (np.abs(z15) >= zmin) & _asym_mask(z15, legs)
    if ev == "hard":
        m &= _kc(c) >= 1
    elif ev == "news":
        m &= _kx(c) >= 1
    elif ev == "nonews":
        m &= _quiet_k(c, lists=True)
    if ev in ("hard", "news"):
        m &= ~_ernx_k(c)
    today = np.where(m & np.isfinite(z15), _asym(z15, lam), np.float32(np.nan))
    later = _events(_asym(_z(c), lam), m, H - 1, start=1, shape="hold")
    s = _min_live(c, np.where(np.isfinite(today), today, later).astype(np.float32))
    return _vs_all(c, s) if vs_all else s


_reg3("1530", "[1530] Main entered on the news day: a non-LIST CORP article known by 15:30 of "
      "t (not earnings), |z1530[t]| >= 1; row t scores asym(z1530[t]) (z if negative, -0.5 z "
      "if positive), rows t+1 .. t+9 asym(z[t]); gated", fn=_nw3_1530)  # fmt: skip
_reg3("1530_vsall", "[1530] as __1530, against every other name at 0 (ungated)", fn=_nw3_1530,
      gated=False, vs_all=True)  # fmt: skip
_reg3("1530_neg", "[1530] negative leg only (z1530[t] <= -1), against every other name at 0",
      fn=_nw3_1530, gated=False, legs="neg", vs_all=True)  # fmt: skip
_reg3("1530_neg_z2", "[1530] negative leg with z1530[t] <= -2, against every other name at 0",
      fn=_nw3_1530, gated=False, legs="neg", zmin=2.0, vs_all=True)  # fmt: skip
_reg3("1530_neg_h21", "[1530] negative leg held 21 sessions, against every other name at 0",
      fn=_nw3_1530, gated=False, legs="neg", H=21, vs_all=True)  # fmt: skip
_reg3("1530_pos", "[1530] positive leg only (-z, z1530[t] >= 1), against every other name at 0",
      fn=_nw3_1530, gated=False, legs="pos", vs_all=True)  # fmt: skip
_reg3("ctrl_1530_sym", "[1530] symmetric control for __1530: x = z on both signs, gated",
      fn=_nw3_1530, lam=-1.0)  # fmt: skip
_reg3("ctrl_1530_nonews", "[1530] no-news contrast for __1530: the same score where no article "
      "of any kind is known by 15:30 of t, gated", fn=_nw3_1530, ev="nonews")  # fmt: skip
_reg3("ctrl_1530_neg_nonews", "[1530] contrast for __1530_neg: the negative leg where no "
      "article of any kind is known by 15:30 of t, against every other name at 0",
      fn=_nw3_1530, gated=False, ev="nonews", legs="neg", vs_all=True)  # fmt: skip
_reg3("ctrl_1530_neg_all", "[1530] control for __1530_neg: the negative leg on every name "
      "with z1530[t] <= -1, against every other name at 0", fn=_nw3_1530, gated=False,
      ev="all", legs="neg", vs_all=True)  # fmt: skip


# ---- NW3 round 2: the "vs all" book at 15:30 (a short of the hard-news movers) and its controls


def _nw3k(c: Ctx, *, ev: str = "hard", lam: float = 0.5, legs: str = "both", zmin: float = 1.0,
          zmax: float | None = None, H: int = 10, x: str = "z", small: bool | None = None,
          vs_all: bool = True) -> np.ndarray:  # fmt: skip
    """[1530] as ``_nw3_1530`` with more options. ``ev`` adds "hardf" (a FOC non-LIST CORP
    article known by 15:30 of t). ``zmax``: |z1530| cap. ``x`` "z" (asym(z1530) at t, then
    asym(z[t])) or "one" (-1 on every event: the move's size and sign ignored). ``small``:
    size half at the close of t-1."""
    z15 = _z1530(c)
    m = (np.abs(z15) >= zmin) & _asym_mask(z15, legs)
    if zmax is not None:
        m &= np.abs(z15) < zmax
    if ev == "hard":
        m &= _kc(c) >= 1
    elif ev == "hardf":
        m &= _kfc(c) >= 1
    elif ev == "news":
        m &= _kx(c) >= 1
    elif ev == "nonews":
        m &= _quiet_k(c, lists=True)
    if ev in ("hard", "hardf", "news"):
        m &= ~_ernx_k(c)
    if small is not None:
        sm = _small(c)
        m &= sm if small else ~sm
    if x == "one":
        x15 = np.full_like(z15, -1.0)
        xl = x15
    else:
        x15, xl = _asym(z15, lam), _asym(_z(c), lam)
    today = np.where(m & np.isfinite(z15), x15, np.float32(np.nan))
    later = _events(xl, m & np.isfinite(z15), H - 1, start=1, shape="hold")
    s = _min_live(c, np.where(np.isfinite(today), today, later).astype(np.float32))
    return _vs_all(c, s) if vs_all else s


def _reg3k(suffix: str, desc: str, **kw):
    _reg3(suffix, desc, gated=not kw.get("vs_all", True), fn=_nw3k, **kw)


_reg3k("1530_vsall_l1", "[1530] lambda = 1 against every other name at 0: -|z| on both signs "
       "(a short of every hard-news mover, sized by the move)", lam=1.0)  # fmt: skip
_reg3k("1530_vsall_flat", "[1530] -1 on every hard-news event with |z1530| >= 1, against every "
       "other name at 0 (size and sign of the move ignored)", x="one")  # fmt: skip
_reg3k("ctrl_1530_vsall_sym", "[1530] symmetric control in the vs-all book: x = z on both signs "
       "(long good-news movers, short bad-news movers), against every other name at 0",
       lam=-1.0)  # fmt: skip
_reg3k("ctrl_1530_hard_short", "[1530] control: -1 on every name with a non-LIST CORP article "
       "known by 15:30 of t (not earnings), whatever its move, held 10 sessions, against every "
       "other name at 0 (is it the news or the move?)", zmin=0.0, x="one")  # fmt: skip
_reg3k("ctrl_1530_hard_short_quiet", "[1530] control: as __ctrl_1530_hard_short on events with "
       "|z1530| < 1 only (hard news without a move)", zmin=0.0, zmax=1.0, x="one")  # fmt: skip
_reg3k("ctrl_1530_vsall_nonews", "[1530] no-news contrast for __1530_vsall: the same score where "
       "no article of any kind is known by 15:30 of t, against every other name at 0",
       ev="nonews")  # fmt: skip
_reg3k("1530_vsall_hardf", "[1530] __1530_vsall on focused (one-ticker) hard articles only",
       ev="hardf")  # fmt: skip
_reg3k("1530_vsall_news", "[1530] __1530_vsall on any non-LIST article (not earnings)",
       ev="news")  # fmt: skip
_reg3k("1530_vsall_h5", "[1530] __1530_vsall held 5 sessions", H=5)
_reg3k("1530_vsall_h21", "[1530] __1530_vsall held 21 sessions", H=21)
_reg3k("1530_vsall_z05", "[1530] __1530_vsall with |z1530| >= 0.5", zmin=0.5)
_reg3k("1530_vsall_z15", "[1530] __1530_vsall with |z1530| >= 1.5", zmin=1.5)
_reg3k("1530_neg_small", "[1530] __1530_neg in the small half (market-cap rank > 1,000)",
       legs="neg", small=True)  # fmt: skip
_reg3k("1530_neg_large", "[1530] __1530_neg in the large half (market-cap rank <= 1,000)",
       legs="neg", small=False)  # fmt: skip
_reg3k("1530_pos_small", "[1530] __1530_pos in the small half", legs="pos", small=True)
_reg3k("1530_pos_large", "[1530] __1530_pos in the large half", legs="pos", small=False)
_reg3k("1530_pos_h21", "[1530] __1530_pos held 21 sessions", legs="pos", H=21)


# ---- NW3 round 3: does the move matter within hard-news names; channel groups

_NEG_GRP = ("m&a", "m\\u0026a", "asset sales", "management", "guidance")
_POS_GRP = ("offerings", "financing", "legal", "asset sales", "management")


def _kgrp(c: Ctx, key: str, labels: tuple[str, ...]) -> np.ndarray:
    """Non-LIST articles carrying one of the channel ``labels``, known by 15:30 of row t
    (K-window), as a ``ctx.get`` array under ``key``. Channel labels only (no text)."""
    import datetime as dt

    import polars as pl

    from veyra import config

    def f():
        dts = c.p.dates.astype("datetime64[D]")
        d0, d1 = dts[0].item(), dts[-1].item()
        hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
        lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
        ids = (
            pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
            .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
            .filter(pl.col("channels").list.eval(pl.element().is_in(list(labels))).list.any())
            .select("id").collect()["id"]
        )  # fmt: skip
        L = _nw_links(c).filter(~pl.col("lst") & pl.col("id").is_in(ids.implode()))
        r, k = L["kr"].to_numpy(), L["col"].to_numpy()
        ok = (r >= 0) & (r < c.p.T)
        out = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(out, (r[ok], k[ok]), np.float32(1.0))
        return out

    return c.get(key, f)


def _nw3g(c: Ctx, *, legs: str, key: str, labels: tuple[str, ...], H: int = 10) -> np.ndarray:
    """[1530] one leg against every other name at 0, on names with a non-LIST article of the
    channel ``labels`` known by 15:30 of t (not earnings), |z1530[t]| >= 1."""
    z15 = _z1530(c)
    m = (np.abs(z15) >= 1.0) & _asym_mask(z15, legs) & (_kgrp(c, key, labels) >= 1)
    m &= ~_ernx_k(c) & np.isfinite(z15)
    today = np.where(m, _asym(z15, 0.5), np.float32(np.nan))
    later = _events(_asym(_z(c), 0.5), m, H - 1, start=1, shape="hold")
    s = _min_live(c, np.where(np.isfinite(today), today, later).astype(np.float32))
    return _vs_all(c, s)


_reg3k("1530_hn_asym", "[1530] within hard-news names: every name with a non-LIST CORP article "
       "known by 15:30 of t (not earnings), any move, scores asym(z1530) (z if negative, "
       "-0.5 z if positive), gated (long the quiet hard-news names, short the movers)",
       zmin=0.0, vs_all=False)  # fmt: skip
_reg3k("1530_hn_neg", "[1530] within hard-news names: min(z, 0) on every hard-news name (any "
       "move), gated: the bad-news movers against the other hard-news names", zmin=0.0,
       lam=0.0, vs_all=False)  # fmt: skip
_reg3("1530_neg_grp", "[1530] negative leg on m&a, asset-sale, management or guidance articles "
      "only (groups picked from the ex event study, where bad moves drifted), against every "
      "other name at 0", gated=False, fn=_nw3g, legs="neg", key="r2nw3_kneg_grp",
      labels=_NEG_GRP)  # fmt: skip
_reg3("1530_pos_grp", "[1530] positive leg on offering, financing, legal, asset-sale or "
      "management articles only (groups picked from the ex event study, where good moves "
      "reverted), against every other name at 0", gated=False, fn=_nw3g, legs="pos",
      key="r2nw3_kpos_grp", labels=_POS_GRP)  # fmt: skip


# =========================================================================== NW4
# NW4 ``overnight_news_gap_drift``: most identified news arrives outside trading hours; a gap
# that opens on a hard article is information and should be completed over the next days.
# Report: docs/alpha_research/reports/news/NW4.md. Data, LIST rule, share-class spread, z and
# z1530 as NW1/NW2 (above).
# Slots (catalogue N2) of an article in the K-window of row t (known by 15:30 of t), from its
# New York publication time: OVN = after the close of session t-1 (16:00, 13:00 on early
# closes) and before 09:30 of t's calendar day, split into AH (after the close, on t-1's
# calendar day), OFF (a calendar day between the two sessions) and PRE (t's calendar day,
# before 09:30). The rest of the K-window is LATE (15:30 cut-off to close of t-1) and DAY
# (09:30 to the cut-off of t). Every OVN article was public before the open of t.
# Gap (N5): g[t] = industry-adjusted r_on[t] (open of t, usable at 15:30 of t) over the
# 63-session std of the same series through t-1, clipped at +-6. ``ret_suspect`` masks only
# the history (the flag of t is a full-day quantity).
# Earnings exclusion (catalogue): no NARROW earnings article known by 15:30 of t or of t-1.

D4 = "NW4"
H4 = "days"
B4 = "r2_nw4_overnight_news_gap_drift"


def _nw4_links(c: Ctx):
    """``_nw_links`` plus the slot of each article inside its K-window: boolean columns
    ``ovn``, ``ah`` (after the close of t-1), ``pre`` (t's calendar day before 09:30) and
    ``day`` (09:30 to the 15:30 cut-off of t)."""
    import datetime as dt

    import polars as pl

    from veyra import config
    from veyra.qa.nyse_calendar import early_closes

    key = "nw4_links"
    if key in c._cache:
        return c._cache[key]
    p = c.p
    dts = p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
    lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
    L = _nw_links(c)
    pub = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select("id", "published")
        .collect()
    )  # fmt: skip
    pub = pub.filter(pl.col("id").is_in(L["id"].unique().implode()))
    ny = pub["published"].dt.convert_time_zone("America/New_York")
    pdate = ny.dt.date().to_numpy().astype("datetime64[D]")
    mins = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    per = pl.DataFrame({"id": pub["id"], "pday": pdate.astype(np.int64), "mins": mins})
    L = L.join(per, on="id", how="inner")
    kr = L["kr"].to_numpy()
    ok = (kr >= 1) & (kr < p.T)
    krc = np.clip(kr, 1, p.T - 1)
    dt_t = dts[krc].astype(np.int64)
    dt_p = dts[krc - 1].astype(np.int64)
    early = np.array(sorted(early_closes(d0.year - 1, d1.year + 1)), dtype="datetime64[D]")
    close_p = np.where(np.isin(dts[krc - 1], early), 13 * 60, 16 * 60)
    cut_t = np.where(np.isin(dts[krc], early), 12 * 60 + 30, 15 * 60 + 30)
    pday, m = L["pday"].to_numpy(), L["mins"].to_numpy()
    ah = ok & (pday == dt_p) & (m >= close_p)
    off = ok & (pday > dt_p) & (pday < dt_t)
    pre = ok & (pday == dt_t) & (m < 9 * 60 + 30)
    day = ok & (pday == dt_t) & (m >= 9 * 60 + 30) & (m < cut_t)
    L = L.with_columns(
        pl.Series("ah", ah), pl.Series("ovn", ah | off | pre), pl.Series("pre", pre),
        pl.Series("day", day),
    ).drop("pday", "mins")  # fmt: skip
    c._cache[key] = L
    return L


def _count4(c: Ctx, key: str, expr) -> np.ndarray:
    """(T, N) number of K-window articles matching ``expr`` (``_nw4_links`` columns) at their
    K-window row, as a ``ctx.get`` array under ``key`` (seedable in a leak test)."""

    def f():
        L = _nw4_links(c).filter(expr)
        r, k = L["kr"].to_numpy(), L["col"].to_numpy()
        ok = (r >= 0) & (r < c.p.T)
        out = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(out, (r[ok], k[ok]), np.float32(1.0))
        return out

    return c.get(key, f)


def _k4(c: Ctx, what: str) -> np.ndarray:
    """K-window counts by slot, known by 15:30 of row t. ``what``: "ofc" (FOC non-LIST CORP,
    OVN: the catalogue's event), "ahfc" (the same, AH only), "prefc" (the same, PRE only),
    "oc" (non-LIST CORP, any number of tickers, OVN), "ox" (any non-LIST article, OVN), "dx"
    (any non-LIST article in the DAY slot)."""
    import polars as pl

    foc = (pl.col("n") == 1) & ~pl.col("lst") & pl.col("corp")
    expr = {
        "ofc": foc & pl.col("ovn"), "ahfc": foc & pl.col("ah"), "prefc": foc & pl.col("pre"),
        "oc": ~pl.col("lst") & pl.col("corp") & pl.col("ovn"),
        "ox": ~pl.col("lst") & pl.col("ovn"), "dx": ~pl.col("lst") & pl.col("day"),
    }[what]  # fmt: skip
    return _count4(c, f"r2nw4_k{what}", expr)


def _ern4(c: Ctx) -> np.ndarray:
    """A NARROW earnings article known by 15:30 of t or of t-1 (catalogue's exclusion)."""
    e = _kern(c) >= 1
    return e | _d1(e)


def _g(c: Ctx) -> np.ndarray:
    """g[t]: industry-adjusted overnight return of t (close t-1 -> open t) over the
    63-session std of that series through t-1, clipped at +-6; usable at row t."""

    def f():
        p = c.p
        a = _grp_demean(c, p.r_on, p.member)
        h = _grp_demean(c, np.where(p.suspect, np.nan, p.r_on), p.member)
        s = ops.delay(ops.ts_std(h, 63, 40), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / s, -6, 6).astype(np.float32)

    return c.get("r2nw4_g", f)


def _nw4(c: Ctx, *, ev: str = "ofc", gmin: float = 1.0, gmax: float | None = None, H: int = 3,
         x: str = "g", legs: str = "both", small: bool | None = None, held: bool | None = None,
         lag: bool = False, floor: int = MIN_LIVE, vs_all: bool = False,
         zsel: float | None = None) -> np.ndarray:  # fmt: skip
    """NW4 event at row t: an article of kind ``ev`` known by 15:30 of t, no earnings article
    (``_ern4``) and |g[t]| >= ``gmin`` (and < ``gmax``). ``ev``: "ofc" (a FOC non-LIST CORP
    article in the OVN slot: catalogue), "ahfc" / "prefc" (the same, AH / PRE slot only),
    "oc" (non-LIST CORP, any tickers, OVN), "ox" (any non-LIST article, OVN), "dayonly" (a
    non-LIST article known by 15:30 of t but none in the OVN slot: the news came after the
    open), "nonews" (no article of any kind known by 15:30 of t: the contrast; earnings
    filter off) or "all" (every name: control). ``legs`` "neg" / "pos": one sign of g only.
    ``small``: size half at the close of t-1. ``held``: True keeps gaps that the open -> 15:30
    move of t extended (same sign), False those it began to fill. ``zsel``: select on
    |z1530[t]| >= zsel as well (use with gmin = 0 to select on the move to 15:30 instead).
    Score, HOLD(x, t, H): ``x`` "g" (g[t] on rows t .. t+H-1), "gneg" (min(g, 0)), "sign"
    (sign g), "one" (-1:
    the short-every-event control), "1530" (z1530[t], close t-1 -> 15:30, at row t, then the
    full-day z[t] on rows t+1 .. t+H-1). ``lag``: the catalogue's daily-bar variant, z[t] on
    rows t+1 .. t+H. A newer event replaces the older one. Sessions with fewer than ``floor``
    live universe names are NaN for every name; ``vs_all``: ungated book (``_vs_all``)."""
    g = _g(c)
    m = np.isfinite(g) & (np.abs(g) >= gmin)
    if gmax is not None:
        m &= np.abs(g) < gmax
    if zsel is not None:
        m &= np.abs(_z1530(c)) >= zsel
    if ev in ("ofc", "ahfc", "prefc", "oc", "ox"):
        m &= _k4(c, ev) >= 1
    elif ev == "dayonly":
        m &= (_kx(c) >= 1) & (_k4(c, "ox") == 0)
    elif ev == "nonews":
        m &= _quiet_k(c, lists=True)
    if ev not in ("nonews", "all"):
        m &= ~_ern4(c)
    if legs == "neg":
        m &= g < 0
    elif legs == "pos":
        m &= g > 0
    if small is not None:
        sm = _small(c)
        m &= sm if small else ~sm
    if held is not None:
        same = np.sign(_zid1530(c)) * np.sign(g) > 0
        m &= same if held else (np.isfinite(_zid1530(c)) & ~same)
    if lag:
        s = _events(_z(c), m, H, start=1, shape="hold")
    elif x == "1530":
        z15 = _z1530(c)
        m &= np.isfinite(z15)
        today = np.where(m, z15, np.float32(np.nan))
        later = _events(_z(c), m, H - 1, start=1, shape="hold")
        s = np.where(np.isfinite(today), today, later).astype(np.float32)
    else:
        v = {
            "g": g, "gneg": np.minimum(g, np.float32(0.0)), "sign": np.sign(g).astype(np.float32),
            "one": np.full_like(g, -1.0),
        }[x]  # fmt: skip
        s = _events(v, m, H, start=0, shape="hold")
    s = _min_live(c, s, floor)
    return _vs_all(c, s) if vs_all else s


def _reg4(suffix: str, desc: str, *, scale: str = "rank", transform: str = "z", **kw):
    name = B4 + (f"__{suffix}" if suffix else "")
    vs = kw.get("vs_all", False)

    def f(p, c):
        return _nw4(c, **kw)

    alpha(name, FAMILY, D4, desc, horizon=H4, scale=scale, transform=transform, gated=not vs)(f)


# ---- batch 1: the catalogue's variants (a)-(e), the 15:30-price version, and the controls
_reg4("", "g[t] (industry-adjusted overnight gap of t over its sigma63) where a focused hard "
      "corporate article (one-ticker non-LIST CORP) was published between the close of t-1 "
      "and 09:30 of t, no NARROW earnings article known on t or t-1, |g| >= 1; held over rows "
      "t .. t+2 (catalogue variant a), standardised among live event names")  # fmt: skip
_reg4("h5", "As main, held 5 sessions (variant e)", H=5)
_reg4("h10", "As main, held 10 sessions (longer hold; the event study drifts over 21)", H=10)
_reg4("g05", "As main with |g| >= 0.5 (more events: the main is live on few sessions)",
      gmin=0.5)  # fmt: skip
_reg4("neg_h10", "Negative gaps only (variant b), a short of the bad-gap names: g[t] <= -1 "
      "held 10 sessions, against every other name at 0", legs="neg", H=10,
      vs_all=True)  # fmt: skip
_reg4("ah_h10", "As __h10 with the article after the close of t-1 only (AH slot, variant c)",
      ev="ahfc", H=10)  # fmt: skip
_reg4("pre_h10", "As __h10 with the article on t's calendar day before 09:30 only (PRE slot)",
      ev="prefc", H=10)  # fmt: skip
_reg4("lag", "Daily-bar version (variant d): the main's events, scored z[t] (the full-day move "
      "of t) on rows t+1 .. t+3", lag=True)  # fmt: skip
_reg4("1530", "15:30-price version: the main's events scored z1530[t] (close t-1 -> 15:30 of t) "
      "at row t, then the full-day z[t] on rows t+1, t+2", x="1530")  # fmt: skip
_reg4("1530_h10", "As __1530, held 10 sessions", x="1530", H=10)
_reg4("ctrl_nonews", "Contrast: the main's gap score where no article of any kind is known by "
      "15:30 of t (|g| >= 1, held 3)", ev="nonews")  # fmt: skip
_reg4("ctrl_all", "Control: the main's gap score on every name with |g| >= 1, news or not "
      "(held 3)", ev="all")  # fmt: skip
_reg4("ctrl_nonews_h10", "Contrast for __h10: as __ctrl_nonews held 10 sessions", ev="nonews",
      H=10)  # fmt: skip
_reg4("ctrl_all_h10", "Control for __h10: as __ctrl_all held 10 sessions", ev="all", H=10)
_reg4("ctrl_hard_short", "Control: -1 on every name with a focused hard article in the OVN slot "
      "(not earnings), whatever its gap, held 3 sessions, against every other name at 0",
      gmin=0.0, x="one", vs_all=True)  # fmt: skip
_reg4("ctrl_hard_short_h10", "Control: as __ctrl_hard_short held 10 sessions", gmin=0.0,
      x="one", H=10, vs_all=True)  # fmt: skip


# ---- batch 3: the gated book loses in dollars (high-volatility positive gaps revert, |g| >= 3
# does not continue); only the bad-gap short pays, and much of it is "short the news names"
_reg4("vol", "As main with scale = vol (risk-equalised: the event study in sigma units "
      "continues on both signs)", scale="vol")  # fmt: skip
_reg4("vol_h10", "As __h10 with scale = vol", H=10, scale="vol")
_reg4("hn_h10", "Within every name with a focused hard OVN article (not earnings), any gap: "
      "g[t] held 10 sessions, gated (does the gap order the news names?)", gmin=0.0,
      H=10)  # fmt: skip
_reg4("cap3_h10", "As __h10 with 1 <= |g| < 3 (the event study's continuing range; the z "
      "transform puts most weight on |g| >= 3, which does not continue)", gmax=3.0,
      H=10)  # fmt: skip
_reg4("sign_h10", "As __h10 with x = sign(g) (equal weights)", x="sign", H=10)
_reg4("f10", "As main (held 3) with sessions live from 10 event names (the 30 floor leaves the "
      "main live on a quarter of sessions)", floor=10)  # fmt: skip
_reg4("neg_held_h10", "As __neg_h10 where the open -> 15:30 move of t extended the gap (still "
      "falling at 15:30)", legs="neg", held=True, H=10, vs_all=True)  # fmt: skip
_reg4("neg_h21", "As __neg_h10 held 21 sessions", legs="neg", H=21, vs_all=True)
_reg4("neg_small_h21", "As __neg_h21 in the small half (market-cap rank > 1,000)", legs="neg",
      small=True, H=21, vs_all=True)  # fmt: skip
_reg4("neg_1530_h10", "As __neg_h10 scored z1530[t] at row t, then the full-day z[t] (the "
      "move to 15:30 instead of the gap)", legs="neg", x="1530", H=10, vs_all=True)  # fmt: skip


# ---- batch 4: the bad-gap short (variant b) at its event-study horizon, and its controls
_reg4("neg_h5", "As __neg_h10 held 5 sessions (short hold)", legs="neg", H=5, vs_all=True)
_reg4("neg_h42", "As __neg_h10 held 42 sessions (the event study drifts through t+42)",
      legs="neg", H=42, vs_all=True)  # fmt: skip
_reg4("neg_pre_h21", "As __neg_h21 with the article on t's calendar day before 09:30 only (PRE "
      "slot: the event study's strongest drift)", ev="prefc", legs="neg", H=21,
      vs_all=True)  # fmt: skip
_reg4("neg_g05_h21", "As __neg_h21 with g[t] <= -0.5 (more events)", legs="neg", gmin=0.5,
      H=21, vs_all=True)  # fmt: skip
_reg4("neg_oc_h21", "As __neg_h21 on any non-LIST CORP article in the OVN slot (any number of "
      "tickers)", ev="oc", legs="neg", H=21, vs_all=True)  # fmt: skip
_reg4("neg_1530_h21", "As __neg_1530_h10 held 21 sessions", legs="neg", x="1530", H=21,
      vs_all=True)  # fmt: skip
_reg4("neg_one_h21", "As __neg_h21 with -1 on every event (the gap's size ignored)",
      legs="neg", x="one", H=21, vs_all=True)  # fmt: skip
_reg4("pos_one_h21", "Contrast for __neg_one_h21: -1 on every name that gapped UP >= 1 sigma on "
      "a focused hard OVN article, held 21, against every other name at 0 (if this earns as "
      "much, the gap's sign adds nothing to shorting the news names)", legs="pos", x="one",
      H=21, vs_all=True)  # fmt: skip
_reg4("ctrl_hard_short_h21", "Control: as __ctrl_hard_short held 21 sessions", gmin=0.0,
      x="one", H=21, vs_all=True)  # fmt: skip
_reg4("ctrl_neg_nonews_h21", "Contrast for __neg_h21: the same score on gaps of g <= -1 with no "
      "article of any kind known by 15:30 of t, against every other name at 0", ev="nonews",
      legs="neg", H=21, vs_all=True)  # fmt: skip
_reg4("ctrl_neg_all_h21", "Control for __neg_h21: every name with g <= -1, news or not, held "
      "21, against every other name at 0", ev="all", legs="neg", H=21, vs_all=True)  # fmt: skip


# ---- batch 5: the PRE-slot bad-gap short (best of batch 4) against its controls; the gap's
# sign within the news names; NW2's 15:30 tail continuation restricted to overnight news
_reg4("neg_ah_h21", "As __neg_h21 with the article after the close of t-1 only (AH slot: the "
      "complement of __neg_pre_h21)", ev="ahfc", legs="neg", H=21, vs_all=True)  # fmt: skip
_reg4("neg_pre_h10", "As __neg_pre_h21 held 10 sessions (short hold)", ev="prefc", legs="neg",
      H=10, vs_all=True)  # fmt: skip
_reg4("neg_pre_h42", "As __neg_pre_h21 held 42 sessions (long hold)", ev="prefc", legs="neg",
      H=42, vs_all=True)  # fmt: skip
_reg4("neg_pre_g05_h21", "As __neg_pre_h21 with g[t] <= -0.5", ev="prefc", legs="neg",
      gmin=0.5, H=21, vs_all=True)  # fmt: skip
_reg4("ctrl_pre_short_h21", "Control for __neg_pre_h21: -1 on every name with a focused hard "
      "article in the PRE slot (not earnings), whatever its gap, held 21, against every other "
      "name at 0 (is it the slot or the gap?)", ev="prefc", gmin=0.0, x="one", H=21,
      vs_all=True)  # fmt: skip
_reg4("hn_neg_h21", "Within every name with a focused hard OVN article (not earnings), any gap: "
      "min(g[t], 0) held 21 sessions, gated (the bad-gap names against the other news names)",
      gmin=0.0, x="gneg", H=21)  # fmt: skip
_reg4("ox_1530_z2_h5", "NW2's main on overnight news only: a non-LIST article of any channel in "
      "the OVN slot (not earnings) and |z1530[t]| >= 2; z1530[t] at row t, then the full-day "
      "z[t] held to t+4, gated", ev="ox", gmin=0.0, zsel=2.0, x="1530", H=5)  # fmt: skip
_reg4("dayonly_1530_z2_h5", "Contrast for __ox_1530_z2_h5: the article came only after the open "
      "(a non-LIST article known by 15:30 of t, none in the OVN slot)", ev="dayonly", gmin=0.0,
      zsel=2.0, x="1530", H=5)  # fmt: skip


# =========================================================================== NW7
# NW7 ``large_move_no_news_reversal``: a shock above 2.5 standard deviations with no article
# before, on or after it is not information and reverses over two to four weeks; a movers-list
# mention alone adds attention to a move with no cause. Report:
# docs/alpha_research/reports/news/NW7.md. Data, windows, LIST rule, z and z1530 as NW1/NW2.
# Every score is built on the decision row t = k+1 of a move on session k; at 15:30 of t the
# R-windows of k-1 and k (published up to the close of k) and the K-window of t (published from
# 15:30 of k to 15:30 of t) are all public. Catalogue event: |z[k]| >= 2.5, no non-LIST article
# in the R-windows of k-1 and k, none in the K-window of k+1 (LIST articles allowed). x = -z[k],
# DECAY(x, k+1, H): x (1 - a/H) on rows k+1+a, a < H; a newer event of a name replaces the
# older one; an article after k+1 does not end the position (the event is point in time).
# Names with no live event get 0 (gated); sessions with fewer than 30 live names are NaN.
# ``__1530*`` enter on the move's own day k at 15:30: the move is z1530[k], "no news" is checked
# on what is public then (R-window of k-1, K-window of k), and the rest of the catalogue's check
# (the K-window of k+1, which holds the 15:30-16:00 articles of k) is applied at row k+1 as an
# exit.

D7 = "NW7"
H7 = "weeks"
B7 = "r2_nw7_large_move_no_news_reversal"


def _nw7_mask(c: Ctx, ev: str, zmin: float, zmax: float | None = None):
    """Events at the decision row t = k+1 for the move of session k: returns (mask, z[k] at
    row t). ``ev``: "nonews" (catalogue: no non-LIST article in the R-windows of k-1 and k nor
    in the K-window of t), "listonly" (the same with a LIST article in the R-window of k:
    variant b), "nolist" (the same with no LIST article in the R-window of k either), "quiet5"
    (catalogue, and no non-LIST article in the R-windows of k-6 .. k-2), "news" (a non-LIST
    article in the R-window of k: the contrast), "hardf" (a focused CORP article in the
    R-window of k, not earnings: variant e) or "all" (every name: the tail control)."""
    z1 = _d1(_z(c))
    rx = _rx(c)
    m = np.isfinite(z1) & (np.abs(z1) >= zmin)
    if zmax is not None:
        m &= np.abs(z1) < zmax
    quiet = (_d1(rx) == 0) & (_d1(_d1(rx)) == 0) & (_kx(c) == 0)
    if ev == "nonews":
        m &= quiet
    elif ev == "listonly":
        m &= quiet & (_d1(_rl(c)) >= 1)
    elif ev == "nolist":
        m &= quiet & (_d1(_rl(c)) == 0)
    elif ev == "quiet5":
        busy = ops.ts_sum((rx >= 1).astype(np.float32), 5, 1)
        m &= quiet & (ops.delay(busy, 3) == 0)
    elif ev == "news":
        m &= _d1(rx) >= 1
    elif ev == "hardf":
        m &= (_d1(_rfc(c)) >= 1) & ~_d1(_ernx(c))
    return m, z1


def _nw7(c: Ctx, *, ev: str = "nonews", zmin: float = 2.5, zmax: float | None = None,
         H: int = 10, x: str = "z", legs: str = "both", small: bool | None = None,
         sign: float = -1.0, shape: str = "decay", vs_all: bool = False,
         floor: int = MIN_LIVE, av: tuple[float, float] | None = None) -> np.ndarray:  # fmt: skip
    """NW7 score: events of ``_nw7_mask`` placed from the decision row t = k+1 for H rows.
    ``x``: "z" (sign x z[k]; catalogue), "sign" (sign x sign(z[k])) or "x1530" (sign x (z[k]
    + z1530[k+1]): the move through 15:30 of the decision day). ``sign`` -1 fades, +1 follows.
    ``legs`` "up" / "dn": one sign of z[k]. ``small``: size half at the close of k. ``shape``
    "decay" (catalogue DECAY) or "hold". ``vs_all``: ungated book (``_vs_all``). ``av``: (lo,
    hi) bounds on the dollar volume of k over its 63-session mean (volume without news)."""
    m, z1 = _nw7_mask(c, ev, zmin, zmax)
    if av is not None:
        a = _d1(_av(c))
        m &= (a >= av[0]) & (a < av[1])
    if legs == "up":
        m &= z1 > 0
    elif legs == "dn":
        m &= z1 < 0
    if small is not None:
        sm = _small(c)
        m &= sm if small else ~sm
    if x == "z":
        v = z1
    elif x == "sign":
        v = np.sign(z1).astype(np.float32)
    else:
        v = (z1 + _z1530(c)).astype(np.float32)
    s = _min_live(c, _events(np.float32(sign) * v, m, H, start=0, shape=shape), floor)
    return _vs_all(c, s) if vs_all else s


def _nw7_1530(c: Ctx, *, ev: str = "nonews", zmin: float = 2.5, H: int = 10,
              exit_news: bool = True, legs: str = "both", shape: str = "decay",
              vs_all: bool = False) -> np.ndarray:  # fmt: skip
    """[1530] entered on the move's own day k: event at row k when |z1530[k]| >= zmin and
    (``ev`` "nonews") no non-LIST article in the R-window of k-1 nor known by 15:30 of k; row k
    scores -z1530[k], rows k+1 .. k+H-1 score -z[k] (1 - a/H). ``exit_news``: the position
    ends at row k+1 if a non-LIST article is in the K-window of k+1 (known at 15:30 of k+1),
    which completes the catalogue's check. ``legs`` "up" / "dn": one sign of z1530[k].
    ``shape`` "hold": -z[k] flat on rows k+1 .. k+H-1. ``vs_all``: ungated book."""
    z15 = _z1530(c)
    m = np.isfinite(z15) & (np.abs(z15) >= zmin)
    if legs == "up":
        m &= z15 > 0
    elif legs == "dn":
        m &= z15 < 0
    if ev == "nonews":
        m &= (_d1(_rx(c)) == 0) & (_kx(c) == 0)
    today = np.where(m, -z15, np.float32(np.nan))
    ml = _d1(m)
    if exit_news:
        ml &= _kx(c) == 0
    w = (H - 1) / np.float32(H) if shape == "decay" else np.float32(1.0)
    later = _events(-_d1(_z(c)), ml, H - 1, start=0, shape=shape) * w
    s = _min_live(c, np.where(np.isfinite(today), today, later).astype(np.float32))
    return _vs_all(c, s) if vs_all else s


def _reg7(suffix: str, desc: str, *, fn=None, scale: str = "rank", transform: str = "z", **kw):
    name = B7 + (f"__{suffix}" if suffix else "")
    g = fn or _nw7
    gated = not kw.get("vs_all", False)

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D7, desc, horizon=H7, scale=scale, transform=transform, gated=gated)(f)


# ---- batch 1: the catalogue's variants (a)-(e), the controls, the 15:30 entries
_reg7("", "Minus z[k] (industry-adjusted move of session k over sigma63) where |z[k]| >= 2.5 "
      "and no non-LIST article is in the close-to-close windows of k-1 and k nor known by 15:30 "
      "of k+1; decayed linearly over rows k+1 .. k+10 (catalogue variant a), standardised "
      "among live event names")  # fmt: skip
_reg7("listonly", "As main where the only coverage of k is a LIST article (movers list or 6+ "
      "tickers; variant b)", ev="listonly")  # fmt: skip
_reg7("nolist", "As main with no LIST article on k either (complement of variant b)",
      ev="nolist")  # fmt: skip
_reg7("z2", "As main with |z[k]| >= 2 (variant c)", zmin=2.0)
_reg7("z3", "As main with |z[k]| >= 3 (variant c)", zmin=3.0)
_reg7("h5", "As main, decayed over 5 sessions (variant d)", H=5)
_reg7("h21", "As main, decayed over 21 sessions (variant d)", H=21)
_reg7("e_hardf", "Contrast leg (variant e): +z[k] (follow the move) where |z[k]| >= 2.5 and k "
      "had a focused hard corporate article (one-ticker non-LIST CORP), not earnings; decayed "
      "over k+1 .. k+10", ev="hardf", sign=1.0)  # fmt: skip
_reg7("ctrl_all", "Control (tail reversal): minus z[k] on every name with |z[k]| >= 2.5, news "
      "or not, decayed over k+1 .. k+10", ev="all")  # fmt: skip
_reg7("ctrl_news", "Contrast: minus z[k] where |z[k]| >= 2.5 and k had a non-LIST article "
      "(the thesis says these revert less), decayed over k+1 .. k+10", ev="news")  # fmt: skip
_reg7("1530", "[1530] entered on the move's day: |z1530[k]| >= 2.5, no non-LIST article in the "
      "close-to-close window of k-1 nor known by 15:30 of k; -z1530[k] at row k, then -z[k] "
      "decayed to k+9, ended at k+1 if a non-LIST article is known by 15:30 of k+1",
      fn=_nw7_1530)  # fmt: skip
_reg7("x1530", "As main scoring minus (z[k] + z1530[k+1]): the move through 15:30 of the "
      "decision day, so a continuation on k+1 is faded too", x="x1530")  # fmt: skip


# ---- batch 2: the dollar book loses at h0 where the event study reverts (sigma units): the up
# leg carries the reversal, out to k+63; the long side (crashed names) and the largest weights
# lose. One-signed books traded against the market; equal and risk-equalised weights.
_reg7("up_h21", "Up leg only: minus z[k] of no-news moves with z[k] >= 2.5, decayed over 21 "
      "sessions, against every other universe name at 0 (a short of the unexplained spikes)",
      legs="up", H=21, vs_all=True)  # fmt: skip
_reg7("dn_h21", "Down leg only: minus z[k] of no-news moves with z[k] <= -2.5, decayed over 21 "
      "sessions, against every other name at 0 (a long of the unexplained drops)", legs="dn",
      H=21, vs_all=True)  # fmt: skip
_reg7("ctrl_all_up_h21", "Control for __up_h21: every name with z[k] >= 2.5, news or not, "
      "decayed over 21, against every other name at 0", ev="all", legs="up", H=21,
      vs_all=True)  # fmt: skip
_reg7("up_hold42", "Up leg held flat for 42 sessions (the event study's up-move reversal runs "
      "through k+63), against every other name at 0", legs="up", H=42, shape="hold",
      vs_all=True)  # fmt: skip
_reg7("sign", "As main with x = -sign(z[k]) (equal weights: the z transform puts the book on "
      "the largest moves)", x="sign")  # fmt: skip
_reg7("rank", "As main with the rank transform among live event names", transform="rank")
_reg7("vol", "As main sized by inverse volatility (scale = vol)", scale="vol")
_reg7("z2_h21", "As main with |z[k]| >= 2, decayed over 21 sessions", zmin=2.0, H=21)


# ---- batch 3: both legs traded against the market (the gated book neutralises the event names
# among themselves, within industry, which leaves few pairs; the one-signed vs-all legs earn at
# h0); the up leg's horizon and its controls
_reg7("vsall", "Main score traded against the market: ungated, every other universe name scores "
      "0 (decayed over k+1 .. k+10)", vs_all=True)  # fmt: skip
_reg7("vsall_h21", "As __vsall, decayed over 21 sessions", H=21, vs_all=True)
_reg7("vsall_hold21", "As __vsall, held flat for 21 sessions (the event study's reversal runs "
      "through k+22 on both signs)", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg7("ctrl_all_vsall_h21", "Control for __vsall_h21: every name with |z[k]| >= 2.5, news or "
      "not, against every other name at 0", ev="all", H=21, vs_all=True)  # fmt: skip
_reg7("ctrl_news_vsall_h21", "Contrast for __vsall_h21: names with a non-LIST article on k, "
      "against every other name at 0", ev="news", H=21, vs_all=True)  # fmt: skip
_reg7("up_h10", "Up leg decayed over 10 sessions (the catalogue's horizon), against every other "
      "name at 0", legs="up", vs_all=True)  # fmt: skip
_reg7("up_hold21", "Up leg held flat for 21 sessions, against every other name at 0",
      legs="up", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg7("ctrl_all_up_hold42", "Control for __up_hold42: every name with z[k] >= 2.5, news or not, "
      "held 42, against every other name at 0", ev="all", legs="up", H=42, shape="hold",
      vs_all=True)  # fmt: skip
_reg7("ctrl_news_up_hold42", "Contrast for __up_hold42: up moves (z[k] >= 2.5) with a non-LIST "
      "article on k, held 42, against every other name at 0", ev="news", legs="up", H=42,
      shape="hold", vs_all=True)  # fmt: skip


# ---- batch 4: the movers-list variant (b) and the size halves in the readable vs-all book;
# volume without news (PS42's bar reading of information); the up leg's threshold and horizon
_reg7("listonly_vsall_h21", "Variant b against the market: LIST-only no-news moves (|z[k]| >= "
      "2.5), minus z[k] decayed over 21 sessions, every other name at 0", ev="listonly", H=21,
      vs_all=True)  # fmt: skip
_reg7("vsall_hold21_small", "__vsall_hold21 in the small half (market-cap rank > 1,000)",
      H=21, shape="hold", vs_all=True, small=True)  # fmt: skip
_reg7("vsall_hold21_large", "__vsall_hold21 in the large half (market-cap rank <= 1,000)",
      H=21, shape="hold", vs_all=True, small=False)  # fmt: skip
_reg7("vsall_hold21_hiav", "__vsall_hold21 where dollar volume of k is at least 1.5x its "
      "63-session mean (heavy volume without news: PS42 reads these as information)",
      H=21, shape="hold", vs_all=True, av=(1.5, np.inf))  # fmt: skip
_reg7("vsall_hold21_loav", "__vsall_hold21 where dollar volume of k is below 1.5x its "
      "63-session mean", H=21, shape="hold", vs_all=True, av=(0.0, 1.5))  # fmt: skip
_reg7("up_z2_hold42", "__up_hold42 with z[k] >= 2", zmin=2.0, legs="up", H=42, shape="hold",
      vs_all=True)  # fmt: skip
_reg7("up_z3_hold42", "__up_hold42 with z[k] >= 3", zmin=3.0, legs="up", H=42, shape="hold",
      vs_all=True)  # fmt: skip
_reg7("up_hold63", "Up leg held flat for 63 sessions (the event study's up-move reversal is "
      "still running over k+43 .. k+63)", legs="up", H=63, shape="hold", vs_all=True)  # fmt: skip


# ---- batch 5: around the up leg held 42 (size halves, movers-list only, entered on the move's
# own day at 15:30: the event study shows no next-day continuation for no-news up moves)
_reg7("up_hold42_small", "__up_hold42 in the small half (market-cap rank > 1,000)", legs="up",
      H=42, shape="hold", vs_all=True, small=True)  # fmt: skip
_reg7("up_hold42_large", "__up_hold42 in the large half (market-cap rank <= 1,000)", legs="up",
      H=42, shape="hold", vs_all=True, small=False)  # fmt: skip
_reg7("up_listonly_hold42", "__up_hold42 on LIST-only up moves (a movers-list or 6+ ticker "
      "article and no other coverage: variant b)", ev="listonly", legs="up", H=42,
      shape="hold", vs_all=True)  # fmt: skip
_reg7("up_1530_hold42", "[1530] up leg entered on the move's day: z1530[k] >= 2.5, no non-LIST "
      "article in the close-to-close window of k-1 nor known by 15:30 of k; -z1530[k] at row k, "
      "then -z[k] held to k+41 against every other name at 0, ended at k+1 if a non-LIST "
      "article is known by 15:30 of k+1", fn=_nw7_1530, legs="up", H=42, shape="hold",
      vs_all=True)  # fmt: skip


# =========================================================================== NW8
# NW8 ``soft_news_reversal``: trading ideas, option alerts and general commentary draw attention
# but carry no new fact, so a move on a day whose only articles are of this kind is
# attention-driven and reverts, perhaps more than a move with no article at all. Report:
# docs/alpha_research/reports/news/NW8.md. Data, windows, LIST rule, share-class spread, z and
# z1530 as NW1/NW2 (above); channel labels only, no text.
# Flags of session k (R-window: published from the close of k-1 to the close of k, the window of
# the close-to-close return z[k]; public by 15:30 of k+1), among non-LIST articles:
# - SOFTONLY[k]: at least one non-LIST article, none with a CORP channel, none with an analyst
#   (ANA) channel. Rumours, short sellers, insider trades, hedge funds and IPO items are neither
#   CORP nor ANA, so they count as soft (catalogue N4); ``strict`` drops days with any of them.
# - PROMO (variant b): SOFTONLY and every non-LIST article carries a PROMO channel (trading
#   ideas, long ideas, penny stocks, small cap, options).
# - ANAONLY (variant c): at least one non-LIST article, every one an analyst item.
# - NONEWS: no non-LIST and no LIST article (NW1's flag, the doubt test's comparison).
# Every score is built on the decision row t = k+1 (traded at the close of k+1, so the first
# return it earns is that of k+2): x = -z[k], DECAY(x, k+1, H) = x (1 - a/H) on rows k+1+a,
# a < H; a newer event of a name replaces the older one. Gated books: live names standardised
# among themselves, others 0; vs-all books (``_vs_all``): every other universe name at 0.
# Sessions with fewer than 30 live names are NaN for every name.
# ``__1530*``: the event is read on day t itself at 15:30: a non-LIST article known by 15:30 of
# t (K-window: published from 15:30 of t-1 to 15:30 of t), none of them CORP or ANA, and the move
# is z1530[t] (close t-1 -> 15:30 of t); row t scores -z1530[t], rows t+1 .. t+H-1 score -z[t]
# decayed, and only if the full R-window of t (known at 15:30 of t+1) is SOFTONLY too.

D8 = "NW8"
H8 = "days"
B8 = "r2_nw8_soft_news_reversal"
_PROMO = ("trading ideas", "long ideas", "penny stocks", "small cap", "options")
_NAMED = ("rumors", "short sellers", "short ideas", "insider trades", "hedge funds", "ipos")


def _nw8_links(c: Ctx):
    """``_nw_links`` plus two article flags from the channel labels: ``promo`` (a PROMO
    channel) and ``named`` (a rumour, short-seller, insider, hedge-fund or IPO channel)."""
    import datetime as dt

    import polars as pl

    from veyra import config

    key = "nw8_links"
    if key in c._cache:
        return c._cache[key]
    dts = c.p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
    lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
    L = _nw_links(c)
    ch = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select(
            "id",
            pl.col("channels").list.eval(pl.element().is_in(list(_PROMO))).list.any().alias("promo"),
            pl.col("channels").list.eval(pl.element().is_in(list(_NAMED))).list.any().alias("named"),
        )
        .collect()
        .unique("id", keep="first")
    )  # fmt: skip
    L = L.join(ch, on="id", how="left").with_columns(
        pl.col("promo").fill_null(False), pl.col("named").fill_null(False)
    )
    c._cache[key] = L
    return L


def _count8(c: Ctx, key: str, window: str, expr) -> np.ndarray:
    """(T, N) number of ``_nw8_links`` articles matching ``expr`` at their ``window`` row ("kr"
    or "rr"), as a ``ctx.get`` array under ``key`` (seedable in a leak test)."""

    def f():
        L = _nw8_links(c).filter(expr)
        r, k = L[window].to_numpy(), L["col"].to_numpy()
        ok = (r >= 0) & (r < c.p.T)
        out = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(out, (r[ok], k[ok]), np.float32(1.0))
        return out

    return c.get(key, f)


def _c8(c: Ctx, what: str) -> np.ndarray:
    """NW8 counts of non-LIST articles. R-window (event rows: delay to use): "ra" analyst
    items, "rnp" items without a PROMO channel, "rnm" rumour / short / insider / hedge-fund /
    IPO items. K-window (known by 15:30 of row t): "ka" analyst items, "knm" the named items."""
    import polars as pl

    nl = ~pl.col("lst")
    win, expr = {
        "ra": ("rr", nl & pl.col("ana")), "rnp": ("rr", nl & ~pl.col("promo")),
        "rnm": ("rr", nl & pl.col("named")), "ka": ("kr", nl & pl.col("ana")),
        "knm": ("kr", nl & pl.col("named")),
    }[what]  # fmt: skip
    return _count8(c, f"r2nw8_{what}", win, expr)


def _nw8_ev(c: Ctx, ev: str) -> np.ndarray:
    """Day flags of session k at row k (event rows). ``ev``: "soft" (SOFTONLY), "strict"
    (SOFTONLY with no named item), "promo" (SOFTONLY, every non-LIST article PROMO), "softnp"
    (SOFTONLY with a non-PROMO article: the complement of "promo"), "anaonly" (ANAONLY),
    "mixed" (an analyst item and a soft item, no CORP), "nonews" (NONEWS), "listonly" (LIST
    articles only), "softlist" (SOFTONLY or LIST-only: something written, nothing hard or
    analyst), "hard" (a non-LIST CORP article), "news" (any non-LIST article), "all"."""
    rx = _rx(c)
    if ev == "all":
        return np.ones(rx.shape, dtype=bool)
    if ev == "nonews":
        return _nonews_r(c)
    if ev == "listonly":
        return (rx == 0) & (_rl(c) >= 1)
    if ev == "softlist":
        return _nw8_ev(c, "soft") | _nw8_ev(c, "listonly")
    if ev == "news":
        return rx >= 1
    if ev == "hard":
        return _rc(c) >= 1
    if ev == "anaonly":
        return (rx >= 1) & (_r_ana_only(c) == 0)
    if ev == "mixed":
        return (_rc(c) == 0) & (_c8(c, "ra") >= 1) & (_r_ana_only(c) >= 1)
    soft = (rx >= 1) & (_rc(c) == 0) & (_c8(c, "ra") == 0)
    if ev == "strict":
        return soft & (_c8(c, "rnm") == 0)
    if ev == "promo":
        return soft & (_c8(c, "rnp") == 0)
    if ev == "softnp":
        return soft & (_c8(c, "rnp") >= 1)
    return soft


def _nw8(c: Ctx, *, ev: str = "soft", zmin: float = 1.0, zmax: float | None = None, H: int = 5,
         shape: str = "decay", x: str = "z", legs: str = "both", small: bool | None = None,
         vs_all: bool = False, sign: float = -1.0, noern: bool = False, kquiet: bool = False,
         floor: int = MIN_LIVE, av: tuple[float, float] | None = None) -> np.ndarray:  # fmt: skip
    """NW8 score on the decision row t = k+1 for the move of session k, placed for H rows.
    ``ev``: day flag of k (``_nw8_ev``). ``zmin`` / ``zmax``: bounds on |z[k]|. ``x``: "z"
    (sign x z[k]; catalogue), "sign" (sign x sign z[k]), "nx" (sign x z[k] x log2(1 + nx[k]):
    more chatter, more weight; variant e), "x1530" (sign x (z[k] + z1530[k+1]): the move
    through 15:30 of the decision day, so a continuation on k+1 is faded too), "one" (-1 on
    every event: the short-the-names control), "plus" (+1 on every event: the long-the-names
    control). ``legs`` "up" / "dn": one sign of z[k]. ``small``: size half at the close of k.
    ``noern``: no NARROW earnings article on k-1 either. ``kquiet``: no non-LIST CORP article
    known by 15:30 of k+1 (no hard story arrived after the move). ``shape`` "decay" / "hold".
    ``av``: (lo, hi) bounds on the dollar volume of k over its 63-session mean."""
    z1 = _d1(_z(c))
    m = _d1(_nw8_ev(c, ev)) & np.isfinite(z1) & (np.abs(z1) >= zmin)
    if av is not None:
        a = _d1(_av(c))
        m &= (a >= av[0]) & (a < av[1])
    if zmax is not None:
        m &= np.abs(z1) < zmax
    if legs == "up":
        m &= z1 > 0
    elif legs == "dn":
        m &= z1 < 0
    if small is not None:
        sm = _small(c)
        m &= sm if small else ~sm
    if noern:
        m &= ~_d1(_ernx(c))
    if kquiet:
        m &= _kc(c) == 0
    if x == "z":
        v = z1
    elif x == "sign":
        v = np.sign(z1).astype(np.float32)
    elif x == "nx":
        v = (z1 * np.log2(1.0 + _d1(_rx(c)))).astype(np.float32)
    elif x == "x1530":
        v = (z1 + _z1530(c)).astype(np.float32)
    elif x == "plus":
        v = np.full_like(z1, 1.0 / sign)
    else:
        v = np.full_like(z1, -1.0 / sign)
    s = _min_live(c, _events(np.float32(sign) * v, m, H, start=0, shape=shape), floor)
    return _vs_all(c, s) if vs_all else s


def _nw8_1530(c: Ctx, *, ev: str = "soft", zmin: float = 1.0, H: int = 5, confirm: bool = True,
              legs: str = "both", vs_all: bool = False) -> np.ndarray:  # fmt: skip
    """[1530] event at row t on what is public at 15:30 of t: ``ev`` "soft" (a non-LIST article
    known by 15:30 of t, none CORP or ANA), "nonews" (no article of any kind known: the
    contrast) or "all"; |z1530[t]| >= zmin. Row t scores -z1530[t]; rows t+1 .. t+H-1 score
    -z[t] (1 - a/H). ``confirm``: the later rows need the full R-window of t to be SOFTONLY
    ("soft") or NONEWS ("nonews"), known at 15:30 of t+1."""
    z15 = _z1530(c)
    m = np.isfinite(z15) & (np.abs(z15) >= zmin)
    if legs == "up":
        m &= z15 > 0
    elif legs == "dn":
        m &= z15 < 0
    if ev == "soft":
        m &= (_kx(c) >= 1) & (_kc(c) == 0) & (_c8(c, "ka") == 0)
    elif ev == "nonews":
        m &= _quiet_k(c, lists=True)
    today = np.where(m, -z15, np.float32(np.nan))
    ml = _d1(m)
    if confirm and ev != "all":
        ml &= _d1(_nw8_ev(c, ev))
    later = _events(-_d1(_z(c)), ml, H - 1, start=0, shape="decay") * ((H - 1) / np.float32(H))
    s = _min_live(c, np.where(np.isfinite(today), today, later).astype(np.float32))
    return _vs_all(c, s) if vs_all else s


def _reg8(suffix: str, desc: str, *, fn=None, scale: str = "rank", transform: str = "z", **kw):
    name = B8 + (f"__{suffix}" if suffix else "")
    g = fn or _nw8
    gated = not kw.get("vs_all", False) and g.__name__ != "_nw8_att"  # __att*: dense score

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D8, desc, horizon=H8, scale=scale, transform=transform, gated=gated)(f)


# ---- batch 1: the catalogue's variants (a)-(e), the doubt-test controls in the same book, the
# book shapes (gated vs against the market, one leg at a time), the 15:30 entry
_reg8("", "Minus z[k] (industry-adjusted move of session k over sigma63) where k was SOFTONLY (a "
      "non-LIST article in its close-to-close window, none with a hard corporate or analyst "
      "channel) and |z[k]| >= 1; decayed linearly over rows k+1 .. k+5 (catalogue variant a), "
      "standardised among live event names")  # fmt: skip
_reg8("promo", "As main where every non-LIST article of k carries a promotional channel (trading "
      "ideas, long ideas, penny stocks, small cap, options; variant b)", ev="promo")  # fmt: skip
_reg8("anaonly", "Variant c: minus z[k] where every non-LIST article of k is an analyst item "
      "(ANAONLY), |z[k]| >= 1, decayed over k+1 .. k+5 (a positive result means reversal)",
      ev="anaonly")  # fmt: skip
_reg8("h3", "As main, decayed over 3 sessions (variant d)", H=3)
_reg8("h10", "As main, decayed over 10 sessions (variant d)", H=10)
_reg8("nx", "As main weighted by the chatter (variant e): minus z[k] x log2(1 + number of "
      "non-LIST articles on k)", x="nx")  # fmt: skip
_reg8("strict", "As main with no rumour, short-seller, insider, hedge-fund or IPO item on k "
      "either (only commentary and promotional items)", ev="strict")  # fmt: skip
_reg8("ctrl_nonews", "Doubt-test contrast: the main's score on NONEWS days (no article of any "
      "kind on k), |z[k]| >= 1, decayed over 5", ev="nonews")  # fmt: skip
_reg8("ctrl_all", "Control (plain reversal): the main's score on every name with |z[k]| >= 1, "
      "news or not", ev="all")  # fmt: skip
_reg8("ctrl_hard", "Contrast: the main's score where k had a non-LIST hard corporate (CORP) "
      "article", ev="hard")  # fmt: skip
_reg8("vsall", "Main score traded against the market: ungated, every other universe name at 0",
      vs_all=True)  # fmt: skip
_reg8("up_vsall", "Up leg only: minus z[k] of SOFTONLY moves with z[k] >= 1, decayed over 5, "
      "against every other name at 0 (a short of the soft-news spikes)", legs="up",
      vs_all=True)  # fmt: skip
_reg8("dn_vsall", "Down leg only: minus z[k] of SOFTONLY moves with z[k] <= -1, decayed over 5, "
      "against every other name at 0 (a long of the soft-news drops)", legs="dn",
      vs_all=True)  # fmt: skip
_reg8("ctrl_nonews_vsall", "Contrast for __vsall: NONEWS moves, |z[k]| >= 1, against every other "
      "name at 0", ev="nonews", vs_all=True)  # fmt: skip
_reg8("ctrl_nonews_dn_vsall", "Contrast for __dn_vsall: NONEWS drops (z[k] <= -1), against every "
      "other name at 0", ev="nonews", legs="dn", vs_all=True)  # fmt: skip
_reg8("1530", "[1530] entered on the move's day: a non-LIST article known by 15:30 of t, none "
      "hard or analyst, |z1530[t]| >= 1; -z1530[t] at row t, then -z[t] decayed to t+4 if the "
      "full close-to-close window of t is SOFTONLY", fn=_nw8_1530)  # fmt: skip
_reg8("small", "As main in the small half (market-cap rank > 1,000 at the close of k)",
      small=True)  # fmt: skip
_reg8("large", "As main in the large half (market-cap rank <= 1,000)", small=False)


# ---- batch 2: the two-leg books are flat because soft-news rises continue while soft-news drops
# revert (event study: -0.06 sigma over k+2..6, -0.10 over k+2..22, two to three times the no-news
# drops); the down leg on its event-study horizon with its controls, the promotional up leg,
# post-earnings soft days, sizing
_reg8("dn_hold21_vsall", "Down leg held flat 21 sessions: minus z[k] of SOFTONLY drops (z[k] <= "
      "-1) on rows k+1 .. k+21, against every other name at 0 (the drop reverts through k+22)",
      legs="dn", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg8("dn_h10_vsall", "Down leg decayed over 10 sessions, against every other name at 0",
      legs="dn", H=10, vs_all=True)  # fmt: skip
_reg8("dn_f10_vsall", "As __dn_vsall (decayed over 5) live from 10 event names (the 30-name "
      "floor leaves the one-leg book live on a fifth of sessions)", legs="dn", vs_all=True,
      floor=10)  # fmt: skip
_reg8("ctrl_nonews_dn_hold21_vsall", "Contrast for __dn_hold21_vsall: NONEWS drops (z[k] <= -1), "
      "held 21, against every other name at 0", ev="nonews", legs="dn", H=21, shape="hold",
      vs_all=True)  # fmt: skip
_reg8("ctrl_all_dn_hold21_vsall", "Control for __dn_hold21_vsall: every drop z[k] <= -1, news or "
      "not, held 21, against every other name at 0", ev="all", legs="dn", H=21, shape="hold",
      vs_all=True)  # fmt: skip
_reg8("ctrl_soft_long_hold21_vsall", "Style control for the down leg: +1 on every SOFTONLY name, "
      "whatever its move, held 21, against every other name at 0 (is it the move or the soft "
      "coverage?)", zmin=0.0, x="plus", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg8("strict_dn_hold21_vsall", "__dn_hold21_vsall with no rumour, short-seller, insider, "
      "hedge-fund or IPO item on k", ev="strict", legs="dn", H=21, shape="hold",
      vs_all=True)  # fmt: skip
_reg8("dn_x1530_hold21_vsall", "__dn_hold21_vsall scoring minus (z[k] + z1530[k+1]): soft drops "
      "keep falling on k+1 (event study), so the further fall to 15:30 of k+1 is bought too",
      legs="dn", x="x1530", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg8("anaonly_dn_hold21_vsall", "Variant c on the down leg: ANAONLY drops (z[k] <= -1), held 21, "
      "against every other name at 0", ev="anaonly", legs="dn", H=21, shape="hold",
      vs_all=True)  # fmt: skip
_reg8("promo_up_h10_vsall", "Variant b on the up leg: minus z[k] of PROMO rises (z[k] >= 1; every "
      "non-LIST article promotional), decayed over 10, against every other name at 0, live from "
      "10 event names (event study: promotional rises revert over k+2..11)", ev="promo",
      legs="up", H=10, vs_all=True, floor=10)  # fmt: skip
_reg8("noern", "As main with no NARROW earnings article on k-1 either (soft days right after "
      "earnings carry the earnings drift)", noern=True)  # fmt: skip
_reg8("up_noern_vsall", "__up_vsall with no NARROW earnings article on k-1 (do the soft rises "
      "that continue follow earnings?)", legs="up", noern=True, vs_all=True)  # fmt: skip
_reg8("kquiet", "As main with no non-LIST CORP article known by 15:30 of k+1 (no hard story "
      "arrived after the soft day)", kquiet=True)  # fmt: skip
_reg8("rank", "As main with the rank transform (the z transform puts the book on the largest "
      "moves; soft moves of 2-3 sigma continue)", transform="rank")  # fmt: skip


def _nw8_att(c: Ctx, w: int = 3, soft_only: bool = False, use_att: bool = True,
             use_mat: bool = True) -> np.ndarray:  # fmt: skip
    """Channel version of the old ``dx_attention_no_materiality`` (which used LLM materiality and
    Wikipedia views): at row t, over the sessions t-w .. t-1 (R-windows, public by 15:30 of t),
    abn = log(1 + articles) - log(1 + w x their 60-session mean before the window); materiality
    of a session = 2 for a non-LIST CORP article, 1 for an analyst item, 0 otherwise (soft or no
    news), its maximum over the window ranked across names (quiet = 0.5 - rank). Names whose
    industry-adjusted return over the window is positive score -(rank(abn) + 1) x quiet; others 0.
    ``soft_only``: only names whose window holds a SOFTONLY session (and no CORP or analyst item).
    ``use_att`` False: the attention rank is replaced by its mean (0); ``use_mat`` False: quiet
    is replaced by its mean (0.5); both False is the plain "short the risers" control."""
    u = c.univ
    n = _d1(_rx(c))
    base = ops.delay(ops.ts_mean(n, 60, 40), w)
    abn = (np.log1p(ops.ts_sum(n, w, 1)) - np.log1p(w * base)).astype(np.float32)
    mat = np.where(_rc(c) >= 1, 2.0, np.where(_c8(c, "ra") >= 1, 1.0, 0.0)).astype(np.float32)
    mx = ops.ts_max(_d1(mat), w, 1)
    quiet = np.float32(0.5) - ops.cs_rank(mx, u & np.isfinite(mx))
    up = ops.ts_sum(_d1(_ar(c)), w, 1) > 0
    att = ops.cs_rank(abn, u & np.isfinite(abn))
    a = att if use_att else np.where(np.isfinite(att), np.float32(0.0), np.float32(np.nan))
    q = quiet if use_mat else np.where(np.isfinite(quiet), np.float32(0.5), np.float32(np.nan))
    s = np.where(up, -(a + np.float32(1.0)) * q, np.float32(0.0))
    ok = u & np.isfinite(att) & np.isfinite(quiet)
    if soft_only:
        sw = ops.ts_sum(_d1(_nw8_ev(c, "soft")).astype(np.float32), w, 1) >= 1
        s = np.where(sw & (mx == 0), s, np.float32(0.0))
    return np.where(ok, s, np.float32(np.nan)).astype(np.float32)


# ---- batch 3: soft-only moves revert less than no-news moves; the event study puts the reversal
# of "written about, nothing hard" days in LIST-only days (movers lists and wraps; -0.15 sigma over
# k+2..22) and in soft days on ordinary volume, and in 2020-21 for both; the channel version of
# the old LLM idea
_reg8("listonly", "Minus z[k] where the only coverage of k was a LIST article (a movers list, "
      "a wrap or a 6+ ticker item), |z[k]| >= 1, decayed over k+1 .. k+5, gated",
      ev="listonly")  # fmt: skip
_reg8("listonly_hold21_vsall", "Minus z[k] of LIST-only moves (|z[k]| >= 1) held flat 21 "
      "sessions, against every other name at 0 (event study: reverts through k+22)",
      ev="listonly", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg8("softlist", "Minus z[k] where k was SOFTONLY or LIST-only (written about, nothing hard or "
      "analyst), |z[k]| >= 1, decayed over k+1 .. k+5, gated", ev="softlist")  # fmt: skip
_reg8("softlist_hold21_vsall", "As __softlist held flat 21 sessions, against every other name "
      "at 0", ev="softlist", H=21, shape="hold", vs_all=True)  # fmt: skip
_reg8("ctrl_nonews_hold21_vsall", "Control for the hold-21 books: NONEWS moves (|z[k]| >= 1) "
      "held 21, against every other name at 0", ev="nonews", H=21, shape="hold",
      vs_all=True)  # fmt: skip
_reg8("ctrl_all_hold21_vsall", "Control for the hold-21 books: every move with |z[k]| >= 1, "
      "news or not, held 21, against every other name at 0", ev="all", H=21, shape="hold",
      vs_all=True)  # fmt: skip
_reg8("lowav", "As main on soft days with ordinary volume: dollar volume of k below 1.5x its "
      "63-session mean (event study: heavy-volume soft days continue)", av=(0.0, 1.5))  # fmt: skip
_reg8("up_f10_vsall", "__up_vsall live from 10 event names (read the soft-rise leg on most "
      "sessions; a negative result means soft rises continue)", legs="up", vs_all=True,
      floor=10)  # fmt: skip
_reg8("att", "Channel version of dx_attention_no_materiality over 3 sessions: after a positive "
      "industry-adjusted 3-session return, minus (rank of abnormal article count + 1) x (0.5 - "
      "rank of the highest channel materiality: 2 CORP, 1 analyst, 0 soft or none); 0 for other "
      "names", fn=_nw8_att, transform="rank")  # fmt: skip
_reg8("att_soft", "As __att, only names whose 3 sessions hold a SOFTONLY day and no CORP or "
      "analyst item (others 0)", fn=_nw8_att, soft_only=True, transform="rank")  # fmt: skip


# ---- batch 4: __att earns at h0 but correlates 0.85 with 5-day reversal; which part carries it
# (attention, channel materiality, or plain reversal of the 3-session risers) and its window
_reg8("att_w2", "As __att over 2 sessions", fn=_nw8_att, w=2, transform="rank")
_reg8("att_w6", "As __att over 6 sessions", fn=_nw8_att, w=6, transform="rank")
_reg8("att_nomat", "As __att without the channel materiality (quiet fixed at its mean): "
      "attention only", fn=_nw8_att, use_mat=False, transform="rank")  # fmt: skip
_reg8("att_noatt", "As __att without the attention rank (fixed at its mean): channel "
      "materiality only", fn=_nw8_att, use_att=False, transform="rank")  # fmt: skip
_reg8("ctrl_att_up", "Control for __att: -1 on every name with a positive industry-adjusted "
      "3-session return, 0 otherwise (plain short of the risers, no news input)", fn=_nw8_att,
      use_att=False, use_mat=False, transform="rank")  # fmt: skip


# =========================================================================== NW19
# NW19 ``news_day_momentum``: the part of a stock's past-year return earned on news days is
# information still being absorbed and continues; the part earned on no-news days is price
# pressure and does not. Report: docs/alpha_research/reports/news/NW19.md.
#
# Day flags of session j use the R-window of j (articles published up to the close of j, NW1's
# links; ``id_lag_days`` > 7 dropped), the same convention as NW2-NW8:
# - NEWS[j]: a non-LIST article; NONEWS[j]: no article of any kind; HARD[j]: a non-LIST CORP
#   article; ERNX[j]: a NARROW earnings article on j or j-1.
# - The formation window is rows t-252 .. t-22 (231 sessions; ``w``/``skip`` change it), so every
#   flag and return in it is public long before the decision at 15:30 of t.
# NMOM = sum of ar[j] (industry-adjusted return, ``ret_suspect`` dropped) over NEWS, non-ERNX
# days of the window; QMOM = the same over NONEWS days. Score = z(NMOM) - z(QMOM), each
# z-scored across names within its size half (market-cap rank <= / > 1,000 at the close of
# t-1). Names need 10+ NMOM days and 150+ sessions with a return in the window; others NaN.

D19 = "NW19"
H19 = "1-3 months"
B19 = "r2_nw19_news_day_momentum"


def _nw19_day(c: Ctx, kind: str) -> np.ndarray:
    """Flags of session j at row j (event rows). ``kind``: "news" (NEWS, not ERNX: the
    catalogue's NMOM days), "newsern" (NEWS or ERNX: earnings days added), "hard" (HARD, not
    ERNX), "nonews" (NONEWS), "ern" (ERNX), "all"; "ana" (ANAONLY), "soft" (SOFTONLY) and
    "listonly" (LIST articles only), each not ERNX (NW8's flags); "big" (|z[j]| >= 1.5) and
    "calm" (|z[j]| < 1.5), no news input; "attn" (an attention day: a news day with no CORP
    article, or a LIST-only day; not ERNX) and "info" (NONEWS, or HARD not ERNX). "a&b": both."""
    if "&" in kind:
        a, b = kind.split("&")
        return _nw19_day(c, a) & _nw19_day(c, b)
    if kind == "all":
        return np.ones(c.p.ret.shape, dtype=bool)
    if kind == "attn":
        rx = _rx(c)
        return (((rx >= 1) & (_rc(c) == 0)) | ((rx == 0) & (_rl(c) >= 1))) & ~_ernx(c)
    if kind == "info":
        return _nonews_r(c) | ((_rc(c) >= 1) & ~_ernx(c))
    if kind in ("big", "calm"):
        z = _z(c)
        return np.abs(z) >= 1.5 if kind == "big" else np.abs(z) < 1.5
    if kind in ("ana", "soft", "listonly"):
        return _nw8_ev(c, "anaonly" if kind == "ana" else kind) & ~_ernx(c)
    if kind == "all":
        return np.ones(c.p.ret.shape, dtype=bool)
    if kind == "nonews":
        return _nonews_r(c)
    if kind == "ern":
        return _ernx(c)
    if kind == "newsern":
        return (_rx(c) >= 1) | _ernx(c)
    if kind == "hard":
        return (_rc(c) >= 1) & ~_ernx(c)
    return (_rx(c) >= 1) & ~_ernx(c)


def _nw19_sum(c: Ctx, kind: str, w: int = 231, skip: int = 22, x: str = "ar") -> np.ndarray:
    """Sum of ``x`` ("ar"; "z": ar over sigma63, clipped; "sgn": the sign of ar) over the
    ``kind`` days among rows t-skip-w+1 .. t-skip, at row t."""

    def f():
        a = _ar(c) if x == "ar" else _z(c) if x == "z" else np.sign(_ar(c))
        v = np.where(_nw19_day(c, kind), a, np.where(np.isfinite(a), np.float32(0.0), np.nan))
        return ops.delay(ops.ts_sum(v.astype(np.float32), w, 1), skip)

    return c.get(f"r2nw19_s_{kind}_{w}_{skip}_{x}", f)


def _nw19_cnt(c: Ctx, kind: str, w: int = 231, skip: int = 22) -> np.ndarray:
    """Number of ``kind`` days with a return among rows t-skip-w+1 .. t-skip, at row t."""

    def f():
        v = (_nw19_day(c, kind) & np.isfinite(_ar(c))).astype(np.float32)
        return ops.delay(ops.ts_sum(v, w, 1), skip)

    return c.get(f"r2nw19_n_{kind}_{w}_{skip}", f)


def _hz(c: Ctx, x: np.ndarray, ok: np.ndarray) -> np.ndarray:
    """Cross-sectional z-score (clipped at 4) of ``x`` within each size half, over ``ok``."""
    sm = _small(c)
    m = ok & np.isfinite(x)
    a, b = ops.cs_zscore(x, m & sm), ops.cs_zscore(x, m & ~sm)
    return np.where(m & sm, a, np.where(m & ~sm, b, np.float32(np.nan))).astype(np.float32)


def _nw19(c: Ctx, *, form: str = "diff", nk: str = "news", w: int = 231, skip: int = 22,
          x: str = "ar", nmin: int = 10, share: tuple[float, float] | None = None,
          small: bool | None = None, qk: str = "nonews", okk: str | None = None,
          sign: float = 1.0, split: float | None = None,
          covq: float | None = None) -> np.ndarray:  # fmt: skip
    """NW19 score at row t. ``form``: "diff" (z(NMOM) - z(QMOM), catalogue), "n" (z(NMOM)),
    "negq" (-z(QMOM)), "tstat" (each sum over sigma x sqrt(its day count): the mean return per
    day in t units, so the number of news days does not set the size), "vsrest" (z(NMOM) -
    z(CAR - NMOM): news days against every other day), "nresid" (z(NMOM) residualised on z(CAR)
    within the size half), "mom" (z(CAR): the 12-1 momentum control on the same names and
    window), "cov" (z of the share of NMOM days: the coverage control), "rev21" (-z of the sum
    of ar over t-21 .. t-1: the 1-month reversal control). ``nk``: the NMOM days
    (``_nw19_day``). ``x``: "ar" or "z" (sigma units). ``share``: keep names whose share of
    NMOM days is in [lo, hi). ``small``: one size half (gated). ``qk``: the QMOM days.
    ``okk``: the day kind whose count must reach ``nmin`` (default ``nk``; "news" keeps the
    main's names). ``sign``: -1 reverses the score. ``split``: the score as is where the
    share of NMOM days is at least ``split``, reversed below it. ``covq``: keep names whose
    share of NMOM days ranks in the top 1 - ``covq`` of their size half (gated)."""
    nn = _nw19_cnt(c, nk, w, skip)
    nv = _nw19_cnt(c, "all", w, skip)
    no = nn if okk is None else _nw19_cnt(c, okk, w, skip)
    ok = c.univ & (no >= nmin) & (nv >= np.float32(0.65 * w))
    N = _nw19_sum(c, nk, w, skip, x)
    if form == "diff":
        s = _hz(c, N, ok) - _hz(c, _nw19_sum(c, qk, w, skip, x), ok)
    elif form == "n":
        s = _hz(c, N, ok)
    elif form == "negq":
        s = -_hz(c, _nw19_sum(c, "nonews", w, skip, x), ok)
    elif form == "tstat":
        sd = ops.delay(ops.ts_std(_ar(c), w, 100), skip)
        nq = _nw19_cnt(c, "nonews", w, skip)
        Q = _nw19_sum(c, "nonews", w, skip, x)
        with np.errstate(invalid="ignore", divide="ignore"):
            tn = N / (sd * np.sqrt(nn))
            tq = np.where(nq >= 5, Q / (sd * np.sqrt(nq)), np.float32(0.0))
        s = _hz(c, tn, ok) - _hz(c, tq, ok & np.isfinite(tn))
    elif form == "vsrest":
        s = _hz(c, N, ok) - _hz(c, _nw19_sum(c, "all", w, skip, x) - N, ok)
    elif form == "nresid":
        zn, zc = _hz(c, N, ok), _hz(c, _nw19_sum(c, "all", w, skip, x), ok)
        sm = _small(c)
        r = np.full_like(zn, np.nan)
        for half in (sm, ~sm):
            m = half & np.isfinite(zn) & np.isfinite(zc)
            with np.errstate(invalid="ignore", divide="ignore"):
                rho = (np.where(m, zn * zc, 0).sum(1) / m.sum(1)).astype(np.float32)[:, None]
            r = np.where(m, zn - rho * zc, r)
        s = _hz(c, r, ok)
    elif form == "mom":
        s = _hz(c, _nw19_sum(c, "all", w, skip, x), ok)
    elif form == "cov":
        with np.errstate(invalid="ignore", divide="ignore"):
            s = _hz(c, nn / nv, ok)
    else:  # rev21
        s = -_hz(c, _nw19_sum(c, "all", 21, 1, x), ok)
    s = np.where(ok, s, np.float32(np.nan)).astype(np.float32)
    if sign != 1.0:
        s = (np.float32(sign) * s).astype(np.float32)
    if split is not None:
        with np.errstate(invalid="ignore", divide="ignore"):
            s = np.where(nn / nv >= split, s, -s).astype(np.float32)
    if share is not None:
        with np.errstate(invalid="ignore", divide="ignore"):
            f = nn / nv
        s = np.where((f >= share[0]) & (f < share[1]), s, np.float32(np.nan))
    if small is not None:
        sm = _small(c)
        s = np.where(sm if small else ~sm, s, np.float32(np.nan))
    if covq is not None:
        with np.errstate(invalid="ignore", divide="ignore"):
            f = nn / nv
        sm = _small(c)
        rk = np.where(sm, ops.cs_rank(f, ok & sm), ops.cs_rank(f, ok & ~sm)) + np.float32(0.5)
        s = np.where(rk >= covq, s, np.float32(np.nan))
    return s.astype(np.float32)


def _reg19(suffix: str, desc: str, *, gated: bool = False, **kw):
    name = B19 + (f"__{suffix}" if suffix else "")

    def f(p, c):
        return _nw19(c, **kw)

    alpha(name, FAMILY, D19, desc, horizon=H19, transform="z", gated=gated)(f)


# ---- batch 1: the catalogue's variants (a)-(e), the doubt test (NMOM alone against -QMOM
# alone), the 10-40% news-day share split, and the controls (12-1 momentum on the same names and
# window, news coverage, 1-month reversal)
_reg19("", "z(NMOM) - z(QMOM) within size half (catalogue variant a): NMOM = sum of the "
       "industry-adjusted return over news days (a non-LIST article published by the close, no "
       "earnings article on the day or the day before) in rows t-252 .. t-22, QMOM = the same over "
       "no-news days; 10+ news days")  # fmt: skip
_reg19("nmom", "Variant b: z(NMOM) alone, within size half (the news-day half of the doubt test)",
       form="n")  # fmt: skip
_reg19("negq", "Variant c: -z(QMOM) alone, within size half (the no-news half of the doubt test: "
       "positive means no-news momentum reverts)", form="negq")  # fmt: skip
_reg19("w126", "Variant d: main over rows t-126 .. t-22, 5+ news days", w=105, nmin=5)
_reg19("hard", "Variant e: main with NMOM over HARD days only (a non-LIST hard corporate article, "
       "not earnings)", nk="hard")  # fmt: skip
_reg19("ern", "Variant e: main with earnings days added to NMOM (news or earnings days)",
       nk="newsern")  # fmt: skip
_reg19("mid_share", "Main among names whose share of news days in the window is 10-40% (the "
       "catalogue's prediction), gated", share=(0.10, 0.40), gated=True)  # fmt: skip
_reg19("ctrl_mom", "Control: z of the sum of the industry-adjusted return over every day of rows "
       "t-252 .. t-22 within size half (12-1 momentum on the main's names)", form="mom")  # fmt: skip
_reg19("ctrl_cov", "Control: z of the share of news days in rows t-252 .. t-22 within size half "
       "(news coverage, long the covered names)", form="cov")  # fmt: skip
_reg19("ctrl_rev21", "Control: minus z of the sum of the industry-adjusted return over t-21 .. t-1 "
       "within size half (1-month reversal on the main's names)", form="rev21")  # fmt: skip

# ---- batch 2: other readings of the split (per-day t units, sigma units, news days against all
# other days, NMOM orthogonal to total momentum, no skip month), size halves, share buckets
_reg19("tstat", "Main with each sum over (window sigma x sqrt of its day count): mean return per "
       "news day against per no-news day, in t units (coverage does not set the size)",
       form="tstat")  # fmt: skip
_reg19("zunits", "Main summing z (each day's industry-adjusted return over its sigma63, clipped "
       "+-6) instead of returns", x="z")  # fmt: skip
_reg19("vsrest", "z(NMOM) - z(CAR - NMOM): news days against every other day of the window "
       "(no-news, LIST-only and earnings days)", form="vsrest")  # fmt: skip
_reg19("nresid", "z(NMOM) residualised on z(CAR) across names within size half: news-day momentum "
       "orthogonal to total 12-1 momentum", form="nresid")  # fmt: skip
_reg19("noskip", "Main over rows t-252 .. t-1 (no skip month: no-news moves of the last month "
       "revert, news-day moves should not)", w=252, skip=1)  # fmt: skip
_reg19("small", "Main, small half only (market-cap rank > 1,000), gated", small=True,
       gated=True)  # fmt: skip
_reg19("large", "Main, large half only (market-cap rank <= 1,000), gated", small=False,
       gated=True)  # fmt: skip
_reg19("lo_share", "Main among names with under 10% news days, gated", share=(0.0, 0.10),
       gated=True)  # fmt: skip
_reg19("hi_share", "Main among names with 40% or more news days, gated", share=(0.40, 1.01),
       gated=True)  # fmt: skip

# ---- batch 3: the catalogue's sign is wrong for most names (main -0.57 at h0, IC t -7.4): the
# no-news part of past returns continues and the news-day part does not, except among the most
# covered names (>= 40% news days: +0.65). The reversed readings, the coverage split, which kind
# of news day carries it, and the information-discreteness controls (no news input)
_reg19("flip", "Catalogue score reversed: z(QMOM) - z(NMOM) within size half (the no-news part of "
       "the past year's return continues, the news-day part does not)", sign=-1.0)  # fmt: skip
_reg19("flip_vsrest", "__vsrest reversed: z(CAR - NMOM) - z(NMOM), every other day against news "
       "days", form="vsrest", sign=-1.0)  # fmt: skip
_reg19("flip_nresid", "__nresid reversed: minus news-day momentum residualised on total 12-1 "
       "momentum within size half (momentum-neutral)", form="nresid", sign=-1.0)  # fmt: skip
_reg19("share20", "Main among names with 20% or more news days (the most covered), gated",
       share=(0.20, 1.01), gated=True)  # fmt: skip
_reg19("share30", "Main among names with 30% or more news days, gated", share=(0.30, 1.01),
       gated=True)  # fmt: skip
_reg19("covsplit", "Main where the name had 20% or more news days, reversed below (split chosen "
       "after __hi_share and __lo_share)", split=0.20)  # fmt: skip
_reg19("ana", "Main with NMOM over analyst-only days (every non-LIST article an analyst item), "
       "names with 10+ news days", nk="ana", okk="news")  # fmt: skip
_reg19("soft", "Main with NMOM over soft-only days (no hard corporate or analyst item), names "
       "with 10+ news days", nk="soft", okk="news")  # fmt: skip
_reg19("listonly", "Main with NMOM over LIST-only days (only movers lists, wraps or 6+ ticker "
       "items), names with 10+ news days", nk="listonly", okk="news")  # fmt: skip
_reg19("ctrl_jump", "Control (information discreteness, no news input): z(sum of ar over days "
       "with |z| < 1.5) - z(sum over days with |z| >= 1.5), main's names", nk="calm", qk="big",
       okk="news")  # fmt: skip
_reg19("ctrl_signmom", "Control (frog in the pan, no news input): z of the number of up days "
       "minus down days of ar in rows t-252 .. t-22, main's names", form="mom", x="sgn",
       okk="news")  # fmt: skip

# ---- batch 4: the reversed score is mostly information discreteness (residual 0.2-0.4 after the
# calm-minus-big-day and up-minus-down-day controls); hard-news days behave like quiet days while
# soft, analyst and LIST-only days do not continue. Attention days against information days, the
# news label within big and within calm days, and the most covered names by rank (is the 40%
# share result a coverage effect or a threshold?)
_reg19("attn", "z(sum of ar over information days: no news, or hard news) - z(sum over attention "
       "days: news without a hard corporate article, or LIST-only), not earnings, main's names",
       nk="info", qk="attn", okk="news")  # fmt: skip
_reg19("bigsplit", "News label within big moves: z(sum of ar over no-news days with |z| >= 1.5) - "
       "z(sum over news days with |z| >= 1.5), main's names", nk="nonews&big", qk="news&big",
       okk="news")  # fmt: skip
_reg19("calmsplit", "News label within calm days: z(sum of ar over no-news days with |z| < 1.5) - "
       "z(sum over news days with |z| < 1.5), main's names", nk="nonews&calm", qk="news&calm",
       okk="news")  # fmt: skip
_reg19("topcov10", "Main (catalogue sign) among the 10% of names with the highest share of news "
       "days in their size half, gated", covq=0.9, gated=True)  # fmt: skip
_reg19("topcov20", "Main (catalogue sign) among the 20% of names with the highest share of news "
       "days in their size half, gated", covq=0.8, gated=True)  # fmt: skip


# =========================================================================== NW39
# NW39 ``channel_reaction_drift``: event types differ in how hard they are to value. Reactions
# to legal, management, guidance and contract news should be completed slowly (drift), those to
# rumours and short-seller pieces should overshoot (reverse). Report:
# docs/alpha_research/reports/news/NW39.md. Data, LIST rule, share-class spread, z, z1530 and
# the earnings flag as NW1/NW2 (above). Channel labels only; no headline or article text.
# Groups (catalogue N3), from the channel labels of FOC (one-ticker) non-LIST articles: MNA,
# RUM, CAP, PAY, MGT, CON, FDA, LEG, GUID (guidance, outside ERNX), INS, SHORT, ASSET. Each
# group is a bit of one (T, N) bitmask per window, so the leak test can seed a single key.
# Event (catalogue): a FOC article in group g in the R-window of k (close of k-1 to close of k)
# with |z[k]| >= 0.5; x = z[k]; DECAY(x, k+1, 10). One single per group (x = +z, the drift
# sign), and a composite with signs fixed in the catalogue before any result: +z for LEG,
# MGT, CON, FDA, GUID, CAP; -z for RUM, SHORT; 0 for MNA, PAY, INS, ASSET. The composite is the
# sum of the signed group scores (each group's newer event replaces its older one); names whose
# signed sum is 0 (no signed group live, or groups cancelling) hold no position (NaN).

D39 = "NW39"
H39 = "weeks"
B39 = "r2_nw39_channel_reaction_drift"
_G39 = (
    ("MNA", ("m&a", "m\\u0026a")), ("RUM", ("rumors",)), ("CAP", ("offerings", "financing")),
    ("PAY", ("buybacks", "dividends")), ("MGT", ("management",)), ("CON", ("contracts",)),
    ("FDA", ("fda",)), ("LEG", ("legal",)), ("GUID", ("guidance",)), ("INS", ("insider trades",)),
    ("SHORT", ("short sellers", "short ideas")), ("ASSET", ("asset sales",)),
)  # fmt: skip
_GBIT = {g: i for i, (g, _) in enumerate(_G39)}
SIGN39 = (
    ("LEG", 1.0), ("MGT", 1.0), ("CON", 1.0), ("FDA", 1.0), ("GUID", 1.0), ("CAP", 1.0),
    ("RUM", -1.0), ("SHORT", -1.0),
)  # fmt: skip


def _nw39_bits(c: Ctx, window: str = "rr") -> np.ndarray:
    """(T, N) bitmask (float32 holding integers < 4096) of the groups of the FOC non-LIST
    articles placed at their ``window`` row: "rr" (R-window of k, event rows: delay to use) or
    "kr" (known by 15:30 of row t). Bit i = group ``_G39[i]``. A ``ctx.get`` key, seedable."""
    import datetime as dt

    import polars as pl

    from veyra import config

    def f():
        dts = c.p.dates.astype("datetime64[D]")
        d0, d1 = dts[0].item(), dts[-1].item()
        hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
        lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
        bits = pl.lit(0, dtype=pl.Int32)
        for i, (_, labs) in enumerate(_G39):
            has = pl.col("channels").list.eval(pl.element().is_in(list(labs))).list.any()
            bits = bits + has.fill_null(False).cast(pl.Int32) * (1 << i)
        ch = (
            pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
            .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
            .select("id", bits.alias("bits"))
            .filter(pl.col("bits") > 0)
            .collect()
            .unique("id", keep="first")
        )  # fmt: skip
        L = (
            _nw_links(c).filter((pl.col("n") == 1) & ~pl.col("lst"))
            .join(ch, on="id", how="inner")
        )  # fmt: skip
        r, k = L[window].to_numpy(), L["col"].to_numpy()
        b = L["bits"].to_numpy().astype(np.int32)
        ok = (r >= 0) & (r < c.p.T)
        out = np.zeros(c.p.ret.shape, dtype=np.int32)
        np.bitwise_or.at(out, (r[ok], k[ok]), b[ok])
        return out.astype(np.float32)

    return c.get("r2nw39_rg" if window == "rr" else "r2nw39_kg", f)


def _gmask(bits: np.ndarray, g: str) -> np.ndarray:
    """Names with an article of group ``g`` in a bitmask array."""
    return (np.nan_to_num(bits).astype(np.int32) & (1 << _GBIT[g])) != 0


def _rfoc(c: Ctx) -> np.ndarray:
    """FOC non-LIST articles of any channel in the R-window of k, at row k (event rows)."""
    import polars as pl

    return _count(c, "r2nw39_rf", "rr", (pl.col("n") == 1) & ~pl.col("lst"))


def _z2(c: Ctx) -> np.ndarray:
    """z2 of session k at row k+1 (event rows of k+1: usable from row k+2): CAR(k, k+1) over
    sigma63[k] sqrt(2), clipped at +-6."""
    ar, sg = _ar(c), _sig(c)
    with np.errstate(invalid="ignore", divide="ignore"):
        v = (_d1(ar) + ar) / (_d1(sg) * np.float32(np.sqrt(2.0)))
    return np.clip(v, -6, 6).astype(np.float32)


def _nw39(c: Ctx, *, groups=SIGN39, H: int = 10, zmin: float = 0.5, zmax: float | None = None,
          x: str = "z", shape: str = "decay", ern_all: bool = False,
          small: bool | None = None, legs: str = "both", min_live: int = MIN_LIVE,
          vs_all: bool = False) -> np.ndarray:  # fmt: skip
    """NW39 on R-window events of session k, scored from row k+1 (k+2 for ``x`` "z2").
    ``groups``: (group, sign) pairs, summed; group "FOC" = any FOC non-LIST article (the
    all-news control). Event: an article of the group on k with zmin <= |z[k]| (< zmax); GUID
    (and every group if ``ern_all``) not ERNX. ``x``: "z" (z[k]), "sign" (sign z[k]), "z2"
    (the two-day reaction, from row k+2), "one" (+1: the any-move control). ``legs``: "neg" /
    "pos" keep events with z[k] < 0 / > 0. ``small``: size half at the close of k."""
    z = _z(c)
    base = np.abs(z) >= zmin
    if zmax is not None:
        base &= np.abs(z) < zmax
    if legs != "both":
        base &= _asym_mask(z, legs)
    if small is not None:
        sm = np.zeros(z.shape, dtype=bool)
        sm[:-1] = _small(c)[1:]
        base &= sm if small else ~sm
    if x == "z":
        v = z
    elif x == "sign":
        v = np.sign(z).astype(np.float32)
    elif x == "one":
        v = np.where(np.isfinite(z), np.float32(1.0), np.float32(np.nan))
    else:
        v = _z2(c)
    ernx = _ernx(c)
    bits = _nw39_bits(c, "rr") if any(g != "FOC" for g, _ in groups) else None
    tot = np.zeros(z.shape, dtype=np.float32)
    live = np.zeros(z.shape, dtype=bool)
    for g, sgn in groups:
        m = (_rfoc(c) >= 1) if g == "FOC" else _gmask(bits, g)
        if g == "GUID" or ern_all:
            m = m & ~ernx
        m &= base
        if x == "z2":
            m = _d1(m) & np.isfinite(v)
        e = _events(v, m, H, 1, shape)
        ok = np.isfinite(e)
        live |= ok
        tot += np.float32(sgn) * np.where(ok, e, np.float32(0.0))
        del e, ok, m
    s = np.where(live & (tot != 0), tot, np.float32(np.nan)).astype(np.float32)
    s = _min_live(c, s, min_live)
    return _vs_all(c, s) if vs_all else s


def _nw39_1530(c: Ctx, *, groups=SIGN39, H: int = 10, zmin: float = 0.5,
               min_live: int = MIN_LIVE) -> np.ndarray:  # fmt: skip
    """[1530] the composite entered on the news day: event at row t = a FOC article of the
    group known by 15:30 of t (K-window; GUID not earnings: no NARROW earnings article known
    by 15:30 of t or in the R-window of t-1) with |z1530[t]| >= zmin. Row t scores
    sign_g z1530[t]; rows t+1 .. t+H-1 score sign_g z[t] on the same decay (1 - a/H at age a)."""
    z15, z = _z1530(c), _z(c)
    bits = _nw39_bits(c, "kr")
    ek = _ernx_k(c)
    tot = np.zeros(z.shape, dtype=np.float32)
    live = np.zeros(z.shape, dtype=bool)
    for g, sgn in groups:
        m = _gmask(bits, g) & (np.abs(z15) >= zmin) & np.isfinite(z15)
        if g == "GUID":
            m &= ~ek
        today = np.where(m, z15, np.float32(np.nan))
        later = _events(z, m, H - 1, start=1, shape="decay") * ((H - 1) / np.float32(H))
        e = np.where(np.isfinite(today), today, later)
        ok = np.isfinite(e)
        live |= ok
        tot += np.float32(sgn) * np.where(ok, e, np.float32(0.0))
    s = np.where(live & (tot != 0), tot, np.float32(np.nan)).astype(np.float32)
    return _min_live(c, s, min_live)


def _reg39(suffix: str, desc: str, *, fn=None, gated: bool = True, transform: str = "z", **kw):
    name = B39 + (f"__{suffix}" if suffix else "")
    g = fn or _nw39

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D39, desc, horizon=H39, transform=transform, gated=gated)(f)


_reg39("", "Composite with the catalogue's fixed signs: for each FOC (one-ticker) non-LIST "
       "article of session k in a channel group with |z[k]| >= 0.5, +z[k] for legal, "
       "management, contracts, fda, guidance (not earnings days) and offerings/financing, -z[k] "
       "for rumours and short-seller items, decayed over rows k+1 .. k+10; signed group scores "
       "summed (variant b)")  # fmt: skip
for _grp39, _labs in _G39:
    _reg39(f"g_{_grp39.lower()}", f"Single group {_grp39} ({', '.join(_labs)}): +z[k] of a FOC article "
           f"in the group with |z[k]| >= 0.5"
           + (", not an earnings day (ERNX)" if _grp39 == "GUID" else "")
           + ", decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions "
           "with fewer than 10 live names empty", groups=((_grp39, 1.0),), min_live=10)  # fmt: skip
_reg39("h5", "Composite, H = 5 (variant c)", H=5)
_reg39("h21", "Composite, H = 21 (variant c)", H=21)
_reg39("z2", "Composite on the two-day reaction z2 = CAR(k, k+1) / (sigma63 sqrt 2), from row "
       "k+2, decayed over 10 rows (variant d)", x="z2")  # fmt: skip
_reg39("small", "Composite, small half only (market-cap rank > 1,000; variant e)", small=True)
_reg39("large", "Composite, large half only (the complement of variant e)", small=False)
_reg39("noern", "Composite with every group outside earnings days (ERNX), not only guidance",
       ern_all=True)  # fmt: skip
_reg39("sign", "Composite with x = sign(z[k]) (the direction of the reaction only)", x="sign")
_reg39("1530", "[1530] composite entered on the news day: FOC group article known by 15:30 of "
       "t, |z1530| >= 0.5; sign_g z1530[t] at row t, then sign_g z[t] decayed over t+1 .. t+9",
       fn=_nw39_1530)  # fmt: skip
_reg39("ctrl_grp", "Control: the composite's events (the eight signed groups) with every sign "
       "+1 (plain continuation of the same events)",
       groups=tuple((g, 1.0) for g, _ in SIGN39))  # fmt: skip
_reg39("ctrl_foc", "Control (all news): +z[k] on every FOC non-LIST article of any channel with "
       "|z[k]| >= 0.5, decayed over rows k+1 .. k+10", groups=(("FOC", 1.0),))  # fmt: skip
_reg39("ctrl_short", "Control (any move): -1 on every name with a FOC article in one of the "
       "eight signed groups, decayed over rows k+1 .. k+10, against every other name at 0",
       groups=tuple((g, -1.0) for g, _ in SIGN39), zmin=0.0, x="one", vs_all=True,
       gated=False)  # fmt: skip

# ---- NW39 batch 4 (after the ex event study and the first runs; post-hoc, labelled): 3 of
# the 8 fixed signs match the ex drift (LEG, FDA, CAP drift the wrong way; RUM and SHORT
# continue instead of reversing); the unsigned control on the same events beats the composite.
# The re-signed composite takes each group's sign from the ex event study (sign(z) x
# CAR(k+2 .. k+11)): fitted on ex, so its ex result is in-sample by construction.
_RESIGN39 = (
    ("MNA", 1.0), ("RUM", 1.0), ("CAP", -1.0), ("PAY", -1.0), ("MGT", 1.0), ("CON", 1.0),
    ("FDA", -1.0), ("LEG", -1.0), ("GUID", 1.0), ("INS", 1.0), ("SHORT", 1.0), ("ASSET", 1.0),
)  # fmt: skip
_reg39("posthoc_resign", "Post-hoc (signs fitted on the ex event study): the composite over all "
       "12 groups with +z for MNA, RUM, MGT, CON, GUID, INS, SHORT, ASSET and -z for CAP, PAY, "
       "FDA, LEG", groups=_RESIGN39)  # fmt: skip
_reg39("all12", "Unsigned continuation on all 12 groups: +z[k] for a FOC article in any group "
       "(GUID not earnings), |z| >= 0.5, decayed over rows k+1 .. k+10",
       groups=tuple((g, 1.0) for g, _ in _G39))  # fmt: skip
_reg39("posthoc_mgt_con", "Post-hoc: +z on management and contracts articles only (the two "
       "groups whose ex drift had t above 1 with the fixed sign)",
       groups=(("MGT", 1.0), ("CON", 1.0)))  # fmt: skip
_reg39("g_rum_h5", "Post-hoc: single group RUM (+z, the continuation the ex single found, against "
       "the catalogue's -z) held on a shorter decay, H = 5 (the single peaked at h2)",
       groups=(("RUM", 1.0),), H=5, min_live=10)  # fmt: skip


# =========================================================================== NW41
# NW41 ``rumor_unconfirmed_fade``: most takeover rumours come to nothing; the pop is given back
# over the following weeks unless a deal article arrives. Report:
# docs/alpha_research/reports/news/NW41.md. Data, LIST rule, share-class spread, ar and
# sigma63 as NW1/NW2 (above).
# Rumour (catalogue): a NARROW (1-2 tickers) article with the ``rumors`` channel in the R-window
# of session k (published from the close of k-1 to the close of k). CAR(k-1, k) = ar[k-1] +
# ar[k]; zr = CAR / (sigma63[k] sqrt 2), clipped at +-6. Event: CAR >= +2%; score -zr on rows
# k+1 .. k+15 (a newer rumour of the name replaces the older one).
# Confirmation: a non-LIST article with the ``m&a`` channel and a W_DEAL word (N7) in its title
# + teaser, not itself tagged ``rumors`` (an article tagged both is a further rumour: many
# rumour headlines carry "to acquire"; ``__conf_lit`` keeps the catalogue's literal rule). It is
# placed at its known_safe row (N1: the session of its 15:30 cut-off, or later if the article was
# edited after that cut-off) and ends a live event from that row on, if it became known on or
# after the rumour's session k. Only the word flag is kept; no text is stored or logged.
# Books: "vs all" (the thesis's one-sided fade: the rumoured names against every other universe
# name at 0, ungated) or gated (graded among the live events only). The z transform clips a
# sparse vs-all book at +-3, so its event names carry nearly equal weight there.

D41 = "NW41"
H41 = "weeks"
B41 = "r2_nw41_rumor_unconfirmed_fade"
_W_DEAL = (
    "to acquire", "to be acquired", "definitive agreement", "merger agreement", "agree",
    "agrees", "agreed", "complete", "completes", "completed", "confirm", "confirms", "confirmed",
)  # fmt: skip


def _nw41_links(c: Ctx):
    """``_nw_links`` rows of articles with the ``rumors`` or ``m&a`` channel, plus ``rum``,
    ``mna``, ``deal`` (a W_DEAL word in the lower-cased, tag-stripped title + teaser; the text
    itself is dropped at once) and ``ks`` (known_safe row: the later of the K-window row and the
    first session whose 15:30 cut-off is at or after ``last_updated``)."""
    import datetime as dt

    import polars as pl

    from veyra import config
    from veyra.qa.nyse_calendar import early_closes

    key = "nw41_links"
    if key in c._cache:
        return c._cache[key]
    dts = c.p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
    lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
    mna_labs = ["m&a", "m\\u0026a"]
    txt = (
        pl.concat_str([pl.col("title").fill_null(""), pl.col("teaser").fill_null("")],
                      separator=" ")
        .str.to_lowercase().str.replace_all(r"<[^>]*>", " ").str.replace_all(r"[^a-z0-9]+", " ")
    )  # fmt: skip
    txt = pl.lit(" ") + txt + pl.lit(" ")
    deal = pl.any_horizontal([txt.str.contains(f" {w} ", literal=True) for w in _W_DEAL])
    ch = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select(
            "id", "last_updated",
            pl.col("channels").list.contains("rumors").alias("rum"),
            pl.col("channels").list.eval(pl.element().is_in(mna_labs)).list.any().alias("mna"),
            deal.alias("deal"),
        )
        .filter(pl.col("rum") | pl.col("mna"))
        .collect()
        .unique("id", keep="first")
    )  # fmt: skip
    L = _nw_links(c).select("id", "kr", "rr", "col", "n", "lst").join(ch, on="id", how="inner")
    lu = L["last_updated"].dt.convert_time_zone("America/New_York")
    ldate = lu.dt.date().to_numpy().astype("datetime64[D]")
    mins = (lu.dt.hour().cast(pl.Int32) * 60 + lu.dt.minute().cast(pl.Int32)).to_numpy()
    early = np.array(sorted(early_closes(d0.year - 1, d1.year + 1)), dtype="datetime64[D]")
    cut = np.where(np.isin(ldate, early), 12 * 60 + 30, 15 * 60 + 30)
    lrow = np.searchsorted(dts, np.where(mins > cut, ldate + np.timedelta64(1, "D"), ldate))
    ks = np.maximum(L["kr"].to_numpy(), np.where(L["last_updated"].is_null().to_numpy(), 0, lrow))
    L = L.drop("last_updated").with_columns(pl.Series("ks", ks.astype(np.int64)))
    c._cache[key] = L
    return L


def _nw41_cnt(c: Ctx, what: str) -> np.ndarray:
    """(T, N) article counts as ``ctx.get`` keys (seedable in a leak test). Event rows (R-window
    of k at row k; delay to use): "rr" NARROW rumour articles, "rrs" the same whose final version
    was known by the cut-off of k+1 (known_safe <= k+1). Known rows (usable at row t): "ck"
    confirmations (non-LIST m&a + W_DEAL, not tagged rumors) at their known_safe row, "cl" the
    literal rule (rumour-tagged ones included), "kr" NARROW rumour articles at their K-window
    row (published from 15:30 of t-1 to 15:30 of t)."""
    import polars as pl

    def f():
        L = _nw41_links(c)
        rum = pl.col("rum") & (pl.col("n") <= 2)
        win, expr = {
            "rr": ("rr", rum), "rrs": ("rr", rum & (pl.col("ks") <= pl.col("rr") + 1)),
            "kr": ("kr", rum),
            "ck": ("ks", ~pl.col("lst") & pl.col("mna") & pl.col("deal") & ~pl.col("rum")),
            "cl": ("ks", ~pl.col("lst") & pl.col("mna") & pl.col("deal")),
        }[what]  # fmt: skip
        L = L.filter(expr)
        r, k = L[win].to_numpy(), L["col"].to_numpy()
        ok = (r >= 0) & (r < c.p.T)
        out = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(out, (r[ok], k[ok]), np.float32(1.0))
        return out

    return c.get(f"r2nw41_{what}", f)


def _nw41_sec(c: Ctx) -> np.ndarray:
    """Merger / tender filings and item-1.01 / 2.01 8-Ks known at row t (the old
    ``dx_rumor_fade``'s confirmation source), as a seedable ``ctx.get`` key."""

    def f():
        from veyra.research.alphas.dx import _ev_news as EN

        return EN.deal_filings_panel(c.p)

    return c.get("r2nw41_sec", f)


def _nw41_car(c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """CAR(k-1, k) and zr = CAR / (sigma63[k] sqrt 2) clipped at +-6, at row k (event rows)."""
    ar = _ar(c)
    car = (np.nan_to_num(_d1(ar)) + ar).astype(np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        zr = np.clip(car / (_sig(c) * np.float32(np.sqrt(2.0))), -6, 6).astype(np.float32)
    return car, zr


def _nw41_car1530(c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """[1530] CAR(t-1, t at 15:30) = ar[t-1] + the industry-adjusted close(t-1) -> 15:30 move of
    t, and zr over sigma63[t] sqrt 2 clipped at +-6, usable at row t."""

    def f():
        return _grp_demean(c, c.r_1530, c.p.member)

    a15 = c.get("r2nw41_a1530", f)
    car = (np.nan_to_num(_d1(_ar(c))) + a15).astype(np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        zr = np.clip(car / (_sig(c) * np.float32(np.sqrt(2.0))), -6, 6).astype(np.float32)
    return car, zr


def _nw41(c: Ctx, *, thr: float = 0.02, H: int = 15, start: int = 1, conf: str = "news",
          legs: str = "pos", x: str = "zr", rum: str = "rr", nopend: bool = False,
          thr_hi: float | None = None,
          small: bool | None = None, vs_all: bool = True, floor: int = 5) -> np.ndarray:  # fmt: skip
    """NW41 on rumour events of session k: x placed on rows k+``start`` .. k+``start``+H-1, NaN
    from the first row at which a confirmation known on or after row k is known. ``thr``:
    CAR(k-1, k) >= thr ("pos"; "neg": <= -thr, the down-rumours; "both"). ``conf``: "news"
    (catalogue, rumour-tagged items excluded), "lit" (the literal rule), "sec" (merger, tender
    and 1.01 / 2.01 8-K filings), "none" (no exit). ``x``: "zr" (-zr), "one" (-sign CAR).
    ``rum``: "rr" (rumour articles), "rrs" (only those not edited after the cut-off of k+1),
    "k1530" (a rumour article known by 15:30 of row t, with CAR(t-1, t at 15:30); event rows are
    decision rows, so use ``start`` 0),
    "pop" (every name: the any-pop control), "nonrum" (no rumour article: the control). ``nopend``:
    drop events with a confirmation known in rows k-63 .. k-1 (an announced deal pending).
    ``thr_hi``: |CAR| below it only. ``small``: size half at the close of k. ``vs_all``: one-sided book against every other name
    at 0; else gated among live events. ``floor``: sessions with fewer live names are NaN."""
    car, zr = _nw41_car1530(c) if rum == "k1530" else _nw41_car(c)
    if rum == "k1530":
        m = _nw41_cnt(c, "kr") >= 1
    elif rum in ("rr", "rrs"):
        m = _nw41_cnt(c, rum) >= 1
    elif rum == "nonrum":
        m = _nw41_cnt(c, "rr") == 0
    else:
        m = np.ones(car.shape, dtype=bool)
    m &= np.isfinite(car) & np.isfinite(zr)
    if thr_hi is not None:
        m &= np.abs(car) < thr_hi
    if legs == "pos":
        m &= car >= thr
    elif legs == "neg":
        m &= car <= -thr
    else:
        m &= np.abs(car) >= thr
    if small is not None:
        sm = np.zeros(car.shape, dtype=bool)
        sm[:-1] = _small(c)[1:]
        m &= sm if small else ~sm
    v = -zr if x == "zr" else -np.sign(car).astype(np.float32)
    if conf == "none":
        cc = np.zeros(car.shape, dtype=np.float32)
    else:
        cf = _nw41_sec(c) if conf == "sec" else _nw41_cnt(c, "ck" if conf == "news" else "cl")
        cc = np.cumsum(np.nan_to_num(cf) > 0, axis=0, dtype=np.int32).astype(np.float32)
    prev = _d1(cc)  # confirmations known through row k-1
    prev[0] = 0.0
    if nopend:
        m &= (prev - ops.delay(prev, 63).astype(np.float32)) <= 0
    rows = np.arange(car.shape[0], dtype=np.float32)[:, None]
    last = ops.delay(ops.ffill(np.where(m, rows, np.float32(np.nan))), start)
    val = ops.delay(ops.ffill(np.where(m, v, np.float32(np.nan))), start)
    base = ops.delay(ops.ffill(np.where(m, prev, np.float32(np.nan))), start)
    age = rows - last - start
    with np.errstate(invalid="ignore"):
        live = (age >= 0) & (age < H) & (cc - base <= 0)
        s = np.where(live, val, np.float32(np.nan)).astype(np.float32)
    s = _min_live(c, s, floor)
    return _vs_all(c, s) if vs_all else s


def _reg41(suffix: str, desc: str, *, scale: str = "rank", **kw):
    name = B41 + (f"__{suffix}" if suffix else "")
    gated = not kw.get("vs_all", True)

    def f(p, c):
        return _nw41(c, **kw)

    alpha(name, FAMILY, D41, desc, horizon=H41, transform="z", gated=gated, scale=scale)(f)


_reg41("", "Fade unconfirmed takeover rumours: a NARROW rumors-channel article in the close-to-"
       "close window of session k with CAR(k-1, k) >= +2%; -zr (CAR over sigma63 sqrt 2, cap 6) "
       "on rows k+1 .. k+15, ended from the row a confirming m&a article (W_DEAL word, not "
       "rumour-tagged, known_safe) is known; against every other name at 0 (variant a)")  # fmt: skip
_reg41("gated", "As main, gated: graded among the live rumour events only (larger pops shorted "
       "against smaller ones)", vs_all=False, floor=10)  # fmt: skip
_reg41("w10", "As main, window 10 rows (variant b)", H=10)
_reg41("w30", "As main, window 30 rows (variant b)", H=30)
_reg41("k2", "As main, starting at row k+2 (variant c), 15 rows", start=2)
_reg41("k3", "As main, starting at row k+3, 15 rows (past the rumour's short continuation)",
       start=3)  # fmt: skip
_reg41("k5", "As main, starting at row k+5, 15 rows", start=5)
_reg41("thr5", "As main, CAR(k-1, k) >= +5% (variant d)", thr=0.05)
_reg41("neg", "Down-rumours faded upward: CAR(k-1, k) <= -2%, +|zr| on rows k+1 .. k+15, same "
       "exit, against every other name (variant e)", legs="neg")  # fmt: skip
_reg41("both", "Both signs faded: |CAR(k-1, k)| >= 2%, -zr (variants a + e)", legs="both")
_reg41("noconf", "Control: as main with no confirmation exit (does the exit matter?)",
       conf="none")  # fmt: skip
_reg41("conf_lit", "As main with the catalogue's literal confirmation (any m&a article with a "
       "W_DEAL word, rumour-tagged ones included)", conf="lit")  # fmt: skip
_reg41("ksafe", "As main, rumour articles edited after the cut-off of k+1 dropped (known_safe "
       "robustness)", rum="rrs")  # fmt: skip
_reg41("nopend", "As main, events with a confirmation known in the 63 rows before k dropped (a "
       "rumour about a name with an announced deal)", nopend=True)  # fmt: skip
_reg41("small", "As main, small half only (market-cap rank > 1,000)", small=True)
_reg41("large", "As main, large half only (market-cap rank <= 1,000)", small=False)
_reg41("ctrl_sec", "Control (old dx_rumor_fade's source): as main with the exit on merger / "
       "tender filings and item-1.01 / 2.01 8-Ks known by the row", conf="sec")  # fmt: skip
_reg41("ctrl_pop", "Control (any pop): -zr on every name with CAR(k-1, k) >= +2%, rumour or not, "
       "rows k+1 .. k+15, same exit, against every other name", rum="pop")  # fmt: skip
_reg41("ctrl_nonrum", "Control: as ctrl_pop on names without a rumour article on k", rum="nonrum")

# ---- NW41 batch 3 (post-hoc, labelled; after the ex event study and the first two batches): the
# fade runs to k+31 and pops of 10% or more do not fade (they look like real deals); a later
# start lifts h0 (k5 0.53 against 0.28 for the main); rumoured names are volatile.
_reg41("k5_w30", "Post-hoc: as main, starting at row k+5, 30 rows", start=5, H=30)
_reg41("band", "Post-hoc: as main, 2% <= CAR(k-1, k) < 10% (pops of 10%+ did not fade in the ex "
       "event study)", thr_hi=0.10)  # fmt: skip
_reg41("k5_band", "Post-hoc: band 2-10% and start at row k+5, 15 rows", thr_hi=0.10, start=5)
_reg41("k5_svol", "Post-hoc: as k5, risk-equalised sizing (scale vol: weights over each name's "
       "63-session volatility)", start=5, scale="vol")  # fmt: skip

# ---- NW41 batch 4 (post-hoc, after the old dx_rumor_fade's same-close run): enter on the
# rumour's own day at 15:30, which keeps the first session after the pop.
_reg41("1530", "Post-hoc [1530]: a NARROW rumour article known by 15:30 of t with CAR(t-1, t at "
       "15:30) >= +2%; -zr on rows t .. t+14, same confirmation exit (a confirmation known by "
       "15:30 of t blanks row t)", rum="k1530", start=0)  # fmt: skip


# =========================================================================== NW71
# NW71 ``busy_day_distraction``: when many firms report on the same day, each firm's news gets
# less attention and its reaction is completed more slowly (Hirshleifer, Lim and Teoh 2009, for
# earnings; here applied to non-earnings news). Report: docs/alpha_research/reports/news/NW71.md.
# Data, windows, LIST rule, share-class spread, z, z1530 and the earnings flags as NW1/NW2.
# Channel labels and counts only; no headline or article text.
# - Busy count n[k]: universe (primary) names with a NARROW (1-2 tickers) earnings-channel
#   article in the R-window of k (close of k-1 to close of k). Event rows: usable from k+1.
# - B[k]: percentile of n[k] among n[k-251 .. k] (mid-rank for ties, in [0, 1]); NaN until the
#   full 252-session window exists.
# - Event (catalogue): HARDF[k] (a FOC non-LIST CORP article in the R-window of k), not ERNX[k],
#   |z[k]| >= 0.5. x = z[k] B[k]; DECAY(x, k+1, 10). A newer event replaces the older one.
# - Variants: B from the universe total of non-LIST article links relative to its trailing 63-
#   session mean (b); B from the competing earnings names outside / inside the stock's own sic2
#   (c); busy-day dummy B >= 0.8 (d); thin days, universe dollar volume in the bottom decile of
#   the trailing 252 sessions (e). Contrasts: quiet days (B <= 0.2) and the inverted weight
#   z (1 - B). The matched control (z alone on the same events, H = 10) is NW2's ``__h10``.
# - 15:30 version: HARDF known by 15:30 of t (K-window), not earnings, |z1530[t]| >= 0.5, and B
#   from the names with a NARROW earnings article known by 15:30 of t (K-window count).

D71 = "NW71"
H71 = "weeks"
B71 = "r2_nw71_busy_day_distraction"


def _pct_trail(v: np.ndarray, w: int = 252) -> np.ndarray:
    """Percentile of v[k] among v[k-w+1 .. k] (the trailing ``w`` rows ending at k; mid-rank for
    ties), in [0, 1]. ``v`` is (T,) or (T, G). NaN until a full window of finite values."""
    v = np.asarray(v, dtype=np.float64)
    V = v[:, None] if v.ndim == 1 else v
    out = np.full(V.shape, np.nan, dtype=np.float32)
    for k in range(w - 1, V.shape[0]):
        win = V[k - w + 1 : k + 1]
        x = V[k]
        ok = np.isfinite(win).all(0) & np.isfinite(x)
        lt = (win < x).sum(0)
        eq = (win == x).sum(0)
        out[k] = np.where(ok, (lt + 0.5 * (eq - 1)) / (w - 1), np.nan)
    return out[:, 0] if v.ndim == 1 else out


def _nw71_n(c: Ctx, kind: str = "ern") -> np.ndarray:
    """(T,) universe-wide busy measure at row k. ``kind``: "ern" names with a NARROW earnings
    article in the R-window of k (event rows); "kern" the same known by 15:30 of row t (K-window,
    usable at t); "tot" non-LIST article links of universe names in the R-window of k over their
    mean over k-63 .. k-1 (G[k]); "dv" universe dollar volume of session k (event rows)."""
    u = c.univ
    if kind == "ern":
        return ((_rern(c) >= 1) & u).sum(1).astype(np.float64)
    if kind == "kern":
        return ((_kern(c) >= 1) & u).sum(1).astype(np.float64)
    if kind == "tot":
        tot = np.where(u, np.nan_to_num(_rx(c)), 0).sum(1, dtype=np.float64)
        g = np.full(tot.shape, np.nan)
        cs = np.concatenate([[0.0], np.cumsum(tot)])
        g[63:] = (cs[63:-1] - cs[:-64]) / 63.0
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(g > 0, tot / g, np.nan)
    dv = np.where(u & np.isfinite(c.p.dv), c.p.dv, 0).sum(1, dtype=np.float64)
    return np.where(u.any(1), dv, np.nan)


def _nw71_b(c: Ctx, kind: str = "ern") -> np.ndarray:
    """(T, N) B at row k (event rows unless ``kind`` is "kern"). ``kind`` as ``_nw71_n``, or
    "out" / "in": competing earnings names outside / inside the stock's own sic2 (by sic2 code,
    its percentile over the trailing 252 rows), NaN for names without a sic2."""
    T, N = c.p.ret.shape
    if kind in ("out", "in"):
        e = (_rern(c) >= 1) & c.univ
        sic = c.sic
        cnt = np.zeros((T, 100), dtype=np.float64)
        for t in range(T):
            g = sic[t][e[t] & (sic[t] >= 0)].astype(np.int64)
            cnt[t] = np.bincount(np.clip(g, 0, 99), minlength=100)[:100]
        v = cnt if kind == "in" else e.sum(1)[:, None] - cnt
        P = _pct_trail(v)
        g = np.clip(sic.astype(np.int64), 0, 99)
        out = np.take_along_axis(P, g, axis=1)
        return np.where(sic >= 0, out, np.float32(np.nan)).astype(np.float32)
    b = _pct_trail(_nw71_n(c, kind))
    return np.broadcast_to(b[:, None], (T, N)).astype(np.float32)


def _nw71(c: Ctx, *, bk: str = "ern", form: str = "mult", thr: float = 0.8, H: int = 10,
          x: str = "z", small: bool | None = None, ev: str = "hardf") -> np.ndarray:  # fmt: skip
    """NW71 on R-window events of session k (HARDF, not ERNX, |z[k]| >= 0.5), scored from row
    k+1 with DECAY(., k+1, H). ``bk``: which B (``_nw71_b``). ``form``: "mult" x = v B (the
    catalogue), "inv" v (1 - B), "hi" v on events with B >= ``thr`` only, "lo" v on events with
    B <= ``thr`` only, "none" v (B ignored; the matched control). ``x``: v = "z" or "sign".
    ``ev``: "hardf" (the catalogue's events), "all" (every name with |z[k]| >= 0.5: control) or
    "nonews" (NONEWS names, no article of any kind: control) or "ern" (a NARROW earnings
    article in the R-window of k: the paper's own setting)."""
    z = _z(c)
    if ev == "hardf":
        m = (_rfc(c) >= 1) & ~_ernx(c)
    elif ev == "nonews":
        m = _nonews_r(c)
    elif ev == "ern":
        m = _rern(c) >= 1
    else:
        m = np.ones(z.shape, dtype=bool)
    m = m & (np.abs(z) >= 0.5)
    v = z if x == "z" else np.sign(z).astype(np.float32)
    if form == "none":
        xv = v
    else:
        b = _nw71_b(c, bk)
        m &= np.isfinite(b)
        if form == "mult":
            xv = v * b
        elif form == "inv":
            xv = v * (np.float32(1.0) - b)
        else:
            m &= (b >= thr) if form == "hi" else (b <= thr)
            xv = v
    if small is not None:
        sm = np.zeros(z.shape, dtype=bool)
        sm[:-1] = _small(c)[1:]  # size half at the close of k (row k+1's rule), event rows
        m &= sm if small else ~sm
    return _min_live(c, _events(xv.astype(np.float32), m, H, 1, "decay"))


def _nw71_1530(c: Ctx, *, form: str = "mult", thr: float = 0.8, H: int = 10) -> np.ndarray:
    """[1530] event at row t: a FOC CORP article known by 15:30 of t, no earnings article (K-window
    of t or R-window of t-1), |z1530[t]| >= 0.5. B = percentile of the names with a NARROW
    earnings article known by 15:30 of t among the trailing 252 rows. Row t scores z1530[t] B;
    rows t+1 .. t+H-1 score z[t] B on the same decay (1 - a/H at age a)."""
    z15 = _z1530(c)
    b = _nw71_b(c, "kern")
    m = (np.abs(z15) >= 0.5) & (_kfc(c) >= 1) & ~_ernx_k(c) & np.isfinite(b)
    if form == "mult":
        w = b
    else:
        m &= b >= thr
        w = np.ones_like(b)
    today = np.where(m & np.isfinite(z15), z15 * w, np.float32(np.nan))
    later = _events(_z(c) * w, m, H - 1, start=1, shape="decay") * ((H - 1) / np.float32(H))
    s = np.where(np.isfinite(today), today, later).astype(np.float32)
    return _min_live(c, s)


def _reg71(suffix: str, desc: str, *, fn=None, **kw):
    name = B71 + (f"__{suffix}" if suffix else "")
    g = fn or _nw71

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D71, desc, horizon=H71, transform="z", gated=True)(f)


# ---- NW71 batch 1: the catalogue's variants (a)-(e), the contrasts, horizon, sign, 15:30
_reg71("", "Hard news on a busy day: z[k] (industry-adjusted move over sigma63) of a session k "
       "with a focused hard corporate article (HARDF), not earnings (ERNX), |z| >= 0.5, times "
       "B[k], the percentile of the number of universe names with a NARROW earnings article "
       "that session among the trailing 252 sessions; decayed over rows k+1 .. k+10 (variant a)")  # fmt: skip
_reg71("tot", "As main, B from the universe total of non-LIST article links of session k over "
       "its mean over the 63 sessions before (variant b)", bk="tot")  # fmt: skip
_reg71("out", "As main, B from the earnings names outside the stock's own sic2 (variant c)",
       bk="out")  # fmt: skip
_reg71("in", "As main, B from the earnings names inside the stock's own sic2 (variant c)",
       bk="in")  # fmt: skip
_reg71("busy", "As main with B as a dummy: z[k] on events with B >= 0.8 only (variant d)",
       form="hi")  # fmt: skip
_reg71("busy_out", "Busy dummy on the outside-sic2 B: z[k] on events with B_out >= 0.8 only "
       "(variants c and d)", bk="out", form="hi")  # fmt: skip
_reg71("thin", "Thin days: z[k] on events of sessions whose universe dollar volume is in the "
       "bottom decile of the trailing 252 sessions (variant e)", bk="dv", form="lo", thr=0.1)  # fmt: skip
_reg71("quiet", "Contrast: z[k] on events with B <= 0.2 only (quiet days; the thesis says these "
       "drift least)", form="lo", thr=0.2)  # fmt: skip
_reg71("inv", "Contrast: the inverted weight z[k] (1 - B[k])", form="inv")
_reg71("sign", "As main with x = sign(z[k]) B[k] (direction only)", x="sign")
_reg71("h5", "As main, decayed over 5 sessions", H=5)
_reg71("h21", "As main, decayed over 21 sessions", H=21)
_reg71("1530", "[1530] a focused hard corporate article known by 15:30 of t (not earnings), "
       "|z1530[t]| >= 0.5: z1530[t] B at row t, then z[t] B decayed over t+1 .. t+9; B from the "
       "names with a NARROW earnings article known by 15:30 of t", fn=_nw71_1530)  # fmt: skip

# ---- NW71 batch 2 controls (added after the ex event study, before any evaluation): the busy-day
# pattern of the event study shows up as much on no-news names, so the same score on every name
# and on NONEWS names tests whether B modulates news drift or every move.
_reg71("ctrl_all", "Control: z[k] B[k] on every name with |z[k]| >= 0.5, news or not, decayed "
       "over rows k+1 .. k+10", ev="all")  # fmt: skip
_reg71("ctrl_nonews", "Control: z[k] B[k] on NONEWS names (no article of any kind on k), |z| >= "
       "0.5, decayed over rows k+1 .. k+10", ev="nonews")  # fmt: skip

# ---- NW71 batch 4 (post-hoc, labelled; after batches 1-3 and the second event study): B adds
# nothing to the matched control (NW2 __h10) and the busy dummy loses, except B from the article
# total (variant b); busy-day drift sits in the least liquid tercile (event study, return units).
# Does the paper's own setting (earnings news) show it here? Is the variant-b reading robust?
_reg71("ern", "Post-hoc: the paper's setting: z[k] B[k] on names with a NARROW earnings article "
       "in the close-to-close window of k, |z| >= 0.5, decayed over rows k+1 .. k+10", ev="ern")  # fmt: skip
_reg71("ern_ctrl", "Post-hoc control for __ern: z[k] alone on the same earnings events", ev="ern",
       form="none")  # fmt: skip
_reg71("ern_busy", "Post-hoc: z[k] on earnings events with B >= 0.8 only", ev="ern", form="hi")
_reg71("tot_inv", "Post-hoc contrast for __tot: the inverted weight z[k] (1 - B_tot[k])", bk="tot",
       form="inv")  # fmt: skip
_reg71("tot_busy", "Post-hoc: z[k] on events with B_tot >= 0.8 only (variant b as a dummy)",
       bk="tot", form="hi")  # fmt: skip
_reg71("tot_h21", "Post-hoc: as __tot, decayed over 21 sessions", bk="tot", H=21)
_reg71("small", "Post-hoc: as main, small half only (market-cap rank > 1,000)", small=True)
_reg71("tot_small", "Post-hoc: as __tot, small half only", bk="tot", small=True)


# =========================================================================== NW73
# NW73 ``stale_news_fade``: some investors trade on an article without checking that it repeats
# what is already known, so the reaction to a stale article is an overreaction that reverses
# within a week (Tetlock 2011). Report: docs/alpha_research/reports/news/NW73.md. Data, windows,
# LIST rule, share-class spread, z, z1530 and the earnings flags as NW1/NW2 (above).
# Text (licence): title + teaser, and the HTML body for ``__body``, are read in memory only to
# compute token-overlap numbers. No text or token is kept, cached, logged or printed; the disk
# cache (under the gitignored data/ tree) holds numbers only.
# - Tokens T(a): lower-cased, tags stripped, split on non-alphanumerics, less a fixed English
#   stop-word list and the company's own tickers on the article.
# - stale(a), per article x company (non-LIST articles; a company = every line of one CIK): max
#   over the company's 10 most recent earlier non-LIST articles b within 30 calendar days of
#   |T(a) & T(b)| / |T(a)|. b counts only if published before a and its final version
#   (``last_updated``) is no later than a's, so every input is known once a's own final version
#   is. NaN without such b ("needs at least one earlier article").
# - Body (variant e): tokens of title + teaser + body text on both sides; articles without a
#   body keep their title + teaser value.
# - Structural (variant c, no overlap): an earlier non-LIST article of the company with the same
#   ticker list and a shared channel group (N3; no group counts as its own group) in the
#   R-window of one of the 5 sessions before, or a W_UPD word in the title; 1 or 0.
# - ST[k]: mean stale over the company's non-LIST articles in the R-window of k whose final
#   version is known by the 15:30 cut-off of k+1 (known_safe <= k+1). Event rows: used from k+1.
# - Event (catalogue): |z[k]| >= 0.75, not ERNX[k], ST[k] defined; x = -z[k] ST[k];
#   DECAY(x, k+1, 5); a newer event replaces the older one. Gated, transform z; sessions with
#   fewer than 30 live names are NaN.

D73 = "NW73"
H73 = "days"
B73 = "r2_nw73_stale_news_fade"
_NW73_V = "v2"  # bump when the per-article build below changes (disk cache key); v2: PIT company
_STOP73_TXT = (
    "a about above after again against all am an and any are aren as at be because been before "
    "being below between both but by can cannot could couldn d did didn do does doesn doing don "
    "down during each few for from further had hadn has hasn have haven having he her here hers "
    "herself him himself his how i if in into is isn it its itself just ll m ma me more most "
    "mustn my myself no nor not now o of off on once only or other our ours ourselves out over "
    "own re s same shan she should shouldn so some such t than that the their theirs them "
    "themselves then there these they this those through to too under until up ve very was "
    "wasn we were weren what when where which while who whom why will with won would wouldn y "
    "you your yours yourself yourselves"
)  # fmt: skip
_STOP73 = frozenset(_STOP73_TXT.split())
_W_UPD = frozenset(("update", "updated", "correction"))
_GRP73 = (
    ("earnings", "guidance"), ("m&a", "m\\u0026a"), ("rumors",), ("asset sales",),
    ("offerings", "financing"), ("buybacks", "dividends"), ("stock split",), ("management",),
    ("contracts",), ("fda",), ("legal",), ("short sellers", "short ideas"), ("insider trades",),
    ("hedge funds",), ("ipos",), _PROMO, _ANA, _WRAP,
)  # fmt: skip


def _cc73(p, rows: np.ndarray, cols: np.ndarray) -> np.ndarray:
    """Company code (>= 0) of each (row, column): ``panel.company_at`` shifted by N."""
    return company_at(p, rows, cols) + p.N


_NW73_COLS = ("id", "cc", "kr", "rr", "ks", "npv", "st", "stu", "sc")


def _nw73_build(c: Ctx, body: bool = True):
    """Per (article, company) numbers for every non-LIST article linked to a panel line, as a
    polars frame with columns ``_NW73_COLS``: ``cc`` company code (``Panel.company`` on the
    publication row), ``kr`` / ``rr`` K- and R-window rows, ``ks`` known_safe row (NW41), ``npv`` earlier articles that count,
    ``st`` title + teaser staleness, ``stu`` the same with body text (NaN without a body), ``sc``
    the structural flag. Reads only articles published before the day after the panel's last
    session; text is tokenised in memory and dropped."""
    import collections
    import datetime as dt
    import re
    import sys

    import polars as pl

    from veyra import config
    from veyra.benzinga.news import html_to_text
    from veyra.qa.nyse_calendar import early_closes

    p = c.p
    dts = p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
    lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)
    root = config.DATA_DIR / "clean" / "benzinga"
    L = _nw_links(c).filter(~pl.col("lst")).select("id", "kr", "rr", "col")
    empty = pl.DataFrame({k: [] for k in _NW73_COLS}, schema={
        "id": pl.Int64, "cc": pl.Int64, "kr": pl.Int64, "rr": pl.Int64, "ks": pl.Int64,
        "npv": pl.Int32, "st": pl.Float32, "stu": pl.Float32, "sc": pl.Float32,
    })  # fmt: skip
    if L.height == 0:
        return empty
    # company of the line on the article's publication row (``Panel.company``)
    L = L.with_columns(pl.Series("cc", _cc73(p, L["rr"].to_numpy(), L["col"].to_numpy())))
    A = L.group_by(["id", "cc"]).agg(pl.col("kr").min(), pl.col("rr").min())
    ids = A.select("id").unique()
    # the company's own tickers on the article (removed from its tokens)
    pos = {s: i for i, s in enumerate(p.ids)}
    nt = (
        pl.scan_parquet(root / "news_tickers.parquet")
        .filter(pl.col("security_id").is_not_null() & (pl.col("published") < hi)
                & (pl.col("published") >= lo))
        .select("id", "ticker", "security_id")
        .collect()
        .join(ids, on="id", how="semi")
    )  # fmt: skip
    col2 = np.array([pos.get(s, -1) for s in nt["security_id"].to_list()], dtype=np.int64)
    nt = nt.join(L.group_by("id").agg(pl.col("rr").min().alias("_rr")), on="id", how="left")
    rr2 = nt["_rr"].fill_null(0).to_numpy()
    cc2 = _cc73(p, rr2, np.maximum(col2, 0))
    nt = nt.drop("_rr").with_columns(pl.Series("cc", np.where(col2 >= 0, cc2, -1)))
    own = (
        nt.filter(pl.col("cc") >= 0)
        .group_by(["id", "cc"])
        .agg(pl.col("ticker").str.to_lowercase().unique().alias("own"))
    )  # fmt: skip
    gbits = pl.lit(0, dtype=pl.Int32)
    for i, labs in enumerate(_GRP73):
        has = pl.col("channels").list.eval(pl.element().is_in(list(labs))).list.any()
        gbits = gbits + has.fill_null(False).cast(pl.Int32) * (1 << i)
    meta = (
        pl.scan_parquet(root / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select(
            "id", "published", "last_updated", pl.col("body_len").fill_null(0),
            pl.col("tickers").list.sort().list.join(",").fill_null("").alias("tick"),
            gbits.alias("g"),
        )
        .collect()
        .unique("id", keep="first")
        .join(ids, on="id", how="semi")
    )  # fmt: skip
    A = A.join(meta, on="id", how="inner").join(own, on=["id", "cc"], how="left")
    # known_safe row: the later of the K-window row and the first session whose 15:30 cut-off
    # is at or after last_updated (NW41)
    lu = A["last_updated"].fill_null(A["published"]).dt.convert_time_zone("America/New_York")
    ldate = lu.dt.date().to_numpy().astype("datetime64[D]")
    mins = (lu.dt.hour().cast(pl.Int32) * 60 + lu.dt.minute().cast(pl.Int32)).to_numpy()
    early = np.array(sorted(early_closes(d0.year - 1, d1.year + 1)), dtype="datetime64[D]")
    cut = np.where(np.isin(ldate, early), 12 * 60 + 30, 15 * 60 + 30)
    lrow = np.searchsorted(dts, np.where(mins > cut, ldate + np.timedelta64(1, "D"), ldate))
    A = A.with_columns(
        pl.Series("ks", np.maximum(A["kr"].to_numpy(), lrow).astype(np.int64)),
        pl.col("published").dt.epoch("us").alias("pub"),
        pl.max_horizontal(pl.col("published"), pl.col("last_updated").fill_null(pl.col("published")))
        .dt.epoch("us").alias("tau"),
        pl.col("published").dt.year().alias("yr"),
    ).sort(["pub", "id", "cc"])  # fmt: skip
    n = A.height
    npv = np.zeros(n, dtype=np.int32)
    st = np.full(n, np.nan, dtype=np.float32)
    stu = np.full(n, np.nan, dtype=np.float32)
    sc = np.zeros(n, dtype=np.float32)
    tag_re, sp_re = re.compile(r"<[^>]*>"), re.compile(r"[^a-z0-9]+")

    def toks(s: str) -> set[str]:
        return {sys.intern(w) for w in sp_re.split(tag_re.sub(" ", s.lower()))} - _STOP73 - {""}

    d30 = 30 * 86400 * 10**6
    hist: dict[int, collections.deque] = collections.defaultdict(collections.deque)
    last_sc: dict[tuple, tuple[int, int]] = {}
    yrs = A["yr"].to_numpy()
    bdir = root / "news_body"
    i0 = 0
    for y in np.unique(yrs):
        i1 = i0 + int((yrs == y).sum())
        ch = A.slice(i0, i1 - i0)
        cid = ch.select("id").unique()
        tx = (
            pl.scan_parquet(root / "news.parquet")
            .filter((pl.col("published") < hi) & (pl.col("published") >= lo)
                    & pl.col("id").is_in(cid["id"]))
            .select("id", pl.col("title").fill_null(""), pl.col("teaser").fill_null(""))
            .collect()
            .unique("id", keep="first")
        )  # fmt: skip
        title = dict(zip(tx["id"].to_list(), tx["title"].to_list(), strict=True))
        teaser = dict(zip(tx["id"].to_list(), tx["teaser"].to_list(), strict=True))
        del tx
        bod: dict[int, str] = {}
        if body:
            bid = ch.filter(pl.col("body_len") > 0).select("id").unique()
            # bodies are stored by UTC publication year; never a year after the panel's end
            files = [bdir / f"{y}.parquet"] if y <= d1.year else []
            files = [f for f in files if f.exists()]
            if files and bid.height:
                bx = (
                    pl.scan_parquet(files).filter(pl.col("id").is_in(bid["id"]))
                    .select("id", "body").collect().unique("id", keep="first")
                )  # fmt: skip
                bod = dict(zip(bx["id"].to_list(), bx["body"].to_list(), strict=True))
                del bx
        cols = [ch[k].to_list() for k in ("id", "cc", "pub", "tau", "rr", "tick", "g", "own",
                                          "body_len")]  # fmt: skip
        last_id, base, ubase, upd = None, set(), None, False
        for j, (aid, cv, pub, tau, rr, tick, g, ownl, bl) in enumerate(zip(*cols, strict=True)):
            i = i0 + j
            if aid != last_id:
                tt = title.get(aid, "")
                upd = not _W_UPD.isdisjoint(sp_re.split(tag_re.sub(" ", tt.lower())))
                base = toks(tt + " " + teaser.get(aid, ""))
                b = bod.get(aid) if bl else None
                ubase = (base | toks(html_to_text(b))) if b else None
                last_id = aid
            drop = set(ownl or ())
            Ta = base - drop
            Tu = (ubase - drop) if ubase is not None else None
            hq = hist[cv]
            while hq and pub - hq[0][0] > d30:
                hq.popleft()
            k, s1, s2 = 0, -1.0, -1.0
            for pb, tb, Tb, Tub in reversed(hq):
                if pb >= pub or tb > tau:
                    continue
                k += 1
                if Ta:
                    s1 = max(s1, len(Ta & Tb) / len(Ta))
                if Tu:
                    s2 = max(s2, len(Tu & Tub) / len(Tu))
                if k == 10:
                    break
            npv[i] = k
            if k and Ta:
                st[i] = s1
            if k and Tu:
                stu[i] = s2
            hq.append((pub, tau, Ta, Tu if Tu is not None else Ta))
            if len(hq) > 40:
                hq.popleft()
            # structural: same ticker list and channel group in the R-window of k-5 .. k-1
            hit = upd
            for bit in [q for q in range(len(_GRP73)) if g >> q & 1] or [31]:
                key = (cv, tick, bit)
                lr, pr = last_sc.get(key, (-99, -99))
                cand = lr if lr < rr else pr
                hit = hit or 1 <= rr - cand <= 5
                if lr != rr:
                    last_sc[key] = (rr, lr)
            sc[i] = 1.0 if hit else 0.0
        del title, teaser, bod, cols
        i0 = i1
    return A.select("id", "cc", "kr", "rr", "ks").with_columns(
        pl.Series("npv", npv), pl.Series("st", st), pl.Series("stu", stu), pl.Series("sc", sc)
    )  # fmt: skip


def _nw73_tab(c: Ctx):
    """``_nw73_build`` for the panel, kept on disk (numbers only) under the research directory,
    keyed on the version, the panel's sessions, lines and CIKs, and the Benzinga tables."""
    import hashlib
    import os

    import polars as pl

    from veyra.research import panel as P
    from veyra.research import sources

    key = "nw73_tab"
    if key in c._cache:
        return c._cache[key]
    p = c.p
    h = hashlib.blake2b(digest_size=8)
    h.update(f"{_NW73_V}|".encode())
    h.update(np.ascontiguousarray(p.dates).view(np.uint8))
    h.update("|".join(p.ids).encode())
    h.update("|".join(x or "" for x in p.cik).encode())
    h.update(np.ascontiguousarray(companies(p)).view(np.uint8))
    h.update(sources.files(("clean/benzinga/news.parquet", "clean/benzinga/news_tickers.parquet",
                            "clean/benzinga/news_body/*.parquet")).encode())  # fmt: skip
    path = P.research_dir() / "r2_nw73" / f"stale_{h.hexdigest()}.parquet"
    if path.exists():
        tab = pl.read_parquet(path)
    else:
        tab = _nw73_build(c)
        if tab.height:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_name(f"{path.stem}.{os.getpid()}.tmp.parquet")
            tab.write_parquet(tmp)
            try:
                os.replace(tmp, path)
            except OSError:
                tmp.unlink(missing_ok=True)
    c._cache[key] = tab
    return tab


def _nw73_day(c: Ctx, what: str) -> np.ndarray:
    """(T, N) day means as ``ctx.get`` keys (seedable). R-window of k at row k (event rows:
    delay to use), over the company's non-LIST articles whose final version is known by the
    cut-off of k+1: "st" mean stale (articles with an earlier article), "stu" the same with
    body text where there is a body, "st0" stale with articles that have no earlier article at
    0, "sc" mean structural flag (every article). K-window (known by 15:30 of row t): "stk"
    mean stale of the articles known by t (final version known by t). NaN: no such article."""
    import polars as pl

    def f():
        tab = _nw73_tab(c)
        L = _nw_links(c).filter(~pl.col("lst")).select("id", "rr", "col")
        out = np.full(c.p.ret.shape, np.nan, dtype=np.float32)
        if L.height == 0 or tab.height == 0:
            return out
        cc = _cc73(c.p, L["rr"].to_numpy(), L["col"].to_numpy())
        L = L.with_columns(pl.Series("cc", cc)).drop("rr")
        win = "kr" if what == "stk" else "rr"
        ok = pl.col("ks") <= (pl.col("kr") if what == "stk" else pl.col("rr") + 1)
        val = {
            "st": pl.col("st"), "stk": pl.col("st"), "sc": pl.col("sc"),
            "stu": pl.when(pl.col("stu").is_not_nan()).then(pl.col("stu")).otherwise(pl.col("st")),
            "st0": pl.when(pl.col("npv") == 0).then(pl.lit(0.0, pl.Float32)).otherwise(pl.col("st")),
        }[what]  # fmt: skip
        T = tab.filter(ok).select("id", "cc", win, val.alias("v")).filter(
            pl.col("v").is_not_null() & pl.col("v").is_not_nan()
        )  # fmt: skip
        J = T.join(L, on=["id", "cc"], how="inner")
        r, k = J[win].to_numpy(), J["col"].to_numpy()
        v = J["v"].to_numpy().astype(np.float64)
        m = (r >= 0) & (r < c.p.T)
        s = np.zeros(out.shape, dtype=np.float64)
        n = np.zeros(out.shape, dtype=np.float64)
        np.add.at(s, (r[m], k[m]), v[m])
        np.add.at(n, (r[m], k[m]), 1.0)
        with np.errstate(invalid="ignore", divide="ignore"):
            out = np.where(n > 0, s / n, np.nan).astype(np.float32)
        return out

    return c.get(f"r2nw73_{what}", f)


def _nw73(c: Ctx, *, st: str = "st", zmin: float = 0.75, zmax: float | None = None, H: int = 5,
          form: str = "mult", hi: float = 0.6, lo: float = 0.2,
          small: bool | None = None) -> np.ndarray:  # fmt: skip
    """NW73 on R-window events of session k (|z[k]| >= ``zmin``, not ERNX[k], staleness sv[k] =
    ``_nw73_day(c, st)`` defined), scored from row k+1 with DECAY(., k+1, H). ``form``: "mult"
    x = -z sv (catalogue), "none" x = -z on the same events (matched control), "hi" -z on events
    with sv >= ``hi`` only, "lo" +z on events with sv <= ``lo`` only (fresh news continues),
    "spread" both of those in one book, "cen" -z (sv - the median sv of the session's events
    on universe members).
    ``small``: size half at the close of k (row k+1's rule)."""
    import warnings

    z = _z(c)
    sv = _nw73_day(c, st)
    m = ~_ernx(c) & (np.abs(z) >= zmin) & np.isfinite(sv)
    if zmax is not None:
        m &= np.abs(z) < zmax
    if small is not None:
        sm = np.zeros(z.shape, dtype=bool)
        sm[:-1] = _small(c)[1:]
        m &= sm if small else ~sm
    if form == "mult":
        v = -z * sv
    elif form == "none":
        v = -z
    elif form == "hi":
        m &= sv >= hi
        v = -z
    elif form == "lo":
        m &= sv <= lo
        v = z
    elif form == "spread":
        m &= (sv >= hi) | (sv <= lo)
        v = np.where(sv >= hi, -z, z)
    else:  # "cen"
        with np.errstate(all="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(np.where(m & c.univ, sv, np.nan), axis=1, keepdims=True)
        v = -z * (sv - med)
    return _min_live(c, _events(np.asarray(v, dtype=np.float32), m, H, 1, "decay"))


def _nw73_1530(c: Ctx, *, H: int = 5, zmin: float = 0.75, form: str = "mult", hi: float = 0.6,
               lo: float = 0.2) -> np.ndarray:  # fmt: skip
    """[1530] event at row t: non-LIST articles known by 15:30 of t whose final version is known
    by then, with staleness Sk[t] (``stk``), no earnings article (K-window of t or R-window of
    t-1), |z1530[t]| >= ``zmin``. Row t scores -z1530[t] w; rows t+1 .. t+H-1 score -z[t] w on
    the same linear decay. ``form``: "mult" w = Sk (catalogue); "spread" w = 1 where Sk >=
    ``hi`` and -1 where Sk <= ``lo`` (other events dropped)."""
    z15 = _z1530(c)
    sv = _nw73_day(c, "stk")
    m = (np.abs(z15) >= zmin) & ~_ernx_k(c) & np.isfinite(sv)
    if form == "spread":
        m &= (sv >= hi) | (sv <= lo)
        sv = np.where(sv >= hi, np.float32(1.0), np.float32(-1.0))
    today = np.where(m & np.isfinite(z15), -z15 * sv, np.float32(np.nan))
    later = _events(-_z(c) * sv, m, H - 1, start=1, shape="decay") * ((H - 1) / np.float32(H))
    s = np.where(np.isfinite(today), today, later).astype(np.float32)
    return _min_live(c, s)


def _reg73(suffix: str, desc: str, *, fn=None, **kw):
    name = B73 + (f"__{suffix}" if suffix else "")
    g = fn or _nw73

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D73, desc, horizon=H73, transform="z", gated=True)(f)


# ---- NW73 batch 1: the catalogue's variants (a)-(e), the matched control and contrasts
_reg73("", "Fade moves on stale news: -z[k] (industry-adjusted move over sigma63) x ST[k], the "
       "mean token overlap of the day's non-LIST articles (title + teaser) with the company's "
       "10 previous articles within 30 days, on sessions with |z| >= 0.75 and no NARROW "
       "earnings article on k or k-1; decayed over rows k+1 .. k+5 (variant a)")  # fmt: skip
_reg73("d60", "As main with a dummy: -z[k] on events with ST >= 0.6 only (variant b)",
       form="hi")  # fmt: skip
_reg73("struct", "Structural staleness, no overlap: -z[k] x the share of the day's articles with "
       "an earlier article of the same ticker list and channel group in the 5 sessions before, "
       "or an update / correction word in the title (variant c)", st="sc")  # fmt: skip
_reg73("struct_d", "Structural staleness as a dummy: -z[k] on events where at least half the "
       "day's articles are structurally stale (variant c)", st="sc", form="hi", hi=0.5)  # fmt: skip
_reg73("fresh", "Contrast leg: +z[k] on events with ST <= 0.2 (fresh news continues; variant d)",
       form="lo")  # fmt: skip
_reg73("spread", "Both legs in one book: -z[k] where ST >= 0.6, +z[k] where ST <= 0.2 (variants "
       "b + d)", form="spread")  # fmt: skip
_reg73("body", "As main with body text: overlap of title + teaser + body tokens where the "
       "article has a body, title + teaser otherwise (variant e)", st="stu")  # fmt: skip
_reg73("ctrl_z", "Matched control: -z[k] on the same events as the main, no staleness weight",
       form="none")  # fmt: skip
_reg73("cen", "-z[k] x (ST[k] - the median ST of the session's events): stale moves faded, "
       "fresh ones followed, size held by z", form="cen")  # fmt: skip
_reg73("hist0", "As main with articles that have no earlier article within 30 days counted as "
       "fully fresh (ST 0) instead of left out", st="st0")  # fmt: skip

# ---- NW73 batch 2 (planned with batch 1): horizon, move size, size halves, 15:30 entry
_reg73("h3", "As main, decayed over rows k+1 .. k+3", H=3)
_reg73("h10", "As main, decayed over rows k+1 .. k+10", H=10)
_reg73("z2", "As main on large moves only, |z[k]| >= 2", zmin=2.0)
_reg73("small", "As main, small half only (market-cap rank > 1,000)", small=True)
_reg73("large", "As main, large half only (market-cap rank <= 1,000)", small=False)
_reg73("1530", "[1530] articles known by 15:30 of t (final version known by then), not earnings, "
       "|z1530[t]| >= 0.75: -z1530[t] x their mean staleness at row t, then -z[t] x the same "
       "staleness decayed over t+1 .. t+4", fn=_nw73_1530)  # fmt: skip

# ---- NW73 batch 3 (post-hoc, labelled; after batch 1): the fade of stale news is flat at h0
# (main 0.05, ST >= 0.6 dummy -0.06) while the contrast leg works (fresh news, +z where ST <= 0.2:
# 0.42; both legs: 0.67). The ex event study had shown that news days whose articles have no
# earlier article continue (k+2..k+11 +0.06%), so they belong with the fresh leg. Plateau of the
# two cut-offs, body text, size halves, a structural contrast and the 15:30 entry of the spread.
_reg73("fresh0", "Post-hoc: +z[k] on events with ST0 <= 0.2, where an article without an earlier "
       "article within 30 days counts as fresh (ST 0)", st="st0", form="lo")  # fmt: skip
_reg73("spread0", "Post-hoc: as __spread on ST0 (articles without an earlier article count as "
       "fresh)", st="st0", form="spread")  # fmt: skip
_reg73("spread_b", "Post-hoc: as __spread with cut-offs 0.5 / 0.25", form="spread", hi=0.5,
       lo=0.25)  # fmt: skip
_reg73("spread_c", "Post-hoc: as __spread with cut-offs 0.7 / 0.15", form="spread", hi=0.7,
       lo=0.15)  # fmt: skip
_reg73("spread_body", "Post-hoc: as __spread on the body-text staleness (variant e)", st="stu",
       form="spread")  # fmt: skip
_reg73("spread_small", "Post-hoc: as __spread, small half only", form="spread", small=True)
_reg73("spread_large", "Post-hoc: as __spread, large half only", form="spread", small=False)
_reg73("struct_spread", "Post-hoc: structural contrast: -z[k] where at least half the day's "
       "articles are structurally stale, +z[k] where none is", st="sc", form="spread", hi=0.5,
       lo=0.0)  # fmt: skip
_reg73("1530_spread", "Post-hoc [1530]: as __1530 with the two legs: -z1530[t] (then -z[t]) where "
       "the staleness of the articles known by 15:30 of t is >= 0.6, +z where it is <= 0.2",
       fn=_nw73_1530, form="spread")  # fmt: skip


# =========================================================================== NW78
# NW78 ``same_article_laggard``: a two-company story concerns both firms; when one moves and the
# other does not, the laggard has not been priced yet. Report:
# docs/alpha_research/reports/news/NW78.md. Data, windows, LIST rule, share-class spread, z and
# z1530 as NW1/NW2 (above). Ticker links and channel labels only; no headline or article text.
# - Articles: non-LIST, no analyst channel (ANA), no m&a channel (target and acquirer diverge by
#   design), with exactly ``nt`` tickers (2; 3 for variant b) that map to ``nt`` different
#   universe companies (primary lines) at the article's row. The article is the link; no graph.
#   One event per (session, name, partner set), however many such articles the pair has.
# - Wide sets (``nt`` 0, added after the ex event study): articles with 2-5 tickers of which at
#   least two are universe companies; a name's partners are the other universe companies on any
#   of its such articles that session, and its reference is the partner with the largest |z|.
# - Partners: (T, N, S) arrays of the partner columns of each universe name at the article's
#   row: R-window of k (published from the close of k-1 to the close of k; event rows, used
#   from row k+1) or K-window (known by 15:30 of t). ``ctx.get`` keys, so a leak test can seed
#   them. S = 4 slots (pairs: 4 partners; triples: 2 articles of 2 partners; wide: 8 partners).
# - Event (catalogue), per pair: d = z_A[k] - z_B[k]; |d| >= 1.5 and max(|z_A|, |z_B|) >= 1.5.
#   The laggard (smaller |z|) gets x = sign(z_lead) |d| / 2 = (z_lead - z_lag) / 2; the leader
#   holds no position. A name with several events in one session takes their mean. DECAY(x,
#   k+1, 3); a newer event replaces the older one. Transform z.
# - Book: ungated (every other universe name scores 0 on a session with a live event; sessions
#   without one are NaN). The catalogue's events are about 1.3 a session (3 live names at H =
#   3): the gated book (live names neutralised among themselves, 30-name floor) would be empty,
#   and an industry with one live name leaves it no position. So each laggard is traded against
#   its industry instead.
# - Three-ticker articles (variant b): the leader is the largest |z| of the three; each other
#   member with |z_lead - z_i| >= 1.5 (and |z_lead| >= 1.5) is a laggard, x = (z_lead - z_i) / 2.
# - 15:30 version: articles known by 15:30 of t; roles, event rule and x from z1530[t] at row t;
#   rows t+1 .. t+H-1 score (z_lead[t] - z_lag[t]) / 2 from the full-day moves of the same roles,
#   on the same decay.

D78 = "NW78"
H78 = "days"
B78 = "r2_nw78_same_article_laggard"
_S78 = 4  # partner slots per name and session (pairs, triples)
_SW78 = 8  # partner slots for the wide sets
_MNA78 = ("m&a", "m\\u0026a")
_CH78 = {"con": ("contracts",), "leg": ("legal",), "fda": ("fda",)}


def _nw78_flags(c: Ctx):
    """Channel flags per article (articles published in the panel's span): polars frame ``id``,
    ``mna`` and one column per ``_CH78`` group."""
    import datetime as dt

    import polars as pl

    from veyra import config

    key = "nw78_flags"
    if key in c._cache:
        return c._cache[key]
    dts = c.p.dates.astype("datetime64[D]")
    d0, d1 = dts[0].item(), dts[-1].item()
    hi = dt.datetime.combine(d1 + dt.timedelta(days=1), dt.time(), tzinfo=dt.UTC)
    lo = dt.datetime.combine(d0, dt.time(), tzinfo=dt.UTC)

    def has(labs):
        return pl.col("channels").list.eval(pl.element().is_in(list(labs))).list.any()

    df = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
        .filter((pl.col("published") < hi) & (pl.col("published") >= lo))
        .select("id", has(_MNA78).fill_null(False).alias("mna"),
                *(has(v).fill_null(False).alias(k) for k, v in _CH78.items()))
        .collect()
        .unique("id", keep="first")
    )  # fmt: skip
    c._cache[key] = df
    return df


def _nw78_partners(c: Ctx, window: str = "rr", nt: int = 2, ch: str | None = None) -> np.ndarray:
    """(T, N, S) float32 partner columns of each universe name on its articles at their
    ``window`` row ("rr": R-window of k, event rows; "kr": known by 15:30 of t); NaN in empty
    slots. nt = 2: articles with two tickers, two universe companies, one partner per slot; nt =
    3: three of each, the two partners of one article in slots (2j, 2j+1); nt = 0 (wide): 2-5
    tickers with at least two universe companies, the union of the session's partners, one per
    slot (``_SW78`` slots). ``ch``: only articles with that channel group (``_CH78``)."""
    import polars as pl

    def f():
        T, N = c.p.T, c.p.N
        fl = _nw78_flags(c).filter(~pl.col("mna"))
        if ch is not None:
            fl = fl.filter(pl.col(ch))
        nsel = (pl.col("n") >= 2) & (pl.col("n") <= 5) if nt == 0 else pl.col("n") == nt
        L = (
            _nw_links(c).filter(nsel & ~pl.col("lst") & ~pl.col("ana"))
            .join(fl.select("id"), on="id", how="inner")
            .select("id", pl.col(window).alias("r"), "col")
        )  # fmt: skip
        r, k = L["r"].to_numpy(), L["col"].to_numpy()
        ok = (r >= 0) & (r < T)
        ok[ok] = c.univ[r[ok], k[ok]]
        L = L.filter(pl.Series(ok)).unique(["id", "r", "col"])
        nu = pl.len().over("id", "r")
        L = L.filter(nu >= 2 if nt == 0 else nu == nt)  # universe companies on the article
        if nt in (0, 2):
            E = (
                L.join(L.rename({"col": "p0"}), on=["id", "r"])
                .filter(pl.col("col") != pl.col("p0"))
                .select("r", "col", "p0")
            )  # fmt: skip
            pc = ["p0"]
        else:
            E = (
                L.join(L.rename({"col": "p0"}), on=["id", "r"])
                .join(L.rename({"col": "p1"}), on=["id", "r"])
                .filter((pl.col("col") != pl.col("p0")) & (pl.col("col") != pl.col("p1"))
                        & (pl.col("p0") < pl.col("p1")))
                .select("r", "col", "p0", "p1")
            )  # fmt: skip
            pc = ["p0", "p1"]
        S = _SW78 if nt == 0 else _S78
        E = E.unique().sort(["r", "col", *pc])
        E = E.with_columns(pl.int_range(pl.len()).over("r", "col").alias("slot"))
        E = E.filter(pl.col("slot") < S // len(pc))
        out = np.full((T, N, S), np.nan, dtype=np.float32)
        rr, cc = E["r"].to_numpy(), E["col"].to_numpy()
        sl = E["slot"].to_numpy() * len(pc)
        for j, name in enumerate(pc):
            out[rr, cc, sl + j] = E[name].to_numpy().astype(np.float32)
        return out

    return c.get(f"r2nw78_{window[0]}{nt}{ch or ''}", f)


def _nw78_x(c: Ctx, P: np.ndarray, nt: int, za: np.ndarray, zv: np.ndarray, *,
            role: str = "lag", form: str = "x", zmin: float = 1.5, dmin: float = 1.5,
            size: str | None = None) -> np.ndarray:  # fmt: skip
    """(T, N) value at the event rows of the partner array ``P`` (NaN elsewhere). Roles (leader:
    the largest |z| of the article, or of the name's wide partner set) and the event rule
    (|z_lead - z_lag| >= ``dmin``, |z_lead| >= ``zmin``) from ``za``; values from ``zv`` (the
    same array except in the 15:30 version's later rows). Per name and session, the mean over
    its events of:
    - role "lag" (the name is a laggard): form "x" (z_lead - z_own) / 2 (catalogue), "lead"
      z_lead / 2 (the partner's move only), "own" -z_own / 2 (the laggard's own reversal);
    - role "lead" (the name is the leader): -z_own / 2 (the mirror: fade the leader);
    - role "both" (pairs): (z_partner - z_own) / 2 for laggard and leader alike (convergence).
    ``size``: laggard events where the laggard's market cap at the close of k is "small"er or
    "big"ger than the leader's."""
    T, N, S = P.shape
    rows = np.arange(T)[:, None]
    tot = np.zeros((T, N), dtype=np.float64)
    cnt = np.zeros((T, N), dtype=np.float32)
    mc = c.fund("mcap") if size else None
    step = {2: 1, 3: 2, 0: S}[nt]
    aa = np.abs(za)
    with np.errstate(invalid="ignore"):
        for j in range(0, S, step):
            own = np.isfinite(za) & np.isfinite(zv)
            best = np.full((T, N), -1.0, dtype=np.float32)  # largest partner |z| so far
            ref = np.zeros((T, N), dtype=np.int64)
            nval = np.zeros((T, N), dtype=np.int8)
            idx, val = [], []
            for q in range(step):
                pj = P[:, :, j + q]
                v = np.isfinite(pj)
                ii = np.where(v, np.rint(pj), 0).astype(np.int64)
                v &= (ii >= 0) & (ii < N)
                ii = np.where(v, ii, 0)
                ap = np.abs(za[rows, ii])
                v &= np.isfinite(ap)
                up = v & (ap > best)
                best = np.where(up, ap, best)
                ref = np.where(up, ii, ref)
                nval += v
                idx.append(ii)
                val.append(v)
            ok = own & ((nval == step) if nt == 3 else (nval >= 1))
            if not ok.any():
                continue
            ra, rv = za[rows, ref], zv[rows, ref]
            ok &= np.isfinite(rv)
            lag = ok & (aa < best) & (np.abs(ra - za) >= dmin) & (best >= zmin)
            far = np.zeros((T, N), dtype=bool)
            for ii, v in zip(idx, val, strict=True):
                far |= v & (np.abs(za - za[rows, ii]) >= dmin)
            lead = ok & (aa > best) & far & (aa >= zmin)
            if size is not None:
                mr = mc[rows, ref]
                lag &= (mc < mr) if size == "small" else (mc > mr)
            if role == "lag":
                m = lag
                x = {"x": (rv - zv) / 2, "lead": rv / 2, "own": -zv / 2}[form]
            elif role == "lead":
                m = lead
                x = -zv / 2
            else:
                m = lag | lead
                x = (rv - zv) / 2
            tot += np.where(m, x, 0.0)
            cnt += m
            del lag, lead, m, x, ra, rv, ok, far, best, ref
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(cnt > 0, tot / np.maximum(cnt, 1), np.nan).astype(np.float32)


def _nw78(c: Ctx, *, nt: int = 2, ch: str | None = None, role: str = "lag", form: str = "x",
          H: int = 3, zmin: float = 1.5, dmin: float = 1.5, size: str | None = None,
          gate: int = 0) -> np.ndarray:  # fmt: skip
    """NW78 on R-window articles of session k: the event value of ``_nw78_x`` at row k, placed
    at row k+1 and decayed linearly over H rows; ungated (``_vs_all``), or with ``gate`` > 0
    the live names only, NaN on sessions with fewer than ``gate`` of them."""
    z = _z(c)
    x = _nw78_x(c, _nw78_partners(c, "rr", nt, ch), nt, z, z, role=role, form=form, zmin=zmin,
                dmin=dmin, size=size)  # fmt: skip
    s = _events(x, np.isfinite(x), H, 1, "decay")
    return _min_live(c, s, gate) if gate else _vs_all(c, s)


def _nw78_1530(c: Ctx, *, nt: int = 2, H: int = 3, role: str = "lag", form: str = "x",
               zmin: float = 1.5, dmin: float = 1.5) -> np.ndarray:  # fmt: skip
    """[1530] articles known by 15:30 of t; roles, event rule and value from z1530[t] at row t;
    rows t+1 .. t+H-1 the value from the full-day z[t] of the same roles, on the same linear
    decay (1 - a/H at age a); ungated."""
    z15, z = _z1530(c), _z(c)
    P = _nw78_partners(c, "kr", nt)
    kw = dict(role=role, form=form, zmin=zmin, dmin=dmin)
    today = _nw78_x(c, P, nt, z15, z15, **kw)
    lx = _nw78_x(c, P, nt, z15, z, **kw)
    later = _events(lx, np.isfinite(today), H - 1, start=1, shape="decay")
    later = later * ((H - 1) / np.float32(H))
    s = np.where(np.isfinite(today), today, later).astype(np.float32)
    return _vs_all(c, s)


def _reg78(suffix: str, desc: str, *, fn=None, neutral: str | None = None, **kw):
    name = B78 + (f"__{suffix}" if suffix else "")
    g = fn or _nw78

    def f(p, c):
        return g(c, **kw)

    alpha(name, FAMILY, D78, desc, neutral=neutral, horizon=H78, transform="z",
          gated=bool(kw.get("gate")))(f)  # fmt: skip


# ---- NW78 batch 1 (planned before any result): the catalogue's variants (a)-(e), the 15:30
# entry, the two halves of x (partner's move, own reversal) as controls, the convergence pair
# and the laggard's relative size. Ungated: each laggard against every other name at 0.
_reg78("", "Two-company articles (exactly two tickers, two universe companies; not LIST, analyst "
       "or m&a) in the close-to-close window of k: where |z_A - z_B| >= 1.5 and max |z| >= 1.5 "
       "(z: industry-adjusted move over sigma63), the laggard (smaller |z|) scores (z_lead - "
       "z_lag) / 2, the leader nothing; decayed over rows k+1 .. k+3; every other universe name "
       "0 (variant a)")  # fmt: skip
_reg78("tri", "As main on three-ticker articles (three universe companies): leader = largest |z|; "
       "each other member with |z_lead - z_i| >= 1.5 scores (z_lead - z_i) / 2 (variant b)",
       nt=3)  # fmt: skip
for _k, _labs in _CH78.items():
    _reg78(_k, f"As main on {', '.join(_labs)}-channel articles only (variant c)", ch=_k)
_reg78("mirror", "Mirror (variant d): the leader of each event scores -z_lead / 2 (fade the "
       "mover), the laggard nothing", role="lead")  # fmt: skip
_reg78("h1", "As main, held one row (k+1; variant e)", H=1)
_reg78("h5", "As main, decayed over rows k+1 .. k+5 (variant e)", H=5)
_reg78("1530", "[1530] two-company articles known by 15:30 of t: roles and (z_lead - z_lag) / 2 "
       "from z1530[t] at row t, then from the full-day z[t] of the same roles decayed over t+1 "
       ".. t+2", fn=_nw78_1530)  # fmt: skip
_reg78("ctrl_lead", "Control (partner only): the laggard of each event scores z_lead / 2",
       form="lead")  # fmt: skip
_reg78("ctrl_own", "Control (own reversal only): the laggard of each event scores -z_lag / 2",
       form="own")  # fmt: skip
_reg78("pair", "Convergence pair: laggard and leader both score (z_partner - z_own) / 2 (main "
       "plus the leader faded by the same amount)", role="both")  # fmt: skip
_reg78("small_lag", "As main, events where the laggard's market cap at the close of k is below "
       "the leader's", size="small")  # fmt: skip
_reg78("big_lag", "As main, events where the laggard's market cap at the close of k is above "
       "the leader's", size="big")  # fmt: skip

# ---- NW78 batch 2 (added after the ex event study, before any evaluation): the catalogue's
# events are 1.3 a session (3 live names), and the laggard's drift is weak (k+2..k+4 +0.09%
# over matched names, t 0.7). Wider article sets for breadth: 2-5 tickers with at least two
# universe companies, the session's largest co-tagged mover as the leader; thresholds 1.5 / 1.0
# / 0 (11 events a session at 1.0), the hold, the 15:30 entry and the own-reversal control.
_reg78("wide", "Wide sets: articles with 2-5 tickers (at least two universe companies; not LIST, "
       "analyst or m&a) in the close-to-close window of k; leader = the co-tagged name with the "
       "largest |z| that session; a name with |z_lead - z_own| >= 1 and |z_lead| >= 1 above its "
       "own |z| scores (z_lead - z_own) / 2, decayed over rows k+1 .. k+3", nt=0, zmin=1.0,
       dmin=1.0)  # fmt: skip
_reg78("wide_strict", "As __wide at the catalogue's thresholds (1.5 / 1.5)", nt=0)
_reg78("wide_z0", "As __wide without thresholds (every name below its largest co-tagged mover)",
       nt=0, zmin=0.0, dmin=0.0)  # fmt: skip
_reg78("wide_h5", "As __wide, decayed over rows k+1 .. k+5", nt=0, zmin=1.0, dmin=1.0, H=5)
_reg78("wide_1530", "[1530] as __wide on articles known by 15:30 of t with z1530[t] at row t, "
       "then the full-day z[t] of the same roles over t+1 .. t+2", fn=_nw78_1530, nt=0,
       zmin=1.0, dmin=1.0)  # fmt: skip
_reg78("wide_ctrl_own", "Control: the laggards of __wide score their own reversal, -z_own / 2",
       nt=0, zmin=1.0, dmin=1.0, form="own")  # fmt: skip

# ---- NW78 batch 3 (post-hoc, labelled; after batches 1-2): in an ungated book of a few names
# among ~2,000 at 0, the z transform clips every event at +-3, so the graded x has no effect
# (main and __ctrl_lead, the sign of z_lead, trade the same book). The wide sets are broad
# enough (median 24 live names at H = 3, 38 at H = 5) to gate: live names only, z-scored and
# neutralised among themselves, against the market and styles (an industry with one live name
# would leave it no position), so the size of x counts.
_reg78("wide_g", "Post-hoc: __wide gated (live names only, at least 10), neutralised to market "
       "and styles", nt=0, zmin=1.0, dmin=1.0, gate=10, neutral="market+style")  # fmt: skip
_reg78("wide_h5_g", "Post-hoc: __wide_h5 gated (live names only, at least 10), neutralised to "
       "market and styles", nt=0, zmin=1.0, dmin=1.0, H=5, gate=10,
       neutral="market+style")  # fmt: skip
