"""Raw-layer data quality report → ``reports/data_quality.md``."""

from __future__ import annotations

import logging
from datetime import date, datetime
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest import bulk, events, grouped_daily, tickers
from veyra.ingest.storage import read_columns
from veyra.qa.nyse_calendar import holidays_between

log = logging.getLogger(__name__)

STOCK_TYPES = ["CS", "ADRC", "OS"]


def md_table(df: pl.DataFrame, max_rows: int = 60) -> str:
    if df.is_empty():
        return "_(none)_\n"
    df = df.head(max_rows)

    def fmt(v: object) -> str:
        if v is None:
            return ""
        if isinstance(v, float):
            return f"{v:,.4g}" if abs(v) < 1e4 else f"{v:,.0f}"
        if isinstance(v, int):
            return f"{v:,}"
        return str(v)

    lines = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * df.width]
    lines += ["| " + " | ".join(fmt(v) for v in row) + " |" for row in df.iter_rows()]
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- grouped daily


def section_grouped_daily() -> str:
    files = sorted(grouped_daily.DIR.glob("*/*.parquet"))
    if not files:
        return "## Grouped daily bars\n\n_No data on disk._\n"
    file_dates = [date.fromisoformat(f.stem) for f in files]
    lf = pl.scan_parquet(grouped_daily.DIR / "*" / "*.parquet")
    per_day = lf.group_by("date").agg(pl.len().alias("n")).collect()
    trading = set(per_day.get_column("date").to_list())
    empty = sorted(d for d in file_dates if d not in trading)
    start, end = min(file_dates), max(file_dates)
    hol = holidays_between(start, end)

    unexplained_empty = [d for d in empty if d not in hol]
    traded_holidays = sorted(d for d in trading if d in hol)
    missing_files = [
        d for d in grouped_daily.weekdays(start, end) if not grouped_daily.path_for(d).exists()
    ]

    out = ["## Grouped daily bars (unadjusted)\n"]
    out.append(
        f"- Range on disk: **{start} → {end}**; {len(files):,} weekday files; "
        f"**{len(trading):,} trading days**; {len(empty)} empty weekdays.\n"
        f"- Empty weekdays that are NYSE holidays or special closures: {len(empty) - len(unexplained_empty)}.\n"
        f"- **Empty weekdays NOT explained by the NYSE calendar (possible missing data): "
        f"{len(unexplained_empty)}** {', '.join(map(str, unexplained_empty[:30]))}\n"
        f"- NYSE holidays that nevertheless have bars: {len(traded_holidays)} "
        f"{', '.join(f'{d} ({hol[d]})' for d in traded_holidays[:20])}\n"
        f"- Weekdays in range with no file at all: {len(missing_files)}\n"
    )

    by_year = (
        per_day.with_columns(pl.col("date").dt.year().alias("year"))
        .group_by("year")
        .agg(
            pl.len().alias("trading_days"),
            pl.col("n").min().alias("min_tickers"),
            pl.col("n").median().cast(pl.Int64).alias("median_tickers"),
            pl.col("n").max().alias("max_tickers"),
        )
        .sort("year")
    )
    out.append("\n### Tickers per day, by year\n\n" + md_table(by_year))

    # Per-row sanity checks.
    checks = lf.select(
        pl.len().alias("rows"),
        pl.col("close").is_null().sum().alias("null_close"),
        (pl.col("close") <= 0).sum().alias("close_le_0"),
        (pl.col("high") < pl.col("low")).sum().alias("high_lt_low"),
        ((pl.col("close") > pl.col("high") * 1.0001) | (pl.col("close") < pl.col("low") * 0.9999))
        .sum()
        .alias("close_outside_hl"),
        ((pl.col("open") > pl.col("high") * 1.0001) | (pl.col("open") < pl.col("low") * 0.9999))
        .sum()
        .alias("open_outside_hl"),
        (pl.col("volume") <= 0).sum().alias("volume_le_0"),
        pl.col("vwap").is_null().sum().alias("null_vwap"),
        pl.col("transactions").is_null().sum().alias("null_transactions"),
        pl.col("ticker").n_unique().alias("distinct_tickers"),
    ).collect()
    out.append("\n### Bar sanity checks (all rows)\n\n" + md_table(checks))

    out.append(_big_moves_vs_splits(lf))
    return "\n".join(out)


def _big_moves_vs_splits(lf: pl.LazyFrame) -> str:
    """Large unadjusted close-to-close moves, and how many line up with a known split.

    Measured on liquid rows only (previous-day dollar volume ≥ $5M), the names the universe
    will actually contain. A big move on a split date is expected in unadjusted data; one
    without a split is either real news, or a split missing from the splits dataset.
    """
    px = (
        lf.select("date", "ticker", "close", "volume")
        .sort("ticker", "date")
        .with_columns(
            pl.col("close").shift(1).over("ticker").alias("prev_close"),
            (pl.col("close") * pl.col("volume")).shift(1).over("ticker").alias("prev_dv"),
        )
        .filter(pl.col("prev_close").is_not_null() & (pl.col("prev_dv") >= 5e6))
        .with_columns((pl.col("close") / pl.col("prev_close")).alias("ratio"))
        .filter((pl.col("ratio") > 1.5) | (pl.col("ratio") < 0.5))
        .collect()
    )
    split_path = bulk.path_for("splits")
    if split_path.exists():
        splits = (
            pl.read_parquet(
                split_path, columns=["ticker", "execution_date", "split_from", "split_to"]
            )
            .with_columns(pl.col("execution_date").str.to_date(strict=False).alias("date"))
            .select(
                "ticker", "date", (pl.col("split_from") / pl.col("split_to")).alias("split_ratio")
            )
            .unique(["ticker", "date"])
        )
        px = px.join(splits, on=["ticker", "date"], how="left")
    else:
        px = px.with_columns(pl.lit(None, pl.Float64).alias("split_ratio"))

    px = px.with_columns(
        (
            pl.col("split_ratio").is_not_null()
            & ((pl.col("ratio") / pl.col("split_ratio")).log().abs() < 0.4)
        ).alias("explained_by_split")
    )
    summary = (
        px.with_columns(pl.col("date").dt.year().alias("year"))
        .group_by("year")
        .agg(
            pl.len().alias("big_moves"),
            pl.col("explained_by_split").sum().alias("explained_by_split"),
        )
        .with_columns((pl.col("big_moves") - pl.col("explained_by_split")).alias("unexplained"))
        .sort("year")
    )
    worst = (
        px.filter(~pl.col("explained_by_split"))
        .with_columns(pl.col("ratio").log().abs().alias("abs_log_ratio"))
        .sort("abs_log_ratio", descending=True)
        .select("date", "ticker", "prev_close", "close", "ratio", "split_ratio")
    )
    return (
        "\n### Large unadjusted moves (|close/prev_close| > 1.5x or < 0.5x, prev-day $vol ≥ $5M)\n\n"
        "A move on a known split date is expected in unadjusted data. Unexplained moves are either "
        "real (bankruptcies, buyouts, biotech readouts) or a split missing from the splits data.\n\n"
        + md_table(summary)
        + "\nLargest unexplained moves:\n\n"
        + md_table(worst, max_rows=25)
    )


# --------------------------------------------------------------------------- tickers


def section_tickers() -> str:
    out = ["## Ticker reference data\n"]
    snaps = sorted(tickers.SNAP_DIR.glob("*.parquet"))
    if snaps:
        df = read_columns(snaps, ["snapshot_date", "ticker", "type", "composite_figi", "cik"])
        by_snap = (
            df.with_columns(pl.col("snapshot_date").str.to_date().dt.year().alias("year"))
            .group_by("year", "snapshot_date")
            .agg(
                pl.len().alias("all_types"),
                (pl.col("type") == "CS").sum().alias("CS"),
                pl.col("type").is_in(["ADRC", "OS"]).sum().alias("ADRC_OS"),
                (pl.col("type") == "ETF").sum().alias("ETF"),
                pl.col("type").is_null().sum().alias("type_null"),
                ((pl.col("type") == "CS") & pl.col("composite_figi").is_null())
                .sum()
                .alias("CS_no_figi"),
                ((pl.col("type") == "CS") & pl.col("cik").is_null()).sum().alias("CS_no_cik"),
            )
            .sort("snapshot_date")
            .group_by("year", maintain_order=True)
            .last()  # one row per year (December snapshot) keeps the table short
            .drop("year")
        )
        out.append(
            f"### Point-in-time snapshots\n\n{len(snaps)} month-end snapshots "
            f"({snaps[0].stem} → {snaps[-1].stem}). Year-end snapshot shown per year:\n\n"
            + md_table(by_snap)
        )
    else:
        out.append("_No snapshots on disk._\n")

    try:
        mdir = tickers.latest_master_dir()
        frames = []
        for label in ("active", "inactive"):
            p = mdir / f"{label}.parquet"
            if p.exists():
                frames.append(
                    read_columns([p], ["type", "delisted_utc"]).with_columns(
                        pl.lit(label).alias("status")
                    )
                )
        m = pl.concat(frames)
        by_type = (
            m.group_by("status", "type")
            .agg(pl.len().alias("n"))
            .sort("status", "n", descending=[False, True])
            .filter(pl.col("type").is_in(STOCK_TYPES + ["ETF", "PFD", "WARRANT", "UNIT"]))
        )
        delist_years = (
            m.filter((pl.col("status") == "inactive") & pl.col("type").is_in(STOCK_TYPES))
            .with_columns(pl.col("delisted_utc").str.slice(0, 4).alias("delist_year"))
            .group_by("delist_year")
            .agg(pl.len().alias("n"))
            .sort("delist_year")
        )
        out.append(
            f"\n### Current ticker master ({mdir.name})\n\n"
            + md_table(by_type)
            + "\nInactive stock-type tickers by delisting year (survivorship check: "
            "these must exist back to 2004):\n\n" + md_table(delist_years)
        )
    except RuntimeError:
        out.append("_No ticker master on disk._\n")

    if events.PATH.exists():
        ev = pl.read_parquet(events.PATH)
        n_figi = ev.get_column("composite_figi").n_unique()
        with_ev = ev.filter(pl.col("event_type").is_not_null())
        out.append(
            f"\n### Ticker events\n\n- FIGIs queried: {n_figi:,}\n"
            f"- FIGIs with ≥1 event: {with_ev.get_column('composite_figi').n_unique():,}\n"
            f"- FIGIs with ≥2 ticker_change events (an actual symbol change): "
            f"{with_ev.filter(pl.col('event_type') == 'ticker_change').group_by('composite_figi').len().filter(pl.col('len') >= 2).height:,}\n"
        )
    return "\n".join(out)


# --------------------------------------------------------------------------- corporate actions


def section_corporate_actions() -> str:
    out = ["## Corporate actions\n"]
    sp = bulk.path_for("splits")
    if sp.exists():
        s = pl.read_parquet(sp)
        out.append(
            f"### Splits: {s.height:,} rows, "
            f"{s['execution_date'].min()} → {s['execution_date'].max()}\n\n"
            + md_table(s.group_by("adjustment_type").len().sort("len", descending=True))
            + f"\nRows with execution_date ≥ 2004: "
            f"{s.filter(pl.col('execution_date') >= '2004-01-01').height:,}\n"
        )
    dp = bulk.path_for("dividends")
    if dp.exists():
        d = pl.read_parquet(dp)
        out.append(
            f"\n### Dividends: {d.height:,} rows, "
            f"{d['ex_dividend_date'].min()} → {d['ex_dividend_date'].max()}\n\n"
            + md_table(d.group_by("distribution_type").len().sort("len", descending=True))
            + "\n"
            + md_table(
                d.select(
                    pl.col("cash_amount").is_null().sum().alias("null_cash_amount"),
                    (pl.col("cash_amount") <= 0).sum().alias("cash_amount_le_0"),
                    pl.col("ex_dividend_date").is_null().sum().alias("null_ex_date"),
                    pl.col("historical_adjustment_factor").is_null().sum().alias("null_adj_factor"),
                    (pl.col("currency") != "USD").sum().alias("non_usd"),
                )
            )
        )
    return "\n".join(out)


# --------------------------------------------------------------------------- financials & filings


def section_financials() -> str:
    out = ["## Financial statements\n"]
    for name in bulk.GROUPS["financials"]:
        p = bulk.path_for(name)
        if not p.exists():
            out.append(f"_{name}: not on disk._\n")
            continue
        f = pl.read_parquet(p)
        lag = (
            f.with_columns(
                (
                    pl.col("filing_date").str.to_date(strict=False)
                    - pl.col("period_end").str.to_date(strict=False)
                )
                .dt.total_days()
                .alias("lag_days")
            )
            .group_by("timeframe")
            .agg(
                pl.len().alias("rows"),
                pl.col("cik").n_unique().alias("ciks"),
                pl.col("period_end").min().alias("first_period"),
                pl.col("period_end").max().alias("last_period"),
                pl.col("lag_days").median().alias("median_lag_days"),
                (pl.col("lag_days") > 120).mean().alias("share_lag_gt_120d"),
            )
            .sort("timeframe")
        )
        out.append(f"### {name}: {f.height:,} rows\n\n" + md_table(lag))
    out.append(
        "\n`lag_days` = filing_date − period_end. A long lag means `filing_date` is a later "
        "filing (e.g. next year's 10-Q that repeats the period), not when the numbers were first "
        "public. Phase 2 must use original filing dates from the filing index.\n"
    )

    fp = bulk.path_for("filings_index")
    if fp.exists():
        fi = pl.read_parquet(fp)
        out.append(
            f"\n## SEC filing index: {fi.height:,} rows, "
            f"{fi['filing_date'].min()} → {fi['filing_date'].max()}\n\n"
            + md_table(fi.group_by("form_type").len().sort("len", descending=True))
            + f"\nRows with null ticker: {fi['ticker'].null_count():,} "
            f"({fi['ticker'].null_count() / max(fi.height, 1):.0%}); join on CIK.\n"
        )
    return "\n".join(out)


def write_report(path: Path | None = None) -> Path:
    path = path or config.REPORTS_DIR / "data_quality.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    parts = [
        "# Veyra raw data quality report\n",
        f"Generated {datetime.now().strftime('%Y-%m-%d %H:%M')} from `{config.RAW_DIR}`.\n",
    ]
    from veyra.qa.clean_report import section_clean
    from veyra.qa.universe_report import section_universe

    for fn in (
        section_grouped_daily,
        section_tickers,
        section_corporate_actions,
        section_financials,
        section_clean,
        section_universe,
    ):
        log.info("qa: %s", fn.__name__)
        parts.append(fn())
    path.write_text("\n".join(parts), encoding="utf-8")
    return path
