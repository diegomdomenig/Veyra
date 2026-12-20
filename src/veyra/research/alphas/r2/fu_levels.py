"""Round-2 alphas from the fu_levels catalogue (docs/alpha_research/ideas/fu_levels.md).

FQ2 ``cbop_true``: operating profit with the working-capital accruals taken out is the part
of profit that arrived in cash; it predicts returns better than accrual-based profit and
absorbs the accrual anomaly (Ball, Gerakos, Linnainmaa, Nikolaev 2016). Report:
docs/alpha_research/reports/fu_levels/FQ2.md.

Timing (decision 15): every quantity is built per company x period end from the XBRL tables
and dated t_Q, the first ``avail`` (filing date + 1 calendar day) of the period's own inputs at
which it can be computed from inputs public by then; its value is the one computed then. Every
other input of the period, every lagged input and every fallback counts only if it was public
by t_Q, so a late first report never moves a row later or changes it afterwards. Laid on the
panel with ``dx._fn_data.lay``: row t shows the latest period whose quantity was public by
the session before t. (Point-in-time fix 2026-12-19, owner-approved: the quantities were dated
by the latest ``avail`` of every input, lagged periods included, so a late input moved a row
later; FQ2, FQ4, FQ16 and FQ46 frames.) Market cap, where used, is the previous close's.
Look-back (decision 12): at most 8 quarters (the change of FQ2 against a year earlier reads
assets 8 quarters back), well inside the 16-quarter cap.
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


def _avc(c: str) -> str:
    """Availability column of frame column ``c`` (``<x>__av``; ``<x>__av__l`` for a lagged
    ``<x>__l`` of ``dx._fn_data.lag_join``)."""
    return f"{c[:-3]}__av__l" if c.endswith("__l") else f"{c}__av"


def _first_known(w: pl.DataFrame, specs: dict) -> pl.DataFrame:
    """Decision-15 dating (point-in-time fix 2026-12-19). ``specs``: name -> (f, own), f(get)
    the quantity's expression with every input read through ``get(col)`` (the column where
    its availability is on or before T, else null) and ``own`` the period's own input columns.
    Adds ``<name>`` and ``<name>__av``: t_Q = the first ``avail`` of an own input at which the
    quantity is finite from inputs public by then, and its value then. Inputs (lagged ones
    included) first public after t_Q never count, so no row moves later or changes later."""
    exprs = []
    for name, (f, own) in specs.items():
        cand = []
        for o in own:
            t = pl.col(_avc(o))

            def get(c: str, t: pl.Expr = t) -> pl.Expr:
                return pl.when(pl.col(_avc(c)) <= t).then(pl.col(c))

            e = f(get)
            cand.append((t, e, e.is_finite().fill_null(False)))
        tq = pl.min_horizontal(*[pl.when(ok).then(t) for t, _, ok in cand])
        val = pl.coalesce(*[pl.when(ok & (t == tq)).then(e) for t, e, ok in cand])
        exprs += [val.alias(name), tq.alias(f"{name}__av")]
    return w.with_columns(exprs)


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

    Dating (decision 15, ``_first_known``): each quantity at the first ``avail`` of its own
    period's inputs at which it can be computed, every input (fallbacks, nz terms, lagged
    values) counting only if public by then; DRT is fixed when first known, and a lagged DRT
    or CBOP / A_lag is that value (point-in-time fix 2026-12-19: dated by the latest ``avail``
    of every input, lags included)."""
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(_FQ2_ITEMS)
    gp, sga, oi, rnd = "gross_profit_ttm", "sga_ttm", "op_income_ttm", "rnd_ttm"
    dr, drc, drn = "deferred_rev", "deferred_rev_cur", "deferred_rev_noncur"
    s1, s2, cfo, ni, dna = "sbc_ttm", "sbc_expense_ttm", "cfo_ttm", "net_income_ttm", "dna_ttm"

    def drt(g):
        return (
            pl.when(g(dr).is_not_null()).then(g(dr))
            .when(g(drc).is_not_null()).then(g(drc) + g(drn).fill_null(0.0))
        )  # fmt: skip

    w = _first_known(w, {"drt": (drt, (dr, drc, drn))})
    w = D.lag_join(w, [*_WC, "drt", "assets"], 4)

    def op(g):
        both = g(gp).is_not_null() & g(sga).is_not_null()
        return (
            pl.when(both).then(g(gp) - g(sga))
            .when(g(oi).is_not_null()).then(g(oi) + g(rnd).fill_null(0.0))
        )  # fmt: skip

    def sbc(g):  # stock pay: the cash-flow add-back, else the note's expense, else 0
        return pl.coalesce(g(s1), g(s2), pl.lit(0.0))

    def cfo_rd(g):
        return g(cfo) + g(rnd).fill_null(0.0)

    def a_lag(g):
        return pl.when(g("assets__l") > 0).then(g("assets__l"))

    def a_avg(g):
        x = pl.when(g("assets__l") > 0).then((g("assets") + g("assets__l")) / 2)
        x = x.otherwise(g("assets"))
        return pl.when(x > 0).then(x)

    def acc(g, with_dr: bool = True):
        t, n = {}, []
        for x in [*_WC, "drt"]:
            used = g(x).is_not_null() & g(f"{x}__l").is_not_null()
            if x == "drt":
                used = used & ~D.straddles("end_l", "end", _ASC606)
            else:
                n.append(used.cast(pl.Int32))
            t[x] = pl.when(used).then(g(x) - g(f"{x}__l")).otherwise(0.0)
        a = -t["receivables"] - t["inventory"] + t["payables"]
        if with_dr:
            a = a + t["drt"]
        return pl.when(op(g).is_not_null() & (sum(n) >= 1)).then(a)

    def cbop(g, with_dr: bool = True):
        return op(g) + acc(g, with_dr)

    OP = (gp, sga, oi, rnd)
    CB = (*OP, *_WC, "drt")
    SBC = (s1, s2)
    specs = {
        "cbop_al": (lambda g: cbop(g) / a_lag(g), CB),
        "cbop_nodr_al": (lambda g: cbop(g, False) / a_lag(g), (*OP, *_WC)),
        "cbop_sbc_al": (lambda g: (cbop(g) - sbc(g)) / a_lag(g), (*CB, *SBC)),
        "cbop_aavg": (lambda g: cbop(g) / a_avg(g), (*CB, "assets")),
        "op_al": (lambda g: op(g) / a_lag(g), OP),
        "acc_al": (lambda g: acc(g) / a_lag(g), CB),
        "cfo_al": (lambda g: cfo_rd(g) / a_lag(g), (cfo, rnd)),
        # OP less total accruals from the cash-flow statement (net income - CFO)
        "cfacc_al": (lambda g: (op(g) + g(cfo) - g(ni)) / a_lag(g), (*OP, cfo, ni)),
        "cfo_sbc_al": (lambda g: (cfo_rd(g) - sbc(g)) / a_lag(g), (cfo, rnd, *SBC)),
        # working-capital accruals read from the cash-flow statement: CFO - net income less
        # its two large non-cash add-backs (D&A, stock pay); needs D&A tagged
        "wccf_al": (
            lambda g: (g(cfo) - g(ni) - g(dna) - sbc(g)) / a_lag(g), (cfo, ni, dna, *SBC)
        ),
        "cfwc_al": (
            lambda g: (op(g) + g(cfo) - g(ni) - g(dna) - sbc(g)) / a_lag(g),
            (*OP, cfo, ni, dna, *SBC),
        ),
        "cfo0_al": (lambda g: g(cfo) / a_lag(g), (cfo,)),
        "cfo_aavg": (lambda g: cfo_rd(g) / a_avg(g), (cfo, rnd, "assets")),
        # cash paid for acquisitions over the year / assets a year earlier (0 if untagged:
        # the item is tagged only when non-zero)
        "acq_al": (
            lambda g: g("acquisitions_ttm").fill_null(0.0) / a_lag(g),
            ("assets", "acquisitions_ttm"),
        ),
        "cbop": (cbop, CB),
    }  # fmt: skip
    w = _first_known(w, specs)
    out = w.select("cik", "end", *[c for q in specs for c in (q, f"{q}__av")])
    # the same firm's CBOP / A_lag four quarters earlier (assets 8 quarters back), as known
    # when the current one was
    out = D.lag_join(out, ["cbop_al"], 4)
    chg = {"cbop_chg": (lambda g: g("cbop_al") - g("cbop_al__l"), ("cbop_al",))}
    return _first_known(out, chg).drop("end_l", "cbop_al__l", "cbop_al__av__l")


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
# Same timing as FQ2 (decision 15, ``_first_known``; point-in-time fix 2026-12-19): each
# quantity dated at the first ``avail`` of its own inputs at which it can be computed, later
# inputs not counted; laid with ``dx._fn_data.lay``; market cap is the previous close's. Look-back: at most 4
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
      where ``cfo_ttm`` is present; ``b_gp_tag`` keeps ``b_gp`` where SBC was a real value.
    - Burden B = SBC / GP for GP > 0; where GP is missing, SBC / (0.4 x revenue) for
      revenue > 0; missing for GP <= 0. Ratios are clipped at 2.

    Dating (decision 15, ``_first_known``): each quantity at the first ``avail`` of its own
    period's inputs at which it can be computed, every input (fallbacks, lagged values)
    counting only if public by then; a lagged burden is the value fixed when it was first
    known (point-in-time fix 2026-12-19: dated by the latest ``avail`` of every input).
    """
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(_FQ4_ITEMS)
    gp, rev, cfo, oi = "gross_profit_ttm", "revenue_ttm", "cfo_ttm", "op_income_ttm"
    s1, s2 = "sbc_ttm", "sbc_expense_ttm"

    def sbc(g):
        return (
            pl.when(g(s1).is_not_null()).then(g(s1))
            .when(g(s2).is_not_null()).then(g(s2))
            .when(g(cfo).is_not_null()).then(pl.lit(0.0))
        )  # fmt: skip

    def gpd(g):  # the catalogue's denominator: GP if present (positive only), else 0.4 x revenue
        return (
            pl.when(g(gp).is_not_null()).then(pl.when(g(gp) > 0).then(g(gp)))
            .when(g(rev) > 0).then(0.4 * g(rev))
        )  # fmt: skip

    def ratio(num: pl.Expr, den: pl.Expr) -> pl.Expr:
        return pl.when(den > 0).then(pl.min_horizontal(num / den, pl.lit(_FQ4_CAP)))

    def pos_a(g):
        return pl.when(g("assets") > 0).then(g("assets"))

    SBC = (s1, s2, cfo)
    w = _first_known(w, {"b_gp": (lambda g: ratio(sbc(g), gpd(g)), (*SBC, gp, rev))})
    w = D.lag_join(w, ["b_gp", rev], 4)
    specs = {
        "b_rev": (lambda g: ratio(sbc(g), g(rev)), (*SBC, rev)),
        "b_cfo": (lambda g: ratio(sbc(g), g(cfo)), SBC),
        # "adjusted" operating income: stock pay added back
        "b_adj": (lambda g: ratio(sbc(g), g(oi) + sbc(g)), (*SBC, oi)),
        "b_chg": (lambda g: g("b_gp") - g("b_gp__l"), ("b_gp",)),
        "sbc_usd": (sbc, SBC),
        "gp_a": (lambda g: g(gp) / pos_a(g), (gp, "assets")),
        "cfo_a": (lambda g: g(cfo) / pos_a(g), (cfo, "assets")),
        "rev_g": (
            lambda g: pl.when((g(rev) > 0) & (g(f"{rev}__l") > 0))
            .then((g(rev) / g(f"{rev}__l")).log()),
            (rev,),
        ),
    }  # fmt: skip
    w = _first_known(w, specs)
    bav = pl.col("b_gp__av")
    tagged = (pl.col(f"{s1}__av") <= bav) | (pl.col(f"{s2}__av") <= bav)  # SBC tagged by then
    out = w.select(
        "cik", "end",
        "b_gp", "b_gp__av",
        pl.when(tagged.fill_null(False)).then(pl.col("b_gp")).alias("b_gp_tag"),
        bav.alias("b_gp_tag__av"),
        *[c for q in specs for c in (q, f"{q}__av")],
        # inputs of the style residual (__style): book, sales, earnings, sales growth
        pl.col("equity").alias("eq"), pl.col("equity__av").alias("eq__av"),
        pl.col(rev).alias("rev"), pl.col(f"{rev}__av").alias("rev__av"),
        pl.col("net_income_ttm").alias("ni"), pl.col("net_income_ttm__av").alias("ni__av"),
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
# Timing (decision 15): every quantity of one (cik, period end) row shares one availability,
# t_Q = the later ``avail`` (filing date + 1 calendar day) of the period's operating income and
# assets (both needed), so all FQ16 quantities on a session show the same period; every other
# input, and the lagged assets, counts only if public by t_Q (point-in-time fix 2026-12-19: the
# row was dated by the latest ``avail`` of every input it had, lags included). Input rows whose period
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
    # t_Q: operating income and assets both public (point-in-time fix 2026-12-19)
    tq = pl.max_horizontal("op_income_ttm__av", "assets__av")
    w = w.with_columns(
        pl.when(pl.col("op_income_ttm").is_not_null() & pl.col("assets").is_not_null())
        .then(tq).alias("tq")
    )  # fmt: skip

    def v(c: str) -> pl.Expr:  # the period's (or lagged) value if public by t_Q
        return pl.when(pl.col(_avc(c)) <= pl.col("tq")).then(pl.col(c))

    has_l = v("assets__l") > 0
    a_avg = pl.when(has_l).then((pl.col("assets") + v("assets__l")) / 2).otherwise(pl.col("assets"))
    w = w.with_columns(
        pl.when(a_avg > 0).then(a_avg).alias("a_avg"),
        pl.coalesce(v("sbc_ttm"), v("sbc_expense_ttm"), pl.lit(0.0)).alias("sbc"),
    )
    ok = pl.col("tq").is_not_null() & pl.col("a_avg").is_not_null()
    a = pl.col("a_avg")
    return w.select(
        "cik", "end",
        pl.when(ok).then(pl.col("tq")).alias("av"),
        (pl.col("op_income_ttm") / a).alias("oi_a"),
        (v("rnd_ttm").fill_null(0.0) / a).alias("rd_a"),
        (v("gross_profit_ttm") / a).alias("gp_a"),
        (pl.col("sbc") / a).alias("sbc_a"),
        (v("cfo_ttm") / a).alias("cfo_a"),
        (v("revenue_ttm") / a).alias("rev_a"),
        v("rnd_ttm").is_not_null().cast(pl.Float64).alias("rd_tag"),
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


# --------------------------------------------------------------------------- FQ46 intangible_adj_bp
# Book equity leaves out the research and organisation capital built through expensed spending
# and includes goodwill paid in acquisitions; as intangibles grew, book-to-price stopped
# measuring cheapness. Correcting book value should restore the value effect (Eisfeldt, Kim,
# Papanikolaou 2022; Peters and Taylor 2017). Report:
# docs/alpha_research/reports/fu_levels/FQ46.md.
# Timing (decision 15): one row per (cik, period end) with equity tagged, dated t_Q = the
# equity's ``avail``. That period's goodwill and intangibles, a quarter's R&D or SG&A (and a
# lagged goodwill) count only if public by t_Q, as in FQ29, so a late first report never moves
# a row later (point-in-time fix 2026-12-19: t_Q was the latest ``avail`` of equity, goodwill
# and intangibles, so a goodwill or intangibles value first reported later moved it). Input rows whose period end is less than 10 days before their ``avail``
# are dropped (as FQ16). Market cap is the previous close's.
# Look-back (decision 12): capital stocks by perpetual inventory over at most 16 quarters,
# K = sum_k 0.95^k flow[-k] (20% a year), with no start value from before the window (the
# catalogue's start at the first quarter with data would read the whole history). At each
# session a score uses the longest window (16, 15, 14 or 13 quarters) whose oldest input's
# ``avail`` is at most 1,440 calendar days old, else NaN.

_FQ46_ITEMS = [
    "equity", "goodwill", "intangibles", "rnd_q", "rnd_ttm", "sga_q", "sga_ttm",
    "gross_profit_q", "op_income_q",
]  # fmt: skip
_FQ46_FLOWS = ("rnd", "sga", "sgax")
_FQ46_DEP = 0.95  # quarterly survival of a capital stock: 0.95^4 = 0.81, 20% a year
_FQ46_VERS = {16: (16, 15, 14, 13), 8: (8,)}  # windows laid per nominal window
_FQ46_MAX_AGE = 1440  # calendar days, oldest input avail to session (< 1,008 sessions)
_FQ46_GW_LAGS = 3  # __gwff: goodwill carried from up to 3 quarters back


def _fq46_frame() -> pl.DataFrame:
    """One row per (cik, period end) with equity tagged: ``av`` (t_Q), ``eq``, ``gw``
    (nz(goodwill) of the period), ``gwff`` (goodwill of the period, else the latest of the
    3 quarters before public by t_Q, else 0), ``intg`` (nz(intangibles)) and, per window V
    (quarters k = 0..V-1), the capital stocks ``<f>V`` = sum 0.95^k flow_k of:

    - ``rnd``: R&D, ``rnd_q``, else ``rnd_ttm`` / 4 (firms that report R&D only annually);
    - ``sga``: SG&A, ``sga_q``, else ``sga_ttm`` / 4;
    - ``sgax``: ``sga``, else gross profit - operating income - nz(R&D) of the quarter where
      positive (an implied SG&A for firms that do not use the single SG&A tag).

    Flows are floored at 0. A quarter whose flow is missing or not public by t_Q repeats the
    previous (older) quarter's flow inside the window, and counts 0 before the first one
    (the catalogue's rule). ``<f>iV``: the start value the window leaves out, extrapolated
    from inside it: 0.95^V x 4 x (mean flow of the window's oldest 4 quarters) / 0.30 (the
    catalogue's steady state, growth 10% + depreciation 20%). ``oldV``: the earliest
    ``avail`` of any input the window's stocks read (t_Q if none)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FQ46_ITEMS).filter(
        (pl.col("avail") - pl.col("end")).dt.total_days() >= _FQ16_MIN_LAG
    )
    w = None
    for it in _FQ46_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    w = w.sort("cik", "end")
    rq, rt, sq, st = "rnd_q", "rnd_ttm", "sga_q", "sga_ttm"
    gp, oi = "gross_profit_q", "op_income_q"

    def first(a: tuple[pl.Expr, pl.Expr], b: tuple[pl.Expr, pl.Expr], name: str) -> list:
        """Of two candidate (value, avail) pairs, the one available first (``a`` on ties), so
        that a candidate published later never displaces one already known."""
        use_a = a[0].is_not_null() & (b[0].is_null() | (a[1] <= b[1]))
        return [
            pl.when(use_a).then(a[0]).otherwise(b[0]).alias(name),
            pl.when(use_a).then(a[1]).otherwise(b[1]).alias(f"{name}__av"),
        ]

    def item(c: str, scale: float = 1.0) -> tuple[pl.Expr, pl.Expr]:
        return pl.col(c) / scale, pl.col(f"{c}__av")

    # implied SG&A: gross profit - operating income - R&D (R&D only if public by then)
    imp_av = _mx(f"{gp}__av", f"{oi}__av")
    rd_in = pl.when(pl.col(f"{rq}__av") <= imp_av).then(pl.col(rq)).otherwise(0.0)
    imp = pl.col(gp) - pl.col(oi) - rd_in.fill_null(0.0)
    has_imp = pl.col(gp).is_not_null() & pl.col(oi).is_not_null() & (imp > 0)
    w = w.with_columns(
        *first(item(rq), item(rt, 4.0), "rnd"),
        *first(item(sq), item(st, 4.0), "sga"),
        pl.when(has_imp).then(imp).alias("imp"),
        pl.when(has_imp).then(imp_av).alias("imp__av"),
    )
    w = w.with_columns(*first(item("sga"), item("imp"), "sgax"))
    # the oldest input an implied SG&A reads (its R&D may be published before its gross
    # profit): dates the look-back, as ``<f>__av`` does for single-item flows
    use_s = pl.col("sga").is_not_null() & (
        pl.col("imp").is_null() | (pl.col("sga__av") <= pl.col("imp__av"))
    )
    imp_old = pl.min_horizontal(
        f"{gp}__av", f"{oi}__av", pl.when(rd_in.is_not_null() & (rd_in != 0)).then(f"{rq}__av")
    )
    w = w.with_columns(
        pl.when(pl.col("sgax").is_not_null())
        .then(pl.when(use_s).then(pl.col("sga__av")).otherwise(imp_old))
        .alias("sgaxo"),
        pl.col("sgax__av").alias("sgaxo__av"),
    )
    fl = list(_FQ46_FLOWS)
    base = w.select(
        "cik", "end", *fl, *[f"{f}__av" for f in fl], "sgaxo", "sgaxo__av", "goodwill",
        "goodwill__av", pl.col("equity__av").alias("tq"),
    )  # fmt: skip
    out = w.filter(pl.col("equity").is_not_null()).with_columns(
        pl.col("equity__av").alias("tq"),
        *[pl.col(f).alias(f"{f}_0") for f in [*fl, "sgaxo"]],
        *[pl.col(f"{f}__av").alias(f"{f}__av_0") for f in [*fl, "sgaxo"]],
    )
    kmax = max(_FQ46_VERS)
    for k in range(1, kmax):
        cols = [*fl, "sgaxo", "goodwill"] if k <= _FQ46_GW_LAGS else [*fl, "sgaxo"]
        # only quarters public by t_Q are matched (point-in-time fix 2026-12-19: a quarter end
        # first published later could win the nearest match and hide the public one)
        j = D.lag_join(base, cols, k, asof="tq").select(
            "cik", "end",
            *[pl.col(f"{f}__l").alias(f"{f}_{k}") for f in cols],
            *[pl.col(f"{f}__av__l").alias(f"{f}__av_{k}") for f in cols],
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")
    gw0 = pl.when(pl.col("goodwill__av") <= tq).then(pl.col("goodwill"))  # public by t_Q
    intg = pl.when(pl.col("intangibles__av") <= tq).then(pl.col("intangibles"))
    gw_ff = pl.coalesce(
        gw0,
        *[
            pl.when(
                pl.col(f"goodwill_{k}").is_not_null() & (pl.col(f"goodwill__av_{k}") <= tq)
            ).then(pl.col(f"goodwill_{k}"))
            for k in range(1, _FQ46_GW_LAGS + 1)
        ],
        pl.lit(0.0),
    )
    q = [
        pl.col("equity").alias("eq"),
        gw0.fill_null(0.0).alias("gw"),
        gw_ff.alias("gwff"),
        intg.fill_null(0.0).alias("intg"),
    ]
    for vs in _FQ46_VERS.values():
        for v in vs:
            olds = []
            for f in fl:
                car, cav, terms = None, None, []
                vals = {}
                for k in range(v - 1, -1, -1):  # oldest first: a missing quarter repeats it
                    pub = pl.col(f"{f}_{k}").is_not_null() & (pl.col(f"{f}__av_{k}") <= tq)
                    x = pl.when(pub).then(pl.max_horizontal(pl.col(f"{f}_{k}"), pl.lit(0.0)))
                    xa = pl.when(pub).then(
                        pl.col(f"sgaxo_{k}") if f == "sgax" else pl.col(f"{f}__av_{k}")
                    )
                    car = x if car is None else pl.coalesce(x, car)
                    cav = xa if cav is None else pl.coalesce(xa, cav)
                    vals[k] = car
                    terms.append(car.fill_null(0.0) * (_FQ46_DEP**k))
                    olds.append(cav)
                q.append(pl.sum_horizontal(*terms).alias(f"{f}{v}"))
                oldest = [vals[k] for k in range(v - 4, v)]
                q.append(
                    (
                        pl.mean_horizontal(*oldest).fill_null(0.0) * (4.0 / 0.30) * _FQ46_DEP**v
                    ).alias(f"{f}i{v}")
                )
            q.append(pl.min_horizontal(tq, *olds).alias(f"old{v}"))
    return out.select("cik", "end", tq.alias("av"), *q)


def _fq46_raw(p, c: Ctx, q: str) -> np.ndarray:
    """Frame column ``q`` on the panel (``dx._fn_data.lay``: the latest row available by the
    session, NaN where that row lacks ``q``), cached; old-date columns as day numbers."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        fr = _FRAME.get("fq46")
        if fr is None:
            fr = _FRAME["fq46"] = _fq46_frame()
        x = pl.col(q).cast(pl.Int32) if q.startswith("old") else pl.col(q)
        return D.lay(p, fr.select("cik", "end", x.alias("x"), pl.col("av").alias("avail")))[0]

    return c.get(f"r2fq46_lay_{q}", f, double=q.startswith("old"))


def _fq46_stock(p, c: Ctx, col: str, w: int) -> np.ndarray:
    """Capital-stock column ``col`` (``rnd``, ``sga``, ``sgax``, ``rndi``, ``sgai``) of nominal
    window ``w`` on the panel: at each session the longest of the windows ``_FQ46_VERS[w]``
    whose oldest input is at most ``_FQ46_MAX_AGE`` days old, else NaN."""

    def f():
        day = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        out = np.full(p.ret.shape, np.nan, dtype=np.float32)
        for v in sorted(_FQ46_VERS[w]):  # shortest first: a longer window overwrites
            ok = (day - _fq46_raw(p, c, f"old{v}")) <= _FQ46_MAX_AGE
            out = np.where(ok, _fq46_raw(p, c, f"{col}{v}"), out).astype(np.float32)
        return out

    return c.get(f"r2fq46_stk_{col}{w}", f)


def _fq46_mc(c: Ctx) -> np.ndarray:
    """1 / market cap at the previous close (NaN where not positive)."""

    def f():
        mc = ops.delay(c.fund("mcap"), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(mc > 0, 1.0 / mc, np.nan).astype(np.float32)

    return c.get("r2fq46_invmc", f)


def _fq46_book(
    p, c: Ctx, w: int = 16, ogc: float = 0.3, rd: bool = True, gw: str = "gw",
    sga: str = "sga", init: bool = False,
) -> np.ndarray:  # fmt: skip
    """Intangible-adjusted book: equity - goodwill + RDC + ogc x SG&A capital (window ``w``);
    with ``init`` the extrapolated start values are added."""
    b = _fq46_raw(p, c, "eq") - _fq46_raw(p, c, gw)
    if rd:
        b = b + _fq46_stock(p, c, "rnd", w)
        if init:
            b = b + _fq46_stock(p, c, "rndi", w)
    if ogc:
        b = b + ogc * _fq46_stock(p, c, sga, w)
        if init:
            b = b + ogc * _fq46_stock(p, c, "sgai", w)
    return b.astype(np.float32)


def _fq46_ratio(p, c: Ctx, key: str, book, ind: bool = True, exfin: bool = False) -> np.ndarray:
    """``book`` / market cap (previous close), ``ind()``-demeaned unless ``ind`` is False;
    financials (2-digit SIC 60-67) kept unless ``exfin``. Cached under ``key``."""

    def f():
        x = (book() * _fq46_mc(c)).astype(np.float32)
        if exfin:
            sic = c.sic
            x = np.where((sic >= 60) & (sic <= 67), np.nan, x).astype(np.float32)
        return _ind(x, c.sic, c.univ) if ind else x

    return c.get(f"r2fq46_{key}", f)


def _fq46(name: str, desc: str, **kw):
    return alpha(f"r2_fq46_intangible_adj_bp{name}", FAMILY, "FQ46", desc, horizon="6-12m", **kw)


@_fq46("", "Intangible-adjusted book-to-price within industry: ind((equity - goodwill + R&D "
       "capital + 0.3 x SG&A capital) / previous close market cap); capital stocks by perpetual "
       "inventory at 20% a year over at most 16 quarters; financials included")  # fmt: skip
def fq46_main(p, c):
    return _fq46_ratio(p, c, "main", lambda: _fq46_book(p, c))


@_fq46("__paper", "As the main score with 100% of SG&A capitalised (variant b, the paper's "
       "version: SG&A + R&D at 20% a year)")  # fmt: skip
def fq46_paper(p, c):
    return _fq46_ratio(p, c, "paper", lambda: _fq46_book(p, c, ogc=1.0))


@_fq46("__tbe", "Tangible book-to-price within industry: ind((equity - goodwill - other "
       "intangibles) / market cap) (variant c)")  # fmt: skip
def fq46_tbe(p, c):
    return _fq46_ratio(
        p, c, "tbe", lambda: _fq46_raw(p, c, "eq") - _fq46_raw(p, c, "gw") - _fq46_raw(p, c, "intg")
    )


@_fq46("__x", "The main ratio across industries, without ind() (variant d)")
def fq46_x(p, c):
    return _fq46_ratio(p, c, "x", lambda: _fq46_book(p, c), ind=False)


@_fq46("__rdc", "R&D capital only: ind((equity - goodwill + R&D capital) / market cap) "
       "(variant e)")  # fmt: skip
def fq46_rdc(p, c):
    return _fq46_ratio(p, c, "rdc", lambda: _fq46_book(p, c, ogc=0.0))


@_fq46("__ctrl_bp_ind", "Control: plain book-to-price within industry, ind(equity / market "
       "cap), same frame and dating as the main")  # fmt: skip
def fq46_ctrl_bp_ind(p, c):
    return _fq46_ratio(p, c, "bp_ind", lambda: _fq46_raw(p, c, "eq"))


@_fq46("__ctrl_bp", "Control: plain book-to-price across industries, equity / market cap")
def fq46_ctrl_bp(p, c):
    return _fq46_ratio(p, c, "bp", lambda: _fq46_raw(p, c, "eq"), ind=False)


@_fq46("__ctrl_gpa", "Control: gross profitability, TTM gross profit / assets (FQ4's "
       "quantity); ex-financials")  # fmt: skip
def fq46_ctrl_gpa(p, c):
    return _fq4_val(p, c, "gp_a")


@_fq46("__ctrl_mom", "Control: 12-1 momentum, log return over sessions t-252 .. t-22")
def fq46_ctrl_mom(p, c):
    return _fq4_mom(c)


# construction and measurement, planned with the first batch: the 16-quarter cap (8 quarters,
# and the start value the cap leaves out, extrapolated from inside the window), the SG&A tag
# that half the firms do not use, goodwill missing in some quarters, the peer group (rank
# within industry instead of the median), financials, sizing, and what the correction adds
# to plain book-to-price.


def _irank(x: np.ndarray, sic: np.ndarray, univ: np.ndarray) -> np.ndarray:
    """``irank(x)`` of the catalogue: rank within the same 2-digit SIC that session (at least
    8 names), else within the 1-digit SIC group, scaled to (-0.5, 0.5); NaN otherwise."""
    ok = univ & np.isfinite(x) & (sic >= 0)
    s2 = np.where(ok, sic, -1).astype(np.int32)
    out = np.full_like(x, np.nan)
    for g in np.unique(s2[s2 >= 0]):
        m = s2 == g
        big = (m.sum(axis=1) >= 8)[:, None]
        out = np.where(m & big, ops.cs_rank(x, m), out)
    for d in range(10):
        m = ok & (s2 // 10 == d)
        small = ~np.isfinite(out) & m
        if not small.any():
            continue
        big = (m.sum(axis=1) >= 8)[:, None]
        out = np.where(small & big, ops.cs_rank(x, m), out)
    return out.astype(x.dtype)


@_fq46("__q8", "As the main score with the capital stocks over 8 quarters instead of 16")
def fq46_q8(p, c):
    return _fq46_ratio(p, c, "q8", lambda: _fq46_book(p, c, w=8))


@_fq46("__init", "As the main score plus the start values the 16-quarter window leaves out, "
       "extrapolated from inside it (the window's oldest 4 quarters' mean flow x 4 / 0.30, "
       "depreciated over the window); reads no data outside the window")  # fmt: skip
def fq46_init(p, c):
    return _fq46_ratio(p, c, "init", lambda: _fq46_book(p, c, init=True))


@_fq46("__sgax", "As the main score with an implied SG&A (gross profit - operating income - "
       "R&D) for quarters without the SG&A tag")  # fmt: skip
def fq46_sgax(p, c):
    return _fq46_ratio(p, c, "sgax", lambda: _fq46_book(p, c, sga="sgax"))


@_fq46("__gwff", "As the main score with goodwill carried from up to 3 quarters back where the "
       "period's goodwill is not tagged")  # fmt: skip
def fq46_gwff(p, c):
    return _fq46_ratio(p, c, "gwff", lambda: _fq46_book(p, c, gw="gwff"))


@_fq46("__irank", "The main ratio ranked within its 2-digit SIC (1-digit if fewer than 8 "
       "names) instead of minus the industry median")  # fmt: skip
def fq46_irank(p, c):
    def f():
        x = _fq46_ratio(p, c, "x", lambda: _fq46_book(p, c), ind=False)
        return _irank(x, c.sic, c.univ)

    return c.get("r2fq46_irank", f)


@_fq46("__exfin", "As the main score without financials (2-digit SIC 60-67)")
def fq46_exfin(p, c):
    return _fq46_ratio(p, c, "exfin", lambda: _fq46_book(p, c), exfin=True)


@_fq46("__vs", "The main score sized by inverse volatility", scale="vol")
def fq46_vs(p, c):
    return _fq46_ratio(p, c, "main", lambda: _fq46_book(p, c))


@_fq46("__int", "The correction alone: ind((R&D capital + 0.3 x SG&A capital - goodwill) / "
       "market cap)")  # fmt: skip
def fq46_int(p, c):
    def book():
        return (
            _fq46_stock(p, c, "rnd", 16)
            + 0.3 * _fq46_stock(p, c, "sga", 16)
            - _fq46_raw(p, c, "gw")
        )

    return _fq46_ratio(p, c, "int", book)


def _fq46_resid(p, c: Ctx, y: np.ndarray, xs: list[np.ndarray], key: str) -> np.ndarray:
    """Rank of ``y`` less its OLS fit (with intercept) on the ranks of ``xs``, per session
    over universe names with all of them; NaN elsewhere. Cached under ``key``."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        m = c.univ & np.isfinite(y)
        for x in xs:
            m &= np.isfinite(x)
        r = D.cs_resid_multi(ops.cs_rank(y, m), [ops.cs_rank(x, m) for x in xs], m)
        return np.where(m, r, np.nan).astype(np.float32)

    return c.get(f"r2fq46_res_{key}", f)


@_fq46("__xbp", "Rank of the main score less its fit on the rank of plain book-to-price within "
       "industry: what the intangible correction adds")  # fmt: skip
def fq46_xbp(p, c):
    y = fq46_main(p, c)
    x = fq46_ctrl_bp_ind(p, c)
    return _fq46_resid(p, c, y, [x], "xbp")


# second round, after the first results: the main earns 0.37 at h0 against -0.11 for plain
# book-to-price within industry, but it is a value bet with the value tilts: book-to-price
# style +0.57, momentum -0.64 (beta to the momentum book -0.31, R2 0.48; the residual after
# momentum and reversal is 0.80), long side only, the least liquid tercile only (1.11, the
# other two terciles -0.37 and 0.05), rank IC negative (t -2.7). R&D capital alone (0.53) and
# tangible book (0.51) beat the main; SG&A capital lowers it (100%: 0.19). Where does the
# catalogue's predicted strength sit (technology and health care), does the correction add
# anything at equal momentum and profitability, and is it only illiquid names?

_FQ46_TECH = (28, 35, 36, 38, 73, 80)  # drugs, computers, electronics, instruments, software,
# health services: the catalogue's "technology and health care"


def _fq46_tech(c: Ctx) -> np.ndarray:
    return np.isin(c.sic, _FQ46_TECH)


@_fq46("__tech", "The main score within technology and health care (2-digit SIC 28, 35, 36, "
       "38, 73, 80; names outside at 0)", gated=True)  # fmt: skip
def fq46_tech(p, c):
    return ops.gate(fq46_main(p, c), _fq46_tech(c))


@_fq46("__xtech", "The main score outside technology and health care (names inside at 0)",
       gated=True)  # fmt: skip
def fq46_xtech(p, c):
    return ops.gate(fq46_main(p, c), ~_fq46_tech(c))


@_fq46("__ctrl_bp_tech", "Control: plain book-to-price within industry, within technology and "
       "health care only", gated=True)  # fmt: skip
def fq46_ctrl_bp_tech(p, c):
    return ops.gate(fq46_ctrl_bp_ind(p, c), _fq46_tech(c))


@_fq46("__ctrl_bp_xtech", "Control: plain book-to-price within industry, outside technology and "
       "health care only", gated=True)  # fmt: skip
def fq46_ctrl_bp_xtech(p, c):
    return ops.gate(fq46_ctrl_bp_ind(p, c), ~_fq46_tech(c))


@_fq46("__xmom", "Rank of the main score less its fit on the rank of 12-1 momentum: "
       "intangible-adjusted value at equal momentum")  # fmt: skip
def fq46_xmom(p, c):
    return _fq46_resid(p, c, fq46_main(p, c), [_fq4_mom(c)], "xmom")


@_fq46("__xgpa", "Rank of the main score less its fit on the rank of gross profit / assets: "
       "intangible-adjusted value at equal profitability (ex-financials, which lack gross "
       "profit)")  # fmt: skip
def fq46_xgpa(p, c):
    return _fq46_resid(p, c, fq46_main(p, c), [_fq4_val(p, c, "gp_a")], "xgpa")


@_fq46("__xmg", "Rank of the main score less its fit on the ranks of 12-1 momentum and gross "
       "profit / assets")  # fmt: skip
def fq46_xmg(p, c):
    return _fq46_resid(p, c, fq46_main(p, c), [_fq4_mom(c), _fq4_val(p, c, "gp_a")], "xmg")


@_fq46("__trd", "Tangible book plus R&D capital: ind((equity - goodwill - other intangibles + "
       "R&D capital) / market cap): acquired intangibles out, home-grown R&D in")  # fmt: skip
def fq46_trd(p, c):
    def book():
        return (
            _fq46_raw(p, c, "eq") - _fq46_raw(p, c, "gw") - _fq46_raw(p, c, "intg")
            + _fq46_stock(p, c, "rnd", 16)
        )  # fmt: skip

    return _fq46_ratio(p, c, "trd", book)


@_fq46("__small", "The main score in the less liquid half (63-session dollar volume, previous "
       "session) only", gated=True)  # fmt: skip
def fq46_small(p, c):
    return ops.gate(fq46_main(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_fq46("__big", "The main score in the more liquid half (63-session dollar volume, previous "
       "session) only", gated=True)  # fmt: skip
def fq46_big(p, c):
    return ops.gate(fq46_main(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


# third round: the correction carries the edge, not the value bet. The correction alone
# (__int: (R&D capital + 0.3 x SG&A capital - goodwill) / market cap within industry) earns
# 0.88 at h0 (IC t +1.4, long side, anti-value: book-to-price style -0.41), and the main at
# equal plain book-to-price (__xbp) 1.05, nearly style-free (book-to-price -0.11, momentum
# +0.07, R2 to momentum and reversal 0.03) and positive in every era. Which of R&D capital,
# SG&A capital and goodwill carries it (R&D capital to market value: Chan, Lakonishok,
# Sougiannis 2001), and is __xbp a plateau over window, start value, SG&A source and sizing?


@_fq46("__rdcap", "R&D capital yield: ind(R&D capital / market cap), 0 for firms without R&D")
def fq46_rdcap(p, c):
    return _fq46_ratio(p, c, "rdcap", lambda: _fq46_stock(p, c, "rnd", 16))


@_fq46("__ogcap", "SG&A capital yield: ind(SG&A capital / market cap), 0 where SG&A is not "
       "tagged")  # fmt: skip
def fq46_ogcap(p, c):
    return _fq46_ratio(p, c, "ogcap", lambda: _fq46_stock(p, c, "sga", 16))


@_fq46("__gwp", "Goodwill yield, negative: ind(-goodwill / market cap)")
def fq46_gwp(p, c):
    return _fq46_ratio(p, c, "gwp", lambda: -_fq46_raw(p, c, "gw"))


@_fq46("__int_sgax", "__int with the implied SG&A where the SG&A tag is missing")
def fq46_int_sgax(p, c):
    def book():
        return (
            _fq46_stock(p, c, "rnd", 16)
            + 0.3 * _fq46_stock(p, c, "sgax", 16)
            - _fq46_raw(p, c, "gw")
        )

    return _fq46_ratio(p, c, "int_sgax", book)


@_fq46("__xbp_rdc", "R&D-only variant (__rdc) at equal plain book-to-price within industry "
       "(rank residual)")  # fmt: skip
def fq46_xbp_rdc(p, c):
    return _fq46_resid(p, c, fq46_rdc(p, c), [fq46_ctrl_bp_ind(p, c)], "xbp_rdc")


@_fq46("__xbp_q8", "__xbp with 8-quarter capital stocks")
def fq46_xbp_q8(p, c):
    return _fq46_resid(p, c, fq46_q8(p, c), [fq46_ctrl_bp_ind(p, c)], "xbp_q8")


@_fq46("__xbp_init", "__xbp with the extrapolated start values (__init)")
def fq46_xbp_init(p, c):
    return _fq46_resid(p, c, fq46_init(p, c), [fq46_ctrl_bp_ind(p, c)], "xbp_init")


@_fq46("__xbp_sgax", "__xbp with the implied SG&A (__sgax)")
def fq46_xbp_sgax(p, c):
    return _fq46_resid(p, c, fq46_sgax(p, c), [fq46_ctrl_bp_ind(p, c)], "xbp_sgax")


@_fq46("__xbp_x", "Across industries: the main ratio without ind() at equal plain "
       "book-to-price without ind()")  # fmt: skip
def fq46_xbp_x(p, c):
    return _fq46_resid(p, c, fq46_x(p, c), [fq46_ctrl_bp(p, c)], "xbp_x")


@_fq46("__xbp_vs", "__xbp sized by inverse volatility", scale="vol")
def fq46_xbp_vs(p, c):
    return fq46_xbp(p, c)


# robustness of the chosen main (__xbp): its largest name-days are drug developers' jumps
# (MGNX, SRPT, ITCI); is it only SIC 28?


@_fq46("__xbp_x28", "__xbp without drugs and chemicals (2-digit SIC 28; names there at 0)",
       gated=True)  # fmt: skip
def fq46_xbp_x28(p, c):
    return ops.gate(fq46_xbp(p, c), c.sic != 28)


# --------------------------------------------------------------------------- FQ49 owner_earnings_yield
# Earnings yields are distorted by accruals, by stock pay (added back in operating cash flow)
# and by growth capex (a choice). Cash flow after stock pay and maintenance capex, before
# interest, over enterprise value is the yield an acquirer would compute; the SBC-adjusted
# profitability result suggests the same correction may revive value. Report:
# docs/alpha_research/reports/fu_levels/FQ49.md.
# Timing: one row per (cik, period end) with TTM operating cash flow, cash and assets all
# tagged, dated t_Q = the latest ``avail`` of those three: the row exists only once all three
# are public. Every other input of the period (stock pay, capex, D&A, interest, debt,
# short-term investments, leases, pensions and the control items) counts only if it was
# public by t_Q, else it is treated as untagged, so a later-published input never moves a row
# later or changes it afterwards. Input rows whose period end is less than 10 days before
# their ``avail`` are dropped (as FQ16). Market cap is the previous close's.
# Look-back: TTM flows sum the last 4 quarters; the panel rule drops a period 500 days after
# its end, so no input read is older than about 800 days (inside the 1,008-session cap).

_FQ49_ITEMS = [
    "cfo_ttm", "cash", "assets", "sbc_ttm", "sbc_expense_ttm", "capex_ttm", "dna_ttm",
    "interest_expense_ttm", "lt_debt", "debt_current", "st_investments", "op_lease_liab",
    "lease_commitments", "pension_liab", "op_income_ttm", "net_income_ttm", "equity",
]  # fmt: skip
_FQ49_CORE = ("cfo_ttm", "cash", "assets")  # a row exists once all three are public
_FQ49_TAX = date(2018, 1, 1)  # TAU: 0.35 for period ends before, 0.21 from


def _fq49_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the core items tagged, ``av`` (t_Q) and, with
    inputs not public by t_Q treated as untagged (catalogue definitions):

    - SBC = ``sbc_ttm``, else ``sbc_expense_ttm``, else 0;
    - MCAP (maintenance capex) = min(nz(``capex_ttm``), ``dna_ttm``) where D&A is tagged,
      else nz(``capex_ttm``) (capex and D&A floored at 0);
    - INT = nz(``interest_expense_ttm``) x (1 - TAU), interest floored at 0;
    - ``oe`` = CFO - SBC - MCAP + INT (variant a); ``oe_nosbc`` without the SBC charge (c);
      ``oe_fcap`` with full capex (d); ``oe_eq`` = CFO - SBC - MCAP (levered, to equity);
      ``sbc``, ``mcx`` (MCAP), ``gcx`` (capex - MCAP, growth capex);
    - ``nd`` = DEBT - CASHX (DEBT = nz(lt_debt) + nz(debt_current), CASHX = cash +
      nz(st_investments)); ``lease`` = LEASE + nz(pension_liab) (EV_all - EV);
    - controls: ``ebit`` (TTM operating income), ``ni`` (TTM net income), ``eq`` (equity),
      NaN where not tagged by t_Q; ``a`` (assets) and ``cfo`` (TTM CFO), core items."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FQ49_ITEMS).filter(
        (pl.col("avail") - pl.col("end")).dt.total_days() >= _FQ16_MIN_LAG
    )
    w = None
    for it in _FQ49_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    core = pl.all_horizontal(*[pl.col(c).is_not_null() for c in _FQ49_CORE])
    w = w.filter(core).with_columns(_mx(*[f"{c}__av" for c in _FQ49_CORE]).alias("tq"))
    tq = pl.col("tq")

    def v(it: str) -> pl.Expr:  # the period's value of ``it`` if public by t_Q
        return pl.when(pl.col(f"{it}__av") <= tq).then(pl.col(it))

    def pos(x: pl.Expr) -> pl.Expr:
        return pl.max_horizontal(x, pl.lit(0.0))

    zero = pl.lit(0.0)
    sbc = pl.coalesce(v("sbc_ttm"), v("sbc_expense_ttm"), zero)
    capex = pos(pl.coalesce(v("capex_ttm"), zero))
    dna = v("dna_ttm")
    mcx = pl.when(dna.is_not_null()).then(pl.min_horizontal(capex, pos(dna))).otherwise(capex)
    tau = pl.when(pl.col("end") < pl.lit(_FQ49_TAX)).then(0.35).otherwise(0.21)
    intr = pos(pl.coalesce(v("interest_expense_ttm"), zero)) * (1.0 - tau)
    cfo = pl.col("cfo_ttm")
    debt = pl.coalesce(v("lt_debt"), zero) + pl.coalesce(v("debt_current"), zero)
    cashx = pl.col("cash") + pl.coalesce(v("st_investments"), zero)
    lease = pl.coalesce(v("op_lease_liab"), 0.8 * v("lease_commitments"), zero)
    return w.select(
        "cik", "end", tq.alias("av"),
        (cfo - sbc - mcx + intr).alias("oe"),
        (cfo - mcx + intr).alias("oe_nosbc"),
        (cfo - sbc - capex + intr).alias("oe_fcap"),
        (cfo - sbc - mcx).alias("oe_eq"),
        sbc.alias("sbc"),
        mcx.alias("mcx"),
        (capex - mcx).alias("gcx"),
        (debt - cashx).alias("nd"),
        (lease + pl.coalesce(v("pension_liab"), zero)).alias("lease"),
        v("op_income_ttm").alias("ebit"),
        v("net_income_ttm").alias("ni"),
        v("equity").alias("eq"),
        pl.col("assets").alias("a"),
        cfo.alias("cfo"),
    )  # fmt: skip


def _fq49_raw(p, c: Ctx, q: str) -> np.ndarray:
    """Frame column ``q`` on the panel (``dx._fn_data.lay``: the latest row available by the
    session, NaN where that row lacks ``q``), cached."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        fr = _FRAME.get("fq49")
        if fr is None:
            fr = _FRAME["fq49"] = _fq49_frame()
        sel = fr.select("cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail"))
        return D.lay(p, sel)[0]

    return c.get(f"r2fq49_lay_{q}", f)


def _fq49_mc(c: Ctx) -> np.ndarray:
    """Market cap at the previous close (NaN where not positive)."""

    def f():
        mc = ops.delay(c.fund("mcap"), 1)
        return np.where(mc > 0, mc, np.nan).astype(np.float32)

    return c.get("r2fq49_mc", f)


def _fq49_ev(p, c: Ctx, full: bool = False) -> np.ndarray:
    """EV = market cap (previous close) + net debt, floored at 0.1 x market cap; with ``full``
    EV_all (plus leases and pensions)."""

    def f():
        mc = _fq49_mc(c)
        ev = mc + _fq49_raw(p, c, "nd")
        if full:
            ev = ev + _fq49_raw(p, c, "lease")
        return np.maximum(ev, 0.1 * mc).astype(np.float32)

    return c.get(f"r2fq49_ev{int(full)}", f)


def _fq49_ratio(
    p, c: Ctx, key: str, num, den: str = "ev", ind: bool = False, exfin: bool = True
) -> np.ndarray:
    """``num()`` over EV (``den`` "ev"), EV_all ("evall") or market cap ("mc"); financials
    (2-digit SIC 60-67) NaN unless ``exfin`` is False; ``ind()``-demeaned if ``ind``.
    Cached under ``key``."""

    def f():
        d = {"ev": lambda: _fq49_ev(p, c), "evall": lambda: _fq49_ev(p, c, True)}.get(
            den, lambda: _fq49_mc(c)
        )()
        x = (num() / d).astype(np.float32)
        if exfin:
            sic = c.sic
            x = np.where((sic >= 60) & (sic <= 67), np.nan, x).astype(np.float32)
        return _ind(x, c.sic, c.univ) if ind else x

    return c.get(f"r2fq49_{key}", f)


def _fq49(name: str, desc: str, **kw):
    return alpha(f"r2_fq49_owner_earnings_yield{name}", FAMILY, "FQ49", desc, horizon="6-12m", **kw)


@_fq49("", "Owner earnings yield: (TTM operating cash flow - stock pay - maintenance capex "
       "(min of capex and D&A) + after-tax interest expense) / enterprise value at the previous "
       "close; ex-financials (variant a)")  # fmt: skip
def fq49_main(p, c):
    return _fq49_ratio(p, c, "main", lambda: _fq49_raw(p, c, "oe"))


@_fq49("__all", "As the main score over EV_all: enterprise value plus operating leases and "
       "pension liabilities (variant b)")  # fmt: skip
def fq49_all(p, c):
    return _fq49_ratio(p, c, "all", lambda: _fq49_raw(p, c, "oe"), den="evall")


@_fq49("__nosbc", "As the main score without the stock-pay charge (variant c)")
def fq49_nosbc(p, c):
    return _fq49_ratio(p, c, "nosbc", lambda: _fq49_raw(p, c, "oe_nosbc"))


@_fq49("__fcap", "As the main score with full capex instead of maintenance capex: an unlevered "
       "free-cash-flow yield after stock pay (variant d)")  # fmt: skip
def fq49_fcap(p, c):
    return _fq49_ratio(p, c, "fcap", lambda: _fq49_raw(p, c, "oe_fcap"))


@_fq49("__ind", "The main score minus its 2-digit-SIC median that session (variant e)")
def fq49_ind(p, c):
    return _fq49_ratio(p, c, "ind", lambda: _fq49_raw(p, c, "oe"), ind=True)


@_fq49("__ctrl_ebit_ev", "Control: TTM operating income / enterprise value (the old ebit_ev "
       "shape), same frame, EV and dating as the main; ex-financials")  # fmt: skip
def fq49_ctrl_ebit_ev(p, c):
    return _fq49_ratio(p, c, "ebit_ev", lambda: _fq49_raw(p, c, "ebit"))


@_fq49("__ctrl_ep", "Control: TTM net income / previous close market cap (E/P); "
       "ex-financials")  # fmt: skip
def fq49_ctrl_ep(p, c):
    return _fq49_ratio(p, c, "ep", lambda: _fq49_raw(p, c, "ni"), den="mc")


@_fq49("__ctrl_bp_ind", "Control: book-to-price within industry, ind(equity / market cap); "
       "ex-financials")  # fmt: skip
def fq49_ctrl_bp_ind(p, c):
    return _fq49_ratio(p, c, "bp_ind", lambda: _fq49_raw(p, c, "eq"), den="mc", ind=True)


# planned with the first batch: which part of the correction carries it (the stock-pay charge
# at equal unadjusted yield; owner earnings at equal accounting earnings yield), the yield to
# shareholders instead of the firm, and the catalogue's prediction that the stock-pay charge
# matters most in technology.


@_fq49("__eq", "Owner earnings to equity: (TTM operating cash flow - stock pay - maintenance "
       "capex) / previous close market cap (levered; no interest add-back)")  # fmt: skip
def fq49_eq(p, c):
    return _fq49_ratio(p, c, "eq", lambda: _fq49_raw(p, c, "oe_eq"), den="mc")


@_fq49("__xsbc", "Rank of the main score less its fit on the rank of the yield without the "
       "stock-pay charge (__nosbc): what the charge adds")  # fmt: skip
def fq49_xsbc(p, c):
    return _fq46_resid(p, c, fq49_main(p, c), [fq49_nosbc(p, c)], "fq49_xsbc")


@_fq49("__xebit", "Rank of the main score less its fit on the rank of EBIT / EV: owner earnings "
       "at equal accounting earnings yield")  # fmt: skip
def fq49_xebit(p, c):
    return _fq46_resid(p, c, fq49_main(p, c), [fq49_ctrl_ebit_ev(p, c)], "fq49_xebit")


def _fq49_tech(c: Ctx) -> np.ndarray:
    return np.isin(c.sic, _FQ4_TECH)


@_fq49("__tech", "The main score within technology and drugs (2-digit SIC 28, 35, 36, 38, 73; "
       "names outside at 0)", gated=True)  # fmt: skip
def fq49_tech(p, c):
    return ops.gate(fq49_main(p, c), _fq49_tech(c))


@_fq49("__xtech", "The main score outside technology and drugs (names inside at 0)",
       gated=True)  # fmt: skip
def fq49_xtech(p, c):
    return ops.gate(fq49_main(p, c), ~_fq49_tech(c))


@_fq49("__nosbc_tech", "The yield without the stock-pay charge (__nosbc) within technology and "
       "drugs (names outside at 0)", gated=True)  # fmt: skip
def fq49_nosbc_tech(p, c):
    return ops.gate(fq49_nosbc(p, c), _fq49_tech(c))


@_fq49("__nosbc_xtech", "The yield without the stock-pay charge (__nosbc) outside technology "
       "and drugs (names inside at 0)", gated=True)  # fmt: skip
def fq49_nosbc_xtech(p, c):
    return ops.gate(fq49_nosbc(p, c), ~_fq49_tech(c))


# second round, after the first results: the catalogue score is nearly flat (0.14 at h0; plain
# 0.17), a value bet with value's tilts (earnings-yield style +0.67, book-to-price +0.42,
# momentum -0.50, beta to the momentum book -0.40), earning in 2012-14 only (1.03, then -0.07
# and 0.04) and in the least liquid tercile. It still beats the plain yields (EBIT / EV -0.18,
# E/P -0.06, book-to-price within industry -0.13). The stock-pay charge works against it: at
# equal unadjusted yield it earns -0.64 (__xsbc), and dropping it lifts the score (0.23), inside
# technology and outside alike. At equal EBIT / EV the cash and capex correction earns 0.39
# (__xebit). Outside technology the yield earns 0.45, inside -0.01. Next: the correction at
# equal value yields and momentum, without the stock-pay charge, among positive owner
# earnings, by liquidity, and owner earnings as profitability (over assets) instead of value.


@_fq49("__xebit_nosbc", "Rank of the yield without the stock-pay charge (__nosbc) less its fit "
       "on the rank of EBIT / EV")  # fmt: skip
def fq49_xebit_nosbc(p, c):
    return _fq46_resid(p, c, fq49_nosbc(p, c), [fq49_ctrl_ebit_ev(p, c)], "fq49_xebit_nosbc")


@_fq49("__xmom", "Rank of the main score less its fit on the rank of 12-1 momentum")
def fq49_xmom(p, c):
    return _fq46_resid(p, c, fq49_main(p, c), [_fq4_mom(c)], "fq49_xmom")


@_fq49("__xbp", "Rank of the main score less its fit on the rank of book-to-price within "
       "industry (__ctrl_bp_ind)")  # fmt: skip
def fq49_xbp(p, c):
    return _fq46_resid(p, c, fq49_main(p, c), [fq49_ctrl_bp_ind(p, c)], "fq49_xbp")


@_fq49("__xval", "Rank of the main score less its fit on the ranks of EBIT / EV, E/P and "
       "book-to-price within industry: owner earnings beyond the plain value yields")  # fmt: skip
def fq49_xval(p, c):
    xs = [fq49_ctrl_ebit_ev(p, c), fq49_ctrl_ep(p, c), fq49_ctrl_bp_ind(p, c)]
    return _fq46_resid(p, c, fq49_main(p, c), xs, "fq49_xval")


@_fq49("__pos", "The main score among firms with positive owner earnings only (others at 0)",
       gated=True)  # fmt: skip
def fq49_pos(p, c):
    return ops.gate(fq49_main(p, c), _fq49_raw(p, c, "oe") > 0)


@_fq49("__small", "The main score in the less liquid half (63-session dollar volume, previous "
       "session) only", gated=True)  # fmt: skip
def fq49_small(p, c):
    return ops.gate(fq49_main(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_fq49("__big", "The main score in the more liquid half (63-session dollar volume, previous "
       "session) only", gated=True)  # fmt: skip
def fq49_big(p, c):
    return ops.gate(fq49_main(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


@_fq49("__vs", "The main score sized by inverse volatility", scale="vol")
def fq49_vs(p, c):
    return fq49_main(p, c)


def _fq49_per_a(p, c: Ctx, key: str, q: str) -> np.ndarray:
    """Frame quantity ``q`` over the same row's assets (positive only); ex-financials."""

    def f():
        a = _fq49_raw(p, c, "a")
        x = np.where(a > 0, _fq49_raw(p, c, q) / a, np.nan).astype(np.float32)
        sic = c.sic
        return np.where((sic >= 60) & (sic <= 67), np.nan, x).astype(np.float32)

    return c.get(f"r2fq49_{key}", f)


@_fq49("__oe_a", "Owner earnings over assets: (TTM operating cash flow - stock pay - "
       "maintenance capex + after-tax interest) / assets; profitability instead of value")  # fmt: skip
def fq49_oe_a(p, c):
    return _fq49_per_a(p, c, "oe_a", "oe")


@_fq49("__oe_a_nosbc", "As __oe_a without the stock-pay charge")
def fq49_oe_a_nosbc(p, c):
    return _fq49_per_a(p, c, "oe_a_nosbc", "oe_nosbc")


# third round: at equal EBIT / EV the yield without the stock-pay charge earns 0.51 (__xebit_
# nosbc) and the main at equal EBIT / EV, E/P and book-to-price 0.50 (__xval); at equal
# momentum (0.16) or book-to-price (0.17) alone it stays flat, and among positive owner
# earnings it is flat (0.06): what the plain yields miss is the gap between cash and
# accounting earnings. Owner earnings over assets earn 0.41 (0.69 without the charge), but
# that P&L is cash profitability (after FQ2 and FQ29's mains about 0.1 is left). Which part of
# the correction carries it (operating cash flow alone, the capex treatment), and is the
# residual reading a plateau over peer group, EV, sizing, liquidity and technology?


def _fq49_cfo_ev(p, c: Ctx) -> np.ndarray:
    return _fq49_ratio(p, c, "cfo_ev", lambda: _fq49_raw(p, c, "cfo"))


@_fq49("__xval_nosbc", "Rank of the yield without the stock-pay charge (__nosbc) less its fit "
       "on the ranks of EBIT / EV, E/P and book-to-price within industry")  # fmt: skip
def fq49_xval_nosbc(p, c):
    xs = [fq49_ctrl_ebit_ev(p, c), fq49_ctrl_ep(p, c), fq49_ctrl_bp_ind(p, c)]
    return _fq46_resid(p, c, fq49_nosbc(p, c), xs, "fq49_xval_nosbc")


@_fq49("__cfo_xebit", "Rank of TTM operating cash flow / EV less its fit on the rank of EBIT / "
       "EV: the accrual part alone (no stock pay, capex or interest terms)")  # fmt: skip
def fq49_cfo_xebit(p, c):
    return _fq46_resid(p, c, _fq49_cfo_ev(p, c), [fq49_ctrl_ebit_ev(p, c)], "fq49_cfo_xebit")


@_fq49("__xebit_fcap", "Rank of the full-capex yield (__fcap) less its fit on the rank of "
       "EBIT / EV")  # fmt: skip
def fq49_xebit_fcap(p, c):
    return _fq46_resid(p, c, fq49_fcap(p, c), [fq49_ctrl_ebit_ev(p, c)], "fq49_xebit_fcap")


# robustness of the chosen main (__xval_nosbc, 0.65 at h0). __cfo_xebit (0.40) and
# __xebit_fcap (0.35) say operating cash flow carries most of the correction and maintenance
# capex adds a little. Peer group, EV_all, sizing, liquidity halves and technology:


def _fq49_xv(p, c: Ctx, key: str, ind: bool = False, den: str = "ev") -> np.ndarray:
    """Rank of the yield without the stock-pay charge less its fit on the ranks of EBIT, E/P and
    book-to-price within industry; the two yields over ``den`` (EV or EV_all), demeaned within
    industry if ``ind``."""
    sfx = f"{den}{'_ind' if ind else ''}"
    y = _fq49_ratio(p, c, f"nosbc_{sfx}", lambda: _fq49_raw(p, c, "oe_nosbc"), den=den, ind=ind)
    xs = [
        _fq49_ratio(p, c, f"ebit_{sfx}", lambda: _fq49_raw(p, c, "ebit"), den=den, ind=ind),
        _fq49_ratio(p, c, f"ep{'_ind' if ind else ''}", lambda: _fq49_raw(p, c, "ni"), den="mc",
                    ind=ind),
        fq49_ctrl_bp_ind(p, c),
    ]  # fmt: skip
    return _fq46_resid(p, c, y, xs, key)


@_fq49("__xval_nosbc_ind", "__xval_nosbc with the owner earnings, EBIT and E/P yields demeaned "
       "within industry (ind())")  # fmt: skip
def fq49_xval_nosbc_ind(p, c):
    return _fq49_xv(p, c, "fq49_xval_nosbc_ind", ind=True)


@_fq49("__xval_nosbc_all", "__xval_nosbc with the owner earnings and EBIT yields over EV_all "
       "(plus operating leases and pensions)")  # fmt: skip
def fq49_xval_nosbc_all(p, c):
    return _fq49_xv(p, c, "fq49_xval_nosbc_all", den="evall")


@_fq49("__xval_nosbc_vs", "__xval_nosbc sized by inverse volatility", scale="vol")
def fq49_xval_nosbc_vs(p, c):
    return fq49_xval_nosbc(p, c)


@_fq49("__xval_nosbc_small", "__xval_nosbc in the less liquid half (63-session dollar volume, "
       "previous session) only", gated=True)  # fmt: skip
def fq49_xval_nosbc_small(p, c):
    return ops.gate(fq49_xval_nosbc(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_fq49("__xval_nosbc_big", "__xval_nosbc in the more liquid half only", gated=True)
def fq49_xval_nosbc_big(p, c):
    return ops.gate(fq49_xval_nosbc(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


@_fq49("__xval_nosbc_tech", "__xval_nosbc within technology and drugs (2-digit SIC 28, 35, 36, "
       "38, 73; names outside at 0)", gated=True)  # fmt: skip
def fq49_xval_nosbc_tech(p, c):
    return ops.gate(fq49_xval_nosbc(p, c), _fq49_tech(c))


@_fq49("__xval_nosbc_xtech", "__xval_nosbc outside technology and drugs (names inside at 0)",
       gated=True)  # fmt: skip
def fq49_xval_nosbc_xtech(p, c):
    return ops.gate(fq49_xval_nosbc(p, c), ~_fq49_tech(c))


# --------------------------------------------------------------------------- FQ53 multiple_residual_quality
# A firm's multiple should reflect its margins, growth, stability and leverage; the part of the
# multiple these do not explain is mispricing (or an omitted quality), and it reverts
# (Rhodes-Kropf, Robinson, Viswanathan 2005; Bartram and Grinblatt 2018). Report:
# docs/alpha_research/reports/fu_levels/FQ53.md.
# Timing: one frame row per (cik, period end) with TTM revenue, assets and cash all tagged,
# dated t_Q = the latest ``avail`` of those three. Every other input of the period (gross
# profit, operating income, R&D, debt, short-term investments, net income, equity, dividends)
# and every lagged quarter (revenue a year earlier, the quarterly gross margins of FQ23) counts
# only if public by t_Q, so a later-published input never moves a row later (decision 15).
# Input rows whose period end is less than 10 days before their ``avail`` are dropped (FQ16).
# Market cap is the previous close's. Monthly fits on the last session of each month use only
# that session's laid values (fundamentals public by then, EV at the previous close); the
# daily score is the residual with the current EV and the latest fit's coefficients,
# winsorisation bounds and missing-value medians.
# Look-back (decision 12): the gross-margin stability reads up to 16 quarters (12 seasonal
# changes). At each session it uses the longest window (12, 11 or 10 changes) whose oldest
# input's ``avail`` is at most 1,440 calendar days old, else it is missing (then filled with the
# fit's median). Everything else reads at most 4 quarters back.

_FQ53_ITEMS = [
    "revenue_ttm", "assets", "cash", "gross_profit_ttm", "op_income_ttm", "rnd_ttm", "lt_debt",
    "debt_current", "st_investments", "net_income_ttm", "equity", "dividends_paid_ttm",
    "gross_profit_q", "revenue_q",
]  # fmt: skip
_FQ53_CORE = ("revenue_ttm", "assets", "cash")  # a row exists once all three are public
_FQ53_STAB_N = (12, 11, 10)  # FQ23 windows (seasonal changes; >= 6), longest first
_FQ53_MAX_AGE = 1440  # calendar days, oldest stability input to session (< 1,008 sessions)
_FQ53_MIN_FIT = 60  # names a monthly fit needs (and 3 per coefficient)


def _fq53_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the core items tagged, ``av`` (t_Q) and, with inputs
    not public by t_Q treated as untagged:

    - ``rev`` (TTM revenue), ``nd`` = DEBT - CASHX (DEBT = nz(lt_debt) + nz(debt_current),
      CASHX = cash + nz(st_investments)), ``lna`` = ln(assets), ``da`` = DEBT / assets;
    - ``gm`` = TTM gross profit / revenue, ``om`` = TTM operating income / revenue clipped to
      [-1, 1], ``loss`` = 1 if TTM operating income < 0 (NaN where untagged), ``rdr`` =
      nz(TTM R&D) / revenue, ``g`` = revenue / revenue a year earlier - 1 clipped to
      [-0.5, 1.5] (all for revenue > 0);
    - ``stabV``: FQ23's gross-margin instability, the std of gm_q - gm_q[-4] over the V most
      recent quarters (at least 6; V = 12, 11, 10), gm_q = gross_profit_q / revenue_q;
      ``oldV``: the earliest ``avail`` of any input of the quarterly margins it uses;
    - book-based variant: ``roe`` = TTM net income / equity (equity > 0), ``pay`` =
      nz(TTM dividends) / TTM net income clipped to [0, 2] (net income > 0)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FQ53_ITEMS).filter(
        (pl.col("avail") - pl.col("end")).dt.total_days() >= _FQ16_MIN_LAG
    )
    w = None
    for it in _FQ53_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    gmq = pl.when(pl.col("revenue_q") > 0).then(pl.col("gross_profit_q") / pl.col("revenue_q"))
    has = pl.col("gmq").is_not_null()
    w = w.with_columns(gmq.alias("gmq")).with_columns(
        pl.when(has).then(_mx("gross_profit_q__av", "revenue_q__av")).alias("gmq__av"),
        # the earlier of its two inputs (revenue may be dated by the release): dates the
        # look-back, carried as a value with the margin's own availability
        pl.when(has).then(pl.min_horizontal("gross_profit_q__av", "revenue_q__av")).alias("gmqo"),
    )
    w = w.with_columns(pl.col("gmq__av").alias("gmqo__av")).sort("cik", "end")
    base = w.select(
        "cik", "end", "gmq", "gmq__av", "gmqo", "gmqo__av", "revenue_ttm", "revenue_ttm__av"
    )
    core = pl.all_horizontal(*[pl.col(c).is_not_null() for c in _FQ53_CORE])
    out = w.filter(core).with_columns(_mx(*[f"{c}__av" for c in _FQ53_CORE]).alias("tq"))
    nlag = max(_FQ53_STAB_N) + 4
    for k in range(1, nlag):
        j = D.lag_join(base, ["gmq", "gmqo"], k).select(
            "cik",
            "end",
            pl.col("gmq__l").alias(f"gmq_{k}"),
            pl.col("gmq__av__l").alias(f"gmq__av_{k}"),
            pl.col("gmqo__l").alias(f"gmqo_{k}"),
        )
        out = out.join(j, on=["cik", "end"], how="left")
    j = D.lag_join(base, ["revenue_ttm"], 4).select(
        "cik", "end", pl.col("revenue_ttm__l").alias("rev_l4"),
        pl.col("revenue_ttm__av__l").alias("rev_l4__av"),
    )  # fmt: skip
    out = out.join(j, on=["cik", "end"], how="left").with_columns(
        pl.col("gmq").alias("gmq_0"),
        pl.col("gmq__av").alias("gmq__av_0"),
        pl.col("gmqo").alias("gmqo_0"),
    )
    tq = pl.col("tq")

    def v(it: str) -> pl.Expr:  # the period's value of ``it`` if public by t_Q
        return pl.when(pl.col(f"{it}__av") <= tq).then(pl.col(it))

    zero = pl.lit(0.0)
    gms = [pl.when(pl.col(f"gmq__av_{k}") <= tq).then(pl.col(f"gmq_{k}")) for k in range(nlag)]
    stabs = []
    for nv in _FQ53_STAB_N:
        ds = [gms[k] - gms[k + 4] for k in range(nv)]
        n_d = pl.sum_horizontal(*[d.is_not_null().cast(pl.Int32) for d in ds])
        sd = pl.concat_list(ds).list.drop_nulls().list.std()
        stab = pl.when(n_d >= 6).then(sd)
        used = [
            pl.any_horizontal(
                *([ds[k].is_not_null()] if k < nv else []),
                *([ds[k - 4].is_not_null()] if 4 <= k < nv + 4 else []),
            )
            for k in range(nv + 4)
        ]
        old = pl.min_horizontal(
            *[pl.when(used[k]).then(pl.col(f"gmqo_{k}")) for k in range(nv + 4)]
        )
        stabs += [stab.alias(f"stab{nv}"), pl.when(stab.is_not_null()).then(old).alias(f"old{nv}")]
    rev = pl.col("revenue_ttm")
    a = pl.col("assets")
    debt = pl.coalesce(v("lt_debt"), zero) + pl.coalesce(v("debt_current"), zero)
    cashx = pl.col("cash") + pl.coalesce(v("st_investments"), zero)
    revp = rev > 0
    revl = pl.when(pl.col("rev_l4__av") <= tq).then(pl.col("rev_l4"))
    oi, ni, eq = v("op_income_ttm"), v("net_income_ttm"), v("equity")
    rd = pl.max_horizontal(pl.coalesce(v("rnd_ttm"), zero), zero)
    div = pl.max_horizontal(pl.coalesce(v("dividends_paid_ttm"), zero), zero)
    return out.select(
        "cik", "end", tq.alias("av"),
        pl.when(revp).then(rev).alias("rev"),
        (debt - cashx).alias("nd"),
        pl.when(a > 0).then(a.log()).alias("lna"),
        pl.when(a > 0).then(debt / a).alias("da"),
        pl.when(revp).then(v("gross_profit_ttm") / rev).alias("gm"),
        pl.when(revp).then((oi / rev).clip(-1.0, 1.0)).alias("om"),
        pl.when(oi.is_not_null()).then((oi < 0).cast(pl.Float64)).alias("loss"),
        pl.when(revp).then(rd / rev).alias("rdr"),
        pl.when(revp & (revl > 0)).then((rev / revl - 1.0).clip(-0.5, 1.5)).alias("g"),
        *stabs,
        pl.when(eq > 0).then(ni / eq).alias("roe"),
        pl.when(ni > 0).then((div / ni).clip(0.0, 2.0)).alias("pay"),
    )  # fmt: skip


def _fq53_raw(p, c: Ctx, q: str) -> np.ndarray:
    """Frame column ``q`` on the panel (``dx._fn_data.lay``: the latest row available by the
    session, NaN where that row lacks ``q``), cached."""
    return c.get(f"r2fq53_lay_{q}", lambda: _fq53_lay(p, q))


def _fq53_lay(p, q: str) -> np.ndarray:
    """Frame column ``q`` laid on the panel, uncached; ``old*`` dates as day numbers."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq53")
    if fr is None:
        fr = _FRAME["fq53"] = _fq53_frame()
    x = pl.col(q).cast(pl.Int32) if q.startswith("old") else pl.col(q)
    return D.lay(p, fr.select("cik", "end", x.alias("x"), pl.col("av").alias("avail")))[0]


def _fq53_stab(p, c: Ctx) -> np.ndarray:
    """FQ23's gross-margin instability: at each session the longest window (12, 11 or 10
    seasonal changes) whose oldest input is at most 1,440 calendar days old, else NaN. The
    window layers are laid here and not kept."""

    def f():
        day = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        out = np.full(p.ret.shape, np.nan, dtype=np.float32)
        for nv in sorted(_FQ53_STAB_N):  # shortest first: a longer window overwrites
            ok = (day - _fq53_lay(p, f"old{nv}")) <= _FQ53_MAX_AGE
            out = np.where(ok, _fq53_lay(p, f"stab{nv}"), out).astype(np.float32)
        return out

    return c.get("r2fq53_stab", f)


def _fq53_mc(c: Ctx, lag: int = 1) -> np.ndarray:
    """Market cap at the close ``lag`` sessions back (NaN where not positive)."""

    def f():
        mc = ops.delay(c.fund("mcap"), lag)
        return np.where(mc > 0, mc, np.nan).astype(np.float32)

    return c.get(f"r2fq53_mc{lag}", f)


def _fq53_exfin(c: Ctx) -> np.ndarray:
    sic = c.sic
    return (sic >= 0) & ~((sic >= 60) & (sic <= 67))


def _fq53_y(p, c: Ctx, lag: int = 1) -> np.ndarray:
    """ln(EV / TTM revenue), EV = market cap (``lag`` closes back) + net debt, floored at
    0.1 x market cap; ex-financials, revenue > 0."""

    def f():
        mc = _fq53_mc(c, lag)
        ev = np.maximum(mc + _fq53_raw(p, c, "nd"), 0.1 * mc)
        with np.errstate(invalid="ignore", divide="ignore"):
            y = np.log(ev / _fq53_raw(p, c, "rev"))
        return np.where(_fq53_exfin(c), y, np.nan).astype(np.float32)

    return c.get(f"r2fq53_y{lag}", f)


def _fq53_xs(p, c: Ctx) -> list[tuple[np.ndarray, str]]:
    """The catalogue's regressors (variant a), with kind: "c" continuous (winsorised at the
    fit's 1st/99th percentiles), "d" dummy."""
    q = [("gm", "c"), ("om", "c"), ("loss", "d"), ("g", "c"), ("rdr", "c"), ("lna", "c"),
         ("da", "c")]  # fmt: skip
    return [(_fq53_raw(p, c, k), kind) for k, kind in q] + [(_fq53_stab(p, c), "c")]


def _fq53_huber(X: np.ndarray, y: np.ndarray, huber: bool = True) -> np.ndarray:
    """OLS, or Huber M-estimate (k = 1.345 x MAD scale of the residuals) by iteratively
    reweighted least squares."""
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    if not huber:
        return b
    for _ in range(100):
        r = y - X @ b
        s = 1.4826 * np.median(np.abs(r - np.median(r)))
        if not s > 0:
            break
        w = np.sqrt(np.minimum(1.0, 1.345 * s / np.maximum(np.abs(r), 1e-12)))
        b2 = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)[0]
        done = np.max(np.abs(b2 - b)) < 1e-8 * (1.0 + np.max(np.abs(b)))
        b = b2
        if done:
            break
    return b


def _fq53_design(xs: list[np.ndarray], prm: dict) -> np.ndarray:
    """Regressor columns for one cross-section with the fit's medians, bounds and missing
    dummies."""
    cols = []
    for x, (use, kind, med, lo, hi, miss) in zip(xs, prm["x"], strict=True):
        if not use:
            continue
        fin = np.isfinite(x)
        v = np.where(fin, x, med)
        cols.append(np.clip(v, lo, hi) if kind == "c" else v)
        if miss:
            cols.append((~fin).astype(np.float64))
    return np.column_stack(cols) if cols else np.zeros((len(xs[0]) if xs else 0, 0))


def _fq53_fit(y, xs, kinds, sic, m, huber: bool, groups: bool) -> dict | None:
    """One monthly cross-sectional fit over names ``m`` (1-D row arrays): medians, 1st/99th
    percentile bounds and missing dummies per regressor, SIC group intercepts (2-digit with at
    least 8 names, else the 1-digit group, else one pooled group) and the coefficients."""
    idx = np.flatnonzero(m)
    if idx.size < _FQ53_MIN_FIT:
        return None
    yv = y[idx].astype(np.float64)
    xv = [x[idx].astype(np.float64) for x in xs]
    prm: dict = {"x": []}
    for x, kind in zip(xv, kinds, strict=True):
        fin = np.isfinite(x)
        if fin.sum() < 30:
            prm["x"].append((False, kind, 0.0, 0.0, 0.0, False))
            continue
        med = float(np.median(x[fin]))
        lo, hi = np.percentile(x[fin], [1, 99]) if kind == "c" else (0.0, 0.0)
        miss = bool(kind == "c" and 10 <= (~fin).sum() < fin.size)
        prm["x"].append((True, kind, med, float(lo), float(hi), miss))
    gmap = np.full(100, -1, dtype=np.int64)
    if groups:
        s2 = sic[idx].astype(np.int64)
        cnt2 = np.bincount(s2, minlength=100)
        key = np.where(cnt2[s2] >= 8, s2, 100 + s2 // 10)
        cntk = np.bincount(key, minlength=111)
        key = np.where(cntk[key] >= 8, key, 110)
        ks = np.unique(key)
        col = {int(k): i for i, k in enumerate(ks)}
        for s in range(100):  # a code with fewer than 8 names falls back as in the fit
            for k in (s,) if cnt2[s] >= 8 else (100 + s // 10, 110):
                if k in col:
                    gmap[s] = col[k]
                    break
        G = (key[:, None] == ks[None, :]).astype(np.float64)
        ng = ks.size
    else:
        gmap[:] = 0
        G = np.ones((idx.size, 1))
        ng = 1
    X = np.column_stack([G, _fq53_design(xv, prm)])
    if idx.size < 3 * X.shape[1]:
        return None
    b = _fq53_huber(X, yv, huber)
    prm.update(gmap=gmap, bg=b[:ng], bx=b[ng:])
    return prm


def _fq53_apply(y, xs, sic, m, prm: dict) -> tuple[np.ndarray, np.ndarray]:
    """(indices, residuals) of names ``m`` against a fit's parameters."""
    idx = np.flatnonzero(m)
    gi = prm["gmap"][sic[idx].astype(np.int64)]
    idx = idx[gi >= 0]
    gi = gi[gi >= 0]
    X = _fq53_design([x[idx].astype(np.float64) for x in xs], prm)
    fit = prm["bg"][gi] + (X @ prm["bx"] if X.shape[1] else 0.0)
    return idx, y[idx].astype(np.float64) - fit


def _fq53_fits(p, c: Ctx, y, xs, huber: bool = True, groups: bool = True, part=None):
    """The monthly fits: [(row, params)], one per last session of a month with enough names
    (``part``: an extra (T, N) mask, e.g. a size group)."""
    month = p.dates.astype("datetime64[M]")
    rows = np.flatnonzero(np.r_[month[1:] != month[:-1], True])
    sic, univ = c.sic, c.univ
    kinds = [k for _, k in xs]
    arrs = [x for x, _ in xs]
    out = []
    for t in rows:
        m = univ[t] & np.isfinite(y[t]) & (sic[t] >= 0)
        if part is not None:
            m &= part[t]
        prm = _fq53_fit(y[t], [x[t] for x in arrs], kinds, sic[t], m, huber, groups)
        if prm is not None:
            out.append((int(t), prm))
    return out


def _fq53_resid(p, c: Ctx, key: str, y, xs, huber: bool = True, groups: bool = True,
                parts=None) -> np.ndarray:  # fmt: skip
    """-residual of ``y`` on ``xs`` (see ``_fq53_fits``), each session against the fit made
    on the last month-end on or before it (NaN for that month if that fit had too few names:
    an older fit is never carried on); with ``parts`` (list of (T, N) masks) a separate fit
    per part, each name scored by the part it is in that session. Cached under ``key``."""

    def f():
        sic, univ = c.sic, c.univ
        arrs = [x for x, _ in xs]
        month = p.dates.astype("datetime64[M]")
        ends = np.flatnonzero(np.r_[month[1:] != month[:-1], True])
        out = np.full(y.shape, np.nan, dtype=np.float32)
        for part in parts or [None]:
            fits = _fq53_fits(p, c, y, xs, huber, groups, part)
            for t0, prm in fits:
                nxt = ends[ends > t0]
                t1 = int(nxt[0]) if nxt.size else y.shape[0]
                for t in range(t0, t1):
                    m = univ[t] & np.isfinite(y[t]) & (sic[t] >= 0)
                    if part is not None:
                        m &= part[t]
                    if not m.any():
                        continue
                    idx, r = _fq53_apply(y[t], [x[t] for x in arrs], sic[t], m, prm)
                    out[t, idx] = -r
        return out

    return c.get(f"r2fq53_{key}", f)


def _fq53_top(c: Ctx, n: int = 1000) -> np.ndarray:
    """True for the ``n`` largest universe names by market cap at the previous close."""

    def f():
        mc = np.where(c.univ, _fq53_mc(c), np.nan)
        r = np.argsort(np.argsort(-np.nan_to_num(mc, nan=-np.inf), axis=1), axis=1)
        return (r < n) & np.isfinite(mc)

    return c.get(f"r2fq53_top{n}", f)


def _fq53(name: str, desc: str, **kw):
    return alpha(
        f"r2_fq53_multiple_residual_quality{name}", FAMILY, "FQ53", desc, horizon="3-12m", **kw
    )


@_fq53("", "Minus the residual of ln(EV / TTM revenue) from a monthly cross-sectional Huber fit "
       "on gross margin, operating margin, a loss dummy, revenue growth, R&D / revenue, "
       "ln assets, debt / assets, gross-margin instability (FQ23) and 2-digit SIC dummies; "
       "recomputed daily with the current EV and the latest fit; ex-financials (variant a)")  # fmt: skip
def fq53_main(p, c):
    return _fq53_resid(p, c, "main", _fq53_y(p, c), _fq53_xs(p, c))


@_fq53("__ols", "As the main score with a plain OLS fit instead of Huber (variant c)")
def fq53_ols(p, c):
    return _fq53_resid(p, c, "ols", _fq53_y(p, c), _fq53_xs(p, c), huber=False)


@_fq53("__split", "As the main score fitted separately in the 1,000 largest names and the "
       "rest by previous-close market cap (variant d)")  # fmt: skip
def fq53_split(p, c):
    top = _fq53_top(c)
    return _fq53_resid(p, c, "split", _fq53_y(p, c), _fq53_xs(p, c), parts=[top, ~top])


@_fq53("__book", "Minus the residual of ln(market cap / intangible-adjusted book, FQ46's IBE) "
       "from a monthly Huber fit on return on equity, revenue growth, payout and debt / "
       "assets with 2-digit SIC dummies; ex-financials, IBE > 0 (variant b)")  # fmt: skip
def fq53_book(p, c):
    def y():
        ibe = _fq46_book(p, c)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = np.log(_fq53_mc(c) / np.where(ibe > 0, ibe, np.nan))
        return np.where(_fq53_exfin(c), v, np.nan).astype(np.float32)

    xs = [(_fq53_raw(p, c, k), "c") for k in ("roe", "g", "pay", "da")]
    return _fq53_resid(p, c, "book", c.get("r2fq53_ybook", y), xs)


@_fq53("__nodum", "As the main score without the SIC dummies (one intercept; industry left to "
       "the evaluator's neutralisation)")  # fmt: skip
def fq53_nodum(p, c):
    return _fq53_resid(p, c, "nodum", _fq53_y(p, c), _fq53_xs(p, c), groups=False)


@_fq53("__plag21", "Doubt test: the main score with the price input lagged 21 more sessions "
       "(EV at the close 22 sessions back, in the fits and the daily residual)")  # fmt: skip
def fq53_plag21(p, c):
    return _fq53_resid(p, c, "plag21", _fq53_y(p, c, 22), _fq53_xs(p, c))


@_fq53("__ctrl_evs", "Control: minus ln(EV / TTM revenue), the plain multiple; ex-financials")
def fq53_ctrl_evs(p, c):
    return -_fq53_y(p, c)


@_fq53("__big", "The main score in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq53_big(p, c):
    return ops.gate(fq53_main(p, c), _fq53_top(c))


@_fq53("__small", "The main score outside the 1,000 largest names only", gated=True)
def fq53_small(p, c):
    return ops.gate(fq53_main(p, c), ~_fq53_top(c))


# second round, after the first results: the main earns 0.16 at h0 (plain 0.21) against 0.00 for
# the plain multiple (__ctrl_evs), but its P&L is 0.91 the plain multiple's and 0.26 1-month
# reversal's; after 1-month reversal nothing is left (-0.05), and with the price lagged a month
# (__plag21) it earns -0.06: the catalogue's doubt test fires. It lives in ranks 1,001-2,000
# (0.56; the 1,000 largest -0.26), and separate fits by size help (0.30). What does the quality
# adjustment add at equal plain multiple, and beyond reversal and momentum; does it hold with the
# stale price; is the quality-implied multiple itself the signal; other multiples and sector fits.


def _fq53_rev21(c: Ctx) -> np.ndarray:
    """1-month reversal known at t: minus the log return over sessions t-21 .. t-1."""
    return c.get("r2fq53_rev21", lambda: -ops.delay(ops.ts_sum(c.lr, 21, 15), 1))


@_fq53("__xevs", "Rank of the main score less its fit on the rank of the plain multiple "
       "(__ctrl_evs): what the quality adjustment adds at equal EV / revenue")  # fmt: skip
def fq53_xevs(p, c):
    return _fq46_resid(p, c, fq53_main(p, c), [fq53_ctrl_evs(p, c)], "fq53_xevs")


@_fq53("__xvr", "Rank of the main score less its fit on the ranks of the plain multiple, "
       "1-month reversal and 12-1 momentum")  # fmt: skip
def fq53_xvr(p, c):
    xs = [fq53_ctrl_evs(p, c), _fq53_rev21(c), _fq4_mom(c)]
    return _fq46_resid(p, c, fq53_main(p, c), xs, "fq53_xvr")


@_fq53("__plag21_xevs", "Doubt test at equal multiple: rank of __plag21 less its fit on the "
       "rank of the plain multiple at the same lagged price")  # fmt: skip
def fq53_plag21_xevs(p, c):
    return _fq46_resid(p, c, fq53_plag21(p, c), [-_fq53_y(p, c, 22)], "fq53_plag21_xevs")


@_fq53("__qual", "The fitted multiple alone (main fit's quality-implied ln(EV / revenue), "
       "industry intercepts included): quality as the market prices it")  # fmt: skip
def fq53_qual(p, c):
    return c.get("r2fq53_qual", lambda: _fq53_y(p, c) + fq53_main(p, c))


@_fq53("__gp", "As the main score with ln(EV / TTM gross profit) as the multiple (gross profit "
       "> 0)")  # fmt: skip
def fq53_gp(p, c):
    def y():
        gp = _fq53_raw(p, c, "gm") * _fq53_raw(p, c, "rev")
        yy = _fq53_y(p, c) + np.log(_fq53_raw(p, c, "rev")) - np.log(np.where(gp > 0, gp, np.nan))
        return yy.astype(np.float32)

    return _fq53_resid(p, c, "gp", c.get("r2fq53_ygp", y), _fq53_xs(p, c))


_FQ53_SECTORS = ((0, 1), (2,), (3,), (4,), (5,), (7,), (8, 9))  # 1-digit SIC groups, ex-FIN


@_fq53("__sector", "As the main score fitted separately within each 1-digit SIC sector (0-1, "
       "2, 3, 4, 5, 7, 8-9), 2-digit dummies inside: the pricing of margins and growth may "
       "differ by sector")  # fmt: skip
def fq53_sector(p, c):
    d1 = c.sic // 10
    parts = [np.isin(d1, g) for g in _FQ53_SECTORS]
    return _fq53_resid(p, c, "sector", _fq53_y(p, c), _fq53_xs(p, c), parts=parts)


# third round: at equal plain multiple the residual earns 0.28 (__xevs) with the current price
# and 0.03 with the price a month old (__plag21_xevs); after the plain multiple and 1-month
# reversal 0.26 of the main is left, 0.03 of the lagged-price version. The quality-implied
# multiple alone (__qual) earns 0.21 and is a quality bet (P&L -0.89 with the plain multiple).
# Fits by size (0.30) and by sector (0.29) both beat the pooled fit; the book-based form fails
# (-0.06). Does the stale price kill the better fits too, does the price at 15:30 add (the edge
# is fast), and do sector and size fits combine?


def _fq53_y1530(p, c: Ctx) -> np.ndarray:
    """ln(EV / TTM revenue) with market cap at 15:30 of the session (``mcap_1530``)."""

    def f():
        mc = c.mcap_1530
        mc = np.where(mc > 0, mc, np.nan)
        ev = np.maximum(mc + _fq53_raw(p, c, "nd"), 0.1 * mc)
        with np.errstate(invalid="ignore", divide="ignore"):
            y = np.log(ev / _fq53_raw(p, c, "rev"))
        return np.where(_fq53_exfin(c), y, np.nan).astype(np.float32)

    return c.get("r2fq53_y1530", f)


@_fq53("__p1530", "As the main score with EV at 15:30 of the session (market cap from the "
       "15:30 price) in the fits and the daily residual")  # fmt: skip
def fq53_p1530(p, c):
    return _fq53_resid(p, c, "p1530", _fq53_y1530(p, c), _fq53_xs(p, c))


@_fq53("__split_plag21", "Doubt test on __split: separate size fits with the price input lagged "
       "21 more sessions")  # fmt: skip
def fq53_split_plag21(p, c):
    top = _fq53_top(c)
    return _fq53_resid(p, c, "split_plag21", _fq53_y(p, c, 22), _fq53_xs(p, c), parts=[top, ~top])


@_fq53("__sector_plag21", "Doubt test on __sector: sector fits with the price input lagged 21 "
       "more sessions")  # fmt: skip
def fq53_sector_plag21(p, c):
    d1 = c.sic // 10
    parts = [np.isin(d1, g) for g in _FQ53_SECTORS]
    return _fq53_resid(p, c, "sector_plag21", _fq53_y(p, c, 22), _fq53_xs(p, c), parts=parts)


@_fq53("__secsplit", "As the main score fitted separately per 1-digit SIC sector and size half "
       "(1,000 largest by previous-close market cap and the rest)")  # fmt: skip
def fq53_secsplit(p, c):
    d1 = c.sic // 10
    top = _fq53_top(c)
    parts = [np.isin(d1, g) & s for g in _FQ53_SECTORS for s in (top, ~top)]
    return _fq53_resid(p, c, "secsplit", _fq53_y(p, c), _fq53_xs(p, c), parts=parts)


@_fq53("__split_big", "__split in the 1,000 largest names only", gated=True)
def fq53_split_big(p, c):
    return ops.gate(fq53_split(p, c), _fq53_top(c))


@_fq53("__split_small", "__split outside the 1,000 largest names only", gated=True)
def fq53_split_small(p, c):
    return ops.gate(fq53_split(p, c), ~_fq53_top(c))


# fourth round: the edge sits in ranks 1,001-2,000 (__small 0.56, __split_small 0.60; the 1,000
# largest -0.26 and -0.04), and there it survives the plain multiple and 1-month reversal
# (P&L regression: 0.85 left for __split_small). Is that the plain value premium of small
# names, and does the doubt test fire there too?


@_fq53("__ctrl_evs_small", "Control: the plain multiple (__ctrl_evs) outside the 1,000 largest "
       "names only", gated=True)  # fmt: skip
def fq53_ctrl_evs_small(p, c):
    return ops.gate(fq53_ctrl_evs(p, c), ~_fq53_top(c))


@_fq53("__split_plag21_small", "Doubt test on __split_small: __split_plag21 outside the 1,000 "
       "largest names only", gated=True)  # fmt: skip
def fq53_split_plag21_small(p, c):
    return ops.gate(fq53_split_plag21(p, c), ~_fq53_top(c))


@_fq53("__ctrl_rev21_small", "Control: 1-month reversal (minus the log return over t-21 .. t-1) "
       "outside the 1,000 largest names only", gated=True)  # fmt: skip
def fq53_ctrl_rev21_small(p, c):
    return ops.gate(_fq53_rev21(c), ~_fq53_top(c))


# fifth round: in ranks 1,001-2,000 __split_small keeps 0.52 after the small-half plain multiple
# and 1-month reversal, its lagged-price twin 0.14: the current price matters beyond a linear
# 1-month reversal bet. How fast is that part: the price lagged one week instead of a month?


@_fq53("__split_plag5", "Doubt test on __split, one week: separate size fits with the price "
       "input lagged 5 more sessions")  # fmt: skip
def fq53_split_plag5(p, c):
    top = _fq53_top(c)
    return _fq53_resid(p, c, "split_plag5", _fq53_y(p, c, 6), _fq53_xs(p, c), parts=[top, ~top])


@_fq53("__split_plag5_small", "__split_plag5 outside the 1,000 largest names only", gated=True)
def fq53_split_plag5_small(p, c):
    return ops.gate(fq53_split_plag5(p, c), ~_fq53_top(c))


# --------------------------------------------------------------------------- FQ66 value_remeasured_composite
# If value is mismeasured, not dead, a composite of the corrected measures should work where the
# old composite of book, earnings, cash-flow and sales yields did not (Goncalves and Leonard
# 2023). Report: docs/alpha_research/reports/fu_levels/FQ66.md.
# Components (catalogue), each a raw yield ranked within its 2-digit SIC (irank), ex-financials:
# IBE / market cap (FQ46a, FQ46's frame and builder); owner earnings / EV (FQ49a, FQ49's frame);
# (gross profit - stock pay) / EV (FQ50b); margin-normalised operating income / EV (FQ55c);
# covered net payout / market cap (FQ58a); taxable income / market cap (FQ69). FQ50, FQ55, FQ58
# and FQ69 are built here in their minimal catalogue form, as FQ66 components (those theses get
# their own implementations later). EV is FQ49's: market cap at the previous close plus net debt
# laid on FQ49's timing, floored at 0.1 x market cap.
# Timing (decision 15): each new component has its own frame, one row per (cik, period end) with
# its core items tagged, dated t_Q = the latest ``avail`` of those; every other input of the
# period, and every lagged year, counts only if public by t_Q. Input rows whose period end is
# less than 10 days before their ``avail`` are dropped (FQ16). Tax quantities are missing for
# period ends in the TCJA window (2017-12-01 to 2018-12-31).
# Look-back (decision 12): the catalogue's 5-year mean margin runs as its 4-year version (TTM
# margins at lags 0, 4, 8 and 12 quarters: 16 quarters of flows). At each session the score uses
# that median where its oldest input's ``avail`` is at most 1,440 calendar days old, else the
# 3-year median (lags 0, 4, 8) under the same rule, else NaN. FQ46's capital stocks follow
# FQ46's rule; everything else reads at most 4 quarters.

_FQ66_TCJA = (date(2017, 12, 1), date(2018, 12, 31))  # period ends with tax quantities missing
_FQ66_MAX_AGE = 1440  # calendar days, oldest input avail to session (< 1,008 sessions)
_FQ66_NE = {4: (0, 4, 8, 12), 3: (0, 4, 8)}  # margin windows: points -> annual lags used
_FQ66_COMPS = ("ibe", "oey", "gpev", "ney", "npy", "tiy")
_FQ66_NEED = 3  # components a composite needs


def _fq66_wide(items: list[str]) -> pl.DataFrame:
    """``dx._fn_data.wide`` of ``items`` without input rows whose period end is less than 10
    days before their ``avail`` (as FQ16)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(items).filter(
        (pl.col("avail") - pl.col("end")).dt.total_days() >= _FQ16_MIN_LAG
    )
    w = None
    for it in items:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    return w.sort("cik", "end")


def _fq66_pub(it: str) -> pl.Expr:
    """The period's value of ``it`` if public by the row's t_Q (column ``tq``)."""
    return pl.when(pl.col(f"{it}__av") <= pl.col("tq")).then(pl.col(it))


def _fq66_pos(x: pl.Expr) -> pl.Expr:
    return pl.max_horizontal(x, pl.lit(0.0))


def _fq66_gp_frame() -> pl.DataFrame:
    """FQ50b numerator: one row per (cik, period end) with TTM gross profit tagged, t_Q its
    ``avail``; ``gpx`` = gross profit - SBC (SBC = ``sbc_ttm``, else ``sbc_expense_ttm``, else
    0, counted only if public by t_Q), ``gp`` = gross profit."""
    w = _fq66_wide(["gross_profit_ttm", "sbc_ttm", "sbc_expense_ttm"])
    w = w.filter(pl.col("gross_profit_ttm").is_not_null()).with_columns(
        pl.col("gross_profit_ttm__av").alias("tq")
    )
    sbc = pl.coalesce(_fq66_pub("sbc_ttm"), _fq66_pub("sbc_expense_ttm"), pl.lit(0.0))
    gp = pl.col("gross_profit_ttm")
    return w.select("cik", "end", pl.col("tq").alias("av"), (gp - sbc).alias("gpx"), gp.alias("gp"))


def _fq66_np_frame() -> pl.DataFrame:
    """FQ58a numerator: one row per (cik, period end) with TTM operating cash flow tagged, t_Q
    its ``avail``; payment items (tagged only when paid) count 0 when untagged or not public by
    t_Q. PAY = dividends + buybacks; FCF = CFO - capex; ``npy`` = min(PAY, max(FCF - SBC, 0))
    - equity issued; ``npu`` = PAY - equity issued (uncapped, FQ58b)."""
    items = [
        "cfo_ttm", "capex_ttm", "sbc_ttm", "sbc_expense_ttm", "dividends_paid_ttm",
        "buyback_ttm", "equity_issued_ttm",
    ]  # fmt: skip
    w = _fq66_wide(items)
    w = w.filter(pl.col("cfo_ttm").is_not_null()).with_columns(pl.col("cfo_ttm__av").alias("tq"))
    zero = pl.lit(0.0)

    def nz(it: str) -> pl.Expr:
        return _fq66_pos(pl.coalesce(_fq66_pub(it), zero))

    sbc = pl.coalesce(_fq66_pub("sbc_ttm"), _fq66_pub("sbc_expense_ttm"), zero)
    pay = nz("dividends_paid_ttm") + nz("buyback_ttm")
    fcf = pl.col("cfo_ttm") - nz("capex_ttm")
    cov = pl.min_horizontal(pay, _fq66_pos(fcf - sbc))
    iss = nz("equity_issued_ttm")
    return w.select(
        "cik", "end", pl.col("tq").alias("av"), (cov - iss).alias("npy"), (pay - iss).alias("npu")
    )


def _fq66_ti_frame() -> pl.DataFrame:
    """FQ69 numerator: taxable income TI = current tax / TAU, from ``tax_current_ttm``, else
    ``taxes_paid_ttm``: of the two, the one available first (``tax_current_ttm`` on ties), so a
    later-published one never displaces a known value. One row per (cik, period end) with either
    tagged, t_Q the chosen item's ``avail``; ``ti`` NaN for period ends in the TCJA window
    (the row is kept, so an older value does not show through). TAU = 0.35 for period ends
    before 2018, 0.21 from."""
    a, b = "tax_current_ttm", "taxes_paid_ttm"
    w = _fq66_wide([a, b])
    use_a = pl.col(a).is_not_null() & (
        pl.col(b).is_null() | (pl.col(f"{a}__av") <= pl.col(f"{b}__av"))
    )
    val = pl.when(use_a).then(pl.col(a)).otherwise(pl.col(b))
    av = pl.when(use_a).then(pl.col(f"{a}__av")).otherwise(pl.col(f"{b}__av"))
    tau = pl.when(pl.col("end") < pl.lit(_FQ49_TAX)).then(0.35).otherwise(0.21)
    tcja = (pl.col("end") >= pl.lit(_FQ66_TCJA[0])) & (pl.col("end") <= pl.lit(_FQ66_TCJA[1]))
    w = w.filter(pl.col(a).is_not_null() | pl.col(b).is_not_null())
    return w.select(
        "cik", "end", av.alias("av"), pl.when(~tcja).then(val / tau).alias("ti"),
        (val / tau).alias("ti_all"),
    )  # fmt: skip


def _fq66_ne_frame() -> pl.DataFrame:
    """FQ55c numerator: one row per (cik, period end) with TTM revenue and operating income
    tagged, t_Q the later ``avail``; m_k = TTM operating income / TTM revenue (revenue > 0) of
    the period k quarters back (k = 0, 4, 8, 12), counted only if public by t_Q. ``neV`` =
    revenue x median of the margins of window V (V = 4: lags 0-12, at least 3 present; V = 3:
    lags 0-8, all present), revenue > 0; ``oldV``: the earliest ``avail`` of any margin input
    it uses."""
    from veyra.research.alphas.dx import _fn_data as D

    rev, oi = "revenue_ttm", "op_income_ttm"
    w = _fq66_wide([rev, oi])
    has = (pl.col(rev) > 0) & pl.col(oi).is_not_null()
    w = w.with_columns(
        pl.when(has).then(pl.col(oi) / pl.col(rev)).alias("m"),
        pl.when(has).then(_mx(f"{rev}__av", f"{oi}__av")).alias("m__av"),
        pl.when(has).then(pl.min_horizontal(f"{rev}__av", f"{oi}__av")).alias("mo"),
    ).with_columns(pl.col("m__av").alias("mo__av"))
    base = w.select("cik", "end", "m", "m__av", "mo", "mo__av")
    out = w.filter(pl.col(rev).is_not_null() & pl.col(oi).is_not_null()).with_columns(
        _mx(f"{rev}__av", f"{oi}__av").alias("tq"),
        pl.col("m").alias("m_0"),
        pl.col("m__av").alias("m__av_0"),
        pl.col("mo").alias("mo_0"),
    )
    for k in sorted({k for ks in _FQ66_NE.values() for k in ks} - {0}):
        j = D.lag_join(base, ["m", "mo"], k).select(
            "cik", "end",
            pl.col("m__l").alias(f"m_{k}"), pl.col("m__av__l").alias(f"m__av_{k}"),
            pl.col("mo__l").alias(f"mo_{k}"),
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")
    q = []
    for v, ks in _FQ66_NE.items():
        ms = {k: pl.when(pl.col(f"m__av_{k}") <= tq).then(pl.col(f"m_{k}")) for k in ks}
        n = pl.sum_horizontal(*[m.is_not_null().cast(pl.Int32) for m in ms.values()])
        med = pl.concat_list(list(ms.values())).list.drop_nulls().list.median()
        ok = (n >= 3) & (pl.col(rev) > 0)  # V = 3: all three points
        old = pl.min_horizontal(
            *[pl.when(m.is_not_null()).then(pl.col(f"mo_{k}")) for k, m in ms.items()]
        )
        q += [
            pl.when(ok).then(pl.col(rev) * med).alias(f"ne{v}"),
            pl.when(ok).then(old).alias(f"old{v}"),
        ]
    return out.select("cik", "end", tq.alias("av"), *q)


_FQ66_FRAMES = {
    "gp": _fq66_gp_frame,
    "np": _fq66_np_frame,
    "ti": _fq66_ti_frame,
    "ne": _fq66_ne_frame,
}


def _fq66_raw(p, c: Ctx, fr: str, q: str) -> np.ndarray:
    """Column ``q`` of FQ66 frame ``fr`` on the panel (``dx._fn_data.lay``: the latest row
    available by the session, NaN where that row lacks ``q``), cached; ``old*`` as day numbers."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        key = f"fq66{fr}"
        df = _FRAME.get(key)
        if df is None:
            df = _FRAME[key] = _FQ66_FRAMES[fr]()
        x = pl.col(q).cast(pl.Int32) if q.startswith("old") else pl.col(q)
        return D.lay(p, df.select("cik", "end", x.alias("x"), pl.col("av").alias("avail")))[0]

    return c.get(f"r2fq66_lay_{fr}_{q}", f, double=q.startswith("old"))


def _fq66_ne(p, c: Ctx) -> np.ndarray:
    """Margin-normalised operating income: the 4-year median where its oldest input is at most
    ``_FQ66_MAX_AGE`` days old, else the 3-year median under the same rule, else NaN."""

    def f():
        day = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        out = np.full(p.ret.shape, np.nan, dtype=np.float32)
        for v in sorted(_FQ66_NE):  # shortest first: a longer window overwrites
            ok = (day - _fq66_raw(p, c, "ne", f"old{v}")) <= _FQ66_MAX_AGE
            out = np.where(ok, _fq66_raw(p, c, "ne", f"ne{v}"), out).astype(np.float32)
        return out

    return c.get("r2fq66_ne", f)


def _fq66_grank(x: np.ndarray, key: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(rank, group size) of each element of the 1-D ``x`` within its group ``key``: average
    0-based position among equal values, scaled to [-0.5, 0.5] as ``ops.cs_rank``."""
    o = np.lexsort((x, key))
    ks, vs = key[o], x[o]
    n = o.size
    newg = np.r_[True, ks[1:] != ks[:-1]]
    gid = np.cumsum(newg) - 1
    gstart = np.flatnonzero(newg)[gid]
    cnt = np.bincount(gid)[gid]
    pos = np.arange(n) - gstart
    tid = np.cumsum(newg | np.r_[True, vs[1:] != vs[:-1]]) - 1
    avg = (np.bincount(tid, weights=pos) / np.bincount(tid))[tid]
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.where(cnt > 1, avg / (cnt - 1) - 0.5, 0.0)
    rank, size = np.empty(n), np.empty(n, dtype=np.int64)
    rank[o], size[o] = r, cnt
    return rank, size


def _fq66_irank(x: np.ndarray, sic: np.ndarray, univ: np.ndarray, block: int = 256) -> np.ndarray:
    """``_irank`` (FQ46) by one sort per block of sessions instead of one full-panel rank per
    SIC code: rank within the same 2-digit SIC that session (at least 8 names), else within the
    1-digit SIC group (at least 8), scaled to (-0.5, 0.5); NaN otherwise."""
    out = np.full(x.shape, np.nan, dtype=np.float32)
    for t0 in range(0, x.shape[0], block):
        xb, sb = x[t0 : t0 + block], sic[t0 : t0 + block].astype(np.int64)
        ok = univ[t0 : t0 + block] & np.isfinite(xb) & (sb >= 0)
        r, j = np.nonzero(ok)
        if r.size == 0:
            continue
        v, s2 = xb[r, j].astype(np.float64), sb[r, j]
        r2, n2 = _fq66_grank(v, r * 1000 + s2)
        r1, n1 = _fq66_grank(v, r * 1000 + 100 + s2 // 10)
        val = np.where(n2 >= 8, r2, np.where(n1 >= 8, r1, np.nan))
        out[t0 + r, j] = val
    return out


class _Fq66Lean:
    """A view of a context that computes what is not cached yet without caching it, so a
    component's intermediate grids (FQ46's capital-stock layers, laid frame columns) are freed
    once the component is built; arrays already cached (shared panels, seeded inputs) are
    read as usual."""

    def __init__(self, c: Ctx):
        self._c = c

    def __getattr__(self, name):
        return getattr(self._c, name)

    def get(self, key: str, fn, double: bool = False) -> np.ndarray:
        if key in self._c.cached_keys():
            return self._c.get(key, fn, double)
        v = fn()
        if not double and isinstance(v, np.ndarray) and v.dtype == np.float64:
            return v.astype(np.float32)
        return v


def _fq66_comp(p, c: Ctx, k: str) -> np.ndarray:
    """Component yield ``k`` (raw, before ranking), NaN for financials and unknown SIC; built
    on a lean view of the context (nothing cached)."""
    c = _Fq66Lean(c)
    with np.errstate(invalid="ignore", divide="ignore"):
        if k == "ibe":
            x = _fq46_book(p, c) * _fq46_mc(c)
        elif k == "oey":
            x = _fq49_raw(p, c, "oe") / _fq49_ev(p, c)
        elif k == "gpev":
            x = _fq66_raw(p, c, "gp", "gpx") / _fq49_ev(p, c)
        elif k == "ney":
            x = _fq66_ne(p, c) / _fq49_ev(p, c)
        elif k == "npy":
            x = _fq66_raw(p, c, "np", "npy") / _fq49_mc(c)
        elif k == "tiy":
            x = np.clip(_fq66_raw(p, c, "ti", "ti") / _fq49_mc(c), -0.2, 0.5)
        else:
            raise KeyError(k)
    return np.where(_fq53_exfin(c), x, np.nan).astype(np.float32)


def _fq66_rank_of(x: np.ndarray, c: Ctx, how: str) -> np.ndarray:
    """``x`` ranked within industry (``how`` "i": irank) or across the ex-financial universe
    ("x": xrank), scaled to (-0.5, 0.5)."""
    if how == "i":
        return _fq66_irank(x, c.sic, c.univ)
    return ops.cs_rank(x, c.univ & _fq53_exfin(c)).astype(np.float32)


def _fq66_rank(p, c: Ctx, k: str, how: str = "i") -> np.ndarray:
    """Component ``k`` ranked (``_fq66_rank_of``), cached."""
    return c.get(f"r2fq66_r{how}_{k}", lambda: _fq66_rank_of(_fq66_comp(p, c, k), c, how))


def _fq66_mean(rs, need: int = _FQ66_NEED) -> np.ndarray:
    """Mean of the available ranks (an iterable, consumed one at a time), NaN where fewer than
    ``need`` are present."""
    n = s = None
    for r in rs:
        fin = np.isfinite(r)
        if n is None:
            n = np.zeros(r.shape, dtype=np.int8)
            s = np.zeros(r.shape, dtype=np.float32)
        n += fin
        s += np.where(fin, r, 0.0).astype(np.float32)
        del r, fin
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n >= need, s / n, np.nan).astype(np.float32)


def _fq66_composite(p, c: Ctx, how: str = "i", drop: str = "") -> np.ndarray:
    """Equal-weight composite of the components' ranks (``how``), without ``drop``; component
    ranks already cached are reused, the others are built one at a time and not kept."""
    ks = [k for k in _FQ66_COMPS if k != drop]

    def rank(k):
        key = f"r2fq66_r{how}_{k}"
        if key in c.cached_keys():
            return c.get(key, lambda: None)
        return _fq66_rank_of(_fq66_comp(p, c, k), c, how)

    return c.get(f"r2fq66_comp_{how}_{drop}", lambda: _fq66_mean(rank(k) for k in ks))


def _fq66_old(p, c: Ctx) -> np.ndarray:
    """The old ``value_composite`` rebuilt like for like: mean irank of book / price, TTM
    earnings / price, TTM operating cash flow / price, TTM sales / price (FQ49's and FQ53's
    frames) and TTM operating income / EV (FQ49's), at least 3 of 5, ex-financials."""

    def f():
        cl = _Fq66Lean(c)
        ex = _fq53_exfin(c)

        def part(num: str, src: str, den: str):
            raw = _fq53_raw(p, cl, num) if src == "fq53" else _fq49_raw(p, cl, num)
            d = _fq49_ev(p, cl) if den == "ev" else _fq49_mc(cl)
            with np.errstate(invalid="ignore", divide="ignore"):
                x = np.where(ex, raw / d, np.nan).astype(np.float32)
            return _fq66_irank(x, c.sic, c.univ)

        specs = [("eq", "fq49", "mc"), ("ni", "fq49", "mc"), ("cfo", "fq49", "mc"),
                 ("rev", "fq53", "mc"), ("ebit", "fq49", "ev")]  # fmt: skip
        return _fq66_mean(part(*s) for s in specs)

    return c.get("r2fq66_old", f)


def _fq66(name: str, desc: str, **kw):
    return alpha(
        f"r2_fq66_value_remeasured_composite{name}", FAMILY, "FQ66", desc, horizon="6-12m", **kw
    )


@_fq66("", "Corrected value composite: mean of the within-industry ranks of intangible-adjusted "
       "book / price (FQ46a), owner earnings / EV (FQ49a), (gross profit - stock pay) / EV "
       "(FQ50b), margin-normalised operating income / EV (FQ55c), covered net payout yield "
       "(FQ58a) and taxable income yield (FQ69), at least 3 present; ex-financials (variant a)")  # fmt: skip
def fq66_main(p, c):
    return _fq66_composite(p, c)


@_fq66("__xr", "As the main score with each component ranked across the universe (xrank) "
       "instead of within industry (variant c)")  # fmt: skip
def fq66_xr(p, c):
    return _fq66_composite(p, c, how="x")


@_fq66("__ctrl_old", "Control: the old value_composite rebuilt like for like: mean "
       "within-industry rank of book / price, earnings / price, operating cash flow / price, "
       "sales / price and EBIT / EV, at least 3 of 5, previous close; ex-financials")  # fmt: skip
def fq66_ctrl_old(p, c):
    return _fq66_old(p, c)


# components alone, as controls of the composite (FQ66 components, not those theses' mains)


@_fq66("__ctrl_ibe", "Control (FQ66 component, FQ46a): within-industry rank of "
       "intangible-adjusted book / market cap; ex-financials")  # fmt: skip
def fq66_ctrl_ibe(p, c):
    return _fq66_rank(p, c, "ibe")


@_fq66("__ctrl_oey", "Control (FQ66 component, FQ49a): within-industry rank of owner earnings "
       "/ EV; ex-financials")  # fmt: skip
def fq66_ctrl_oey(p, c):
    return _fq66_rank(p, c, "oey")


@_fq66("__ctrl_gpev", "Control (FQ66 component, FQ50b): within-industry rank of (TTM gross "
       "profit - stock pay) / EV; ex-financials")  # fmt: skip
def fq66_ctrl_gpev(p, c):
    return _fq66_rank(p, c, "gpev")


@_fq66("__ctrl_ney", "Control (FQ66 component, FQ55c): within-industry rank of TTM revenue x "
       "median TTM operating margin over the last 4 fiscal years (3 if the oldest is past the "
       "cap) / EV; ex-financials")  # fmt: skip
def fq66_ctrl_ney(p, c):
    return _fq66_rank(p, c, "ney")


@_fq66("__ctrl_npy", "Control (FQ66 component, FQ58a): within-industry rank of (dividends + "
       "buybacks capped at free cash flow after stock pay - equity issued) / market cap; "
       "ex-financials")  # fmt: skip
def fq66_ctrl_npy(p, c):
    return _fq66_rank(p, c, "npy")


@_fq66("__ctrl_tiy", "Control (FQ66 component, FQ69): within-industry rank of taxable income "
       "(current tax, else cash taxes, over the statutory rate) / market cap, clipped to "
       "[-0.2, 0.5], missing in the TCJA window; ex-financials")  # fmt: skip
def fq66_ctrl_tiy(p, c):
    return _fq66_rank(p, c, "tiy")


# leave-one-out (variant b): which component carries the composite


@_fq66("__drop_ibe", "As the main score without intangible-adjusted book / price")
def fq66_drop_ibe(p, c):
    return _fq66_composite(p, c, drop="ibe")


@_fq66("__drop_oey", "As the main score without owner earnings / EV")
def fq66_drop_oey(p, c):
    return _fq66_composite(p, c, drop="oey")


@_fq66("__drop_gpev", "As the main score without (gross profit - stock pay) / EV")
def fq66_drop_gpev(p, c):
    return _fq66_composite(p, c, drop="gpev")


@_fq66("__drop_ney", "As the main score without margin-normalised operating income / EV")
def fq66_drop_ney(p, c):
    return _fq66_composite(p, c, drop="ney")


@_fq66("__drop_npy", "As the main score without the covered net payout yield")
def fq66_drop_npy(p, c):
    return _fq66_composite(p, c, drop="npy")


@_fq66("__drop_tiy", "As the main score without the taxable income yield")
def fq66_drop_tiy(p, c):
    return _fq66_composite(p, c, drop="tiy")


# the doubt test by size (ranks 1,001-2,000 separately), the trap filter (variant d), and what
# the composite adds at equal old composite (FQ46 and FQ49 found their edge there)


@_fq66("__big", "The main score in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq66_big(p, c):
    return ops.gate(fq66_main(p, c), _fq53_top(c))


@_fq66("__small", "The main score outside the 1,000 largest names only", gated=True)
def fq66_small(p, c):
    return ops.gate(fq66_main(p, c), ~_fq53_top(c))


@_fq66("__ctrl_old_big", "Control: the rebuilt old composite (__ctrl_old) in the 1,000 largest "
       "names only", gated=True)  # fmt: skip
def fq66_ctrl_old_big(p, c):
    return ops.gate(fq66_ctrl_old(p, c), _fq53_top(c))


@_fq66("__ctrl_old_small", "Control: the rebuilt old composite (__ctrl_old) outside the 1,000 "
       "largest names only", gated=True)  # fmt: skip
def fq66_ctrl_old_small(p, c):
    return ops.gate(fq66_ctrl_old(p, c), ~_fq53_top(c))


@_fq66("__xold", "Rank of the main score less its fit on the rank of the rebuilt old composite "
       "(__ctrl_old): what the remeasurement adds at equal plain value")  # fmt: skip
def fq66_xold(p, c):
    return _fq46_resid(p, c, fq66_main(p, c), [fq66_ctrl_old(p, c)], "fq66_xold")


def _fq66_quality(p, c: Ctx) -> np.ndarray:
    """FQ52's Q, minimal: cross-sectional percentile (0-1, ex-financials) of the mean
    within-industry rank of the believable-earnings parts already built here: CBOP / A_lag
    (FQ2a), 12-quarter cash backing (FQ29a) and minus the stock-pay burden (FQ4a), at least 2
    of 3. FQ89's tax-backed earnings, loss frequency and serial special items are not built."""

    def f():
        cl = _Fq66Lean(c)
        xs = [
            lambda: _fq2_val(p, cl, "cbop_al"),
            lambda: _fq29_val(p, cl, "acc12"),
            lambda: -_fq4_val(p, cl, "b_gp"),
        ]
        q = _fq66_mean((_fq66_irank(x().astype(np.float32), c.sic, c.univ) for x in xs), need=2)
        return (ops.cs_rank(q, c.univ & _fq53_exfin(c)) + 0.5).astype(np.float32)

    return c.get("r2fq66_quality", f)


@_fq66("__trap", "The main score with FQ52's trap filter: names in the cheap half (score > 0) "
       "whose believable-earnings percentile is below 0.3 set to 0 (variant d)")  # fmt: skip
def fq66_trap(p, c):
    def f():
        v = fq66_main(p, c)
        with np.errstate(invalid="ignore"):
            trap = (v > 0) & (_fq66_quality(p, c) < 0.3)
        return np.where(trap, 0.0, v).astype(np.float32)

    return c.get("r2fq66_trap", f)


# second round, after the first results: the composite earns 0.11 at h0 (plain 0.14) against
# -0.06 for the old composite rebuilt like for like (the stored old value_composite: 0.04, plain
# 0.13), so it is nearly as flat as the old one: the catalogue's doubt test fires on the whole
# composite. At equal old composite (__xold) it earns 0.47 (residual after momentum and reversal
# 1.00), as FQ46 and FQ49 found for their corrections. Is that reading robust to how plain value
# is held equal (the five old yields separately, the three yields FQ49 used, momentum too), by
# size, and across industries?

_FQ66_OLD = (("eq", "fq49", "mc"), ("ni", "fq49", "mc"), ("cfo", "fq49", "mc"),
             ("rev", "fq53", "mc"), ("ebit", "fq49", "ev"))  # fmt: skip


def _fq66_old_part(p, c: Ctx, i: int) -> np.ndarray:
    """Within-industry rank of the old composite's yield ``i`` (``_FQ66_OLD``), cached."""

    def f():
        num, src, den = _FQ66_OLD[i]
        cl = _Fq66Lean(c)
        raw = _fq53_raw(p, cl, num) if src == "fq53" else _fq49_raw(p, cl, num)
        d = _fq49_ev(p, cl) if den == "ev" else _fq49_mc(cl)
        with np.errstate(invalid="ignore", divide="ignore"):
            x = np.where(_fq53_exfin(c), raw / d, np.nan).astype(np.float32)
        return _fq66_irank(x, c.sic, c.univ)

    return c.get(f"r2fq66_oldp{i}", f)


@_fq66("__xold5", "Rank of the main score less its fit on the ranks of the five old yields "
       "separately (book, earnings, cash flow and sales to price, EBIT / EV; each within "
       "industry)")  # fmt: skip
def fq66_xold5(p, c):
    xs = [_fq66_old_part(p, c, i) for i in range(len(_FQ66_OLD))]
    return _fq46_resid(p, c, fq66_main(p, c), xs, "fq66_xold5")


@_fq66("__xval3", "Rank of the main score less its fit on the ranks of EBIT / EV, E/P and "
       "book-to-price within industry (FQ49's __xval set)")  # fmt: skip
def fq66_xval3(p, c):
    xs = [fq49_ctrl_ebit_ev(p, c), fq49_ctrl_ep(p, c), fq49_ctrl_bp_ind(p, c)]
    return _fq46_resid(p, c, fq66_main(p, c), xs, "fq66_xval3")


@_fq66("__xold_mom", "Rank of the main score less its fit on the ranks of the old composite and "
       "12-1 momentum")  # fmt: skip
def fq66_xold_mom(p, c):
    return _fq46_resid(p, c, fq66_main(p, c), [fq66_ctrl_old(p, c), _fq4_mom(c)], "fq66_xold_mom")


@_fq66("__xold_xr", "The components ranked across the universe (__xr) at equal old composite "
       "ranked the same way")  # fmt: skip
def fq66_xold_xr(p, c):
    def old():
        cl = _Fq66Lean(c)
        ex = _fq53_exfin(c)

        def part(i):
            num, src, den = _FQ66_OLD[i]
            raw = _fq53_raw(p, cl, num) if src == "fq53" else _fq49_raw(p, cl, num)
            d = _fq49_ev(p, cl) if den == "ev" else _fq49_mc(cl)
            with np.errstate(invalid="ignore", divide="ignore"):
                x = np.where(ex, raw / d, np.nan).astype(np.float32)
            return ops.cs_rank(x, c.univ & ex).astype(np.float32)

        return _fq66_mean(part(i) for i in range(len(_FQ66_OLD)))

    return _fq46_resid(p, c, fq66_xr(p, c), [c.get("r2fq66_old_xr", old)], "fq66_xold_xr")


@_fq66("__xold_big", "__xold in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq66_xold_big(p, c):
    return ops.gate(fq66_xold(p, c), _fq53_top(c))


@_fq66("__xold_small", "__xold outside the 1,000 largest names only", gated=True)
def fq66_xold_small(p, c):
    return ops.gate(fq66_xold(p, c), ~_fq53_top(c))


# --------------------------------------------------------------------------- FQ83 knn_peer_value_gap
# SIC codes group firms with different economics and split firms with the same. The 20 nearest
# neighbours in the space of margins, growth, asset mix and size are better comparables; a firm
# priced below them converges (cf. Bhojraj and Lee 2002). Report:
# docs/alpha_research/reports/fu_levels/FQ83.md.
# Timing (decision 15): one frame row per (cik, period end) with TTM revenue, assets and cash
# all tagged, dated t_Q = the latest ``avail`` of those three; every other input of the period
# (gross profit, operating income, SG&A, R&D, PP&E, capex, debt, short-term investments) and
# the revenue a year earlier count only if public by t_Q. Input rows whose period end is less
# than 10 days before their ``avail`` are dropped (FQ16). Peers are formed on the last session
# of each month from that session's laid features (filings public by the session before) and
# used from that session to the session before the next formation; candidates need a finite
# multiple at the formation session (market cap at the previous close). The daily multiple
# uses EV at the previous close and the latest laid gross profit and net debt.
# Look-back: TTM flows and the revenue a year earlier (at most 8 quarters of flows); the panel
# rule drops a period 500 days after its end. Inside the 4-year cap.

_FQ83_ITEMS = [
    "revenue_ttm", "assets", "cash", "gross_profit_ttm", "op_income_ttm", "sga_ttm", "rnd_ttm",
    "ppe", "capex_ttm", "lt_debt", "debt_current", "st_investments",
]  # fmt: skip
_FQ83_CORE = ("revenue_ttm", "assets", "cash")  # a row exists once all three are public
_FQ83_FEATS = ("lna", "gm", "om", "sga", "rd", "g", "ppa", "cxa", "dta", "ato", "cxr")
_FQ83_K = 20  # peers
_FQ83_CLUSTERS = 30  # variant e


def _fq83_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the core items tagged, ``av`` (t_Q), ``id`` (the
    CIK, to exclude a firm's own share classes from its peers) and, with inputs not public by
    t_Q treated as untagged (nz: counted 0):

    - features: ``lna`` = ln A; ``gm`` = GP / revenue; ``om`` = OI / revenue; ``sga`` =
      nz(SG&A) / revenue; ``rd`` = nz(R&D) / revenue; ``g`` = revenue / revenue a year
      earlier - 1; ``ppa`` = PP&E / A; ``cxa`` = CASHX / A; ``dta`` = DEBT / A; ``ato`` =
      revenue / A; ``cxr`` = nz(capex) / revenue (revenue-based ratios need revenue > 0, A > 0
      for the asset ratios);
    - multiples' inputs: ``gp`` (TTM gross profit), ``rev`` (TTM revenue), ``nd`` = DEBT -
      CASHX (DEBT = nz(lt_debt) + nz(debt_current), CASHX = cash + nz(st_investments))."""
    from veyra.research.alphas.dx import _fn_data as D

    w = _fq66_wide(_FQ83_ITEMS)
    base = w.select("cik", "end", "revenue_ttm", "revenue_ttm__av")
    core = pl.all_horizontal(*[pl.col(c).is_not_null() for c in _FQ83_CORE])
    out = w.filter(core).with_columns(_mx(*[f"{c}__av" for c in _FQ83_CORE]).alias("tq"))
    j = D.lag_join(base, ["revenue_ttm"], 4).select(
        "cik", "end", pl.col("revenue_ttm__l").alias("rev_l4"),
        pl.col("revenue_ttm__av__l").alias("rev_l4__av"),
    )  # fmt: skip
    out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")
    v = _fq66_pub
    zero = pl.lit(0.0)

    def nz(it: str) -> pl.Expr:
        return pl.coalesce(v(it), zero)

    rev, a = pl.col("revenue_ttm"), pl.col("assets")
    rp, ap = rev > 0, a > 0
    revl = pl.when(pl.col("rev_l4__av") <= tq).then(pl.col("rev_l4"))
    debt = nz("lt_debt") + nz("debt_current")
    cashx = pl.col("cash") + nz("st_investments")
    gp = v("gross_profit_ttm")
    return out.select(
        "cik", "end", tq.alias("av"), pl.col("cik").cast(pl.Float64).alias("id"),
        pl.when(ap).then(a.log()).alias("lna"),
        pl.when(rp).then(gp / rev).alias("gm"),
        pl.when(rp).then(v("op_income_ttm") / rev).alias("om"),
        pl.when(rp).then(_fq66_pos(nz("sga_ttm")) / rev).alias("sga"),
        pl.when(rp).then(_fq66_pos(nz("rnd_ttm")) / rev).alias("rd"),
        pl.when(rp & (revl > 0)).then(rev / revl - 1.0).alias("g"),
        pl.when(ap).then(v("ppe") / a).alias("ppa"),
        pl.when(ap).then(cashx / a).alias("cxa"),
        pl.when(ap).then(debt / a).alias("dta"),
        pl.when(ap).then(rev / a).alias("ato"),
        pl.when(rp).then(_fq66_pos(nz("capex_ttm")) / rev).alias("cxr"),
        gp.alias("gp"),
        rev.alias("rev"),
        (debt - cashx).alias("nd"),
    )  # fmt: skip


def _fq83_lay(p, q: str) -> np.ndarray:
    """Frame column ``q`` laid on the panel (latest row available by the session), uncached;
    float64."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq83")
    if fr is None:
        fr = _FRAME["fq83"] = _fq83_frame()
    return D.lay(p, fr.select("cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail")))[0]


def _fq83_raw(p, c: Ctx, q: str) -> np.ndarray:
    """Frame column ``q`` on the panel, cached (``id`` kept in float64)."""
    return c.get(f"r2fq83_lay_{q}", lambda: _fq83_lay(p, q), double=q == "id")


def _fq83_ends(p) -> np.ndarray:
    """Formation rows: the last session of each month."""
    month = p.dates.astype("datetime64[M]")
    return np.flatnonzero(np.r_[month[1:] != month[:-1], True])


def _fq83_y(p, c: Ctx, den: str = "gp", lag: int = 1) -> np.ndarray:
    """ln(EV / ``den``) (``den`` "gp": TTM gross profit; "rev": TTM revenue), ``den`` > 0, EV =
    market cap ``lag`` closes back + net debt, floored at 0.1 x market cap; ex-financials."""

    def f():
        mc = _fq53_mc(c, lag)
        ev = np.maximum(mc + _fq83_raw(p, c, "nd"), 0.1 * mc)
        d = _fq83_raw(p, c, den)
        with np.errstate(invalid="ignore", divide="ignore"):
            y = np.where(d > 0, np.log(ev / d), np.nan)
        return np.where(_fq53_exfin(c), y, np.nan).astype(np.float32)

    return c.get(f"r2fq83_y_{den}{lag}", f)


def _fq83_feats(p, c: Ctx) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(rows, X, id) at the formation rows: X (n_rows, N, 11) the features winsorised at the
    1st and 99th percentiles and z-scored over eligible names (universe, ex-financials, assets
    tagged), missing set to 0, NaN for ineligible names; ``id`` the CIK (n_rows, N). Laid
    columns are read through a lean view (not cached)."""

    def f():
        cl = _Fq66Lean(c)
        rows = _fq83_ends(p)
        ids = cl.get("r2fq83_lay_id", lambda: _fq83_lay(p, "id"), double=True)[rows]
        raw = {q: cl.get(f"r2fq83_lay_{q}", lambda q=q: _fq83_lay(p, q))[rows] for q in _FQ83_FEATS}
        elig = c.univ[rows] & _fq53_exfin(c)[rows] & np.isfinite(raw["lna"]) & np.isfinite(ids)
        X = np.full((rows.size, ids.shape[1], len(_FQ83_FEATS)), np.nan, dtype=np.float32)
        for i in range(rows.size):
            e = elig[i]
            if e.sum() < 3 * _FQ83_K:
                continue
            for j, q in enumerate(_FQ83_FEATS):
                x = raw[q][i, e].astype(np.float64)
                fin = np.isfinite(x)
                z = np.zeros(x.size)
                if fin.sum() >= 10:
                    lo, hi = np.percentile(x[fin], [1, 99])
                    xw = np.clip(x[fin], lo, hi)
                    sd = xw.std()
                    if sd > 0:
                        z[fin] = (xw - xw.mean()) / sd
                X[i, e, j] = z
        return rows, X, ids

    return c.get("r2fq83_feats", f)


def _fq83_peers(p, c: Ctx, y: np.ndarray, key: str, k: int = _FQ83_K, sic1: bool = False,
                feats: tuple[int, ...] | None = None) -> list:  # fmt: skip
    """Per formation row t0: (t0, t1, targets, peers): the eligible names (column indices),
    and for each its ``k`` nearest candidates by Euclidean distance over the features (column
    indices; -1 where fewer exist). Candidates: eligible names with a finite ``y`` at t0, other
    CIKs, and with ``sic1`` the same 1-digit SIC. Used on rows t0 .. t1 - 1. Cached."""

    def f():
        rows, X, ids = _fq83_feats(p, c)
        sic = c.sic
        out = []
        for i, t0 in enumerate(rows):
            t1 = int(rows[i + 1]) if i + 1 < rows.size else y.shape[0]
            Xi = X[i] if feats is None else X[i][:, list(feats)]
            tg = np.flatnonzero(np.isfinite(Xi[:, 0]))
            cand = tg[np.isfinite(y[t0, tg])]
            if cand.size < 3 * k:
                continue
            A, B = Xi[tg].astype(np.float64), Xi[cand].astype(np.float64)
            d2 = (A * A).sum(1)[:, None] + (B * B).sum(1)[None, :] - 2.0 * A @ B.T
            d2[ids[i, tg][:, None] == ids[i, cand][None, :]] = np.inf
            if sic1:
                s1 = sic[t0] // 10
                d2[s1[tg][:, None] != s1[cand][None, :]] = np.inf
            nn = np.argpartition(d2, k - 1, axis=1)[:, :k]
            pe = cand[nn]
            pe[~np.isfinite(np.take_along_axis(d2, nn, axis=1))] = -1
            out.append((int(t0), t1, tg, pe.astype(np.int32)))
        return out

    return c.get(f"r2fq83_peers_{key}", f)


def _fq83_gap(y: np.ndarray, forms: list, pz: bool = False) -> np.ndarray:
    """score[t, i] = median over i's peers of y[t] - y[t, i] (at least half the peers with a
    finite y); with ``pz`` divided by the peers' scaled MAD (floored at 0.1)."""
    import warnings

    out = np.full(y.shape, np.nan, dtype=np.float32)
    for t0, t1, tg, pe in forms:
        Y = y[t0:t1]
        V = Y[:, np.where(pe >= 0, pe, 0)]
        V[:, pe < 0] = np.nan
        n = np.isfinite(V).sum(axis=2)
        with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            med = np.nanmedian(V, axis=2)
            s = med - Y[:, tg]
            if pz:
                mad = 1.4826 * np.nanmedian(np.abs(V - med[..., None]), axis=2)
                s = s / np.maximum(mad, 0.1)
        s[n < (pe.shape[1] + 1) // 2] = np.nan
        out[t0:t1, tg] = s
    return out


def _fq83_score(p, c: Ctx, key: str, den: str = "gp", lag: int = 1, pz: bool = False,
                **kw) -> np.ndarray:  # fmt: skip
    """The peer gap of ln(EV / ``den``) (``_fq83_gap``), peers by ``_fq83_peers(**kw)``."""

    def f():
        y = _fq83_y(p, c, den, lag)
        return _fq83_gap(y, _fq83_peers(p, c, y, f"{den}{lag}_{key}", **kw), pz)

    return c.get(f"r2fq83_s_{den}{lag}_{key}_{int(pz)}", f)


def _fq83_kmeans(X: np.ndarray, k: int, iters: int = 50, seed: int = 0) -> np.ndarray:
    """Labels of a k-means fit (k-means++ start, fixed seed, Lloyd iterations)."""
    rng = np.random.default_rng(seed)
    n = X.shape[0]
    C = [X[rng.integers(n)]]
    d2 = ((X - C[0]) ** 2).sum(1)
    for _ in range(1, k):
        C.append(X[rng.choice(n, p=d2 / d2.sum())] if d2.sum() > 0 else X[rng.integers(n)])
        d2 = np.minimum(d2, ((X - C[-1]) ** 2).sum(1))
    C = np.array(C)
    lab = np.zeros(n, dtype=np.int64)
    for it in range(iters):
        D2 = (X * X).sum(1)[:, None] + (C * C).sum(1)[None, :] - 2.0 * X @ C.T
        new = D2.argmin(1)
        if it and (new == lab).all():
            break
        lab = new
        for j in range(k):
            m = lab == j
            if m.any():
                C[j] = X[m].mean(0)
    return lab


def _fq83_cluster(p, c: Ctx, den: str = "gp") -> np.ndarray:
    """Variant e: median ln(EV / ``den``) of the name's k-means cluster (30 clusters fitted on
    the eligible names at each formation) less its own, the median over cluster members with
    a finite multiple (at least 5)."""

    def f():
        y = _fq83_y(p, c, den)
        rows, X, _ = _fq83_feats(p, c)
        out = np.full(y.shape, np.nan, dtype=np.float32)
        for i, t0 in enumerate(rows):
            t1 = int(rows[i + 1]) if i + 1 < rows.size else y.shape[0]
            tg = np.flatnonzero(np.isfinite(X[i][:, 0]))
            if tg.size < 3 * _FQ83_CLUSTERS:
                continue
            lab = _fq83_kmeans(X[i][tg].astype(np.float64), _FQ83_CLUSTERS)
            for t in range(t0, t1):
                yt = y[t, tg]
                med = np.full(_FQ83_CLUSTERS, np.nan)
                for j in range(_FQ83_CLUSTERS):
                    v = yt[(lab == j) & np.isfinite(yt)]
                    if v.size >= 5:
                        med[j] = np.median(v)
                out[t, tg] = med[lab] - yt
        return out

    return c.get(f"r2fq83_km_{den}", f)


def _fq83_sic(p, c: Ctx, lag: int = 1) -> np.ndarray:
    """Control: the same multiple against its industry: median ln(EV / GP) of the 2-digit SIC
    that session (at least 8 names, else the 1-digit group) less its own (-``ind(y)``)."""
    return c.get(f"r2fq83_sic{lag}", lambda: -_ind(_fq83_y(p, c, "gp", lag), c.sic, c.univ))


def _fq83(name: str, desc: str, **kw):
    return alpha(f"r2_fq83_knn_peer_value_gap{name}", FAMILY, "FQ83", desc, horizon="3-12m", **kw)


@_fq83("", "Median ln(EV / gross profit) of the 20 nearest firms (other CIKs) in a space of "
       "11 z-scored fundamentals (size, margins, SG&A and R&D intensity, revenue growth, asset "
       "mix, leverage, turnover, capex intensity), formed monthly, less the firm's own; daily "
       "EV at the previous close; ex-financials (variant a)")  # fmt: skip
def fq83_main(p, c):
    return _fq83_score(p, c, "k20")


@_fq83("__k10", "As the main score with the 10 nearest firms (variant b)")
def fq83_k10(p, c):
    return _fq83_score(p, c, "k10", k=10)


@_fq83("__k40", "As the main score with the 40 nearest firms (variant b)")
def fq83_k40(p, c):
    return _fq83_score(p, c, "k40", k=40)


@_fq83("__sic1", "As the main score with peers restricted to the same 1-digit SIC (variant c)")
def fq83_sic1(p, c):
    return _fq83_score(p, c, "sic1", sic1=True)


@_fq83("__evrev", "As the main score on ln(EV / revenue), so loss-makers and firms without a "
       "gross-profit tag are included (variant d)")  # fmt: skip
def fq83_evrev(p, c):
    return _fq83_score(p, c, "k20", den="rev")


@_fq83("__kmeans", "Median ln(EV / gross profit) of the firm's k-means cluster (30 clusters in "
       "the same feature space, refitted monthly) less its own (variant e)")  # fmt: skip
def fq83_kmeans(p, c):
    return _fq83_cluster(p, c)


@_fq83("__pz", "The main gap divided by the dispersion (scaled MAD, floored at 0.1) of the "
       "peers' multiples: cheapness in units of how tightly the peers are priced")  # fmt: skip
def fq83_pz(p, c):
    return _fq83_score(p, c, "k20", pz=True)


@_fq83("__mkt", "The main score neutralised to market and styles instead of industry: the "
       "peers cross SIC lines, so industry neutralisation re-imposes the SIC view",
       neutral="market+style")  # fmt: skip
def fq83_mkt(p, c):
    return fq83_main(p, c)


@_fq83("__small", "The main score outside the 1,000 largest names only", gated=True)
def fq83_small(p, c):
    return ops.gate(fq83_main(p, c), ~_fq53_top(c))


@_fq83("__big", "The main score in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq83_big(p, c):
    return ops.gate(fq83_main(p, c), _fq53_top(c))


@_fq83("__evrev_small", "__evrev outside the 1,000 largest names only (variant d's expected "
       "home)", gated=True)  # fmt: skip
def fq83_evrev_small(p, c):
    return ops.gate(fq83_evrev(p, c), ~_fq53_top(c))


@_fq83("__ctrl_sic", "Control (doubt test): median ln(EV / gross profit) of the 2-digit SIC "
       "industry (at least 8 names, else the 1-digit group) less the firm's own")  # fmt: skip
def fq83_ctrl_sic(p, c):
    return _fq83_sic(p, c)


@_fq83("__ctrl_sic_small", "__ctrl_sic outside the 1,000 largest names only", gated=True)
def fq83_ctrl_sic_small(p, c):
    return ops.gate(fq83_ctrl_sic(p, c), ~_fq53_top(c))


@_fq83("__ctrl_sic_mkt", "__ctrl_sic neutralised to market and styles (compare with __mkt)",
       neutral="market+style")  # fmt: skip
def fq83_ctrl_sic_mkt(p, c):
    return fq83_ctrl_sic(p, c)


@_fq83("__ctrl_y", "Control: minus ln(EV / gross profit), plain value with no peer adjustment")
def fq83_ctrl_y(p, c):
    return -_fq83_y(p, c)


@_fq83("__xsic", "Rank of the main score less its fit on the rank of __ctrl_sic: what the "
       "kNN peers add over the industry median")  # fmt: skip
def fq83_xsic(p, c):
    return _fq46_resid(p, c, fq83_main(p, c), [fq83_ctrl_sic(p, c)], "fq83_xsic")


@_fq83("__plag21", "Doubt test: the main score with market cap 21 sessions old in every "
       "multiple: is the gap a slow value signal or a recent-price reversal?")  # fmt: skip
def fq83_plag21(p, c):
    return _fq83_score(p, c, "k20", lag=21)


@_fq83("__ctrl_sic_plag21", "Doubt test: __ctrl_sic with market cap 21 sessions old")
def fq83_ctrl_sic_plag21(p, c):
    return _fq83_sic(p, c, lag=21)


# second round, after the first results: the main earns 0.16 at h0, as much as the same multiple
# against its SIC industry (__ctrl_sic 0.16, P&L correlation 0.96, 0.03 left after it): the doubt
# test fires. 84% of the peers sit outside the firm's 2-digit SIC, yet the score is mostly the
# firm's own multiple (daily rank correlation 0.87 with -y). It is anti-momentum (P&L correlation
# -0.70 with 12-1 momentum) and lives in ranks 1,001-2,000 (0.62, the largest 1,000 -0.32); with
# a month-old price it loses (-0.11). What do the peers add at equal momentum and own multiple?


@_fq83("__xmom", "Rank of the main score less its fit on the rank of 12-1 momentum")
def fq83_xmom(p, c):
    return _fq46_resid(p, c, fq83_main(p, c), [_fq4_mom(c)], "fq83_xmom")


@_fq83("__ctrl_sic_xmom", "Control: __ctrl_sic at equal 12-1 momentum (rank residual)")
def fq83_ctrl_sic_xmom(p, c):
    return _fq46_resid(p, c, fq83_ctrl_sic(p, c), [_fq4_mom(c)], "fq83_ctrl_sic_xmom")


@_fq83("__xsic_mom", "Rank of the main score less its fit on the ranks of __ctrl_sic and 12-1 "
       "momentum: what the kNN peers add at equal industry gap and momentum")  # fmt: skip
def fq83_xsic_mom(p, c):
    xs = [fq83_ctrl_sic(p, c), _fq4_mom(c)]
    return _fq46_resid(p, c, fq83_main(p, c), xs, "fq83_xsic_mom")


@_fq83("__xy", "Rank of the main score less its fit on the rank of the firm's own multiple "
       "(__ctrl_y): the peers' multiple at equal own multiple")  # fmt: skip
def fq83_xy(p, c):
    return _fq46_resid(p, c, fq83_main(p, c), [fq83_ctrl_y(p, c)], "fq83_xy")


@_fq83("__xmom_small", "__xmom outside the 1,000 largest names only", gated=True)
def fq83_xmom_small(p, c):
    return ops.gate(fq83_xmom(p, c), ~_fq53_top(c))


@_fq83("__ctrl_sic_xmom_small", "__ctrl_sic_xmom outside the 1,000 largest names only",
       gated=True)  # fmt: skip
def fq83_ctrl_sic_xmom_small(p, c):
    return ops.gate(fq83_ctrl_sic_xmom(p, c), ~_fq53_top(c))


@_fq83("__xsic_small", "__xsic outside the 1,000 largest names only: do the kNN peers add over "
       "the industry median where the gap earns?", gated=True)  # fmt: skip
def fq83_xsic_small(p, c):
    return ops.gate(fq83_xsic(p, c), ~_fq53_top(c))


@_fq83("__nosize", "As the main score with peers found without size (ln assets): neighbours "
       "by economics only")  # fmt: skip
def fq83_nosize(p, c):
    return _fq83_score(p, c, "nosize", feats=tuple(range(1, len(_FQ83_FEATS))))


@_fq83("__evrev_xmom", "__evrev (ln(EV / revenue), loss-makers included, the broadest book) at "
       "equal 12-1 momentum")  # fmt: skip
def fq83_evrev_xmom(p, c):
    return _fq46_resid(p, c, fq83_evrev(p, c), [_fq4_mom(c)], "fq83_evrev_xmom")


# third round, robustness of the ranks 1,001-2,000 forms: __small 0.62 (482 names a session) and
# __evrev_small 0.58 (660 names, residual after momentum and reversal 0.91). Plateau over the
# number of peers, the industry-median control of the same multiple, and the month-old price.


def _fq83_sic_den(p, c: Ctx, den: str, lag: int = 1) -> np.ndarray:
    """``_fq83_sic`` for ln(EV / ``den``)."""
    return c.get(f"r2fq83_sic_{den}{lag}", lambda: -_ind(_fq83_y(p, c, den, lag), c.sic, c.univ))


@_fq83("__evrev_k10_small", "__evrev with the 10 nearest firms, outside the 1,000 largest "
       "names only", gated=True)  # fmt: skip
def fq83_evrev_k10_small(p, c):
    return ops.gate(_fq83_score(p, c, "k10", den="rev", k=10), ~_fq53_top(c))


@_fq83("__evrev_k40_small", "__evrev with the 40 nearest firms, outside the 1,000 largest "
       "names only", gated=True)  # fmt: skip
def fq83_evrev_k40_small(p, c):
    return ops.gate(_fq83_score(p, c, "k40", den="rev", k=40), ~_fq53_top(c))


@_fq83("__ctrl_sic_evrev_small", "Control (doubt test of __evrev_small): median ln(EV / "
       "revenue) of the 2-digit SIC industry less the firm's own, outside the 1,000 largest "
       "names only", gated=True)  # fmt: skip
def fq83_ctrl_sic_evrev_small(p, c):
    return ops.gate(_fq83_sic_den(p, c, "rev"), ~_fq53_top(c))


@_fq83("__evrev_plag21_small", "Doubt test: __evrev_small with market cap 21 sessions old",
       gated=True)  # fmt: skip
def fq83_evrev_plag21_small(p, c):
    return ops.gate(_fq83_score(p, c, "k20", den="rev", lag=21), ~_fq53_top(c))


@_fq83("__ctrl_sic_evrev", "Control (doubt test of __evrev): median ln(EV / revenue) of the "
       "2-digit SIC industry less the firm's own")  # fmt: skip
def fq83_ctrl_sic_evrev(p, c):
    return _fq83_sic_den(p, c, "rev")


# --------------------------------------------------------------------------- FQ86 fscore
# Nine yes/no checks of profitability, funding and efficiency separate improving from
# deteriorating firms; the market is slow to use information that is public but scattered over
# the statements, most of all among cheap and neglected stocks (Piotroski 2000). Report:
# docs/alpha_research/reports/fu_levels/FQ86.md.
# Checks (one point each; a check whose inputs are missing counts 0.5; at least 6 computable):
# (1) NI > 0; (2) CFO > 0 (the sign of NI / A_lag and CFO / A_lag); (3) NI / A_lag above its value
# 4 quarters earlier; (4) CFO > NI; (5) nz(lt_debt) / A_avg below its value 4 quarters earlier
# (no debt at both dates = 1); (6) current ratio above 4 quarters earlier; (7) nz(equity issued,
# TTM) < 0.01 x A; (8) gross margin above 4 quarters earlier; (9) revenue / A_lag above 4
# quarters earlier. Ex-financials. NI, CFO, gross profit, revenue and equity issued are TTM.
# Timing (decision 15): one frame row per (cik, period end) with assets, TTM net income and TTM
# CFO all tagged, dated t_Q = the latest ``avail`` of those three; every other input of the
# period and every lagged input (4 and 8 quarters back, ``lag_join``) counts only if public by
# t_Q, else it is missing (nz items: 0). Input rows whose period end is less than 10 days before
# their ``avail`` are dropped (FQ16). A row whose score cannot be computed is NaN and hides the
# older period. Look-back: assets 8 quarters back at most (the ROA and turnover a year
# earlier); the panel rule drops a period 500 days after its end. Inside the 4-year cap.

_FQ86_ITEMS = [
    "assets", "net_income_ttm", "cfo_ttm", "lt_debt", "current_assets", "current_liabilities",
    "equity_issued_ttm", "gross_profit_ttm", "revenue_ttm",
]  # fmt: skip
_FQ86_CORE = ("assets", "net_income_ttm", "cfo_ttm")  # a row exists once all three are public
_FQ86_LAG4 = (
    "assets", "net_income_ttm", "lt_debt", "current_assets", "current_liabilities",
    "gross_profit_ttm", "revenue_ttm",
)  # fmt: skip
_FQ86_NEED = 6  # computable checks (or ranked quantities) a score needs
_FQ86_LEVEL = (1, 2, 4, 7)  # checks on levels; the other five compare with a year earlier
_FQ86_CHANGE = (3, 5, 6, 8, 9)


def _fq86_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the core items tagged: ``av`` (t_Q); ``c1`` .. ``c9``
    the checks (1.0 pass, 0.0 fail, null if not computable); ``n`` the number computable;
    ``f`` the F-score (sum, 0.5 per missing check; null if ``n`` < 6); ``flv`` and ``fch``
    the level (1, 2, 4, 7) and change (3, 5, 6, 8, 9) sub-scores (at least 3 computable);
    ``q1`` .. ``q9`` the quantities behind the checks, signed so that higher passes:
    NI / A_lag, CFO / A_lag, d(NI / A_lag), (CFO - NI) / A_lag, -d(nz(lt_debt) / A_avg),
    d(current ratio), -nz(equity issued) / A, d(gross margin), d(revenue / A_lag); d = change
    against 4 quarters earlier."""
    from veyra.research.alphas.dx import _fn_data as D

    w = _fq66_wide(_FQ86_ITEMS)
    core = pl.all_horizontal(*[pl.col(c).is_not_null() for c in _FQ86_CORE])
    out = w.filter(core).with_columns(_mx(*[f"{c}__av" for c in _FQ86_CORE]).alias("tq"))
    for k, cols in ((4, _FQ86_LAG4), (8, ("assets",))):
        base = w.select("cik", "end", *cols, *[f"{c}__av" for c in cols])
        j = D.lag_join(base, list(cols), k).select(
            "cik", "end",
            *[pl.col(f"{c}__l").alias(f"{c}_{k}") for c in cols],
            *[pl.col(f"{c}__av__l").alias(f"{c}_{k}__av") for c in cols],
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")
    v = _fq66_pub
    zero = pl.lit(0.0)

    def lag(it: str, k: int) -> pl.Expr:
        return pl.when(pl.col(f"{it}_{k}__av") <= tq).then(pl.col(f"{it}_{k}"))

    def pos(x: pl.Expr) -> pl.Expr:
        return pl.when(x > 0).then(x)

    ni, cfo, a = pl.col("net_income_ttm"), pl.col("cfo_ttm"), pos(pl.col("assets"))
    a4, a8 = pos(lag("assets", 4)), pos(lag("assets", 8))
    ni4 = lag("net_income_ttm", 4)
    roa, roa4 = ni / a4, ni4 / a8
    aavg = pl.when(a4.is_not_null()).then((a + a4) / 2).otherwise(a)
    aavg4 = pl.when(a8.is_not_null()).then((a4 + a8) / 2).otherwise(a4)
    ltd, ltd4 = pl.coalesce(v("lt_debt"), zero), pl.coalesce(lag("lt_debt", 4), zero)
    lev, lev4 = ltd / aavg, ltd4 / aavg4
    cr = v("current_assets") / pos(v("current_liabilities"))
    cr4 = lag("current_assets", 4) / pos(lag("current_liabilities", 4))
    rev, rev4 = pos(v("revenue_ttm")), pos(lag("revenue_ttm", 4))
    gm, gm4 = v("gross_profit_ttm") / rev, lag("gross_profit_ttm", 4) / rev4
    ato, ato4 = rev / a4, rev4 / a8
    iss = pl.coalesce(v("equity_issued_ttm"), zero)
    q = {
        1: roa, 2: cfo / a4, 3: roa - roa4, 4: (cfo - ni) / a4, 5: lev4 - lev, 6: cr - cr4,
        7: -iss / a, 8: gm - gm4, 9: ato - ato4,
    }  # fmt: skip
    nodebt = (ltd == 0) & (ltd4 == 0)
    chk = {
        1: ni > 0, 2: cfo > 0, 3: roa > roa4, 4: cfo > ni,
        5: pl.when(lev.is_not_null() & lev4.is_not_null()).then(nodebt | (lev < lev4)),
        6: cr > cr4, 7: iss < 0.01 * a, 8: gm > gm4, 9: ato > ato4,
    }  # fmt: skip
    out = out.select(
        "cik", "end", tq.alias("av"),
        *[chk[i].cast(pl.Float64).alias(f"c{i}") for i in chk],
        *[q[i].alias(f"q{i}") for i in q],
    )  # fmt: skip

    def part(ids: tuple[int, ...], need: int) -> tuple[pl.Expr, pl.Expr]:
        n = pl.sum_horizontal(*[pl.col(f"c{i}").is_not_null().cast(pl.Int32) for i in ids])
        s = pl.sum_horizontal(*[pl.col(f"c{i}").fill_null(0.5) for i in ids])
        return n, pl.when(n >= need).then(s)

    n, f = part(tuple(range(1, 10)), _FQ86_NEED)
    return out.with_columns(
        n.alias("n"), f.alias("f"),
        part(_FQ86_LEVEL, 3)[1].alias("flv"), part(_FQ86_CHANGE, 3)[1].alias("fch"),
    )  # fmt: skip


def _fq86_lay(p, q: str) -> np.ndarray:
    """Frame column ``q`` laid on the panel (latest row available by the session, NaN where
    that row lacks ``q``), uncached; float64."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _FRAME.get("fq86")
    if fr is None:
        fr = _FRAME["fq86"] = _fq86_frame()
    return D.lay(p, fr.select("cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail")))[0]


def _fq86_raw(p, c: Ctx, q: str) -> np.ndarray:
    """Frame column ``q`` on the panel, cached."""
    return c.get(f"r2fq86_lay_{q}", lambda: _fq86_lay(p, q))


def _fq86_val(p, c: Ctx, q: str) -> np.ndarray:
    """Frame column ``q`` on the panel, NaN for financials and unknown SIC."""
    return np.where(_fq53_exfin(c), _fq86_raw(p, c, q), np.nan).astype(np.float32)


def _fq86_cont(p, c: Ctx) -> np.ndarray:
    """Variant d: mean of the cross-sectional ranks (ex-financial universe) of the nine
    quantities ``q1`` .. ``q9``, at least 6 present. The laid quantities are read through a
    lean view (not cached)."""

    def f():
        cl = _Fq66Lean(c)
        m = c.univ & _fq53_exfin(c)

        def ranks():
            for i in range(1, 10):
                x = cl.get(f"r2fq86_lay_q{i}", lambda i=i: _fq86_lay(p, f"q{i}"))
                yield ops.cs_rank(x.astype(np.float32), m).astype(np.float32)

        return _fq66_mean(ranks(), need=_FQ86_NEED)

    return c.get("r2fq86_cont", f)


def _fq86_cheap(p, c: Ctx) -> np.ndarray:
    """The cheapest third of the ex-financial universe by intangible-adjusted book / market
    cap (FQ46a's IBE at the previous close, FQ46's builder via ``_fq66_comp``)."""

    def f():
        x = _fq66_comp(p, c, "ibe")
        m = c.univ & np.isfinite(x)
        return (ops.cs_rank(x, m) > 1 / 6) & m

    return c.get("r2fq86_cheap", f)


def _fq86(name: str, desc: str, **kw):
    return alpha(f"r2_fq86_fscore{name}", FAMILY, "FQ86", desc, horizon="6-12m", **kw)


@_fq86("", "Piotroski F-score: nine yes/no checks (positive NI and CFO, rising ROA, CFO > NI, "
       "falling leverage, rising current ratio, no equity issued, rising gross margin, rising "
       "asset turnover), changes against 4 quarters earlier; missing check 0.5, at least 6 "
       "computable; ex-financials (variant a)")  # fmt: skip
def fq86_main(p, c):
    return _fq86_val(p, c, "f")


@_fq86("__cheap", "The F-score in the cheapest third by intangible-adjusted book / market cap "
       "(FQ46a) only (variant b, the paper's setting)", gated=True)  # fmt: skip
def fq86_cheap(p, c):
    return ops.gate(fq86_main(p, c), _fq86_cheap(p, c))


@_fq86("__small", "The F-score outside the 1,000 largest names only (variant c)", gated=True)
def fq86_small(p, c):
    return ops.gate(fq86_main(p, c), ~_fq53_top(c))


@_fq86("__big", "The F-score in the 1,000 largest names by previous-close market cap only "
       "(complement of variant c)", gated=True)  # fmt: skip
def fq86_big(p, c):
    return ops.gate(fq86_main(p, c), _fq53_top(c))


@_fq86("__cont", "Continuous F-score: mean cross-sectional rank of the nine quantities behind "
       "the checks, at least 6 present (variant d)")  # fmt: skip
def fq86_cont(p, c):
    return _fq86_cont(p, c)


@_fq86("__cont_small", "__cont outside the 1,000 largest names only", gated=True)
def fq86_cont_small(p, c):
    return ops.gate(_fq86_cont(p, c), ~_fq53_top(c))


@_fq86("__cont_cheap", "__cont in the cheapest third by IBE / market cap only", gated=True)
def fq86_cont_cheap(p, c):
    return ops.gate(_fq86_cont(p, c), _fq86_cheap(p, c))


@_fq86("__cheap_small", "The F-score among the cheapest third by IBE / market cap outside the "
       "1,000 largest names (where the paper found it)", gated=True)  # fmt: skip
def fq86_cheap_small(p, c):
    return ops.gate(fq86_main(p, c), _fq86_cheap(p, c) & ~_fq53_top(c))


@_fq86("__hl", "Piotroski's high-minus-low: +1 for F-score >= 7, -1 for F-score <= 3, the "
       "middle at 0", gated=True)  # fmt: skip
def fq86_hl(p, c):
    f = fq86_main(p, c)
    s = np.where(f >= 7, 1.0, np.where(f <= 3, -1.0, np.nan)).astype(np.float32)
    return ops.gate(s, np.isfinite(s))


@_fq86("__lvl", "Level checks only: sum of checks 1, 2, 4 and 7 (positive NI, positive CFO, "
       "CFO > NI, no equity issued); missing 0.5")  # fmt: skip
def fq86_lvl(p, c):
    return _fq86_val(p, c, "flv")


@_fq86("__chg", "Change checks only: sum of checks 3, 5, 6, 8 and 9 (ROA, leverage, current "
       "ratio, gross margin, asset turnover against 4 quarters earlier); missing 0.5, at "
       "least 3 computable (overlaps FU-C)")  # fmt: skip
def fq86_chg(p, c):
    return _fq86_val(p, c, "fch")


@_fq86("__vs", "The F-score sized by inverse volatility", scale="vol")
def fq86_vs(p, c):
    return fq86_main(p, c)


@_fq86("__mkt", "The F-score neutralised to market and styles instead of industry: the checks "
       "are absolute (signs and own changes), not industry-relative", neutral="market+style")  # fmt: skip
def fq86_mkt(p, c):
    return fq86_main(p, c)


@_fq86("__xcbop", "Doubt test: rank of the F-score less its fit on the rank of cash-based "
       "operating profitability CBOP / A_lag (FQ2a): what the checks add at equal CBOP")  # fmt: skip
def fq86_xcbop(p, c):
    return _fq46_resid(p, c, fq86_main(p, c), [_fq2_val(p, c, "cbop_al")], "fq86_xcbop")


@_fq86("__xcfo", "Rank of the F-score less its fit on the rank of (CFO + R&D) / A_lag (FQ2's "
       "main quantity, wider coverage than CBOP)")  # fmt: skip
def fq86_xcfo(p, c):
    return _fq46_resid(p, c, fq86_main(p, c), [_fq2_val(p, c, "cfo_al")], "fq86_xcfo")


def _fq86_check(p, c: Ctx, i: int) -> np.ndarray:
    return _fq86_val(p, c, f"c{i}")


@_fq86("__c1", "Control (one check alone): NI > 0 (1, else 0; missing no position)")
def fq86_c1(p, c):
    return _fq86_check(p, c, 1)


@_fq86("__c2", "Control (one check alone): CFO > 0")
def fq86_c2(p, c):
    return _fq86_check(p, c, 2)


@_fq86("__c3", "Control (one check alone): NI / A_lag above 4 quarters earlier")
def fq86_c3(p, c):
    return _fq86_check(p, c, 3)


@_fq86("__c4", "Control (one check alone): CFO > NI")
def fq86_c4(p, c):
    return _fq86_check(p, c, 4)


@_fq86("__c5", "Control (one check alone): lt_debt / A_avg below 4 quarters earlier (no debt "
       "at both dates passes)")  # fmt: skip
def fq86_c5(p, c):
    return _fq86_check(p, c, 5)


@_fq86("__c6", "Control (one check alone): current ratio above 4 quarters earlier")
def fq86_c6(p, c):
    return _fq86_check(p, c, 6)


@_fq86("__c7", "Control (one check alone): equity issued (TTM) under 1% of assets")
def fq86_c7(p, c):
    return _fq86_check(p, c, 7)


@_fq86("__c8", "Control (one check alone): gross margin above 4 quarters earlier")
def fq86_c8(p, c):
    return _fq86_check(p, c, 8)


@_fq86("__c9", "Control (one check alone): revenue / A_lag above 4 quarters earlier")
def fq86_c9(p, c):
    return _fq86_check(p, c, 9)


# second round, after the first results: every form has a strong rank IC (t 3.4-7.8) but a weak
# P&L. The book loses on the jumps of loss-making research firms held short (SRPT, ALNY, NBIX,
# AIMT, ICPT) and in the most liquid tercile; clipped at +-30% the main doubles. So: sizing by
# inverse volatility, the research firms out (FQC16), and the continuous form's doubt tests and
# parts.


def _fq86_cont_part(p, c: Ctx, ids: tuple[int, ...], key: str) -> np.ndarray:
    """Mean cross-sectional rank (ex-financial universe) of the quantities ``q<i>`` for i in
    ``ids``, at least half (rounded up) present; laid quantities read through a lean view."""

    def f():
        cl = _Fq66Lean(c)
        m = c.univ & _fq53_exfin(c)

        def ranks():
            for i in ids:
                x = cl.get(f"r2fq86_lay_q{i}", lambda i=i: _fq86_lay(p, f"q{i}"))
                yield ops.cs_rank(x.astype(np.float32), m).astype(np.float32)

        return _fq66_mean(ranks(), need=(len(ids) + 1) // 2)

    return c.get(f"r2fq86_cont_{key}", f)


@_fq86("__cont_vs", "__cont sized by inverse volatility", scale="vol")
def fq86_cont_vs(p, c):
    return _fq86_cont(p, c)


@_fq86("__xres", "The F-score without pre-revenue research firms (TTM revenue under twice R&D, "
       "FQC16): they fail the profit, cash and issuance checks by design")  # fmt: skip
def fq86_xres(p, c):
    return np.where(_research(c), np.nan, fq86_main(p, c)).astype(np.float32)


@_fq86("__cont_xres", "__cont without pre-revenue research firms (FQC16)")
def fq86_cont_xres(p, c):
    return np.where(_research(c), np.nan, _fq86_cont(p, c)).astype(np.float32)


@_fq86("__cont_xres_vs", "__cont_xres sized by inverse volatility", scale="vol")
def fq86_cont_xres_vs(p, c):
    return fq86_cont_xres(p, c)


@_fq86("__cont_xcbop", "Doubt test of __cont: its rank less the fit on the rank of CBOP / A_lag "
       "(FQ2a)")  # fmt: skip
def fq86_cont_xcbop(p, c):
    return _fq46_resid(p, c, _fq86_cont(p, c), [_fq2_val(p, c, "cbop_al")], "fq86_cont_xcbop")


@_fq86("__cont_xcfo", "__cont at equal (CFO + R&D) / A_lag (FQ2's main quantity)")
def fq86_cont_xcfo(p, c):
    return _fq46_resid(p, c, _fq86_cont(p, c), [_fq2_val(p, c, "cfo_al")], "fq86_cont_xcfo")


@_fq86("__cont_lvl", "Continuous level part: mean rank of NI / A_lag, CFO / A_lag, (CFO - NI) "
       "/ A_lag and -equity issued / A (quantities of checks 1, 2, 4, 7)")  # fmt: skip
def fq86_cont_lvl(p, c):
    return _fq86_cont_part(p, c, _FQ86_LEVEL, "lvl")


@_fq86("__cont_chg", "Continuous change part: mean rank of the changes in ROA, leverage "
       "(negative), current ratio, gross margin and asset turnover against 4 quarters earlier "
       "(quantities of checks 3, 5, 6, 8, 9; overlaps FU-C)")  # fmt: skip
def fq86_cont_chg(p, c):
    return _fq86_cont_part(p, c, _FQ86_CHANGE, "chg")


@_fq86("__cont_mkt", "__cont neutralised to market and styles instead of industry",
       neutral="market+style")  # fmt: skip
def fq86_cont_mkt(p, c):
    return _fq86_cont(p, c)


@_fq86("__cont_big", "__cont in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq86_cont_big(p, c):
    return ops.gate(_fq86_cont(p, c), _fq53_top(c))


# third round: if the market is slow to put the scattered statement information together, the
# return should come in the months after the filing; the "fresh" form holds a name only in the
# first 63 sessions after the filing that revealed its score.


def _fq86_age(p, c: Ctx) -> np.ndarray:
    """Sessions since the shown F-score row (every ``q<i>`` and check is laid from the same
    row) became available; NaN where none."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        fr = _FRAME.get("fq86")
        if fr is None:
            fr = _FRAME["fq86"] = _fq86_frame()
        df = fr.select("cik", "end", pl.col("f").alias("x"), pl.col("av").alias("avail"))
        _, s = D.lay(p, df)
        t = np.arange(s.shape[0])[:, None]
        return np.where(s >= 0, t - s, np.nan).astype(np.float32)

    return c.get("r2fq86_age", f)


@_fq86("__fresh", "The F-score only in the 63 sessions after the filing that revealed it",
       gated=True)  # fmt: skip
def fq86_fresh(p, c):
    return ops.gate(fq86_main(p, c), _fq86_age(p, c) <= 63)


@_fq86("__cont_fresh", "__cont only in the 63 sessions after the filing that revealed it",
       gated=True)  # fmt: skip
def fq86_cont_fresh(p, c):
    return ops.gate(_fq86_cont(p, c), _fq86_age(p, c) <= 63)


# fourth round, robustness of __cont_lvl (the level half of variant d, the strongest F-score
# form): sizing, and which level quantity carries it.


@_fq86("__cont_lvl_vs", "__cont_lvl sized by inverse volatility", scale="vol")
def fq86_cont_lvl_vs(p, c):
    return _fq86_cont_part(p, c, _FQ86_LEVEL, "lvl")


@_fq86("__cont_lvl_noiss", "__cont_lvl without the issuance quantity: mean rank of NI / A_lag, "
       "CFO / A_lag and (CFO - NI) / A_lag")  # fmt: skip
def fq86_cont_lvl_noiss(p, c):
    return _fq86_cont_part(p, c, (1, 2, 4), "lvl_noiss")


@_fq86("__cont_lvl_noacc", "__cont_lvl without the accrual quantity: mean rank of NI / A_lag, "
       "CFO / A_lag and -equity issued / A")  # fmt: skip
def fq86_cont_lvl_noacc(p, c):
    return _fq86_cont_part(p, c, (1, 2, 7), "lvl_noacc")


@_fq86("__cont_fresh21", "__cont only in the 21 sessions after the filing that revealed it "
       "(the 63-session window of __cont_fresh spans nearly a whole quarter)", gated=True)  # fmt: skip
def fq86_cont_fresh21(p, c):
    return ops.gate(_fq86_cont(p, c), _fq86_age(p, c) <= 21)


# --------------------------------------------------------------------------- FQ88 qmj_legs
# Quality-minus-junk combines profitability, safety and payout (Asness, Frazzini, Pedersen 2019).
# Profitability is known to work here; the open question is whether safety and payout carry
# return of their own once profitability is held. Report:
# docs/alpha_research/reports/fu_levels/FQ88.md.
# Legs (catalogue). z(x) = cross-sectional z-score of the rank of x over the ex-financial
# universe; a leg = z(mean of its components' z), at least half of them present.
# PROF: GP / A, NI / equity (equity > 0), NI / A, CFO / A, GP / revenue, -(NI - CFO) / A (TTM).
# SAFE: -DEBT / A, -O-score (FQ35a), -earnings volatility (FQ24b). PAY: -nz(equity issued) /
# market cap, uncapped net payout yield (FQ58b, FQ66's minimal frame), 3-year net payout /
# 3-year gross profit. score = PROF + SAFE + PAY (all three present). Ex-financials. Market cap
# is the previous close's. FQ24b and FQ35a are built here in minimal form as FQ88 components
# (registered as FQ88 controls, not as those theses' mains).
# Timing (decision 15): the statement frame has one row per (cik, period end) with assets, TTM
# net income and TTM CFO tagged, dated t_Q = the latest ``avail`` of those three; every other
# input of the period and every lagged input (4 and 8 quarters back, ``lag_join``) counts only if
# public by t_Q (payment items: 0). The earnings-volatility frame has one row per (cik, quarter)
# with ``net_income_q`` tagged, dated by its ``avail`` (the earnings release where there is one);
# older quarters and assets count only if public by then. Input rows whose period end is less
# than 10 days before their ``avail`` are dropped (FQ16).
# Look-back (decision 12): the 3-year payout reads TTM items 8 quarters back (12 quarters of
# flows); the earnings volatility reads up to 16 quarters of net income: at each session the
# longest window of 12, 11 or 10 seasonal changes whose oldest input is at most 1,440 calendar
# days old (as FQ53), else NaN. Inside the 4-year cap.

_FQ88_ITEMS = [
    "assets", "net_income_ttm", "cfo_ttm", "gross_profit_ttm", "revenue_ttm", "equity",
    "liabilities", "current_assets", "current_liabilities", "lt_debt", "debt_current",
    "equity_issued_ttm", "dividends_paid_ttm", "buyback_ttm",
]  # fmt: skip
_FQ88_CORE = ("assets", "net_income_ttm", "cfo_ttm")  # a row exists once all three are public
_FQ88_PAYL = ("gross_profit_ttm", "dividends_paid_ttm", "buyback_ttm", "equity_issued_ttm")
_FQ88_EV_N = (12, 11, 10)  # earnings-volatility windows (seasonal changes, >= 6), longest first
_FQ88_MAX_AGE = 1440  # calendar days, oldest volatility input to session (< 1,008 sessions)
_FQ88_LEGS = {
    "prof": ("gpa", "roe", "roa", "cfoa", "gm", "acc"),
    "safe": ("lev", "osc", "evol"),
    "pay": ("iss", "npu", "pay3"),
}


def _fq88_frame() -> pl.DataFrame:
    """One row per (cik, period end) with the core items tagged: ``av`` (t_Q) and, with inputs
    not public by t_Q treated as untagged, the PROF quantities ``gpa`` = GP / A, ``roe`` = NI /
    equity (equity > 0), ``roa`` = NI / A, ``cfoa`` = CFO / A, ``gm`` = GP / revenue (revenue >
    0), ``acc`` = -(NI - CFO) / A; ``lev`` = -DEBT / A; ``osc`` = -O-score (FQ35a: Ohlson 1980
    with NI = TTM net income, CFO / TL for funds from operations, TL = liabilities else A -
    equity; null unless every term is computable); ``iss`` = nz(TTM equity issued) (over market
    cap on the panel); ``pay3`` = sum over lags 0, 4, 8 of (nz dividends + nz buybacks - nz
    equity issued) / sum of TTM gross profit at the same lags (all three present, sum > 0)."""
    from veyra.research.alphas.dx import _fn_data as D

    w = _fq66_wide(_FQ88_ITEMS)
    core = pl.all_horizontal(*[pl.col(c).is_not_null() for c in _FQ88_CORE])
    out = w.filter(core).with_columns(_mx(*[f"{c}__av" for c in _FQ88_CORE]).alias("tq"))
    for k, cols in ((4, ("net_income_ttm", *_FQ88_PAYL)), (8, _FQ88_PAYL)):
        base = w.select("cik", "end", *cols, *[f"{c}__av" for c in cols])
        j = D.lag_join(base, list(cols), k).select(
            "cik", "end",
            *[pl.col(f"{c}__l").alias(f"{c}_{k}") for c in cols],
            *[pl.col(f"{c}__av__l").alias(f"{c}_{k}__av") for c in cols],
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")
    v = _fq66_pub
    zero = pl.lit(0.0)

    def lag(it: str, k: int) -> pl.Expr:
        return pl.when(pl.col(f"{it}_{k}__av") <= tq).then(pl.col(f"{it}_{k}"))

    def pos(x: pl.Expr) -> pl.Expr:
        return pl.when(x > 0).then(x)

    def nz(x: pl.Expr) -> pl.Expr:
        return _fq66_pos(pl.coalesce(x, zero))

    ni, cfo, a = pl.col("net_income_ttm"), pl.col("cfo_ttm"), pos(pl.col("assets"))
    gp, rev, eq = v("gross_profit_ttm"), pos(v("revenue_ttm")), v("equity")
    tl = pl.coalesce(v("liabilities"), a - eq)
    ca, cl = v("current_assets"), v("current_liabilities")
    debt = pl.coalesce(v("lt_debt"), zero) + pl.coalesce(v("debt_current"), zero)
    ni4 = lag("net_income_ttm", 4)
    sab = ni.abs() + ni4.abs()
    chg = pl.when(sab > 0).then((ni - ni4) / sab).otherwise(0.0)
    o = (
        -1.32 - 0.407 * (a / 1e6).log() + 6.03 * tl / a - 1.43 * (ca - cl) / a
        + 0.0757 * cl / pos(ca) - 1.72 * (tl > a).cast(pl.Float64) - 2.37 * ni / a
        - 1.83 * cfo / pos(tl) + 0.285 * ((ni < 0) & (ni4 < 0)).cast(pl.Float64) - 0.521 * chg
    )  # fmt: skip
    o = pl.when(ni4.is_not_null()).then(o)
    pays, gps = [], []
    for k in (0, 4, 8):
        get = v if k == 0 else (lambda it, k=k: lag(it, k))
        pays.append(
            nz(get("dividends_paid_ttm")) + nz(get("buyback_ttm")) - nz(get("equity_issued_ttm"))
        )
        gps.append(get("gross_profit_ttm"))
    sgp = pl.sum_horizontal(*gps)
    ok3 = pl.all_horizontal(*[g.is_not_null() for g in gps]) & (sgp > 0)
    return out.select(
        "cik", "end", tq.alias("av"),
        (gp / a).alias("gpa"), (ni / pos(eq)).alias("roe"), (ni / a).alias("roa"),
        (cfo / a).alias("cfoa"), (gp / rev).alias("gm"), ((cfo - ni) / a).alias("acc"),
        (-debt / a).alias("lev"), (-o).alias("osc"), nz(v("equity_issued_ttm")).alias("iss"),
        pl.when(ok3).then(pl.sum_horizontal(*pays) / sgp).alias("pay3"),
    )  # fmt: skip


def _fq88_ev_frame() -> pl.DataFrame:
    """FQ24b: one row per (cik, quarter) with ``net_income_q`` tagged, ``av`` = its ``avail``
    (t_Q). x_k = (NI_k - NI_{k+4}) / A_avg_k for quarter k back (k = 0 the row's quarter),
    A_avg_k the mean of assets at quarters k and k + 4 (those public by t_Q and positive; at
    the release the row's own assets are usually not out yet, so A_avg_0 is the year-earlier
    assets). ``evV`` = std of x_k over k < V (at least 6 present; V = 12, 11, 10); ``oldV``: the
    earliest ``avail`` of any input it uses."""
    from veyra.research.alphas.dx import _fn_data as D

    w = _fq66_wide(["net_income_q", "assets"])
    nl = max(_FQ88_EV_N) + 4
    out = w.filter(pl.col("net_income_q").is_not_null()).with_columns(
        pl.col("net_income_q__av").alias("tq"),
        pl.col("net_income_q").alias("ni_0"),
        pl.col("net_income_q__av").alias("ni__av_0"),
        pl.col("assets").alias("a_0"),
        pl.col("assets__av").alias("a__av_0"),
    )
    for it, nm in (("net_income_q", "ni"), ("assets", "a")):
        base = w.select("cik", "end", it, f"{it}__av")
        for k in range(1, nl):
            j = D.lag_join(base, [it], k).select(
                "cik", "end",
                pl.col(f"{it}__l").alias(f"{nm}_{k}"), pl.col(f"{it}__av__l").alias(f"{nm}__av_{k}"),
            )  # fmt: skip
            out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")

    def ni(k: int) -> pl.Expr:
        return pl.when(pl.col(f"ni__av_{k}") <= tq).then(pl.col(f"ni_{k}"))

    def ass(k: int) -> pl.Expr:
        return pl.when((pl.col(f"a__av_{k}") <= tq) & (pl.col(f"a_{k}") > 0)).then(pl.col(f"a_{k}"))

    def old(k: int) -> pl.Expr:  # earliest avail of quarter k's inputs that are used
        return pl.min_horizontal(
            pl.col(f"ni__av_{k}"), pl.col(f"ni__av_{k + 4}"),
            pl.when(ass(k).is_not_null()).then(pl.col(f"a__av_{k}")),
            pl.when(ass(k + 4).is_not_null()).then(pl.col(f"a__av_{k + 4}")),
        )  # fmt: skip

    xs = [(ni(k) - ni(k + 4)) / pl.mean_horizontal(ass(k), ass(k + 4)) for k in range(nl - 4)]
    q = []
    for nv in _FQ88_EV_N:
        n = pl.sum_horizontal(*[x.is_not_null().cast(pl.Int32) for x in xs[:nv]])
        sd = pl.concat_list(xs[:nv]).list.drop_nulls().list.std()
        ok = n >= 6
        od = pl.min_horizontal(*[pl.when(xs[k].is_not_null()).then(old(k)) for k in range(nv)])
        q += [pl.when(ok).then(sd).alias(f"ev{nv}"), pl.when(ok).then(od).alias(f"old{nv}")]
    return out.select("cik", "end", tq.alias("av"), *q)


_FQ88_FRAMES = {"st": _fq88_frame, "ev": _fq88_ev_frame}


def _fq88_lay(p, fr: str, q: str) -> np.ndarray:
    """Column ``q`` of FQ88 frame ``fr`` laid on the panel (latest row available by the
    session, NaN where that row lacks ``q``), uncached; ``old*`` as day numbers."""
    from veyra.research.alphas.dx import _fn_data as D

    key = f"fq88{fr}"
    df = _FRAME.get(key)
    if df is None:
        df = _FRAME[key] = _FQ88_FRAMES[fr]()
    x = pl.col(q).cast(pl.Int32) if q.startswith("old") else pl.col(q)
    return D.lay(p, df.select("cik", "end", x.alias("x"), pl.col("av").alias("avail")))[0]


def _fq88_raw(p, c: Ctx, fr: str, q: str) -> np.ndarray:
    """Column ``q`` of FQ88 frame ``fr`` on the panel, cached."""
    return c.get(f"r2fq88_lay_{fr}_{q}", lambda: _fq88_lay(p, fr, q), double=q.startswith("old"))


def _fq88_evol(p, c: Ctx) -> np.ndarray:
    """FQ24b earnings volatility: at each session the longest window (12, 11 or 10 seasonal
    changes) whose oldest input is at most 1,440 calendar days old, else NaN. The window
    layers are laid here and not kept."""

    def f():
        day = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        out = np.full(p.ret.shape, np.nan, dtype=np.float32)
        for nv in sorted(_FQ88_EV_N):  # shortest first: a longer window overwrites
            ok = (day - _fq88_lay(p, "ev", f"old{nv}")) <= _FQ88_MAX_AGE
            out = np.where(ok, _fq88_lay(p, "ev", f"ev{nv}"), out).astype(np.float32)
        return out

    return c.get("r2fq88_evol", f)


def _fq88_comp(p, c: Ctx, k: str) -> np.ndarray:
    """Component ``k`` (raw, higher = better quality), NaN for financials and unknown SIC;
    built on a lean view of the context (nothing new cached)."""
    c = _Fq66Lean(c)
    with np.errstate(invalid="ignore", divide="ignore"):
        if k == "evol":
            x = -_fq88_evol(p, c)
        elif k == "iss":
            x = -_fq88_raw(p, c, "st", "iss") / _fq49_mc(c)
        elif k == "npu":
            x = _fq66_raw(p, c, "np", "npu") / _fq49_mc(c)
        else:
            x = _fq88_raw(p, c, "st", k)
    return np.where(_fq53_exfin(c), x, np.nan).astype(np.float32)


def _fq88_zr(x: np.ndarray, c: Ctx, how: str = "x") -> np.ndarray:
    """z-score of the rank of ``x`` over the ex-financial universe (``how`` "x"), or of its
    within-industry rank (``how`` "i", FQ66's irank)."""
    m = c.univ & _fq53_exfin(c)
    r = _fq66_irank(x, c.sic, c.univ) if how == "i" else ops.cs_rank(x, m)
    return ops.cs_zscore(r.astype(np.float32), m, clip=None).astype(np.float32)


def _fq88_leg(p, c: Ctx, leg: str, how: str = "x") -> np.ndarray:
    """Leg ``leg`` (prof, safe, pay): z of the mean of its components' z, at least half of
    them present; components built one at a time and not kept."""

    def f():
        ks = _FQ88_LEGS[leg]
        zs = (_fq88_zr(_fq88_comp(p, c, k), c, how) for k in ks)
        mean = _fq66_mean(zs, need=(len(ks) + 1) // 2)
        return ops.cs_zscore(mean, c.univ & _fq53_exfin(c), clip=None).astype(np.float32)

    return c.get(f"r2fq88_leg_{how}_{leg}", f)


def _fq88_sum(p, c: Ctx, legs: tuple[str, ...], how: str = "x") -> np.ndarray:
    """Sum of the legs (NaN unless all are present)."""
    s = _fq88_leg(p, c, legs[0], how).copy()
    for leg in legs[1:]:
        s += _fq88_leg(p, c, leg, how)
    return s


def _fq88_x(p, c: Ctx, y: np.ndarray, on: str, key: str) -> np.ndarray:
    """Rank of ``y`` less its daily cross-sectional OLS fit on the ranks of the controls
    ``on``: "cbop" CBOP / A_lag (FQ2a); "prof" the PROF leg; "mains" FQ2's main quantity
    (CFO + R&D) / A_lag and FQ86's main score (mean rank of its level quantities)."""
    if on == "cbop":
        xs = [_fq2_val(p, c, "cbop_al")]
    elif on == "prof":
        xs = [_fq88_leg(p, c, "prof")]
    else:
        xs = [_fq2_val(p, c, "cfo_al"), _fq86_cont_part(p, c, _FQ86_LEVEL, "lvl")]
    return _fq46_resid(p, c, y, xs, f"fq88_{key}")


def _fq88(name: str, desc: str, **kw):
    return alpha(f"r2_fq88_qmj_legs{name}", FAMILY, "FQ88", desc, horizon="6-12m", **kw)


@_fq88("", "Quality minus junk: PROF + SAFE + PAY, each leg the z of the mean z-scored rank of "
       "its components (profitability ratios; -debt / assets, -O-score, -earnings volatility; "
       "-equity issued / market cap, net payout yield, 3-year net payout / gross profit); "
       "ex-financials (variant a)")  # fmt: skip
def fq88_main(p, c):
    return _fq88_sum(p, c, ("prof", "safe", "pay"))


@_fq88("__safe", "SAFE leg alone: -debt / assets, -O-score (FQ35a), -earnings volatility "
       "(FQ24b) (variant b)")  # fmt: skip
def fq88_safe(p, c):
    return _fq88_leg(p, c, "safe")


@_fq88("__pay", "PAY leg alone: -equity issued / market cap, uncapped net payout yield "
       "(FQ58b), 3-year net payout / 3-year gross profit (variant c)")  # fmt: skip
def fq88_pay(p, c):
    return _fq88_leg(p, c, "pay")


@_fq88("__prof", "Control: PROF leg alone (GP / A, ROE, ROA, CFO / A, gross margin, "
       "-accruals / A)")  # fmt: skip
def fq88_prof(p, c):
    return _fq88_leg(p, c, "prof")


@_fq88("__sp", "SAFE + PAY without profitability (the two legs the thesis asks about)")
def fq88_sp(p, c):
    return _fq88_sum(p, c, ("safe", "pay"))


@_fq88("__safe_xcbop", "Doubt test: rank of SAFE less its daily fit on the rank of CBOP / "
       "A_lag (FQ2a) (variant d)")  # fmt: skip
def fq88_safe_xcbop(p, c):
    return _fq88_x(p, c, _fq88_leg(p, c, "safe"), "cbop", "safe_xcbop")


@_fq88("__pay_xcbop", "Doubt test: rank of PAY less its daily fit on the rank of CBOP / A_lag "
       "(FQ2a) (variant e)")  # fmt: skip
def fq88_pay_xcbop(p, c):
    return _fq88_x(p, c, _fq88_leg(p, c, "pay"), "cbop", "pay_xcbop")


@_fq88("__sp_xcbop", "Doubt test: rank of SAFE + PAY less its daily fit on the rank of CBOP / "
       "A_lag (FQ2a) (variant f)")  # fmt: skip
def fq88_sp_xcbop(p, c):
    return _fq88_x(p, c, _fq88_sum(p, c, ("safe", "pay")), "cbop", "sp_xcbop")


@_fq88("__safe_xmains", "Doubt test: SAFE at equal FQ2 and FQ86 mains ((CFO + R&D) / A_lag "
       "and the F-score level quantities), rank residual")  # fmt: skip
def fq88_safe_xmains(p, c):
    return _fq88_x(p, c, _fq88_leg(p, c, "safe"), "mains", "safe_xmains")


@_fq88("__pay_xmains", "Doubt test: PAY at equal FQ2 and FQ86 mains, rank residual")
def fq88_pay_xmains(p, c):
    return _fq88_x(p, c, _fq88_leg(p, c, "pay"), "mains", "pay_xmains")


@_fq88("__sp_xmains", "Doubt test: SAFE + PAY at equal FQ2 and FQ86 mains, rank residual")
def fq88_sp_xmains(p, c):
    return _fq88_x(p, c, _fq88_sum(p, c, ("safe", "pay")), "mains", "sp_xmains")


@_fq88("__safe_xprof", "SAFE at equal PROF (its own profitability leg), rank residual")
def fq88_safe_xprof(p, c):
    return _fq88_x(p, c, _fq88_leg(p, c, "safe"), "prof", "safe_xprof")


@_fq88("__pay_xprof", "PAY at equal PROF, rank residual")
def fq88_pay_xprof(p, c):
    return _fq88_x(p, c, _fq88_leg(p, c, "pay"), "prof", "pay_xprof")


@_fq88("__sp_xprof", "SAFE + PAY at equal PROF, rank residual")
def fq88_sp_xprof(p, c):
    return _fq88_x(p, c, _fq88_sum(p, c, ("safe", "pay")), "prof", "sp_xprof")


# components alone, as controls of the legs (FQ88 components, not FQ24's, FQ35's or FQ58's mains)


@_fq88("__ctrl_lev", "Control (SAFE component): -(lt_debt + debt_current) / assets")
def fq88_ctrl_lev(p, c):
    return _fq88_comp(p, c, "lev")


@_fq88("__ctrl_osc", "Control (SAFE component, FQ35a minimal): -Ohlson O-score")
def fq88_ctrl_osc(p, c):
    return _fq88_comp(p, c, "osc")


@_fq88("__ctrl_evol", "Control (SAFE component, FQ24b minimal): -std of seasonal changes in "
       "quarterly net income over average assets, 12 changes (release-dated)")  # fmt: skip
def fq88_ctrl_evol(p, c):
    return _fq88_comp(p, c, "evol")


@_fq88("__ctrl_iss", "Control (PAY component): -equity issued (TTM) / market cap")
def fq88_ctrl_iss(p, c):
    return _fq88_comp(p, c, "iss")


@_fq88("__ctrl_npu", "Control (PAY component, FQ58b): (dividends + buybacks - equity issued) "
       "/ market cap, TTM")  # fmt: skip
def fq88_ctrl_npu(p, c):
    return _fq88_comp(p, c, "npu")


@_fq88("__ctrl_pay3", "Control (PAY component): 3-year net payout / 3-year gross profit")
def fq88_ctrl_pay3(p, c):
    return _fq88_comp(p, c, "pay3")


# expression variants of the total


@_fq88("__vs", "The total sized by inverse volatility", scale="vol")
def fq88_vs(p, c):
    return _fq88_sum(p, c, ("prof", "safe", "pay"))


@_fq88("__ir", "The total with each component ranked within its 2-digit SIC (irank) instead "
       "of across the universe")  # fmt: skip
def fq88_ir(p, c):
    return _fq88_sum(p, c, ("prof", "safe", "pay"), how="i")


@_fq88("__mkt", "The total neutralised to market and styles instead of industry (the paper "
       "ranks across the whole market)", neutral="market+style")  # fmt: skip
def fq88_mkt(p, c):
    return _fq88_sum(p, c, ("prof", "safe", "pay"))


@_fq88("__small", "The total outside the 1,000 largest names only", gated=True)
def fq88_small(p, c):
    return ops.gate(_fq88_sum(p, c, ("prof", "safe", "pay")), ~_fq53_top(c))


@_fq88("__big", "The total in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq88_big(p, c):
    return ops.gate(_fq88_sum(p, c, ("prof", "safe", "pay")), _fq53_top(c))


# second round, after the first results: PROF carries the total (0.91 alone against 0.55); PAY
# loses (-0.22) through its issuance component (-0.65: in 2012-2021 equity issuers, largely
# research firms, outran their fundamentals, as FQ86's check 7 found); SAFE earns 0.45 alone but
# little at equal profitability. So: the total without PAY, PAY without issuance, sizing by
# inverse volatility, the research firms out (FQC16), and leverage, the strongest SAFE component,
# at equal profitability.


def _fq88_part(p, c: Ctx, comps: tuple[str, ...], key: str) -> np.ndarray:
    """A leg built from the components ``comps`` only: z of the mean of their z-scored ranks,
    at least half present."""

    def f():
        zs = (_fq88_zr(_fq88_comp(p, c, k), c) for k in comps)
        mean = _fq66_mean(zs, need=(len(comps) + 1) // 2)
        return ops.cs_zscore(mean, c.univ & _fq53_exfin(c), clip=None).astype(np.float32)

    return c.get(f"r2fq88_part_{key}", f)


@_fq88("__ps", "PROF + SAFE: the total without the payout leg")
def fq88_ps(p, c):
    return _fq88_sum(p, c, ("prof", "safe"))


@_fq88("__ps_vs", "PROF + SAFE sized by inverse volatility", scale="vol")
def fq88_ps_vs(p, c):
    return _fq88_sum(p, c, ("prof", "safe"))


@_fq88("__prof_vs", "Control: PROF leg sized by inverse volatility", scale="vol")
def fq88_prof_vs(p, c):
    return _fq88_leg(p, c, "prof")


@_fq88("__safe_vs", "SAFE leg sized by inverse volatility", scale="vol")
def fq88_safe_vs(p, c):
    return _fq88_leg(p, c, "safe")


@_fq88("__pay_noiss", "PAY without the issuance component: net payout yield (FQ58b) and "
       "3-year net payout / 3-year gross profit, at least one present")  # fmt: skip
def fq88_pay_noiss(p, c):
    return _fq88_part(p, c, ("npu", "pay3"), "pay_noiss")


@_fq88("__noiss", "PROF + SAFE + PAY with PAY built without the issuance component")
def fq88_noiss(p, c):
    s = _fq88_sum(p, c, ("prof", "safe"))
    return s + _fq88_part(p, c, ("npu", "pay3"), "pay_noiss")


@_fq88("__xres", "The total without pre-revenue research firms (TTM revenue under twice R&D, "
       "FQC16): they fail the profit, safety and issuance tests by design")  # fmt: skip
def fq88_xres(p, c):
    return np.where(_research(c), np.nan, _fq88_sum(p, c, ("prof", "safe", "pay"))).astype(
        np.float32
    )


@_fq88("__ps_xres", "PROF + SAFE without pre-revenue research firms (FQC16)")
def fq88_ps_xres(p, c):
    return np.where(_research(c), np.nan, _fq88_sum(p, c, ("prof", "safe"))).astype(np.float32)


@_fq88("__lev_xprof", "Leverage (-debt / assets) at equal PROF, rank residual")
def fq88_lev_xprof(p, c):
    return _fq88_x(p, c, _fq88_comp(p, c, "lev"), "prof", "lev_xprof")


@_fq88("__lev_xmains", "Leverage (-debt / assets) at equal FQ2 and FQ86 mains, rank residual")
def fq88_lev_xmains(p, c):
    return _fq88_x(p, c, _fq88_comp(p, c, "lev"), "mains", "lev_xmains")


# third round: the catalogue predicts residual safety earns mainly in falling markets. Split by
# the equal-weighted universe's return over the previous 63 sessions (known at t), SAFE at equal
# FQ2 and FQ86 mains earned 1.90 when it was negative (24% of sessions) and -1.06 otherwise. The
# timed forms hold the leg only on such sessions (no position otherwise); added after that split.


def _fq88_fall(p, c: Ctx, w: int = 63) -> np.ndarray:
    """(T, 1) True on sessions where the summed equal-weighted universe return of the ``w``
    sessions before (t - w .. t - 1, all known at t) is negative."""
    r = np.where(c.univ, p.ret, np.nan)
    n = np.isfinite(r).sum(axis=1)
    s = np.nansum(r, axis=1, dtype=np.float64)
    ew = np.where(n > 0, s / np.maximum(n, 1), 0.0)
    cs = np.concatenate([[0.0], np.cumsum(ew)])
    t = np.arange(ew.size)
    trail = np.where(t >= w, cs[t] - cs[np.maximum(t - w, 0)], np.nan)
    return (trail < 0)[:, None]


@_fq88("__safe_fall", "SAFE leg held only on sessions after a falling market (equal-weighted "
       "universe return over the previous 63 sessions below 0); no position otherwise")  # fmt: skip
def fq88_safe_fall(p, c):
    return np.where(_fq88_fall(p, c), _fq88_leg(p, c, "safe"), np.nan).astype(np.float32)


@_fq88("__safe_xmains_fall", "SAFE at equal FQ2 and FQ86 mains (rank residual), held only on "
       "sessions after a falling market (previous 63 sessions); no position otherwise")  # fmt: skip
def fq88_safe_xmains_fall(p, c):
    x = _fq88_x(p, c, _fq88_leg(p, c, "safe"), "mains", "safe_xmains")
    return np.where(_fq88_fall(p, c), x, np.nan).astype(np.float32)


# --------------------------------------------------------------------------- FQ89 believable_earnings_composite
# Each check on earnings (cash received, tax paid, stock pay counted, no serial one-offs, few
# losses) is noisy alone; a firm that passes all of them has profits that are real and
# repeatable, while the market prices the reported number. Report:
# docs/alpha_research/reports/fu_levels/FQ89.md.
# Components (catalogue), each ranked within its 2-digit SIC (irank, FQ66's builder), mean of
# those present, at least 3 of 6, ex-financials: CBOP / A_lag (FQ2a, FQ2's frame); 12-quarter cash
# backing (FQ29a, FQ29's frame); tax-backed earnings (FQ67a before its ``ind``); minus the
# stock-pay burden (FQ4a, FQ4's frame); minus the loss frequency (FQ26a); minus serial special
# items (FQ15a, 12 quarters). FQ15, FQ26 and FQ67 are built here in minimal catalogue form, as
# FQ89 components (registered as FQ89 controls, not as those theses' mains).
# Timing (decision 15): every component keeps its own availability, laid on the panel
# separately, so on a session the composite combines each component's latest known value. The
# new frames: tax, one row per (cik, period end) with TTM pretax income and a cash-tax item
# tagged, t_Q = the later of the pretax income's ``avail`` and the first tax item's; loss
# frequency, one row per (cik, quarter) with ``net_income_q`` tagged, t_Q its ``avail`` (the
# earnings release where there is one); special items, one row per (cik, quarter) with
# ``revenue_q`` and assets tagged, t_Q the later ``avail`` (the 10-Q or 10-K, never the release
# alone). In each, a lagged quarter or any other input counts only if public by t_Q. Input rows
# whose period end is less than 10 days before their ``avail`` are dropped (FQ16).
# Look-back (decision 12): the tax ratio reads TTM items 8 quarters back (12 quarters of
# flows); loss frequency and special items read 12 quarters and are blanked on sessions more
# than 1,440 calendar days after their oldest input's ``avail`` (as FQ29). Inside the 4-year cap.

_FQ89_COMPS = ("cbop", "cb3", "tax", "sbc", "loss", "spec")
_FQ89_CONF = ("cb3", "tax", "sbc")  # variant c: the confirmation items, no profitability level
_FQ89_N = 12  # quarters in the loss-frequency and special-item windows (at least 6 present)
_FQ89_MAX_AGE = 1440  # calendar days, oldest input avail to session (< 1,008 sessions)
_FQ89_CHG = ("restructuring_q", "asset_impairment_q", "goodwill_impairment_q")


def _fq89_tau(end: pl.Expr) -> pl.Expr:
    return pl.when(end < pl.lit(_FQ49_TAX)).then(0.35).otherwise(0.21)


def _fq89_tcja(end: pl.Expr) -> pl.Expr:
    return (end >= pl.lit(_FQ66_TCJA[0])) & (end <= pl.lit(_FQ66_TCJA[1]))


def _fq89_tax_frame() -> pl.DataFrame:
    """FQ67a: one row per (cik, period end) with TTM pretax income and ``taxes_paid_ttm`` or
    ``tax_current_ttm`` tagged; t_Q = the later of the pretax income's ``avail`` and the first
    tax item's. At lags k = 0, 4, 8 quarters: TAXP_k = cash taxes paid, else current tax (each
    counted only if public by t_Q), TI_k = TAXP_k / TAU (by the lag's period end), PT_k = TTM
    pretax income; a lag counts if both are known and its period end is outside the TCJA window.
    ``r`` = sum TI / sum PT clipped to [0, 2], at least 2 lags, sum PT > 0 (else NaN)."""
    from veyra.research.alphas.dx import _fn_data as D

    tp, tc, pt = "taxes_paid_ttm", "tax_current_ttm", "pretax_income_ttm"
    cols = (tp, tc, pt)
    w = _fq66_wide(list(cols))
    has = pl.col(pt).is_not_null() & (pl.col(tp).is_not_null() | pl.col(tc).is_not_null())
    out = w.filter(has).with_columns(
        _mx(f"{pt}__av", pl.min_horizontal(f"{tp}__av", f"{tc}__av")).alias("tq")
    )
    for k in (4, 8):
        j = D.lag_join(w, list(cols), k).select(
            "cik", "end", pl.col("end_l").alias(f"end_{k}"),
            *[pl.col(f"{c}__l").alias(f"{c}_{k}") for c in cols],
            *[pl.col(f"{c}__av__l").alias(f"{c}_{k}__av") for c in cols],
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")

    def get(it: str, k: int) -> pl.Expr:
        if k == 0:
            return pl.when(pl.col(f"{it}__av") <= tq).then(pl.col(it))
        return pl.when(pl.col(f"{it}_{k}__av") <= tq).then(pl.col(f"{it}_{k}"))

    tis, pts, oks = [], [], []
    for k in (0, 4, 8):
        end = pl.col("end") if k == 0 else pl.col(f"end_{k}")
        taxp = pl.coalesce(get(tp, k), get(tc, k))
        ptk = get(pt, k)
        ok = taxp.is_not_null() & ptk.is_not_null() & ~_fq89_tcja(end).fill_null(True)
        oks.append(ok)
        tis.append(pl.when(ok).then(taxp / _fq89_tau(end)).otherwise(0.0))
        pts.append(pl.when(ok).then(ptk).otherwise(0.0))
    n = pl.sum_horizontal(*[o.cast(pl.Int32) for o in oks])
    spt, sti = pl.sum_horizontal(*pts), pl.sum_horizontal(*tis)
    r = pl.when((n >= 2) & (spt > 0)).then((sti / spt).clip(0.0, 2.0))
    return out.select("cik", "end", tq.alias("av"), r.alias("r"))


def _fq89_loss_frame() -> pl.DataFrame:
    """FQ26a: one row per (cik, quarter) with ``net_income_q`` tagged, t_Q its ``avail``.
    Over the quarter and the 11 before it (each counted only if public by t_Q; at least 6),
    ``lf`` = -(quarters with a loss) / (quarters counted); ``old`` the earliest ``avail`` used."""
    from veyra.research.alphas.dx import _fn_data as D

    ni = "net_income_q"
    w = _fq66_wide([ni])
    out = w.filter(pl.col(ni).is_not_null()).with_columns(
        pl.col(f"{ni}__av").alias("tq"), pl.col(ni).alias("v_0"), pl.col(f"{ni}__av").alias("a_0")
    )
    for k in range(1, _FQ89_N):
        j = D.lag_join(w, [ni], k).select(
            "cik", "end", pl.col(f"{ni}__l").alias(f"v_{k}"), pl.col(f"{ni}__av__l").alias(f"a_{k}")
        )
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")
    vs = [pl.when(pl.col(f"a_{k}") <= tq).then(pl.col(f"v_{k}")) for k in range(_FQ89_N)]
    n = pl.sum_horizontal(*[v.is_not_null().cast(pl.Int32) for v in vs])
    nl = pl.sum_horizontal(*[(v < 0).fill_null(False).cast(pl.Int32) for v in vs])
    old = pl.min_horizontal(
        *[pl.when(v.is_not_null()).then(pl.col(f"a_{k}")) for k, v in enumerate(vs)]
    )
    ok = n >= 6
    return out.select(
        "cik", "end", tq.alias("av"),
        pl.when(ok).then(-nl.cast(pl.Float64) / n.cast(pl.Float64)).alias("lf"),
        pl.when(ok).then(old).alias("old"),
    )  # fmt: skip


def _fq89_spec_frame() -> pl.DataFrame:
    """FQ15a: one row per (cik, quarter) with ``revenue_q`` and assets tagged, t_Q the later
    ``avail``. Over the quarter and the 11 before it, a quarter counts if its ``revenue_q`` is
    public by t_Q (at least 6). Its charge = restructuring + asset impairment + goodwill
    impairment (quarterly, each counted only if public by t_Q and positive; untagged = no
    charge); c_q = charge > 0.001 x that quarter's assets (public by t_Q, else the row's).
    FREQ = mean c_q; SIZE = sum of charges x 12 / quarters counted, over A_avg (assets now and 4
    quarters back if public, else now). ``ss`` = -FREQ x min(SIZE, 0.3); ``fr`` = -FREQ;
    ``old`` the earliest ``avail`` used."""
    from veyra.research.alphas.dx import _fn_data as D

    rev = "revenue_q"
    cols = (rev, "assets", *_FQ89_CHG)
    w = _fq66_wide(list(cols))
    core = pl.col(rev).is_not_null() & pl.col("assets").is_not_null()
    out = w.filter(core).with_columns(
        _mx(f"{rev}__av", "assets__av").alias("tq"),
        *[pl.col(c).alias(f"{c}_0") for c in cols],
        *[pl.col(f"{c}__av").alias(f"{c}_0__av") for c in cols],
    )
    for k in range(1, _FQ89_N):
        j = D.lag_join(w, list(cols), k).select(
            "cik", "end",
            *[pl.col(f"{c}__l").alias(f"{c}_{k}") for c in cols],
            *[pl.col(f"{c}__av__l").alias(f"{c}_{k}__av") for c in cols],
        )  # fmt: skip
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("tq")

    def get(it: str, k: int) -> pl.Expr:
        return pl.when(pl.col(f"{it}_{k}__av") <= tq).then(pl.col(f"{it}_{k}"))

    a0 = pl.when(pl.col("assets") > 0).then(pl.col("assets"))
    a4 = get("assets", 4)
    a_avg = pl.when(a4 > 0).then((a0 + a4) / 2).otherwise(a0)
    cnt, flags, chgs, olds = [], [], [], []
    for k in range(_FQ89_N):
        v = get(rev, k).is_not_null()
        ch = pl.sum_horizontal(
            *[_fq66_pos(pl.coalesce(get(it, k), pl.lit(0.0))) for it in _FQ89_CHG]
        )
        ak = get("assets", k)
        ak = pl.when(ak > 0).then(ak).otherwise(a0)
        cnt.append(v.cast(pl.Int32))
        flags.append((v & (ch > 0.001 * ak)).fill_null(False).cast(pl.Int32))
        chgs.append(pl.when(v).then(ch).otherwise(0.0))
        olds.append(pl.when(v).then(pl.col(f"{rev}_{k}__av")))
    n = pl.sum_horizontal(*cnt)
    ok = (n >= 6) & a_avg.is_not_null()
    freq = pl.sum_horizontal(*flags).cast(pl.Float64) / n.cast(pl.Float64)
    size = pl.sum_horizontal(*chgs) * _FQ89_N / n.cast(pl.Float64) / a_avg
    return out.select(
        "cik", "end", tq.alias("av"),
        pl.when(ok).then(-freq * pl.min_horizontal(size, pl.lit(0.3))).alias("ss"),
        pl.when(ok).then(-freq).alias("fr"),
        pl.when(ok).then(pl.min_horizontal(*olds)).alias("old"),
    )  # fmt: skip


_FQ89_FRAMES = {"tax": _fq89_tax_frame, "loss": _fq89_loss_frame, "spec": _fq89_spec_frame}


def _fq89_lay(p, fr: str, q: str) -> np.ndarray:
    """Column ``q`` of FQ89 frame ``fr`` laid on the panel (latest row available by the
    session, NaN where that row lacks ``q``), uncached; ``old`` as day numbers."""
    from veyra.research.alphas.dx import _fn_data as D

    key = f"fq89{fr}"
    df = _FRAME.get(key)
    if df is None:
        df = _FRAME[key] = _FQ89_FRAMES[fr]()
    x = pl.col(q).cast(pl.Int32) if q == "old" else pl.col(q)
    return D.lay(p, df.select("cik", "end", x.alias("x"), pl.col("av").alias("avail")))[0]


def _fq89_q(p, c: Ctx, fr: str, q: str) -> np.ndarray:
    """FQ89 frame quantity on the panel, cached; the loss and special-item quantities are
    blanked where their oldest input is more than ``_FQ89_MAX_AGE`` calendar days old."""

    def f():
        v = _fq89_lay(p, fr, q)
        if fr != "tax":
            day = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
            with np.errstate(invalid="ignore"):
                v = np.where(day - _fq89_lay(p, fr, "old") <= _FQ89_MAX_AGE, v, np.nan)
        return v.astype(np.float32)

    return c.get(f"r2fq89_lay_{fr}_{q}", f)


def _fq89_comp(p, c: Ctx, k: str) -> np.ndarray:
    """Component ``k`` (raw, higher = more believable earnings), NaN for financials and unknown
    SIC; built on a lean view of the context (nothing new cached)."""
    cl = _Fq66Lean(c)
    if k == "cbop":
        x = _fq2_val(p, cl, "cbop_al")
    elif k == "cb3":
        x = _fq29_val(p, cl, "acc12")
    elif k == "sbc":
        x = -_fq4_val(p, cl, "b_gp")
    elif k == "tax":
        x = _fq89_q(p, cl, "tax", "r")
    elif k == "loss":
        x = _fq89_q(p, cl, "loss", "lf")
    elif k == "spec":
        x = _fq89_q(p, cl, "spec", "ss")
    else:
        raise KeyError(k)
    return np.where(_fq53_exfin(c), x, np.nan).astype(np.float32)


def _fq89_rank(p, c: Ctx, k: str, how: str = "i") -> np.ndarray:
    """Component ``k`` ranked within industry (``how`` "i") or across the ex-financial
    universe ("x"), cached."""
    return c.get(f"r2fq89_r{how}_{k}", lambda: _fq66_rank_of(_fq89_comp(p, c, k), c, how))


def _fq89_mean(p, c: Ctx, ks: tuple[str, ...], how: str = "i") -> np.ndarray:
    """Mean of the components' ranks, at least half of them (rounded up) present."""
    return _fq66_mean((_fq89_rank(p, c, k, how) for k in ks), need=(len(ks) + 1) // 2)


def _fq89_main(p, c: Ctx) -> np.ndarray:
    return c.get("r2fq89_main", lambda: _fq89_mean(p, c, _FQ89_COMPS))


def _fq89_drop(p, c: Ctx, k: str) -> np.ndarray:
    return _fq89_mean(p, c, tuple(x for x in _FQ89_COMPS if x != k))


def _fq89_x(p, c: Ctx, y: np.ndarray, on: str, key: str) -> np.ndarray:
    """Rank of ``y`` less its daily cross-sectional OLS fit on the ranks of the controls ``on``:
    "cbop" CBOP / A_lag (FQ2a); "mains" FQ2's main quantity (CFO + R&D) / A_lag, FQ86's main
    score (mean rank of its level quantities) and FQ88's PROF leg."""
    if on == "cbop":
        xs = [_fq2_val(p, c, "cbop_al")]
    else:
        xs = [
            _fq2_val(p, c, "cfo_al"),
            _fq86_cont_part(p, c, _FQ86_LEVEL, "lvl"),
            _fq88_leg(p, c, "prof"),
        ]
    return _fq46_resid(p, c, y, xs, f"fq89_{key}")


def _fq89(name: str, desc: str, **kw):
    return alpha(
        f"r2_fq89_believable_earnings_composite{name}", FAMILY, "FQ89", desc, horizon="6-12m", **kw
    )


@_fq89("", "Believable earnings: mean within-industry rank of CBOP / A_lag (FQ2a), 12-quarter "
       "cash backing (FQ29a), tax-backed earnings (FQ67a), -stock-pay burden (FQ4a), -loss "
       "frequency (FQ26a) and -serial special items (FQ15a), at least 3 present; ex-financials "
       "(variant a)")  # fmt: skip
def fq89_main(p, c):
    return _fq89_main(p, c)


@_fq89("__drop_cbop", "Drop-one (variant b): the composite without CBOP / A_lag")
def fq89_drop_cbop(p, c):
    return _fq89_drop(p, c, "cbop")


@_fq89("__drop_cb3", "Drop-one (variant b): the composite without the 12-quarter cash backing")
def fq89_drop_cb3(p, c):
    return _fq89_drop(p, c, "cb3")


@_fq89("__drop_tax", "Drop-one (variant b): the composite without tax-backed earnings")
def fq89_drop_tax(p, c):
    return _fq89_drop(p, c, "tax")


@_fq89("__drop_sbc", "Drop-one (variant b): the composite without the stock-pay burden")
def fq89_drop_sbc(p, c):
    return _fq89_drop(p, c, "sbc")


@_fq89("__drop_loss", "Drop-one (variant b): the composite without the loss frequency")
def fq89_drop_loss(p, c):
    return _fq89_drop(p, c, "loss")


@_fq89("__drop_spec", "Drop-one (variant b): the composite without serial special items")
def fq89_drop_spec(p, c):
    return _fq89_drop(p, c, "spec")


@_fq89("__conf", "Confirmation only (variant c): mean within-industry rank of cash backing, "
       "tax-backed earnings and -stock-pay burden, at least 2 present (no profitability level)")  # fmt: skip
def fq89_conf(p, c):
    return _fq89_mean(p, c, _FQ89_CONF)


@_fq89("__xr", "The composite with each component ranked across the ex-financial universe "
       "(xrank) instead of within industry (variant d)")  # fmt: skip
def fq89_xr(p, c):
    return _fq89_mean(p, c, _FQ89_COMPS, how="x")


@_fq89("__vs", "The composite sized by inverse volatility", scale="vol")
def fq89_vs(p, c):
    return _fq89_main(p, c)


@_fq89("__ctrl_tax", "Control (component, FQ67a minimal): 3 years of cash taxes grossed up "
       "at the statutory rate over 3 years of pretax income, clipped to [0, 2]; ex-financials")  # fmt: skip
def fq89_ctrl_tax(p, c):
    return _fq89_comp(p, c, "tax")


@_fq89("__ctrl_loss", "Control (component, FQ26a minimal): -share of loss quarters in the last "
       "12 (release-dated net income, at least 6); ex-financials")  # fmt: skip
def fq89_ctrl_loss(p, c):
    return _fq89_comp(p, c, "loss")


@_fq89("__ctrl_spec", "Control (component, FQ15a minimal): -(share of quarters with a "
       "restructuring or impairment charge above 0.1% of assets) x min(charges / average "
       "assets, 0.3), 12 quarters; ex-financials")  # fmt: skip
def fq89_ctrl_spec(p, c):
    return _fq89_comp(p, c, "spec")


@_fq89("__xcbop", "Doubt test: rank of the composite less its daily fit on the rank of CBOP / "
       "A_lag (is it better than FQ2a alone?)")  # fmt: skip
def fq89_xcbop(p, c):
    return _fq89_x(p, c, _fq89_main(p, c), "cbop", "xcbop")


@_fq89("__xmains", "Doubt test: the composite at equal FQ2, FQ86 and FQ88 mains ((CFO + R&D) / "
       "A_lag, F-score level quantities, QMJ profitability leg), rank residual")  # fmt: skip
def fq89_xmains(p, c):
    return _fq89_x(p, c, _fq89_main(p, c), "mains", "xmains")


@_fq89("__conf_xmains", "Doubt test: the confirmation items (variant c) at equal FQ2, FQ86 and "
       "FQ88 mains, rank residual")  # fmt: skip
def fq89_conf_xmains(p, c):
    return _fq89_x(p, c, _fq89_mean(p, c, _FQ89_CONF), "mains", "conf_xmains")


@_fq89("__xres", "The composite without pre-revenue research firms (TTM revenue under twice "
       "R&D, FQC16): they fail the profit, loss and cash checks by design")  # fmt: skip
def fq89_xres(p, c):
    return np.where(_research(c), np.nan, _fq89_main(p, c)).astype(np.float32)


@_fq89("__small", "The composite outside the 1,000 largest names only", gated=True)
def fq89_small(p, c):
    return ops.gate(_fq89_main(p, c), ~_fq53_top(c))


@_fq89("__big", "The composite in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq89_big(p, c):
    return ops.gate(_fq89_main(p, c), _fq53_top(c))


# second round, after the first results: the composite earns 0.24 at h0, a third of CBOP / A_lag
# alone (0.73). Drop-one: without the stock-pay burden 0.79, without tax-backed earnings 0.39,
# without the loss frequency 0.47; without serial special items 0.03, without cash backing 0.02,
# without CBOP -0.06. Alone, tax-backed earnings lose (-0.45, IC t -2.4) and the loss frequency
# is flat (0.07). The composite's P&L correlates 0.67 with FQ66's value composite and 0.70 with
# the stock-pay burden: few losses, little stock pay and high cash taxes are value tilts, and value
# lost in 2012-2021. So: the four components that add (no stock pay, no tax), the thesis's "passes
# all of them" read literally (share of checks passed, the weakest check), and the composite at
# equal plain value.

_FQ89_XST = ("cbop", "cb3", "loss", "spec")  # without the stock-pay burden and tax-backed earnings


def _fq89_agg(p, c: Ctx, ks: tuple[str, ...], how: str) -> np.ndarray:
    """Across the components' within-industry ranks, at least half of them present: ``how``
    "pass" the share above their industry median (rank > 0), "min" the lowest rank."""
    n = acc = None
    for k in ks:
        r = _fq89_rank(p, c, k)
        fin = np.isfinite(r)
        if n is None:
            n = np.zeros(r.shape, dtype=np.int8)
            acc = np.full(r.shape, np.inf if how == "min" else 0.0, dtype=np.float32)
        n += fin
        if how == "min":
            acc = np.where(fin, np.minimum(acc, r), acc).astype(np.float32)
        else:
            acc += (fin & (r > 0)).astype(np.float32)
    ok = n >= (len(ks) + 1) // 2
    with np.errstate(invalid="ignore", divide="ignore"):
        out = acc if how == "min" else acc / n
    return np.where(ok, out, np.nan).astype(np.float32)


@_fq89("__xst", "The composite of CBOP / A_lag, cash backing, -loss frequency and -serial special "
       "items, at least 2 present (without the stock-pay burden and tax-backed earnings)")  # fmt: skip
def fq89_xst(p, c):
    return _fq89_mean(p, c, _FQ89_XST)


@_fq89("__xst_vs", "__xst sized by inverse volatility", scale="vol")
def fq89_xst_vs(p, c):
    return _fq89_mean(p, c, _FQ89_XST)


@_fq89("__drop_sbc_vs", "__drop_sbc sized by inverse volatility", scale="vol")
def fq89_drop_sbc_vs(p, c):
    return _fq89_drop(p, c, "sbc")


@_fq89("__pass", "Share of the six checks passed (component above its industry median), at "
       "least 3 computable: the thesis's 'passes all of them' read literally")  # fmt: skip
def fq89_pass(p, c):
    return _fq89_agg(p, c, _FQ89_COMPS, "pass")


@_fq89("__min", "The weakest check: the lowest within-industry rank of the six components, at "
       "least 3 computable")  # fmt: skip
def fq89_min(p, c):
    return _fq89_agg(p, c, _FQ89_COMPS, "min")


@_fq89("__pass_xst", "__pass over the four components of __xst (at least 2 computable)")
def fq89_pass_xst(p, c):
    return _fq89_agg(p, c, _FQ89_XST, "pass")


@_fq89("__xval", "Rank of the composite less its daily fit on the rank of the old value "
       "composite (FQ66's like-for-like rebuild: book, earnings, CFO, sales to price, EBIT / "
       "EV): believable earnings at equal valuation")  # fmt: skip
def fq89_xval(p, c):
    return _fq46_resid(p, c, _fq89_main(p, c), [_fq66_old(p, c)], "fq89_xval")


@_fq89("__xst_xcbop", "Doubt test: __xst at equal CBOP / A_lag (FQ2a), rank residual")
def fq89_xst_xcbop(p, c):
    return _fq89_x(p, c, _fq89_mean(p, c, _FQ89_XST), "cbop", "xst_xcbop")


@_fq89("__xst_xmains", "Doubt test: __xst at equal FQ2, FQ86 and FQ88 mains, rank residual")
def fq89_xst_xmains(p, c):
    return _fq89_x(p, c, _fq89_mean(p, c, _FQ89_XST), "mains", "xst_xmains")


# third round, after the second: without the stock-pay burden and tax-backed earnings (__xst) the
# composite earns 0.97 (1.15 sized by inverse volatility), above CBOP / A_lag alone (0.73), and
# its P&L no longer leans on value (correlation -0.08 with FQ66). __xst was chosen after the
# drop-one table, so: a plateau over its own drop-one, xrank, and the size halves.


@_fq89("__xst_drop_loss", "__xst without the loss frequency: CBOP / A_lag, cash backing and "
       "-serial special items, at least 2 present")  # fmt: skip
def fq89_xst_drop_loss(p, c):
    return _fq89_mean(p, c, ("cbop", "cb3", "spec"))


@_fq89("__xst_drop_spec", "__xst without serial special items: CBOP / A_lag, cash backing and "
       "-loss frequency, at least 2 present")  # fmt: skip
def fq89_xst_drop_spec(p, c):
    return _fq89_mean(p, c, ("cbop", "cb3", "loss"))


@_fq89("__xst_xr", "__xst with each component ranked across the ex-financial universe (xrank)")
def fq89_xst_xr(p, c):
    return _fq89_mean(p, c, _FQ89_XST, how="x")


@_fq89("__xst_small", "__xst outside the 1,000 largest names only", gated=True)
def fq89_xst_small(p, c):
    return ops.gate(_fq89_mean(p, c, _FQ89_XST), ~_fq53_top(c))


@_fq89("__xst_big", "__xst in the 1,000 largest names by previous-close market cap only",
       gated=True)  # fmt: skip
def fq89_xst_big(p, c):
    return ops.gate(_fq89_mean(p, c, _FQ89_XST), _fq53_top(c))


# --------------------------------------------------------------------------- FQ90 profit_threshold_cross
# Many holders need positive trailing earnings (index eligibility, quality and value screens).
# When a firm's four-quarter net income first turns positive, the set of possible holders
# widens and buying follows over weeks; release dating gives the day. Report:
# docs/alpha_research/reports/fu_levels/FQ90.md.
# Frame (decision 15): one row per (cik, quarter) with the flow tagged (``net_income_q``,
# release-dated; ``op_income_q`` or FCF = ``cfo_q`` - nz(``capex_q``), 10-Q dated), dated t_Q =
# its own ``avail``. Near-duplicate period ends (within 20 days) keep the first published. Each
# lagged quarter (1-11, ``lag_join``: matched over rows where the flow is present, first-published
# row of a period) counts only if public by t_Q, so no row moves later. Values are as first
# reported (the table never replaces them with restatements). S4_j = the sum of quarters j .. j+3
# (all four known), j = 0 .. 8. Input rows whose period end is less than 10 days before their
# ``avail`` are dropped (FQ16). Incl. financials.
# Events: up = S4_0 > 0, the latest quarter > 0, and S4_j <= 0 at every observed j = 1 .. L (at
# least 3/4 of L observed); down = S4_0 < 0 after S4_j > 0 at every observed j = 1 .. L. An event
# is laid from t_Q (the session the quarter is usable); score = sign x exp(-age / h), 0 after 3h;
# names without a live event 0; sessions with fewer than 20 live universe names have no position.
# Look-back (decision 12): 12 quarters of flows (about 3 years), inside the 4-year cap.

_FQ90_SRC = {"ni": "net_income_q", "oi": "op_income_q"}  # "fcf": cfo_q - nz(capex_q)
_FQ90_LAGS = 11  # lagged quarters read (S4 at j = 0 .. 8)
_FQ90_MIN_LIVE = 20  # live universe names a session needs for a position (analyst_actions G4)


def _fq90_dedup(df: pl.DataFrame, av: str) -> pl.DataFrame:
    """One row per firm and quarter: where a firm's period ends fall within 20 days of each
    other, only the first published is kept (as FC8)."""
    new = (pl.col("cik") != pl.col("cik").shift(1)) | (
        (pl.col("end") - pl.col("end").shift(1)).dt.total_days() > 20
    )
    d = df.sort("cik", "end").with_columns(new.fill_null(True).cum_sum().alias("_g"))
    d = d.sort(av, "end", nulls_last=True).group_by("_g", maintain_order=True).first()
    return d.drop("_g").sort("cik", "end")


def _fq90_series(src: str) -> pl.DataFrame:
    """(cik, end, x, x__av): the quarterly flow ``src`` per period, deduplicated. FCF = CFO less
    capex (counted if public by the CFO's ``avail``, else 0), dated by the CFO."""
    if src == "fcf":
        w = _fq66_wide(["cfo_q", "capex_q"]).filter(pl.col("cfo_q").is_not_null())
        cx = pl.when(pl.col("capex_q__av") <= pl.col("cfo_q__av")).then(pl.col("capex_q"))
        s = w.select(
            "cik", "end", (pl.col("cfo_q") - cx.fill_null(0.0)).alias("x"),
            pl.col("cfo_q__av").alias("x__av"),
        )  # fmt: skip
    else:
        it = _FQ90_SRC[src]
        s = _fq66_wide([it]).filter(pl.col(it).is_not_null())
        s = s.select("cik", "end", pl.col(it).alias("x"), pl.col(f"{it}__av").alias("x__av"))
    return _fq90_dedup(s, "x__av")


def _fq90_frame(src: str = "ni") -> pl.DataFrame:
    """Per (cik, quarter): ``av`` (t_Q), ``v0`` (the quarter's flow) and ``s4_0`` .. ``s4_8``
    (four-quarter sums ending j quarters back, each quarter counted only if public by t_Q)."""
    from veyra.research.alphas.dx import _fn_data as D

    key = f"fq90_{src}"
    if key in _FRAME:
        return _FRAME[key]
    s = _fq90_series(src)
    out = s.with_columns(pl.col("x").alias("v_0"))
    for k in range(1, _FQ90_LAGS + 1):
        j = D.lag_join(s, ["x"], k).select(
            "cik", "end", pl.col("x__l").alias(f"v_{k}"), pl.col("x__av__l").alias(f"a_{k}")
        )
        out = out.join(j, on=["cik", "end"], how="left")
    tq = pl.col("x__av")
    vs = [pl.col("v_0")] + [
        pl.when(pl.col(f"a_{k}") <= tq).then(pl.col(f"v_{k}")) for k in range(1, _FQ90_LAGS + 1)
    ]
    s4 = [(vs[j] + vs[j + 1] + vs[j + 2] + vs[j + 3]).alias(f"s4_{j}") for j in range(9)]
    _FRAME[key] = out.select("cik", "end", tq.alias("av"), pl.col("x").alias("v0"), *s4)
    return _FRAME[key]


def _fq90_events(src: str = "ni", n: int = 8) -> pl.DataFrame:
    """Event rows of the frame: (cik, end, av, sign, s4): +1 where the four-quarter sum turns
    positive (the latest quarter positive too) after ``n`` quarters at or below 0, -1 where it
    turns negative after ``n`` quarters above 0 (at least 3/4 of the ``n`` observed)."""
    f = _fq90_frame(src)
    prev = [pl.col(f"s4_{j}") for j in range(1, n + 1)]
    nobs = pl.sum_horizontal(*[x.is_not_null().cast(pl.Int32) for x in prev])
    npos = pl.sum_horizontal(*[(x > 0).fill_null(False).cast(pl.Int32) for x in prev])
    need = (3 * n + 3) // 4
    s0 = pl.col("s4_0")
    up = (s0 > 0) & (pl.col("v0") > 0) & (nobs >= need) & (npos == 0)
    dn = (s0 < 0) & (nobs >= need) & (npos == nobs)
    sign = pl.when(up).then(1.0).when(dn).then(-1.0).otherwise(0.0)
    return (
        f.select("cik", "end", "av", sign.alias("sign"), s0.alias("s4"))
        .filter(pl.col("sign") != 0)
        .sort("cik", "end")
    )


def _fq90_ev(p, c: Ctx, src: str = "ni", n: int = 8) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The latest event of each name laid on the panel: (sign, age in sessions since the
    session its quarter became usable, S4 at the event); NaN where none. Cached."""
    from veyra.research.alphas.dx import _fn_data as D

    key = f"r2fq90_{src}_n{n}"

    def lay(col: str):
        def f():
            e = _fq90_events(src, n)
            x = "sign" if col == "age" else col
            v, since = D.lay(
                p, e.select("cik", "end", pl.col(x).alias("x"), pl.col("av").alias("avail"))
            )
            if col == "sign":
                return v.astype(np.float32)
            if col == "s4":
                return v
            t = np.arange(p.T)[:, None]
            return np.where(since >= 0, t - since, np.nan).astype(np.float32)

        return f

    sg = c.get(f"{key}_sign", lay("sign"))
    age = c.get(f"{key}_age", lay("age"))
    s4 = c.get(f"{key}_s4", lay("s4"))
    return sg, age, s4


def _fq90_score(
    p, c: Ctx, src: str = "ni", n: int = 8, h: int = 42, side: int = 0, sub=None,
    mag: bool = False,
) -> np.ndarray:  # fmt: skip
    """sign x exp(-age / h) for events of age below 3h (``side`` +1 / -1: that sign only),
    0 for universe names without a live event, NaN on sessions with fewer than
    ``_FQ90_MIN_LIVE`` live names. ``sub``: a mask the live events must be in (the score is then
    NaN outside it, for ``gated=True``). ``mag``: times the rank (0, 1] of |S4| / market cap at
    the previous close across the session's live events."""
    sg, age, s4 = _fq90_ev(p, c, src, n)
    with np.errstate(invalid="ignore"):
        live = c.univ & np.isfinite(sg) & (age < 3 * h)
        if side:
            live &= sg * side > 0
        if sub is not None:
            live &= sub
        x = np.where(live, sg * np.exp(-age / h), 0.0).astype(np.float32)
        if mag:
            m = np.abs(s4) / _fq53_mc(c)
            r = ops.cs_rank(np.where(live, m, np.nan), live) + 0.5
            x = np.where(live, x * np.where(np.isfinite(r), r, 0.5), 0.0).astype(np.float32)
    x = np.where(c.univ if sub is None else c.univ & sub, x, np.nan)
    x[live.sum(axis=1) < _FQ90_MIN_LIVE] = np.nan
    return x.astype(np.float32)


def _fq90(name: str, desc: str, **kw):
    return alpha(
        f"r2_fq90_profit_threshold_cross{name}", FAMILY, "FQ90", desc, horizon="1-3m", **kw
    )


@_fq90("", "Trailing-year net income (sum of the last four release-dated net_income_q) turns "
       "positive, latest quarter positive, after 8 quarters at or below 0 (+1), or turns "
       "negative after 8 quarters above 0 (-1); sign x exp(-age / 42) from the release, 0 after "
       "3h; incl. financials")  # fmt: skip
def fq90_main(p, c):
    return _fq90_score(p, c)


@_fq90("__h21", "As the catalogue form, decay h = 21 sessions (held 63)")
def fq90_h21(p, c):
    return _fq90_score(p, c, h=21)


@_fq90("__h84", "As the catalogue form, decay h = 84 sessions (held 252)")
def fq90_h84(p, c):
    return _fq90_score(p, c, h=84)


@_fq90("__n4", "As the catalogue form, previous streak of 4 quarters (at least 3 observed)")
def fq90_n4(p, c):
    return _fq90_score(p, c, n=4)


@_fq90("__n2", "As the catalogue form, previous streak of 2 quarters (both observed)")
def fq90_n2(p, c):
    return _fq90_score(p, c, n=2)


@_fq90("__up", "Up-events only (catalogue form, streak 8): one-signed, long the new profit makers")
def fq90_up(p, c):
    return _fq90_score(p, c, side=1)


@_fq90("__dn", "Down-events only (catalogue form, streak 8): one-signed, short the new loss makers")
def fq90_dn(p, c):
    return _fq90_score(p, c, side=-1)


@_fq90("__n4_up", "Up-events only, streak 4")
def fq90_n4_up(p, c):
    return _fq90_score(p, c, n=4, side=1)


@_fq90("__n4_dn", "Down-events only, streak 4")
def fq90_n4_dn(p, c):
    return _fq90_score(p, c, n=4, side=-1)


@_fq90("__z", "As the catalogue form, z-scored so the exp decay grades the bet", transform="z")
def fq90_z(p, c):
    return _fq90_score(p, c)


@_fq90("__mag", "Catalogue form times the rank of |trailing net income| / market cap among live "
       "events (magnitude variant), z-scored", transform="z")  # fmt: skip
def fq90_mag(p, c):
    return _fq90_score(p, c, mag=True)


@_fq90("__oi", "Operating income (op_income_q, 10-Q dated) in place of net income, streak 8")
def fq90_oi(p, c):
    return _fq90_score(p, c, src="oi")


@_fq90("__fcf", "Free cash flow (cfo_q - capex_q, 10-Q dated) in place of net income, streak 8")
def fq90_fcf(p, c):
    return _fq90_score(p, c, src="fcf")


@_fq90("__mkt", "As the catalogue form, neutralised to market and styles (a market-wide holder "
       "story, not an industry one)", neutral="market+style")  # fmt: skip
def fq90_mkt(p, c):
    return _fq90_score(p, c)


@_fq90("__big", "As the catalogue form, events in the 1,000 largest names (previous-close market "
       "cap) only", gated=True)  # fmt: skip
def fq90_big(p, c):
    return _fq90_score(p, c, sub=_fq53_top(c))


@_fq90("__small", "As the catalogue form, events outside the 1,000 largest names only", gated=True)
def fq90_small(p, c):
    return _fq90_score(p, c, sub=~_fq53_top(c))


@_fq90("__n4_big", "Streak 4, events in the 1,000 largest names only", gated=True)
def fq90_n4_big(p, c):
    return _fq90_score(p, c, n=4, sub=_fq53_top(c))


@_fq90("__n4_small", "Streak 4, events outside the 1,000 largest names only", gated=True)
def fq90_n4_small(p, c):
    return _fq90_score(p, c, n=4, sub=~_fq53_top(c))


@_fq90("__ctrl_sue", "Control: plain post-earnings drift, the latest release's eps_sue clipped at "
       "+-6, held until the next release")  # fmt: skip
def fq90_ctrl_sue(p, c):
    with np.errstate(invalid="ignore"):
        return np.clip(c.fund("eps_sue"), -6.0, 6.0).astype(np.float32)


# second round, after the first results: the catalogue form is flat (-0.08) and so are its
# net-income variants; the free-cash-flow version earns 0.53 (IC t 2.8), both sides positive. So:
# the free-cash-flow crossing over the catalogue's own grid (streak, sides, decay, size halves,
# market neutralisation), and the net-income up-events on a broader streak-2 book.


@_fq90("__fcf_n4", "Free-cash-flow crossing, streak 4 (at least 3 observed)")
def fq90_fcf_n4(p, c):
    return _fq90_score(p, c, src="fcf", n=4)


@_fq90("__fcf_h21", "Free-cash-flow crossing, decay h = 21 sessions (held 63)")
def fq90_fcf_h21(p, c):
    return _fq90_score(p, c, src="fcf", h=21)


@_fq90("__fcf_h84", "Free-cash-flow crossing, decay h = 84 sessions (held 252)")
def fq90_fcf_h84(p, c):
    return _fq90_score(p, c, src="fcf", h=84)


@_fq90("__fcf_up", "Free-cash-flow crossing, up-events only")
def fq90_fcf_up(p, c):
    return _fq90_score(p, c, src="fcf", side=1)


@_fq90("__fcf_dn", "Free-cash-flow crossing, down-events only")
def fq90_fcf_dn(p, c):
    return _fq90_score(p, c, src="fcf", side=-1)


@_fq90("__fcf_mkt", "Free-cash-flow crossing, neutralised to market and styles",
       neutral="market+style")  # fmt: skip
def fq90_fcf_mkt(p, c):
    return _fq90_score(p, c, src="fcf")


@_fq90("__fcf_big", "Free-cash-flow crossing, events in the 1,000 largest names only", gated=True)
def fq90_fcf_big(p, c):
    return _fq90_score(p, c, src="fcf", sub=_fq53_top(c))


@_fq90("__fcf_small", "Free-cash-flow crossing, events outside the 1,000 largest names only",
       gated=True)  # fmt: skip
def fq90_fcf_small(p, c):
    return _fq90_score(p, c, src="fcf", sub=~_fq53_top(c))


@_fq90("__n2_up", "Net-income up-events only, streak 2 (a broader up book)")
def fq90_n2_up(p, c):
    return _fq90_score(p, c, n=2, side=1)


# third round, after the second: the free-cash-flow crossing earns more on a streak of 4 (0.97)
# than of 8 (0.53), mostly from the down-events (FCF turning negative: 0.72 alone, up-events 0.06);
# net-income up-events improve as the book broadens (streak 8 / 4 / 2: 0.13 / 0.18 / 0.32). So: a
# plateau around the streak-4 FCF form (streak 2, sides, decay, market neutralisation, size halves)
# and the size halves of the streak-2 net-income up book (the catalogue predicts the larger half).


@_fq90("__fcf_n2", "Free-cash-flow crossing, streak 2 (both observed)")
def fq90_fcf_n2(p, c):
    return _fq90_score(p, c, src="fcf", n=2)


@_fq90("__fcf_n4_up", "Free-cash-flow crossing, streak 4, up-events only")
def fq90_fcf_n4_up(p, c):
    return _fq90_score(p, c, src="fcf", n=4, side=1)


@_fq90("__fcf_n4_dn", "Free-cash-flow crossing, streak 4, down-events only")
def fq90_fcf_n4_dn(p, c):
    return _fq90_score(p, c, src="fcf", n=4, side=-1)


@_fq90("__fcf_n4_h21", "Free-cash-flow crossing, streak 4, decay h = 21 sessions (held 63)")
def fq90_fcf_n4_h21(p, c):
    return _fq90_score(p, c, src="fcf", n=4, h=21)


@_fq90("__fcf_n4_h84", "Free-cash-flow crossing, streak 4, decay h = 84 sessions (held 252)")
def fq90_fcf_n4_h84(p, c):
    return _fq90_score(p, c, src="fcf", n=4, h=84)


@_fq90("__fcf_n4_mkt", "Free-cash-flow crossing, streak 4, neutralised to market and styles",
       neutral="market+style")  # fmt: skip
def fq90_fcf_n4_mkt(p, c):
    return _fq90_score(p, c, src="fcf", n=4)


@_fq90("__fcf_n4_big", "Free-cash-flow crossing, streak 4, events in the 1,000 largest names only",
       gated=True)  # fmt: skip
def fq90_fcf_n4_big(p, c):
    return _fq90_score(p, c, src="fcf", n=4, sub=_fq53_top(c))


@_fq90("__fcf_n4_small", "Free-cash-flow crossing, streak 4, events outside the 1,000 largest "
       "names only", gated=True)  # fmt: skip
def fq90_fcf_n4_small(p, c):
    return _fq90_score(p, c, src="fcf", n=4, sub=~_fq53_top(c))


@_fq90("__n2_up_big", "Net-income up-events, streak 2, in the 1,000 largest names only",
       gated=True)  # fmt: skip
def fq90_n2_up_big(p, c):
    return _fq90_score(p, c, n=2, side=1, sub=_fq53_top(c))


@_fq90("__n2_up_small", "Net-income up-events, streak 2, outside the 1,000 largest names only",
       gated=True)  # fmt: skip
def fq90_n2_up_small(p, c):
    return _fq90_score(p, c, n=2, side=1, sub=~_fq53_top(c))
