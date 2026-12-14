"""Calibration of the bar-based half-spread (``veyra.research.intraday.costs``) against the
quoted and effective half-spreads measured from NBBO quotes (``veyra.intraday.quotes``).

``frame`` lines up, per sampled session, name and half hour (0 = 09:30-10:00 .. 12 =
15:30-16:00), the Abdi-Ranaldo estimate known before the session (``ar``, raw; ``est``, as the
event backtester uses it: the session's cross-sectional median where the estimate is missing
or zero, never below half a tick) with the measured quoted and effective half-spreads (all in
bps), the liquidity group (rank of the 21-session dollar volume through the previous session
among that session's members) and the price.

``fit`` compares corrections on 2012-2019 and checks them on 2020-2021. ``main`` saves the
frame to ``data/clean/intraday/quote_calibration_frame.parquet`` and prints the tables of
``reports/intraday_spreads.md``.

Run ``uv run python -m veyra.intraday.quote_calibration``.
"""

from __future__ import annotations

import logging
import warnings
from collections.abc import Sequence

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import quotes as Q
from veyra.research import panel as P
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C

log = logging.getLogger(__name__)

REPORT = config.REPORTS_DIR / "intraday_spreads.md"
GROUPS = ((0, 100, "top 100"), (100, 300, "100-300"), (300, 600, "300-600"), (600, 10**6, "600+"))
TRAIN = range(2012, 2020)
TEST = range(2020, 2022)


def _group(rank: pl.Expr) -> pl.Expr:
    e = pl.when(rank.is_null()).then(pl.lit(None, pl.String))
    for lo, hi, name in GROUPS:
        e = e.when((rank >= lo) & (rank < hi)).then(pl.lit(name))
    return e.otherwise(pl.lit(None, pl.String))


def _fallback(hs: np.ndarray) -> np.ndarray:
    """(D, 13) cross-sectional median of the positive estimates (as the event backtester)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        f = np.nanmedian(np.where(hs > 0, hs, np.nan), axis=2)
    return np.where(np.isfinite(f), f, 5e-4)


def measured_half_hours(sp: pl.DataFrame) -> pl.DataFrame:
    """5-minute buckets -> half hours: quoted weighted by quoted time, effective by volume."""
    b = sp.filter(pl.col("bucket") >= 0).with_columns((pl.col("bucket") // 6).alias("hh"))
    w = pl.col("valid_share").fill_null(0)
    q_ok = pl.col("quoted_hs_bps").is_not_null()
    e_ok = pl.col("eff_hs_bps").is_not_null() & (pl.col("eff_volume") > 0)
    return b.group_by("session_date", "security_id", "hh").agg(
        ((pl.col("quoted_hs_bps") * w).filter(q_ok).sum() / w.filter(q_ok).sum()).alias("quoted"),
        (
            (pl.col("eff_hs_bps") * pl.col("eff_volume")).filter(e_ok).sum()
            / pl.col("eff_volume").filter(e_ok).sum()
        ).alias("eff"),
        pl.col("eff_volume").sum().alias("eff_volume"),
        pl.col("volume").sum().alias("volume"),
    )


def frame(sp: pl.DataFrame | None = None, p: P.Panel | None = None) -> pl.DataFrame:
    """One row per sampled session, name (members and ETFs) and half hour."""
    sp = sp if sp is not None else pl.read_parquet(Q.OUT)
    p = p or P.cached()
    _, adv = C.daily_risk(p)
    built = set(B.years_built())
    meas = measured_half_hours(sp)
    meta = sp.select("security_id", "ticker", "is_etf").unique("security_id")
    out = []
    for y in sorted(sp["session_date"].dt.year().unique().to_list()):
        if y not in built:
            log.warning("bars5 %d not built; skipped", y)
            continue
        b = B.load_year(y, fields=("close", "ar_num", "ar_n"))
        prev = B.load_year(y - 1, fields=("ar_num", "ar_n")) if y - 1 in built else None
        hs = C.half_spread(b, prev).astype(np.float64)
        fb = _fallback(hs)
        floor = C.tick_floor(b)
        with np.errstate(invalid="ignore"):
            est = np.where(np.isfinite(hs) & (hs > 0), hs, fb[:, :, None])
            est = np.fmax(est, floor[:, None, :])
        mem = b.daily(p, p.member, False)
        a = np.where(mem, b.daily(p, adv), np.nan)
        # rank 0 = most liquid member that session
        order = np.argsort(np.argsort(-np.nan_to_num(a, nan=-np.inf), axis=1), axis=1)
        rank = np.where(mem & np.isfinite(a), order, -1)
        px = np.asarray(b.close[:, -1, :], dtype=np.float64)
        prev_px = np.vstack([np.full((1, b.N), np.nan), px[:-1]])
        days = sp.filter(pl.col("session_date").dt.year() == y)["session_date"].unique().sort()
        drow = {d: i for i, d in enumerate(b.dates.astype("datetime64[D]").tolist())}
        for d in days.to_list():
            i = drow.get(d)
            if i is None:
                continue
            n, h = b.N, B.NH
            out.append(
                pl.DataFrame(
                    {
                        "session_date": [d] * (n * h),
                        "security_id": np.repeat(np.array(b.ids), h),
                        "hh": np.tile(np.arange(h), n),
                        "ar": (hs[i].T.reshape(-1) * 1e4),
                        "est": (est[i].T.reshape(-1) * 1e4),
                        "floor": np.repeat(floor[i] * 1e4, h),
                        "rank": np.repeat(rank[i], h),
                        "price": np.repeat(prev_px[i], h),
                    }
                )
            )
    est_df = pl.concat(out).with_columns(
        pl.col("hh").cast(pl.Int32),
        pl.when(pl.col("rank") >= 0).then(pl.col("rank")).alias("rank"),
    )
    df = est_df.join(
        meas.with_columns(pl.col("hh").cast(pl.Int32)),
        on=["session_date", "security_id", "hh"],
        how="inner",
    )
    df = df.join(meta, on="security_id", how="left").with_columns(
        pl.when(pl.col("is_etf"))
        .then(pl.lit("ETF"))
        .otherwise(_group(pl.col("rank")))
        .alias("group"),
        pl.col("session_date").dt.year().alias("year"),
    )
    return df


# --------------------------------------------------------------------------- tables


def _stats(df: pl.DataFrame, by: Sequence[str]) -> pl.DataFrame:
    lr_e = (pl.col("eff") / pl.col("est")).log()
    lr_q = (pl.col("quoted") / pl.col("est")).log()
    return (
        df.group_by(by)
        .agg(
            pl.len().alias("n"),
            pl.col("ar").median().alias("ar_med"),
            pl.col("est").median().alias("est_med"),
            pl.col("quoted").median().alias("quoted_med"),
            pl.col("eff").median().alias("eff_med"),
            lr_q.median().exp().alias("quoted_over_est"),
            lr_e.median().exp().alias("eff_over_est"),
            pl.corr(pl.col("est").log(), pl.col("eff").log()).alias("corr_log"),
            (pl.col("eff") / pl.col("quoted")).median().alias("eff_over_quoted"),
        )
        .sort(by)
    )


def clean(df: pl.DataFrame) -> pl.DataFrame:
    """Rows usable for the comparison: an estimate and both measures, positive."""
    return df.filter(
        (pl.col("est") > 0)
        & (pl.col("quoted") > 0)
        & (pl.col("eff") > 0)
        & pl.col("est").is_finite()
        & (pl.col("eff_volume") > 0)
    )


# --------------------------------------------------------------------------- fits


def _design(df: pl.DataFrame, kind: str) -> np.ndarray:
    g = df["group"].to_numpy()
    gd = [np.asarray(g == name, float) for _, _, name in GROUPS]
    hd = [np.asarray(df["hh"].to_numpy() == h, float) for h in range(1, B.NH)]
    le = np.log(df["est"].to_numpy())
    ltick = np.log(df["floor"].to_numpy())
    if kind == "mult":
        return np.ones((df.height, 1))
    if kind == "mult_group":
        return np.column_stack(gd)
    if kind == "mult_group_hh":
        return np.column_stack([*gd, *hd])
    if kind == "loglinear":
        return np.column_stack([*gd, *hd, le])
    if kind == "loglinear_tick":
        return np.column_stack([*gd, *hd, le, ltick])
    raise ValueError(kind)


MULT_KINDS = ("mult", "mult_group", "mult_group_hh")
KINDS = ("none", *MULT_KINDS, "loglinear", "loglinear_tick")


def _offset(df: pl.DataFrame, kind: str) -> np.ndarray:
    """Pure multipliers are fitted on log(target / est): log(est) is their offset."""
    if kind in MULT_KINDS:
        return np.log(df["est"].to_numpy())
    return np.zeros(df.height)


def _members(df: pl.DataFrame) -> pl.DataFrame:
    return clean(df).filter(pl.col("group").is_not_null() & ~pl.col("is_etf"))


def fit(
    df: pl.DataFrame, target: str = "eff"
) -> tuple[pl.DataFrame, dict[str, tuple[np.ndarray, float]]]:
    """Fit each correction on members' half hours of 2012-2019 (least squares on logs, then
    a smearing factor so the mean predicted cost equals the mean measured cost in 2012-2019)
    and score it on 2012-2019 and on 2020-2021: R² of log(target), the median and mean
    absolute log error, and the ratio of the mean predicted cost to the mean measured cost.
    Returns the scores and, per model, (coefficients, smearing factor)."""
    m = _members(df)
    tr = m.filter(pl.col("year").is_in(list(TRAIN)))
    te = m.filter(pl.col("year").is_in(list(TEST)))
    rows, coefs = [], {}
    for kind in KINDS:
        y_tr = np.log(tr[target].to_numpy())
        if kind == "none":
            beta, smear = np.zeros(0), 1.0
        else:
            x = _design(tr, kind)
            beta = np.linalg.lstsq(x, y_tr - _offset(tr, kind), rcond=None)[0]
            pred = x @ beta + _offset(tr, kind)
            smear = float(np.exp(y_tr).mean() / np.exp(pred).mean())
        coefs[kind] = (beta, smear)
        for name, part in (("2012-2019", tr), ("2020-2021", te)):
            if part.is_empty():
                continue
            y = np.log(part[target].to_numpy())
            if kind == "none":
                pred = np.log(part["est"].to_numpy())
            else:
                pred = _design(part, kind) @ beta + _offset(part, kind) + np.log(smear)
            err = y - pred
            rows.append(
                {
                    "model": kind,
                    "sample": name,
                    "n": part.height,
                    "r2_log": 1 - np.var(err) / np.var(y),
                    "median_log_err": float(np.median(err)),
                    "mae_log": float(np.mean(np.abs(err))),
                    "cost_ratio": float(np.exp(pred).mean() / np.exp(y).mean()),
                }
            )
    return pl.DataFrame(rows), coefs


def multipliers(
    df: pl.DataFrame, target: str = "eff", by: Sequence[str] = ("group",)
) -> pl.DataFrame:
    """exp(median log(target / est)) by ``by`` on members 2012-2019: the multiplicative
    correction that makes the estimate right for the median name."""
    m = _members(df).filter(pl.col("year").is_in(list(TRAIN)))
    return (
        m.group_by(by)
        .agg(
            pl.len().alias("n"),
            (pl.col(target) / pl.col("est")).log().median().exp().alias("mult"),
            (pl.col(target).mean() / pl.col("est").mean()).alias("mean_ratio"),
        )
        .sort(by)
    )


# --------------------------------------------------------------------------- output


def md(df: pl.DataFrame, digits: int = 2) -> str:
    """A frame as a markdown table (floats rounded)."""
    cols = df.columns
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df.iter_rows():
        cells = []
        for v in r:
            if isinstance(v, float):
                cells.append("" if not np.isfinite(v) else f"{v:,.{digits}f}")
            elif isinstance(v, int) and not isinstance(v, bool):
                cells.append(f"{v:,}")
            else:
                cells.append("" if v is None else str(v))
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


def etf_table(sp: pl.DataFrame, df: pl.DataFrame) -> pl.DataFrame:
    """Per ETF: median over sessions of the whole-session measures, and of the estimate."""
    day = sp.filter(pl.col("is_etf") & (pl.col("bucket") == -1))
    est = (
        clean(df)
        .filter(pl.col("is_etf"))
        .group_by("ticker")
        .agg(pl.col("est").median().alias("est_med"), pl.col("ar").median().alias("ar_med"))
    )
    return (
        day.group_by("ticker")
        .agg(
            pl.len().alias("sessions"),
            pl.col("quoted_hs_bps").median().alias("quoted_med"),
            pl.col("eff_hs_bps").median().alias("eff_med"),
            pl.col("locked_share").median().alias("locked"),
        )
        .join(est, on="ticker", how="left")
        .sort("quoted_med")
    )


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    sp = pl.read_parquet(Q.OUT)
    df = frame(sp)
    out = config.DATA_DIR / "clean" / "intraday" / "quote_calibration_frame.parquet"
    df.write_parquet(out)
    c = clean(df).filter(~pl.col("is_etf"))
    with pl.Config(tbl_rows=60, tbl_cols=20, tbl_width_chars=250):
        for by in (["year"], ["group"], ["hh"]):
            print(md(_stats(c, by)), "\n")
        print(md(multipliers(df, "eff", ["group"]), 3), "\n")
        print(md(multipliers(df, "quoted", ["group"]), 3), "\n")
        res, coefs = fit(df, "eff")
        print(md(res, 3), "\n")
        print({k: (np.round(b, 3).tolist(), round(sm, 3)) for k, (b, sm) in coefs.items()})
        print(md(etf_table(sp, df)))


if __name__ == "__main__":
    main()
