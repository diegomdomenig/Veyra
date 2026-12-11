"""Minute bars from Massive's REST aggregates endpoint.

Scope: every universe security over its membership periods (plus a few sessions of margin),
fetched under the ticker it had at the time (tickers get reused, so a ticker is only ever
queried inside the security's own ``ticker_map`` segment), plus a fixed list of ETFs.

Layout: ``data/raw/minute/<year>/<security_id>.parquet``, one zstd file per security-year,
holding every bar Massive returns (pre-market, regular session, after hours and, from
2026-12-07, the overnight session) with:

- ``ts``: start of the minute, ``Datetime(ms, America/New_York)``;
- ``session_date``: the session the bar belongs to (overnight bars from 20:00 ET belong to the
  next day's session);
- ``regular``: 09:30 <= time < 16:00 ET (13:00 on early-close days) on the session date.

Prices are unadjusted (``adjusted=false``) float32; volume is float64 because Massive reports
fractional share volume from late 2026. ``data/raw/minute/_manifest.parquet`` records each
partition with the exact request spec, so re-running skips finished partitions and refetches
one whose windows changed (e.g. the current year as new sessions complete).

Run ``uv run python -m veyra.intraday.minute --help``.
"""

from __future__ import annotations

import argparse
import logging
import time
from collections.abc import Iterable, Sequence
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import quote

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.massive.client import MassiveClient
from veyra.qa.nyse_calendar import holidays

log = logging.getLogger(__name__)

MINUTE_DIR = config.RAW_DIR / "minute"
MANIFEST = MINUTE_DIR / "_manifest.parquet"
NY_TZ = str(config.NY)

# Regular session in minutes after midnight, New York time.
REG_OPEN_MIN = 9 * 60 + 30
REG_CLOSE_MIN = 16 * 60
EARLY_CLOSE_MIN = 13 * 60

MARGIN_SESSIONS = 5
PAGE_LIMIT = 50_000
MAX_WORKERS = 12  # Massive is shared with other jobs: never more than this many requests

ETF_TICKERS: tuple[str, ...] = (
    # broad market
    "SPY", "QQQ", "IWM", "DIA", "MDY",
    # Select Sector SPDRs
    "XLB", "XLC", "XLE", "XLF", "XLI", "XLK", "XLP", "XLRE", "XLU", "XLV", "XLY",
    # industries, rates, credit, commodities
    "SMH", "KRE", "XBI", "XHB", "XRT", "ITB", "IYR", "GDX", "XOP", "OIH", "KBE", "IBB",
    "TLT", "HYG", "LQD", "GLD", "USO",
)  # fmt: skip

# Research window first, then the (sealed) holdout, then early history.
PRIORITY_YEARS: tuple[int, ...] = (
    *range(2012, 2022),
    *range(2022, 2027),
    *range(2004, 2012),
)

BAR_SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "ticker": pl.String(),
    "ts": pl.Datetime("ms", NY_TZ),
    "session_date": pl.Date(),
    "regular": pl.Boolean(),
    "open": pl.Float32(),
    "high": pl.Float32(),
    "low": pl.Float32(),
    "close": pl.Float32(),
    "volume": pl.Float64(),
    "vwap": pl.Float32(),
    "trades": pl.Int32(),
}

MANIFEST_SCHEMA: dict[str, pl.DataType] = {
    "security_id": pl.String(),
    "year": pl.Int32(),
    "kind": pl.String(),
    "spec": pl.String(),
    "n_bars": pl.Int64(),
    "n_regular": pl.Int64(),
    "n_requests": pl.Int32(),
    "bytes": pl.Int64(),
    "seconds": pl.Float64(),
    "run_id": pl.String(),
    "fetched_at": pl.Datetime("us", "UTC"),
}


# --------------------------------------------------------------------------- calendar


def early_closes(start_year: int, end_year: int) -> set[date]:
    """NYSE 13:00 closes: the day after Thanksgiving, and July 3 / December 24 when they fall
    on a Monday-Thursday that is not itself a holiday (2004-2026 follow this rule)."""
    out: set[date] = set()
    for y in range(start_year, end_year + 1):
        hol = holidays(y)
        thanksgiving = next(d for d, name in hol.items() if "hanksgiving" in name)
        out.add(thanksgiving + timedelta(days=1))
        for d in (date(y, 7, 3), date(y, 12, 24)):
            if d.weekday() <= 3 and d not in hol:
                out.add(d)
    return out


def with_session_flags(df: pl.DataFrame, ts: str = "ts") -> pl.DataFrame:
    """Add ``session_date`` and ``regular`` to a frame with a tz-aware minute timestamp."""
    if df.is_empty():
        return df.with_columns(
            pl.lit(None, pl.Date).alias("session_date"), pl.lit(None, pl.Boolean).alias("regular")
        )
    ny = pl.col(ts).dt.convert_time_zone(NY_TZ)
    years = df.select(ny.dt.year().min().alias("a"), ny.dt.year().max().alias("b")).row(0)
    early = sorted(early_closes(years[0] - 1, years[1] + 1))
    sd = (ny + pl.duration(hours=4)).dt.date()
    minute = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
    close_min = pl.when(sd.is_in(pl.Series(early, dtype=pl.Date).implode()))
    close_min = close_min.then(EARLY_CLOSE_MIN).otherwise(REG_CLOSE_MIN)
    return df.with_columns(sd.alias("session_date")).with_columns(
        (
            (ny.dt.date() == pl.col("session_date"))
            & (minute >= REG_OPEN_MIN)
            & (minute < close_min)
        ).alias("regular")
    )


def trading_sessions() -> list[date]:
    """Sessions with daily bars (the clean layer's calendar)."""
    from veyra.clean import identity

    return identity.load_calendar()["date"].to_list()


# --------------------------------------------------------------------------- planning


@dataclass(frozen=True)
class Task:
    security_id: str
    year: int
    kind: str  # "stock" | "etf"
    pieces: tuple[tuple[str, date, date], ...]  # (ticker, first session, last session)

    @property
    def spec(self) -> str:
        return ";".join(f"{t}:{a.isoformat()}:{b.isoformat()}" for t, a, b in self.pieces)

    @property
    def path(self) -> Path:
        return partition_path(self.security_id, self.year)


def partition_path(security_id: str, year: int, root: Path | None = None) -> Path:
    return (root or MINUTE_DIR) / str(year) / f"{security_id}.parquet"


def _merge(intervals: list[tuple[date, date]]) -> list[tuple[date, date]]:
    out: list[tuple[date, date]] = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1] + timedelta(days=1):
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def _segments(ticker_map: pl.DataFrame, end_cap: date) -> dict[str, list[tuple[str, date, date]]]:
    """security_id -> its (ticker, start, end) segments; a segment that reaches the last date in
    the map is open-ended (runs to ``end_cap``)."""
    last = ticker_map["end_date"].max()
    segs: dict[str, list[tuple[str, date, date]]] = {}
    for sid, tk, a, b in ticker_map.select(
        "security_id", "ticker", "start_date", "end_date"
    ).iter_rows():
        segs.setdefault(sid, []).append((tk, a, end_cap if b >= last else min(b, end_cap)))
    return segs


def member_windows(
    universe: pl.DataFrame,
    ticker_map: pl.DataFrame,
    sessions: Sequence[date],
    end_cap: date,
    margin: int = MARGIN_SESSIONS,
) -> pl.DataFrame:
    """(security_id, ticker, start, end) for every universe member: its membership periods
    widened by ``margin`` sessions on each side, merged, then cut to the ticker segments of
    that security, so a reused ticker is never queried outside its owner's range."""
    cal = np.array(sessions, dtype="datetime64[D]")
    mem = (
        universe.filter(pl.col("member"))
        .select("security_id", "effective_start", "effective_end")
        .unique()
        .sort("security_id", "effective_start")
    )
    segs = _segments(ticker_map, end_cap)
    rows: list[tuple[str, str, date, date]] = []
    for (sid,), grp in mem.group_by(["security_id"], maintain_order=True):
        starts = np.array(grp["effective_start"].to_list(), dtype="datetime64[D]")
        ends = np.array(grp["effective_end"].to_list(), dtype="datetime64[D]")
        i0 = np.maximum(np.searchsorted(cal, starts, "left") - margin, 0)
        i1 = np.searchsorted(cal, ends, "right") - 1 + margin
        ivs = []
        for a, b in zip(i0, i1, strict=True):
            lo = cal[a].astype(date)
            hi = end_cap if b >= len(cal) else min(cal[b].astype(date), end_cap)
            if lo <= hi:
                ivs.append((lo, hi))
        for lo, hi in _merge(ivs):
            for tk, sa, sb in segs.get(sid, []):
                a, b = max(lo, sa), min(hi, sb)
                if a <= b:
                    rows.append((sid, tk, a, b))
    return _windows_frame(rows)


def etf_windows(
    ticker_map: pl.DataFrame,
    end_cap: date,
    tickers: Iterable[str] = ETF_TICKERS,
    start: date = config.HISTORY_START,
) -> pl.DataFrame:
    """Each ETF over its full history: the security that holds the ticker today (the latest
    segment), across all of that security's own segments."""
    segs = _segments(ticker_map, end_cap)
    rows: list[tuple[str, str, date, date]] = []
    for tk in tickers:
        cur = ticker_map.filter(pl.col("ticker") == tk).sort("end_date")
        if cur.is_empty():
            log.warning("ETF %s not in ticker_map; skipped", tk)
            continue
        sid = cur["security_id"][-1]
        for t, a, b in segs[sid]:
            a = max(a, start)
            if a <= b:
                rows.append((sid, t, a, b))
    return _windows_frame(rows)


def _windows_frame(rows: list[tuple[str, str, date, date]]) -> pl.DataFrame:
    return pl.DataFrame(
        rows,
        schema={"security_id": pl.String, "ticker": pl.String, "start": pl.Date, "end": pl.Date},
        orient="row",
    ).sort("security_id", "start")


def plan_tasks(windows: pl.DataFrame, kind: str, years: Iterable[int] | None = None) -> list[Task]:
    """Split windows into one task per security-year."""
    keep = set(years) if years is not None else None
    by: dict[tuple[str, int], list[tuple[str, date, date]]] = {}
    for sid, tk, a, b in windows.iter_rows():
        for y in range(a.year, b.year + 1):
            if keep is not None and y not in keep:
                continue
            lo, hi = max(a, date(y, 1, 1)), min(b, date(y, 12, 31))
            by.setdefault((sid, y), []).append((tk, lo, hi))
    return [Task(sid, y, kind, tuple(sorted(p, key=lambda x: x[1]))) for (sid, y), p in by.items()]


def load_plan(
    years: Iterable[int] | None = None, kinds: Sequence[str] = ("etf", "stock")
) -> list[Task]:
    """Every task for ``years`` from the universe and ticker map on disk."""
    from veyra import universe as uni

    sessions = trading_sessions()
    end_cap = min(config.last_complete_session(), sessions[-1] + timedelta(days=7))
    tmap = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    tasks: list[Task] = []
    if "etf" in kinds:
        tasks += plan_tasks(etf_windows(tmap, end_cap), "etf", years)
    if "stock" in kinds:
        tasks += plan_tasks(member_windows(uni.load(), tmap, sessions, end_cap), "stock", years)
    return tasks


def order_tasks(tasks: list[Task], years: Sequence[int]) -> list[Task]:
    """Years in the order given (priority), ETFs first within a year."""
    rank = {y: i for i, y in enumerate(years)}
    return sorted(
        tasks, key=lambda t: (rank.get(t.year, len(rank)), t.kind != "etf", t.security_id)
    )


# --------------------------------------------------------------------------- fetching


def _ny_ms(d: date, hour: int) -> int:
    return int(datetime(d.year, d.month, d.day, hour, tzinfo=config.NY).timestamp() * 1000)


def bars_frame(rows: list[dict[str, Any]], security_id: str, ticker: str) -> pl.DataFrame:
    """Massive aggregate rows -> typed bar frame with session flags."""

    def col(k: str) -> list[Any]:
        return [r.get(k) for r in rows]

    df = pl.DataFrame(
        {
            "ts": col("t"),
            "open": col("o"),
            "high": col("h"),
            "low": col("l"),
            "close": col("c"),
            "volume": col("v"),
            "vwap": col("vw"),
            "trades": col("n"),
        },
        schema={
            "ts": pl.Int64,
            "open": pl.Float64,
            "high": pl.Float64,
            "low": pl.Float64,
            "close": pl.Float64,
            "volume": pl.Float64,
            "vwap": pl.Float64,
            "trades": pl.Int64,
        },
        strict=False,
    )
    df = df.with_columns(
        pl.from_epoch("ts", time_unit="ms").dt.replace_time_zone("UTC").dt.convert_time_zone(NY_TZ),
        pl.lit(security_id).alias("security_id"),
        pl.lit(ticker).alias("ticker"),
    )
    df = with_session_flags(df)
    return df.select([pl.col(c).cast(t) for c, t in BAR_SCHEMA.items()])


def fetch_piece(
    client: MassiveClient, security_id: str, ticker: str, start: date, end: date
) -> tuple[pl.DataFrame, int]:
    """All bars of ``ticker`` whose session falls in [start, end]: from 20:00 ET the evening
    before ``start`` up to 20:00 ET on ``end``. Returns (bars, number of requests)."""
    frm = _ny_ms(start - timedelta(days=1), 20)
    to = _ny_ms(end, 20) - 1
    path = f"/v2/aggs/ticker/{quote(ticker, safe='')}/range/1/minute/{frm}/{to}"
    params = {"adjusted": "false", "sort": "asc", "limit": PAGE_LIMIT}
    rows: list[dict[str, Any]] = []
    n = 0
    for page in client.paginate(path, params):
        rows.extend(page)
        n += 1
    df = bars_frame(rows, security_id, ticker)
    return df.filter(pl.col("session_date").is_between(start, end)), n


def fetch_task(client: MassiveClient, task: Task) -> tuple[pl.DataFrame, int]:
    frames, n = [], 0
    for tk, a, b in task.pieces:
        df, k = fetch_piece(client, task.security_id, tk, a, b)
        frames.append(df)
        n += k
    out = pl.concat(frames) if frames else pl.DataFrame(schema=BAR_SCHEMA)
    return out.unique("ts", keep="first").sort("ts"), n


def run_task(client: MassiveClient, task: Task, root: Path, run_id: str) -> dict[str, Any]:
    """Fetch one security-year and write its partition (none if Massive has no bars)."""
    t0 = time.perf_counter()
    df, n_req = fetch_task(client, task)
    path = partition_path(task.security_id, task.year, root)
    size = 0
    if df.height:
        write_parquet_atomic(df, path)
        size = path.stat().st_size
    elif path.exists():
        path.unlink()
    return {
        "security_id": task.security_id,
        "year": task.year,
        "kind": task.kind,
        "spec": task.spec,
        "n_bars": df.height,
        "n_regular": int(df["regular"].sum()) if df.height else 0,
        "n_requests": n_req,
        "bytes": size,
        "seconds": time.perf_counter() - t0,
        "run_id": run_id,
        "fetched_at": datetime.now(UTC),
    }


# --------------------------------------------------------------------------- manifest


def read_manifest(path: Path = MANIFEST) -> pl.DataFrame:
    if not path.exists():
        return pl.DataFrame(schema=MANIFEST_SCHEMA)
    return pl.read_parquet(path)


def _write_manifest(done: dict[tuple[str, int], dict[str, Any]], path: Path) -> None:
    df = pl.DataFrame(list(done.values()), schema=MANIFEST_SCHEMA, orient="row")
    write_parquet_atomic(df.sort("year", "security_id"), path)


def pending(tasks: list[Task], manifest: pl.DataFrame, root: Path) -> list[Task]:
    """Tasks not yet done with the same spec (a partition with bars must also be on disk)."""
    have = {
        (sid, y): (spec, n)
        for sid, y, spec, n in manifest.select("security_id", "year", "spec", "n_bars").iter_rows()
    }
    out = []
    for t in tasks:
        h = have.get((t.security_id, t.year))
        if (
            h
            and h[0] == t.spec
            and (h[1] == 0 or partition_path(t.security_id, t.year, root).exists())
        ):
            continue
        out.append(t)
    return out


# --------------------------------------------------------------------------- download


def download(
    tasks: list[Task],
    workers: int = 10,
    max_minutes: float | None = None,
    client: MassiveClient | None = None,
    root: Path = MINUTE_DIR,
    progress_every: float = 30.0,
) -> dict[str, Any]:
    """Fetch every pending task in order, ``workers`` at a time, until done or out of time.

    The manifest is flushed every minute and at the end, so an interrupted run loses at
    most the partitions in flight (they are refetched next time)."""
    workers = max(1, min(workers, MAX_WORKERS))
    manifest_path = root / "_manifest.parquet"
    man = read_manifest(manifest_path)
    done = {(r["security_id"], r["year"]): r for r in man.iter_rows(named=True)}
    todo = pending(tasks, man, root)
    run_id = datetime.now(UTC).strftime("%Y%m%dT%H%M%S")
    log.info(
        "%d tasks, %d already done, %d to fetch", len(tasks), len(tasks) - len(todo), len(todo)
    )

    own = client is None
    client = client or MassiveClient(max_connections=workers)
    deadline = time.monotonic() + max_minutes * 60 if max_minutes else None
    t0 = last_log = last_flush = time.monotonic()
    stats = {"tasks": 0, "bars": 0, "bytes": 0, "requests": 0, "errors": 0}
    it = iter(todo)
    inflight: dict[Future, Task] = {}

    def submit(pool: ThreadPoolExecutor) -> None:
        while len(inflight) < workers * 2:
            if deadline and time.monotonic() > deadline:
                return
            t = next(it, None)
            if t is None:
                return
            inflight[pool.submit(run_task, client, t, root, run_id)] = t

    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            submit(pool)
            while inflight:
                fin, _ = wait(inflight, timeout=5, return_when=FIRST_COMPLETED)
                for f in fin:
                    t = inflight.pop(f)
                    try:
                        rec = f.result()
                    except Exception as e:  # keep going; the task stays pending
                        stats["errors"] += 1
                        log.error("%s %d failed: %s", t.security_id, t.year, e)
                        continue
                    done[(t.security_id, t.year)] = rec
                    stats["tasks"] += 1
                    stats["bars"] += rec["n_bars"]
                    stats["bytes"] += rec["bytes"]
                    stats["requests"] += rec["n_requests"]
                submit(pool)
                now = time.monotonic()
                if now - last_flush > 60:
                    _write_manifest(done, manifest_path)
                    last_flush = now
                if now - last_log > progress_every:
                    _log_progress(stats, now - t0, len(todo))
                    last_log = now
    finally:
        _write_manifest(done, manifest_path)
        if own:
            client.close()
    elapsed = time.monotonic() - t0
    _log_progress(stats, elapsed, len(todo))
    stats["seconds"] = elapsed
    stats["remaining"] = len(pending(tasks, read_manifest(manifest_path), root))
    return stats


def _log_progress(s: dict[str, Any], elapsed: float, total: int) -> None:
    rate = s["bars"] / elapsed if elapsed else 0.0
    per_task = elapsed / s["tasks"] if s["tasks"] else float("nan")
    log.info(
        "%d/%d partitions, %.1fM bars, %.0f MB, %d requests, %d errors | %.0fk bars/s, "
        "%.1f MB/min, ETA %.0f min",
        s["tasks"], total, s["bars"] / 1e6, s["bytes"] / 1e6, s["requests"], s["errors"],
        rate / 1e3, s["bytes"] / 1e6 / max(elapsed, 1e-9) * 60,
        (total - s["tasks"]) * per_task / 60,
    )  # fmt: skip


# --------------------------------------------------------------------------- reporting


def scan(years: Iterable[int] | None = None, root: Path = MINUTE_DIR) -> pl.LazyFrame:
    """Lazy view over stored minute bars (optionally only some years)."""
    if years is None:
        return pl.scan_parquet(root / "*" / "*.parquet")
    files = [f for y in years for f in sorted((root / str(y)).glob("*.parquet"))]
    return pl.scan_parquet(files)


def status(tasks: list[Task], root: Path = MINUTE_DIR) -> pl.DataFrame:
    """Per year: planned vs fetched partitions, bars, size; a projection for what is left
    from the measured bars per partition and bytes per bar."""
    man = read_manifest(root / "_manifest.parquet")
    plan = pl.DataFrame(
        [(t.security_id, t.year, t.kind, t.spec) for t in tasks],
        schema={"security_id": pl.String, "year": pl.Int32, "kind": pl.String, "spec": pl.String},
        orient="row",
    )
    j = plan.join(man.drop("kind"), on=["security_id", "year", "spec"], how="left")
    fetched = j.filter(pl.col("n_bars").is_not_null())
    bars_per = fetched["n_bars"].mean() or 0.0
    bytes_per_bar = (
        (fetched["bytes"].sum() / max(fetched["n_bars"].sum(), 1)) if fetched.height else 0
    )
    out = (
        j.group_by("year")
        .agg(
            pl.len().alias("planned"),
            pl.col("n_bars").is_not_null().sum().alias("fetched"),
            pl.col("n_bars").sum().alias("bars"),
            pl.col("n_regular").sum().alias("regular_bars"),
            (pl.col("bytes").sum() / 1e9).alias("gb"),
            pl.col("n_bars").mean().alias("bars_per_partition"),
        )
        .sort("year")
        .with_columns(
            (
                (pl.col("planned") - pl.col("fetched"))
                * pl.col("bars_per_partition").fill_null(bars_per)
                * bytes_per_bar
                / 1e9
            ).alias("gb_to_go")
        )
    )
    return out


# --------------------------------------------------------------------------- CLI


def _years(spec: str | None) -> list[int]:
    if not spec:
        return list(PRIORITY_YEARS)
    out: list[int] = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.minute", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("download", "status", "plan"):
        p = sub.add_parser(name)
        p.add_argument("--years", help="e.g. 2012-2021 or 2012-2021,2004; default: priority order")
        p.add_argument("--kinds", default="etf,stock", help="etf, stock or both")
        if name == "download":
            p.add_argument("--workers", type=int, default=10, help=f"<= {MAX_WORKERS}")
            p.add_argument("--max-minutes", type=float, help="stop submitting after this long")
            p.add_argument("--limit", type=int, help="at most this many partitions")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)

    years = _years(args.years)
    tasks = order_tasks(load_plan(years, tuple(args.kinds.split(","))), years)
    if args.cmd == "plan":
        n = pl.DataFrame({"year": [t.year for t in tasks], "kind": [t.kind for t in tasks]})
        with pl.Config(tbl_rows=40):
            print(n.group_by("year", "kind").len().sort("year", "kind"))
        print(f"{len(tasks)} security-years")
    elif args.cmd == "status":
        with pl.Config(tbl_rows=40, tbl_cols=12):
            print(status(tasks))
    else:
        todo = (
            tasks
            if args.limit is None
            else pending(tasks, read_manifest(), MINUTE_DIR)[: args.limit]
        )
        s = download(todo, workers=args.workers, max_minutes=args.max_minutes)
        print(s)


if __name__ == "__main__":
    main()
