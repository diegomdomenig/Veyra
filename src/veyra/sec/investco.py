"""Investment companies (BDCs and registered closed-end funds) and REITs, point in time, from
the SEC data on disk (decision 13, 2026-12-17). Reads only; no network.

BDCs file their 10-K and 10-Q under an Investment Company Act file number (``814-``), elect
BDC status with Form N-54A and withdraw it with N-54C. Registered closed-end funds file
N-CSR, N-CSRS, N-Q, N-SAR, N-CEN and N-PORT. These come from the cached submissions
documents (``data/raw/sec/submissions``, which carry each filing's file number) and, for the
forms alone, from the quarterly full-index (2004 on, every filer).

A CIK's state on a date is the kind of its latest such filing before that date:

- ``bdc``: a 10-K or 10-Q under a ``814-`` (or ``811-``) file number, or an N-54A;
- ``fund``: a registered-fund report (N-CSR and the like);
- not an investment company after an N-54C (Red Cat Holdings 2014, NewtekOne 2023), until a
  later investment-company filing (180 Degree Capital became a registered fund in 2017).

Before a CIK's first such filing it is an investment company only if the submissions on disk
show no operating 10-K or 10-Q before it: the documents keep the first pages of large filers
on extra pages that are not always cached, so Ares Capital's first cached 814- filing is
from 2013 while it was a BDC from 2004. Being a BDC is a property of the issuer known at the
time, as the ADR type is in ``universe.adrs_before_typed``.

REITs: the EDGAR SIC code (FSDS ``sub``, one per 10-K or 10-Q, 2009 on) as of the latest
filing, alongside Massive's SIC in ``universe``.
"""

from __future__ import annotations

import gzip
import json
import logging
from collections.abc import Iterable
from pathlib import Path

import polars as pl

from veyra import config

log = logging.getLogger(__name__)

SUBMISSIONS_DIR = config.RAW_DIR / "sec" / "submissions"  # sec.ciks.SUBMISSIONS_DIR
INDEX_DIR = config.RAW_DIR / "sec" / "full-index"  # sec.events.INDEX_DIR
FSDS_EXTRACT_DIR = config.RAW_DIR / "sec" / "fsds" / "extract"  # sec.fsds.EXTRACT_DIR

PERIODIC = ("10-K", "10-Q", "10-K/A", "10-Q/A", "10-K405", "10-KT", "10-KT/A", "10-QT")
FUND_FORMS = (
    "N-CSR", "N-CSRS", "N-CSR/A", "N-CSRS/A", "N-Q", "NSAR-A", "NSAR-B", "N-CEN", "NPORT-P",
)  # fmt: skip
ELECT, WITHDRAW = "N-54A", "N-54C"
EVENT_SCHEMA = {"cik": pl.String, "filed": pl.Date, "kind": pl.String}


def classify(form: str, file_no: str | None) -> str | None:
    """Kind of one filing: ``bdc``, ``fund``, ``out`` (withdrawal), ``operating`` (a 10-K or
    10-Q under an Exchange Act file number) or None (irrelevant). A periodic report without a
    file number, or with a Securities Act one (``333-``, attached by mistake), says nothing."""
    fn = file_no or ""
    if form == ELECT:
        return "bdc"
    if form == WITHDRAW:
        return "out"
    if form in FUND_FORMS:
        return "fund"
    if form in PERIODIC:
        if fn.startswith(("814-", "811-")):
            return "bdc"
        if fn[:4] in ("000-", "001-", "002-"):
            return "operating"
    return None


def _pages(cik: str, directory: Path) -> list[dict]:
    main = directory / f"CIK{cik}.json.gz"
    if not main.exists():
        return []
    with gzip.open(main) as f:
        doc = json.load(f)
    pages = [doc.get("filings", {}).get("recent", {})]
    for extra in doc.get("filings", {}).get("files", []):
        p = directory / f"{extra['name']}.gz"
        if p.exists():
            with gzip.open(p) as f:
                pages.append(json.load(f))
    return pages


def submission_events(ciks: Iterable[str], directory: Path = SUBMISSIONS_DIR) -> pl.DataFrame:
    """Classified filings (cik, filed, kind) of ``ciks`` from the cached submissions documents.
    CIKs without a cached document give no rows."""
    rows: list[tuple[str, str, str]] = []
    for cik in sorted(set(ciks)):
        for page in _pages(cik, directory):
            forms = page.get("form", [])
            for form, filed, fn in zip(
                forms, page.get("filingDate", []), page.get("fileNumber", [""] * len(forms)),
                strict=False,
            ):  # fmt: skip
                kind = classify(form, fn)
                if kind is not None:
                    rows.append((cik, filed, kind))
    df = pl.DataFrame(rows, schema=["cik", "filed", "kind"], orient="row")
    if df.is_empty():
        return pl.DataFrame(schema=EVENT_SCHEMA)
    return df.with_columns(pl.col("filed").str.to_date())


def index_events(ciks: Iterable[str], directory: Path = INDEX_DIR) -> pl.DataFrame:
    """N-54A, N-54C and registered-fund reports of ``ciks`` from the full-index (no file
    numbers there, so no periodic reports). The index on disk keeps selected forms only: it
    has the funds' N-CSR reports but almost no N-54A."""
    files = sorted(directory.glob("*.parquet"))
    if not files:
        return pl.DataFrame(schema=EVENT_SCHEMA)
    forms = (ELECT, WITHDRAW, *FUND_FORMS)
    df = (
        pl.scan_parquet(files)
        .select("cik", "form", "filed")
        .filter(pl.col("form").is_in(forms) & pl.col("cik").is_in(list(set(ciks))))
        .collect()
    )
    kind = (
        pl.when(pl.col("form") == ELECT)
        .then(pl.lit("bdc"))
        .when(pl.col("form") == WITHDRAW)
        .then(pl.lit("out"))
        .otherwise(pl.lit("fund"))
    )
    return df.select("cik", "filed", kind.alias("kind"))


def events(ciks: Iterable[str], directory: Path = SUBMISSIONS_DIR) -> pl.DataFrame:
    """Classified filings of ``ciks`` from the submissions documents and the full-index."""
    ciks = [c for c in set(ciks) if c]
    without = [c for c in ciks if not (directory / f"CIK{c}.json.gz").exists()]
    if without:
        log.info("investco: %d of %d CIKs have no cached submissions", len(without), len(ciks))
    return (
        pl.concat([submission_events(ciks, directory), index_events(ciks)])
        .unique()
        .sort("cik", "filed", "kind")
    )


def states(ev: pl.DataFrame, asof: pl.DataFrame) -> pl.DataFrame:
    """``asof`` (cik, formation_date, ...) with ``investco``: ``bdc``, ``fund`` or null, from
    the events ``ev`` (cik, filed, kind) filed before each formation date.

    The state is the kind of the latest ``bdc``, ``fund`` or ``out`` event; ``operating``
    events count only for the start (see the module docstring): before the first
    investment-company event, the CIK takes that event's kind if no operating event precedes
    it."""
    ic = ev.filter(pl.col("kind").is_in(["bdc", "fund", "out"]))
    first_ic = (
        ic.filter(pl.col("kind") != "out")
        .group_by("cik")
        .agg(
            pl.col("filed").min().alias("first_ic"),
            pl.col("kind").sort_by("filed").first().alias("first_kind"),
        )
    )
    first_op = (
        ev.filter(pl.col("kind") == "operating")
        .group_by("cik")
        .agg(pl.col("filed").min().alias("first_op"))
    )
    start = first_ic.join(first_op, on="cik", how="left").with_columns(
        (pl.col("first_op").is_null() | (pl.col("first_op") > pl.col("first_ic"))).alias("bf")
    )
    # Several events on one day: an election or fund report wins over a withdrawal.
    ic = (
        ic.with_columns(pl.col("kind").replace_strict({"out": 0, "fund": 1, "bdc": 2}).alias("o"))
        .sort("cik", "filed", "o")
        .unique(["cik", "filed"], keep="last", maintain_order=True)
        .select("cik", pl.col("filed").alias("ev_date"), pl.col("kind").alias("last_kind"))
    )
    out = (
        asof.with_row_index("_i")
        .sort("formation_date")
        .join_asof(
            ic.sort("ev_date"),
            left_on="formation_date",
            right_on="ev_date",
            by="cik",
            strategy="backward",
            allow_exact_matches=False,
            check_sortedness=False,
        )
        .join(start.select("cik", "first_kind", "bf"), on="cik", how="left")
    )
    state = (
        pl.when(pl.col("last_kind").is_not_null())
        .then(pl.when(pl.col("last_kind") != "out").then(pl.col("last_kind")))
        .when(pl.col("bf").fill_null(False))
        .then(pl.col("first_kind"))
    )
    return (
        out.with_columns(state.alias("investco"))
        .sort("_i")
        .drop("_i", "ev_date", "last_kind", "first_kind", "bf")
    )


def edgar_sic(ciks: Iterable[str], directory: Path = FSDS_EXTRACT_DIR) -> pl.DataFrame:
    """(cik, filed, edgar_sic): the SIC code EDGAR gave each 10-K and 10-Q of ``ciks`` in the
    FSDS data sets on disk (2009 on)."""
    files = sorted(directory.glob("*/sub.parquet"))
    schema = {"cik": pl.String, "filed": pl.Date, "edgar_sic": pl.String}
    if not files:
        return pl.DataFrame(schema=schema)
    ciks = list({c for c in ciks if c})
    return (
        pl.scan_parquet(files)
        .select("cik", "form", "filed", "sic")
        .filter(pl.col("form").is_in(PERIODIC))
        .with_columns(pl.col("cik").cast(pl.Int64).cast(pl.String).str.zfill(10))
        .filter(pl.col("cik").is_in(ciks) & pl.col("sic").is_not_null())
        .select(
            "cik",
            pl.col("filed").str.to_date("%Y%m%d", strict=False),
            pl.col("sic").cast(pl.String).alias("edgar_sic"),
        )
        .drop_nulls("filed")
        .unique(["cik", "filed"], keep="last")
        .sort("cik", "filed")
        .collect()
    )


def sic_asof(sic: pl.DataFrame, asof: pl.DataFrame) -> pl.DataFrame:
    """``asof`` (cik, formation_date, ...) with ``edgar_sic`` of the latest filing before each
    formation date."""
    return (
        asof.with_row_index("_i")
        .sort("formation_date")
        .join_asof(
            sic.rename({"filed": "_filed"}).sort("_filed"),
            left_on="formation_date",
            right_on="_filed",
            by="cik",
            strategy="backward",
            allow_exact_matches=False,
            check_sortedness=False,
        )
        .sort("_i")
        .drop("_i", "_filed")
    )
