"""Daily ideas, group FN: alternative data (fundamental_alt.md AT1, AT2, GV1, GV2, PT1, PT2,
HC1, HC6). Grids fixed in ``GRID`` before evaluation (see ``fn_fund``).

Timing: every row enters on the first session on or after its ``known`` date: Wikipedia day d
from the first session on or after d+1; DoD awards the session after the 5 p.m. release;
USAspending actions after the FPDS delay (90 days for DoD, 5 for civilian agencies); patents
on the grant Tuesday (KPSS values at ``xi_known``); FDA approvals the session after the action;
device decisions per ``veyra.alt``. Benzinga article counts use ``news_tickers.known``.

Signs were fixed before evaluation from the catalogue's priors: abnormal attention negative
(AT1), low pre-announcement attention amplifies the surprise (AT2), award and obligation
surprises positive (GV1, GV2), patent output and unnoticed grant value positive (PT1, PT2),
approvals and device clearances positive (HC1, HC6).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.dx import _fn_data as D

ALT = config.DATA_DIR / "clean" / "alt"
NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
YEAR = 252
PAGE_RESET = 60  # sessions without an attention score after a security changes article

GRID: dict[str, dict] = {
    "wiki_abn_attention": {"param": "w", "values": (3, 5, 10), "base": 5},
    "wiki_pre_earnings": {"param": "h", "values": (32, 63, 126), "base": 63},
    "dod_award_surprise": {"param": "w", "values": (3, 5, 10), "base": 5},
    "gov_obligation_growth": {"param": "w", "values": (63, 126, 252), "base": 126},
    "innov_efficiency": {"param": "w", "values": (126, 252, 504), "base": 252},
    "patent_grant_low_attn": {"param": "w", "values": (10, 20, 40), "base": 20},
    "fda_approval_drift": {"param": "h", "values": (10, 20, 40), "base": 20},
    "device_clearance_flow": {"param": "w", "values": (126, 252, 504), "base": 252},
}


def _place(p, c, key: str, frame_fn, weight: str | None = None) -> np.ndarray:
    """(T, N) sum of ``weight`` (or counts) of a (security_id, known[, weight]) frame."""

    def f():
        df = frame_fn().drop_nulls(["security_id", "known"])
        w = None if weight is None else df[weight].fill_null(0.0).to_numpy()
        return D.event_counts(p, df["security_id"].to_list(), df["known"].to_numpy(), w)

    return c.get(f"dx_fnalt_{key}", lambda: D.cached(p, f"alt_{key}", f))


def news_count(p, c) -> np.ndarray:
    return _place(
        p,
        c,
        "news_n",
        lambda: pl.scan_parquet(NEWS_TICKERS).select("security_id", "known").collect(),
    )


# --------------------------------------------------------------------------- AT1 / AT2


def _log_views(p, c) -> np.ndarray:
    """log(1 + desktop views per calendar day) known at each session; NaN for PAGE_RESET
    sessions after the security's article changed."""

    def f():
        w = (
            pl.scan_parquet(ALT / "wikipedia" / "pageviews.parquet")
            .select("security_id", "date", "known", "page_id", "views_desktop")
            .drop_nulls(["security_id", "known"])
            .sort("security_id", "date")
            .collect()
        )
        w = w.with_columns(
            (pl.col("page_id") != pl.col("page_id").shift(1).over("security_id"))
            .fill_null(False)
            .alias("chg")
        )
        sid, k = w["security_id"].to_list(), w["known"].to_numpy()
        s = D.event_counts(p, sid, k, w["views_desktop"].fill_null(0).cast(pl.Float64).to_numpy())
        n = D.event_counts(p, sid, k)
        chg = D.event_counts(p, sid, k, w["chg"].cast(pl.Float64).to_numpy())
        with np.errstate(divide="ignore", invalid="ignore"):
            lv = np.where(n > 0, np.log1p(s / np.maximum(n, 1)), np.nan)
        reset = D.since_last(chg) < PAGE_RESET
        return np.where(reset, np.nan, lv)

    return c.get("dx_fnalt_lv", lambda: D.cached(p, "alt_log_views", f))


def abn_views(p, c, w: int) -> np.ndarray:
    lv = _log_views(p, c)
    return ops.ts_mean(lv, w, min_periods=max(w - 1, 1)) - ops.delay(
        ops.ts_mean(lv, 60, min_periods=40), w
    )


def wiki_abn_attention(p, c, w: int) -> np.ndarray:
    a = abn_views(p, c, w)
    m = c.univ
    absret = np.abs(ops.ts_sum(c.lr, w))
    nn = np.log1p(ops.ts_sum(news_count(p, c), w, min_periods=1))
    return -D.cs_resid_multi(
        ops.cs_rank(a, m & np.isfinite(a)), [ops.cs_rank(absret, m), ops.cs_rank(nn, m)], m
    )


def wiki_pre_earnings(p, c, h: int) -> np.ndarray:
    m = c.univ
    ea_age = D.age_of_change(c.fund("earnings_ann"))
    sue = ops.cs_rank(c.fund("eps_sue"), m)  # [-0.5, 0.5]
    pre = ops.delay(abn_views(p, c, 5), 1)  # the 5 sessions before the reaction day
    att = ops.cs_rank(pre, m & np.isfinite(pre)) + 0.5  # [0, 1]
    ev = np.where(ea_age == 0, sue * (1.0 - np.nan_to_num(att, nan=0.5)), np.nan)
    held = ops.ffill(ev, limit=h - 1)
    return np.where(m & (ea_age < h), held, np.nan)


# --------------------------------------------------------------------------- GV1 / GV2


def _dod(p, c) -> np.ndarray:
    return _place(p, c, "dod", lambda: pl.read_parquet(ALT / "gov" / "dod_contracts.parquet",
                                                       columns=["security_id", "known", "amount_share"]),
                  "amount_share")  # fmt: skip


def dod_award_surprise(p, c, w: int) -> np.ndarray:
    a = _dod(p, c)
    mc = c.fund("mcap")
    recent = ops.ts_sum(a, w, min_periods=1)
    run = ops.ts_sum(a, YEAR, min_periods=1) * (w / YEAR)
    with np.errstate(divide="ignore", invalid="ignore"):
        s = (recent - run) / mc
    contractor = ops.ts_sum((a > 0).astype(np.float64), YEAR, min_periods=1) > 0
    return np.where(c.univ & contractor & np.isfinite(s), s, np.nan)


def _oblig(p, c) -> np.ndarray:
    return _place(
        p, c, "usasp",
        lambda: pl.scan_parquet(ALT / "gov" / "usaspending_actions.parquet")
        .filter(pl.col("security_id").is_not_null())
        .select("security_id", "known", "obligation").collect(),
        "obligation",
    )  # fmt: skip


def gov_obligation_growth(p, c, w: int) -> np.ndarray:
    o = _oblig(p, c)
    now = ops.ts_sum(o, w, min_periods=1)
    prev = ops.delay(now, YEAR)
    with np.errstate(divide="ignore", invalid="ignore"):
        g = np.log(np.maximum(now, 0) + 1e6) - np.log(np.maximum(prev, 0) + 1e6)
        share = ops.ts_sum(o, YEAR, min_periods=1) / c.fund("revenue_ttm")
    return np.where(c.univ & (share > 0.10), g, np.nan)


# --------------------------------------------------------------------------- PT1 / PT2


def _patents(p, c) -> np.ndarray:
    return _place(p, c, "pat_n", lambda: pl.read_parquet(ALT / "patents" / "weekly.parquet",
                                                         columns=["security_id", "known", "patents_frac"]),
                  "patents_frac")  # fmt: skip


def _patent_value(p, c) -> np.ndarray:
    return _place(
        p, c, "pat_xi",
        lambda: pl.read_parquet(ALT / "patents" / "weekly.parquet", columns=["security_id", "xi_known", "xi_real"])
        .rename({"xi_known": "known"}),
        "xi_real",
    )  # fmt: skip


def innov_efficiency(p, c, w: int) -> np.ndarray:
    g = ops.ts_sum(_patents(p, c), w, min_periods=1) * (YEAR / w)
    rnd = c.fund("rnd_ttm")
    cap = sum((1.0 - 0.2 * k) * np.nan_to_num(ops.delay(rnd, YEAR * k)) for k in range(5))
    with np.errstate(divide="ignore", invalid="ignore"):
        s = g / (cap / 1e6)  # grants per $M of R&D capital
    return np.where(c.univ & (cap > 0) & np.isfinite(rnd), s, np.nan)


def patent_grant_low_attn(p, c, w: int) -> np.ndarray:
    v = ops.ts_sum(_patent_value(p, c), w, min_periods=1)  # $M (KPSS real values)
    mc = c.fund("mcap")
    m = c.univ
    with np.errstate(divide="ignore", invalid="ignore"):
        x = v * 1e6 / mc
    att = ops.cs_rank(np.log1p(ops.ts_sum(news_count(p, c), w, min_periods=1)), m) + 0.5
    s = np.where(v > 0, x * (1.0 - np.nan_to_num(att, nan=0.5)), 0.0)
    return np.where(m & np.isfinite(mc), s, np.nan)


# --------------------------------------------------------------------------- HC1 / HC6


def fda_approval_drift(p, c, h: int) -> np.ndarray:
    a = _place(p, c, "fda_mat", lambda: pl.read_parquet(ALT / "fda" / "approvals.parquet")
               .filter(pl.col("material")).select("security_id", "known"))  # fmt: skip
    s = ops.ts_sum(a, h, min_periods=1)
    return np.where(c.univ, s, np.nan)


def device_clearance_flow(p, c, w: int) -> np.ndarray:
    k = _place(p, c, "dev510k", lambda: pl.read_parquet(ALT / "fda" / "device_510k.parquet",
                                                         columns=["security_id", "known"]))  # fmt: skip
    pma = _place(p, c, "devpma", lambda: pl.read_parquet(ALT / "fda" / "device_pma.parquet")
                 .filter(pl.col("original")).select("security_id", "known"))  # fmt: skip
    x = k + 5.0 * pma
    now = ops.ts_sum(x, w, min_periods=1)
    prior = ops.delay(ops.ts_sum(x, 3 * w, min_periods=1), w) / 3.0
    maker = ops.ts_sum(x, 4 * w, min_periods=1) > 0
    s = np.log1p(now) - np.log1p(prior)
    return np.where(c.univ & maker, s, np.nan)


for _id, _nm, _desc, _hz, _fn in [
    ("AT1", "wiki_abn_attention",
     "Abnormal Wikipedia attention (negative): mean log desktop views over w sessions minus the "
     "prior 60-session mean, rank residualised on |w-session return| and the Benzinga article "
     "count; no score for 60 sessions after an article change", "1-4w", wiki_abn_attention),
    ("AT2", "wiki_pre_earnings",
     "Low-attention earnings surprise: rank of the 8-K EPS surprise x (1 - rank of abnormal "
     "Wikipedia views in the 5 sessions before the reaction day), held h sessions",
     "1-3m", wiki_pre_earnings),
    ("GV1", "dod_award_surprise",
     "DoD award surprise: award value (split across awardees) over the last w sessions minus "
     "the firm's trailing-year run rate for w sessions, over market cap; contractors only",
     "1-3m", dod_award_surprise),
    ("GV2", "gov_obligation_growth",
     "Federal obligation growth: log of USAspending obligations known over the last w sessions "
     "against the same window a year earlier, for firms with obligations over 10% of revenue",
     "1-6m", gov_obligation_growth),
    ("PT1", "innov_efficiency",
     "Innovation efficiency: patent grants over the last w sessions (annualised) per $M of R&D "
     "capital (5 years of TTM R&D, 20% a year depreciation)", "6-12m", innov_efficiency),
    ("PT2", "patent_grant_low_attn",
     "Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x "
     "(1 - rank of Benzinga article count over the same window); 0 without grants",
     "1-3m", patent_grant_low_attn),
    ("HC1", "fda_approval_drift",
     "FDA approval drift: number of material approvals (original NDA/BLA, efficacy supplements) "
     "known in the last h sessions", "1-4w", fda_approval_drift),
    ("HC6", "device_clearance_flow",
     "Device clearance flow: log(1 + 510(k) clearances + 5 x original PMAs over the last w "
     "sessions) minus log(1 + the mean over the 3 windows before); device makers only",
     "3-6m", device_clearance_flow),
]:  # fmt: skip
    D.register(GRID, _id, _nm, _desc, _hz, _fn)
