"""Daily ideas, group FN, second batch: the rest of the FN and CA accounting ideas
(docs/daily_ideas/fundamental_alt.md CA1, CA6, CA13, CA14, FN5, FN6, FN7, FN9, FN10, FN11,
FN12, FN13, FN16). Same conventions as ``fn_fund``: one grid parameter per idea fixed in
``GRID`` before evaluation, crossed with rank / z; default neutralisation.

Quarter-level quantities are dated by the latest availability of their inputs (extended
items from filed + 1). Payment items (buybacks, issuance, debt flows, option proceeds) are
tagged mostly when non-zero, so within a firm-quarter that reports operating cash flow a
missing payment is read as zero; that choice is stated per idea.
"""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.dx import _fn_data as D

YEAR = 252
TCJA = (date(2017, 12, 1), date(2018, 12, 31))

GRID: dict[str, dict] = {
    # CA1: quarters over which repurchase frequency is measured
    "buyback_intensity_infreq": {"param": "q", "values": (6, 12, 16), "base": 12},
    # FN11: multiple of stock compensation charged against cash profitability (percent)
    "sbc_adjusted_quality": {"param": "k", "values": (50, 100, 200), "base": 100},
    # FN10: annual depreciation rate of organisation capital (percent)
    "org_capital": {"param": "d", "values": (8, 15, 30), "base": 15},
    # FN5: sessions the allowance change is held after the 10-K
    "val_allowance_release": {"param": "h", "values": (63, 126, 252), "base": 126},
    # FN6: horizon of the inventory-component changes, quarters
    "inventory_composition": {"param": "q", "values": (2, 4, 8), "base": 4},
    # FN7: sessions the seasonal DSO change is held after the filing
    "dso_shock": {"param": "h", "values": (32, 63, 126), "base": 63},
    # FN9: horizon of the SG&A-ratio change, quarters
    "opex_stickiness": {"param": "q", "values": (2, 4, 8), "base": 4},
    # FN12: interest-coverage ceiling under which near-term maturities count
    "debt_maturity_wall": {"param": "c", "values": (2, 3, 6), "base": 3},
    # FN13: horizon of incremental return on invested capital, quarters
    "roic_reinvestment": {"param": "q", "values": (4, 8, 16), "base": 8},
    # FN16: sessions over which the book-tax difference is averaged
    "btd_quality": {"param": "w", "values": (126, 252, 504), "base": 252},
    # CA6: sessions over which net external financing is averaged
    "nef_xbrl": {"param": "w", "values": (63, 126, 252), "base": 126},
    # CA13: sessions the payout gap must already have been positive
    "payout_funding_gap": {"param": "l", "values": (126, 252, 504), "base": 252},
    # CA14: quarters of the firm's own history the option proceeds are z-scored against
    "employee_exercise": {"param": "q", "values": (6, 12, 16), "base": 12},
}


def _item(p, item: str) -> np.ndarray:
    """An extended (or basic) item laid on the panel as is, cached."""

    def f():
        w = D.wide([item]).rename({item: "x", f"{item}__av": "avail"})
        return D.lay(p, w)[0]

    return D.cached(p, f"item_{item}", f)


def _laid(p, c, name: str, frame_fn) -> tuple[np.ndarray, np.ndarray]:
    """(value, age) of a quarter-level frame (columns cik, end, x, avail), cached."""

    def f():
        v, s = D.lay(p, frame_fn())
        return np.stack([v, D.age(s)])

    a = c.get(f"dx_fn2_{name}", lambda: D.cached(p, name, f))
    return a[0], a[1]


def _div(a, b):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(b > 0, a / b, np.nan)


QDAYS = 91.31  # days per quarter
QTOL = 20  # slack on a window's oldest period end, days


def _qwin(q: int) -> str:
    """Calendar window reaching the period end ``q`` quarters back (with ``QTOL`` slack)."""
    return f"{int(round(QDAYS * q)) + QTOL}d"


def _qroll(col: str, stat: str, q: int, min_samples: int, current: bool) -> pl.Expr:
    """Rolling ``stat`` (mean / std) of ``col`` per firm over its periods whose end is within
    ``q`` quarters: the previous q (``current=False``, ends in [end - q quarters, end)) or
    this one and the previous q - 1 (``current=True``). Calendar windows, not row counts, so a
    missing quarter shortens the sample instead of reaching further back (the 16-quarter
    cap of decision 12)."""
    win = _qwin(q if not current else q - 1)
    closed = "both" if current else "left"
    e = pl.col(col)
    r = (e.rolling_mean_by("end", win, min_samples=min_samples, closed=closed) if stat == "mean"
         else e.rolling_std_by("end", win, min_samples=min_samples, closed=closed))  # fmt: skip
    return r.over("cik")


# --------------------------------------------------------------------------- CA1


def _ca1_frame(q: int) -> pl.DataFrame:
    w = D.in_order(D.wide(["cfo_q", "buyback_q"]), "cfo_q__av")
    bb = D.public_by("buyback_q", "cfo_q__av")
    w = w.with_columns(bb.fill_null(0.0).clip(0, None).alias("bb"))
    w = w.with_columns((pl.col("bb") > 0).cast(pl.Float64).alias("_any"))
    w = w.with_columns(_qroll("_any", "mean", q, max(q // 2, 3), current=False).alias("freq"))
    return w.with_columns(
        (pl.col("bb") * (1.0 - pl.col("freq"))).alias("x"),
        pl.col("cfo_q__av").alias("avail"),
    )


def buyback_intensity_infreq(p, c, q: int) -> np.ndarray:
    v, _ = _laid(p, c, f"ca1_q{q}", lambda: _ca1_frame(q))
    return _div(v, c.fund("mcap"))


D.register(
    GRID, "CA1", "buyback_intensity_infreq",
    "Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of "
    "the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO",
    "1-12m", buyback_intensity_infreq,
)  # fmt: skip


# --------------------------------------------------------------------------- FN11


def sbc_adjusted_quality(p, c, k: int) -> np.ndarray:
    sbc = np.nan_to_num(_item(p, "sbc_ttm"))
    cfo = c.fund("cfo_ttm") + np.nan_to_num(c.fund("rnd_ttm")) - (k / 100.0) * sbc
    return _div(cfo, ops.delay(c.fund("assets"), YEAR))


D.register(
    GRID, "FN11", "sbc_adjusted_quality",
    "Cash profitability after stock compensation: (TTM CFO + R&D - k% x TTM stock-based "
    "compensation) / assets a year earlier (cash_prof corrected; missing SBC = 0)",
    "6-12m", sbc_adjusted_quality,
)  # fmt: skip


# --------------------------------------------------------------------------- FN10


ORG_Q = 16  # FN10: quarters of SG&A in the organisation-capital sum (the cap of decision 12)
ORG_MIN_Q = 4  # FN10: quarters needed in that window


def org_stock(ends: np.ndarray, sga: np.ndarray, d: int, n_q: int = ORG_Q,
              min_q: int = ORG_MIN_Q) -> np.ndarray:  # fmt: skip
    """Organisation capital of one firm at each of its quarters (``ends`` sorted
    datetime64[D], ``sga`` quarterly SG&A): 0.3 x sum over the last ``n_q`` quarters k = 0..n_q-1
    of (1 - d/4%)^k x SG&A_{t-k}, k by calendar distance. Quarters missing from the window are
    filled at the weighted mean of those present (the sum is scaled by the full kernel's
    weight over the present quarters' weight), so a short or gappy history is not read as low
    capital; NaN with fewer than ``min_q`` quarters. Finite and seed-free: nothing older than
    ``n_q`` quarters counts."""
    dq = 1.0 - (d / 100.0) / 4.0
    full = (dq ** np.arange(n_q)).sum()
    e = ends.astype("datetime64[D]").astype(np.int64)
    gap = e[:, None] - e[None, :]  # days from quarter j to quarter i
    k = np.rint(gap / QDAYS).astype(np.int64)
    inw = (gap >= 0) & (gap <= QDAYS * (n_q - 1) + QTOL)
    w = np.where(inw, dq ** np.clip(k, 0, n_q - 1), 0.0)
    n = inw.sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        oc = 0.3 * full * (w @ sga) / w.sum(axis=1)
    return np.where(n >= min_q, oc, np.nan)


def _org_frame(d: int) -> pl.DataFrame:
    w = D.wide(["sga_q", "assets"]).filter(pl.col("sga_q").is_not_null() & (pl.col("sga_q") > 0))
    w = D.in_order(w, "sga_q__av")
    out = []
    for _, part in w.group_by(["cik"], maintain_order=True):
        oc = org_stock(part["end"].to_numpy(), part["sga_q"].to_numpy().astype(np.float64), d)
        out.append(part.with_columns(pl.Series("oc", oc)))
    w = pl.concat(out)
    return w.with_columns(
        pl.when(pl.col("assets") > 0)
        .then(pl.col("oc") / pl.col("assets"))
        .otherwise(None)
        .alias("x"),
        D.max_avail("sga_q__av", "assets__av").alias("avail"),
    )


def org_capital(p, c, d: int) -> np.ndarray:
    return _laid(p, c, f"fn10_d{d}", lambda: _org_frame(d))[0]


D.register(
    GRID, "FN10", "org_capital",
    "Organisation capital: 30% of quarterly SG&A over the last 16 quarters, each depreciated "
    "at d% a year (missing quarters at the window's weighted mean, at least 4), over total "
    "assets",
    "12m", org_capital,
)  # fmt: skip


# --------------------------------------------------------------------------- FN5


def _fn5_frame() -> pl.DataFrame:
    w = D.lag_join(
        D.wide(["dta_valuation_allowance", "assets"]), ["dta_valuation_allowance", "assets"], 4
    )
    x = -(pl.col("dta_valuation_allowance") - pl.col("dta_valuation_allowance__l")) / pl.col(
        "assets__l"
    )
    return w.with_columns(
        pl.when(pl.col("assets__l") > 0).then(x).otherwise(None).alias("x"),
        D.max_avail(
            "dta_valuation_allowance__av", "dta_valuation_allowance__av__l", "assets__av__l"
        ).alias("avail"),
    )


def val_allowance_release(p, c, h: int) -> np.ndarray:
    v, ag = _laid(p, c, "fn5", _fn5_frame)
    loss = ops.ts_min(c.fund("net_income_ttm"), 3 * YEAR, min_periods=1) < 0
    return np.where((ag < h) & loss, v, np.nan)


D.register(
    GRID, "FN5", "val_allowance_release",
    "Valuation-allowance release: minus the one-year change in the allowance against deferred "
    "tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h "
    "sessions after the 10-K",
    "6-12m", val_allowance_release,
)  # fmt: skip


# --------------------------------------------------------------------------- FN6


def _fn6_frame(q: int) -> pl.DataFrame:
    w = D.wide(["inv_raw", "inv_wip", "inv_fg", "cogs_ttm"]).filter(pl.col("inv_fg").is_not_null())
    # known with the finished goods and the first of the two parts; a later part counts as 0
    first = pl.min_horizontal("inv_raw__av", "inv_wip__av")
    w = w.with_columns(
        pl.when(first.is_not_null()).then(pl.max_horizontal(first, "inv_fg__av")).alias("rw__av")
    )
    raw, wip = D.public_by("inv_raw", "rw__av"), D.public_by("inv_wip", "rw__av")
    w = w.with_columns(
        pl.when(pl.col("rw__av").is_not_null())
        .then(raw.fill_null(0.0) + wip.fill_null(0.0))
        .alias("rw")
    )
    w = w.rename({"inv_fg": "fg", "inv_fg__av": "fg__av"})
    w = D.lag_join(w, ["rw", "fg"], q)
    x = ((pl.col("rw") - pl.col("rw__l")) - (pl.col("fg") - pl.col("fg__l"))) / pl.col("cogs_ttm")
    return w.with_columns(
        pl.when(pl.col("cogs_ttm") > 0).then(x).otherwise(None).alias("x"),
        D.max_avail("rw__av", "rw__av__l", "fg__av", "fg__av__l", "cogs_ttm__av").alias("avail"),
    )


def inventory_composition(p, c, q: int) -> np.ndarray:
    return _laid(p, c, f"fn6_q{q}", lambda: _fn6_frame(q))[0]


D.register(
    GRID, "FN6", "inventory_composition",
    "Inventory composition: (change in raw materials + work in process) minus (change in "
    "finished goods) over q quarters, over TTM COGS",
    "3-6m", inventory_composition,
)  # fmt: skip


# --------------------------------------------------------------------------- FN7


def _fn7_frame() -> pl.DataFrame:
    w = D.wide(["receivables", "revenue_q"])
    w = w.with_columns(
        pl.when(pl.col("revenue_q") > 0)
        .then(91.0 * pl.col("receivables") / pl.col("revenue_q"))
        .otherwise(None)
        .alias("dso"),
        D.max_avail("receivables__av", "revenue_q__av").alias("dso__av"),
    )
    w = D.lag_join(w, ["dso"], 4)
    x = -(pl.col("dso") - pl.col("dso__l")) / pl.col("dso__l")
    return w.with_columns(
        pl.when(pl.col("dso__l") > 0).then(x).otherwise(None).alias("x"),
        D.max_avail("dso__av", "dso__av__l").alias("avail"),
    )


def dso_shock(p, c, h: int) -> np.ndarray:
    v, ag = _laid(p, c, "fn7", _fn7_frame)
    return np.where(ag < h, v, np.nan)


D.register(
    GRID, "FN7", "dso_shock",
    "DSO shock: minus the relative change of days sales outstanding (receivables / quarterly "
    "revenue x 91) against the same quarter a year earlier, held h sessions after the filing",
    "1-3m", dso_shock,
)  # fmt: skip


# --------------------------------------------------------------------------- FN9


def _fn9_frame(q: int) -> pl.DataFrame:
    w = D.wide(["sga_q", "revenue_q"])
    w = w.with_columns(
        pl.when(pl.col("revenue_q") > 0).then(pl.col("sga_q") / pl.col("revenue_q")).otherwise(None).alias("r"),
        D.max_avail("sga_q__av", "revenue_q__av").alias("r__av"),
        pl.col("revenue_q").alias("rev"), pl.col("revenue_q__av").alias("rev__av"),
    )  # fmt: skip
    w = D.lag_join(w, ["r", "rev"], q)
    sign = pl.when(pl.col("rev") < pl.col("rev__l")).then(1.0).otherwise(-1.0)
    return w.with_columns(
        ((pl.col("r") - pl.col("r__l")) * sign).alias("x"),
        D.max_avail("r__av", "r__av__l", "rev__av__l").alias("avail"),
    )


def opex_stickiness(p, c, q: int) -> np.ndarray:
    return _laid(p, c, f"fn9_q{q}", lambda: _fn9_frame(q))[0]


D.register(
    GRID, "FN9", "opex_stickiness",
    "Sticky costs: change in SG&A / revenue over q quarters, positive when revenue fell "
    "(capacity kept) and negative when revenue rose (cost bloat)",
    "3-6m", opex_stickiness,
)  # fmt: skip


# --------------------------------------------------------------------------- FN12


def debt_maturity_wall(p, c, cov: int) -> np.ndarray:
    due = _item(p, "debt_due_1y")
    ie = _item(p, "interest_expense_ttm")
    coverage = _div(c.fund("op_income_ttm"), ie)
    coverage = np.where(
        np.isfinite(ie) & (ie > 0), np.where(np.isfinite(coverage), coverage, np.inf), np.inf
    )
    gap = _div(np.maximum(due - np.nan_to_num(c.fund("cash")), 0.0), c.fund("mcap"))
    score = np.where(np.isfinite(due), np.where(coverage < cov, -gap, 0.0), np.nan)
    return np.where(c.univ, score, np.nan)


D.register(
    GRID, "FN12", "debt_maturity_wall",
    "Debt maturity wall: minus (debt due within 12 months - cash) / market cap for firms with "
    "TTM operating income / interest expense under c; 0 for the others with a maturity table",
    "3-12m", debt_maturity_wall,
)  # fmt: skip


# --------------------------------------------------------------------------- FN13


def _fn13_frame(q: int) -> pl.DataFrame:
    w = D.wide(["op_income_ttm", "assets", "current_liabilities", "cash"])
    w = w.with_columns(D.max_avail("assets__av", "current_liabilities__av").alias("ic__av"))
    cash = D.public_by("cash", "ic__av").fill_null(0.0)
    w = w.with_columns(
        (pl.col("assets") - pl.col("current_liabilities") - cash).alias("ic"),
        pl.col("op_income_ttm").alias("oi"), pl.col("op_income_ttm__av").alias("oi__av"),
    )  # fmt: skip
    w = D.lag_join(w, ["ic", "oi"], q)
    dic = pl.col("ic") - pl.col("ic__l")
    roic = (pl.col("oi") - pl.col("oi__l")) / dic
    reinv = dic / pl.col("ic__l")
    ok = (pl.col("ic__l") > 0) & (reinv > 0.15)
    return w.with_columns(
        pl.when(ok).then(roic.clip(-2, 2)).otherwise(None).alias("roic"),
        pl.when(ok).then(reinv).otherwise(None).alias("reinv"),
        D.max_avail("ic__av", "oi__av", "ic__av__l", "oi__av__l").alias("avail"),
    )


def roic_reinvestment(p, c, q: int) -> np.ndarray:
    fr = c.get(f"dx_fn13_frame_{q}", lambda: _fn13_frame(q))
    r = _laid(p, c, f"fn13_roic_q{q}", lambda: fr.rename({"roic": "x"}))[0]
    v = _laid(p, c, f"fn13_reinv_q{q}", lambda: fr.rename({"reinv": "x"}))[0]
    m = c.univ
    return (ops.cs_rank(r, m & np.isfinite(r)) + 0.5) * (ops.cs_rank(v, m & np.isfinite(v)) + 0.5)


D.register(
    GRID, "FN13", "roic_reinvestment",
    "Incremental ROIC x reinvestment: rank of (change in TTM operating income / change in "
    "invested capital) times rank of invested-capital growth over q quarters, for firms whose "
    "invested capital (assets - current liabilities - cash) grew over 15%",
    "12m", roic_reinvestment,
)  # fmt: skip


# --------------------------------------------------------------------------- FN16


def _fn16_frame() -> pl.DataFrame:
    w = D.wide(["pretax_income_ttm", "tax_current_ttm", "assets"])
    rate = pl.when(pl.col("end") < pl.lit(date(2018, 1, 1))).then(0.35).otherwise(0.21)
    bad = pl.col("end").is_between(pl.lit(TCJA[0]), pl.lit(TCJA[1]))
    x = -(pl.col("pretax_income_ttm") - pl.col("tax_current_ttm") / rate) / pl.col("assets")
    return w.with_columns(
        pl.when((pl.col("assets") > 0) & ~bad).then(x).otherwise(None).alias("x"),
        D.max_avail("pretax_income_ttm__av", "tax_current_ttm__av", "assets__av").alias("avail"),
    )


def btd_quality(p, c, w: int) -> np.ndarray:
    v = _laid(p, c, "fn16", _fn16_frame)[0]
    return ops.ts_mean(v, w, min_periods=max(w // 4, 21))


D.register(
    GRID, "FN16", "btd_quality",
    "Book-tax difference: minus (TTM pretax income - TTM current tax / statutory rate (35%, 21% "
    "from 2018)) / assets, averaged over w sessions; fiscal years ending 2017-12 to 2018-12 dropped",
    "12m", btd_quality,
)  # fmt: skip


# --------------------------------------------------------------------------- CA6


def _nef(p, c) -> np.ndarray:
    def f():
        has = np.isfinite(c.fund("cfo_ttm"))
        z = [
            np.nan_to_num(_item(p, k))
            for k in ("equity_issued_ttm", "buyback_ttm", "debt_issued_ttm", "debt_repaid_ttm")
        ]
        nef = z[0] - z[1] + z[2] - z[3]
        return np.where(has, -_div(nef, c.fund("assets")), np.nan)

    return c.get("dx_fn2_nef", f)


def nef_xbrl(p, c, w: int) -> np.ndarray:
    return ops.ts_mean(_nef(p, c), w, min_periods=max(w // 4, 21))


D.register(
    GRID, "CA6", "nef_xbrl",
    "Net external financing: minus (TTM equity issued - repurchases + debt issued - debt "
    "repaid) / assets, averaged over w sessions (missing flows = 0 where CFO is reported)",
    "6-12m", nef_xbrl,
)  # fmt: skip


# --------------------------------------------------------------------------- CA13


def payout_funding_gap(p, c, lag: int) -> np.ndarray:
    def gap_f():
        pay = np.nan_to_num(c.fund("dividends_paid_ttm")) + np.nan_to_num(_item(p, "buyback_ttm"))
        fcf = c.fund("cfo_ttm") - np.nan_to_num(c.fund("capex_ttm"))
        return pay - fcf

    gap = c.get("dx_fn2_gap", gap_f)
    debt = c.fund("lt_debt")
    active = (gap > 0) & (ops.delay(gap, lag) > 0) & (debt > ops.delay(debt, YEAR))
    g = -_div(gap, c.fund("mcap"))
    score = np.where(np.isfinite(gap), np.where(active, g, 0.0), np.nan)
    return np.where(c.univ, score, np.nan)


D.register(
    GRID, "CA13", "payout_funding_gap",
    "Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when "
    "the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else",
    "6-12m", payout_funding_gap,
)  # fmt: skip


# --------------------------------------------------------------------------- CA14


def _ca14_frame(q: int) -> pl.DataFrame:
    w = D.in_order(D.wide(["cfo_q", "option_proceeds_q"]), "cfo_q__av")
    op = D.public_by("option_proceeds_q", "cfo_q__av")
    w = w.with_columns(op.fill_null(0.0).clip(0, None).alias("op"))
    mp = max(q // 2, 4)
    w = w.with_columns(
        _qroll("op", "mean", q, mp, current=False).alias("mu"),
        _qroll("op", "std", q, mp, current=False).alias("sd"),
    )
    return w.with_columns(
        pl.when(pl.col("sd") > 0)
        .then(-(pl.col("op") - pl.col("mu")) / pl.col("sd"))
        .otherwise(None)
        .clip(-5, 5)
        .alias("x"),
        pl.col("cfo_q__av").alias("avail"),
    )


def employee_exercise(p, c, q: int) -> np.ndarray:
    v = _laid(p, c, f"ca14_q{q}", lambda: _ca14_frame(q))[0]
    m = c.univ
    rv = ops.cs_rank(v, m & np.isfinite(v))
    rr = ops.cs_rank(ops.ts_sum(c.lr, 126), m)
    return D.cs_resid(rv, rr, m)


D.register(
    GRID, "CA14", "employee_exercise",
    "Option exercises: minus last quarter's option-exercise proceeds z-scored against the "
    "firm's previous q quarters (missing = 0 where CFO is reported), rank residualised on the "
    "126-session return",
    "1-3m", employee_exercise,
)  # fmt: skip


# --------------------------------------------------------------------------- FN8, FN14, FN15

GRID.update(
    {
        # FN8: horizon of the reserve-ratio changes, quarters
        "reserve_release": {"param": "q", "values": (2, 4, 8), "base": 4},
        # FN14: quarters over which gross-margin volatility is measured
        "moat_persistence": {"param": "q", "values": (6, 12, 16), "base": 12},
        # FN15: weight on lease commitments (percent of the undiscounted total)
        "hidden_liabilities": {"param": "k", "values": (40, 80, 160), "base": 80},
    }
)


def _fn8_frame(q: int) -> pl.DataFrame:
    w = D.wide(["allowance_doubtful", "receivables", "warranty", "revenue_ttm"])
    w = w.with_columns(
        pl.when(pl.col("receivables") > 0)
        .then(pl.col("allowance_doubtful") / (pl.col("receivables") + pl.col("allowance_doubtful")))
        .alias("ar"),
        D.max_avail("allowance_doubtful__av", "receivables__av").alias("ar__av"),
        pl.when(pl.col("revenue_ttm") > 0)
        .then(pl.col("warranty") / pl.col("revenue_ttm"))
        .alias("wr"),
        D.max_avail("warranty__av", "revenue_ttm__av").alias("wr__av"),
    )
    w = D.lag_join(w, ["ar", "wr"], q)
    d_ar = pl.col("ar") - pl.col("ar__l")
    d_wr = pl.col("wr") - pl.col("wr__l")
    w = w.with_columns(
        d_ar.alias("d_ar"), D.max_avail("ar__av", "ar__av__l").alias("d_ar__av"),
        d_wr.alias("d_wr"), D.max_avail("wr__av", "wr__av__l").alias("d_wr__av"),
    )  # fmt: skip
    # the quarter as first published: a ratio that came later than the other is left out
    w = w.with_columns(
        pl.min_horizontal(
            *[pl.when(pl.col(c).is_not_null()).then(pl.col(f"{c}__av")) for c in ("d_ar", "d_wr")]
        ).alias("avail")
    )
    a, b = D.public_by("d_ar", "avail"), D.public_by("d_wr", "avail")
    return w.with_columns(
        pl.when(a.is_not_null() & b.is_not_null())
        .then(a + b)
        .otherwise(pl.coalesce(a, b))
        .alias("x")
    )


def reserve_release(p, c, q: int) -> np.ndarray:
    return _laid(p, c, f"fn8_q{q}", lambda: _fn8_frame(q))[0]


def _gm_vol_frame(q: int) -> pl.DataFrame:
    w = D.wide(["gross_profit_q", "revenue_q"])
    w = w.with_columns(
        pl.when(pl.col("revenue_q") > 0)
        .then(pl.col("gross_profit_q") / pl.col("revenue_q"))
        .alias("gm"),
        D.max_avail("gross_profit_q__av", "revenue_q__av").alias("avail"),
    )
    w = D.in_order(w, "avail")
    return w.with_columns(_qroll("gm", "std", q, max(q // 2, 4), current=True).alias("x"))


def _tnic_total(p, c) -> np.ndarray:
    """Sum of TNIC-3 similarity to all peers, by firm-year, known a year after the links'
    own ``known`` date (catalogue: lag by a year to be safe)."""

    def f():
        e = pl.read_parquet(
            config.DATA_DIR / "clean" / "links" / "edges_tnic3.parquet",
            columns=["src_id", "weight", "known"],
        )
        t = e.group_by("src_id", "known").agg(pl.col("weight").sum().alias("s"))
        t = t.with_columns((pl.col("known") + pl.duration(days=365)).alias("known"))
        ev = D.event_counts(p, t["src_id"].to_list(), t["known"].to_numpy(), t["s"].to_numpy())
        seen = D.event_counts(p, t["src_id"].to_list(), t["known"].to_numpy())
        v = np.where(seen > 0, ev, np.nan)
        return ops.ffill(v, limit=2 * YEAR)

    return c.get("dx_fn2_tnic_total", lambda: D.cached(p, "tnic_total", f))


def moat_persistence(p, c, q: int) -> np.ndarray:
    m = c.univ
    vol = _laid(p, c, f"fn14_gmvol_q{q}", lambda: _gm_vol_frame(q))[0]
    cp = _div(
        c.fund("cfo_ttm") + np.nan_to_num(c.fund("rnd_ttm")), ops.delay(c.fund("assets"), YEAR)
    )
    sim = _tnic_total(p, c)
    r1 = ops.cs_rank(cp, m) + 0.5
    r2 = ops.cs_rank(-sim, m & np.isfinite(sim)) + 0.5
    r3 = ops.cs_rank(-vol, m & np.isfinite(vol)) + 0.5
    return r1 * r2 * r3


def hidden_liabilities(p, c, k: int) -> np.ndarray:
    pen = np.nan_to_num(_item(p, "pension_liab"))
    lease = _item(p, "lease_commitments")
    has = np.isfinite(lease) | np.isfinite(_item(p, "pension_liab"))
    h = pen + (k / 100.0) * np.nan_to_num(lease)
    return np.where(has, -_div(h, c.fund("mcap")), np.nan)


for _id, _nm, _desc, _hz, _fn in [
    ("FN8", "reserve_release",
     "Reserve builds: change over q quarters of allowance for doubtful accounts / gross "
     "receivables plus warranty accrual / TTM revenue (whichever the firm reports); positive "
     "for builds, negative for releases", "3-6m", reserve_release),
    ("FN14", "moat_persistence",
     "Protected profitability: rank(cash profitability) x rank(minus total TNIC-3 similarity, "
     "lagged a year) x rank(minus the std of quarterly gross margin over q quarters)",
     "12m", moat_persistence),
    ("FN15", "hidden_liabilities",
     "Hidden liabilities: minus (pension liability + k% of undiscounted operating-lease "
     "commitments) / market cap (ASC 842 switches the lease table in 2019)", "12m", hidden_liabilities),
]:  # fmt: skip
    D.register(GRID, _id, _nm, _desc, _hz, _fn)
