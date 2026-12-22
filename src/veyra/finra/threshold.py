"""Reg SHO threshold security lists, daily, point in time.

**What.** Under Rule 203(c)(6) of Regulation SHO each listing market publishes, every
settlement day, the equities with fails to deliver of at least 10,000 shares and 0.5% of
shares outstanding for five consecutive settlement days. A security that stays on the list
for 13 consecutive settlement days triggers the mandatory close-out of Rule 203(b)(3).

**Sources** (free, no login; at most ``MAX_RPS`` requests a second per site: one a second
for Nasdaq, 0.4 for nyse.com, whose Cloudflare front answers 429 after about 50 quick
requests; User-Agent ``Veyra-research/0.1``):

- Nasdaq: ``nasdaqtrader.com/dynamic/symdir/regsho/nasdaqth{YYYYMMDD}.txt`` (Nasdaq-listed
  securities, plus OTC names in the early years). Pipe-delimited: Symbol, Security Name,
  Market Category (Q/G/S Nasdaq tiers, U/u OTC), Reg SHO Threshold Flag, Rule 3210; the last
  line is the file's generation time, ``YYYYMMDDHHMMSS`` (23:00 ET on the list date). A date
  with no list (holidays, weekends) answers a 302 redirect.
- NYSE group: ``nyse.com/api/regulatory/threshold-securities/download?selectedDate=
  DD-Mon-YYYY&market=M`` for ``NYSE``, ``NYSE American`` (formerly Amex/NYSE MKT) and
  ``NYSE Arca``. Same layout; the trailer is 21:05 ET of the list date. Holidays return a
  header and a trailer only.

Raw answers are kept byte for byte, gzipped, under ``data/raw/finra/threshold/<market>/<YYYY>/``;
a date with no list leaves an empty ``.missing`` marker. ``manifest.parquet`` records every
file (market, date, status, bytes, rows, fetched_at). Reruns fetch only what is missing,
plus the last ``REFRESH_SESSIONS`` sessions.

**Clean table** ``data/clean/finra/threshold.parquet``: one row per market, list date and
symbol: market, date, symbol, name, market_category, generated (the trailer timestamp,
naive ET), known, security_id, map_how, plus ``run_days`` (consecutive listed sessions of
the symbol on that market up to the date; dates with no published list are skipped) and
``day13`` (``run_days >= 13``: the close-out requirement applies).

**Point in time.** A list dated *D* is generated after the close of *D* (23:00 Nasdaq,
21:05 NYSE), so it is ``known`` on the first session after *D* (or after the generation date
if that is later). Symbols map to securities on *D* through ``veyra.finra.map_security``
(ticker map, ticker reuse handled).

**Caveats.** The lists are as served today; there is no record of intraday corrections.
Nasdaq's early files carry OTC Bulletin Board names, which do not map. Preferreds, units,
warrants and ETFs are on the lists too; filter on ``security_id`` or the universe.
"""

from __future__ import annotations

import logging
import threading
import time
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.finra import (
    CLEAN_DIR,
    RAW_DIR,
    add_sessions,
    map_security,
    read_gz,
    sessions,
    touch,
    write_gz,
)
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

DIR = RAW_DIR / "threshold"
MANIFEST = DIR / "manifest.parquet"
CLEAN = CLEAN_DIR / "threshold.parquet"

USER_AGENT = "Veyra-research/0.1"
MAX_RPS = {"nasdaq": 1.0, "nyse": 0.4}  # per site; nyse.com (Cloudflare) answers 429 at ~1.5/s
THROTTLE_WAIT = 900  # seconds to wait after a 429
START = date(2010, 1, 1)
REFRESH_SESSIONS = 3
CLOSE_OUT_DAYS = 13

NASDAQ_URL = "https://www.nasdaqtrader.com/dynamic/symdir/regsho/nasdaqth{d:%Y%m%d}.txt"
NYSE_URL = "https://www.nyse.com/api/regulatory/threshold-securities/download"
MARKETS = {  # key -> (site, NYSE API market name)
    "nasdaq": ("nasdaq", None),
    "nyse": ("nyse", "NYSE"),
    "nyse_american": ("nyse", "NYSE American"),
    "nyse_arca": ("nyse", "NYSE Arca"),
}

SCHEMA = {
    "market": pl.String,
    "date": pl.Date,
    "symbol": pl.String,
    "name": pl.String,
    "market_category": pl.String,
    "generated": pl.Datetime("us"),
}


class Polite:
    """GET with a per-client rate gate and retries; ``None`` for a missing file (302 to
    an error page, 403, 404)."""

    def __init__(self, max_rps: float = 1.0, transport: httpx.BaseTransport | None = None):
        self._http = httpx.Client(
            headers={"User-Agent": USER_AGENT},
            timeout=httpx.Timeout(60.0, connect=30.0),
            follow_redirects=False,
            transport=transport,
        )
        self._interval = 1.0 / max_rps
        self._next = 0.0
        self._lock = threading.Lock()

    def close(self) -> None:
        self._http.close()

    def get(self, url: str, params: dict | None = None, retries: int = 6) -> bytes | None:
        for attempt in range(retries):
            with self._lock:
                wait = self._next - time.monotonic()
                self._next = max(time.monotonic(), self._next) + self._interval
            if wait > 0:
                time.sleep(wait)
            try:
                r = self._http.get(url, params=params)
            except httpx.HTTPError as e:
                log.warning("GET %s: %s (attempt %d)", url, e, attempt + 1)
                time.sleep(2 * 2**attempt)
                continue
            if r.status_code == 200:
                return r.content
            if r.status_code in (301, 302, 403, 404):
                return None
            if r.status_code == 429:
                ra = r.headers.get("Retry-After", "")
                wait = int(ra) if ra.isdigit() else THROTTLE_WAIT
                log.warning("GET %s: HTTP 429, waiting %ds", url, wait)
                time.sleep(wait)
                continue
            if r.status_code in (500, 502, 503, 504):
                log.warning("GET %s: HTTP %d (attempt %d)", url, r.status_code, attempt + 1)
                time.sleep(min(300, 5 * 2**attempt))
                continue
            raise RuntimeError(f"HTTP {r.status_code} for {url}")
        raise RuntimeError(f"GET {url} failed after {retries} attempts")


def raw_path(market: str, d: date) -> Path:
    return DIR / market / f"{d.year}" / f"{market}_{d:%Y%m%d}.txt.gz"


def fetch(http: Polite, market: str, d: date) -> bytes | None:
    """The raw list of ``market`` for ``d``, or None when the site has none (Nasdaq only:
    nyse.com serves a header even on holidays). Any other answer, such as a maintenance or
    challenge page, raises: it must not mark the date as having no list."""
    site, name = MARKETS[market]
    if site == "nasdaq":
        body = http.get(NASDAQ_URL.format(d=d))
    else:
        body = http.get(NYSE_URL, params={"selectedDate": f"{d:%d-%b-%Y}", "market": name})
    if body is None and site == "nasdaq":
        return None
    if body is None or not body.lstrip().startswith(b"Symbol|"):
        raise RuntimeError("the answer is not a threshold list")
    return body


def last_published() -> date:
    """Latest list date that should be out (lists are generated by 23:00 ET)."""
    now = datetime.now(config.NY)
    return now.date() if now.hour >= 23 else now.date() - timedelta(days=1)


def download(
    start: date = START, end: date | None = None, markets: list[str] | None = None
) -> dict[str, int]:
    """Fetch every missing list in [start, end]; one thread per site, resumable."""
    end = end or last_published()
    days = sessions(start, end)
    markets = markets or list(MARKETS)
    refresh_from = days[-REFRESH_SESSIONS] if len(days) >= REFRESH_SESSIONS else start
    todo: dict[str, list[tuple[str, date]]] = {"nasdaq": [], "nyse": []}
    for m in markets:
        for d in days:
            p = raw_path(m, d)
            if d >= refresh_from or not (p.exists() or p.with_suffix(".missing").exists()):
                todo[MARKETS[m][0]].append((m, d))
    log.info("threshold lists: %s files to fetch", {k: len(v) for k, v in todo.items()})
    stats = {"fetched": 0, "missing": 0, "failed": 0}
    lock = threading.Lock()

    def run(site: str, items: list[tuple[str, date]]) -> None:
        http = Polite(MAX_RPS[site])
        try:
            for i, (m, d) in enumerate(items, 1):
                try:
                    body = fetch(http, m, d)
                except RuntimeError as e:  # left for the next run
                    log.warning("%s %s: %s", m, d, e)
                    with lock:
                        stats["failed"] += 1
                    continue
                p = raw_path(m, d)
                if body is None:
                    touch(p.with_suffix(".missing"))
                    outcome = "missing"
                else:
                    write_gz(p, body)
                    p.with_suffix(".missing").unlink(missing_ok=True)
                    outcome = "fetched"
                with lock:
                    stats[outcome] += 1
                if i % 500 == 0:
                    log.info("  %s: %d/%d", m, i, len(items))
        finally:
            http.close()

    threads = [threading.Thread(target=run, args=(k, v)) for k, v in todo.items() if v]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    write_manifest()
    log.info("threshold lists: %s", stats)
    return stats


def write_manifest() -> pl.DataFrame:
    rows = []
    for m in MARKETS:
        for p in sorted((DIR / m).glob("*/*")):
            if p.name.endswith(".txt.gz"):
                status, size = "ok", p.stat().st_size
            elif p.name.endswith(".missing"):
                status, size = "missing", 0
            else:
                continue
            d = datetime.strptime(p.name.split("_")[-1][:8], "%Y%m%d").date()
            rows.append((m, d, status, size, datetime.fromtimestamp(p.stat().st_mtime, UTC)))
    df = pl.DataFrame(
        rows,
        schema={
            "market": pl.String,
            "date": pl.Date,
            "status": pl.String,
            "bytes": pl.Int64,
            "fetched_at": pl.Datetime("us", "UTC"),
        },  # fmt: skip
        orient="row",
    ).sort("market", "date")
    write_parquet_atomic(df, MANIFEST)
    return df


# --------------------------------------------------------------------------- parse


def parse(body: bytes, market: str, d: date) -> pl.DataFrame:
    """One list -> rows of ``SCHEMA``. The header names vary (``Rule 3210``, ``Filler``);
    only the first three columns and the threshold flag are used. Rows whose flag is not
    ``Y`` are dropped."""
    text = body.decode("latin-1")
    lines = [ln.rstrip("\r") for ln in text.splitlines() if ln.strip()]
    generated = None
    if lines and lines[-1].strip().isdigit() and len(lines[-1].strip()) == 14:
        generated = datetime.strptime(lines[-1].strip(), "%Y%m%d%H%M%S")
        lines = lines[:-1]
    rows = []
    for ln in lines[1:]:
        f = ln.split("|")
        if len(f) < 4 or not f[0].strip():
            continue
        if f[3].strip().upper() not in ("Y", ""):
            continue
        rows.append((market, d, f[0].strip(), f[1].strip() or None, f[2].strip() or None,
                     generated))  # fmt: skip
    return pl.DataFrame(rows, schema=SCHEMA, orient="row")


def runs(df: pl.DataFrame, days_by_market: dict[str, list[date]]) -> pl.DataFrame:
    """Add ``run_days``: consecutive list dates (of that market's published lists) the
    symbol has been on, up to and including the row's date. Dates without a published list
    are skipped, so a missing file never breaks a run."""
    out = []
    for m, g in df.group_by("market"):
        days = sorted(days_by_market.get(m[0], []))
        idx = {d: i for i, d in enumerate(days)}
        g = g.with_columns(
            pl.col("date").replace_strict(idx, return_dtype=pl.Int64, default=None).alias("_i")
        ).sort("symbol", "date")
        g = g.with_columns(
            ((pl.col("_i") - pl.col("_i").shift(1).over("symbol")).fill_null(99) > 1)
            .cum_sum()
            .over("symbol")
            .alias("_run")
        )
        g = g.with_columns(
            (pl.col("_i") - pl.col("_i").min().over("symbol", "_run") + 1).alias("run_days")
        ).drop("_i", "_run")
        out.append(g)
    if not out:
        return df.with_columns(pl.lit(None, pl.Int64).alias("run_days"))
    return pl.concat(out)


def build(ticker_map: pl.DataFrame | None = None) -> pl.DataFrame:
    frames, published = [], {}
    for m in MARKETS:
        files = sorted((DIR / m).glob("*/*.txt.gz"))
        days = []
        for p in files:
            d = datetime.strptime(p.name.split("_")[-1][:8], "%Y%m%d").date()
            days.append(d)
            f = parse(read_gz(p), m, d)
            if f.height:
                frames.append(f)
        published[m] = days
    df = pl.concat(frames) if frames else pl.DataFrame(schema=SCHEMA)
    df = df.unique(["market", "date", "symbol"], keep="first")
    # A list that names a non-session date (rare) still has a place in the run count.
    for m, days in published.items():
        published[m] = sorted(set(days) | set(df.filter(pl.col("market") == m)["date"]))
    df = runs(df, published)
    base = df.select(
        pl.max_horizontal(pl.col("date"), pl.col("generated").dt.date()).alias("_b")
    ).to_series()
    known = {d: add_sessions(d, 1) for d in base.unique().drop_nulls().to_list()}
    df = df.with_columns(
        base.replace_strict(known, return_dtype=pl.Date).alias("known"),
        (pl.col("run_days") >= CLOSE_OUT_DAYS).alias("day13"),
    )
    df = map_security(df, "date", "symbol", ticker_map)
    df = df.sort("market", "date", "symbol")
    write_parquet_atomic(df, CLEAN)
    log.info("threshold: %d rows, %.1f%% mapped", df.height,
             100 * df["security_id"].is_not_null().mean() if df.height else 0)  # fmt: skip
    return df


def load() -> pl.DataFrame:
    return pl.read_parquet(CLEAN)
