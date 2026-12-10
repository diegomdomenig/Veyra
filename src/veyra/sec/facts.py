"""Download SEC XBRL "company facts" for every company that was ever in the universe.

One JSON document per CIK (``data.sec.gov/api/xbrl/companyfacts``) holds every
non-dimensional fact the company has filed in XBRL (from about 2009, when XBRL became
mandatory, phased in by size through 2011): the value, the period it covers, the form, the
accession number and the date it was filed. Keeping every filing of a value is what makes
point-in-time fundamentals possible (``veyra.sec.fundamentals``).

Raw documents are stored gzipped, untouched, at ``data/raw/sec/companyfacts/CIK##########.json.gz``,
with ``data/raw/sec/companyfacts_manifest.parquet`` recording the outcome per CIK. CIKs come
from the universe table and each member's CIK history (``veyra.sec.ciks``).
"""

from __future__ import annotations

import gzip
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path

import polars as pl
from tqdm import tqdm

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.client import NotFound, SecClient, SecError, companyfacts_url

log = logging.getLogger(__name__)

SEC_RAW = config.RAW_DIR / "sec"
FACTS_DIR = SEC_RAW / "companyfacts"
MANIFEST = SEC_RAW / "companyfacts_manifest.parquet"
UNIVERSE = config.DATA_DIR / "universe" / "top1000.parquet"


def universe_ciks() -> list[str]:
    """10-digit CIKs of every security that was ever a universe member: the master CIK and
    every earlier CIK the security filed under (``veyra.sec.ciks``)."""
    from veyra.sec import ciks as sec_ciks

    u = pl.read_parquet(UNIVERSE, columns=["security_id", "cik", "member"]).filter(pl.col("member"))
    out = {str(c).strip() for c in u["cik"].drop_nulls().to_list()}
    ids = u["security_id"].unique().to_list()
    out.update(b[0] for cs in sec_ciks.for_ids(ids) for b in cs)
    return sorted(f"{int(c):010d}" for c in out if c.isdigit())


def path_for(cik: str) -> Path:
    return FACTS_DIR / f"CIK{int(cik):010d}.json.gz"


def _fetch(client: SecClient, cik: str) -> dict:
    row = {"cik": cik, "status": "ok", "bytes": 0, "fetched_at": datetime.now(UTC)}
    try:
        body = client.get_bytes(companyfacts_url(cik))
    except NotFound:
        row["status"] = "not_found"
        return row
    except SecError as e:
        row["status"] = f"error_{e.status}"
        return row
    path = path_for(cik)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(gzip.compress(body, compresslevel=6))
    tmp.replace(path)
    row["bytes"] = len(body)
    return row


def download(ciks: list[str] | None = None, refresh: bool = False, workers: int = 8) -> dict:
    """Fetch company facts for ``ciks`` (default: the universe). Existing files are kept
    unless ``refresh``. Returns counts by status."""
    ciks = ciks if ciks is not None else universe_ciks()
    old = pl.read_parquet(MANIFEST) if MANIFEST.exists() else None
    todo = [c for c in ciks if refresh or not path_for(c).exists()]
    if old is not None and not refresh:  # don't re-ask for CIKs EDGAR has no facts for
        gone = set(old.filter(pl.col("status") == "not_found")["cik"].to_list())
        todo = [c for c in todo if c not in gone]
    log.info("company facts: %d CIKs, %d to fetch", len(ciks), len(todo))
    rows = []
    with SecClient() as client, ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_fetch, client, c) for c in todo]
        for f in tqdm(as_completed(futs), total=len(futs), desc="company facts"):
            rows.append(f.result())
    new = pl.DataFrame(rows, schema={"cik": pl.String, "status": pl.String, "bytes": pl.Int64,
                                     "fetched_at": pl.Datetime("us", "UTC")})  # fmt: skip
    if old is not None:
        new = pl.concat([old.filter(~pl.col("cik").is_in(new["cik"])), new])
    write_parquet_atomic(new.sort("cik"), MANIFEST)
    counts = dict(new.filter(pl.col("cik").is_in(ciks)).group_by("status").len().iter_rows())
    log.info("company facts: %s", counts)
    return counts
