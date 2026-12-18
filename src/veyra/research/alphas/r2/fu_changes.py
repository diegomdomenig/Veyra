"""Round-2 alphas from the fu_changes catalogue (docs/alpha_research/ideas/fu_changes.md).

FC1 ``growth_accel_sur``: investors anchor on the level of growth and take a change in the
growth rate in slowly, so acceleration is followed by drift. The acceleration is the change
of the year-on-year growth from the previous quarter, scaled by the firm's own history of
accelerations. Report: docs/alpha_research/reports/fu_changes/FC1.md.

Timing (decision 1): every quantity is built per company x period end from the XBRL tables
and dated by the latest ``avail`` of every input it uses, lagged quarters included
(``revenue_q`` and ``net_income_q`` from the earnings release when one came before the
10-Q, counted from its acceptance day if accepted before 15:30; every other item from the
filing date + 1 calendar day), then laid on the panel with ``dx._fn_data.lay``: row t shows
the latest period whose inputs were all public by 15:30 of t. Nothing of the price panel is
read except the previous session's liquidity rank in the conditioned variants.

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
    availability ``<col>_sur__av`` (the latest over the current value and the lags used;
    the current value's own availability where the score cannot be computed, so a quarter
    without a score hides older ones on the panel)."""
    base = df.select("cik", "end", col, f"{col}__av")
    w = base
    for k in range(1, nlags + 1):
        w = w.join(
            _lag(base, [col], k, f"_{k}").select("cik", "end", f"{col}_{k}", f"{col}__av_{k}"),
            on=["cik", "end"],
            how="left",
        )
    h = np.column_stack(
        [w[f"{col}_{k}"].to_numpy().astype(np.float64) for k in range(1, nlags + 1)]
    )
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
    lag_av = [pl.when(pl.col(f"{col}_{k}").is_not_null()).then(pl.col(f"{col}__av_{k}"))
              for k in range(1, nlags + 1)]  # fmt: skip
    return w.select(
        "cik", "end",
        pl.Series(f"{col}_sur", s),
        pl.when(pl.col(f"{col}__av").is_not_null())
        .then(_mx(f"{col}__av", *lag_av)).alias(f"{col}_sur__av"),
        # the scale itself, dated like the score (``__shrink``)
        pl.Series(f"{col}_sd", np.where(ok, sd, np.nan)),
        pl.when(pl.col(f"{col}__av").is_not_null())
        .then(_mx(f"{col}__av", *lag_av)).alias(f"{col}_sd__av"),
    )  # fmt: skip


def _growth(item: str, mode: str) -> pl.DataFrame:
    """Per (cik, end): ``g`` (year-on-year growth of quarterly ``item``) and ``acc = g -
    g[1]`` with their availability, rows only where ``item`` is reported.

    - ``mode="log"`` (revenue): ``G4(x) = ln(x / x[4])`` when both are positive, else
      ``(x - x[4]) / max(|x[4]|, 0.01 x assets[4])``; clipped to [-2, 2] (D3).
    - ``mode="assets"`` (profit lines): ``g = SD4(x) / assets[4]`` (D3, D5).
    - ``mode="diff"``: ``g = SD4(x)`` in dollars (scaled by market cap on the panel).
    """
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide([item, "assets"]).rename({item: "y", f"{item}__av": "y__av"})
    w = w.filter(pl.col("y").is_not_null())
    w = D.lag_join(w, ["y", "assets"], 4)
    y, y4, a4 = pl.col("y"), pl.col("y__l"), pl.col("assets__l")
    a4 = pl.when(a4 > 0).then(a4)
    if mode == "log":
        pos = (y > 0) & (y4 > 0)
        den = pl.max_horizontal(y4.abs(), 0.01 * a4)
        g = pl.when(pos).then((y / y4).log()).otherwise((y - y4) / den).clip(-2.0, 2.0)
        g_av = pl.when(pos).then(_mx("y__av", "y__av__l")).otherwise(
            _mx("y__av", "y__av__l", "assets__av__l"))  # fmt: skip
    elif mode == "diff":  # in dollars, for a price-scaled score
        g = y - y4
        g_av = _mx("y__av", "y__av__l")
    elif mode == "assets":
        g = (y - y4) / a4
        g_av = _mx("y__av", "y__av__l", "assets__av__l")
    else:
        raise ValueError(mode)
    ok = g.is_finite()
    w = w.select(
        "cik", "end", "y", "y__av",
        pl.when(ok).then(g).alias("g"),
        pl.when(ok).then(g_av).alias("g__av"),
    )  # fmt: skip
    w = w.with_columns(pl.coalesce("g__av", "y__av").alias("g__av_any"))
    w = _lag(w, ["g"], 1, "_1")
    w = _lag(w, ["g"], 2, "_2")
    w = _lag(w, ["g"], 3, "_3")
    w = _lag(w, ["g"], 4, "_4")
    g, gl = pl.col("g"), {k: pl.col(f"g_{k}") for k in (1, 2, 3, 4)}
    m4 = (gl[1] + gl[2] + gl[3] + gl[4]) / 4

    def av(x: pl.Expr, *ks: int) -> pl.Expr:
        """The latest input's availability where x exists, else the quarter's own value's."""
        return (
            pl.when(x.is_not_null())
            .then(_mx("g__av", *[f"g__av_{k}" for k in ks], "y__av"))
            .otherwise(pl.col("y__av"))
        )

    return w.select(
        "cik", "end", "y", "y__av", "g",
        pl.col("g__av_any").alias("g__av"),
        (pl.col("g") - pl.col("g_1")).alias("acc"),
        # two-quarter acceleration g - g[2] (``__acc2``)
        (pl.col("g") - pl.col("g_2")).alias("acc2"),
        pl.when((pl.col("g") - pl.col("g_2")).is_not_null())
        .then(_mx("g__av", "g__av_2", "y__av")).otherwise(pl.col("y__av")).alias("acc2__av"),
        # the latest input's availability where acc exists, else the quarter's own value's
        pl.when((pl.col("g") - pl.col("g_1")).is_not_null())
        .then(_mx("g__av", "g__av_1", "y__av")).otherwise(pl.col("y__av")).alias("acc__av"),
        # three-quarter acceleration g - g[3] and growth against the mean of the previous
        # four quarters' growth (``__acc3``, ``__accm4``)
        (g - gl[3]).alias("acc3"), av(g - gl[3], 3).alias("acc3__av"),
        (g - m4).alias("accm4"), av(g - m4, 1, 2, 3, 4).alias("accm4__av"),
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
    its standardisation, past the 16-quarter cap of decision 12."""
    from veyra.research.alphas.dx import _fn_data as D

    w = D.wide(["revenue_q"]).rename({"revenue_q": "y", "revenue_q__av": "y__av"})
    w = w.filter(pl.col("y").is_not_null())
    w = _lag(w, ["y"], 1, "_1")
    pos = (pl.col("y") > 0) & (pl.col("y_1") > 0)
    w = w.select(
        "cik",
        "end",
        "y__av",
        pl.when(pos).then((pl.col("y") / pl.col("y_1")).log()).alias("seq"),
        pl.when(pos).then(_mx("y__av", "y__av_1")).alias("seq__av"),
    )
    w = _lag(w, ["seq"], 4, "_4")
    w = _lag(w, ["seq"], 8, "_8")
    w = w.select(
        "cik", "end",
        (pl.col("seq") - (pl.col("seq_4") + pl.col("seq_8")) / 2).alias("s"),
        pl.when((pl.col("seq") - pl.col("seq_4") - pl.col("seq_8")).is_not_null())
        .then(_mx("seq__av", "seq__av_4", "seq__av_8", "y__av")).otherwise(pl.col("y__av"))
        .alias("s__av"),
    )  # fmt: skip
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
# latest of the quarter's own ``assets``, ``cfo_q`` and ``revenue_q`` availability (the
# 10-Q/10-K filing date + 1). A signal counts only if every input it reads, current and
# lagged quarters, was available by then (a value first reported in a later filing makes it
# missing). Laid on the panel with ``dx._fn_data.lay``; a quarter whose score cannot be
# computed hides older ones.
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
    w = D.wide(_FC3_ITEMS)
    w = w.filter(col("revenue_q").is_not_null() | col("assets").is_not_null())
    # assets without the ASC 842 lease liability (D5), for turnover compared across 2019
    w = w.with_columns(
        (col("assets") - col("op_lease_liab").fill_null(0.0)).alias("AX"),
        pl.when(col("assets").is_not_null())
        .then(_mx("assets__av", "op_lease_liab__av")).alias("AX__av"),
    )  # fmt: skip
    w = _lag(w, [c for c in _FC3_ITEMS if c != "op_lease_liab"], 4, "_4")
    w = _lag(w, ["AX"], 1, "_1")
    w = _lag(w, ["AX"], 5, "_5")
    w = w.filter(col("revenue_q").is_not_null())
    own = _mx("assets__av", "cfo_q__av", "revenue_q__av")  # t_Q, the quarter's filing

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
    s = w.select("cik", "end", "brd", pl.col("av").alias("brd__av"))
    for k in (1, 2, 3):
        s = _lag(s, ["brd"], k, f"_{k}")
    lags = [col("brd")] + [col(f"brd_{k}") for k in (1, 2, 3)]
    lag_av = [pl.when(col(f"brd_{k}").is_not_null()).then(col(f"brd__av_{k}"))
              for k in (1, 2, 3)]  # fmt: skip
    s = s.select(
        "cik", "end",
        (col("brd") - col("brd_1")).alias("brd_chg"),
        pl.when(col("brd").is_not_null()).then(_fc3_mean(lags, 3)).alias("brd_m4"),
        _mx("brd__av", *lag_av).alias("av_hist"),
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

    av = "av_hist" if q in ("brd_chg", "brd_m4") else "av"
    df = _fc3_fr().select("cik", "end", pl.col(q).alias("x"), pl.col(av).alias("avail"))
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
