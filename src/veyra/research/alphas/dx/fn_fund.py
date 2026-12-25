"""Daily ideas, group FN: fundamentals with a specific accounting mechanism
(docs/daily_ideas/fundamental_alt.md FN1, FN2, FN4; market_relations.md F8).

Every idea has a robustness grid fixed before evaluation (``GRID``): one parameter at a short,
base and long value, crossed with the rank and z transforms. ``dx_<idea>`` is the base value
with rank; cells are ``dx_<idea>__<param><value>_<transform>``. Neutralisation is the
library default (industry + style) for all of them.

Inputs and timing (see ``_fn_data``): extended XBRL items (``veyra.sec.fundamentals_ext``) are
usable from filed + 1; a quarter-level quantity is dated by the latest availability of every
input it uses. Missing is not zero for event-like items.
"""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas.dx import _fn_data as D

FIN_SIC = range(60, 68)  # finance, insurance, real estate: no working-capital meaning
ASC606 = date(2018, 1, 1)  # contract-liability standard (calendar-year adopters)
TCJA = (date(2017, 12, 1), date(2018, 12, 31))  # quarters distorted by the 2017 tax act

GRID: dict[str, dict] = {
    # FN2: horizon of the deferred-revenue change, in quarters
    "def_rev_growth": {"param": "q", "values": (2, 4, 8), "base": 4},
    # FN4: sessions the seasonal tax-expense change is held after its filing
    "tax_surprise": {"param": "h", "values": (32, 63, 126), "base": 63},
    # FN1: sessions over which the daily cash-conversion-cycle score is averaged
    "ccc_spread": {"param": "w", "values": (126, 252, 504), "base": 252},
    # F8: sessions after the earnings reaction day that the short-high-SBC book is held
    "comp_window_selling": {"param": "d", "values": (2, 4, 8), "base": 4},
}


def _sic_ok(c) -> np.ndarray:
    s = c.sic
    return ~np.isin(s, list(FIN_SIC)) & (s >= 0)


# --------------------------------------------------------------------------- FN2


def _def_rev_frame(q: int) -> pl.DataFrame:
    w = D.wide(["deferred_rev_cur", "deferred_rev_noncur", "deferred_rev", "revenue_ttm"])
    # the quarter as first published: a part that came later counts as missing
    split = pl.col("deferred_rev_cur").is_not_null() & (
        pl.col("deferred_rev").is_null()
        | (pl.col("deferred_rev_cur__av") <= pl.col("deferred_rev__av"))
    )
    noncur = D.public_by("deferred_rev_noncur", "deferred_rev_cur__av")
    w = w.with_columns(
        pl.when(split)
        .then(pl.col("deferred_rev_cur") + noncur.fill_null(0.0))
        .otherwise(pl.col("deferred_rev"))
        .alias("dr"),
        pl.when(split)
        .then(pl.col("deferred_rev_cur__av"))
        .otherwise(pl.col("deferred_rev__av"))
        .alias("dr__av"),
    )
    w = D.lag_join(w, ["dr", "revenue_ttm"], q)
    ok = (
        (pl.col("revenue_ttm") > 0)
        & (pl.col("revenue_ttm__l") > 0)
        & (pl.col("dr") >= 0)
        & (pl.col("dr__l") >= 0)
    )
    x = (pl.col("dr") - pl.col("dr__l")) / pl.col("revenue_ttm") - (
        pl.col("revenue_ttm") / pl.col("revenue_ttm__l") - 1.0
    )
    return w.with_columns(
        pl.when(ok & ~D.straddles("end_l", "end", ASC606)).then(x).otherwise(None).alias("x"),
        D.max_avail("dr__av", "dr__av__l", "revenue_ttm__av", "revenue_ttm__av__l").alias("avail"),
    )


def def_rev_growth(p, c, q: int) -> np.ndarray:
    return D.cached(p, f"def_rev_growth_q{q}", lambda: D.lay(p, _def_rev_frame(q))[0])


D.register(GRID, 
    "FN2", "def_rev_growth",
    "Deferred-revenue growth: (change in current + non-current deferred revenue / contract "
    "liabilities over q quarters) / TTM revenue, minus TTM revenue growth over the same q "
    "quarters; comparisons straddling 2018-01-01 (ASC 606) dropped",
    "3-6m", def_rev_growth,
)  # fmt: skip


# --------------------------------------------------------------------------- FN4


def _tax_frame() -> pl.DataFrame:
    w = D.lag_join(D.wide(["tax_expense_q", "assets"]), ["tax_expense_q", "assets"], 4)
    x = (pl.col("tax_expense_q") - pl.col("tax_expense_q__l")) / pl.col("assets__l")
    bad = pl.col("end").is_between(pl.lit(TCJA[0]), pl.lit(TCJA[1])) | pl.col("end_l").is_between(
        pl.lit(TCJA[0]), pl.lit(date(2018, 2, 28))
    )
    return w.with_columns(
        pl.when((pl.col("assets__l") > 0) & ~bad).then(x).otherwise(None).alias("x"),
        D.max_avail("tax_expense_q__av", "tax_expense_q__av__l", "assets__av__l").alias("avail"),
    )


def _tax_laid(p, c) -> tuple[np.ndarray, np.ndarray]:
    def f():
        v, s = D.lay(p, _tax_frame())
        return np.stack([v, D.age(s)])

    a = c.get("dx_fn_tax_laid", lambda: D.cached(p, "tax_surprise_laid", f))
    return a[0], a[1]


def tax_surprise(p, c, h: int) -> np.ndarray:
    v, ag = _tax_laid(p, c)
    x = np.where(ag < h, v, np.nan)
    sue = c.fund("eps_sue")
    sue = np.where(D.age_of_change(sue) < 63, sue, np.nan)
    m = c.univ
    rx = ops.cs_rank(x, m & np.isfinite(x))
    rs = ops.cs_rank(sue, m & np.isfinite(sue))
    return D.cs_resid(rx, rs, m)


D.register(GRID, 
    "FN4", "tax_surprise",
    "Tax-expense surprise: quarterly income tax expense minus the same quarter a year earlier, "
    "over assets a year earlier, held h sessions after the 10-Q/10-K, rank residualised on the "
    "recent EPS surprise (sue); quarters touched by the 2017 tax act dropped",
    "1-3m", tax_surprise,
)  # fmt: skip


# --------------------------------------------------------------------------- FN1


def _payables(p) -> np.ndarray:
    def f():
        w = D.wide(["payables"]).rename({"payables": "x", "payables__av": "avail"})
        return D.lay(p, w)[0]

    return D.cached(p, "payables", f)


def _ccc(p, c) -> np.ndarray:
    def f():
        cogs, rev = c.fund("cogs_ttm"), c.fund("revenue_ttm")
        inv = np.nan_to_num(c.fund("inventory"))  # firms without inventory carry none
        rec, pay = c.fund("receivables"), _payables(p)
        with np.errstate(divide="ignore", invalid="ignore"):
            ccc = 365.0 * (inv / cogs + rec / rev - pay / cogs)
        ok = (cogs > 0) & (rev > 0) & np.isfinite(rec) & np.isfinite(pay) & _sic_ok(c)
        return np.where(ok, ccc, np.nan)

    return c.get("dx_fn_ccc", f)


def ccc_spread(p, c, w: int) -> np.ndarray:
    return -ops.ts_mean(_ccc(p, c), w, min_periods=max(w // 4, 21))


D.register(GRID, 
    "FN1", "ccc_spread",
    "Short cash conversion cycle: minus 365 x (inventory/COGS + receivables/revenue - "
    "payables/COGS) (TTM flows, latest balance sheet), averaged over w sessions; financials "
    "(SIC 60-67) excluded",
    "6-12m", ccc_spread,
)  # fmt: skip


# --------------------------------------------------------------------------- F8


def _sbc_ttm(p) -> np.ndarray:
    def f():
        w = D.wide(["sbc_ttm"]).rename({"sbc_ttm": "x", "sbc_ttm__av": "avail"})
        return D.lay(p, w)[0]

    return D.cached(p, "sbc_ttm", f)


def comp_window_selling(p, c, d: int) -> np.ndarray:
    ag = D.age_of_change(c.fund("earnings_ann"))  # 0 = first session the release is known
    active = (ag >= 1) & (ag <= d)
    with np.errstate(divide="ignore", invalid="ignore"):
        x = -_sbc_ttm(p) / c.fund("mcap")
    return D.masked_center(x, active, c.univ)


D.register(GRID, 
    "F8", "comp_window_selling",
    "Employee selling when the trading window reopens: minus TTM stock-based compensation / "
    "market cap (cross-sectional rank), held from the session after the earnings reaction day "
    "for d sessions; 0 for names outside the window",
    "1w", comp_window_selling,
)  # fmt: skip
