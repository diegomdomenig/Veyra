"""Daily-idea alphas from short-sale flow (docs/daily_ideas/market_relations.md, theme S).

Data: FINRA's daily off-exchange short-sale volume (``_fl_data.finra``; day d is known the
session after, so every signal here is delayed one row), the tick-trade summary (retail
buy/sell volume from sub-penny TRF prints, TRF share, the 15:30 low), Benzinga news counts.

Robustness grids are fixed here before any evaluation (``GRIDS``): one main parameter at
short / base / long values x transform {rank, z}. The base cell ``dx_<idea>`` is the base
value with rank.

Pre-registered rule for sparse event signals (S6): when fewer than 1% of names carry a
non-zero score on most days, the evaluator's z transform (winsorised at the 1st/99th
percentiles) clips the events to zero, so the z cells are degenerate by construction; the
verdict then reads the three rank cells and says so.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _fl_data as D

GRIDS: dict[str, dict] = {}


def _z_own(x: np.ndarray, w: int = 63) -> np.ndarray:
    """x against its own mean and deviation over the ``w`` rows before (not including) t."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu = ops.delay(ops.ts_mean(x, w, w // 2), 1)
        sd = ops.delay(ops.ts_std(x, w, w // 2), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(sd > 0, (x - mu) / sd, np.nan)


def svr(p, c) -> np.ndarray:
    return c.get("fl_svr", lambda: D.svr(p))


def svr_z(p, c) -> np.ndarray:
    """Abnormal SVR: z against the stock's own previous 63 sessions (as-of row)."""
    return c.get("fl_svr_z", lambda: _z_own(svr(p, c), 63))


# --------------------------------------------------------------------------- S2


def svr_resid(p, c) -> np.ndarray:
    """S2: per-session cross-sectional residual of SVR on retail buy and sell volume over
    FINRA total volume, the TRF share of volume and log dollar volume (members only). The
    fitted part is market makers shorting to fill retail buys (and its mirror image); the
    residual is directional shorting. As-of row (known one session later)."""

    def f():
        from veyra.research.relations import cs_resid

        y = svr(p, c)
        tv = D.finra(p, "total_volume")
        with np.errstate(invalid="ignore", divide="ignore"):
            rb = np.clip(D.trades(p, "retail_buy_volume") / tv, 0.0, 1.0)
            rs = np.clip(D.trades(p, "retail_sell_volume") / tv, 0.0, 1.0)
            ldv = np.log(np.where(p.dv > 0, p.dv, np.nan))
        trf = D.trades(p, "trf_volume_share")
        return cs_resid(y, [rb, rs, trf, ldv], p.member)

    return c.get("fl_svr_resid", lambda: D.cached(p, f"svr_resid_{price_tag(p)}", f))


def _s2(p, c, w):
    r = svr_resid(p, c)
    return -D.lag_known(ops.ts_mean(r, w, max(1, (2 * w) // 3)))


GRIDS["svr_ex_retail"] = D.grid(
    "svr_ex_retail", "S2",
    lambda w: f"Minus the {w}-session mean of directional short volume: FINRA SVR residual "
    "after retail-buy facilitation (sub-penny retail buy/sell volume), TRF share and size",
    _s2, (5, 10, 21), 10, "w", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- S3


def _s3(p, c, w):
    def f():
        z = svr_z(p, c)
        down = c.rel_lr < 0
        sc = np.where(np.isfinite(c.rel_lr), np.where(down, z, 0.0), np.nan)
        sc = np.where(np.isfinite(z), sc, np.nan)
        return sc

    sc = c.get("fl_s3_score", f)
    return -D.lag_known(ops.ts_sum(sc, w, max(1, w // 2)))


GRIDS["short_into_weakness"] = D.grid(
    "short_into_weakness", "S3",
    lambda w: f"Minus the {w}-session sum of abnormal SVR (z vs own 63 sessions) on days the "
    "stock fell against its SIC2 industry (shorting into weakness)",
    _s3, (5, 10, 21), 10, "w", horizon="1-2w")  # fmt: skip


# --------------------------------------------------------------------------- S4


def _s4(p, c, w):
    def f():
        z = svr_z(p, c)
        n = D.news_count(p, 3)
        sc = np.where(np.isfinite(n), np.where(n >= 1, z, 0.0), np.nan)
        return np.where(np.isfinite(z), sc, np.nan)

    sc = c.get("fl_s4_score", f)
    return -D.lag_known(ops.decay_linear(sc, w))


GRIDS["short_news_day"] = D.grid(
    "short_news_day", "S4",
    lambda w: f"Minus the linearly decayed {w}-session mean of abnormal SVR on days with "
    "firm-specific Benzinga news (<= 3 tickers), 0 on other days",
    _s4, (10, 21, 42), 21, "w", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- S6


def rule201_events(p, c) -> np.ndarray:
    """+1 where the stock traded 10% or more below the previous close before 15:30 (Rule 201
    short-sale restriction triggered, known at close t), -1 for near misses (15:30 low 8-10%
    below), 0 for other names with a 15:30 low, NaN otherwise. Reference close = previous
    session's close adjusted for a split and dividend going ex on t, as the exchanges do."""

    def f():
        low = D.trades(p, "low_1530")
        prev = ops.delay(p.close.astype(np.float64), 1)
        split = np.where(np.isfinite(p.split) & (p.split > 0), p.split, 1.0)
        div = np.where(np.isfinite(p.div), p.div, 0.0)
        ref = prev / split - div
        with np.errstate(invalid="ignore", divide="ignore"):
            drop = np.where((ref > 0) & (low > 0), low / ref - 1.0, np.nan)
        ev = np.where(drop <= -0.10, 1.0, np.where(drop <= -0.08, -1.0, 0.0))
        return np.where(np.isfinite(drop), ev, np.nan)

    return c.get("fl_rule201_ev", f)


def _s6(p, c, h):
    ev = rule201_events(p, c)
    e = np.where(ev != 0, ev, np.nan)
    held = ops.ffill(e, limit=h - 1)
    return np.where(np.isfinite(held), held, 0.0)


GRIDS["rule201_trigger"] = D.grid(
    "rule201_trigger", "S6",
    lambda h: f"Rule 201 trigger: +1 for names whose 15:30 low is >= 10% below the previous "
    f"close, -1 for near misses (8-10%), held {h} sessions",
    _s6, (1, 2, 4), 2, "h", horizon="1-2d")  # fmt: skip


# --------------------------------------------------------------------------- S1


def _s1(p, c, w):
    def f():
        from veyra.research.relations import cs_resid

        m = ops.ts_mean(svr(p, c), w, w // 2)
        trf = ops.ts_mean(D.trades(p, "trf_volume_share"), w, w // 2)
        return -D.lag_known(cs_resid(m, [trf], p.member))

    return c.get(f"fl_s1_{w}", f)


GRIDS["svr_slow"] = D.grid(
    "svr_slow", "S1",
    lambda w: f"Minus the {w}-session mean of FINRA SVR, residual on the mean TRF share of "
    "volume (persistent level of short-sale flow)",
    _s1, (32, 63, 126), 63, "w", horizon="1-6m")  # fmt: skip


# --------------------------------------------------------------------------- S5

EARNINGS = D.config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"


def resid_z(p, c) -> np.ndarray:
    """Abnormal directional shorting: the S2 residual against its own previous 63 sessions
    (as-of row)."""
    return c.get("fl_resid_z", lambda: _z_own(svr_resid(p, c), 63))


def expected_ea_rows(p) -> list[tuple[int, int]]:
    """(row, column) of expected earnings announcements: each Benzinga announcement's session
    (``known_best``) mapped forward 364 calendar days (last year's date as the forecast, known
    a year ahead), on the first session on or after that date."""
    import polars as pl

    last = p.dates[-1].astype("datetime64[D]").item()
    e = (
        pl.scan_parquet(EARNINGS)
        .filter(
            pl.col("security_id").is_not_null()
            & pl.col("known_best").is_not_null()
            & (pl.col("known_best") <= last)
        )  # fmt: skip
        .select("security_id", (pl.col("known_best") + pl.duration(days=364)).alias("exp"))
        .unique()
        .collect()
    )
    pos = {s: i for i, s in enumerate(p.ids)}
    d = e["exp"].to_numpy().astype("datetime64[D]")
    r = np.searchsorted(p.dates.astype("datetime64[D]"), d)
    cols = np.array([pos.get(s, -1) for s in e["security_id"].to_list()])
    ok = (cols >= 0) & (r < p.T)
    return sorted(set(zip(r[ok].tolist(), cols[ok].tolist(), strict=True)))


def _s5(p, c, h):
    def mean5():
        return D.lag_known(ops.ts_mean(resid_z(p, c), 5, 3))

    m = c.get("fl_s5_m5", mean5)
    out = np.where(c.univ, 0.0, np.nan)
    for r, j in c.get("fl_s5_rows", lambda: np.array(expected_ea_rows(p))).tolist():
        lo, hi = max(r - 5, 0), min(r + h + 1, p.T)
        frozen = m[max(r - 1, 0), j]
        for t in range(lo, hi):
            v = m[t, j] if t < r else frozen
            if np.isfinite(v):
                out[t, j] = -v
    return out


GRIDS["short_pre_ea"] = D.grid(
    "short_pre_ea", "S5",
    lambda h: "Minus the 5-session mean of abnormal directional shorting (S2 residual z) from "
    "5 sessions before the expected earnings date (last year's + 364 days), frozen at the "
    f"date and held {h} sessions after",
    _s5, (5, 10, 20), 10, "h", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- S12


def _s12(p, c, w):
    def f():
        from veyra.research import relations as R
        from veyra.research.alphas.rx import _sim_build as B

        if "g" not in _S12:
            _S12["g"] = B.text_graph(p, "bus", k=10)
        own = D.lag_known(ops.ts_mean(resid_z(p, c), w, w // 2))
        peer = R.peer_mean(_S12["g"], own)
        return -R.cs_resid(peer, [own], c.univ)

    return c.get(f"fl_s12_{w}", lambda: D.cached(p, f"s12_{w}", f))


_S12: dict = {}

GRIDS["peer_short_flow"] = D.grid(
    "peer_short_flow", "S12",
    lambda w: f"Minus the top-10 business-text peers' mean abnormal directional shorting "
    f"({w}-session mean of the S2 residual z), residual on the stock's own",
    _s12, (10, 21, 42), 21, "w", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- S8-S10 (thin)
# FINRA short interest exists from settlement 2017-12-29 only: in-sample these signals
# cover 2018 to the in-sample end (about 24 reports a year); earlier rows are NaN, so the
# evaluation's numbers rest on the last few in-sample years.

SI_PATH = D.config.DATA_DIR / "clean" / "finra" / "short_interest.parquet"
SI_MAX_AGE = 25  # sessions a report is carried (they come twice a month)


def short_interest(p, c) -> np.ndarray:
    """(T, N) latest short interest (shares) known at t, carried at most ``SI_MAX_AGE``
    sessions; several symbols of one security summed."""

    def f():
        import polars as pl

        last = p.dates[-1].astype("datetime64[D]").item()
        d = (pl.read_parquet(SI_PATH, columns=["security_id", "known", "short_interest"])
             .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= last))
             .with_columns(pl.col("short_interest").cast(pl.Float64)))  # fmt: skip
        a = D.lay(p, d, ["short_interest"], "known", agg="sum")["short_interest"]
        return ops.ffill(a, limit=SI_MAX_AGE)

    return c.get("fl_si", lambda: D.cached(p, "short_interest", f))


def _s8(p, c, w):
    si = short_interest(p, c)
    vol = ops.ts_mean(np.asarray(p.volume, dtype=np.float64), w, w // 2)
    with np.errstate(invalid="ignore", divide="ignore"):
        return -np.where(vol > 0, si / vol, np.nan)


GRIDS["si_dtc"] = D.grid(
    "si_dtc", "S8",
    lambda w: f"Minus days to cover: latest FINRA short interest over the {w}-session mean "
    "share volume (THIN: short interest from 2018 only)",
    _s8, (10, 21, 42), 21, "w", horizon="2-8w")  # fmt: skip


def _s9(p, c, n):
    def f():
        from veyra.research.alphas.dx import _fl_own as O

        inst = O.inst_value(p)  # dollar 13F holdings, latest quarter
        si = short_interest(p, c)
        px = np.asarray(p.close, dtype=np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(inst > 0, si * px / inst, np.nan)

    u = c.get("fl_s9_util", f)
    return -ops.ts_mean(u, n, 1)


GRIDS["short_utilisation"] = D.grid(
    "short_utilisation", "S9",
    lambda n: "Minus short interest (shares x price) over the dollar value of 13F holdings "
    f"(lendable-supply proxy), {n}-session mean (THIN: 2018 on only)",
    _s9, (5, 10, 21), 10, "n", horizon="1-3m")  # fmt: skip


def _s10(p, c, n):
    def f():
        from veyra.research.alphas.dx import _fl_own as O

        return O.hf_share(p)

    hf = c.get("fl_hf_share", f)
    si = short_interest(p, c)
    k = n * 10  # about n reports
    with np.errstate(invalid="ignore", divide="ignore"):
        dsi = np.log(np.where(si > 0, si, np.nan)) - ops.delay(
            np.log(np.where(si > 0, si, np.nan)), k
        )
    dhf = hf - ops.delay(hf, 63)
    return ops.cs_zscore(dhf, c.univ, clip=3.0) - ops.cs_zscore(dsi, c.univ, clip=3.0)


GRIDS["arb_net_position"] = D.grid(
    "arb_net_position", "S10",
    lambda n: "Arbitrage net position: z of the quarterly change in hedge-fund (Form ADV) 13F "
    f"ownership minus z of the log change in short interest over ~{n} reports "
    "(THIN: 2018 on only)",
    _s10, (3, 6, 12), 6, "n", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- S7

FTD_PATH = D.config.DATA_DIR / "clean" / "sec" / "ftd.parquet"


def fails(p, c) -> np.ndarray:
    """(T, N) mean fails-to-deliver (shares) over the settlement dates of the latest
    publication known at t (carried 25 sessions), 0 where a publication lists no fails for a
    member (from 2008-09-16, when small balances started to be listed)."""

    def f():
        import polars as pl

        last = p.dates[-1].astype("datetime64[D]").item()
        d = (pl.read_parquet(FTD_PATH, columns=["security_id", "known", "quantity",
                                                "settlement_date"])
             .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= last))
             .group_by("security_id", "known").agg(pl.col("quantity").cast(pl.Float64).mean()))  # fmt: skip
        a = D.lay(p, d, ["quantity"], "known", agg="sum")["quantity"]
        pubs = np.zeros(p.T, bool)
        kd = np.unique(d["known"].to_numpy().astype("datetime64[D]"))
        i = np.searchsorted(p.dates.astype("datetime64[D]"), kd)
        pubs[i[i < p.T]] = True
        a = np.where(pubs[:, None] & ~np.isfinite(a), 0.0, a)
        a[: int(np.searchsorted(p.dates, np.datetime64("2008-10-01")))] = np.nan
        return ops.ffill(a, limit=25)

    return c.get("fl_ftd", lambda: D.cached(p, "ftd", f))


def _s7(p, c, n):
    mc = c.fund("mcap")
    with np.errstate(invalid="ignore", divide="ignore"):
        sh = np.where((mc > 0) & (p.close > 0), mc / p.close, np.nan)
        x = fails(p, c) / sh
    return -ops.ts_mean(x, n, 1)


GRIDS["ftd_constraint"] = D.grid(
    "ftd_constraint", "S7",
    lambda n: "Minus fails-to-deliver over shares outstanding (latest SEC publication, mean "
    f"over its settlement dates), {n}-session mean",
    _s7, (5, 10, 21), 10, "n", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- S13


def _s13(p, c, w):
    pressure = -_s1(p, c, w)  # slow short pressure (higher = more shorted)
    wd = (p.dates.astype("datetime64[D]").view("int64") - 4) % 7  # 0 = Monday
    nxt = np.r_[wd[1:], -1]
    thu = (wd == 3) & (nxt == 4)  # Thursday followed by a Friday session
    fri = (wd == 4) | ((wd == 3) & (nxt != 4) & (nxt != -1))  # last session of the week
    out = np.where(np.isfinite(pressure), 0.0, np.nan)
    out[thu] = pressure[thu]
    out[fri] = -pressure[fri]
    return out


GRIDS["short_weekend"] = D.grid(
    "short_weekend", "S13",
    lambda w: f"Weekend short covering: slow short pressure (S1, {w} sessions) long from the "
    "Thursday close into Friday, short from the week's last close into Monday; zero on other "
    "days",
    _s13, (32, 63, 126), 63, "w", horizon="1d")  # fmt: skip


# --------------------------------------------------------------------------- S11 (thin)


def implied_covering(p, c) -> np.ndarray:
    """(T, N) on each short-interest report's ``known`` session: (short volume since the
    previous report's trade date, scaled from the FINRA off-exchange file to consolidated
    volume, minus the change in short interest) over shares outstanding. Trade dates are the
    settlement dates' rows minus 2 (T+2; the FINRA cycle settles on them). NaN elsewhere."""

    def f():
        import polars as pl

        sv, tv = D.finra(p, "short_volume"), D.finra(p, "total_volume")
        vol = np.asarray(p.volume, dtype=np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            scale = np.clip(np.where(tv > 0, vol / tv, np.nan), 1.0, 10.0)
        cum = np.cumsum(np.nan_to_num(sv * scale), axis=0)
        last = p.dates[-1].astype("datetime64[D]").item()
        d = (pl.read_parquet(SI_PATH, columns=["security_id", "settlement_date", "known",
                                                "short_interest", "prev_short_interest"])
             .filter(pl.col("security_id").is_not_null() & (pl.col("known") <= last))
             .group_by("security_id", "settlement_date")
             .agg(pl.col("known").max(), pl.col("short_interest").sum(),
                  pl.col("prev_short_interest").sum())
             .sort("security_id", "settlement_date")
             .with_columns(pl.col("settlement_date").shift(1).over("security_id").alias("prev"))
             .drop_nulls("prev"))  # fmt: skip
        dates = p.dates.astype("datetime64[D]")
        pos = {s: i for i, s in enumerate(p.ids)}
        cols = np.array([pos.get(s, -1) for s in d["security_id"].to_list()])
        r1 = np.searchsorted(dates, d["settlement_date"].to_numpy().astype("datetime64[D]")) - 2
        r0 = np.searchsorted(dates, d["prev"].to_numpy().astype("datetime64[D]")) - 2
        rk = np.searchsorted(dates, d["known"].to_numpy().astype("datetime64[D]"))
        ok = (cols >= 0) & (r0 >= 0) & (r1 > r0) & (rk < p.T) & (rk > r1)
        cols, r0, r1, rk = cols[ok], r0[ok], r1[ok], rk[ok]
        new = cum[r1, cols] - cum[r0, cols]
        dsi = (d["short_interest"] - d["prev_short_interest"]).cast(pl.Float64).to_numpy()[ok]
        mc, px = c.fund("mcap"), np.asarray(p.close, dtype=np.float64)
        with np.errstate(invalid="ignore", divide="ignore"):
            shares = mc[rk, cols] / px[rk, cols]
            v = (new - dsi) / shares
        out = np.full((p.T, p.N), np.nan)
        good = np.isfinite(v) & (shares > 0)
        out[rk[good], cols[good]] = v[good]
        return out

    return c.get("fl_s11", lambda: D.cached(p, "s11_implied_cover", f))


def _s11(p, c, h):
    return ops.ffill(implied_covering(p, c), limit=h - 1)


GRIDS["implied_covering"] = D.grid(
    "implied_covering", "S11",
    lambda h: "Implied covering (scaled short volume since the last report minus the change "
    f"in short interest, over shares), held {h} sessions after the report is public: "
    "covering continues (THIN: 2018 on only)",
    _s11, (5, 10, 20), 10, "h", horizon="1-4w")  # fmt: skip
