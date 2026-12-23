"""Atomic writes of raw files, and the JSON-lines logs that go with them.

A file is written under a temporary name and renamed when it is whole, so a crash never leaves
half a file that the next run takes for a finished download. (Parquet: ``storage``.)
"""

from __future__ import annotations

import gzip
import json
import logging
import uuid
from pathlib import Path

from veyra.ingest.storage import _replace

log = logging.getLogger(__name__)


def write_bytes_atomic(path: Path, body: bytes) -> None:
    """``body`` as the file ``path`` (its folder is made if missing)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        tmp.write_bytes(body)
        _replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def write_gz(path: Path, body: bytes) -> None:
    """``body`` gzipped, for a download kept byte for byte."""
    write_bytes_atomic(path, gzip.compress(body, compresslevel=6))


def write_json_gz(path: Path, obj: object) -> None:
    """``obj`` as gzipped JSON."""
    write_gz(path, json.dumps(obj).encode("utf-8"))


def read_jsonl(path: Path) -> list[dict]:
    """The records of a JSON-lines log that runs append to ([] without a file). A line cut
    short by a crash is left out with a warning: its item counts as not done, so the next run
    asks for it again."""
    if not path.exists():
        return []
    out, bad = [], 0
    with path.open("rb") as fh:  # bytes: a cut can fall inside a character
        for line in fh:
            if not line.strip():
                continue
            try:
                out.append(json.loads(line))
            except ValueError:  # JSONDecodeError and UnicodeDecodeError
                bad += 1
    if bad:
        log.warning("%s: %d unreadable lines left out", path, bad)
    return out
