"""Independent checks of the clean layer against Massive's own adjusted data.

1. Splits: our split-adjusted close (close_clean * split_cum, scaled to today's share basis)
   against the API's ``adjusted=true`` daily closes, for a sample of liquid single-ticker
   securities. The ratio should be ~1 on every day; a step in the ratio is a split we and
   Massive disagree on (expected where we derived or inferred a factor Massive lacks).
2. Dividends: our cumulative dividend factor against the ``historical_adjustment_factor`` on
   each Massive dividend record (the product of (1 - D/prev_close) over that dividend and all
   later ones). And the other way round: Massive dividend records in any currency that the
   clean layer did not book (``dividends_without_bar``), which the factor comparison cannot
   see because it only looks at days we booked.
"""

from __future__ import annotations

import logging
import math
from datetime import date, datetime
from pathlib import Path

import polars as pl

from veyra import config
from veyra.clean import identity, prices
from veyra.ingest import bulk
from veyra.massive import MassiveClient

log = logging.getLogger(__name__)

MUST_INCLUDE = ["AAPL", "NVDA", "TSLA", "GE", "MSFT", "AMZN", "XOM", "JPM", "KO", "WMT"]
# Ordinary shares whose dividends Massive records partly in CAD or CHF (converted to USD).
MUST_INCLUDE += ["RY", "TD", "ENB", "CNI", "LOGI"]


def sample_securities(n: int = 40, seed: int = 7) -> pl.DataFrame:
    """Liquid common stocks that kept one ticker for their whole history."""
    m = identity.load_master().filter(
        (pl.col("type") == "CS")
        & (pl.col("tickers").list.n_unique() == 1)
        & (pl.col("n_bars") >= 750)
    )
    liq = (
        prices.scan()
        .filter(pl.col("date") >= date(2015, 1, 1))
        .group_by("security_id")
        .agg(pl.col("dollar_volume").median().alias("mdv"))
        .collect()
    )
    pool = m.join(liq, on="security_id").sort("mdv", descending=True).head(1500)
    must = pool.filter(pl.col("ticker").is_in(MUST_INCLUDE))
    rest = pool.filter(~pl.col("ticker").is_in(MUST_INCLUDE)).sample(
        max(0, n - must.height), seed=seed
    )
    return pl.concat([must, rest]).select("security_id", "ticker", "first_date", "last_date")


def check_splits(n: int = 40) -> pl.DataFrame:
    sample = sample_securities(n)
    ours_all = (
        prices.scan()
        .filter(pl.col("security_id").is_in(sample["security_id"].implode()))
        .select("security_id", "date", "close_clean", "split_cum", "split_factor", "split_inferred")
        .collect()
    )
    rows = []
    with MassiveClient() as client:
        for sid, ticker, d0, d1 in sample.iter_rows():
            api = client.fetch_all(
                f"/v2/aggs/ticker/{ticker}/range/1/day/{d0}/{d1}",
                {"adjusted": "true", "limit": 50000, "sort": "asc"},
            )
            if not api:
                rows.append({"security_id": sid, "ticker": ticker, "n_days": 0})
                continue
            # Bar timestamps are 00:00 ET of the session date, or (from 2026-12-07) 21:00 ET
            # of the previous evening; +6h maps both to the session date.
            a = pl.DataFrame(api).select(
                pl.from_epoch(pl.col("t") + 6 * 3600 * 1000, time_unit="ms")
                .dt.convert_time_zone("America/New_York")
                .dt.date()
                .alias("date"),
                pl.col("c").alias("api_close"),
            )
            ours = ours_all.filter(pl.col("security_id") == sid).sort("date")
            last_cum = ours["split_cum"][-1]
            j = (
                ours.with_columns(
                    (pl.col("close_clean") * pl.col("split_cum") / last_cum).alias("our_adj")
                )
                .join(a, on="date", how="inner")
                .with_columns((pl.col("our_adj") / pl.col("api_close")).log().alias("lr"))
            )
            # Days where the ratio steps: a split one side applies and the other does not.
            steps = j.with_columns(
                (pl.col("lr") - pl.col("lr").shift(1)).abs().alias("step")
            ).filter(pl.col("step") > math.log(1.02))
            rows.append(
                {
                    "security_id": sid,
                    "ticker": ticker,
                    "n_days": j.height,
                    "median_abs_dev": float(j["lr"].abs().median()),
                    "share_days_off_1pct": float((j["lr"].abs() > math.log(1.01)).mean()),
                    "n_steps": steps.height,
                    "step_dates": ", ".join(str(d) for d in steps["date"].head(5).to_list()),
                    "our_inferred_splits": int(ours["split_inferred"].sum()),
                }
            )
    return pl.DataFrame(rows)


def write_report(n: int = 40) -> Path:
    from veyra.qa.report import md_table

    splits = check_splits(n).sort("n_steps", descending=True)
    divs, missing = check_dividends(n)
    path = config.REPORTS_DIR / "validation.md"
    exact = splits.filter(pl.col("n_steps") == 0).height
    text = (
        "# Clean layer validation against Massive\n\n"
        f"Generated {datetime.now():%Y-%m-%d %H:%M}. Sample: {splits.height} liquid single-ticker "
        "common stocks (10 fixed large caps + a seeded random draw from the 1,500 most liquid).\n\n"
        "## Splits: our split-adjusted close vs API `adjusted=true`\n\n"
        f"**{exact} of {splits.height}** securities agree on every day (no step in the price "
        "ratio). A step marks a split one side applies and the other does not; steps where we "
        "inferred a split Massive lacks are expected.\n\n"
        + md_table(splits.drop("security_id"))
        + "\n## Dividends: our cumulative factor vs Massive `historical_adjustment_factor`\n\n"
        f"Median deviation across securities: {divs['median_abs_dev'].median():.2e} (log). "
        "Max deviations come from individual records (e.g. special dividends). "
        "`n_without_bar`: Massive records (any currency) whose bar has no dividend.\n\n"
        + md_table(divs)
        + "\n## Dividends: Massive records with no dividend on their bar\n\n"
        f"**{missing.height}** records; by currency: "
        + ", ".join(f"{c}: {k}" for c, k in missing.group_by("currency").len().sort("len").rows())
        + "\n\n"
        + md_table(missing.head(100))
    )
    path.write_text(text, encoding="utf-8")
    return path


def dividends_without_bar(records: pl.DataFrame, bars: pl.DataFrame) -> pl.DataFrame:
    """Massive dividend records the clean layer did not book: the ticker has a bar within
    ASOF_DAYS on or after the ex-date (as ``prices`` matches them) and that bar carries no
    dividend. Records whose ticker has no bar near the date (a foreign or OTC line) are not
    ours to book and are left out. ``records``: ticker, ex_date, cash_amount, currency;
    ``bars``: ticker, date, dividend."""
    keys = bars.select("ticker", pl.col("date").alias("bar_date"), "dividend").sort("bar_date")
    return (
        records.sort("ex_date")
        .join_asof(
            keys,
            left_on="ex_date",
            right_on="bar_date",
            by="ticker",
            strategy="forward",
            tolerance=f"{prices.ASOF_DAYS}d",
            check_sortedness=False,
        )
        .filter(pl.col("bar_date").is_not_null() & (pl.col("dividend").fill_null(0.0) <= 0))
        .sort("ticker", "ex_date")
    )


def check_dividends(n: int = 40) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Compare our cumulative dividend factor with Massive's per-dividend factor, and list
    Massive records (any currency) with no dividend on their bar. Returns (per-ticker
    summary, records without a dividend bar)."""
    sample = sample_securities(n)
    raw = (
        pl.scan_parquet(bulk.path_for("dividends"))
        .filter(pl.col("ticker").is_in(sample["ticker"].implode()))
        .select(
            "ticker",
            pl.col("ex_dividend_date").str.to_date(strict=False).alias("ex_date"),
            "cash_amount",
            "currency",
            "historical_adjustment_factor",
        )
        .collect()
    )
    d = raw.filter(pl.col("historical_adjustment_factor").is_not_null())
    bars = (
        prices.scan()
        .filter(pl.col("security_id").is_in(sample["security_id"].implode()))
        .select("security_id", "ticker", "date", "dividend", "close_clean", "split_factor")
        .collect()
        .sort("security_id", "date")
        .with_columns(pl.col("close_clean").shift(1).over("security_id").alias("prev"))
    )
    # Our factor on each ex-date bar: product over this and later dividend bars of (1 - D/prev).
    divbars = bars.filter(pl.col("dividend") > 0).with_columns(
        (1 - pl.col("dividend") / pl.col("prev")).alias("f")
    )
    ours = divbars.with_columns(
        pl.col("f").reverse().cum_prod().reverse().over("security_id").alias("our_factor")
    ).select("ticker", "date", "our_factor")
    j = (
        d.rename({"ex_date": "date"})
        .join(ours, on=["ticker", "date"], how="inner")
        .with_columns(
            (pl.col("our_factor") / pl.col("historical_adjustment_factor")).log().alias("lr")
        )
    )
    # The join above only sees days we booked; this anti-join shows the records we did not.
    missing = dividends_without_bar(raw.drop("historical_adjustment_factor"), bars)
    n_records = raw.group_by("ticker").agg(pl.len().alias("n_records"))
    n_missing = missing.group_by("ticker").agg(pl.len().alias("n_without_bar"))
    summary = (
        j.group_by("ticker")
        .agg(
            pl.len().alias("n_dividends"),
            pl.col("lr").abs().median().alias("median_abs_dev"),
            pl.col("lr").abs().max().alias("max_abs_dev"),
        )
        .join(n_records, on="ticker", how="full", coalesce=True)
        .join(n_missing, on="ticker", how="left")
        .with_columns(pl.col("n_without_bar").fill_null(0))
        .sort("n_without_bar", "max_abs_dev", descending=True, nulls_last=True)
    )
    return summary, missing
