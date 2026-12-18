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
