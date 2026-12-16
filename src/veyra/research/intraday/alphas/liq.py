"""Family **liq**: liquidity provision, i.e. fading abnormal moves that come with no news
(ideas J9, J14 and the no-news half of J8 in ``docs/research_ideas.md``).

The calibration (``calibrate.news_vs_nonews("nonews")``) fades the session's first 15-minute
abnormal move beyond 3 daily sigmas on names without news and earns about 2.7 bp a trade.
This module builds, once per year, a wide **event table**: every candidate trade with the
features known at the decision and its outcome under several exits, so that conditional
setups can be studied by slicing one table instead of re-running the backtester.

**Move events** (:func:`move_events`). At the end of bucket k (k = 3 .. 74, 09:50 .. 15:45),
for each member on a full session:

- ``ab3``: 15-minute log return (end of k-3 to end of k) minus SPY's, and ``z3`` = ab3 over its
  time-of-day RMS (same stock and bucket, previous 60 sessions: ``features.slot_profile``);
- an event is a *record*: ``|z3| >= ZMIN`` and above every earlier ``|z3|`` of the session, so
  "the session's first move beyond T" for any T >= ZMIN is ``|z3| >= T & prior_max < T``;
- the calibration's own events (first 15-minute move beyond 3 daily sigmas, buckets 3 .. 66,
  flag ``cal``) are added so the pipeline can be checked against it.

The trade fades the move (``side = -sign(ab3)``), enters at the VWAP of bucket k+1 and is
simulated by ``events.simulate`` for a set of exits (gross/cost/net per exit, SPY-hedged,
beta 1). ``path_c`` / ``path_v`` (events x 78, float32) hold the stock's close and VWAP of every
bucket from the entry bucket on, relative to the entry price, so stops, targets, sector
hedges and other exits can be simulated afterwards (:func:`path_exit`).

**Gap events** (:func:`gap_events`): every member with ``|r_on| >= 1.5`` overnight sigmas,
decided at the end of bucket 0 (09:35) and bucket 1 (09:40), fading the gap.

**Point in time.** Features at (d, k) use bars up to bucket k, daily data up to d-1 and the
official open of d (``r_on``), pre-market volume of d (04:00-09:30), the previous session's
tick-trade features (``known`` = d) and ``ofi_tick_first30`` only when k >= 5 (10:00). News:
``news_before`` counts articles published from the previous session's close to the end of
bucket k-1 (one bucket of latency); ``news_later`` (published from bucket k to the close)
is a diagnostic of the calibration's look-ahead and must never be a filter. Earnings: a
release with ``known_best`` = d counts only when its time is before bucket k.
"""

from __future__ import annotations

import logging
import warnings
from datetime import timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops, ph
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday import calibrate as CAL
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E
from veyra.research.intraday import features as F

log = logging.getLogger(__name__)

ZMIN = 2.5
GAP_ZMIN = 1.5
K_FIRST, K_LAST = 3, 74
SECTORS = ("XLK", "XLF", "XLE", "XLV", "XLI", "XLY", "XLP", "XLU", "XLB")
EXITS: tuple[int | str, ...] = (1, 2, 3, 6, 12, 24, "close", "next_open")
GAP_EXITS: tuple[int | str, ...] = (6, 12, "close")
NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
EARNINGS = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
DAILY_FEATURES = config.DATA_DIR / "clean" / "intraday" / "daily_features.parquet"
REG_OPEN = 570  # minutes after midnight, New York
REG_CLOSE = 960
EARLY_CLOSE = 780


def exit_tag(ex: int | str) -> str:
    return f"h{ex}" if isinstance(ex, int) else str(ex)


# --------------------------------------------------------------------------- news


def news_grid(b: B.Bars, max_tickers: int | None = None) -> tuple[np.ndarray, np.ndarray]:
    """(D, 78, N) Benzinga articles published in each bucket, and (D, N) articles published
    from the previous session's close to this session's open (weekends and holidays roll to
    the next session; on early closes articles after 13:00 roll forward too). Articles naming
    more than ``max_tickers`` tickers are skipped (None: keep all)."""
    lo, hi = b.dates[0].astype(object), b.dates[-1].astype(object)
    lf = pl.scan_parquet(NEWS_TICKERS).filter(pl.col("security_id").is_in(b.ids))
    if max_tickers is not None:
        lf = lf.filter(pl.col("n_tickers") <= max_tickers)
    nt = (
        lf.with_columns(pl.col("published").dt.convert_time_zone("America/New_York").alias("ny"))
        .filter(pl.col("ny").dt.date().is_between(lo - timedelta(days=10), hi))
        .select("security_id", "ny")
        .collect()
    )
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in nt["security_id"].to_list()], dtype=np.int64)
    ny = nt["ny"]
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    di = np.searchsorted(b.dates, day, side="left")
    dc = np.minimum(di, b.D - 1)
    same = (di < b.D) & (b.dates[dc] == day)
    end = np.where(b.early[dc], EARLY_CLOSE, REG_CLOSE)
    in_reg = same & (mod >= REG_OPEN) & (mod < end)
    k = (mod - REG_OPEN) // 5
    intra = np.zeros((b.D, B.NB, b.N), np.int16)
    np.add.at(intra, (di[in_reg], k[in_reg], j[in_reg]), 1)
    nxt = np.where(same & (mod >= end), di + 1, di)
    pre = ~in_reg & (nxt < b.D)
    over = np.zeros((b.D, b.N), np.int16)
    np.add.at(over, (nxt[pre], j[pre]), 1)
    return intra, over


def earnings_minute(b: B.Bars) -> np.ndarray:
    """(D, N) minute of day after which session d's earnings release is known: -1 for
    releases known at the open (pre-open, the previous evening, or unknown time), the
    release minute for in-session ones, 9999 when there is none (``known_best`` = d)."""
    lo, hi = b.dates[0].astype(object), b.dates[-1].astype(object)
    e = (
        pl.scan_parquet(EARNINGS)
        .filter(pl.col("security_id").is_in(b.ids) & pl.col("known_best").is_between(lo, hi))
        .select("security_id", "known_best", "date", "time", "time_known")
        .collect()
    )
    out = np.full((b.D, b.N), 9999, np.int32)
    if e.height == 0:
        return out
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in e["security_id"].to_list()], dtype=np.int64)
    di = np.searchsorted(b.dates, e["known_best"].to_numpy().astype("datetime64[D]"))
    t = e["time"]
    mod = (t.dt.hour().cast(pl.Int32) * 60 + t.dt.minute().cast(pl.Int32)).fill_null(0)
    mod = mod.to_numpy()
    same_day = (e["date"] == e["known_best"]).to_numpy()
    tk = e["time_known"].fill_null(False).to_numpy()
    m = np.where(same_day & tk & (mod >= REG_OPEN), mod, -1)
    ok = di < b.D
    np.minimum.at(out, (di[ok], j[ok]), m[ok])
    return out


# --------------------------------------------------------------------------- helpers


def _logc(b: B.Bars) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.log(np.asarray(b.close, dtype=np.float64))


def _rw(c: np.ndarray, w: int) -> np.ndarray:
    r = np.full(c.shape, np.nan)
    r[:, w:] = c[:, w:] - c[:, :-w]
    return r


def _prof(x: np.ndarray, b: B.Bars, prev: B.Bars, px: np.ndarray, how="rms", window=60):
    return F.slot_profile(x, b, how, window, prev, px)


def _etf_prof(cur: np.ndarray, prv: np.ndarray, window: int = 60) -> np.ndarray:
    """(D, 78, E) time-of-day RMS of ETF series (columns aligned by ticker)."""
    full = np.concatenate([prv[-window:], cur])
    m = F._past_mean(full * full, window, window // 2)[window:]
    return np.sqrt(m)


def sector_fit(prev: B.Bars) -> dict[str, tuple[str, float, float]]:
    """id -> (sector ETF, beta to it, R²) from the previous year's non-overlapping 15-minute
    returns: the SPDR with the highest R² (``SPY`` with beta 1 if none is found)."""
    c = _logc(prev)
    r = c[:, 3::3] - c[:, 0:-3:3]  # (D, 25, N)
    r = r.reshape(-1, r.shape[2])
    cols = [prev.etf[t] for t in SECTORS if t in prev.etf]
    tick = [t for t in SECTORS if t in prev.etf]
    best_r2 = np.full(prev.N, -1.0)
    best_t = np.full(prev.N, "SPY", dtype=object)
    best_b = np.ones(prev.N)
    for t, h in zip(tick, cols, strict=True):
        x = r[:, h]
        ok = np.isfinite(r) & np.isfinite(x)[:, None]
        n = ok.sum(0)
        xs = np.where(ok, x[:, None], 0.0)
        ys = np.where(ok, r, 0.0)
        with np.errstate(invalid="ignore", divide="ignore"):
            mx, my = xs.sum(0) / n, ys.sum(0) / n
            sxx = (xs * xs).sum(0) / n - mx * mx
            syy = (ys * ys).sum(0) / n - my * my
            sxy = (xs * ys).sum(0) / n - mx * my
            r2 = sxy * sxy / (sxx * syy)
            beta = sxy / sxx
        better = np.isfinite(r2) & (n >= 500) & (r2 > best_r2)
        best_r2 = np.where(better, r2, best_r2)
        best_t = np.where(better, t, best_t)
        best_b = np.where(better, beta, best_b)
    return {
        s: (str(best_t[i]), float(best_b[i]), float(best_r2[i]))
        for i, s in enumerate(prev.ids)
        if prev.col[i] >= 0
    }


def _sector_cols(b: B.Bars, fit: dict) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    spy = b.etf["SPY"]
    h = np.full(b.N, spy)
    beta = np.ones(b.N)
    tick = np.full(b.N, "SPY", dtype=object)
    for i, s in enumerate(b.ids):
        if b.col[i] < 0 or s not in fit:
            continue
        t, bt, _ = fit[s]
        if t in b.etf and np.isfinite(bt):
            h[i], beta[i], tick[i] = b.etf[t], float(np.clip(bt, 0.0, 3.0)), t
    return h, beta, tick


def _sector_resid(c: np.ndarray, b: B.Bars, fit: dict, w: int = 3) -> np.ndarray:
    h, beta, _ = _sector_cols(b, fit)
    r = _rw(c, w)
    return r - beta[None, None, :] * r[:, :, h]


def _daily_trades(b: B.Bars) -> dict[str, np.ndarray]:
    """(D, N) tick-trade features: the previous session's (known on d) and the first 30
    minutes of d (usable after 10:00)."""
    from veyra.intraday import trades as TR

    lo, hi = b.dates[0].astype(object), b.dates[-1].astype(object)
    tr = (
        TR.scan([lo.year - 1, lo.year])
        .filter(pl.col("security_id").is_in(b.ids))
        .filter(pl.col("session_date").is_between(lo - timedelta(days=10), hi))
        .select(
            "security_id",
            "session_date",
            "known",
            "retail_oib",
            "ofi_tick",
            "ofi_tick_first30",
            "retail_volume_share",
            "close_auction_share",
        )  # fmt: skip
        .collect()
    )
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in tr["security_id"].to_list()], dtype=np.int64)
    out = {}

    def place(dates, ok_cols):
        di = np.searchsorted(b.dates, dates.to_numpy().astype("datetime64[D]"))
        dc = np.minimum(di, b.D - 1)
        okd = (di < b.D) & (b.dates[dc] == dates.to_numpy().astype("datetime64[D]"))
        for name, v in ok_cols.items():
            a = np.full((b.D, b.N), np.nan)
            a[di[okd], j[okd]] = v[okd]
            out[name] = a

    with np.errstate(invalid="ignore", divide="ignore"):
        place(tr["known"], {
            "prev_retail_oib": tr["retail_oib"].cast(pl.Float64).to_numpy(),
            "prev_ofi": tr["ofi_tick"].cast(pl.Float64).to_numpy(),
            "prev_retail_share": tr["retail_volume_share"].cast(pl.Float64).to_numpy(),
        })  # fmt: skip
        place(
            tr["session_date"], {"ofi_first30": tr["ofi_tick_first30"].cast(pl.Float64).to_numpy()}
        )
    return out


def _pre_volume(b: B.Bars) -> np.ndarray:
    """(D, N) pre-market volume of d (04:00-09:30, known at the open) over its mean of the
    previous 20 sessions. Rows dated off the session calendar (a few Saturdays in 2011-2013)
    are dropped: they used to land on the next session's cell, next to its own row. A
    duplicated (security, session) keeps its last row."""
    lo, hi = b.dates[0].astype(object), b.dates[-1].astype(object)
    from veyra.intraday import minute as M

    cal = [d for d in M.trading_sessions() if lo - timedelta(days=45) <= d <= hi]
    f = (
        pl.scan_parquet(DAILY_FEATURES)
        .filter(pl.col("security_id").is_in(b.ids))
        .filter(pl.col("session_date").is_between(lo - timedelta(days=45), hi))
        .filter(pl.col("session_date").is_in(cal))
        .select("security_id", "session_date", "pre_volume")
        .unique(["security_id", "session_date"], keep="last", maintain_order=True)
        .sort("security_id", "session_date")
        .with_columns(
            pl.col("pre_volume")
            .shift(1)
            .rolling_mean(20, min_samples=10)
            .over("security_id")
            .alias("pm")
        )  # fmt: skip
        .filter(pl.col("session_date") >= lo)
        .collect()
    )
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in f["security_id"].to_list()], dtype=np.int64)
    di = np.searchsorted(b.dates, f["session_date"].to_numpy().astype("datetime64[D]"))
    out = np.full((b.D, b.N), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        v = (f["pre_volume"] / f["pm"]).to_numpy()
    ok = di < b.D
    out[di[ok], j[ok]] = v[ok]
    return out


def _vix(b: B.Bars) -> np.ndarray:
    from veyra.macro import asof

    try:
        v = asof.asof("VIXCLS", [d.astype(object) for d in b.dates])
    except FileNotFoundError:
        log.warning("VIX unavailable")
        return np.full(b.D, np.nan)
    return v["value"].to_numpy().astype(np.float64)


def _liq_rank(p: P.Panel, adv: np.ndarray) -> np.ndarray:
    """(T, N_panel) rank of ADV (through d-1) among the members of d, 0 = most liquid."""
    x = np.where(p.member & np.isfinite(adv), adv, -np.inf)
    order = np.argsort(-x, axis=1, kind="stable")
    rk = np.empty_like(order)
    rk[np.arange(x.shape[0])[:, None], order] = np.arange(x.shape[1])[None, :]
    return np.where(p.member, rk, -1)


# --------------------------------------------------------------------------- paths


def _paths(b: B.Bars, d, ke, j, px_e) -> tuple[np.ndarray, np.ndarray]:
    """(n, 78) close and VWAP (close where no trade) of buckets ke, ke+1, ... over the entry
    price, minus 1; NaN past the session's end."""
    n = d.size
    pc = np.full((n, B.NB), np.nan, np.float32)
    pv = np.full((n, B.NB), np.nan, np.float32)
    cl = b.close
    vw = b.vwap
    for h in range(B.NB):
        kk = ke + h
        ok = kk < np.where(b.early[d], B.NB_EARLY, B.NB)
        if not ok.any():
            break
        idx = np.flatnonzero(ok)
        c = np.asarray(cl[d[idx], kk[idx], j[idx]], dtype=np.float64)
        v = np.asarray(vw[d[idx], kk[idx], j[idx]], dtype=np.float64)
        v = np.where(np.isfinite(v), v, c)
        pc[idx, h] = c / px_e[idx] - 1
        pv[idx, h] = v / px_e[idx] - 1
    return pc, pv


def etf_arrays(b: B.Bars) -> dict[str, np.ndarray]:
    """The ETFs' close and VWAP (close where no trade), (D, 78, E), tickers in ``SECTORS``
    plus SPY, for hedging paths after the fact."""
    tick = ["SPY", *[t for t in SECTORS if t in b.etf]]
    h = [b.etf[t] for t in tick]
    c = np.asarray(b.close[:, :, h], dtype=np.float64)
    v = np.asarray(b.vwap[:, :, h], dtype=np.float64)
    v = np.where(np.isfinite(v), v, c)
    return {"tickers": np.array(tick), "close": c, "vwap": v, "dates": b.dates}


# --------------------------------------------------------------------------- simulation


def _simulate_all(b, p, keys: pl.DataFrame, d, k, j, side, exits, prev, risk) -> pl.DataFrame:
    """Join the ``events.simulate`` outcome of each exit onto ``keys`` (session, bucket,
    security_id). Costs use the bar-estimate half-spread (``hs``), as the tables were built in
    round 1; quote-calibrated costs come from re-running a candidate through ``events.run``."""
    sig = np.zeros((b.D, B.NB, b.N), np.int8)
    sig[d, k, j] = side
    hs = C.half_spread(b, prev)
    cm = C.CostModel(spread_model="bar")  # the spread table above is the bar estimate
    d0, d1 = np.datetime64(b.dates[0], "D"), np.datetime64(b.dates[-1], "D")
    out = keys
    for i, ex in enumerate(exits):
        spec = E.Spec(exit=ex, hedge="SPY", cost=cm)
        df, _ = E.simulate(b, p, sig, spec, hs, risk, d0, d1)
        t = exit_tag(ex)
        cols = [pl.col("gross").alias(f"g_{t}"), pl.col("cost").alias(f"c_{t}")]
        if i == 0:  # cost split and capacity flag depend on the entry only
            cols += [pl.col("cost_spread").alias("c_spread_entry_exit"),
                     pl.col("cost_impact").alias("c_impact"), "capped"]  # fmt: skip
        df = df.select("session", "bucket", "security_id", *cols)
        out = out.join(df, on=["session", "bucket", "security_id"], how="left")
    return out


# --------------------------------------------------------------------------- events


def move_events(b: B.Bars, prev: B.Bars, p: P.Panel, risk) -> tuple[pl.DataFrame, dict]:
    """Event table and paths of one year's move events (see the module docstring)."""
    rows = b.rows_in(p)
    spy = b.etf["SPY"]
    member = CAL._members(b, p)
    c, cp = _logc(b), _logc(prev)
    # --- abnormal returns vs SPY over 1, 3, 6 buckets, time-of-day z-scores
    z = {}
    for w in (1, 3, 6):
        r, rp = _rw(c, w), _rw(cp, w)
        ab, abp = r - r[:, :, [spy]], rp - rp[:, :, [prev.etf["SPY"]]]
        prof = _prof(ab, b, prev, abp)
        z[w] = (F.ztod(ab, prof), ab)
        del r, rp, abp, prof
    z3, ab3 = z[3]
    # --- sector residual
    fit = sector_fit(prev)
    sec_h, sec_beta, sec_tick = _sector_cols(b, fit)
    abs_, absp = _sector_resid(c, b, fit), _sector_resid(cp, prev, fit)
    zsec = F.ztod(abs_, _prof(abs_, b, prev, absp))
    del absp
    # --- events: records of |z3|
    az = np.nan_to_num(np.abs(z3), nan=0.0)
    az[:, :K_FIRST] = 0.0
    az[:, K_LAST + 1 :] = 0.0
    prior = np.zeros_like(az)
    prior[:, 1:] = np.maximum.accumulate(az, axis=1)[:, :-1]
    ok_day = member & ~b.early[:, None]
    rec = (az >= ZMIN) & (az > prior) & ok_day[:, None, :]
    # calibration events (first 15-minute move beyond 3 daily sigmas, buckets 3..66)
    sig_d, adv_d = risk
    sd = b.daily(p, sig_d)
    abc = CAL._abnormal(b, 3)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        big = np.abs(abc) > 3 * (sd * np.sqrt(15 / 390))[:, None, :]
    big[:, :3] = False
    big[:, B.bucket_of("15:00") + 1 :] = False
    hit = big.any(axis=1) & ok_day
    kc = big.argmax(axis=1)
    cal = np.zeros_like(rec)
    dd, jj = np.nonzero(hit)
    cal[dd, kc[dd, jj], jj] = True
    sel = rec | cal
    sel[:, :, b.col < 0] = False
    d, k, j = np.nonzero(sel)
    n = d.size
    log.info("liq %d: %d move events (%d records, %d calibration)", b.year, n, rec.sum(), cal.sum())
    side = -np.sign(ab3[d, k, j])
    side = np.where(cal[d, k, j] & ~rec[d, k, j], -np.sign(abc[d, k, j]), side)
    side = np.nan_to_num(side).astype(np.int8)
    keep = side != 0
    d, k, j, side = d[keep], k[keep], j[keep], side[keep]
    prow, pc = rows[d], b.col[j]

    # --- volume and trade size
    vol = np.asarray(b.volume, dtype=np.float64)
    ntr = np.asarray(b.trades, dtype=np.float64)
    vprof = _prof(vol, b, prev, np.asarray(prev.volume, dtype=np.float64), "mean", 20)
    tprof = _prof(ntr, b, prev, np.asarray(prev.trades, dtype=np.float64), "mean", 20)

    def wsum(x, w):
        cs = np.nancumsum(x, axis=1)
        out = cs.copy()
        out[:, w:] = cs[:, w:] - cs[:, :-w]
        return out

    v3, vp3, t3, tp3 = wsum(vol, 3), wsum(vprof, 3), wsum(ntr, 3), wsum(tprof, 3)
    vcum, vpcum = np.nancumsum(vol, axis=1), np.nancumsum(vprof, axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        vs3 = v3[d, k, j] / vp3[d, k, j]
        vs1 = vol[d, k, j] / vprof[d, k, j]
        ts3 = (v3[d, k, j] / t3[d, k, j]) / (vp3[d, k, j] / tp3[d, k, j])
        kb = np.maximum(k - 3, 0)
        vs_pre = vcum[d, kb, j] / vpcum[d, kb, j]
    del v3, vp3, t3, tp3, vcum, vpcum, tprof
    del vol, ntr, vprof

    # --- market state: SPY time-of-day z and realised vol, breadth
    etf_t = ["SPY", *[t for t in SECTORS if t in b.etf and t in prev.etf]]
    ec = np.stack([c[:, :, b.etf[t]] for t in etf_t], axis=2)
    ecp = np.stack([cp[:, :, prev.etf[t]] for t in etf_t], axis=2)
    er1, erp1 = _rw(ec, 1), _rw(ecp, 1)
    ez1 = er1 / _etf_prof(er1, erp1)
    er3, erp3 = _rw(ec, 3), _rw(ecp, 3)
    ez3 = er3 / _etf_prof(er3, erp3)
    sq = np.nan_to_num(ez1[:, :, 0] ** 2)
    cnt = np.isfinite(ez1[:, :, 0]).astype(float)
    cs_sq, cs_n = np.cumsum(sq, axis=1), np.cumsum(cnt, axis=1)
    w12_sq, w12_n = cs_sq.copy(), cs_n.copy()
    w12_sq[:, 12:] -= cs_sq[:, :-12]
    w12_n[:, 12:] -= cs_n[:, :-12]
    with np.errstate(invalid="ignore", divide="ignore"):
        spy_rv12 = np.sqrt(w12_sq / w12_n)
        spy_rvday = np.sqrt(cs_sq / cs_n)
    eidx = {t: i for i, t in enumerate(etf_t)}
    sec_e = np.array([eidx.get(t, 0) for t in sec_tick])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        bigm = (np.abs(z3) >= 3) & member[:, None, :]
        breadth = bigm.sum(axis=2) / np.maximum(member.sum(axis=1), 1)[:, None]
        same_dir = np.where(ab3 > 0, 1, -1) * bigm
        breadth_signed = same_dir.sum(axis=2) / np.maximum(member.sum(axis=1), 1)[:, None]
    del bigm, same_dir

    # --- daily-panel features (through d-1, plus the open of d)
    adv = adv_d[prow, pc]
    rk = _liq_rank(p, adv_d)[prow, pc]
    sd_on = ops.delay(ops.ts_std(p.r_on, 63, 20), 1)
    prevrow = np.maximum(prow - 1, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        o = np.log(b.daily(p, p.open))
        pre_ab = (c[d, np.maximum(k - 3, 0), j] - o[d, j]) - (
            c[d, np.maximum(k - 3, 0), spy] - np.log(b.open[d, 0, spy])
        )
    ret5d = ops.ts_sum(p.ret, 5)
    nnews_any = news_grid(b, None)
    nnews2 = news_grid(b, 2)
    feats = {}
    for tag, (intra, over) in (("any", nnews_any), ("2", nnews2)):
        cum = np.cumsum(intra, axis=1, dtype=np.int32)
        before = over[d, j] + np.where(k >= 1, cum[d, np.maximum(k - 1, 0), j], 0)
        total = over[d, j] + cum[d, -1, j]
        feats[f"news_before_{tag}"] = before
        feats[f"news_later_{tag}"] = total - before
        feats[f"news_over_{tag}"] = over[d, j]
        daytot = over.astype(np.int32) + cum[:, -1, :]
        prev3 = np.zeros_like(daytot)
        for lag in (1, 2, 3):
            prev3[lag:] += daytot[:-lag]
        feats[f"news_prev3_{tag}"] = prev3[d, j]
        del cum
    del nnews_any, nnews2
    em = earnings_minute(b)
    dec_min = REG_OPEN + 5 * (k + 1)
    earn_now = em[d, j] < dec_min - 5
    earn_prev = np.zeros((b.D, b.N), bool)
    earn_prev[1:] = em[:-1] < 9999
    tr = _daily_trades(b)
    vix = _vix(b)
    prevol = _pre_volume(b)

    sector_ab = ab3[d, k, j] - abs_[d, k, j]  # the part of the abnormal move due to the sector
    ent = np.minimum(k + 1, B.NB - 1)
    px_e = np.asarray(b.vwap[d, ent, j], dtype=np.float64)
    path_c, path_v = _paths(b, d, k + 1, j, px_e)
    ev = pl.DataFrame({
        "session": b.dates[d], "bucket": k.astype(np.int16), "security_id": np.asarray(b.ids)[j],
        "side": side, "rec": rec[d, k, j], "cal": cal[d, k, j],
        "z3": z3[d, k, j], "ab3": ab3[d, k, j], "prior_max": prior[d, k, j],
        "z1": z[1][0][d, k, j], "z6": z[6][0][d, k, j], "zsec": zsec[d, k, j],
        "sector": sec_tick[j].astype(str), "sec_beta": sec_beta[j], "sector_ab": sector_ab,
        "sec_z3": ez3[d, k, sec_e[j]], "spy_z3": ez3[d, k, 0], "spy_z1": ez1[d, k, 0],
        "spy_rv12": spy_rv12[d, k], "spy_rvday": spy_rvday[d, k], "vix": vix[d],
        "breadth": breadth[d, k], "breadth_signed": breadth_signed[d, k],
        "vs1": vs1, "vs3": vs3, "vs_pre": vs_pre, "ts3": ts3,
        "sd_d": sd[d, j], "adv": adv, "liq_rank": rk,
        "price": p.close[prevrow, pc].astype(np.float64),
        "gap_z": p.r_on[prow, pc] / sd_on[prow, pc], "ret1_z": p.ret[prevrow, pc] / sd[d, j],
        "ret5_z": ret5d[prevrow, pc] / (sd[d, j] * np.sqrt(5)),
        "pre_z": pre_ab / sd[d, j], "pre_vol": prevol[d, j],
        **feats, "earn_now": earn_now, "earn_prev": earn_prev[d, j],
        "prev_retail_oib": tr["prev_retail_oib"][d, j], "prev_ofi": tr["prev_ofi"][d, j],
        "prev_retail_share": tr["prev_retail_share"][d, j],
        "ofi_first30": np.where(k >= 5, tr["ofi_first30"][d, j], np.nan),
        "px_entry": px_e,
    })  # fmt: skip
    keys = ev.select("session", "bucket", "security_id")
    out = _simulate_all(b, p, keys, d, k, j, side, EXITS, prev, risk)
    ev = ev.with_columns(out.drop("session", "bucket", "security_id"))
    return ev, {"path_c": path_c, "path_v": path_v}


def gap_events(b: B.Bars, prev: B.Bars, p: P.Panel, risk) -> tuple[pl.DataFrame, dict]:
    """Opening-gap fades decided at the end of bucket 0 or 1 (see the module docstring)."""
    rows = b.rows_in(p)
    spy = b.etf["SPY"]
    member = CAL._members(b, p) & ~b.early[:, None]
    member[:, b.col < 0] = False
    sig_d, adv_d = risk
    sd = b.daily(p, sig_d)
    sd_on = b.daily(p, ops.delay(ops.ts_std(p.r_on, 63, 20), 1))
    ron = b.daily(p, p.r_on)
    spy_on = np.full(b.D, np.nan)
    c = _logc(b)
    lastc = np.where(b.early, c[:, B.NB_EARLY - 1, spy], c[:, -1, spy])
    spy_on[1:] = np.log(b.open[1:, 0, spy]) - lastc[:-1]
    spy_on[0] = np.log(b.open[0, 0, spy]) - (
        np.log(prev.close[-1, (B.NB_EARLY if prev.early[-1] else B.NB) - 1, prev.etf["SPY"]])
    )
    with np.errstate(invalid="ignore", divide="ignore"):
        gz = ron / sd_on
        gz_ab = (np.log1p(ron) - spy_on[:, None]) / sd_on
    cand = (np.abs(gz) >= GAP_ZMIN) & member & np.isfinite(gz)
    d0, j0 = np.nonzero(cand)
    d = np.concatenate([d0, d0])
    j = np.concatenate([j0, j0])
    k = np.concatenate([np.zeros_like(d0), np.ones_like(d0)])
    side = (-np.sign(ron[d, j])).astype(np.int8)
    prow, pc = rows[d], b.col[j]
    intra, over = news_grid(b, None)
    intra2, over2 = news_grid(b, 2)
    cum = np.cumsum(intra, axis=1, dtype=np.int32)
    em = earnings_minute(b)
    tr = _daily_trades(b)
    prevol = _pre_volume(b)
    vix = _vix(b)
    o = np.log(b.daily(p, p.open))
    with np.errstate(invalid="ignore", divide="ignore"):
        first5 = (c[d, 0, j] - o[d, j]) / sd[d, j]
        firstk = (c[d, k, j] - o[d, j]) / sd[d, j]
    vol = np.asarray(b.volume, dtype=np.float64)
    vprof = _prof(vol, b, prev, np.asarray(prev.volume, dtype=np.float64), "mean", 20)
    with np.errstate(invalid="ignore", divide="ignore"):
        vs0 = vol[d, 0, j] / vprof[d, 0, j]
    del vol, vprof
    ent = k + 1
    px_e = np.asarray(b.vwap[d, ent, j], dtype=np.float64)
    path_c, path_v = _paths(b, d, ent, j, px_e)
    ev = pl.DataFrame({
        "session": b.dates[d], "bucket": k.astype(np.int16), "security_id": np.asarray(b.ids)[j],
        "side": side, "gap": ron[d, j], "gap_z": gz[d, j], "gap_ab_z": gz_ab[d, j],
        "spy_gap": spy_on[d], "first5_z": first5, "firstk_z": firstk, "vs0": vs0,
        "news_over_any": over[d, j], "news_over_2": over2[d, j],
        "news_open_any": np.where(k >= 1, cum[d, 0, j], 0) + 0,
        "news_later_any": cum[d, -1, j] - np.where(k >= 1, cum[d, 0, j], 0),
        "earn_now": em[d, j] < REG_OPEN, "sd_d": sd[d, j], "adv": adv_d[prow, pc],
        "liq_rank": _liq_rank(p, adv_d)[prow, pc],
        "price": p.close[np.maximum(prow - 1, 0), pc].astype(np.float64), "vix": vix[d],
        "pre_vol": prevol[d, j], "prev_retail_oib": tr["prev_retail_oib"][d, j],
        "prev_ofi": tr["prev_ofi"][d, j], "px_entry": px_e,
    })  # fmt: skip
    del intra2, cum
    keys = ev.select("session", "bucket", "security_id")
    out = _simulate_all(b, p, keys, d, k, j, side, GAP_EXITS, prev, risk)
    ev = ev.with_columns(out.drop("session", "bucket", "security_id"))
    return ev, {"path_c": path_c, "path_v": path_v}


def build_year(year: int, out_dir: Path, p: P.Panel | None = None, risk=None) -> None:
    """Write ``moves_<year>.parquet`` / ``.npz``, ``gaps_<year>.*`` and ``etf_<year>.npz``."""
    if year > ph.IS_END.year:
        raise PermissionError("liq research builds in-sample years only")
    p = p or P.cached()
    risk = risk or C.daily_risk(p)
    b, prev = B.load_year(year), B.load_year(year - 1)
    out_dir.mkdir(parents=True, exist_ok=True)
    ev, paths = move_events(b, prev, p, risk)
    ev.write_parquet(out_dir / f"moves_{year}.parquet")
    np.savez(out_dir / f"moves_{year}.npz", **paths)
    del ev, paths
    ev, paths = gap_events(b, prev, p, risk)
    ev.write_parquet(out_dir / f"gaps_{year}.parquet")
    np.savez(out_dir / f"gaps_{year}.npz", **paths)
    np.savez(out_dir / f"etf_{year}.npz", **etf_arrays(b))


# --------------------------------------------------------------------------- after the fact


def path_exit(path_c: np.ndarray, path_v: np.ndarray, side: np.ndarray, hedge_c: np.ndarray,
              hedge_v: np.ndarray, horizon: int, stop: float | None = None,
              target: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Exit rule on stored paths. Marks at each bucket's close (``path_c - hedge_c``, signed);
    when the mark falls to ``-stop`` or rises to ``target`` (per trade, return units) at the
    end of bucket h, the trade exits at the VWAP of bucket h+1; otherwise at the VWAP of
    bucket ``horizon`` (the same convention as ``events.simulate``'s int exits). Returns
    (gross return, holding buckets); NaN where the exit bucket is past the session's end."""
    s = side.astype(np.float64)[:, None]
    mark = s * (path_c.astype(np.float64) - hedge_c)
    fill = s * (path_v.astype(np.float64) - hedge_v)
    n, nb = mark.shape
    hz = np.full(n, horizon)
    trig = np.zeros((n, nb), bool)
    if stop is not None:
        trig |= mark <= -stop
    if target is not None:
        trig |= mark >= target[:, None]
    trig[:, horizon:] = False
    first = np.where(trig.any(axis=1), trig.argmax(axis=1) + 1, horizon)
    hz = np.minimum(first, hz)
    g = fill[np.arange(n), np.minimum(hz, nb - 1)]
    return g, hz


def hedge_paths(ev: pl.DataFrame, etf: dict, ticker_col: str | None = None,
                beta: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """(n, 78) hedge close / VWAP paths from each event's entry bucket (SPY, or the ETF named
    in ``ticker_col``) relative to the ETF's entry VWAP, times ``beta``."""
    tick = list(etf["tickers"])
    di = np.searchsorted(etf["dates"], ev["session"].to_numpy().astype("datetime64[D]"))
    ke = ev["bucket"].to_numpy().astype(np.int64) + 1
    e = (np.zeros(ev.height, np.int64) if ticker_col is None
         else np.array([tick.index(t) for t in ev[ticker_col].to_list()]))  # fmt: skip
    hc = np.full((ev.height, B.NB), np.nan)
    hv = np.full((ev.height, B.NB), np.nan)
    px = etf["vwap"][di, np.minimum(ke, B.NB - 1), e]
    for h in range(B.NB):
        kk = ke + h
        ok = kk < B.NB
        if not ok.any():
            break
        idx = np.flatnonzero(ok)
        hc[idx, h] = etf["close"][di[idx], kk[idx], e[idx]] / px[idx] - 1
        hv[idx, h] = etf["vwap"][di[idx], kk[idx], e[idx]] / px[idx] - 1
    if beta is not None:
        hc, hv = hc * beta[:, None], hv * beta[:, None]
    return hc, hv


# --------------------------------------------------------------------------- evaluation

LIQ_GROUPS = ((0, 100, "top100"), (100, 300, "100-300"), (300, 600, "300-600"),
              (600, 1000, "600-1000"), (1000, 10**6, "1000+"))  # fmt: skip


def load(kind: str, cache: Path, years=None, paths: bool = False):
    """Concatenated event tables (and paths) of the in-sample years (default: all of them)."""
    evs, pc, pv = [], [], []
    for y in ph.years("is") if years is None else years:
        if y > ph.IS_END.year:
            raise PermissionError("in-sample only")
        evs.append(pl.read_parquet(cache / f"{kind}_{y}.parquet"))
        if paths:
            z = np.load(cache / f"{kind}_{y}.npz")
            pc.append(z["path_c"])
            pv.append(z["path_v"])
    ev = pl.concat(evs, how="vertical_relaxed").with_row_index("row")
    if paths:
        return ev, np.concatenate(pc), np.concatenate(pv)
    return ev


def sessions(cache: Path, years=None) -> np.ndarray:
    """All in-sample sessions (the denominator of trades per day and the daily P&L)."""
    years = ph.years("is") if years is None else years
    return np.concatenate([np.load(cache / f"etf_{y}.npz")["dates"] for y in years])


def first_per_session(ev: pl.DataFrame) -> pl.DataFrame:
    """The first event of each security and session (by bucket)."""
    return ev.sort("session", "security_id", "bucket").unique(
        ["session", "security_id"], keep="first", maintain_order=True
    )


def evaluate(ev: pl.DataFrame, sess: np.ndarray, name: str, gross: str = "g_h6",
             cost: str = "c_h6", sign: int = 1, idea: str = "", params: dict | None = None,
             log_it: bool = True, spec: E.Spec | None = None) -> E.Result:  # fmt: skip
    """``events.summarise`` of a slice of the event table (one trade per row), logged with
    ``events.log_run`` (family "liq"). ``sign=-1`` reverses the trades (momentum)."""
    t = ev.filter(pl.col(gross).is_not_null() & pl.col(gross).is_finite()).select(
        "session", "bucket", "security_id", "liq_rank",
        (pl.col(gross) * sign).alias("gross"), pl.col(cost).alias("cost"),
        pl.col("capped").fill_null(False),
    ).with_columns((pl.col("gross") - pl.col("cost")).alias("net"))  # fmt: skip
    spec = spec or E.Spec(exit=gross.removeprefix("g_"), hedge="SPY")
    r = E.summarise(name, spec, t, sess, 0)
    if log_it:
        E.log_run(r, "liq", idea or name, {"gross": gross, "sign": sign, **(params or {})})
    return r


def group_table(r: E.Result, by: pl.Expr, label: str) -> pl.DataFrame:
    """Per-group trades, gross / net bp and a day-clustered t of a result's trades."""
    t = r.trades.with_columns(by.alias(label))
    daily = t.group_by(label, "session").agg(pl.col("gross").mean().alias("gm"))
    tt = daily.group_by(label).agg(
        (pl.col("gm").mean() / pl.col("gm").std() * pl.col("gm").count().sqrt()).alias("t")
    )
    return (
        t.group_by(label)
        .agg(
            pl.len().alias("n"),
            (pl.col("gross").mean() * 1e4).alias("gross_bp"),
            (pl.col("net").mean() * 1e4).alias("net_bp"),
            (pl.col("cost").mean() * 1e4).alias("cost_bp"),
        )  # fmt: skip
        .join(tt, on=label)
        .sort(label)
    )


def liq_group() -> pl.Expr:
    e = pl.lit("?")
    for lo, hi, lab in reversed(LIQ_GROUPS):
        e = pl.when(pl.col("liq_rank").is_between(lo, hi - 1)).then(pl.lit(lab)).otherwise(e)
    return e


# --------------------------------------------------------------------------- candidate signals


_RISK: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}


def _risk(p: P.Panel) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Daily sigma, ADV (``costs.daily_risk``) and overnight sigma, through d-1 (cached)."""
    key = id(p)
    if key not in _RISK:
        sig, adv = C.daily_risk(p)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            sd_on = ops.delay(ops.ts_std(p.r_on, 63, 20), 1)
        _RISK.clear()
        _RISK[key] = (sig, adv, sd_on)
    return _RISK[key]


def overextension(tot: float = 2.0, ret1: float = 0.0, ret5: float = 0.0,
                  min_sd: float | None = None, cap: int | None = None):  # fmt: skip
    """Candidate signal: fade a no-news abnormal 15-minute move that extends the stock's move
    since the previous close and over the previous day and week.

    At the end of bucket k (09:50-15:45) on full sessions, a move event is a new session
    record of ``|z3| >= ZMIN`` (15-minute return minus SPY's over its time-of-day RMS) or the
    calibration's first move beyond 3 daily sigmas. It trades when, with s the move's sign
    and sigma the 63-day daily volatility (through d-1):

    - no Benzinga article since the previous close up to the end of bucket k-1, and no
      earnings release known by then;
    - ``tot_s = s * (r_on + open-to-(k-3) abnormal return + |ab3|) / sigma >= tot``;
    - ``s * ret[d-1] / sigma > ret1`` and ``s * sum(ret[d-5..d-1]) / (sigma sqrt 5) > ret5``;
    - optionally ``sigma >= min_sd``.

    Only the session's first qualifying event per name is traded (side ``-s``); ``cap``
    keeps at most that many trades per session (the earliest)."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        prev = B.load_year(b.year - 1)
        sig_d, _, _ = _risk(p)
        spy = b.etf["SPY"]
        member = CAL._members(b, p) & ~b.early[:, None]
        member[:, b.col < 0] = False
        c, cp = _logc(b), _logc(prev)
        r, rp = _rw(c, 3), _rw(cp, 3)
        ab3 = r - r[:, :, [spy]]
        abp = rp - rp[:, :, [prev.etf["SPY"]]]
        z3 = F.ztod(ab3, _prof(ab3, b, prev, abp))
        del r, rp, abp
        az = np.nan_to_num(np.abs(z3), nan=0.0)
        az[:, :K_FIRST] = 0.0
        az[:, K_LAST + 1 :] = 0.0
        prior = np.zeros_like(az)
        prior[:, 1:] = np.maximum.accumulate(az, axis=1)[:, :-1]
        cand = (az >= ZMIN) & (az > prior)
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
        # no news / earnings known before the decision
        intra, over = news_grid(b, None)
        cum = np.cumsum(intra, axis=1, dtype=np.int32)
        before = over[d, j] + np.where(k >= 1, cum[d, np.maximum(k - 1, 0), j], 0)
        em = earnings_minute(b)
        ok = (before == 0) & ~(em[d, j] < REG_OPEN + 5 * (k + 1) - 5)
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
        keep = (s != 0) & (tot_s >= tot) & (r1 > ret1) & (r5 > ret5)
        if min_sd is not None:
            keep &= sdv >= min_sd
        d, k, j, s = d[keep], k[keep], j[keep], s[keep]
        order = np.lexsort((k, j, d))
        d, k, j, s = d[order], k[order], j[order], s[order]
        first = np.ones(d.size, bool)
        first[1:] = (d[1:] != d[:-1]) | (j[1:] != j[:-1])
        d, k, j, s = d[first], k[first], j[first], s[first]
        if cap is not None:
            order = np.lexsort((k, d))
            d, k, j, s = d[order], k[order], j[order], s[order]
            rank = np.arange(d.size) - np.searchsorted(d, d, side="left")
            m = rank < cap
            d, k, j, s = d[m], k[m], j[m], s[m]
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        out[d, k, j] = (-s).astype(np.int8)
        return out

    return fn


def gap_fade(z: float = 3.0, k: int = 0):
    """Candidate signal: fade an overnight gap beyond ``z`` overnight sigmas (63-day sigma of
    ``r_on`` through d-1) on a name with no Benzinga article from the previous close to the
    open and no earnings release known at the open. Decided at the end of bucket ``k``
    (0: 09:35), entered at the next bucket's VWAP."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        _, _, sd_on = _risk(p)
        member = CAL._members(b, p) & ~b.early[:, None]
        member[:, b.col < 0] = False
        ron = b.daily(p, p.r_on)
        with np.errstate(invalid="ignore", divide="ignore"):
            gz = ron / b.daily(p, sd_on)
        _, over = news_grid(b, None)
        em = earnings_minute(b)
        hit = member & np.isfinite(gz) & (np.abs(gz) >= z) & (over == 0) & (em >= REG_OPEN)
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        d, j = np.nonzero(hit)
        out[d, k, j] = (-np.sign(ron[d, j])).astype(np.int8)
        return out

    return fn
