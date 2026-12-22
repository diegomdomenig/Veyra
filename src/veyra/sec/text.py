"""SEC filing text: 10-K, 10-Q and 8-K earnings releases of the companies we use.

**Which filings** (``targets``). Every 10-K (10-K405, 10-KT), 10-Q and 8-K reporting item 2.02
filed from 2004 by a CIK of ``security_ciks.parquet``, inside the window that CIK belonged to a
security (``veyra.sec.ciks.for_ids`` bounds: a master CIK always, a predecessor from 92 days
before its first month to 120 days after its last). Listed from the EDGAR submissions documents
cached by ``veyra.sec.filings`` (``data/raw/sec/submissions``), which carry the acceptance time,
the 8-K items, the primary document's name and the submission's size. Older submission pages
that ``filings`` skipped (filings to before 2008) are fetched here, into
``data/raw/sec/text/submissions``, so 2004-2007 is complete too.

**Fetching** (``download``). One request per filing at most, through one shared
``SecClient`` (``MAX_RPS`` requests a second):

- 8-Ks, and 10-Ks and 10-Qs filed before mid-2009 (no XBRL yet) whose submission is under
  ``TXT_MAX`` bytes: the full submission ``<accn>.txt``, an SGML bundle of every
  document with its type; kept: the form's own document, EX-13 (annual report to
  shareholders, where older 10-Ks put MD&A) and every EX-99 (the earnings release).
- Other 10-K and 10-Q: the primary document only (``primaryDocument`` of the submissions).
  ``fetch_ex13`` later fetches the EX-13 of those whose MD&A was not found in it.

Raw documents go gzipped into ``data/raw/sec/text/filings/<year>/<accn>.json.gz`` (only the
documents kept, not the bundle). ``manifest.jsonl`` records every finished accession
(``ok`` or ``missing``), so a rerun skips them: the download is resumable and idempotent.

**Point in time.** ``known`` is the first session a 15:30 New York decision can use the
filing: its EDGAR acceptance (UTC, from the submissions documents; the SGML header
``ACCEPTANCE-DATETIME``, Eastern, when the submissions lack it) on the same day if before
15:30 Eastern, else the next day, rolled forward to a session. Checked: the SGML header of
AAPL's 8-K 0000320193-26-000024 reads 2026-11-02 16:30:23 (Eastern) and the submissions
document 2026-11-02T21:30:23Z, so the submissions times are true UTC.

The parsing (sections, features, major customers) is in ``veyra.sec.text_parse``; the tables
are built by ``build``, ``build_features`` and ``build_customers``.
"""

from __future__ import annotations

import gzip
import json
import logging
import math
import re
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

RAW = config.RAW_DIR / "sec" / "text"
CLEAN = config.DATA_DIR / "clean" / "sec" / "text"
FILINGS_DIR = RAW / "filings"
PAGES_DIR = RAW / "submissions"
MANIFEST = RAW / "manifest.jsonl"
TARGETS = RAW / "targets.parquet"
SECTIONS_DIR = CLEAN / "sections"
FEATURES = CLEAN / "features.parquet"
CUSTOMERS = CLEAN / "major_customers.parquet"
LM_PATH = RAW / "lm" / "LM_MasterDictionary_1993-2025.csv.gz"  # Loughran-McDonald

ARCHIVES = "https://www.sec.gov/Archives/edgar/data"
MAX_RPS = 3.0  # this dataset's share of the SEC's 10 requests a second
START = date(2004, 1, 1)
TXT_MAX = 4_000_000  # fetch the whole submission when it is smaller than this (bytes)
TXT_UNTIL = date(2009, 6, 1)  # ... and filed before XBRL exhibits made submissions heavy

TENK = ("10-K", "10-K405", "10-KT")
TENQ = ("10-Q",)
EIGHTK = ("8-K",)
EARNINGS_ITEM = "2.02"


def form_type(form: str) -> str:
    """'10-K', '10-Q' or '8-K': the family a filing is compared within."""
    if form in TENK:
        return "10-K"
    if form in TENQ:
        return "10-Q"
    return "8-K"


# --------------------------------------------------------------------------- targets


def _read_gz_json(path: Path) -> dict:
    with gzip.open(path, "rb") as fh:
        return json.loads(fh.read() or b"{}")


def _page(client, name: str) -> dict:
    """A submissions page: from ``filings``' cache, else ours, else EDGAR (cached in ours)."""
    from veyra.sec.ciks import SUBMISSIONS_DIR
    from veyra.sec.client import DATA_URL, NotFound

    for d in (SUBMISSIONS_DIR, PAGES_DIR):
        p = d / f"{name}.gz"
        if p.exists():
            return _read_gz_json(p)
    if client is None:
        return {}
    try:
        body = client.get_bytes(f"{DATA_URL}/submissions/{name}")
    except NotFound:
        body = b"{}"
    p = PAGES_DIR / f"{name}.gz"
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_bytes(gzip.compress(body))
    tmp.replace(p)
    return json.loads(body or b"{}")


SUB_COLS = (
    "accessionNumber", "filingDate", "reportDate", "acceptanceDateTime", "form", "items",
    "primaryDocument", "size",
)  # fmt: skip


def submission_rows(doc_pages: list[dict], cik: str) -> list[dict]:
    """Rows of the filings listed in a company's submissions pages (main ``recent`` block
    and extra pages), restricted to our forms and to filings from ``START``."""
    out = []
    for b in doc_pages:
        n = len(b.get("form") or [])
        cols = {c: b.get(c) or [None] * n for c in SUB_COLS}
        for i in range(n):
            form = cols["form"][i]
            filed = cols["filingDate"][i] or ""
            if form not in TENK + TENQ + EIGHTK or filed < START.isoformat():
                continue
            items = cols["items"][i] or ""
            if form in EIGHTK and EARNINGS_ITEM not in items:
                continue
            out.append({"cik": cik, **{c: cols[c][i] for c in SUB_COLS}})
    return out


def _company_rows(client, cik: str) -> list[dict]:
    main = _page(client, f"CIK{cik}.json")
    filings = main.get("filings") or {}
    blocks = [filings.get("recent") or {}]
    for f in filings.get("files") or []:
        if f.get("filingTo", "9999") >= START.isoformat():
            blocks.append(_page(client, f["name"]))
    return submission_rows(blocks, cik)


def cik_windows() -> pl.DataFrame:
    """(cik, lo, hi): when a CIK's filings belong to one of our securities (null: always)."""
    from veyra.sec import ciks as sec_ciks

    sc = pl.read_parquet(sec_ciks.PATH)
    ids = sc["security_id"].unique().sort().to_list()
    rows = [
        (cik, lo, hi) for bounds in sec_ciks.for_ids(ids) for cik, lo, hi in bounds
    ]  # fmt: skip
    df = pl.DataFrame(rows, schema={"cik": pl.String, "lo": pl.Date, "hi": pl.Date}, orient="row")
    return df.group_by("cik").agg(
        pl.when(pl.col("lo").is_null().any()).then(None).otherwise(pl.col("lo").min()).alias("lo"),
        pl.when(pl.col("hi").is_null().any()).then(None).otherwise(pl.col("hi").max()).alias("hi"),
    )


def member_years() -> pl.DataFrame:
    """(cik, year): years a CIK's security was a universe member (for download priority)."""
    from veyra.sec import ciks as sec_ciks

    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "member"],
    ).filter(pl.col("member"))
    sc = pl.read_parquet(sec_ciks.PATH, columns=["security_id", "cik"])
    return (
        u.select("security_id", pl.col("effective_start").dt.year().alias("year"))
        .unique()
        .join(sc, on="security_id")
        .select("cik", "year")
        .unique()
    )


def priority_expr() -> pl.Expr:
    """1: 10-K; 2: 8-K earnings releases and 3: 10-Q of the in-sample years (2012 to
    ``config.SEALED_END``); 4: everything else."""
    ft = pl.col("form_type")
    y = pl.col("filed").dt.year()
    in_core = y.is_between(2012, config.SEALED_END.year)
    return (
        pl.when(ft == "10-K")
        .then(1)
        .when((ft == "8-K") & in_core)
        .then(2)
        .when((ft == "10-Q") & in_core)
        .then(3)
        .otherwise(4)
        .cast(pl.Int8)
    )


def _owners(df: pl.DataFrame) -> pl.DataFrame:
    """One target per accession, under its owner CIK (``filings.owners``): a filing made
    jointly by co-registrants is fetched once and keyed to the issuer of our security, not
    to whichever co-registrant's page came first."""
    from veyra.sec import ciks as sec_ciks
    from veyra.sec.filings import owners

    sc = pl.read_parquet(sec_ciks.PATH, columns=["cik", "master"])
    master = set(sc.filter(pl.col("master"))["cik"].to_list())
    return owners(df, master, set(sc["cik"].to_list())).drop("n_ciks")


def targets(client=None, workers: int = 3, refresh: bool = False) -> pl.DataFrame:
    """Every filing to fetch, with priority; cached in ``targets.parquet``. Fetches missing
    submissions pages when given a client."""
    if TARGETS.exists() and not refresh:
        return pl.read_parquet(TARGETS)
    win = cik_windows()
    ciks = win["cik"].to_list()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        parts = list(ex.map(lambda c: _company_rows(client, c), ciks))
    df = pl.DataFrame(
        [r for p in parts for r in p],
        schema={"cik": pl.String, **{c: pl.String for c in SUB_COLS}} | {"size": pl.Int64},
        orient="row",
    ).rename(
        {
            "accessionNumber": "accn",
            "filingDate": "filed",
            "reportDate": "period",
            "acceptanceDateTime": "accepted",
            "primaryDocument": "primary_doc",
        }
    )
    df = (
        df.with_columns(
            pl.col("filed").str.to_date(strict=False),
            pl.col("period").replace("", None).str.to_date(strict=False),
            pl.col("accepted").str.to_datetime(
                "%Y-%m-%dT%H:%M:%S%.fZ", time_zone="UTC", strict=False
            ),
            pl.col("primary_doc").replace("", None),
            pl.col("form")
            .replace_strict({f: form_type(f) for f in TENK + TENQ + EIGHTK}, return_dtype=pl.String)
            .alias("form_type"),
        )
        .join(win, on="cik")
        .filter(
            (pl.col("lo").is_null() | (pl.col("filed") >= pl.col("lo")))
            & (pl.col("hi").is_null() | (pl.col("filed") <= pl.col("hi")))
        )
        .drop("lo", "hi")
    )
    df = _owners(df)
    my = member_years()
    # a member in the year before, of or after the filing
    member = pl.concat(
        df.select("accn", "cik", (pl.col("filed").dt.year() + k).alias("y")).join(
            my, left_on=["cik", "y"], right_on=["cik", "year"], how="semi"
        )
        for k in (-1, 0, 1)
    )["accn"].unique()
    df = df.with_columns(
        priority_expr().alias("priority"),
        pl.col("accn").is_in(member.implode()).alias("member"),
    ).sort("priority", pl.col("member").not_(), "cik", "filed")
    write_parquet_atomic(df, TARGETS)
    return df


# --------------------------------------------------------------------------- fetching


def raw_path(accn: str, filed: date) -> Path:
    return FILINGS_DIR / str(filed.year) / f"{accn}.json.gz"


def _decode(b: bytes) -> str:
    try:
        return b.decode("utf-8")
    except UnicodeDecodeError:
        return b.decode("cp1252", errors="replace")


_DOC_RE = re.compile(rb"<DOCUMENT>(.*?)</DOCUMENT>", re.S | re.I)
_TAG_RE = {k: re.compile(rb"<" + k.encode() + rb">([^\r\n<]*)", re.I)
           for k in ("TYPE", "FILENAME", "SEQUENCE", "DESCRIPTION")}  # fmt: skip
_TEXT_RE = re.compile(rb"<TEXT>(.*)</TEXT>", re.S | re.I)
_ACCEPT_RE = re.compile(rb"<ACCEPTANCE-DATETIME>\s*(\d{14})")


def split_submission(body: bytes) -> tuple[str | None, list[dict]]:
    """An EDGAR full submission (SGML) -> (acceptance 'YYYYMMDDHHMMSS' Eastern, documents)."""
    m = _ACCEPT_RE.search(body[:20000])
    accepted = m.group(1).decode() if m else None
    docs = []
    for d in _DOC_RE.finditer(body):
        block = d.group(1)
        head = block[:2000]
        meta = {}
        for k, rx in _TAG_RE.items():
            mm = rx.search(head)
            meta[k.lower()] = mm.group(1).strip().decode("latin-1") if mm else None
        t = _TEXT_RE.search(block)
        meta["body"] = _decode(t.group(1) if t else block)
        docs.append(meta)
    return accepted, docs


def keep_docs(form: str, docs: list[dict]) -> list[dict]:
    """The documents of a submission worth keeping: the form's own document (10-K, 10-Q),
    EX-13 for 10-Ks, every EX-99 for 8-Ks."""
    ft = form_type(form)
    out = []
    for i, d in enumerate(docs):
        t = (d.get("type") or "").upper()
        if ft == "8-K":
            if t.startswith("EX-99"):
                out.append(d)
        elif (
            t == form.upper()
            or (i == 0 and t.startswith(ft))
            or ft == "10-K"
            and t.startswith("EX-13")
        ):
            out.append(d)
    return out


def doc_url(cik: str, accn: str, name: str) -> str:
    return f"{ARCHIVES}/{int(cik)}/{accn.replace('-', '')}/{name}"


def fetch_one(client, row: dict) -> dict:
    """Fetch one filing's documents, write the raw file, return a manifest record."""
    from veyra.sec.client import NotFound

    accn, cik, form = row["accn"], row["cik"], row["form"]
    size = row.get("size") or 0
    small = 0 < size < TXT_MAX and row["filed"] < TXT_UNTIL
    use_txt = form_type(form) == "8-K" or not row.get("primary_doc") or small
    rec = {"accn": accn, "cik": cik, "form": form, "filed": row["filed"].isoformat()}
    try:
        if use_txt:
            url = doc_url(cik, accn, f"{accn}.txt")
            body = client.get_bytes(url)
            accepted, docs = split_submission(body)
            docs = keep_docs(form, docs)
            source = "txt"
        else:
            url = doc_url(cik, accn, row["primary_doc"])
            body = client.get_bytes(url)
            accepted = None
            docs = [{"type": form, "filename": row["primary_doc"], "body": _decode(body)}]
            source = "primary"
    except NotFound:
        return rec | {"status": "missing"}
    out = {
        "accn": accn, "cik": cik, "form": form, "filed": rec["filed"], "source": source,
        "url": url, "accepted_hdr": accepted, "docs": docs,
    }  # fmt: skip
    path = raw_path(accn, row["filed"])
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(gzip.compress(json.dumps(out).encode("utf-8"), compresslevel=6))
    tmp.replace(path)
    return rec | {"status": "ok", "source": source, "n_docs": len(docs), "bytes": len(body)}


def manifest() -> pl.DataFrame:
    """Finished accessions (``ok`` or ``missing``)."""
    if not MANIFEST.exists():
        return pl.DataFrame(schema={"accn": pl.String, "status": pl.String})
    rows = []
    with open(MANIFEST, encoding="utf-8") as fh:
        for line in fh:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # a line cut by a crash
    return pl.DataFrame(rows, infer_schema_length=None)


def download(
    max_priority: int = 1,
    limit: int | None = None,
    workers: int = 6,
    max_rps: float = MAX_RPS,
    years: tuple[int, int] | None = None,
    forms: tuple[str, ...] | None = None,
    max_minutes: float | None = None,
) -> dict:
    """Fetch every target of priority <= ``max_priority`` not yet in the manifest."""
    from veyra.sec.client import SecClient

    t0 = time.monotonic()
    with SecClient(max_rps=max_rps) as client:
        tg = targets(client)
        done = manifest()
        todo = tg.filter(pl.col("priority") <= max_priority)
        if years:
            todo = todo.filter(pl.col("filed").dt.year().is_between(*years))
        if forms:
            todo = todo.filter(pl.col("form_type").is_in(list(forms)))
        if done.height:
            todo = todo.join(done.select("accn"), on="accn", how="anti")
        if limit:
            todo = todo.head(limit)
        rows = todo.to_dicts()
        log.info("text: %d filings to fetch (%d done before)", len(rows), done.height)
        lock = threading.Lock()
        stats = {"ok": 0, "missing": 0, "error": 0, "bytes": 0}
        stop = threading.Event()

        def work(r: dict) -> dict | None:
            if stop.is_set():
                return None
            if max_minutes and time.monotonic() - t0 > max_minutes * 60:
                stop.set()
                return None
            return fetch_one(client, r)

        MANIFEST.parent.mkdir(parents=True, exist_ok=True)
        with open(MANIFEST, "a", encoding="utf-8") as mf, ThreadPoolExecutor(workers) as ex:
            futs = [ex.submit(work, r) for r in rows]
            for i, f in enumerate(as_completed(futs), 1):
                try:
                    rec = f.result()
                except Exception as e:  # noqa: BLE001 - keep going, the rerun retries it
                    log.warning("text: %s", e)
                    stats["error"] += 1
                    continue
                if rec is None:
                    continue
                with lock:
                    mf.write(json.dumps(rec) + "\n")
                    mf.flush()
                stats[rec["status"]] += 1
                stats["bytes"] += rec.get("bytes", 0)
                if i % 500 == 0:
                    el = time.monotonic() - t0
                    log.info("text: %d/%d in %.0fs (%s)", i, len(rows), el, stats)
    stats["seconds"] = round(time.monotonic() - t0)
    stats["remaining"] = len(rows) - stats["ok"] - stats["missing"]
    log.info("text: done %s", stats)
    return stats


def load_raw(path: Path) -> dict:
    return _read_gz_json(path)


EX13_MANIFEST = RAW / "ex13_manifest.jsonl"
EX13_PENDING = RAW / "ex13_pending.json"  # filing years with new EX-13s not yet rebuilt
_EX13_NAME = re.compile(r"(?:ex|exh|exhibit)[-_.]?v?13(?:[-_.]?[0-9])?(?![0-9])", re.I)


def ex13_candidates() -> pl.DataFrame:
    """10-Ks whose MD&A was not found in the primary document fetched alone (no EX-13):
    usually 'incorporated by reference' to the annual report exhibit."""
    st = split_status()
    if st.is_empty():
        return pl.DataFrame(schema={"accn": pl.String})
    m = manifest()
    prim = m.filter(pl.col("source") == "primary").select("accn", "cik", "filed")
    bad = st.filter(
        (pl.col("section") == "7") & pl.col("status").is_in(["by_reference", "short", "missing"])
    ).select("accn")
    done = (
        pl.read_ndjson(EX13_MANIFEST).select("accn")
        if EX13_MANIFEST.exists()
        else pl.DataFrame(schema={"accn": pl.String})
    )
    return prim.join(bad, on="accn").join(done, on="accn", how="anti")


def fetch_ex13(workers: int = 6, max_rps: float = MAX_RPS) -> list[int]:
    """Second pass: fetch the EX-13 documents of ``ex13_candidates`` (the filing's
    ``index.json``, then each EX-13 file), add them to the raw files and return the filing
    years to rebuild (``build(years, rebuild=True)``), those an interrupted run left in
    ``EX13_PENDING`` included. The caller removes that file once they are rebuilt."""
    from veyra.sec.client import NotFound, SecClient

    cand = ex13_candidates().with_columns(pl.col("filed").str.to_date())
    years: set[int] = set(json.loads(EX13_PENDING.read_text())) if EX13_PENDING.exists() else set()
    lock = threading.Lock()

    def one(r: dict) -> dict:
        base = doc_url(r["cik"], r["accn"], "")
        try:
            idx = json.loads(client.get_bytes(base + "index.json"))
        except NotFound:
            return {"accn": r["accn"], "n": 0}
        names = [i["name"] for i in idx.get("directory", {}).get("item", [])
                 if _EX13_NAME.search(i["name"]) and i["name"].lower().endswith(
                     (".htm", ".html", ".txt"))]  # fmt: skip
        if not names:
            return {"accn": r["accn"], "n": 0}
        docs = [{"type": "EX-13", "filename": n, "body": _decode(client.get_bytes(base + n))}
                for n in names]  # fmt: skip
        with lock:  # before the raw file and the manifest change
            if r["filed"].year not in years:
                years.add(r["filed"].year)
                ptmp = EX13_PENDING.with_suffix(".tmp")
                ptmp.write_text(json.dumps(sorted(years)))
                ptmp.replace(EX13_PENDING)
        path = raw_path(r["accn"], r["filed"])
        raw = load_raw(path)
        raw["docs"] = [d for d in raw["docs"] if d.get("type") != "EX-13"] + docs
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(gzip.compress(json.dumps(raw).encode("utf-8"), compresslevel=6))
        tmp.replace(path)
        return {"accn": r["accn"], "n": len(docs)}

    log.info("text: EX-13 pass over %d 10-Ks", cand.height)
    with SecClient(max_rps=max_rps) as client, ThreadPoolExecutor(workers) as ex, open(
        EX13_MANIFEST, "a", encoding="utf-8"
    ) as mf:  # fmt: skip
        for f in as_completed([ex.submit(one, r) for r in cand.to_dicts()]):
            try:
                rec = f.result()
            except Exception as e:  # noqa: BLE001
                log.warning("text: EX-13: %s", e)
                continue
            mf.write(json.dumps(rec) + "\n")
            mf.flush()
    return sorted(years)


# --------------------------------------------------------------------------- point in time


def with_known(df: pl.DataFrame) -> pl.DataFrame:
    """Add ``known``: acceptance (UTC; else the SGML header time, Eastern) on the same day
    before 15:30 Eastern, else the next day, rolled to a session; with no acceptance time,
    the session after the filing date. Never before the filing date
    (``veyra.sec.events.known_expr``)."""
    from veyra.sec.events import known_expr

    hdr = (
        pl.col("accepted_hdr")
        .str.to_datetime("%Y%m%d%H%M%S", strict=False)
        .dt.replace_time_zone("America/New_York", ambiguous="earliest", non_existent="null")
        .dt.convert_time_zone("UTC")
    )
    df = df.with_columns(pl.coalesce(pl.col("accepted"), hdr).alias("accepted"))
    return df.with_columns(known_expr().alias("known")).drop("accepted_hdr")


# --------------------------------------------------------------------------- tables

SECTION_SCHEMA = {
    "cik": pl.String, "accn": pl.String, "form": pl.String, "form_type": pl.String,
    "filed": pl.Date, "accepted": pl.Datetime("us", "UTC"), "known": pl.Date,
    "period": pl.Date, "section": pl.String, "source": pl.String, "n_words": pl.Int64,
    "n_headings": pl.Int64, "text": pl.String,
}  # fmt: skip


def _write(df: pl.DataFrame, path: Path, row_group_size: int = 2000) -> None:
    """Atomic zstd Parquet with small row groups (so cik filters skip most of a file)."""
    import os
    import uuid

    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        df.write_parquet(tmp, compression="zstd", row_group_size=row_group_size)
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def parse_path(path: str, compact: bool = True) -> dict:
    """Parse one raw filing (worker). With ``compact``, rewrite the raw file with clean
    lines instead of HTML, so later rebuilds are fast and the raw layer stays small."""
    from veyra.sec import text_parse as tp

    p = Path(path)
    raw = load_raw(p)
    docs = raw["docs"]
    if compact and any("body" in d for d in docs):
        docs = [tp.compact_doc(d) for d in docs]
        raw["docs"] = docs
        tmp = p.with_suffix(".tmp")
        tmp.write_bytes(gzip.compress(json.dumps(raw).encode("utf-8"), compresslevel=6))
        tmp.replace(p)
    try:
        res = tp.parse_filing(raw["form"], docs)
    except Exception as e:  # noqa: BLE001 - one bad document must not stop a build
        log.warning("text: cannot parse %s: %s", raw["accn"], e)
        res = {"sections": [], "customers": [], "status": {"error": str(e)[:200]},
               "n_words_doc": 0}  # fmt: skip
    return {"accn": raw["accn"], "accepted_hdr": raw.get("accepted_hdr"), **res}


def _part_path(kind: str, year: int, ft: str) -> Path:
    return CLEAN / kind / f"year={year}" / f"{ft}.parquet"


def build(
    years: list[int] | None = None,
    workers: int = 8,
    rebuild: bool = False,
    compact: bool = True,
) -> dict:
    """Parse the raw filings into ``sections/year=Y/<form>.parquet`` (one row per document
    section), ``split_status`` (per filing and section: found, found_ex13, short,
    by_reference, missing) and ``customers_stage``; incremental by accession unless
    ``rebuild``. Then ``build_features`` and ``build_customers``."""
    tg = pl.read_parquet(TARGETS).select(
        "cik", "accn", "form", "form_type", "filed", "accepted", "period"
    )
    all_years = sorted(int(p.name) for p in FILINGS_DIR.iterdir() if p.is_dir())
    stats = {}
    t0 = time.monotonic()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for year in years or all_years:
            paths = {p.name.removesuffix(".json.gz"): p for p in (FILINGS_DIR / str(year)).glob(
                "*.json.gz")}  # fmt: skip
            tgy = tg.filter(pl.col("accn").is_in(list(paths)))
            for ft in ("10-K", "10-Q", "8-K"):
                accns = tgy.filter(pl.col("form_type") == ft)["accn"].to_list()
                if not accns:
                    continue
                n = _build_part(ex, year, ft, accns, paths, tgy, rebuild, compact)
                stats[(year, ft)] = n
                log.info("text: %d %s: %d new filings parsed (%.0fs)", year, ft, n,
                         time.monotonic() - t0)  # fmt: skip
    return stats


def _build_part(ex, year, ft, accns, paths, tgy, rebuild, compact) -> int:
    kinds = ("sections", "split_status", "customers_stage")
    old = {k: (pl.read_parquet(_part_path(k, year, ft))
               if _part_path(k, year, ft).exists() and not rebuild else None)
           for k in kinds}  # fmt: skip
    have = set(old["split_status"]["accn"].unique()) if old["split_status"] is not None else set()
    new = [a for a in accns if a not in have]
    if not new:
        return 0
    results = list(ex.map(parse_path, [str(paths[a]) for a in new], [compact] * len(new),
                          chunksize=4))  # fmt: skip
    meta = with_known(
        tgy.join(
            pl.DataFrame(
                [(r["accn"], r["accepted_hdr"]) for r in results],
                schema={"accn": pl.String, "accepted_hdr": pl.String},
                orient="row",
            ),
            on="accn",
        )
    )
    sec = pl.DataFrame(
        [{"accn": r["accn"], **s} for r in results for s in r["sections"]],
        schema={k: SECTION_SCHEMA[k] for k in ("accn", "section", "source", "n_words",
                                               "n_headings", "text")},
    )  # fmt: skip
    sec = meta.join(sec, on="accn").select(list(SECTION_SCHEMA))
    st = pl.DataFrame(
        [(r["accn"], k, v, r["n_words_doc"]) for r in results for k, v in r["status"].items()],
        schema={"accn": pl.String, "section": pl.String, "status": pl.String,
                "n_words_doc": pl.Int64},
        orient="row",
    ).join(meta.select("accn", "cik", "form", "filed", "known"), on="accn")  # fmt: skip
    cu = pl.DataFrame(
        [{"accn": r["accn"], **c} for r in results for c in r["customers"]],
        schema={"accn": pl.String, "customer": pl.String, "pct": pl.Float64,
                "combined": pl.Boolean, "sentence": pl.String, "section": pl.String},
    )  # fmt: skip
    # ``split_status`` last: it says which filings are done, so a run stopped between two of
    # these files parses them again, and their rows from that run are replaced, not repeated
    for kind, df in (("sections", sec), ("customers_stage", cu), ("split_status", st)):
        if old[kind] is not None:
            keep = old[kind].filter(~pl.col("accn").is_in(new))
            df = pl.concat([keep, df], how="vertical_relaxed")
        sort = [c for c in ("cik", "accepted", "accn", "section") if c in df.columns]
        _write(df.sort(sort), _part_path(kind, year, ft))
    return len(new)


def sections(
    form_type: str | None = None,
    years: tuple[int, int] | None = None,
    columns: list[str] | None = None,
    ciks: list[str] | None = None,
) -> pl.DataFrame:
    """Read the sections table (optionally one form type, filing years, columns, CIKs)."""
    files = sorted((CLEAN / "sections").glob("year=*/*.parquet"))
    if form_type:
        files = [f for f in files if f.stem == form_type]
    if years:
        files = [f for f in files if years[0] <= int(f.parent.name[5:]) <= years[1]]
    if not files:
        return pl.DataFrame(schema=SECTION_SCHEMA)
    lf = pl.scan_parquet(files)
    if ciks is not None:
        lf = lf.filter(pl.col("cik").is_in(ciks))
    if columns:
        lf = lf.select(columns)
    return lf.collect()


def split_status() -> pl.DataFrame:
    files = sorted((CLEAN / "split_status").glob("year=*/*.parquet"))
    return pl.concat([pl.read_parquet(f) for f in files]) if files else pl.DataFrame()


# --------------------------------------------------------------------------- features

# the SRAF site's 1993-2025 master dictionary: its CSV link hits Drive's download quota, the
# Google Sheets export of the same file does not
LM_URL = (
    "https://docs.google.com/spreadsheets/d/1P3KtWuDyQT2Eu_VwTU3D2sEeQxR9dWCS/export?format=csv"
)


def lm_dictionary() -> dict[str, frozenset[str]]:
    """Loughran-McDonald word lists (lowercase), downloaded once from the SRAF link."""
    import httpx

    from veyra.sec.text_parse import LM_CATEGORIES

    if not LM_PATH.exists():
        r = httpx.get(LM_URL, headers={"User-Agent": "Veyra-research/0.1"},
                      follow_redirects=True, timeout=120)  # fmt: skip
        r.raise_for_status()
        if not r.content.startswith(b"Word,"):
            raise RuntimeError("LM dictionary: unexpected download (quota page?)")
        LM_PATH.parent.mkdir(parents=True, exist_ok=True)
        LM_PATH.write_bytes(gzip.compress(r.content))
    df = pl.read_csv(gzip.decompress(LM_PATH.read_bytes()), infer_schema_length=0)
    cols = {c.lower(): c for c in df.columns}
    out = {}
    for cat in LM_CATEGORIES:
        c = cols[cat]
        # a list's column holds the year a word was added (negative: removed)
        words = df.filter(pl.col(c).cast(pl.Int64, strict=False) > 0)["Word"]
        out[cat] = frozenset(w.lower() for w in words.to_list() if w)
    return out


def _feature_rows(ciks: list[str]) -> list[dict]:
    """LM counts and similarity to the previous same-type filing's same section (worker)."""
    from collections import Counter

    from veyra.sec import text_parse as tp

    lm = lm_dictionary()
    df = sections(
        columns=["cik", "accn", "form", "form_type", "filed", "accepted", "known", "period",
                 "section", "n_words", "n_headings", "text"],
        ciks=ciks,
    ).sort("cik", "form_type", "section", "accepted", "accn")  # fmt: skip
    out = []
    prev: dict[tuple, tuple] = {}
    for r in df.iter_rows(named=True):
        key = (r["cik"], r["form_type"], r["section"])
        c = Counter(tp.tokens(r["text"]))
        cc = tp.content(c)
        row = {k: r[k] for k in ("cik", "accn", "form", "form_type", "filed", "known",
                                 "period", "section", "n_words", "n_headings")}  # fmt: skip
        row |= {f"lm_{k}": v for k, v in tp.lm_counts(c, lm).items()}
        p = prev.get(key)
        if p is not None:
            row |= {
                "prev_accn": p[0],
                "prev_filed": p[4],
                "cos_prev": tp.cosine(cc, p[1]),
                "jac_prev": tp.jaccard(cc, p[1]),
                "dlog_words": math.log1p(r["n_words"]) - math.log1p(p[2]),
                "d_headings": (r["n_headings"] - p[3]
                               if r["n_headings"] is not None and p[3] is not None else None),
            }  # fmt: skip
        out.append(row)
        prev[key] = (r["accn"], cc, r["n_words"], r["n_headings"], r["filed"])
    return out


FEATURE_SCHEMA = {
    "cik": pl.String, "accn": pl.String, "form": pl.String, "form_type": pl.String,
    "filed": pl.Date, "known": pl.Date, "period": pl.Date, "section": pl.String,
    "n_words": pl.Int64, "n_headings": pl.Int64,
    **{f"lm_{k}": pl.Int64 for k in ("negative", "positive", "uncertainty", "litigious",
                                     "strong_modal", "weak_modal", "constraining")},
    "prev_accn": pl.String,
    "prev_filed": pl.Date, "cos_prev": pl.Float64, "jac_prev": pl.Float64,
    "dlog_words": pl.Float64, "d_headings": pl.Int64,
}  # fmt: skip


def build_features(workers: int = 8, chunk: int = 60) -> pl.DataFrame:
    """``features.parquet``: one row per section with LM counts, cosine and Jaccard
    similarity (content words: no stopwords) to the previous same-type filing's same section
    (by CIK), and the change
    in log length and in risk-factor count."""
    lm_dictionary()  # download once, before the workers
    ciks = sections(columns=["cik"])["cik"].unique().sort().to_list()
    batches = [ciks[i : i + chunk] for i in range(0, len(ciks), chunk)]
    rows: list[dict] = []
    failed = []
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_feature_rows, b): i for i, b in enumerate(batches)}
        for f in as_completed(futs):
            try:
                rows += f.result()
            except Exception as e:  # noqa: BLE001 - a worker lost (memory): redo it here
                log.warning("text: features batch %d failed (%s); redoing in process", futs[f], e)
                failed.append(batches[futs[f]])
    for b in failed:
        rows += _feature_rows(b)
    df = (
        pl.DataFrame(rows, schema=FEATURE_SCHEMA)
        .with_columns(
            (pl.col("lm_negative") / pl.col("n_words")).alias("neg_share"),
            ((pl.col("lm_positive") - pl.col("lm_negative")) / pl.col("n_words")).alias("tone"),
            (pl.col("lm_uncertainty") / pl.col("n_words")).alias("unc_share"),
        )
        .sort("cik", "known", "accn", "section")
    )
    write_parquet_atomic(df, FEATURES)
    log.info("text: features %d rows", df.height)
    return df


def fiscal_year(period: pl.Expr) -> pl.Expr:
    """Compustat convention: a fiscal year ending January to May belongs to the year before."""
    return pl.when(period.dt.month() <= 5).then(period.dt.year() - 1).otherwise(period.dt.year())


def build_customers() -> pl.DataFrame:
    """``major_customers.parquet``: (cik, accn, form, filed, known, period, fiscal_year,
    customer, pct, combined, section, sentence) from 10-K Items 1, 7 and 8 (and EX-13)."""
    files = sorted((CLEAN / "customers_stage").glob("year=*/10-K.parquet"))
    st = pl.concat([pl.read_parquet(f) for f in files]) if files else None
    meta = pl.concat(
        [pl.read_parquet(f, columns=["accn", "cik", "form", "filed", "known"]).unique("accn")
         for f in sorted((CLEAN / "split_status").glob("year=*/10-K.parquet"))]
    )  # fmt: skip
    per = pl.read_parquet(TARGETS, columns=["accn", "period"])
    df = (
        st.join(meta, on="accn")
        .join(per, on="accn", how="left")
        .with_columns(fiscal_year(pl.col("period")).alias("fiscal_year"))
        .select(
            "cik",
            "accn",
            "form",
            "filed",
            "known",
            "period",
            "fiscal_year",
            "customer",
            "pct",
            "combined",
            "section",
            "sentence",
        )  # fmt: skip
        .sort("cik", "known", "customer")
    )
    write_parquet_atomic(df, CUSTOMERS)
    return df


def update(
    max_priority: int = 1,
    max_minutes: float | None = None,
    workers: int = 8,
    fetch_workers: int = 12,
    build_only: bool = False,
) -> dict:
    """Download (resumable), parse, fetch missing EX-13s, then features and customers."""
    out: dict = {}
    if not build_only:
        out["download"] = download(max_priority, workers=fetch_workers, max_minutes=max_minutes)
    out["build"] = sum(build(workers=workers).values())
    if not build_only:
        years = fetch_ex13()
        if years:
            build(years=years, rebuild=True, workers=workers)
            EX13_PENDING.unlink(missing_ok=True)
    out["features"] = build_features(workers=workers).height
    out["customers"] = build_customers().height
    return out


def coverage() -> pl.DataFrame:
    """Share of universe members (by year) with a parsed 10-K, 10-Q and earnings release
    known in that year or the year before (10-K) or in that year (10-Q, 8-K)."""
    from veyra.sec import ciks as sec_ciks

    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "member"],
    ).filter(pl.col("member"))
    mem = u.select("security_id", pl.col("effective_start").dt.year().alias("year")).unique()
    sc = pl.read_parquet(sec_ciks.PATH, columns=["security_id", "cik"])
    st = split_status().select("cik", "accn", "form", "known").unique("accn")
    st = st.with_columns(
        pl.col("form").replace_strict({f: form_type(f) for f in TENK + TENQ + EIGHTK},
                                      default="8-K").alias("ft"),
        pl.col("known").dt.year().alias("year"),
    )  # fmt: skip
    have = st.join(sc, on="cik").select("security_id", "ft", "year").unique()
    out = mem
    for ft in ("10-K", "10-Q", "8-K"):
        h = have.filter(pl.col("ft") == ft).select("security_id", "year")
        if ft == "10-K":  # an annual report filed in the year or the year before
            h = pl.concat([h, h.with_columns(pl.col("year") + 1)]).unique()
        out = out.join(h.with_columns(pl.lit(True).alias(ft)), on=["security_id", "year"],
                       how="left")  # fmt: skip
    return (
        out.group_by("year")
        .agg(pl.len().alias("members"),
             *[pl.col(ft).fill_null(False).mean().round(3) for ft in ("10-K", "10-Q", "8-K")])
        .sort("year")
    )  # fmt: skip


def split_rates() -> pl.DataFrame:
    """Share of filings per form, filing year and section whose section was found
    (``found`` or ``found_ex13``; ``by_reference`` and ``short`` count as not found)."""
    st = split_status().filter(pl.col("section") != "error")
    return (
        st.with_columns(
            pl.col("filed").dt.year().alias("year"),
            pl.col("form").map_elements(form_type, return_dtype=pl.String).alias("form_type"),
        )
        .group_by("form_type", "section", "year")
        .agg(
            pl.len().alias("n"),
            pl.col("status").str.starts_with("found").mean().round(3).alias("found"),
            (pl.col("status") == "by_reference").mean().round(3).alias("by_ref"),
        )
        .sort("form_type", "section", "year")
    )
