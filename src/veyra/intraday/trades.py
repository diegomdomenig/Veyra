"""Order-flow and auction features from Massive's trades flat files.

``us_stocks_sip/trades_v1/YYYY/MM/YYYY-MM-DD.csv.gz`` holds every US trade of one day
(``ticker,conditions,correction,exchange,id,participant_timestamp,price,sequence_number,
sip_timestamp,size,tape,trf_id,trf_timestamp``; 0.6-0.7 GB gzipped a day in 2019, 2.3 GB in
2025). Each day is streamed from S3 (``S3Stream`` reopens the GET at the current offset if the
connection drops), decompressed and parsed in record batches, filtered at once to the tickers in
scope that day (universe members over their membership plus a margin and the ETFs, under the
ticker they had then: ``flat.all_windows``), and reduced to one row per security-session by
``trades_features.session_features``. The file is sorted by ticker, so a ticker's trades are
reduced as soon as the next ticker starts and memory stays at a few hundred MB per day in
flight. Nothing raw is kept.

Layout under ``data/clean/intraday/trades/``:

- ``conditions.parquet`` / ``exchanges.parquet``: Massive's condition codes with their update
  rules, and the exchange ids (``uv run python -m veyra.intraday.trades reference``).
- ``_days/<YYYY-MM-DD>.parquet``: finished sessions of months still in progress (resume unit).
- ``parts/<year>/<YYYY-MM>.parquet`` (sessions before 2022) and
  ``parts_holdout/<year>/<YYYY-MM>.parquet`` (2022 on): one zstd file per month. The folder
  split is historical (``STORAGE_SPLIT_YEAR``); the seal is ``HOLDOUT_START_YEAR``: ``scan``
  reads 2022-2023 from ``parts_holdout/`` as research data and 2024 on only when the holdout
  is open, ``scan_holdout`` the sealed years.
- ``_manifest.parquet``: one row per session with its spec (feature version and scope hash),
  so re-running skips finished sessions. A finished session whose scope hash changed (an
  identity rebuild re-keys ids, a new universe moves the margins) is kept, not fetched again:
  a day is 0.6-2.3 GB, and the whole history is terabytes. ``run(refetch_changed_scope=True)``
  (``--refetch-changed-scope``) redoes them; a new ``FEATURE_VERSION`` always does.

``known`` is the next session (the features use the whole session); the columns in
``trades_features.USABLE_SAME_DAY`` (``*_1530``, ``*_first30``, the opening auction) use only
trades public before 15:30 ET (12:30 on early closes) and may be used on ``session_date``.

Run ``uv run python -m veyra.intraday.trades --help``.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import logging
import threading
import time
from collections.abc import Callable, Iterator, Mapping, Sequence
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any, BinaryIO

import polars as pl
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pcsv

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import flat as FL
from veyra.intraday import minute as M
from veyra.intraday import trades_features as TF

log = logging.getLogger(__name__)

PREFIX = "us_stocks_sip/trades_v1"
OUT_DIR = config.DATA_DIR / "clean" / "intraday" / "trades"
# parts_holdout/ holds 2022 onwards: the holdout start when the trades were built. It is only
# a folder now; the seal is HOLDOUT_START_YEAR (config.HOLDOUT_START, 2024 since 2026-12-16).
STORAGE_SPLIT_YEAR = 2022
HOLDOUT_START_YEAR = config.HOLDOUT_START.year
MAX_GETS = 6
FEATURE_VERSION = "1"
FLUSH_ROWS = 300_000
BLOCK_SIZE = 16 << 20

# Research years first (2023 back to 2012), then early history, then the sealed holdout.
PRIORITY_YEARS: tuple[int, ...] = (
    *range(2023, 2011, -1),
    *range(2011, 2003, -1),
    *range(2024, 2027),
)

CSV_COLUMNS = {
    "ticker": pa.string(),
    "conditions": pa.string(),
    "correction": pa.int32(),
    "exchange": pa.int32(),
    "price": pa.float64(),
    "sequence_number": pa.int64(),
    "sip_timestamp": pa.int64(),
    "size": pa.float64(),
}

MANIFEST_SCHEMA: dict[str, pl.DataType] = {
    "session_date": pl.Date(),
    "spec": pl.String(),
    "status": pl.String(),  # ok | missing | error
    "n_rows": pl.Int64(),  # trades in the file
    "n_scope": pl.Int64(),  # trades of securities in scope
    "n_securities": pl.Int32(),
    "n_unknown_cond": pl.Int64(),
    "unknown_codes": pl.String(),
    "gz_bytes": pl.Int64(),
    "seconds": pl.Float64(),
    "error": pl.String(),
    "fetched_at": pl.Datetime("us", "UTC"),
}


def day_key(d: date) -> str:
    return f"{PREFIX}/{d:%Y}/{d:%m}/{d.isoformat()}.csv.gz"


def parts_dir(year: int, root: Path = OUT_DIR) -> Path:
    return root / ("parts_holdout" if year >= STORAGE_SPLIT_YEAR else "parts") / str(year)


def month_path(year: int, month: int, root: Path = OUT_DIR) -> Path:
    return parts_dir(year, root) / f"{year}-{month:02d}.parquet"


def day_path(d: date, root: Path = OUT_DIR) -> Path:
    return root / "_days" / f"{d.isoformat()}.parquet"


# --------------------------------------------------------------------------- reference tables


def fetch_reference(root: Path = OUT_DIR) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Store Massive's stock condition codes (with update rules) and exchange ids."""
    from veyra.massive.client import MassiveClient

    with MassiveClient() as c:
        conds = c.fetch_all("/v3/reference/conditions", {"asset_class": "stocks", "limit": 1000})
        exch = c.fetch_all("/v3/reference/exchanges", {"asset_class": "stocks", "locale": "us"})
    rows = []
    for r in conds:
        u = r.get("update_rules") or {}
        cons, mc = u.get("consolidated") or {}, u.get("market_center") or {}
        sip = r.get("sip_mapping") or {}
        rows.append(
            {
                "id": int(r["id"]),
                "type": r.get("type"),
                "name": r.get("name"),
                "data_types": ",".join(r.get("data_types") or []),
                "is_trade": "trade" in (r.get("data_types") or []),
                "sip_cta": sip.get("CTA"),
                "sip_utp": sip.get("UTP"),
                "sip_finra": sip.get("FINRA_TDDS"),
                "legacy": bool(r.get("legacy")),
                "cons_high_low": bool(cons.get("updates_high_low")),
                "cons_open_close": bool(cons.get("updates_open_close")),
                "cons_volume": bool(cons.get("updates_volume")),
                "mc_high_low": bool(mc.get("updates_high_low")),
                "mc_open_close": bool(mc.get("updates_open_close")),
                "mc_volume": bool(mc.get("updates_volume")),
            }
        )
    ct = pl.DataFrame(rows).sort("is_trade", "id", descending=[True, False])
    et = pl.DataFrame(
        [
            {k: r.get(k) for k in ("id", "type", "mic", "operating_mic", "participant_id", "name")}
            for r in exch
        ]
    ).sort("id")
    write_parquet_atomic(ct, root / "conditions.parquet")
    write_parquet_atomic(et, root / "exchanges.parquet")
    return ct, et


def load_conditions(root: Path = OUT_DIR) -> pl.DataFrame:
    p = root / "conditions.parquet"
    if not p.exists():
        return fetch_reference(root)[0]
    return pl.read_parquet(p)


# --------------------------------------------------------------------------- S3 streaming


class S3Stream(io.RawIOBase):
    """A read-only stream over one S3 object that resumes with a Range GET after a dropped
    connection, so a multi-minute download never restarts from zero."""

    def __init__(self, s3: Any, key: str, retries: int = 8):
        self.s3, self.key, self.retries = s3, key, retries
        self.pos = 0
        self.size: int | None = None
        self.body: Any = None
        self._open()

    def _open(self) -> None:
        kw: dict[str, Any] = {"Bucket": config.FLATFILES_BUCKET, "Key": self.key}
        if self.pos:
            kw["Range"] = f"bytes={self.pos}-"
        obj = self.s3.get_object(**kw)
        if self.size is None:
            self.size = int(obj["ContentLength"])
        self.body = obj["Body"]

    def readable(self) -> bool:
        return True

    def readinto(self, b: Any) -> int:  # type: ignore[override]
        from botocore.exceptions import BotoCoreError

        want = len(b)
        for attempt in range(self.retries + 1):
            try:
                data = self.body.read(want)
                if not data and self.size is not None and self.pos < self.size:
                    raise OSError("premature end of stream")
                n = len(data)
                b[:n] = data
                self.pos += n
                return n
            except (BotoCoreError, OSError) as e:
                if attempt == self.retries:
                    raise
                log.warning("%s at %d: %s; resuming", self.key, self.pos, e)
                time.sleep(min(2.0 * 2**attempt, 60))
                with contextlib.suppress(Exception):
                    self.body.close()
                self._open()
        return 0

    def close(self) -> None:
        if self.body is not None:
            with contextlib.suppress(Exception):
                self.body.close()
        super().close()


# --------------------------------------------------------------------------- one day


class NotGroupedError(RuntimeError):
    """A ticker reappeared after its trades were reduced (the file is not grouped by ticker)."""


@dataclass
class DayResult:
    day: date
    frame: pl.DataFrame | None
    n_rows: int = 0
    n_scope: int = 0
    gz_bytes: int = 0
    seconds: float = 0.0
    unknown: dict[str, int] = field(default_factory=dict)


def _reader(raw: BinaryIO, columns: dict[str, pa.DataType] = CSV_COLUMNS) -> Any:
    """Record-batch reader over a gzipped CSV stream, keeping and typing ``columns``."""
    stream = pa.CompressedInputStream(pa.PythonFile(raw, mode="r"), "gzip")
    return pcsv.open_csv(
        stream,
        read_options=pcsv.ReadOptions(block_size=BLOCK_SIZE),
        convert_options=pcsv.ConvertOptions(column_types=columns, include_columns=list(columns)),
    )


def reduce_stream(
    raw: BinaryIO,
    d: date,
    allowed: pl.DataFrame,
    rules: dict[int, tuple[bool, bool, bool]],
    primary: dict[str, int] | None = None,
    flush_rows: int = FLUSH_ROWS,
    product: Product | None = None,
) -> DayResult:
    """Features of every security in ``allowed`` (ticker, security_id) from one day's gzipped
    trades CSV, read in record batches, reduced by ``product`` (default ``SESSION``). A
    ticker's trades are reduced once a later ticker appears; a ticker that comes back
    afterwards raises ``NotGroupedError``."""
    t0 = time.monotonic()
    prod = product or SESSION
    s = TF.Session.of(d, TF.early_close_day(d))
    scope = pa.array(allowed["ticker"].to_list(), pa.string())
    combos: dict[str | None, int] = {}
    pending: list[pl.DataFrame] = []
    n_pending = 0
    done: set[str] = set()
    outs: list[pl.DataFrame] = []
    res = DayResult(d, None)

    def reduce(df: pl.DataFrame) -> None:
        if df.height:
            outs.append(prod.reduce(df, s, primary))

    def prepare(tbl: pa.Table) -> pl.DataFrame:
        df = pl.from_arrow(tbl)
        assert isinstance(df, pl.DataFrame)
        new = [c for c in df["conditions"].unique().to_list() if c not in combos]
        for c in new:
            combos[c] = TF.combo_flags(c, rules)
            if combos[c] & TF.UNKNOWN:
                log.warning("%s: unknown condition codes in %r", d, c)
        cf = pl.DataFrame(
            {"conditions": list(combos), "flags": list(combos.values())},
            schema={"conditions": pl.String, "flags": pl.Int32},
        )
        df = df.join(cf, on="conditions", how="left", nulls_equal=True).join(
            allowed, on="ticker", how="inner"
        )
        unk = df.filter((pl.col("flags") & TF.UNKNOWN) != 0)
        for c, n in unk.group_by("conditions").len().iter_rows():
            res.unknown[c] = res.unknown.get(c, 0) + n
        return df.select(
            "security_id",
            "ticker",
            pl.col("sip_timestamp").alias("ts"),
            pl.col("sequence_number").alias("seq"),
            "price",
            "size",
            "exchange",
            pl.col("correction").fill_null(0),
            "flags",
        ).cast(TF.TRADE_SCHEMA)  # type: ignore[arg-type]

    for batch in _reader(raw):
        res.n_rows += batch.num_rows
        if batch.num_rows == 0:
            continue
        tk = batch.column("ticker")
        sub = batch.filter(pc.is_in(tk, value_set=scope))
        last = tk[-1].as_py()
        if sub.num_rows:
            seen = set(pc.unique(sub.column("ticker")).to_pylist())
            if seen & done:
                raise NotGroupedError(f"{d}: tickers reappear: {sorted(seen & done)[:5]}")
            df = prepare(pa.Table.from_batches([sub]))
            res.n_scope += df.height
            pending.append(df)
            n_pending += df.height
        if n_pending >= flush_rows:
            cur = pl.concat(pending)
            ready = cur.filter(pl.col("ticker") != last)
            done.update(ready["ticker"].unique().to_list())
            reduce(ready)
            pending = [cur.filter(pl.col("ticker") == last)]
            n_pending = pending[0].height
    if pending:
        reduce(pl.concat(pending))
    res.frame = pl.concat(outs) if outs else pl.DataFrame(schema=dict(prod.schema))
    res.seconds = time.monotonic() - t0
    return res


def process_day(
    s3: Any,
    d: date,
    allowed: pl.DataFrame,
    rules: dict[int, tuple[bool, bool, bool]],
    primary: dict[str, int] | None = None,
    product: Product | None = None,
) -> DayResult:
    """Stream one day from S3 and reduce it; ``frame`` is None if the file does not exist."""
    from botocore.exceptions import ClientError

    t0 = time.monotonic()
    try:
        raw = S3Stream(s3, day_key(d))
    except ClientError as e:
        if e.response.get("Error", {}).get("Code") in ("NoSuchKey", "404"):
            return DayResult(d, None)
        raise
    try:
        res = reduce_stream(
            io.BufferedReader(raw, 8 << 20), d, allowed, rules, primary, product=product
        )
        res.gz_bytes = raw.pos
    finally:
        raw.close()
    res.seconds = time.monotonic() - t0
    return res


# --------------------------------------------------------------------------- planning


@dataclass
class Plan:
    windows: pl.DataFrame
    sessions: list[date]
    primary: dict[str, int]
    rules: dict[int, tuple[bool, bool, bool]]

    def allowed(self, d: date) -> pl.DataFrame:
        a = self.windows.filter((pl.col("start") <= d) & (pl.col("end") >= d)).select(
            "ticker", "security_id"
        )
        return a.unique("ticker", keep="first", maintain_order=True)

    def spec(self, d: date, version: str = FEATURE_VERSION) -> str:
        h = hashlib.sha1(version.encode())
        for tk, sid in self.allowed(d).sort("ticker").iter_rows():
            h.update(f"{tk}|{sid};".encode())
        return f"v{version}:{h.hexdigest()[:16]}"


@dataclass(frozen=True)
class Product:
    """What one pass over the trade files produces: ``reduce`` (one security-session's
    trades -> rows), the output ``schema``, ``finish`` (a month's rows -> the stored part) and
    the folder ``root`` with its own manifest. ``version`` enters every session's spec, so a
    new version reprocesses every session of that product."""

    name: str
    version: str
    root: Path
    reduce: Callable[[pl.DataFrame, TF.Session, Mapping[str, int] | None], pl.DataFrame]
    schema: Mapping[str, pl.DataType]
    finish: Callable[[pl.DataFrame, Plan], pl.DataFrame]


def _finish_sessions(df: pl.DataFrame, plan: Plan) -> pl.DataFrame:
    """Session features: ``known`` = the next session."""
    nxt = TF.next_sessions(df["session_date"].unique().to_list(), plan.sessions)
    known = pl.DataFrame(
        {"session_date": list(nxt), "_k": list(nxt.values())},
        schema={"session_date": pl.Date, "_k": pl.Date},
    )
    return (
        df.drop("known")
        .join(known, on="session_date", how="left")
        .rename({"_k": "known"})
        .select(list(TF.FEATURE_SCHEMA))
        .sort("session_date", "security_id")
    )


SESSION = Product(
    "session", FEATURE_VERSION, OUT_DIR, TF.session_features, TF.FEATURE_SCHEMA, _finish_sessions
)


def load_plan(root: Path = OUT_DIR) -> Plan:
    """Scope windows, sessions, primary exchanges and condition rules. The condition table
    lives under ``root`` (the session product's folder: every product shares it)."""
    windows, sessions, _ = FL.all_windows()
    sm = pl.read_parquet(
        config.DATA_DIR / "clean" / "security_master.parquet",
        columns=["security_id", "primary_exchange"],
    )
    primary = {
        sid: TF.MIC_TO_EXCHANGE[mic] for sid, mic in sm.iter_rows() if mic in TF.MIC_TO_EXCHANGE
    }
    rules = TF.condition_rules(load_conditions(root))
    return Plan(windows, sessions, primary, rules)


def spec_version(spec: str) -> str:
    """The feature-version part of a session spec (``v1`` of ``v1:<scope hash>``)."""
    return spec.split(":", 1)[0]


def is_recorded(
    rec: dict[str, Any] | None, spec: str, refetch_changed_scope: bool = False
) -> bool:
    """Whether a manifest record answers for its session under the current ``spec``: ok or
    missing under the same spec, or (unless ``refetch_changed_scope``) under the same feature
    version with another scope hash. The scope hash covers every (ticker, security_id) pair
    in scope, so an identity re-cut or a rebuilt universe changes it for nearly every past
    session; re-fetching all of them would download terabytes for features that are per
    ticker and day (re-key their ids with ``identity.remap_ids`` instead)."""
    if rec is None or rec["status"] not in ("ok", "missing"):
        return False
    if rec["spec"] == spec:
        return True
    return not refetch_changed_scope and spec_version(rec["spec"]) == spec_version(spec)


def is_done(rec: dict[str, Any] | None, spec: str, refetch_changed_scope: bool = False) -> bool:
    """``is_recorded``, and not a session whose missing file may still come: that one is asked
    for again (``flat.missing_is_final``)."""
    if not is_recorded(rec, spec, refetch_changed_scope):
        return False
    return rec["status"] == "ok" or FL.missing_is_final(rec["session_date"], rec["fetched_at"])


def read_manifest(root: Path = OUT_DIR) -> pl.DataFrame:
    p = root / "_manifest.parquet"
    return pl.read_parquet(p) if p.exists() else pl.DataFrame(schema=MANIFEST_SCHEMA)


def _write_manifest(done: dict[date, dict[str, Any]], root: Path) -> None:
    df = pl.DataFrame(list(done.values()), schema=MANIFEST_SCHEMA, orient="row")
    write_parquet_atomic(df.sort("session_date"), root / "_manifest.parquet")


def _finish_month(
    y: int, m: int, days: list[date], plan: Plan, root: Path, product: Product | None = None
) -> Path | None:
    """Assemble a month's part from its day files (and any earlier part), then drop them."""
    prod = product or SESSION
    path = month_path(y, m, root)
    files = [day_path(d, root) for d in days if day_path(d, root).exists()]
    frames = [pl.read_parquet(f) for f in files]
    redo = {d for d in days if day_path(d, root).exists()}
    if path.exists():
        old = pl.read_parquet(path).filter(~pl.col("session_date").is_in(sorted(redo)))
        frames.insert(0, old)
    if not frames:
        return None
    df = prod.finish(pl.concat(frames, how="vertical_relaxed"), plan)
    write_parquet_atomic(df, path)
    for f in files:
        f.unlink()
    return path


# --------------------------------------------------------------------------- download


def run(
    years: Sequence[int] | None = None,
    workers: int = MAX_GETS,
    max_minutes: float | None = None,
    root: Path | None = None,
    plan: Plan | None = None,
    s3: Any = None,
    days: Sequence[date] | None = None,
    refetch_changed_scope: bool = False,
    product: Product | None = None,
) -> dict[str, Any]:
    """Process every pending session of ``years`` (in that order; default: every year, by
    priority), ``workers`` days at a time (one S3 GET each). Stops starting new days after
    ``max_minutes``; finished days are kept, so the next run resumes where this one stopped.

    A finished session whose scope hash changed is kept as it is and counted in
    ``scope_changed_kept`` (see ``is_done``); ``refetch_changed_scope`` fetches it again."""
    workers = max(1, min(workers, MAX_GETS))
    prod = product or SESSION
    root = root or prod.root
    plan = plan or load_plan()
    if years is None:
        years = M.years_through(PRIORITY_YEARS, plan.sessions[-1])
    man = read_manifest(root)
    done: dict[date, dict[str, Any]] = {r["session_date"]: r for r in man.iter_rows(named=True)}
    rank = {y: i for i, y in enumerate(years)}
    if days is None:
        cand = sorted(
            (d for d in plan.sessions if d.year in rank and d.year >= 2004),
            key=lambda d: (rank[d.year], d),
        )
    else:
        cand = list(days)
    todo: list[tuple[date, str]] = []
    specs: dict[date, str] = {}
    kept = 0
    for d in cand:
        spec = plan.spec(d, prod.version)
        specs[d] = spec
        rec = done.get(d)
        if rec is not None and is_done(rec, spec, refetch_changed_scope):
            kept += int(rec["spec"] != spec)
            continue
        todo.append((d, spec))
    if kept:
        log.warning(
            "trades: %d finished sessions have another scope hash and are kept as they are "
            "(refetch_changed_scope=True fetches them again)",
            kept,
        )
    log.info("trades: %d sessions to process", len(todo))
    # a month is finished when every session of it is in the manifest (ok/missing)
    month_days: dict[tuple[int, int], list[date]] = {}
    for d in plan.sessions:
        month_days.setdefault((d.year, d.month), []).append(d)
    stats: dict[str, Any] = {
        "days": 0, "gz_bytes": 0, "rows": 0, "errors": 0, "months": 0,
        "scope_changed_kept": kept,
    }  # fmt: skip
    # months whose sessions are all done but whose day files are still there: a run that died
    # between the last session and the month's part left them, and nothing else picks them up
    left = {date.fromisoformat(f.stem) for f in (root / "_days").glob("*.parquet")}
    for ym in sorted({(d.year, d.month) for d in left}):
        days_of = month_days.get(ym, [])
        if _month_complete(days_of, done, specs, plan, refetch_changed_scope, prod.version):
            _finish_month(*ym, days_of, plan, root, prod)
            stats["months"] += 1
            log.info("month %d-%02d written from the day files of an earlier run", *ym)
    if not todo:
        stats["remaining"] = 0
        return stats

    s3 = s3 or FL.s3_client(workers)
    deadline = time.monotonic() + max_minutes * 60 if max_minutes else None
    t0 = last_log = time.monotonic()
    it: Iterator[tuple[date, str]] = iter(todo)
    inflight: dict[Future[DayResult], tuple[date, str]] = {}
    lock = threading.Lock()
    stop = False

    def submit(pool: ThreadPoolExecutor) -> None:
        nonlocal stop
        while not stop and len(inflight) < workers:
            if deadline and time.monotonic() > deadline:
                stop = True
                return
            nxt = next(it, None)
            if nxt is None:
                stop = True
                return
            d, _ = nxt
            fut = pool.submit(process_day, s3, d, plan.allowed(d), plan.rules, plan.primary, prod)
            inflight[fut] = nxt

    try:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            submit(pool)
            while inflight:
                fin, _ = wait(inflight, timeout=10, return_when=FIRST_COMPLETED)
                for f in fin:
                    d, spec = inflight.pop(f)
                    rec: dict[str, Any] = {
                        "session_date": d,
                        "spec": spec,
                        "status": "ok",
                        "n_rows": 0,
                        "n_scope": 0,
                        "n_securities": 0,
                        "n_unknown_cond": 0,
                        "unknown_codes": "",
                        "gz_bytes": 0,
                        "seconds": 0.0,
                        "error": None,
                        "fetched_at": datetime.now(UTC),
                    }
                    try:
                        res = f.result()
                    except Exception as e:
                        log.error("%s failed: %s", d, e)
                        stats["errors"] += 1
                        rec.update(status="error", error=str(e)[:500])
                    else:
                        if res.frame is None:
                            rec["status"] = "missing"
                        else:
                            write_parquet_atomic(res.frame, day_path(d, root))
                            rec.update(
                                n_rows=res.n_rows,
                                n_scope=res.n_scope,
                                n_securities=res.frame["security_id"].n_unique(),
                                n_unknown_cond=sum(res.unknown.values()),
                                unknown_codes=";".join(f"{k}:{v}" for k, v in res.unknown.items()),
                                gz_bytes=res.gz_bytes,
                                seconds=res.seconds,
                            )
                            stats["days"] += 1
                            stats["gz_bytes"] += res.gz_bytes
                            stats["rows"] += res.n_rows
                    with lock:
                        done[d] = rec
                        _write_manifest(done, root)
                    ym = (d.year, d.month)
                    complete = _month_complete(
                        month_days.get(ym, []),
                        done,
                        specs,
                        plan,
                        refetch_changed_scope,
                        prod.version,
                    )
                    if complete and _finish_month(*ym, month_days[ym], plan, root, prod):
                        stats["months"] += 1
                        log.info("month %d-%02d written", *ym)
                submit(pool)
                now = time.monotonic()
                if now - last_log > 60:
                    _log(stats, now - t0, len(todo))
                    last_log = now
    finally:
        _write_manifest(done, root)
    stats["seconds"] = time.monotonic() - t0
    _log(stats, stats["seconds"], len(todo))
    stats["remaining"] = len(todo) - stats["days"]
    return stats


def _month_complete(
    days: list[date],
    done: dict[date, dict[str, Any]],
    specs: dict[date, str],
    plan: Plan,
    refetch_changed_scope: bool = False,
    version: str = FEATURE_VERSION,
) -> bool:
    """Every session of the month is in the manifest (ok or missing) under its current spec
    (or, unless ``refetch_changed_scope``, its feature version: ``is_recorded``). A session
    whose file may still come does not hold the others back: it is added to the part later."""
    return bool(days) and all(
        is_recorded(done.get(x), specs.get(x) or plan.spec(x, version), refetch_changed_scope)
        for x in days
    )


def _log(s: dict[str, Any], elapsed: float, total: int) -> None:
    h = max(elapsed, 1e-9) / 3600
    log.info(
        "%d/%d sessions, %d months, %.1f GB gz (%.1f MB/s, %.0f GB/h, %.1f days/h), "
        "%.0fM trades, %d errors, %.1f min",
        s["days"], total, s["months"], s["gz_bytes"] / 1e9, s["gz_bytes"] / 1e6 / (h * 3600),
        s["gz_bytes"] / 1e9 / h, s["days"] / h, s["rows"] / 1e6, s["errors"], elapsed / 60,
    )  # fmt: skip


# --------------------------------------------------------------------------- reading


def scan(years: Sequence[int] | None = None, root: Path = OUT_DIR) -> pl.LazyFrame:
    """Lazy view over the research parts: sessions before ``HOLDOUT_START_YEAR``, and the
    holdout years too when the holdout is open (``config.HOLDOUT_OPEN``)."""
    stop = config.HOLDOUT_END.year + 1 if config.HOLDOUT_OPEN else HOLDOUT_START_YEAR
    files = sorted(
        f
        for y in (years if years is not None else range(2004, stop))
        if y < stop
        for f in parts_dir(y, root).glob("*.parquet")
    )
    if not files:
        return pl.LazyFrame(schema=TF.FEATURE_SCHEMA)
    return pl.scan_parquet(files)


def scan_holdout(root: Path = OUT_DIR) -> pl.LazyFrame:
    """The sealed parts (``HOLDOUT_START_YEAR`` on). Not for research."""
    files = sorted(
        f
        for d in (root / "parts_holdout").glob("*")
        if d.name.isdigit() and int(d.name) >= HOLDOUT_START_YEAR
        for f in d.glob("*.parquet")
    )
    return pl.scan_parquet(files) if files else pl.LazyFrame(schema=TF.FEATURE_SCHEMA)


def status(root: Path = OUT_DIR) -> pl.DataFrame:
    man = read_manifest(root)
    return (
        man.group_by(pl.col("session_date").dt.year().alias("year"))
        .agg(
            (pl.col("status") == "ok").sum().alias("ok"),
            (pl.col("status") == "missing").sum().alias("missing"),
            (pl.col("status") == "error").sum().alias("error"),
            (pl.col("gz_bytes").sum() / 1e9).alias("gz_gb"),
            (pl.col("n_rows").sum() / 1e6).alias("trades_m"),
            (pl.col("n_scope").sum() / pl.col("n_rows").sum()).alias("scope_share"),
            pl.col("n_securities").mean().alias("securities"),
            pl.col("n_unknown_cond").sum().alias("unknown_cond"),
            (pl.col("gz_bytes").sum() / pl.col("seconds").sum() / 1e6).alias("mb_s_per_stream"),
        )
        .sort("year")
    )


# --------------------------------------------------------------------------- validation


def _bars(lo: date, hi: date) -> pl.DataFrame:
    from veyra.clean import prices

    return (
        prices.scan()
        .filter(pl.col("date").is_between(lo, hi))
        .select(
            "security_id",
            pl.col("date").alias("session_date"),
            *[pl.col(c).alias(f"daily_{c}") for c in ("open", "close", "volume", "vwap")],
        )
        .collect()
    )


def validate(df: pl.DataFrame) -> pl.DataFrame:
    """Per year: auction prints and volume against the daily bars, and the 15:30-16:00 VWAP
    against the minute-bar features where those have Massive's exact per-bar VWAP."""
    if df.is_empty():
        return pl.DataFrame()
    from veyra.intraday import features as MF

    lo, hi = df["session_date"].min(), df["session_date"].max()
    mf = (
        pl.scan_parquet(MF.FEATURES)
        .filter(pl.col("session_date").is_between(lo, hi), pl.col("vwap_method") == "bar")
        .select("security_id", "session_date", pl.col("vwap_last30").alias("m_vwap_last30"))
        .collect()
    )
    keys = ["security_id", "session_date"]
    d = df.join(_bars(lo, hi), on=keys, how="left").join(mf, on=keys, how="left")

    def eq(a: str, b: str) -> pl.Expr:
        x = pl.col(a).is_not_null() & pl.col(b).is_not_null()
        return ((pl.col(a) - pl.col(b)).abs() < 0.005).filter(x).mean().alias(f"{a}_eq")

    def bp(a: str, b: str) -> pl.Expr:
        return (pl.col(a) / pl.col(b) - 1).abs() * 1e4

    l30 = bp("vwap_last30", "m_vwap_last30")
    l30a = bp("vwap_last30_all", "m_vwap_last30")
    vr = pl.col("volume_all") / pl.col("daily_volume")
    return (
        d.filter(pl.col("daily_close").is_not_null())
        .group_by(pl.col("session_date").dt.year().alias("year"))
        .agg(
            pl.len().alias("rows"),
            pl.col("session_date").n_unique().alias("sessions"),
            (pl.col("close_auction_source") == "print").mean().alias("close_print"),
            pl.col("close_auction_price").is_null().mean().alias("close_missing"),
            eq("close_auction_price", "daily_close"),
            (bp("close_auction_price", "daily_close") > 10).mean().alias("close_gt10bp"),
            eq("close_official", "daily_close"),
            (pl.col("open_auction_source") == "print").mean().alias("open_print"),
            eq("open_auction_price", "daily_open"),
            ((vr - 1).abs() < 1e-3).mean().alias("volume_eq"),
            vr.median().alias("volume_ratio_med"),
            pl.col("close_auction_share").median().alias("auction_share_med"),
            pl.col("m_vwap_last30").is_not_null().sum().alias("l30_n"),
            l30.median().alias("l30_med_bp"),
            l30.quantile(0.99).alias("l30_p99_bp"),
            l30a.median().alias("l30_all_med_bp"),
            l30a.quantile(0.99).alias("l30_all_p99_bp"),
            pl.col("trf_volume_share").median().alias("trf_share_med"),
            pl.col("retail_volume_share").median().alias("retail_share_med"),
            pl.col("odd_lot_trade_share").median().alias("odd_lot_med"),
            (pl.col("n_unknown_cond").sum() / pl.col("n_records").sum()).alias("unknown_share"),
        )
        .sort("year")
    )


def retail_check(df: pl.DataFrame, horizon: int = 5, window: str = "ex") -> pl.DataFrame:
    """In-sample sanity check: daily cross-sectional Spearman correlation of the BJZZ retail
    imbalance with the next ``horizon``-session total return, from the close of the first
    session it is usable (``known`` for ``retail_oib``, the session itself for
    ``retail_oib_1530``), averaged by year with a t-stat.

    Only sessions through the end of ``window`` are read, signals and forward returns alike
    (the bars through ``prices.scan_research()``): ``ex`` (through 2021, the default) or
    ``is`` (through 2023, which shows 2022-2023 and is logged as a confirmation view,
    ``veyra.research.views``). A return ``horizon`` sessions ahead past that end is not
    used."""
    from veyra.clean import prices
    from veyra.research import panel as P

    if window not in ("ex", "is"):
        raise PermissionError("the retail check reads the in-sample windows ex and is only")
    last = min(P.WINDOWS[window][1], config.SEALED_END)
    df = df.filter(pl.col("session_date") <= last)
    if df.is_empty():
        return pl.DataFrame()
    lo, hi = df["session_date"].min(), df["session_date"].max()
    from veyra.research import views

    # logged before any number is computed or printed (nothing when the window ends in 2021)
    views.log_view("trades.retail_check", f"retail_oib_h{horizon}", window, lo, hi)
    tr = (
        prices.scan_research()
        .filter(pl.col("date").is_between(lo, min(hi + timedelta(days=3 * horizon), last)))
        .select("security_id", "date", "tr_index")
        .collect()
        .sort("security_id", "date")
        .with_columns(
            (pl.col("tr_index").shift(-horizon).over("security_id") / pl.col("tr_index") - 1).alias(
                "fwd"
            )
        )
    )
    out = []
    for sig, at in (("retail_oib", "known"), ("retail_oib_1530", "session_date")):
        x = (
            df.select("security_id", pl.col(at).alias("date"), "session_date", sig)
            .filter(pl.col(sig).is_not_null())
            .join(tr.select("security_id", "date", "fwd"), on=["security_id", "date"])
            .filter(pl.col("fwd").is_not_null())
        )
        ic = (
            x.group_by("session_date")
            .agg(
                pl.corr(pl.col(sig).rank(), pl.col("fwd").rank()).alias("ic"),
                pl.len().alias("n"),
            )
            .filter(pl.col("n") >= 100)
        )
        out.append(
            ic.group_by(pl.col("session_date").dt.year().alias("year"))
            .agg(
                pl.lit(sig).alias("signal"),
                pl.len().alias("days"),
                pl.col("ic").mean().alias("ic_mean"),
                (pl.col("ic").mean() / pl.col("ic").std() * pl.len().sqrt()).alias("t_naive"),
                pl.col("n").mean().alias("names"),
            )
            .sort("year")
        )
    return pl.concat(out)


def report(df: pl.DataFrame) -> None:
    with pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250):
        print(validate(df))
        print(retail_check(df))  # on "ex": no 2022-2023 result


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.trades", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("reference", help="fetch the condition and exchange tables")
    p = sub.add_parser("run", help="stream trades and write features")
    p.add_argument("--years", help="e.g. 2019 or 2012-2023; default: priority order")
    p.add_argument("--workers", type=int, default=MAX_GETS, help=f"concurrent GETs, <= {MAX_GETS}")
    p.add_argument("--max-minutes", type=float, help="start no new session after this long")
    p.add_argument(
        "--refetch-changed-scope",
        action="store_true",
        help="also fetch again finished sessions whose scope hash changed (terabytes)",
    )
    sub.add_parser("status")
    v = sub.add_parser("validate", help="compare with daily bars and minute features")
    v.add_argument("--years", help="default: every research year processed")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for noisy in ("botocore", "boto3", "urllib3", "s3transfer", "httpx"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    if args.cmd == "reference":
        ct, et = fetch_reference()
        print(f"{ct.height} conditions, {et.height} exchanges")
    elif args.cmd == "status":
        with pl.Config(tbl_rows=40, tbl_cols=12):
            print(status())
    elif args.cmd == "validate":
        years = M._years(args.years) if args.years else None
        report(scan(years).collect())
    else:
        years = M._years(args.years) if args.years else None
        print(
            run(
                years,
                workers=args.workers,
                max_minutes=args.max_minutes,
                refetch_changed_scope=args.refetch_changed_scope,
            )
        )


if __name__ == "__main__":
    main()
