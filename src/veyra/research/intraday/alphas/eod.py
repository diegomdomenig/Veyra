"""End-of-day and recurring intraday flows (family ``eod``; ideas J5, J6, J7 and end-of-day
reversal in ``docs/research_ideas.md``). Report: ``reports/intraday/eod.md``.

**End-of-day reversal, conditioned.** :func:`eod_signal` trades every member whose move from
the previous close to ``end`` (15:00 by default; ROD3 of Baltussen, Da & Soebhag), net of the
day's cross-sectional median and divided by its daily volatility (63 sessions through d-1), is
at least ``zmin`` in absolute value: it sells up-movers and buys down-movers at the end of
bucket ``at`` (15:30), so entry is the 15:30-15:35 VWAP. :func:`eod_features` builds, for the
same (session, column) pairs, the conditioning variables a 15:30 decision may use:

- the move itself (``x``, ``z``, cross-sectional rank ``rk``) and the 15:00-15:30 move ``z30``;
- order flow from ``veyra.intraday.trades`` (only same-day-usable columns: ``*_1530``):
  BJZZ retail imbalance ``roib`` and retail share of volume ``rshare``, tick-rule imbalance
  ``ofi`` (09:30-15:30) and ``ofi30`` (15:00-15:30), TRF share ``trf``;
- volume to 15:30 against its 20-session mean ``vsurp``, realised volatility of the 5-minute
  returns to 15:30 over the daily volatility ``rvr``;
- Benzinga articles (at most 2 tickers) published from the previous close to 15:25 ``news``,
  and an earnings release usable that session (``known_best == d``) ``earn``;
- FINRA off-exchange short-sale volume share of session d-1 ``svr`` and its 20-session z
  ``svr_z`` (published after d-1's close, so ``known == d``); short interest days to cover
  ``dtc`` (latest settlement with ``known <= d``; data start 2018);
- SPY's return from the previous session's last trade to 15:30 ``spy_rod``, and to 10:00
  ``spy_f30``; VIX close of d-1 ``vix``; the stock's ADV rank group ``liq``.

Candidates are slices of the broad signal's trade log: :func:`subset` re-summarises a subset
and recomputes the shared SPY-hedge cost for the subset's own batches, so it equals
``events.run`` of the signal "base and condition" (checked for the finalists).

**Same-slot seasonality** (Heston, Korajczyk & Sadka 2010): :func:`slot_returns` gives each
stock's half-hour returns net of SPY (slot 12 runs from 15:30 to the official close);
:func:`slot_signal` trades, at the start of half hour h, the tails of the mean of that slot's
abnormal return over the previous ``window`` sessions, held 30 minutes (exit at the next
slot's first-bucket VWAP, or the closing auction for slot 12). Only the two ends of the day
carry the effect: :func:`close_seasonal_signal` is the conditioned 15:30 -> close candidate,
:func:`open_slot_days` the per-day table for the opening-auction -> 10:00 version (no
``events`` entry exists before the open, so that one is evaluated from the table).

**ETF timing** (market intraday momentum, Gao, Han, Li & Zhou 2018): :func:`spy_days` builds
one row per session (no early closes) and ETF with its returns and day-level conditioning
variables, :func:`spy_timing` turns a subset of days into an ``events.Result`` (entry at the
15:30-15:35 VWAP, exit at the closing auction print).

**Closing-auction pressure** (J7, historical only): :func:`auction_days` gives, per
member-session, the closing auction print against the last regular-session trade, the
auction's share of volume and the next overnight return net of SPY.

**VWAP workaround.** Massive's bar VWAP is often outside the bar's high-low range for ETFs
(see :func:`clean_vwap`); every backtest here runs inside :func:`robust_vwap`.
"""

from __future__ import annotations

import contextlib
import warnings
from collections.abc import Iterator
from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import bars as B
from veyra.research.intraday import calibrate as CAL
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday import features as F

FAMILY = "eod"
BZ = config.DATA_DIR / "clean" / "benzinga"
FINRA = config.DATA_DIR / "clean" / "finra"
MACRO = config.DATA_DIR / "clean" / "macro"
LIQ_EDGES = (100, 300, 600)  # ADV rank groups: top 100, 100-300, 300-600, 600+


def clean_vwap(b: B.Bars) -> B.Bars:
    """``b`` with every bucket VWAP outside the bucket's [low, high] replaced by
    (high + low + close) / 3. Massive's per-bar VWAP includes trades excluded from the high and
    low (prior-reference-price and other off-price prints): for SPY 7-17% of late-day buckets
    lie outside the range, by a median 15-19 bp, and the error leans against the day's move
    (on down days the VWAP is too high), which biases any ETF hedge leg entered at a VWAP."""
    v = np.asarray(b.vwap)
    hi, lo, c = np.asarray(b.high), np.asarray(b.low), np.asarray(b.close)
    with np.errstate(invalid="ignore"):
        bad = (v > hi * (1 + 1e-6)) | (v < lo * (1 - 1e-6))
    out = np.where(bad, (hi + lo + c) / 3, v).astype(np.float32)
    return B.Bars(b.year, b.dates, b.ids, b.col, b.etf, b.early, {**b.data, "vwap": out})


@contextlib.contextmanager
def robust_vwap() -> Iterator[None]:
    """Within the block, ``bars.load_year`` returns :func:`clean_vwap` bars (so
    ``events.run`` enters and hedges at cleaned VWAPs). The shared module is not edited."""
    orig = B.load_year

    def patched(year: int, *a, **k) -> B.Bars:
        return clean_vwap(orig(year, *a, **k))

    B.load_year = patched
    try:
        yield
    finally:
        B.load_year = orig


def _members(b: B.Bars, p: P.Panel) -> np.ndarray:
    return b.daily(p, p.member, False) & ~b.daily(p, p.suspect, True)


def _sigma(b: B.Bars, p: P.Panel) -> tuple[np.ndarray, np.ndarray]:
    sig, adv = C.daily_risk(p)
    return b.daily(p, sig), b.daily(p, adv)


def move(b: B.Bars, p: P.Panel, end: str = "15:00") -> tuple[np.ndarray, np.ndarray]:
    """(D, N) members' return from the previous close to the end of bucket ``end`` minus the
    session's cross-sectional median, and that over the daily volatility (NaN off members,
    on early closes and without a volatility)."""
    x = CAL.rod3(b, p, end)
    m = _members(b, p) & np.isfinite(x) & ~b.early[:, None]
    x = np.where(m, x, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        x = x - np.nanmedian(x, axis=1, keepdims=True)
        sd, _ = _sigma(b, p)
        z = np.where(sd > 0, x / sd, np.nan)
    return x, z


def eod_signal(zmin: float = 0.5, end: str = "15:00", at: str = "15:30"):
    """Fade every member's move (previous close -> ``end``, net of the median) of at least
    ``zmin`` daily volatilities, at the end of bucket ``at``."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        _, z = move(b, p, end)
        sig = np.zeros((b.D, B.NB, b.N), np.int8)
        with np.errstate(invalid="ignore"):
            s = np.where(np.abs(z) >= zmin, -np.sign(z), 0)
        sig[:, B.bucket_of(at), :] = np.nan_to_num(s).astype(np.int8)
        return sig

    return fn


# --------------------------------------------------------------------------- features


def _cs_rank(x: np.ndarray) -> np.ndarray:
    """(D, N) cross-sectional rank in [0, 1] of the finite entries (NaN elsewhere)."""
    out = np.full(x.shape, np.nan)
    for d in range(x.shape[0]):
        j = np.flatnonzero(np.isfinite(x[d]))
        if j.size > 1:
            out[d, j] = x[d, j].argsort().argsort() / (j.size - 1)
    return out


def _liq_group(b: B.Bars, p: P.Panel) -> np.ndarray:
    """(D, N) 0..3: ADV (21 sessions through d-1) rank among the session's members."""
    _, adv = _sigma(b, p)
    m = _members(b, p)
    a = np.where(m & np.isfinite(adv), adv, np.nan)
    out = np.full(a.shape, -1, np.int8)
    for d in range(b.D):
        j = np.flatnonzero(np.isfinite(a[d]))
        r = (-a[d, j]).argsort().argsort()
        out[d, j] = np.searchsorted(np.array(LIQ_EDGES), r, side="right")
    return out


def _cum_volume_surprise(b: B.Bars, prev: B.Bars | None, k: int, window: int = 20):
    """(D, N) volume of buckets 0..k over its mean over the previous ``window`` sessions."""
    v = np.asarray(b.volume[:, : k + 1, :], dtype=np.float64).sum(1)
    pv = None if prev is None else np.asarray(prev.volume[:, : k + 1, :], np.float64).sum(1)
    full, lead = F._stack_prev(v, b, prev if pv is not None else None, pv, window)
    m = F._past_mean(full, window, window // 2)[lead:]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(m > 0, v / m, np.nan)


def _trades_1530(b: B.Bars) -> dict[str, np.ndarray]:
    from veyra.intraday import trades as T

    cols = ["retail_oib_1530", "retail_buy_volume_1530", "retail_sell_volume_1530",
            "volume_1530", "ofi_tick_1530", "ofi_tick_1500_1530", "trf_volume_share_1530"]  # fmt: skip
    df = (
        T.scan([b.year])
        .filter(pl.col("security_id").is_in(b.ids))
        .select("security_id", "session_date", *cols)
        .collect()
    )
    pos = {s: i for i, s in enumerate(b.ids)}
    drow = {d: i for i, d in enumerate(b.dates.astype(object))}
    di = np.array([drow.get(d, -1) for d in df["session_date"].to_list()])
    ji = np.array([pos[s] for s in df["security_id"].to_list()])
    ok = di >= 0
    out = {}
    for c in cols:
        a = np.full((b.D, b.N), np.nan)
        a[di[ok], ji[ok]] = df[c].cast(pl.Float64).to_numpy()[ok]
        out[c] = a
    with np.errstate(invalid="ignore", divide="ignore"):
        rv = out["retail_buy_volume_1530"] + out["retail_sell_volume_1530"]
        out["rshare"] = np.where(out["volume_1530"] > 0, rv / out["volume_1530"], np.nan)
    return out


def _short_volume(b: B.Bars, window: int = 20) -> tuple[np.ndarray, np.ndarray]:
    """(D, N) FINRA short-sale volume share of the last session known by d (d-1), and its z
    against the previous ``window`` known values."""
    files = [FINRA / "short_volume" / f"{y}.parquet" for y in (b.year - 1, b.year)]
    df = (
        pl.scan_parquet([f for f in files if f.exists()])
        .filter(pl.col("security_id").is_in(b.ids) & (pl.col("total_volume") > 0))
        .group_by("security_id", "known")
        .agg((pl.col("short_volume").sum() / pl.col("total_volume").sum()).alias("svr"))
        .collect()
        .sort("security_id", "known")
        .with_columns(
            pl.col("svr")
            .shift(1)
            .rolling_mean(window, min_samples=10)
            .over("security_id")
            .alias("mu"),
            pl.col("svr")
            .shift(1)
            .rolling_std(window, min_samples=10)
            .over("security_id")
            .alias("sd"),
        )  # fmt: skip
        .with_columns(((pl.col("svr") - pl.col("mu")) / pl.col("sd")).alias("z"))
    )
    pos = {s: i for i, s in enumerate(b.ids)}
    kd = df["known"].to_numpy().astype("datetime64[D]")
    di = np.searchsorted(b.dates, kd)
    ok = (di < b.D) & (b.dates[np.minimum(di, b.D - 1)] == kd)
    ji = np.array([pos[s] for s in df["security_id"].to_list()])
    svr, z = np.full((b.D, b.N), np.nan), np.full((b.D, b.N), np.nan)
    svr[di[ok], ji[ok]] = df["svr"].to_numpy()[ok]
    z[di[ok], ji[ok]] = df["z"].to_numpy()[ok]
    return svr, z


def _short_interest(b: B.Bars, p: P.Panel) -> np.ndarray:
    """(D, N) days to cover: latest short interest known by d over the 21-session mean share
    volume through d-1 (NaN before the data start, 2018)."""
    si = (
        pl.scan_parquet(FINRA / "short_interest.parquet")
        .filter(pl.col("security_id").is_in(b.ids) & (pl.col("known") <= b.dates[-1].item()))
        .group_by("security_id", "known")
        .agg(pl.col("short_interest").max())
        .collect()
        .sort("known")
    )
    out = np.full((b.D, b.N), np.nan)
    if si.is_empty():
        return out
    pos = {s: i for i, s in enumerate(b.ids)}
    cal = pl.DataFrame({"session": b.dates})
    j = (
        cal.join(si.select(pl.col("security_id").unique()), how="cross")
        .sort("session")
        .join_asof(
            si.rename({"known": "session"}).sort("session"),
            on="session",
            by="security_id",
            strategy="backward",
        )  # fmt: skip
        .drop_nulls("short_interest")
    )
    drow = {d: i for i, d in enumerate(b.dates.astype(object))}
    di = np.array([drow[d] for d in j["session"].to_list()])
    ji = np.array([pos[s] for s in j["security_id"].to_list()])
    out[di, ji] = j["short_interest"].to_numpy().astype(np.float64)
    from veyra.research import ops

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        vol = b.daily(p, ops.delay(ops.ts_mean(p.volume.astype(np.float64), 21, 5), 1))
        return np.where(vol > 0, out / vol, np.nan)


def _news_earn(b: B.Bars, last_bucket: int) -> tuple[np.ndarray, np.ndarray]:
    """(D, N) Benzinga articles (<= 2 tickers) from the previous close to the end of bucket
    ``last_bucket``, and an earnings release usable by a 15:30 decision on d."""
    intra, over = CAL.news_counts(b, 2)
    news = over.astype(np.int32) + intra[:, : last_bucket + 1, :].sum(1)
    e = (
        pl.scan_parquet(BZ / "earnings.parquet")
        .filter(pl.col("security_id").is_in(b.ids))
        .filter(pl.col("known_best").is_between(b.dates[0].item(), b.dates[-1].item()))
        .select("security_id", "known_best")
        .collect()
    )
    earn = np.zeros((b.D, b.N), bool)
    pos = {s: i for i, s in enumerate(b.ids)}
    di = np.searchsorted(b.dates, e["known_best"].to_numpy().astype("datetime64[D]"))
    ok = di < b.D
    ji = np.array([pos[s] for s in e["security_id"].to_list()])
    earn[di[ok], ji[ok]] = True
    return news, earn


def _vix_prev(dates: np.ndarray) -> np.ndarray:
    """(D,) VIX close known by each session (the previous close)."""
    v = (
        pl.scan_parquet(MACRO / "cboe.parquet")
        .filter((pl.col("index") == "VIX") & (pl.col("known") < ph.HARD_STOP))  # holdout sealed
        .select("known", "close")
        .collect()
        .sort("known")
    )
    s = pl.DataFrame({"session": np.asarray(dates, dtype="datetime64[D]")})
    j = s.join_asof(v.rename({"known": "session"}), on="session", strategy="backward")
    return j["close"].to_numpy()


def spy_rod(b: B.Bars, prev: B.Bars | None, at: str = "15:30", ticker: str = "SPY") -> np.ndarray:
    """(D,) an ETF's (SPY's) return from the previous session's last trade to the end of
    bucket ``at``."""
    h = b.etf[ticker]
    end = np.where(b.early, B.NB_EARLY, B.NB) - 1
    last = np.asarray(b.close[np.arange(b.D), end, h], dtype=np.float64)
    p0 = np.nan
    if prev is not None and ticker in prev.etf:
        pe = (B.NB_EARLY if prev.early[-1] else B.NB) - 1
        p0 = float(prev.close[-1, pe, prev.etf[ticker]])
    pl_ = np.append(p0, last[:-1])
    return np.asarray(b.close[:, B.bucket_of(at), h], dtype=np.float64) / pl_ - 1


def eod_features(b: B.Bars, p: P.Panel, prev: B.Bars | None, end: str = "15:00",
                 at: str = "15:30") -> pl.DataFrame:  # fmt: skip
    """One row per member-session (no early closes) with the 15:30 conditioning variables
    (see the module docstring), keyed by ``session`` and the panel column ``col``."""
    k = B.bucket_of(at)
    x, z = move(b, p, end)
    _, z_at = move(b, p, at)
    sd, adv = _sigma(b, p)
    c = np.asarray(b.close, dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        r30 = c[:, k, :] / c[:, B.bucket_of(end), :] - 1
        r30 = r30 - np.nanmedian(np.where(np.isfinite(z), r30, np.nan), axis=1, keepdims=True)
        z30 = r30 / (sd * np.sqrt(30 / 390))
    r5 = F.ret5(b, p)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        rv = np.sqrt(np.nansum(r5[:, 1 : k + 1, :] ** 2, axis=1))
        rvr = np.where(sd > 0, rv / sd, np.nan)
    tr = _trades_1530(b)
    svr, svr_z = _short_volume(b)
    dtc = _short_interest(b, p)
    news, earn = _news_earn(b, k - 1)
    liq = _liq_group(b, p)
    srod = spy_rod(b, prev, at)
    sf30 = spy_rod(b, prev, "10:00")
    vix = _vix_prev(b.dates)
    m = np.isfinite(z)
    d, j = np.nonzero(m)
    g = lambda a: a[d, j]  # noqa: E731
    return pl.DataFrame({
        "session": b.dates[d], "col": b.col[j], "x": g(x), "z": g(z), "z_at": g(z_at),
        "rk": g(_cs_rank(np.where(m, x, np.nan))), "z30": g(z30), "sigma": g(sd), "adv": g(adv),
        "liq": g(liq), "rvr": g(rvr), "vsurp": g(_cum_volume_surprise(b, prev, k)),
        "roib": g(tr["retail_oib_1530"]), "rshare": g(tr["rshare"]),
        "ofi": g(tr["ofi_tick_1530"]), "ofi30": g(tr["ofi_tick_1500_1530"]),
        "trf": g(tr["trf_volume_share_1530"]), "svr": g(svr), "svr_z": g(svr_z), "dtc": g(dtc),
        "news": g(news), "earn": g(earn), "spy_rod": srod[d], "spy_f30": sf30[d], "vix": vix[d],
    })  # fmt: skip


# --------------------------------------------------------------------------- subsets


def subset(base: E.Result, keep: pl.DataFrame | pl.Series, name: str) -> E.Result:
    """``base`` restricted to the trades in ``keep`` (a boolean mask over ``base.trades`` or
    a frame with ``session``, ``bucket``, ``col``), with the SPY-hedge cost recomputed for
    the subset's batches (one ETF order per session and entry bucket for the batch's net
    exposure, at the per-unit cost implied by the base run)."""
    t = base.trades
    if isinstance(keep, pl.Series):
        s = t.filter(keep)
    else:
        s = t.join(keep.select("session", "bucket", "col").unique(), on=["session", "bucket",
                                                                         "col"])  # fmt: skip
    s = _rehedge(t, s)
    sessions = base.daily["session"].to_numpy()
    return E.summarise(name, base.spec, s, sessions, 0)


def _rehedge(full: pl.DataFrame, s: pl.DataFrame) -> pl.DataFrame:
    if s.is_empty() or "cost_hedge" not in s.columns:
        return s
    key = ["session", "bucket"]
    unit = (
        full.group_by(key)
        .agg(
            (pl.col("side") * pl.col("beta")).sum().abs().alias("net"),
            pl.len().alias("n"),
            pl.col("cost_hedge").first().alias("ch"),
        )  # fmt: skip
        .with_columns(
            pl.when(pl.col("net") > 0)
            .then(pl.col("ch") * pl.col("n") / pl.col("net"))
            .alias("unit")
        )  # fmt: skip
    )
    med = unit["unit"].median()
    unit = unit.with_columns(pl.col("unit").fill_null(med if med is not None else 0.0))
    sub = s.group_by(key).agg(
        (pl.col("side") * pl.col("beta")).sum().abs().alias("snet"), pl.len().alias("sn")
    )
    s = (
        s.join(sub, on=key)
        .join(unit.select(*key, "unit"), on=key)
        .with_columns((pl.col("snet") / pl.col("sn") * pl.col("unit")).alias("ch_new"))
    )
    return s.with_columns(
        (pl.col("cost") - pl.col("cost_hedge") + pl.col("ch_new")).alias("cost"),
        pl.col("ch_new").alias("cost_hedge"),
    ).with_columns((pl.col("gross") - pl.col("cost")).alias("net")).drop("snet", "sn", "unit",
                                                                          "ch_new")  # fmt: skip


def calendar_flags(sessions: pl.Series) -> pl.DataFrame:
    """Per session: turn of month (last session and first three), monthly option expiry (the
    third Friday, or the Thursday before when that Friday is a holiday), its week, quarterly
    expiry / S&P rebalance (March, June, September, December), Russell reconstitution (fourth
    Friday of June) and MSCI rebalances (last session of February, May, August, November)."""
    s = sorted(set(sessions.to_list()))
    df = pl.DataFrame({"session": s}).with_columns(
        pl.col("session").dt.year().alias("y"), pl.col("session").dt.month().alias("m")
    )
    df = df.with_columns(
        pl.int_range(pl.len()).over("y", "m").alias("i"),
        (pl.len().over("y", "m") - 1 - pl.int_range(pl.len()).over("y", "m")).alias("i_rev"),
    )

    def third_friday(y: int, m: int) -> date:
        d = date(y, m, 15)
        return d + timedelta(days=(4 - d.weekday()) % 7)

    sset = set(s)
    opex = set()
    for y, m in {(d.year, d.month) for d in s}:
        f = third_friday(y, m)
        opex.add(f if f in sset else f - timedelta(days=1))
    russell = set()
    for y in {d.year for d in s}:
        d = date(y, 6, 22)
        russell.add(d + timedelta(days=(4 - d.weekday()) % 7))
    return df.with_columns(
        ((pl.col("i") <= 2) | (pl.col("i_rev") == 0)).alias("tom"),
        pl.col("session").is_in(list(opex)).alias("opex"),
        pl.col("session")
        .map_elements(lambda d: any(0 <= (o - d).days <= 4 for o in opex), return_dtype=pl.Boolean)
        .alias("opex_week"),  # fmt: skip
        (pl.col("session").is_in(list(opex)) & pl.col("m").is_in([3, 6, 9, 12])).alias("quad"),
        pl.col("session").is_in(list(russell)).alias("russell"),
        ((pl.col("i_rev") == 0) & pl.col("m").is_in([2, 5, 8, 11])).alias("msci"),
    ).select("session", "tom", "opex", "opex_week", "quad", "russell", "msci")


def macro_days(sessions: pl.Series) -> pl.DataFrame:
    """Per session: scheduled releases that move the market (employment report, CPI, GDP at
    08:30; FOMC statements at 14:00)."""
    r = pl.read_parquet(MACRO / "releases.parquet")
    pick = {"Employment Situation": "nfp", "Consumer Price Index": "cpi",
            "Gross Domestic Product": "gdp", "FOMC statement (meeting)": "fomc"}  # fmt: skip
    out = pl.DataFrame({"session": sessions.unique().sort()})
    for name, lab in pick.items():
        ds = r.filter(pl.col("release") == name)["date"].unique()
        out = out.with_columns(pl.col("session").is_in(ds.implode()).alias(lab))
    return out.with_columns(pl.any_horizontal("nfp", "cpi", "gdp", "fomc").alias("macro"))


# --------------------------------------------------------------------------- slot seasonality


def slot_returns(b: B.Bars, p: P.Panel) -> np.ndarray:
    """(D, 13, N) half-hour log returns net of SPY: slot h from the end of bucket 6h-1 to the
    end of 6h+5 (slot 0 from the official open, slot 12 to the official close; SPY's last
    5-minute close stands in for its close). NaN on early closes."""
    c = np.log(np.asarray(b.close, dtype=np.float64))
    with np.errstate(invalid="ignore", divide="ignore"):
        o = np.log(b.daily(p, p.open))
        cl = np.log(b.daily(p, p.close))
    ends = c[:, 5::6, :]  # (D, 13, N) at the end of each half hour
    ends[:, 12, :] = np.where(b.col >= 0, cl, ends[:, 12, :])
    start = np.concatenate([o[:, None, :], ends[:, :-1, :]], axis=1)
    h = b.etf["SPY"]
    start[:, 0, h] = np.log(np.asarray(b.open[:, 0, h], dtype=np.float64))
    r = ends - start
    r = r - r[:, :, [h]]
    r[b.early] = np.nan
    return r


def slot_signal(window: int = 40, frac: float = 0.05, min_obs: int | None = None,
                slots: tuple[int, ...] = tuple(range(1, 13))):  # fmt: skip
    """At the start of each half hour h in ``slots`` (decision at the end of bucket 6h-1),
    buy the top and sell the bottom ``frac`` of members by the mean of slot h's abnormal
    return over the previous ``window`` sessions."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        mu = slot_mean(b, p, window, min_obs)
        m = _members(b, p) & ~b.early[:, None]
        sig = np.zeros((b.D, B.NB, b.N), np.int8)
        for h in slots:
            x = np.where(m, mu[:, h, :], np.nan)
            rk = _cs_rank(x)
            s = np.where(rk >= 1 - frac, 1, np.where(rk <= frac, -1, 0))
            sig[:, 6 * h - 1, :] = s
        return sig

    return fn


_PREV_CACHE: dict = {}


def slot_mean(b: B.Bars, p: P.Panel, window: int, min_obs: int | None = None) -> np.ndarray:
    """(D, 13, N) mean abnormal return of each slot over the previous ``window`` sessions."""
    key = (b.year, window, min_obs)
    if key in _PREV_CACHE:
        return _PREV_CACHE[key]
    r = slot_returns(b, p)
    prev = B.load_year(b.year - 1) if b.year - 1 in B.years_built() else None
    pr = slot_returns(prev, p) if prev is not None else None
    full, lead = F._stack_prev(r, b, prev, pr, window)
    out = F._past_mean(full, window, min_obs or window // 2)[lead:]
    _PREV_CACHE.clear()
    _PREV_CACHE[key] = out
    return out


# --------------------------------------------------------------------------- SPY timing


def spy_days(years: list[int], p: P.Panel | None = None,
             tickers: tuple[str, ...] = ("SPY",)) -> pl.DataFrame:  # fmt: skip
    """One row per regular session of ``years`` and ETF in ``tickers``: its returns (previous last trade -> 10:00,
    -> 15:00, -> 15:30; 15:00 -> 15:30; 15:30 last trade -> last trade; 15:30-15:35 VWAP ->
    closing auction print ``r_exec``), realised 5-minute volatility to 15:30 over its previous
    60-session mean ``rv_ratio``, the previous session's VIX close, the model's entry
    half-spread, and SPY's ``rod`` as ``spy_rod``."""
    from veyra.intraday import trades as T

    rows = []
    prev = B.load_year(years[0] - 1) if years[0] - 1 in B.years_built() else None
    for y in years:
        b = clean_vwap(B.load_year(y))
        hs_all = C.half_spread(b, prev)
        srod = spy_rod(b, prev, "15:30")
        for tk in tickers:
            if tk not in b.etf:
                continue
            h = b.etf[tk]
            auc = (
                T.scan([y]).filter(pl.col("security_id") == b.ids[h])
                .select("session_date", "close_auction_price").collect()
            )  # fmt: skip
            ap = dict(zip(auc["session_date"].to_list(), auc["close_auction_price"].to_list(),
                          strict=True))  # fmt: skip
            c = np.asarray(b.close[:, :, h], dtype=np.float64)
            end = np.where(b.early, B.NB_EARLY, B.NB) - 1
            last = c[np.arange(b.D), end]
            r0 = spy_rod(b, prev, "15:30", tk) + 1
            pc = c[:, B.bucket_of("15:30")] / r0  # previous last trade
            k30, k15, k1530 = B.bucket_of("10:00"), B.bucket_of("15:00"), B.bucket_of("15:30")
            r5 = np.diff(np.log(c), axis=1)
            rv = np.sqrt(np.nansum(r5[:, :k1530] ** 2, axis=1))
            hs = hs_all[:, 12, h]
            aucp = np.array([ap.get(d, np.nan) for d in b.dates.astype(object)], dtype=np.float64)
            v72 = np.asarray(b.vwap[:, k1530 + 1, h], dtype=np.float64)
            rows.append(pl.DataFrame({
                "ticker": tk, "session": b.dates, "early": b.early, "r_f30": c[:, k30] / pc - 1,
                "r_1500": c[:, k15] / pc - 1, "rod": c[:, k1530] / pc - 1,
                "r_12": c[:, k1530] / c[:, k15] - 1, "r_last": last / c[:, k1530] - 1,
                "r_exec": aucp / v72 - 1, "rv": rv, "hs": hs.astype(np.float64), "spy_rod": srod,
            }))  # fmt: skip
        prev = b
    df = pl.concat(rows).filter(~pl.col("early")).sort("ticker", "session")
    df = df.with_columns(
        (pl.col("rv") / pl.col("rv").shift(1).rolling_mean(60, min_samples=20))
        .over("ticker").alias("rv_ratio"),
    )  # fmt: skip
    u = np.unique(df["session"].to_numpy().astype("datetime64[D]"))
    return df.join(pl.DataFrame({"session": u, "vix": _vix_prev(u)}), on="session", how="left")


def spy_timing(days: pl.DataFrame, side: pl.Expr, name: str, cm: C.CostModel | None = None,
               all_sessions: np.ndarray | None = None) -> E.Result:  # fmt: skip
    """SPY over the last half hour on the given days: ``side`` (+1 / -1 / 0) times the 15:30-15:35
    VWAP -> closing-auction return. Costs: entry half-spread (model estimate) and fee, exit at
    the auction (``auction_bps``)."""
    cm = cm or C.CostModel()
    t = (
        days.with_columns(side.alias("side"))
        .filter((pl.col("side") != 0) & pl.col("r_exec").is_finite())
        .with_columns(
            (pl.col("side") * pl.col("r_exec")).alias("gross"),
            (pl.col("hs").fill_null(0.5e-4) + (cm.fee_bps + cm.auction_bps) / 1e4).alias("cost"),
            pl.lit(False).alias("capped"),
        )
        .with_columns((pl.col("gross") - pl.col("cost")).alias("net"))
        .select("session", "side", "gross", "cost", "net", "capped")
    )
    sess = all_sessions if all_sessions is not None else days["session"].to_numpy()
    spec = E.Spec(exit="close", hedge=None, cost=cm)
    return E.summarise(name, spec, t, sess, 0)


# --------------------------------------------------------------------------- closing auction


def auction_days(b: B.Bars, p: P.Panel, prev: B.Bars | None) -> pl.DataFrame:
    """Per member-session (no early closes): the closing auction print over the last regular
    trade (``dev``), over the 15:55-16:00 VWAP (``dev_v``), the auction share of volume, the
    next session's overnight return (``r_on1``, with splits and dividends) and SPY's (last
    trade -> first trade), the session's return to the last trade ``r_day`` and the daily
    volatility."""
    from veyra.intraday import trades as T

    a = (
        T.scan([b.year]).filter(pl.col("security_id").is_in(b.ids))
        .select("security_id", "session_date", "close_auction_price", "close_auction_share",
                "last_regular", "close_auction_source")
        .collect()
    )  # fmt: skip
    pos = {s: i for i, s in enumerate(b.ids)}
    drow = {d: i for i, d in enumerate(b.dates.astype(object))}
    di = np.array([drow.get(d, -1) for d in a["session_date"].to_list()])
    ji = np.array([pos[s] for s in a["security_id"].to_list()])
    ok = di >= 0
    ap, sh, lr = (np.full((b.D, b.N), np.nan) for _ in range(3))
    ap[di[ok], ji[ok]] = a["close_auction_price"].to_numpy()[ok]
    sh[di[ok], ji[ok]] = a["close_auction_share"].to_numpy()[ok]
    lr[di[ok], ji[ok]] = a["last_regular"].to_numpy()[ok]
    rows = b.rows_in(p)
    nxt = np.minimum(rows + 1, p.T - 1)
    r_on1 = np.full((b.D, b.N), np.nan)
    m = b.col >= 0
    r_on1[:, m] = p.r_on[nxt][:, b.col[m]]
    r_on1[rows + 1 >= p.T] = np.nan
    h = b.etf["SPY"]
    last = np.asarray(b.close[np.arange(b.D), np.where(b.early, B.NB_EARLY, B.NB) - 1, h], float)
    nb = B.load_year(b.year + 1) if b.year + 1 in B.years_built() else None
    nxt_open = np.append(np.asarray(b.open[1:, 0, h], float),
                         float(nb.open[0, 0, nb.etf["SPY"]]) if nb is not None else np.nan)  # fmt: skip
    spy_on = nxt_open / last - 1
    v77 = np.asarray(clean_vwap(b).vwap[:, 77, :], dtype=np.float64)
    sd, _ = _sigma(b, p)
    close = b.daily(p, p.close)
    with np.errstate(invalid="ignore", divide="ignore"):
        r_day = (1 + b.daily(p, p.r_on)) * (lr / b.daily(p, p.open)) - 1
        dev = ap / lr - 1
        dev_v = ap / v77 - 1
    mem = _members(b, p) & ~b.early[:, None] & np.isfinite(dev) & np.isfinite(r_on1)
    d, j = np.nonzero(mem)
    return pl.DataFrame({
        "session": b.dates[d], "col": b.col[j], "dev": dev[d, j], "dev_v": dev_v[d, j],
        "share": sh[d, j], "r_on1": r_on1[d, j], "spy_on": spy_on[d], "r_day": r_day[d, j],
        "sigma": sd[d, j], "close_vs_auction": close[d, j] / ap[d, j] - 1,
        "liq": _liq_group(b, p)[d, j],
    })  # fmt: skip


# --------------------------------------------------------------------------- opening slot


def open_slot_days(b: B.Bars, p: P.Panel, prev: B.Bars | None,
                   cm: C.CostModel | None = None) -> pl.DataFrame:  # fmt: skip
    """Per member-session (no early closes) for the opening half hour, measured from the
    listing exchange's opening auction print (``trades.open_auction_price``; the daily open is
    not the auction on 13-52% of sessions): ``r0`` = auction -> 10:00 last trade and ``r_exec``
    = auction -> 10:00-10:05 VWAP (cleaned), both net of SPY's same return (SPY's own auction
    print), plus the model's exit cost at 10:00 (half-spread, impact, fee) ``cost_x``. Entry at
    the auction pays ``auction_bps``."""
    from veyra.intraday import trades as T

    cm = cm or C.CostModel()
    bc = clean_vwap(b)
    a = (
        T.scan([b.year]).filter(pl.col("security_id").is_in(b.ids))
        .select("security_id", "session_date", "open_auction_price").collect()
    )  # fmt: skip
    pos = {s: i for i, s in enumerate(b.ids)}
    drow = {d: i for i, d in enumerate(b.dates.astype(object))}
    di = np.array([drow.get(d, -1) for d in a["session_date"].to_list()])
    ji = np.array([pos[s] for s in a["security_id"].to_list()])
    ok = di >= 0
    oa = np.full((b.D, b.N), np.nan)
    oa[di[ok], ji[ok]] = a["open_auction_price"].to_numpy()[ok]
    k = B.bucket_of("10:00")
    c5 = np.asarray(b.close[:, k, :], dtype=np.float64)
    v6 = np.asarray(bc.vwap[:, k + 1, :], dtype=np.float64)
    h = b.etf["SPY"]
    with np.errstate(invalid="ignore", divide="ignore"):
        r0 = c5 / oa - 1
        rx = v6 / oa - 1
        r0 = r0 - r0[:, [h]]
        rx = rx - rx[:, [h]]
    hs = C.half_spread(b, prev)[:, 1, :]
    floor = C.tick_floor(b)
    sig, adv = C.daily_risk(p)
    imp = C.impact(b.daily(p, sig), b.daily(p, adv), cm)
    spread = np.fmax(np.where(np.isfinite(hs) & (hs > 0), hs * cm.spread_mult, 5e-4), floor)
    cost_x = spread + np.nan_to_num(imp) + cm.fee_bps / 1e4
    dv6 = np.asarray(b.volume[:, k + 1, :], dtype=np.float64) * v6
    m = _members(b, p) & ~b.early[:, None] & np.isfinite(r0)
    d, j = np.nonzero(m)
    return pl.DataFrame({
        "session": b.dates[d], "col": b.col[j], "r0": r0[d, j], "r_exec": rx[d, j],
        "cost_x": cost_x[d, j], "capped": (cm.notional > cm.max_participation * dv6)[d, j],
        "liq": _liq_group(b, p)[d, j],
    })  # fmt: skip


def close_seasonal_signal(frac: float = 0.05, min_cons: float = 0.2, min_amu: float = 0.057,
                          need_mu5: bool = True, need_eod: bool = True, zmin: float = 0.0,
                          max_liq: int = 3):  # fmt: skip
    """Candidate "close seasonality": at 15:30 (entry at the 15:30-15:35 VWAP, exit at the
    closing auction) trade members in the top / bottom ``frac`` of the 40-session mean of their
    abnormal 15:30 -> close return, in its direction, when

    - the share of the past 40 sessions with that sign is at least 0.5 + ``min_cons``;
    - the mean is at least ``min_amu`` daily volatilities;
    - (``need_mu5``) the 5-session mean has the same sign;
    - (``need_eod``) the end-of-day reversal agrees: the move from the previous close to 15:00
      (net of the median) is against the trade, by at least ``zmin`` daily volatilities;
    - the name's ADV rank group is at most ``max_liq`` (0: top 100, ..., 3: 600+)."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        mu40 = slot_mean(b, p, 40)[:, 12, :]
        mu5 = slot_mean(b, p, 5)[:, 12, :]
        r = slot_returns(b, p)[:, 12, :]
        prev = B.load_year(b.year - 1) if b.year - 1 in B.years_built() else None
        pr = slot_returns(prev, p)[:, 12, :] if prev is not None else None
        up = np.where(np.isfinite(r), (r > 0).astype(float), np.nan)
        pup = None if pr is None else np.where(np.isfinite(pr), (pr > 0).astype(float), np.nan)
        full, lead = F._stack_prev(up, b, prev, pup, 40)
        pos = F._past_mean(full, 40, 20)[lead:]
        sd, _ = _sigma(b, p)
        _, z = move(b, p, "15:00")
        m = _members(b, p) & ~b.early[:, None] & (_liq_group(b, p) <= max_liq)
        rk = _cs_rank(np.where(m, mu40, np.nan))
        side = np.where(rk >= 1 - frac, 1, np.where(rk <= frac, -1, 0))
        with np.errstate(invalid="ignore", divide="ignore"):
            ok = (side * (pos - 0.5) >= min_cons) & (np.abs(mu40) / sd >= min_amu)
            if need_mu5:
                ok &= side * mu5 > 0
            if need_eod:
                ok &= -side * z > zmin
        sig = np.zeros((b.D, B.NB, b.N), np.int8)
        sig[:, B.bucket_of("15:30"), :] = np.where(ok & m, side, 0)
        return sig

    return fn
