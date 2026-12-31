"""Build the snapshot of the dashboard's Data tab: what each dataset of the clean layer covers, as JSON.

It reads dates and identifiers only, no research result.

Coverage is cached per dataset against its files' sizes and modification times, so a refresh
only rescans what changed.
"""

from __future__ import annotations

import glob
import json
import logging
import os
from datetime import UTC, date, datetime
from pathlib import Path

import polars as pl

from veyra import config
from veyra.dashboard import catalog

log = logging.getLogger(__name__)

OUT_DIR = config.DATA_DIR / "dashboard"
SNAPSHOT = OUT_DIR / "snapshot.json"
COVERAGE_CACHE = OUT_DIR / "coverage_cache.json"


def windows() -> dict[str, list[str | None]]:
    """The research windows, shaded on the coverage timeline."""
    from veyra.research import panel

    return {
        "in_sample": [panel.IS_START.isoformat(), panel.IS_END.isoformat()],
        "holdout": [panel.HOLDOUT_START.isoformat(), None],
    }


# --------------------------------------------------------------------------- data coverage


def _files(ds: catalog.Dataset) -> list[Path]:
    out: list[Path] = []
    for pattern in ds.paths:
        out += [Path(p) for p in glob.glob(str(config.DATA_DIR / pattern))]
    return sorted(out)


def _signature(files: list[Path]) -> str:
    st = [f.stat() for f in files]
    return f"{len(st)}:{sum(s.st_size for s in st)}:{max((s.st_mtime_ns for s in st), default=0)}"


def _as_date(col: str, dtype: pl.DataType) -> pl.Expr:
    e = pl.col(col)
    if dtype == pl.Date:
        return e
    if isinstance(dtype, pl.Datetime):
        return e.dt.date()
    return e.cast(pl.Utf8).str.slice(0, 10).str.to_date(strict=False)


def measure(ds: catalog.Dataset, files: list[Path]) -> dict:
    """First and last date, rows, distinct ids and rows per year of one dataset."""
    frames = []
    for f in files:
        schema = pl.read_parquet_schema(f)
        if ds.date not in schema:
            continue
        cols = [_as_date(ds.date, schema[ds.date]).alias("d")]
        if ds.ids and ds.ids in schema:
            cols.append(pl.col(ds.ids).cast(pl.Utf8).alias("id"))
        else:
            cols.append(pl.lit(None, pl.Utf8).alias("id"))
        lf = pl.scan_parquet(f)
        if ds.where and ds.where in schema:
            lf = lf.filter(pl.col(ds.where))
        frames.append(lf.select(cols))
    if not frames:
        return {"rows": 0}
    # rows dated after today are typos or scheduled events (an earnings date next year)
    lf = pl.concat(frames, how="vertical_relaxed").filter(pl.col("d") <= date.today())
    head = lf.select(
        pl.col("d").min().alias("first"),
        pl.col("d").max().alias("last"),
        pl.len().alias("rows"),
        pl.col("id").n_unique().alias("ids"),
    ).collect()
    by_year = (
        lf.group_by(pl.col("d").dt.year().alias("year"))
        .agg(pl.len().alias("rows"), pl.col("id").n_unique().alias("ids"))
        .sort("year")
        .collect()
    )
    r = head.row(0, named=True)
    # where coverage really starts: the first year with at least 5% of the busiest year's rows
    # (a few late filings for old periods, or deep macro history, would mislead the eye)
    first_main = r["first"]
    if by_year.height:
        thr = 0.05 * by_year["rows"].max()
        y0 = by_year.filter(pl.col("rows") >= thr)["year"].min()
        if r["first"] and y0 > r["first"].year:
            first_main = date(int(y0), 1, 1)
    return {
        "first": r["first"].isoformat() if r["first"] else None,
        "first_main": first_main.isoformat() if first_main else None,
        "last": r["last"].isoformat() if r["last"] else None,
        "rows": int(r["rows"]),
        "ids": int(r["ids"]) if ds.ids else None,
        "by_year": [
            {"year": int(y), "rows": int(n), "ids": int(i) if ds.ids else None}
            for y, n, i in by_year.iter_rows()
        ],
    }


def data_snapshot() -> list[dict]:
    cache = json.loads(COVERAGE_CACHE.read_text()) if COVERAGE_CACHE.exists() else {}
    out = []
    for ds in catalog.DATASETS:
        files = _files(ds)
        entry = {
            "key": ds.key, "name": ds.name, "group": ds.group, "description": ds.description,
            "source": ds.source, "known": ds.known, "per_year": ds.per_year,
            "licence": ds.licence[1] if ds.licence else None,
            "licence_short": ds.licence[0] if ds.licence else None,
            "notes": list(ds.notes), "module": ds.module, "id_label": ds.id_label,
            "files": len(files), "bytes": sum(f.stat().st_size for f in files),
        }  # fmt: skip
        if not files:
            entry["coverage"] = None
            out.append(entry)
            continue
        sig = _signature(files)
        hit = cache.get(ds.key)
        if hit and hit.get("sig") == sig:
            cov = hit["coverage"]
        else:
            log.info("dashboard: measuring %s (%d files)", ds.key, len(files))
            try:
                cov = measure(ds, files)
            except Exception as e:  # noqa: BLE001 - one unreadable dataset must not stop the page
                log.warning("dashboard: %s failed: %r", ds.key, e)
                cov = {"error": repr(e)[:200]}
            else:  # a failure is not kept: measured again at the next build
                cache[ds.key] = {"sig": sig, "coverage": cov}
        entry["coverage"] = cov
        out.append(entry)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = COVERAGE_CACHE.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(cache))
    os.replace(tmp, COVERAGE_CACHE)
    return out


# --------------------------------------------------------------------------- snapshot


def build() -> dict:
    """Rebuild the snapshot and write it to ``SNAPSHOT``."""
    snap = {
        "built": datetime.now(UTC).isoformat(timespec="seconds"),
        "windows": windows(),
        "groups": list(catalog.GROUPS),
        "datasets": data_snapshot(),
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = SNAPSHOT.with_suffix(".tmp")
    tmp.write_text(json.dumps(snap, separators=(",", ":")))
    tmp.replace(SNAPSHOT)
    return snap


def load(rebuild: bool = False) -> dict:
    if rebuild or not SNAPSHOT.exists():
        return build()
    return json.loads(SNAPSHOT.read_text())
