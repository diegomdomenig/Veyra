"""Bulk reference datasets that come as one paginated stream: corporate actions, financial
statements and the SEC filing index. Each run is a full refresh to ``data/raw/<name>.parquet``.

Caveats (verified 2026-12-09):
- Financial statements start around 2009. ``filing_date`` is the latest filing that covers the
  period, not the first one, and values may include later restatements. Use ``filings_index``
  (original 10-Q/10-K dates) or a conservative lag to avoid look-ahead.
- The filing index often has ``ticker = null``; join on ``cik``.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

import polars as pl
from tqdm import tqdm

from veyra import config
from veyra.ingest.storage import with_fetch_time, write_parquet_atomic
from veyra.massive import MassiveClient

log = logging.getLogger(__name__)

FILING_FORMS = "10-K,10-Q,10-K/A,10-Q/A,20-F,20-F/A,40-F,40-F/A,10-KT,10-QT"


@dataclass(frozen=True)
class BulkDataset:
    name: str
    path: str
    params: dict[str, Any] = field(default_factory=dict)


DATASETS: dict[str, BulkDataset] = {
    d.name: d
    for d in [
        BulkDataset("splits", "/stocks/v1/splits", {"limit": 5000}),
        BulkDataset("dividends", "/stocks/v1/dividends", {"limit": 5000}),
        BulkDataset(
            "income_statements", "/stocks/financials/v1/income-statements", {"limit": 50000}
        ),
        BulkDataset("balance_sheets", "/stocks/financials/v1/balance-sheets", {"limit": 50000}),
        BulkDataset(
            "cash_flow_statements", "/stocks/financials/v1/cash-flow-statements", {"limit": 50000}
        ),
        BulkDataset(
            "filings_index",
            "/stocks/filings/vX/index",
            {"form_type.any_of": FILING_FORMS, "filing_date.gte": "2003-01-01", "limit": 10000},
        ),
    ]
}

GROUPS = {
    "corporate-actions": ["splits", "dividends"],
    "financials": ["income_statements", "balance_sheets", "cash_flow_statements"],
    "filings": ["filings_index"],
}


def path_for(name: str):
    return config.RAW_DIR / f"{name}.parquet"


def ingest(name: str) -> int:
    ds = DATASETS[name]
    frames: list[pl.DataFrame] = []
    n = 0
    with MassiveClient() as client:
        bar = tqdm(desc=name, unit=" rows")
        for page in client.paginate(ds.path, ds.params):
            if page:
                frames.append(pl.DataFrame(page, infer_schema_length=None))
                n += len(page)
                bar.update(len(page))
        bar.close()
    if not frames:
        raise RuntimeError(f"{name}: the API served no rows; the file on disk is kept")
    df = pl.concat(frames, how="diagonal_relaxed")
    write_parquet_atomic(with_fetch_time(df), path_for(name))
    log.info("%s: %d rows", name, df.height)
    return df.height


def ingest_group(group: str) -> dict[str, int]:
    return {name: ingest(name) for name in GROUPS[group]}
