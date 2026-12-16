"""News- and earnings-driven price jumps (ideas J2, J3 and the news half of J8).

Building blocks, all point in time:

- :func:`load_articles` - Benzinga article-security links with the article's metadata
  (channels -> category bit mask, number of tickers, body / headline / teaser length) and its
  novelty (days since the previous article on the same security).
- :func:`place` - the session and 5-minute bucket of each publication time (``-1``: before
  the open of that session, i.e. after the previous close).
- :func:`news_event_table` - **the reusable news-event table**: one row per (security,
  session, decision bucket) with the ids of the articles that became tradable at that
  decision. Overnight and pre-open articles (and those in the first buckets) are tradable at
  ``open_bucket`` (09:40 by default); an article published in bucket k is tradable at the end
  of bucket ``k + latency``. This is where LLM-classifier features (buy/sell probability,
  materiality, surprise) will be attached later, by article id.
- :func:`jump_panel` - Lee-Mykland-style jump statistics on 5-minute returns: abnormal
  returns (stock minus beta x SPY, beta from the previous 20 sessions of 5-minute returns),
  divided by a time-of-day shape (cross-sectional median of absolute abnormal returns per
  bucket, previous 60 sessions) and by a local bipower volatility (previous 5 sessions).
  Under no jumps z is about N(0, 1); the Lee-Mykland 1% critical value for the daily maximum of
  78 returns is |z| = 4.07.
- :func:`open_moves` - the opening move: previous close -> end of bucket 1 (09:40) abnormal
  log return, over its robust scale (1.4826 x median |move| of the previous 60 sessions).
- :func:`earnings_releases` - Benzinga releases with an exact release time and their reaction
  session (before the open -> that session; after the close -> the next one).
- :func:`build_year` - the per-year event tables (intraday jumps, opening moves, news events)
  cached as parquet under ``data/research/intraday/ix_news``.
- :func:`backtest` - runs several event sets through ``events.simulate`` year by year (each
  year's bars are loaded once), adds multi-day exits (``"close+N"``: the next close plus
  N - 1 further sessions of market-adjusted daily returns, still one auction exit) and logs
  every run with ``events.log_run``.

Candidates (report: ``reports/intraday/news.md``): :func:`earnings_open_book` (follow big
earnings gaps with heavy opening volume, fade small earnings gaps that already reverse by
09:40), :func:`novel_news_gap`, :func:`guidance_gap`, on :func:`opens_with_context`; turn an
event set into an ``events.run`` signal with :func:`as_signal`. :func:`headline_signs` is a
rule-based reader of Benzinga's formulaic EPS / revenue / guidance headlines.

Information timing: the jump in bucket k is known at the end of k; an article published in
bucket k is used no earlier than the end of bucket k + 1 (one bucket of latency); daily
quantities come from session d - 1 or earlier, except the official open of d. Earnings
release times are Benzinga's from 2015, else the SEC 8-K item 2.02 acceptance time when one
was filed within a day (``known_best`` logic), else Benzinga's own time when known; releases
with no time are dropped.
"""

from __future__ import annotations

import logging
import re
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday import features as F

log = logging.getLogger(__name__)

BZ = config.DATA_DIR / "clean" / "benzinga"
NEWS = BZ / "news.parquet"
NEWS_TICKERS = BZ / "news_tickers.parquet"
EARNINGS = BZ / "earnings.parquet"
DAILY_FEATURES = config.DATA_DIR / "clean" / "intraday" / "daily_features.parquet"
CACHE = config.DATA_DIR / "research" / "intraday" / "ix_news"
NY = "America/New_York"
OPEN_MIN, CLOSE_MIN, EARLY_MIN = 570, 960, 780
FAMILY = "news"
IS_YEARS = ph.years("is")
TIMES_RELIABLE_FROM = date(2015, 1, 1)
LM_CRIT_1PCT = 4.07  # Lee-Mykland 1% critical |z| for the max of 78 normal returns

# Article categories from Benzinga channels, in priority order (bit i = CATS[i]).
CATS = ("earnings", "guidance", "ma", "fda", "analyst", "corporate", "rumor", "reactive")
CHANNELS = {
    "earnings": ("earnings",),
    "guidance": ("guidance",),
    "ma": ("m&a",),
    "fda": ("fda",),
    "analyst": (
        "analyst ratings",
        "price target",
        "upgrades",
        "downgrades",
        "initiation",
        "reiteration",
        "analyst color",
    ),  # fmt: skip
    "corporate": (
        "contracts",
        "offerings",
        "management",
        "legal",
        "dividends",
        "asset sales",
        "financing",
        "buybacks",
        "press releases",
        "ipos",
        "insider trades",
        "events",
        "sec",
    ),  # fmt: skip
    "rumor": ("rumors",),
    "reactive": (
        "movers",
        "intraday update",
        "movers & shakers",
        "technicals",
        "after-hours center",
        "pre-market outlook",
        "trading ideas",
        "options",
        "markets",
        "top stories",
        "long ideas",
        "short ideas",
        "small cap",
        "mid-day update",
        "hot",
        "momentum",
    ),  # fmt: skip
}
BIT = {c: 1 << i for i, c in enumerate(CATS)}
SOURCE_MASK = sum(BIT[c] for c in CATS if c not in ("reactive", "rumor"))


def cat_of(mask: int) -> str:
    """Primary category of a bit mask (first in ``CATS`` order; "other" if none)."""
    for c in CATS:
        if mask & BIT[c]:
            return c
    return "other"


# --------------------------------------------------------------------------- articles


def load_articles(lo: date, hi: date, max_tickers: int | None = None) -> pl.DataFrame:
    """Article-security links published in [lo, hi] (New York dates) with metadata: id,
    security_id, ny (naive New York time), n_tickers, body_len, title_len, teaser_len, cats
    (bit mask) and gap_days (days since the previous article on the security, from 400 days
    before ``lo``; NaN if none)."""
    lo_ext = date(lo.year - 2, 1, 1)
    nt = (
        pl.scan_parquet(NEWS_TICKERS)
        .filter(pl.col("security_id").is_not_null())
        .with_columns(
            pl.col("published").dt.convert_time_zone(NY).dt.replace_time_zone(None).alias("ny")
        )  # fmt: skip
        .filter(pl.col("ny").dt.date().is_between(lo_ext, hi))
        .select("id", "security_id", "ny", "n_tickers")
    )
    if max_tickers is not None:
        nt = nt.filter(pl.col("n_tickers") <= max_tickers)
    meta = pl.scan_parquet(NEWS).select(
        "id",
        "body_len",
        pl.col("title").str.len_chars().alias("title_len"),
        pl.col("teaser").str.len_chars().fill_null(0).alias("teaser_len"),
        _cats_expr(pl.col("channels")).alias("cats"),
    )
    df = (
        nt.join(meta, on="id", how="left")
        .sort("security_id", "ny", "id")
        .with_columns(
            (
                (pl.col("ny") - pl.col("ny").shift(1).over("security_id")).dt.total_seconds()
                / 86400
            ).alias("gap_days")
        )  # fmt: skip
        .filter(pl.col("ny").dt.date() >= lo)
        .collect()
    )
    return df.with_columns(pl.col("gap_days").fill_null(np.nan))


def _cats_expr(ch: pl.Expr) -> pl.Expr:
    out = pl.lit(0, dtype=pl.Int32)
    for c, names in CHANNELS.items():
        hit = ch.list.eval(pl.element().is_in(list(names))).list.any().fill_null(False)
        out = out + pl.when(hit).then(BIT[c]).otherwise(0)
    return out.cast(pl.Int16)


def place(day: np.ndarray, mod: np.ndarray, cal: np.ndarray, early: np.ndarray
          ) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Session (index into the calendar ``cal``) and bucket of publication times given as New
    York dates ``day`` (datetime64[D]) and minutes after midnight ``mod``. Bucket -1 means
    before the session's open (published after the previous session's close, on a
    non-session day, or before 09:30). ``early`` flags 13:00 closes in ``cal``."""
    i = np.searchsorted(cal, day, side="left")
    ic = np.minimum(i, cal.size - 1)
    same = (i < cal.size) & (cal[ic] == day)
    close = np.where(early[ic], EARLY_MIN, CLOSE_MIN)
    di = np.where(same & (mod >= close), i + 1, i)
    k = np.where(same & (mod >= OPEN_MIN) & (mod < close), (mod - OPEN_MIN) // B.BUCKET_MIN, -1)
    return di, k.astype(np.int64)


def news_event_table(arts: pl.DataFrame, dates: np.ndarray, early: np.ndarray, ids: list[str],
                     open_bucket: int = 1, latency: int = 1) -> pl.DataFrame:  # fmt: skip
    """One row per (security, session, decision bucket): the articles that became tradable at
    the end of ``dec_bucket`` on ``session``.

    ``dates``/``early`` are the sessions covered (consecutive; articles that belong to the
    session after the last one are dropped); ``ids`` the securities kept (``j`` = position).
    Articles before the open, or tradable no later than ``open_bucket``, form the session's
    ``"open"`` event (decision at the end of ``open_bucket``); an article published in bucket
    k is otherwise tradable at ``k + latency`` (``"intraday"``); one that would only be
    tradable after the session's last bucket joins the next session's ``"open"`` event.

    Columns: security_id, j, session, d, dec_bucket, kind, first_bucket (bucket of the first
    article, -1 before the open), n_art, art_ids (list), cats (OR of bit masks), source
    (any non-reactive, non-rumor category), min_tickers, max_body, headline_only (all bodies
    empty), gap_days (novelty of the first article), tokens (headline + teaser, about 4
    characters a token), first_ny, last_ny."""
    pos = {s: i for i, s in enumerate(ids)}
    a = arts.filter(pl.col("security_id").is_in(ids))
    if a.is_empty():
        return _empty_events()
    ny = a["ny"]
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    # place against a calendar that extends one session each side
    cal = np.asarray(dates, dtype="datetime64[D]")
    di, k = place(day, mod, cal, np.asarray(early, bool))
    nb = np.where(np.asarray(early, bool), B.NB_EARLY, B.NB)
    # articles dated before the first session of ``dates`` land at index 0 as "before open"
    # only if they are after the previous session's close: callers pass articles from the
    # previous session's close onwards (see ``_articles_for``)
    ok = di < cal.size
    dic = np.minimum(di, cal.size - 1)
    dec = np.where(k < 0, open_bucket, np.maximum(k + latency, open_bucket))
    late = ok & (dec >= nb[dic])
    di = np.where(late, di + 1, di)
    dec = np.where(late, open_bucket, dec)
    k = np.where(late, -1, k)
    ok = di < cal.size
    kind = np.where(dec == open_bucket, "open", "intraday")
    a = a.with_columns(
        pl.Series("d", di), pl.Series("dec_bucket", dec), pl.Series("bucket", k),
        pl.Series("kind", kind),
    ).filter(pl.Series(ok))  # fmt: skip
    if a.is_empty():
        return _empty_events()
    a = a.with_columns(
        pl.col("security_id").replace_strict(pos, return_dtype=pl.Int64).alias("j"),
        ((pl.col("title_len").fill_null(0) + pl.col("teaser_len").fill_null(0)) / 4)
        .alias("tok"),
    ).sort("security_id", "d", "dec_bucket", "ny", "id")  # fmt: skip
    ev = (
        a.group_by("security_id", "j", "d", "dec_bucket", "kind", maintain_order=True)
        .agg(
            pl.col("bucket").first().alias("first_bucket"),
            pl.len().alias("n_art"),
            pl.col("id").alias("art_ids"),
            pl.col("cats").fill_null(0).cast(pl.Int32).bitwise_or().alias("cats"),
            pl.col("n_tickers").min().alias("min_tickers"),
            pl.col("body_len").fill_null(0).max().alias("max_body"),
            pl.col("gap_days").first(),
            pl.col("tok").sum().alias("tokens"),
            pl.col("ny").first().alias("first_ny"),
            pl.col("ny").last().alias("last_ny"),
        )
        .with_columns(
            (pl.col("max_body") == 0).alias("headline_only"),
            ((pl.col("cats") & SOURCE_MASK) > 0).alias("source"),
        )
    )  # fmt: skip
    return ev.with_columns(pl.Series("session", cal[ev["d"].to_numpy()]).cast(pl.Date))


def _empty_events() -> pl.DataFrame:
    return pl.DataFrame(schema={"security_id": pl.String, "j": pl.Int64, "d": pl.Int64,
                                "dec_bucket": pl.Int64, "kind": pl.String,
                                "first_bucket": pl.Int64, "n_art": pl.UInt32,
                                "art_ids": pl.List(pl.Int64), "cats": pl.Int32,
                                "min_tickers": pl.Int16, "max_body": pl.Int32,
                                "gap_days": pl.Float64, "tokens": pl.Float64,
                                "first_ny": pl.Datetime("us"), "last_ny": pl.Datetime("us"),
                                "session": pl.Date, "headline_only": pl.Boolean,
                                "source": pl.Boolean})  # fmt: skip


# --------------------------------------------------------------------------- jumps


def _align(arr: np.ndarray, src_ids: list[str], ids: list[str]) -> np.ndarray:
    """Columns (last axis) of ``arr`` (over ``src_ids``) reordered to ``ids`` (NaN if absent)."""
    pos = {s: i for i, s in enumerate(src_ids)}
    take = np.array([pos.get(s, -1) for s in ids])
    out = np.full(arr.shape[:-1] + (len(ids),), np.nan, dtype=np.float64)
    ok = take >= 0
    out[..., ok] = arr[..., take[ok]]
    return out


def _past(x: np.ndarray, w: int, min_obs: int) -> np.ndarray:
    return F._past_mean(x, w, min_obs)


def jump_panel(b: B.Bars, p: P.Panel, prev: B.Bars | None, lead: int = 60,
               beta_window: int = 20, shape_window: int = 60, vol_window: int = 5
               ) -> dict[str, np.ndarray]:  # fmt: skip
    """Jump statistics for one year (see the module docstring). Returns float32 arrays:
    ``z`` and ``x`` (D, 78, N): the statistic and the abnormal log return of each bucket;
    ``beta`` (D, N); ``shape`` (D, 78); ``sigma`` (D, N), the local 5-minute volatility of
    shape-normalised abnormal returns."""
    spy = b.etf["SPY"]
    r = F.ret5(b, p)
    L = 0
    if prev is not None:
        rp = F.ret5(prev, p)[-lead:]
        L = rp.shape[0]
        r = np.concatenate([_align(rp, prev.ids, b.ids), r])
    rm = r[:, :, spy]
    stock = np.asarray(b.col >= 0)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        # beta on 5-minute returns (buckets 1+), previous ``beta_window`` sessions
        ok = np.isfinite(r[:, 1:, :]) & np.isfinite(rm[:, 1:, None])
        sxy = np.where(ok, r[:, 1:, :] * rm[:, 1:, None], 0.0).sum(1)
        sxx = np.where(ok, rm[:, 1:, None] ** 2, 0.0).sum(1)
        cnt = ok.sum(1).astype(np.float64)
        bxy = _past(np.where(cnt > 0, sxy, np.nan), beta_window, beta_window // 2)
        bxx = _past(np.where(cnt > 0, sxx, np.nan), beta_window, beta_window // 2)
        beta = np.clip(np.nan_to_num(bxy / bxx, nan=1.0), 0.0, 3.0)
        beta[:, ~stock] = 1.0
        x = r - beta[:, None, :] * rm[:, :, None]
        del r
        ax = np.abs(x[:, :, stock])
        med = np.nanmedian(ax, axis=2)  # (D, 78)
        s = med / np.nanmean(med[:, 1:], axis=1, keepdims=True)
        shape = _past(s, shape_window, shape_window // 3)
        u = x / shape[:, :, None]
        bp = np.nanmean(np.abs(u[:, 2:, :]) * np.abs(u[:, 1:-1, :]), axis=1)  # (D, N)
        sig2 = np.pi / 2 * _past(bp, vol_window, 3)
        sigma = np.sqrt(sig2)
        z = u / sigma[:, None, :]
    return {
        "z": z[L:].astype(np.float32),
        "x": x[L:].astype(np.float32),
        "beta": beta[L:].astype(np.float32),
        "shape": shape[L:].astype(np.float32),
        "sigma": sigma[L:].astype(np.float32),
    }


def _session_last(b: B.Bars, field: str = "close") -> np.ndarray:
    end = np.where(b.early, B.NB_EARLY, B.NB) - 1
    return np.asarray(getattr(b, field)[np.arange(b.D), end, :], dtype=np.float64)


def open_moves(b: B.Bars, p: P.Panel, prev: B.Bars | None, beta: np.ndarray, at: int = 1,
               window: int = 60) -> dict[str, np.ndarray]:  # fmt: skip
    """(D, N) opening moves to the end of bucket ``at``: ``g`` = abnormal log return from the
    previous close (stock: official close -> official open -> bar close; SPY: last bar close
    -> bar close), ``g_on`` its previous close -> official open part (SPY: to the first bar
    open), ``zg`` = g over 1.4826 x median |g| of the previous ``window`` sessions."""

    def raw(bb: B.Bars, last_prev: float) -> tuple[np.ndarray, ...]:
        with np.errstate(invalid="ignore", divide="ignore"):
            on = np.log1p(bb.daily(p, p.r_on))
            o = bb.daily(p, p.open)
            c = np.asarray(bb.close[:, at, :], dtype=np.float64)
            spy = bb.etf["SPY"]
            stock = on + np.log(c / o)
            last = _session_last(bb)[:, spy]
            lp = np.append(last_prev, last[:-1])
            m_total = np.log(c[:, spy] / lp)
            m_on = np.log(np.asarray(bb.open[:, 0, spy], dtype=np.float64) / lp)
        return stock, on, m_total, m_on

    lead = 0
    last_prev = np.nan
    if prev is not None:
        last_prev = _session_last(prev)[-1, prev.etf["SPY"]]
    st, on, mt, mo = raw(b, last_prev)
    g = st - beta * mt[:, None]
    g_on = on - beta * mo[:, None]
    hist = g
    if prev is not None:  # history scale: beta 1 (the scale is insensitive to it)
        st2, _, mt2, _ = raw(prev, np.nan)
        g2 = _align(st2 - mt2[:, None], prev.ids, b.ids)[-window:]
        lead = g2.shape[0]
        hist = np.concatenate([g2, g])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        win = np.lib.stride_tricks.sliding_window_view(np.abs(hist), window, axis=0)
        med = np.nanmedian(win, axis=-1)  # rows: windows ending at t (inclusive)
        n = np.isfinite(win).sum(-1)
        scale = np.where(n >= window // 3, 1.4826 * med, np.nan)
        # scale for session t uses sessions t-window .. t-1
        full = np.full(hist.shape, np.nan)
        full[window:] = scale[:-1]
        sc = full[lead:]
        zg = g / sc
    return {"g": g, "g_on": g_on, "zg": zg, "scale": sc}


# --------------------------------------------------------------------------- earnings


def earnings_releases(lo: date, hi: date) -> pl.DataFrame:
    """Releases with a release time, mapped to their reaction session.

    ``rel_ny`` (naive New York time): Benzinga's time from 2015 when known; before 2015 (or
    with no Benzinga time) the 8-K item 2.02 acceptance time when filed within a day of the
    Benzinga date; else Benzinga's time when known; else none (dropped). ``timing``: "bmo"
    (before 09:30 on a session day), "dmh" (during market hours) or "amc" (after the close or
    on a non-session day); ``session``: the first session whose open follows the release
    (bmo, amc) or the release's own session (dmh). Surprise columns are Benzinga's; ``sue``
    is the EPS surprise (release-date share basis) over the previous official close, added
    by :func:`build_year`."""
    e = (
        pl.scan_parquet(EARNINGS)
        .filter(pl.col("security_id").is_not_null() & pl.col("date").is_between(lo, hi))
        .collect()
    )
    to_ny = lambda c: pl.col(c).dt.convert_time_zone(NY).dt.replace_time_zone(None)  # noqa: E731
    sec_ok = pl.col("sec_accepted").is_not_null() & pl.col("sec_gap_days").is_between(-1, 1)
    bz_ok = pl.col("time_known") & pl.col("announced_at").is_not_null()
    e = e.with_columns(
        pl.when(bz_ok & (pl.col("date") >= TIMES_RELIABLE_FROM)).then(to_ny("announced_at"))
        .when(sec_ok).then(to_ny("sec_accepted"))
        .when(bz_ok).then(to_ny("announced_at"))
        .otherwise(None).alias("rel_ny"),
        pl.when(bz_ok & (pl.col("date") >= TIMES_RELIABLE_FROM)).then(pl.lit("bz"))
        .when(sec_ok).then(pl.lit("sec"))
        .when(bz_ok).then(pl.lit("bz_early"))
        .otherwise(pl.lit("none")).alias("time_src"),
    ).filter(pl.col("rel_ny").is_not_null())  # fmt: skip
    cal = np.array(_calendar(), dtype="datetime64[D]")
    early = np.isin(cal, np.array(sorted(_early_set()), dtype="datetime64[D]"))
    ny = e["rel_ny"]
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    di, k = place(day, mod, cal, early)
    same = (di < cal.size) & (cal[np.minimum(di, cal.size - 1)] == day)
    timing = np.where(k >= 0, "dmh", np.where(same & (mod < OPEN_MIN), "bmo", "amc"))
    ok = di < cal.size
    e = e.with_columns(pl.Series("timing", timing),
                       pl.Series("session", cal[np.minimum(di, cal.size - 1)]).cast(pl.Date),
                       pl.Series("rel_bucket", k)).filter(pl.Series(ok))  # fmt: skip
    keep = ["security_id", "benzinga_id", "date", "rel_ny", "time_src", "timing", "session",
            "rel_bucket", "known_best", "importance", "eps_surprise_percent",
            "revenue_surprise_percent", "eps_surprise_raw", "actual_eps_raw",
            "estimated_eps_raw", "actual_revenue", "estimated_revenue", "eps_method"]  # fmt: skip
    return e.select(keep).unique(["security_id", "session"], keep="first")


_CAL: list[date] | None = None


def _calendar() -> list[date]:
    global _CAL
    if _CAL is None:
        from veyra.intraday import minute as M

        _CAL = [d for d in M.trading_sessions() if d.year <= B.LAST_YEAR + 1]
    return _CAL


def _early_set() -> set[date]:
    from veyra.intraday import minute as M

    return M.early_closes(2004, B.LAST_YEAR + 1)


# Benzinga's formulaic earnings and guidance headlines: "... EPS $0.50 vs $0.45 Est ...",
# "... Sees FY EPS $1.00-$1.10 vs $1.06 Est ...". A rule-based reader (no model): the sign
# of each "value [- value] vs / beats / misses [Est.] estimate" comparison, typed by the
# nearest preceding metric word, and counted as guidance when the nearest preceding verb is
# a guidance verb (sees, raises, ...) rather than a reporting one (reports, posts, ...).
_NUM = r"\$?\s*\(?-?\$?\d[\d,]*(?:\.\d+)?\)?\s*[BMK]?\b"
_CMP = re.compile(
    rf"(?P<a>{_NUM})(?:\s*(?:-|to)\s*(?P<b>{_NUM}))?\s*,?\s*(?:vs\.?|beats?|tops?|"
    rf"miss(?:es)?|exceeds?|trails?|lags?)\s*(?:Est\.?|Consensus|Analyst Est\.?|the)?\s*"
    rf"(?:of\s*)?(?P<e>{_NUM})",
    re.IGNORECASE,
)
_METRIC = re.compile(r"\b(EPS|FFO|Sales|Revenues?|Rev)\b", re.IGNORECASE)
_GUIDE = re.compile(r"\b(sees|guidance|guides|outlook|forecasts?|expects|raises|lowers|cuts|"
                    r"narrows|reaffirms|affirms|boosts|lifts|reiterates|updates)\b",
                    re.IGNORECASE)  # fmt: skip
_REPORT = re.compile(r"\b(reports?|reported|posts?|prelim\w*|announces)\b", re.IGNORECASE)
_UP = re.compile(r"\b(raises|lifts|boosts|increases|ups)\b[^;]*\b(guidance|outlook|forecast|"
                 r"view|eps|sales|revenue)", re.IGNORECASE)  # fmt: skip
_DOWN = re.compile(r"\b(lowers|cuts|reduces|slashes)\b[^;]*\b(guidance|outlook|forecast|view|"
                   r"eps|sales|revenue)", re.IGNORECASE)  # fmt: skip
_UNIT = {"B": 1e9, "M": 1e6, "K": 1e3}


def _num(s: str | None, unit_default: str = "") -> tuple[float, str]:
    if not s:
        return float("nan"), unit_default
    t = s.strip()
    unit = t[-1].upper() if t[-1].upper() in _UNIT else unit_default
    neg = "(" in t or "-" in t.lstrip("$ ")[:1]
    digits = re.sub(r"[^\d.]", "", t)
    try:
        v = float(digits)
    except ValueError:
        return float("nan"), unit
    return (-v if neg else v), unit


def _last_pos(rx: re.Pattern, text: str) -> int:
    m = list(rx.finditer(text))
    return m[-1].start() if m else -1


def headline_signs(title: str, tol: float = 0.005) -> dict[str, int]:
    """Signs (+1 beat or above, -1 miss or below, 0 within ``tol``) of the EPS (``eps``),
    revenue (``rev``) and guidance (``guide``: comparisons with the estimate after a guidance
    verb, summed) comparisons in one Benzinga headline, and ``raise`` (+1 raises / -1 cuts
    guidance, from the verb alone). Absent keys: no such comparison."""
    out: dict[str, int] = {}
    if not title:
        return out
    guide = 0
    n_guide = 0
    for m in _CMP.finditer(title):
        before = title[: m.start()]
        mt = list(_METRIC.finditer(before))
        metric = mt[-1].group(1).lower() if mt else ""
        kind = "rev" if metric.startswith(("sale", "rev")) else "eps" if metric else ""
        if not kind:
            continue
        a, ua = _num(m.group("a"))
        b_, _ = _num(m.group("b"), ua)
        e, ue = _num(m.group("e"), ua)
        ua = ua or ue
        mid = a if np.isnan(b_) else (a + b_) / 2
        if not (np.isfinite(mid) and np.isfinite(e)) or e == 0:
            continue
        if ua and ue and ua != ue:
            mid, e = mid * _UNIT[ua], e * _UNIT[ue]
        rel = (mid - e) / abs(e)
        s = 0 if abs(rel) < tol else (1 if rel > 0 else -1)
        if _last_pos(_GUIDE, before) > _last_pos(_REPORT, before):
            guide += s
            n_guide += 1
        else:
            out.setdefault(kind, s)
    if n_guide:
        out["guide"] = int(np.sign(guide))
    if _UP.search(title):
        out["raise"] = 1
    elif _DOWN.search(title):
        out["raise"] = -1
    return out


def headline_table(ids: list[int]) -> pl.DataFrame:
    """id, hl_eps, hl_rev, hl_guide, hl_raise (signs, null if absent) for the given article
    ids (see :func:`headline_signs`)."""
    t = (pl.scan_parquet(NEWS).filter(pl.col("id").is_in(ids)).select("id", "title")
         .collect())  # fmt: skip
    rows = [{"id": i, **{f"hl_{k}": v for k, v in headline_signs(s or "").items()}}
            for i, s in zip(t["id"].to_list(), t["title"].to_list(), strict=True)]  # fmt: skip
    schema = {
        "id": pl.Int64,
        "hl_eps": pl.Int8,
        "hl_rev": pl.Int8,
        "hl_guide": pl.Int8,
        "hl_raise": pl.Int8,
    }
    return pl.DataFrame(rows, schema=schema)


# --------------------------------------------------------------------------- per-year tables


def _articles_for(arts: pl.DataFrame, b: B.Bars) -> pl.DataFrame:
    """Articles that belong to sessions of ``b`` (from the previous session's close)."""
    cal = np.array(_calendar(), dtype="datetime64[D]")
    i0 = int(np.searchsorted(cal, b.dates[0]))
    prev_day = cal[i0 - 1].astype(object)
    from datetime import datetime, timedelta

    early = prev_day in _early_set()
    start = datetime.combine(prev_day, datetime.min.time()) + timedelta(
        minutes=EARLY_MIN if early else CLOSE_MIN
    )
    end = datetime.combine(b.dates[-1].astype(object), datetime.min.time()) + timedelta(days=1)
    return arts.filter((pl.col("ny") >= start) & (pl.col("ny") < end))


def _liq_rank(b: B.Bars, p: P.Panel, adv: np.ndarray) -> np.ndarray:
    """(D, N) rank (0 = most liquid) of the lagged ADV among the session's members."""
    a = b.daily(p, adv)
    m = b.daily(p, p.member, False) & np.isfinite(a)
    a = np.where(m, a, -np.inf)
    order = np.argsort(-a, axis=1)
    rk = np.empty_like(order)
    np.put_along_axis(rk, order, np.arange(a.shape[1])[None, :], axis=1)
    return np.where(m, rk, -1)


LIQ_EDGES = (100, 300, 600)


def liq_group(rank: pl.Expr) -> pl.Expr:
    return (pl.when(rank < 100).then(pl.lit("top100")).when(rank < 300).then(pl.lit("100-300"))
            .when(rank < 600).then(pl.lit("300-600")).otherwise(pl.lit("600+")))  # fmt: skip


def build_year(y: int, p: P.Panel, arts: pl.DataFrame, earn: pl.DataFrame,
               z_min: float = 3.0, open_bucket: int = 1) -> dict[str, pl.DataFrame]:  # fmt: skip
    """Event tables of year ``y``: ``jumps`` (every intraday bucket 2-70 with |z| > z_min),
    ``opens`` (every member-session's opening move) and ``news`` (:func:`news_event_table`)."""
    b = B.load_year(y)
    prev = B.load_year(y - 1) if y - 1 in B.years_built() else None
    jp = jump_panel(b, p, prev)
    z, x = jp["z"], jp["x"]
    stock = b.col >= 0
    member = b.daily(p, p.member, False) & ~b.daily(p, p.suspect, True) & stock[None, :]
    sig_d, adv = C.daily_risk(p)
    rank = _liq_rank(b, p, adv)
    vs = F.volume_surprise(b, 20, prev)
    # market state: SPY 20-session realised vol of daily (last bar) returns, previous days
    spy = b.etf["SPY"]
    last = _session_last(b)[:, spy]
    if prev is not None:
        last = np.concatenate([_session_last(prev)[-21:, prev.etf["SPY"]], last])
    lr = np.diff(np.log(last))
    rv = np.sqrt(F._past_mean(lr[:, None] ** 2, 20, 10)[:, 0] * 252)[-b.D :]
    # ---- news arrays
    a = _articles_for(arts, b)
    nev = news_event_table(a, b.dates, b.early, b.ids, open_bucket=open_bucket)
    nev = nev.with_columns(pl.lit(y).alias("year"))
    intra = a.filter(pl.col("security_id").is_in(b.ids))
    day = intra["ny"].dt.date().to_numpy().astype("datetime64[D]")
    mod = (intra["ny"].dt.hour().cast(pl.Int32) * 60
           + intra["ny"].dt.minute().cast(pl.Int32)).to_numpy()  # fmt: skip
    di, k = place(day, mod, b.dates, b.early)
    pos = {s: i for i, s in enumerate(b.ids)}
    jj = np.array([pos[s] for s in intra["security_id"].to_list()], dtype=np.int64)
    ok = (di < b.D) & (k >= 0)
    cnt = np.zeros((b.D, B.NB, b.N), np.int16)
    np.add.at(cnt, (di[ok], k[ok], jj[ok]), 1)
    cats = np.zeros((b.D, B.NB, b.N), np.int32)
    np.bitwise_or.at(cats, (di[ok], k[ok], jj[ok]), intra["cats"].fill_null(0).to_numpy()
                     .astype(np.int32)[ok])  # fmt: skip
    pre = (di < b.D) & (k < 0)
    over = np.zeros((b.D, b.N), np.int16)
    np.add.at(over, (di[pre], jj[pre]), 1)
    over_cats = np.zeros((b.D, b.N), np.int32)
    np.bitwise_or.at(over_cats, (di[pre], jj[pre]),
                     intra["cats"].fill_null(0).to_numpy().astype(np.int32)[pre])  # fmt: skip
    # novelty of each bucket's first article
    gap = np.full((b.D, B.NB, b.N), np.nan, np.float32)
    g_art = intra["gap_days"].to_numpy()
    # one article per cell: the earliest published (ties: the lower article id, the row order
    # of ``load_articles``); ``first_per_cell`` instead of relying on NumPy's write order
    order = np.argsort(intra["ny"].to_numpy(), kind="stable")
    order = order[ok[order]]
    sel = E.first_per_cell((di[order], k[order], jj[order]), gap.shape)
    sel = order[sel]
    gap[di[sel], k[sel], jj[sel]] = g_art[sel]
    # ---- earnings sessions
    ed = earn.filter(pl.col("security_id").is_in(b.ids) & pl.col("session").is_between(
        b.dates[0].astype(object), b.dates[-1].astype(object)))  # fmt: skip
    earn_day = np.zeros((b.D, b.N), bool)
    edi = np.searchsorted(b.dates, ed["session"].to_numpy().astype("datetime64[D]"))
    ej = np.array([pos[s] for s in ed["security_id"].to_list()], dtype=np.int64)
    earn_day[edi, ej] = True

    # ---- intraday jumps
    kk = np.arange(B.NB)
    nb = np.where(b.early, B.NB_EARLY, B.NB)
    win_ok = (kk[None, :] >= 2) & (kk[None, :] <= np.minimum(70, nb - 7)[:, None])  # (D, 78)
    with np.errstate(invalid="ignore"):
        cand = (np.abs(z) > z_min) & member[:, None, :] & win_ok[:, :, None]
    cand &= np.asarray(b.trades) > 0
    d, kj, j = np.nonzero(cand)
    # rank of the jump within the stock-session (0 = first)
    big = np.where(cand, 1, 0).cumsum(axis=1)
    nth = big[d, kj, j] - 1
    # news window: articles in buckets kj-2 .. kj+1
    cw = np.zeros(d.size, np.int32)
    catw = np.zeros(d.size, np.int32)
    first_k = np.full(d.size, 99, np.int64)
    gapw = np.full(d.size, np.nan, np.float32)
    for off in (-2, -1, 0, 1):
        kq = np.clip(kj + off, 0, B.NB - 1)
        c = cnt[d, kq, j]
        cw += c
        catw |= cats[d, kq, j]
        new = (c > 0) & (first_k == 99)
        first_k = np.where(new, kq, first_k)
        gapw = np.where(new, gap[d, kq, j], gapw)
    # prior news since the previous close, before the window
    cum = np.concatenate([np.zeros((b.D, 1, b.N), np.int32), cnt.cumsum(axis=1, dtype=np.int32)],
                         axis=1)  # fmt: skip
    prior = over[d, j] + cum[d, np.maximum(kj - 2, 0), j]
    # cumulative abnormal return from the previous close to the bucket before the jump
    om = open_moves(b, p, prev, jp["beta"], at=0)
    xc = np.nancumsum(np.asarray(x, dtype=np.float64), axis=1)
    pre_ret = om["g_on"][d, j] + xc[d, kj - 1, j]
    spy_c = np.asarray(b.close[:, :, spy], dtype=np.float64)
    spy_o = np.asarray(b.open[:, 0, spy], dtype=np.float64)
    jumps = pl.DataFrame({
        "session": b.dates[d], "year": np.full(d.size, y, np.int16), "d": d, "j": j,
        "security_id": np.asarray(b.ids)[j], "jump_bucket": kj.astype(np.int16),
        "z": z[d, kj, j], "x": x[d, kj, j], "nth": nth.astype(np.int16),
        "n_win": cw, "cats_win": catw, "first_art_bucket": np.where(first_k == 99, -1, first_k),
        "gap_win": gapw, "prior_news": prior.astype(np.int32),
        "over_news": over[d, j].astype(np.int32), "over_cats": over_cats[d, j],
        "vs": vs[d, kj, j].astype(np.float32), "pre_ret": pre_ret.astype(np.float32),
        "sigma": jp["sigma"][d, j], "liq_rank": rank[d, j].astype(np.int32),
        "earn_day": earn_day[d, j], "spy_rv20": rv[d].astype(np.float32),
        "spy_day": (np.log(spy_c[d, kj] / spy_o[d])).astype(np.float32),
    })  # fmt: skip
    # ---- opening moves (decision at the end of open_bucket)
    om1 = open_moves(b, p, prev, jp["beta"], at=open_bucket)
    dm, jm = np.nonzero(member & np.isfinite(om1["zg"]))
    vol01 = np.asarray(b.volume[:, : open_bucket + 1, :], dtype=np.float64).sum(1)
    pv = None
    if prev is not None:
        pv = _align(np.asarray(prev.volume[:, : open_bucket + 1, :], dtype=np.float64).sum(1),
                    prev.ids, b.ids)[-20:]  # fmt: skip
    hist = vol01 if pv is None else np.concatenate([pv, vol01])
    vmean = F._past_mean(hist, 20, 10)[(0 if pv is None else pv.shape[0]) :]
    with np.errstate(invalid="ignore", divide="ignore"):
        vs_open = vol01 / vmean
    first_intra = np.where((cnt[:, :open_bucket, :] > 0).any(1), 1, 0)
    opens = pl.DataFrame({
        "session": b.dates[dm], "year": np.full(dm.size, y, np.int16), "d": dm, "j": jm,
        "security_id": np.asarray(b.ids)[jm], "g": om1["g"][dm, jm], "g_on": om1["g_on"][dm, jm],
        "zg": om1["zg"][dm, jm], "scale": om1["scale"][dm, jm],
        "over_news": (over[dm, jm] + first_intra[dm, jm]).astype(np.int32),
        "over_cats": over_cats[dm, jm] | np.bitwise_or.reduce(
            cats[:, : open_bucket, :], axis=1)[dm, jm],
        "vs_open": vs_open[dm, jm].astype(np.float32), "liq_rank": rank[dm, jm].astype(np.int32),
        "earn_day": earn_day[dm, jm], "spy_rv20": rv[dm].astype(np.float32),
        "spy_gap": np.log(spy_c[dm, open_bucket] / last[-b.D - 1 : -1][dm]).astype(np.float32),
        "sigma_d": b.daily(p, sig_d)[dm, jm].astype(np.float32),
        "prev_close": _prev_close(b, p)[dm, jm],
    })  # fmt: skip
    return {"jumps": jumps, "opens": opens, "news": nev}


def _prev_close(b: B.Bars, p: P.Panel) -> np.ndarray:
    r = b.rows_in(p)
    out = np.full((b.D, b.N), np.nan)
    m = b.col >= 0
    out[:, m] = p.close[r - 1][:, b.col[m]]
    return out


def build(years: list[int] = IS_YEARS, root=CACHE) -> None:
    """Write ``jumps_<y>``, ``opens_<y>``, ``news_<y>`` and ``earnings`` parquet files.
    Years after the in-sample window go only to another root (``ph.cache_root(CACHE,
    window)``), never into the in-sample cache; the sealed holdout is refused (``ph.guard``)."""
    from veyra.research import slots

    ph.guard(list(years), "ix_news years")
    if max(years) > ph.IS_END.year and Path(root).resolve() == CACHE.resolve():
        raise PermissionError("ix_news: years after the in-sample window go to another root")
    slots.acquire_slot()
    p = P.cached()
    root.mkdir(parents=True, exist_ok=True)
    earn = earnings_releases(date(min(years) - 1, 12, 1), date(max(years), 12, 31))
    earn = earn.filter(pl.col("session") < ph.HARD_STOP)  # an evening release on the last day
    earn.write_parquet(root / "earnings.parquet")
    for y in years:
        arts = load_articles(date(y - 1, 12, 20), date(y, 12, 31))
        out = build_year(y, p, arts, earn)
        for k, df in out.items():
            df.write_parquet(root / f"{k}_{y}.parquet")
        log.info("ix_news %d: %d jumps, %d opens, %d news events", y, out["jumps"].height,
                 out["opens"].height, out["news"].height)  # fmt: skip


def load(kind: str, years: list[int] = IS_YEARS, root=CACHE) -> pl.DataFrame:
    return pl.concat([pl.read_parquet(root / f"{kind}_{y}.parquet") for y in years],
                     how="diagonal_relaxed")  # fmt: skip


# --------------------------------------------------------------------------- candidates
#
# Event sets (session, dec_bucket, security_id, side) built from the cached tables; run them
# with :func:`backtest` or turn them into an ``events.run`` signal with :func:`as_signal`.
# All decide at the end of bucket 1 (09:40) and enter at the 09:40-09:45 VWAP by default.


def opens_with_context(years: list[int] = IS_YEARS, root=CACHE) -> pl.DataFrame:
    """Opening moves with the earnings reaction timing ("bmo"/"amc", null if none) and the
    session's open news event (art_ids, n_art, gap_days, ...; null without news)."""
    o = load("opens", years, root)
    earn = (pl.read_parquet(root / "earnings.parquet").filter(pl.col("timing") != "dmh")
            .select("security_id", "session", "timing"))  # fmt: skip
    nev = load("news", years, root).filter(pl.col("kind") == "open").select(
        "security_id", "session", "art_ids", "n_art", "gap_days", "min_tickers",
        "headline_only", "source", "tokens", pl.col("cats").alias("news_cats"))  # fmt: skip
    return o.join(earn, on=["security_id", "session"], how="left").join(
        nev, on=["security_id", "session"], how="left"
    )


def earnings_open_book(o: pl.DataFrame, big: float = 8.0, vol: float = 6.0, small: float = 4.0,
                       dec: int = 1) -> pl.DataFrame:  # fmt: skip
    """Earnings reaction sessions (release before the open or after the previous close):

    - **big gap, heavy volume** (|zg| > ``big`` and opening volume surprise > ``vol``):
      follow the gap (``leg="big"``);
    - **small gap already reversing** (|zg| < ``small`` and the open -> 09:40 move against
      the previous close -> open gap): fade the gap (``leg="small_rev"``)."""
    za = pl.col("zg").abs()
    sg = pl.col("g").sign()
    rev = (pl.col("g") - pl.col("g_on")).sign() * sg < 0
    e = o.filter(pl.col("timing").is_not_null() & pl.col("zg").is_finite())
    a = e.filter((za > big) & (pl.col("vs_open") > vol)).with_columns(
        sg.cast(pl.Int8).alias("side"), pl.lit("big").alias("leg")
    )
    b = e.filter((za < small) & rev).with_columns(
        (-sg).cast(pl.Int8).alias("side"), pl.lit("small_rev").alias("leg"))  # fmt: skip
    return (
        pl.concat([a, b]).with_columns(pl.lit(dec).alias("dec_bucket")).filter(pl.col("side") != 0)
    )


def novel_news_gap(o: pl.DataFrame, min_gap_days: float = 30.0, z: float = 2.0,
                   dec: int = 1) -> pl.DataFrame:  # fmt: skip
    """Non-earnings sessions whose open news event is the first article on the stock in more
    than ``min_gap_days`` days, with |zg| > ``z``: follow the gap."""
    return o.filter(
        pl.col("timing").is_null() & (pl.col("over_news") > 0)
        & (pl.col("gap_days") > min_gap_days) & (pl.col("zg").abs() > z)
    ).with_columns(pl.col("g").sign().cast(pl.Int8).alias("side"),
                   pl.lit(dec).alias("dec_bucket"))  # fmt: skip


def guidance_gap(o: pl.DataFrame, z: float = 2.0, dec: int = 1) -> pl.DataFrame:
    """Non-earnings sessions with a guidance-channel article before 09:35 and |zg| > ``z``:
    follow the gap."""
    return o.filter(
        pl.col("timing").is_null() & ((pl.col("over_cats") & BIT["guidance"]) > 0)
        & (pl.col("zg").abs() > z)
    ).with_columns(pl.col("g").sign().cast(pl.Int8).alias("side"),
                   pl.lit(dec).alias("dec_bucket"))  # fmt: skip


def as_signal(ev: pl.DataFrame):
    """``events.run``-compatible signal function from an event set."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        return _signal(b, ev)

    return fn


# --------------------------------------------------------------------------- backtests


def _signal(b: B.Bars, ev: pl.DataFrame) -> np.ndarray:
    """(D, 78, N) int8 from event rows (session, dec_bucket, security_id, side); the first
    row wins when several share a cell."""
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    e = ev.filter(pl.col("session").is_between(b.dates[0].astype(object),
                                               b.dates[-1].astype(object)))  # fmt: skip
    if e.is_empty():
        return sig
    pos = {s: i for i, s in enumerate(b.ids)}
    e = e.filter(pl.col("security_id").is_in(list(pos))).unique(
        ["session", "dec_bucket", "security_id"], keep="first", maintain_order=True
    )
    d = np.searchsorted(b.dates, e["session"].to_numpy().astype("datetime64[D]"))
    j = np.array([pos[s] for s in e["security_id"].to_list()], dtype=np.int64)
    k = e["dec_bucket"].to_numpy().astype(np.int64)
    sig[d, k, j] = e["side"].to_numpy().astype(np.int8)
    return sig


def _market_ret(p: P.Panel) -> np.ndarray:
    """(T,) equal-weighted mean total return of the members."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(np.where(p.member, p.ret, np.nan), axis=1)


def _extend(df: pl.DataFrame, p: P.Panel, rows: dict, n: int, mkt: np.ndarray) -> pl.DataFrame:
    """Trade log exiting at the next close -> exit at the close of session d + n
    (market-adjusted daily returns added for sessions d+2 .. d+n)."""
    pr = np.array([rows[s] for s in df["session"].to_list()], dtype=np.int64)
    pc = df["col"].to_numpy()
    add = np.zeros(df.height)
    for i in range(2, n + 1):
        r = np.where(pr + i < p.T, p.ret[np.minimum(pr + i, p.T - 1), pc], np.nan)
        m = np.where(pr + i < p.T, mkt[np.minimum(pr + i, p.T - 1)], np.nan)
        add += np.nan_to_num(r - m)
    side = df["side"].to_numpy().astype(np.float64)
    g = df["gross"].to_numpy() + side * add
    return df.with_columns(pl.Series("gross", g), pl.Series("net", g - df["cost"].to_numpy()))


def backtest(sets: dict[str, pl.DataFrame], exits=(6, "close", "next_close", "close+5"),
             idea: str = "", params: dict | None = None, hedge: str | None = "SPY",
             years: list[int] | None = None, log_runs: bool = True, save: bool = True,
             cost: C.CostModel | None = None, window: str = "is",
             allow_ph: bool = False) -> dict[tuple[str, str], E.Result]:  # fmt: skip
    """Run each event set (columns session, dec_bucket, security_id, side) with each exit.
    Returns {(set name, exit label): Result}; logs every run (family "news") and saves the
    trade logs to ``<cache>/trades/<set>__<exit>.parquet`` (``CACHE`` in-sample, else
    ``ph.cache_root(CACHE, window)``; the holdout window needs ``allow_ph=True``). ``years``:
    default the window's."""
    from veyra.research import slots

    ph.require(window, allow_ph)
    years = ph.years(window) if years is None else list(years)
    ph.guard(years, "backtest years")
    slots.acquire_slot()
    p = P.cached()
    risk = C.daily_risk(p)
    mkt = _market_ret(p)
    rows = {d: i for i, d in enumerate(p.dates.astype("datetime64[D]").astype(object))}
    d0, d1, _ = E._window_years(window)
    cm = cost or C.CostModel()
    base = [ex for ex in exits if not (isinstance(ex, str) and ex.startswith("close+"))]
    ext = [int(ex.split("+")[1]) for ex in exits if isinstance(ex, str) and ex.startswith("close+")]
    if ext and "next_close" not in base:
        base.append("next_close")
    logs: dict[tuple[str, str], list[pl.DataFrame]] = {}
    dropped: dict[tuple[str, str], int] = {}
    sessions = []
    prev = B.load_year(years[0] - 1) if years[0] - 1 in B.years_built() else None
    for y in years:
        b = B.load_year(y)
        nxt = B.load_year(y + 1) if y + 1 <= B.LAST_YEAR and y + 1 in B.years_built() else None
        hs = C.spread_table(b, prev, p, cm.spread_model)
        sessions.append(b.dates[(b.dates >= d0) & (b.dates <= d1)])
        for name, ev in sets.items():
            sig = _signal(b, ev)
            for ex in base:
                spec = E.Spec(exit=ex, hedge=hedge, cost=cm)
                df, dr = E.simulate(b, p, sig, spec, hs, risk, d0, d1, None, nxt)
                logs.setdefault((name, str(ex)), []).append(df)
                dropped[(name, str(ex))] = dropped.get((name, str(ex)), 0) + dr
                if ex == "next_close":
                    for n in ext:
                        logs.setdefault((name, f"close+{n}"), []).append(
                            _extend(df, p, rows, n, mkt)
                        )
                        dropped[(name, f"close+{n}")] = dropped.get((name, f"close+{n}"), 0) + dr
        prev = b
    sess = np.concatenate(sessions)
    out = {}
    tdir = ph.cache_root(CACHE, window) / "trades"
    if save:
        tdir.mkdir(parents=True, exist_ok=True)
    for (name, ex), parts in logs.items():
        if ex == "next_close" and "next_close" not in [str(e) for e in exits]:
            continue  # only the base of the multi-day exits
        tr = pl.concat(parts)
        exv: int | str = int(ex) if ex.isdigit() else ex
        spec = E.Spec(exit=exv if not str(exv).startswith("close+") else "next_close",
                      hedge=hedge, cost=cm)  # fmt: skip
        r = E.summarise(f"{name}__{ex}", spec, tr, sess, dropped[(name, ex)])
        if str(exv).startswith("close+"):
            r.summary["spec"] = r.summary["spec"].replace("next_close", ex)
        out[(name, ex)] = r
        if log_runs:
            E.log_run(r, FAMILY, idea, {**(params or {}), "set": name, "exit": ex}, window=window)
        if save:
            tr.write_parquet(tdir / f"{name}__{ex.replace('+', 'p')}.parquet")
    return out


# --------------------------------------------------------------------------- analysis


def day_t(df: pl.DataFrame, col: str = "gross") -> tuple[float, float, int]:
    """(mean bp, t with each session's mean as one observation, n)."""
    if df.is_empty():
        return float("nan"), float("nan"), 0
    g = df.group_by("session").agg(pl.col(col).mean())[col].to_numpy()
    m = float(df[col].mean() * 1e4)
    t = float(g.mean() / (g.std(ddof=1) / np.sqrt(g.size))) if g.size > 2 else float("nan")
    return m, t, df.height


def by(df: pl.DataFrame, key: str | pl.Expr, col: str = "gross") -> pl.DataFrame:
    """Mean gross / cost / net bp, day-clustered t, n and hit rate per group."""
    k = key if isinstance(key, pl.Expr) else pl.col(key)
    g = df.with_columns(k.alias("grp"))
    rows = []
    for (v,), part in g.group_by(["grp"], maintain_order=False):
        m, t, n = day_t(part, col)
        rows.append({"grp": v, "n": n, "gross_bp": m, "t": t,
                     "cost_bp": float(part["cost"].mean() * 1e4),
                     "net_bp": float(part["net"].mean() * 1e4),
                     "hit": float((part[col] > 0).mean())})  # fmt: skip
    return pl.DataFrame(rows).sort("grp", nulls_last=True)


def summary_row(r: E.Result, label: str | None = None, trials: int | None = None) -> dict:
    s = r.summary
    yrs = r.by_year
    return {
        "name": label or s["name"], "per_day": s["trades_per_day"], "gross_bp": s["gross_bps"],
        "t": s["t_gross"], "hit": s["hit_rate"], "cost_bp": s["cost_bps"], "net_bp": s["net_bps"],
        "sh_gross": s["sharpe_gross"], "sh_net": s["sharpe_net"],
        "yrs_pos": int((yrs["gross_bps"] > 0).sum()), "top5": s["top5pct_days_share"],
        "capped": s["capped_share"], "n": s["n_trades"], "trials": trials,
    }  # fmt: skip
