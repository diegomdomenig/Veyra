"""Massive.com news (``GET /v2/reference/news``): the full archive, point in time.

**Download.** The archive is walked one calendar month of ``published_utc`` at a time (all
tickers, 1000 articles a page, following ``next_url``). Each month is kept raw, one article per
line, in ``data/raw/news/massive/YYYY-MM.jsonl.gz`` with a ``YYYY-MM.meta.json`` sidecar that
records when it was fetched. A month is complete once it was fetched ``GRACE`` after it ended;
complete months are skipped, the others (the current month, a crashed run) are fetched again,
so re-running is safe and cheap.

**Clean.** ``build`` turns the raw months into

- ``data/clean/news/massive_articles.parquet``: one row per article (id, published_utc,
  available_utc, known, known_published, publisher, author, title, description, article_url, keywords, tickers, insights as a list of
  ``{ticker, sentiment, sentiment_reasoning}``);
- ``data/clean/news/massive_article_tickers.parquet``: one row per (article, tagged ticker) with
  our ``security_id`` (ticker map segment containing the publication date, New York time; see
  ``map_security`` for the ``pre``/``stale`` fallbacks), the article's sentiment for that
  ticker, and ``known``.

**Point in time.** ``published_utc`` is the only timestamp: there is no updated/edited time,
and it is the source's publication time (GlobeNewswire URLs carry the release date and never
precede it), not when Massive ingested the article (the docs say the feed updates hourly).
``known`` is the first date a strategy deciding at 15:30 New York time can use the article:
published before 15:30 ET -> that day, else the next calendar day
(``veyra.sec.filings.known_from``; align to the next session downstream), applied not to
``published_utc`` but to ``available_utc``: Massive loads news in **hourly batches** (polled
every 5 minutes on 2026-12-10: nothing published 23:00-23:59 UTC appeared until the batch
landed between 23:57 and 00:02, then all of it at once, insights included), so an article
becomes visible at the end of its publication hour plus a few minutes. ``available_utc`` =
publication hour + ``INGEST_BATCH`` + ``INGEST_SLACK``; in effect the cutoff is 15:00 ET.
``known_published`` keeps the plain rule on ``published_utc`` for comparison.

**Coverage (verified 2026-12-10).** Despite the documented 2016-06 start, the archive is
essentially empty before 2021-04 (about 400 articles in 2016-2021Q1). The publisher mix
changes abruptly (Zacks absent 2024-08 to 2026-08, MarketWatch and Seeking Alpha gone after
2024, Benzinga and Investing.com gone after 2026-06), and nothing was backfilled. The
``insights`` (per-ticker LLM sentiment with reasoning) start at 2024-07-02 17:46 UTC with a
pipeline change (ids switched to 64-hex then) and cover every article since; older articles
were not re-processed, and the reasoning style drifts over time, so they look generated at
ingestion rather than re-generated later. Run ``report`` for the tables.

Run: ``uv run python -m veyra.news.massive_news download|build|report``.
"""

from __future__ import annotations

import argparse
import gzip
import json
import logging
import os
import uuid
from collections.abc import Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.filings import known_from

log = logging.getLogger(__name__)

ENDPOINT = "/v2/reference/news"
RAW_DIR = config.RAW_DIR / "news" / "massive"
CLEAN_DIR = config.DATA_DIR / "clean" / "news"
ARTICLES_PATH = CLEAN_DIR / "massive_articles.parquet"
TICKERS_PATH = CLEAN_DIR / "massive_article_tickers.parquet"
TICKER_MAP_PATH = config.DATA_DIR / "clean" / "ticker_map.parquet"
UNIVERSE_PATH = config.DATA_DIR / "universe" / "top1000.parquet"

HISTORY_START = date(2016, 6, 1)  # earliest article is 2016-06-22
PAGE_LIMIT = 1000  # API maximum
GRACE = timedelta(days=3)  # a month fetched this long after its end is not fetched again
PRE_DAYS = 7  # a tag may map to a security listing this many days after the article
STALE_DAYS = 180  # ... or to the last holder of a symbol that stopped trading this recently
INGEST_BATCH = timedelta(hours=1)  # Massive's news load cadence (docs: "updated hourly")
INGEST_SLACK = timedelta(minutes=10)  # the batch landed 0-5 minutes after the hour
WORKERS = 6  # months fetched in parallel (other jobs share the Massive rate limit)

INSIGHT_DTYPE = pl.List(
    pl.Struct({"ticker": pl.String, "sentiment": pl.String, "sentiment_reasoning": pl.String})
)
ARTICLE_SCHEMA = {
    "id": pl.String,
    "published_utc": pl.String,
    "publisher": pl.String,
    "author": pl.String,
    "title": pl.String,
    "description": pl.String,
    "article_url": pl.String,
    "amp_url": pl.String,
    "image_url": pl.String,
    "keywords": pl.List(pl.String),
    "tickers": pl.List(pl.String),
    "insights": INSIGHT_DTYPE,
}


# ---------------------------------------------------------------------------------- download


def month_starts(start: date, end: date) -> list[date]:
    """First day of every month from ``start``'s month to ``end``'s month, inclusive."""
    m, last = date(start.year, start.month, 1), date(end.year, end.month, 1)
    out = []
    while m <= last:
        out.append(m)
        m = next_month(m)
    return out


def next_month(m: date) -> date:
    return date(m.year + (m.month == 12), m.month % 12 + 1, 1)


def window(m: date) -> tuple[str, str]:
    """``published_utc`` bounds [gte, lt) of month ``m`` as RFC3339 UTC timestamps."""
    return f"{m:%Y-%m-%d}T00:00:00Z", f"{next_month(m):%Y-%m-%d}T00:00:00Z"


def raw_path(m: date, raw_dir: Path = RAW_DIR) -> Path:
    return raw_dir / f"{m:%Y-%m}.jsonl.gz"


def meta_path(m: date, raw_dir: Path = RAW_DIR) -> Path:
    return raw_dir / f"{m:%Y-%m}.meta.json"


def fetch_window(client, gte: str, lt: str, limit: int = PAGE_LIMIT) -> tuple[list[dict], int]:
    """Every article with ``gte <= published_utc < lt`` (oldest first, de-duplicated by id)
    and the number of pages it took."""
    params = {
        "published_utc.gte": gte,
        "published_utc.lt": lt,
        "order": "asc",
        "sort": "published_utc",
        "limit": limit,
    }
    seen: set[str] = set()
    rows: list[dict] = []
    pages = 0
    for page in client.paginate(ENDPOINT, params):
        pages += 1
        for r in page:
            if r.get("id") not in seen:
                seen.add(r.get("id"))
                rows.append(r)
    return rows, pages


def is_complete(m: date, raw_dir: Path = RAW_DIR) -> bool:
    """Whether month ``m`` was fetched at least ``GRACE`` after it ended."""
    mp = meta_path(m, raw_dir)
    if not (mp.exists() and raw_path(m, raw_dir).exists()):
        return False
    fetched = datetime.fromisoformat(json.loads(mp.read_text())["fetched_at"])
    end = datetime.combine(next_month(m), datetime.min.time(), tzinfo=UTC)
    return fetched >= end + GRACE


def _write_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        tmp.write_bytes(data)
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def download_month(client, m: date, raw_dir: Path = RAW_DIR) -> int:
    """Fetch month ``m`` and store it raw (articles first, then the sidecar)."""
    fetched_at = datetime.now(UTC)
    rows, pages = fetch_window(client, *window(m))
    lines = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    _write_atomic(raw_path(m, raw_dir), gzip.compress(lines.encode("utf-8")))
    meta = {"month": f"{m:%Y-%m}", "fetched_at": fetched_at.isoformat(), "n": len(rows)}
    _write_atomic(meta_path(m, raw_dir), json.dumps({**meta, "pages": pages}).encode())
    log.info("news %s: %d articles, %d pages", f"{m:%Y-%m}", len(rows), pages)
    return len(rows)


def download(
    start: date = HISTORY_START,
    end: date | None = None,
    workers: int = WORKERS,
    refresh: bool = False,
    client=None,
    raw_dir: Path = RAW_DIR,
) -> dict[str, int]:
    """Fetch every month from ``start`` to ``end`` (default: today) that is not complete yet
    (all of them with ``refresh``). Returns {month: articles} for the months fetched."""
    from veyra.massive.client import MassiveClient

    end = end or datetime.now(UTC).date()
    todo = [m for m in month_starts(start, end) if refresh or not is_complete(m, raw_dir)]
    log.info("news: %d months to fetch", len(todo))
    own = client is None
    client = client or MassiveClient(max_connections=workers)
    try:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            counts = list(ex.map(lambda m: download_month(client, m, raw_dir), todo))
    finally:
        if own:
            client.close()
    return {f"{m:%Y-%m}": n for m, n in zip(todo, counts, strict=True)}


# ------------------------------------------------------------------------------------- clean


def iter_raw(raw_dir: Path = RAW_DIR) -> Iterator[tuple[str, list[dict]]]:
    """(month, articles) of every stored month, oldest first."""
    for path in sorted(raw_dir.glob("*.jsonl.gz")):
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            yield path.name.removesuffix(".jsonl.gz"), [json.loads(line) for line in fh if line]


def _str_list(v: Any) -> list[str] | None:
    if not v:
        return None
    return [str(x) for x in v if x is not None]


def _article(r: dict) -> dict:
    ins = r.get("insights") or None
    if ins:
        ins = [
            {
                "ticker": i.get("ticker"),
                "sentiment": i.get("sentiment"),
                "sentiment_reasoning": i.get("sentiment_reasoning"),
            }
            for i in ins
        ]
    return {
        "id": r.get("id"),
        "published_utc": r.get("published_utc"),
        "publisher": (r.get("publisher") or {}).get("name"),
        "author": r.get("author"),
        "title": r.get("title"),
        "description": r.get("description"),
        "article_url": r.get("article_url"),
        "amp_url": r.get("amp_url"),
        "image_url": r.get("image_url"),
        "keywords": _str_list(r.get("keywords")),
        "tickers": _str_list(r.get("tickers")),
        "insights": ins,
    }


def available_at(
    published: pl.Expr, batch: timedelta | None = INGEST_BATCH, slack: timedelta = INGEST_SLACK
) -> pl.Expr:
    """When an article published at ``published`` (UTC) could be fetched live: the end of
    its ``batch`` window plus ``slack`` (``batch=None``: ``published + slack``)."""
    if batch is None:
        return published + pl.lit(slack)
    return published.dt.truncate(f"{int(batch.total_seconds())}s") + pl.lit(batch + slack)


def parse_articles(
    rows: Iterable[dict],
    batch: timedelta | None = INGEST_BATCH,
    slack: timedelta = INGEST_SLACK,
) -> pl.DataFrame:
    """Raw API articles -> one typed row per article, with ``available_utc`` and ``known``."""
    df = pl.DataFrame([_article(r) for r in rows], schema=ARTICLE_SCHEMA, orient="row")
    return (
        df.with_columns(
            pl.col("published_utc").str.to_datetime(time_zone="UTC", time_unit="us", strict=False),
        )
        .with_columns(
            available_at(pl.col("published_utc"), batch, slack).alias("available_utc"),
        )
        .with_columns(
            known_from(pl.col("available_utc")).alias("known"),
            known_from(pl.col("published_utc")).alias("known_published"),
            pl.col("tickers").list.len().fill_null(0).cast(pl.Int32).alias("n_tickers"),
            pl.col("insights").list.len().fill_null(0).cast(pl.Int32).alias("n_insights"),
        )
    )


def segments(ticker_map: pl.DataFrame) -> pl.DataFrame:
    """Ticker map segments (security_id, ticker, start_date, end_date); a segment still
    trading at the map's last date is left open-ended so today's news maps too."""
    last = ticker_map["end_date"].max()
    return ticker_map.select(
        "security_id",
        "ticker",
        "start_date",
        pl.when(pl.col("end_date") == last)
        .then(pl.lit(date(9999, 12, 31)))
        .otherwise(pl.col("end_date"))
        .alias("end_date"),
    )


def map_security(
    pairs: pl.DataFrame,
    ticker_map: pl.DataFrame,
    on: str = "date",
    pre_days: int = PRE_DAYS,
    stale_days: int = STALE_DAYS,
) -> pl.DataFrame:
    """``security_id`` and ``map_rule`` for each (ticker, ``on`` date) row of ``pairs``.

    - ``exact``: the ticker map segment of that ticker whose [start_date, end_date] contains
      the date;
    - ``pre``: else a segment starting within ``pre_days`` after it (IPO / listing news);
    - ``stale``: else the segment that ended most recently, within ``stale_days`` before it
      (news keeps using a symbol after a rename or delisting: SQ, SIVB).

    Every rule only looks at segments, so a reused symbol never maps to a later holder
    beyond ``pre_days``. Rows with no match get nulls."""
    seg = segments(ticker_map)
    keyed = pairs.select("ticker", on).with_row_index("_row")
    after = (pl.col("start_date") - pl.col(on)).dt.total_days()
    before = (pl.col(on) - pl.col("end_date")).dt.total_days()
    hit = (
        keyed.join(seg, on="ticker", how="inner")
        .with_columns(
            pl.when(pl.col(on).is_between(pl.col("start_date"), pl.col("end_date")))
            .then(pl.lit(0))
            .when(after.is_between(1, pre_days))
            .then(pl.lit(1))
            .when(before.is_between(1, stale_days))
            .then(pl.lit(2))
            .alias("_rank"),
            pl.when(after > 0).then(after).otherwise(before.clip(0)).alias("_gap"),
        )
        .filter(pl.col("_rank").is_not_null())
        .sort("_row", "_rank", "_gap")
        .unique("_row", keep="first")
        .select(
            "_row",
            "security_id",
            pl.col("_rank").replace_strict([0, 1, 2], ["exact", "pre", "stale"]).alias("map_rule"),
        )
    )
    return keyed.join(hit, on="_row", how="left").sort("_row").select("security_id", "map_rule")


def article_tickers(articles: pl.DataFrame, ticker_map: pl.DataFrame) -> pl.DataFrame:
    """One row per (article, tagged ticker), mapped to ``security_id`` on the publication
    date (New York time), with that ticker's sentiment from ``insights``."""
    pairs = (
        articles.select("id", "published_utc", "available_utc", "known", "n_tickers", "tickers")
        .explode("tickers")
        .rename({"tickers": "ticker"})
        .filter(pl.col("ticker").is_not_null())
        .unique(["id", "ticker"], keep="first", maintain_order=True)
        .with_columns(
            pl.col("published_utc").dt.convert_time_zone("America/New_York").dt.date().alias("date")
        )
    )
    sent = (
        articles.select("id", "insights")
        .explode("insights")
        .unnest("insights")
        .filter(pl.col("ticker").is_not_null())
        .unique(["id", "ticker"], keep="first")
        .select("id", "ticker", "sentiment", "sentiment_reasoning")
    )
    pairs = pl.concat([pairs, map_security(pairs, ticker_map)], how="horizontal")
    return pairs.join(sent, on=["id", "ticker"], how="left").select(
        "id",
        "ticker",
        "security_id",
        "map_rule",
        "published_utc",
        "available_utc",
        "known",
        "n_tickers",
        "sentiment",
        "sentiment_reasoning",
    )


def build(
    batch: timedelta | None = INGEST_BATCH,
    slack: timedelta = INGEST_SLACK,
    raw_dir: Path = RAW_DIR,
    articles_path: Path = ARTICLES_PATH,
    tickers_path: Path = TICKERS_PATH,
    ticker_map: pl.DataFrame | None = None,
) -> dict[str, int]:
    """Raw months -> the articles and article-tickers tables."""
    frames = [parse_articles(rows, batch, slack) for _, rows in iter_raw(raw_dir) if rows]
    if not frames:
        raise FileNotFoundError(f"no raw news under {raw_dir}; run download first")
    articles = (
        pl.concat(frames)
        .unique("id", keep="first", maintain_order=True)
        .sort("published_utc", "id")  # fmt: skip
    )
    if ticker_map is None:
        ticker_map = pl.read_parquet(TICKER_MAP_PATH)
    tickers = article_tickers(articles, ticker_map)
    write_parquet_atomic(articles, articles_path)
    write_parquet_atomic(tickers, tickers_path)
    stats = {
        "articles": articles.height,
        "article_tickers": tickers.height,
        "mapped": int(tickers["security_id"].is_not_null().sum()),
    }
    log.info("news build: %s", stats)
    return stats


# ------------------------------------------------------------------------------------ report


def _md(df: pl.DataFrame) -> str:
    cols = df.columns
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for row in df.iter_rows():
        cells = [f"{v:.3f}" if isinstance(v, float) else str(v) for v in row]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def report(
    articles_path: Path = ARTICLES_PATH,
    tickers_path: Path = TICKERS_PATH,
    universe_path: Path = UNIVERSE_PATH,
) -> str:
    """Coverage and quality of the news archive, as markdown."""
    a = pl.read_parquet(articles_path).with_columns(pl.col("published_utc").dt.year().alias("year"))
    t = pl.read_parquet(tickers_path).with_columns(pl.col("known").dt.year().alias("year"))
    out = ["# Massive news archive", ""]
    out += [
        f"{a.height:,} articles, {a['published_utc'].min()} to {a['published_utc'].max()}; "
        f"{t.height:,} article-ticker tags, {t['security_id'].is_not_null().mean():.1%} mapped "
        "to a security.",
        "",
    ]

    by_year = (
        a.group_by("year")
        .agg(
            pl.len().alias("articles"),
            pl.col("publisher").n_unique().alias("publishers"),
            (pl.col("n_tickers") == 0).mean().alias("no_ticker"),
            pl.col("n_tickers").median().alias("tickers_p50"),
            pl.col("n_tickers").quantile(0.99).alias("tickers_p99"),
            pl.col("n_tickers").max().alias("tickers_max"),
            (pl.col("n_tickers") >= 10).mean().alias("ge10_tickers"),
            (pl.col("n_insights") > 0).mean().alias("with_insights"),
            pl.col("keywords").is_not_null().mean().alias("with_keywords"),
        )
        .sort("year")
    )
    out += ["## Articles, ticker tags and insights by year", "", _md(by_year), ""]

    monthly = (
        a.group_by(pl.col("published_utc").dt.truncate("1mo").dt.date().alias("month"))
        .len()
        .sort("month")
    )
    out += ["## Articles per month", "", _md(monthly), ""]

    pubs = (
        a.group_by("publisher", "year")
        .len()
        .pivot("year", index="publisher", values="len", sort_columns=True)
        .fill_null(0)
    )
    pubs = pubs.with_columns(pl.sum_horizontal(pl.exclude("publisher")).alias("total")).sort(
        "total", descending=True
    )
    out += ["## Articles per publisher and year", "", _md(pubs), ""]

    # share of universe members with >= 1 article per month
    if universe_path.exists():
        u = pl.read_parquet(universe_path, columns=["security_id", "member", "effective_start"])
        u = (
            u.filter(pl.col("member"))
            .select("security_id", pl.col("effective_start").dt.truncate("1mo").alias("month"))
            .unique()
        )
        hits = (
            t.filter(pl.col("security_id").is_not_null())
            .select("security_id", pl.col("known").dt.truncate("1mo").alias("month"))
            .unique()
            .with_columns(pl.lit(True).alias("hit"))
        )
        lo, hi = monthly["month"].min(), monthly["month"].max()
        cov = (
            u.filter(pl.col("month").is_between(lo, hi))
            .join(hits, on=["security_id", "month"], how="left")
            .group_by(pl.col("month").dt.year().alias("year"))
            .agg(
                pl.col("hit").fill_null(False).mean().alias("member_months_with_news"),
                pl.len().alias("member_months"),
            )
            .sort("year")
        )
        out += [
            "## Universe members (top 1000) with at least one article in the month",
            "",
            _md(cov),
            "",
        ]

    # insight tickers that are not in the article's tickers list
    ins = a.select("id", "tickers", "insights").explode("insights").unnest("insights")
    ins = ins.filter(pl.col("ticker").is_not_null())
    if ins.height:
        stray = ins.filter(~pl.col("tickers").list.contains(pl.col("ticker"))).height
        sent = (
            ins.group_by(pl.col("sentiment"))
            .len()
            .sort("len", descending=True)
            .with_columns((pl.col("len") / pl.col("len").sum()).alias("share"))
        )
        first = a.filter(pl.col("n_insights") > 0)["published_utc"].min()
        out += [
            "## Insights",
            "",
            f"First article with insights: {first}. {ins.height:,} per-ticker insights; "
            f"{stray:,} name a ticker missing from the article's tickers.",
            "",
            _md(sent),
            "",
        ]

    unmapped = (
        t.filter(pl.col("security_id").is_null())
        .group_by("ticker")
        .len()
        .sort("len", descending=True)
        .head(25)
    )
    rules = (
        t.group_by(pl.col("map_rule").fill_null("unmapped"))
        .len()
        .with_columns((pl.col("len") / pl.col("len").sum()).alias("share"))
        .sort("len", descending=True)
    )
    bucket = (
        pl.when(pl.col("n_tickers") == 1)
        .then(pl.lit("1"))
        .when(pl.col("n_tickers") <= 3)
        .then(pl.lit("2-3"))
        .when(pl.col("n_tickers") <= 9)
        .then(pl.lit("4-9"))
        .when(pl.col("n_tickers") <= 49)
        .then(pl.lit("10-49"))
        .otherwise(pl.lit("50+"))
    )
    tags = (
        t.group_by(bucket.alias("tickers_on_article"))
        .agg(pl.col("id").n_unique().alias("articles"), pl.len().alias("tags"))
        .with_columns((pl.col("tags") / pl.col("tags").sum()).alias("tag_share"))
        .sort("tickers_on_article")
    )
    out += [
        "## Ticker tags",
        "",
        "Tags by how many tickers the article carries:",
        "",
        _md(tags),
        "",
        "Mapping rule of each tag:",
        "",
        _md(rules),
        "",
    ]
    dup_urls = a.filter(pl.col("article_url").is_duplicated())["article_url"].n_unique()
    by_time = a.select(
        (pl.col("published_utc").dt.second() == 0).mean().alias("whole_minute"),
        (pl.col("known_published") > pl.col("published_utc").dt.date())
        .mean()
        .alias("pub_next_day"),
        (pl.col("known") > pl.col("known_published")).mean().alias("batch_shifts_day"),
    )
    out += [
        "## Quality",
        "",
        f"Duplicate article_url values (same URL, different id): {dup_urls:,}.",
        "",
        _md(by_time),
        "",
        "Most frequent unmapped tickers:",
        "",
        _md(unmapped),
        "",
    ]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="python -m veyra.news.massive_news")
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("download", help="fetch missing/incomplete months (raw JSONL)")
    d.add_argument("--start", type=date.fromisoformat, default=HISTORY_START)
    d.add_argument("--end", type=date.fromisoformat, default=None)
    d.add_argument("--workers", type=int, default=WORKERS)
    d.add_argument("--refresh", action="store_true", help="re-fetch complete months too")
    b = sub.add_parser("build", help="raw -> clean parquet tables")
    b.add_argument("--no-batch", action="store_true", help="known from published_utc + slack only")
    b.add_argument("--slack-minutes", type=int, default=int(INGEST_SLACK.total_seconds() // 60))
    r = sub.add_parser("report", help="coverage and quality report (markdown)")
    r.add_argument("--out", type=Path, default=None)
    args = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if args.cmd == "download":
        got = download(args.start, args.end, args.workers, args.refresh)
        print(f"fetched {len(got)} months, {sum(got.values()):,} articles")
    elif args.cmd == "build":
        batch = None if args.no_batch else INGEST_BATCH
        print(build(batch=batch, slack=timedelta(minutes=args.slack_minutes)))
    else:
        text = report()
        if args.out:
            args.out.write_text(text, encoding="utf-8")
        print(text)


if __name__ == "__main__":
    main()
