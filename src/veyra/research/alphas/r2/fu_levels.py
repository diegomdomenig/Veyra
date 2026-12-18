"""Round-2 alphas from the fu_levels catalogue (docs/alpha_research/ideas/fu_levels.md).

FQ2 ``cbop_true``: operating profit with the working-capital accruals taken out is the part
of profit that arrived in cash; it predicts returns better than accrual-based profit and
absorbs the accrual anomaly (Ball, Gerakos, Linnainmaa, Nikolaev 2016). Report:
docs/alpha_research/reports/fu_levels/FQ2.md.

Timing (decision 1): every quantity is built per company x period end from the XBRL tables,
dated by the latest ``avail`` (filing date + 1 calendar day) of every input it uses, lagged
periods included, and laid on the panel with ``dx._fn_data.lay``: row t shows the latest
period whose inputs were all public by the session before t. Market cap, where used, is the
previous close's. Look-back (decision 12): at most 8 quarters (the change of FQ2 against a
year earlier reads assets 8 quarters back), well inside the 16-quarter cap.
"""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "FU-Q"

# --------------------------------------------------------------------------- FQ2 cbop_true

_FQ2_ITEMS = [
    "gross_profit_ttm", "sga_ttm", "op_income_ttm", "rnd_ttm", "cfo_ttm",
    "receivables", "inventory", "payables",
    "deferred_rev", "deferred_rev_cur", "deferred_rev_noncur",
    "assets", "sbc_ttm", "sbc_expense_ttm", "net_income_ttm", "dna_ttm", "acquisitions_ttm",
]  # fmt: skip
_ASC606 = date(2018, 1, 1)  # deferred-revenue changes straddling it are set to 0
_WC = ("receivables", "inventory", "payables")


def _mx(*cols: str | pl.Expr) -> pl.Expr:
    """Latest of the given availability columns, ignoring nulls (null if all are)."""
    return pl.max_horizontal(*[pl.col(c) if isinstance(c, str) else c for c in cols])


def _fq2_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the FQ2 quantities and their availability
    (``<q>`` and ``<q>__av``). Catalogue definitions (shared section of fu_levels.md):

    - OP = gross profit - SG&A (TTM); where either is missing, operating income + nz(R&D).
    - DRT = ``deferred_rev`` if tagged, else ``deferred_rev_cur`` + nz(``deferred_rev_noncur``).
    - d(x) = x - x[-4] (same firm, 4 quarters earlier), 0 where x is not tagged at both
      dates; d(DRT) is also 0 when the two period ends straddle 2018-01-01 (ASC 606).
    - CBOP = OP - d(receivables) - d(inventory) + d(payables) + d(DRT), defined when OP is and
      at least one of receivables, inventory and payables is tagged at both dates.
    - A_lag = assets[-4]; A_avg = (A + A_lag) / 2, or A without the lag.
    """
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(_FQ2_ITEMS)
    gp, sga, oi, rnd = "gross_profit_ttm", "sga_ttm", "op_income_ttm", "rnd_ttm"
    both = pl.col(gp).is_not_null() & pl.col(sga).is_not_null()
    has_oi = pl.col(oi).is_not_null()
    dr, drc, drn = "deferred_rev", "deferred_rev_cur", "deferred_rev_noncur"
    w = w.with_columns(
        pl.when(both).then(pl.col(gp) - pl.col(sga))
        .when(has_oi).then(pl.col(oi) + pl.col(rnd).fill_null(0.0))
        .alias("op"),
        pl.when(both).then(_mx(f"{gp}__av", f"{sga}__av"))
        .when(has_oi).then(_mx(f"{oi}__av", f"{rnd}__av"))
        .alias("op__av"),
        pl.when(pl.col(dr).is_not_null()).then(pl.col(dr))
        .when(pl.col(drc).is_not_null()).then(pl.col(drc) + pl.col(drn).fill_null(0.0))
        .alias("drt"),
        pl.when(pl.col(dr).is_not_null()).then(pl.col(f"{dr}__av"))
        .when(pl.col(drc).is_not_null()).then(_mx(f"{drc}__av", f"{drn}__av"))
        .alias("drt__av"),
        # stock pay: the cash-flow add-back, else the note's expense, else 0
        pl.coalesce(pl.col("sbc_ttm"), pl.col("sbc_expense_ttm"), pl.lit(0.0)).alias("sbc"),
        pl.when(pl.col("sbc_ttm").is_not_null()).then(pl.col("sbc_ttm__av"))
        .when(pl.col("sbc_expense_ttm").is_not_null()).then(pl.col("sbc_expense_ttm__av"))
        .alias("sbc__av"),
        (pl.col("cfo_ttm") + pl.col(rnd).fill_null(0.0)).alias("cfo_rd"),
        _mx("cfo_ttm__av", f"{rnd}__av").alias("cfo_rd__av"),
    )  # fmt: skip
    lagged = [*_WC, "drt", "assets"]
    w = D.lag_join(w, lagged, 4)
    terms, avs = {}, {}
    for x in [*_WC, "drt"]:
        used = pl.col(x).is_not_null() & pl.col(f"{x}__l").is_not_null()
        if x == "drt":
            used = used & ~D.straddles("end_l", "end", _ASC606)
        terms[x] = pl.when(used).then(pl.col(x) - pl.col(f"{x}__l")).otherwise(0.0)
        avs[x] = pl.when(used).then(_mx(f"{x}__av", f"{x}__av__l"))
        w = w.with_columns(used.alias(f"u_{x}"))
    n_wc = sum(pl.col(f"u_{x}").cast(pl.Int32) for x in _WC)
    acc_nodr = -terms["receivables"] - terms["inventory"] + terms["payables"]
    ok = pl.col("op").is_not_null() & (n_wc >= 1)
    a_lag = pl.when(pl.col("assets__l") > 0).then(pl.col("assets__l"))
    a_avg = (
        pl.when(pl.col("assets__l") > 0)
        .then((pl.col("assets") + pl.col("assets__l")) / 2)
        .otherwise(pl.col("assets"))
    )
    a_avg = pl.when(a_avg > 0).then(a_avg)
    w = w.with_columns(
        pl.when(ok).then(acc_nodr + terms["drt"]).alias("acc"),
        pl.when(ok).then(acc_nodr).alias("acc_nodr"),
        _mx("op__av", *avs.values()).alias("cb__av"),  # CBOP's own inputs
        _mx("op__av", avs["receivables"], avs["inventory"], avs["payables"]).alias("cbn__av"),
        a_lag.alias("a_lag"),
        a_avg.alias("a_avg"),
    )
    w = w.with_columns(
        (pl.col("op") + pl.col("acc")).alias("cbop"),
        (pl.col("op") + pl.col("acc_nodr")).alias("cbop_nodr"),
    )
    lav = "assets__av__l"
    out = w.select(
        "cik", "end",
        (pl.col("cbop") / pl.col("a_lag")).alias("cbop_al"),
        _mx("cb__av", lav).alias("cbop_al__av"),
        (pl.col("cbop_nodr") / pl.col("a_lag")).alias("cbop_nodr_al"),
        _mx("cbn__av", lav).alias("cbop_nodr_al__av"),
        ((pl.col("cbop") - pl.col("sbc")) / pl.col("a_lag")).alias("cbop_sbc_al"),
        _mx("cb__av", lav, "sbc__av").alias("cbop_sbc_al__av"),
        (pl.col("cbop") / pl.col("a_avg")).alias("cbop_aavg"),
        _mx("cb__av", lav, "assets__av").alias("cbop_aavg__av"),
        (pl.col("op") / pl.col("a_lag")).alias("op_al"),
        _mx("op__av", lav).alias("op_al__av"),
        (pl.col("acc") / pl.col("a_lag")).alias("acc_al"),
        _mx("cb__av", lav).alias("acc_al__av"),
        (pl.col("cfo_rd") / pl.col("a_lag")).alias("cfo_al"),
        _mx("cfo_rd__av", lav).alias("cfo_al__av"),
        # OP less total accruals from the cash-flow statement (net income - CFO)
        ((pl.col("op") + pl.col("cfo_ttm") - pl.col("net_income_ttm")) / pl.col("a_lag"))
        .alias("cfacc_al"),
        _mx("op__av", "cfo_ttm__av", "net_income_ttm__av", lav).alias("cfacc_al__av"),
        ((pl.col("cfo_rd") - pl.col("sbc")) / pl.col("a_lag")).alias("cfo_sbc_al"),
        # working-capital accruals read from the cash-flow statement: CFO - net income less
        # its two large non-cash add-backs (D&A, stock pay); needs D&A tagged
        ((pl.col("cfo_ttm") - pl.col("net_income_ttm") - pl.col("dna_ttm") - pl.col("sbc"))
         / pl.col("a_lag")).alias("wccf_al"),
        _mx("cfo_ttm__av", "net_income_ttm__av", "dna_ttm__av", "sbc__av", lav)
        .alias("wccf_al__av"),
        ((pl.col("op") + pl.col("cfo_ttm") - pl.col("net_income_ttm") - pl.col("dna_ttm")
          - pl.col("sbc")) / pl.col("a_lag")).alias("cfwc_al"),
        _mx("op__av", "cfo_ttm__av", "net_income_ttm__av", "dna_ttm__av", "sbc__av", lav)
        .alias("cfwc_al__av"),
        (pl.col("cfo_ttm") / pl.col("a_lag")).alias("cfo0_al"),
        _mx("cfo_ttm__av", lav).alias("cfo0_al__av"),
        (pl.col("cfo_rd") / pl.col("a_avg")).alias("cfo_aavg"),
        _mx("cfo_rd__av", lav, "assets__av").alias("cfo_aavg__av"),
        # cash paid for acquisitions over the year / assets a year earlier (0 if untagged:
        # the item is tagged only when non-zero)
        (pl.col("acquisitions_ttm").fill_null(0.0) / pl.col("a_lag")).alias("acq_al"),
        _mx("assets__av", lav, "acquisitions_ttm__av").alias("acq_al__av"),
        _mx("cfo_rd__av", "sbc__av", lav).alias("cfo_sbc_al__av"),
        pl.col("cbop"),
        pl.col("cb__av").alias("cbop__av"),
    )  # fmt: skip
    # the same firm's CBOP / A_lag four quarters earlier (assets 8 quarters back)
    out = D.lag_join(out, ["cbop_al"], 4)
    return out.with_columns(
        (pl.col("cbop_al") - pl.col("cbop_al__l")).alias("cbop_chg"),
        _mx("cbop_al__av", "cbop_al__av__l").alias("cbop_chg__av"),
    )


FQ2_QUANTITIES = (
    "cbop_al", "cbop_nodr_al", "cbop_sbc_al", "cbop_aavg", "op_al", "acc_al", "cfo_al",
    "cbop", "cbop_chg", "cfacc_al", "cfo_sbc_al", "wccf_al", "cfwc_al", "cfo0_al", "cfo_aavg",
    "acq_al",
)  # fmt: skip


def _fq2_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, since) of FQ2 quantity ``q`` on the panel (``dx._fn_data.lay``): at each
    session the latest period whose quantity could be computed from inputs all available by
    then (periods where it cannot are skipped, as the panel rule skips untagged periods)."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq2")
    if fr is None:
        fr = _FRAME["fq2"] = _fq2_frame()
    x = pl.col(q)
    df = fr.select(
        "cik", "end", x.alias("x"),
        pl.when(x.is_not_null() & x.is_finite()).then(pl.col(f"{q}__av")).alias("avail"),
    )  # fmt: skip
    v, s = D.lay(p, df)
    return v.astype(np.float32), s


_FRAME: dict[str, pl.DataFrame] = {}  # the per-period frame, built once per process


def _fq2_laid(p, c: Ctx, q: str) -> np.ndarray:
    """FQ2 quantity ``q`` on the panel (``_fq2_lay``), cached in the context."""
    return c.get(f"r2fq2_lay_{q}", lambda: _fq2_lay(p, q)[0])


def _fq2_age(p, c: Ctx, q: str) -> np.ndarray:
    """Sessions since the shown value of ``q`` became available (NaN where none)."""

    def f():
        _, s = _fq2_lay(p, q)
        t = np.arange(s.shape[0])[:, None]
        return np.where(s >= 0, t - s, np.nan).astype(np.float32)

    return c.get(f"r2fq2_age_{q}", f)


def _fq2_val(p, c: Ctx, q: str) -> np.ndarray:
    """FQ2 quantity ``q`` on the panel, NaN for financials (2-digit SIC 60-67)."""
    v = _fq2_laid(p, c, q)
    sic = c.sic
    return np.where((sic >= 60) & (sic <= 67), np.nan, v).astype(np.float32)


def _ind(x: np.ndarray, sic: np.ndarray, univ: np.ndarray) -> np.ndarray:
    """``ind(x)`` of the catalogue: x minus the median of x over universe members of the same
    2-digit SIC that session (at least 8 names), else of the same 1-digit SIC group (at
    least 8), else NaN."""
    out = np.full_like(x, np.nan)
    for t in range(x.shape[0]):
        ok = univ[t] & np.isfinite(x[t]) & (sic[t] >= 0)
        if ok.sum() < 8:
            continue
        idx = np.flatnonzero(ok)
        vals, s2 = x[t, idx], sic[t, idx].astype(np.int64)
        med2 = np.full(100, np.nan)
        cnt2 = np.bincount(s2, minlength=100)
        for g in np.flatnonzero(cnt2 >= 8):
            med2[g] = np.median(vals[s2 == g])
        s1 = s2 // 10
        med1 = np.full(10, np.nan)
        cnt1 = np.bincount(s1, minlength=10)
        for g in np.flatnonzero(cnt1 >= 8):
            med1[g] = np.median(vals[s1 == g])
        m = np.where(np.isfinite(med2[s2]), med2[s2], med1[s1])
        out[t, idx] = vals - m
    return out


def _fq2(name: str, desc: str, **kw):
    return alpha(f"r2_fq2_cbop_true{name}", FAMILY, "FQ2", desc, horizon="6-12m", **kw)


@_fq2("", "Cash-based operating profitability: (OP - d receivables - d inventory + d payables "
      "+ d deferred revenue) / assets a year earlier, changes over 4 quarters; ex-financials")  # fmt: skip
def fq2_main(p, c):
    return _fq2_val(p, c, "cbop_al")


@_fq2("__nodr", "As the main score without the deferred-revenue term (variant b)")
def fq2_nodr(p, c):
    return _fq2_val(p, c, "cbop_nodr_al")


@_fq2("__sbc", "As the main score minus stock pay (TTM) in the numerator (variant c)")
def fq2_sbc(p, c):
    return _fq2_val(p, c, "cbop_sbc_al")


@_fq2("__aavg", "As the main score over average assets (this and a year earlier; variant d)")
def fq2_aavg(p, c):
    return _fq2_val(p, c, "cbop_aavg")


@_fq2("__ind", "The main score minus its 2-digit-SIC median that session (variant e)")
def fq2_ind(p, c):
    return c.get("r2fq2_ind", lambda: _ind(_fq2_val(p, c, "cbop_al"), c.sic, c.univ))


@_fq2("__ctrl_op", "Control: accrual-based operating profitability OP / assets a year "
      "earlier (FQ1's form), the same OP without the working-capital correction")  # fmt: skip
def fq2_ctrl_op(p, c):
    return _fq2_val(p, c, "op_al")


@_fq2("__ctrl_cfo", "Control: (operating cash flow + R&D) / assets a year earlier, the old "
      "cash_prof built from the cash-flow statement")  # fmt: skip
def fq2_ctrl_cfo(p, c):
    return _fq2_val(p, c, "cfo_al")


@_fq2("__acc", "The working-capital correction alone: (-d receivables - d inventory + "
      "d payables + d deferred revenue) / assets a year earlier (low accruals)")  # fmt: skip
def fq2_acc(p, c):
    return _fq2_val(p, c, "acc_al")


@_fq2("__z", "The main score, winsorised z-score instead of rank (weights the tails)",
      transform="z")  # fmt: skip
def fq2_z(p, c):
    return _fq2_val(p, c, "cbop_al")


@_fq2("__ev", "Cash-based operating profit over enterprise value (previous close market cap "
      "+ long-term debt - cash, floored at 0.1 x market cap): the price-scaled reading")  # fmt: skip
def fq2_ev(p, c):
    cb = _fq2_val(p, c, "cbop")
    mc = ops.delay(c.fund("mcap"), 1)
    ld = ops.delay(c.fund("lt_debt"), 1)  # delayed with mcap: same row as the price
    cs = ops.delay(c.fund("cash"), 1)
    ev = mc + np.nan_to_num(ld) - np.nan_to_num(cs)
    ev = np.maximum(ev, 0.1 * mc)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mc > 0, cb / ev, np.nan).astype(np.float32)


@_fq2("__chg", "Change of the main score against the same firm's value 4 quarters earlier "
      "(improving cash profitability)")  # fmt: skip
def fq2_chg(p, c):
    return _fq2_val(p, c, "cbop_chg")


@_fq2("__fresh", "The main score only in the 30 sessions after the filing that revealed it "
      "(names outside held at 0)", gated=True)  # fmt: skip
def fq2_fresh(p, c):
    return ops.gate(_fq2_val(p, c, "cbop_al"), _fq2_age(p, c, "cbop_al") <= 30)


@_fq2("__vs", "The main score sized by inverse volatility", scale="vol")
def fq2_vs(p, c):
    return _fq2_val(p, c, "cbop_al")


# second round, after the first results: the balance-sheet correction added nothing over OP,
# the CFO-based control was twice as strong, and the worst name-days were jumps of
# loss-making biotechs held short


@_fq2("__cfo_same", "Control: (CFO + R&D) / assets a year earlier, only where the main score "
      "exists (is CFO's lead the measure or the larger sample?)")  # fmt: skip
def fq2_cfo_same(p, c):
    v = _fq2_val(p, c, "cfo_al")
    return np.where(np.isfinite(_fq2_val(p, c, "cbop_al")), v, np.nan).astype(np.float32)


@_fq2("__cfacc", "OP less total accruals from the cash-flow statement: (OP + CFO - net "
      "income) / assets a year earlier")  # fmt: skip
def fq2_cfacc(p, c):
    return _fq2_val(p, c, "cfacc_al")


@_fq2("__cfo_sbc", "(CFO + R&D - stock pay) / assets a year earlier: is CFO's lead its "
      "add-back of stock pay?")  # fmt: skip
def fq2_cfo_sbc(p, c):
    return _fq2_val(p, c, "cfo_sbc_al")


def _research(c: Ctx) -> np.ndarray:
    """Pre-revenue research firms (FQC16): TTM revenue under twice TTM R&D, or no revenue
    with R&D."""
    rev, rnd = c.fund("revenue_ttm"), c.fund("rnd_ttm")
    return (rnd > 0) & ~(np.nan_to_num(rev, nan=0.0) >= 2 * rnd)


@_fq2("__xres", "The main score without pre-revenue research firms (revenue < 2 x R&D, FQC16)")
def fq2_xres(p, c):
    v = _fq2_val(p, c, "cbop_al")
    return np.where(_research(c), np.nan, v).astype(np.float32)


@_fq2("__prof", "The main score among firms with positive OP only (names outside at 0)",
      gated=True)  # fmt: skip
def fq2_prof(p, c):
    return ops.gate(_fq2_val(p, c, "cbop_al"), _fq2_val(p, c, "op_al") > 0)


@_fq2("__small", "The main score in the less liquid half (63-session dollar volume) only",
      gated=True)  # fmt: skip
def fq2_small(p, c):
    return ops.gate(_fq2_val(p, c, "cbop_al"), ops.delay(c.liq_rank(63), 1) < 0)


@_fq2("__hiacc", "The main score among the third of firms with the largest working-capital "
      "correction |acc| / assets (where CBOP and OP differ most)", gated=True)  # fmt: skip
def fq2_hiacc(p, c):
    a = np.abs(_fq2_val(p, c, "acc_al"))
    r = ops.cs_rank(a, c.univ & np.isfinite(a))
    return ops.gate(_fq2_val(p, c, "cbop_al"), r > 1 / 6)


# third round: the cash-flow statement measures beat the balance-sheet build by far. Is the
# balance-sheet working-capital change contaminated by acquisitions (Hribar and Collins 2002)?
# And the paper's own definition, read from the cash-flow statement.


@_fq2("__cfwc", "The paper's CBOP with the working-capital accruals read from the cash-flow "
      "statement: (OP + CFO - net income - D&A - stock pay) / assets a year earlier")  # fmt: skip
def fq2_cfwc(p, c):
    return _fq2_val(p, c, "cfwc_al")


@_fq2("__acc_cf", "The cash-flow statement's working-capital accruals alone: (CFO - net "
      "income - D&A - stock pay) / assets a year earlier (compare __acc)")  # fmt: skip
def fq2_acc_cf(p, c):
    return _fq2_val(p, c, "wccf_al")


def _noacq(p, c: Ctx) -> np.ndarray:
    """No cash acquisitions over the last year (under 0.5% of assets a year earlier)."""
    return _fq2_val(p, c, "acq_al") < 0.005


@_fq2("__acc_noacq", "__acc among firms without acquisitions in the year (names outside at 0)",
      gated=True)  # fmt: skip
def fq2_acc_noacq(p, c):
    return ops.gate(_fq2_val(p, c, "acc_al"), _noacq(p, c))


@_fq2("__noacq", "The main score among firms without acquisitions in the year (names outside "
      "at 0)", gated=True)  # fmt: skip
def fq2_noacq(p, c):
    return ops.gate(_fq2_val(p, c, "cbop_al"), _noacq(p, c))


@_fq2("__op_noacq", "Control: OP / assets a year earlier among the same firms as __noacq",
      gated=True)  # fmt: skip
def fq2_op_noacq(p, c):
    return ops.gate(_fq2_val(p, c, "op_al"), _noacq(p, c) & np.isfinite(_fq2_val(p, c, "cbop_al")))


@_fq2("__cfo_vs", "__ctrl_cfo sized by inverse volatility", scale="vol")
def fq2_cfo_vs(p, c):
    return _fq2_val(p, c, "cfo_al")


@_fq2("__cfwc_vs", "__cfwc sized by inverse volatility", scale="vol")
def fq2_cfwc_vs(p, c):
    return _fq2_val(p, c, "cfwc_al")


@_fq2("__cfo_nord", "CFO / assets a year earlier, without the R&D add-back")
def fq2_cfo_nord(p, c):
    return _fq2_val(p, c, "cfo0_al")


@_fq2("__cfo_aavg", "(CFO + R&D) / average assets (this and a year earlier)")
def fq2_cfo_aavg(p, c):
    return _fq2_val(p, c, "cfo_aavg")


@_fq2("__blend", "Mean of the cross-sectional ranks of the main score and (CFO + R&D) / "
      "assets a year earlier (either alone where the other is missing)")  # fmt: skip
def fq2_blend(p, c):
    u = c.univ
    a = ops.cs_rank(_fq2_val(p, c, "cbop_al"), u)
    b = ops.cs_rank(_fq2_val(p, c, "cfo_al"), u)
    with np.errstate(invalid="ignore"):
        m = np.where(np.isfinite(a) & np.isfinite(b), (a + b) / 2, np.where(np.isfinite(a), a, b))
    return m.astype(np.float32)


# --------------------------------------------------------------------------- FQ4 sbc_burden
# Stock pay is a real cost paid in dilution; investors who follow non-GAAP earnings and
# operating cash flow (both add it back) over-price firms that hand a large share of their
# gross profit to employees in stock. Report: docs/alpha_research/reports/fu_levels/FQ4.md.
# Same timing as FQ2: per-period quantities dated by the latest ``avail`` of their inputs and
# laid with ``dx._fn_data.lay``; market cap is the previous close's. Look-back: at most 4
# quarters (the change against a year earlier), inside the 16-quarter cap.

_FQ4_ITEMS = [
    "sbc_ttm", "sbc_expense_ttm", "gross_profit_ttm", "revenue_ttm", "cfo_ttm",
    "op_income_ttm", "net_income_ttm", "assets", "equity",
]  # fmt: skip
_FQ4_CAP = 2.0  # burden ratios clipped at 2 (score clipped at -2, catalogue)


def _fq4_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the FQ4 quantities and their availability
    (``<q>`` and ``<q>__av``). Catalogue definitions:

    - SBC = ``sbc_ttm`` (cash-flow add-back), else ``sbc_expense_ttm`` (the note), else 0
      where ``cfo_ttm`` is present (dated by CFO then); ``tagged`` marks a real SBC value.
    - Burden B = SBC / GP for GP > 0; where GP is missing, SBC / (0.4 x revenue) for
      revenue > 0; missing for GP <= 0. Ratios are clipped at 2.
    """
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(_FQ4_ITEMS)
    gp, rev, cfo, oi = "gross_profit_ttm", "revenue_ttm", "cfo_ttm", "op_income_ttm"
    s1, s2 = "sbc_ttm", "sbc_expense_ttm"
    w = w.with_columns(
        pl.when(pl.col(s1).is_not_null()).then(pl.col(s1))
        .when(pl.col(s2).is_not_null()).then(pl.col(s2))
        .when(pl.col(cfo).is_not_null()).then(pl.lit(0.0))
        .alias("sbc"),
        pl.when(pl.col(s1).is_not_null()).then(pl.col(f"{s1}__av"))
        .when(pl.col(s2).is_not_null()).then(pl.col(f"{s2}__av"))
        .when(pl.col(cfo).is_not_null()).then(pl.col(f"{cfo}__av"))
        .alias("sbc__av"),
        (pl.col(s1).is_not_null() | pl.col(s2).is_not_null()).alias("tagged"),
        # the catalogue's denominator: GP if present (positive only), else 0.4 x revenue
        pl.when(pl.col(gp).is_not_null()).then(pl.when(pl.col(gp) > 0).then(pl.col(gp)))
        .when(pl.col(rev) > 0).then(0.4 * pl.col(rev))
        .alias("gpd"),
        pl.when(pl.col(gp).is_not_null()).then(pl.col(f"{gp}__av"))
        .otherwise(pl.col(f"{rev}__av"))
        .alias("gpd__av"),
    )  # fmt: skip

    def ratio(num: pl.Expr, den: pl.Expr) -> pl.Expr:
        return pl.when(den > 0).then(pl.min_horizontal(num / den, pl.lit(_FQ4_CAP)))

    sbc = pl.col("sbc")
    w = w.with_columns(
        ratio(sbc, pl.col("gpd")).alias("b_gp"),
        _mx("sbc__av", "gpd__av").alias("b_gp__av"),
    )
    w = D.lag_join(w, ["b_gp", rev], 4)
    adj = pl.col(oi) + sbc  # "adjusted" operating income: stock pay added back
    out = w.select(
        "cik", "end",
        "b_gp", "b_gp__av",
        pl.when(pl.col("tagged")).then(pl.col("b_gp")).alias("b_gp_tag"),
        pl.col("b_gp__av").alias("b_gp_tag__av"),
        ratio(sbc, pl.col(rev)).alias("b_rev"),
        _mx("sbc__av", f"{rev}__av").alias("b_rev__av"),
        ratio(sbc, pl.col(cfo)).alias("b_cfo"),
        _mx("sbc__av", f"{cfo}__av").alias("b_cfo__av"),
        ratio(sbc, adj).alias("b_adj"),
        _mx("sbc__av", f"{oi}__av").alias("b_adj__av"),
        (pl.col("b_gp") - pl.col("b_gp__l")).alias("b_chg"),
        _mx("b_gp__av", "b_gp__av__l").alias("b_chg__av"),
        sbc.alias("sbc_usd"),
        pl.col("sbc__av").alias("sbc_usd__av"),
        pl.when(pl.col("assets") > 0).then(pl.col(gp) / pl.col("assets")).alias("gp_a"),
        _mx(f"{gp}__av", "assets__av").alias("gp_a__av"),
        pl.when(pl.col("assets") > 0).then(pl.col(cfo) / pl.col("assets")).alias("cfo_a"),
        _mx(f"{cfo}__av", "assets__av").alias("cfo_a__av"),
        # inputs of the style residual (__style): book, sales, earnings, sales growth
        pl.col("equity").alias("eq"), pl.col("equity__av").alias("eq__av"),
        pl.col(rev).alias("rev"), pl.col(f"{rev}__av").alias("rev__av"),
        pl.col("net_income_ttm").alias("ni"), pl.col("net_income_ttm__av").alias("ni__av"),
        pl.when((pl.col(rev) > 0) & (pl.col(f"{rev}__l") > 0))
        .then((pl.col(rev) / pl.col(f"{rev}__l")).log()).alias("rev_g"),
        _mx(f"{rev}__av", f"{rev}__av__l").alias("rev_g__av"),
    )  # fmt: skip
    return out


FQ4_QUANTITIES = (
    "b_gp", "b_gp_tag", "b_rev", "b_cfo", "b_adj", "b_chg", "sbc_usd", "gp_a", "cfo_a",
    "eq", "rev", "ni", "rev_g",
)  # fmt: skip


def _fq4_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, since) of FQ4 quantity ``q`` on the panel, as ``_fq2_lay``."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq4")
    if fr is None:
        fr = _FRAME["fq4"] = _fq4_frame()
    x = pl.col(q)
    df = fr.select(
        "cik", "end", x.alias("x"),
        pl.when(x.is_not_null() & x.is_finite()).then(pl.col(f"{q}__av")).alias("avail"),
    )  # fmt: skip
    v, s = D.lay(p, df)
    return v.astype(np.float32), s


def _fq4_val(p, c: Ctx, q: str) -> np.ndarray:
    """FQ4 quantity ``q`` on the panel (cached), NaN for financials (2-digit SIC 60-67)."""
    v = c.get(f"r2fq4_lay_{q}", lambda: _fq4_lay(p, q)[0])
    sic = c.sic
    return np.where((sic >= 60) & (sic <= 67), np.nan, v).astype(np.float32)


def _fq4_age(p, c: Ctx, q: str) -> np.ndarray:
    """Sessions since the shown value of ``q`` became available (NaN where none)."""

    def f():
        _, s = _fq4_lay(p, q)
        t = np.arange(s.shape[0])[:, None]
        return np.where(s >= 0, t - s, np.nan).astype(np.float32)

    return c.get(f"r2fq4_age_{q}", f)


def _fq4(name: str, desc: str, **kw):
    return alpha(f"r2_fq4_sbc_burden{name}", FAMILY, "FQ4", desc, horizon="6-12m", **kw)


@_fq4("", "Stock-pay burden: -(TTM stock pay / TTM gross profit), 0.4 x revenue where gross "
      "profit is missing, clipped at -2; stock pay 0 where untagged with CFO; ex-financials")  # fmt: skip
def fq4_main(p, c):
    return -_fq4_val(p, c, "b_gp")


@_fq4("__rev", "-(TTM stock pay / TTM revenue), clipped at -2 (variant b)")
def fq4_rev(p, c):
    return -_fq4_val(p, c, "b_rev")


@_fq4("__mcap", "Dilution yield: -(TTM stock pay / previous close market cap) (variant c)")
def fq4_mcap(p, c):
    s = _fq4_val(p, c, "sbc_usd")
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mc > 0, -s / mc, np.nan).astype(np.float32)


@_fq4("__cfo", "-(TTM stock pay / TTM operating cash flow) for CFO > 0, clipped at -2: the "
      "share of cash flow that is the add-back (variant d)")  # fmt: skip
def fq4_cfo(p, c):
    return -_fq4_val(p, c, "b_cfo")


@_fq4("__ind", "The main score minus its 2-digit-SIC median that session (variant e)")
def fq4_ind(p, c):
    return c.get("r2fq4_ind", lambda: _ind(-_fq4_val(p, c, "b_gp"), c.sic, c.univ))


@_fq4("__tagged", "The main score only where a stock-pay item is tagged (no zero fill)")
def fq4_tagged(p, c):
    return -_fq4_val(p, c, "b_gp_tag")


@_fq4("__adj", "-(TTM stock pay / (operating income + stock pay)) where that 'adjusted' "
      "operating income is positive, clipped at -2: the share of non-GAAP profit that is "
      "stock pay")  # fmt: skip
def fq4_adj(p, c):
    return -_fq4_val(p, c, "b_adj")


@_fq4("__chg", "-(burden - the same firm's burden 4 quarters earlier): rising stock pay")
def fq4_chg(p, c):
    return -_fq4_val(p, c, "b_chg")


def _fq4_resid(p, c: Ctx) -> np.ndarray:
    """Rank of -burden less its cross-sectional OLS fit on the ranks of GP / assets and
    CFO / assets: the burden beyond what profitability explains."""
    from veyra.research.alphas.dx import _fn_data as D

    u = c.univ
    y = ops.cs_rank(-_fq4_val(p, c, "b_gp"), u)
    x1 = ops.cs_rank(_fq4_val(p, c, "gp_a"), u)
    x2 = ops.cs_rank(_fq4_val(p, c, "cfo_a"), u)
    return D.cs_resid_multi(y, [x1, x2], u).astype(np.float32)


@_fq4("__resid", "Rank of the main score residualised on the ranks of gross profit / assets "
      "and CFO / assets each session (burden net of profitability)")  # fmt: skip
def fq4_resid(p, c):
    return c.get("r2fq4_resid", lambda: _fq4_resid(p, c))


@_fq4("__vs", "The main score sized by inverse volatility", scale="vol")
def fq4_vs(p, c):
    return -_fq4_val(p, c, "b_gp")


_FQ4_TECH = (
    28,
    35,
    36,
    38,
    73,
)  # chemicals and drugs, computers, electronics, instruments, software


@_fq4("__tech", "The main score within technology and health care (2-digit SIC 28, 35, 36, "
      "38, 73; names outside at 0)", gated=True)  # fmt: skip
def fq4_tech(p, c):
    return ops.gate(-_fq4_val(p, c, "b_gp"), np.isin(c.sic, _FQ4_TECH))


@_fq4("__fresh", "The main score only in the 30 sessions after the filing that revealed it "
      "(names outside at 0)", gated=True)  # fmt: skip
def fq4_fresh(p, c):
    return ops.gate(-_fq4_val(p, c, "b_gp"), _fq4_age(p, c, "b_gp") <= 30)


# second round, after the first results: every reading lost money on ex (gross -0.2 to -0.7).
# The main score correlates with earnings yield +0.57, book-to-price +0.46, momentum -0.48 and
# growth -0.42: low stock pay is a value tilt, and its by-year P&L follows value (up in 2016
# and 2021, down 2017-2020). The worst name-days were jumps of research firms held short.


def _fq4_mom(c: Ctx) -> np.ndarray:
    """12-1 momentum known at t: log return over sessions t-252 .. t-22."""
    return c.get("r2fq4_mom", lambda: ops.delay(ops.ts_sum(c.lr, 231, 200), 22))


def _fq4_style(p, c: Ctx, score: np.ndarray, key: str) -> np.ndarray:
    """Rank of ``score`` less its cross-sectional OLS fit on the ranks of book / price,
    sales / price, earnings / price (previous close market cap), log sales growth over the
    year and 12-1 momentum: the score among firms of the same valuation, growth and trend."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        u = c.univ
        mc = ops.delay(c.fund("mcap"), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            inv = np.where(mc > 0, 1.0 / mc, np.nan).astype(np.float32)
        xs = [
            ops.cs_rank(_fq4_val(p, c, "eq") * inv, u),
            ops.cs_rank(_fq4_val(p, c, "rev") * inv, u),
            ops.cs_rank(_fq4_val(p, c, "ni") * inv, u),
            ops.cs_rank(_fq4_val(p, c, "rev_g"), u),
            ops.cs_rank(_fq4_mom(c), u),
        ]
        return D.cs_resid_multi(ops.cs_rank(score, u), xs, u).astype(np.float32)

    return c.get(key, f)


@_fq4("__style", "Rank of the main score residualised each session on the ranks of book, "
      "sales and earnings to price, sales growth and 12-1 momentum (burden among firms of "
      "the same valuation, growth and trend)")  # fmt: skip
def fq4_style(p, c):
    return _fq4_style(p, c, -_fq4_val(p, c, "b_gp"), "r2fq4_style")


@_fq4("__mcap_style", "Dilution yield (__mcap) residualised as __style")
def fq4_mcap_style(p, c):
    return _fq4_style(p, c, fq4_mcap(p, c), "r2fq4_mcap_style")


def _fq4_research(c: Ctx) -> np.ndarray:
    """Pre-revenue research firms (FQC16; FQ2's rule): TTM revenue under twice TTM R&D."""
    rev, rnd = c.fund("revenue_ttm"), c.fund("rnd_ttm")
    return (rnd > 0) & ~(np.nan_to_num(rev, nan=0.0) >= 2 * rnd)


@_fq4("__xres", "The main score without pre-revenue research firms (revenue < 2 x R&D)")
def fq4_xres(p, c):
    return np.where(_fq4_research(c), np.nan, -_fq4_val(p, c, "b_gp")).astype(np.float32)


@_fq4("__mcap_xres", "Dilution yield (__mcap) without pre-revenue research firms")
def fq4_mcap_xres(p, c):
    return np.where(_fq4_research(c), np.nan, fq4_mcap(p, c)).astype(np.float32)


@_fq4("__prof", "The main score among firms with positive TTM operating income, where "
      "investors price earnings (names outside at 0)", gated=True)  # fmt: skip
def fq4_prof(p, c):
    return ops.gate(-_fq4_val(p, c, "b_gp"), c.fund("op_income_ttm") > 0)


@_fq4("__small", "The main score in the less liquid half (63-session dollar volume) only",
      gated=True)  # fmt: skip
def fq4_small(p, c):
    return ops.gate(-_fq4_val(p, c, "b_gp"), ops.delay(c.liq_rank(63), 1) < 0)


@_fq4("__ewin", "The main score only 50-70 sessions after the last earnings release, the "
      "weeks around the next one, when GAAP EPS shows the stock pay (names outside at 0)",
      gated=True)  # fmt: skip
def fq4_ewin(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    age = c.get("r2fq4_rel_age", lambda: D.age_of_change(c.fund("earnings_ann")))
    return ops.gate(-_fq4_val(p, c, "b_gp"), (age >= 50) & (age <= 70))


# third round: residualising on valuation, growth and momentum made the loss larger (h0
# -0.88, negative in all three eras), and so did keeping profitable firms only (-0.80): firms
# that pay more in stock beat comparable firms. Is that stock pay itself or the intangible
# investment (R&D, profitability) it comes with? And where should the thesis's over-pricing
# sit: expensive firms, liquid firms, firms whose profit exists only before stock pay?


def _fq4_rd_style(p, c: Ctx) -> np.ndarray:
    """__style's residual with R&D intensity (TTM R&D / revenue, 0 where R&D is untagged),
    gross profit / assets and CFO / assets added as regressors."""
    from veyra.research.alphas.dx import _fn_data as D

    u = c.univ
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        inv = np.where(mc > 0, 1.0 / mc, np.nan).astype(np.float32)
        rev = _fq4_val(p, c, "rev")
        rdi = np.where(rev > 0, np.nan_to_num(c.fund("rnd_ttm")) / rev, np.nan)
    xs = [
        ops.cs_rank(_fq4_val(p, c, "eq") * inv, u),
        ops.cs_rank(rev * inv, u),
        ops.cs_rank(_fq4_val(p, c, "ni") * inv, u),
        ops.cs_rank(_fq4_val(p, c, "rev_g"), u),
        ops.cs_rank(_fq4_mom(c), u),
        ops.cs_rank(rdi.astype(np.float32), u),
        ops.cs_rank(_fq4_val(p, c, "gp_a"), u),
        ops.cs_rank(_fq4_val(p, c, "cfo_a"), u),
    ]
    y = ops.cs_rank(-_fq4_val(p, c, "b_gp"), u)
    return D.cs_resid_multi(y, xs, u).astype(np.float32)


@_fq4("__rd_style", "__style with R&D intensity, gross profit / assets and CFO / assets "
      "added to the regressors (stock pay net of the intangible investment it comes with)")  # fmt: skip
def fq4_rd_style(p, c):
    return c.get("r2fq4_rd_style", lambda: _fq4_rd_style(p, c))


@_fq4("__flip", "-1 where stock pay turns a TTM operating loss into an 'adjusted' profit "
      "(OI <= 0 < OI + SBC), 0 for other firms with a burden")  # fmt: skip
def fq4_flip(p, c):
    # SBC / (OI + SBC) >= 1 with OI + SBC > 0 is exactly OI <= 0 < OI + SBC (b_adj is
    # clipped at 2, above 1); b_adj is dated by stock pay and operating income
    flip = _fq4_val(p, c, "b_adj") >= 1
    ok = np.isfinite(_fq4_val(p, c, "b_gp"))
    return np.where(ok, -flip.astype(np.float32), np.nan).astype(np.float32)


@_fq4("__glam", "The main score among the most expensive third by sales / price (previous "
      "close; valuation FQC6: over-pricing should sit there; names outside at 0)",
      gated=True)  # fmt: skip
def fq4_glam(p, c):
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        sp = np.where(mc > 0, _fq4_val(p, c, "rev") / mc, np.nan).astype(np.float32)
    r = ops.cs_rank(sp, c.univ)
    return ops.gate(-_fq4_val(p, c, "b_gp"), r < -1 / 6)


@_fq4("__big", "The main score in the more liquid half (63-session dollar volume) only",
      gated=True)  # fmt: skip
def fq4_big(p, c):
    return ops.gate(-_fq4_val(p, c, "b_gp"), ops.delay(c.liq_rank(63), 1) >= 0)


@_fq4("__ewin_style", "__style only 50-70 sessions after the last earnings release (names "
      "outside at 0)", gated=True)  # fmt: skip
def fq4_ewin_style(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    age = c.get("r2fq4_rel_age", lambda: D.age_of_change(c.fund("earnings_ann")))
    st = _fq4_style(p, c, -_fq4_val(p, c, "b_gp"), "r2fq4_style")
    return ops.gate(st, (age >= 50) & (age <= 70))


@_fq4("__xwin_style", "__style outside the earnings window of __ewin_style (under 50 or over "
      "70 sessions after the last release; names inside at 0): does the burden's reverse "
      "premium accrue between releases?", gated=True)  # fmt: skip
def fq4_xwin_style(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    age = c.get("r2fq4_rel_age", lambda: D.age_of_change(c.fund("earnings_ann")))
    st = _fq4_style(p, c, -_fq4_val(p, c, "b_gp"), "r2fq4_style")
    return ops.gate(st, (age < 50) | (age > 70))


# --------------------------------------------------------------------------- FQ16 loss_firm_rd_driven
# A loss fully explained by R&D is an investment; a loss before R&D is a failing business.
# Investors lump both together as "unprofitable" (Darrough and Ye 2007). Report:
# docs/alpha_research/reports/fu_levels/FQ16.md.
# Timing: every quantity of one (cik, period end) row shares one availability, the latest
# ``avail`` (filing date + 1 calendar day) of every input the row has, the lagged assets
# included, so all FQ16 quantities on a session show the same period. Input rows whose period
# end is less than 10 days before their ``avail`` (about 70 rows before 2022, several with
# period ends years after the filing) are dropped. Look-back: assets 4 quarters back.

_FQ16_ITEMS = [
    "op_income_ttm", "rnd_ttm", "gross_profit_ttm", "assets", "sbc_ttm", "sbc_expense_ttm",
    "revenue_ttm", "cfo_ttm",
]  # fmt: skip
_FQ16_MIN_LAG = 10  # days from period end to avail below which an input row is dropped


def _fq16_frame() -> pl.DataFrame:
    """One row per (cik, period end): ``av`` (the row's availability) and the FQ16
    quantities, each over A_avg = (assets + assets 4 quarters earlier) / 2 (assets alone
    without the lag; positive only):

    - ``oi_a`` operating income (TTM); ``rd_a`` R&D (TTM, 0 where untagged); ``gp_a`` gross
      profit; ``sbc_a`` stock pay (cash-flow add-back, else the note's expense, else 0);
      ``cfo_a`` operating cash flow; ``rev_a`` revenue; ``rd_tag`` 1 where R&D is tagged.

    A row needs operating income and A_avg; other quantities are NaN where their input is
    missing (NaN hides an older period when laid, so all quantities show the same period)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FQ16_ITEMS).filter(
        (pl.col("avail") - pl.col("end")).dt.total_days() >= _FQ16_MIN_LAG
    )
    w = None
    for it in _FQ16_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    w = D.lag_join(w.sort("cik", "end"), ["assets"], 4)
    has_l = pl.col("assets__l") > 0
    a_avg = (
        pl.when(has_l)
        .then((pl.col("assets") + pl.col("assets__l")) / 2)
        .otherwise(pl.col("assets"))
    )
    w = w.with_columns(
        pl.when(a_avg > 0).then(a_avg).alias("a_avg"),
        pl.when(has_l).then(pl.col("assets__av__l")).alias("al__av"),
        pl.coalesce(pl.col("sbc_ttm"), pl.col("sbc_expense_ttm"), pl.lit(0.0)).alias("sbc"),
    )
    ok = pl.col("op_income_ttm").is_not_null() & pl.col("a_avg").is_not_null()
    av = _mx(*[f"{it}__av" for it in _FQ16_ITEMS], "al__av")
    a = pl.col("a_avg")
    return w.select(
        "cik", "end",
        pl.when(ok).then(av).alias("av"),
        (pl.col("op_income_ttm") / a).alias("oi_a"),
        (pl.col("rnd_ttm").fill_null(0.0) / a).alias("rd_a"),
        (pl.col("gross_profit_ttm") / a).alias("gp_a"),
        (pl.col("sbc") / a).alias("sbc_a"),
        (pl.col("cfo_ttm") / a).alias("cfo_a"),
        (pl.col("revenue_ttm") / a).alias("rev_a"),
        pl.col("rnd_ttm").is_not_null().cast(pl.Float64).alias("rd_tag"),
    )  # fmt: skip


FQ16_QUANTITIES = ("oi_a", "rd_a", "gp_a", "sbc_a", "cfo_a", "rev_a", "rd_tag")


def _fq16_lay(p, q: str) -> np.ndarray:
    """FQ16 quantity ``q`` on the panel: at each session the latest period whose row was
    available by then (``dx._fn_data.lay``; NaN where that row lacks ``q``)."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq16")
    if fr is None:
        fr = _FRAME["fq16"] = _fq16_frame()
    v, _ = D.lay(p, fr.select("cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail")))
    return v.astype(np.float32)


def _fq16_val(p, c: Ctx, q: str) -> np.ndarray:
    """FQ16 quantity ``q`` on the panel (cached), NaN for financials (2-digit SIC 60-67)."""
    v = c.get(f"r2fq16_lay_{q}", lambda: _fq16_lay(p, q))
    sic = c.sic
    return np.where((sic >= 60) & (sic <= 67), np.nan, v).astype(np.float32)


def _fq16_loss(p, c: Ctx) -> np.ndarray:
    """Loss firms: TTM operating income below 0 (ex-financials)."""
    return _fq16_val(p, c, "oi_a") < 0


def _fq16_pre(p, c: Ctx) -> np.ndarray:
    """(OI + nz(R&D)) / A_avg: profitability before R&D, every firm."""
    return _fq16_val(p, c, "oi_a") + _fq16_val(p, c, "rd_a")


def _fq16_in_loss(p, c: Ctx, x: np.ndarray) -> np.ndarray:
    return np.where(_fq16_loss(p, c), x, np.nan).astype(np.float32)


def _fq16(name: str, desc: str, **kw):
    return alpha(f"r2_fq16_loss_firm_rd_driven{name}", FAMILY, "FQ16", desc, horizon="3-12m", **kw)


@_fq16("", "Loss firms only (TTM operating income < 0): (operating income + R&D) / average "
       "assets; a loss explained by R&D is investment, one before R&D is failure; ex-financials")  # fmt: skip
def fq16_main(p, c):
    return _fq16_in_loss(p, c, _fq16_pre(p, c))


@_fq16("__sbc", "As the main score with stock pay also added back (variant b)")
def fq16_sbc(p, c):
    return _fq16_in_loss(p, c, _fq16_pre(p, c) + _fq16_val(p, c, "sbc_a"))


@_fq16("__gp", "Gross profit / average assets among loss firms: is there a product (variant c)")
def fq16_gp(p, c):
    return _fq16_in_loss(p, c, _fq16_val(p, c, "gp_a"))


@_fq16("__u0", "The main score universe-wide: profitable firms get a raw 0, so investing loss "
       "firms rank above them and failing ones below (variant d)")  # fmt: skip
def fq16_u0(p, c):
    oi = _fq16_val(p, c, "oi_a")
    return np.where(oi < 0, _fq16_pre(p, c), np.where(oi >= 0, 0.0, np.nan)).astype(np.float32)


@_fq16("__sign", "Loss firms: +1 where R&D covers the whole loss (OI + R&D >= 0), -1 where "
       "the firm loses money before R&D")  # fmt: skip
def fq16_sign(p, c):
    return _fq16_in_loss(p, c, np.where(_fq16_pre(p, c) >= 0, 1.0, -1.0))


@_fq16("__share", "Loss firms: R&D / |operating income|, the share of the loss that is R&D, "
       "capped at 3 (scale-free)")  # fmt: skip
def fq16_share(p, c):
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.minimum(_fq16_val(p, c, "rd_a") / -_fq16_val(p, c, "oi_a"), 3.0)
    return _fq16_in_loss(p, c, s)


@_fq16("__cfo", "Loss firms: (operating cash flow + R&D) / average assets, the cash reading of "
       "the main score")  # fmt: skip
def fq16_cfo(p, c):
    return _fq16_in_loss(p, c, _fq16_val(p, c, "cfo_a") + _fq16_val(p, c, "rd_a"))


@_fq16("__vs", "The main score sized by inverse volatility", scale="vol")
def fq16_vs(p, c):
    return _fq16_in_loss(p, c, _fq16_pre(p, c))


@_fq16("__ctrl_oi", "Control: operating income / average assets among loss firms (loss size)")
def fq16_ctrl_oi(p, c):
    return _fq16_in_loss(p, c, _fq16_val(p, c, "oi_a"))


@_fq16("__ctrl_rd", "Control: R&D / average assets among loss firms (R&D intensity alone)")
def fq16_ctrl_rd(p, c):
    return _fq16_in_loss(p, c, _fq16_val(p, c, "rd_a"))


@_fq16("__ctrl_prof", "Control: operating income / average assets, every firm (plain "
       "profitability)")  # fmt: skip
def fq16_ctrl_prof(p, c):
    return _fq16_val(p, c, "oi_a")


@_fq16("__ctrl_loss", "Control: +1 for firms with TTM operating income >= 0, -1 for loss firms "
       "(plain loss)")  # fmt: skip
def fq16_ctrl_loss(p, c):
    oi = _fq16_val(p, c, "oi_a")
    return np.where(oi >= 0, 1.0, np.where(oi < 0, -1.0, np.nan)).astype(np.float32)


@_fq16("__ctrl_rdu", "Control: R&D / average assets, every firm (0 where untagged)")
def fq16_ctrl_rdu(p, c):
    return _fq16_val(p, c, "rd_a")


# second round, after the first results: the main score (0.87 at h0) beats both of its parts
# (loss size 0.03, R&D intensity 0.68); the share of the loss that is R&D did best (1.03) and
# is diversified, while the main is long-led and its top 10 names (REGN, SGEN, VRTX: profitable
# soon after) carry 41%. Which part is the thesis, and is it only drug developers?


def _fq16_resid(p, c: Ctx, on: str) -> np.ndarray:
    """Rank of the main score among loss firms less its OLS fit on the rank of ``on``."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        m = _fq16_loss(p, c) & c.univ
        y = ops.cs_rank(_fq16_pre(p, c), m)
        x = ops.cs_rank(_fq16_val(p, c, on), m)
        return np.where(m, D.cs_resid(y, x, m), np.nan).astype(np.float32)

    return c.get(f"r2fq16_resid_{on}", f)


@_fq16("__resid_rd", "Main score residualised on R&D / average assets among loss firms: "
       "profit before R&D at the same R&D intensity")  # fmt: skip
def fq16_resid_rd(p, c):
    return _fq16_resid(p, c, "rd_a")


@_fq16("__resid_oi", "Main score residualised on operating income / average assets among loss "
       "firms: R&D at the same loss size")  # fmt: skip
def fq16_resid_oi(p, c):
    return _fq16_resid(p, c, "oi_a")


def _fq16_rdtag(p, c: Ctx) -> np.ndarray:
    return _fq16_val(p, c, "rd_tag") > 0


@_fq16("__rdtag", "Main score among loss firms that tag R&D only (without R&D the score is the "
       "loss itself)")  # fmt: skip
def fq16_rdtag(p, c):
    return np.where(_fq16_rdtag(p, c), fq16_main(p, c), np.nan).astype(np.float32)


@_fq16("__share_rdtag", "__share among loss firms that tag R&D only")
def fq16_share_rdtag(p, c):
    return np.where(_fq16_rdtag(p, c), fq16_share(p, c), np.nan).astype(np.float32)


@_fq16("__share_c1", "__share capped at 1: every loss fully explained by R&D ties at the top")
def fq16_share_c1(p, c):
    return np.minimum(fq16_share(p, c), 1.0).astype(np.float32)


@_fq16("__share_sbc", "Loss firms: (R&D + stock pay) / |operating income|, capped at 3")
def fq16_share_sbc(p, c):
    rd = _fq16_val(p, c, "rd_a") + _fq16_val(p, c, "sbc_a")
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.minimum(rd / -_fq16_val(p, c, "oi_a"), 3.0)
    return _fq16_in_loss(p, c, s)


@_fq16("__share_vs", "__share sized by inverse volatility", scale="vol")
def fq16_share_vs(p, c):
    return fq16_share(p, c)


_FQ16_TECH = (
    28,
    35,
    36,
    38,
    73,
)  # chemicals and drugs, computers, electronics, instruments, software


@_fq16("__tech", "Main score among loss firms in 2-digit SIC 28, 35, 36, 38, 73 (names outside "
       "at 0)", gated=True)  # fmt: skip
def fq16_tech(p, c):
    return ops.gate(fq16_main(p, c), np.isin(c.sic, _FQ16_TECH))


@_fq16("__x28", "Main score without SIC 28 (chemicals and drugs): is it only drug developers?")
def fq16_x28(p, c):
    return np.where(c.sic == 28, np.nan, fq16_main(p, c)).astype(np.float32)


@_fq16("__small", "Main score in the less liquid half (63-session dollar volume; names outside "
       "at 0)", gated=True)  # fmt: skip
def fq16_small(p, c):
    return ops.gate(fq16_main(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_fq16("__big", "Main score in the more liquid half (63-session dollar volume; names outside "
       "at 0)", gated=True)  # fmt: skip
def fq16_big(p, c):
    return ops.gate(fq16_main(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


# third round: R&D at the same loss size (__resid_oi 1.03) and profit before R&D at the same
# R&D intensity (__resid_rd 0.74) both earn, so both halves of the thesis carry. Among R&D
# taggers alone the main drops to 0.50: loss firms with no R&D are much of the short book.
# The edge sits in the more liquid half (0.89 vs 0.35) and survives without SIC 28 (0.82).


@_fq16("__resid_oi_vs", "__resid_oi sized by inverse volatility", scale="vol")
def fq16_resid_oi_vs(p, c):
    return _fq16_resid(p, c, "oi_a")


@_fq16("__blend", "Loss firms: mean of the ranks of the main score and __share (R&D's share "
       "of the loss)")  # fmt: skip
def fq16_blend(p, c):
    m = _fq16_loss(p, c) & c.univ
    a = ops.cs_rank(fq16_main(p, c), m)
    b = ops.cs_rank(fq16_share(p, c), m)
    return ((a + b) / 2).astype(np.float32)


@_fq16("__share_c10", "__share capped at 10 instead of 3 (plateau over the cap)")
def fq16_share_c10(p, c):
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.minimum(_fq16_val(p, c, "rd_a") / -_fq16_val(p, c, "oi_a"), 10.0)
    return _fq16_in_loss(p, c, s)


@_fq16("__in28", "Main score among loss firms in SIC 28 (chemicals and drugs) only (names "
       "outside at 0)", gated=True)  # fmt: skip
def fq16_in28(p, c):
    return ops.gate(fq16_main(p, c), c.sic == 28)


@_fq16("__ctrl_oi_nord", "Control: operating income / average assets among loss firms that tag "
       "no R&D (does loss size sort the failing firms?)")  # fmt: skip
def fq16_ctrl_oi_nord(p, c):
    v = _fq16_in_loss(p, c, _fq16_val(p, c, "oi_a"))
    return np.where(_fq16_rdtag(p, c), np.nan, v).astype(np.float32)


@_fq16("__tag", "Loss firms: +1 where R&D is tagged, -1 where not (does the firm do research "
       "at all?)")  # fmt: skip
def fq16_tag(p, c):
    return _fq16_in_loss(p, c, np.where(_fq16_rdtag(p, c), 1.0, -1.0))


# --------------------------------------------------------------------------- FQ29 cash_backing_3y
# Over one year cash and earnings differ for good reasons; over three years they should
# converge. A firm whose cumulative free cash flow stays far below its cumulative earnings has
# built up assets of doubtful value, and a correction follows (Sloan 1996; Richardson, Sloan,
# Soliman, Tuna 2005). Report: docs/alpha_research/reports/fu_levels/FQ29.md.
# Timing: one row per (cik, period end) for quarters with net income, operating cash flow and
# assets all tagged, dated t_Q = the latest ``avail`` of those three. An older quarter's flows
# (and the year-earlier assets, capex, D&A) count only if they were public by t_Q, so a late
# first report of an old quarter never moves a row later or changes it afterwards. Input rows
# whose period end is less than 10 days before their ``avail`` are dropped (as FQ16).
# Look-back (decision 12): at most 16 quarters (12 in the main score), and a score is blanked
# on sessions more than 1,440 calendar days after its oldest input's ``avail``.

_FQ29_FLOWS = ("net_income_q", "cfo_q", "capex_q", "dna_q")
_FQ29_ITEMS = [*_FQ29_FLOWS, "assets"]
_FQ29_WINDOWS = (4, 8, 12, 16)  # quarters summed
_FQ29_MAX_AGE = 1440  # calendar days, oldest input avail to session (< 1,008 sessions)


def _fq29_need(n: int) -> int:
    """Quarters needed in an n-quarter window: all 4 for one year, else max(6, n / 2)
    (the catalogue's ``hist``)."""
    return 4 if n == 4 else max(6, n // 2)


def _fq29_frame() -> pl.DataFrame:
    """One row per (cik, period end) with ``av`` (t_Q) and, per window n (quarters k = 0..n-1
    with net income and CFO both public by t_Q; capex and D&A 0 where not public by then), the
    window sums annualised (x 4 / quarters counted) over A_avg = (assets + assets 4 quarters
    earlier) / 2, or assets alone:

    - ``sni<n>`` net income; ``scfo<n>`` CFO; ``sfcf<n>`` CFO - capex;
    - ``acc<n>`` = sfcf - sni (the catalogue score: cash backing, high = cash-backed);
    - ``oacc<n>`` = scfo - sni (operating accruals only, variant b);
    - ``ratio<n>`` = sum FCF / sum net income clipped to [-1, 3], where sum net income > 0;
    - ``wc<n>`` = scfo - sdna - sni (minus accruals other than D&A) and ``inv<n>`` = sdna - scapex
      (minus net investment), only where D&A is counted in every quarter used; acc = wc + inv;
    - ``old<n>``: the earliest ``avail`` of any input the window's quantities read.

    A window with fewer quarters than ``_fq29_need`` gives NaN (the row still hides older ones).
    ``accaw12``: acc12 over the mean of assets now and 4, 8 and 12 quarters earlier."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FQ29_ITEMS).filter(
        (pl.col("avail") - pl.col("end")).dt.total_days() >= _FQ16_MIN_LAG
    )
    w = None
    for it in _FQ29_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    w = w.sort("cik", "end")
    ni, cf, cx, dn = _FQ29_FLOWS
    fl = list(_FQ29_FLOWS)
    cur = pl.col(ni).is_not_null() & pl.col(cf).is_not_null() & pl.col("assets").is_not_null()
    out = w.filter(cur).with_columns(
        _mx(f"{ni}__av", f"{cf}__av", "assets__av").alias("tq"),
        *[pl.col(c).alias(f"{c}_0") for c in fl],
        *[pl.col(f"{c}__av").alias(f"{c}__av_0") for c in fl],
    )
    # lagged quarters are matched among periods that have the item(s) needed, so a period end
    # with other items only (a 52/53-week or transition date) cannot hide a real quarter
    wq = w.filter(pl.col(ni).is_not_null() & pl.col(cf).is_not_null())
    wa = w.filter(pl.col("assets").is_not_null())
    for k in range(1, max(_FQ29_WINDOWS)):
        j = D.lag_join(wq, fl, k).select(
            "cik", "end",
            *[pl.col(f"{c}__l").alias(f"{c}_{k}") for c in fl],
            *[pl.col(f"{c}__av__l").alias(f"{c}__av_{k}") for c in fl],
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    for k in (4, 8, 12):
        j = D.lag_join(wa, ["assets"], k).select(
            "cik",
            "end",
            pl.col("assets__l").alias(f"a_{k}"),
            pl.col("assets__av__l").alias(f"a__av_{k}"),
        )
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")

    def pub(c: str, k: int) -> pl.Expr:  # value of c in quarter k, public by t_Q
        return pl.col(f"{c}_{k}").is_not_null() & (pl.col(f"{c}__av_{k}") <= tq)

    def apub(k: int) -> pl.Expr:
        return (
            pl.col(f"a_{k}").is_not_null() & (pl.col(f"a__av_{k}") <= tq) & (pl.col(f"a_{k}") > 0)
        )

    cols = []
    for k in range(max(_FQ29_WINDOWS)):
        v = pub(ni, k) & pub(cf, k)
        ucx, udn = v & pub(cx, k), v & pub(dn, k)
        cols += [
            v.alias(f"v_{k}"),
            pl.when(v).then(pl.col(f"{ni}_{k}")).otherwise(0.0).alias(f"ni_{k}"),
            pl.when(v).then(pl.col(f"{cf}_{k}")).otherwise(0.0).alias(f"cf_{k}"),
            pl.when(ucx).then(pl.col(f"{cx}_{k}")).otherwise(0.0).alias(f"cx_{k}"),
            pl.when(udn).then(pl.col(f"{dn}_{k}")).otherwise(0.0).alias(f"dn_{k}"),
            udn.alias(f"udn_{k}"),
            pl.when(v).then(
                pl.min_horizontal(
                    pl.col(f"{ni}__av_{k}"), pl.col(f"{cf}__av_{k}"),
                    pl.when(ucx).then(pl.col(f"{cx}__av_{k}")),
                    pl.when(udn).then(pl.col(f"{dn}__av_{k}")),
                )
            ).alias(f"o_{k}"),
        ]  # fmt: skip
    out = out.with_columns(cols)
    a = pl.col("assets")
    a_avg = pl.when(apub(4)).then((a + pl.col("a_4")) / 2).otherwise(a)
    a_av_old = pl.when(apub(4)).then(pl.col("a__av_4")).otherwise(pl.col("assets__av"))
    aw = [a, *[pl.when(apub(k)).then(pl.col(f"a_{k}")) for k in (4, 8, 12)]]
    a_win = pl.mean_horizontal(*aw)
    aw_old = pl.min_horizontal(
        pl.col("assets__av"), *[pl.when(apub(k)).then(pl.col(f"a__av_{k}")) for k in (4, 8, 12)]
    )
    out = out.with_columns(
        pl.when(a_avg > 0).then(a_avg).alias("a_avg"),
        pl.when(a_win > 0).then(a_win).alias("a_win"),
        a_av_old.alias("a_old"),
        aw_old.alias("aw_old"),
    )
    q = []
    for n in _FQ29_WINDOWS:
        ks = range(n)
        cnt = pl.sum_horizontal(*[pl.col(f"v_{k}").cast(pl.Int32) for k in ks])
        ndn = pl.sum_horizontal(*[pl.col(f"udn_{k}").cast(pl.Int32) for k in ks])
        ok = cnt >= _fq29_need(n)
        s_ni = pl.sum_horizontal(*[pl.col(f"ni_{k}") for k in ks])
        s_cf = pl.sum_horizontal(*[pl.col(f"cf_{k}") for k in ks])
        s_cx = pl.sum_horizontal(*[pl.col(f"cx_{k}") for k in ks])
        s_dn = pl.sum_horizontal(*[pl.col(f"dn_{k}") for k in ks])
        f = 4.0 / cnt.cast(pl.Float64)  # annualised

        def per(x: pl.Expr, den: str = "a_avg", ok=ok, f=f) -> pl.Expr:
            return pl.when(ok).then(x * f / pl.col(den))

        okd = ok & (ndn == cnt)
        q += [
            per(s_ni).alias(f"sni{n}"),
            per(s_cf).alias(f"scfo{n}"),
            per(s_cf - s_cx).alias(f"sfcf{n}"),
            per(s_cf - s_cx - s_ni).alias(f"acc{n}"),
            per(s_cf - s_ni).alias(f"oacc{n}"),
            pl.when(ok & (s_ni > 0))
            .then(((s_cf - s_cx) / s_ni).clip(-1.0, 3.0))
            .alias(f"ratio{n}"),
            pl.when(ok & (s_ni > 0)).then((s_cf - s_cx) / s_ni).alias(f"rraw{n}"),
            pl.when(ok & (s_ni > 0)).then(s_cf / s_ni).alias(f"rcfo{n}"),
            pl.when(okd & (s_ni > 0)).then((s_cf - s_dn) / s_ni).alias(f"rwc{n}"),
            pl.when(okd & (s_ni > 0)).then((s_dn - s_cx) / s_ni).alias(f"rinv{n}"),
            per(s_cf - s_dn - s_ni, ok=okd).alias(f"wc{n}"),
            per(s_dn - s_cx, ok=okd).alias(f"inv{n}"),
            pl.min_horizontal(*[pl.col(f"o_{k}") for k in ks], pl.col("a_old")).alias(f"old{n}"),
        ]
        if n == 12:
            q += [
                per(s_cf - s_cx - s_ni, den="a_win").alias("accaw12"),
                pl.min_horizontal(*[pl.col(f"o_{k}") for k in ks], pl.col("aw_old")).alias(
                    "oldaw12"
                ),
            ]
    # the two years before the latest one (quarters 4-11, at least 4 counted): dated and
    # aged with the 12-quarter window
    ks = range(4, 12)
    cnt = pl.sum_horizontal(*[pl.col(f"v_{k}").cast(pl.Int32) for k in ks])
    s_old = pl.sum_horizontal(
        *[pl.col(f"cf_{k}") - pl.col(f"cx_{k}") - pl.col(f"ni_{k}") for k in ks]
    )
    q.append(
        pl.when(cnt >= 4)
        .then(s_old * 4.0 / cnt.cast(pl.Float64) / pl.col("a_avg"))
        .alias("accold12")
    )
    # persistence: share of the three trailing years (quarters 4j..4j+3, at least 3 counted;
    # at least 2 such years) in which free cash flow covered net income
    yrs, cov = [], []
    for j in range(3):
        kj = range(4 * j, 4 * j + 4)
        okj = pl.sum_horizontal(*[pl.col(f"v_{k}").cast(pl.Int32) for k in kj]) >= 3
        gap = pl.sum_horizontal(
            *[pl.col(f"cf_{k}") - pl.col(f"cx_{k}") - pl.col(f"ni_{k}") for k in kj]
        )
        yrs.append(okj.cast(pl.Int32))
        cov.append((okj & (gap >= 0)).cast(pl.Int32))
    ny = pl.sum_horizontal(*yrs)
    q.append(pl.when(ny >= 2).then(pl.sum_horizontal(*cov) / ny.cast(pl.Float64)).alias("pers12"))
    return out.select("cik", "end", tq.alias("av"), *q)


def _fq29_old(q: str) -> str:
    """The ``old`` column that dates the oldest input of quantity ``q``."""
    if q == "accaw12":
        return "oldaw12"
    return "old" + "".join(ch for ch in q if ch.isdigit())


def _fq29_lay(p, c: Ctx, q: str) -> np.ndarray:
    """FQ29 quantity ``q`` on the panel (``dx._fn_data.lay``: the latest row available by the
    session, NaN where that row lacks ``q``), blanked where its oldest input is more than
    ``_FQ29_MAX_AGE`` calendar days old."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq29")
    if fr is None:
        fr = _FRAME["fq29"] = _fq29_frame()
    v, _ = D.lay(p, fr.select("cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail")))
    oc = _fq29_old(q)

    def old():
        sel = fr.select(
            "cik", "end", pl.col(oc).cast(pl.Int32).alias("x"), pl.col("av").alias("avail")
        )
        return D.lay(p, sel)[0]

    o = c.get(f"r2fq29_{oc}", old, double=True)
    day = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
    with np.errstate(invalid="ignore"):
        return np.where(day - o <= _FQ29_MAX_AGE, v, np.nan).astype(np.float32)


def _fq29_val(p, c: Ctx, q: str) -> np.ndarray:
    """FQ29 quantity ``q`` on the panel (cached), NaN for financials (2-digit SIC 60-67)."""
    v = c.get(f"r2fq29_lay_{q}", lambda: _fq29_lay(p, c, q))
    sic = c.sic
    return np.where((sic >= 60) & (sic <= 67), np.nan, v).astype(np.float32)


def _fq29(name: str, desc: str, **kw):
    return alpha(f"r2_fq29_cash_backing_3y{name}", FAMILY, "FQ29", desc, horizon="6-12m", **kw)


@_fq29("", "Cash backing over 12 quarters: (sum of free cash flow - sum of net income) / "
       "average assets, annualised (at least 6 of the 12 quarters); ex-financials")  # fmt: skip
def fq29_main(p, c):
    return _fq29_val(p, c, "acc12")


@_fq29("__cfo", "As the main score with operating cash flow instead of free cash flow (no "
       "capex): 12-quarter operating accruals (variant b)")  # fmt: skip
def fq29_cfo(p, c):
    return _fq29_val(p, c, "oacc12")


@_fq29("__q8", "As the main score over 8 quarters (at least 6; variant c)")
def fq29_q8(p, c):
    return _fq29_val(p, c, "acc8")


@_fq29("__q16", "As the main score over 16 quarters (at least 8; variant c)")
def fq29_q16(p, c):
    return _fq29_val(p, c, "acc16")


@_fq29("__ratio", "Sum of free cash flow / sum of net income over 12 quarters, clipped to "
       "[-1, 3], firms with positive summed net income only (variant d)")  # fmt: skip
def fq29_ratio(p, c):
    return _fq29_val(p, c, "ratio12")


@_fq29("__vs", "The main score sized by inverse volatility", scale="vol")
def fq29_vs(p, c):
    return _fq29_val(p, c, "acc12")


@_fq29("__ind", "The main score minus its 2-digit-SIC median that session (capital intensity "
       "differs by industry)")  # fmt: skip
def fq29_ind(p, c):
    return c.get("r2fq29_ind", lambda: _ind(_fq29_val(p, c, "acc12"), c.sic, c.univ))


@_fq29("__awin", "As the main score over the mean of assets now and 4, 8 and 12 quarters "
       "earlier (the window's assets)")  # fmt: skip
def fq29_awin(p, c):
    return _fq29_val(p, c, "accaw12")


@_fq29("__ctrl_acc1y", "Control: one-year operating accruals, (CFO - net income) / average "
       "assets over the last 4 quarters (Sloan's accruals, cash-flow form)")  # fmt: skip
def fq29_ctrl_acc1y(p, c):
    return _fq29_val(p, c, "oacc4")


@_fq29("__ctrl_fcf1y", "Control: the main score over the last 4 quarters only (one-year cash "
       "backing, FCF - net income)")  # fmt: skip
def fq29_ctrl_fcf1y(p, c):
    return _fq29_val(p, c, "acc4")


@_fq29("__ctrl_prof", "Control: plain profitability, net income over the last 4 quarters / "
       "average assets (ROA)")  # fmt: skip
def fq29_ctrl_prof(p, c):
    return _fq29_val(p, c, "sni4")


@_fq29("__ctrl_sni", "Control: net income over 12 quarters / average assets, annualised (the "
       "earnings half of the main score)")  # fmt: skip
def fq29_ctrl_sni(p, c):
    return _fq29_val(p, c, "sni12")


@_fq29("__ctrl_sfcf", "Control: free cash flow over 12 quarters / average assets, annualised "
       "(the cash half of the main score)")  # fmt: skip
def fq29_ctrl_sfcf(p, c):
    return _fq29_val(p, c, "sfcf12")


@_fq29("__inv", "Minus net investment over 12 quarters: (D&A - capex) / average assets, "
       "annualised (the investment part of the main score)")  # fmt: skip
def fq29_inv(p, c):
    return _fq29_val(p, c, "inv12")


@_fq29("__wc", "Accruals other than D&A over 12 quarters: (CFO - D&A - net income) / average "
       "assets, annualised (the main score less its investment part)")  # fmt: skip
def fq29_wc(p, c):
    return _fq29_val(p, c, "wc12")


# second round, after the first results: the catalogue score earns 0.65 but its IC is flat
# (t 0.4) and it leans against earnings yield (-0.46): loss-makers, whose write-downs and
# non-cash charges put net income far below cash flow, rank as "cash-backed". The ratio among
# firms with positive summed earnings (variant d) is style-neutral, has IC t 2.2 and earns
# 0.64 (plain 0.76), mostly on the short side (earnings not backed by cash). Is the ratio the
# thesis, does three years add to one, and what is the main score at equal profitability?


def _fq29_ratio(p, c: Ctx, q: str, lo: float = -1.0, hi: float = 3.0) -> np.ndarray:
    """Unclipped ratio quantity ``q`` clipped to [lo, hi]."""
    return np.clip(_fq29_val(p, c, q), lo, hi).astype(np.float32)


def _fq29_resid(p, c: Ctx, yq: str, xq: str, prof: bool = False) -> np.ndarray:
    """Rank of quantity ``yq`` less its OLS fit on the rank of ``xq``, per session over
    universe names with both (and positive 12-quarter earnings if ``prof``); NaN elsewhere."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        y, x = _fq29_val(p, c, yq), _fq29_val(p, c, xq)
        m = c.univ & np.isfinite(y) & np.isfinite(x)
        if prof:
            m &= _fq29_val(p, c, "sni12") > 0
        ry, rx = ops.cs_rank(y, m), ops.cs_rank(x, m)
        return np.where(m, D.cs_resid(ry, rx, m), np.nan).astype(np.float32)

    return c.get(f"r2fq29_res_{yq}_{xq}_{int(prof)}", f)


@_fq29("__ratio_vs", "__ratio sized by inverse volatility", scale="vol")
def fq29_ratio_vs(p, c):
    return _fq29_val(p, c, "ratio12")


@_fq29("__ratio_cfo", "Sum of operating cash flow / sum of net income over 12 quarters, clipped "
       "to [-1, 3], positive summed net income only (no capex)")  # fmt: skip
def fq29_ratio_cfo(p, c):
    return _fq29_ratio(p, c, "rcfo12")


@_fq29("__ratio_q8", "__ratio over 8 quarters (at least 6)")
def fq29_ratio_q8(p, c):
    return _fq29_val(p, c, "ratio8")


@_fq29("__ratio_q16", "__ratio over 16 quarters (at least 8)")
def fq29_ratio_q16(p, c):
    return _fq29_val(p, c, "ratio16")


@_fq29("__ratio_c2", "__ratio clipped to [-1, 2] instead of [-1, 3]")
def fq29_ratio_c2(p, c):
    return _fq29_ratio(p, c, "rraw12", -1.0, 2.0)


@_fq29("__ratio_c5", "__ratio clipped to [-2, 5] instead of [-1, 3]")
def fq29_ratio_c5(p, c):
    return _fq29_ratio(p, c, "rraw12", -2.0, 5.0)


@_fq29("__ctrl_ratio1y", "Control: __ratio over the last 4 quarters only (one-year FCF / net "
       "income, positive net income)")  # fmt: skip
def fq29_ctrl_ratio1y(p, c):
    return _fq29_val(p, c, "ratio4")


@_fq29("__ratio_x1y", "Rank of __ratio less its fit on the rank of the one-year ratio, among "
       "firms with both: the multi-year part")  # fmt: skip
def fq29_ratio_x1y(p, c):
    return _fq29_resid(p, c, "ratio12", "ratio4")


@_fq29("__prof", "The main score among firms with positive 12-quarter net income only")
def fq29_prof(p, c):
    v = _fq29_val(p, c, "acc12")
    return np.where(_fq29_val(p, c, "sni12") > 0, v, np.nan).astype(np.float32)


@_fq29("__resid_ni", "Rank of the main score less its fit on the rank of 12-quarter net income "
       "/ assets: cash backing at equal profitability")  # fmt: skip
def fq29_resid_ni(p, c):
    return _fq29_resid(p, c, "acc12", "sni12")


@_fq29("__x1y", "Rank of the main score less its fit on the rank of the one-year score "
       "(__ctrl_fcf1y): what three years add to one")  # fmt: skip
def fq29_x1y(p, c):
    return _fq29_resid(p, c, "acc12", "acc4")


@_fq29("__old", "The main score over quarters 4-11 only (the two years before the latest; "
       "at least 4 counted): do the older years carry anything?")  # fmt: skip
def fq29_old(p, c):
    return _fq29_val(p, c, "accold12")


# third round: at equal 12-quarter profitability the main score earns 1.11 (__resid_ni, IC t
# 3.6) and among profitable firms 0.92 (__prof): the catalogue score's flaw was its tilt
# toward loss-makers. Three years add little to one (__x1y 0.19, the one-year control 0.95).
# Among profitable firms CFO / net income predicts with the wrong sign (-0.23) while FCF / net
# income earns 0.64: is the ratio's edge its capex part? Plateau and the one-year analogue of
# the equal-profitability reading.


def _fq29_resid_multi(p, c: Ctx, yq: str, xqs: tuple[str, ...]) -> np.ndarray:
    """Rank of quantity ``yq`` less its OLS fit (with intercept) on the ranks of ``xqs``, per
    session over universe names with all of them; NaN elsewhere."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        y = _fq29_val(p, c, yq)
        xs = [_fq29_val(p, c, q) for q in xqs]
        m = c.univ & np.isfinite(y)
        for x in xs:
            m &= np.isfinite(x)
        r = D.cs_resid_multi(ops.cs_rank(y, m), [ops.cs_rank(x, m) for x in xs], m)
        return np.where(m, r, np.nan).astype(np.float32)

    return c.get(f"r2fq29_resm_{yq}_{'_'.join(xqs)}", f)


@_fq29("__resid_ni_vs", "__resid_ni sized by inverse volatility", scale="vol")
def fq29_resid_ni_vs(p, c):
    return _fq29_resid(p, c, "acc12", "sni12")


@_fq29("__resid_ni_q8", "__resid_ni over 8 quarters: the 8-quarter score at equal 8-quarter "
       "profitability")  # fmt: skip
def fq29_resid_ni_q8(p, c):
    return _fq29_resid(p, c, "acc8", "sni8")


@_fq29("__resid_ni_q16", "__resid_ni over 16 quarters: the 16-quarter score at equal 16-quarter "
       "profitability")  # fmt: skip
def fq29_resid_ni_q16(p, c):
    return _fq29_resid(p, c, "acc16", "sni16")


@_fq29("__ctrl_resid1y", "Control: the one-year score (__ctrl_fcf1y) at equal one-year "
       "profitability (rank residual on the rank of 4-quarter net income / assets)")  # fmt: skip
def fq29_ctrl_resid1y(p, c):
    return _fq29_resid(p, c, "acc4", "sni4")


@_fq29("__resid_ni_x1y", "Rank of the main score less its fit on the ranks of 12-quarter net "
       "income / assets and the one-year score: what three years add at equal profitability")  # fmt: skip
def fq29_resid_ni_x1y(p, c):
    return _fq29_resid_multi(p, c, "acc12", ("sni12", "acc4"))


@_fq29("__resid_roa", "Rank of the main score less its fit on the rank of one-year net income / "
       "assets (current ROA instead of 12-quarter profitability)")  # fmt: skip
def fq29_resid_roa(p, c):
    return _fq29_resid(p, c, "acc12", "sni4")


@_fq29("__ratio_wc", "Among firms with positive 12-quarter net income: (CFO - D&A) / net income "
       "over 12 quarters (the ratio's working-capital part)")  # fmt: skip
def fq29_ratio_wc(p, c):
    return _fq29_val(p, c, "rwc12")


@_fq29("__ratio_inv", "Among firms with positive 12-quarter net income: (D&A - capex) / net "
       "income over 12 quarters (the ratio's investment part)")  # fmt: skip
def fq29_ratio_inv(p, c):
    return _fq29_val(p, c, "rinv12")


@_fq29("__persist", "Among firms with positive 12-quarter net income: the share of the three "
       "trailing years in which free cash flow covered net income (persistent cash backing)")  # fmt: skip
def fq29_persist(p, c):
    v = _fq29_val(p, c, "pers12")
    return np.where(_fq29_val(p, c, "sni12") > 0, v, np.nan).astype(np.float32)
