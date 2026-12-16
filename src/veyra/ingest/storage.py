"""Parquet storage helpers for the raw layer."""

from __future__ import annotations

import os
import time
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import polars as pl


def write_parquet_atomic(
    df: pl.DataFrame, path: Path, metadata: dict[str, str] | None = None
) -> None:
    """Write to a temp file, then rename, so a crash never leaves a half-written file.
    ``metadata``: key-value pairs stored in the file footer (``pl.read_parquet_metadata``)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        if metadata:
            df.write_parquet(tmp, compression="zstd", metadata=metadata)
        else:
            df.write_parquet(tmp, compression="zstd")
        _replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def _replace(tmp: Path, path: Path, tries: int = 8) -> None:
    """``os.replace`` that retries while Windows briefly locks the target (a reader, the
    indexer or antivirus holds it open), which raises PermissionError (WinError 5/32)."""
    for i in range(tries):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if i == tries - 1:
                raise
            time.sleep(0.05 * 2**i)


def rows_to_frame(rows: list[dict[str, Any]]) -> pl.DataFrame:
    """Build a DataFrame from API rows, scanning every row to infer the schema."""
    if not rows:
        return pl.DataFrame()
    return pl.DataFrame(rows, infer_schema_length=None)


def read_columns(files: list[Path], columns: list[str]) -> pl.DataFrame:
    """Read ``columns`` from many parquet files whose schemas may differ.

    Missing columns come back as null strings; all requested columns are cast to String.
    """
    frames = []
    for f in files:
        have = set(pl.read_parquet_schema(f))
        frames.append(
            pl.read_parquet(f, columns=[c for c in columns if c in have]).select(
                [
                    (pl.col(c) if c in have else pl.lit(None)).cast(pl.String).alias(c)
                    for c in columns
                ]
            )
        )
    if not frames:
        return pl.DataFrame(schema={c: pl.String for c in columns})
    return pl.concat(frames)


def with_fetch_time(df: pl.DataFrame) -> pl.DataFrame:
    return df.with_columns(pl.lit(datetime.now(UTC)).alias("_fetched_at"))
