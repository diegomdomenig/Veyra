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
