"""Every EDGAR filing of the companies we use, and earnings announcement dates.

``data.sec.gov/submissions/CIK##########.json`` lists a company's filings: form, filing date,
acceptance time (UTC) and, for 8-Ks, the items reported. The latest thousand are in the main
document; older ones in extra pages, fetched here and cached raw beside it
(``data/raw/sec/submissions``). -> ``data/clean/sec/filings.parquet``

**Earnings announcements** are 8-Ks reporting item 2.02 (results of operations). One counts
from the session it is known by: the acceptance day if accepted before ``CUTOFF`` Eastern
(15:30, so a trader working the close from 15:30 has it), else the next session.
"""

from __future__ import annotations

import gzip
import json
import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import date, time

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.ciks import SUBMISSIONS_DIR

log = logging.getLogger(__name__)

FILINGS_PATH = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
PAGES_FROM = date(2008, 1, 1)  # extra pages that end before this are not needed
CUTOFF = time(15, 30)  # Eastern; an announcement accepted later counts from the next session
EARNINGS_ITEM = "2.02"

COLS = ("accessionNumber", "filingDate", "reportDate", "acceptanceDateTime", "form", "items")


def _get(client, name: str) -> dict:
    """A submissions document (main or extra page), from the cache or EDGAR."""
    from veyra.sec.client import DATA_URL, NotFound

    path = SUBMISSIONS_DIR / (name if name.endswith(".gz") else f"{name}.gz")
    if not path.exists():
        try:
            body = client.get_bytes(f"{DATA_URL}/submissions/{name.removesuffix('.gz')}")
        except NotFound:
            body = b"{}"
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(gzip.compress(body))
        tmp.replace(path)
    with gzip.open(path, "rb") as fh:
        return json.loads(fh.read())


def _rows(client, cik: str) -> list[dict]:
    main = _get(client, f"CIK{cik}.json")
    filings = main.get("filings") or {}
    blocks = [filings.get("recent") or {}]
    for f in filings.get("files") or []:
        if f.get("filingTo", "9999") >= PAGES_FROM.isoformat():
            blocks.append(_get(client, f["name"]))
    rows = []
    for b in blocks:
        n = len(b.get("form") or [])
        cols = {c: b.get(c) or [None] * n for c in COLS}
        rows += [{"cik": cik, **{c: cols[c][i] for c in COLS}} for i in range(n)]
    return rows


def build(ciks: list[str] | None = None, workers: int = 8) -> pl.DataFrame:
    """Fetch (or read cached) submissions of ``ciks`` (default: every security CIK) and
    write the filings table."""
    from veyra.sec import ciks as sec_ciks
    from veyra.sec.client import SecClient

    if ciks is None:
        ciks = sorted(pl.read_parquet(sec_ciks.PATH)["cik"].unique().to_list())
    with SecClient() as client, ThreadPoolExecutor(max_workers=workers) as ex:
        parts = list(ex.map(lambda c: _rows(client, c), ciks))
    df = (
        pl.DataFrame(
            [r for p in parts for r in p],
            schema={"cik": pl.String, **{c: pl.String for c in COLS}},
            orient="row",
        )  # fmt: skip
        .rename(
            {
                "accessionNumber": "accn",
                "filingDate": "filed",
                "reportDate": "report",
                "acceptanceDateTime": "accepted",
            }
        )  # fmt: skip
        .with_columns(
            pl.col("filed").str.to_date(strict=False),
            pl.col("report").replace("", None).str.to_date(strict=False),
            pl.col("accepted").str.to_datetime(
                "%Y-%m-%dT%H:%M:%S%.fZ", time_zone="UTC", strict=False
            ),
        )
        .unique("accn")
        .sort("cik", "accepted")
    )
    write_parquet_atomic(df, FILINGS_PATH)
    log.info("filings: %d from %d companies", df.height, df["cik"].n_unique())
    return df


def known_from(accepted: pl.Expr) -> pl.Expr:
    """The first date whose session can use something accepted at ``accepted`` (UTC)."""
    et = accepted.dt.convert_time_zone("America/New_York")
    return (
        pl.when(et.dt.time() < CUTOFF)
        .then(et.dt.date())
        .otherwise(et.dt.date() + pl.duration(days=1))
    )


def announcements(filings: pl.DataFrame | None = None) -> pl.DataFrame:
    """Earnings announcements: (cik, accepted, known) per 8-K reporting item 2.02."""
    f = pl.read_parquet(FILINGS_PATH) if filings is None else filings
    return (
        f.filter(
            (pl.col("form") == "8-K") & pl.col("items").str.contains(EARNINGS_ITEM, literal=True)
        )
        .drop_nulls("accepted")
        .select("cik", "accepted", known_from(pl.col("accepted")).alias("known"))
        .unique(["cik", "known"])
        .sort("cik", "known")
    )
