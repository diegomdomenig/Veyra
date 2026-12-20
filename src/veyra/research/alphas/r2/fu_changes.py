"""Round-2 alphas from the fu_changes catalogue (docs/alpha_research/ideas/fu_changes.md).

FC1 ``growth_accel_sur``: investors anchor on the level of growth and take a change in the
growth rate in slowly, so acceleration is followed by drift. The acceleration is the change
of the year-on-year growth from the previous quarter, scaled by the firm's own history of
accelerations. Report: docs/alpha_research/reports/fu_changes/FC1.md.

Timing (decision 1): every quantity is built per company x period end from the XBRL tables
and dated at the quarter's own value's ``avail`` (``revenue_q`` and ``net_income_q`` from
the earnings release when one came before the 10-Q, counted from its acceptance day if
accepted before 15:30; every other item from the filing date + 1 calendar day). A lagged
input (last year's value and assets, earlier quarters' growth, the standardisation history)
counts only if it was public by then, else it is missing; so no row moves later and what a
session shows never depends on a later filing (point-in-time fix 2026-12-18: the quantities
were dated by the latest ``avail`` of every input, lags included). Laid on the panel with
``dx._fn_data.lay``: row t shows the latest period whose own value was public by 15:30 of
t. Nothing of the price panel is read except the previous session's liquidity rank in the
conditioned variants.

Look-back (decision 12): the standardised acceleration reads 13 quarters back (the
acceleration of quarter q-8 compares growth of q-8 with q-9, i.e. values of q-12 and q-13),
the standardised two-quarter acceleration 14, the unscaled ones at most 8 (``__accm4``);
the seasonal-norm variant reads 16 quarters back. With the 60-session hold the oldest period
end read is about 3.6 years before the score date, inside the cap.
"""

from __future__ import annotations

import warnings

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "FU-C"

# --------------------------------------------------------------------------- FC1 building blocks

_FC1_HOLD = 60  # HOLD(score, 60) of the catalogue (D6)
_FRAME: dict[str, pl.DataFrame] = {}  # per-period frames, built once per process


def _mx(*cols: str | pl.Expr) -> pl.Expr:
    """Latest of the given availability columns, ignoring nulls (null if all are)."""
    return pl.max_horizontal(*[pl.col(c) if isinstance(c, str) else c for c in cols])


def _lag(df: pl.DataFrame, cols: list[str], k: int, suffix: str) -> pl.DataFrame:
    """``dx._fn_data.lag_join`` of ``cols`` k quarters back, the lagged columns renamed
    ``<col><suffix>`` and ``<col>__av<suffix>`` (so several lags can sit side by side)."""
    from veyra.research.alphas.dx import _fn_data as D

    out = D.lag_join(df, cols, k).drop("end_l")
    ren = {f"{c}__l": f"{c}{suffix}" for c in cols}
    ren |= {f"{c}__av__l": f"{c}__av{suffix}" for c in cols}
    return out.rename(ren)


def _standardise(df: pl.DataFrame, col: str, nlags: int = 8, min_n: int = 4) -> pl.DataFrame:
    """``col / sd`` (D4 recipe): sd = the standard deviation of the firm's previous
    ``nlags`` values of ``col`` (quarters q-1 ... q-nlags, at least ``min_n``), floored at
    20% of their mean absolute value; clipped to +-6. Adds ``<col>_sur`` and its
    availability ``<col>_sur__av``: the quarter's own date ``<col>__av``. A previous value
    counts only if it was public by then (one first published later is missing), so no row
    moves later and what a session shows never depends on a later filing (point-in-time fix
    2026-12-18; FC10's rule). A quarter without a score hides older ones on the panel."""
    base = df.select("cik", "end", col, f"{col}__av")
    w = base
    for k in range(1, nlags + 1):
        w = w.join(
            _lag(base, [col], k, f"_{k}").select("cik", "end", f"{col}_{k}", f"{col}__av_{k}"),
            on=["cik", "end"],
            how="left",
        )
    own = pl.col(f"{col}__av")
    h = np.column_stack([
        w.select(pl.when(pl.col(f"{col}__av_{k}") <= own).then(pl.col(f"{col}_{k}")))
        .to_series().cast(pl.Float64).fill_null(np.nan).to_numpy()
        for k in range(1, nlags + 1)
    ])  # fmt: skip
    h = np.where(np.isfinite(h), h, np.nan)
    n = np.isfinite(h).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        sd = np.nanstd(h, axis=1, ddof=1)
        floor = 0.2 * np.nanmean(np.abs(h), axis=1)
    sd = np.fmax(sd, floor)
    x = w[col].to_numpy().astype(np.float64)
    ok = (n >= min_n) & np.isfinite(x) & (sd > 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.where(ok, np.clip(x / sd, -6, 6), np.nan)
    return w.select(
        "cik", "end",
        pl.Series(f"{col}_sur", s),
        own.alias(f"{col}_sur__av"),
        # the scale itself, dated like the score (``__shrink``)
        pl.Series(f"{col}_sd", np.where(ok, sd, np.nan)),
        own.alias(f"{col}_sd__av"),
    )  # fmt: skip


def _growth(item: str, mode: str) -> pl.DataFrame:
    """Per (cik, end): ``g`` (year-on-year growth of quarterly ``item``) and ``acc = g -
    g[1]`` with their availability, rows only where ``item`` is reported.

    - ``mode="log"`` (revenue): ``G4(x) = ln(x / x[4])`` when both are positive, else
      ``(x - x[4]) / max(|x[4]|, 0.01 x assets[4])``; clipped to [-2, 2] (D3).
    - ``mode="assets"`` (profit lines): ``g = SD4(x) / assets[4]`` (D3, D5).
    - ``mode="diff"``: ``g = SD4(x)`` in dollars (scaled by market cap on the panel).

    Every quantity is dated at the quarter's own date ``y__av``; a lagged input (``x[4]``,
    ``assets[4]``, a previous quarter's growth) counts only if it was public by then, else it
    is missing (point-in-time fix 2026-12-18; FC10's rule).
    """
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide([item, "assets"]).rename({item: "y", f"{item}__av": "y__av"})
    # lags matched before keeping the rows with ``item``: assets a year back are matched over
    # every period end with assets, not only those whose ``item`` (perhaps first published
    # after t_Q) is in the data (point-in-time fix 2026-12-19)
    w = D.lag_join(w, ["y", "assets"], 4)
    w = w.filter(pl.col("y").is_not_null())
    own = pl.col("y__av")
    y = pl.col("y")
    y4 = pl.when(pl.col("y__av__l") <= own).then(pl.col("y__l"))
    a4 = pl.when((pl.col("assets__av__l") <= own) & (pl.col("assets__l") > 0))
    a4 = a4.then(pl.col("assets__l"))
    if mode == "log":
        pos = (y > 0) & (y4 > 0)
        den = pl.max_horizontal(y4.abs(), 0.01 * a4)
        g = pl.when(pos).then((y / y4).log()).otherwise((y - y4) / den).clip(-2.0, 2.0)
    elif mode == "diff":  # in dollars, for a price-scaled score
        g = y - y4
    elif mode == "assets":
        g = (y - y4) / a4
    else:
        raise ValueError(mode)
    ok = g.is_finite()
    w = w.select(
        "cik", "end", "y", "y__av",
        pl.when(ok).then(g).alias("g"),
        pl.col("y__av").alias("g__av"),
    )  # fmt: skip
    w = _lag(w, ["g"], 1, "_1")
    w = _lag(w, ["g"], 2, "_2")
    w = _lag(w, ["g"], 3, "_3")
    w = _lag(w, ["g"], 4, "_4")
    g = pl.col("g")
    gl = {k: pl.when(pl.col(f"g__av_{k}") <= own).then(pl.col(f"g_{k}")) for k in (1, 2, 3, 4)}
    m4 = (gl[1] + gl[2] + gl[3] + gl[4]) / 4
    return w.select(
        "cik", "end", "y", "y__av", "g", "g__av",
        (g - gl[1]).alias("acc"), own.alias("acc__av"),
        # two-quarter acceleration g - g[2] (``__acc2``)
        (g - gl[2]).alias("acc2"), own.alias("acc2__av"),
        # three-quarter acceleration g - g[3] and growth against the mean of the previous
        # four quarters' growth (``__acc3``, ``__accm4``)
        (g - gl[3]).alias("acc3"), own.alias("acc3__av"),
        (g - m4).alias("accm4"), own.alias("accm4__av"),
    )  # fmt: skip


def _accel_frame(item: str, mode: str) -> pl.DataFrame:
    """FC1 per (cik, end): ``acc_sur`` (the standardised acceleration), the raw ``acc`` and
    growth ``g``, each with ``__av``."""
    w = _growth(item, mode)
    s = _standardise(w, "acc")
    s2 = _standardise(w, "acc2")
    return w.join(s, on=["cik", "end"], how="left").join(s2, on=["cik", "end"], how="left")


def _seas_frame() -> pl.DataFrame:
    """FC1(f), two-year version: ``s = ln(rev / rev[1])`` minus the mean of the same fiscal
    quarter's sequential change one and two years earlier, standardised by its own previous
    7 values (at least 4). The catalogue's three-year norm would read 21 quarters back with
    its standardisation, past the 16-quarter cap of decision 12. Dated at the quarter's own
    revenue availability; a lagged value counts only if public by then (as ``_growth``)."""
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(["revenue_q"]).rename({"revenue_q": "y", "revenue_q__av": "y__av"})
    w = w.filter(pl.col("y").is_not_null())
    w = _lag(w, ["y"], 1, "_1")
    own = pl.col("y__av")
    y1 = pl.when(pl.col("y__av_1") <= own).then(pl.col("y_1"))
    pos = (pl.col("y") > 0) & (y1 > 0)
    w = w.select(
        "cik",
        "end",
        "y__av",
        pl.when(pos).then((pl.col("y") / y1).log()).alias("seq"),
        own.alias("seq__av"),
    )
    w = _lag(w, ["seq"], 4, "_4")
    w = _lag(w, ["seq"], 8, "_8")
    s4 = pl.when(pl.col("seq__av_4") <= own).then(pl.col("seq_4"))
    s8 = pl.when(pl.col("seq__av_8") <= own).then(pl.col("seq_8"))
    w = w.select("cik", "end", (pl.col("seq") - (s4 + s8) / 2).alias("s"), own.alias("s__av"))
    return _standardise(w, "s", nlags=7)


_LINES = {
    "rev": ("revenue_q", "log"),
    "gp": ("gross_profit_q", "assets"),
    "op": ("op_income_q", "assets"),
    "cfo": ("cfo_q", "assets"),
    "ni": ("net_income_q", "assets"),
    "ni_d": ("net_income_q", "diff"),
    "op_d": ("op_income_q", "diff"),
}


def _frame(key: str) -> pl.DataFrame:
    if key not in _FRAME:
        if key == "seas":
            _FRAME[key] = _seas_frame()
        elif key in ("rsue", "esue"):
            from veyra.research.alphas.dx import _fn_data as D

            f = D.long_items(["revenue_sue" if key == "rsue" else "eps_sue"])
            _FRAME[key] = f.select("cik", "end", pl.col("value").alias("sue"),
                                   pl.col("avail").alias("sue__av"))  # fmt: skip
        else:
            _FRAME[key] = _accel_frame(*_LINES[key])
    return _FRAME[key]


def _lay(p, frame: str, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of quantity ``q`` of a per-period frame on the panel: at each session
    the latest period whose own value was available by then (NaN values hide older periods);
    ``age`` = sessions since that value became available (NaN where none)."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _frame(frame)
    df = fr.select("cik", "end", pl.col(q).alias("x"), pl.col(f"{q}__av").alias("avail"))
    v, s = D.lay(p, df)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _laid(p, c: Ctx, frame: str, q: str) -> tuple[np.ndarray, np.ndarray]:
    """``_lay`` cached in the context (``r2fc1_v_<frame>_<q>`` and ``r2fc1_age_...``)."""
    kv, ka = f"r2fc1_v_{frame}_{q}", f"r2fc1_age_{frame}_{q}"
    if kv not in c.cached_keys() or ka not in c.cached_keys():
        v, a = _lay(p, frame, q)
        c.get(kv, lambda: v)
        c.get(ka, lambda: a)
    return c.get(kv, lambda: None), c.get(ka, lambda: None)


def _held(p, c: Ctx, frame: str, q: str, hold: int | None = _FC1_HOLD) -> np.ndarray:
    """``HOLD(v, hold)`` (D6): the value for ``hold`` sessions from its availability, NaN
    after (``hold=None``: a state signal, kept until the next period replaces it)."""
    v, a = _laid(p, c, frame, q)
    if hold is None:
        return v
    return np.where(a < hold, v, np.nan).astype(np.float32)


def _fc1(name: str, desc: str, **kw):
    return alpha(f"r2_fc1_growth_accel_sur{name}", FAMILY, "FC1", desc, horizon="1-3m", **kw)


# --------------------------------------------------------------------------- FC1, first batch


@_fc1("", "Revenue acceleration G4(rev) - G4(rev)[1] over the sd of its previous 8 quarterly "
      "values (at least 4, floored), clipped +-6; held 60 sessions from the release (FC1 a)")  # fmt: skip
def fc1_main(p, c):
    return _held(p, c, "rev", "acc_sur")


@_fc1("__gp", "Gross-profit acceleration: g = SD4(gross profit) / assets[4], (g - g[1]) "
      "standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 b)")  # fmt: skip
def fc1_gp(p, c):
    return _held(p, c, "gp", "acc_sur")


@_fc1("__op", "Operating-income acceleration: g = SD4(op income) / assets[4], (g - g[1]) "
      "standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 c)")  # fmt: skip
def fc1_op(p, c):
    return _held(p, c, "op", "acc_sur")


@_fc1("__cfo", "Operating-cash-flow acceleration: g = SD4(CFO) / assets[4], (g - g[1]) "
      "standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 e)")  # fmt: skip
def fc1_cfo(p, c):
    return _held(p, c, "cfo", "acc_sur")


def _mean_ranks(c: Ctx, xs: list[np.ndarray]) -> np.ndarray:
    """Mean of the available centred cross-sectional ranks (NaN where none)."""
    u = c.univ
    rs = np.stack([ops.cs_rank(x, u & np.isfinite(x)) for x in xs])
    with np.errstate(invalid="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(rs, axis=0).astype(np.float32)


@_fc1("__comp", "Mean of the centred ranks of the revenue, gross-profit and operating-income "
      "accelerations (each held 60 sessions), over those available (FC1 d)")  # fmt: skip
def fc1_comp(p, c):
    return _mean_ranks(c, [_held(p, c, k, "acc_sur") for k in ("rev", "gp", "op")])


@_fc1("__seas", "Revenue against a two-year seasonal norm: ln(rev / rev[1]) minus the mean of "
      "the same fiscal quarter's sequential change 1 and 2 years earlier, standardised by its "
      "previous 7 values; held 60 sessions from the release (FC1 f, capped)")  # fmt: skip
def fc1_seas(p, c):
    return _held(p, c, "seas", "s_sur")


@_fc1("__raw", "Unscaled revenue acceleration G4(rev) - G4(rev)[1]; held 60 sessions from the "
      "release (does the own-history scaling help?)")  # fmt: skip
def fc1_raw(p, c):
    return _held(p, c, "rev", "acc")


@_fc1("__ni", "Net-income acceleration: g = SD4(net income) / assets[4], (g - g[1]) "
      "standardised by its own previous 8 quarters; held 60 sessions from the release (the "
      "old fund_accel line)")  # fmt: skip
def fc1_ni(p, c):
    return _held(p, c, "ni", "acc_sur")


@_fc1("__ctrl_sue", "Control: revenue SUE (seasonal surprise, the level of the change rather "
      "than its acceleration), held 60 sessions from the release")  # fmt: skip
def fc1_ctrl_sue(p, c):
    return _held(p, c, "rsue", "sue")


# --------------------------------------------------------------------------- FC1, second batch
# planned with the first: the catalogue's predictions (first 20 sessions, positive growth in
# both quarters, the smaller half) and two questions: is acceleration more than the revenue
# surprise, and more than the level of growth?


def _resid(c: Ctx, y: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Per session, y minus its cross-sectional OLS fit on x (universe names with both);
    NaN where x is missing."""
    from veyra.research.alphas.dx import _fn_data as D

    r = D.cs_resid(y.astype(np.float64), x.astype(np.float64), c.univ)
    return np.where(np.isfinite(x), r, np.nan).astype(np.float32)


@_fc1("__fresh20", "The main score in the first 20 sessions after the release only (names "
      "outside at 0)", gated=True)  # fmt: skip
def fc1_fresh20(p, c):
    _, a = _laid(p, c, "rev", "acc_sur")
    return ops.gate(_held(p, c, "rev", "acc_sur"), a < 20)


@_fc1("__posg", "The main score where revenue grew year on year in both quarters (G4 > 0 now "
      "and a quarter earlier; names outside at 0)", gated=True)  # fmt: skip
def fc1_posg(p, c):
    g = _held(p, c, "rev", "g")
    acc = _held(p, c, "rev", "acc")
    # g[1] = g - acc
    return ops.gate(_held(p, c, "rev", "acc_sur"), (g > 0) & (g - acc > 0))


@_fc1("__small", "The main score in the less liquid half (63-session dollar volume, previous "
      "session) only", gated=True)  # fmt: skip
def fc1_small(p, c):
    return ops.gate(_held(p, c, "rev", "acc_sur"), ops.delay(c.liq_rank(63), 1) < 0)


@_fc1("__xsue", "The main score minus its cross-sectional fit on the revenue SUE (both held "
      "60 sessions): acceleration beyond the seasonal surprise")  # fmt: skip
def fc1_xsue(p, c):
    return c.get("r2fc1_xsue", lambda: _resid(c, _held(p, c, "rev", "acc_sur"),
                                              _held(p, c, "rsue", "sue")))  # fmt: skip


@_fc1("__xlev", "The main score minus its cross-sectional fit on the level of revenue growth "
      "G4: acceleration beyond the growth level investors anchor on")  # fmt: skip
def fc1_xlev(p, c):
    return c.get("r2fc1_xlev", lambda: _resid(c, _held(p, c, "rev", "acc_sur"),
                                              _held(p, c, "rev", "g")))  # fmt: skip


@_fc1("__state", "The main score kept until the next quarter replaces it (no 60-session hold)")
def fc1_state(p, c):
    return _held(p, c, "rev", "acc_sur", hold=None)


@_fc1("__z", "The main score, winsorised z-score instead of rank (weights the tails)",
      transform="z")  # fmt: skip
def fc1_z(p, c):
    return _held(p, c, "rev", "acc_sur")


@_fc1("__vs", "The main score sized by inverse volatility", scale="vol")
def fc1_vs(p, c):
    return _held(p, c, "rev", "acc_sur")


@_fc1("__ctrl_esue", "Control: EPS SUE (post-earnings drift), held 60 sessions from the release")
def fc1_ctrl_esue(p, c):
    return _held(p, c, "esue", "sue")


@_fc1("__xbase", "The main score minus its cross-sectional fit on last quarter's growth "
      "G4(rev)[1] (acceleration is partly the base effect: high growth a quarter ago "
      "predicts deceleration)")  # fmt: skip
def fc1_xbase(p, c):
    def f():
        g, acc = _held(p, c, "rev", "g"), _held(p, c, "rev", "acc")
        return _resid(c, _held(p, c, "rev", "acc_sur"), g - acc)

    return c.get("r2fc1_xbase", f)


# --------------------------------------------------------------------------- FC1, third batch
# after the first two: the unscaled acceleration beat the catalogue's own-history scaling
# (gross 0.69 vs 0.55), removing the base effect helped (0.65), little is left beyond the
# revenue surprise (0.25), the profit lines scaled by assets were flat while the old
# fund_accel was price-scaled, and cash-flow acceleration is a slow, different signal.


@_fc1("__raw_xbase", "Unscaled revenue acceleration minus its cross-sectional fit on last "
      "quarter's growth G4(rev)[1] (the two improvements together)")  # fmt: skip
def fc1_raw_xbase(p, c):
    def f():
        g, acc = _held(p, c, "rev", "g"), _held(p, c, "rev", "acc")
        return _resid(c, acc, g - acc)

    return c.get("r2fc1_raw_xbase", f)


@_fc1("__shrink", "Revenue acceleration over sd + the session's cross-sectional median sd "
      "(the own-history scale shrunk toward the typical one; between the main score and "
      "__raw)")  # fmt: skip
def fc1_shrink(p, c):
    acc, sd = _held(p, c, "rev", "acc"), _held(p, c, "rev", "acc_sd")
    with np.errstate(invalid="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(c.univ, sd, np.nan), axis=1, keepdims=True)
    return (acc / (sd + med)).astype(np.float32)


@_fc1("__blend_sue", "Mean of the centred ranks of the unscaled revenue acceleration and the "
      "revenue SUE (each held 60 sessions): growth surprise and its change together")  # fmt: skip
def fc1_blend_sue(p, c):
    return _mean_ranks(c, [_held(p, c, "rev", "acc"), _held(p, c, "rsue", "sue")])


def _per_mcap(p, c: Ctx, frame: str) -> np.ndarray:
    mc = ops.delay(c.fund("mcap"), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(mc > 0, _held(p, c, frame, "acc") / mc, np.nan).astype(np.float32)


@_fc1("__ni_mcap", "Net-income acceleration in dollars, SD4(NI) - SD4(NI)[1], over the "
      "previous close's market cap; held 60 sessions from the release (the old fund_accel)")  # fmt: skip
def fc1_ni_mcap(p, c):
    return _per_mcap(p, c, "ni_d")


@_fc1("__op_mcap", "Operating-income acceleration in dollars over the previous close's market "
      "cap; held 60 sessions from the 10-Q")  # fmt: skip
def fc1_op_mcap(p, c):
    return _per_mcap(p, c, "op_d")


@_fc1("__acc2", "Two-quarter revenue acceleration G4(rev) - G4(rev)[2], unscaled; held 60 "
      "sessions from the release (a sustained change, less base noise)")  # fmt: skip
def fc1_acc2(p, c):
    return _held(p, c, "rev", "acc2")


@_fc1("__decay", "Unscaled revenue acceleration decayed linearly to 0 over 60 sessions from "
      "the release (DECAY of D6: fresh news weighs most)")  # fmt: skip
def fc1_decay(p, c):
    v, a = _laid(p, c, "rev", "acc")
    return np.where(a < _FC1_HOLD, v * (1 - a / _FC1_HOLD), np.nan).astype(np.float32)


@_fc1("__rev_cfo", "Mean of the centred ranks of the unscaled revenue acceleration and the "
      "standardised cash-flow acceleration (a fast and a slow line, P&L correlation 0.3)")  # fmt: skip
def fc1_rev_cfo(p, c):
    return _mean_ranks(c, [_held(p, c, "rev", "acc"), _held(p, c, "cfo", "acc_sur")])


@_fc1("__raw_vs", "Unscaled revenue acceleration sized by inverse volatility", scale="vol")
def fc1_raw_vs(p, c):
    return _held(p, c, "rev", "acc")


@_fc1("__raw_small", "Unscaled revenue acceleration in the less liquid half only (names "
      "outside at 0)", gated=True)  # fmt: skip
def fc1_raw_small(p, c):
    return ops.gate(_held(p, c, "rev", "acc"), ops.delay(c.liq_rank(63), 1) < 0)


# --------------------------------------------------------------------------- FC1, fourth batch
# after the third: the two-quarter acceleration g - g[2] was the best reading (gross 0.82 at
# h0 and 0.61-0.74 at every half-life, net 0.43), only 0.56 correlated with the one-quarter
# version. Plateau (g[3], the mean of the last four), scaling, surprise, sizing, other lines.


@_fc1("__acc3", "Three-quarter revenue acceleration G4(rev) - G4(rev)[3], unscaled; held 60 "
      "sessions from the release (plateau check of __acc2)")  # fmt: skip
def fc1_acc3(p, c):
    return _held(p, c, "rev", "acc3")


@_fc1("__accm4", "Revenue growth G4 minus the mean of the previous four quarters' G4, "
      "unscaled; held 60 sessions from the release (growth against its recent norm)")  # fmt: skip
def fc1_accm4(p, c):
    return _held(p, c, "rev", "accm4")


@_fc1("__acc2_sur", "__acc2 standardised by its own previous 8 quarterly values (the "
      "catalogue's scaling on the two-quarter change)")  # fmt: skip
def fc1_acc2_sur(p, c):
    return _held(p, c, "rev", "acc2_sur")


@_fc1("__acc2_xsue", "__acc2 minus its cross-sectional fit on the revenue SUE (held 60 "
      "sessions): two-quarter acceleration beyond the seasonal surprise")  # fmt: skip
def fc1_acc2_xsue(p, c):
    return c.get("r2fc1_acc2_xsue", lambda: _resid(c, _held(p, c, "rev", "acc2"),
                                                   _held(p, c, "rsue", "sue")))  # fmt: skip


@_fc1("__acc2_vs", "__acc2 sized by inverse volatility", scale="vol")
def fc1_acc2_vs(p, c):
    return _held(p, c, "rev", "acc2")


@_fc1("__acc2_decay", "__acc2 decayed linearly to 0 over 60 sessions from the release")
def fc1_acc2_decay(p, c):
    v, a = _laid(p, c, "rev", "acc2")
    return np.where(a < _FC1_HOLD, v * (1 - a / _FC1_HOLD), np.nan).astype(np.float32)


@_fc1("__acc2_small", "__acc2 in the less liquid half only (names outside at 0)", gated=True)
def fc1_acc2_small(p, c):
    return ops.gate(_held(p, c, "rev", "acc2"), ops.delay(c.liq_rank(63), 1) < 0)


@_fc1("__acc2_gp", "Two-quarter gross-profit acceleration: g - g[2], g = SD4(gross profit) / "
      "assets[4]; held 60 sessions from the 10-Q")  # fmt: skip
def fc1_acc2_gp(p, c):
    return _held(p, c, "gp", "acc2")


@_fc1("__acc2_cfo", "Two-quarter cash-flow acceleration: g - g[2], g = SD4(CFO) / assets[4]; "
      "held 60 sessions from the 10-Q")  # fmt: skip
def fc1_acc2_cfo(p, c):
    return _held(p, c, "cfo", "acc2")


@_fc1("__acc2_op", "Two-quarter operating-income acceleration: g - g[2], g = SD4(op income) / "
      "assets[4]; held 60 sessions from the 10-Q")  # fmt: skip
def fc1_acc2_op(p, c):
    return _held(p, c, "op", "acc2")


# --------------------------------------------------------------------------- FC1, fifth batch
# the two-quarter change works on every line (gross 0.4-0.6 for gross profit, operating
# income and cash flow, against -0.1 to 0.2 for their one-quarter changes) and the lines are
# only 0.3-0.7 correlated: breadth across lines, and with the revenue surprise.


@_fc1("__acc2_comp", "Mean of the centred ranks of the two-quarter accelerations of revenue, "
      "gross profit, operating income and cash flow (each held 60 sessions; FC1 d with g - g[2])")  # fmt: skip
def fc1_acc2_comp(p, c):
    return _mean_ranks(c, [_held(p, c, k, "acc2") for k in ("rev", "gp", "op", "cfo")])


@_fc1("__acc2_blend_sue", "Mean of the centred ranks of __acc2 and the revenue SUE (each held "
      "60 sessions)")  # fmt: skip
def fc1_acc2_blend_sue(p, c):
    return _mean_ranks(c, [_held(p, c, "rev", "acc2"), _held(p, c, "rsue", "sue")])


# =========================================================================== FC3 fund_breadth
# FC3 ``fund_breadth``: improvement across many independent lines is harder to manufacture
# and lasts longer than a large change in one line, while the market reacts mostly to the
# headline. Ten yes/no improvement signals per quarter; the score is the share that improved
# minus 0.5 (at least 6 available). Report: docs/alpha_research/reports/fu_changes/FC3.md.
#
# Timing: one row per company x period end (quarters with a ``revenue_q``), dated t_Q: the
# 10-Q/10-K filing date + 1, the first of the quarter's own ``assets`` and ``cfo_q``
# availability (and not before its ``revenue_q``); a quarter has no row before its 10-Q. A
# signal, and the score's change and four-quarter mean, counts only if every input it reads,
# current and lagged quarters, was available by then (a value first reported in a later
# filing makes it missing). Laid on the panel with ``dx._fn_data.lay``; a quarter whose score
# cannot be computed hides older ones. (Point-in-time fix 2026-12-18: t_Q was the latest of
# the three, ignoring missing ones, and the change was dated by its lags' availability.)
# Look-back (decision 12): the signals read 5 quarters back (last year's asset turnover
# divides by assets[5]); the change reads 6, the four-quarter mean 8.

_FC3F: dict[str, pl.DataFrame] = {}
_FC3_ITEMS = ["revenue_q", "net_income_q", "gross_profit_q", "op_income_q", "cfo_q", "sga_q",
              "receivables", "inventory", "assets", "op_lease_liab"]  # fmt: skip
_FC3_K = tuple(range(1, 11))
_FC3_MIN = 6  # at least 6 of the 10 signals available
# dead bands of the ternary variant: a line counts as better / worse only beyond them
_FC3_BAND = {1: 0.02, 2: 0.005, 3: 0.005, 4: 0.0025, 5: 0.0025, 6: 0.02, 7: 0.005, 8: 0.03,
             9: 0.03, 10: 0.0025}  # fmt: skip
_FC3_GROUPS = ((1,), (2, 3, 7), (4, 5, 10), (6, 8, 9))  # growth, margins, earnings, efficiency
_FC3_INC = (1, 2, 3, 4, 7)  # the income-statement signals (FC3 c)
_FC3_NOHEAD = (2, 3, 5, 6, 7, 8, 9, 10)  # all but the headline lines (revenue, net income)
_FC3_CASH = (5, 8, 9, 10)  # cash flow and working capital
_FC3_TENQ = (5, 6, 8, 9, 10)  # the lines only the 10-Q shows (cash flow, balance sheet)


def _fc3_g4(x: pl.Expr, x4: pl.Expr, a4: pl.Expr) -> pl.Expr:
    """G4 of D3: ln(x / x[4]) when both are positive, else (x - x[4]) / max(|x[4]|,
    0.01 x assets[4]); clipped to [-2, 2]; null where not finite."""
    pos = (x > 0) & (x4 > 0)
    den = pl.max_horizontal(x4.abs(), 0.01 * a4)
    g = pl.when(pos).then((x / x4).log()).otherwise((x - x4) / den).clip(-2.0, 2.0)
    return pl.when(g.is_finite()).then(g)


def _fc3_mean(cols: list[pl.Expr], min_n: int) -> pl.Expr:
    """Mean of the non-null ``cols`` where at least ``min_n`` are non-null."""
    n = pl.sum_horizontal([x.is_not_null().cast(pl.Int32) for x in cols])
    return pl.when(n >= min_n).then(pl.sum_horizontal(cols) / n)


def _fc3_frame() -> pl.DataFrame:
    """Per (cik, end): the ten signals ``b1..b10`` (1 improved, 0 not, null if an input is
    missing), their magnitudes ``m1..m10`` (oriented so that > 0 is an improvement), the
    scores and their availability ``av`` (t_Q; module comment)."""
    from veyra.research.alphas.dx import _fn_data as D

    col = pl.col
    # every period end is kept for the lags (each column is matched over the rows where it is
    # present): a row kept only where revenue or assets exist made a lagged quarter's value
    # matchable only once its revenue or assets were published, possibly after t_Q
    # (point-in-time fix 2026-12-19)
    w = D.wide(_FC3_ITEMS)
    # assets without the ASC 842 lease liability (D5), for turnover compared across 2019
    # (dated at the assets' filing; a lease liability first published later counts as 0, as
    # it did in real time; point-in-time fix 2026-12-18)
    lease = pl.when(col("op_lease_liab__av") <= col("assets__av")).then(col("op_lease_liab"))
    w = w.with_columns(
        (col("assets") - lease.fill_null(0.0)).alias("AX"),
        pl.when(col("assets").is_not_null()).then(col("assets__av")).alias("AX__av"),
    )  # fmt: skip
    w = _lag(w, [c for c in _FC3_ITEMS if c != "op_lease_liab"], 4, "_4")
    w = _lag(w, ["AX"], 1, "_1")
    w = _lag(w, ["AX"], 5, "_5")
    # t_Q, the quarter's 10-Q/10-K: the first of its assets and cfo_q to be filed (neither comes
    # from the release), and not before the revenue; a quarter has no row until then, so the
    # panel shows the previous quarter until the 10-Q in real time as in the full data
    # (point-in-time fix 2026-12-18: the latest of the three, ignoring missing ones, dated a
    # quarter at the release in real time but at the 10-Q in the full data)
    own = pl.max_horizontal(
        col("revenue_q__av"), pl.min_horizontal(col("assets__av"), col("cfo_q__av"))
    )
    own = pl.when(col("assets__av").is_not_null() | col("cfo_q__av").is_not_null()).then(own)
    w = w.filter(col("revenue_q").is_not_null() & col("revenue_q__av").is_not_null())
    w = w.filter(own.is_not_null())

    def pos(e: pl.Expr) -> pl.Expr:
        return pl.when(e > 0).then(e)

    r, r4 = col("revenue_q"), col("revenue_q_4")
    n, n4 = col("net_income_q"), col("net_income_q_4")
    gp, gp4 = col("gross_profit_q"), col("gross_profit_q_4")
    op, op4 = col("op_income_q"), col("op_income_q_4")
    cf, cf4 = col("cfo_q"), col("cfo_q_4")
    sg, sg4 = col("sga_q"), col("sga_q_4")
    rp, rp4 = pos(r), pos(r4)
    a4, x1, x5 = pos(col("assets_4")), pos(col("AX_1")), pos(col("AX_5"))
    g4r = _fc3_g4(r, r4, a4)
    m = {
        1: g4r,  # revenue growth
        2: gp / rp - gp4 / rp4,  # gross margin change
        3: op / rp - op4 / rp4,  # operating margin change
        4: (n - n4) / a4,  # net income change / assets[4]
        5: (cf - cf4) / a4,  # cash flow change / assets[4]
        6: (r / x1) / (rp4 / x5) - 1.0,  # asset turnover change (relative)
        7: -(sg / rp - sg4 / rp4),  # SG&A ratio fall
        8: g4r - _fc3_g4(col("receivables"), col("receivables_4"), a4),
        9: g4r - _fc3_g4(col("inventory"), col("inventory_4"), a4),
        10: (cf - n) / x1,  # cash earnings above accrual earnings / assets[1]
    }
    # the inputs of each signal and of its magnitude
    rr = ["revenue_q", "revenue_q_4"]
    ins = {
        1: rr + ["assets_4"],
        2: rr + ["gross_profit_q", "gross_profit_q_4"],
        3: rr + ["op_income_q", "op_income_q_4"],
        4: ["net_income_q", "net_income_q_4", "assets_4"],
        5: ["cfo_q", "cfo_q_4", "assets_4"],
        6: rr + ["AX_1", "AX_5"],
        7: rr + ["sga_q", "sga_q_4"],
        8: rr + ["receivables", "receivables_4", "assets_4"],
        9: rr + ["inventory", "inventory_4", "assets_4"],
        10: ["cfo_q", "net_income_q", "AX_1"],
    }

    def avn(c: str) -> str:  # availability column of an input
        return f"{c[:-2]}__av{c[-2:]}" if c[-2] == "_" and c[-1].isdigit() else f"{c}__av"

    # an input first public after t_Q is missing (value and date), as in real time, rather
    # than blanking the whole signal only where the full data has it (point-in-time fix)
    w = w.with_columns(own.alias("av"))
    own = col("av")
    late = {c: col(avn(c)) > own for c in sorted({c for v in ins.values() for c in v})}
    w = w.with_columns(
        *[pl.when(~e).then(col(c)).alias(c) for c, e in late.items()],
        *[pl.when(~e).then(col(avn(c))).alias(avn(c)) for c, e in late.items()],
    )
    known = {k: _mx(*[avn(c) for c in ins[k]]) <= own for k in _FC3_K}
    m = {k: pl.when(e.is_finite() & known[k]).then(e) for k, e in m.items()}
    # the yes/no signals; 1, 4, 5 and 10 need no scaler
    b = {k: (m[k] > 0) for k in _FC3_K}
    b |= {1: r > r4, 4: n > n4, 5: cf > cf4, 10: cf > n}
    b = {k: pl.when(known[k]).then(e.cast(pl.Float64)) for k, e in b.items()}
    t = {
        k: pl.when(m[k] > _FC3_BAND[k]).then(1.0).when(m[k] < -_FC3_BAND[k]).then(-1.0)
        .when(m[k].is_not_null()).then(0.0)
        for k in _FC3_K
    }  # fmt: skip
    w = w.select(
        "cik", "end",
        own.alias("av"),
        *[m[k].alias(f"m{k}") for k in _FC3_K],
        *[b[k].alias(f"b{k}") for k in _FC3_K],
        *[t[k].alias(f"t{k}") for k in _FC3_K],
    )  # fmt: skip
    B = {k: col(f"b{k}") for k in _FC3_K}
    nav = pl.sum_horizontal([B[k].is_not_null().cast(pl.Int32) for k in _FC3_K])
    grp = [_fc3_mean([B[k] for k in g], 1) for g in _FC3_GROUPS]
    w = w.with_columns(
        (_fc3_mean(list(B.values()), _FC3_MIN) - 0.5).alias("brd"),
        nav.alias("nav"),
        (_fc3_mean([B[k] for k in _FC3_INC], 3) - 0.5).alias("brd_inc"),
        _fc3_mean([col(f"t{k}") for k in _FC3_K], _FC3_MIN).alias("brd_db"),
        pl.when(nav >= _FC3_MIN).then(_fc3_mean(grp, 1) - 0.5).alias("brd_grp"),
        (_fc3_mean([B[k] for k in _FC3_NOHEAD], 5) - 0.5).alias("brd_nohead"),
        (_fc3_mean([B[k] for k in _FC3_CASH], 3) - 0.5).alias("brd_cash"),
        (_fc3_mean([B[k] for k in _FC3_TENQ], 3) - 0.5).alias("brd_tenq"),
    )
    # the score's history: change from the previous quarter, mean of the last four
    # (dated ``av`` too: a previous quarter's score counts only if it was public by then)
    s = w.select("cik", "end", "brd", pl.col("av").alias("brd__av"))
    for k in (1, 2, 3):
        s = _lag(s, ["brd"], k, f"_{k}")
    bl = {
        k: pl.when(col(f"brd__av_{k}") <= col("brd__av")).then(col(f"brd_{k}")) for k in (1, 2, 3)
    }
    lags = [col("brd")] + list(bl.values())
    s = s.select(
        "cik", "end",
        (col("brd") - bl[1]).alias("brd_chg"),
        pl.when(col("brd").is_not_null()).then(_fc3_mean(lags, 3)).alias("brd_m4"),
    )  # fmt: skip
    return w.join(s, on=["cik", "end"], how="left")


def _fc3_fr() -> pl.DataFrame:
    if "f" not in _FC3F:
        _FC3F["f"] = _fc3_frame()
    return _FC3F["f"]


def _fc3_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of column ``q`` of the FC3 frame laid on the panel (age = sessions
    since the shown quarter became available)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc3_fr().select("cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail"))
    v, s = D.lay(p, df)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc3_laid(p, c: Ctx, q: str) -> tuple[np.ndarray, np.ndarray]:
    """``_fc3_lay`` cached in the context (keys ``r2fc3_v_<q>`` and ``r2fc3_age_<q>``)."""
    kv, ka = f"r2fc3_v_{q}", f"r2fc3_age_{q}"
    if kv not in c.cached_keys() or ka not in c.cached_keys():
        v, a = _fc3_lay(p, q)
        c.get(kv, lambda: v)
        c.get(ka, lambda: a)
    return c.get(kv, lambda: None), c.get(ka, lambda: None)


def _fc3_v(p, c: Ctx, q: str) -> np.ndarray:
    """Values of ``q`` on the panel; a component of a composite: not kept in the context
    unless already there (seeded in tests)."""
    kv = f"r2fc3_v_{q}"
    if kv in c.cached_keys():
        return c.get(kv, lambda: None)
    return _fc3_lay(p, q)[0]


def _fc3_rank_mean(p, c: Ctx, qs: list[str], min_n: int) -> np.ndarray:
    """Mean of the centred cross-sectional ranks of the laid ``qs`` where at least ``min_n``
    are available (NaN elsewhere); built one component at a time."""
    u = c.univ
    tot = np.zeros(u.shape, dtype=np.float32)
    cnt = np.zeros(u.shape, dtype=np.int16)
    for q in qs:
        r = ops.cs_rank(_fc3_v(p, c, q), u)
        ok = np.isfinite(r)
        tot += np.where(ok, r, 0).astype(np.float32)
        cnt += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(cnt >= min_n, tot / cnt, np.nan).astype(np.float32)


def _fc3_xs(c: Ctx, y: np.ndarray, xs: list[np.ndarray]) -> np.ndarray:
    """Per session, y minus its OLS fit on the centred ranks of ``xs`` (a missing
    regressor counts as the middle rank, 0); y's NaN kept."""
    from veyra.research.alphas.dx import _fn_data as D

    u = c.univ
    X = [np.nan_to_num(ops.cs_rank(x, u)).astype(np.float64) for x in xs]
    r = D.cs_resid_multi(y.astype(np.float64), X, u & np.isfinite(y))
    return np.where(np.isfinite(y), r, np.nan).astype(np.float32)


def _fc3_roa(c: Ctx) -> np.ndarray:
    """Return on assets, net_income_ttm / assets (point-in-time panel items)."""
    a = c.fund("assets")
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(a > 0, c.fund("net_income_ttm") / a, np.nan).astype(np.float32)


def _fc3(name: str, desc: str, **kw):
    return alpha(f"r2_fc3_fund_breadth{name}", FAMILY, "FC3", desc, horizon="1-3m", **kw)


# --------------------------------------------------------------------------- FC3, first batch


@_fc3("", "Share of the 10 improvement signals (revenue growth, gross and operating margin, "
      "NI and CFO change, asset turnover, SG&A ratio, receivables and inventory vs revenue, "
      "CFO > NI) that are 1, minus 0.5; at least 6 available; dated t_Q, state (FC3 a)")  # fmt: skip
def fc3_main(p, c):
    return _fc3_laid(p, c, "brd")[0]


@_fc3("__chg", "Change of the breadth score from the previous quarter (FC3 b)")
def fc3_chg(p, c):
    return _fc3_laid(p, c, "brd_chg")[0]


@_fc3("__inc", "Breadth over the five income-statement signals only (revenue growth, gross and "
      "operating margin, NI change, SG&A ratio; at least 3 available) (FC3 c)")  # fmt: skip
def fc3_inc(p, c):
    return _fc3_laid(p, c, "brd_inc")[0]


@_fc3("__m4", "Mean breadth score of the last four quarters (at least 3; FC3 d)")
def fc3_m4(p, c):
    return _fc3_laid(p, c, "brd_m4")[0]


@_fc3("__db", "Net breadth with a dead band: each line +1 if it improved beyond a fixed band, "
      "-1 if it worsened beyond it, 0 in between; mean over available (at least 6)")  # fmt: skip
def fc3_db(p, c):
    return _fc3_laid(p, c, "brd_db")[0]


@_fc3("__grp", "Breadth by group: the mean of the group shares for growth, margins, "
      "earnings/cash and efficiency (correlated lines count once), minus 0.5")  # fmt: skip
def fc3_grp(p, c):
    return _fc3_laid(p, c, "brd_grp")[0]


@_fc3("__mag", "Magnitude composite (control for breadth): mean of the centred cross-"
      "sectional ranks of the ten underlying changes (at least 6)")  # fmt: skip
def fc3_mag(p, c):
    return c.get("r2fc3_mag", lambda: _fc3_rank_mean(p, c, [f"m{k}" for k in _FC3_K], 6))


@_fc3("__h60", "The main score held 60 sessions from t_Q, then no position (fresh news only)")
def fc3_h60(p, c):
    v, a = _fc3_laid(p, c, "brd")
    return np.where(a < 60, v, np.nan).astype(np.float32)


@_fc3("__xprof", "The main score minus its cross-sectional fit on the rank of the "
      "profitability level (NI ttm / assets): breadth beyond being profitable")  # fmt: skip
def fc3_xprof(p, c):
    return c.get("r2fc3_xprof", lambda: _fc3_xs(c, _fc3_laid(p, c, "brd")[0], [_fc3_roa(c)]))


@_fc3("__xctrl", "The main score minus its cross-sectional fit on the ranks of EPS SUE, "
      "revenue SUE and NI ttm / assets: breadth beyond the headline surprise and level")  # fmt: skip
def fc3_xctrl(p, c):
    def f():
        xs = [c.fund("eps_sue"), c.fund("revenue_sue"), _fc3_roa(c)]
        return _fc3_xs(c, _fc3_laid(p, c, "brd")[0], xs)

    return c.get("r2fc3_xctrl", f)


@_fc3("__small", "The main score in the less liquid half (63-session dollar volume, previous "
      "session) only", gated=True)  # fmt: skip
def fc3_small(p, c):
    return ops.gate(_fc3_laid(p, c, "brd")[0], ops.delay(c.liq_rank(63), 1) < 0)


@_fc3("__vs", "The main score sized by inverse volatility", scale="vol")
def fc3_vs(p, c):
    return _fc3_laid(p, c, "brd")[0]


@_fc3("__tails", "The main score where breadth is extreme (share >= 0.8 or <= 0.2) only "
      "(names outside at 0)", gated=True)  # fmt: skip
def fc3_tails(p, c):
    v = _fc3_laid(p, c, "brd")[0]
    return ops.gate(v, np.abs(v) >= 0.3 - 1e-6)


@_fc3("__ctrl_roa", "Control: the profitability level NI ttm / assets")
def fc3_ctrl_roa(p, c):
    return _fc3_roa(c)


# --------------------------------------------------------------------------- FC3, second batch
# after the first: breadth earns 0.53 (IC t 6.9) but its P&L is 0.77-0.79 correlated with the
# revenue and EPS surprises held 60 sessions and 0.98 with the magnitude composite of the same
# ten changes; it is not the profitability level (P&L correlation 0.00 with ROA). Beyond the
# surprises and ROA 0.46 is left (IC t 4.9). Questions: what is left beyond the headline
# alone, do the non-headline lines carry it, does it last past 60 sessions, and does breadth
# win where it disagrees with the headline surprise?


@_fc3("__xesue", "The main score minus its cross-sectional fit on the rank of EPS SUE (the "
      "headline surprise the market reacts to)")  # fmt: skip
def fc3_xesue(p, c):
    return c.get("r2fc3_xesue", lambda: _fc3_xs(c, _fc3_laid(p, c, "brd")[0], [c.fund("eps_sue")]))


@_fc3("__xsue2", "The main score minus its cross-sectional fit on the ranks of EPS SUE and "
      "revenue SUE")  # fmt: skip
def fc3_xsue2(p, c):
    def f():
        return _fc3_xs(c, _fc3_laid(p, c, "brd")[0], [c.fund("eps_sue"), c.fund("revenue_sue")])

    return c.get("r2fc3_xsue2", f)


@_fc3("__nohead", "Breadth over the eight non-headline signals (margins, cash flow, turnover, "
      "SG&A, receivables, inventory, CFO > NI; revenue growth and NI change left out; at least 5)")  # fmt: skip
def fc3_nohead(p, c):
    return _fc3_laid(p, c, "brd_nohead")[0]


@_fc3("__cash", "Breadth over the cash and working-capital signals only (CFO change, "
      "receivables and inventory vs revenue, CFO > NI; at least 3)")  # fmt: skip
def fc3_cash(p, c):
    return _fc3_laid(p, c, "brd_cash")[0]


@_fc3("__late", "The main score only from 60 sessions after t_Q on (names outside at 0): does "
      "breadth still earn once the surprise drift is over?", gated=True)  # fmt: skip
def fc3_late(p, c):
    v, a = _fc3_laid(p, c, "brd")
    return ops.gate(v, a >= 60)


@_fc3("__disagree", "The main score where its sign disagrees with the EPS SUE's (good breadth "
      "behind a weak headline and the reverse; names outside at 0)", gated=True)  # fmt: skip
def fc3_disagree(p, c):
    v = _fc3_laid(p, c, "brd")[0]
    e = c.fund("eps_sue")
    return ops.gate(v, (v * e < 0) & np.isfinite(e))


@_fc3("__xctrl_vs", "__xctrl sized by inverse volatility", scale="vol")
def fc3_xctrl_vs(p, c):
    return fc3_xctrl(p, c)


@_fc3("__nohead_xsue", "__nohead minus its cross-sectional fit on the ranks of EPS SUE and "
      "revenue SUE: the lines the headline does not show, beyond the surprises")  # fmt: skip
def fc3_nohead_xsue(p, c):
    def f():
        y = _fc3_laid(p, c, "brd_nohead")[0]
        return _fc3_xs(c, y, [c.fund("eps_sue"), c.fund("revenue_sue")])

    return c.get("r2fc3_nohead_xsue", f)


# --------------------------------------------------------------------------- FC3, third batch
# after the second: removing the EPS surprise alone raises breadth (0.53 -> 0.64): the part of
# breadth the headline does not show earns more. The cash and working-capital lines alone
# earn 0.63 (slow, best at h60); the non-headline lines 0.58. Breadth does not last past 60
# sessions (``__late`` -0.21 at h0). Breadth and the magnitude composite of the same changes
# are 0.98 P&L-correlated: is count worth anything beyond size, and which lines carry it?


def _fc3_xesue(p, c: Ctx, q: str) -> np.ndarray:
    """Laid ``q`` minus its cross-sectional fit on the rank of EPS SUE (cached)."""
    return c.get(f"r2fc3_xesue_{q}", lambda: _fc3_xs(c, _fc3_laid(p, c, q)[0], [c.fund("eps_sue")]))


@_fc3("__nohead_xesue", "__nohead minus its cross-sectional fit on the rank of EPS SUE")
def fc3_nohead_xesue(p, c):
    return _fc3_xesue(p, c, "brd_nohead")


@_fc3("__xesue_vs", "__xesue sized by inverse volatility", scale="vol")
def fc3_xesue_vs(p, c):
    return fc3_xesue(p, c)


@_fc3("__xesue_small", "__xesue in the less liquid half only (names outside at 0)", gated=True)
def fc3_xesue_small(p, c):
    return ops.gate(fc3_xesue(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_fc3("__cash_xesue", "__cash minus its cross-sectional fit on the rank of EPS SUE")
def fc3_cash_xesue(p, c):
    return _fc3_xesue(p, c, "brd_cash")


@_fc3("__cash_vs", "__cash sized by inverse volatility", scale="vol")
def fc3_cash_vs(p, c):
    return _fc3_laid(p, c, "brd_cash")[0]


@_fc3("__xmag", "The main score minus its cross-sectional fit on the rank of the magnitude "
      "composite (__mag): does the count of improving lines matter beyond their size?")  # fmt: skip
def fc3_xmag(p, c):
    def f():
        return _fc3_xs(c, _fc3_laid(p, c, "brd")[0], [fc3_mag(p, c)])

    return c.get("r2fc3_xmag", f)


@_fc3("__decay", "The main score decayed linearly to 0 over 60 sessions from t_Q (fresh "
      "filings weigh most)")  # fmt: skip
def fc3_decay(p, c):
    v, a = _fc3_laid(p, c, "brd")
    return np.where(a < 60, v * (1 - a / 60), np.nan).astype(np.float32)


def _fc3_single(k: int, what: str):
    @_fc3(f"__line{k}", f"Diagnostic: signal {k} alone as a magnitude ({what}), state from t_Q")
    def f(p, c):
        return _fc3_v(p, c, f"m{k}")

    return f


for _k, _what in {
    1: "revenue growth G4", 2: "gross margin change", 3: "operating margin change",
    4: "NI change / assets[4]", 5: "CFO change / assets[4]", 6: "asset turnover change",
    7: "SG&A ratio fall", 8: "G4(revenue) - G4(receivables)", 9: "G4(revenue) - G4(inventory)",
    10: "(CFO - NI) / assets[1]",
}.items():  # fmt: skip
    _fc3_single(_k, _what)


# --------------------------------------------------------------------------- FC3, fourth batch
# after the third: the count adds nothing beyond the size of the same changes (``__xmag``
# 0.05). The lines differ widely alone: the CFO change earns 0.93 (IC t 9.4), CFO - NI 0.74,
# turnover, receivables and inventory 0.45-0.47, while the income-statement lines the
# release already showed (margins, NI change, SG&A) earn 0.09-0.31. Breadth over the lines
# only the 10-Q shows; does breadth confirm or add to the CFO change?


@_fc3("__tenq", "Breadth over the five lines only the 10-Q shows: CFO change, asset turnover, "
      "receivables and inventory vs revenue, CFO > NI (at least 3)")  # fmt: skip
def fc3_tenq(p, c):
    return _fc3_laid(p, c, "brd_tenq")[0]


@_fc3("__tenq_vs", "__tenq sized by inverse volatility", scale="vol")
def fc3_tenq_vs(p, c):
    return _fc3_laid(p, c, "brd_tenq")[0]


@_fc3("__tenq_mag", "Magnitude composite of the five 10-Q lines: mean of the centred ranks of "
      "their changes (at least 3)")  # fmt: skip
def fc3_tenq_mag(p, c):
    return c.get("r2fc3_tenq_mag", lambda: _fc3_rank_mean(p, c, [f"m{k}" for k in _FC3_TENQ], 3))


@_fc3("__blend5", "Mean of the centred ranks of the breadth score and the CFO change (line 5): "
      "the strongest line, confirmed by breadth")  # fmt: skip
def fc3_blend5(p, c):
    return _mean_ranks(c, [_fc3_laid(p, c, "brd")[0], _fc3_v(p, c, "m5")])


@_fc3("__x5", "The main score minus its cross-sectional fit on the rank of the CFO change: "
      "breadth beyond its strongest line")  # fmt: skip
def fc3_x5(p, c):
    return c.get("r2fc3_x5", lambda: _fc3_xs(c, _fc3_laid(p, c, "brd")[0], [_fc3_v(p, c, "m5")]))


# --------------------------------------------------------------------------- FC3, fifth batch
# after the fourth: breadth over the lines only the 10-Q shows earns 0.66 (0.74 sized by
# volatility), their magnitude composite 0.83 and the blend of breadth with the CFO change
# 0.84; breadth beyond the CFO change alone keeps 0.27 with no residual left. Do the other
# 10-Q lines add to the CFO change, and is the 10-Q breadth robust to its coverage rule?


@_fc3("__tenq_mag_vs", "__tenq_mag sized by inverse volatility", scale="vol")
def fc3_tenq_mag_vs(p, c):
    return fc3_tenq_mag(p, c)


@_fc3("__blend5_vs", "__blend5 sized by inverse volatility", scale="vol")
def fc3_blend5_vs(p, c):
    return fc3_blend5(p, c)


@_fc3("__tenq_x5", "Magnitude composite of the four other 10-Q lines (turnover, receivables, "
      "inventory, CFO - NI; at least 2) minus its cross-sectional fit on the rank of the CFO "
      "change: do the other lines add to it?")  # fmt: skip
def fc3_tenq_x5(p, c):
    def f():
        y = _fc3_rank_mean(p, c, ["m6", "m8", "m9", "m10"], 2)
        return _fc3_xs(c, y, [_fc3_v(p, c, "m5")])

    return c.get("r2fc3_tenq_x5", f)


@_fc3("__tenq_xesue", "__tenq minus its cross-sectional fit on the rank of EPS SUE")
def fc3_tenq_xesue(p, c):
    return _fc3_xesue(p, c, "brd_tenq")


@_fc3("__tenq_n4", "__tenq where at least 4 of its 5 signals are available (coverage rule "
      "check; at least 3 in __tenq)")  # fmt: skip
def fc3_tenq_n4(p, c):
    def f():
        n = sum(np.isfinite(_fc3_v(p, c, f"m{k}")).astype(np.int8) for k in _FC3_TENQ)
        v = _fc3_laid(p, c, "brd_tenq")[0]
        return np.where(n >= 4, v, np.nan).astype(np.float32)

    return c.get("r2fc3_tenq_n4", f)


# =========================================================================== FC6 sue_streak
# FC6 ``sue_streak``: investors under-react to a run of same-sign earnings surprises, as if a
# reversal were due (Loh and Warachka 2012). Report: docs/alpha_research/reports/fu_changes/FC6.md.
#
# The run: L = the number of consecutive quarters ending with the current one whose seasonal
# surprise has the sign of the current one (cap 8; a missing quarter or a zero breaks it). The
# sign of a past quarter's surprise is read as sign(x - x[4]) rather than from the stored
# ``eps_sue``: the two agree on 99.999% of quarters (the sd is positive), and the stored SUE of
# quarter q-7 would read q-19 through its 8-quarter sd, past the 16-quarter cap. Here the run
# reads at most q-11 and the current |eps_sue| q-12 (decision 12).
#
# Timing (decision 1): every row is dated by the current quarter's own surprise (``eps_sue`` or
# ``revenue_sue``: the release, t_R; the consistency score by the 10-Q, t_Q). A past quarter
# counts in the run only if its sign was public by that date, otherwise the run stops there,
# so a late first report never moves the row later (FC3's lesson). Composites of the EPS and
# revenue runs are combined on the panel from separately laid arrays, each dated by its own
# release, so neither is dated by the other.

_FC6F: dict[str, pl.DataFrame] = {}
_FC6_K = 8  # run cap (catalogue)
_FC6_LAGS = 11  # past quarters' signs kept: the 12-quarter track record reads q-15 (cap 16)
_FC6_HOLD = 60  # HOLD(score, 60) from t_R


def _fc6_signs(item: str) -> pl.DataFrame:
    """Per (cik, end) where ``item`` is reported: ``y``, ``y__av``, ``sg`` = sign(y - y[4])
    with ``sg__av`` (the later of the two values), and the previous 11 quarters' ``sg_k``,
    ``sg__av_k`` (k = 1..11; null where that quarter is missing)."""
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide([item]).rename({item: "y", f"{item}__av": "y__av"})
    w = w.filter(pl.col("y").is_not_null())
    w = D.lag_join(w, ["y"], 4)
    has = pl.col("y__l").is_not_null()
    w = w.select(
        "cik", "end", "y", "y__av",
        pl.when(has).then((pl.col("y") - pl.col("y__l")).sign()).alias("sg"),
        pl.when(has).then(_mx("y__av", "y__av__l")).alias("sg__av"),
    )  # fmt: skip
    for k in range(1, _FC6_LAGS + 1):
        w = _lag(w, ["sg"], k, f"_{k}")
    return w


def _fc6_np(df: pl.DataFrame, cols: list[str]) -> np.ndarray:
    return np.column_stack([df[c].to_numpy().astype(np.float64) for c in cols])


def _fc6_days(df: pl.DataFrame, cols: list[str]) -> np.ndarray:
    """Date columns as float day numbers (NaN where null)."""
    out = []
    for c in cols:
        d = df[c].cast(pl.Int32).to_numpy()
        out.append(np.asarray(d, dtype=np.float64))
    return np.column_stack(out)


def _fc6_run(s0: np.ndarray, av0: np.ndarray, S: np.ndarray, AV: np.ndarray) -> np.ndarray:
    """Run length ending now: 1 + the consecutive past quarters (columns of S, k = 1..7) whose
    sign equals s0 and was public by av0; 0 where s0 is 0, NaN where s0 is missing."""
    L = np.where(np.isfinite(s0) & (s0 != 0), 1.0, 0.0)
    alive = L == 1
    with np.errstate(invalid="ignore"):
        for k in range(S.shape[1]):
            alive = alive & (S[:, k] == s0) & (AV[:, k] <= av0)
            L = L + alive
    return np.where(np.isfinite(s0), L, np.nan)


def _fc6_share(S: np.ndarray, AV: np.ndarray, av0: np.ndarray, min_n: int = 6) -> np.ndarray:
    """Share of the quarters (columns, current first) with S > 0, over those public by av0;
    NaN with fewer than ``min_n`` or without the current one."""
    with np.errstate(invalid="ignore"):
        ok = np.isfinite(S) & (av0[:, None] >= AV)
    n = ok.sum(axis=1)
    pos = (ok & (S > 0)).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where((n >= min_n) & ok[:, 0], pos / n, np.nan)


def _fc6_sue_frame(item: str, sue: str) -> pl.DataFrame:
    """Per (cik, end) with a surprise, dated by it (``sue__av``): ``sue``, ``run`` = sign x L
    (L capped at 8), ``frac`` = share of the last 8 quarters with a positive surprise (public
    by then, at least 6) minus 0.5. Quarters without a surprise get no row (a row dated by
    ``item`` would hide the older quarter only where a surprise was to follow: the truncation
    check found that this used the later surprise's existence)."""
    from veyra.research.alphas.dx import _fn_data as D

    w = _fc6_signs(item)
    su = D.wide([sue]).rename({sue: "sue", f"{sue}__av": "sue__av"})
    w = w.join(su, on=["cik", "end"], how="inner").filter(pl.col("sue").is_not_null())
    s0 = np.sign(w["sue"].to_numpy().astype(np.float64))
    lags = [f"sg_{k}" for k in range(1, _FC6_K)]
    lav = [f"sg__av_{k}" for k in range(1, _FC6_K)]
    av0 = _fc6_days(w, ["sue__av"])[:, 0]
    S, AV = _fc6_np(w, lags), _fc6_days(w, lav)
    L = _fc6_run(s0, av0, S, AV)
    fr = _fc6_share(np.column_stack([s0, S]), np.column_stack([av0, AV]), av0)
    # 12-quarter track record (``__frac12``): at least 9 of 12
    S12 = _fc6_np(w, [f"sg_{k}" for k in range(1, _FC6_LAGS + 1)])
    AV12 = _fc6_days(w, [f"sg__av_{k}" for k in range(1, _FC6_LAGS + 1)])
    fr12 = _fc6_share(np.column_stack([s0, S12]), np.column_stack([av0, AV12]), av0, 9)
    # 10-quarter track record (``__frac10``, at least 8) and the recency-weighted mean sign
    # over 12 quarters (``__wsum12``: weights 12, 11, ..., 1 from the current quarter; at least
    # 9 public by the release)
    S0, AV0 = np.column_stack([s0, S12]), np.column_stack([av0, AV12])
    fr10 = _fc6_share(S0[:, :10], AV0[:, :10], av0, 8)
    with np.errstate(invalid="ignore"):
        ok = np.isfinite(S0) & (av0[:, None] >= AV0)
    wt = np.where(ok, np.arange(12, 0, -1, dtype=np.float64)[None, :], 0.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        ws = (np.where(ok, S0, 0.0) * wt).sum(axis=1) / wt.sum(axis=1)
    ws = np.where((ok.sum(axis=1) >= 9) & ok[:, 0], ws, np.nan)
    return w.select(
        "cik", "end",
        pl.col("sue").cast(pl.Float64),
        pl.Series("run", s0 * L),
        pl.Series("frac", fr - 0.5),
        pl.Series("frac12", fr12 - 0.5),
        pl.Series("frac10", fr10 - 0.5),
        pl.Series("wsum12", ws),
        pl.col("sue__av").alias("av"),
    )  # fmt: skip


def _fc6_cons_frame() -> pl.DataFrame:
    """FC6 (e), per (cik, end) dated t_Q (the quarter's ``assets``; a quarter without assets
    has no row): share of the last 8 quarters with SD4(revenue_q) > 0 and SD4(op_income_q) > 0
    (both public by t_Q; at least 6, the current one required), minus 0.5. (Point-in-time fix
    2026-12-19: a quarter whose assets were missing was dated by its revenue and operating
    income, so assets first published later moved the row later.)"""
    from veyra.research.alphas.dx import _fn_data as D

    r = _fc6_signs("revenue_q")
    o = _fc6_signs("op_income_q")
    a = D.wide(["assets"]).select("cik", "end", pl.col("assets__av"))
    keep = ["cik", "end", "sg", "sg__av"] + [
        f"sg{s}_{k}" for k in range(1, _FC6_K) for s in ("", "__av")
    ]
    w = (
        r.select(keep)
        .join(o.select(keep).rename({c: f"o{c}" for c in keep[2:]}), on=["cik", "end"], how="inner")
        .join(a, on=["cik", "end"], how="left")
    )
    w = w.filter(pl.col("assets__av").is_not_null()).with_columns(pl.col("assets__av").alias("av"))
    cur = [("sg", "sg__av", "osg", "osg__av")] + [
        (f"sg_{k}", f"sg__av_{k}", f"osg_{k}", f"osg__av_{k}") for k in range(1, _FC6_K)
    ]
    rs = _fc6_np(w, [x[0] for x in cur])
    os_ = _fc6_np(w, [x[2] for x in cur])
    rav, oav = _fc6_days(w, [x[1] for x in cur]), _fc6_days(w, [x[3] for x in cur])
    with np.errstate(invalid="ignore"):
        both = np.where(
            np.isfinite(rs) & np.isfinite(os_), ((rs > 0) & (os_ > 0)) * 2.0 - 1, np.nan
        )
    av0 = _fc6_days(w, ["av"])[:, 0]
    fr = _fc6_share(both, np.fmax(rav, oav), av0)
    # rows only where the score exists (a NaN row would hide the older quarter where the
    # current operating income was first reported after t_Q, which is not known at t_Q)
    out = w.select("cik", "end", pl.Series("cons", fr - 0.5), "av")
    return out.filter(pl.col("cons").is_not_nan())


def _fc6_frame(key: str) -> pl.DataFrame:
    if key not in _FC6F:
        if key == "e":
            _FC6F[key] = _fc6_sue_frame("eps_q", "eps_sue")
        elif key == "r":
            _FC6F[key] = _fc6_sue_frame("revenue_q", "revenue_sue")
        elif key == "c":
            _FC6F[key] = _fc6_cons_frame()
        else:
            raise KeyError(key)
    return _FC6F[key]


def _fc6_laid(p, c: Ctx, frame: str, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of ``q`` of an FC6 frame laid on the panel, cached in the context
    (``r2fc6_v_<frame>_<q>``, ``r2fc6_age_<frame>_<q>``)."""
    kv, ka = f"r2fc6_v_{frame}_{q}", f"r2fc6_age_{frame}_{q}"
    if kv not in c.cached_keys() or ka not in c.cached_keys():
        from veyra.research.alphas.dx import _fn_data as D

        fr = _fc6_frame(frame).select(
            "cik", "end", pl.col(q).alias("x"), pl.col("av").alias("avail")
        )
        v, s = D.lay(p, fr)
        c.get(kv, lambda: v.astype(np.float32))
        c.get(ka, lambda: D.age(s).astype(np.float32))
    return c.get(kv, lambda: None), c.get(ka, lambda: None)


def _fc6_held(p, c: Ctx, frame: str, q: str, hold: int = _FC6_HOLD) -> np.ndarray:
    v, a = _fc6_laid(p, c, frame, q)
    return np.where(a < hold, v, np.nan).astype(np.float32)


def _fc6_score(sue: np.ndarray, run: np.ndarray, cap: int = 6) -> np.ndarray:
    """sign(sue) x min(L, cap) / cap x min(|sue|, 3) / 3 (FC6 a)."""
    with np.errstate(invalid="ignore"):
        s = np.sign(sue) * np.minimum(np.abs(run), cap) / cap * np.minimum(np.abs(sue), 3) / 3
    return s.astype(np.float32)


def _fc6_main(p, c: Ctx, frame: str = "e", hold: int = _FC6_HOLD) -> np.ndarray:
    def f():
        return _fc6_score(_fc6_held(p, c, frame, "sue", hold), _fc6_held(p, c, frame, "run", hold))

    return c.get(f"r2fc6_main_{frame}_{hold}", f)


def _fc6_ctrl(p, c: Ctx) -> np.ndarray:
    return np.clip(_fc6_held(p, c, "e", "sue"), -3, 3).astype(np.float32)


def _fc6(name: str, desc: str, **kw):
    return alpha(f"r2_fc6_sue_streak{name}", FAMILY, "FC6", desc, horizon="1-3m", **kw)


# --------------------------------------------------------------------------- FC6, first batch
# planned before any result: the catalogue's five variants, the latest-SUE control, the
# prediction tests (L = 1 vs L >= 3 at equal SUE; L >= 2 only), the run beyond the SUE, a
# track-record reading (share of positive surprises, not a run) and a fresh-weighted decay.


@_fc6("", "sign(eps_sue) x min(L, 6)/6 x min(|eps_sue|, 3)/3, L = run of same-sign seasonal "
      "EPS surprises ending now (cap 8, a missing quarter breaks it); held 60 sessions from the "
      "release (FC6 a)")  # fmt: skip
def fc6_main(p, c):
    return _fc6_main(p, c)


@_fc6("__run", "sign(eps_sue) x min(L, 8): the run alone, no magnitude; held 60 sessions from "
      "the release (FC6 b)")  # fmt: skip
def fc6_run(p, c):
    return _fc6_held(p, c, "e", "run")


@_fc6("__rev", "The same on revenue: sign(revenue_sue) x min(Lr, 6)/6 x min(|revenue_sue|, "
      "3)/3; held 60 sessions from the release (FC6 c)")  # fmt: skip
def fc6_rev(p, c):
    return _fc6_main(p, c, "r")


@_fc6("__minrun", "sign(eps_sue) x min(L, Lr, 6)/6 x min(|eps_sue|, 3)/3 where the EPS and "
      "revenue surprises share a sign, 0 where they differ (EPS and revenue runs laid "
      "separately, each dated by its release); held 60 sessions (FC6 d)")  # fmt: skip
def fc6_minrun(p, c):
    def f():
        sue = _fc6_held(p, c, "e", "sue")
        e, r = _fc6_held(p, c, "e", "run"), _fc6_held(p, c, "r", "run")
        with np.errstate(invalid="ignore"):
            agree = (np.sign(e) == np.sign(r)) & (e != 0)
            m = np.where(agree, np.minimum(np.abs(e), np.abs(r)), 0.0)
        s = _fc6_score(sue, m)
        return np.where(np.isfinite(r), s, np.nan).astype(np.float32)

    return c.get("r2fc6_minrun", f)


@_fc6("__cons", "Consistency: share of the last 8 quarters with SD4(revenue_q) > 0 and "
      "SD4(op_income_q) > 0 (public by the 10-Q, at least 6), minus 0.5; held 60 sessions from "
      "the 10-Q (FC6 e)")  # fmt: skip
def fc6_cons(p, c):
    return _fc6_held(p, c, "c", "cons")


@_fc6("__ctrl_sue", "Control: the latest EPS SUE alone, clip(eps_sue, +-3), held 60 sessions "
      "from the release (same names and dating as the main score)")  # fmt: skip
def fc6_ctrl_sue(p, c):
    return _fc6_ctrl(p, c)


@_fc6("__l1", "Diagnostic: the SUE control where the run is 1 (the surprise starts or breaks "
      "a run; names outside at 0). The catalogue predicts near-zero drift", gated=True)  # fmt: skip
def fc6_l1(p, c):
    return ops.gate(_fc6_ctrl(p, c), np.abs(_fc6_held(p, c, "e", "run")) == 1)


@_fc6("__l3", "Diagnostic: the SUE control where the run is 3 or longer (names outside at 0); "
      "the catalogue predicts the drift is here", gated=True)  # fmt: skip
def fc6_l3(p, c):
    return ops.gate(_fc6_ctrl(p, c), np.abs(_fc6_held(p, c, "e", "run")) >= 3)


@_fc6("__l2", "The main score where the run is 2 or longer (names outside at 0)", gated=True)
def fc6_l2(p, c):
    return ops.gate(_fc6_main(p, c), np.abs(_fc6_held(p, c, "e", "run")) >= 2)


@_fc6("__xsue", "The main score minus its cross-sectional fit on the rank of the latest EPS "
      "SUE (held 60): what the run adds beyond the surprise itself")  # fmt: skip
def fc6_xsue(p, c):
    return c.get("r2fc6_xsue", lambda: _fc3_xs(c, _fc6_main(p, c), [_fc6_ctrl(p, c)]))


@_fc6("__frac", "Track record, not a run: share of the last 8 quarters with a positive "
      "seasonal EPS surprise (public by the release, at least 6), minus 0.5; held 60 sessions")  # fmt: skip
def fc6_frac(p, c):
    return _fc6_held(p, c, "e", "frac")


@_fc6("__decay", "The main score decayed linearly to 0 over 60 sessions from the release "
      "(fresh surprises weigh most)")  # fmt: skip
def fc6_decay(p, c):
    a = _fc6_laid(p, c, "e", "sue")[1]
    return np.where(a < _FC6_HOLD, _fc6_main(p, c) * (1 - a / _FC6_HOLD), np.nan).astype(np.float32)


# --------------------------------------------------------------------------- FC6, second batch
# after the first: the main score earns what the latest SUE alone earns (0.41 both; the run
# beyond the SUE has IC t 0.5), but the catalogue's interaction prediction holds: the SUE
# where the run is 1 loses (-0.17) and where it is 3+ earns 0.43. The edge is at h0 and on
# the long side only (the short side loses in every expression; long negative runs rebound in
# the event table). The track record (share of positive surprises over 8 quarters) is the
# most distinct reading: 0.52 at h60, momentum beta 0.09. Next: one side at a time, the
# holding period, sizing, the track record over 12 quarters and without a hold, revenue's
# track record, and a blend of the EPS and revenue streaks.


@_fc6("__pos", "The main score for positive surprises only; negative surprises at 0 (the "
      "short side lost in every first-batch expression)")  # fmt: skip
def fc6_pos(p, c):
    m = _fc6_main(p, c)
    return np.where(m < 0, 0.0, m).astype(np.float32)


@_fc6("__posl", "Diagnostic: the main score among positive surprises only (names outside at "
      "0): do longer positive runs beat shorter ones?", gated=True)  # fmt: skip
def fc6_posl(p, c):
    return ops.gate(_fc6_main(p, c), _fc6_held(p, c, "e", "sue") > 0)


@_fc6("__negl", "Diagnostic: the main score among negative surprises only (names outside at "
      "0): do longer negative runs lag shorter ones, or rebound?", gated=True)  # fmt: skip
def fc6_negl(p, c):
    return ops.gate(_fc6_main(p, c), _fc6_held(p, c, "e", "sue") < 0)


@_fc6("__h20", "The main score held 20 sessions from the release")
def fc6_h20(p, c):
    return _fc6_main(p, c, hold=20)


@_fc6("__h120", "The main score held 120 sessions from the release (into the next quarter)")
def fc6_h120(p, c):
    return _fc6_main(p, c, hold=120)


@_fc6("__vs", "The main score sized by inverse volatility", scale="vol")
def fc6_vs(p, c):
    return _fc6_main(p, c)


@_fc6("__frac12", "Track record over 12 quarters: share with a positive seasonal EPS surprise "
      "(public by the release, at least 9), minus 0.5; held 60 sessions")  # fmt: skip
def fc6_frac12(p, c):
    return _fc6_held(p, c, "e", "frac12")


@_fc6("__frac_state", "The 8-quarter track record (__frac) as a state signal: kept until the "
      "next release replaces it")  # fmt: skip
def fc6_frac_state(p, c):
    return _fc6_laid(p, c, "e", "frac")[0]


@_fc6("__frac_vs", "__frac sized by inverse volatility", scale="vol")
def fc6_frac_vs(p, c):
    return _fc6_held(p, c, "e", "frac")


@_fc6("__rfrac", "Revenue track record: share of the last 8 quarters with a positive seasonal "
      "revenue surprise (revenue above the same quarter a year earlier; at least 6), minus "
      "0.5; held 60 sessions from the release")  # fmt: skip
def fc6_rfrac(p, c):
    return _fc6_held(p, c, "r", "frac")


@_fc6("__blend_er", "Mean of the centred ranks of the EPS streak score (main) and the revenue "
      "streak score (__rev), over those available")  # fmt: skip
def fc6_blend_er(p, c):
    return _mean_ranks(c, [_fc6_main(p, c), _fc6_main(p, c, "r")])


# --------------------------------------------------------------------------- FC6, third batch
# after the second: the track record over 12 quarters is the best reading so far (0.69 at
# h60, 0.68 at h0, residual 0.57, IC t 7.5, net 0.30; P&L correlation 0.44 with the latest
# SUE and 0.23 with EA1's main), far ahead of the strict run (main 0.41, 0.99 correlated with
# the SUE). Holding the run longer hurts (h120 0.30) and shorter is a faster book (h20 0.61
# at h10). Next: is the track record more than the latest SUE, a plateau over its length and
# weighting, sizing, no hold, and the track record plus the current surprise's sign.


@_fc6("__frac12_vs", "__frac12 sized by inverse volatility", scale="vol")
def fc6_frac12_vs(p, c):
    return _fc6_held(p, c, "e", "frac12")


@_fc6("__frac12_xsue", "__frac12 minus its cross-sectional fit on the rank of the latest EPS "
      "SUE (held 60): the track record beyond the surprise just reported")  # fmt: skip
def fc6_frac12_xsue(p, c):
    def f():
        return _fc3_xs(c, _fc6_held(p, c, "e", "frac12"), [_fc6_ctrl(p, c)])

    return c.get("r2fc6_frac12_xsue", f)


@_fc6("__frac12_state", "__frac12 as a state signal: kept until the next release replaces it")
def fc6_frac12_state(p, c):
    return _fc6_laid(p, c, "e", "frac12")[0]


@_fc6("__frac12_sg", "__frac12 + 0.5 x sign(latest SUE): the share of the last 12 quarters "
      "whose surprise has the current one's sign, signed (a run that need not be unbroken)")  # fmt: skip
def fc6_frac12_sg(p, c):
    f, s = _fc6_held(p, c, "e", "frac12"), _fc6_held(p, c, "e", "sue")
    return (f + 0.5 * np.sign(s)).astype(np.float32)


@_fc6("__frac10", "Track record over 10 quarters (at least 8), minus 0.5; held 60 sessions "
      "(plateau check between __frac and __frac12)")  # fmt: skip
def fc6_frac10(p, c):
    return _fc6_held(p, c, "e", "frac10")


@_fc6("__wsum12", "Recency-weighted mean sign of the seasonal EPS surprise over 12 quarters "
      "(weights 12 for the current quarter down to 1; at least 9); held 60 sessions")  # fmt: skip
def fc6_wsum12(p, c):
    return _fc6_held(p, c, "e", "wsum12")


# --------------------------------------------------------------------------- FC6, fourth batch
# after the third: the 12-quarter track record holds beyond the latest SUE (``__frac12_xsue``
# 0.69, P&L correlation 0.19 with the SUE), lengthening helps (8, 10, 12 quarters: 0.52,
# 0.68, 0.69) and recency weighting hurts (0.54): it reads like a slow firm trait (a steady
# earnings grower). Sizing by volatility lifts it to 1.03 (h0) and dropping the hold to 0.73.
# Its P&L is 0.37 correlated with ROA and with EA2's usual consensus surprise. Next: both
# levers together, the track record beyond profitability, revenue's 12-quarter record, and
# blends with the release-day streak score and with revenue.


@_fc6("__frac12_state_vs", "__frac12 as a state signal, sized by inverse volatility", scale="vol")
def fc6_frac12_state_vs(p, c):
    return _fc6_laid(p, c, "e", "frac12")[0]


@_fc6("__frac12_xroa", "__frac12 (state) minus its cross-sectional fit on the rank of ROA "
      "(net_income_ttm / assets): the track record beyond the level of profitability")  # fmt: skip
def fc6_frac12_xroa(p, c):
    def f():
        return _fc3_xs(c, _fc6_laid(p, c, "e", "frac12")[0], [_fc3_roa(c)])

    return c.get("r2fc6_frac12_xroa", f)


@_fc6("__rfrac12", "Revenue track record over 12 quarters: share with revenue above the same "
      "quarter a year earlier (public by the release, at least 9), minus 0.5; state")  # fmt: skip
def fc6_rfrac12(p, c):
    return _fc6_laid(p, c, "r", "frac12")[0]


@_fc6("__blend_fs", "Mean of the centred ranks of the 12-quarter track record (state) and the "
      "release-day streak score (main, held 60): the slow trait plus the fresh news")  # fmt: skip
def fc6_blend_fs(p, c):
    return _mean_ranks(c, [_fc6_laid(p, c, "e", "frac12")[0], _fc6_main(p, c)])


@_fc6("__frac12_er", "Mean of the centred ranks of the EPS and revenue 12-quarter track records "
      "(both state)")  # fmt: skip
def fc6_frac12_er(p, c):
    return _mean_ranks(c, [_fc6_laid(p, c, "e", "frac12")[0], _fc6_laid(p, c, "r", "frac12")[0]])


# --------------------------------------------------------------------------- FC6, fifth batch
# after the fourth: the 12-quarter track record as a state signal sized by volatility is the
# strongest reading (1.00 at h60, 0.99 at h0, residual 0.92, flat across half-lives). Plateau
# check of the length with the same two levers.


@_fc6("__frac10_state_vs", "10-quarter track record (__frac10) as a state signal, sized by "
      "inverse volatility", scale="vol")  # fmt: skip
def fc6_frac10_state_vs(p, c):
    return _fc6_laid(p, c, "e", "frac10")[0]


@_fc6("__frac_state_vs", "8-quarter track record (__frac) as a state signal, sized by inverse "
      "volatility", scale="vol")  # fmt: skip
def fc6_frac_state_vs(p, c):
    return _fc6_laid(p, c, "e", "frac")[0]


# =========================================================================== FC8 profit_trend
# FC8 ``profit_trend``: the trend of profitability over two years predicts returns beyond its
# level and beyond the latest surprise (Akbas, Jiang and Koch 2017; twin momentum, Huang et al.).
# Report: docs/alpha_research/reports/fu_changes/FC8.md.
#
# Per company x period end, each line's ratio ``y = line_q / assets[1]`` (``net_income_q /
# equity[1]`` for ROE); the last n quarters' ratios (all required) are regressed on a time index
# and, for the catalogue's form, a quarter-of-year intercept. With consecutive quarters the
# seasonal-dummy slope is exactly mean_j(y[j] - y[j+4]) / 4 over the latest four quarters (the
# change of the trailing-four-quarter sum over a year, / 16); the 12-quarter one is
# mean_j(y[j] - y[j+8]) / 8.
#
# Timing (decision 1): every quantity is dated by the latest ``avail`` of every input it reads
# (each quarter's line value and its scaler, the latest quarter included), so a value first
# tagged in a later filing dates the row later rather than being used early (FC3's lesson).
# Input rows whose period end is on or after their own availability date (mis-tagged XBRL)
# are dropped. Rows exist only where the quantity exists, so whether a row exists never
# depends on data published after its date (FC6's lesson). Laid with ``dx._fn_data.lay``.
# Look-back (decision 12): the 8-quarter slope reads 9 quarters (the scaler of the oldest is
# assets of q-8); the 12-quarter quantities read 13 and are blanked once the shown period end is
# more than 1,461 - (13 x 91.31 + 20) days old, so no score reads a period end more than 4
# years back (the 500-day panel rule alone would allow 4.6 years).

_FC8F: dict[str, pl.DataFrame] = {}
_FC8_ITEMS = ["gross_profit_q", "op_income_q", "cfo_q", "net_income_q", "assets", "equity"]
_FC8_LINES = {  # line: (numerator, scaler)
    "gp": ("gross_profit_q", "assets"),
    "op": ("op_income_q", "assets"),
    "cfo": ("cfo_q", "assets"),
    "ni": ("net_income_q", "assets"),
    "roe": ("net_income_q", "equity"),
}
_FC8_NQ = 12  # quarters of ratios kept per row (lags 0..11)
_FC8_DEEP = {"s12d": 13, "t12d": 13}  # quarters read back, where past the 500-day rule's room
_FC8_CAP_DAYS = 1461  # decision 12, calendar days


def _fc8_wide() -> pl.DataFrame:
    """``dx._fn_data.wide`` over the FC8 items, input rows with ``end >= avail`` dropped."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FC8_ITEMS).filter(pl.col("end") < pl.col("avail"))
    out = None
    for it in _FC8_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        out = part if out is None else out.join(part, on=["cik", "end"], how="full", coalesce=True)
    return out.sort("cik", "end")


def _fc8_design(n: int, dummies: bool) -> tuple[np.ndarray, np.ndarray, float]:
    """For n quarters (column 0 the latest, at time n): the row vector giving the OLS slope on
    the time index, the residual-maker matrix and the slope's variance factor."""
    t = np.arange(n, 0, -1, dtype=np.float64)
    if dummies:
        X = np.column_stack([t] + [(np.arange(n) % 4 == s).astype(np.float64) for s in range(4)])
    else:
        X = np.column_stack([t, np.ones(n)])
    inv = np.linalg.inv(X.T @ X)
    a = (inv @ X.T)[0]
    M = np.eye(n) - X @ inv @ X.T
    return a, M, float(inv[0, 0])


def _fc8_dedup(df: pl.DataFrame, av: str) -> pl.DataFrame:
    """One row per firm and quarter: where a firm's period ends fall within 20 days of each
    other (a fiscal-calendar change, a 52/53-week comparative), only the first published is
    kept, so a period published later can never displace it in the nearest-quarter match."""
    new = (pl.col("cik") != pl.col("cik").shift(1)) | (
        (pl.col("end") - pl.col("end").shift(1)).dt.total_days() > 20
    )
    d = df.sort("cik", "end").with_columns(new.fill_null(True).cum_sum().alias("_g"))
    d = d.sort(av, "end", nulls_last=True).group_by("_g", maintain_order=True).first()
    return d.drop("_g").sort("cik", "end")


def _fc8_line(w: pl.DataFrame, line: str) -> pl.DataFrame:
    """Per (cik, end) where the line's ratio exists: the trend quantities of the last 8 or 12
    quarters' ratios and the controls, each with its availability (``<q>__av``: the latest
    input it reads) and the period end shown (``end``)."""
    num, scl = _FC8_LINES[line]
    # the scaler of the previous quarter, matched among periods that report it only (a period
    # end tagged for another item alone, such as a stray 1 October, must not hide it)
    sc = _fc8_dedup(w.filter(pl.col(scl).is_not_null()), f"{scl}__av").select(
        "cik", pl.col("end").alias("end_l"), pl.col(scl).alias(f"{scl}_1"),
        pl.col(f"{scl}__av").alias(f"{scl}__av_1"),
    ).sort("end_l")  # fmt: skip
    r = w.filter(pl.col(num).is_not_null()).select("cik", "end", num, f"{num}__av")
    r = _fc8_dedup(r, f"{num}__av")
    r = r.with_columns((pl.col("end") - pl.duration(days=91)).alias("_t")).sort("_t")
    r = r.join_asof(
        sc, left_on="_t", right_on="end_l", by="cik", strategy="nearest", tolerance="20d",
        check_sortedness=False,
    ).drop("_t", "end_l").sort("cik", "end")  # fmt: skip
    ok = (pl.col(f"{scl}_1") > 0) & pl.col(num).is_not_null()
    r = r.filter(ok).select(
        "cik", "end",
        (pl.col(num) / pl.col(f"{scl}_1")).alias("y"),
        _mx(f"{num}__av", f"{scl}__av_1").alias("y__av"),
    )  # fmt: skip
    r = r.filter(pl.col("y").is_finite())
    for k in range(1, _FC8_NQ):
        r = _lag(r, ["y"], k, f"_{k}")
    ycols = ["y"] + [f"y_{k}" for k in range(1, _FC8_NQ)]
    acols = ["y__av"] + [f"y__av_{k}" for k in range(1, _FC8_NQ)]
    Y = _fc6_np(r, ycols)
    AV = _fc6_days(r, acols)
    out: dict[str, np.ndarray] = {}

    def put(q: str, val: np.ndarray, n: int) -> None:
        ok = np.isfinite(Y[:, :n]).all(axis=1) & np.isfinite(val)
        out[q] = np.where(ok, val, np.nan)
        out[f"{q}__av"] = np.where(ok, AV[:, :n].max(axis=1), np.nan)

    with np.errstate(invalid="ignore", divide="ignore"):
        for n, dm, q in ((8, True, "s8d"), (8, False, "s8"), (12, True, "s12d")):
            a, M, v00 = _fc8_design(n, dm)
            put(q, Y[:, :n] @ a, n)
            if q in ("s8d", "s12d"):  # t statistic of the slope (``__t8``, ``__t12``)
                res = Y[:, :n] @ M.T
                s2 = (res**2).sum(axis=1) / (n - 5)
                put(f"t{q[1:]}", (Y[:, :n] @ a) / np.sqrt(s2 * v00), n)
        # twin momentum (FC8 e): mean of the last 2 quarters minus the mean of the last 8
        put("tw", Y[:, :2].mean(axis=1) - Y[:, :8].mean(axis=1), 8)
        # controls, on the main's rows and dating: the latest year-on-year change and the
        # trailing-four-quarter level
        put("yoy", Y[:, 0] - Y[:, 4], 8)
        put("lvl", Y[:, :4].mean(axis=1), 8)
        # second batch: the slope split into the latest change and the three before it
        # (``__old``, ``__acc``), and the part of the plain slope the seasonal one lacks
        # (``__seq``): s8 = (32 s8d + 42 seq) / 42, seq = sum_j b_j (y[j] + y[j+4]) / 42
        d = Y[:, :4] - Y[:, 4:8]  # the four latest year-on-year changes
        put("old", d[:, 1:].mean(axis=1), 8)
        put("acc", d[:, 0] - d[:, 1:].mean(axis=1), 8)
        b = np.array([1.5, 0.5, -0.5, -1.5])
        put("seq", ((Y[:, :4] + Y[:, 4:8]) @ b) / 42, 8)
        # third batch: seq = 2 x seas + dtr, the year-ago seasonal shape (``__seas``) and the
        # trend of the year-on-year changes (``__dtr``)
        put("seas", (Y[:, 4:8] @ b) / 42, 8)
        put("dtr", (d @ b) / 42, 8)
    cols = [pl.Series(k, v) for k, v in out.items()]
    return r.select("cik", "end").with_columns(cols)


def _fc8_frame(line: str) -> pl.DataFrame:
    if line not in _FC8F:
        if "w" not in _FC8F:
            _FC8F["w"] = _fc8_wide()
        _FC8F[line] = _fc8_line(_FC8F["w"], line)
    return _FC8F[line]


def _fc8_lay(p, line: str, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of quantity ``q`` of a line's frame on the panel; rows only where it
    exists; blanked where the oldest period end read would be past the 4-year cap."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _fc8_frame(line)
    fr = fr.filter(pl.col(q).is_not_nan() & pl.col(q).is_not_null())
    df = fr.select(
        "cik", "end", pl.col(q).alias("x"), pl.col(f"{q}__av").cast(pl.Int32).cast(pl.Date)
        .alias("avail")
    )  # fmt: skip
    v, s = D.lay(p, df)
    a = D.age(s)
    deep = _FC8_DEEP.get(q, 0)
    if deep:
        e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
        today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        room = _FC8_CAP_DAYS - (deep * 91.31 + 20)
        with np.errstate(invalid="ignore"):
            v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32), a.astype(np.float32)


def _fc8_laid(p, c: Ctx, line: str, q: str) -> tuple[np.ndarray, np.ndarray]:
    """``_fc8_lay`` cached in the context (``r2fc8_v_<line>_<q>``, ``r2fc8_age_<line>_<q>``)."""
    kv, ka = f"r2fc8_v_{line}_{q}", f"r2fc8_age_{line}_{q}"
    if kv not in c.cached_keys() or ka not in c.cached_keys():
        v, a = _fc8_lay(p, line, q)
        c.get(kv, lambda: v)
        c.get(ka, lambda: a)
    return c.get(kv, lambda: None), c.get(ka, lambda: None)


def _fc8_v(p, c: Ctx, line: str, q: str = "s8d") -> np.ndarray:
    return _fc8_laid(p, c, line, q)[0]


def _fc8_rank_mean(c: Ctx, xs: list[np.ndarray], min_n: int) -> np.ndarray:
    """Mean of the centred cross-sectional ranks of ``xs`` where at least ``min_n`` exist."""
    u = c.univ
    tot = np.zeros(u.shape, dtype=np.float32)
    cnt = np.zeros(u.shape, dtype=np.int16)
    for x in xs:
        r = ops.cs_rank(x, u)
        ok = np.isfinite(r)
        tot += np.where(ok, r, 0).astype(np.float32)
        cnt += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(cnt >= min_n, tot / cnt, np.nan).astype(np.float32)


def _fc8(name: str, desc: str, **kw):
    return alpha(f"r2_fc8_profit_trend{name}", FAMILY, "FC8", desc, horizon="3-12m", **kw)


# --------------------------------------------------------------------------- FC8, first batch
# planned before any result: the catalogue's variants (a-e), the slope without seasonal
# intercepts (the paper's plain trend), the trend's t statistic (a reliable trend rather than a
# big one), and the slope on the other lines.


@_fc8("", "Slope of gross_profit_q / assets[1] over the last 8 quarters (all required) on a "
      "time index with quarter-of-year intercepts; dated by the latest input, state (FC8 a)")  # fmt: skip
def fc8_main(p, c):
    return _fc8_v(p, c, "gp")


@_fc8("__op", "The same slope on op_income_q / assets[1] (FC8 b; covers more firms)")
def fc8_op(p, c):
    return _fc8_v(p, c, "op")


@_fc8("__cmb", "Gross-profit slope where it exists, else the operating-income slope, each "
      "ranked (centred) within its own group (FC8 c)")  # fmt: skip
def fc8_cmb(p, c):
    def f():
        u = c.univ
        g, o = _fc8_v(p, c, "gp"), _fc8_v(p, c, "op")
        rg = ops.cs_rank(g, u)
        ro = ops.cs_rank(np.where(np.isfinite(g), np.nan, o), u)
        return np.where(np.isfinite(rg), rg, ro).astype(np.float32)

    return c.get("r2fc8_cmb", f)


@_fc8("__q12", "Gross-profit slope over 12 quarters with quarter-of-year intercepts (FC8 d; "
      "reads 13 quarters, blanked past the 4-year cap)")  # fmt: skip
def fc8_q12(p, c):
    return _fc8_v(p, c, "gp", "s12d")


@_fc8("__twin", "Twin-momentum style (FC8 e): for NI / equity[1], NI / assets[1], CFO / "
      "assets[1] and op income / assets[1], the mean of the last 2 quarters minus the mean of "
      "the last 8; mean of the centred ranks (at least 2)")  # fmt: skip
def fc8_twin(p, c):
    def f():
        xs = [_fc8_v(p, c, ln, "tw") for ln in ("roe", "ni", "cfo", "op")]
        return _fc8_rank_mean(c, xs, 2)

    return c.get("r2fc8_twin", f)


@_fc8("__ols8", "Gross-profit / assets[1] slope over 8 quarters without quarter-of-year "
      "intercepts (a plain time trend: weights the latest and oldest quarters most)")  # fmt: skip
def fc8_ols8(p, c):
    return _fc8_v(p, c, "gp", "s8")


@_fc8("__t8", "t statistic of the main slope (8 quarters, quarter-of-year intercepts, 3 "
      "degrees of freedom): a reliable trend rather than a large one")  # fmt: skip
def fc8_t8(p, c):
    return _fc8_v(p, c, "gp", "t8d")


@_fc8("__t12", "t statistic of the 12-quarter seasonal slope of gross profit / assets[1] (7 "
      "degrees of freedom)")  # fmt: skip
def fc8_t12(p, c):
    return _fc8_v(p, c, "gp", "t12d")


@_fc8("__cfo", "The main slope on cfo_q / assets[1]")
def fc8_cfo(p, c):
    return _fc8_v(p, c, "cfo")


@_fc8("__ni", "The main slope on net_income_q / assets[1] (ROA trend)")
def fc8_ni(p, c):
    return _fc8_v(p, c, "ni")


@_fc8("__ctrl_gpa", "Control: the gross-profitability level, mean of the last 4 quarters' "
      "gross_profit_q / assets[1] (same rows and dating as the main)")  # fmt: skip
def fc8_ctrl_gpa(p, c):
    return _fc8_v(p, c, "gp", "lvl")


@_fc8("__ctrl_yoy", "Control: the latest year-on-year change of gross_profit_q / assets[1], "
      "y - y[4] (same rows and dating as the main)")  # fmt: skip
def fc8_ctrl_yoy(p, c):
    return _fc8_v(p, c, "gp", "yoy")


@_fc8("__xctrl", "The main slope minus its cross-sectional fit on the ranks of FC6's 12-quarter "
      "EPS track record (state), ROA (net_income_ttm / assets) and the latest year-on-year "
      "change (__ctrl_yoy): the trend beyond the steady-grower trait, the level and the news")  # fmt: skip
def fc8_xctrl(p, c):
    def f():
        xs = [_fc6_laid(p, c, "e", "frac12")[0], _fc3_roa(c), _fc8_v(p, c, "gp", "yoy")]
        return _fc3_xs(c, _fc8_v(p, c, "gp"), xs)

    return c.get("r2fc8_xctrl", f)


@_fc8("__xyoy", "The main slope minus its cross-sectional fit on the rank of the latest "
      "year-on-year change: what the other three quarters' changes add")  # fmt: skip
def fc8_xyoy(p, c):
    return c.get("r2fc8_xyoy", lambda: _fc3_xs(c, _fc8_v(p, c, "gp"), [_fc8_v(p, c, "gp", "yoy")]))


@_fc8("__vs", "The main slope sized by inverse volatility", scale="vol")
def fc8_vs(p, c):
    return _fc8_v(p, c, "gp")


@_fc8("__small", "The main slope in the less liquid half (63-session dollar volume, previous "
      "session) only; the catalogue predicts it is stronger there", gated=True)  # fmt: skip
def fc8_small(p, c):
    return ops.gate(_fc8_v(p, c, "gp"), ops.delay(c.liq_rank(63), 1) < 0)


# --------------------------------------------------------------------------- FC8, second batch
# after the first: the catalogue's slope earns 0.53 (h60) but is 0.69-0.73 P&L-correlated with
# the latest year-on-year change of the same ratio (0.59 alone), and beyond it the slope loses
# (``__xyoy`` -0.58; beyond FC6's track record, ROA and the change ``__xctrl`` -0.53): the
# seasonal slope is the mean of the four latest year-on-year changes, and given the latest one
# the three older ones point the wrong way. The plain slope (no seasonal intercepts) earns more
# (0.70). The gross-profitability level earns 0.76 and is only 0.1-0.2 correlated with the
# slope. Next: the slope split into its latest and older changes, the acceleration, the part
# of the plain slope that the seasonal one lacks, and the slope with the level.


@_fc8("__old", "The mean of the three year-on-year changes of gross_profit_q / assets[1] before "
      "the latest one (the trend without the latest change)")  # fmt: skip
def fc8_old(p, c):
    return _fc8_v(p, c, "gp", "old")


@_fc8("__acc", "Acceleration of gross profitability: the latest year-on-year change of "
      "gross_profit_q / assets[1] minus the mean of the three before it")  # fmt: skip
def fc8_acc(p, c):
    return _fc8_v(p, c, "gp", "acc")


@_fc8("__seq", "The part of the plain 8-quarter slope (__ols8) that the seasonal slope lacks: "
      "sum_j b_j (y[j] + y[j+4]) / 42, b = (1.5, 0.5, -0.5, -1.5) from the latest quarter "
      "(recent quarters against earlier ones within the year, over two years)")  # fmt: skip
def fc8_seq(p, c):
    return _fc8_v(p, c, "gp", "seq")


@_fc8("__lvl_tr", "Mean of the centred ranks of the gross-profitability level (__ctrl_gpa) and "
      "the main slope: profitable and improving")  # fmt: skip
def fc8_lvl_tr(p, c):
    return c.get(
        "r2fc8_lvl_tr",
        lambda: _fc8_rank_mean(c, [_fc8_v(p, c, "gp", "lvl"), _fc8_v(p, c, "gp")], 2),
    )


@_fc8("__xlvl", "The main slope minus its cross-sectional fit on the rank of the "
      "gross-profitability level: the trend beyond the level (the paper's claim)")  # fmt: skip
def fc8_xlvl(p, c):
    return c.get("r2fc8_xlvl", lambda: _fc3_xs(c, _fc8_v(p, c, "gp"), [_fc8_v(p, c, "gp", "lvl")]))


@_fc8("__ols8_small", "The plain slope (__ols8) in the less liquid half (63-session dollar "
      "volume, previous session) only", gated=True)  # fmt: skip
def fc8_ols8_small(p, c):
    return ops.gate(_fc8_v(p, c, "gp", "s8"), ops.delay(c.liq_rank(63), 1) < 0)


# --------------------------------------------------------------------------- FC8, third batch
# after the second: the residual variants above regress the raw slope on ranks; the raw slope
# is heavy-tailed, so for most names the residual is minus the fitted rank term and the books
# mostly short the regressor (``__xyoy`` is -0.38 P&L-correlated with ``__ctrl_yoy``). Redone
# below rank on rank. The older changes alone earn 0.48 and the acceleration 0.23. The
# sequential part of the plain slope (``__seq``) earns 0.78 (h40) and the level with the
# slope 0.91 (h60). Next: split ``__seq`` into last year's seasonal shape and the trend of the
# year-on-year changes; the level with the plain slope.


def _fc8_xs(c: Ctx, y: np.ndarray, xs: list[np.ndarray]) -> np.ndarray:
    """``_fc3_xs`` on the centred rank of y (the raw slope is heavy-tailed)."""
    return _fc3_xs(c, ops.cs_rank(y, c.univ), xs)


@_fc8("__xctrl_r", "The rank of the main slope minus its cross-sectional fit on the ranks of "
      "FC6's 12-quarter EPS track record (state), ROA (net_income_ttm / assets) and the latest "
      "year-on-year change (__ctrl_yoy)")  # fmt: skip
def fc8_xctrl_r(p, c):
    def f():
        xs = [_fc6_laid(p, c, "e", "frac12")[0], _fc3_roa(c), _fc8_v(p, c, "gp", "yoy")]
        return _fc8_xs(c, _fc8_v(p, c, "gp"), xs)

    return c.get("r2fc8_xctrl_r", f)


@_fc8("__xyoy_r", "The rank of the main slope minus its cross-sectional fit on the rank of the "
      "latest year-on-year change")  # fmt: skip
def fc8_xyoy_r(p, c):
    return c.get(
        "r2fc8_xyoy_r", lambda: _fc8_xs(c, _fc8_v(p, c, "gp"), [_fc8_v(p, c, "gp", "yoy")])
    )


@_fc8("__xlvl_r", "The rank of the main slope minus its cross-sectional fit on the rank of the "
      "gross-profitability level")  # fmt: skip
def fc8_xlvl_r(p, c):
    return c.get(
        "r2fc8_xlvl_r", lambda: _fc8_xs(c, _fc8_v(p, c, "gp"), [_fc8_v(p, c, "gp", "lvl")])
    )


@_fc8("__seas", "Last year's seasonal shape: sum_j b_j y[j+4] / 42, b = (1.5, 0.5, -0.5, -1.5) "
      "(the seasons of the latest quarters strong, the next quarter's season weak, a year ago)")  # fmt: skip
def fc8_seas(p, c):
    return _fc8_v(p, c, "gp", "seas")


@_fc8("__dtr", "Trend of the year-on-year changes: sum_j b_j (y[j] - y[j+4]) / 42 = (1.5 d0 + "
      "0.5 d1 - 0.5 d2 - 1.5 d3) / 42 (recent changes against older ones)")  # fmt: skip
def fc8_dtr(p, c):
    return _fc8_v(p, c, "gp", "dtr")


@_fc8("__lvl_ols", "Mean of the centred ranks of the gross-profitability level and the plain "
      "8-quarter slope (__ols8)")  # fmt: skip
def fc8_lvl_ols(p, c):
    return c.get(
        "r2fc8_lvl_ols",
        lambda: _fc8_rank_mean(c, [_fc8_v(p, c, "gp", "lvl"), _fc8_v(p, c, "gp", "s8")], 2),
    )


# =========================================================================== FC10 cash_vs_accrual_growth
# FC10 ``cash_vs_accrual_growth``: Sloan's result applied to changes. The change in earnings is
# the change in cash flow plus the change in accruals; the cash part persists and the accrual
# part reverses, but the release prices the total, because cash flow is not known until the
# 10-Q. Report: docs/alpha_research/reports/fu_changes/FC10.md.
#
# Per company x period end (rows where ``cfo_q``, ``net_income_q`` and the previous quarter's
# assets all exist): ``y = (2 x cfo_q - net_income_q) / assets[1]`` (cash earnings minus
# accruals), its seasonal change ``SD4(y)`` and that change standardised by its own previous 8
# values (D4, ``_standardise``). The same for the cash part ``cfo_q / assets[1]``, the accrual
# part ``(net_income_q - cfo_q) / assets[1]`` and free cash flow ``(2 x (cfo_q - capex_q) -
# net_income_q) / assets[1]``.
#
# Timing (decision 1): every quantity of a quarter is dated at the quarter's own date ``av``,
# the latest availability of its ``cfo_q``, ``net_income_q`` and the previous quarter's assets
# (cash flow waits for the 10-Q/10-K, t_Q; net income may come from the release, t_R). An input
# counts only if it was public by ``av``: a lagged value (or capex, or a TTM sum) first
# published later is missing, so no row moves later and nothing is used early (FC3's rule; the
# real-data truncation check passes with it). Input rows whose period end is on or after their
# own availability (mis-tagged) are dropped; where two period ends of a firm fall within 20 days
# only the first published is kept (FC8's lesson; ``lag_join`` does this for the lagged values
# since e1bc5ea). A quarter whose quantity cannot be computed hides older quarters on the panel
# (laid at ``av`` with a NaN value). ``gap`` = business days from t_R (the availability of the
# quarter's ``revenue_q``, else ``net_income_q``) to ``av`` (in practice the 10-Q's date, t_Q).
# Look-back (decision 12): the standardised change reads 13 quarters back (its 8th lag compares
# q-8 with q-12, scaled by the assets of q-13); it is blanked once the shown period end is more
# than 1,461 - (13 x 91.31 + 20) days old. The unscaled change reads 5 quarters, the TTM change
# 4 period ends (the TTM sums cover 8 quarters).

_FC10F: dict[str, pl.DataFrame] = {}
_FC10_ITEMS = ["revenue_q", "net_income_q", "cfo_q", "capex_q", "assets", "cfo_ttm",
               "net_income_ttm", "capex_ttm"]  # fmt: skip
_FC10_HOLD = 60  # HOLD(score, 60) of the catalogue
_FC10_SHORT = 20  # the short-hold variant (decision 14)
# cash minus accruals, cash part, accrual part, FCF; y = cfo + l x (cfo - ni) for l = 0.5, 2;
# the free-cash part alone (cfo - capex)
_FC10_Y = ("ca", "cfo", "acr", "fcf", "l05", "l2", "fcfo")
_FC10_CAP_DAYS = 1461  # decision 12, calendar days


def _fc10_wide() -> pl.DataFrame:
    """``wide`` over the FC10 items, input rows with ``end >= avail`` dropped."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FC10_ITEMS).filter(pl.col("end") < pl.col("avail"))
    out = None
    for it in _FC10_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        out = part if out is None else out.join(part, on=["cik", "end"], how="full", coalesce=True)
    return out.sort("cik", "end")


def _fc10_known(*cols: str) -> pl.Expr:
    """True where every given availability column is non-null and on or before ``av``."""
    return pl.all_horizontal(*[pl.col(c).is_not_null() & (pl.col(c) <= pl.col("av")) for c in cols])


def _fc10_change(r: pl.DataFrame, k: str, nlags: int = 8, min_n: int = 4) -> pl.DataFrame:
    """Per (cik, end) where ``y_<k>`` exists: ``d_<k>`` = SD4(y) and ``d_<k>_sur`` = d over
    the sd of its previous ``nlags`` values (at least ``min_n``, floored at 20% of their mean
    absolute value, clipped +-6; D4), each from values public by the row's ``av``."""
    y, dk = f"y_{k}", f"d_{k}"
    w = r.select("cik", "end", "av", y, pl.col("av").alias(f"{y}__av"))
    w = _lag(w.filter(pl.col(y).is_not_null()), [y], 4, "_4")
    d = pl.when(pl.col(f"{y}__av_4") <= pl.col("av")).then(pl.col(y) - pl.col(f"{y}_4"))
    w = w.select("cik", "end", "av", d.alias(dk), pl.col("av").alias(f"{dk}__av"))
    h = w
    for j in range(1, nlags + 1):
        lg = _lag(w.select("cik", "end", dk, f"{dk}__av"), [dk], j, f"_{j}")
        h = h.join(lg.select("cik", "end", f"{dk}_{j}", f"{dk}__av_{j}"), on=["cik", "end"],
                   how="left")  # fmt: skip
    H = np.column_stack([
        h.select(pl.when(pl.col(f"{dk}__av_{j}") <= pl.col("av")).then(pl.col(f"{dk}_{j}")))
        .to_series().to_numpy().astype(np.float64)
        for j in range(1, nlags + 1)
    ])  # fmt: skip
    H = np.where(np.isfinite(H), H, np.nan)
    n = np.isfinite(H).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        sd = np.fmax(np.nanstd(H, axis=1, ddof=1), 0.2 * np.nanmean(np.abs(H), axis=1))
        x = h[dk].to_numpy().astype(np.float64)
        ok = (n >= min_n) & np.isfinite(x) & (sd > 0)
        s = np.where(ok, np.clip(x / sd, -6, 6), np.nan)
    return h.select("cik", "end", dk, pl.Series(f"{dk}_sur", s))


def _fc10_frame() -> pl.DataFrame:
    """Per (cik, end): the quarter's date ``av``, the four series ``y_<k>``, their seasonal
    changes and standardised changes (``_fc10_change``), the TTM change ``ttm``, whether net
    income rose on the year ``dni_pos`` and the release-to-10-Q ``gap``."""
    col = pl.col
    w = _fc10_wide()
    w = _lag(w, ["assets"], 1, "_1")
    w = _lag(w, ["assets", "net_income_q", "cfo_ttm", "net_income_ttm", "capex_ttm"], 4, "_4")
    base = w.filter(
        col("cfo_q").is_not_null() & col("net_income_q").is_not_null() & (col("assets_1") > 0)
    ).with_columns(_mx("cfo_q__av", "net_income_q__av", "assets__av_1").alias("av"))
    base = _fc8_dedup(base, "av")
    cf, ni, a1 = col("cfo_q"), col("net_income_q"), col("assets_1")
    fcf = pl.when(_fc10_known("capex_q__av")).then(cf - col("capex_q"))
    ttm_in = ("cfo_ttm__av", "net_income_ttm__av", "cfo_ttm__av_4", "net_income_ttm__av_4",
              "assets__av_4")  # fmt: skip
    x, x4 = (
        2 * col("cfo_ttm") - col("net_income_ttm"),
        2 * col("cfo_ttm_4") - col("net_income_ttm_4"),
    )
    ttm = pl.when(_fc10_known(*ttm_in) & (col("assets_4") > 0)).then((x - x4) / col("assets_4"))
    # the same with free cash flow, cfo_ttm - capex_ttm (``__ttm_fcf``)
    xf = x - 2 * col("capex_ttm") - (x4 - 2 * col("capex_ttm_4"))
    ttm_f = pl.when(
        _fc10_known(*ttm_in, "capex_ttm__av", "capex_ttm__av_4") & (col("assets_4") > 0)
    )
    ttm_f = ttm_f.then(xf / col("assets_4"))
    rev_ok = _fc10_known("revenue_q__av")
    r = base.select(
        "cik", "end", "av",
        ((2 * cf - ni) / a1).alias("y_ca"),
        (cf / a1).alias("y_cfo"),
        ((ni - cf) / a1).alias("y_acr"),
        ((2 * fcf - ni) / a1).alias("y_fcf"),
        ((1.5 * cf - 0.5 * ni) / a1).alias("y_l05"),
        ((3 * cf - 2 * ni) / a1).alias("y_l2"),
        (fcf / a1).alias("y_fcfo"),
        pl.when(ttm.is_finite()).then(ttm).alias("ttm"),
        pl.when(ttm_f.is_finite()).then(ttm_f).alias("ttm_fcf"),
        pl.when(_fc10_known("net_income_q__av_4"))
        .then((ni > col("net_income_q_4")).cast(pl.Float64)).alias("dni_pos"),
        pl.when(rev_ok).then(col("revenue_q__av")).otherwise(col("net_income_q__av")).alias("_tr"),
    )  # fmt: skip
    tr = r["_tr"].to_numpy().astype("datetime64[D]")
    av = r["av"].to_numpy().astype("datetime64[D]")
    gap = np.maximum(np.busday_count(tr, av), 0).astype(np.float64)
    r = r.with_columns(pl.Series("gap", gap)).drop("_tr")
    for k in _FC10_Y:
        r = r.join(_fc10_change(r, k), on=["cik", "end"], how="left")
    return r.sort("cik", "end")


def _fc10_fr() -> pl.DataFrame:
    if "f" not in _FC10F:
        _FC10F["f"] = _fc10_frame()
    return _FC10F["f"]


def _fc10_depth(q: str) -> int:
    """Quarters read back by quantity ``q`` (its oldest period end, the scalers included)."""
    if q.endswith("_sur"):
        return 13
    if q.startswith("d_"):
        return 5
    return 4


def _fc10_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of FC10 frame column ``q`` on the panel, dated at the quarter's ``av`` (a
    NaN hides older quarters); blanked where the oldest period end read would be more than 4
    years old."""
    from veyra.research.alphas.dx import _fn_data as D

    fr = _fc10_fr()
    df = fr.select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"), pl.col("av").alias("avail"))
    v, s = D.lay(p, df)
    room = _FC10_CAP_DAYS - (_fc10_depth(q) * 91.31 + 20)
    if room < 500:  # the panel rule drops periods ended more than 500 days earlier
        e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
        today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        with np.errstate(invalid="ignore"):
            v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc10_laid(p, c: Ctx, q: str) -> tuple[np.ndarray, np.ndarray]:
    """``_fc10_lay`` cached in the context (``r2fc10_v_<q>``, ``r2fc10_age_<q>``)."""
    kv, ka = f"r2fc10_v_{q}", f"r2fc10_age_{q}"
    if kv not in c.cached_keys() or ka not in c.cached_keys():
        v, a = _fc10_lay(p, q)
        c.get(kv, lambda: v)
        c.get(ka, lambda: a)
    return c.get(kv, lambda: None), c.get(ka, lambda: None)


def _fc10_held(p, c: Ctx, q: str, hold: int | None = _FC10_HOLD, sign: float = 1.0) -> np.ndarray:
    """``HOLD(sign x q, hold)`` (D6): from the quantity's availability for ``hold`` sessions,
    NaN after; ``hold=None``: a state signal."""
    v, a = _fc10_laid(p, c, q)
    if hold is None:
        return (sign * v).astype(np.float32)
    return np.where(a < hold, sign * v, np.nan).astype(np.float32)


def _fc10_acc_level(c: Ctx) -> np.ndarray:
    """The old ``accruals`` alpha: minus (TTM net income - TTM CFO) over mean assets (the
    panel's point-in-time items)."""
    a = c.fund("assets")
    den = 0.5 * (a + ops.delay(a, 252))
    with np.errstate(invalid="ignore", divide="ignore"):
        x = -(c.fund("net_income_ttm") - c.fund("cfo_ttm")) / den
    return np.where(den > 0, x, np.nan).astype(np.float32)


def _fc10(name: str, desc: str, **kw):
    return alpha(f"r2_fc10_cash_vs_accrual_growth{name}", FAMILY, "FC10", desc, horizon="1-3m",
                 **kw)  # fmt: skip


# --------------------------------------------------------------------------- FC10, first batch
# planned before any result: the catalogue's variants (a-d), the hold (decision 14: a short
# hold and the catalogue's 60, plus the state and a late window as an event study), the two
# parts of the change taken apart, the unscaled change, the catalogue's prediction (gap >= 2)
# and the controls (accrual level, cash-flow surprise) with a residual after them.


@_fc10("", "SUR(y), y = (2 x cfo_q - net_income_q) / assets[1] (cash earnings minus accruals): "
       "the seasonal change standardised by its previous 8 values; held 60 sessions from the "
       "10-Q (FC10 a)")  # fmt: skip
def fc10_main(p, c):
    return _fc10_held(p, c, "d_ca_sur")


@_fc10("__h20", "The main score held 20 sessions from the 10-Q (short hold)")
def fc10_h20(p, c):
    return _fc10_held(p, c, "d_ca_sur", _FC10_SHORT)


@_fc10("__state", "The main score as a state signal: kept until the next quarter replaces it")
def fc10_state(p, c):
    return _fc10_held(p, c, "d_ca_sur", None)


@_fc10("__accr", "Accrual-driven growth only: -SUR((net_income_q - cfo_q) / assets[1]) where "
       "net income rose on the year (SD4 > 0), names outside at 0; held 60 sessions (FC10 b)",
       gated=True)  # fmt: skip
def fc10_accr(p, c):
    v = _fc10_held(p, c, "d_acr_sur", sign=-1.0)
    return ops.gate(v, _fc10_laid(p, c, "dni_pos")[0] > 0)


@_fc10("__ttm", "TTM version: the four-quarter change of (2 x cfo_ttm - net_income_ttm) over "
       "assets[4]; held 60 sessions from the 10-Q (FC10 c)")  # fmt: skip
def fc10_ttm(p, c):
    return _fc10_held(p, c, "ttm")


@_fc10("__fcf", "Free cash flow in place of CFO: SUR((2 x (cfo_q - capex_q) - net_income_q) / "
       "assets[1]); held 60 sessions (FC10 d)")  # fmt: skip
def fc10_fcf(p, c):
    return _fc10_held(p, c, "d_fcf_sur")


@_fc10("__raw", "The unscaled change SD4(y) of the main score (no own-history scaling); held "
       "60 sessions")  # fmt: skip
def fc10_raw(p, c):
    return _fc10_held(p, c, "d_ca")


@_fc10("__ctrl_cfo", "Control, the cash part alone (the old cash-flow surprise shape): "
       "SUR(cfo_q / assets[1]); held 60 sessions from the 10-Q")  # fmt: skip
def fc10_ctrl_cfo(p, c):
    return _fc10_held(p, c, "d_cfo_sur")


@_fc10("__accpart", "The accrual part alone: -SUR((net_income_q - cfo_q) / assets[1]), all "
       "firms; held 60 sessions")  # fmt: skip
def fc10_accpart(p, c):
    return _fc10_held(p, c, "d_acr_sur", sign=-1.0)


@_fc10("__ctrl_acc", "Control, the level of accruals (the old ``accruals``): -(net_income_ttm - "
       "cfo_ttm) / mean of assets now and a year ago")  # fmt: skip
def fc10_ctrl_acc(p, c):
    return _fc10_acc_level(c)


@_fc10("__gap2", "The main score where the 10-Q came 2 or more business days after the release "
       "(catalogue: stronger there), names outside at 0", gated=True)  # fmt: skip
def fc10_gap2(p, c):
    return ops.gate(_fc10_held(p, c, "d_ca_sur"), _fc10_laid(p, c, "gap")[0] >= 2)


@_fc10("__gap01", "The main score where the 10-Q came within a business day of the release (or "
       "with it), names outside at 0", gated=True)  # fmt: skip
def fc10_gap01(p, c):
    return ops.gate(_fc10_held(p, c, "d_ca_sur"), _fc10_laid(p, c, "gap")[0] < 2)


@_fc10("__vs", "The main score sized by inverse volatility", scale="vol")
def fc10_vs(p, c):
    return _fc10_held(p, c, "d_ca_sur")


@_fc10("__late", "Event study: the main score only 20-59 sessions after the 10-Q (names outside "
       "at 0): is there information past the short hold?", gated=True)  # fmt: skip
def fc10_late(p, c):
    v, a = _fc10_laid(p, c, "d_ca_sur")
    return ops.gate(v, (a >= _FC10_SHORT) & (a < _FC10_HOLD))


@_fc10("__xctrl", "The rank of the main score minus its cross-sectional fit on the ranks of the "
       "EPS SUE (held 60 sessions from the release), the cash-flow surprise (__ctrl_cfo) and the "
       "accrual level (__ctrl_acc)")  # fmt: skip
def fc10_xctrl(p, c):
    def f():
        xs = [_held(p, c, "esue", "sue"), _fc10_held(p, c, "d_cfo_sur"), _fc10_acc_level(c)]
        return _fc8_xs(c, _fc10_held(p, c, "d_ca_sur"), xs)

    return c.get("r2fc10_xctrl", f)


# --------------------------------------------------------------------------- FC10, second batch
# after the first: the catalogue's form earns 0.82 at h0 (IC t 6.3, residual 0.76), only 0.19
# P&L-correlated with the EPS SUE. Its two parts earn less alone (cash 0.66, accruals 0.69) and
# are 0.41 correlated: the combination is the point. The TTM change (c) earns most (0.97, 0.50
# correlated with the main), free cash flow (d) 0.89, accrual-driven growth (b) 0.83. The
# catalogue's prediction fails: gap >= 2 earns 0.42, gap < 2 0.88. The accrual level earns 0.92
# (P&L correlation 0.27). Next: the weight on accruals (plateau), the parts blended as ranks,
# the TTM form further, level with change, and what is left beyond the EPS surprise.


@_fc10("__l05", "SUR of y = cfo_q + 0.5 x (cfo_q - net_income_q), over assets[1]: less weight "
       "on the accrual part (plateau check); held 60 sessions")  # fmt: skip
def fc10_l05(p, c):
    return _fc10_held(p, c, "d_l05_sur")


@_fc10("__l2", "SUR of y = cfo_q + 2 x (cfo_q - net_income_q), over assets[1]: more weight on "
       "the accrual part (plateau check); held 60 sessions")  # fmt: skip
def fc10_l2(p, c):
    return _fc10_held(p, c, "d_l2_sur")


@_fc10("__parts", "Mean of the centred ranks of the cash part SUR(cfo / A1) and minus the accrual "
       "part SUR((ni - cfo) / A1), each held 60 sessions (the two parts as equals)")  # fmt: skip
def fc10_parts(p, c):
    return _mean_ranks(c, [_fc10_held(p, c, "d_cfo_sur"), _fc10_held(p, c, "d_acr_sur", sign=-1.0)])


@_fc10("__accr_neg", "Diagnostic, the complement of __accr: -SUR((ni - cfo) / A1) where net "
       "income fell on the year, names outside at 0", gated=True)  # fmt: skip
def fc10_accr_neg(p, c):
    v = _fc10_held(p, c, "d_acr_sur", sign=-1.0)
    return ops.gate(v, _fc10_laid(p, c, "dni_pos")[0] == 0)


@_fc10("__ttm_fcf", "TTM version with free cash flow: the four-quarter change of (2 x (cfo_ttm - "
       "capex_ttm) - net_income_ttm) over assets[4]; held 60 sessions")  # fmt: skip
def fc10_ttm_fcf(p, c):
    return _fc10_held(p, c, "ttm_fcf")


@_fc10("__ttm_vs", "__ttm sized by inverse volatility", scale="vol")
def fc10_ttm_vs(p, c):
    return _fc10_held(p, c, "ttm")


@_fc10("__ttm_state", "__ttm as a state signal (kept until the next quarter replaces it)")
def fc10_ttm_state(p, c):
    return _fc10_held(p, c, "ttm", None)


@_fc10("__ttm_h20", "__ttm held 20 sessions from the 10-Q (short hold)")
def fc10_ttm_h20(p, c):
    return _fc10_held(p, c, "ttm", _FC10_SHORT)


@_fc10("__blend_ttm", "Mean of the centred ranks of the main score and __ttm (each held 60 "
       "sessions): the latest quarter's change and the year's")  # fmt: skip
def fc10_blend_ttm(p, c):
    return _mean_ranks(c, [_fc10_held(p, c, "d_ca_sur"), _fc10_held(p, c, "ttm")])


@_fc10("__blend_lvl", "Mean of the centred ranks of the main score and the accrual level "
       "(__ctrl_acc): the change with the level")  # fmt: skip
def fc10_blend_lvl(p, c):
    return _mean_ranks(c, [_fc10_held(p, c, "d_ca_sur"), _fc10_acc_level(c)])


@_fc10("__xesue", "The rank of the main score minus its cross-sectional fit on the rank of the "
       "EPS SUE (held 60 sessions from the release)")  # fmt: skip
def fc10_xesue(p, c):
    def f():
        return _fc8_xs(c, _fc10_held(p, c, "d_ca_sur"), [_held(p, c, "esue", "sue")])

    return c.get("r2fc10_xesue", f)


# the event study (ex rows, industry-demeaned next-session returns by sessions since the 10-Q)
# puts the information in the first two sessions: 8.7 bp (t 6.9) on the first, 2.0 bp (t 1.7)
# on the second, nothing after (t between -1.6 and 2.0 up to 60 sessions). The 60-session hold
# is not the information horizon (decision 14): short holds of 2 and 5 sessions.


@_fc10("__h2", "The main score held 2 sessions from the 10-Q (the event study's horizon)")
def fc10_h2(p, c):
    return _fc10_held(p, c, "d_ca_sur", 2)


@_fc10("__h5", "The main score held 5 sessions from the 10-Q")
def fc10_h5(p, c):
    return _fc10_held(p, c, "d_ca_sur", 5)


@_fc10("__ttm_h5", "__ttm held 5 sessions from the 10-Q")
def fc10_ttm_h5(p, c):
    return _fc10_held(p, c, "ttm", 5)


# --------------------------------------------------------------------------- FC10, third batch
# after the second: the 2- and 5-session holds earn 1.09 / 1.01 at h0 (residual 1.06 / 0.96),
# but between filing seasons the book is a handful of names (weights of 0.5 on one name; the
# top 1% of name-days carry 30% of the absolute P&L, and the styled and plain versions of
# ``__h5`` are only 0.06 correlated because the style neutralisation skips thin days). The
# short holds again, traded only on sessions with at least 50 live names (no position
# otherwise), so the book is the filing season's event book. The weight on accruals is a
# plateau (0.5: 0.81, 1: 0.82, 2: 0.76), and the parts as equal ranks earn 0.78.


def _fc10_min_n(c: Ctx, x: np.ndarray, n: int = 50) -> np.ndarray:
    """x on sessions where at least n universe names have a score, NaN on the others."""
    k = (np.isfinite(x) & c.univ).sum(axis=1)
    return np.where((k >= n)[:, None], x, np.nan).astype(np.float32)


@_fc10("__h2_n50", "The main score held 2 sessions from the 10-Q, on sessions where at least 50 "
       "names have one (no position otherwise)")  # fmt: skip
def fc10_h2_n50(p, c):
    return _fc10_min_n(c, _fc10_held(p, c, "d_ca_sur", 2))


@_fc10("__h5_n50", "The main score held 5 sessions from the 10-Q, on sessions where at least 50 "
       "names have one (no position otherwise)")  # fmt: skip
def fc10_h5_n50(p, c):
    return _fc10_min_n(c, _fc10_held(p, c, "d_ca_sur", 5))


@_fc10("__h10_n50", "The main score held 10 sessions from the 10-Q, on sessions where at least "
       "50 names have one (no position otherwise)")  # fmt: skip
def fc10_h10_n50(p, c):
    return _fc10_min_n(c, _fc10_held(p, c, "d_ca_sur", 10))


@_fc10("__ttm_h5_n50", "__ttm held 5 sessions from the 10-Q, on sessions where at least 50 "
       "names have one")  # fmt: skip
def fc10_ttm_h5_n50(p, c):
    return _fc10_min_n(c, _fc10_held(p, c, "ttm", 5))


@_fc10("__fcf_h5_n50", "__fcf held 5 sessions from the 10-Q, on sessions where at least 50 "
       "names have one")  # fmt: skip
def fc10_fcf_h5_n50(p, c):
    return _fc10_min_n(c, _fc10_held(p, c, "d_fcf_sur", 5))


# --------------------------------------------------------------------------- FC10, fourth batch
# after the third: on filing-season sessions (at least 50 live names) the 2-session hold earns
# 1.75 at h0 (residual 1.75, IC t 7.5, 9 of 10 years positive, top 1% of name-days 13% of the
# absolute P&L), 5 sessions 1.48, 10 sessions 1.68; free cash flow at 5 sessions 1.67. The TTM
# form lasts longer (1.13 held 20 sessions, 0.71 held 5). Next: the plateau over hold and the
# count rule, sizing, the catalogue's gap prediction at the event horizon, and controls traded
# on exactly the main's book (the same names and sessions): the cash-flow surprise, the accrual
# part, the EPS SUE, the accrual level and 1-month reversal.


def _fc10_ev(p, c: Ctx, q: str = "d_ca_sur", hold: int = 2, n: int = 50, sign: float = 1.0):
    """``q`` held ``hold`` sessions from the 10-Q, on sessions with at least ``n`` live names."""
    return _fc10_min_n(c, _fc10_held(p, c, q, hold, sign=sign), n)


def _fc10_on_book(p, c: Ctx, x: np.ndarray, q: str = "d_ca_sur") -> np.ndarray:
    """x on the names and sessions of the ``__h2_n50`` book only (NaN elsewhere); with
    ``q="d_fcf_sur"`` the ``__fcf_h2_n50`` book."""
    return np.where(np.isfinite(_fc10_ev(p, c, q)), x, np.nan).astype(np.float32)


@_fc10("__h1_n50", "The main score on the first session after the 10-Q only, on sessions with "
       "at least 50 such names")  # fmt: skip
def fc10_h1_n50(p, c):
    return _fc10_ev(p, c, hold=1)


@_fc10("__h3_n50", "The main score held 3 sessions from the 10-Q, on sessions with at least 50 "
       "live names")  # fmt: skip
def fc10_h3_n50(p, c):
    return _fc10_ev(p, c, hold=3)


@_fc10("__h2_n20", "__h2_n50 with the count rule at 20 names (plateau check)")
def fc10_h2_n20(p, c):
    return _fc10_ev(p, c, n=20)


@_fc10("__h2_n100", "__h2_n50 with the count rule at 100 names (plateau check)")
def fc10_h2_n100(p, c):
    return _fc10_ev(p, c, n=100)


@_fc10("__h2_n50_vs", "__h2_n50 sized by inverse volatility", scale="vol")
def fc10_h2_n50_vs(p, c):
    return _fc10_ev(p, c)


@_fc10("__fcf_h2_n50", "__fcf (free cash flow) held 2 sessions from the 10-Q, on sessions with "
       "at least 50 live names")  # fmt: skip
def fc10_fcf_h2_n50(p, c):
    return _fc10_ev(p, c, "d_fcf_sur")


@_fc10("__gap2_h2_n50", "__h2_n50 where the 10-Q came 2 or more business days after the release "
       "(names outside at 0): the catalogue's prediction at the event horizon", gated=True)  # fmt: skip
def fc10_gap2_h2_n50(p, c):
    return ops.gate(_fc10_ev(p, c), _fc10_laid(p, c, "gap")[0] >= 2)


@_fc10("__gap01_h2_n50", "__h2_n50 where the 10-Q came within a business day of the release "
       "(names outside at 0)", gated=True)  # fmt: skip
def fc10_gap01_h2_n50(p, c):
    return ops.gate(_fc10_ev(p, c), _fc10_laid(p, c, "gap")[0] < 2)


@_fc10("__ctrl_cfo_h2_n50", "Control on the __h2_n50 book: the cash part SUR(cfo / A1) alone")
def fc10_ctrl_cfo_h2_n50(p, c):
    return _fc10_on_book(p, c, _fc10_laid(p, c, "d_cfo_sur")[0])


@_fc10("__accpart_h2_n50", "The accrual part -SUR((ni - cfo) / A1) alone, on the __h2_n50 book")
def fc10_accpart_h2_n50(p, c):
    return _fc10_on_book(p, c, -_fc10_laid(p, c, "d_acr_sur")[0])


@_fc10("__ctrl_sue_h2_n50", "Control on the __h2_n50 book: the latest EPS SUE (from the "
       "release, older news by the 10-Q)")  # fmt: skip
def fc10_ctrl_sue_h2_n50(p, c):
    return _fc10_on_book(p, c, c.fund("eps_sue"))


@_fc10("__ctrl_acc_h2_n50", "Control on the __h2_n50 book: the accrual level (__ctrl_acc)")
def fc10_ctrl_acc_h2_n50(p, c):
    return _fc10_on_book(p, c, _fc10_acc_level(c))


@_fc10("__ctrl_rev21_h2_n50", "Control on the __h2_n50 book: minus the 21-session log return "
       "through t - 1 (1-month reversal)")  # fmt: skip
def fc10_ctrl_rev21_h2_n50(p, c):
    lp = p.logp
    r = np.full(lp.shape, np.nan, dtype=np.float32)
    r[22:] = -(lp[21:-1] - lp[:-22])
    return _fc10_on_book(p, c, r)


# free cash flow beats CFO at every hold (60: 0.89 vs 0.82; 5: 1.67 vs 1.48; 2: 1.90 vs 1.75;
# TTM 1.15 vs 0.97): its plateau over hold and count rule.


@_fc10("__fcf_h1_n50", "__fcf on the first session after the 10-Q only, on sessions with at "
       "least 50 such names")  # fmt: skip
def fc10_fcf_h1_n50(p, c):
    return _fc10_ev(p, c, "d_fcf_sur", hold=1)


@_fc10("__fcf_h3_n50", "__fcf held 3 sessions from the 10-Q, on sessions with at least 50 live "
       "names")  # fmt: skip
def fc10_fcf_h3_n50(p, c):
    return _fc10_ev(p, c, "d_fcf_sur", hold=3)


@_fc10("__fcf_h2_n100", "__fcf_h2_n50 with the count rule at 100 names")
def fc10_fcf_h2_n100(p, c):
    return _fc10_ev(p, c, "d_fcf_sur", n=100)


# on the same book the cash part alone earns 1.96 and the CFO form (``__h2_n50``) has no
# residual after it and the EPS SUE (-0.06); the FCF form keeps 0.57. Is that the free cash
# flow surprise itself (capex news) rather than the accrual part? Controls on the FCF book.


@_fc10("__ctrl_fcfo_h2_n50", "Control on the __fcf_h2_n50 book: the free-cash part alone, "
       "SUR((cfo_q - capex_q) / assets[1])")  # fmt: skip
def fc10_ctrl_fcfo_h2_n50(p, c):
    return _fc10_on_book(p, c, _fc10_laid(p, c, "d_fcfo_sur")[0], "d_fcf_sur")


@_fc10("__ctrl_cfo_fb_h2_n50", "Control on the __fcf_h2_n50 book: the cash part alone, "
       "SUR(cfo_q / assets[1])")  # fmt: skip
def fc10_ctrl_cfo_fb_h2_n50(p, c):
    return _fc10_on_book(p, c, _fc10_laid(p, c, "d_cfo_sur")[0], "d_fcf_sur")


@_fc10("__ctrl_sue_fb_h2_n50", "Control on the __fcf_h2_n50 book: the latest EPS SUE")
def fc10_ctrl_sue_fb_h2_n50(p, c):
    return _fc10_on_book(p, c, c.fund("eps_sue"), "d_fcf_sur")


# =========================================================================== FC12 expected_sue_next
# FC12 ``expected_sue_next``: seasonal earnings changes are positively autocorrelated at lags one
# to three and negatively at lag four (Bernard and Thomas 1990). Prices behave as if the next
# change were unpredictable, so the predictable part is earned around the next release.
# Report: docs/alpha_research/reports/fu_changes/FC12.md.
#
# Per company x quarter q (rows where the quarter's ``eps_q`` exists, dated at its own
# availability ``av``: the release, t_R, when one came before the 10-Q): sue(q) = SD4(eps_q)
# over the sd of its previous 8 values (D4, FC1's ``_standardise``), and the previous quarters'
# sue[1], sue[2], sue[3], each counted only if public by ``av`` (decision 15). With each clipped
# +-3: F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (all four required).
# Expected next release E_R (D11): t_R of quarter q-3 (the same fiscal quarter a year before
# q+1) + 364 days, else t_R(q) + 91 days; rolled forward to a session on the panel. Only past
# release dates are read. t_R of a quarter = the first availability of its eps_q, revenue_q or
# net_income_q (the release-dated items).
# Pre-release window w: sessions from E_R - w on, while no later quarter has been released, at
# most E_R + 10. The position is held into the close before t_R, so the window includes the
# release reaction. No position outside the window (NaN; the window alphas are gated), and none
# on sessions with fewer than 50 names in the window (FC10's count rule: the evaluator scales
# thin days to gross 1).
#
# Look-back (decision 12): with an 8-quarter sd, sue[3] would read q-15, more than 4 years
# before the window (about 95-150 days after q's period end). sue[3] is therefore standardised
# over its previous 7 values (it reads q-14, as sue[2] does), and the score is blanked once q's
# period end is more than 1,461 - (14 x 91.31 + 20) = 163 days old.

_FC12F: dict[str, pl.DataFrame] = {}
_FC12_ITEMS = ["eps_q", "revenue_q", "net_income_q"]  # the release-dated items
_FC12_W = (0.35, 0.20, 0.10, -0.25)  # catalogue weights on sue, sue[1], sue[2], sue[3]
_FC12_ROOM = 1461 - (14 * 91.31 + 20)  # days q's period end may be old (decision 12)
_FC12_N = 50  # count rule: at least this many names in the window
_FC12_WREG_DAYS = 300  # regression variant: target quarters ended within this many days


def _fc12_wide() -> pl.DataFrame:
    """``wide`` over the release-dated items, input rows with ``end >= avail`` dropped."""
    from veyra.research.alphas.dx import _fn_data as D

    df = D.long_items(_FC12_ITEMS).filter(pl.col("end") < pl.col("avail"))
    out = None
    for it in _FC12_ITEMS:
        part = df.filter(pl.col("item") == it).select(
            "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
        )
        out = part if out is None else out.join(part, on=["cik", "end"], how="full", coalesce=True)
    return out.sort("cik", "end")


def _fc12_rel() -> pl.DataFrame:
    """Per (cik, end) where the quarter's eps_q, revenue_q or net_income_q exists: ``rel`` = t_R,
    the first availability of any of them; ``rel_3`` / ``rel_4``, t_R of the quarters 3 and 4
    back (null unless public by ``rel``); ``endd``, the period end as a day number. Period ends
    within 20 days of each other keep only the first published."""
    if "rel" not in _FC12F:
        w = _fc12_wide()
        r = w.select(
            "cik", "end",
            pl.min_horizontal(*[f"{it}__av" for it in _FC12_ITEMS]).alias("rel"),
        )  # fmt: skip
        r = _fc8_dedup(r, "rel").with_columns(pl.col("rel").alias("rel__av"))
        r = _lag(r, ["rel"], 3, "_3")
        r = _lag(r, ["rel"], 4, "_4")
        own = pl.col("rel")
        _FC12F["rel"] = r.select(
            "cik", "end", "rel",
            pl.when(pl.col("rel__av_3") <= own).then(pl.col("rel_3")).alias("rel_3"),
            pl.when(pl.col("rel__av_4") <= own).then(pl.col("rel_4")).alias("rel_4"),
            pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("endd"),
        )  # fmt: skip
    return _FC12F["rel"]


def _fc12_known(col: str, k: int) -> pl.Expr:
    """Lag k of ``col`` (``<col>_<k>``) where public by the row's ``av``, clipped +-3."""
    return pl.when(pl.col(f"{col}__av_{k}") <= pl.col("av")).then(pl.col(f"{col}_{k}")).clip(-3, 3)


def _fc12_frame(item: str) -> pl.DataFrame:
    """Per (cik, end) where ``item`` exists, dated at its own availability ``av``:

    - ``s0`` .. ``s3``: sue, sue[1], sue[2], sue[3] of ``item`` (SD4 over the sd of the previous
      8 values; 7 for sue[3]), each clipped +-3 and public by ``av``;
    - ``F`` (catalogue weights), ``Fl`` (the lag terms only: 0.20 sue[1] + 0.10 sue[2] - 0.25
      sue[3]), both NaN unless all four exist;
    - ``er``: expected next release (D11: t_R of quarter q-3 + 364 days, else t_R(q) + 91; the
      fallback also where the prediction is not 21-182 days after t_R(q)); ``er2``: t_R(q) +
      last year's spacing t_R(q-3) - t_R(q-4) (same fallback); day numbers;
    - ``endd``: the period end as a day number;
    - ``r0`` .. ``r4``: the surprise standardised over the previous 4 values (all 4 required;
      reads 8 quarters back) and its lags 1-4, clipped +-3: the regression variant's rows.
    """
    w = _fc12_wide()
    y = w.filter(pl.col(item).is_not_null()).select(
        "cik", "end", pl.col(item).alias("y"), pl.col(f"{item}__av").alias("av")
    )
    y = _fc8_dedup(y, "av").with_columns(pl.col("av").alias("y__av"))
    y = _lag(y, ["y"], 4, "_4")
    d = y.select(
        "cik", "end", "av",
        pl.when(pl.col("y__av_4") <= pl.col("av")).then(pl.col("y") - pl.col("y_4")).alias("d"),
        pl.col("av").alias("d__av"),
    )  # fmt: skip
    f = d.select("cik", "end", "av")
    for nl, mn, nm in ((8, 4, "s8"), (7, 4, "s7"), (4, 4, "s4")):
        s = _standardise(d, "d", nlags=nl, min_n=mn)
        f = f.join(
            s.select("cik", "end", pl.col("d_sur").fill_nan(None).alias(nm)),
            on=["cik", "end"], how="left",
        )  # fmt: skip
        f = f.with_columns(pl.col("av").alias(f"{nm}__av"))
    for k in (1, 2):
        f = _lag(f, ["s8"], k, f"_{k}")
    f = _lag(f, ["s7"], 3, "_3")
    for k in (1, 2, 3, 4):
        f = _lag(f, ["s4"], k, f"_{k}")
    s0 = pl.col("s8").clip(-3, 3)
    s1, s2, s3 = _fc12_known("s8", 1), _fc12_known("s8", 2), _fc12_known("s7", 3)
    a, b, cc, dd = _FC12_W
    rel = _fc12_rel().select("cik", "end", "rel", "rel_3", "rel_4")
    f = f.join(rel, on=["cik", "end"], how="left")
    own = pl.col("av")
    tr = pl.coalesce(pl.when(pl.col("rel") <= own).then(pl.col("rel")), own)  # t_R(q)
    fb = tr + pl.duration(days=91)
    day = pl.Int32
    er = pl.coalesce(pl.col("rel_3") + pl.duration(days=364), fb)
    er2 = pl.coalesce(tr + (pl.col("rel_3") - pl.col("rel_4")), fb)
    # a predicted date within 20 days of t_R(q) or more than 182 days after it (a data error in
    # the old dates) falls back
    near, far = tr + pl.duration(days=20), tr + pl.duration(days=182)
    er = pl.when((er > near) & (er <= far)).then(er).otherwise(fb)
    er2 = pl.when((er2 > near) & (er2 <= far)).then(er2).otherwise(fb)
    out = f.select(
        "cik", "end", "av",
        s0.alias("s0"), s1.alias("s1"), s2.alias("s2"), s3.alias("s3"),
        (a * s0 + b * s1 + cc * s2 + dd * s3).alias("F"),
        (s0 * 0 + b * s1 + cc * s2 + dd * s3).alias("Fl"),
        er.cast(day).cast(pl.Float64).alias("er"),
        er2.cast(day).cast(pl.Float64).alias("er2"),
        pl.col("end").cast(day).cast(pl.Float64).alias("endd"),
        pl.col("s4").clip(-3, 3).alias("r0"),
        *[_fc12_known("s4", k).alias(f"r{k}") for k in (1, 2, 3, 4)],
    )  # fmt: skip
    return out.sort("cik", "end")


def _fc12_fr(fr: str) -> pl.DataFrame:
    if fr not in _FC12F:
        _FC12F[fr] = _fc12_frame({"e": "eps_q", "r": "revenue_q"}[fr])
    return _FC12F[fr]


def _fc12_lay(p, fr: str, q: str) -> np.ndarray:
    """Frame column ``q`` laid on the panel (``fr="rel"``: the release frame, dated t_R; else
    the surprise frame of eps_q ("e") or revenue_q ("r"), dated ``av``); NaN hides older rows."""
    from veyra.research.alphas.dx import _fn_data as D

    src, av = (_fc12_rel(), "rel") if fr == "rel" else (_fc12_fr(fr), "av")
    df = src.select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"), pl.col(av).alias("avail"))
    return D.lay(p, df)[0].astype(np.float32)


def _fc12_v(p, c: Ctx, fr: str, q: str) -> np.ndarray:
    """``_fc12_lay`` cached in the context as ``r2fc12_v_<fr>_<q>`` (the leak checks seed these)."""
    return c.get(f"r2fc12_v_{fr}_{q}", lambda: _fc12_lay(p, fr, q))


def _fc12_pos(p, c: Ctx, fr: str = "e", er: str = "er") -> np.ndarray:
    """Sessions from the expected next release (t - E_R's session), where the shown quarter's
    next release is still to come (no later period released), q's period end is at most
    ``_FC12_ROOM`` days old and t <= E_R + 10; NaN elsewhere."""

    def f():
        days = p.dates.astype("datetime64[D]").astype(np.int64).astype(np.float64)
        e = _fc12_v(p, c, fr, er)
        endq = _fc12_v(p, c, fr, "endd")
        rel = _fc12_v(p, c, "rel", "endd")
        idx = np.searchsorted(days, np.where(np.isfinite(e), e, np.inf))  # first session >= E_R
        pos = (np.arange(len(days))[:, None] - idx).astype(np.float32)
        del idx
        with np.errstate(invalid="ignore"):
            ok = np.isfinite(e) & (days[:, None] - endq <= _FC12_ROOM) & ~(rel > endq + 20)
            ok &= pos <= 10
        return np.where(ok, pos, np.nan).astype(np.float32)

    return c.get(f"r2fc12_pos_{fr}_{er}", f)


def _fc12_win(p, c: Ctx, x: np.ndarray, w: int = 15, fr: str = "e", er: str = "er",
              n: int = _FC12_N, book: str = "F") -> np.ndarray:  # fmt: skip
    """``x`` in the pre-release window (E_R - w .. E_R + 10 sessions, until the release) of the
    names whose ``book`` value exists, on sessions with at least ``n`` such universe names; NaN
    elsewhere."""
    pos = _fc12_pos(p, c, fr, er)
    with np.errstate(invalid="ignore"):
        inw = (pos >= -w) & np.isfinite(_fc12_v(p, c, fr, book))
    k = (inw & c.univ).sum(axis=1)
    return np.where(inw & (k >= n)[:, None], x, np.nan).astype(np.float32)


def _fc12_wts(p, fr: str = "e") -> np.ndarray:
    """(T, 4) weights of FC12 (d): at each calendar month end, a pooled OLS (with intercept) of
    the 4-quarter-sd surprise ``r0`` on its lags ``r1`` .. ``r4`` over the quarters public by
    then whose period ended within ``_FC12_WREG_DAYS`` days (at least 500); each session uses
    the latest month end before it. The window keeps every input within 4 years of the session
    (target ends >= M - 300 days, lags read 12 quarters back, used for at most a month)."""
    fr_ = _fc12_fr(fr).filter(
        pl.all_horizontal(*[pl.col(f"r{k}").is_not_null() & pl.col(f"r{k}").is_not_nan()
                            for k in range(5)])
    )  # fmt: skip
    av = fr_["av"].to_numpy().astype("datetime64[D]")
    en = fr_["end"].to_numpy().astype("datetime64[D]")
    X = np.column_stack([fr_[f"r{k}"].to_numpy().astype(np.float64) for k in range(5)])
    d64 = p.dates.astype("datetime64[D]")
    months = np.arange(d64[0].astype("datetime64[M]") - 1, d64[-1].astype("datetime64[M]") + 1)
    mends = (months + 1).astype("datetime64[D]") - 1
    W = np.full((len(mends), 4), np.nan)
    for i, m in enumerate(mends):
        sel = (av <= m) & (en >= m - np.timedelta64(_FC12_WREG_DAYS, "D"))
        if sel.sum() < 500:
            continue
        A = np.column_stack([np.ones(sel.sum()), X[sel, 1:]])
        W[i] = np.linalg.lstsq(A, X[sel, 0], rcond=None)[0][1:]
    j = np.searchsorted(mends, d64, side="left") - 1  # latest month end strictly before
    out = np.where((j >= 0)[:, None], W[np.maximum(j, 0)], np.nan)
    return out


def _fc12_F(p, c: Ctx, fr: str = "e", how: str = "F") -> np.ndarray:
    """The laid score: ``how`` a frame column ("F", "Fl", "s0", "s3"), or "reg" (FC12 d: the
    four laid surprises weighted by ``_fc12_wts``)."""
    if how != "reg":
        return _fc12_v(p, c, fr, how)

    def f():
        wt = c.get(f"r2fc12_wts_{fr}", lambda: _fc12_wts(p, fr))
        out = np.zeros((p.T, p.N), dtype=np.float32)
        for k in range(4):
            out += (wt[:, k : k + 1] * _fc12_v(p, c, fr, f"s{k}")).astype(np.float32)
        return out

    return c.get(f"r2fc12_reg_{fr}", f)


def _fc12(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc12_expected_sue_next{name}", FAMILY, "FC12", desc, horizon="weeks", **kw)


_D12 = ("F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each "
        "clipped +-3, all public by the latest release)")  # fmt: skip
_W12 = ("in the pre-release window: from w sessions before the expected next release (t_R of "
        "the same fiscal quarter a year earlier + 364 days) until the release, at most 10 "
        "sessions after the expected date; sessions with at least 50 such names")  # fmt: skip


# --------------------------------------------------------------------------- FC12, first batch
# planned before any result: the catalogue's variants (a-f: windows 15 / 5 / 30, regression
# weights, the lag-four term alone, revenue), a 2-session window (the catalogue predicts the
# return sits in the three sessions around the release), another expected-date rule, the lag
# terms without the latest surprise, the controls (latest SUE on the same book; the earnings
# announcement premium: long every name in the window), the smaller half, z and vol sizing.


@_fc12("", f"{_D12}, {_W12}, w = 15 (FC12 a)")
def fc12_main(p, c):
    return _fc12_win(p, c, _fc12_F(p, c))


@_fc12("__w5", f"{_D12}, {_W12}, w = 5 (FC12 b)")
def fc12_w5(p, c):
    return _fc12_win(p, c, _fc12_F(p, c), w=5)


@_fc12("__w30", f"{_D12}, {_W12}, w = 30 (FC12 c)")
def fc12_w30(p, c):
    return _fc12_win(p, c, _fc12_F(p, c), w=30)


@_fc12("__w2", f"{_D12}, {_W12}, w = 2: the sessions around the release only")
def fc12_w2(p, c):
    return _fc12_win(p, c, _fc12_F(p, c), w=2)


@_fc12("__er2", f"{_D12}, in the w = 15 pre-release window with the expected date from last "
       "year's spacing: t_R(q) + (t_R(q-3) - t_R(q-4)); at least 50 names")  # fmt: skip
def fc12_er2(p, c):
    return _fc12_win(p, c, _fc12_F(p, c), er="er2")


@_fc12("__wreg", "The four surprises weighted by a pooled OLS of the surprise on its four lags "
       "(re-estimated each month end over the quarters of the trailing 300 days, the surprises "
       f"standardised over 4 values for the fit), {_W12}, w = 15 (FC12 d)")  # fmt: skip
def fc12_wreg(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, how="reg"))


@_fc12("__lag4", f"The lag-four term alone, -sue[3] (clipped +-3), on the main's book: {_W12}, "
       "w = 15 (FC12 e)")  # fmt: skip
def fc12_lag4(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"))


@_fc12("__lags", "The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's "
       f"book: {_W12}, w = 15. The part of F the latest surprise does not carry")  # fmt: skip
def fc12_lags(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, how="Fl"))


@_fc12("__rev", f"F from seasonal revenue surprises (FC12 f), {_W12}, w = 15")
def fc12_rev(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, "r"), fr="r")


@_fc12("__ctrl_sue", f"Control: the latest EPS surprise sue (clipped +-3), plain drift, on the "
       f"main's book: {_W12}, w = 15")  # fmt: skip
def fc12_ctrl_sue(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, how="s0"))


@_fc12("__ctrl_ear", "Control: the earnings announcement premium. 1 for every name in the "
       "main's window (w = 15, F known), 0 for the other universe names, no position on "
       "sessions with fewer than 50 names in the window", gated=False)  # fmt: skip
def fc12_ctrl_ear(p, c):
    def f():
        inw = np.isfinite(_fc12_win(p, c, _fc12_F(p, c)))
        live = inw.any(axis=1, keepdims=True)
        return np.where(live, inw.astype(np.float32), np.nan).astype(np.float32)

    return c.get("r2fc12_ear", f)


@_fc12("__small", "The main score in the less liquid half (63-session dollar volume, previous "
       "session) only; the catalogue predicts it is stronger there")  # fmt: skip
def fc12_small(p, c):
    return np.where(ops.delay(c.liq_rank(63), 1) < 0, _fc12_win(p, c, _fc12_F(p, c)), np.nan)


@_fc12("__z", "The main score, winsorised z-score instead of rank", transform="z")
def fc12_z(p, c):
    return _fc12_win(p, c, _fc12_F(p, c))


@_fc12("__vs", "The main score sized by inverse volatility", scale="vol")
def fc12_vs(p, c):
    return _fc12_win(p, c, _fc12_F(p, c))


# --------------------------------------------------------------------------- FC12, third batch
# after the first two: the catalogue's F earns 0.16 at h0 (w = 15), and shorter windows lose
# (w = 5 -0.35, w = 2 -0.12). F predicts the next surprise well (rank correlation 0.42 with the
# next sue, ex rows), but the event study around the actual release says the market prices
# only the older terms: on the position held into the release, the lag terms earn 9.4 bp (t
# 2.3) and the lag-four term 13.1 bp (t 3.0), while the latest surprise loses 15.3 bp (t -3.5;
# jointly, sue[3] -47 bp and sue -21 bp per unit of rank spread). Nothing earns before the
# release. On the w = 15 book the lag terms earn 0.49 at h0 and the lag-four term 0.25, the
# latest surprise 0.04. Next: the lag terms in short windows (the reaction), held two sessions
# past the window (the event study's +3 bp on the release day for the lag-four term), the count
# rule, and F with the latest surprise's sign flipped.


def _fc12_winh(p, c: Ctx, x: np.ndarray, w: int = 15, hold: int = 2, er: str = "er",
               n: int | None = None) -> np.ndarray:  # fmt: skip
    """``x`` in the main's pre-release window (as ``_fc12_win``), kept ``hold`` sessions after
    the name leaves it at its last value in it (``ops.gate``), on sessions with at least ``n``
    (default ``_FC12_N``) such universe names; NaN elsewhere."""
    pos = _fc12_pos(p, c, "e", er)
    with np.errstate(invalid="ignore"):
        inw = (pos >= -w) & np.isfinite(_fc12_v(p, c, "e", "F"))
    g = ops.gate(np.where(inw, x, np.nan), inw, hold=hold)
    k = (np.isfinite(g) & c.univ).sum(axis=1)
    nn = _FC12_N if n is None else n
    return np.where((k >= nn)[:, None], g, np.nan).astype(np.float32)


_L4 = "The lag-four term alone, -sue[3] (clipped +-3), on the main's book"
_LG = "The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's book"


@_fc12("__lag4_w2", f"{_L4}: {_W12}, w = 2")
def fc12_lag4_w2(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=2)


@_fc12("__lags_w2", f"{_LG}: {_W12}, w = 2")
def fc12_lags_w2(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, how="Fl"), w=2)


@_fc12("__lag4_w5", f"{_L4}: {_W12}, w = 5")
def fc12_lag4_w5(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=5)


@_fc12("__lags_w5", f"{_LG}: {_W12}, w = 5")
def fc12_lags_w5(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, how="Fl"), w=5)


@_fc12("__lag4_w2_n20", f"{_L4}: {_W12} (count rule 20 names), w = 2")
def fc12_lag4_w2_n20(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=2, n=20)


@_fc12("__flip", "-0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3]: F with the latest "
       f"surprise's sign flipped (the event study's reaction), {_W12}, w = 15")  # fmt: skip
def fc12_flip(p, c):
    def f():
        return _fc12_F(p, c, how="Fl") - 0.35 * _fc12_F(p, c, how="s0")

    return _fc12_win(p, c, c.get("r2fc12_flip", f))


@_fc12("__lag4_h2", f"{_L4}: {_W12}, w = 15, kept 2 sessions after the window ends (the "
       "release day and the next)")  # fmt: skip
def fc12_lag4_h2(p, c):
    return _fc12_winh(p, c, -_fc12_F(p, c, how="s3"))


@_fc12("__lags_h2", f"{_LG}: {_W12}, w = 15, kept 2 sessions after the window ends")
def fc12_lags_h2(p, c):
    return _fc12_winh(p, c, _fc12_F(p, c, how="Fl"))


# --------------------------------------------------------------------------- FC12, fourth batch
# after the third: the lag-four term alone in the 2-session window earns 0.74 at h0 (plain
# 0.67), against 0.44 with w = 5 and 0.25 with w = 15: its return sits at the release, as the
# event study says. The lag terms together are weaker in short windows (w = 2: 0.27), because
# sue[1] and sue[2] add nothing at the release. The smaller half of the w = 15 book earns 0.60.
# Next: the plateau over the window (1, 3), sizing, the smaller half, and controls traded on
# exactly the main's book: the latest surprise (plain drift), the catalogue's F and the
# announcement premium (long every name in the window).


@_fc12("__lag4_w1", f"{_L4}: {_W12}, w = 1")
def fc12_lag4_w1(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=1)


@_fc12("__lag4_w3", f"{_L4}: {_W12}, w = 3")
def fc12_lag4_w3(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=3)


@_fc12("__lag4_w2_vs", f"{_L4}: {_W12}, w = 2; sized by inverse volatility", scale="vol")
def fc12_lag4_w2_vs(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=2)


@_fc12("__lag4_w2_small", f"{_L4}: {_W12}, w = 2; the less liquid half (63-session dollar "
       "volume, previous session) only")  # fmt: skip
def fc12_lag4_w2_small(p, c):
    x = _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=2)
    return np.where(ops.delay(c.liq_rank(63), 1) < 0, x, np.nan)


# the window plateau (h0): w = 1 0.91, 2 0.74, 3 0.68, 5 0.44, 15 0.25. The main is fixed as
# ``__lag4_w1`` (the position held into the expected release only); the controls below trade
# exactly its book (the same names and sessions).


@_fc12("__ctrl_sue_w1", f"Control on the __lag4_w1 book: the latest surprise sue (clipped "
       f"+-3): {_W12}, w = 1")  # fmt: skip
def fc12_ctrl_sue_w1(p, c):
    return _fc12_win(p, c, _fc12_F(p, c, how="s0"), w=1)


@_fc12("__w1", f"{_D12}: the catalogue's F on the __lag4_w1 book, {_W12}, w = 1")
def fc12_w1(p, c):
    return _fc12_win(p, c, _fc12_F(p, c), w=1)


@_fc12("__ctrl_ear_w1", "Control: the earnings announcement premium on the __lag4_w1 window. 1 "
       "for every name in it (F known), 0 for the other universe names, no position on "
       "sessions with fewer than 50 names in the window", gated=False)  # fmt: skip
def fc12_ctrl_ear_w1(p, c):
    def f():
        inw = np.isfinite(_fc12_win(p, c, _fc12_F(p, c), w=1))
        live = inw.any(axis=1, keepdims=True)
        return np.where(live, inw.astype(np.float32), np.nan).astype(np.float32)

    return c.get("r2fc12_ear_w1", f)


# the main's count rule (plateau check): 20 and 100 names


@_fc12("__lag4_w1_n20", f"{_L4}: {_W12} (count rule 20 names), w = 1")
def fc12_lag4_w1_n20(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=1, n=20)


@_fc12("__lag4_w1_n100", f"{_L4}: {_W12} (count rule 100 names), w = 1")
def fc12_lag4_w1_n100(p, c):
    return _fc12_win(p, c, -_fc12_F(p, c, how="s3"), w=1, n=100)


# =========================================================================== FC22 profit_crossing
# FC22 ``profit_crossing``: investors under-react to loss and profit announcements
# (Balakrishnan, Bartov and Faurel 2010), and the first profit after a run of losses also
# changes who may own the stock (screens and index rules that require positive GAAP
# earnings). Report: docs/alpha_research/reports/fu_changes/FC22.md.
#
# Quarterly frame (per company x quarter q where ``net_income_q`` exists), dated at the
# quarter's own ``net_income_q`` availability ``av`` (the release, t_R, when one came before
# the 10-Q; else the 10-Q). The previous eight quarters' net income, each as first reported
# (the fundamentals tables keep the first-reported value) and counted only if public by
# ``av`` (decision 15; an unknown quarter ends the run). ``neg_run`` / ``pos_run`` = how many
# of the quarters just before q were all negative / all positive. ``a1`` = assets[1] (public
# by ``av``). Up-event at ``av``: net_income_q > 0 after at least 4 losses; down-event:
# net_income_q < 0 after at least 4 profits. Score = +-min(|net_income_q| / a1 / 0.01, 1)
# (needs a1). The event fires at the release that first shows the crossing, never earlier.
#
# TTM frames (FC22 b-d), dated at the TTM value's own availability (the 10-Q/10-K, t_Q):
# x = net_income_ttm (b), op_income_ttm (c) or cfo_ttm - capex_ttm (d) and x[1], the previous
# quarter's, public by then. Up: x > 0 > x[1]; down: x < 0 < x[1]; for (b) the quarter's
# net_income_q must also be public by then and have the same sign (the index rule). Score =
# +-min(|x| / a1 / 0.04, 1).
#
# Only event rows are laid on the panel (``dx._fn_data.lay``), so an event is shown from its
# date until the firm's next event of the same kind; HOLD(score, h) keeps it while its age is
# below h sessions (120 in the catalogue; a firm's events of one kind are at least two
# quarters apart). Input rows with a period end on or after their own availability are
# dropped; period ends within 20 days keep only the first published (FC8's dedup). Universe
# names without a live event score 0 (D8); sessions with fewer than ``_FC22_N`` live events
# have no position (NaN; the evaluator would scale a thin book to gross 1).
#
# Look-back (decision 12): the run reads at most 8 quarters before q, the TTM crossing 7
# (x[1] sums q-1 .. q-4 ... the TTM of q-1 covers q-4); with a 120-session hold the oldest
# period end read is about 2.9 years before the score date.

_FC22F: dict[str, pl.DataFrame] = {}
_FC22_ITEMS = ["net_income_q", "assets", "net_income_ttm", "op_income_ttm", "cfo_ttm",
               "capex_ttm"]  # fmt: skip
_FC22_HOLD = 120  # HOLD(score, 120) of the catalogue
_FC22_NL = 8  # past quarters of net income read for the run
_FC22_N = 30  # count rule: at least this many live events on a session
_FC22_TTM = {"ni": ["net_income_ttm"], "oi": ["op_income_ttm"], "fcf": ["cfo_ttm", "capex_ttm"]}


def _fc22_wide() -> pl.DataFrame:
    """``wide`` over the FC22 items, input rows with ``end >= avail`` dropped (cached)."""
    from veyra.research.alphas.dx import _fn_data as D

    if "wide" not in _FC22F:
        df = D.long_items(_FC22_ITEMS).filter(pl.col("end") < pl.col("avail"))
        out = None
        for it in _FC22_ITEMS:
            part = df.filter(pl.col("item") == it).select(
                "cik", "end", pl.col("value").alias(it), pl.col("avail").alias(f"{it}__av")
            )
            out = part if out is None else out.join(part, on=["cik", "end"], how="full",
                                                    coalesce=True)  # fmt: skip
        _FC22F["wide"] = out.sort("cik", "end")
    return _FC22F["wide"]


def _fc22_known(c: str, k: int = 0) -> pl.Expr:
    """``c`` (lag ``k``: the ``_lag`` column ``<c>_<k>``) where its availability is on or
    before the row's ``av``, else null."""
    v, avc = (f"{c}_{k}", f"{c}__av_{k}") if k else (c, f"{c}__av")
    return pl.when(pl.col(avc) <= pl.col("av")).then(pl.col(v))


def _fc22_qframe() -> pl.DataFrame:
    """Per (cik, end) where ``net_income_q`` exists, dated ``av`` (its own availability):
    ``ni``, ``a1`` (assets[1], public by ``av``, > 0), ``roa`` = ni / a1, ``neg_run`` /
    ``pos_run`` (how many of the 8 quarters just before were consecutively negative /
    positive, each public by ``av``), ``mag`` = min(|ni| / a1 / 0.01, 1)."""
    if "q" in _FC22F:
        return _FC22F["q"]
    col = pl.col
    w = _fc22_wide().select("cik", "end", "net_income_q", "net_income_q__av", "assets",
                            "assets__av")  # fmt: skip
    w = _lag(w, ["assets"], 1, "_1")
    for k in range(1, _FC22_NL + 1):
        w = _lag(w, ["net_income_q"], k, f"_{k}")
    b = w.filter(col("net_income_q").is_not_null()).with_columns(
        col("net_income_q__av").alias("av")
    )
    b = _fc8_dedup(b, "av")
    a1 = _fc22_known("assets", 1)
    lags = b.select([_fc22_known("net_income_q", k).alias(f"l{k}")
                     for k in range(1, _FC22_NL + 1)])  # fmt: skip
    L = lags.to_numpy().astype(np.float64)
    L = np.where(np.isfinite(L), L, np.nan)

    def run(m: np.ndarray) -> np.ndarray:
        # leading consecutive True count
        return np.cumprod(m, axis=1).sum(axis=1).astype(np.float64)

    with np.errstate(invalid="ignore"):
        neg, pos = run(L < 0), run(L > 0)
    ni = col("net_income_q")
    out = b.select(
        "cik", "end", "av",
        ni.alias("ni"),
        pl.when(a1 > 0).then(a1).alias("a1"),
    ).with_columns(
        pl.Series("neg_run", neg), pl.Series("pos_run", pos),
        (col("ni") / col("a1")).alias("roa"),
        (col("ni").abs() / col("a1") / 0.01).clip(0, 1).alias("mag"),
    )  # fmt: skip
    _FC22F["q"] = out.sort("cik", "end")
    return _FC22F["q"]


def _fc22_tframe(kind: str) -> pl.DataFrame:
    """Per (cik, end) where the TTM value exists, dated ``av`` (its own availability):
    ``x`` (``kind``: "ni" net_income_ttm, "oi" op_income_ttm, "fcf" cfo_ttm - capex_ttm),
    ``x1`` (the previous quarter's, public by ``av``), ``q`` (net_income_q of the quarter,
    public by ``av``), ``a1`` (assets[1], public by ``av``, > 0), ``mag`` = min(|x| / a1 /
    0.04, 1)."""
    key = f"t_{kind}"
    if key in _FC22F:
        return _FC22F[key]
    col = pl.col
    cols = _FC22_TTM[kind]
    w = _fc22_wide()
    w = _lag(w, ["assets"], 1, "_1")
    w = _lag(w, cols, 1, "_1")
    m = cols[0]
    b = w.filter(col(m).is_not_null()).with_columns(col(f"{m}__av").alias("av"))
    b = _fc8_dedup(b, "av")
    if kind == "fcf":
        x = pl.when(col("capex_ttm__av") <= col("av")).then(col("cfo_ttm") - col("capex_ttm"))
        x1 = _fc22_known("cfo_ttm", 1) - _fc22_known("capex_ttm", 1)
    else:
        x, x1 = col(m), _fc22_known(m, 1)
    a1 = _fc22_known("assets", 1)
    out = b.select(
        "cik", "end", "av",
        x.alias("x"), x1.alias("x1"),
        _fc22_known("net_income_q").alias("q"),
        pl.when(a1 > 0).then(a1).alias("a1"),
    ).with_columns((col("x").abs() / col("a1") / 0.04).clip(0, 1).alias("mag"))  # fmt: skip
    _FC22F[key] = out.sort("cik", "end")
    return _FC22F[key]


def _fc22_events(ev: str) -> pl.DataFrame:
    """Event rows (cik, end, av, ``x`` = the signed score, ``s`` = its sign) of event kind
    ``ev``: "q<k>" quarterly crossing after at least k quarters of the other sign (k = 4 in
    the catalogue), "t_ni" / "t_oi" / "t_fcf" the TTM crossings; controls: "loss" every
    quarter with net_income_q < 0 (down only), "r13" a crossing after 1-3 quarters of the
    other sign."""
    col = pl.col
    if ev == "loss":
        f = _fc22_qframe()
        up, dn = pl.lit(False), col("ni") < 0
    elif ev == "r13":
        f = _fc22_qframe()
        up = (col("ni") > 0) & col("neg_run").is_between(1, 3)
        dn = (col("ni") < 0) & col("pos_run").is_between(1, 3)
    elif ev.startswith("q"):
        k = int(ev[1:])
        f = _fc22_qframe()
        up = (col("ni") > 0) & (col("neg_run") >= k)
        dn = (col("ni") < 0) & (col("pos_run") >= k)
    else:
        kind = ev[2:]
        f = _fc22_tframe(kind)
        up = (col("x") > 0) & (col("x1") < 0)
        dn = (col("x") < 0) & (col("x1") > 0)
        if kind == "ni":  # the latest quarter has the new sign too (the index rule)
            up, dn = up & (col("q") > 0), dn & (col("q") < 0)
    s = pl.when(up).then(1.0).when(dn).then(-1.0)
    e = f.with_columns(s.alias("s")).filter(col("s").is_not_null() & col("mag").is_not_null())
    return e.select("cik", "end", "av", (col("s") * col("mag")).alias("x"), "s", "mag")


def _fc22_lay(p, ev: str, q: str = "x") -> tuple[np.ndarray, np.ndarray]:
    """(value, age) of the latest event of kind ``ev`` on the panel (column ``q``: "x" the
    score, "s" its sign, "mag" its size), from its date on."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc22_events(ev).select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                                 pl.col("av").alias("avail"))  # fmt: skip
    v, s = D.lay(p, df)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc22_laid(p, c: Ctx, ev: str, q: str = "x") -> tuple[np.ndarray, np.ndarray]:
    """``_fc22_lay`` cached in the context (``r2fc22_v_<ev>_<q>``, ``r2fc22_age_<ev>``)."""
    kv, ka = f"r2fc22_v_{ev}_{q}", f"r2fc22_age_{ev}"
    if kv not in c.cached_keys() or ka not in c.cached_keys():
        v, a = _fc22_lay(p, ev, q)
        c.get(kv, lambda: v)
        c.get(ka, lambda: a)
    return c.get(kv, lambda: None), c.get(ka, lambda: None)


def _fc22_held(p, c: Ctx, ev: str = "q4", hold: int = _FC22_HOLD, q: str = "x",
               side: int = 0, lo: int = 0) -> np.ndarray:  # fmt: skip
    """HOLD(score, hold): the event's value from its date for ``hold`` sessions (``lo`` > 0:
    only sessions ``lo`` .. hold - 1 after it), NaN otherwise; ``side`` +1 / -1 keeps up- /
    down-events only."""
    v, a = _fc22_laid(p, c, ev, q)
    with np.errstate(invalid="ignore"):
        ok = (a < hold) & (a >= lo)
        if side:
            ok &= np.sign(_fc22_laid(p, c, ev, "s")[0]) == side
    return np.where(ok, v, np.nan).astype(np.float32)


def _fc22_book(c: Ctx, x: np.ndarray, n: int = _FC22_N) -> np.ndarray:
    """D8: ``x`` for the live events, 0 for the other universe names, on sessions with at
    least ``n`` live events in the universe; NaN for every name on the others."""
    live = np.isfinite(x) & c.univ
    k = live.sum(axis=1)
    out = np.where(live, x, np.float32(0)).astype(np.float32)
    return np.where((k >= n)[:, None], out, np.nan).astype(np.float32)


def _fc22_ev(p, c: Ctx, ev: str = "q4", hold: int = _FC22_HOLD, q: str = "x", side: int = 0,
             lo: int = 0, n: int = _FC22_N) -> np.ndarray:  # fmt: skip
    """The event book (D8): HOLD(score, hold) of event kind ``ev`` for the live events, 0 for
    the other universe names, NaN on sessions with fewer than ``n`` live events."""
    return _fc22_book(c, _fc22_held(p, c, ev, hold, q, side, lo), n)


def _fc22_size(c: Ctx) -> np.ndarray:
    """Market-cap rank in [-0.5, 0.5] over the universe, previous session."""
    return c.get("r2fc22_mcap_rank", lambda: ops.delay(c.rank(c.fund("mcap")), 1))


def _fc22(name: str, desc: str, **kw):
    return alpha(f"r2_fc22_profit_crossing{name}", FAMILY, "FC22", desc, horizon="3-12m", **kw)


_E22 = ("Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four "
        "consecutive losses (each as first reported and public by then), down-event at "
        "net_income_q < 0 after at least four profits; score +-min(|net_income_q| / "
        "assets[1] / 0.01, 1)")  # fmt: skip
_B22 = "other universe names 0; no position on sessions with fewer than 30 live events"


# --------------------------------------------------------------------------- FC22, first batch
# planned before any result: the catalogue's main (a) and variants (b-e), the hold (decision
# 14: 120 sessions, and 60, 20 and 5), the z transform (graded weights on a sparse book), the
# up and down legs alone, the run length (2 and 8 quarters), mid caps (catalogue: up-crossings
# strongest there), inverse-vol sizing, and two controls: profitability (ROA level) and the
# latest EPS surprise on the main's event names.


@_fc22("", f"{_E22}; held 120 sessions; {_B22} (FC22 a)")
def fc22_main(p, c):
    return _fc22_ev(p, c)


@_fc22("__z", f"{_E22}; held 120 sessions; {_B22}; winsorised z-score instead of rank",
       transform="z")  # fmt: skip
def fc22_z(p, c):
    return _fc22_ev(p, c)


@_fc22("__h60", f"{_E22}; held 60 sessions; {_B22}")
def fc22_h60(p, c):
    return _fc22_ev(p, c, hold=60)


@_fc22("__h20", f"{_E22}; held 20 sessions; {_B22}")
def fc22_h20(p, c):
    return _fc22_ev(p, c, hold=20)


@_fc22("__h5", f"{_E22}; held 5 sessions; {_B22}")
def fc22_h5(p, c):
    return _fc22_ev(p, c, hold=5)


@_fc22("__up", f"Up-crossings only: {_E22}; held 120 sessions; down-events and {_B22}")
def fc22_up(p, c):
    return _fc22_ev(p, c, side=1)


@_fc22("__dn", f"Down-crossings only: {_E22}; held 120 sessions; up-events and {_B22}")
def fc22_dn(p, c):
    return _fc22_ev(p, c, side=-1)


@_fc22("__ttm", "net_income_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1], x[1] the previous "
       "quarter's, public by then) with the quarter's net_income_q of the new sign, dated at the "
       "10-Q (t_Q); score +-min(|net_income_ttm| / assets[1] / 0.04, 1); held 120 sessions; "
       f"{_B22} (FC22 b, the index rule)")  # fmt: skip
def fc22_ttm(p, c):
    return _fc22_ev(p, c, "t_ni")


@_fc22("__oi", "op_income_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; "
       "score +-min(|op_income_ttm| / assets[1] / 0.04, 1); held 120 sessions; "
       f"{_B22} (FC22 c)")  # fmt: skip
def fc22_oi(p, c):
    return _fc22_ev(p, c, "t_oi")


@_fc22("__fcf", "cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the "
       "10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 120 sessions; "
       f"{_B22} (FC22 d)")  # fmt: skip
def fc22_fcf(p, c):
    return _fc22_ev(p, c, "t_fcf")


@_fc22("__lvl", "The paper's level signal: net_income_q / assets[1] of the latest quarter (from "
       "its release, kept at most 120 sessions), long the top and short the bottom decile of "
       "the universe (equal weight), other names 0 (FC22 e)", gated=True)  # fmt: skip
def fc22_lvl(p, c):
    def f():
        v, a = _fc22_roa(p, c)
        with np.errstate(invalid="ignore"):
            r = c.rank(np.where(a < _FC22_HOLD, v, np.nan).astype(np.float32))
            return np.where(r >= 0.4, 1.0, np.where(r <= -0.4, -1.0, np.nan)).astype(np.float32)

    return c.get("r2fc22_lvl", f)


def _fc22_roa(p, c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """(value, age) of the latest quarter's net_income_q / assets[1] on the panel, from its
    release (``r2fc22_v_roa``, ``r2fc22_age_roa``)."""
    if "r2fc22_v_roa" not in c.cached_keys() or "r2fc22_age_roa" not in c.cached_keys():
        from veyra.research.alphas.dx import _fn_data as D

        fr = _fc22_qframe()
        v, s = D.lay(p, fr.select("cik", "end", pl.col("roa").alias("x"),
                                  pl.col("av").alias("avail")))  # fmt: skip
        a = D.age(s).astype(np.float32)
        c.get("r2fc22_v_roa", lambda: v.astype(np.float32))
        c.get("r2fc22_age_roa", lambda: a)
    return c.get("r2fc22_v_roa", lambda: None), c.get("r2fc22_age_roa", lambda: None)


@_fc22("__run2", "Up-event at the release of a quarter with net_income_q > 0 after at least two "
       "consecutive losses, down-event after at least two profits; score +-min(|net_income_q| "
       f"/ assets[1] / 0.01, 1); held 120 sessions; {_B22}")  # fmt: skip
def fc22_run2(p, c):
    return _fc22_ev(p, c, "q2")


@_fc22("__run8", "Up-event at the release of a quarter with net_income_q > 0 after at least eight "
       "consecutive losses, down-event after at least eight profits; score +-min(|net_income_q| "
       f"/ assets[1] / 0.01, 1); held 120 sessions; {_B22}")  # fmt: skip
def fc22_run8(p, c):
    return _fc22_ev(p, c, "q8")


@_fc22("__mid", f"{_E22}; held 120 sessions; only events in the middle third of the universe by "
       "market cap (previous session); other names 0; no position on sessions with fewer than "
       "30 such events")  # fmt: skip
def fc22_mid(p, c):
    x = _fc22_held(p, c)
    r = _fc22_size(c)
    with np.errstate(invalid="ignore"):
        return _fc22_book(c, np.where(np.abs(r) <= 1 / 6, x, np.nan))


@_fc22("__vs", f"{_E22}; held 120 sessions; {_B22}; sized by inverse volatility", scale="vol")
def fc22_vs(p, c):
    return _fc22_ev(p, c)


@_fc22("__ctrl_roa", "Control (profitability): net_income_ttm / assets, the panel's "
       "point-in-time values, all names")  # fmt: skip
def fc22_ctrl_roa(p, c):
    a = c.fund("assets")
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(a > 0, c.fund("net_income_ttm") / a, np.nan).astype(np.float32)


@_fc22("__ctrl_sue", "Control on the main's book: the latest EPS SUE (from the release) for the "
       f"names with a live event, held 120 sessions; {_B22}")  # fmt: skip
def fc22_ctrl_sue(p, c):
    x = _fc22_held(p, c)
    return _fc22_book(c, np.where(np.isfinite(x), c.fund("eps_sue"), np.nan))


# --------------------------------------------------------------------------- FC22, second batch
# after the first: the catalogue's main earns 0.31 at h0, the down leg alone 0.58 and the up
# leg alone -0.31; shorter holds earn more (60: 0.48, 20: 0.79, 5: 0.67). The event study
# (ex events, industry-adjusted): up-crossings react +258 bp on the release day and then
# drift nowhere (+28 bp by session 5, -51 bp by 120; in mid caps +75 bp by 5, then -387 bp by
# 120, t -2.1); down-crossings drift -89 bp by session 20 and -128 bp by 40 (t -4.8, -5.4),
# most of it in the first 20 sessions (calendar-time -5.1 bp a day, t -3.7). The FCF crossing
# (d) earns 1.10: ups +140 bp by 120 (t 2.5), downs -90 bp by 20. Next: the hold plateau,
# each leg at short holds, the FCF crossing's hold, legs and z, and the two crossings together.


def _fc22_blend(p, c: Ctx, hold: int = _FC22_HOLD) -> np.ndarray:
    """The quarterly net-income crossing plus the FCF crossing (each held ``hold`` sessions;
    a name with only one has that one)."""
    a, b = _fc22_held(p, c, "q4", hold), _fc22_held(p, c, "t_fcf", hold)
    both = np.isfinite(a) | np.isfinite(b)
    return np.where(both, np.nan_to_num(a) + np.nan_to_num(b), np.nan).astype(np.float32)


_F22 = ("cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; "
        "score +-min(|x| / assets[1] / 0.04, 1)")  # fmt: skip


@_fc22("__h40", f"{_E22}; held 40 sessions; {_B22}")
def fc22_h40(p, c):
    return _fc22_ev(p, c, hold=40)


@_fc22("__h10", f"{_E22}; held 10 sessions; {_B22}")
def fc22_h10(p, c):
    return _fc22_ev(p, c, hold=10)


@_fc22("__dn_h20", f"Down-crossings only: {_E22}; held 20 sessions; up-events and {_B22}")
def fc22_dn_h20(p, c):
    return _fc22_ev(p, c, hold=20, side=-1)


@_fc22("__dn_h40", f"Down-crossings only: {_E22}; held 40 sessions; up-events and {_B22}")
def fc22_dn_h40(p, c):
    return _fc22_ev(p, c, hold=40, side=-1)


@_fc22("__dn_h5", f"Down-crossings only: {_E22}; held 5 sessions; up-events and {_B22}")
def fc22_dn_h5(p, c):
    return _fc22_ev(p, c, hold=5, side=-1)


@_fc22("__up_h20", f"Up-crossings only: {_E22}; held 20 sessions; down-events and {_B22}")
def fc22_up_h20(p, c):
    return _fc22_ev(p, c, hold=20, side=1)


@_fc22("__up_h5", f"Up-crossings only: {_E22}; held 5 sessions; down-events and {_B22}")
def fc22_up_h5(p, c):
    return _fc22_ev(p, c, hold=5, side=1)


@_fc22("__fcf_h60", f"{_F22}; held 60 sessions; {_B22}")
def fc22_fcf_h60(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=60)


@_fc22("__fcf_h20", f"{_F22}; held 20 sessions; {_B22}")
def fc22_fcf_h20(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=20)


@_fc22("__fcf_h5", f"{_F22}; held 5 sessions; {_B22}")
def fc22_fcf_h5(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=5)


@_fc22("__fcf_z", f"{_F22}; held 120 sessions; {_B22}; winsorised z-score instead of rank",
       transform="z")  # fmt: skip
def fc22_fcf_z(p, c):
    return _fc22_ev(p, c, "t_fcf")


@_fc22("__fcf_up", f"Up-crossings only: {_F22}; held 120 sessions; down-events and {_B22}")
def fc22_fcf_up(p, c):
    return _fc22_ev(p, c, "t_fcf", side=1)


@_fc22("__fcf_dn", f"Down-crossings only: {_F22}; held 120 sessions; up-events and {_B22}")
def fc22_fcf_dn(p, c):
    return _fc22_ev(p, c, "t_fcf", side=-1)


@_fc22("__blend", "The main's events plus the FCF crossing's (FC22 d), scores added where a "
       f"name has both; each held 120 sessions; {_B22}")  # fmt: skip
def fc22_blend(p, c):
    return _fc22_book(c, _fc22_blend(p, c))


@_fc22("__blend_h20", "The main's events plus the FCF crossing's (FC22 d), scores added where "
       f"a name has both; each held 20 sessions; {_B22}")  # fmt: skip
def fc22_blend_h20(p, c):
    return _fc22_book(c, _fc22_blend(p, c, 20))


# --------------------------------------------------------------------------- FC22, third batch
# after the second: the quarterly crossing peaks at a 40-session hold (0.91; 20: 0.79, 10:
# 0.76) and its down leg alone at 20 (1.16; 40: 1.06, 5: 0.72). The up leg is too thin to
# trade at short holds (about 60 universe up-events a year: ``__up_h5`` never reaches 30 live
# events, ``__up_h20`` trades on few sessions) and earns nothing at 120 (-0.31). The FCF
# crossing gains as the hold shortens (120: 1.10, 60: 1.02, 20: 1.14, 5: 1.64): it is dated
# at the 10-Q, where FC10 found the cash-flow news is priced within days. Next: the FCF
# crossing's plateau (hold, count rule, z, vol), its legs, controls on its book (FC10's FCF
# surprise and the EPS SUE), the down leg's plateau and SUE control, and the TTM crossings
# (b, c) at a short hold.


def _fc22_ctrl(c: Ctx, book: np.ndarray, x: np.ndarray, n: int = _FC22_N) -> np.ndarray:
    """``x`` on exactly the names and sessions of an event book (``book``: the held events
    before ``_fc22_book``; x missing there counts as 0), 0 for the other universe names, NaN
    on sessions with fewer than ``n`` live events."""
    live = np.isfinite(book) & c.univ
    k = live.sum(axis=1)
    out = np.where(live, np.nan_to_num(x), np.float32(0)).astype(np.float32)
    return np.where((k >= n)[:, None], out, np.nan).astype(np.float32)


@_fc22("__fcf_h2", f"{_F22}; held 2 sessions; {_B22}")
def fc22_fcf_h2(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=2)


@_fc22("__fcf_h3", f"{_F22}; held 3 sessions; {_B22}")
def fc22_fcf_h3(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=3)


@_fc22("__fcf_h10", f"{_F22}; held 10 sessions; {_B22}")
def fc22_fcf_h10(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=10)


@_fc22("__fcf_h5_n50", f"{_F22}; held 5 sessions; other universe names 0; no position on "
       "sessions with fewer than 50 live events")  # fmt: skip
def fc22_fcf_h5_n50(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=5, n=50)


@_fc22("__fcf_h5_n10", f"{_F22}; held 5 sessions; other universe names 0; no position on "
       "sessions with fewer than 10 live events")  # fmt: skip
def fc22_fcf_h5_n10(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=5, n=10)


@_fc22("__fcf_h5_z", f"{_F22}; held 5 sessions; {_B22}; winsorised z-score instead of rank",
       transform="z")  # fmt: skip
def fc22_fcf_h5_z(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=5)


@_fc22("__fcf_h5_vs", f"{_F22}; held 5 sessions; {_B22}; sized by inverse volatility",
       scale="vol")  # fmt: skip
def fc22_fcf_h5_vs(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=5)


@_fc22("__fcf_up_h20", f"Up-crossings only: {_F22}; held 20 sessions; down-events and {_B22}")
def fc22_fcf_up_h20(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=20, side=1)


@_fc22("__fcf_dn_h20", f"Down-crossings only: {_F22}; held 20 sessions; up-events and {_B22}")
def fc22_fcf_dn_h20(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=20, side=-1)


@_fc22("__ctrl_fsur_h5", "Control on the __fcf_h5 book: FC10's standardised seasonal change of "
       "(2 x (cfo_q - capex_q) - net_income_q) / assets[1] (the FCF surprise at the 10-Q) for "
       f"the same names and sessions; {_B22}")  # fmt: skip
def fc22_ctrl_fsur_h5(p, c):
    return _fc22_ctrl(c, _fc22_held(p, c, "t_fcf", 5), _fc10_laid(p, c, "d_fcf_sur")[0])


@_fc22("__ctrl_fosur_h5", "Control on the __fcf_h5 book: FC10's standardised seasonal change of "
       "(cfo_q - capex_q) / assets[1] (the free-cash part alone) for the same names and "
       f"sessions; {_B22}")  # fmt: skip
def fc22_ctrl_fosur_h5(p, c):
    return _fc22_ctrl(c, _fc22_held(p, c, "t_fcf", 5), _fc10_laid(p, c, "d_fcfo_sur")[0])


@_fc22("__ctrl_sue_fh5", "Control on the __fcf_h5 book: the latest EPS SUE for the same names "
       f"and sessions; {_B22}")  # fmt: skip
def fc22_ctrl_sue_fh5(p, c):
    return _fc22_ctrl(c, _fc22_held(p, c, "t_fcf", 5), c.fund("eps_sue"))


@_fc22("__dn_h10", f"Down-crossings only: {_E22}; held 10 sessions; up-events and {_B22}")
def fc22_dn_h10(p, c):
    return _fc22_ev(p, c, hold=10, side=-1)


@_fc22("__dn_h20_z", f"Down-crossings only: {_E22}; held 20 sessions; up-events and {_B22}; "
       "winsorised z-score instead of rank", transform="z")  # fmt: skip
def fc22_dn_h20_z(p, c):
    return _fc22_ev(p, c, hold=20, side=-1)


@_fc22("__dn_h20_vs", f"Down-crossings only: {_E22}; held 20 sessions; up-events and {_B22}; "
       "sized by inverse volatility", scale="vol")  # fmt: skip
def fc22_dn_h20_vs(p, c):
    return _fc22_ev(p, c, hold=20, side=-1)


@_fc22("__ctrl_sue_dn_h20", "Control on the __dn_h20 book: the latest EPS SUE (from the "
       f"release) for the same names and sessions; {_B22}")  # fmt: skip
def fc22_ctrl_sue_dn_h20(p, c):
    return _fc22_ctrl(c, _fc22_held(p, c, hold=20, side=-1), c.fund("eps_sue"))


@_fc22("__ttm_h20", "net_income_ttm crossing zero with the quarter's net_income_q of the new "
       "sign, dated at the 10-Q; score +-min(|net_income_ttm| / assets[1] / 0.04, 1); held 20 "
       f"sessions; {_B22}")  # fmt: skip
def fc22_ttm_h20(p, c):
    return _fc22_ev(p, c, "t_ni", hold=20)


@_fc22("__oi_h20", "op_income_ttm crossing zero, dated at the 10-Q; score +-min(|op_income_ttm| "
       f"/ assets[1] / 0.04, 1); held 20 sessions; {_B22}")  # fmt: skip
def fc22_oi_h20(p, c):
    return _fc22_ev(p, c, "t_oi", hold=20)


# --------------------------------------------------------------------------- FC22, fourth batch
# after the third: the FCF crossing held 5 sessions earns 1.64 (z 1.70), but FC10's FCF
# surprise on exactly its names and sessions earns 1.66 (P&L correlation 0.72), and the hold
# and count rule move it a lot (3: 0.89, 10: 1.04; count rule 10: 1.35, 50: 0.28). The down
# leg of the quarterly crossing held 20 sessions earns 1.16 (vol 1.21), and 1.08 is left
# after the FC6, FC10, FC12, EA1 and EA4 mains and the ROA level. Next: is it the crossing or
# any loss? Controls with every loss quarter and with a crossing after a short run (1-3
# quarters); and the FCF crossing's hold around 5.


@_fc22("__ctrl_loss_h20", "Control: every quarter with net_income_q < 0 at its release (any "
       "history), score -min(|net_income_q| / assets[1] / 0.01, 1), held 20 sessions; "
       f"{_B22}")  # fmt: skip
def fc22_ctrl_loss_h20(p, c):
    return _fc22_ev(p, c, "loss", hold=20)


@_fc22("__r13_dn_h20", "Down-crossings after a short run: net_income_q < 0 at the release after "
       "1-3 consecutive profits (not 4 or more), score -min(|net_income_q| / assets[1] / 0.01, "
       f"1), held 20 sessions; up-events and {_B22}")  # fmt: skip
def fc22_r13_dn_h20(p, c):
    return _fc22_ev(p, c, "r13", hold=20, side=-1)


@_fc22("__r13_h40", "Crossings after a short run (1-3 quarters of the other sign, not 4 or "
       "more), both legs, score +-min(|net_income_q| / assets[1] / 0.01, 1), held 40 sessions; "
       f"{_B22}")  # fmt: skip
def fc22_r13_h40(p, c):
    return _fc22_ev(p, c, "r13", hold=40)


@_fc22("__fcf_h4", f"{_F22}; held 4 sessions; {_B22}")
def fc22_fcf_h4(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=4)


@_fc22("__fcf_h7", f"{_F22}; held 7 sessions; {_B22}")
def fc22_fcf_h7(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=7)


@_fc22("__fcf_h7_z", f"{_F22}; held 7 sessions; {_B22}; winsorised z-score instead of rank",
       transform="z")  # fmt: skip
def fc22_fcf_h7_z(p, c):
    return _fc22_ev(p, c, "t_fcf", hold=7)


# =========================================================================== FC31 cfo_resid_10q
# FC31 ``cfo_resid_10q``: the release dates earnings; cash flow arrives with the 10-Q days or
# weeks later. The part of the cash-flow surprise that the earnings surprise does not predict
# is news on the filing date, and filings get far less attention than releases (Battalio,
# Lerman, Livnat and Mendenhall 2012). Report: docs/alpha_research/reports/fu_changes/FC31.md.
#
# Per company x period end, on FC10's frame (``_fc10_fr``; rows where cfo_q, net_income_q and
# the previous quarter's assets exist, dated at the quarter's own ``av``, in practice the
# 10-Q/10-K, t_Q; every lagged input counts only if public by ``av``): ``c = SUR(cfo_q /
# assets[1])`` (FC10's ``d_cfo_sur``), ``e = SUR(net_income_q / assets[1])`` (``d_ni_sur``,
# the same recipe through ``_fc10_change``; net income itself is public from the release,
# t_R <= t_Q), the free-cash form ``SUR((cfo_q - capex_q) / assets[1])`` (``d_fcfo_sur``)
# and the release-to-10-Q ``gap`` (business days). Laid with ``dx._fn_data.lay``; the age is
# sessions since ``av`` (0 = the first session the 10-Q is usable).
#
# Each session, over the universe names whose 10-Q became usable in the last 63 sessions (age
# < 63) with both c and e (at least 30), ``r`` = c minus its OLS fit on e (``cs_resid``), so
# the regression uses only quarters already public. Score = DECAY(r, h) = r x (1 - age / h)
# for age < h (h = 20 in the catalogue), no score otherwise; names without a live score are
# neutral (gated); sessions with fewer than 50 live names have no position at all (FC10's
# count rule: the evaluator would scale a thin off-season book to gross 1).
#
# Look-back (decision 12): the SUR quantities read 13 quarters back and are blanked once the
# shown period end is too old (FC10's ``_fc10_lay`` rule), so no score reads a period end more
# than 4 years back; the population window is 63 sessions.
#
# The release's surprises (``__esue*`` forms, the main ``__esue_z_h5`` among them, and the
# ``__epos`` / ``__eneg`` splits): the same quarter's ``eps_sue`` / ``revenue_sue``, joined on
# (cik, period end) to the 10-Q's quarter and counted only if public by its ``av`` (FC32's
# frame), clipped to +-6 as FC34. Definition changed 2026-12-19 (owner-approved fix): they were
# the panel items, the latest release's raw surprise (tails to 1e13 in the OLS residual, and
# not always the 10-Q's own quarter).

_FC31F: dict[str, pl.DataFrame] = {}
_FC31_WIN = 63  # regression population: 10-Q usable within the last 63 sessions
_FC31_H = 20  # DECAY(r, 20) of the catalogue
_FC31_N = 50  # count rule: at least this many live names on a session


def _fc31_frame() -> pl.DataFrame:
    """FC10's frame rows (cik, end, av) with ``d_ni_sur`` = SUR(net_income_q / assets[1])
    (``_fc10_change`` on y = net income over the previous quarter's assets)."""
    if "f" not in _FC31F:
        r = _fc10_fr().with_columns((pl.col("y_acr") + pl.col("y_cfo")).alias("y_ni"))
        ch = _fc10_change(r, "ni").select("cik", "end", "d_ni_sur")
        _FC31F["f"] = r.select("cik", "end", "av").join(ch, on=["cik", "end"], how="left")
    return _FC31F["f"]


def _fc31_lay(p, q: str) -> np.ndarray:
    """Values of FC31 frame column ``q`` on the panel, dated at the quarter's ``av``; blanked
    where the oldest period end read would be more than 4 years old (``_fc10_lay``'s rule)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc31_frame().select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                              pl.col("av").alias("avail"))  # fmt: skip
    v, _ = D.lay(p, df)
    room = _FC10_CAP_DAYS - (_fc10_depth(q) * 91.31 + 20)
    e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
    today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
    with np.errstate(invalid="ignore"):
        v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32)


def _fc31_laid(p, c: Ctx, q: str) -> np.ndarray:
    """``_fc31_lay`` cached in the context (``r2fc31_v_<q>``)."""
    return c.get(f"r2fc31_v_{q}", lambda: _fc31_lay(p, q))


def _fc31_age(p, c: Ctx) -> np.ndarray:
    """Sessions since the latest quarter's 10-Q became usable (FC10's frame dates)."""
    return _fc10_laid(p, c, "d_cfo_sur")[1]


def _fc31_x(p, c: Ctx, k: str) -> np.ndarray:
    """An input on the panel: "c" SUR(cfo / A1), "f" SUR((cfo - capex) / A1), "e" SUR(ni /
    A1), "esue" / "rsue" the EPS / revenue surprise of the 10-Q's own quarter's release
    (public by the 10-Q; FC32's frame), clipped to +-6 (fix 2026-12-19: the panel items)."""
    if k == "c":
        return _fc10_laid(p, c, "d_cfo_sur")[0]
    if k == "f":
        return _fc10_laid(p, c, "d_fcfo_sur")[0]
    if k == "e":
        return _fc31_laid(p, c, "d_ni_sur")
    item = {"esue": "eps_sue", "rsue": "revenue_sue"}[k]
    return c.get(f"r2fc31_{k}", lambda: np.clip(_fc32_lay(p, item), -6, 6).astype(np.float32))


def _fc31_resid(p, c: Ctx, y: str = "c", xs: tuple[str, ...] = ("e",), rank: bool = False,
                win: int = _FC31_WIN) -> np.ndarray:  # fmt: skip
    """Per session, over universe names with age < ``win`` and y and every x finite (at
    least 30): y minus its OLS fit on xs (with an intercept); NaN elsewhere. ``rank``: on the
    centred ranks within that population."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        a = _fc31_age(p, c)
        Y = _fc31_x(p, c, y)
        X = [_fc31_x(p, c, k) for k in xs]
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < win) & np.isfinite(Y)
        for x in X:
            pop &= np.isfinite(x)
        if rank:
            Y = ops.cs_rank(Y, pop)
            X = [ops.cs_rank(x, pop) for x in X]
        r = D.cs_resid_multi(Y.astype(np.float64), [x.astype(np.float64) for x in X], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc31_r_{y}_{'_'.join(xs)}_{int(rank)}_{win}", f)


def _fc31_decay(p, c: Ctx, x: np.ndarray, h: int = _FC31_H, frz: bool = False) -> np.ndarray:
    """DECAY(x, h) = x (1 - age / h) for age < h, NaN otherwise. ``frz``: x taken on the
    quarter's first session (age 0) and kept, instead of each session's value."""
    a = _fc31_age(p, c)
    if frz:
        t = np.arange(a.shape[0], dtype=np.float32)[:, None]
        with np.errstate(invalid="ignore"):
            idx = np.where(np.isfinite(a), t - a, 0).astype(np.int64)
        x = np.where(np.isfinite(a), np.take_along_axis(x, idx, axis=0), np.nan)
    with np.errstate(invalid="ignore"):
        return np.where(a < h, x * (1 - a / np.float32(h)), np.nan).astype(np.float32)


def _fc31_ev(p, c: Ctx, h: int = _FC31_H, n: int = _FC31_N, frz: bool = False,
             **kw) -> np.ndarray:  # fmt: skip
    """The FC31 book: DECAY(r, h) of the residual (``_fc31_resid`` keywords), on sessions with
    at least ``n`` live names (NaN on the others)."""
    return _fc10_min_n(c, _fc31_decay(p, c, _fc31_resid(p, c, **kw), h, frz), n)


def _fc31_crowd(p, c: Ctx) -> np.ndarray:
    """For each name, how many universe names' 10-Qs became usable on its own 10-Q's first
    session (the filing day's crowding); NaN where there is none."""

    def f():
        a = _fc31_age(p, c)
        n0 = ((a == 0) & c.univ).sum(axis=1).astype(np.float32)
        t = np.arange(a.shape[0], dtype=np.float32)[:, None]
        with np.errstate(invalid="ignore"):
            idx = np.where(np.isfinite(a), t - a, 0).astype(np.int64)
        return np.where(np.isfinite(a), n0[idx], np.nan).astype(np.float32)

    return c.get("r2fc31_crowd", f)


def _fc31(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc31_cfo_resid_10q{name}", FAMILY, "FC31", desc, horizon="1m", **kw)


_R31 = ("r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / "
        "assets[1]), each session over names whose 10-Q became usable in the last 63 sessions")  # fmt: skip
_B31 = "other names neutral; no position on sessions with fewer than 50 live names"


# --------------------------------------------------------------------------- FC31, first batch
# planned before any result: the catalogue's main (a) and variants (b-f: h = 5 / 60, free cash
# flow, gap >= 2, the plain difference), a 2-session decay (FC10 found the 10-Q's cash-flow
# news priced in two sessions), the residual on the release's EPS and revenue surprises, the
# residual frozen at the 10-Q, the z transform and inverse-vol sizing; the doubt tests as gated
# subsets (gap 0, EPS surprise >= 0 / < 0, smaller / larger half, crowded / quiet 10-Q days);
# controls on the same book: c itself (not residualised) and e alone.


@_fc31("", f"{_R31}; score DECAY(r, 20) from the 10-Q; {_B31} (FC31 a)")
def fc31_main(p, c):
    return _fc31_ev(p, c)


@_fc31("__h5", f"{_R31}; DECAY(r, 5) from the 10-Q; {_B31} (FC31 b)")
def fc31_h5(p, c):
    return _fc31_ev(p, c, h=5)


@_fc31("__h60", f"{_R31}; DECAY(r, 60) from the 10-Q; {_B31} (FC31 c)")
def fc31_h60(p, c):
    return _fc31_ev(p, c, h=60)


@_fc31("__h2", f"{_R31}; DECAY(r, 2) from the 10-Q (FC10's event horizon); {_B31}")
def fc31_h2(p, c):
    return _fc31_ev(p, c, h=2)


@_fc31("__fcf", "The main with free cash flow: SUR((cfo_q - capex_q) / assets[1]) residualised "
       f"on SUR(net_income_q / assets[1]); DECAY 20; {_B31} (FC31 d)")  # fmt: skip
def fc31_fcf(p, c):
    return _fc31_ev(p, c, y="f")


@_fc31("__gap2", "The main where the 10-Q came 2 or more business days after the release "
       "(FC31 e); other names neutral")  # fmt: skip
def fc31_gap2(p, c):
    return ops.gate(_fc31_ev(p, c), _fc10_laid(p, c, "gap")[0] >= 2)


@_fc31("__gap0", "The main where the 10-Q came with the release (gap 0, or no earlier release): "
       "the doubt test against __gap2; other names neutral")  # fmt: skip
def fc31_gap0(p, c):
    return ops.gate(_fc31_ev(p, c), _fc10_laid(p, c, "gap")[0] == 0)


@_fc31("__diff", "The plain difference c - e, SUR(cfo_q / A1) - SUR(net_income_q / A1), "
       f"DECAY 20 from the 10-Q; {_B31} (FC31 f)")  # fmt: skip
def fc31_diff(p, c):
    x = _fc31_x(p, c, "c") - _fc31_x(p, c, "e")
    return _fc10_min_n(c, _fc31_decay(p, c, x))


@_fc31("__esue", "SUR(cfo_q / A1) residualised on the release's EPS and revenue surprises "
       f"(eps_sue, revenue_sue) instead of e; DECAY 20; {_B31}")  # fmt: skip
def fc31_esue(p, c):
    return _fc31_ev(p, c, xs=("esue", "rsue"))


@_fc31("__frz", f"{_R31}, taken on the 10-Q's first session and kept (not re-fitted each "
       f"session); DECAY 20; {_B31}")  # fmt: skip
def fc31_frz(p, c):
    return _fc31_ev(p, c, frz=True)


@_fc31("__z", "The main, winsorised z-score instead of rank", transform="z")
def fc31_z(p, c):
    return _fc31_ev(p, c)


@_fc31("__vs", "The main sized by inverse volatility", scale="vol")
def fc31_vs(p, c):
    return _fc31_ev(p, c)


@_fc31("__epos", "The main where the release's EPS surprise was >= 0 (Battalio et al.: "
       "informed traders act on filings only after good earnings news); other names neutral")  # fmt: skip
def fc31_epos(p, c):
    return ops.gate(_fc31_ev(p, c), _fc31_x(p, c, "esue") >= 0)


@_fc31("__eneg", "The main where the release's EPS surprise was < 0; other names neutral")
def fc31_eneg(p, c):
    return ops.gate(_fc31_ev(p, c), _fc31_x(p, c, "esue") < 0)


@_fc31("__small", "The main in the smaller half by market cap (previous session); other names "
       "neutral")  # fmt: skip
def fc31_small(p, c):
    return ops.gate(_fc31_ev(p, c), _fc22_size(c) < 0)


@_fc31("__large", "The main in the larger half by market cap (previous session); other names "
       "neutral")  # fmt: skip
def fc31_large(p, c):
    return ops.gate(_fc31_ev(p, c), _fc22_size(c) >= 0)


@_fc31("__crowd", "The main where at least 40 universe names' 10-Qs became usable on the same "
       "session as the name's own (crowded days); other names neutral")  # fmt: skip
def fc31_crowd(p, c):
    return ops.gate(_fc31_ev(p, c), _fc31_crowd(p, c) >= 40)


@_fc31("__quiet", "The main where fewer than 40 universe names' 10-Qs became usable on the same "
       "session as the name's own (quiet days); other names neutral")  # fmt: skip
def fc31_quiet(p, c):
    return ops.gate(_fc31_ev(p, c), _fc31_crowd(p, c) < 40)


@_fc31("__ctrl_c", "Control on the main's book: c = SUR(cfo_q / A1) itself, not residualised, "
       "DECAY 20 from the 10-Q")  # fmt: skip
def fc31_ctrl_c(p, c):
    x = _fc31_decay(p, c, _fc31_x(p, c, "c"))
    return np.where(np.isfinite(_fc31_ev(p, c)), x, np.nan).astype(np.float32)


@_fc31("__ctrl_e", "Control on the main's book: e = SUR(net_income_q / A1) alone (public since "
       "the release), DECAY 20 from the 10-Q")  # fmt: skip
def fc31_ctrl_e(p, c):
    x = _fc31_decay(p, c, _fc31_x(p, c, "e"))
    return np.where(np.isfinite(_fc31_ev(p, c)), x, np.nan).astype(np.float32)


# --------------------------------------------------------------------------- FC31, second batch
# after the first: the catalogue's DECAY 20 earns 1.18 at h0, DECAY 5 1.94, DECAY 2 2.08,
# DECAY 60 0.93; the z transform lifts DECAY 20 to 1.53 (it keeps the decay's weights, which a
# rank of a mostly-decayed book flattens). The event study (ex rows; next-session returns by
# sessions since the 10-Q) puts the information on the first two sessions: 9.2 bp (t 7.1) on
# the first, 2.4 bp (t 2.0) on the second, nothing after. Next: the hold plateau (1, 3, 10, a
# flat 2-session hold), z at the short decays, the count rule, the forms and the doubt splits
# at DECAY 5 (the short horizon with a broader book than DECAY 2), controls there, and a
# median split of filing-day crowding (added after seeing its distribution: median 121 names).


def _fc31_sub(p, c: Ctx, mask: np.ndarray, h: int = 5, **kw) -> np.ndarray:
    """The FC31 book at DECAY h restricted to ``mask`` (names outside neutral)."""
    return ops.gate(_fc31_ev(p, c, h=h, **kw), mask)


def _fc31_on(p, c: Ctx, k: str, h: int) -> np.ndarray:
    """Input ``k`` (``_fc31_x``) at DECAY h on the names and sessions of the DECAY h book."""
    x = _fc31_decay(p, c, _fc31_x(p, c, k), h)
    return np.where(np.isfinite(_fc31_ev(p, c, h=h)), x, np.nan).astype(np.float32)


@_fc31("__h1", f"{_R31}; the 10-Q's first session only (DECAY 1); {_B31}")
def fc31_h1(p, c):
    return _fc31_ev(p, c, h=1)


@_fc31("__h3", f"{_R31}; DECAY(r, 3) from the 10-Q; {_B31}")
def fc31_h3(p, c):
    return _fc31_ev(p, c, h=3)


@_fc31("__h10", f"{_R31}; DECAY(r, 10) from the 10-Q; {_B31}")
def fc31_h10(p, c):
    return _fc31_ev(p, c, h=10)


@_fc31("__hold2", f"{_R31}; r held flat for the 10-Q's first 2 sessions (no decay); {_B31}")
def fc31_hold2(p, c):
    a = _fc31_age(p, c)
    with np.errstate(invalid="ignore"):
        x = np.where(a < 2, _fc31_resid(p, c), np.nan).astype(np.float32)
    return _fc10_min_n(c, x)


@_fc31("__z_h2", "__h2 with a winsorised z-score instead of rank", transform="z")
def fc31_z_h2(p, c):
    return _fc31_ev(p, c, h=2)


@_fc31("__z_h5", "__h5 with a winsorised z-score instead of rank", transform="z")
def fc31_z_h5(p, c):
    return _fc31_ev(p, c, h=5)


@_fc31("__z_h10", "__h10 with a winsorised z-score instead of rank", transform="z")
def fc31_z_h10(p, c):
    return _fc31_ev(p, c, h=10)


@_fc31("__h2_n20", "__h2 with the count rule at 20 live names")
def fc31_h2_n20(p, c):
    return _fc31_ev(p, c, h=2, n=20)


@_fc31("__h2_n100", "__h2 with the count rule at 100 live names")
def fc31_h2_n100(p, c):
    return _fc31_ev(p, c, h=2, n=100)


@_fc31("__fcf_h5", "__fcf (free cash flow residualised on e) at DECAY 5")
def fc31_fcf_h5(p, c):
    return _fc31_ev(p, c, h=5, y="f")


@_fc31("__esue_h5", "__esue (c residualised on the release's EPS and revenue surprises) at DECAY 5")
def fc31_esue_h5(p, c):
    return _fc31_ev(p, c, h=5, xs=("esue", "rsue"))


@_fc31("__frz_h5", "__frz (residual taken on the 10-Q's first session and kept) at DECAY 5")
def fc31_frz_h5(p, c):
    return _fc31_ev(p, c, h=5, frz=True)


@_fc31("__rk_h5", "The residual on the centred ranks of c and e within the population; DECAY 5")
def fc31_rk_h5(p, c):
    return _fc31_ev(p, c, h=5, rank=True)


@_fc31("__gap2_h5", "__h5 where the 10-Q came 2 or more business days after the release")
def fc31_gap2_h5(p, c):
    return _fc31_sub(p, c, _fc10_laid(p, c, "gap")[0] >= 2)


@_fc31("__gap1_h5", "__h5 where the 10-Q came 1 business day after the release")
def fc31_gap1_h5(p, c):
    return _fc31_sub(p, c, _fc10_laid(p, c, "gap")[0] == 1)


@_fc31("__gap0_h5", "__h5 where the 10-Q came with the release (gap 0, or no earlier release)")
def fc31_gap0_h5(p, c):
    return _fc31_sub(p, c, _fc10_laid(p, c, "gap")[0] == 0)


@_fc31("__epos_h5", "__h5 where the release's EPS surprise was >= 0")
def fc31_epos_h5(p, c):
    return _fc31_sub(p, c, _fc31_x(p, c, "esue") >= 0)


@_fc31("__eneg_h5", "__h5 where the release's EPS surprise was < 0")
def fc31_eneg_h5(p, c):
    return _fc31_sub(p, c, _fc31_x(p, c, "esue") < 0)


@_fc31("__small_h5", "__h5 in the smaller half by market cap (previous session)")
def fc31_small_h5(p, c):
    return _fc31_sub(p, c, _fc22_size(c) < 0)


@_fc31("__large_h5", "__h5 in the larger half by market cap (previous session)")
def fc31_large_h5(p, c):
    return _fc31_sub(p, c, _fc22_size(c) >= 0)


@_fc31("__crowd_h5", "__h5 where at least 40 universe names' 10-Qs became usable on the name's "
       "own first session (crowded)")  # fmt: skip
def fc31_crowd_h5(p, c):
    return _fc31_sub(p, c, _fc31_crowd(p, c) >= 40)


@_fc31("__quiet_h5", "__h5 where fewer than 40 universe names' 10-Qs became usable on the name's "
       "own first session (quiet)")  # fmt: skip
def fc31_quiet_h5(p, c):
    return _fc31_sub(p, c, _fc31_crowd(p, c) < 40)


@_fc31("__crowd120_h5", "__h5 where at least 120 universe names' 10-Qs became usable on the "
       "name's own first session (above the median day)")  # fmt: skip
def fc31_crowd120_h5(p, c):
    return _fc31_sub(p, c, _fc31_crowd(p, c) >= 120)


@_fc31("__quiet120_h5", "__h5 where fewer than 120 universe names' 10-Qs became usable on the "
       "name's own first session (below the median day)")  # fmt: skip
def fc31_quiet120_h5(p, c):
    return _fc31_sub(p, c, _fc31_crowd(p, c) < 120)


@_fc31("__ctrl_c_h5", "Control on the __h5 book: c = SUR(cfo_q / A1) itself, DECAY 5")
def fc31_ctrl_c_h5(p, c):
    return _fc31_on(p, c, "c", 5)


@_fc31("__ctrl_e_h5", "Control on the __h5 book: e = SUR(net_income_q / A1) alone, DECAY 5")
def fc31_ctrl_e_h5(p, c):
    return _fc31_on(p, c, "e", 5)


@_fc31("__ctrl_c_h2", "Control on the __h2 book: c = SUR(cfo_q / A1) itself, DECAY 2")
def fc31_ctrl_c_h2(p, c):
    return _fc31_on(p, c, "c", 2)


# --------------------------------------------------------------------------- FC31, third batch
# after the second: the information is on the 10-Q's first sessions (DECAY 1 / 2 / 3 / 5 / 10
# = 2.16 / 2.08 / 1.88 / 1.94 / 1.77; z at DECAY 5 2.05). Residualising c on the release's
# own surprises (EPS and revenue SUE) instead of e does best at DECAY 5 (2.13, IC t 8.5): the
# plateau of that form over the decay and with the z transform.


@_fc31("__esue_h2", "__esue (c residualised on the release's EPS and revenue surprises) at DECAY 2")
def fc31_esue_h2(p, c):
    return _fc31_ev(p, c, h=2, xs=("esue", "rsue"))


@_fc31("__esue_h10", "__esue (c residualised on the release's EPS and revenue surprises) at "
       "DECAY 10")  # fmt: skip
def fc31_esue_h10(p, c):
    return _fc31_ev(p, c, h=10, xs=("esue", "rsue"))


@_fc31("__esue_z_h5", "__esue_h5 with a winsorised z-score instead of rank", transform="z")
def fc31_esue_z_h5(p, c):
    return _fc31_ev(p, c, h=5, xs=("esue", "rsue"))


# =========================================================================== FC32 cash_confirmation
# FC32 ``cash_confirmation``: after a release-day earnings surprise, the 10-Q either backs it
# with cash or does not. A confirmed surprise keeps drifting; an unconfirmed one fades
# (motivated by Battalio, Lerman, Livnat and Mendenhall 2012). Report:
# docs/alpha_research/reports/fu_changes/FC32.md.
#
# Per company x period end, on FC10's frame (``_fc10_fr``: rows where cfo_q, net_income_q and
# the previous quarter's assets exist, dated at the quarter's own ``av``, in practice the
# 10-Q/10-K, t_Q): ``c = clip(SUR(cfo_q / assets[1]), +-3) / 3`` (FC10's ``d_cfo_sur``) and
# the same quarter's release surprise ``e = clip(eps_sue, +-3) / 3`` (``revenue_sue`` in
# variant c), joined on (cik, end) and counted only if public by ``av`` (it is public from
# the release, t_R <= t_Q; the few quarters where it was first published later get no e:
# decision 15, a row never moves later). ``conf = sign(e) x c`` in [-1, 1]. Score =
# ``e x (0.5 + 0.5 conf)`` = 0.5 e + 0.5 |e| c, held h = 60 sessions from t_Q (age =
# sessions since ``av``; 0 = the first session the 10-Q is usable). Between t_R and t_Q there
# is no score (``__fill`` carries 0.5 e there). Live names (age < h, e and c finite) take the
# score, other names are neutral (gated); sessions with fewer than 50 live names have no
# position (FC10's count rule).
#
# Look-back (decision 12): c reads 13 quarters back and eps_sue 12; both are blanked once the
# shown period end is too old (FC10's ``_fc10_lay`` rule).

_FC32F: dict[str, pl.DataFrame] = {}
_FC32_H = 60  # HOLD(score, 60) of the catalogue
_FC32_N = 50  # count rule: at least this many live names on a session
_FC32_WIN = 63  # population of the confirmation thirds: 10-Q usable within the last 63 sessions


def _fc32_frame() -> pl.DataFrame:
    """FC10's frame rows (cik, end, av) with the same quarter's ``eps_sue`` and
    ``revenue_sue``, each null unless public by ``av``."""
    from veyra.research.alphas.dx import _fn_data as D

    if "f" not in _FC32F:
        su = D.wide(["eps_sue", "revenue_sue"])
        r = _fc10_fr().select("cik", "end", "av").join(su, on=["cik", "end"], how="left")
        _FC32F["f"] = r.select(
            "cik", "end", "av",
            *[pl.when(pl.col(f"{k}__av") <= pl.col("av")).then(pl.col(k)).alias(k)
              for k in ("eps_sue", "revenue_sue")],
        )  # fmt: skip
    return _FC32F["f"]


def _fc32_lay(p, q: str) -> np.ndarray:
    """FC32 frame column ``q`` on the panel, dated at the quarter's ``av``; blanked where the
    oldest period end read would be more than 4 years old (``_fc10_lay``'s rule, 13
    quarters)."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc32_frame().select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                              pl.col("av").alias("avail"))  # fmt: skip
    v, _ = D.lay(p, df)
    room = _FC10_CAP_DAYS - (_fc10_depth("d_cfo_sur") * 91.31 + 20)
    e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
    today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
    with np.errstate(invalid="ignore"):
        v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32)


def _fc32_in(p, c: Ctx, k: str) -> np.ndarray:
    """An input, clipped to +-3 and divided by 3, for the quarter whose 10-Q is shown: "c"
    SUR(cfo_q / A1), "e" eps_sue, "r" revenue_sue."""

    def f():
        if k == "c":
            x = _fc10_laid(p, c, "d_cfo_sur")[0]
        else:
            x = _fc32_lay(p, {"e": "eps_sue", "r": "revenue_sue"}[k])
        return (np.clip(x, -3, 3) / 3).astype(np.float32)

    return c.get(f"r2fc32_in_{k}", f)


def _fc32_raw(p, c: Ctx, form: str = "a", s: str = "e") -> np.ndarray:
    """The score before holding, NaN unless both the surprise ``s`` and c are finite: "a"
    e (0.5 + 0.5 conf); "b" e x conf (fade); "add" 0.5 e + 0.5 c; "e" e alone; "c" c
    alone."""
    e, cc = _fc32_in(p, c, s), _fc32_in(p, c, "c")
    conf = np.sign(e) * cc
    x = {
        "a": lambda: e * (0.5 + 0.5 * conf),
        "b": lambda: e * conf,
        "add": lambda: 0.5 * e + 0.5 * cc,
        "e": lambda: np.where(np.isfinite(cc), e, np.nan),
        "c": lambda: np.where(np.isfinite(e), cc, np.nan),
    }[form]()
    return x.astype(np.float32)


def _fc32_ev(p, c: Ctx, x: np.ndarray, h: int = _FC32_H, mask: np.ndarray | None = None,
             n: int = _FC32_N) -> np.ndarray:  # fmt: skip
    """HOLD(x, h) from the 10-Q (D6), restricted to ``mask`` (others neutral), on sessions
    with at least ``n`` live names (NaN on the others)."""
    a = _fc31_age(p, c)
    with np.errstate(invalid="ignore"):
        y = np.where(a < h, x, np.nan)
    if mask is not None:
        y = np.where(mask, y, np.nan)
    return _fc10_min_n(c, y, n)


def _fc32_third(p, c: Ctx, s: str = "e") -> np.ndarray:
    """The confirmation third of the shown quarter, fixed on its 10-Q's first session: +1
    where conf is above the upper tercile of conf over the universe names whose 10-Q became
    usable in the last 63 sessions (that session), -1 below the lower tercile, 0 between;
    NaN where conf is missing."""

    def f():
        a = _fc31_age(p, c)
        e, cc = _fc32_in(p, c, s), _fc32_in(p, c, "c")
        conf = np.sign(e) * cc
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < _FC32_WIN) & np.isfinite(conf)
        srt = np.sort(np.where(pop, conf, np.nan), axis=1)  # NaN last
        n = pop.sum(axis=1)
        t = np.arange(a.shape[0])
        lo = np.where(n >= 30, srt[t, np.maximum((n - 1) // 3, 0)], np.nan)
        hi = np.where(n >= 30, srt[t, np.maximum(2 * (n - 1) // 3, 0)], np.nan)
        with np.errstate(invalid="ignore"):
            k = np.where(conf > hi[:, None], 1.0, np.where(conf < lo[:, None], -1.0, 0.0))
            k = np.where(np.isfinite(conf) & np.isfinite(lo)[:, None], k, np.nan)
            idx = np.where(np.isfinite(a), t[:, None] - a, 0).astype(np.int64)
        k0 = np.take_along_axis(k, idx, axis=0)
        return np.where(np.isfinite(a), k0, np.nan).astype(np.float32)

    return c.get(f"r2fc32_third_{s}", f)


def _fc32(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc32_cash_confirmation{name}", FAMILY, "FC32", desc, horizon="1-3m", **kw)


_S32 = ("e = clip(eps_sue, +-3) / 3 (the release), c = clip(SUR(cfo_q / assets[1]), +-3) / 3 "
        "(the 10-Q), conf = sign(e) x c")  # fmt: skip
_B32 = "other names neutral; no position on sessions with fewer than 50 live names"


# --------------------------------------------------------------------------- FC32, first batch
# planned before any result: the catalogue's main (a) and variants (b-e: the fade score, the
# revenue surprise, |e| > 1/3, holds of 20 and 120), a 5-session hold (FC31: the 10-Q's
# cash-flow news is priced within about three sessions), the z transform, inverse-vol sizing,
# gap >= 2 (cash flow new at the 10-Q); the doubt test as books: e held 60 sessions on the
# confirmed, middle and contradicted thirds of conf, and the fade score on the contradicted
# third (prediction b); controls on the main's book: e alone (plain earnings drift from the
# 10-Q), c alone and the additive 0.5 e + 0.5 c (no interaction); and the main with 0.5 e
# carried from the release until the 10-Q (``__fill``).


@_fc32("", f"{_S32}; score e x (0.5 + 0.5 conf), held 60 sessions from the 10-Q; {_B32} "
       "(FC32 a)")  # fmt: skip
def fc32_main(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c))


@_fc32("__fade", f"{_S32}; score e x conf (= |e| c: bets against a contradicted surprise), "
       f"held 60 sessions from the 10-Q; {_B32} (FC32 b)")  # fmt: skip
def fc32_fade(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"))


@_fc32("__rev", f"The main with revenue_sue in place of eps_sue; {_B32} (FC32 c)")
def fc32_rev(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, s="r"))


@_fc32("__big", "The main where |e| > 1/3 (|eps_sue| > 1); other names neutral (FC32 d)")
def fc32_big(p, c):
    e = _fc32_in(p, c, "e")
    with np.errstate(invalid="ignore"):
        return _fc32_ev(p, c, _fc32_raw(p, c), mask=np.abs(e) > 1 / 3)


@_fc32("__h20", f"The main held 20 sessions from the 10-Q; {_B32} (FC32 e)")
def fc32_h20(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c), h=20)


@_fc32("__h120", f"The main held 120 sessions from the 10-Q; {_B32} (FC32 e)")
def fc32_h120(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c), h=120)


@_fc32("__h5", f"The main held 5 sessions from the 10-Q; {_B32}")
def fc32_h5(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c), h=5)


@_fc32("__z", "The main, winsorised z-score instead of rank", transform="z")
def fc32_z(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c))


@_fc32("__vs", "The main sized by inverse volatility", scale="vol")
def fc32_vs(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c))


@_fc32("__gap2", "The main where the 10-Q came 2 or more business days after the release (the "
       "cash flow is new at the 10-Q); other names neutral")  # fmt: skip
def fc32_gap2(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c), mask=_fc10_laid(p, c, "gap")[0] >= 2)


@_fc32("__conf_hi", "Doubt test: e alone, held 60 sessions from the 10-Q, on the confirmed "
       "third (conf above the upper tercile of the last 63 sessions' 10-Qs, fixed at the "
       "10-Q); other names neutral")  # fmt: skip
def fc32_conf_hi(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "e"), mask=_fc32_third(p, c) == 1)


@_fc32("__conf_mid", "Doubt test: e alone, held 60 sessions from the 10-Q, on the middle third "
       "of conf; other names neutral")  # fmt: skip
def fc32_conf_mid(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "e"), mask=_fc32_third(p, c) == 0)


@_fc32("__conf_lo", "Doubt test: e alone, held 60 sessions from the 10-Q, on the contradicted "
       "third of conf (below the lower tercile); other names neutral")  # fmt: skip
def fc32_conf_lo(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "e"), mask=_fc32_third(p, c) == -1)


@_fc32("__fade_lo", "Prediction b: the fade score e x conf on the contradicted third of conf "
       "only (it bets against the surprise there); other names neutral")  # fmt: skip
def fc32_fade_lo(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), mask=_fc32_third(p, c) == -1)


@_fc32("__ctrl_e", "Control on the main's book: e = clip(eps_sue, +-3) / 3 alone (plain "
       "earnings drift), held 60 sessions from the 10-Q")  # fmt: skip
def fc32_ctrl_e(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "e"))


@_fc32("__ctrl_c", "Control on the main's book: c = clip(SUR(cfo_q / A1), +-3) / 3 alone, "
       "held 60 sessions from the 10-Q")  # fmt: skip
def fc32_ctrl_c(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "c"))


@_fc32("__ctrl_add", "Control on the main's book: 0.5 e + 0.5 c (the two surprises added, no "
       "interaction), held 60 sessions from the 10-Q")  # fmt: skip
def fc32_ctrl_add(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "add"))


@_fc32("__fill", "The main, and from a newer release until its 10-Q 0.5 x clip(eps_sue, +-3) "
       "/ 3 of that release (the main's expected score before c is known), held at most 60 "
       f"sessions from the release; {_B32}")  # fmt: skip
def fc32_fill(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    a = _fc31_age(p, c)
    es = c.fund("eps_sue")
    ar = D.age_of_change(es).astype(np.float32)
    with np.errstate(invalid="ignore"):
        y = np.where(a < _FC32_H, _fc32_raw(p, c), np.nan)
        pre = (ar < _FC32_H) & ((ar < a) | ~np.isfinite(a))  # a release newer than the 10-Q
        y = np.where(pre, 0.5 * np.clip(es, -3, 3) / 3, y)
    return _fc10_min_n(c, y.astype(np.float32))


# --------------------------------------------------------------------------- FC32, second batch
# after the first: the catalogue's main earns 0.09 at h0 (IC t 6.1, but years from -1.9 to
# 2.3); on the same book e alone earns -0.01 and c alone 0.61, the fade score |e| c 0.52. The
# event study (ex rows): from the 10-Q the release surprise has no drift left (+5 bp by +60,
# t 0.4), while the 10-Q's cash-flow surprise drifts 12-18 bp over the first 10 sessions. The
# confirmed third's e drifts and the contradicted third's reverses, but in a Fama-MacBeth
# regression of the CAR on e, c and |e| c the interaction is zero at 5, 20 and 60 sessions:
# the thirds' order is c's own effect. Next: the forms that carry c, held for its information
# horizon (main and fade held 5-20 sessions, c alone held 10), the concordance book (only
# where e and c agree), the pure interaction (|e| c residualised on e and c), the surprise held
# from the release with the 10-Q scaling it by (1 + conf) against the same without the
# scaling, and the revenue forms (fade, and the surprise alone).


def _fc32_agree(p, c: Ctx, s: str = "e") -> np.ndarray:
    """Concordance: sign(e) x min(|e|, |c|) where e and c have the same (non-zero) sign, 0
    where they disagree, NaN unless both are finite."""
    e, cc = _fc32_in(p, c, s), _fc32_in(p, c, "c")
    same = (np.sign(e) == np.sign(cc)) & (e != 0)
    x = np.where(same, np.sign(e) * np.fmin(np.abs(e), np.abs(cc)), 0.0)
    return np.where(np.isfinite(e) & np.isfinite(cc), x, np.nan).astype(np.float32)


def _fc32_xint(p, c: Ctx, s: str = "e") -> np.ndarray:
    """The pure interaction: per session, over universe names whose 10-Q became usable in the
    last 63 sessions with e and c finite (at least 30), |e| c minus its OLS fit on e and c
    (with an intercept); NaN elsewhere."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        a = _fc31_age(p, c)
        e, cc = _fc32_in(p, c, s), _fc32_in(p, c, "c")
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < _FC32_WIN) & np.isfinite(e) & np.isfinite(cc)
        y = (np.abs(e) * cc).astype(np.float64)
        r = D.cs_resid_multi(y, [e.astype(np.float64), cc.astype(np.float64)], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc32_xint_{s}", f)


def _fc32_tr(p, c: Ctx, h: int = _FC32_H, scale: bool = True) -> np.ndarray:
    """The release's surprise e = clip(eps_sue, +-3) / 3 (the panel item, from the session it
    changes, t_R) held h sessions from the release; with ``scale``, from the quarter's 10-Q on
    (a 10-Q usable at or after the release) e x (1 + conf), conf = sign(e) x c. Sessions with
    fewer than 50 live names have no position."""
    from veyra.research.alphas.dx import _fn_data as D

    es = c.fund("eps_sue")
    ar = D.age_of_change(es).astype(np.float32)
    e = (np.clip(es, -3, 3) / 3).astype(np.float32)
    with np.errstate(invalid="ignore"):
        x = e
        if scale:
            a, cc = _fc31_age(p, c), _fc32_in(p, c, "c")
            post = (a <= ar) & np.isfinite(cc)
            x = np.where(post, e * (1 + np.sign(e) * cc), e)
        y = np.where(ar < h, x, np.nan).astype(np.float32)
    return _fc10_min_n(c, y)


@_fc32("__h10", f"The main held 10 sessions from the 10-Q; {_B32}")
def fc32_h10(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c), h=10)


@_fc32("__fade_h5", f"__fade (e x conf = |e| c) held 5 sessions from the 10-Q; {_B32}")
def fc32_fade_h5(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), h=5)


@_fc32("__fade_h10", f"__fade (e x conf = |e| c) held 10 sessions from the 10-Q; {_B32}")
def fc32_fade_h10(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), h=10)


@_fc32("__fade_h20", f"__fade (e x conf = |e| c) held 20 sessions from the 10-Q; {_B32}")
def fc32_fade_h20(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), h=20)


@_fc32("__ctrl_c_h10", "Control on the __h10 book: c = clip(SUR(cfo_q / A1), +-3) / 3 alone, "
       "held 10 sessions from the 10-Q")  # fmt: skip
def fc32_ctrl_c_h10(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "c"), h=10)


@_fc32("__agree", "Concordance: sign(e) x min(|e|, |c|) where the release surprise and the "
       f"10-Q's cash-flow surprise agree, 0 where they disagree; held 60 sessions from the "
       f"10-Q; {_B32}")  # fmt: skip
def fc32_agree(p, c):
    return _fc32_ev(p, c, _fc32_agree(p, c))


@_fc32("__agree_h10", f"__agree held 10 sessions from the 10-Q; {_B32}")
def fc32_agree_h10(p, c):
    return _fc32_ev(p, c, _fc32_agree(p, c), h=10)


@_fc32("__xint", "The pure interaction: |e| c residualised each session on e and c over names "
       f"whose 10-Q became usable in the last 63 sessions; held 60 sessions; {_B32}")  # fmt: skip
def fc32_xint(p, c):
    return _fc32_ev(p, c, _fc32_xint(p, c))


@_fc32("__xint_h20", f"__xint held 20 sessions from the 10-Q; {_B32}")
def fc32_xint_h20(p, c):
    return _fc32_ev(p, c, _fc32_xint(p, c), h=20)


@_fc32("__tr", "e = clip(eps_sue, +-3) / 3 held 60 sessions from the release; from the "
       "quarter's 10-Q on e x (1 + conf), conf = sign(e) x c (the 10-Q confirms or cancels "
       "the drift position); other names neutral; no position on sessions with fewer than 50 "
       "live names")  # fmt: skip
def fc32_tr(p, c):
    return _fc32_tr(p, c)


@_fc32("__tr_ctrl", "Control for __tr: e = clip(eps_sue, +-3) / 3 held 60 sessions from the "
       "release, not scaled at the 10-Q (plain earnings drift)")  # fmt: skip
def fc32_tr_ctrl(p, c):
    return _fc32_tr(p, c, scale=False)


@_fc32("__tr_h20", "__tr held 20 sessions from the release")
def fc32_tr_h20(p, c):
    return _fc32_tr(p, c, h=20)


@_fc32("__tr_ctrl_h20", "__tr_ctrl held 20 sessions from the release")
def fc32_tr_ctrl_h20(p, c):
    return _fc32_tr(p, c, h=20, scale=False)


@_fc32("__rev_fade", "__fade with revenue_sue in place of eps_sue: |r| c, r = clip(revenue_sue, "
       f"+-3) / 3; held 60 sessions from the 10-Q; {_B32}")  # fmt: skip
def fc32_rev_fade(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b", s="r"))


@_fc32("__rev_ctrl", "Control on the __rev book: r = clip(revenue_sue, +-3) / 3 alone, held 60 "
       "sessions from the 10-Q")  # fmt: skip
def fc32_rev_ctrl(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "e", s="r"))


# --------------------------------------------------------------------------- FC32, third batch
# after the second: the fade score |e| c earns 1.57 / 1.42 / 0.85 held 5 / 10 / 20 sessions
# (60: 0.52), below c alone on the same book (held 10: 1.73); the pure interaction is flat or
# negative (held 60: -0.07, IC t -3.1); the release-dated drift scaled at the 10-Q by
# (1 + conf) earns 0.47 against 0.41 unscaled (held 20: 0.44 against 0.37); the revenue fade
# 0.64 at 60. Next: the short-hold plateau of the fade (3 sessions, z at 5 and 10), c alone on
# the 5-session book, the revenue fade held 5 and 10, and the pure interaction held 5.


@_fc32("__fade_h3", f"__fade (e x conf = |e| c) held 3 sessions from the 10-Q; {_B32}")
def fc32_fade_h3(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), h=3)


@_fc32("__fade_z_h5", "__fade_h5 with a winsorised z-score instead of rank", transform="z")
def fc32_fade_z_h5(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), h=5)


@_fc32("__fade_z_h10", "__fade_h10 with a winsorised z-score instead of rank", transform="z")
def fc32_fade_z_h10(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b"), h=10)


@_fc32("__ctrl_c_h5", "Control on the __h5 book: c = clip(SUR(cfo_q / A1), +-3) / 3 alone, "
       "held 5 sessions from the 10-Q")  # fmt: skip
def fc32_ctrl_c_h5(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "c"), h=5)


@_fc32("__rev_fade_h5", f"__rev_fade (|r| c) held 5 sessions from the 10-Q; {_B32}")
def fc32_rev_fade_h5(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b", s="r"), h=5)


@_fc32("__rev_fade_h10", f"__rev_fade (|r| c) held 10 sessions from the 10-Q; {_B32}")
def fc32_rev_fade_h10(p, c):
    return _fc32_ev(p, c, _fc32_raw(p, c, "b", s="r"), h=10)


@_fc32("__xint_h5", f"__xint (|e| c residualised on e and c) held 5 sessions; {_B32}")
def fc32_xint_h5(p, c):
    return _fc32_ev(p, c, _fc32_xint(p, c), h=5)


# =========================================================================== FC33 accruals_at_filing
# FC33 ``accruals_at_filing``: quarterly accruals predict returns from the filing date, beyond
# the earnings surprise. Informed traders act on them only when the earnings news was good, so
# after bad earnings news the accrual information is priced more slowly (Battalio, Lerman,
# Livnat and Mendenhall 2012). Report: docs/alpha_research/reports/fu_changes/FC33.md.
#
# Per company x period end (rows where cfo_q, net_income_q and assets exist): ``acc =
# (net_income_q - cfo_q) / ((assets + assets[1]) / 2)``, its seasonal adjustment ``acc_s =
# acc - (acc[4] + acc[8]) / 2`` and the one-year form ``acc - acc[4]``. Each quarter is dated
# at its own ``av``, the latest availability of its cfo_q, net_income_q and assets (in
# practice the 10-Q/10-K, t_Q). Every other input counts only if it was public by ``av``
# (decision 15): last quarter's assets, the lagged accruals acc[4] and acc[8] (each at its
# own quarter's date), the TTM sums, the same quarter's release surprises ``eps_sue`` /
# ``revenue_sue`` (joined on cik and period end), and FC10's ``SUR(cfo_q / A1)`` and
# ``SUR((ni - cfo) / A1)`` (joined from FC10's frame); one first published later is missing,
# so no row moves later. Rows where acc cannot be computed are still laid (NaN) and hide
# older quarters. ``gap`` = business days from t_R (revenue_q's availability, else
# net_income_q's) to ``av``.
#
# Score = -acc_s, HOLD(score, 20) from t_Q (age = sessions since ``av``; 0 = the first
# session the 10-Q is usable). Live names take the score, other names are neutral (gated);
# sessions with fewer than 50 live names have no position (FC10's count rule).
#
# Look-back (decision 12): acc_s reads 9 quarters back (acc[8] is scaled by the assets of
# q-9), inside the panel's 500-day rule; the FC10 SUR inputs and the release surprises read
# 13 and are blanked once the shown period end is too old (FC10's ``_fc10_lay`` rule).

_FC33F: dict[str, pl.DataFrame] = {}
_FC33_H = 20  # HOLD(score, 20) of the catalogue
_FC33_N = 50  # count rule: at least this many live names on a session
_FC33_WIN = 63  # population of the cross-sectional residuals: 10-Q usable in the last 63
_FC33_DEPTH = {"acr_sur": 13, "c": 13, "esue": 13, "rsue": 13}  # quarters read back


def _fc33_frame() -> pl.DataFrame:
    """Per (cik, end): ``av``, ``acc``, ``acc_s``, ``acc_s4``, the TTM level ``acc_ttm``,
    FC10's ``acr_sur`` and ``c``, the release's ``esue`` / ``rsue`` and ``gap``; every input
    other than the quarter's own cfo_q, net_income_q and assets counted only if public by
    ``av``."""
    from veyra.research.alphas.dx import _fn_data as D

    if "f" in _FC33F:
        return _FC33F["f"]
    col = pl.col
    w = _fc10_wide()
    w = _lag(w, ["assets"], 1, "_1")
    w = _lag(w, ["assets"], 4, "_4")
    base = w.filter(
        col("cfo_q").is_not_null() & col("net_income_q").is_not_null() & (col("assets") > 0)
    ).with_columns(_mx("cfo_q__av", "net_income_q__av", "assets__av").alias("av"))
    base = _fc8_dedup(base, "av")
    den = pl.when(_fc10_known("assets__av_1") & (col("assets_1") > 0)).then(
        0.5 * (col("assets") + col("assets_1"))
    )
    ttm_ok = _fc10_known("cfo_ttm__av", "net_income_ttm__av", "assets__av_4") & (
        col("assets_4") > 0
    )
    ttm = (col("net_income_ttm") - col("cfo_ttm")) / (0.5 * (col("assets") + col("assets_4")))
    rev_ok = _fc10_known("revenue_q__av")
    r = base.select(
        "cik", "end", "av",
        ((col("net_income_q") - col("cfo_q")) / den).alias("acc"),
        pl.when(ttm_ok).then(ttm).alias("acc_ttm"),
        pl.when(rev_ok).then(col("revenue_q__av")).otherwise(col("net_income_q__av")).alias("_tr"),
    )  # fmt: skip
    tr = r["_tr"].to_numpy().astype("datetime64[D]")
    av = r["av"].to_numpy().astype("datetime64[D]")
    gap = np.maximum(np.busday_count(tr, av), 0).astype(np.float64)
    r = r.with_columns(pl.Series("gap", gap)).drop("_tr")
    # seasonal adjustment: the same fiscal quarter one and two years earlier, each public by av
    a = r.filter(col("acc").is_finite()).select("cik", "end", "av", "acc",
                                                col("av").alias("acc__av"))  # fmt: skip
    a = _lag(a, ["acc"], 4, "_4")
    a = _lag(a, ["acc"], 8, "_8")
    k4, k8 = col("acc__av_4") <= col("av"), col("acc__av_8") <= col("av")
    s = a.select(
        "cik", "end",
        pl.when(k4 & k8).then(col("acc") - 0.5 * (col("acc_4") + col("acc_8"))).alias("acc_s"),
        pl.when(k4).then(col("acc") - col("acc_4")).alias("acc_s4"),
    )  # fmt: skip
    r = r.join(s, on=["cik", "end"], how="left")
    f10 = _fc10_fr().select("cik", "end", col("av").alias("_av10"),
                            col("d_acr_sur").alias("acr_sur"), col("d_cfo_sur").alias("c"))  # fmt: skip
    r = r.join(f10, on=["cik", "end"], how="left")
    su = D.wide(["eps_sue", "revenue_sue"])
    r = r.join(su, on=["cik", "end"], how="left")
    known = {"acr_sur": "_av10", "c": "_av10", "esue": "eps_sue__av", "rsue": "revenue_sue__av"}
    src = {"acr_sur": "acr_sur", "c": "c", "esue": "eps_sue", "rsue": "revenue_sue"}
    r = r.select(
        "cik", "end", "av", "acc", "acc_s", "acc_s4", "acc_ttm", "gap",
        *[pl.when(col(known[k]) <= col("av")).then(col(src[k])).alias(k) for k in known],
    )  # fmt: skip
    _FC33F["f"] = r.sort("cik", "end")
    return _FC33F["f"]


def _fc33_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of FC33 frame column ``q`` on the panel, dated at the quarter's ``av``;
    blanked where the oldest period end read would be more than 4 years old."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc33_frame().select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                              pl.col("av").alias("avail"))  # fmt: skip
    v, s = D.lay(p, df)
    room = _FC10_CAP_DAYS - (_FC33_DEPTH.get(q, 9) * 91.31 + 20)
    if room < 500:  # the panel rule drops periods ended more than 500 days earlier
        e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
        today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        with np.errstate(invalid="ignore"):
            v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc33_v(p, c: Ctx, q: str) -> np.ndarray:
    """``_fc33_lay`` values cached in the context (``r2fc33_v_<q>``; the age, the same for
    every column of the frame, as ``r2fc33_age``)."""
    k = f"r2fc33_v_{q}"
    if k not in c.cached_keys():
        v, a = _fc33_lay(p, q)
        c.get(k, lambda: v)
        if "r2fc33_age" not in c.cached_keys():
            c.get("r2fc33_age", lambda: a)
    return c.get(k, lambda: None)


def _fc33_age(p, c: Ctx) -> np.ndarray:
    """Sessions since the shown quarter's 10-Q became usable."""
    if "r2fc33_age" not in c.cached_keys():
        _fc33_v(p, c, "acc_s")
    return c.get("r2fc33_age", lambda: None)


_FC33_X = {  # input: (frame column, sign); high = expected to outperform
    "s": ("acc_s", -1.0), "s4": ("acc_s4", -1.0), "lvl": ("acc", -1.0), "ttm": ("acc_ttm", -1.0),
    "sur": ("acr_sur", -1.0), "c": ("c", 1.0), "e": ("esue", 1.0), "r": ("rsue", 1.0),
}  # fmt: skip


def _fc33_x(p, c: Ctx, k: str) -> np.ndarray:
    """An input on the panel, signed: "s" -acc_s (the main), "s4" -(acc - acc[4]), "lvl"
    -acc, "ttm" -TTM accruals over mean assets, "sur" -SUR((ni - cfo) / A1), "c" SUR(cfo /
    A1), "e" eps_sue, "r" revenue_sue."""
    q, sg = _FC33_X[k]
    return (sg * _fc33_v(p, c, q)).astype(np.float32)


def _fc33_resid(p, c: Ctx, y: str = "s", xs: tuple[str, ...] = ("e",)) -> np.ndarray:
    """Per session, over universe names whose 10-Q became usable in the last 63 sessions with
    y and every x finite (at least 30): y minus its OLS fit on xs (with an intercept)."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        a = _fc33_age(p, c)
        Y = _fc33_x(p, c, y)
        # the surprises clipped to +-6 as FC34 (fix 2026-12-19, owner-approved: raw ``eps_sue``
        # has tails to 1e13; ``__xsue``)
        X = [np.clip(_fc33_x(p, c, k), -6, 6) if k in ("e", "r") else _fc33_x(p, c, k)
             for k in xs]  # fmt: skip
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < _FC33_WIN) & np.isfinite(Y)
        for x in X:
            pop &= np.isfinite(x)
        r = D.cs_resid_multi(Y.astype(np.float64), [x.astype(np.float64) for x in X], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc33_r_{y}_{'_'.join(xs)}", f)


def _fc33_ev(p, c: Ctx, x: np.ndarray, h: int = _FC33_H, mask: np.ndarray | None = None,
             n: int = _FC33_N) -> np.ndarray:  # fmt: skip
    """HOLD(x, h) from the 10-Q (D6), restricted to ``mask`` (others neutral), on sessions
    with at least ``n`` live names (NaN on the others)."""
    a = _fc33_age(p, c)
    with np.errstate(invalid="ignore"):
        y = np.where(a < h, x, np.nan)
        if mask is not None:
            y = np.where(mask, y, np.nan)
    return _fc10_min_n(c, y.astype(np.float32), n)


def _fc33_on(p, c: Ctx, k: str, h: int = _FC33_H) -> np.ndarray:
    """Input ``k`` held h sessions on the names and sessions of the main's book at hold h."""
    book = _fc33_ev(p, c, _fc33_x(p, c, "s"), h)
    return np.where(np.isfinite(book), _fc33_x(p, c, k), np.nan).astype(np.float32)


def _fc33(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc33_accruals_at_filing{name}", FAMILY, "FC33", desc, horizon="1m", **kw)


_S33 = ("acc = (net_income_q - cfo_q) / mean of assets and assets[1]; acc_s = acc minus the "
        "mean of acc[4] and acc[8] (each public by the 10-Q)")  # fmt: skip
_B33 = "other names neutral; no position on sessions with fewer than 50 live names"


# --------------------------------------------------------------------------- FC33, first batch
# planned before any result: the catalogue's main (a) and variants (b-f: held 60, the
# unadjusted level, eps_sue < 0 / >= 0, gap >= 2) with gap < 2 as the doubt test's contrast;
# holds of 5 and 10 (FC31: the 10-Q's cash news is priced within about ten sessions), the z
# transform, inverse-vol sizing, the size halves; the forms: residualised on the release's
# EPS surprise ("beyond the earnings surprise"), residualised on FC31's cash-flow surprise
# (what accruals add to it), the one-year seasonal adjustment, FC10's standardised accrual
# change, the TTM level dated at the 10-Q (the old ``accruals`` as an event); controls on the
# main's book: the cash-flow surprise SUR(cfo / A1) and eps_sue.


@_fc33("", f"{_S33}; score -acc_s, held 20 sessions from the 10-Q; {_B33} (FC33 a)")
def fc33_main(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"))


@_fc33("__h60", f"The main held 60 sessions from the 10-Q; {_B33} (FC33 b)")
def fc33_h60(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=60)


@_fc33("__lvl", f"The unadjusted level -acc, held 20 sessions from the 10-Q; {_B33} (FC33 c)")
def fc33_lvl(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "lvl"))


@_fc33("__eneg", "The main where the same quarter's eps_sue < 0 (bad earnings news; catalogue: "
       f"slower and longer); {_B33} (FC33 d)")  # fmt: skip
def fc33_eneg(p, c):
    with np.errstate(invalid="ignore"):
        return _fc33_ev(p, c, _fc33_x(p, c, "s"), mask=_fc33_x(p, c, "e") < 0)


@_fc33("__epos", "The main where the same quarter's eps_sue >= 0 (good earnings news; "
       f"catalogue: faster and smaller); {_B33} (FC33 e)")  # fmt: skip
def fc33_epos(p, c):
    with np.errstate(invalid="ignore"):
        return _fc33_ev(p, c, _fc33_x(p, c, "s"), mask=_fc33_x(p, c, "e") >= 0)


@_fc33("__gap2", "The main where the 10-Q came 2 or more business days after the release (the "
       f"accruals are new at the 10-Q); {_B33} (FC33 f)")  # fmt: skip
def fc33_gap2(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), mask=_fc33_v(p, c, "gap") >= 2)


@_fc33("__gap01", "Doubt test: the main where the 10-Q came with the release or a business day "
       f"after it; {_B33}")  # fmt: skip
def fc33_gap01(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), mask=_fc33_v(p, c, "gap") < 2)


@_fc33("__h5", f"The main held 5 sessions from the 10-Q; {_B33}")
def fc33_h5(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=5)


@_fc33("__h10", f"The main held 10 sessions from the 10-Q; {_B33}")
def fc33_h10(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=10)


@_fc33("__z", "The main, winsorised z-score instead of rank", transform="z")
def fc33_z(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"))


@_fc33("__vs", "The main sized by inverse volatility", scale="vol")
def fc33_vs(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"))


@_fc33("__small", "The main in the smaller half by market cap (previous session); other names "
       "neutral")  # fmt: skip
def fc33_small(p, c):
    return ops.gate(_fc33_ev(p, c, _fc33_x(p, c, "s")), _fc22_size(c) < 0)


@_fc33("__large", "The main in the larger half by market cap (previous session); other names "
       "neutral")  # fmt: skip
def fc33_large(p, c):
    return ops.gate(_fc33_ev(p, c, _fc33_x(p, c, "s")), _fc22_size(c) >= 0)


@_fc33("__xsue", "-acc_s minus its cross-sectional OLS fit on the same quarter's eps_sue, each "
       "session over names whose 10-Q became usable in the last 63 sessions (accruals beyond "
       f"the earnings surprise); held 20 sessions; {_B33}")  # fmt: skip
def fc33_xsue(p, c):
    return _fc33_ev(p, c, _fc33_resid(p, c, "s", ("e",)))


@_fc33("__xc", "-acc_s minus its cross-sectional OLS fit on SUR(cfo_q / assets[1]) (FC31's "
       "cash-flow surprise), each session over names whose 10-Q became usable in the last 63 "
       f"sessions (what accruals add to it); held 20 sessions; {_B33}")  # fmt: skip
def fc33_xc(p, c):
    return _fc33_ev(p, c, _fc33_resid(p, c, "s", ("c",)))


@_fc33("__s4", f"One-year seasonal adjustment: -(acc - acc[4]), held 20 sessions; {_B33}")
def fc33_s4(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s4"))


@_fc33("__sur", "FC10's standardised accrual change -SUR((net_income_q - cfo_q) / assets[1]) "
       f"(own-history scaled), held 20 sessions; {_B33}")  # fmt: skip
def fc33_sur(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "sur"))


@_fc33("__ttm", "The TTM level -(net_income_ttm - cfo_ttm) / mean of assets and assets[4], "
       f"dated at the 10-Q and held 20 sessions (the old accruals as an event); {_B33}")  # fmt: skip
def fc33_ttm(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "ttm"))


@_fc33("__ctrl_c", "Control on the main's book: SUR(cfo_q / assets[1]) (FC31's cash-flow "
       "surprise), held 20 sessions from the 10-Q")  # fmt: skip
def fc33_ctrl_c(p, c):
    return _fc33_on(p, c, "c")


@_fc33("__ctrl_e", "Control on the main's book: the same quarter's eps_sue (plain earnings "
       "drift from the 10-Q), held 20 sessions")  # fmt: skip
def fc33_ctrl_e(p, c):
    return _fc33_on(p, c, "e")


# --------------------------------------------------------------------------- FC33, second batch
# after the first: the catalogue's main earns 0.90 at h0 (IC t 4.1), held 10 1.34, held 5
# 1.13, held 60 0.92; inverse vol 1.06. The (d) / (e) split runs against the catalogue
# (eps_sue < 0 0.62, >= 0 0.92), and gap barely matters as a book (gap >= 2 0.81, < 2 0.73).
# Residualised on the cash-flow surprise (OLS on raw values) it keeps 0.68 but IC t 1.0. The
# event study from the 10-Q (ex rows): -acc_s drifts 14 bp by +5 and +10, then fades; after
# bad news (d) the drift is over by +5 (16 bp, then 6 bp at +10), after good news (e) it lasts
# (20 bp at +10, 27 bp at +60), the opposite of the catalogue's speeds; with gap >= 2 the
# accrual news is priced in 3-5 sessions (day -1 only 4 bp), with gap < 2 it drifts for 40
# sessions after a large release-day reaction. A Fama-MacBeth regression on ranks within each
# 10-Q day gives -acc_s 31 bp (t 2.8) over +1..+5 beside eps_sue and c (c 21 bp, t 1.9): on
# ranks, accruals add to the cash-flow surprise. Next: the hold plateau (3, 15), the residual
# on ranks (beyond c; beyond e and c), the doubt splits at both horizons (held 5 and 60), the
# gap split at the horizon each side's drift suggests, sizing at hold 10, the level held 60,
# and the cash-flow surprise on the hold-10 book.


def _fc33_resid_rk(p, c: Ctx, y: str = "s", xs: tuple[str, ...] = ("c",)) -> np.ndarray:
    """``_fc33_resid`` on the centred ranks within the population (names whose 10-Q became
    usable in the last 63 sessions with y and every x finite): robust to the accrual ratio's
    outliers, which drive an OLS on raw values."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        a = _fc33_age(p, c)
        Y = _fc33_x(p, c, y)
        X = [_fc33_x(p, c, k) for k in xs]
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < _FC33_WIN) & np.isfinite(Y)
        for x in X:
            pop &= np.isfinite(x)
        Yr = ops.cs_rank(Y, pop).astype(np.float64)
        Xr = [ops.cs_rank(x, pop).astype(np.float64) for x in X]
        return D.cs_resid_multi(Yr, Xr, pop).astype(np.float32)

    return c.get(f"r2fc33_rr_{y}_{'_'.join(xs)}", f)


def _fc33_split(p, c: Ctx, side: str, h: int) -> np.ndarray:
    """The main held h sessions on one side of a split: "eneg" eps_sue < 0, "epos" >= 0,
    "g2" gap >= 2, "g01" gap < 2."""
    with np.errstate(invalid="ignore"):
        m = {
            "eneg": lambda: _fc33_x(p, c, "e") < 0,
            "epos": lambda: _fc33_x(p, c, "e") >= 0,
            "g2": lambda: _fc33_v(p, c, "gap") >= 2,
            "g01": lambda: _fc33_v(p, c, "gap") < 2,
        }[side]()
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=h, mask=m)


@_fc33("__h3", f"The main held 3 sessions from the 10-Q; {_B33}")
def fc33_h3(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=3)


@_fc33("__h15", f"The main held 15 sessions from the 10-Q; {_B33}")
def fc33_h15(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=15)


@_fc33("__xc_rk", "The rank of -acc_s minus its cross-sectional OLS fit on the rank of SUR(cfo_q "
       "/ assets[1]), ranks over names whose 10-Q became usable in the last 63 sessions; held 20 "
       f"sessions; {_B33}")  # fmt: skip
def fc33_xc_rk(p, c):
    return _fc33_ev(p, c, _fc33_resid_rk(p, c, "s", ("c",)))


@_fc33("__xc_rk_h10", f"__xc_rk held 10 sessions from the 10-Q; {_B33}")
def fc33_xc_rk_h10(p, c):
    return _fc33_ev(p, c, _fc33_resid_rk(p, c, "s", ("c",)), h=10)


@_fc33("__xec_rk_h10", "The rank of -acc_s minus its fit on the ranks of eps_sue and SUR(cfo_q / "
       f"assets[1]) (as __xc_rk); held 10 sessions; {_B33}")  # fmt: skip
def fc33_xec_rk_h10(p, c):
    return _fc33_ev(p, c, _fc33_resid_rk(p, c, "s", ("e", "c")), h=10)


@_fc33("__eneg_h5", f"Doubt test: __eneg (eps_sue < 0) held 5 sessions; {_B33}")
def fc33_eneg_h5(p, c):
    return _fc33_split(p, c, "eneg", 5)


@_fc33("__epos_h5", f"Doubt test: __epos (eps_sue >= 0) held 5 sessions; {_B33}")
def fc33_epos_h5(p, c):
    return _fc33_split(p, c, "epos", 5)


@_fc33("__eneg_h60", f"Doubt test: __eneg (eps_sue < 0) held 60 sessions; {_B33}")
def fc33_eneg_h60(p, c):
    return _fc33_split(p, c, "eneg", 60)


@_fc33("__epos_h60", f"Doubt test: __epos (eps_sue >= 0) held 60 sessions; {_B33}")
def fc33_epos_h60(p, c):
    return _fc33_split(p, c, "epos", 60)


@_fc33("__gap2_h5", f"__gap2 (accruals new at the 10-Q) held 5 sessions; {_B33}")
def fc33_gap2_h5(p, c):
    return _fc33_split(p, c, "g2", 5)


@_fc33("__gap01_h60", f"__gap01 (10-Q with or a day after the release) held 60 sessions; {_B33}")
def fc33_gap01_h60(p, c):
    return _fc33_split(p, c, "g01", 60)


@_fc33("__vs_h10", "The main held 10 sessions, sized by inverse volatility", scale="vol")
def fc33_vs_h10(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=10)


@_fc33("__z_h10", "The main held 10 sessions, winsorised z-score instead of rank", transform="z")
def fc33_z_h10(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "s"), h=10)


@_fc33("__lvl_h60", f"The unadjusted level -acc held 60 sessions from the 10-Q; {_B33}")
def fc33_lvl_h60(p, c):
    return _fc33_ev(p, c, _fc33_x(p, c, "lvl"), h=60)


@_fc33("__ctrl_c_h10", "Control on the hold-10 book: SUR(cfo_q / assets[1]) (FC31's cash-flow "
       "surprise), held 10 sessions from the 10-Q")  # fmt: skip
def fc33_ctrl_c_h10(p, c):
    return _fc33_on(p, c, "c", 10)


# =========================================================================== FC34 tenq_news_composite
# FC34 ``tenq_news_composite``: several items appear only in the 10-Q. Each is a weak signal;
# together they say whether the full statements were better or worse than the release
# suggested. Report: docs/alpha_research/reports/fu_changes/FC34.md.
#
# Per company x period end (rows where ``assets`` exists), dated at the quarter's own ``av``,
# the availability of its ``assets`` (t_Q, the 10-Q/10-K: D2). Five components, each a
# standardised seasonal change SUR (D4, the ``_fc10_change`` recipe), clipped +-3 and signed so
# that positive is good: +SUR(cfo_q / assets[1]) (FC10's ``d_cfo_sur``, FC31's ``c``, joined
# from FC10's frame); -SUR(inventory / cogs_ttm); -SUR(receivables / revenue_q);
# +SUR(deferred_rev_cur / revenue_ttm), its seasonal change NaN where the two periods compared
# straddle 2018-01-01 (ASC 606, D7); -SUR(sbc_q / revenue_q). ``N`` = the mean of the
# available components (at least 2); ``B`` = the same over the four components other than
# cash flow (FC34 e). Every input counts only if it was public by ``av`` (decision 15): the
# quarter's own items (one filed later is missing), last quarter's assets, every lagged value
# in the SUR history (each at its own quarter's date), FC10's cash-flow surprise, and the
# same quarter's release surprises ``eps_sue`` / ``revenue_sue`` (joined on cik and period
# end; clipped +-6 as D4, their raw tails reach 1e13); so no row moves later. ``gap`` =
# business days from t_R (revenue_q's availability, else net_income_q's) to ``av``.
#
# Each session, over the universe names whose 10-Q became usable in the last 63 sessions with
# N, eps_sue and revenue_sue (at least 30), ``r`` = N minus its OLS fit on (eps_sue,
# revenue_sue) (``cs_resid_multi``). Score = DECAY(r, h) = r x (1 - age / h) for age < h
# (h = 20 in the catalogue; age = sessions since ``av``, 0 = the first session the 10-Q is
# usable); names without a live score are neutral (gated); sessions with fewer than 50 live
# names have no position (FC10's count rule).
#
# Look-back (decision 12): the SUR quantities read 13 quarters back (the 8th lag of the
# seasonal change compares q-8 with q-12; the cash-flow scaler is the assets of q-13); they are
# blanked once the shown period end is too old (FC10's ``_fc10_lay`` rule), as are the release
# surprises (12 quarters).

_FC34F: dict[str, pl.DataFrame] = {}
_FC34_H = 20  # DECAY(r, 20) of the catalogue
_FC34_N = 50  # count rule: at least this many live names on a session
_FC34_WIN = 63  # regression population: 10-Q usable within the last 63 sessions
_FC34_ITEMS = ["assets", "net_income_q", "revenue_q", "revenue_ttm", "cogs_ttm", "inventory",
               "receivables", "deferred_rev_cur", "sbc_q"]  # fmt: skip
# component: (numerator, scaler, sign); high = expected to outperform
_FC34_COMP = {"inv": ("inventory", "cogs_ttm", -1.0), "rec": ("receivables", "revenue_q", -1.0),
              "dr": ("deferred_rev_cur", "revenue_ttm", 1.0), "sbc": ("sbc_q", "revenue_q", -1.0)}  # fmt: skip
_FC34_ALL = ("cfo", "inv", "rec", "dr", "sbc")
_FC34_BS = ("inv", "rec", "dr", "sbc")


def _fc34_change(r: pl.DataFrame, k: str, guard=None) -> pl.DataFrame:
    """``_fc10_change`` (SD4 of ``y_<k>`` and its standardisation by its previous 8 values,
    each public by the row's ``av``), with the seasonal change set to NaN where the two
    periods compared straddle the date ``guard`` (D7)."""
    from veyra.research.alphas.dx import _fn_data as D

    y, dk = f"y_{k}", f"d_{k}"
    w = r.select("cik", "end", "av", y, pl.col("av").alias(f"{y}__av"))
    w = D.lag_join(w.filter(pl.col(y).is_not_null()), [y], 4)
    d = pl.when(pl.col(f"{y}__av__l") <= pl.col("av")).then(pl.col(y) - pl.col(f"{y}__l"))
    if guard is not None:
        d = pl.when(D.straddles("end_l", "end", guard).fill_null(False)).then(None).otherwise(d)
    w = w.select("cik", "end", "av", d.alias(dk), pl.col("av").alias(f"{dk}__av"))
    h = w
    for j in range(1, 9):
        lg = _lag(w.select("cik", "end", dk, f"{dk}__av"), [dk], j, f"_{j}")
        h = h.join(lg.select("cik", "end", f"{dk}_{j}", f"{dk}__av_{j}"), on=["cik", "end"],
                   how="left")  # fmt: skip
    H = np.column_stack([
        h.select(pl.when(pl.col(f"{dk}__av_{j}") <= pl.col("av")).then(pl.col(f"{dk}_{j}")))
        .to_series().to_numpy().astype(np.float64)
        for j in range(1, 9)
    ])  # fmt: skip
    H = np.where(np.isfinite(H), H, np.nan)
    n = np.isfinite(H).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        sd = np.fmax(np.nanstd(H, axis=1, ddof=1), 0.2 * np.nanmean(np.abs(H), axis=1))
        x = h[dk].to_numpy().astype(np.float64)
        ok = (n >= 4) & np.isfinite(x) & (sd > 0)
        s = np.where(ok, np.clip(x / sd, -6, 6), np.nan)
    return h.select("cik", "end", pl.Series(f"{dk}_sur", s))


def _fc34_frame() -> pl.DataFrame:
    """Per (cik, end): ``av`` (t_Q), the signed clipped components ``cfo``, ``inv``, ``rec``,
    ``dr``, ``sbc``, the composites ``N`` (all five) and ``B`` (no cash flow), the release's
    ``esue`` / ``rsue`` and ``gap``; every input counted only if public by ``av``."""
    import datetime as dt

    from veyra.research.alphas.dx import _fn_data as D

    if "f" in _FC34F:
        return _FC34F["f"]
    col = pl.col
    df = D.long_items(_FC34_ITEMS).filter(col("end") < col("avail"))
    w = None
    for it in _FC34_ITEMS:
        part = df.filter(col("item") == it).select(
            "cik", "end", col("value").alias(it), col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    w = w.sort("cik", "end")
    base = w.filter(col("assets").is_not_null() & col("assets__av").is_not_null())
    base = _fc8_dedup(base.with_columns(col("assets__av").alias("av")), "av")

    def ratio(num: str, den: str) -> pl.Expr:
        ok = _fc10_known(f"{num}__av", f"{den}__av") & (col(den) > 0) & (col(num) >= 0)
        return pl.when(ok).then(col(num) / col(den))

    # t_R: revenue_q's availability, else net_income_q's, each only if public by av (else no
    # release came before the 10-Q: gap 0)
    tr = (
        pl.when(_fc10_known("revenue_q__av")).then(col("revenue_q__av"))
        .when(_fc10_known("net_income_q__av")).then(col("net_income_q__av"))
        .otherwise(col("av"))
    )  # fmt: skip
    r = base.select(
        "cik", "end", "av",
        *[ratio(n, s).alias(f"y_{k}") for k, (n, s, _) in _FC34_COMP.items()],
        tr.alias("_tr"),
    )  # fmt: skip
    tr = r["_tr"].to_numpy().astype("datetime64[D]")
    av = r["av"].to_numpy().astype("datetime64[D]")
    gap = np.maximum(np.busday_count(tr, av), 0).astype(np.float64)
    r = r.with_columns(pl.Series("gap", gap)).drop("_tr")
    for k in _FC34_COMP:
        g = dt.date(2018, 1, 1) if k == "dr" else None
        r = r.join(_fc34_change(r, k, g), on=["cik", "end"], how="left")
    f10 = _fc10_fr().select("cik", "end", col("av").alias("_av10"), col("d_cfo_sur").alias("_c"))
    r = r.join(f10, on=["cik", "end"], how="left")
    su = D.wide(["eps_sue", "revenue_sue"])
    r = r.join(su, on=["cik", "end"], how="left")

    def comp(x: pl.Expr, sg: float) -> pl.Expr:
        return pl.when(x.is_not_null() & x.is_finite()).then(sg * x.clip(-3, 3))

    cfo = pl.when(col("_av10") <= col("av")).then(col("_c"))
    r = r.select(
        "cik", "end", "av", "gap",
        comp(cfo, 1.0).alias("cfo"),
        *[comp(col(f"d_{k}_sur"), sg).alias(k) for k, (_, _, sg) in _FC34_COMP.items()],
        pl.when(col("eps_sue__av") <= col("av")).then(col("eps_sue").clip(-6, 6)).alias("esue"),
        pl.when(col("revenue_sue__av") <= col("av"))
        .then(col("revenue_sue").clip(-6, 6)).alias("rsue"),
    )  # fmt: skip

    def mean(ks: tuple[str, ...]) -> pl.Expr:
        n = pl.sum_horizontal(*[col(k).is_not_null().cast(pl.Int32) for k in ks])
        return pl.when(n >= 2).then(pl.mean_horizontal(*[col(k) for k in ks]))

    r = r.with_columns(mean(_FC34_ALL).alias("N"), mean(_FC34_BS).alias("B"))
    _FC34F["f"] = r.sort("cik", "end")
    return _FC34F["f"]


def _fc34_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of FC34 frame column ``q`` on the panel, dated at the quarter's ``av`` (a
    NaN hides older quarters); blanked where the oldest period end read (13 quarters back for
    the SUR quantities) would be more than 4 years old."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc34_frame().select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                              pl.col("av").alias("avail"))  # fmt: skip
    v, s = D.lay(p, df)
    if q != "gap":
        room = _FC10_CAP_DAYS - (13 * 91.31 + 20)
        e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
        today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        with np.errstate(invalid="ignore"):
            v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc34_v(p, c: Ctx, q: str) -> np.ndarray:
    """``_fc34_lay`` values cached in the context (``r2fc34_v_<q>``; the age, the same for
    every column of the frame, as ``r2fc34_age``)."""
    k = f"r2fc34_v_{q}"
    if k not in c.cached_keys():
        v, a = _fc34_lay(p, q)
        c.get(k, lambda: v)
        if "r2fc34_age" not in c.cached_keys():
            c.get("r2fc34_age", lambda: a)
    return c.get(k, lambda: None)


def _fc34_age(p, c: Ctx) -> np.ndarray:
    """Sessions since the shown quarter's 10-Q became usable."""
    if "r2fc34_age" not in c.cached_keys():
        _fc34_v(p, c, "N")
    return c.get("r2fc34_age", lambda: None)


def _fc34_resid(p, c: Ctx, y: str = "N", xs: tuple[str, ...] = ("esue", "rsue")) -> np.ndarray:
    """Per session, over universe names whose 10-Q became usable in the last 63 sessions with
    y and every x finite (at least 30): y minus its OLS fit on xs (with an intercept); NaN
    elsewhere. ``xs=()``: y itself (not residualised)."""
    from veyra.research.alphas.dx import _fn_data as D

    if not xs:
        return _fc34_v(p, c, y)

    def f():
        a = _fc34_age(p, c)
        Y = _fc34_v(p, c, y)
        X = [_fc34_v(p, c, k) for k in xs]
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < _FC34_WIN) & np.isfinite(Y)
        for x in X:
            pop &= np.isfinite(x)
        r = D.cs_resid_multi(Y.astype(np.float64), [x.astype(np.float64) for x in X], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc34_r_{y}_{'_'.join(xs)}", f)


def _fc34_ev(p, c: Ctx, y: str = "N", h: int = _FC34_H, xs: tuple[str, ...] = ("esue", "rsue"),
             mask: np.ndarray | None = None, n: int = _FC34_N) -> np.ndarray:  # fmt: skip
    """The FC34 book: DECAY(r, h) from the 10-Q of ``y`` residualised on ``xs``, restricted to
    ``mask`` (others neutral), on sessions with at least ``n`` live names (NaN otherwise)."""
    a = _fc34_age(p, c)
    x = _fc34_resid(p, c, y, xs)
    with np.errstate(invalid="ignore"):
        z = np.where(a < h, x * (1 - a / np.float32(h)), np.nan)
        if mask is not None:
            z = np.where(mask, z, np.nan)
    return _fc10_min_n(c, z.astype(np.float32), n)


def _fc34(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc34_tenq_news_composite{name}", FAMILY, "FC34", desc, horizon="1m", **kw)


_N34 = ("N = mean of the available 10-Q components (at least 2), each a seasonal surprise "
        "SUR clipped +-3 and signed good-positive: +cfo_q / assets[1], -inventory / cogs_ttm, "
        "-receivables / revenue_q, +deferred_rev_cur / revenue_ttm (ASC 606 guard), -sbc_q / "
        "revenue_q")  # fmt: skip
_R34 = ("residualised each session (OLS) on the release's eps_sue and revenue_sue over names "
        "whose 10-Q became usable in the last 63 sessions")  # fmt: skip
_B34 = "other names neutral; no position on sessions with fewer than 50 live names"


# --------------------------------------------------------------------------- FC34, first batch
# planned before any result: the catalogue's main (a) and variants (b-f: DECAY 10 / 60, not
# residualised, the four components without cash flow, gap >= 2); DECAY 5 and 3 (added from
# the findings of FC31-FC33, where the 10-Q's information was priced within about 3-5
# sessions and the shortest holds held up best on cf, not from any FC34 result); the
# no-cash-flow composite at DECAY 5 and residualised also on the cash-flow surprise (what the
# other components add to FC31); the z transform; the size halves (prediction: stronger in
# the smaller half); and each component alone, residualised the same way.


@_fc34("", f"{_N34}; {_R34}; DECAY 20 from the 10-Q; {_B34} (FC34 a)")
def fc34_main(p, c):
    return _fc34_ev(p, c)


@_fc34("__h10", f"The main at DECAY 10; {_B34} (FC34 b)")
def fc34_h10(p, c):
    return _fc34_ev(p, c, h=10)


@_fc34("__h60", f"The main at DECAY 60; {_B34} (FC34 c)")
def fc34_h60(p, c):
    return _fc34_ev(p, c, h=60)


@_fc34("__h5", "The main at DECAY 5 (from FC31-FC33: the 10-Q's news is priced within 3-5 "
       f"sessions); {_B34}")  # fmt: skip
def fc34_h5(p, c):
    return _fc34_ev(p, c, h=5)


@_fc34("__h3", f"The main at DECAY 3 (from FC31-FC33, as __h5); {_B34}")
def fc34_h3(p, c):
    return _fc34_ev(p, c, h=3)


@_fc34("__raw", f"N itself, not residualised, DECAY 20 from the 10-Q; {_B34} (FC34 d)")
def fc34_raw(p, c):
    return _fc34_ev(p, c, xs=())


@_fc34("__bs", "B = the mean of the four components other than cash flow (inventory, "
       f"receivables, deferred revenue, stock pay; at least 2), {_R34}; DECAY 20; {_B34} "
       "(FC34 e)")  # fmt: skip
def fc34_bs(p, c):
    return _fc34_ev(p, c, "B")


@_fc34("__bs_h5", f"__bs at DECAY 5; {_B34}")
def fc34_bs_h5(p, c):
    return _fc34_ev(p, c, "B", h=5)


@_fc34("__bsx", "B residualised on eps_sue, revenue_sue and the cash-flow surprise SUR(cfo_q "
       f"/ assets[1]) (what the other components add to FC31); DECAY 20; {_B34}")  # fmt: skip
def fc34_bsx(p, c):
    return _fc34_ev(p, c, "B", xs=("esue", "rsue", "cfo"))


@_fc34("__gap2", "The main where the 10-Q came 2 or more business days after the release; "
       f"{_B34} (FC34 f)")  # fmt: skip
def fc34_gap2(p, c):
    return _fc34_ev(p, c, mask=_fc34_v(p, c, "gap") >= 2)


@_fc34("__z", "The main, winsorised z-score instead of rank", transform="z")
def fc34_z(p, c):
    return _fc34_ev(p, c)


@_fc34("__small", "The main in the smaller half by market cap (previous session); other names "
       "neutral")  # fmt: skip
def fc34_small(p, c):
    return ops.gate(_fc34_ev(p, c), _fc22_size(c) < 0)


@_fc34("__large", "The main in the larger half by market cap (previous session); other names "
       "neutral")  # fmt: skip
def fc34_large(p, c):
    return ops.gate(_fc34_ev(p, c), _fc22_size(c) >= 0)


@_fc34("__cfo", f"Component alone: +SUR(cfo_q / assets[1]) clipped +-3, {_R34}; DECAY 20; "
       f"{_B34}")  # fmt: skip
def fc34_cfo(p, c):
    return _fc34_ev(p, c, "cfo")


@_fc34("__inv", f"Component alone: -SUR(inventory / cogs_ttm) clipped +-3, {_R34}; DECAY 20; "
       f"{_B34}")  # fmt: skip
def fc34_inv(p, c):
    return _fc34_ev(p, c, "inv")


@_fc34("__rec", f"Component alone: -SUR(receivables / revenue_q) clipped +-3, {_R34}; DECAY "
       f"20; {_B34}")  # fmt: skip
def fc34_rec(p, c):
    return _fc34_ev(p, c, "rec")


@_fc34("__dr", "Component alone: +SUR(deferred_rev_cur / revenue_ttm) clipped +-3 (ASC 606 "
       f"guard), {_R34}; DECAY 20; {_B34}")  # fmt: skip
def fc34_dr(p, c):
    return _fc34_ev(p, c, "dr")


@_fc34("__sbc", f"Component alone: -SUR(sbc_q / revenue_q) clipped +-3, {_R34}; DECAY 20; "
       f"{_B34}")  # fmt: skip
def fc34_sbc(p, c):
    return _fc34_ev(p, c, "sbc")


# --------------------------------------------------------------------------- FC34, second batch
# after the first batch and the event study (all chosen after seeing FC34 results): the
# composite earns 0.95 at DECAY 20, 1.10 at 5 and 10, 1.24 at 3, and the cash-flow component
# alone 1.10 at DECAY 20; the four other components earn 0.40 (inventory), 0.52
# (receivables), -0.12 (deferred revenue) and -0.22 (stock pay), and their mean 0.34 (0.19
# after the cash-flow surprise). From the 10-Q, the cash-flow residual drifts 18.5 bp by +3,
# the composite 10.5 bp and the other four components' mean 4.0 bp; in a joint Fama-MacBeth
# over +1..+3 inventory, receivables and stock pay keep 10-17 bp each beside cash flow (t
# 1.1-2.1) and deferred revenue nothing; deferred revenue and the non-cash mean drift only
# over 60 sessions (+34 bp). So: the plateau of the short holds (DECAY 2) and the z
# transform there; the composite weighted half cash flow, half the mean of the other
# components (equal weights give the weak components four fifths of it); cash flow with the
# two working-capital components only (the ones with a positive short-horizon coefficient);
# the non-cash composite and its slow components at DECAY 60; the cash-flow component alone
# at DECAY 3 and 5 (is the composite better than its cash-flow part at the same hold?).


def _fc34_mix(p, c: Ctx, y: str) -> None:
    """Caches ``r2fc34_v_<y>`` for the mixed composites, from the laid components (all of one
    shown quarter, so this equals the frame-level formula): "H" = the mean of cash flow and
    the mean of the available other components, where N exists; "W" = the mean of the
    available cash-flow, inventory and receivables components (at least 2)."""
    k = f"r2fc34_v_{y}"
    if k in c.cached_keys():
        return

    def f():
        cf = _fc34_v(p, c, "cfo")
        with np.errstate(invalid="ignore"), warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            if y == "H":
                o = np.nanmean(np.stack([_fc34_v(p, c, q) for q in _FC34_BS]), axis=0)
                x = np.nanmean(np.stack([cf, o]), axis=0)
                return np.where(np.isfinite(_fc34_v(p, c, "N")), x, np.nan).astype(np.float32)
            xs = np.stack([cf, _fc34_v(p, c, "inv"), _fc34_v(p, c, "rec")])
            x = np.nanmean(xs, axis=0)
            return np.where(np.isfinite(xs).sum(axis=0) >= 2, x, np.nan).astype(np.float32)

    c.get(k, f)


@_fc34("__h2", f"The main at DECAY 2 (plateau of the short holds); {_B34}")
def fc34_h2(p, c):
    return _fc34_ev(p, c, h=2)


@_fc34("__z_h3", "__h3 with a winsorised z-score instead of rank", transform="z")
def fc34_z_h3(p, c):
    return _fc34_ev(p, c, h=3)


@_fc34("__z_h5", "__h5 with a winsorised z-score instead of rank", transform="z")
def fc34_z_h5(p, c):
    return _fc34_ev(p, c, h=5)


@_fc34("__z_h10", "__h10 with a winsorised z-score instead of rank", transform="z")
def fc34_z_h10(p, c):
    return _fc34_ev(p, c, h=10)


@_fc34("__half", "H = half the cash-flow component plus half the mean of the other available "
       f"components (names where N exists), {_R34}; DECAY 20; {_B34}")  # fmt: skip
def fc34_half(p, c):
    _fc34_mix(p, c, "H")
    return _fc34_ev(p, c, "H")


@_fc34("__half_h5", f"__half at DECAY 5; {_B34}")
def fc34_half_h5(p, c):
    _fc34_mix(p, c, "H")
    return _fc34_ev(p, c, "H", h=5)


@_fc34("__wc", "W = the mean of the cash-flow, inventory and receivables components (at least "
       f"2), {_R34}; DECAY 20; {_B34}")  # fmt: skip
def fc34_wc(p, c):
    _fc34_mix(p, c, "W")
    return _fc34_ev(p, c, "W")


@_fc34("__bs_h60", f"__bs (no cash flow) at DECAY 60; {_B34}")
def fc34_bs_h60(p, c):
    return _fc34_ev(p, c, "B", h=60)


@_fc34("__dr_h60", f"__dr (deferred revenue alone) at DECAY 60; {_B34}")
def fc34_dr_h60(p, c):
    return _fc34_ev(p, c, "dr", h=60)


@_fc34("__rec_h60", f"__rec (receivables alone) at DECAY 60; {_B34}")
def fc34_rec_h60(p, c):
    return _fc34_ev(p, c, "rec", h=60)


@_fc34("__cfo_h3", f"__cfo (the cash-flow component alone) at DECAY 3; {_B34}")
def fc34_cfo_h3(p, c):
    return _fc34_ev(p, c, "cfo", h=3)


@_fc34("__cfo_h5", f"__cfo (the cash-flow component alone) at DECAY 5; {_B34}")
def fc34_cfo_h5(p, c):
    return _fc34_ev(p, c, "cfo", h=5)


# --------------------------------------------------------------------------- FC34, third batch
# after the second (chosen after seeing FC34 results): the composite earns 1.72 at DECAY 2 and
# 1.39-1.56 with z at DECAY 3-10; the half-cash-flow weighting earns 1.61 at DECAY 5 (0.99 at
# 20); the cash-flow component alone 1.97 / 2.04 at DECAY 3 / 5; cash flow with the two
# working-capital components 1.07 at 20; the slow non-cash readings 0.30-0.53 at DECAY 60.
# The plateaus: z at DECAY 2, and the half weighting at DECAY 3 and 10 and with z at 5.


@_fc34("__z_h2", "__h2 with a winsorised z-score instead of rank", transform="z")
def fc34_z_h2(p, c):
    return _fc34_ev(p, c, h=2)


@_fc34("__half_h3", f"__half at DECAY 3; {_B34}")
def fc34_half_h3(p, c):
    _fc34_mix(p, c, "H")
    return _fc34_ev(p, c, "H", h=3)


@_fc34("__half_h10", f"__half at DECAY 10; {_B34}")
def fc34_half_h10(p, c):
    _fc34_mix(p, c, "H")
    return _fc34_ev(p, c, "H", h=10)


@_fc34("__half_z_h5", "__half_h5 with a winsorised z-score instead of rank", transform="z")
def fc34_half_z_h5(p, c):
    _fc34_mix(p, c, "H")
    return _fc34_ev(p, c, "H", h=5)


# =========================================================================== FC35 inventory_surprise_10q
# FC35 ``inventory_surprise_10q``: inventory rising faster than cost of sales means unsold
# goods, markdowns and lower production ahead; analysts miss it, and it is disclosed in the
# filing (Thomas and Zhang 2002; Kesavan and Mani 2013). Report:
# docs/alpha_research/reports/fu_changes/FC35.md.
#
# Per company x period end (rows where ``assets`` exists), dated at the quarter's own ``av``,
# the availability of its ``assets`` (t_Q, the 10-Q/10-K: D2). ``d = 365 x inventory /
# cogs_ttm`` (days of inventory); its standardised seasonal surprise ``SUR(d)`` (D4, the
# ``_fc34_change`` recipe: SD4 over the sd of its previous 8 values, at least 4, floored at 20%
# of their mean absolute value, clipped +-6; the factor 365 cancels). Where the cogs series has
# no SUR, the same on ``inventory / revenue_ttm`` (the catalogue's "else revenue_ttm"; each
# series is standardised on its own history, never mixed within one SD4). ``ia = inventory /
# assets`` of the same quarter. The G4 form ``gi = G4(inventory) - G4(revenue_q)`` (D3; last
# year's inventory, revenue and assets each public by ``av``). The same quarter's release
# surprises ``eps_sue`` / ``revenue_sue`` (joined on cik and period end, public by ``av``,
# clipped +-6 as FC34: their raw tails reach 1e13). ``gap`` = business days from t_R
# (revenue_q's availability, else net_income_q's, each only if public by ``av``: FC34's fixed
# rule) to ``av``. Every input counts only if it was public by ``av`` (decision 15), so no row
# moves later.
#
# Eligible names (catalogue): 2-digit SIC 20-39 or 50-59 on the panel (as last known at the
# session) and ``ia > 5%``. Score = -SUR(d), DECAY(score, h) = score x (1 - age / h) for age <
# h (h = 40 in the catalogue; age = sessions since ``av``, 0 = the first session the 10-Q is
# usable); other names neutral (gated); sessions with fewer than ``_FC35_N`` live names have no
# position (FC10's count rule).
#
# Look-back (decision 12): SUR reads 13 quarters back (its 8th lagged seasonal change compares
# q-8 with q-12) and the release surprises 12; they are blanked once the shown period end is
# too old (FC10's ``_fc10_lay`` rule). The G4 form reads 4 quarters back.

_FC35F: dict[str, pl.DataFrame] = {}
_FC35_H = 40  # DECAY(score, 40) of the catalogue
_FC35_N = 30  # count rule: at least this many live names on a session
_FC35_WIN = 63  # regression population: 10-Q usable within the last 63 sessions
_FC35_IA = 0.05  # inventory / assets above 5% (catalogue)
_FC35_ITEMS = ["assets", "inventory", "cogs_ttm", "revenue_ttm", "revenue_q", "net_income_q"]
_FC35_DEPTH = {"sur": 13, "src": 13, "esue": 13, "rsue": 13, "gi": 4, "ginv": 4, "grev": 4,
               "ia": 0, "gap": 0}  # fmt: skip


def _fc35_g4(x: pl.Expr, x4: pl.Expr, a4: pl.Expr) -> pl.Expr:
    """G4 (D3): ln(x / x[4]) when both are positive, else (x - x[4]) / max(|x[4]|, 0.01 x
    assets[4]); clipped to [-2, 2]."""
    den = pl.max_horizontal(x4.abs(), 0.01 * a4)
    g = pl.when((x > 0) & (x4 > 0)).then((x / x4).log()).otherwise((x - x4) / den)
    return pl.when(g.is_finite()).then(g.clip(-2, 2))


def _fc35_frame() -> pl.DataFrame:
    """Per (cik, end): ``av`` (t_Q), ``sur`` = SUR(inventory / cogs_ttm), else SUR(inventory /
    revenue_ttm) (``src`` 1 / 0), ``ia`` = inventory / assets, ``gi`` = G4(inventory) -
    G4(revenue_q), the release's ``esue`` / ``rsue`` (clipped +-6) and ``gap``; every input
    counted only if public by ``av``."""
    from veyra.research.alphas.dx import _fn_data as D

    if "f" in _FC35F:
        return _FC35F["f"]
    col = pl.col
    df = D.long_items(_FC35_ITEMS).filter(col("end") < col("avail"))
    w = None
    for it in _FC35_ITEMS:
        part = df.filter(col("item") == it).select(
            "cik", "end", col("value").alias(it), col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    w = w.sort("cik", "end")
    base = w.filter(col("assets").is_not_null() & col("assets__av").is_not_null())
    base = _fc8_dedup(base.with_columns(col("assets__av").alias("av")), "av")

    def ratio(num: str, den: str) -> pl.Expr:
        ok = _fc10_known(f"{num}__av", f"{den}__av") & (col(den) > 0) & (col(num) >= 0)
        return pl.when(ok).then(col(num) / col(den))

    # t_R: revenue_q's availability, else net_income_q's, each only if public by av (FC34)
    tr = (
        pl.when(_fc10_known("revenue_q__av")).then(col("revenue_q__av"))
        .when(_fc10_known("net_income_q__av")).then(col("net_income_q__av"))
        .otherwise(col("av"))
    )  # fmt: skip
    # G4 inputs: this quarter's inventory and revenue and last year's, each public by av
    g = D.lag_join(base.select("cik", "end", "av", "inventory", "inventory__av", "revenue_q",
                               "revenue_q__av", "assets", "assets__av"),
                   ["inventory", "revenue_q", "assets"], 4)  # fmt: skip
    kn = _fc10_known("inventory__av", "revenue_q__av", "inventory__av__l", "revenue_q__av__l",
                     "assets__av__l")  # fmt: skip
    gin = _fc35_g4(col("inventory"), col("inventory__l"), col("assets__l"))
    grv = _fc35_g4(col("revenue_q"), col("revenue_q__l"), col("assets__l"))
    okg = kn & (col("assets__l") > 0)
    g = g.select(
        "cik", "end",
        pl.when(okg).then(gin - grv).alias("gi"),
        pl.when(okg & (gin - grv).is_finite()).then(gin).alias("ginv"),
        pl.when(okg & (gin - grv).is_finite()).then(grv).alias("grev"),
    )  # fmt: skip
    r = base.select(
        "cik", "end", "av",
        ratio("inventory", "cogs_ttm").alias("y_c"),
        ratio("inventory", "revenue_ttm").alias("y_r"),
        ratio("inventory", "assets").alias("ia"),
        tr.alias("_tr"),
    )  # fmt: skip
    tr = r["_tr"].to_numpy().astype("datetime64[D]")
    av = r["av"].to_numpy().astype("datetime64[D]")
    gap = np.maximum(np.busday_count(tr, av), 0).astype(np.float64)
    r = r.with_columns(pl.Series("gap", gap)).drop("_tr")
    for k in ("c", "r"):
        r = r.join(_fc34_change(r, k), on=["cik", "end"], how="left")
    r = r.join(g, on=["cik", "end"], how="left")
    su = D.wide(["eps_sue", "revenue_sue"])
    r = r.join(su, on=["cik", "end"], how="left")
    sc, sr = col("d_c_sur"), col("d_r_sur")
    has_c = sc.is_not_null() & sc.is_finite()
    has_r = sr.is_not_null() & sr.is_finite()
    r = r.select(
        "cik", "end", "av", "gap", "ia", "gi", "ginv", "grev",
        pl.when(has_c).then(sc).when(has_r).then(sr).alias("sur"),
        pl.when(has_c).then(1.0).when(has_r).then(0.0).alias("src"),
        pl.when(col("eps_sue__av") <= col("av")).then(col("eps_sue").clip(-6, 6)).alias("esue"),
        pl.when(col("revenue_sue__av") <= col("av"))
        .then(col("revenue_sue").clip(-6, 6)).alias("rsue"),
    )  # fmt: skip
    _FC35F["f"] = r.sort("cik", "end")
    return _FC35F["f"]


def _fc35_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of FC35 frame column ``q`` on the panel, dated at the quarter's ``av`` (a
    NaN hides older quarters); blanked where the oldest period end read would be more than 4
    years old."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc35_frame().select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                              pl.col("av").alias("avail"))  # fmt: skip
    v, s = D.lay(p, df)
    room = _FC10_CAP_DAYS - (_FC35_DEPTH.get(q, 13) * 91.31 + 20)
    if room < 500:  # the panel rule drops periods ended more than 500 days earlier
        e, _ = D.lay(p, df.with_columns(pl.col("end").cast(pl.Int32).cast(pl.Float64).alias("x")))
        today = p.dates.astype("datetime64[D]").astype(np.int64)[:, None]
        with np.errstate(invalid="ignore"):
            v = np.where(today - e <= room, v, np.nan)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc35_v(p, c: Ctx, q: str) -> np.ndarray:
    """``_fc35_lay`` values cached in the context (``r2fc35_v_<q>``; the age, the same for
    every column of the frame, as ``r2fc35_age``)."""
    k = f"r2fc35_v_{q}"
    if k not in c.cached_keys():
        v, a = _fc35_lay(p, q)
        c.get(k, lambda: v)
        if "r2fc35_age" not in c.cached_keys():
            c.get("r2fc35_age", lambda: a)
    return c.get(k, lambda: None)


def _fc35_age(p, c: Ctx) -> np.ndarray:
    """Sessions since the shown quarter's 10-Q became usable."""
    if "r2fc35_age" not in c.cached_keys():
        _fc35_v(p, c, "sur")
    return c.get("r2fc35_age", lambda: None)


_FC35_SECT = {  # 2-digit SIC sets on the panel
    "cat": lambda s: ((s >= 20) & (s <= 39)) | ((s >= 50) & (s <= 59)),  # the catalogue's
    "ret": lambda s: (s >= 52) & (s <= 59),  # retail (FC35 d)
    "non": lambda s: ((s >= 20) & (s <= 39)) | ((s >= 50) & (s <= 51)),  # the catalogue's, ex retail
    "all": lambda s: np.ones(s.shape, dtype=bool),  # no filter
}  # fmt: skip


def _fc35_elig(p, c: Ctx, sect: str = "cat", ia: bool = True) -> np.ndarray:
    """Eligible names: 2-digit SIC in the set ``sect`` (as last known at the session) and,
    with ``ia``, inventory / assets of the shown quarter above 5%."""

    def f():
        m = _FC35_SECT[sect](c.sic.astype(np.int16))
        if ia:
            with np.errstate(invalid="ignore"):
                m = m & (_fc35_v(p, c, "ia") > _FC35_IA)
        return m

    return c.get(f"r2fc35_elig_{sect}_{int(ia)}", f)


def _fc35_x(p, c: Ctx, k: str) -> np.ndarray:
    """The raw score, signed so that high = expected to outperform: "s" -SUR(d) (the main),
    "b" -max(SUR(d), 0) (builds only, FC35 e), "u" -min(SUR(d), 0) (cuts only, the other side
    of the inverted U), "g" -(G4(inventory) - G4(revenue_q)) (FC35 c), "gn" -G4(inventory) and
    "gr" +G4(revenue_q) (its two parts, on the same rows)."""

    def f():
        if k in ("g", "gn", "gr"):
            q, sg = {"g": ("gi", -1), "gn": ("ginv", -1), "gr": ("grev", 1)}[k]
            return sg * _fc35_v(p, c, q)
        s = _fc35_v(p, c, "sur")
        if k == "b":
            return -np.fmax(s, 0) + 0 * s
        if k == "u":
            return -np.fmin(s, 0) + 0 * s
        return -s

    return c.get(f"r2fc35_x_{k}", lambda: f().astype(np.float32))


def _fc35_resid(p, c: Ctx, y: str = "s", xs: tuple[str, ...] = ("esue", "rsue"),
                sect: str = "cat") -> np.ndarray:  # fmt: skip
    """Per session, over eligible universe names whose 10-Q became usable in the last 63
    sessions with y and every x finite (at least 30): y minus its OLS fit on xs (with an
    intercept); NaN elsewhere."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        a = _fc35_age(p, c)
        Y = _fc35_x(p, c, y)
        X = [_fc35_v(p, c, k) for k in xs]
        with np.errstate(invalid="ignore"):
            pop = c.univ & (a < _FC35_WIN) & np.isfinite(Y) & _fc35_elig(p, c, sect)
        for x in X:
            pop &= np.isfinite(x)
        r = D.cs_resid_multi(Y.astype(np.float64), [x.astype(np.float64) for x in X], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc35_r_{y}_{'_'.join(xs)}_{sect}", f)


def _fc35_ev(p, c: Ctx, x: np.ndarray, h: int | None = _FC35_H, sect: str = "cat",
             ia: bool = True, mask: np.ndarray | None = None, n: int = _FC35_N) -> np.ndarray:  # fmt: skip
    """The FC35 book: DECAY(x, h) from the 10-Q (``h=None``: the state, held until the next
    quarter), on eligible names (``sect``, ``ia``) and ``mask`` (others neutral), on sessions
    with at least ``n`` live names (NaN otherwise)."""
    a = _fc35_age(p, c)
    with np.errstate(invalid="ignore"):
        z = x if h is None else np.where(a < h, x * (1 - a / np.float32(h)), np.nan)
        z = np.where(_fc35_elig(p, c, sect, ia), z, np.nan)
        if mask is not None:
            z = np.where(mask, z, np.nan)
    return _fc10_min_n(c, z.astype(np.float32), n)


def _fc35(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc35_inventory_surprise_10q{name}", FAMILY, "FC35", desc, horizon="1m", **kw)


_S35 = ("-SUR(d), d = 365 x inventory / cogs_ttm (else inventory / revenue_ttm), the seasonal "
        "surprise standardised by its previous 8 values, public by the 10-Q")  # fmt: skip
_E35 = "SIC 20-39 or 50-59 and inventory / assets > 5%"
_B35 = "other names neutral; no position on sessions with fewer than 30 live names"


# --------------------------------------------------------------------------- FC35, first batch
# planned before any result: the catalogue's main (a) and variants (b) state, (c) the G4 form,
# (d) retail only, (e) builds only; the other side of the inverted U (cuts only) and the
# non-retail rest as contrasts; DECAY 5 and 3 (added from FC31-FC34, where the 10-Q's
# information was priced within about 1-5 sessions and the shortest holds held up best on cf,
# not from any FC35 result); the score residualised on the release's surprises (what the
# filing adds); the z transform; the prediction's split on revenue_sue and the doubt test
# (builds with revenue_sue > 0 against <= 0); no SIC / inventory filter (what the filter does
# to breadth and signal).


@_fc35("", f"{_S35}; {_E35}; DECAY 40 from the 10-Q; {_B35} (FC35 a)")
def fc35_main(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"))


@_fc35("__state", f"{_S35}; {_E35}; held until the next quarter replaces it (state); {_B35} "
       "(FC35 b)")  # fmt: skip
def fc35_state(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=None)


@_fc35("__g4", "-(G4(inventory) - G4(revenue_q)), last year's values public by the 10-Q; "
       f"{_E35}; DECAY 40; {_B35} (FC35 c)")  # fmt: skip
def fc35_g4(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "g"))


@_fc35("__retail", f"The main in retail only (SIC 52-59, inventory / assets > 5%); {_B35} (FC35 "
       "d)")  # fmt: skip
def fc35_retail(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), sect="ret")


@_fc35("__nonret", "The main outside retail (SIC 20-39 or 50-51, inventory / assets > 5%): the "
       f"contrast to __retail; {_B35}")  # fmt: skip
def fc35_nonret(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), sect="non")


@_fc35("__builds", f"Builds only: -max(SUR(d), 0), 0 for the other eligible names; {_E35}; "
       f"DECAY 40; {_B35} (FC35 e)")  # fmt: skip
def fc35_builds(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "b"))


@_fc35("__builds_z", "__builds with a winsorised z-score (sizes the bet by the build)",
       transform="z")  # fmt: skip
def fc35_builds_z(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "b"))


@_fc35("__cuts_z", "Cuts only: -min(SUR(d), 0), 0 for the other eligible names (the other side "
       f"of the inverted U); {_E35}; DECAY 40; winsorised z; {_B35}", transform="z")  # fmt: skip
def fc35_cuts_z(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "u"))


@_fc35("__h5", "The main at DECAY 5 (from FC31-FC34: the 10-Q's news is priced within 1-5 "
       f"sessions); {_B35}")  # fmt: skip
def fc35_h5(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=5)


@_fc35("__h3", f"The main at DECAY 3 (from FC31-FC34, as __h5); {_B35}")
def fc35_h3(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=3)


@_fc35("__sue", "-SUR(d) residualised each session (OLS) on the release's eps_sue and "
       "revenue_sue (clipped +-6) over eligible names whose 10-Q became usable in the last 63 "
       f"sessions; DECAY 40; {_B35}")  # fmt: skip
def fc35_sue(p, c):
    return _fc35_ev(p, c, _fc35_resid(p, c))


@_fc35("__z", "The main, winsorised z-score instead of rank", transform="z")
def fc35_z(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"))


@_fc35("__rneg", "The main where the release's revenue_sue <= 0 (prediction: stronger); "
       f"{_B35}")  # fmt: skip
def fc35_rneg(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), mask=_fc35_v(p, c, "rsue") <= 0)


@_fc35("__rpos", f"The main where the release's revenue_sue > 0; {_B35}")
def fc35_rpos(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), mask=_fc35_v(p, c, "rsue") > 0)


@_fc35("__builds_rpos_z", "Doubt test: __builds_z where revenue_sue > 0 (builds alongside "
       f"growing revenue); {_B35}", transform="z")  # fmt: skip
def fc35_builds_rpos_z(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "b"), mask=_fc35_v(p, c, "rsue") > 0)


@_fc35("__builds_rneg_z", "Doubt test: __builds_z where revenue_sue <= 0 (builds with weak "
       f"revenue); {_B35}", transform="z")  # fmt: skip
def fc35_builds_rneg_z(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "b"), mask=_fc35_v(p, c, "rsue") <= 0)


@_fc35("__all", "The main without the SIC or inventory / assets filter (every name with the "
       f"ratio); DECAY 40; {_B35}")  # fmt: skip
def fc35_all(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), sect="all", ia=False)


# --------------------------------------------------------------------------- FC35, second batch
# after the first batch and the event study (all chosen after seeing FC35 results): the
# catalogue's main earns 0.44 at DECAY 40, DECAY 3 / 5 only 0.31 / 0.28 (unlike FC31-FC34,
# the inventory news is not priced in a few sessions), the state 0.33, the G4 form 0.36 (IC t
# 3.7). From the 10-Q, -SUR(d) drifts 7 bp by +3, 12 by +20 and 31 by +60 (t 2.2); a
# Fama-MacBeth over +1..+60 gives 102 bp (t 4.9), 105 bp (t 3.0) beside the release surprises
# and FC34's cash-flow component; a third of the drift comes between +40 and +60, around the
# next quarter's release (the gap >= 2 events gain 48 bp by +60, nearly all after +20). The
# G4 form takes over from -SUR(d) at +60 when both are in the regression. So: DECAY 60 and a
# flat 60-session hold; -SUR(d) held only over the next quarter's pre-release window (from 20
# or 10 sessions before the expected release to the session after it: Thomas and Zhang's
# channel is the next quarter's earnings); the residualised and G4 forms at DECAY 60; their
# rank mean; the z transform at DECAY 60; and the SIC filter without the inventory / assets
# floor (breadth).


def _fc35_pre(p, c: Ctx, w: int) -> np.ndarray:
    """True from ``w`` sessions before the next expected release (a release one year earlier
    + 364 days, SEC 8-K or Benzinga) through the session after the actual release (FS90's
    ``premium_panel`` window)."""
    from veyra.research.alphas.dx import _ev_earn as EE
    from veyra.research.alphas.rx import _event_build as EB

    return c.get(f"r2fc35_prem{w}", lambda: EE.premium_panel(p, EB.ea_any(c), w)) > 0


def _fc35_mix(p, c: Ctx) -> np.ndarray:
    """The mean of the centred ranks of -SUR(d) and -(G4(inventory) - G4(revenue_q)) over the
    eligible universe names showing both (NaN elsewhere)."""

    def f():
        s, g = _fc35_x(p, c, "s"), _fc35_x(p, c, "g")
        m = c.univ & _fc35_elig(p, c) & np.isfinite(s) & np.isfinite(g)
        return (0.5 * (ops.cs_rank(s, m) + ops.cs_rank(g, m))).astype(np.float32)

    return c.get("r2fc35_x_mix", f)


@_fc35("__h60", f"The main at DECAY 60; {_B35}")
def fc35_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=60)


@_fc35("__hold60", f"{_S35}; {_E35}; held flat 60 sessions from the 10-Q; {_B35}")
def fc35_hold60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=None, mask=_fc35_age(p, c) < 60)


@_fc35("__pre20", f"{_S35} of the latest 10-Q; {_E35}; held from 20 sessions before the next "
       "expected release through the session after it (the next quarter's earnings channel); "
       f"{_B35}")  # fmt: skip
def fc35_pre20(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=None, mask=_fc35_pre(p, c, 20))


@_fc35("__pre10", f"__pre20 with the window from 10 sessions before the expected release; {_B35}")
def fc35_pre10(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=None, mask=_fc35_pre(p, c, 10))


@_fc35("__sue_h60", f"__sue (residualised on eps_sue and revenue_sue) at DECAY 60; {_B35}")
def fc35_sue_h60(p, c):
    return _fc35_ev(p, c, _fc35_resid(p, c), h=60)


@_fc35("__g4_h60", f"__g4 (the G4 form) at DECAY 60; {_B35}")
def fc35_g4_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "g"), h=60)


@_fc35("__mix_h60", "The mean of the centred ranks of -SUR(d) and -(G4(inventory) - "
       f"G4(revenue_q)) over eligible names with both; {_E35}; DECAY 60; {_B35}")  # fmt: skip
def fc35_mix_h60(p, c):
    return _fc35_ev(p, c, _fc35_mix(p, c), h=60)


@_fc35("__z_h60", "__h60 with a winsorised z-score instead of rank", transform="z")
def fc35_z_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), h=60)


@_fc35("__noia", "The main in SIC 20-39 or 50-59 without the inventory / assets floor (every "
       f"name with the ratio); DECAY 40; {_B35}")  # fmt: skip
def fc35_noia(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "s"), ia=False)


# --------------------------------------------------------------------------- FC35, third batch
# after the second (chosen after seeing FC35 results): DECAY 60 lifts every form (-SUR(d) 0.53,
# residualised 0.65, G4 form 0.72 with IC t 4.8, rank mean 0.58; flat 60-session hold 0.51);
# the pre-release windows lose (-0.14, -0.52), so the drift is not the next release's
# reaction alone; without the inventory / assets floor 0.30. The G4 form reacts on day -1 (30
# bp) as well as day 0: its revenue part is public at the release. So: its two parts alone
# (is it inventory or revenue growth?), the G4 form residualised on the release's surprises,
# its plateau over the hold (flat 60, DECAY 90; the next 10-Q replaces the quarter at about
# 63 sessions either way), the z transform, and without the SIC / inventory filter (breadth).


@_fc35("__g4inv_h60", "-G4(inventory) alone (rows of the G4 form); "
       f"{_E35}; DECAY 60; {_B35}")  # fmt: skip
def fc35_g4inv_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "gn"), h=60)


@_fc35("__g4rev_h60", "Control: +G4(revenue_q) alone (revenue growth, public at the release; rows "
       f"of the G4 form); {_E35}; DECAY 60 from the 10-Q; {_B35}")  # fmt: skip
def fc35_g4rev_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "gr"), h=60)


@_fc35("__g4_sue_h60", "-(G4(inventory) - G4(revenue_q)) residualised each session (OLS) on "
       "eps_sue and revenue_sue (clipped +-6) over eligible names whose 10-Q became usable in the "
       f"last 63 sessions; DECAY 60; {_B35}")  # fmt: skip
def fc35_g4_sue_h60(p, c):
    return _fc35_ev(p, c, _fc35_resid(p, c, "g"), h=60)


@_fc35("__g4_z_h60", "__g4_h60 with a winsorised z-score instead of rank", transform="z")
def fc35_g4_z_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "g"), h=60)


@_fc35("__g4_hold60", f"__g4 held flat 60 sessions from the 10-Q; {_B35}")
def fc35_g4_hold60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "g"), h=None, mask=_fc35_age(p, c) < 60)


@_fc35("__g4_h90", f"__g4 at DECAY 90 (plateau; the next 10-Q replaces the quarter); {_B35}")
def fc35_g4_h90(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "g"), h=90)


@_fc35("__g4_all_h60", "__g4_h60 without the SIC or inventory / assets filter (every name with "
       f"the G4 form); {_B35}")  # fmt: skip
def fc35_g4_all_h60(p, c):
    return _fc35_ev(p, c, _fc35_x(p, c, "g"), h=60, sect="all", ia=False)


# =========================================================================== FC63 asset_growth_by_funding
# FC63 ``asset_growth_by_funding``: plain asset growth did nothing in the old test; the anomaly
# is about over-investment financed from outside. Growth paid for with new debt and equity is
# the bad kind; growth paid for with retained operating cash is not (Cooper, Gulen and Schill
# 2008; Bradshaw, Richardson and Sloan 2006). Report:
# docs/alpha_research/reports/fu_changes/FC63.md.
#
# Per company x period end (rows where ``assets`` exists), dated at the quarter's own ``av``,
# the availability of its ``assets`` (t_Q, the 10-Q/10-K: D2); near-duplicate period ends keep
# the first published (``_fc8_dedup``). Every other input counts only if it was public by
# ``av`` (decision 15): the quarter's balance-sheet and TTM flow items, and last year's
# (``lag_join``, 4 quarters, 20-day rule) assets, lease liability and debt. Missing flow items
# and missing debt items are 0 (catalogue); ``net_income_ttm`` is required.
#
# ``AX = assets - L`` (D5), with ``L`` = ``op_lease_liab``. The lease liability is tagged in
# about 85% of 10-K quarters from 2019 but in only about 55% of 10-Q quarters, so a quarter
# without the tag takes the firm's latest lease liability of a period ending up to 300 days
# earlier (so a third quarter reaches the 10-K), if public by ``av`` (else 0). Last year's ``L`` is the same at q-4 (0 before ASC 842
# by construction). ``dA = SD4(AX) / AX[4]``; ``xd = SD4(lt_debt + debt_current) / AX[4]``;
# ``xe = (equity_issued_ttm + option_proceeds_ttm - buyback_ttm) / AX[4]``; ``ext = xd + xe``;
# ``ret = (net_income_ttm - dividends_paid_ttm - buyback_ttm) / AX[4]``; score ``s = ret -
# ext`` (the buyback cancels: s = (net income - dividends - SD4(debt) - equity issued - option
# proceeds) / AX[4]). ``cg = max(capex_ttm - cfo_ttm, 0) / AX[4]`` (FC63 e). The raw-assets
# form (``dAr``, ``sr``: the same over ``assets[4]`` without the lease adjustment) is NaN where
# the comparison straddles 2019-01-01 or the firm's lease liability appears between q-4 and q
# (D7's ASC 842 guard). Ratios are clipped before any transform or regression: dA [-1, 3],
# every flow ratio and s [-2, 2]. Added in batch 2: ``ni = net_income_ttm / AX[4]`` (profitable
# growers) and ``rc = (cfo_ttm - dividends_paid_ttm - buyback_ttm) / AX[4]`` (retained operating
# cash, the thesis's own wording, in place of net income).
#
# Book: a state signal, carried daily from the latest 10-Q (until the next quarter replaces
# it; the panel rule drops quarters ended more than 500 days earlier); growers only (``dA >
# 0.05`` in the catalogue), other names neutral (gated); sessions with fewer than 30 live
# names have no position (never binding here).
#
# Look-back (decision 12): last year's balance sheet and TTM flows (q-3 ... q), 4 quarters.

_FC63F: dict[str, pl.DataFrame] = {}
_FC63_N = 30  # count rule: at least this many live names on a session
_FC63_ITEMS = ["assets", "op_lease_liab", "lt_debt", "debt_current", "equity_issued_ttm",
               "option_proceeds_ttm", "buyback_ttm", "dividends_paid_ttm", "net_income_ttm",
               "capex_ttm", "cfo_ttm", "debt_issued_ttm", "debt_repaid_ttm"]  # fmt: skip
_FC63_BS = ["assets", "op_lease_liab", "lt_debt", "debt_current"]
_FC63_LEASE_DAYS = 300  # a missing lease liability takes the latest one this many days back
_FC63_Q = ("s", "dA", "ext", "xd", "xe", "ret", "cg", "sf", "dAr", "sr", "lr", "ni", "rc")


def _fc63_lease(r: pl.DataFrame, lw: pl.DataFrame, end: str, out: str) -> pl.DataFrame:
    """Adds ``out``: the firm's lease liability of the latest period ending in (``end`` - 300
    days, ``end``] among those public by the row's ``av`` (else null)."""
    col = pl.col
    k = r.select("cik", "end", "av", col(end).alias("_e")).filter(col("_e").is_not_null())
    k = k.join(lw, on="cik", how="inner").filter(
        (col("_le") <= col("_e")) & (col("_le") > col("_e") - pl.duration(days=_FC63_LEASE_DAYS))
        & (col("_lav") <= col("av"))
    )  # fmt: skip
    k = k.group_by("cik", "end").agg(col("_lv").sort_by("_le").last().alias(out))
    return r.join(k, on=["cik", "end"], how="left")


def _fc63_frame() -> pl.DataFrame:
    """Per (cik, end): ``av`` (t_Q) and the FC63 ratios (see the section comment), every input
    counted only if public by ``av``."""
    from veyra.research.alphas.dx import _fn_data as D

    if "f" in _FC63F:
        return _FC63F["f"]
    col = pl.col
    df = D.long_items(_FC63_ITEMS).filter(col("end") < col("avail"))
    w = None
    for it in _FC63_ITEMS:
        part = df.filter(col("item") == it).select(
            "cik", "end", col("value").alias(it), col("avail").alias(f"{it}__av")
        )
        w = part if w is None else w.join(part, on=["cik", "end"], how="full", coalesce=True)
    w = w.sort("cik", "end")
    base = w.filter(col("assets").is_not_null() & col("assets__av").is_not_null())
    base = _fc8_dedup(base.with_columns(col("assets__av").alias("av")), "av")
    g = D.lag_join(base, _FC63_BS, 4)

    def k(c: str, lag: bool = False) -> pl.Expr:  # the value if public by av, else null
        a, x = (f"{c}__av__l", f"{c}__l") if lag else (f"{c}__av", c)
        return pl.when(_fc10_known(a)).then(col(x))

    g = g.select(
        "cik", "end", "av", "end_l",
        *[k(c).alias(f"k_{c}") for c in _FC63_ITEMS],
        *[k(c, True).alias(f"k4_{c}") for c in _FC63_BS],
    )  # fmt: skip
    # lease liability: the quarter's own, else the latest of a period up to 300 days earlier
    lw = df.filter(col("item") == "op_lease_liab").select(
        "cik", col("end").alias("_le"), col("value").alias("_lv"), col("avail").alias("_lav")
    )
    g = _fc63_lease(g, lw, "end", "_L")
    g = _fc63_lease(g, lw, "end_l", "_L4")
    L = pl.coalesce(col("k_op_lease_liab"), col("_L"))
    L4 = pl.coalesce(col("k4_op_lease_liab"), col("_L4"))
    g = g.with_columns(
        (col("k_assets") - L.fill_null(0)).alias("AX"),
        (col("k4_assets") - L4.fill_null(0)).alias("AX4"),
        (col("k_lt_debt").fill_null(0) + col("k_debt_current").fill_null(0)).alias("_D"),
        (col("k4_lt_debt").fill_null(0) + col("k4_debt_current").fill_null(0)).alias("_D4"),
        (L.is_not_null() != L4.is_not_null()).alias("_lsw"),  # lease liability appears / goes
    )  # fmt: skip
    z = lambda c: col(f"k_{c}").fill_null(0)  # noqa: E731  missing flow items 0
    eq = z("equity_issued_ttm") + z("option_proceeds_ttm") - z("buyback_ttm")
    ret = col("k_net_income_ttm") - z("dividends_paid_ttm") - z("buyback_ttm")
    dfl = pl.when(col("k_debt_issued_ttm").is_not_null() | col("k_debt_repaid_ttm").is_not_null())
    dflow = dfl.then(z("debt_issued_ttm") - z("debt_repaid_ttm")).otherwise(col("_D") - col("_D4"))
    ok = (col("AX4") > 0) & col("k_assets").is_not_null() & col("k4_assets").is_not_null()
    okr = ok & col("k_net_income_ttm").is_not_null()
    a4, ar4 = col("AX4"), col("k4_assets")
    straddle = (col("end_l") < pl.date(2019, 1, 1)) & (col("end") >= pl.date(2019, 1, 1))
    okraw = okr & (ar4 > 0) & ~straddle & ~col("_lsw")

    def cl(e: pl.Expr, lo: float = -2.0, hi: float = 2.0) -> pl.Expr:
        return pl.when(e.is_finite()).then(e.clip(lo, hi))

    f = g.select(
        "cik", "end", "av",
        pl.when(ok).then(cl((col("AX") - a4) / a4, -1, 3)).alias("dA"),
        pl.when(okr).then(cl((ret - (col("_D") - col("_D4")) - eq) / a4)).alias("s"),
        pl.when(okr).then(cl(((col("_D") - col("_D4")) + eq) / a4)).alias("ext"),
        pl.when(okr).then(cl((col("_D") - col("_D4")) / a4)).alias("xd"),
        pl.when(okr).then(cl(eq / a4)).alias("xe"),
        pl.when(okr).then(cl(ret / a4)).alias("ret"),
        pl.when(okr).then(cl((ret - dflow - eq) / a4)).alias("sf"),
        pl.when(ok & col("k_cfo_ttm").is_not_null())
        .then(cl((z("capex_ttm") - col("k_cfo_ttm")).clip(lower_bound=0) / a4)).alias("cg"),
        pl.when(okraw).then(cl((col("k_assets") - ar4) / ar4, -1, 3)).alias("dAr"),
        pl.when(okraw).then(cl((ret - (col("_D") - col("_D4")) - eq) / ar4)).alias("sr"),
        pl.when(ok).then(L.fill_null(0) / a4).alias("lr"),
        pl.when(okr).then(cl(col("k_net_income_ttm") / a4)).alias("ni"),
        pl.when(ok & col("k_cfo_ttm").is_not_null())
        .then(cl((col("k_cfo_ttm") - z("dividends_paid_ttm") - z("buyback_ttm")) / a4)).alias("rc"),
    )  # fmt: skip
    _FC63F["f"] = f.sort("cik", "end")
    return _FC63F["f"]


def _fc63_lay(p, q: str) -> tuple[np.ndarray, np.ndarray]:
    """(values, age) of FC63 frame column ``q`` on the panel, dated at the quarter's ``av`` (a
    NaN hides older quarters). The oldest period read is q-4, inside the 500-day panel rule's
    room, so no extra blanking is needed."""
    from veyra.research.alphas.dx import _fn_data as D

    df = _fc63_frame().select("cik", "end", pl.col(q).cast(pl.Float64).alias("x"),
                              pl.col("av").alias("avail"))  # fmt: skip
    v, s = D.lay(p, df)
    return v.astype(np.float32), D.age(s).astype(np.float32)


def _fc63_v(p, c: Ctx, q: str) -> np.ndarray:
    """``_fc63_lay`` values cached in the context (``r2fc63_v_<q>``; the age, the same for
    every column of the frame, as ``r2fc63_age``)."""
    k = f"r2fc63_v_{q}"
    if k not in c.cached_keys():
        v, a = _fc63_lay(p, q)
        c.get(k, lambda: v)
        if "r2fc63_age" not in c.cached_keys():
            c.get("r2fc63_age", lambda: a)
    return c.get(k, lambda: None)


_FC63_GATE = {  # growers (and other subsets), on the shown quarter
    "g05": ("dA", 0.05), "g0": ("dA", 0.0), "g10": ("dA", 0.10), "g20": ("dA", 0.20),
    "e05": ("ext", 0.05), "r05": ("dAr", 0.05),
}  # fmt: skip


def _fc63_gate(p, c: Ctx, gate: str | None) -> np.ndarray | None:
    """Names in the subset ``gate`` (``_FC63_GATE``: column above threshold); None = all."""
    if gate is None:
        return None
    q, th = _FC63_GATE[gate]

    def f():
        with np.errstate(invalid="ignore"):
            return _fc63_v(p, c, q) > th

    return c.get(f"r2fc63_gate_{gate}", f)


def _fc63_x(p, c: Ctx, k: str) -> np.ndarray:
    """The raw score, signed so that high = expected to outperform: "s" ret - ext (the main),
    "ext" -ext, "xd" -SD4(debt) / AX[4], "xe" -(equity issued + option proceeds - buyback) /
    AX[4], "ret" +ret, "dA" -dA, "cg" -max(capex - cfo, 0) / AX[4], "sf" ret - ext with debt
    flows where tagged, "sr" the main on raw assets (ASC 842 guard), "sh" -ext / dA (the share
    of the growth paid from outside, clipped +-3)."""

    def f():
        if k == "sh":
            with np.errstate(invalid="ignore", divide="ignore"):
                return -np.clip(_fc63_v(p, c, "ext") / _fc63_v(p, c, "dA"), -3, 3)
        sg = -1.0 if k in ("ext", "xd", "xe", "dA", "cg") else 1.0
        return sg * _fc63_v(p, c, k)

    return c.get(f"r2fc63_x_{k}", lambda: f().astype(np.float32))


def _fc63_resid(p, c: Ctx, y: str = "s", xs: tuple[str, ...] = ("dA",),
                gate: str | None = "g05") -> np.ndarray:  # fmt: skip
    """Per session, over universe names in ``gate`` with y and every x finite (at least 30):
    y minus its OLS fit on the frame columns xs (with an intercept); NaN elsewhere."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        Y = _fc63_x(p, c, y)
        X = [_fc63_v(p, c, k) for k in xs]
        pop = c.univ & np.isfinite(Y)
        g = _fc63_gate(p, c, gate)
        if g is not None:
            pop &= g
        for x in X:
            pop &= np.isfinite(x)
        r = D.cs_resid_multi(Y.astype(np.float64), [x.astype(np.float64) for x in X], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc63_r_{y}_{'_'.join(xs)}_{gate}", f)


def _fc63_ev(p, c: Ctx, x: np.ndarray, gate: str | None = "g05", n: int = _FC63_N) -> np.ndarray:
    """The FC63 book: the state score x of the latest quarter on names in ``gate`` (others
    neutral), on sessions with at least ``n`` live names (NaN otherwise)."""
    g = _fc63_gate(p, c, gate)
    z = x if g is None else np.where(g, x, np.nan)
    return _fc10_min_n(c, z.astype(np.float32), n)


def _fc63(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc63_asset_growth_by_funding{name}", FAMILY, "FC63", desc, horizon="3-12m",
                 **kw)  # fmt: skip


_S63 = ("ret - ext over AX[4] (AX = assets - op lease liability): ret = net income - dividends - "
        "buyback (TTM), ext = SD4(lt_debt + debt_current) + equity issued + option proceeds - "
        "buyback (TTM); public by the 10-Q")  # fmt: skip
_G63 = "growers only (SD4(AX) / AX[4] > 0.05)"
_B63 = "state of the latest 10-Q; other names neutral; no position with fewer than 30 live names"


# --------------------------------------------------------------------------- FC63, first batch
# planned before any result: the catalogue's main (a) and variants (b) -ext alone, (c) its debt
# and equity parts, (d) -dA among externally funded firms, (e) capex beyond internal funds; the
# z transform; the main residualised on dA among growers (the funding mix at equal growth: the
# brief's question); the share of the growth paid from outside (-ext / dA); +ret alone (the
# self-funded side); the growth gate's plateau (dA > 0 / 0.10 / 0.20) and no gate; plain asset
# growth (-dA, all names) as the control; market + style neutralisation (funding mix differs
# strongly by industry); the raw-assets form with the ASC 842 guard (is the lease adjustment
# needed?); and debt flows in place of the balance-sheet change where tagged.


@_fc63("", f"{_S63}; {_G63}; {_B63} (FC63 a)")
def fc63_main(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"))


@_fc63("__z", "The main with a winsorised z-score instead of rank", transform="z")
def fc63_z(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"))


@_fc63("__ext", f"-ext alone (external funding over AX[4]); {_G63}; {_B63} (FC63 b)")
def fc63_ext(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "ext"))


@_fc63("__debt", f"-SD4(lt_debt + debt_current) / AX[4] (the debt part of ext); {_G63}; {_B63} "
       "(FC63 c)")  # fmt: skip
def fc63_debt(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "xd"))


@_fc63("__eq", "-(equity issued + option proceeds - buyback) / AX[4] (the equity part of ext); "
       f"{_G63}; {_B63} (FC63 c)")  # fmt: skip
def fc63_eq(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "xe"))


@_fc63("__dg", f"-dA among externally funded firms (ext > 0.05); {_B63} (FC63 d)")
def fc63_dg(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "dA"), gate="e05")


@_fc63("__cgap", "-max(capex_ttm - cfo_ttm, 0) / AX[4] (capex beyond internal funds), every name "
       f"with cfo_ttm; {_B63} (FC63 e)", gated=False)  # fmt: skip
def fc63_cgap(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "cg"), gate=None)


@_fc63("__cgap_z", "__cgap with a winsorised z-score (sizes the bet by the gap)", transform="z",
       gated=False)  # fmt: skip
def fc63_cgap_z(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "cg"), gate=None)


@_fc63("__xda", "The main residualised each session (OLS) on dA (clipped [-1, 3]) over growers: "
       f"the funding mix at equal growth; {_B63}")  # fmt: skip
def fc63_xda(p, c):
    return _fc63_ev(p, c, _fc63_resid(p, c))


@_fc63("__share", f"-ext / dA (the share of the growth paid from outside, clipped +-3); {_G63}; "
       f"{_B63}")  # fmt: skip
def fc63_share(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "sh"))


@_fc63("__ret", f"+ret alone (retained funds over AX[4]); {_G63}; {_B63}")
def fc63_ret(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "ret"))


@_fc63("__g0", f"The main among firms with dA > 0 (gate plateau); {_B63}")
def fc63_g0(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"), gate="g0")


@_fc63("__g10", f"The main among firms with dA > 0.10 (gate plateau); {_B63}")
def fc63_g10(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"), gate="g10")


@_fc63("__g20", f"The main among firms with dA > 0.20 (gate plateau); {_B63}")
def fc63_g20(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"), gate="g20")


@_fc63("__all", f"ret - ext for every name, no growth gate; {_B63}", gated=False)
def fc63_all(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"), gate=None)


@_fc63("__ctrl_ag", "Control: plain asset growth, -SD4(AX) / AX[4], every name, at the 10-Q; "
       f"{_B63}", gated=False)  # fmt: skip
def fc63_ctrl_ag(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "dA"), gate=None)


@_fc63("__ms", "The main neutralised to market + style instead of industry (funding mix differs "
       "by industry)", neutral="market+style")  # fmt: skip
def fc63_ms(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"))


@_fc63("__raw", "The main on raw assets (no lease adjustment), NaN where the comparison straddles "
       "2019-01-01 or the lease liability appears (ASC 842 guard); growers on raw assets; "
       f"{_B63}")  # fmt: skip
def fc63_raw(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "sr"), gate="r05")


@_fc63("__flow", "The main with debt flows (debt issued - repaid, TTM) in place of SD4(debt) "
       f"where either is tagged; {_G63}; {_B63}")  # fmt: skip
def fc63_flow(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "sf"))


# --------------------------------------------------------------------------- FC63, second batch
# after the first batch and the portfolio sorts (all chosen after seeing FC63 results): every
# reading is flat on styled h0 (catalogue main -0.09, z 0.14, -ext -0.03, debt 0.10, equity
# -0.07, residualised on dA 0.16, capex gap 0.47 / z 0.22; plain asset growth -0.22), while
# the rank IC is positive (t 3-6). The main loads on earnings yield (factor correlation 0.49)
# through net income and loses in 2019-20 with value; its largest name-days are shorts in
# loss-making, equity-funded biotech that jumped. In monthly sorts on simple returns the
# thesis is reversed at 3-12 months: self-funded growers trail (-53 bp at +252) and debt- and
# equity-funded growers lead, means and medians; among growers the bad quintile of -ext is
# the one just below zero (small payouts), with t -4.2. So: the main with the fundamental
# styles (value, earnings yield, leverage, growth) neutralised as well; the funding question
# among profitable growers only (internal funds exist); retained operating cash in place of
# net income (the thesis's wording); -ext at equal growth and profitability; growth that
# neither external nor retained funds explain (stock-paid deals, operating liabilities); the
# size halves; and the z transform where it helped.


def _fc63_evm(p, c: Ctx, x: np.ndarray, gate: str | None = "g05",
              mask: np.ndarray | None = None) -> np.ndarray:  # fmt: skip
    """``_fc63_ev`` on names in ``gate`` and ``mask`` (others neutral)."""
    if mask is not None:
        x = np.where(mask, x, np.nan)
    return _fc63_ev(p, c, x, gate)


def _fc63_prof(p, c: Ctx) -> np.ndarray:
    """Profitable on the shown quarter: net_income_ttm > 0."""
    with np.errstate(invalid="ignore"):
        return _fc63_v(p, c, "ni") > 0


def _fc63_oth(p, c: Ctx) -> np.ndarray:
    """-(dA - ext - ret), clipped +-3: growth neither external nor retained funds explain."""

    def f():
        v = {q: _fc63_v(p, c, q) for q in ("dA", "ext", "ret")}
        return -np.clip(v["dA"] - v["ext"] - v["ret"], -3, 3).astype(np.float32)

    return c.get("r2fc63_x_oth", f)


_N63F = "industry+style:beta,vol,size,btop,eyield,leverage,growth"


@_fc63("__xfund", "The main neutralised also to the fundamental styles (book-to-price, earnings "
       "yield, leverage, revenue growth): funding net of value and profitability",
       neutral=_N63F)  # fmt: skip
def fc63_xfund(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"))


@_fc63("__z_xfund", "__xfund with a winsorised z-score", transform="z", neutral=_N63F)
def fc63_z_xfund(p, c):
    return _fc63_ev(p, c, _fc63_x(p, c, "s"))


@_fc63("__prof", f"The main among profitable growers (net_income_ttm > 0); {_B63}")
def fc63_prof(p, c):
    return _fc63_evm(p, c, _fc63_x(p, c, "s"), mask=_fc63_prof(p, c))


@_fc63("__prof_z", "__prof with a winsorised z-score", transform="z")
def fc63_prof_z(p, c):
    return _fc63_evm(p, c, _fc63_x(p, c, "s"), mask=_fc63_prof(p, c))


@_fc63("__ext_prof", f"-ext among profitable growers (net_income_ttm > 0); {_B63}")
def fc63_ext_prof(p, c):
    return _fc63_evm(p, c, _fc63_x(p, c, "ext"), mask=_fc63_prof(p, c))


@_fc63("__cfo", "rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash, "
       f"in place of net income); {_G63}; {_B63}")  # fmt: skip
def fc63_cfo(p, c):
    def f():
        return (_fc63_v(p, c, "rc") - _fc63_v(p, c, "ext")).astype(np.float32)

    return _fc63_ev(p, c, c.get("r2fc63_x_sc", f))


@_fc63("__xext", "-ext residualised each session (OLS) on dA and ret over growers: external "
       f"funding at equal growth and retained earnings; {_B63}")  # fmt: skip
def fc63_xext(p, c):
    return _fc63_ev(p, c, _fc63_resid(p, c, "ext", ("dA", "ret")))


@_fc63("__oth", "-(dA - ext - ret): growth that neither external nor retained funds explain "
       f"(stock-paid deals, operating liabilities), clipped +-3; {_G63}; {_B63}")  # fmt: skip
def fc63_oth(p, c):
    return _fc63_ev(p, c, _fc63_oth(p, c))


@_fc63("__small", f"The main in the smaller half by market cap (previous session); {_B63}")
def fc63_small(p, c):
    return _fc63_evm(p, c, _fc63_x(p, c, "s"), mask=_fc22_size(c) <= 0)


@_fc63("__large", f"The main in the larger half by market cap (previous session); {_B63}")
def fc63_large(p, c):
    return _fc63_evm(p, c, _fc63_x(p, c, "s"), mask=_fc22_size(c) > 0)


@_fc63("__xda_z", "__xda (the main residualised on dA over growers) with a winsorised z-score",
       transform="z")  # fmt: skip
def fc63_xda_z(p, c):
    return _fc63_ev(p, c, _fc63_resid(p, c))


# --------------------------------------------------------------------------- FC63, third batch
# after the second (chosen after seeing FC63 results): with retained operating cash in place
# of net income (``__cfo``, rc - ext) the book earns 0.50 styled h0, IC t 6.9, residual after
# momentum and reversal 0.53; neutralising the fundamental styles turns the net-income main
# negative (-0.26), profitable growers alone are flat (0.06), -ext at equal growth and
# retained earnings 0.28, -ext among profitable growers 0.21, the unexplained growth -0.55
# (the wrong sign). rc - ext equals the net-income main minus accruals ((ni - cfo) / AX[4]),
# so: the plateau of the cash form over the growth gate (none, dA > 0, 0.10, 0.20), the z
# transform, its parts (+rc alone: cash profitability; accruals alone on the same book), the
# cash form at equal growth, its size halves, and both other neutralisations (market + style,
# and with the fundamental styles).


def _fc63_sc(p, c: Ctx) -> np.ndarray:
    """rc - ext: retained operating cash minus external funding, over AX[4]."""

    def f():
        return (_fc63_v(p, c, "rc") - _fc63_v(p, c, "ext")).astype(np.float32)

    return c.get("r2fc63_x_sc", f)


def _fc63_rsc(p, c: Ctx) -> np.ndarray:
    """rc - ext residualised each session (OLS) on dA over growers (at least 30)."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        y, x = _fc63_sc(p, c), _fc63_v(p, c, "dA")
        pop = c.univ & np.isfinite(y) & np.isfinite(x) & _fc63_gate(p, c, "g05")
        r = D.cs_resid_multi(y.astype(np.float64), [x.astype(np.float64)], pop)
        return r.astype(np.float32)

    return c.get("r2fc63_r_sc_dA", f)


_C63 = ("rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash), ext "
        "= SD4(debt) + equity issued + option proceeds - buyback (TTM)")  # fmt: skip


@_fc63("__cfo_z", "__cfo with a winsorised z-score", transform="z")
def fc63_cfo_z(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c))


@_fc63("__cfo_all", f"{_C63}, every name (no growth gate); {_B63}", gated=False)
def fc63_cfo_all(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c), gate=None)


@_fc63("__cfo_g0", f"{_C63}, firms with dA > 0 (gate plateau); {_B63}")
def fc63_cfo_g0(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c), gate="g0")


@_fc63("__cfo_g10", f"{_C63}, firms with dA > 0.10 (gate plateau); {_B63}")
def fc63_cfo_g10(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c), gate="g10")


@_fc63("__cfo_g20", f"{_C63}, firms with dA > 0.20 (gate plateau); {_B63}")
def fc63_cfo_g20(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c), gate="g20")


@_fc63("__rc", f"Control: +rc alone (retained operating cash over AX[4]); {_G63}; {_B63}")
def fc63_rc(p, c):
    return _fc63_ev(p, c, _fc63_v(p, c, "rc"))


@_fc63("__ctrl_acc", "Control: accruals on the same book, -(net_income_ttm - cfo_ttm) / AX[4] "
       f"(__cfo minus the catalogue main); {_G63}; {_B63}")  # fmt: skip
def fc63_ctrl_acc(p, c):
    def f():
        return (_fc63_v(p, c, "rc") - _fc63_v(p, c, "ret")).astype(np.float32)

    return _fc63_ev(p, c, c.get("r2fc63_x_acc", f))


@_fc63("__cfo_xda", f"{_C63}, residualised each session (OLS) on dA over growers (equal growth); "
       f"{_B63}")  # fmt: skip
def fc63_cfo_xda(p, c):
    return _fc63_ev(p, c, _fc63_rsc(p, c))


@_fc63("__cfo_small", f"__cfo in the smaller half by market cap (previous session); {_B63}")
def fc63_cfo_small(p, c):
    return _fc63_evm(p, c, _fc63_sc(p, c), mask=_fc22_size(c) <= 0)


@_fc63("__cfo_large", f"__cfo in the larger half by market cap (previous session); {_B63}")
def fc63_cfo_large(p, c):
    return _fc63_evm(p, c, _fc63_sc(p, c), mask=_fc22_size(c) > 0)


@_fc63("__cfo_ms", "__cfo neutralised to market + style instead of industry (funding mix differs "
       "by industry)", neutral="market+style")  # fmt: skip
def fc63_cfo_ms(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c))


@_fc63("__cfo_xfund", "__cfo neutralised also to the fundamental styles (book-to-price, earnings "
       "yield, leverage, revenue growth)", neutral=_N63F)  # fmt: skip
def fc63_cfo_xfund(p, c):
    return _fc63_ev(p, c, _fc63_sc(p, c))


# =========================================================================== FC82 early_reporter_nowcast
# FC82 ``early_reporter_nowcast``: close peers share demand and cost shocks, so the surprises of
# those that report first are a nowcast for those that report later; under-reaction to it shows
# as drift into the late reporter's own release (Ramnath 2002; the caution: Thomas and Zhang
# 2008 find late announcers overreact and correct at their own release). Report:
# docs/alpha_research/reports/fu_changes/FC82.md.
#
# Own side (the firm i waiting). ``el`` = the period end of i's latest released quarter, from
# FC12's release frame (``_fc12_rel``: t_R = the first availability of the quarter's eps_q,
# revenue_q or net_income_q; near-duplicate period ends keep the first published), laid at that
# t_R. Expected period end ``en = el + 91`` days. ``E_R`` (D11) = t_R of the quarter three back
# (the same fiscal quarter a year before the coming one, public by i's latest t_R) + 364 days,
# else i's latest t_R + 91 (also where the prediction is not 21-182 days after it), laid at the
# latest t_R. Waiting: from the first session the score exists until i's next release is known
# (the laid ``el`` moves on), at most E_R + 10 sessions and 120 days after ``en``.
#
# Peer side. Each peer's surprise of a quarter is the frame row of ``<item>_sue`` for that period
# end, dated at its own availability (the release; near-duplicate ends keep the first published)
# and clipped +-3, with the same peer's previous-quarter surprise (``lag_join``, public by then)
# for variant (d). Laid on the panel, a peer shows its latest released quarter; it counts for i
# at t when that quarter's end is within +-45 days of i's ``en``. The surprise of a quarter is
# never read from the panel's latest-surprise item (which moves on to later quarters).
#
# Peers (D10): ``KNN`` = the 15 nearest universe members, rebuilt on the last session on or
# before 30 June from that session's laid fundamentals and market cap (used from the next session
# to the next formation). Candidates: universe members with the same 2-digit SIC (the same
# 1-digit SIC if fewer than 20), the same CIK excluded. Features: ln(mcap), revenue_ttm / assets,
# gross_profit_ttm / revenue_ttm (op_income_ttm / revenue_ttm if missing), rnd_ttm / revenue_ttm
# (0 if missing), capex_ttm / assets, ln(revenue_ttm / revenue_ttm 252 sessions earlier);
# winsorised at 1/99% over the candidates, z-scored within the candidate pool (missing = 0), at
# least 4 of 6 known, Euclidean distance. Focal names need not be members at the formation (a
# name joining the universe later in the year has peers).
#
# Score = N, the mean over i's peers that have reported the coming quarter of their clipped
# surprise (at least 3 such peers), while i is waiting; other names neutral (gated); no position
# on sessions with fewer than ``_FC82_N`` live names (FC10's count rule).
#
# Look-back (decision 12): surprises are the fundamentals table's (8 quarters of seasonal
# changes); the release frame reads t_R three quarters back; the KNN features read 252 sessions
# back. The panel rule drops a period 500 days after its end. Inside the 4-year cap.

_FC82F: dict[str, pl.DataFrame] = {}
_FC82_K = 15  # D10: 15 nearest
_FC82_POOL = 20  # D10: 1-digit SIC if fewer than 20 same-SIC2 candidates
_FC82_MINP = 3  # at least 3 peers that have reported the quarter
_FC82_TOL = 45  # peer period ends within +-45 days of the expected one
_FC82_AFTER = 10  # waiting ends at most 10 sessions after E_R (D11)
_FC82_STALE = 120  # ... and 120 days after the expected period end
_FC82_N = 30  # count rule: at least this many live names on a session


def _fc82_sue(item: str) -> pl.DataFrame:
    """Per (cik, end) where ``<item>_sue`` exists: ``av`` (its availability, the release),
    ``s`` (clipped +-3), ``sp`` (the previous quarter's, public by ``av``, clipped +-3) and
    ``endd`` (the period end as a day number)."""
    from veyra.research.alphas.dx import _fn_data as D

    if item not in _FC82F:
        col = pl.col
        df = D.long_items([f"{item}_sue"]).filter(col("end") < col("avail")).select(
            "cik", "end", col("value").alias("s"), col("avail").alias("av"))  # fmt: skip
        df = df.filter(col("s").is_not_null() & col("s").is_finite())
        df = _fc8_dedup(df, "av").with_columns(col("av").alias("s__av"))
        df = D.lag_join(df, ["s"], 1)
        sp = pl.when(col("s__av__l") <= col("av")).then(col("s__l"))
        _FC82F[item] = df.select(
            "cik", "end", "av", col("s").clip(-3, 3).alias("s"), sp.clip(-3, 3).alias("sp"),
            col("end").cast(pl.Int32).cast(pl.Float64).alias("endd"),
        ).sort("cik", "end")  # fmt: skip
    return _FC82F[item]


def _fc82_rel() -> pl.DataFrame:
    """Per (cik, end) of FC12's release frame: ``av`` = t_R, ``endd`` (period end) and ``er``
    (E_R, D11), day numbers."""
    if "rel" not in _FC82F:
        r = _fc12_rel()
        rel = pl.col("rel")
        fb = rel + pl.duration(days=91)
        er = pl.coalesce(pl.col("rel_3") + pl.duration(days=364), fb)
        near, far = rel + pl.duration(days=20), rel + pl.duration(days=182)
        er = pl.when((er > near) & (er <= far)).then(er).otherwise(fb)
        _FC82F["rel"] = r.select(
            "cik", "end", rel.alias("av"), "endd",
            er.cast(pl.Int32).cast(pl.Float64).alias("er"),
        ).sort("cik", "end")  # fmt: skip
    return _FC82F["rel"]


def _fc82_lay(p, fr: str, q: str) -> np.ndarray:
    """Column ``q`` of frame ``fr`` ("revenue" / "eps": the surprise frames; "rel": the release
    frame) laid on the panel at the row's ``av``."""
    from veyra.research.alphas.dx import _fn_data as D

    src = _fc82_rel() if fr == "rel" else _fc82_sue(fr)
    x = pl.col(q).cast(pl.Float64).alias("x")
    df = src.select("cik", "end", x, pl.col("av").alias("avail"))
    return D.lay(p, df)[0].astype(np.float32)


def _fc82_v(p, c: Ctx, fr: str, q: str) -> np.ndarray:
    """``_fc82_lay`` cached as ``r2fc82_v_<fr>_<q>`` (the leak checks seed these)."""
    return c.get(f"r2fc82_v_{fr}_{q}", lambda: _fc82_lay(p, fr, q))


def _fc82_days(p) -> np.ndarray:
    return p.dates.astype("datetime64[D]").astype(np.int64).astype(np.float64)


def _fc82_pos(p, c: Ctx) -> np.ndarray:
    """Sessions from E_R (t minus the first session on or after E_R) while i waits for the
    quarter after its latest released one: t <= E_R + 10 sessions and at most 120 days after
    the expected period end; NaN elsewhere."""

    def f():
        days = _fc82_days(p)
        e = _fc82_v(p, c, "rel", "er")
        el = _fc82_v(p, c, "rel", "endd")
        idx = np.searchsorted(days, np.where(np.isfinite(e), e, np.inf))
        pos = (np.arange(len(days))[:, None] - idx).astype(np.float32)
        del idx
        with np.errstate(invalid="ignore"):
            ok = np.isfinite(e) & np.isfinite(el) & (pos <= _FC82_AFTER)
            ok &= days[:, None] - (el + 91) <= _FC82_STALE
        return np.where(ok, pos, np.nan).astype(np.float32)

    return c.get("r2fc82_pos", f)


def _fc82_form_rows(p) -> np.ndarray:
    """KNN formation rows: the last session on or before 30 June of each year."""
    d = p.dates.astype("datetime64[D]")
    yrs = np.unique(d.astype("datetime64[Y]").astype(int) + 1970)
    rows = []
    for y in yrs:
        r = np.searchsorted(d, np.datetime64(f"{y}-06-30"), side="right") - 1
        if r >= 0 and d[r].astype("datetime64[Y]").astype(int) + 1970 == y:
            rows.append(r)
    return np.array(sorted(set(rows)), dtype=np.int64)


def _fc82_feats(c: Ctx, r: int) -> np.ndarray:
    """(N, 6) raw D10 features at session r (fundamentals laid by r, market cap at r's close)."""

    def f(it: str, row: int = r) -> np.ndarray:
        return c.fund(it)[row].astype(np.float64)

    mc, rev, a = f("mcap"), f("revenue_ttm"), f("assets")
    gp, oi, rd, cx = f("gross_profit_ttm"), f("op_income_ttm"), f("rnd_ttm"), f("capex_ttm")
    rev0 = f("revenue_ttm", max(r - 252, 0))
    with np.errstate(invalid="ignore", divide="ignore"):
        rp, ap = rev > 0, a > 0
        X = np.column_stack([
            np.where(mc > 0, np.log(mc), np.nan),
            np.where(ap, rev / a, np.nan),
            np.where(rp, np.where(np.isfinite(gp), gp, oi) / rev, np.nan),
            np.where(rp, np.where(np.isfinite(rd), rd, 0.0) / rev, np.nan),
            np.where(ap, np.abs(cx) / a, np.nan),
            np.where(rp & (rev0 > 0), np.log(rev / rev0), np.nan),
        ])  # fmt: skip
    return np.where(np.isfinite(X), X, np.nan)


def _fc82_knn_at(p, c: Ctx, r: int, k: int = _FC82_K) -> np.ndarray:
    """(N, k) column indices of each name's D10 peers formed at session r (-1: none)."""
    X = _fc82_feats(c, r)
    N = X.shape[0]
    sic = c.sic[r].astype(np.int64)
    known = np.isfinite(X).sum(axis=1)
    focal = np.isfinite(X[:, 0]) & (known >= 4) & (sic >= 0)
    cand = focal & c.univ[r]
    out = np.full((N, k), -1, dtype=np.int32)
    if cand.sum() < 2:
        return out
    lo = np.nanpercentile(X[cand], 1, axis=0)
    hi = np.nanpercentile(X[cand], 99, axis=0)
    Xw = np.clip(X, lo, hi)
    cik = np.array([str(x) if x else f"_{j}" for j, x in enumerate(p.cik)], dtype=object)
    s1 = sic // 10
    for g in np.unique(sic[focal]):
        fi = np.flatnonzero(focal & (sic == g))
        pool = np.flatnonzero(cand & (sic == g))
        if pool.size < _FC82_POOL:
            pool = np.flatnonzero(cand & (s1 == g // 10))
        if pool.size < 2:
            continue
        P = Xw[pool]
        mu, sd = np.nanmean(P, axis=0), np.nanstd(P, axis=0)
        sd = np.where(sd > 0, sd, 1.0)
        Zp = np.nan_to_num((P - mu) / sd)
        Zf = np.nan_to_num((Xw[fi] - mu) / sd)
        D2 = ((Zf[:, None, :] - Zp[None, :, :]) ** 2).sum(axis=2)
        D2[cik[fi][:, None] == cik[pool][None, :]] = np.inf  # itself and its other lines
        kk = min(k, pool.size)
        nn = np.argsort(D2, axis=1, kind="stable")[:, :kk]
        ok = np.isfinite(np.take_along_axis(D2, nn, axis=1))
        out[fi, :kk] = np.where(ok, pool[nn], -1)
    return out


def _fc82_knn(p, c: Ctx) -> tuple[np.ndarray, np.ndarray]:
    """(peers (Y, N, K) int32, krow (T,) the formation in use at each session, -1 none). A
    set formed at row r is used from r + 1 to the next formation row."""

    def f():
        rows = _fc82_form_rows(p)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            P = np.stack([_fc82_knn_at(p, c, int(r)) for r in rows]) if rows.size else np.full(
                (0, p.N, _FC82_K), -1, np.int32)  # fmt: skip
        return P

    P = c.get("r2fc82_knn", f, double=True)
    rows = _fc82_form_rows(p)
    krow = np.searchsorted(rows, np.arange(p.T), side="left") - 1  # latest formation < t
    return P, krow


def _fc82_N(p, c: Ctx, fr: str = "revenue", how: str = "mean") -> tuple[np.ndarray, np.ndarray]:
    """(N, n): the mean over i's KNN peers whose latest released quarter ends within +-45 days
    of i's expected period end of their clipped surprise (``how="mean"``) or of their surprise
    minus their previous quarter's (``"news"``, both required), and the number n of such
    peers; N is NaN where n < 3."""
    kN, kn = f"r2fc82_N_{fr}_{how}", f"r2fc82_n_{fr}_{how}"
    if kN in c.cached_keys():
        return c.get(kN, lambda: None), c.get(kn, lambda: None)
    P, krow = _fc82_knn(p, c)
    el = _fc82_v(p, c, "rel", "endd")
    pe = _fc82_v(p, c, fr, "endd")
    s = _fc82_v(p, c, fr, "s")
    sp = _fc82_v(p, c, fr, "sp") if how == "news" else None
    T, N = el.shape
    outN = np.full((T, N), np.nan, dtype=np.float32)
    outn = np.zeros((T, N), dtype=np.float32)
    for y in range(P.shape[0]):
        rows = np.flatnonzero(krow == y)
        if rows.size == 0:
            continue
        Py = P[y]
        val = Py >= 0
        Pc = np.where(val, Py, 0)
        for a in range(0, rows.size, 32):
            rr = rows[a : a + 32]
            PE = pe[rr][:, Pc]
            S = s[rr][:, Pc]
            en = (el[rr] + 91)[:, :, None]
            with np.errstate(invalid="ignore"):
                ok = val[None] & np.isfinite(S) & (np.abs(PE - en) <= _FC82_TOL)
                if sp is not None:
                    SP = sp[rr][:, Pc]
                    ok &= np.isfinite(SP)
                    S = S - SP
                cnt = ok.sum(axis=2)
                m = np.where(ok, S, 0).sum(axis=2, dtype=np.float64) / np.maximum(cnt, 1)
            outN[rr] = np.where(cnt >= _FC82_MINP, m, np.nan)
            outn[rr] = cnt
    c.get(kN, lambda: outN)
    c.get(kn, lambda: outn)
    return outN, outn


def _fc82_Nsic(p, c: Ctx, fr: str = "revenue") -> np.ndarray:
    """FC82 (c): the mean over universe members with the same 2-digit SIC (itself excluded),
    weighted by market cap at the previous close, of the clipped surprise of those whose latest
    released quarter ends within +-45 days of i's expected period end; at least 3."""

    def f():
        el = _fc82_v(p, c, "rel", "endd")
        pe = _fc82_v(p, c, fr, "endd")
        s = _fc82_v(p, c, fr, "s")
        mc = ops.delay(c.fund("mcap"), 1)
        sic = c.sic
        T, N = el.shape
        out = np.full((T, N), np.nan, dtype=np.float32)
        B = 1.0e6  # key = sic x B + period end (day numbers are below 1e5)
        for t in range(T):
            m = c.univ[t] & np.isfinite(pe[t]) & np.isfinite(s[t]) & (mc[t] > 0) & (sic[t] >= 0)
            fi = np.flatnonzero(np.isfinite(el[t]) & (sic[t] >= 0))
            if m.sum() < _FC82_MINP or fi.size == 0:
                continue
            j = np.flatnonzero(m)
            key = sic[t, j].astype(np.float64) * B + pe[t, j]
            o = np.argsort(key, kind="stable")
            key, w = key[o], mc[t, j[o]].astype(np.float64)
            ws = w * s[t, j[o]]
            cw = np.r_[0.0, np.cumsum(w)]
            cs = np.r_[0.0, np.cumsum(ws)]
            cn = np.arange(key.size + 1, dtype=np.float64)
            q = sic[t, fi].astype(np.float64) * B + el[t, fi] + 91
            lo = np.searchsorted(key, q - _FC82_TOL, side="left")
            hi = np.searchsorted(key, q + _FC82_TOL, side="right")
            sw, ss, nn = cw[hi] - cw[lo], cs[hi] - cs[lo], cn[hi] - cn[lo]
            with np.errstate(invalid="ignore"):
                me = m[fi] & (np.abs(pe[t, fi] - (el[t, fi] + 91)) <= _FC82_TOL)
            wi = np.where(me, mc[t, fi], 0.0)
            sw, ss, nn = sw - wi, ss - wi * np.where(me, s[t, fi], 0.0), nn - me
            with np.errstate(invalid="ignore", divide="ignore"):
                out[t, fi] = np.where((nn >= _FC82_MINP) & (sw > 0), ss / sw, np.nan)
        return out

    return c.get(f"r2fc82_Nsic_{fr}", f)


def _fc82_ev(p, c: Ctx, x: np.ndarray, leg: str = "all", mask: np.ndarray | None = None,
             n: int = _FC82_N) -> np.ndarray:  # fmt: skip
    """The FC82 book: x on waiting names (``leg`` "all": until the release, at most E_R + 10;
    "pre": up to three sessions before E_R, i.e. sold at the close two sessions before it;
    "rel": from two sessions before E_R to the release) and ``mask``; others neutral; NaN on
    sessions with fewer than ``n`` live names."""
    pos = _fc82_pos(p, c)
    with np.errstate(invalid="ignore"):
        live = np.isfinite(pos) & np.isfinite(x)
        if leg == "pre":
            live &= pos <= -3
        elif leg == "rel":
            live &= pos >= -2
        if mask is not None:
            live &= mask
    return _fc10_min_n(c, np.where(live, x, np.nan).astype(np.float32), n)


def _fc82(name: str, desc: str, **kw):
    kw.setdefault("gated", True)
    return alpha(f"r2_fc82_early_reporter_nowcast{name}", FAMILY, "FC82", desc, horizon="weeks",
                 **kw)  # fmt: skip


_N82 = ("N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest "
        "released quarter ends within 45 days of its expected period end (at least 3), each "
        "dated at the peer's own release")  # fmt: skip
_W82 = ("while the firm waits for its own release of that quarter (at most 10 sessions after its "
        "expected release date); other names neutral; no position on sessions with fewer than "
        "30 live names")  # fmt: skip


# --------------------------------------------------------------------------- FC82, first batch
# planned before any result: the catalogue's variants (a) revenue_sue / KNN, (b) eps_sue, (c)
# 2-digit SIC peers weighted by market cap, (d) the news in the nowcast, (e) exit two sessions
# before E_R, and its complement (the release leg alone) for the doubt test; the mean of the
# revenue and EPS nowcasts; z (the size of N should size the bet); at least 5 peers; the
# prediction's size split; market + style neutralisation (N is partly an industry-level signal,
# which industry neutralisation removes); the firm's own latest surprise on the same book
# (control: does N only proxy for the firm's own surprise persistence).


@_fc82("", f"{_N82}; {_W82} (FC82 a)")
def fc82_main(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0])


@_fc82("__eps", f"{_N82.replace('revenue_sue', 'eps_sue')}; {_W82} (FC82 b)")
def fc82_eps(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c, "eps")[0])


@_fc82("__sic", "N = market-cap weighted (previous close) mean clipped revenue_sue of the other "
       "universe members with the same 2-digit SIC whose latest released quarter ends within 45 "
       f"days of the firm's expected period end (at least 3); {_W82} (FC82 c)")  # fmt: skip
def fc82_sic(p, c):
    return _fc82_ev(p, c, _fc82_Nsic(p, c))


@_fc82("__news", "The news in the nowcast: the same KNN peers' mean of (clipped revenue_sue minus "
       f"their previous quarter's, public by their release); {_W82} (FC82 d)")  # fmt: skip
def fc82_news(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c, how="news")[0])


@_fc82("__pre2", f"{_N82}; held only until the close two sessions before the expected release "
       "date E_R (the drift before the release; FC82 e)")  # fmt: skip
def fc82_pre2(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], leg="pre")


@_fc82("__rel2", f"{_N82}; held only from two sessions before the expected release date E_R to "
       "the release (the release leg; complement of __pre2)")  # fmt: skip
def fc82_rel2(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], leg="rel")


def _fc82_comb(p, c: Ctx) -> np.ndarray:
    def f():
        a, b = _fc82_N(p, c)[0], _fc82_N(p, c, "eps")[0]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            return np.nanmean(np.stack([a, b]), axis=0).astype(np.float32)

    return c.get("r2fc82_comb", f)


@_fc82("__comb", "Mean of the revenue_sue and eps_sue nowcasts (either alone where only one "
       f"exists); {_W82}")  # fmt: skip
def fc82_comb(p, c):
    return _fc82_ev(p, c, _fc82_comb(p, c))


@_fc82("__z", f"{_N82}; {_W82}; z transform (the size of N sizes the bet)", transform="z")
def fc82_z(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0])


@_fc82("__n5", f"The main with at least 5 reported peers (a more reliable nowcast); {_W82}")
def fc82_n5(p, c):
    N, n = _fc82_N(p, c)
    return _fc82_ev(p, c, np.where(n >= 5, N, np.nan))


@_fc82("__small", f"The main in the smaller half by market cap (previous session); {_W82}")
def fc82_small(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], mask=_fc22_size(c) <= 0)


@_fc82("__big", f"The main in the larger half by market cap (previous session); {_W82}")
def fc82_big(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], mask=_fc22_size(c) > 0)


@_fc82("__mkt", f"{_N82}; {_W82}; neutralised to market + style (N is partly industry-wide)",
       neutral="market+style")  # fmt: skip
def fc82_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0])


@_fc82("__ctrl_own", "Control: the firm's own latest clipped revenue_sue (its previous quarter) "
       "on the main's book (names and sessions where the main has a score)")  # fmt: skip
def fc82_ctrl_own(p, c):
    N = _fc82_N(p, c)[0]
    own = _fc82_v(p, c, "revenue", "s")
    return _fc82_ev(p, c, np.where(np.isfinite(N), own, np.nan))


# --------------------------------------------------------------------------- FC82, second batch
# after batch 1: industry neutralisation removes most of the nowcast (styled 0.43 against 0.85
# neutralised to market + style, IC t 2.2 against 4.7): N is largely news about the peer group,
# which is mostly the firm's own industry. The catalogue's variants and the splits are re-run
# under market + style. Controls for what N might proxy: the same peers' surprises for the
# quarter a firm has just reported (firms already out: is it industry-wide drift or specific to
# the late reporters?), the KNN peers' return over the last 21 sessions (the price counterpart:
# the old peer-return ideas), N residualised on it, and the firm's own last surprise. The old
# rx_fund peer-return alphas, delayed one session (they read the close of the session they
# trade and rebuild their peer graphs from that session's data), as controls.


def _fc82_Noff(p, c: Ctx, fr: str = "revenue", off: int = 0) -> np.ndarray:
    """N with the expected period end ``el + off`` (``off=0``: the same peers' surprises for the
    quarter the firm has itself last released); at least 3 peers."""

    def f():
        P, krow = _fc82_knn(p, c)
        el = _fc82_v(p, c, "rel", "endd")
        pe = _fc82_v(p, c, fr, "endd")
        s = _fc82_v(p, c, fr, "s")
        out = np.full(el.shape, np.nan, dtype=np.float32)
        for y in range(P.shape[0]):
            rows = np.flatnonzero(krow == y)
            val = P[y] >= 0
            Pc = np.where(val, P[y], 0)
            for a in range(0, rows.size, 32):
                rr = rows[a : a + 32]
                S = s[rr][:, Pc]
                with np.errstate(invalid="ignore"):
                    ok = val[None] & np.isfinite(S)
                    ok &= np.abs(pe[rr][:, Pc] - (el[rr] + off)[:, :, None]) <= _FC82_TOL
                cnt = ok.sum(axis=2)
                m = np.where(ok, S, 0).sum(axis=2, dtype=np.float64) / np.maximum(cnt, 1)
                out[rr] = np.where(cnt >= _FC82_MINP, m, np.nan)
        return out

    return c.get(f"r2fc82_Noff_{fr}_{off}", f)


def _fc82_pret(p, c: Ctx, w: int = 21) -> np.ndarray:
    """Mean over the firm's KNN peers (all 15, those with data) of their ``w``-session log
    return through the previous close."""

    def f():
        P, krow = _fc82_knn(p, c)
        x = ops.delay(ops.ts_sum(c.lr, w), 1)
        out = np.full(x.shape, np.nan, dtype=np.float32)
        for y in range(P.shape[0]):
            rows = np.flatnonzero(krow == y)
            val = P[y] >= 0
            Pc = np.where(val, P[y], 0)
            for a in range(0, rows.size, 32):
                rr = rows[a : a + 32]
                V = x[rr][:, Pc]
                ok = val[None] & np.isfinite(V)
                cnt = ok.sum(axis=2)
                m = np.where(ok, V, 0).sum(axis=2, dtype=np.float64) / np.maximum(cnt, 1)
                out[rr] = np.where(cnt >= _FC82_MINP, m, np.nan)
        return out

    return c.get(f"r2fc82_pret_{w}", f)


def _fc82_x(p, c: Ctx, y: np.ndarray, xs: list[np.ndarray], key: str) -> np.ndarray:
    """Per session, over the main's live universe names with y and every x finite (at least
    30): y minus its OLS fit on xs (with an intercept); NaN elsewhere."""
    from veyra.research.alphas.dx import _fn_data as D

    def f():
        with np.errstate(invalid="ignore"):
            pop = c.univ & np.isfinite(_fc82_pos(p, c)) & np.isfinite(y)
        for x in xs:
            pop &= np.isfinite(x)
        r = D.cs_resid_multi(y.astype(np.float64), [x.astype(np.float64) for x in xs], pop)
        return r.astype(np.float32)

    return c.get(f"r2fc82_x_{key}", f)


def _fc82_rx(p, c: Ctx, name: str) -> np.ndarray:
    """An old alpha's score delayed one session (15:30 timing)."""
    from veyra.research.alphas.base import REGISTRY

    return ops.delay(REGISTRY[name].fn(p, c), 1).astype(np.float32)


_M82 = "neutralised to market + style"


def _fc82m(name: str, desc: str, **kw):
    kw.setdefault("neutral", "market+style")
    return _fc82(name, desc, **kw)


@_fc82m("__eps_mkt", f"__eps (eps_sue nowcast, FC82 b); {_M82}")
def fc82_eps_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c, "eps")[0])


@_fc82m("__sic_mkt", f"__sic (2-digit SIC peers weighted by market cap, FC82 c); {_M82}")
def fc82_sic_mkt(p, c):
    return _fc82_ev(p, c, _fc82_Nsic(p, c))


@_fc82m("__news_mkt", f"__news (N minus the same peers' previous-quarter surprises, FC82 d); "
        f"{_M82}")  # fmt: skip
def fc82_news_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c, how="news")[0])


@_fc82m("__pre2_mkt", f"__pre2 (exit two sessions before E_R, FC82 e); {_M82}")
def fc82_pre2_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], leg="pre")


@_fc82m("__rel2_mkt", f"__rel2 (from two sessions before E_R to the release); {_M82}")
def fc82_rel2_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], leg="rel")


@_fc82m("__z_mkt", f"{_N82}; {_W82}; z transform; {_M82}", transform="z")
def fc82_z_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0])


@_fc82m("__comb_mkt", f"__comb (mean of the revenue and EPS nowcasts); {_M82}")
def fc82_comb_mkt(p, c):
    return _fc82_ev(p, c, _fc82_comb(p, c))


@_fc82m("__n5_mkt", f"__n5 (at least 5 reported peers); {_M82}")
def fc82_n5_mkt(p, c):
    N, n = _fc82_N(p, c)
    return _fc82_ev(p, c, np.where(n >= 5, N, np.nan))


@_fc82m("__small_mkt", f"__small (smaller half by market cap); {_M82}")
def fc82_small_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], mask=_fc22_size(c) <= 0)


@_fc82m("__big_mkt", f"__big (larger half by market cap); {_M82}")
def fc82_big_mkt(p, c):
    return _fc82_ev(p, c, _fc82_N(p, c)[0], mask=_fc22_size(c) > 0)


@_fc82m("__ctrl_own_mkt", f"__ctrl_own (the firm's own last revenue_sue on the main's book); "
        f"{_M82}")  # fmt: skip
def fc82_ctrl_own_mkt(p, c):
    N = _fc82_N(p, c)[0]
    own = _fc82_v(p, c, "revenue", "s")
    return _fc82_ev(p, c, np.where(np.isfinite(N), own, np.nan))


@_fc82m("__ctrl_done_mkt", "Control: firms already out, for 20 sessions after their own release: "
        "the mean clipped revenue_sue of their KNN peers for the same quarter (period ends "
        "within 45 days of their own latest; at least 3); other names neutral; no position on "
        f"sessions with fewer than 30 such names; {_M82}")  # fmt: skip
def fc82_ctrl_done_mkt(p, c):
    from veyra.research.alphas.dx import _fn_data as D

    age = c.get("r2fc82_relage", lambda: D.age_of_change(_fc82_v(p, c, "rel", "endd")))
    x = _fc82_Noff(p, c, "revenue", 0)
    with np.errstate(invalid="ignore"):
        z = np.where((age <= 20) & np.isfinite(x), x, np.nan)
    return _fc10_min_n(c, z.astype(np.float32), _FC82_N)


@_fc82m("__ctrl_pret_mkt", "Control: the KNN peers' mean 21-session log return through the "
        f"previous close, on the main's book; {_M82}")  # fmt: skip
def fc82_ctrl_pret_mkt(p, c):
    N = _fc82_N(p, c)[0]
    return _fc82_ev(p, c, np.where(np.isfinite(N), _fc82_pret(p, c), np.nan))


@_fc82m("__xpret_mkt", "N residualised each session (OLS over live names) on the KNN peers' mean "
        f"21-session return through the previous close; {_W82}; {_M82}")  # fmt: skip
def fc82_xpret_mkt(p, c):
    N = _fc82_N(p, c)[0]
    return _fc82_ev(p, c, _fc82_x(p, c, N, [_fc82_pret(p, c)], "pret21"))


@_fc82("__ctrl_rx_rev1_style", "Control: rx_fund_rev1_style (style-kNN peers, 1-day peer-spread "
       "reversal) delayed one session", gated=False)  # fmt: skip
def fc82_ctrl_rx_rev1_style(p, c):
    return _fc82_rx(p, c, "rx_fund_rev1_style")


@_fc82("__ctrl_rx_revmom_fm", "Control: rx_fund_revmom_fm (fundamental and macro kNN peers: "
       "peer-spread reversal plus 12-1 month peer momentum) delayed one session", gated=False)  # fmt: skip
def fc82_ctrl_rx_revmom_fm(p, c):
    return _fc82_rx(p, c, "rx_fund_revmom_fm")


@_fc82("__ctrl_rx_pmom126", "Control: rx_fund_pmom126_k25 (fundamental kNN peers' 126-session "
       "residual return) delayed one session", gated=False)  # fmt: skip
def fc82_ctrl_rx_pmom126(p, c):
    return _fc82_rx(p, c, "rx_fund_pmom126_k25")


# --------------------------------------------------------------------------- FC82, third batch
# after batch 2 (market + style: the main 0.85, z 0.86, the pre-release leg 0.60, the release leg
# 0.37; the firms already out earn 0.66 on the same peers' news; the peers' return 0.22) and the
# event study (most of the top-minus-bottom drift comes in the first 5 sessions after entry):
# short and capped holds from entry, the plateau over the peer set (10 and 25 nearest, +-30
# days), and N residualised on the firm's own last surprise.


def _fc82_Ngen(p, c: Ctx, k: int = _FC82_K, tol: int = _FC82_TOL,
               fr: str = "revenue") -> np.ndarray:  # fmt: skip
    """N over the ``k`` nearest D10 peers (formed as ``_fc82_knn_at``) whose latest released
    quarter ends within ``tol`` days of the expected period end; at least 3 peers."""

    def f():
        rows = _fc82_form_rows(p)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            P = c.get(f"r2fc82_knn_{k}", lambda: np.stack([_fc82_knn_at(p, c, int(r), k)
                                                           for r in rows]), double=True)  # fmt: skip
        krow = np.searchsorted(rows, np.arange(p.T), side="left") - 1
        el = _fc82_v(p, c, "rel", "endd")
        pe = _fc82_v(p, c, fr, "endd")
        s = _fc82_v(p, c, fr, "s")
        out = np.full(el.shape, np.nan, dtype=np.float32)
        for y in range(P.shape[0]):
            rr_all = np.flatnonzero(krow == y)
            val = P[y] >= 0
            Pc = np.where(val, P[y], 0)
            for a in range(0, rr_all.size, 32):
                rr = rr_all[a : a + 32]
                S = s[rr][:, Pc]
                with np.errstate(invalid="ignore"):
                    ok = val[None] & np.isfinite(S)
                    ok &= np.abs(pe[rr][:, Pc] - (el[rr] + 91)[:, :, None]) <= tol
                cnt = ok.sum(axis=2)
                m = np.where(ok, S, 0).sum(axis=2, dtype=np.float64) / np.maximum(cnt, 1)
                out[rr] = np.where(cnt >= _FC82_MINP, m, np.nan)
        return out

    return c.get(f"r2fc82_Ngen_{fr}_{k}_{tol}", f)


def _fc82_epage(p, c: Ctx) -> np.ndarray:
    """Sessions since the name first had the main's score in the current waiting episode (the
    first live session = 0); NaN where it has none."""

    def f():
        pos = _fc82_pos(p, c)
        live = np.isfinite(pos) & np.isfinite(_fc82_N(p, c)[0])
        el = _fc82_v(p, c, "rel", "endd")
        prev = np.vstack([np.zeros((1, live.shape[1]), bool), live[:-1]])
        pel = np.vstack([np.full((1, el.shape[1]), np.nan, el.dtype), el[:-1]])
        start = live & ~(prev & (pel == el))
        t = np.arange(live.shape[0])[:, None]
        idx = np.maximum.accumulate(np.where(start, t, -1), axis=0)
        return np.where(live & (idx >= 0), t - idx, np.nan).astype(np.float32)

    return c.get("r2fc82_epage", f)


@_fc82m("__h5_mkt", f"{_N82}; held for the first 5 sessions of the waiting episode only (at most "
        f"until the release); {_M82}")  # fmt: skip
def fc82_h5_mkt(p, c):
    with np.errstate(invalid="ignore"):
        m = _fc82_epage(p, c) < 5
    return _fc82_ev(p, c, _fc82_N(p, c)[0], mask=m)


@_fc82m("__h10_mkt", f"{_N82}; held for the first 10 sessions of the waiting episode only (at "
        f"most until the release); {_M82}")  # fmt: skip
def fc82_h10_mkt(p, c):
    with np.errstate(invalid="ignore"):
        m = _fc82_epage(p, c) < 10
    return _fc82_ev(p, c, _fc82_N(p, c)[0], mask=m)


@_fc82m("__k10_mkt", f"The main with the 10 nearest peers (plateau); {_W82}; {_M82}")
def fc82_k10_mkt(p, c):
    return _fc82_ev(p, c, _fc82_Ngen(p, c, k=10))


@_fc82m("__k25_mkt", f"The main with the 25 nearest peers (plateau); {_W82}; {_M82}")
def fc82_k25_mkt(p, c):
    return _fc82_ev(p, c, _fc82_Ngen(p, c, k=25))


@_fc82m("__tol30_mkt", "The main with peer period ends within 30 days of the expected one "
        f"(plateau); {_W82}; {_M82}")  # fmt: skip
def fc82_tol30_mkt(p, c):
    return _fc82_ev(p, c, _fc82_Ngen(p, c, tol=30))


@_fc82m("__xown_mkt", "N residualised each session (OLS over live names) on the firm's own last "
        f"clipped revenue_sue; {_W82}; {_M82}")  # fmt: skip
def fc82_xown_mkt(p, c):
    N = _fc82_N(p, c)[0]
    return _fc82_ev(p, c, _fc82_x(p, c, N, [_fc82_v(p, c, "revenue", "s")], "own"))
