"""Clean-layer (Phase 2) section of the data quality report."""

from __future__ import annotations

from datetime import date

import polars as pl

from veyra.clean import identity, prices

LIQUID_DV = 20e6  # "liquid" = previous-day dollar volume >= $20M (roughly top-1000 territory)


def section_clean() -> str:
    from veyra.qa.report import md_table

    if not identity.MASTER_PATH.exists():
        return "## Clean layer\n\n_Not built yet: run `veyra build all`._\n"
    master = identity.load_master()
    tmap = identity.load_ticker_map()
    out = ["## Clean layer: security master\n"]
    out.append(
        f"- {master.height:,} securities from {tmap.height:,} ticker segments; "
        f"{master.filter(pl.col('tickers').list.n_unique() > 1).height:,} securities span "
        "more than one ticker.\n"
    )
    out.append(
        "\n### Segment breaks (a reused ticker starts a new security)\n\n"
        + md_table(
            tmap.filter(pl.col("break_reason").is_not_null())
            .group_by("break_reason")
            .len()
            .sort("len", descending=True)
        )
        + "\n### Links (one security continues under a new ticker)\n\n"
        + md_table(
            tmap.filter(pl.col("link_reason").is_not_null())
            .group_by("link_reason")
            .len()
            .sort("len", descending=True)
        )
    )
    out.append(
        "\n### Inferred security type\n\n"
        + md_table(
            master.group_by("type", "type_source").len().sort("len", descending=True).head(25)
        )
    )

    # Common stocks trading at each year-end: compare with the raw snapshot CS counts, which
    # miss ~25% of names before 2016.
    bars = prices.scan()
    ye = (
        bars.select("date")
        .unique()
        .collect()
        .group_by(pl.col("date").dt.year().alias("y"))
        .agg(pl.col("date").max())
        .sort("y")
    )
    counts = (
        bars.filter(pl.col("date").is_in(ye["date"].implode()))
        .select("date", "security_id", "dollar_volume")
        .collect()
        .join(master.select("security_id", "type"), on="security_id")
        .group_by("date")
        .agg(
            (pl.col("type") == "CS").sum().alias("CS_trading"),
            (pl.col("type") == "ADRC").sum().alias("ADRC_trading"),
            (pl.col("type") == "ETF").sum().alias("ETF_trading"),
            ((pl.col("type") == "CS") & (pl.col("dollar_volume") >= LIQUID_DV))
            .sum()
            .alias("CS_dv_ge_20M"),
            pl.col("type").is_in(["UNKNOWN", "TEST"]).sum().alias("unknown_or_test"),
        )
        .sort("date")
    )
    out.append(
        "\n### Securities trading on each year's last session, by inferred type\n\n"
        + md_table(counts)
    )

    ev_path = prices.EVENTS_PATH
    if ev_path.exists():
        ev = pl.read_parquet(ev_path)
        liquid = ev.filter(pl.col("raw_dv") >= LIQUID_DV)
        kinds = [
            ("bad_close", "bad closes repaired"),
            ("split_inferred", "inferred splits"),
            ("split_rejected", "Massive split records rejected"),
            ("ret_suspect", "suspect returns (>5x, unexplained)"),
            ("dividend_dropped", "dividends rejected (contradicted by the price)"),
        ]
        rows = [
            {
                "event": label,
                "all": ev.filter(pl.col(c)).height,
                "liquid_(dv>=$20M)": liquid.filter(pl.col(c)).height,
            }
            for c, label in kinds
        ]
        rows.append(
            {
                "event": "derived spinoff factors",
                "all": ev.filter(pl.col("k_derived") != 1).height,
                "liquid_(dv>=$20M)": liquid.filter(pl.col("k_derived") != 1).height,
            }
        )
        cols = ["date", "ticker", "prev_close", "close", "close_clean", "split_factor", "ret"]
        out.append(
            "\n## Clean layer: price adjustments\n\n"
            + md_table(pl.DataFrame(rows))
            + "\nInferred splits on liquid names (review these):\n\n"
            + md_table(liquid.filter(pl.col("split_inferred")).select(cols), max_rows=25)
            + "\nRejected Massive split records on liquid names:\n\n"
            + md_table(
                liquid.filter(pl.col("split_rejected")).select(
                    "date", "ticker", "prev_close", "close", "k_api", "ret"
                ),
                max_rows=25,
            )
            + "\nSuspect returns on liquid names (not corrected; downstream must not hold "
            "positions across them):\n\n"
            + md_table(liquid.filter(pl.col("ret_suspect")).sort("ret").select(cols), max_rows=40)
        )

    # Cross-check total returns of a few well-known securities.
    checks = []
    for sid in ["SPY@2004-01-02", "AAPL@2004-01-02", "MSFT@2004-01-02", "KO@2004-01-02"]:
        s = (
            bars.filter(pl.col("security_id") == sid)
            .sort("date")
            .select("date", "close", "tr_index", "split_cum")
            .collect()
        )
        if s.is_empty():
            continue
        f, last = s.row(0, named=True), s.row(-1, named=True)
        yrs = (last["date"] - f["date"]).days / 365.25
        pr = last["close"] * last["split_cum"] / f["close"]
        checks.append(
            {
                "security": sid,
                "from": f["date"],
                "to": last["date"],
                "price_x": pr,
                "total_return_x": last["tr_index"],
                "price_cagr": pr ** (1 / yrs) - 1,
                "tr_cagr": last["tr_index"] ** (1 / yrs) - 1,
            }
        )
    out.append("\n### Total-return sanity check\n\n" + md_table(pl.DataFrame(checks)))
    out.append(
        f"\n_Cross-sectional checks use bars from {date(2004, 1, 2)} on; `veyra validate` "
        "compares against Massive's own adjusted series (reports/validation.md)._\n"
    )
    return "\n".join(out)
