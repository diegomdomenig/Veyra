"""Benzinga news (Massive ``/benzinga/v2/news``), point in time.

About 3 million articles from April 2009 (dense from 2010; ~250k a year since 2021), each
with ``published`` and ``last_updated`` (UTC), title, teaser, author, url, HTML ``body``,
``channels``, ``tags`` and the ``tickers`` it is about (as they were at publication: Meta is
FB until June 2022, META after). Some articles are headline-only (empty body).

Download (``download``): one gzipped JSON-lines file per publication month under
``data/raw/benzinga/news/<year>/<YYYY-MM>.jsonl.gz``, fetched with ``published`` range
filters and cursor pages. ``manifest.json`` records when each month was fetched; a month is
final once fetched ``FINAL_AFTER`` days after it ended, so reruns fetch only the recent ones.

Build (``build``):

- ``data/clean/benzinga/news.parquet``: one row per article (latest version), without the
  body: id, published, last_updated, known, title, teaser, author, url, channels, tags,
  tickers, body_len, and ``id_lag_days`` (see below).
- ``data/clean/benzinga/news_body/<year>.parquet``: id, body (HTML as delivered;
  ``html_to_text`` strips it).
- ``data/clean/benzinga/news_tickers.parquet``: id, ticker, security_id, published, known,
  n_tickers. The security is the one trading under the ticker on the New York publication
  date (``common.map_pit``); exchange-prefixed symbols (``TSX:WEED``, ``X:BTCUSD``) stay
  unmapped.

``known`` = first session a strategy deciding at 15:30 New York time (12:30 on an early
close) can use the article.

Is ``published`` trustworthy? Benzinga ids are issued in order, so an article whose id is
much newer than the ids of articles published around it was inserted later with an earlier
date. ``id_lag_days`` measures that (days from ``published`` until the typical id caught up
with the article's id): over 7 days for under 0.3% of articles, nearly all in 2009-2011;
2,126 of 1.92M articles in 2012-2023 have 2 or more. Such an article (``id_lag_days >=
BACKDATED_LAG_DAYS``) was not public at ``published``: its ``known`` is the first session
after the day its id was reached (``published`` date + ``id_lag_days``), in this table and in
``news_tickers.parquet``, so every consumer of ``known`` gets it. Consumers that place
articles by ``published`` themselves must floor at ``known``.

The index keeps each article's latest version: ``published``, ``title``, ``channels`` and
``tickers`` are those of that version (not necessarily what the first version said).
``last_updated`` equals ``published`` for ~98% of articles since 2012.
"""

from __future__ import annotations

import html
import json
import logging
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import polars as pl

from veyra.benzinga import common
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

ENDPOINT = "/benzinga/v2/news"
RAW_DIR = common.RAW_DIR / "news"
MANIFEST = "manifest.json"
INDEX_PATH = common.CLEAN_DIR / "news.parquet"
BODY_DIR = common.CLEAN_DIR / "news_body"
TICKERS_PATH = common.CLEAN_DIR / "news_tickers.parquet"
START = date(2009, 4, 1)  # first month with articles
PAGE = 10_000
WORKERS = 6  # concurrent month downloads (Massive is shared with other jobs)
FINAL_AFTER = timedelta(days=14)  # a month fetched this long after its end is not refetched
ID_QUANTILE = 0.9  # a day's ids "reach" an id when this quantile of them does
# id_lag_days 0 or 1 is normal (the newest ids of a day); from 2 the article was inserted later
BACKDATED_LAG_DAYS = 2

INDEX_COLS = (
    "id", "published", "last_updated", "known", "title", "teaser", "author", "url",
    "channels", "tags", "tickers", "n_tickers", "body_len", "id_lag_days",
)  # fmt: skip


# ---------------------------------------------------------------- download


def months(start: date, end: date) -> list[date]:
    out, m = [], date(start.year, start.month, 1)
    while m <= end:
        out.append(m)
        m = _next_month(m)
    return out


def _next_month(m: date) -> date:
    return date(m.year + (m.month == 12), m.month % 12 + 1, 1)


def month_path(m: date, raw_dir: Path = RAW_DIR) -> Path:
    return raw_dir / f"{m.year}" / f"{m:%Y-%m}.jsonl.gz"


def _manifest(raw_dir: Path) -> dict:
    p = raw_dir / MANIFEST
    return json.loads(p.read_text()) if p.exists() else {}


def _save_manifest(raw_dir: Path, man: dict) -> None:
    p = raw_dir / MANIFEST
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(man, indent=1, sort_keys=True))
    tmp.replace(p)


def is_final(m: date, fetched_at: str | None) -> bool:
    if not fetched_at:
        return False
    end = datetime.combine(_next_month(m), datetime.min.time(), tzinfo=UTC)
    return datetime.fromisoformat(fetched_at) >= end + FINAL_AFTER


def fetch_month(client, m: date, raw_dir: Path = RAW_DIR) -> int:
    """Download every article published in month ``m`` (UTC) to its raw file."""
    params = {
        "published.gte": f"{m:%Y-%m-%d}T00:00:00Z",
        "published.lt": f"{_next_month(m):%Y-%m-%d}T00:00:00Z",
        "sort": "published.asc",
        "limit": PAGE,
    }
    rows = [r for page in client.paginate(ENDPOINT, params) for r in page]
    return common.write_jsonl_gz(rows, month_path(m, raw_dir))


def download(
    client=None,
    start: date = START,
    end: date | None = None,
    workers: int = WORKERS,
    raw_dir: Path = RAW_DIR,
    force: bool = False,
) -> dict[str, int]:
    """Fetch every month from ``start`` to ``end`` (default: this month) that is not final
    yet. Returns {month: articles} for the months fetched."""
    from veyra.massive.client import MassiveClient

    end = end or datetime.now(UTC).date()
    man = _manifest(raw_dir)
    todo = [
        m
        for m in months(start, end)
        if force or not month_path(m, raw_dir).exists() or not is_final(m, man.get(f"{m:%Y-%m}"))
    ]
    log.info("news: %d months to fetch", len(todo))
    own = client is None
    client = client or MassiveClient(timeout=300)
    done: dict[str, int] = {}
    try:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(fetch_month, client, m, raw_dir): m for m in todo}
            for f in as_completed(futs):
                m = futs[f]
                n = f.result()
                key = f"{m:%Y-%m}"
                man[key] = datetime.now(UTC).isoformat()
                _save_manifest(raw_dir, man)  # only this thread writes it
                done[key] = n
                log.info("news %s: %d articles (%d/%d)", key, n, len(done), len(todo))
    finally:
        if own:
            client.close()
    return done


# ---------------------------------------------------------------- build

_SCHEMA = {
    "id": pl.Int64,
    "published": pl.String,
    "last_updated": pl.String,
    "title": pl.String,
    "teaser": pl.String,
    "author": pl.String,
    "url": pl.String,
    "body": pl.String,
    "channels": pl.List(pl.String),
    "tags": pl.List(pl.String),
    "tickers": pl.List(pl.String),
}


def parse_rows(rows: list[dict]) -> pl.DataFrame:
    """Raw API rows -> typed frame (body included)."""
    recs = [
        {
            "id": r.get("benzinga_id"),
            "published": r.get("published"),
            "last_updated": r.get("last_updated"),
            "title": r.get("title"),
            "teaser": r.get("teaser"),
            "author": r.get("author"),
            "url": r.get("url"),
            "body": r.get("body"),
            "channels": r.get("channels") or [],
            "tags": r.get("tags") or [],
            "tickers": r.get("tickers") or [],
        }
        for r in rows
    ]
    return pl.DataFrame(recs, schema=_SCHEMA, orient="row").with_columns(
        pl.col("published").str.to_datetime(time_zone="UTC", strict=False),
        pl.col("last_updated").str.to_datetime(time_zone="UTC", strict=False),
        pl.col("body").str.len_chars().fill_null(0).cast(pl.Int32).alias("body_len"),
        pl.col("tickers").list.len().cast(pl.Int16).alias("n_tickers"),
    )


def _latest(df: pl.DataFrame) -> pl.DataFrame:
    return df.sort("id", "last_updated", nulls_last=False).unique("id", keep="last")


def id_lag_days(index: pl.DataFrame) -> pl.Series:
    """Days from each article's publication date until the ``ID_QUANTILE`` id of articles
    published on a day first reached its id: 0, or 1 for the newest ids of a day, for
    articles in sequence; large for articles inserted later with an earlier ``published``."""
    d = index.select("id", pl.col("published").dt.date().alias("d"))
    daily = (
        d.group_by("d")
        .agg(pl.col("id").quantile(ID_QUANTILE).alias("_m"))
        .sort("d")
        .with_columns(pl.col("_m").cum_max())
    )
    first = daily.select(pl.col("_m").alias("_key"), pl.col("d").alias("_reached"))
    first = first.unique("_key", keep="first").sort("_key")
    x = (
        d.with_row_index("_i")
        .with_columns(pl.col("id").cast(pl.Float64).alias("_key"))
        .sort("_key")
        .join_asof(first, on="_key", strategy="forward")
        .sort("_i")
    )
    # an id beyond every day's ``ID_QUANTILE`` id: lagging at least until the last day seen
    reached = x["_reached"].fill_null(daily["d"].max())
    lag = (reached - x["d"]).dt.total_days().clip(lower_bound=0)
    return lag.fill_null(0).cast(pl.Int32).alias("id_lag_days")


def add_insert_known(idx: pl.DataFrame, cal: pl.Series) -> pl.DataFrame:
    """Backdated articles (``id_lag_days >= BACKDATED_LAG_DAYS``): ``known`` no earlier than
    the first session after the day their id was reached (UTC publication date +
    ``id_lag_days``, as ``id_lag_days`` counts it; the insert happened by the end of that UTC
    day, 19:00-20:00 New York, after the cutoff)."""
    reached = pl.col("published").dt.date() + pl.duration(days=pl.col("id_lag_days"))
    after = common.roll_to_session(reached + pl.duration(days=1), cal)
    return idx.with_columns(
        pl.when(pl.col("id_lag_days") >= BACKDATED_LAG_DAYS)
        .then(pl.max_horizontal("known", after))
        .otherwise(pl.col("known"))
        .alias("known")
    )


def build(raw_dir: Path = RAW_DIR, clean_dir: Path = common.CLEAN_DIR) -> pl.DataFrame:
    """Build the index, body store and ticker table from the raw month files."""
    files = sorted(raw_dir.glob("*/*.jsonl.gz"))
    if not files:
        raise FileNotFoundError(f"no Benzinga news in {raw_dir}")
    cal = common.sessions()
    body_dir = clean_dir / BODY_DIR.name
    parts: list[pl.DataFrame] = []
    by_year: dict[str, list[Path]] = {}
    for f in files:
        by_year.setdefault(f.parent.name, []).append(f)
    for year, fs in sorted(by_year.items()):
        df = _latest(pl.concat([parse_rows(common.read_jsonl_gz(f)) for f in fs]))
        write_parquet_atomic(df.select("id", "body").sort("id"), body_dir / f"{year}.parquet")
        parts.append(df.drop("body").with_columns(pl.lit(int(year)).alias("_year")))
        log.info("news %s: %d articles", year, df.height)
    idx = pl.concat(parts)
    # An article edited across a month boundary can sit in two files: keep the latest
    # version and drop the body copies of the others.
    dup = idx.filter(pl.col("id").is_duplicated())
    idx = _latest(idx)
    if dup.height:
        keep = idx.filter(pl.col("id").is_in(dup["id"].implode())).select("id", "_year")
        for year in keep["_year"].unique().to_list() + dup["_year"].unique().to_list():
            p = body_dir / f"{year}.parquet"
            if not p.exists():
                continue
            b = pl.read_parquet(p)
            mine = keep.filter(pl.col("_year") == year)["id"]
            drop = dup["id"].filter(~dup["id"].is_in(mine.implode()))
            b2 = b.filter(~pl.col("id").is_in(drop.implode()))
            if b2.height != b.height:
                write_parquet_atomic(b2, p)
    idx = idx.sort("published", "id").with_columns(
        common.known_session(pl.col("published"), cal).alias("known")
    )
    idx = add_insert_known(idx.with_columns(id_lag_days(idx)), cal).select(INDEX_COLS)
    write_parquet_atomic(idx, clean_dir / INDEX_PATH.name)
    tick = ticker_table(idx, common.ticker_map())
    write_parquet_atomic(tick, clean_dir / TICKERS_PATH.name)
    log.info("news: %d articles, %d ticker links", idx.height, tick.height)
    return idx


def ticker_table(idx: pl.DataFrame, tmap: pl.DataFrame) -> pl.DataFrame:
    """(id, ticker, security_id, published, known, n_tickers), one row per article and
    ticker, mapped point in time on the New York publication date."""
    t = (
        idx.select("id", "published", "known", "n_tickers", "tickers")
        .explode("tickers")
        .rename({"tickers": "ticker_raw"})
        .drop_nulls("ticker_raw")
        .with_columns(
            common.norm_ticker(pl.col("ticker_raw")).alias("ticker"),
            pl.col("published").dt.convert_time_zone("America/New_York").dt.date().alias("date"),
        )
        .unique(["id", "ticker"], maintain_order=True)
    )
    keys = t.filter(~pl.col("ticker").str.contains(":", literal=True)).select("ticker", "date")
    m = common.map_pit(keys, tmap)
    return (
        t.join(m, on=["ticker", "date"], how="left")
        .select("id", "ticker", "security_id", "published", "known", "n_tickers")
        .sort("published", "id")
    )


_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")


def html_to_text(body: str | None) -> str:
    """Plain text of an article body (tags removed, entities unescaped)."""
    if not body:
        return ""
    return _WS.sub(" ", html.unescape(_TAG.sub(" ", body))).strip()


def bodies(years: list[int] | None = None, clean_dir: Path = common.CLEAN_DIR) -> pl.LazyFrame:
    """Lazy (id, body) over the body store, optionally for some publication years."""
    d = clean_dir / BODY_DIR.name
    files = sorted(d.glob("*.parquet"))
    if years is not None:
        files = [f for f in files if int(f.stem) in set(years)]
    return pl.scan_parquet(files)
