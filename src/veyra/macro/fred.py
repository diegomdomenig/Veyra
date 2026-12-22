"""FRED / ALFRED: every vintage of the curated macro series.

For each series in ``veyra.macro.series.SERIES``:

1. ``series`` and ``series/release`` metadata, and ``series/vintagedates`` (every date FRED
   published a new vintage).
2. ``series/observations`` over the whole real-time range (1776-07-04 to 9999-12-31): ALFRED
   returns one row per (observation date, value, realtime_start, realtime_end) -- a value and
   the real-time period during which it was the published one. FRED refuses more than 2000
   vintage dates per request, so daily series are fetched in windows of ``WINDOW`` vintage
   dates and the rows split at window edges are merged back.

Raw responses are cached gzipped, untouched, under ``data/raw/macro/fred/<id>/``; a series
already on disk is not downloaded again unless ``refresh``. ``build`` turns the cache into

- ``data/clean/macro/vintages.parquet``: series_id, date (observation period start, FRED's
  convention), value, realtime_start, realtime_end, known, known_end, backfill, known_est;
- ``data/clean/macro/series.parquet``: one row of metadata per series.

``known`` is the first session whose 15:30 decision may use the row (``veyra.macro.known``);
``known_end`` the session from which the next vintage replaced it (null while current).
Missing values (FRED's ".") are dropped.

The API key is read from ``FRED_API_KEY`` (in .env) and never logged: error messages are
scrubbed of it, since httpx puts the full URL in its exceptions.
"""

from __future__ import annotations

import gzip
import json
import logging
import os
import threading
import time
from datetime import date, timedelta

import httpx
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.macro import known as K
from veyra.macro.series import BY_ID, SERIES

log = logging.getLogger(__name__)

FRED_URL = "https://api.stlouisfed.org/fred"
RAW_DIR = config.RAW_DIR / "macro" / "fred"
CLEAN_DIR = config.DATA_DIR / "clean" / "macro"
VINTAGES_PATH = CLEAN_DIR / "vintages.parquet"
SERIES_PATH = CLEAN_DIR / "series.parquet"

WINDOW = 1900  # vintage dates per observations request (FRED's maximum is 2000)
MIN_INTERVAL = 0.55  # seconds between requests: FRED allows 120 per minute
REALTIME_ALL = ("1776-07-04", "9999-12-31")
OPEN_END = date(9999, 12, 31)


def fred_key() -> str:
    key = os.environ.get("FRED_API_KEY", "").strip()
    if not key:
        raise RuntimeError("FRED_API_KEY is not set (expected in .env at the project root)")
    return key


class FredError(RuntimeError):
    pass


class FredClient:
    """Throttled FRED API client (thread-safe); retries 429 and 5xx with backoff."""

    def __init__(self, min_interval: float = MIN_INTERVAL, retries: int = 6):
        # httpx logs every request URL at INFO, and FRED takes the key in the query string.
        for name in ("httpx", "httpcore"):
            logging.getLogger(name).setLevel(logging.WARNING)
        self._key = fred_key()
        self._http = httpx.Client(timeout=120)
        self._lock = threading.Lock()
        self._last = 0.0
        self.min_interval = min_interval
        self.retries = retries
        self.requests = 0

    def __enter__(self) -> FredClient:
        return self

    def __exit__(self, *exc) -> None:
        self._http.close()

    def _scrub(self, text: str) -> str:
        return text.replace(self._key, "***")

    def _wait(self) -> None:
        with self._lock:
            now = time.monotonic()
            sleep = self._last + self.min_interval - now
            if sleep > 0:
                time.sleep(sleep)
            self._last = time.monotonic()

    def get(self, endpoint: str, **params) -> dict:
        params = {**params, "api_key": self._key, "file_type": "json"}
        delay = 2.0
        for attempt in range(self.retries + 1):
            self._wait()
            self.requests += 1
            try:
                r = self._http.get(f"{FRED_URL}/{endpoint}", params=params)
            except httpx.HTTPError as e:  # network: message may hold the URL and key
                err = self._scrub(f"{type(e).__name__}: {e}")
                if attempt == self.retries:
                    raise FredError(f"{endpoint}: {err}") from None
                log.warning("FRED %s: %s; retrying", endpoint, err)
            else:
                if r.status_code == 200:
                    return r.json()
                body = self._scrub(r.text[:500])
                if r.status_code not in (429, 500, 502, 503, 504) or attempt == self.retries:
                    raise FredError(f"{endpoint} {params.get('series_id', '')}: {body}")
                log.warning("FRED %s: HTTP %d; retrying", endpoint, r.status_code)
            time.sleep(delay)
            delay = min(delay * 2, 60)
        raise AssertionError("unreachable")


# --------------------------------------------------------------------------- raw cache


def _write_gz(path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_bytes(gzip.compress(json.dumps(obj).encode()))
    tmp.replace(path)


def _read_gz(path):
    with gzip.open(path, "rb") as fh:
        return json.loads(fh.read())


def raw_path(series_id: str, name: str):
    return RAW_DIR / series_id / f"{name}.json.gz"


def windows(vintage_dates: list[str], size: int = WINDOW) -> list[tuple[str, str]]:
    """Real-time windows holding at most ``size`` vintage dates each, covering all time."""
    if len(vintage_dates) <= size:
        return [REALTIME_ALL]
    out = []
    starts = vintage_dates[::size]
    for i, s in enumerate(starts):
        start = REALTIME_ALL[0] if i == 0 else s
        if i + 1 < len(starts):
            end = (date.fromisoformat(starts[i + 1]) - timedelta(days=1)).isoformat()
        else:
            end = REALTIME_ALL[1]
        out.append((start, end))
    return out


def _observations(client: FredClient, series_id: str, start: str, end: str) -> list[dict]:
    rows: list[dict] = []
    while True:
        page = client.get(
            "series/observations",
            series_id=series_id,
            realtime_start=start,
            realtime_end=end,
            limit=100000,
            offset=len(rows),
        )
        obs = page.get("observations") or []
        rows += obs
        if len(rows) >= int(page.get("count", 0)):
            return rows
        if not obs:  # keeping this would mark a partial series as cached for good
            raise FredError(f"{series_id}: {len(rows)} of {page['count']} observations served")


def download(client: FredClient, series_id: str, refresh: bool = False) -> bool:
    """Fetch metadata, vintage dates and all vintages of one series into the raw cache.
    Returns False if it was already cached."""
    obs_path = raw_path(series_id, "observations")
    if obs_path.exists() and not refresh:
        return False
    meta = client.get("series", series_id=series_id)["seriess"][0]
    rel = (client.get("series/release", series_id=series_id).get("releases") or [{}])[0]
    vds: list[str] = []
    while True:
        page = client.get("series/vintagedates", series_id=series_id, limit=10000, offset=len(vds))
        got = page.get("vintage_dates") or []
        vds += got
        if len(vds) >= int(page.get("count", 0)):
            break
        if not got:
            raise FredError(f"{series_id}: {len(vds)} of {page['count']} vintage dates served")
    chunks = []
    for start, end in windows(vds):
        chunks.append(
            {
                "realtime_start": start,
                "realtime_end": end,
                "observations": _observations(client, series_id, start, end),
            }
        )
    _write_gz(raw_path(series_id, "series"), {"series": meta, "release": rel})
    _write_gz(raw_path(series_id, "vintagedates"), vds)
    _write_gz(obs_path, {"fetched": date.today().isoformat(), "chunks": chunks})
    return True


def download_all(ids: list[str] | None = None, refresh: bool = False) -> dict[str, int]:
    """Download every curated series (or ``ids``) not yet cached. Sequential: the rate limit
    (120 requests/minute), not latency, is the bottleneck."""
    ids = ids or [s.id for s in SERIES]
    stats = {"fetched": 0, "cached": 0, "failed": 0}
    with FredClient() as client:
        for i, sid in enumerate(ids, 1):
            try:
                got = download(client, sid, refresh=refresh)
            except FredError as e:
                log.error("FRED %s failed: %s", sid, e)
                stats["failed"] += 1
                continue
            stats["fetched" if got else "cached"] += 1
            if got:
                log.info("FRED %d/%d %s (%d requests so far)", i, len(ids), sid, client.requests)
    return stats


# --------------------------------------------------------------------------- tidy


def parse_observations(chunks: list[dict]) -> pl.DataFrame:
    """(date, value, realtime_start, realtime_end) from raw chunks; missing values dropped,
    rows split at window edges merged back into one real-time period."""
    rows = [o for c in chunks for o in c["observations"]]
    schema = {"date": pl.String, "value": pl.String, "realtime_start": pl.String,
              "realtime_end": pl.String}  # fmt: skip
    df = pl.DataFrame(
        [{k: o[k] for k in schema} for o in rows], schema=schema, orient="row"
    ).filter(pl.col("value") != ".")
    df = df.with_columns(
        pl.col("date", "realtime_start", "realtime_end").str.to_date(),
        pl.col("value").cast(pl.Float64),
    ).unique()
    return merge_periods(df)


def merge_periods(df: pl.DataFrame) -> pl.DataFrame:
    """Merge consecutive real-time periods of the same observation and value."""
    df = df.sort("date", "realtime_start")
    new_run = (
        (pl.col("date") != pl.col("date").shift())
        | (pl.col("value") != pl.col("value").shift())
        | (pl.col("realtime_start") != pl.col("realtime_end").shift() + pl.duration(days=1))
    ).fill_null(True)
    return (
        df.with_columns(new_run.cum_sum().alias("_run"))
        .group_by("_run", maintain_order=True)
        .agg(
            pl.col("date").first(),
            pl.col("value").first(),
            pl.col("realtime_start").min(),
            pl.col("realtime_end").max(),
        )
        .drop("_run")
    )


def add_known(
    df: pl.DataFrame,
    *,
    late: bool,
    frequency: str,
    close: bool = False,
    release_et: str | None = None,
) -> tuple[pl.DataFrame, dict]:
    """Add known, known_end, backfill and known_est to one series' tidy vintages.

    ``late``: the publication (``realtime_start``) counts from the next session, because the
    release comes after 15:30 or at an unknown time. ``release_et``: the usual release time,
    so that a release after 12:30 on an early close also counts from the next session.
    ``close``: a daily market observation, never known before the session after its date."""
    if df.height == 0:
        empty = {"known": pl.Date, "known_end": pl.Date, "backfill": pl.Boolean,
                 "known_est": pl.Date}  # fmt: skip
        return df.with_columns([pl.lit(None, t).alias(c) for c, t in empty.items()]), {}
    first_vintage = df["realtime_start"].min()
    first_pub = df.group_by("date").agg(pl.col("realtime_start").min())
    lag = K.median_lag_days(first_pub, first_vintage)
    fp = df.select(pl.col("realtime_start").min().over("date")).to_series()
    lag_used = lag if lag is not None else K.DEFAULT_LAG.get(frequency, 30)
    kw = {"late": late, "close": close, "release_et": release_et}
    known = K.known_dates(df["date"], df["realtime_start"], **kw)
    nxt = df.select(
        pl.when(pl.col("realtime_end") == OPEN_END)
        .then(None)
        .otherwise(pl.col("realtime_end") + pl.duration(days=1))
    ).to_series()
    known_end = K.session_from(nxt, K.late_rows(nxt, late=late, release_et=release_et))
    backfill = K.backfill_mask(df["date"], df["realtime_start"], fp, first_vintage, lag_used)
    est = K.known_dates(df["date"], K.shift_days(df["date"], lag_used), **kw)
    out = df.with_columns(
        known.alias("known"),
        known_end.alias("known_end"),
        backfill.alias("backfill"),
    ).with_columns(
        pl.when(pl.col("backfill"))
        .then(pl.min_horizontal(est, pl.col("known")))
        .otherwise(pl.col("known"))
        .alias("known_est")
    )
    info = {
        "first_vintage": first_vintage,
        "median_lag_days": lag,
        "lag_used_days": float(lag_used),
        "n_backfill_obs": int(out.filter("backfill")["date"].n_unique()),
    }
    return out, info


def build() -> tuple[pl.DataFrame, pl.DataFrame]:
    """Tidy every cached series into vintages.parquet and series.parquet."""
    from veyra.macro.calendar import is_late, known_rule_text, release_time

    parts, metas = [], []
    for sid in BY_ID:
        if not raw_path(sid, "observations").exists():
            log.warning("FRED %s not downloaded; skipped", sid)
            continue
        cur = BY_ID[sid]
        raw_meta = _read_gz(raw_path(sid, "series"))
        m, rel = raw_meta["series"], raw_meta["release"] or {}
        vds = _read_gz(raw_path(sid, "vintagedates"))
        df = parse_observations(_read_gz(raw_path(sid, "observations"))["chunks"])
        et = release_time(rel.get("id"), cur.kind)
        late = is_late(rel.get("id"), cur.kind)
        close = cur.kind == "close"
        df, info = add_known(
            df, late=late, frequency=m["frequency_short"], close=close,
            release_et=None if close else et,
        )  # fmt: skip
        parts.append(df.select(pl.lit(sid).alias("series_id"), pl.all()))
        metas.append(
            {
                "series_id": sid,
                "title": m["title"],
                "theme": cur.theme,
                "kind": cur.kind,
                "units": m["units"],
                "frequency": m["frequency_short"],
                "seasonal_adjustment": m["seasonal_adjustment_short"],
                "source": "FRED/ALFRED",
                "release_id": rel.get("id"),
                "release_name": rel.get("name"),
                "release_et": et,
                "known_rule": known_rule_text(cur.kind, et, late),
                "observation_start": date.fromisoformat(m["observation_start"]),
                "observation_end": date.fromisoformat(m["observation_end"]),
                "last_updated": m["last_updated"],
                "n_vintages": len(vds),
                "first_vintage": info.get("first_vintage"),
                "median_lag_days": info.get("median_lag_days"),
                "n_backfill_obs": info.get("n_backfill_obs", 0),
                "note": cur.note,
            }
        )
    vint = pl.concat(parts, how="vertical_relaxed").sort("series_id", "date", "realtime_start")
    meta = pl.DataFrame(metas, infer_schema_length=None)
    write_parquet_atomic(vint, VINTAGES_PATH)
    write_parquet_atomic(meta, SERIES_PATH)
    log.info("macro vintages: %d rows, %d series", vint.height, meta.height)
    return vint, meta
