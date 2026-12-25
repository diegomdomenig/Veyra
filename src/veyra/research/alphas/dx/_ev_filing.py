"""Filing-behaviour event tables for the EV filing alphas (``dx/ev_filing.py``).

- FB1: reporting lag of each original 10-K / 10-Q (``data/clean/sec/filings.parquet``:
  ``report`` period end, EDGAR ``accepted``), against the firm's own habit for the same form;
  known at acceptance (15:30 ET rule, never before the filing date).
- FB4: quiet revisions of prior-period values in the SEC company facts
  (``data/clean/sec/facts.parquet``, every filing's values): a later 10-K/10-Q reporting a
  different value for a period an earlier filing already reported; known the day after the
  later filing (its acceptance by the 15:30 rule where ``filings.parquet`` has it).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.dx import _ev_common as E

FILINGS_PATH = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
FACTS_PATH = config.DATA_DIR / "clean" / "sec" / "facts.parquet"


def known_expr() -> pl.Expr:
    """First date a 15:30 ET decision can use a filing (``filings.known_from``), never before
    the filing date; the day after filing without an acceptance time."""
    from veyra.sec.filings import known_from

    return (
        pl.when(pl.col("accepted").is_not_null())
        .then(pl.max_horizontal(known_from(pl.col("accepted")), pl.col("filed")))
        .otherwise(pl.col("filed") + pl.duration(days=1))
    )


# --------------------------------------------------------------------------- FB1


# FB1 history window: a previous filing counts when known within HIST_DAYS calendar days
# (about 876 sessions) of the new one; with the longest hold (126 sessions) every FB1 value
# reads filings known within the 1,008-session cap of decision 12
HIST_DAYS = 1270


def lag_events(n_hist: int = 8, min_hist: int = 3, sd_floor: float = 2.0,
               hist_days: int = HIST_DAYS) -> pl.DataFrame:  # fmt: skip
    """Per original 10-K / 10-Q: lag = acceptance date (New York) - period end, in days; z =
    (lag - mean of the same form's previous lags) / max(their std, ``sd_floor``). The
    previous lags are those of the last ``n_hist`` filings of the form known within
    ``hist_days`` calendar days before this one, and not after it (10-Q: up to 8; 10-K: up
    to 3, one a year), at least ``min_hist`` of them (so a 10-K needs its three previous
    annual reports). A report period filed twice keeps the earliest acceptance (a null
    acceptance last). Rows: cik, form, report, known, lag, z."""
    f = (
        pl.scan_parquet(FILINGS_PATH)
        .filter(pl.col("form").is_in(["10-K", "10-Q"]) & pl.col("report").is_not_null())
        .collect()
        .with_columns(known_expr().alias("known"))
        .with_columns(
            pl.coalesce(
                pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date(),
                pl.col("filed"),
            ).alias("acc_d")
        )  # fmt: skip
        .with_columns((pl.col("acc_d") - pl.col("report")).dt.total_days().alias("lag"))
        .filter(pl.col("lag").is_between(1, 400))
        .sort("cik", "form", "report", "accepted", nulls_last=True)
        .unique(["cik", "form", "report"], keep="first", maintain_order=True)
    )
    grp = ["cik", "form"]
    # a previous period's filing counts only once known (a late one may come after this one)
    pk = [pl.col("known").shift(k).over(grp) for k in range(1, n_hist + 1)]
    prev = [
        pl.when(pk[k - 1].is_between(pl.col("known") - pl.duration(days=hist_days),
                                     pl.col("known")))
        .then(pl.col("lag").shift(k).over(grp).cast(pl.Float64))
        for k in range(1, n_hist + 1)
    ]  # fmt: skip
    f = f.with_columns(pl.concat_list(prev).list.drop_nulls().alias("h"))
    f = f.with_columns(
        pl.col("h").list.mean().alias("mu"),
        pl.col("h").list.std(ddof=1).alias("sd"),
        pl.col("h").list.len().alias("nh"),
    )
    f = f.filter(pl.col("nh") >= min_hist).with_columns(
        ((pl.col("lag") - pl.col("mu")) / pl.max_horizontal(pl.col("sd"), pl.lit(sd_floor)))
        .alias("z"))  # fmt: skip
    return f.drop_nulls("z").select("cik", "form", "report", "known", "lag", "z")


def lag_panel(p) -> np.ndarray:
    """(T, N) NaN except at each periodic filing's known session: minus its lag z."""
    ev = E.with_security(lag_events(), "cik")
    r = E.rows(p, ev["known"].to_numpy())
    c = E.cols(p, ev["security_id"].to_list())
    return E.scatter_nan(p, r, c, -np.clip(ev["z"].to_numpy(), -10, 10))


# --------------------------------------------------------------------------- FB4

FB4_ITEMS = ("net_income", "equity")


def revision_events(items: tuple[str, ...] = FB4_ITEMS, within_days: int = 460,
                    min_rel: float = 5e-4, down_w: float = 1.0, abs_w: float = 0.25,
                    ) -> pl.DataFrame:  # fmt: skip
    """FB4 per later filing (cik, accn, known): score = sum over ``items`` of
    min(d, 0) * ``down_w`` - |d| * ``abs_w``, with d the largest revision (later value - first
    reported value of the same item, XBRL tag, start and end, so a switch of tag is not a
    revision) over the filing's periods that ended within
    ``within_days`` of the filing, divided by total assets (latest first-reported value at or
    before the filing). Revisions under ``min_rel`` of assets are ignored; each d is clipped
    at +-0.1."""
    from veyra.sec.fundamentals import drop_dated_ahead

    lf = pl.scan_parquet(FACTS_PATH).filter(
        pl.col("item").is_in([*items, "assets"]) & pl.col("form").is_in(["10-K", "10-Q"])
    )
    fa = (
        drop_dated_ahead(lf.collect())
        .select("cik", "item", "tag", "start", "end", "val", "accn", "filed")
        .unique(["cik", "item", "tag", "start", "end", "accn"], keep="first", maintain_order=True)
    )
    assets = (fa.filter(pl.col("item") == "assets").sort("filed", "tag", "accn", "val")
              .unique(["cik", "end"], keep="first", maintain_order=True).select("cik", "end", "val", "filed")
              .rename({"val": "at", "end": "at_end", "filed": "at_filed"}))  # fmt: skip
    v = fa.filter(pl.col("item").is_in(list(items))).sort("filed", "accn", "val")
    first = v.unique(
        ["cik", "item", "tag", "start", "end"], keep="first", maintain_order=True
    ).select(
        "cik", "item", "tag", "start", "end", pl.col("val").alias("v0"), pl.col("filed").alias("f0")
    )
    later = v.join(first, on=["cik", "item", "tag", "start", "end"], how="inner", nulls_equal=True)
    later = later.filter(
        (pl.col("filed") > pl.col("f0"))
        & ((pl.col("filed") - pl.col("end")).dt.total_days() <= within_days)
    ).with_columns((pl.col("val") - pl.col("v0")).alias("dv"))
    later = later.filter(pl.col("dv") != 0)
    # total assets known at the later filing
    later = later.sort("filed").join_asof(
        assets.sort("at_filed", "at_end"), left_on="filed", right_on="at_filed", by="cik",
        strategy="backward")  # fmt: skip
    later = later.filter(pl.col("at") > 0).with_columns(
        (pl.col("dv") / pl.col("at")).clip(-0.1, 0.1).alias("d")
    )
    later = later.filter(pl.col("d").abs() >= min_rel)
    # equal sizes (many sit at the cap): the latest period first, then the downward one
    per = (later.with_columns(pl.col("d").abs().alias("ad"))
           .sort("ad", "end", "start", "d", "tag", descending=[True, True, True, False, False])
           .unique(["cik", "accn", "item"], keep="first", maintain_order=True))  # fmt: skip
    per = per.with_columns(
        (pl.min_horizontal(pl.col("d"), pl.lit(0.0)) * down_w - pl.col("ad") * abs_w)
        .alias("s"))  # fmt: skip
    ev = per.group_by("cik", "accn").agg(pl.col("s").sum(), pl.col("filed").first())
    acc = pl.scan_parquet(FILINGS_PATH).select("accn", "accepted").collect()
    acc = acc.unique("accn", keep="first", maintain_order=True)
    ev = (
        ev.sort("cik", "accn")
        .join(acc, on="accn", how="left")
        .with_columns(known_expr().alias("known"))
    )
    return ev.select("cik", "accn", "known", "s")


def revision_panel(p) -> np.ndarray:
    ev = E.with_security(revision_events(), "cik")
    r = E.rows(p, ev["known"].to_numpy())
    c = E.cols(p, ev["security_id"].to_list())
    return E.scatter(p, r, c, ev["s"].to_numpy())


# --------------------------------------------------------------------------- FB2 / FB8 / EV10


def form_panel(p, forms: list[str]) -> np.ndarray:
    """(T, N) number of filings of the given forms (by the issuer's CIK history) known at t."""
    f = (pl.scan_parquet(FILINGS_PATH).filter(pl.col("form").is_in(forms))
         .select("cik", "accn", "filed", "accepted").unique("accn").collect()
         .with_columns(known_expr().alias("known")))  # fmt: skip
    f = E.with_security(f, "cik")
    return E.scatter(p, E.rows(p, f["known"].to_numpy()), E.cols(p, f["security_id"].to_list()),
                     1.0)  # fmt: skip
