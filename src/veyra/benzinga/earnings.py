"""Benzinga earnings calendar (Massive ``/benzinga/v1/earnings``), point in time.

One record per company and fiscal period: release ``date`` and ``time`` (New York local
time, see below), ``date_status`` (projected / confirmed), consensus ``estimated_eps`` and
``estimated_revenue``, the actuals, surprises, the year-ago ``previous_*`` values, the EPS
method (gaap / adj / ffo), fiscal period and an ``importance`` score. Records start in 2011
(dense from 2012) and include scheduled releases a year ahead.

Download (``download``): the whole table is ~300k rows and comes in a few 50k pages, so a
full snapshot is cheap; later runs fetch only records with ``last_updated`` since the
previous run. Raw pages are kept as gzipped JSON lines under ``data/raw/benzinga/earnings``
(``snapshot_<UTC stamp>`` and ``update_<UTC stamp>``). The table is live: a record whose
date changes while pages are read can appear twice or be missed, so every snapshot is
followed by an update pass from its start time, and the latest version of each
``benzinga_id`` wins.

Build (``build``) -> ``data/clean/benzinga/earnings.parquet``:

- ``announced_at`` (UTC) = ``date`` + ``time`` read as America/New_York local time. The docs
  say "EST" but the times are wall-clock with daylight saving (checked against 8-K
  acceptance times, which are exact UTC: the offset to the 8-K does not move by an hour
  between summer and winter). ``time == 00:00:00`` means unknown (common before 2015): then
  ``announced_at`` is null and the release is assumed after the close.
- ``known``: first session a strategy deciding at 15:30 New York time (12:30 on an early
  close) can use it (``veyra.sec.filings.known_from`` rolled to a session); unknown time ->
  session after ``date``. ``known_best`` takes the 8-K's date instead when an 8-K item 2.02
  was accepted within a day of ``date`` and the Benzinga time is unknown or before
  ``TIMES_RELIABLE_FROM`` (the volume reaction agrees with it 79% of the time pre-2015,
  against 70% for Benzinga's own; equal from 2015). Otherwise, when the 8-K item 2.02 matched
  from a day before to ``SEC_WINDOW_DAYS`` after ``date`` is known later than Benzinga's
  time, ``known_best`` keeps Benzinga's only when a Benzinga article in the Earnings channel
  about the security confirms the release point in time (``news_confirmed``: about at most
  ``CONFIRM_MAX_TICKERS`` tickers, published from Benzinga's time to ``CONFIRM_AFTER`` after
  it, before the 8-K, itself known by Benzinga's ``known``); else it takes the later 8-K
  (``known_best_source`` says which). An 8-K 2-7 days after Benzinga's date is the same
  release with a wrong Benzinga date more often than not: volume spikes only on the 8-K's
  session for 7.5% of them, 0% where both agree. Use ``known_best`` for trading.
- ``security_id``: Benzinga's ticker is the company's *latest* one (Meta's 2012 releases are
  under META), so the security is found two ways: the one trading under the ticker on the
  release date (``pit``) and the latest holder of the ticker if it was listed on that date
  (``latest``); when they differ the company names decide.
- EPS fields are adjusted for some splits *after* the release (Apple's Q4 2012 0.31 is
  $8.67/28). ``*_eps_raw`` undo that with our split factors: the value in the share basis
  of the release date, comparable with that day's price. See ``unadjust``.
- Audit against SEC 8-K item 2.02 (exact acceptance time): ``sec_accepted``, ``sec_known``,
  ``sec_gap_days`` and agreement flags.
"""

from __future__ import annotations

import logging
import math
import re
from datetime import UTC, date, datetime, timedelta
from fractions import Fraction
from pathlib import Path

import polars as pl

from veyra import config
from veyra.benzinga import common
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

ENDPOINT = "/benzinga/v1/earnings"
RAW_DIR = common.RAW_DIR / "earnings"
PATH = common.CLEAN_DIR / "earnings.parquet"
PAGE = 50_000
UPDATE_MARGIN = timedelta(days=1)  # incremental pulls start this long before the last run

NY = "America/New_York"
SPLITS_PATH = config.DATA_DIR / "clean" / "price_events.parquet"
SEC_WINDOW_DAYS = 7  # an 8-K item 2.02 this close to the Benzinga date is the same release
SEC_TOL = 1.35  # SEC and restated Benzinga EPS within this ratio pick the split factor
CIK_GRACE_DAYS = 62  # security_ciks months are month-end snapshots
# Before 2015 Benzinga's release times are often missing or wrong; known_best then takes the
# 8-K's date when one was filed within a day (checked against volume spikes, see README).
TIMES_RELIABLE_FROM = date(2015, 1, 1)
# An 8-K item 2.02 known after Benzinga's time (accepted from a day before to SEC_WINDOW_DAYS
# after Benzinga's date) overrides it unless a Benzinga Earnings-channel article on the
# security, published this soon after Benzinga's time, confirms the release.
# 2015-2023 (table of 2026-12-10, 8-K within a day only): 1,155 releases with the 8-K later;
# 554 confirmed (about 79% with the volume spike on Benzinga's day, against 57-60%
# unconfirmed), 601 moved to the 8-K. 2011-2023 (table of 2026-12-17): 2,102 releases with EPS
# and the 8-K 2-7 days after Benzinga's date kept Benzinga's date; 7.5% had the volume spike
# only on the 8-K's session, 0% where both agree: now the 8-K wins unless confirmed.
CONFIRM_CHANNEL = "earnings"  # lower case
# Articles from Benzinga's stated time on (an article minutes before can be a preview) to
# CONFIRM_AFTER after it, about at most CONFIRM_MAX_TICKERS tickers (not a roundup).
CONFIRM_AFTER = timedelta(minutes=60)
CONFIRM_MAX_TICKERS = 2

EPS_COLS = ("actual_eps", "estimated_eps", "previous_eps", "eps_surprise")
FLOAT_COLS = EPS_COLS + (
    "eps_surprise_percent",
    "actual_revenue",
    "estimated_revenue",
    "previous_revenue",
    "revenue_surprise",
    "revenue_surprise_percent",
)
STR_COLS = (
    "benzinga_id",
    "ticker",
    "company_name",
    "currency",
    "date_status",
    "fiscal_period",
    "eps_method",
    "revenue_method",
    "notes",
)


# ---------------------------------------------------------------- download


def _stamp(t: datetime) -> str:
    return t.strftime("%Y%m%dT%H%M%SZ")


def _parse_stamp(p: Path) -> datetime:
    return datetime.strptime(p.name.split("_", 1)[1].split(".")[0], "%Y%m%dT%H%M%SZ").replace(
        tzinfo=UTC
    )


def raw_files(raw_dir: Path = RAW_DIR) -> list[Path]:
    """Raw files from the latest snapshot on, oldest first."""
    files = sorted(raw_dir.glob("*_*.jsonl.gz"), key=_parse_stamp)
    snaps = [i for i, f in enumerate(files) if f.name.startswith("snapshot_")]
    return files[snaps[-1] :] if snaps else []


def _pull(client, params: dict) -> list[dict]:
    return client.fetch_all(ENDPOINT, {"limit": PAGE, **params})


def download(client=None, full: bool = False, raw_dir: Path = RAW_DIR) -> int:
    """Fetch a full snapshot (first run or ``full``) or the records updated since the last
    run. Returns the number of records written."""
    from veyra.massive.client import MassiveClient

    own = client is None
    client = client or MassiveClient()
    try:
        files = raw_files(raw_dir)
        n = 0
        if full or not files:
            start = datetime.now(UTC)
            rows = _pull(client, {"sort": "date.asc"})
            n += common.write_jsonl_gz(rows, raw_dir / f"snapshot_{_stamp(start)}.jsonl.gz")
            log.info("earnings snapshot: %d records", len(rows))
            since = start - timedelta(hours=1)
        else:
            since = _parse_stamp(files[-1]) - UPDATE_MARGIN
        start = datetime.now(UTC)
        rows = _pull(
            client,
            {"last_updated.gte": since.strftime("%Y-%m-%dT%H:%M:%SZ"), "sort": "last_updated.asc"},
        )
        n += common.write_jsonl_gz(rows, raw_dir / f"update_{_stamp(start)}.jsonl.gz")
        log.info("earnings update since %s: %d records", since, len(rows))
        return n
    finally:
        if own:
            client.close()


def load_raw(raw_dir: Path = RAW_DIR) -> pl.DataFrame:
    """Latest version of every record (from the latest snapshot and the updates after it)."""
    rows: list[dict] = []
    for i, f in enumerate(raw_files(raw_dir)):
        rows += [{**r, "_file": i} for r in common.read_jsonl_gz(f)]
    if not rows:
        raise FileNotFoundError(f"no Benzinga earnings snapshot in {raw_dir}")
    return pl.DataFrame(rows, infer_schema_length=None)


# ---------------------------------------------------------------- parsing


def parse(raw: pl.DataFrame, cal: pl.Series) -> pl.DataFrame:
    """Typed records, one per ``benzinga_id``, with ``announced_at`` and ``known``."""
    df = raw
    for c in STR_COLS + ("time", "date", "last_updated"):
        if c not in df.columns:
            df = df.with_columns(pl.lit(None, pl.String).alias(c))
    for c in FLOAT_COLS:
        if c not in df.columns:
            df = df.with_columns(pl.lit(None, pl.Float64).alias(c))
    if "_file" not in df.columns:
        df = df.with_columns(pl.lit(0).alias("_file"))
    df = (
        df.with_columns(
            pl.col("date").str.to_date(strict=False),
            pl.col("last_updated").str.to_datetime(time_zone="UTC", strict=False),
            pl.col("time").str.to_time("%H:%M:%S", strict=False),
            pl.col("importance").cast(pl.Int8, strict=False)
            if "importance" in df.columns
            else pl.lit(None, pl.Int8).alias("importance"),
            pl.col("fiscal_year").cast(pl.Int16, strict=False)
            if "fiscal_year" in df.columns
            else pl.lit(None, pl.Int16).alias("fiscal_year"),
            *[pl.col(c).cast(pl.Float64, strict=False) for c in FLOAT_COLS],
            *[pl.col(c).cast(pl.String) for c in STR_COLS],
        )
        .sort("benzinga_id", "last_updated", "_file", nulls_last=False)
        .unique("benzinga_id", keep="last", maintain_order=True)
        .drop_nulls("date")
        .with_columns(
            (pl.col("time").is_not_null() & (pl.col("time") != pl.time(0, 0, 0))).alias(
                "time_known"
            ),
            common.norm_ticker(pl.col("ticker")).alias("ticker_norm"),
        )
        .with_columns(announced_at(pl.col("date"), pl.col("time"), pl.col("time_known")))
    )
    return df.with_columns(
        pl.when(pl.col("time_known"))
        .then(common.known_session(pl.col("announced_at"), cal))
        .otherwise(common.roll_to_session(pl.col("date") + pl.duration(days=1), cal))
        .alias("known"),
        (pl.col("last_updated").dt.date() - pl.col("date"))
        .dt.total_days()
        .alias("updated_after_days"),
    )


def announced_at(d: pl.Expr, t: pl.Expr, time_known: pl.Expr) -> pl.Expr:
    """``date`` + ``time`` as New York wall-clock time (with DST), in UTC; null if the time
    is unknown."""
    local = d.dt.combine(t.fill_null(pl.time(0, 0, 0)))
    utc = local.dt.replace_time_zone(
        NY, ambiguous="earliest", non_existent="null"
    ).dt.convert_time_zone("UTC")
    return pl.when(time_known).then(utc).alias("announced_at")


# ---------------------------------------------------------------- securities

_STOP = {
    "inc", "corp", "corporation", "co", "company", "ltd", "plc", "the", "class", "common",
    "stock", "shares", "holdings", "holding", "group", "sa", "nv", "llc", "lp", "and", "of",
    "new", "a", "b", "c", "de", "com", "ordinary", "series",
}  # fmt: skip


def name_tokens(name: str | None) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", (name or "").lower()) if w not in _STOP}


def name_score(a: str | None, b: str | None) -> float:
    ta, tb = name_tokens(a), name_tokens(b)
    return len(ta & tb) / len(ta) if ta and tb else 0.0


def map_securities(
    df: pl.DataFrame, tmap: pl.DataFrame, grace: int = common.TICKER_GRACE_DAYS
) -> pl.DataFrame:
    """Add ``security_id`` and ``map_method`` (pit / latest / name / none) to records with
    ``ticker_norm``, ``date`` and ``company_name``."""
    span = tmap.group_by("security_id").agg(
        pl.col("start_date").min().alias("_first"),
        pl.col("end_date").max().alias("_last"),
        pl.col("name").sort_by("end_date").drop_nulls().last().alias("_name"),
    )
    keys = df.select(pl.col("ticker_norm").alias("ticker"), "date").unique()
    pit = common.map_pit(keys, tmap, grace).rename({"security_id": "_pit"})
    latest = (
        tmap.sort("start_date")
        .group_by("ticker")
        .agg(pl.col("security_id").last().alias("_latest"))
    )
    m = (
        pit.join(latest, on="ticker", how="left")
        .join(span.rename({"security_id": "_latest"}), on="_latest", how="left")
        .with_columns(
            pl.when(
                (pl.col("_first") - pl.duration(days=grace) <= pl.col("date"))
                & (pl.col("date") <= pl.col("_last") + pl.duration(days=grace))
            )
            .then(pl.col("_latest"))
            .alias("_latest")
        )
        .select("ticker", "date", "_pit", "_latest")
    )
    out = df.join(
        m.rename({"ticker": "ticker_norm"}), on=["ticker_norm", "date"], how="left"
    ).with_columns(
        pl.when(pl.col("_pit").is_null() & pl.col("_latest").is_null())
        .then(pl.lit("none"))
        .when(pl.col("_latest").is_null())
        .then(pl.lit("pit"))
        .when(pl.col("_pit").is_null() | (pl.col("_pit") == pl.col("_latest")))
        .then(pl.lit("latest"))
        .otherwise(pl.lit("name"))
        .alias("map_method")
    )
    # Conflicts: the ticker belonged to another security on the date. Keep whichever
    # security's name matches Benzinga's company name better (ties go to the latest holder).
    names = dict(span.select("security_id", "_name").iter_rows())
    conf = out.filter(pl.col("map_method") == "name").select(
        "benzinga_id", "company_name", "_pit", "_latest"
    )
    pick = {
        bid: (p if name_score(cn, names.get(p)) > name_score(cn, names.get(la)) else la)
        for bid, cn, p, la in conf.iter_rows()
    }
    pick_df = pl.DataFrame(
        {"benzinga_id": list(pick), "_pick": list(pick.values())},
        schema={"benzinga_id": pl.String, "_pick": pl.String},
    )
    return (
        out.join(pick_df, on="benzinga_id", how="left")
        .with_columns(pl.coalesce("_pick", "_latest", "_pit").alias("security_id"))
        .drop("_pit", "_latest", "_pick")
    )


# ---------------------------------------------------------------- splits


def is_share_split(f: float | None) -> bool:
    """A real split or reverse split: a simple ratio (denominator <= 4) at least 5:4 either
    way. Excludes the small stock dividends and spin-off factors that ``price_events`` also
    carries (Benzinga does not adjust EPS for those)."""
    if f is None or f <= 0:
        return False
    g = f if f >= 1 else 1 / f
    if g < 1.24:
        return False
    return abs(float(Fraction(g).limit_denominator(4)) / g - 1) < 0.001


def load_splits(path: Path = SPLITS_PATH) -> pl.DataFrame:
    """(security_id, date, split): new shares per old share effective that session."""
    s = (
        pl.read_parquet(path, columns=["security_id", "date", "split_factor"])
        .filter(pl.col("split_factor").is_not_null() & (pl.col("split_factor") != 1.0))
        .rename({"split_factor": "split"})
    )
    return s.filter(pl.col("split").map_elements(is_share_split, return_dtype=pl.Boolean))


def sec_quarter_eps(df: pl.DataFrame, fund: pl.DataFrame) -> pl.DataFrame:
    """(benzinga_id, sec_eps): the SEC quarterly EPS (as first reported, so in the share
    basis of the time) of the quarter a release reports: the latest quarter ending in the
    120 days before ``date`` whose 10-Q/10-K was filed between 3 days before and 75 days
    after it. ``fund``: cik, item, end, value, filed (``data/clean/sec/fundamentals``)."""
    q = fund.filter(pl.col("item") == "eps_q").select("cik", "end", "value", "filed")
    return (
        df.select("benzinga_id", "cik", "date")
        .drop_nulls("cik")
        .join(q, on="cik")
        .filter(
            (pl.col("end") < pl.col("date"))
            & (pl.col("end") >= pl.col("date") - pl.duration(days=120))
            & (pl.col("filed") >= pl.col("date") - pl.duration(days=3))
            & (pl.col("filed") <= pl.col("date") + pl.duration(days=75))
        )
        .sort("end")
        .unique("benzinga_id", keep="last")
        .select("benzinga_id", pl.col("value").alias("sec_eps"))
    )


def subset_products(splits: list[float], max_splits: int = 8) -> list[float]:
    """Distinct products of every subset of ``splits`` (1.0 for the empty one). Benzinga
    sometimes applies only some later splits (NVDA's 2011 EPS reflect the 2024 10:1 but not
    the 2021 4:1)."""
    ks = {1.0}
    for f in splits[-max_splits:]:
        ks |= {round(k * f, 10) for k in ks}
    return sorted(ks)


def unadjust(df: pl.DataFrame, splits: pl.DataFrame) -> pl.DataFrame:
    """Undo Benzinga's adjustment for later splits.

    Benzinga restates EPS for some later splits but not consistently: checked against SEC
    quarterly EPS, a record reflects the splits up to its ``last_updated`` in ~89% of cases
    (only ~68% reflect every split to date; its "Split Adjusted" notes are unreliable).
    So each record's factor is the product of some subset of the later splits (1, s1, s2,
    s1*s2, ...): the one that brings ``actual_eps`` within ``SEC_TOL`` of the SEC figure when
    ``sec_eps`` is present and decides clearly (``split_source = "sec"``), else the splits up
    to ``last_updated`` (``"last_updated"``); ``"none"`` when no split followed.

    Adds ``split_after`` and ``<eps col>_raw`` = value x split_after, the value in the share
    basis of the release date."""
    has_sec = "sec_eps" in df.columns
    rows = df.select(
        "benzinga_id", "security_id", "date", pl.col("last_updated").dt.date().alias("_lu")
    ).drop_nulls("security_id")
    later = (
        rows.join(splits.rename({"date": "_sd"}), on="security_id")
        .filter(pl.col("_sd") > pl.col("date"))
        .sort("benzinga_id", "_sd")
    )
    k_lu = (
        later.filter(pl.col("_sd") <= pl.col("_lu"))
        .group_by("benzinga_id")
        .agg(pl.col("split").product().alias("_k_lu"))
    )
    out = df.join(k_lu, on="benzinga_id", how="left").with_columns(
        pl.col("benzinga_id").is_in(later["benzinga_id"].implode()).alias("_later")
    )
    if has_sec:
        cand = (
            later.group_by("benzinga_id")
            .agg(pl.col("split"))
            .with_columns(
                pl.col("split")
                .map_elements(subset_products, return_dtype=pl.List(pl.Float64))
                .alias("k")
            )
            .select("benzinga_id", "k")
            .explode("k")
        )
        fit = (
            cand.join(df.select("benzinga_id", "actual_eps", "sec_eps"), on="benzinga_id")
            .filter((pl.col("actual_eps") * pl.col("sec_eps")) > 0)
            .with_columns(
                (pl.col("sec_eps") / (pl.col("actual_eps") * pl.col("k")))
                .abs()
                .log()
                .abs()
                .alias("_d")
            )
            .sort("benzinga_id", "_d")
            .group_by("benzinga_id")
            .agg(
                pl.col("k").first().alias("_k_sec"),
                pl.col("_d").first().alias("_d1"),
                pl.col("_d").get(1, null_on_oob=True).fill_null(float("inf")).alias("_d2"),
            )
            .filter((pl.col("_d1") < math.log(SEC_TOL)) & (pl.col("_d2") - pl.col("_d1") > 0.1))
            .select("benzinga_id", "_k_sec")
        )
        out = out.join(fit, on="benzinga_id", how="left")
    else:
        out = out.with_columns(pl.lit(None, pl.Float64).alias("_k_sec"))
    return (
        out.with_columns(
            pl.when(~pl.col("_later"))
            .then(pl.lit(1.0))
            .otherwise(pl.coalesce("_k_sec", pl.col("_k_lu").fill_null(1.0)))
            .alias("split_after"),
            pl.when(~pl.col("_later"))
            .then(pl.lit("none"))
            .when(pl.col("_k_sec").is_not_null())
            .then(pl.lit("sec"))
            .otherwise(pl.lit("last_updated"))
            .alias("split_source"),
        )
        .with_columns(*[(pl.col(c) * pl.col("split_after")).alias(f"{c}_raw") for c in EPS_COLS])
        .drop("_k_lu", "_k_sec", "_later")
    )


# ---------------------------------------------------------------- SEC audit


def _session_part(ts_utc: pl.Expr) -> pl.Expr:
    t = ts_utc.dt.convert_time_zone(NY).dt.time()
    return (
        pl.when(t < pl.time(9, 30))
        .then(pl.lit("pre"))
        .when(t < pl.time(16, 0))
        .then(pl.lit("day"))
        .otherwise(pl.lit("post"))
    )


def attach_cik(df: pl.DataFrame, ciks: pl.DataFrame) -> pl.DataFrame:
    """Add ``cik``: the security's CIK around the release date (``security_ciks``: one row
    per security and CIK with the first and last month it held it; the master CIK wins
    ties)."""
    c = (
        df.select("benzinga_id", "security_id", "date")
        .drop_nulls("security_id")
        .join(ciks.select("security_id", "cik", "first", "last", "master"), on="security_id")
        .with_columns(
            pl.max_horizontal(
                (pl.col("first") - pl.col("date")).dt.total_days(),
                (pl.col("date") - pl.col("last")).dt.total_days(),
                pl.lit(0),
            ).alias("_dist")
        )
        .filter(pl.col("_dist") <= CIK_GRACE_DAYS)
        .sort("_dist", pl.col("master").not_())
        .unique("benzinga_id", keep="first")
        .select("benzinga_id", "cik")
    )
    return df.join(c, on="benzinga_id", how="left")


def sec_audit(df: pl.DataFrame, filings: pl.DataFrame) -> pl.DataFrame:
    """Match each record with a ``cik`` to the nearest 8-K item 2.02 of that CIK within
    ``SEC_WINDOW_DAYS`` and add ``sec_accepted``, ``sec_gap_days`` (8-K New York date minus
    ``date``), ``sec_minus_bz_minutes`` and ``sec_session_agree`` (both before the open,
    both in the session, or both after the close).

    ``filings``: cik, accepted, form, items (``data/clean/sec/filings.parquet``)."""
    from veyra.sec.filings import EARNINGS_ITEM

    ann = (
        filings.filter(
            pl.col("form").is_in(["8-K", "8-K/A"])
            & pl.col("items").str.contains(EARNINGS_ITEM, literal=True)
        )
        .drop_nulls("accepted")
        .select("cik", pl.col("accepted").alias("sec_accepted"), pl.col("form").alias("_form"))
        .with_columns(pl.col("sec_accepted").dt.convert_time_zone(NY).dt.date().alias("_sd"))
    )
    noon = (
        pl.col("date")
        .dt.combine(pl.time(12, 0))
        .dt.replace_time_zone(NY)
        .dt.convert_time_zone("UTC")
    )
    m = (
        df.select("benzinga_id", "cik", "date", pl.coalesce("announced_at", noon).alias("_ref"))
        .drop_nulls("cik")
        .join(ann, on="cik")
        .filter((pl.col("_sd") - pl.col("date")).dt.total_days().abs() <= SEC_WINDOW_DAYS)
        .with_columns(
            (pl.col("sec_accepted") - pl.col("_ref")).dt.total_seconds().abs().alias("_d"),
            (pl.col("_form") != "8-K").alias("_amend"),  # originals first among equals
        )
        .sort("_d", "_amend")
        .unique("benzinga_id", keep="first")
        .select(
            "benzinga_id",
            "sec_accepted",
            (pl.col("_sd") - pl.col("date")).dt.total_days().cast(pl.Int16).alias("sec_gap_days"),
        )
    )
    return df.join(m, on="benzinga_id", how="left").with_columns(
        (pl.col("sec_accepted") - pl.col("announced_at"))
        .dt.total_minutes()
        .cast(pl.Int32)
        .alias("sec_minus_bz_minutes"),
        (_session_part(pl.col("announced_at")) == _session_part(pl.col("sec_accepted"))).alias(
            "sec_session_agree"
        ),
    )


# ---------------------------------------------------------------- news confirmation


def load_confirming_news(security_ids: pl.Series | None = None) -> pl.DataFrame | None:
    """Benzinga articles in the Earnings channel (security_id, published, known, n_tickers),
    not backdated (``news.BACKDATED_LAG_DAYS``); None when the news tables are not built."""
    from veyra.benzinga import news as N

    if not (N.INDEX_PATH.exists() and N.TICKERS_PATH.exists()):
        return None
    idx = (
        pl.scan_parquet(N.INDEX_PATH)
        .filter(
            pl.col("channels")
            .list.eval(pl.element().str.to_lowercase())
            .list.contains(CONFIRM_CHANNEL)
            & (pl.col("id_lag_days") < N.BACKDATED_LAG_DAYS)
        )
        .select("id")
    )
    t = pl.scan_parquet(N.TICKERS_PATH).select(
        "id", "security_id", "published", "known", "n_tickers"
    )
    t = t.filter(pl.col("security_id").is_not_null())
    if security_ids is not None:
        t = t.filter(pl.col("security_id").is_in(security_ids.drop_nulls().unique().implode()))
    return (
        t.join(idx, on="id", how="semi")
        .select("security_id", "published", "known", "n_tickers")
        .collect()
    )


def news_confirmed(df: pl.DataFrame, news: pl.DataFrame | None) -> pl.Series:
    """Per row of ``df`` (benzinga_id, security_id, announced_at, known, sec_accepted): whether
    an article of ``news`` (security_id, published, known, n_tickers) on the security, about
    at most ``CONFIRM_MAX_TICKERS`` tickers (not a roundup), was published within
    [announced_at, announced_at + ``CONFIRM_AFTER``] (not before: a preview), before
    ``sec_accepted``, and was itself known by the release's ``known``: the release was public
    by then without the 8-K. Point in time: only articles usable at the release's session
    count."""
    if news is None or news.height == 0 or df.height == 0:
        return pl.Series("bz_confirmed", [False] * df.height, dtype=pl.Boolean)
    c = (
        df.select("benzinga_id", "security_id", "announced_at", "known", "sec_accepted")
        .drop_nulls(["security_id", "announced_at", "known"])
        .join(
            news.select("security_id", "published", pl.col("known").alias("_nk"), "n_tickers"),
            on="security_id",
        )
        .filter(
            pl.col("published").is_between(
                pl.col("announced_at"), pl.col("announced_at") + CONFIRM_AFTER
            )
            & (pl.col("n_tickers") <= CONFIRM_MAX_TICKERS)
            & (pl.col("sec_accepted").is_null() | (pl.col("published") < pl.col("sec_accepted")))
            & (pl.col("_nk") <= pl.col("known"))
        )
        .select("benzinga_id")
        .unique()
    )
    return df["benzinga_id"].is_in(c["benzinga_id"].implode()).alias("bz_confirmed")


def best_known(df: pl.DataFrame, news: pl.DataFrame | None) -> pl.DataFrame:
    """Add ``known_best`` and ``known_best_source`` (``sec`` / ``benzinga`` /
    ``benzinga_news``) from known, sec_known, sec_gap_days, time_known, date (see the module
    docstring). Never earlier than an 8-K matched from a day before to ``SEC_WINDOW_DAYS``
    after ``date`` unless a point-in-time article confirms Benzinga's earlier time. An 8-K
    more than a day *before* ``date`` never moves ``known_best`` earlier."""
    near = pl.col("sec_gap_days").is_between(-1, 1)
    sec_first = near & (~pl.col("time_known") | (pl.col("date") < TIMES_RELIABLE_FROM))
    sec_later = pl.col("sec_gap_days").is_between(-1, SEC_WINDOW_DAYS) & (
        pl.col("sec_known") > pl.col("known")
    )
    df = df.with_columns(news_confirmed(df, news))
    return (
        df.with_columns(
            pl.when(sec_first)
            .then(pl.lit("sec"))
            .when(sec_later & ~pl.col("bz_confirmed"))
            .then(pl.lit("sec"))
            .when(sec_later)
            .then(pl.lit("benzinga_news"))
            .otherwise(pl.lit("benzinga"))
            .alias("known_best_source")
        )
        .with_columns(
            pl.when(pl.col("known_best_source") == "sec")
            .then(pl.col("sec_known"))
            .otherwise(pl.col("known"))
            .alias("known_best")
        )
        .drop("bz_confirmed")
    )


# ---------------------------------------------------------------- build


def build(raw_dir: Path = RAW_DIR, path: Path = PATH) -> pl.DataFrame:
    from veyra.sec import ciks as sec_ciks
    from veyra.sec.filings import _per_cik, known_from
    from veyra.sec.fundamentals import FUND_PATH

    cal = common.sessions()
    df = parse(load_raw(raw_dir), cal)
    df = map_securities(df, common.ticker_map())
    df = attach_cik(df, pl.read_parquet(sec_ciks.PATH))
    df = sec_audit(df, _per_cik(columns=["accn", "cik", "accepted", "form", "items"]))
    fund = pl.read_parquet(FUND_PATH, columns=["cik", "item", "end", "value", "filed"])
    df = df.join(sec_quarter_eps(df, fund), on="benzinga_id", how="left")
    df = unadjust(df, load_splits())
    df = df.with_columns(
        common.roll_to_session(known_from(pl.col("sec_accepted")), cal).alias("sec_known")
    ).with_columns(
        (pl.col("sec_gap_days") == 0).alias("sec_same_day"),
        (pl.col("known") == pl.col("sec_known")).alias("sec_known_agree"),
    )
    news = load_confirming_news(df["security_id"])
    if news is None:
        log.warning("benzinga news not built: 8-Ks later than Benzinga's time all win")
    df = best_known(df, news)
    log.info("known_best sources: %s", dict(df["known_best_source"].value_counts().iter_rows()))
    cols = [
        "benzinga_id", "security_id", "map_method", "ticker", "company_name", "cik",
        "date", "time", "time_known", "announced_at", "known", "known_best",
        "known_best_source", "date_status",
        "fiscal_year", "fiscal_period", "currency", "importance", "eps_method",
        "revenue_method",
        *EPS_COLS, "split_after", "split_source", *[f"{c}_raw" for c in EPS_COLS], "sec_eps",
        "eps_surprise_percent", "actual_revenue", "estimated_revenue", "previous_revenue",
        "revenue_surprise", "revenue_surprise_percent", "notes", "last_updated",
        "updated_after_days", "sec_accepted", "sec_known", "sec_gap_days", "sec_same_day",
        "sec_session_agree", "sec_known_agree", "sec_minus_bz_minutes",
    ]  # fmt: skip
    df = df.select(cols).sort("date", "ticker")
    write_parquet_atomic(df, path)
    log.info("benzinga earnings: %d records -> %s", df.height, path)
    return df
