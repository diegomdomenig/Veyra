"""FINRA short-selling data, point in time, and helpers shared with ``veyra.sec.ftd``.

Datasets (each module's docstring has its method and caveats):

- ``short_volume``: Reg SHO daily short-sale volume, off-exchange (TRF/ADF) trades, 2009-08 on.
- ``short_interest``: twice-monthly short interest positions, all exchange-listed stocks,
  2017-12-29 on.
- ``ats``: weekly ATS (dark pool) and non-ATS OTC volume per symbol.

**Point in time.** Every clean table carries ``known``: the first session whose 15:30 ET
decision may use the record. Business days are NYSE sessions from the rule-based
``veyra.qa.nyse_calendar`` (special closures included), which needs no data on disk.

**Symbols.** Sources write share classes differently: Massive ``BRK.B``, FINRA daily files
``BRK/B`` (2018 on) or ``BF.B`` (2010), short-interest files and SEC fails-to-deliver ``BRKB``.
``map_security`` matches a symbol to the ticker map (``data/clean/ticker_map.parquet``) on the
record's date: an exact ticker match first; else the symbol and ticker with ``.``, ``/``,
``-`` and spaces removed (case kept, so Massive's preferred ``BACpM`` never meets a common
``BACPM``), provided only one security matches that day. A collapsed match can still be
wrong where the source glues a suffix that Massive separates for another security (``BFB``
was never a separate common stock, so in practice this is rare); ambiguous rows stay unmapped.
"""

from __future__ import annotations

import gzip
import logging
import random
import threading
import time
from datetime import date, timedelta
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

RAW_DIR = config.RAW_DIR / "finra"
CLEAN_DIR = config.DATA_DIR / "clean" / "finra"
TICKER_MAP = config.DATA_DIR / "clean" / "ticker_map.parquet"
UNIVERSE = config.universe_path()

USER_AGENT = "Veyra research client"
RETRY_STATUS = {429, 500, 502, 503, 504}
_SEP = r"[./\- ]"


# --------------------------------------------------------------------------- HTTP


class FinraHttp:
    """Small thread-safe GET client for cdn.finra.org and api.finra.org.

    Retries network errors, 429 and 5xx with backoff. The CDN (S3) answers 403, not 404,
    for a file that does not exist, so ``get`` returns ``None`` for 403 and 404.
    """

    def __init__(
        self,
        max_rps: float = 20.0,
        timeout: float = 60.0,
        max_retries: int = 6,
        transport: httpx.BaseTransport | None = None,
    ):
        self._http = httpx.Client(
            headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"},
            timeout=timeout,
            limits=httpx.Limits(max_connections=16, max_keepalive_connections=16),
            transport=transport,
            follow_redirects=True,
        )
        self.max_retries = max_retries
        self._interval = 1.0 / max_rps
        self._lock = threading.Lock()
        self._next = 0.0

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> FinraHttp:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _gate(self) -> None:
        with self._lock:
            now = time.monotonic()
            wait = self._next - now
            self._next = max(now, self._next) + self._interval
        if wait > 0:
            time.sleep(wait)

    def request(self, method: str, url: str, **kw) -> httpx.Response | None:
        attempt = 0
        while True:
            self._gate()
            try:
                resp = self._http.request(method, url, **kw)
            except (httpx.TransportError, httpx.TimeoutException) as e:
                if attempt >= self.max_retries:
                    raise
                self._sleep(attempt, type(e).__name__, url)
                attempt += 1
                continue
            if resp.status_code == 200:
                return resp
            if resp.status_code in (403, 404):
                return None
            if resp.status_code in RETRY_STATUS and attempt < self.max_retries:
                self._sleep(attempt, f"HTTP {resp.status_code}", url)
                attempt += 1
                continue
            raise RuntimeError(f"HTTP {resp.status_code} for {url}: {resp.text[:300]}")

    def get(self, url: str) -> bytes | None:
        resp = self.request("GET", url)
        return None if resp is None else resp.content

    @staticmethod
    def _sleep(attempt: int, why: str, url: str) -> None:
        delay = min(60.0, 2.0 ** (attempt + 1)) * (0.5 + random.random())
        log.warning("retrying in %.1fs (%s): %s", delay, why, url)
        time.sleep(delay)


API_URL = "https://api.finra.org/data/group/otcMarket/name/{dataset}"
API_PAGE = 5000


def api_pages(http: FinraHttp, dataset: str, filters: dict[str, str]) -> list[bytes]:
    """Every CSV page of an api.finra.org query with equality ``filters`` (no key needed for
    the public otcMarket datasets); [] when nothing matches. Raises when the pages stop
    before the announced total."""
    pages: list[bytes] = []
    offset = 0
    while True:
        body = {
            "limit": API_PAGE,
            "offset": offset,
            "compareFilters": [
                {"compareType": "equal", "fieldName": k, "fieldValue": v}
                for k, v in filters.items()
            ],
        }
        resp = http.request(
            "POST",
            API_URL.format(dataset=dataset),
            json=body,
            headers={"Accept": "text/plain"},
        )
        total = 0 if resp is None else int(resp.headers.get("record-total") or 0)
        if total == 0:
            if pages:
                raise RuntimeError(f"{dataset} {filters}: no page at offset {offset}")
            return pages
        pages.append(resp.content)
        offset += API_PAGE
        if offset >= total:
            return pages


def write_gz(path: Path, body: bytes) -> None:
    """Keep a download byte for byte, gzipped, written atomically."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_bytes(gzip.compress(body, compresslevel=6))
    tmp.replace(path)


def write_pages(folder: Path, stem: str, pages: list[bytes]) -> None:
    """Store the pages of one query as ``<stem>_pNNN.csv.gz``. The first page is written last,
    so ``pages_complete`` is False after a crash in between; pages left over from a longer
    earlier answer are removed."""
    for i in reversed(range(len(pages))):
        write_gz(folder / f"{stem}_p{i:03d}.csv.gz", pages[i])
    for p in folder.glob(f"{stem}_p*.csv.gz"):
        if int(p.name.removesuffix(".csv.gz").rsplit("_p", 1)[1]) >= len(pages):
            p.unlink()


def pages_complete(folder: Path, stem: str) -> bool:
    return (folder / f"{stem}_p000.csv.gz").exists()


def read_gz(path: Path) -> bytes:
    with gzip.open(path, "rb") as fh:
        return fh.read()


def touch(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"")


# --------------------------------------------------------------------------- calendar


def sessions(start: date, end: date) -> list[date]:
    """NYSE sessions in [start, end]."""
    out, d = [], start
    while d <= end:
        if nyse_calendar.is_session(d):
            out.append(d)
        d += timedelta(days=1)
    return out


def add_sessions(d: date, n: int) -> date:
    """The ``n``-th session after ``d`` (n >= 1); ``d`` itself need not be a session."""
    for _ in range(n):
        d = nyse_calendar.next_session(d)
    return d


def next_session_expr(col: str | pl.Expr) -> pl.Expr:
    """First NYSE session strictly after each date of ``col``."""
    e = pl.col(col) if isinstance(col, str) else col
    return e.map_elements(nyse_calendar.next_session, return_dtype=pl.Date)


# --------------------------------------------------------------------------- symbols


def collapse(e: pl.Expr) -> pl.Expr:
    """Symbol with share-class separators removed (case kept): BRK.B, BRK/B -> BRKB."""
    return e.str.replace_all(_SEP, "")


def load_ticker_map() -> pl.DataFrame:
    return pl.read_parquet(
        TICKER_MAP, columns=["security_id", "ticker", "start_date", "end_date"]
    ).drop_nulls(["ticker", "start_date", "end_date"])


GRACE_DAYS = 10


def map_security(
    df: pl.DataFrame,
    date_col: str,
    symbol_col: str = "symbol",
    ticker_map: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Add ``security_id`` and ``map_how`` (``exact``, ``collapsed`` or null) to ``df``.

    A symbol maps on a date inside a ticker-map segment [start_date, end_date] of its ticker.
    Segments span the dates a ticker had bars, so a record dated just after the last bar (a
    settlement date, a fail that lingers after a delisting) may match up to ``GRACE_DAYS``
    past the segment's end. A segment that covers the date beats one matched only through
    that grace; if several securities still match, the row stays unmapped.
    """
    tm = load_ticker_map() if ticker_map is None else ticker_map
    tm = tm.with_columns(
        (pl.col("end_date") + pl.duration(days=GRACE_DAYS)).alias("_end"),
        collapse(pl.col("ticker")).alias("_tkey"),
    )
    keys = (
        df.select(pl.col(symbol_col).alias("_sym"), pl.col(date_col).alias("_d"))
        .unique()
        .drop_nulls()
        .with_columns(collapse(pl.col("_sym")).alias("_skey"))
    )
    exact = _match(keys, tm, "_sym", "ticker", "exact")
    rest = keys.join(exact.select("_sym", "_d"), on=["_sym", "_d"], how="anti")
    mapping = pl.concat([exact, _match(rest, tm, "_skey", "_tkey", "collapsed")])
    return df.join(mapping, left_on=[symbol_col, date_col], right_on=["_sym", "_d"], how="left")


def _match(keys: pl.DataFrame, tm: pl.DataFrame, left: str, right: str, how: str) -> pl.DataFrame:
    m = (
        keys.join(tm, left_on=left, right_on=right, how="inner")
        .filter((pl.col("_d") >= pl.col("start_date")) & (pl.col("_d") <= pl.col("_end")))
        .with_columns((pl.col("_d") <= pl.col("end_date")).alias("_inside"))
    )
    best = (
        m.group_by(["_sym", "_d"])
        .agg(
            pl.col("security_id").filter(pl.col("_inside")).unique().alias("_in"),
            pl.col("security_id").unique().alias("_all"),
        )
        .with_columns(
            pl.when(pl.col("_in").list.len() > 0).then("_in").otherwise("_all").alias("_c")
        )
        .filter(pl.col("_c").list.len() == 1)
    )
    return best.select(
        "_sym",
        "_d",
        pl.col("_c").list.first().alias("security_id"),
        pl.lit(how).alias("map_how"),
    )


# --------------------------------------------------------------------------- coverage


def member_days(start: date | None = None, end: date | None = None) -> pl.DataFrame:
    """(date, security_id) for every NYSE session on which a security is a universe member."""
    u = pl.read_parquet(
        UNIVERSE, columns=["effective_start", "effective_end", "security_id", "member"]
    )
    u = u.filter(pl.col("member"))
    days = u.select(
        "security_id", pl.date_ranges("effective_start", "effective_end").alias("date")
    ).explode("date")
    if start is not None:
        days = days.filter(pl.col("date") >= start)
    if end is not None:
        days = days.filter(pl.col("date") <= end)
    cal = pl.DataFrame({"date": sessions(days["date"].min(), days["date"].max())})
    return days.join(cal, on="date", how="semi").select("date", "security_id")


def coverage(
    df: pl.DataFrame, date_col: str, grid: pl.DataFrame | None = None, label: str = "covered"
) -> pl.DataFrame:
    """Share of universe member-sessions per year with a mapped row in ``df``.

    ``grid`` defaults to every member-session in ``df``'s date range; pass a coarser one
    (member-settlement dates) for periodic data.
    """
    lo, hi = df[date_col].min(), df[date_col].max()
    g = member_days(lo, hi) if grid is None else grid
    have = df.select(pl.col(date_col).alias("date"), "security_id").drop_nulls().unique()
    return (
        g.join(
            have.with_columns(pl.lit(True).alias("_hit")), on=["date", "security_id"], how="left"
        )
        .group_by(pl.col("date").dt.year().alias("year"))
        .agg(pl.len().alias("member_rows"), pl.col("_hit").fill_null(False).mean().alias(label))
        .sort("year")
    )
