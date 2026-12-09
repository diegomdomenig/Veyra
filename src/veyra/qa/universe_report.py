"""Universe (Phase 3) section of the data quality report."""

from __future__ import annotations

import polars as pl

from veyra import universe


def exits(u: pl.DataFrame) -> pl.DataFrame:
    """Why each member left: (formation_date, security_id, ticker, why). ``why`` is
    ``no_bar`` (stopped trading: merged, delisted or halted), an eligibility rule, or
    ``rank`` (fell outside the buffer)."""
    forms = u.select("formation_date").unique().sort("formation_date")
    nxt = forms.with_columns(pl.col("formation_date").shift(-1).alias("next_f")).drop_nulls()
    prev_members = u.filter("member").select("formation_date", "security_id", "ticker")
    left = (
        prev_members.join(nxt, on="formation_date")
        .join(
            u.select(pl.col("formation_date").alias("next_f"), "security_id", "reason", "member"),
            on=["next_f", "security_id"],
            how="left",
        )
        .filter(~pl.col("member").fill_null(False))
    )
    return left.select(
        pl.col("next_f").alias("formation_date"),
        "security_id",
        "ticker",
        pl.when(pl.col("member").is_null())
        .then(pl.lit("no_bar"))
        .otherwise(pl.coalesce("reason", pl.lit("rank")))
        .alias("why"),
    )


def section_universe() -> str:
    from veyra.qa.report import md_table

    p = universe.path()
    if not p.exists():
        return "## Universe\n\n_Not built yet: run `veyra universe`._\n"
    u = universe.load()
    m = u.filter("member")
    out = [
        f"## Universe: top {universe.SIZE} US common stocks\n",
        f"- {u['formation_date'].n_unique()} monthly formations, "
        f"{u['formation_date'].min()} to {u['formation_date'].max()}; "
        f"{m['security_id'].n_unique():,} securities were members at some point.\n"
        f"- Rules: type CS, not an ADR or fund, not a REIT (SIC {universe.REIT_SIC}) or partnership, "
        f"close >= ${universe.MIN_PRICE:g}, "
        f">= {universe.ADV_MIN_BARS}/{universe.ADV_WINDOW} and "
        f">= {universe.HISTORY_MIN_BARS}/{universe.HISTORY_WINDOW} sessions traded, no "
        f"suspect return in {universe.SUSPECT_WINDOW} sessions; ranked by "
        f"{universe.ADV_WINDOW}-session median dollar volume; members stay while ranked "
        f"<= {universe.BUFFER}.\n",
    ]
    per = (
        u.group_by("formation_date")
        .agg(
            pl.col("eligible").sum().alias("eligible"),
            pl.col("adv").filter(pl.col("member")).min().alias("min_member_adv_m"),
            pl.col("rank").filter(pl.col("member")).max().alias("worst_member_rank"),
            (
                pl.col("adv").filter(pl.col("member")).sum()
                / pl.col("adv").filter(pl.col("eligible")).sum()
            ).alias("adv_share"),
            pl.col("new_member").sum().alias("entries"),
        )
        .sort("formation_date")
        .with_columns(pl.col("min_member_adv_m") / 1e6)
    )
    ex = exits(u)
    yearly = (
        per.filter(pl.col("formation_date") > per["formation_date"].min())
        .group_by(pl.col("formation_date").dt.year().cast(pl.String).alias("year"))
        .agg(
            pl.col("eligible").last().alias("eligible_dec"),
            pl.col("min_member_adv_m").last().round(1).alias("min_adv_$m_dec"),
            pl.col("adv_share").last().round(3).alias("adv_share_dec"),
            pl.col("entries").sum(),
        )
        .join(
            ex.group_by(pl.col("formation_date").dt.year().cast(pl.String).alias("year")).agg(
                (pl.col("why") == "no_bar").sum().alias("exit_no_bar"),
                (pl.col("why") == "rank").sum().alias("exit_rank"),
                (~pl.col("why").is_in(["no_bar", "rank"])).sum().alias("exit_rule"),
            ),
            on="year",
            how="left",
        )
        .sort("year")
    )
    out.append(
        "\n### By year\n\n"
        "`adv_share` is the members' share of all eligible dollar volume. Exits: `no_bar` = "
        "stopped trading (merger, delisting, halt); `rule` = became ineligible (mostly price "
        "< $5); `rank` = fell below the buffer.\n\n" + md_table(yearly)
    )
    out.append(
        "\n### Why members left (all months)\n\n"
        + md_table(ex.group_by("why").len().sort("len", descending=True))
    )
    last = u.filter(pl.col("formation_date") == u["formation_date"].max())
    out.append(
        f"\n### Exclusions at the latest formation ({last['formation_date'][0]})\n\n"
        + md_table(
            last.group_by(pl.col("reason").fill_null("eligible")).len().sort("len", descending=True)
        )
    )
    dup = (
        m.filter(pl.col("cik").is_not_null())
        .group_by("formation_date", "cik")
        .agg(pl.col("ticker"))
        .filter(pl.col("ticker").list.len() > 1)
    )
    out.append(
        "\n### Share classes of one company in the same month\n\n"
        "Both classes are kept (e.g. GOOG/GOOGL); research code should treat them as one "
        "company where that matters.\n\n"
        + md_table(
            dup.filter(pl.col("formation_date") == u["formation_date"].max()).select(
                "cik", pl.col("ticker").list.join(", ")
            )
        )
    )
    return "\n".join(out)
