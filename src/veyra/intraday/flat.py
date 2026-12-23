"""Minute bars from Massive's S3 flat files, and the merged (flat + REST) view of them.

``us_stocks_sip/minute_aggs_v1/YYYY/MM/YYYY-MM-DD.csv.gz`` holds every US ticker's minute bars
for one day (``ticker,volume,open,close,high,low,window_start,transactions``; ``window_start``
in ns UTC; no VWAP). Each day is streamed into memory, filtered to the securities in scope on
that day under the ticker they had then (the same windows as the REST path: universe members
over their membership plus a margin, cut to their ``ticker_map`` segments, and the ETFs),
flagged with the regular session, and the raw file is dropped.

Layout: ``data/raw/minute/flat/<year>/<YYYY-MM>.parquet``, one zstd file per month sorted by
(security_id, ts), with the REST schema plus ``source = "flat"`` and a null ``vwap``.
``data/raw/minute/flat/_manifest.parquet`` records each month with its exact spec (sessions
and windows), so re-running skips finished months and redoes one whose sessions changed (a
month first fetched before it ended). A finished month whose windows alone changed (an identity
rebuild re-keys ids, a new universe moves the margins) is kept, not fetched again;
``download(refetch_changed_scope=True)`` (``--refetch-changed-scope``) redoes it.

``month_bars`` merges the two sources: for each (security, session) the REST bars win where
they exist (they carry Massive's per-bar VWAP), else the flat bars.

Run ``uv run python -m veyra.intraday.flat --help``.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import logging
import time
from collections.abc import Iterable, Sequence
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import minute as M

log = logging.getLogger(__name__)

FLAT_DIR = M.MINUTE_DIR / "flat"
PREFIX = "us_stocks_sip/minute_aggs_v1"
MAX_GETS = 8

FLAT_SCHEMA: dict[str, pl.DataType] = {**M.BAR_SCHEMA, "source": pl.String()}

MANIFEST_SCHEMA: dict[str, pl.DataType] = {
    "year": pl.Int32(),
    "month": pl.Int32(),
    "spec": pl.String(),
    "n_sessions": pl.Int32(),
    "missing_days": pl.String(),
    "n_bars": pl.Int64(),
    "n_regular": pl.Int64(),
    "n_securities": pl.Int32(),
    "gz_bytes": pl.Int64(),
    "bytes": pl.Int64(),
    "seconds": pl.Float64(),
    "fetched_at": pl.Datetime("us", "UTC"),
}

CSV_SCHEMA = {
    "ticker": pl.String,
    "volume": pl.Float64,
    "open": pl.Float64,
    "close": pl.Float64,
    "high": pl.Float64,
    "low": pl.Float64,
    "window_start": pl.Int64,
    "transactions": pl.Int64,
}


def month_path(year: int, month: int, root: Path = FLAT_DIR) -> Path:
    return root / str(year) / f"{year}-{month:02d}.parquet"


def s3_client(workers: int = MAX_GETS) -> Any:
    import boto3
    import botocore.config

    kid, secret = config.flatfiles_credentials()
    return boto3.client(
        "s3",
        endpoint_url=config.FLATFILES_ENDPOINT,
        aws_access_key_id=kid,
        aws_secret_access_key=secret,
        config=botocore.config.Config(
            signature_version="s3v4",
            max_pool_connections=workers,
            retries={"max_attempts": 8, "mode": "standard"},
            read_timeout=120,
        ),
    )


def day_key(d: date) -> str:
    return f"{PREFIX}/{d:%Y}/{d:%m}/{d.isoformat()}.csv.gz"


# --------------------------------------------------------------------------- parsing


def parse_day(raw: bytes, d: date, windows: pl.DataFrame) -> pl.DataFrame:
    """One day's flat file (gzipped CSV bytes) -> bars of the securities in scope on ``d``."""
    allowed = windows.filter((pl.col("start") <= d) & (pl.col("end") >= d)).select(
        "ticker", "security_id"
    )
    dup = allowed.filter(pl.col("ticker").is_duplicated())
    if dup.height:  # never expected: windows are cut to ticker_map segments
        log.warning("%s: ticker claimed twice %s", d, dup["ticker"].unique().to_list()[:5])
        allowed = allowed.unique("ticker", keep="first")
    df = pl.read_csv(io.BytesIO(raw), schema_overrides=CSV_SCHEMA)
    df = df.join(allowed, on="ticker", how="inner")
    df = df.select(
        "security_id",
        "ticker",
        pl.from_epoch("window_start", time_unit="ns")
        .dt.cast_time_unit("ms")
        .dt.replace_time_zone("UTC")
        .dt.convert_time_zone(M.NY_TZ)
        .alias("ts"),
        "open",
        "high",
        "low",
        "close",
        "volume",
        pl.lit(None, pl.Float64).alias("vwap"),
        pl.col("transactions").alias("trades"),
    )
    df = M.with_session_flags(df).with_columns(pl.lit("flat").alias("source"))
    return df.select([pl.col(c).cast(t) for c, t in FLAT_SCHEMA.items()])


# --------------------------------------------------------------------------- planning


def all_windows() -> tuple[pl.DataFrame, list[date], date]:
    """Universe and ETF windows (security_id, ticker, start, end), the sessions, the end cap."""
    from veyra import universe as uni

    sessions = M.trading_sessions()
    end_cap = min(config.last_complete_session(), sessions[-1] + timedelta(days=7))
    tmap = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    w = pl.concat(
        [M.etf_windows(tmap, end_cap), M.member_windows(uni.load(), tmap, sessions, end_cap)]
    )
    return w, [s for s in sessions if s <= end_cap], end_cap


def month_spec(year: int, month: int, sessions: list[date], windows: pl.DataFrame) -> str:
    lo, hi = date(year, month, 1), (date(year, month, 28) + timedelta(days=4)).replace(day=1)
    days = [s for s in sessions if lo <= s < hi]
    w = windows.filter((pl.col("start") < hi) & (pl.col("end") >= lo)).sort(
        "security_id", "ticker", "start"
    )
    h = hashlib.sha1()
    h.update(",".join(d.isoformat() for d in days).encode())
    for row in w.iter_rows():
        h.update("|".join(str(x) for x in row).encode())
    return f"{len(days)}:{h.hexdigest()[:16]}"


def spec_sessions(spec: str) -> str:
    """The session-count part of a month spec (``21`` of ``21:<hash>``)."""
    return spec.split(":", 1)[0]


# Massive posts a session's file the next morning. A file still absent this many days after the
# session will not come; before that the session is asked for again.
MISSING_FINAL_DAYS = 7


def missing_is_final(session: date, fetched_at: datetime) -> bool:
    """Whether a file that was absent at ``fetched_at`` is taken as never made."""
    return (fetched_at.date() - session).days >= MISSING_FINAL_DAYS


def is_done(
    rec: dict[str, Any] | None, spec: str, on_disk: bool, refetch_changed_scope: bool = False
) -> bool:
    """Whether a manifest record finishes its month under the current ``spec``: written
    (``on_disk``, or no bars) under the same spec, or (unless ``refetch_changed_scope``) under
    the same number of sessions with other windows. The hash covers every window's security
    id and dates, so an identity re-cut or a rebuilt universe changes it for nearly every past
    month; re-fetching them would download the whole history again for bars that are per
    ticker and minute (re-key their ids with ``identity.remap_ids`` instead). A month with a
    session whose file may still come (``missing_is_final``) is not finished."""
    if rec is None or not (rec["n_bars"] == 0 or on_disk):
        return False
    missing = [date.fromisoformat(d) for d in (rec["missing_days"] or "").split(",") if d]
    if not all(missing_is_final(d, rec["fetched_at"]) for d in missing):
        return False
    if rec["spec"] == spec:
        return True
    return not refetch_changed_scope and spec_sessions(rec["spec"]) == spec_sessions(spec)


def months_in(years: Sequence[int], sessions: list[date]) -> list[tuple[int, int]]:
    have = {(s.year, s.month) for s in sessions}
    return [(y, m) for y in years for m in range(1, 13) if (y, m) in have]


def read_manifest(root: Path = FLAT_DIR) -> pl.DataFrame:
    p = root / "_manifest.parquet"
    return pl.read_parquet(p) if p.exists() else pl.DataFrame(schema=MANIFEST_SCHEMA)


# --------------------------------------------------------------------------- download


def download(
    years: Sequence[int] | None = None,
    workers: int = 6,
    max_minutes: float | None = None,
    root: Path = FLAT_DIR,
    s3: Any = None,
    plan: tuple[pl.DataFrame, list[date], date] | None = None,
    refetch_changed_scope: bool = False,
) -> dict[str, Any]:
    """Fetch every pending month of ``years`` (in that order; default: every year, by
    priority), ``workers`` GETs at a time.
    A finished month whose windows changed is kept and counted in ``scope_changed_kept``
    (see ``is_done``); ``refetch_changed_scope`` fetches it again."""
    workers = max(1, min(workers, MAX_GETS))
    windows, sessions, _ = plan or all_windows()
    if years is None:
        years = M.years_through(M.PRIORITY_YEARS, sessions[-1])
    man = read_manifest(root)
    done = {(r["year"], r["month"]): r for r in man.iter_rows(named=True)}
    todo = []
    kept = 0
    for y, m in months_in(years, sessions):
        spec = month_spec(y, m, sessions, windows)
        rec = done.get((y, m))
        if rec is not None and is_done(
            rec, spec, month_path(y, m, root).exists(), refetch_changed_scope
        ):
            kept += int(rec["spec"] != spec)
            continue
        days = [s for s in sessions if s.year == y and s.month == m]
        todo.append((y, m, spec, days))
    if kept:
        log.warning(
            "flat files: %d finished months have other windows and are kept as they are "
            "(refetch_changed_scope=True fetches them again)",
            kept,
        )
    log.info("flat files: %d months to fetch", len(todo))
    if not todo:
        return {"months": 0, "remaining": 0, "scope_changed_kept": kept}

    s3 = s3 or s3_client(workers)
    deadline = time.monotonic() + max_minutes * 60 if max_minutes else None
    t0 = last_log = time.monotonic()
    stats = {"months": 0, "days": 0, "bars": 0, "gz_bytes": 0, "bytes": 0, "errors": 0,
             "scope_changed_kept": kept}  # fmt: skip
    # per month: expected days, parsed frames, missing days, bytes downloaded, start time
    buf: dict[tuple[int, int], dict[str, Any]] = {}
    queue = [(y, m, d) for y, m, _, days in todo for d in days]
    specs = {(y, m): spec for y, m, spec, _ in todo}
    for y, m, _, days in todo:
        buf[(y, m)] = {"n": len(days), "frames": [], "missing": [], "gz": 0, "t0": None, "fail": 0}
    it = iter(queue)
    inflight: dict[Future, tuple[int, int, date]] = {}
    started: set[tuple[int, int]] = set()

    def fetch(d: date) -> tuple[pl.DataFrame | None, int]:
        from botocore.exceptions import BotoCoreError, ClientError

        for attempt in range(4):
            try:
                obj = s3.get_object(Bucket=config.FLATFILES_BUCKET, Key=day_key(d))
                raw = obj["Body"].read()
                break
            except ClientError as e:
                if e.response.get("Error", {}).get("Code") in ("NoSuchKey", "404"):
                    return None, 0
                if attempt == 3:
                    raise
            except (BotoCoreError, OSError):
                if attempt == 3:
                    raise
            time.sleep(2.0 * 2**attempt)
        n = len(raw)
        df = parse_day(raw, d, windows)
        del raw  # the day file is never kept
        return df, n

    nxt: list[tuple[int, int, date] | None] = [next(it, None)]

    def submit(pool: ThreadPoolExecutor) -> None:
        # days of a started month are always submitted; no month is started after the deadline
        while len(inflight) < workers * 2 and nxt[0] is not None:
            y, m, d = nxt[0]
            if (y, m) not in started:
                if deadline and time.monotonic() > deadline:
                    return
                started.add((y, m))
                buf[(y, m)]["t0"] = time.monotonic()
            inflight[pool.submit(fetch, d)] = nxt[0]
            nxt[0] = next(it, None)

    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            submit(pool)
            while inflight:
                fin, _ = wait(inflight, timeout=5, return_when=FIRST_COMPLETED)
                for f in fin:
                    y, m, d = inflight.pop(f)
                    b = buf[(y, m)]
                    try:
                        df, n = f.result()
                    except Exception as e:
                        log.error("%s failed: %s", d, e)
                        stats["errors"] += 1
                        b["fail"] += 1
                        df, n = None, 0
                    else:
                        if df is None:
                            b["missing"].append(d.isoformat())
                        else:
                            b["frames"].append(df)
                        b["gz"] += n
                        stats["days"] += 1
                        stats["gz_bytes"] += n
                    b["n"] -= 1
                    if b["n"] == 0:
                        if b["fail"] == 0:
                            rec = _write_month(y, m, specs[(y, m)], b, root)
                            done[(y, m)] = rec
                            stats["months"] += 1
                            stats["bars"] += rec["n_bars"]
                            stats["bytes"] += rec["bytes"]
                            _write_manifest(done, root)
                        del buf[(y, m)]
                submit(pool)
                now = time.monotonic()
                if now - last_log > 30:
                    _log(stats, now - t0, len(todo))
                    last_log = now
    finally:
        _write_manifest(done, root)
    stats["seconds"] = time.monotonic() - t0
    _log(stats, stats["seconds"], len(todo))
    stats["remaining"] = len(todo) - stats["months"]
    return stats


def _write_month(y: int, m: int, spec: str, b: dict[str, Any], root: Path) -> dict[str, Any]:
    frames = b["frames"]
    df = pl.concat(frames) if frames else pl.DataFrame(schema=FLAT_SCHEMA)
    df = df.unique(["security_id", "ts"], keep="first").sort("security_id", "ts")
    path = month_path(y, m, root)
    size = 0
    if df.height:
        write_parquet_atomic(df, path)
        size = path.stat().st_size
    return {
        "year": y,
        "month": m,
        "spec": spec,
        "n_sessions": len(frames) + len(b["missing"]),
        "missing_days": ",".join(b["missing"]),
        "n_bars": df.height,
        "n_regular": int(df["regular"].sum()) if df.height else 0,
        "n_securities": df["security_id"].n_unique() if df.height else 0,
        "gz_bytes": b["gz"],
        "bytes": size,
        "seconds": time.monotonic() - (b["t0"] or time.monotonic()),
        "fetched_at": datetime.now(UTC),
    }


def _write_manifest(done: dict[tuple[int, int], dict[str, Any]], root: Path) -> None:
    df = pl.DataFrame(list(done.values()), schema=MANIFEST_SCHEMA, orient="row")
    write_parquet_atomic(df.sort("year", "month"), root / "_manifest.parquet")


def _log(s: dict[str, Any], elapsed: float, total: int) -> None:
    log.info(
        "%d/%d months, %d days, %.0fM bars, %.2f GB downloaded (%.0f MB/s), %.2f GB written "
        "(%.1f B/bar), %d errors, %.1f min",
        s["months"], total, s["days"], s["bars"] / 1e6, s["gz_bytes"] / 1e9,
        s["gz_bytes"] / 1e6 / max(elapsed, 1e-9), s["bytes"] / 1e9,
        s["bytes"] / max(s["bars"], 1), s["errors"], elapsed / 60,
    )  # fmt: skip


# --------------------------------------------------------------------------- merged view


def month_bars(
    year: int,
    month: int,
    root: Path = FLAT_DIR,
    rest_root: Path = M.MINUTE_DIR,
    ids: Iterable[str] | None = None,
    pairs: pl.DataFrame | None = None,
    columns: Sequence[str] | None = None,
) -> pl.DataFrame:
    """The month's bars from both sources, with a ``source`` column: REST bars (which have
    per-bar VWAP) for every (security, session) REST has, flat-file bars for the rest.
    ``ids``: only these securities. ``pairs``: only these (``security_id``,
    ``session_date``) rows; ``columns``: only these columns (it must hold the two keys and
    ``ts``). Both are applied while reading: a whole month at once is several GB."""
    lo, hi = date(year, month, 1), (date(year, month, 28) + timedelta(days=4)).replace(day=1)
    fp = month_path(year, month, root)
    keys = ["security_id", "session_date"]
    cols = list(FLAT_SCHEMA) if columns is None else list(columns)
    if pairs is not None:
        pairs = pairs.select(keys).unique()
        in_pairs = set(pairs["security_id"].to_list())
        ids = in_pairs if ids is None else in_pairs & set(ids)
    keep_ids = None if ids is None else set(ids)
    sel = None if keep_ids is None else pl.Series(sorted(keep_ids), dtype=pl.String).implode()

    def read(lf: pl.LazyFrame) -> pl.DataFrame:
        if pairs is not None:
            lf = lf.join(pairs.lazy(), on=keys, how="semi")
        return lf.select([pl.col(c).cast(FLAT_SCHEMA[c]) for c in cols]).collect()

    if not fp.exists():
        flat = pl.DataFrame(schema={c: FLAT_SCHEMA[c] for c in cols})
    elif sel is None and columns is None:
        flat = pl.read_parquet(fp)
    else:
        lf = pl.scan_parquet(fp)
        flat = read(lf if sel is None else lf.filter(pl.col("security_id").is_in(sel)))
    rest_files = sorted((rest_root / str(year)).glob("*.parquet"))
    if keep_ids is not None:
        rest_files = [f for f in rest_files if f.stem in keep_ids]
    if not rest_files:
        return flat
    rest = read(
        pl.scan_parquet(rest_files)
        .filter(pl.col("session_date") >= lo, pl.col("session_date") < hi)
        .with_columns(pl.lit("rest").alias("source"))
    )
    have = rest.select(keys).unique()
    keep = flat.join(have, on=keys, how="anti")
    return pl.concat([rest, keep]).sort("security_id", "ts")


def scan(years: Iterable[int] | None = None, root: Path = FLAT_DIR) -> pl.LazyFrame:
    """Lazy view over the flat-file store (no REST VWAP; see ``month_bars``)."""
    if years is None:
        return pl.scan_parquet(root / "*" / "*.parquet")
    return pl.scan_parquet([f for y in years for f in sorted((root / str(y)).glob("*.parquet"))])


def status(root: Path = FLAT_DIR) -> pl.DataFrame:
    man = read_manifest(root)
    return (
        man.group_by("year")
        .agg(
            pl.len().alias("months"),
            pl.col("n_sessions").sum().alias("sessions"),
            (pl.col("missing_days").str.len_chars() > 0).sum().alias("months_with_missing"),
            pl.col("n_bars").sum().alias("bars"),
            (pl.col("n_regular").sum() / pl.col("n_bars").sum()).alias("regular_share"),
            pl.col("n_securities").max().alias("max_securities"),
            (pl.col("gz_bytes").sum() / 1e9).alias("gz_gb"),
            (pl.col("bytes").sum() / 1e9).alias("gb"),
            (pl.col("bytes").sum() / pl.col("n_bars").sum()).alias("bytes_per_bar"),
        )
        .sort("year")
    )


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.flat", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("download")
    p.add_argument("--years", help="e.g. 2012-2021 or 2004-2026; default: priority order")
    p.add_argument("--workers", type=int, default=6, help=f"concurrent GETs, <= {MAX_GETS}")
    p.add_argument("--max-minutes", type=float, help="start no new month after this long")
    p.add_argument(
        "--refetch-changed-scope",
        action="store_true",
        help="also fetch again finished months whose windows changed",
    )
    sub.add_parser("status")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for noisy in ("botocore", "boto3", "urllib3", "s3transfer"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    if args.cmd == "status":
        with pl.Config(tbl_rows=40, tbl_cols=12):
            print(status())
        return
    years = M._years(args.years) if args.years else None
    print(
        download(
            years,
            workers=args.workers,
            max_minutes=args.max_minutes,
            refetch_changed_scope=args.refetch_changed_scope,
        )
    )


if __name__ == "__main__":
    main()
