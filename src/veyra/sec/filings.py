"""Every EDGAR filing of the companies we use, and earnings announcement dates.

``data.sec.gov/submissions/CIK##########.json`` lists a company's filings: form, filing date,
acceptance time (UTC) and, for 8-Ks, the items reported. The latest thousand are in the main
document; older ones in extra pages, fetched here and cached raw beside it
(``data/raw/sec/submissions``). -> ``data/clean/sec/filings.parquet``

**One accession, several CIKs.** A filing made jointly by co-registrants (a parent and its
subsidiaries: Southern Co with Alabama Power and Georgia Power) is listed on every
co-registrant's submissions page. ``filings.parquet`` keeps one row per accession, under its
owner (``owners``): the CIK that is a master CIK of one of our securities, else one of our
CIKs, else the accession-number prefix (the filer's own EDGAR account), else the lowest CIK.
Before 2026-12-17 the CIK kept was arbitrary (``unique("accn")``), which moved 16,399 shared
accessions to another CIK (Southern Co's earnings releases to Alabama Power). Every
(accession, CIK) pair is kept in ``filing_ciks.parquet``; ``load(per_cik=True)`` gives one
row per pair, for consumers that look filings up by CIK.

**Earnings announcements** are 8-Ks reporting item 2.02 (results of operations). One counts
from the session it is known by: the acceptance day if accepted before the decision cutoff
(15:30 Eastern, 12:30 on an early close, ``veyra.qa.nyse_calendar.cutoff_minute``, so a
trader working the close from the cutoff has it), else the next session.
"""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import date

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.ciks import submissions_page

log = logging.getLogger(__name__)

FILINGS_PATH = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
FILING_CIKS_PATH = config.DATA_DIR / "clean" / "sec" / "filing_ciks.parquet"
PAGES_FROM = date(2008, 1, 1)  # extra pages that end before this are not needed
EARNINGS_ITEM = "2.02"

COLS = ("accessionNumber", "filingDate", "reportDate", "acceptanceDateTime", "form", "items")


def _rows(client, cik: str) -> list[dict]:
    main = submissions_page(client, f"CIK{cik}.json")
    filings = main.get("filings") or {}
    blocks = [filings.get("recent") or {}]
    for f in filings.get("files") or []:
        if f.get("filingTo", "9999") >= PAGES_FROM.isoformat():
            blocks.append(submissions_page(client, f["name"]))
    rows = []
    for b in blocks:
        n = len(b.get("form") or [])
        cols = {c: b.get(c) or [None] * n for c in COLS}
        rows += [{"cik": cik, **{c: cols[c][i] for c in COLS}} for i in range(n)]
    return rows


def owners(pairs: pl.DataFrame, master: set[str], ours: set[str]) -> pl.DataFrame:
    """One row per accession of ``pairs`` (accn, cik, ...): its owner CIK, chosen
    deterministically: a master CIK of one of our securities (``master``), then one of our
    CIKs (``ours``), then the CIK that is the accession-number prefix (the filer's own
    account), then the lowest CIK. Adds ``n_ciks``, the CIKs listing the accession."""
    if pairs.is_empty():
        return pairs.with_columns(pl.lit(0, pl.UInt32).alias("n_ciks"))
    return (
        pairs.with_columns(
            pl.col("cik").n_unique().over("accn").cast(pl.UInt32).alias("n_ciks"),
            (~pl.col("cik").is_in(sorted(master))).alias("_m"),
            (~pl.col("cik").is_in(sorted(ours))).alias("_o"),
            (pl.col("cik") != pl.col("accn").str.slice(0, 10)).alias("_p"),
        )
        .sort("accn", "_m", "_o", "_p", "cik")
        .unique("accn", keep="first", maintain_order=True)
        .drop("_m", "_o", "_p")
    )


def build(ciks: list[str] | None = None, workers: int = 8) -> pl.DataFrame:
    """Fetch (or read cached) submissions of ``ciks`` (default: every security CIK) and
    write the filings table (one row per accession, under its owner CIK) and the
    (accession, CIK) pairs."""
    from veyra.sec import ciks as sec_ciks
    from veyra.sec.client import SecClient

    if sec_ciks.PATH.exists():
        sc = pl.read_parquet(sec_ciks.PATH, columns=["cik", "master"])
        master, ours = set(sc.filter(pl.col("master"))["cik"].to_list()), set(sc["cik"].to_list())
    elif ciks is None:
        raise FileNotFoundError(sec_ciks.PATH)
    else:
        master, ours = set(), set(ciks)
    if ciks is None:
        ciks = sorted(ours)
    with SecClient() as client, ThreadPoolExecutor(max_workers=workers) as ex:
        parts = list(ex.map(lambda c: _rows(client, c), ciks))
    pairs = (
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
        .unique(["accn", "cik"])
    )
    df = owners(pairs, master, ours).sort("cik", "accepted")
    write_parquet_atomic(pairs.select("accn", "cik").sort("accn", "cik"), FILING_CIKS_PATH)
    write_parquet_atomic(df, FILINGS_PATH)
    log.info("filings: %d from %d companies; %d accessions listed by several CIKs",
             df.height, df["cik"].n_unique(), (df["n_ciks"] > 1).sum())  # fmt: skip
    return df


def load(per_cik: bool = False, columns: list[str] | None = None) -> pl.DataFrame:
    """The filings table: one row per accession (its owner CIK), or with ``per_cik`` one row
    per (accession, CIK) that lists it, for lookups by a security's CIKs."""
    f = pl.read_parquet(FILINGS_PATH, columns=columns)
    return expand(f, pl.read_parquet(FILING_CIKS_PATH)) if per_cik else f


def expand(filings: pl.DataFrame, pairs: pl.DataFrame) -> pl.DataFrame:
    """One row per (accession, CIK) of ``pairs`` for each filing (accn, cik, ...); a filing
    without pairs keeps its own CIK (``filings.parquet`` written before the pairs table)."""
    if "accn" not in filings.columns:
        raise ValueError("expand needs the accn column")
    p = pairs.select("accn", pl.col("cik").alias("_c"))
    out = filings.join(p, on="accn", how="left")
    if "cik" in out.columns:
        out = out.with_columns(pl.coalesce("_c", "cik").alias("cik")).drop("_c")
    else:
        out = out.rename({"_c": "cik"})
    return out.unique(["accn", "cik"], maintain_order=True)


def known_from(accepted: pl.Expr) -> pl.Expr:
    """The first date whose session can use something accepted at ``accepted`` (UTC): the
    New York date if before that day's decision cutoff (15:30, 12:30 on an early close),
    else the next day. Not rolled to a session: callers roll it."""
    from veyra.qa.nyse_calendar import known_date_expr

    return known_date_expr(accepted.dt.convert_time_zone("America/New_York"))


def _per_cik(columns: list[str] | None = None) -> pl.DataFrame:
    """``load(per_cik=True)`` when the pairs table exists, else ``filings.parquet``."""
    if FILING_CIKS_PATH.exists():
        return load(per_cik=True, columns=columns)
    return pl.read_parquet(FILINGS_PATH, columns=columns)


def announcements(filings: pl.DataFrame | None = None) -> pl.DataFrame:
    """Earnings announcements: (cik, accepted, known) per 8-K reporting item 2.02."""
    f = _per_cik() if filings is None else filings
    return (
        f.filter(
            (pl.col("form") == "8-K") & pl.col("items").str.contains(EARNINGS_ITEM, literal=True)
        )
        .drop_nulls("accepted")
        .select("cik", "accepted", known_from(pl.col("accepted")).alias("known"))
        .unique(["cik", "known"])
        .sort("cik", "known")
    )
