"""SEC Financial Statement and Notes Data Sets: per-class share counts, segments, a check
of company facts.

**Source.** The SEC's DERA "Financial Statement and Notes" data sets
(``sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets``): every XBRL
fact of every 10-K, 10-Q, 20-F, 40-F, 8-K, S-1... exhibit filed on EDGAR, flattened into
tab-separated tables, one zip per quarter of filing from 2009q1 (monthly from October 2025;
28 GB in all, 0.3-0.9 GB a quarter from 2012). Unlike company facts (``veyra.sec.facts``),
they keep each fact's **dimensions** (``dim.tsv``: ``ClassOfStock=CommonClassA;``) and the
cover-page ``dei`` facts. The smaller Financial Statement Data Sets (``2009q1.zip``...,
5.7 GB, re-posted December 2024 with a ``segments`` column) hold only the facts presented on
the primary statements, which leaves out the cover page (about 30 ``dei`` rows a quarter
against 1,800 universe filings) and the segment notes, so they add nothing here.

Values are as filed: a filing's facts never change, an amendment is its own submission, and
a 10-K's comparative columns repeat earlier periods with the 10-K's own accession. The data
sets are posted after each quarter (month) ends, so a live strategy would read the filings
from EDGAR at acceptance; the history is point in time through ``known``.

**Pipeline.** ``update`` downloads each zip (one request at ``MAX_RPS``), extracts the rows we
use for the CIKs of our securities (``data/clean/sec/security_ciks.parquet``) into
``data/raw/sec/fsds/extract/<dataset>/{sub,num,txt}.parquet`` and deletes the zip (it can be
fetched again). ``manifest.json`` records what is done and the CIK list it was filtered by
(``cik_lists/``), so a run resumes where it stopped; ``update(grown=True)`` fetches the data
sets again whose list lacks companies we have now. A company once kept stays in every later
download (``wanted_ciks``). Bump ``EXTRACT_VERSION`` when the rest of
the filter changes. ``build`` turns the extracts into tables in ``data/clean/sec/fsds/`` and
warns of companies without any row:

- ``class_shares.parquet``: share counts by class of stock (cover-page
  ``dei:EntityCommonStockSharesOutstanding``, balance-sheet ``CommonStockSharesOutstanding``,
  weighted averages), one row per filing x tag x class member, with the company total
  (``member`` null) where tagged.
- ``class_map.parquet``: each class member of a filing mapped to the security trading it,
  with the evidence and a turnover check.
- ``segments.parquet``: revenue and operating income (and the other tags in
  ``SEGMENT_TAGS``) by business segment, geography, product or major customer.
- ``statement_values.parquet``: the non-dimensional values of the tags
  ``veyra.sec.fundamentals`` uses, to check company facts against (``facts_check``).

**Point in time.** ``accepted`` is EDGAR's acceptance time (UTC) from
``data/clean/sec/filings.parquet``; ``known`` is the session of
``veyra.sec.filings.known_from(accepted)`` (the acceptance day if accepted before 15:30 New
York time, else the next day), rolled forward to a session. Where ``filings.parquet`` lacks
the accession, ``known`` is the first session after ``filed``: EDGAR gives a filing accepted
after 17:30 the next business day as its filing date, so a filing is never public before
its filing date's morning, and the next session is always late enough. ``sub.tsv`` carries
its own ``accepted`` (Eastern, to the minute; kept as ``accepted_sub``) but it is not used for
``known``.
"""

from __future__ import annotations

import hashlib
import json
import logging
import math
import re
import shutil
import tempfile
import time
import zipfile
from concurrent.futures import Future, ProcessPoolExecutor
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import NamedTuple

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.atomic import write_bytes_atomic
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.caps import TURNOVER_OK, TURNOVER_WINDOW

log = logging.getLogger(__name__)

SEC_URL = "https://www.sec.gov"
NOTES_PAGE = f"{SEC_URL}/data-research/sec-markets-data/financial-statement-notes-data-sets"
MAX_RPS = 1.0  # our share of the SEC's 10 requests a second; the files are few and large
RAW_DIR = config.RAW_DIR / "sec" / "fsds"
EXTRACT_DIR = RAW_DIR / "extract"
MANIFEST = RAW_DIR / "manifest.json"
CLEAN_DIR = config.DATA_DIR / "clean" / "sec" / "fsds"
CLASS_SHARES_PATH = CLEAN_DIR / "class_shares.parquet"
CLASS_MAP_PATH = CLEAN_DIR / "class_map.parquet"
SEGMENTS_PATH = CLEAN_DIR / "segments.parquet"
VALUES_PATH = CLEAN_DIR / "statement_values.parquet"
FACTS_CHECK_PATH = CLEAN_DIR / "facts_check.parquet"
EXTRACT_VERSION = 1
FULL_XBRL = date(2012, 1, 1)  # every filer's 10-K and 10-Q is in the data sets by then

_LINK = re.compile(r'href="(/files/dera/data/financial-statement-notes-data-sets/([^"/]+)\.zip)"')

# ------------------------------------------------------------------------- what we keep

SHARE_TAGS = (
    "EntityCommonStockSharesOutstanding",  # dei, cover page: the count as of a recent date
    "CommonStockSharesOutstanding",  # balance sheet
    "WeightedAverageNumberOfSharesOutstandingBasic",
    "WeightedAverageNumberOfDilutedSharesOutstanding",
)
# Dimension axes as the data sets spell them: namespace, "Statement" and "Axis" dropped.
CLASS_AXES = ("ClassOfStock", "EntityListingsInstrument")
SEGMENT_AXES = ("BusinessSegments", "Geographical", "ProductOrService", "MajorCustomers",
                "Subsegments")  # fmt: skip
TXT_TAGS = ("TradingSymbol", "Security12bTitle", "SecurityExchangeName", "NoTradingSymbolFlag")
NUM_COLS = ("adsh", "tag", "version", "ddate", "qtrs", "uom", "dimh", "iprx", "value", "coreg")
SUB_COLS = ("adsh", "cik", "name", "sic", "countryinc", "form", "period", "fy", "fp", "filed",
            "accepted", "prevrpt", "nciks", "aciks", "fye", "afs")  # fmt: skip
TXT_COLS = ("adsh", "tag", "ddate", "qtrs", "dimh", "dimn", "coreg", "value")


def _fundamental_tags() -> set[str]:
    from veyra.sec.fundamentals import ITEMS

    return {tag for _, tags in ITEMS.values() for _, tag, _ in tags}


def _axis_regex(axes: tuple[str, ...]) -> str:
    return r"(^|;)(" + "|".join(axes) + r")="


# ------------------------------------------------------------------------- download


def list_datasets(client) -> dict[str, str]:
    """``{"2009q1_notes": url, ..., "2026_11_notes": url}`` from the data sets page."""
    page = client.get_bytes(NOTES_PAGE).decode("utf-8", "replace")
    links = {name: SEC_URL + path for path, name in _LINK.findall(page)}
    if not links:
        raise RuntimeError(f"no zips found on {NOTES_PAGE}: page layout changed?")
    return dict(sorted(links.items(), key=lambda kv: dataset_period(kv[0])))


def dataset_period(name: str) -> tuple[date, date]:
    """First and last filing date a data set covers: ``2015q1_notes`` -> Jan 1-Mar 31,
    ``2025_10_notes`` -> October 2025 (suffixes such as ``_1`` are ignored)."""
    m = re.match(r"(\d{4})q([1-4])", name)
    if m:
        y, q = int(m[1]), int(m[2])
        start = date(y, 3 * q - 2, 1)
        end = date(y + (q == 4), (3 * q) % 12 + 1, 1) - timedelta(days=1)
        return start, end
    m = re.match(r"(\d{4})_(\d{2})", name)
    if not m:
        raise ValueError(f"unrecognised data set name {name!r}")
    y, mo = int(m[1]), int(m[2])
    return date(y, mo, 1), date(y + (mo == 12), mo % 12 + 1, 1) - timedelta(days=1)


def _manifest() -> dict:
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text())
    return {}


def _save_manifest(m: dict) -> None:
    write_bytes_atomic(MANIFEST, json.dumps(m, indent=1, sort_keys=True).encode())


def universe_ciks() -> list[str]:
    """10-digit CIKs of every security we map (validated CIK history)."""
    from veyra.sec import ciks as sec_ciks

    return sorted(pl.read_parquet(sec_ciks.PATH, columns=["cik"])["cik"].unique().to_list())


def _read_tsv(z: zipfile.ZipFile, name: str, columns: tuple[str, ...] | None = None):
    df = pl.read_csv(
        z.read(name), separator="\t", infer_schema=False, quote_char=None,
        truncate_ragged_lines=True, encoding="utf8-lossy",
    )  # fmt: skip
    return df if columns is None else df.select([c for c in columns if c in df.columns])


def _scan_member(z: zipfile.ZipFile, name: str, tmpdir: Path) -> pl.LazyFrame:
    """Unzip one (large) table to ``tmpdir`` and scan it, every column a string."""
    path = tmpdir / name
    with z.open(name) as src, open(path, "wb") as dst:
        shutil.copyfileobj(src, dst, 1 << 24)
    return pl.scan_csv(
        path, separator="\t", infer_schema=False, quote_char=None, truncate_ragged_lines=True,
        encoding="utf8-lossy",
    )  # fmt: skip


def extract_zip(zip_path: Path, out_dir: Path, ciks: list[str]) -> dict:
    """Write the rows we use of one data set to ``out_dir`` ({sub,num,txt}.parquet).

    Kept, for filings of ``ciks``: every submission; numeric facts of ``SHARE_TAGS`` (any
    dimensions), of the fundamentals tags (no dimensions) and of any tag on a segment axis
    (``SEGMENT_AXES``), with the dimension string resolved; text facts in ``TXT_TAGS``."""
    t0 = time.monotonic()
    want = {str(int(c)) for c in ciks}
    fund_tags = sorted(_fundamental_tags())
    with zipfile.ZipFile(zip_path) as z, tempfile.TemporaryDirectory(dir=zip_path.parent) as tmp:
        sub = _read_tsv(z, "sub.tsv", SUB_COLS).filter(pl.col("cik").is_in(want))
        adsh = sub["adsh"].implode()
        dim = _read_tsv(z, "dim.tsv").select(
            pl.col("dimhash").alias("dimh"), "segments", pl.col("segt").alias("seg_truncated")
        )
        num = (
            _scan_member(z, "num.tsv", Path(tmp))
            .select(NUM_COLS)
            .filter(pl.col("adsh").is_in(adsh))
            .join(dim.lazy(), on="dimh", how="left")
            .with_columns(pl.col("segments").fill_null(""))
            .filter(
                pl.col("tag").is_in(SHARE_TAGS)
                | (pl.col("tag").is_in(fund_tags) & (pl.col("segments") == ""))
                | pl.col("segments").str.contains(_axis_regex(SEGMENT_AXES))
            )
            .collect(engine="streaming")
        )
        txt = (
            _scan_member(z, "txt.tsv", Path(tmp))
            .select(TXT_COLS)
            .filter(pl.col("adsh").is_in(adsh) & pl.col("tag").is_in(TXT_TAGS))
            .join(dim.lazy().select("dimh", "segments"), on="dimh", how="left")
            .collect(engine="streaming")
        )
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, df in (("sub", sub), ("num", num), ("txt", txt)):
        write_parquet_atomic(df, out_dir / f"{name}.parquet")
    return {"sub": sub.height, "num": num.height, "txt": txt.height,
            "seconds": round(time.monotonic() - t0, 1)}  # fmt: skip


def _extract_job(zip_path: str, out_dir: str, ciks: list[str], keep_zip: bool) -> dict:
    logging.basicConfig(level=logging.INFO)
    stats = extract_zip(Path(zip_path), Path(out_dir), ciks)
    if not keep_zip:
        Path(zip_path).unlink(missing_ok=True)
    return stats


def cik_list_path(key: str) -> Path:
    return RAW_DIR / "cik_lists" / f"{key}.json"


def save_cik_list(ciks: list[str]) -> str:
    """Keep the CIK list extracts are filtered by and return its key (a hash of the list),
    which the manifest records per data set: the zips are deleted, so a company added to our
    list later is missing from every extract made before."""
    key = hashlib.sha1("\n".join(sorted(ciks)).encode()).hexdigest()[:12]
    if not cik_list_path(key).exists():
        write_bytes_atomic(cik_list_path(key), json.dumps(sorted(ciks)).encode())
    return key


def wanted_ciks() -> list[str]:
    """The companies a download keeps: ours today and every one an earlier download kept.

    A company that has left the CIK table stays wanted: ``veyra.universe`` reads the SEC's
    industry code of REITs and funds from the extracts. That code is what took them off our
    list; a refresh without them would let them back into the universe."""
    lists = [json.loads(p.read_text()) for p in cik_list_path("x").parent.glob("*.json")]
    subs = [d / "sub.parquet" for d in extracted()]
    have = (
        pl.scan_parquet(subs, extra_columns="ignore").select(pl.col("cik").unique()).collect()
        if subs else pl.DataFrame({"cik": []}, schema={"cik": pl.String})
    )["cik"]  # fmt: skip
    return sorted(set(universe_ciks()).union(*lists, (str(c).zfill(10) for c in have)))


def outgrown(manifest: dict, ciks: list[str]) -> list[str]:
    """Finished data sets whose extract may lack rows of ``ciks``: those filtered by a list
    without all of them, and those that record no list (made before 2026-12-23)."""
    lists: dict[str | None, set[str]] = {None: set()}
    out = []
    for name, entry in manifest.items():
        key = entry.get("ciks")
        if key not in lists:
            p = cik_list_path(key)
            lists[key] = set(json.loads(p.read_text())) if p.exists() else set()
        if not set(ciks) <= lists[key]:
            out.append(name)
    return out


def not_covered(subs: pl.DataFrame, filings: pl.DataFrame, end: date) -> list[str]:
    """CIKs of ours with a 10-K or 10-Q from ``FULL_XBRL`` to ``end`` in ``filings`` but no
    submission in the extracts (``subs``)."""
    f = filings.filter(
        pl.col("form").is_in(["10-K", "10-Q"]) & pl.col("filed").is_between(FULL_XBRL, end)
    )
    have = set(subs["cik"].unique().to_list())
    return sorted(set(f["cik"].unique().to_list()) & set(universe_ciks()) - have)


def warn_not_covered(subs: pl.DataFrame, end: date) -> None:
    """Say which of our companies the extracts lack, so that a rebuild after a CIK review does
    not pass for complete."""
    from veyra.sec.ciks import PATH
    from veyra.sec.filings import FILINGS_PATH

    if not (PATH.exists() and FILINGS_PATH.exists()):
        return
    filings = pl.read_parquet(FILINGS_PATH, columns=["cik", "form", "filed"])
    gone, old = not_covered(subs, filings, end), outgrown(_manifest(), universe_ciks())
    if gone:
        log.warning("fsds: %d of our companies file 10-Ks or 10-Qs but have no row in the "
                    "extracts: %s%s", len(gone), ", ".join(gone[:10]),
                    ", ..." if len(gone) > 10 else "")  # fmt: skip
    if old:
        log.warning("fsds: %d data sets were extracted for an older CIK list; "
                    "`veyra sec fsds --refresh` fetches them again", len(old))  # fmt: skip


def update(
    datasets: list[str] | None = None,
    start: str | None = None,
    end: str | None = None,
    workers: int = 3,
    keep_zips: bool = False,
    refresh: bool = False,
    grown: bool = False,
) -> dict:
    """Download and extract every data set not yet done (or ``datasets``; or those whose
    period starts within ``start``..``end``, ISO dates). Resumable: finished data sets are in
    the manifest and skipped unless ``refresh``, or ``grown`` and our CIK list has companies
    the extract was not filtered for (``outgrown``). One download at a time (one request each, at
    ``MAX_RPS``); extraction runs in ``workers`` processes while the next zip downloads
    (``workers=0``: in this process, one after the other)."""
    from veyra.sec.client import SecClient

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    ciks = wanted_ciks()
    key = save_cik_list(ciks)
    manifest = _manifest()
    old = set(outgrown(manifest, universe_ciks())) if grown else set()
    with SecClient(max_rps=MAX_RPS) as client:
        links = list_datasets(client)
        lo = date.fromisoformat(start) if start else date.min
        hi = date.fromisoformat(end) if end else date.max
        todo = [
            n for n, _ in links.items()
            if (datasets is None or n in datasets)
            and lo <= dataset_period(n)[0] <= hi
            and (refresh or (grown and n in old)
                 or manifest.get(n, {}).get("version") != EXTRACT_VERSION)
        ]  # fmt: skip
        log.info("fsds: %d data sets to fetch and extract", len(todo))
        pending: dict[str, Future] = {}
        with ProcessPoolExecutor(max_workers=max(workers, 1)) as ex:
            for n in todo:
                zp = RAW_DIR / f"{n}.zip"
                if not zp.exists() or refresh:
                    t0 = time.monotonic()
                    size = client.stream_zip(links[n], zp)
                    log.info("fsds: %s %.0f MB in %.0fs", n, size / 1e6, time.monotonic() - t0)
                args = (str(zp), str(EXTRACT_DIR / n), ciks, keep_zips)
                if workers <= 0:
                    pending[n] = Future()
                    pending[n].set_result(_extract_job(*args))
                else:
                    pending[n] = ex.submit(_extract_job, *args)
                _collect(pending, manifest, links, key, wait=len(pending) > workers)
            _collect(pending, manifest, links, key, wait=True, all_=True)
    return manifest


def _collect(pending: dict, manifest: dict, links: dict, key: str, wait: bool, all_: bool = False):
    for n in list(pending):
        f = pending[n]
        if not (f.done() or wait):
            continue
        stats = f.result()
        manifest[n] = {"version": EXTRACT_VERSION, "url": links[n], "ciks": key,
                       "done": datetime.now(UTC).isoformat(timespec="seconds"), **stats}  # fmt: skip
        _save_manifest(manifest)
        log.info("fsds: extracted %s %s", n, stats)
        del pending[n]
        if wait and not all_:
            wait = False  # one finished job frees a worker


def extracted() -> list[Path]:
    """Extract folders of finished data sets, in period order."""
    done = _manifest()
    dirs = [EXTRACT_DIR / n for n, v in done.items() if v.get("version") == EXTRACT_VERSION]
    return sorted((d for d in dirs if (d / "num.parquet").exists()),
                  key=lambda d: dataset_period(d.name))  # fmt: skip


# ------------------------------------------------------------------------- read extracts


def load_extract(table: str, dirs: list[Path] | None = None) -> pl.DataFrame:
    """One extracted table (sub, num or txt) across data sets, with its ``dataset``."""
    dirs = extracted() if dirs is None else dirs
    frames = [
        pl.read_parquet(d / f"{table}.parquet").with_columns(pl.lit(d.name).alias("dataset"))
        for d in dirs
    ]
    if not frames:
        raise FileNotFoundError(f"no extracted data sets in {EXTRACT_DIR}: run update() first")
    return pl.concat(frames, how="diagonal_relaxed")


def submissions(sub: pl.DataFrame) -> pl.DataFrame:
    """One row per filing: 10-digit ``cik``, ``accn``, form, fiscal period, ``filed`` and the
    data sets' own acceptance time (``accepted_sub``, Eastern, naive)."""
    return (
        sub.select(
            pl.col("cik").cast(pl.Int64).cast(pl.String).str.zfill(10),
            pl.col("adsh").alias("accn"),
            "name",
            "form",
            "fy",
            "fp",
            pl.col("period").str.to_date("%Y%m%d", strict=False),
            pl.col("filed").str.to_date("%Y%m%d", strict=False),
            pl.col("accepted")
            .str.slice(0, 19)
            .str.to_datetime("%Y-%m-%d %H:%M:%S", strict=False)
            .alias("accepted_sub"),
            "dataset",
        )
        .sort("filed")
        .unique("accn", keep="first", maintain_order=True)
    )


def sessions(start: date = date(2008, 1, 1), end: date = date(2030, 12, 31)) -> np.ndarray:
    """NYSE sessions (``veyra.qa.nyse_calendar``) as sorted datetime64[D]."""
    from veyra.qa.nyse_calendar import is_session

    n = (end - start).days + 1
    days = [start + timedelta(days=i) for i in range(n)]
    return np.array([d for d in days if is_session(d)], dtype="datetime64[D]")


def roll_to_session(d: pl.Expr, sess: np.ndarray | None = None) -> pl.Expr:
    """The first session on or after ``d``."""
    s = sessions() if sess is None else sess

    def f(x: pl.Series) -> pl.Series:
        arr = x.to_numpy().astype("datetime64[D]")
        i = np.searchsorted(s, arr, side="left")
        ok = ~np.isnat(arr) & (i < len(s))
        out = np.where(ok, s[np.minimum(i, len(s) - 1)], np.datetime64("NaT", "D"))
        return pl.Series(out, dtype=pl.Date)

    return d.map_batches(f, return_dtype=pl.Date)


def acceptance() -> pl.DataFrame:
    """accn -> accepted (UTC) from ``filings.parquet``."""
    from veyra.sec.filings import FILINGS_PATH

    if not FILINGS_PATH.exists():
        log.warning("fsds: %s missing; known falls back to the session after filed", FILINGS_PATH)
        return pl.DataFrame(schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")})
    return pl.read_parquet(FILINGS_PATH, columns=["accn", "accepted"]).drop_nulls().unique("accn")


def add_known(df: pl.DataFrame, accepted: pl.DataFrame, sess: np.ndarray | None = None):
    """Attach ``accepted`` (UTC, by accession) and ``known``: the session of
    ``known_from(accepted)`` (never before ``filed``), else the first session after
    ``filed``."""
    from veyra.sec.filings import known_from

    raw = (
        pl.when(pl.col("accepted").is_not_null())
        .then(pl.max_horizontal(known_from(pl.col("accepted")), pl.col("filed")))
        .otherwise(pl.col("filed") + pl.duration(days=1))
    )
    return (
        df.join(accepted.select("accn", "accepted"), on="accn", how="left")
        .with_columns(raw.alias("known"))
        .with_columns(roll_to_session(pl.col("known"), sess).alias("known"))
    )


def _facts(num: pl.DataFrame) -> pl.DataFrame:
    """Typed numeric facts, one per (filing, tag, period, unit, dimensions)."""
    return (
        num.with_columns(
            pl.col("ddate").str.to_date("%Y%m%d", strict=False).alias("end"),
            pl.col("qtrs").cast(pl.Int16, strict=False),
            pl.col("value").cast(pl.Float64, strict=False),
            pl.col("iprx").cast(pl.Int32, strict=False),
            pl.col("coreg").fill_null(""),
            pl.col("segments").fill_null(""),
            (pl.col("version") == pl.col("adsh")).alias("custom"),
        )
        .filter(pl.col("value").is_not_null() & pl.col("end").is_not_null())
        .sort("iprx")
        .unique(
            ["adsh", "tag", "version", "end", "qtrs", "uom", "segments", "coreg"],
            keep="first",
            maintain_order=True,
        )  # fmt: skip
        .rename({"adsh": "accn"})
    )


# ------------------------------------------------------------------------- share classes

_LETTER = r"(?:Class|Series)([A-Z])(?:[^a-z]|$)"
NOT_CLASSES = ["PREF", "TOTAL", "OTHER"]  # members left out of class mapping and market cap
# Classes on cover pages that are not stock of the owners: (CIK, class letter or name of the member,
# reason, and where a name came to mean another class the first date it did).
# ``class_market_cap`` values a class without a listed line at the security's close, so these would
# count as common stock. Votes without economic rights, or shares the company's own subsidiaries
# hold (reviewed 2026-12-25 from the filings of every member with a large class that has no line).
# Up-C classes paired with exchangeable units (Class B of Shake Shack and the like) are not listed:
# each pair is worth one Class A share. Accenture's Class X is one of them (at most as many as the
# Class I shares of Accenture SCA, exchangeable one for one).
NON_ECONOMIC_CLASSES: tuple[tuple[str, ...], ...] = (
    ("0001830081", "D", "Rumble Inc. Class D: voting only, no economic rights"),
    ("0001830081", "CommonClassC", "Rumble Inc.: Class D under this name", "2024-01-01"),
    ("0001772757", "B", "DraftKings (to 2022-05) Class B: held by the founder for his votes"),
    ("0001883685", "B", "DraftKings Class B: held by the founder for his votes"),
    ("0001766363", "Y", "Endeavor Class Y: 20 votes a share beside A or X, no economic rights"),
    ("0001115836", "B", "Orient-Express Hotels, later Belmond, Class B: held by a subsidiary"),
    ("0001141982", "A", "Cooper Industries Ltd. Class A held by subsidiaries (2009-08)"),
    ("0001141982", "B", "Cooper Industries Ltd. Class B: held by subsidiaries"),
    ("0001024519", "B", "CNH Global: common shares B are in the untagged total (2013-03)"),
    ("0001826470", "CommonClassBTwo", "Petco Class B-2: votes for directors only, beside B-1"),
    ("0001506307", "B", "Kinder Morgan Class B: converted out of the Class P for the Class A"),
    ("0001506307", "C", "Kinder Morgan Class C: converted out of the Class P for the Class A"),
)
# Companies whose cover counts by class are not the shares outstanding: their class counts are left
# out, and the other counts of the reports (the weighted average) are used: (CIK, reason).
NOT_BY_CLASS: tuple[tuple[str, str], ...] = (
    ("0001467373", "Accenture: Class A with the shares the company holds, up to 28% more"),
    ("0000024545", "Molson Coors: without the exchangeable shares of a subsidiary, 6-15%"),
)
# Members that are no shares of the owners, or shares counted with others already: special voting
# shares (CNH Industrial), warrants, depositary shares of preferred stock, unvested shares that the
# cover gives as "including" (Knoll, Ruth's), a diluted total (BlackRock), preferred shares by the
# names of their series (Manulife)
NOT_SHARES = (
    r"(?i)specialvoting|warrant|depositor?ary|^(unvested)?restrictedstock$|fullydiluted"
    r"|^class(a|one)sharesseries"
)
# Classes worth another number of the listed line's shares than one: (CIK, class letter or "*" for
# all classes, shares of the line for one of the class, reason). A letter's figure is used where the
# class has no line of its own on the panel.
CLASS_UNITS: tuple[tuple[str, str, float, str], ...] = (
    ("0001442596", "*", 1 / 18, "Youku Tudou: one ADS is 18 ordinary shares"),
    ("0001726173", "A", 5.0, "Biglari Holdings: Class A has five times the rights of Class B"),
    ("0000769218", "B", 1 / 40, "Aegon: common shares B have a fortieth of the rights"),
    ("0000922621", "B", 2400.0, "Erie Indemnity: Class B converts into 2,400 Class A shares"),
)
# Tracking stocks: which group a class is of, by the name of its member (first match). Lines of a
# group (``_group_lines``) take the classes of their group only.
GROUP_MEMBERS: tuple[tuple[str, str, str], ...] = (
    ("0001355096", "(?i)ventures", "Liberty Ventures"),
    ("0001355096", "(?i)qvc", "Liberty Interactive"),
    ("0001560385", "(?i)siri?us", "Liberty SiriusXM"),
    ("0001560385", "(?i)braves", "Liberty Braves"),
    ("0001560385", "(?i)formulaone", "Liberty Media Group"),
    ("0001560385", "(?i)libertylive", "Liberty Live"),
    ("0001570585", "(?i)lilac", "LiLAC"),
    ("0001570585", "(?i)libertyglobalgroup", "Liberty Global"),
    ("0001331875", "(?i)ventures", "FNFV"),
    ("0001331875", "(?i)^fnfgroup|financialgroup", "FNF"),
    ("0001571996", "^CommonClassV$", "Dell class V"),
    ("0001571996", "^CommonClass[ABC]$", "Dell"),
)
# Lines of tracking stocks that ``cik_overrides.TRACKING_STOCKS`` does not hold, for they are
# companies of their own there or the only line of theirs: (security, first, last, group)
GROUP_LINES: tuple[tuple[str, str, str, str], ...] = (
    ("LBTYA@2004-06-08", "2015-07-02", "2018-03-31", "Liberty Global"),
    ("LBTYK@2005-09-07", "2015-07-02", "2018-03-31", "Liberty Global"),
    ("LILA@2015-07-02", "2015-07-02", "2018-03-31", "LiLAC"),
    ("LILAK@2015-07-02", "2015-07-02", "2018-03-31", "LiLAC"),
    ("FNF@2006-10-25", "2014-07-01", "2018-03-31", "FNF"),
    ("DVMT@2016-09-07", "2016-09-07", "2018-12-28", "Dell class V"),
)


def class_letter(member: pl.Expr) -> pl.Expr:
    """``CommonClassA`` -> A, ``CapitalClassC`` -> C, ``SeriesACommonStock`` -> A; ``PREF``
    for preferred shares, ``TOTAL`` for a member that is the total, ``SPECIAL`` for special
    common (Comcast's ``ClassASpecialCommonStock``, CMCSK), ``OTHER`` for a member that is no
    class of stock (Lazard's ``Subsidiaries``: exchangeable interests); null for a member
    naming no class (``CommonStock``, ``NonvotingCommonStock``)."""
    low = member.str.to_lowercase()
    return (
        pl.when(low.str.contains("prefer"))
        .then(pl.lit("PREF"))
        .when(low.str.contains("total"))
        .then(pl.lit("TOTAL"))
        .when(low.str.contains("special"))
        .then(pl.lit("SPECIAL"))
        .when(~low.str.contains("common|ordinary|capital|class|series|share|stock"))
        .then(pl.lit("OTHER"))
        .otherwise(member.str.extract(_LETTER, 1))
    )


def name_letter(name: pl.Expr) -> pl.Expr:
    """Class letter in a security name: ``GOOGLE INC CLASS A``, ``NIKE INC CL-B``,
    ``ALPHABET INC CAP STK CL C``, ``LIBERTY MEDIA CORP SER A``; ``SPECIAL`` for special
    common (``COMCAST CORP CL A SPL``)."""
    up = name.str.to_uppercase()
    return (
        pl.when(up.str.contains(r"\bSPL\b|SPECIAL"))
        .then(pl.lit("SPECIAL"))
        .otherwise(
            pl.coalesce(
                up.str.extract(r"\bCL(?:ASS)?[\s\-\.]*([A-Z])\b", 1),
                up.str.extract(r"\bSER(?:IES)?[\s\-\.]*([A-Z])\b", 1),
            )
        )
    )


def norm_ticker(t: pl.Expr) -> pl.Expr:
    """Upper case, punctuation dropped: ``BRK.B``, ``BRK-B``, ``brkb`` -> ``BRKB``."""
    return t.str.to_uppercase().str.replace_all(r"[^A-Z0-9]", "")


def class_shares(
    num: pl.DataFrame, subs: pl.DataFrame, accepted: pl.DataFrame, sess=None
) -> pl.DataFrame:
    """Share counts by class of stock: one row per filing x tag x period x class member
    (``member`` null: the company total, untagged by class). Only counts of the registrant
    (no co-registrant) that are untagged or tagged on a class axis alone are kept."""
    f = _facts(num.filter(pl.col("tag").is_in(SHARE_TAGS)))
    f = (
        f.filter((pl.col("coreg") == "") & (pl.col("uom") == "shares"))
        .with_columns(
            pl.col("segments").str.count_matches(";").alias("n_dims"),
            pl.col("segments").str.extract(r"^([^=]+)=", 1).alias("axis"),
            pl.col("segments").str.extract(r"^[^=]+=([^;]*);", 1).alias("member"),
        )
        .filter(
            (pl.col("n_dims") == 0) | ((pl.col("n_dims") == 1) & pl.col("axis").is_in(CLASS_AXES))
        )  # fmt: skip
        .with_columns(class_letter(pl.col("member")).alias("letter"))
    )
    out = f.join(subs.select("cik", "accn", "form", "fp", "period", "filed", "accepted_sub"),
                 on="accn", how="inner")  # fmt: skip
    out = add_known(out, accepted, sess)
    return out.select(
        "cik", "accn", "form", "tag", "axis", "member", "letter",
        pl.col("value").alias("shares"), pl.col("end").alias("asof"), "qtrs", "period", "fp",
        "filed", "accepted", "known", "accepted_sub",
    ).sort("cik", "filed", "accn", "tag", "member", nulls_last=True)  # fmt: skip


def trading_symbols(txt: pl.DataFrame) -> pl.DataFrame:
    """``dei:TradingSymbol`` by class member (cover pages from mid-2019 tag each registered
    class: ``ClassOfStock=CommonClassA;`` -> GOOGL)."""
    return (
        txt.filter((pl.col("tag") == "TradingSymbol") & (pl.col("coreg").fill_null("") == ""))
        .with_columns(
            pl.col("segments").fill_null(""),
        )
        .with_columns(
            pl.col("segments").str.count_matches(";").alias("n_dims"),
            pl.col("segments").str.extract(r"^([^=]+)=", 1).alias("axis"),
            pl.col("segments").str.extract(r"^[^=]+=([^;]*);", 1).alias("member"),
            norm_ticker(pl.col("value")).alias("symbol"),
        )
        .filter(
            (pl.col("n_dims") == 1)
            & pl.col("axis").is_in(CLASS_AXES)
            & (pl.col("symbol").str.len_chars() > 0)
        )  # fmt: skip
        .select(pl.col("adsh").alias("accn"), "member", "symbol")
        .unique()
    )


SNAP_TOL = 0.03  # a snapshot class count within 3% of a member's count identifies the line
SNAP_DAYS = 45  # nearest monthly snapshot within this many days


def candidate_lines(ciks: list[str]) -> pl.DataFrame:
    """(cik, security_id, lo, hi, ticker, start_date, end_date): every security whose CIK
    history (``veyra.sec.ciks.for_ids``, lines of one company pooled) includes the CIK, with
    each ticker segment it traded under."""
    from veyra.sec import ciks as sec_ciks

    sc = pl.read_parquet(sec_ciks.PATH, columns=["security_id", "cik"])
    ids = sorted(sc.filter(pl.col("cik").is_in(ciks))["security_id"].unique().to_list())
    rows = [
        {"security_id": sid, "cik": c, "lo": lo, "hi": hi}
        for sid, bounds in zip(ids, sec_ciks.for_ids(ids), strict=True)
        for c, lo, hi in bounds
        if c in ciks
    ]
    if not rows:
        return pl.DataFrame(schema={"cik": pl.String, "security_id": pl.String, "lo": pl.Date,
                                    "hi": pl.Date, "ticker": pl.String,
                                    "start_date": pl.Date, "end_date": pl.Date})  # fmt: skip
    b = pl.DataFrame(rows, schema={"security_id": pl.String, "cik": pl.String, "lo": pl.Date,
                                   "hi": pl.Date})  # fmt: skip
    tm = pl.read_parquet(
        config.DATA_DIR / "clean" / "ticker_map.parquet",
        columns=["security_id", "ticker", "start_date", "end_date"],
    )
    return b.join(tm, on="security_id").select(
        "cik", "security_id", "lo", "hi", "ticker", "start_date", "end_date"
    )


def _snapshots(tickers: list[str]) -> pl.DataFrame:
    """Massive's monthly ticker snapshots (point-in-time name and class share count)."""
    path = config.RAW_DIR / "ticker_details" / "monthly"
    if not path.exists():
        return pl.DataFrame(schema={"ticker": pl.String, "snap_date": pl.Date,
                                    "snap_name": pl.String, "snap_shares": pl.Float64})  # fmt: skip
    return (
        pl.scan_parquet(path / "*.parquet")
        .select("ticker", "date", "name", "share_class_shares_outstanding")
        .filter(pl.col("ticker").is_in(tickers))
        .collect()
        .rename(
            {
                "date": "snap_date",
                "name": "snap_name",
                "share_class_shares_outstanding": "snap_shares",
            }
        )  # fmt: skip
        .sort("snap_date")
    )


def line_prices(ids: list[str]) -> pl.DataFrame:
    """(security_id, date, close, dv63, split_cum) per bar for ``ids``."""
    from veyra.clean import prices

    return (
        prices.scan()
        .filter(pl.col("security_id").is_in(ids))
        .select(
            "security_id",
            "date",
            pl.col("close_clean").alias("close"),
            "dollar_volume",
            "split_cum",
        )  # fmt: skip
        .collect()
        .sort("security_id", "date")
        .with_columns(
            pl.col("dollar_volume")
            .rolling_mean(TURNOVER_WINDOW, min_samples=20)
            .over("security_id")
            .alias("dv63")
        )
        .drop("dollar_volume")
    )


def class_candidates(cs: pl.DataFrame, txt_symbols: pl.DataFrame) -> pl.DataFrame:
    """Every (filing, class member, candidate line) with the evidence linking them.

    Members are the class-tagged cover-page counts; candidates are the company's securities
    trading on the filing date. Evidence: the filing's own ``TradingSymbol`` for the member
    (``sym``), a symbol the company gave the member in another filing (``sym_other``), a
    Massive snapshot class count within ``SNAP_TOL`` of the member's (``snap``), and the
    line's class letter (from a ``.A``-style ticker suffix, else its snapshot name)."""
    cover = cs.filter(pl.col("tag") == SHARE_TAGS[0])
    totals = cover.filter(pl.col("member").is_null()).select("accn").unique()
    mem = (
        cover.filter(pl.col("member").is_not_null()
                     & ~pl.col("letter").fill_null("").is_in(NOT_CLASSES))
        .select("cik", "accn", "filed", "asof", "member", "letter", "shares")
        .unique(["accn", "member"], keep="first")
        .join(totals.with_columns(pl.lit(True).alias("has_total")), on="accn", how="left")
        .with_columns(pl.col("has_total").fill_null(False))
    )  # fmt: skip
    lines = candidate_lines(mem["cik"].unique().to_list())
    pairs = (
        mem.join(lines, on="cik")
        .filter(
            (pl.col("start_date") <= pl.col("filed")) & (pl.col("end_date") >= pl.col("filed"))
            & (pl.col("lo").is_null() | (pl.col("lo") <= pl.col("filed")))
            & (pl.col("hi").is_null() | (pl.col("hi") >= pl.col("filed")))
        )
        .unique(["accn", "member", "security_id"], keep="first")
        .with_columns(norm_ticker(pl.col("ticker")).alias("tnorm"))
    )  # fmt: skip
    own = txt_symbols.join(mem.select("accn", "cik").unique(), on="accn")
    pairs = pairs.join(
        own.select("accn", "member", pl.col("symbol").alias("tnorm"), pl.lit(True).alias("sym")),
        on=["accn", "member", "tnorm"], how="left",
    ).join(
        own.select("cik", "member", pl.col("symbol").alias("tnorm"),
                   pl.lit(True).alias("sym_other")).unique(),
        on=["cik", "member", "tnorm"], how="left",
    )  # fmt: skip
    snaps = _snapshots(pairs["ticker"].unique().to_list())
    pairs = (
        pairs.sort("filed")
        .join_asof(snaps, left_on="filed", right_on="snap_date", by="ticker",
                   strategy="nearest", tolerance=timedelta(days=SNAP_DAYS),
                   check_sortedness=False)  # fmt: skip
        .with_columns(
            pl.col("sym").fill_null(False),
            pl.col("sym_other").fill_null(False),
            ((pl.col("shares") / pl.col("snap_shares") - 1).abs() < SNAP_TOL)
            .fill_null(False)
            .alias("snap"),
            pl.coalesce(pl.col("ticker").str.extract(r"\.([A-Z])$", 1),
                        name_letter(pl.col("snap_name"))).alias("line_letter"),
        )
    )  # fmt: skip
    return pairs.select(
        "cik",
        "accn",
        "filed",
        "asof",
        "member",
        "letter",
        "shares",
        "has_total",
        "security_id",
        "ticker",
        "sym",
        "sym_other",
        "snap",
        "snap_shares",
        "snap_name",
        "line_letter",
    )


_PLAIN = re.compile(r"(Common|Ordinary|Capital)(Stock|Shares?)")


def _assign(group: list[dict]) -> list[dict]:
    """Map one filing's class members to its candidate lines, strongest evidence first:
    own symbol, symbol from another filing, unique snapshot count, unique class letter;
    then, where every class is listed (as many members as lines), the one member left to
    the one line left; or a filing's only member to the company's only line if the filing
    has no untagged count (a filer tagging one class and leaving the other untagged, as
    Google did in 2009, would otherwise pair the wrong class). The last two never pair a
    member and a line whose known class letters differ. A member naming no class letter
    takes part in the letter and last two steps only if it is plain common stock
    (``CommonStock``, ``OrdinaryShares``...), never exchangeable, convertible, non-voting or
    additional-series shares."""
    members = {r["member"]: r for r in group}

    def eligible(r) -> bool:
        return r["letter"] is not None or bool(_PLAIN.fullmatch(r["member"] or ""))

    lines = {r["security_id"] for r in group}
    done: dict[str, tuple[str, str]] = {}

    def free(m, s):
        return m not in done and s not in {v[0] for v in done.values()}

    for key in ("sym", "sym_other", "snap"):
        hits = [(r["member"], r["security_id"]) for r in group if r[key]]
        for m, s in hits:
            ms = [x for x in hits if x[0] == m]
            ss = [x for x in hits if x[1] == s]
            if len(ms) == 1 and len(ss) == 1 and free(m, s):
                done[m] = (s, key)
    for m, r in members.items():
        if m in done or not eligible(r):
            continue
        cands = {x["security_id"] for x in group
                 if x["member"] == m and free(m, x["security_id"])
                 and x["line_letter"] == r["letter"]}  # fmt: skip
        rivals = [x for x in members.values() if x["member"] not in done
                  and x["letter"] == r["letter"]]  # fmt: skip
        if len(cands) == 1 and len(rivals) == 1:
            done[m] = (cands.pop(), "letter")
    left_m = [m for m in members if m not in done]
    left_s = lines - {v[0] for v in done.values()}
    if len(left_m) == 1 and len(left_s) == 1:
        m, s = left_m[0], next(iter(left_s))
        r = next(x for x in group if x["member"] == m and x["security_id"] == s)
        fits = eligible(r) and (r["line_letter"] is None or r["line_letter"] == r["letter"])
        if len(members) == 1:
            if fits and not r["has_total"]:
                done[m] = (s, "only")
        elif fits and len(members) == len(lines):
            done[m] = (s, "elimination")
    return [{"accn": group[0]["accn"], "member": m, "security_id": s, "method": how}
            for m, (s, how) in done.items()]  # fmt: skip


def class_map(cs: pl.DataFrame, txt_symbols: pl.DataFrame,
              prices: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """One row per (filing, class member) of the cover-page counts: the security trading
    that class (``security_id`` null when none can be told: unlisted classes, or listed
    ones without evidence), the ``method`` and the check against prices: ``turnover`` =
    63-session mean dollar volume / (class shares x close) on the filing date, ``valid``
    when within ``TURNOVER_OK``."""
    cand = class_candidates(cs, txt_symbols)
    rows: list[dict] = []
    for _, g in cand.group_by("accn"):
        rows += _assign(g.to_dicts())
    assigned = pl.DataFrame(rows, schema={"accn": pl.String, "member": pl.String,
                                          "security_id": pl.String, "method": pl.String})  # fmt: skip
    mem = (
        cs.filter((pl.col("tag") == SHARE_TAGS[0]) & pl.col("member").is_not_null())
        .select("cik", "accn", "filed", "known", "asof", "member", "letter", "shares")
        .unique(["accn", "member"], keep="first")
        .join(assigned, on=["accn", "member"], how="left")
        .join(
            cand.select("accn", "member", "security_id", "ticker", "snap_shares"),
            on=["accn", "member", "security_id"],
            how="left",
        )  # fmt: skip
        .with_columns(
            pl.col("security_id").is_not_null().alias("listed"),
        )
    )
    ids = mem["security_id"].drop_nulls().unique().to_list()
    px = line_prices(ids) if prices is None else prices
    px = px.filter(pl.col("close").is_not_null()).select("security_id", "date", "close", "dv63")
    mem = (
        mem.sort("filed")
        .join_asof(
            px.sort("date"),
            left_on="filed",
            right_on="date",
            by="security_id",
            strategy="backward",
            tolerance=timedelta(days=10),
            check_sortedness=False,
        )  # fmt: skip
        .with_columns((pl.col("dv63") / (pl.col("shares") * pl.col("close"))).alias("turnover"))
        .with_columns(
            pl.when(pl.col("security_id").is_null())
            .then(None)
            .otherwise(pl.col("turnover").is_between(*TURNOVER_OK).fill_null(False))
            .alias("valid")
        )
    )
    return mem.select(
        "cik",
        "accn",
        "filed",
        "known",
        "asof",
        "member",
        "letter",
        "shares",
        "security_id",
        "ticker",
        "method",
        "close",
        "turnover",
        "valid",
        "snap_shares",
    ).sort("cik", "filed", "member")


# ------------------------------------------------------------------------- segments

_G = "us-gaap"
SEGMENT_TAGS: dict[str, str] = {
    # tag -> item. Revenue tags as veyra.sec.fundamentals, plus the segment-note tags.
    "Revenues": "revenue",
    "RevenueFromContractWithCustomerExcludingAssessedTax": "revenue",
    "SalesRevenueNet": "revenue",
    "RevenueFromContractWithCustomerIncludingAssessedTax": "revenue",
    "SalesRevenueGoodsNet": "revenue",
    "SalesRevenueServicesNet": "revenue",
    "SegmentReportingInformationRevenue": "revenue",
    "RevenuesNetOfInterestExpense": "revenue",
    "RevenueFromExternalCustomers": "revenue",
    "OperatingIncomeLoss": "op_income",
    "SegmentReportingInformationOperatingIncomeLoss": "op_income",
    "GrossProfit": "gross_profit",
    "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest":
        "pretax_income",
    "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments":  # noqa: E501
        "pretax_income",
    "Assets": "assets",
    "SegmentReportingInformationAssets": "assets",
    "DepreciationDepletionAndAmortization": "dna",
    "DepreciationAndAmortization": "dna",
    "PaymentsToAcquirePropertyPlantAndEquipment": "capex",
    "SegmentReportingInformationExpenditureForAdditionsToLongLivedAssets": "capex",
    "LongLivedAssets": "long_lived_assets",
    "NoncurrentAssets": "long_lived_assets",
}  # fmt: skip
CONSOLIDATION_AXIS = "ConsolidationItems"


def segments(num: pl.DataFrame, subs: pl.DataFrame, accepted: pl.DataFrame,
             sess=None) -> pl.DataFrame:  # fmt: skip
    """Values by segment: one row per filing x tag x period x dimension set, for the tags in
    ``SEGMENT_TAGS`` (USD, registrant only) tagged on one or two segment axes
    (``SEGMENT_AXES``) and optionally ``ConsolidationItems`` (``OperatingSegments``,
    ``IntersegmentElimination``, ``CorporateNonSegment``...); other dimensions (legal
    entity, scenario) are left out. ``axis``/``member`` is the first segment axis in
    ``SEGMENT_AXES`` order, ``axis2``/``member2`` a second one (business x geography).
    ``qtrs`` is the duration in quarters (0 for instants), ``end`` the period end; a 10-K
    repeats prior years with its own accession, so take the first ``filed`` per period for
    as-first-reported values."""
    f = _facts(num.filter(pl.col("tag").is_in(list(SEGMENT_TAGS)) & (pl.col("uom") == "USD")))
    allowed = (*SEGMENT_AXES, CONSOLIDATION_AXIS)
    f = (
        f.filter((pl.col("coreg") == "") & (pl.col("segments") != ""))
        .with_columns(
            pl.col("segments").str.extract_all(r"([^=;]+)=([^;]*);").alias("dims"),
        )
        .with_columns(
            pl.col("dims").list.eval(pl.element().str.extract(r"^([^=]+)=", 1)).alias("axes"),
        )
        .filter(
            pl.col("axes").list.eval(pl.element().is_in(allowed)).list.all()
            & (pl.col("axes").list.eval(pl.element().is_in(SEGMENT_AXES)).list.sum()
               .is_between(1, 2))
            & (pl.col("axes").list.eval(pl.element() == CONSOLIDATION_AXIS).list.sum() <= 1)
        )
    )  # fmt: skip

    def member_of(axis_rank: int) -> tuple[pl.Expr, pl.Expr]:
        segs = pl.col("dims").list.eval(
            pl.element().filter(pl.element().str.extract(r"^([^=]+)=", 1).is_in(SEGMENT_AXES))
        )
        order = {a: i for i, a in enumerate(SEGMENT_AXES)}
        ranked = segs.list.eval(
            pl.element().sort_by(
                pl.element().str.extract(r"^([^=]+)=", 1).replace_strict(order, default=99)
            )
        )
        d = ranked.list.get(axis_rank, null_on_oob=True)
        return d.str.extract(r"^([^=]+)=", 1), d.str.extract(r"=([^;]*);$", 1)

    a1, m1 = member_of(0)
    a2, m2 = member_of(1)
    cons = (
        pl.col("dims")
        .list.eval(pl.element().filter(pl.element().str.starts_with(CONSOLIDATION_AXIS + "=")))
        .list.first()
        .str.extract(r"=([^;]*);$", 1)
    )
    f = f.with_columns(a1.alias("axis"), m1.alias("member"), a2.alias("axis2"),
                       m2.alias("member2"), cons.alias("consolidation"),
                       pl.col("tag").replace_strict(SEGMENT_TAGS, default=None).alias("item"))  # fmt: skip
    out = f.join(subs.select("cik", "accn", "form", "fp", "period", "filed"), on="accn")
    out = add_known(out, accepted, sess)
    return out.select(
        "cik",
        "accn",
        "form",
        "item",
        "tag",
        "custom",
        "end",
        "qtrs",
        "axis",
        "member",
        "axis2",
        "member2",
        "consolidation",
        "value",
        "period",
        "fp",
        "filed",
        "accepted",
        "known",
    ).sort("cik", "end", "filed", "item", "axis", "member")


def first_reported_segments(seg: pl.DataFrame) -> pl.DataFrame:
    """One value per (cik, item, end, qtrs, dimension set): the first filed (preferring an
    original over an amendment), so restatements and resegmentations never leak back."""
    keys = ["cik", "item", "end", "qtrs", "axis", "member", "axis2", "member2", "consolidation"]
    return seg.sort("known", pl.col("form").str.contains("/A"), "tag").unique(
        keys, keep="first", maintain_order=True
    )


# ------------------------------------------------------------------------- facts check


def statement_values(num: pl.DataFrame, subs: pl.DataFrame) -> pl.DataFrame:
    """Non-dimensional registrant values of the tags ``veyra.sec.fundamentals`` uses, from
    10-K/10-Q filings (and amendments, transition reports): the counterpart of
    ``facts.parquet``."""
    from veyra.sec.fundamentals import FORMS

    tags = _fundamental_tags()
    f = _facts(num.filter(pl.col("tag").is_in(list(tags))))
    f = f.filter((pl.col("coreg") == "") & (pl.col("segments") == ""))
    return (
        f.join(subs.select("cik", "accn", "form", "filed"), on="accn")
        .filter(pl.col("form").is_in(list(FORMS)))
        .select("cik", "accn", "form", "tag", "version", "end", "qtrs", "uom", "value", "filed")
        .sort("cik", "tag", "end", "filed")
    )


def month_end_nearest(d: pl.Expr) -> pl.Expr:
    """The month end nearest ``d``, as the data sets round every period end (``ddate``)."""
    prev = d.dt.month_start() - pl.duration(days=1)
    nxt = d.dt.month_end()
    return pl.when((d - prev) < (nxt - d)).then(prev).otherwise(nxt)


def _qtrs(start: pl.Expr, end: pl.Expr) -> pl.Expr:
    days = (end - start).dt.total_days() + 1
    return pl.when(start.is_null()).then(0).otherwise((days / 91.31).round()).cast(pl.Int16)


def facts_check(values: pl.DataFrame, facts: pl.DataFrame, lo: date, hi: date) -> pl.DataFrame:
    """Agreement of the data sets with company facts by tag, for filings in ``lo``..``hi``.
    Company-facts period ends are rounded to the nearest month end, as the data sets give
    them.

    Same filing (accession, tag, period end, duration): ``n_facts`` facts rows, ``in_fsds``
    found in the data sets, ``same_value`` (within 0.01% or 1 unit); ``n_fsds`` data-set rows,
    ``in_facts``. As first reported (per cik, tag, end, duration, the earliest filing in
    each source): ``fr_both``, ``fr_same_filed`` (same filing date), ``fr_same_value``."""
    fa = (
        facts.filter(pl.col("filed").is_between(lo, hi))
        .with_columns(_qtrs(pl.col("start"), pl.col("end")).alias("qtrs"),
                      month_end_nearest(pl.col("end")).alias("end"))
        .select("cik", "accn", "tag", "end", "qtrs", pl.col("val").alias("v_facts"),
                pl.col("filed").alias("filed_facts"))
        .unique(["accn", "tag", "end", "qtrs"])
    )  # fmt: skip
    fs = (
        values.filter(pl.col("filed").is_between(lo, hi))
        .select("cik", "accn", "tag", "end", "qtrs", pl.col("value").alias("v_fsds"),
                pl.col("filed").alias("filed_fsds"))
        .unique(["accn", "tag", "end", "qtrs"])
    )  # fmt: skip

    def same(a: str, b: str) -> pl.Expr:
        d = (pl.col(a) - pl.col(b)).abs()
        return (d <= 1.0) | (d <= 1e-4 * pl.col(a).abs())

    j = fa.join(fs, on=["cik", "accn", "tag", "end", "qtrs"], how="full", coalesce=True)
    by_filing = j.group_by("tag").agg(
        pl.col("v_facts").is_not_null().sum().alias("n_facts"),
        (pl.col("v_facts").is_not_null() & pl.col("v_fsds").is_not_null()).sum().alias("both"),
        pl.col("v_fsds").is_not_null().sum().alias("n_fsds"),
        same("v_facts", "v_fsds").fill_null(False).sum().alias("same_value"),
    )

    def first(df: pl.DataFrame, v: str, f: str) -> pl.DataFrame:
        return df.sort(f).unique(["cik", "tag", "end", "qtrs"], keep="first",
                                 maintain_order=True).drop("accn")  # fmt: skip

    fr = first(fa, "v_facts", "filed_facts").join(
        first(fs, "v_fsds", "filed_fsds"),
        on=["cik", "tag", "end", "qtrs"],
        how="full",
        coalesce=True,
    )
    by_first = fr.group_by("tag").agg(
        pl.col("v_facts").is_not_null().sum().alias("fr_facts"),
        pl.col("v_fsds").is_not_null().sum().alias("fr_fsds"),
        (pl.col("v_facts").is_not_null() & pl.col("v_fsds").is_not_null()).sum().alias("fr_both"),
        (pl.col("filed_facts") == pl.col("filed_fsds")).fill_null(False).sum()
        .alias("fr_same_filed"),
        (pl.col("filed_fsds") < pl.col("filed_facts")).fill_null(False).sum()
        .alias("fr_fsds_earlier"),
        (pl.col("filed_facts") < pl.col("filed_fsds")).fill_null(False).sum()
        .alias("fr_facts_earlier"),
        same("v_facts", "v_fsds").fill_null(False).sum().alias("fr_same_value"),
    )  # fmt: skip
    out = by_filing.join(by_first, on="tag", how="full", coalesce=True)
    return out.with_columns(
        (pl.col("both") / pl.col("n_facts")).alias("facts_in_fsds"),
        (pl.col("both") / pl.col("n_fsds")).alias("fsds_in_facts"),
        (pl.col("same_value") / pl.col("both")).alias("agree"),
        (pl.col("fr_same_value") / pl.col("fr_both")).alias("fr_agree"),
        (pl.col("fr_same_filed") / pl.col("fr_both")).alias("fr_same_date"),
    ).sort("n_facts", descending=True, nulls_last=True)


# ------------------------------------------------------------------------- build


def build(dirs: list[Path] | None = None, write: bool = True) -> dict[str, pl.DataFrame]:
    """Build the clean tables from the extracts (each data set parsed on its own to bound
    memory) and, when ``facts.parquet`` exists, the company-facts check."""
    from veyra.sec.fundamentals import FACTS_PATH

    everything = dirs is None
    dirs = extracted() if dirs is None else dirs
    subs = submissions(load_extract("sub", dirs))
    if everything and dirs:
        warn_not_covered(subs, dataset_period(dirs[-1].name)[1])
    acc, sess = acceptance(), sessions()
    parts: dict[str, list[pl.DataFrame]] = {"cs": [], "seg": [], "vals": []}
    for d in dirs:
        num = pl.read_parquet(d / "num.parquet")
        parts["cs"].append(class_shares(num, subs, acc, sess))
        parts["seg"].append(segments(num, subs, acc, sess))
        parts["vals"].append(statement_values(num, subs))
        log.info("fsds: parsed %s", d.name)
    cs = pl.concat(parts["cs"]).sort("cik", "filed", "accn", "tag", "member", nulls_last=True)
    seg = pl.concat(parts["seg"]).sort("cik", "end", "filed", "item", "axis", "member")
    vals = pl.concat(parts["vals"]).sort("cik", "tag", "end", "filed")
    syms = trading_symbols(load_extract("txt", dirs))
    cmap = class_map(cs, syms)
    out = {"class_shares": cs, "class_map": cmap, "segments": seg, "statement_values": vals}
    if FACTS_PATH.exists() and dirs:
        lo = dataset_period(dirs[0].name)[0]
        hi = dataset_period(dirs[-1].name)[1]
        out["facts_check"] = facts_check(vals, pl.read_parquet(FACTS_PATH), lo, hi)
    if write:
        paths = {"class_shares": CLASS_SHARES_PATH, "class_map": CLASS_MAP_PATH,
                 "segments": SEGMENTS_PATH, "statement_values": VALUES_PATH,
                 "facts_check": FACTS_CHECK_PATH}  # fmt: skip
        for k, df in out.items():
            write_parquet_atomic(df, paths[k])
            log.info("fsds: %s %d rows", k, df.height)
    return out


def load(table: str = "class_shares") -> pl.DataFrame:
    paths = {"class_shares": CLASS_SHARES_PATH, "class_map": CLASS_MAP_PATH,
             "segments": SEGMENTS_PATH, "statement_values": VALUES_PATH,
             "facts_check": FACTS_CHECK_PATH}  # fmt: skip
    return pl.read_parquet(paths[table])


# ------------------------------------------------------------------------- market cap

SHARES_STALE_DAYS = 200  # as veyra.sec.fundamentals: an older count is treated as missing
ANNUAL_STALE_DAYS = 400  # for a count of an annual report of a filer without quarterly ones
ANNUAL_FORMS = r"^(20-F|40-F)"
CLOSE_SESSIONS = 10  # a class's last close is used for this many sessions without one
OTHERS_DAYS = 500  # classes a cover page leaves out are taken from an earlier one up to this old


def cover_counts() -> pl.DataFrame:
    """``caps.COVER_COUNTS``, one row per class: (cik, accn, member, shares, asof, known). Known
    from the day after the filing; ``asof`` is the filing date, some days after the count's."""
    from veyra.sec.caps import COVER_COUNTS

    rows = [
        (c, a, n, float(v), date.fromisoformat(d), date.fromisoformat(d) + timedelta(days=1))
        for c, a, d, names, counts in COVER_COUNTS
        for n, v in zip(names, counts, strict=True)
    ]
    schema = {"cik": pl.String, "accn": pl.String, "member": pl.String, "shares": pl.Float64,
              "asof": pl.Date, "known": pl.Date}  # fmt: skip
    return pl.DataFrame(rows, schema=schema, orient="row")


def class_filings(cs: pl.DataFrame, cmap: pl.DataFrame) -> pl.DataFrame:
    """Cover-page counts by class: one row per (filing, member), with the line trading the class
    where the map found one and its turnover check passed. Left out: preferred and "total"
    members, those that are no shares of the owners (``NON_ECONOMIC_CLASSES``, ``NOT_SHARES``) and
    a member that is the total under another name: a count that is the sum of the filing's others
    (Zeta's ``CommonClassAAndCommonClassB``, Tronox's total given for each of its classes: one of
    them is kept).

    A filing's untagged count beside counts by class is one more class (Berkshire, Visa, Nike,
    Heico... left the first class untagged), unless it is their sum, repeats one of them or is
    next to nothing. Filings with one untagged count alone (``alone``) are the company's count or
    that of the listed class only: ``class_market_cap`` tells them apart by the page before.
    ``units``: shares of the listed line for one of the class (``CLASS_UNITS``; ``own_units`` where
    that holds for a class with a line too). ``group``: the tracking stock a class is of.
    ``annual``: the filing is one of a foreign filer, who files no quarterly reports. Counts read from the text of filings
    (``caps.COVER_COUNTS``) take the place of the tagged ones."""
    cover = cs.filter(pl.col("tag") == SHARE_TAGS[0])
    text = cover_counts().join(cs.select("cik").unique(), on="cik", how="semi")
    text = text.with_columns(class_letter(pl.col("member")).alias("letter"))
    if "form" not in cs.columns:
        cover = cover.with_columns(pl.lit(None, pl.String).alias("form"))
    text = text.with_columns(pl.lit(None, pl.String).alias("form"))
    keep = ["cik", "accn", "form", "member", "shares", "asof", "known", "letter"]
    cover = pl.concat([
        cover.join(text, on="accn", how="anti").select(keep),
        text.select(keep).cast({k: cover.schema[k] for k in keep}),
    ])  # fmt: skip
    cover = cover.filter(~pl.col("cik").is_in([c for c, _ in NOT_BY_CLASS]))
    no_stock = pl.any_horizontal(
        (pl.col("cik") == c)
        & pl.any_horizontal(pl.col("letter", "member") == x)
        & (pl.col("known") < date.fromisoformat(until[0]) if until else pl.lit(True))
        for c, x, _, *until in NON_ECONOMIC_CLASSES
    )
    m = cmap.select("accn", "member", pl.when(pl.col("valid")).then(pl.col("security_id"))
                    .alias("line"))  # fmt: skip
    tracked = pl.any_horizontal(
        (pl.col("cik") == c) & pl.col("member").str.contains(x) for c, x, _ in GROUP_MEMBERS
    )
    of_class = (
        cover.filter(pl.col("member").is_not_null(), pl.col("shares") > 0,
                     tracked | ~pl.col("letter").fill_null("").is_in(NOT_CLASSES))
        .filter(~no_stock.fill_null(False))
        .filter(~pl.col("member").str.contains(NOT_SHARES))
        .unique(["accn", "member"], keep="first")
    )  # fmt: skip
    letter = pl.col("letter")
    # Google's and Under Armour's new class C was as many shares as the other classes together
    own_class = letter.is_not_null() & (pl.len().over("accn", "letter") == 1)
    of_class = (
        of_class.with_columns(((2 * pl.col("shares") - pl.col("shares").sum().over("accn")).abs()
                               <= 2e-5 * pl.col("shares")).alias("_sum"))
        .with_columns(pl.col("_sum") & ~(own_class & (pl.len().over("accn") > 2)))
        .sort("accn", maintain_order=True)
        .filter(~(pl.col("_sum") & pl.col("_sum").cum_sum().over("accn").eq(1)))
        .drop("_sum")
    )  # fmt: skip
    pages = of_class.group_by("accn").agg(
        pl.col("shares").sum().alias("_total"), pl.col("shares").alias("_each")
    )
    untagged = (
        cover.filter(pl.col("member").is_null(), pl.col("shares") > 0)
        .sort("shares", descending=True, maintain_order=True)
        .unique("accn", keep="first", maintain_order=True)
        .join(pages, on="accn", how="left")
    )
    x, total = pl.col("shares"), pl.col("_total")
    one_more = (
        untagged.filter(total.is_not_null())
        .explode("_each")
        .group_by("accn", maintain_order=True)
        .agg(pl.exclude("_each").first(),
             (pl.col("_each") / pl.col("shares") - 1).abs().min().alias("_near"))
        .filter(pl.col("_near") > 1e-4, (x / total - 1).abs() > 0.005, x > 0.01 * total)
        .select(keep)
    )  # fmt: skip
    alone = untagged.filter(total.is_null()).select(keep)
    out = (
        pl.concat([
            pl.concat([of_class.select(keep), one_more]).with_columns(pl.lit(False).alias("alone")),
            alone.with_columns(pl.lit(True).alias("alone")),
        ])
        .join(m, on=["accn", "member"], how="left")
    )  # fmt: skip
    units, own, group = pl.lit(1.0), pl.lit(False), pl.lit(None, pl.String)
    for cik, letter, k, _ in CLASS_UNITS:
        hit = pl.col("cik") == cik
        if letter != "*":
            hit = hit & (pl.col("letter") == letter)
        units = pl.when(hit).then(pl.lit(k)).otherwise(units)
        own = pl.when(hit).then(pl.lit(letter == "*")).otherwise(own)
    for cik, member, g in reversed(GROUP_MEMBERS):
        hit = (pl.col("cik") == cik) & pl.col("member").str.contains(member)
        group = pl.when(hit.fill_null(False)).then(pl.lit(g)).otherwise(group)
    annual = pl.col("form").str.contains(ANNUAL_FORMS).fill_null(False)
    return (
        out.with_columns(units.alias("units"), own.alias("own_units"), group.alias("group"),
                         annual.alias("annual"))
        .drop("letter", "form")
        .sort("cik", "known", "asof", "accn", maintain_order=True)
    )  # fmt: skip


def mixed_cover_filings(cs: pl.DataFrame, tol: float = 0.01) -> pl.DataFrame:
    """Filings whose cover gives both an untagged count and counts by class, with whether the
    untagged count is the sum of the classes (``is_total``) or not (then usually one class
    left untagged, which company facts read as the company's count)."""
    cover = cs.filter(pl.col("tag") == SHARE_TAGS[0])
    tot = (
        cover.filter(pl.col("member").is_null())
        .group_by("accn")
        .agg(pl.col("shares").max().alias("untagged"), pl.col("cik").first())
    )
    cls = (
        cover.filter(pl.col("member").is_not_null()
                     & ~pl.col("letter").fill_null("").is_in(NOT_CLASSES))
        .group_by("accn")
        .agg(pl.col("shares").sum().alias("class_sum"), pl.len().alias("n_classes"))
    )  # fmt: skip
    return tot.join(cls, on="accn").with_columns(
        ((pl.col("untagged") / pl.col("class_sum") - 1).abs() <= tol).alias("is_total")
    )


class ClassCaps(NamedTuple):
    """``class_market_cap`` with where it comes from."""

    mcap: np.ndarray  # (T, N) the sum over classes, NaN where unknown
    since: np.ndarray  # (T, N) the row from which the filing was known, -1 for none
    pages: list[list[tuple[int, list[float]]]]  # by line: (row, counts) of two classes or more
    grouped: np.ndarray  # (T, N) the line is a tracking stock: counts of the company are not its


def _group_lines(ids: list[str]) -> dict[int, list[tuple[np.datetime64, np.datetime64, str]]]:
    """The columns that are tracking stocks, with (first, last, group) of each spell."""
    from veyra.clean import cik_overrides

    col = {s: j for j, s in enumerate(ids)}
    out: dict[int, list] = {}
    spells = [*cik_overrides.tracking().rows(), *GROUP_LINES]
    for sid, first, last, group in spells:
        if sid in col:
            out.setdefault(col[sid], []).append(
                (np.datetime64(first, "D"), np.datetime64(last, "D"), group)
            )
    return out


def _in_turn(filings: list[pl.DataFrame]) -> list[pl.DataFrame]:
    """The filings without those whose count is older than one known before (a report filed again
    in an 8-K with the cover of its time: IAC, December 2012)."""
    out, newest = [], date.min
    for q in filings:
        asof = min(q["asof"][-1], q["known"][-1])
        if asof >= newest:
            out.append(q)
            newest = asof
    return out


def _with_others(now: list[tuple], before: tuple | None, held: np.ndarray, t: int, day: int):
    """The rows of a cover page known from row ``t`` (day number ``day``), completed with the
    classes that it leaves out. ``before``: the last page of two classes or more, as (row, day
    of the last page that named them all, rows); a row is (member, count, line, units, own_units, row the count is from). ``held``:
    shares held today for one of the first day, on the security's line.

    A page of one count (KKR's quarterly reports, whose annual ones give Class C too) that goes on
    from one class of the page before is that class: the others are kept as they were. If the
    count grew by over half of the others, they were turned into it, and it is the total."""
    if len(now) != 1 or before is None or day - before[1] > OTHERS_DAYS:
        return now
    _, _, old = before
    member, count, *_ = now[0]
    was = [(o[1] * held[t] / held[o[5]], o) for o in old]
    same = [(x, o) for x, o in was if member is not None and o[0] == member]
    x, o = same[0] if same else min(was, key=lambda w: abs(math.log(count / w[0])))
    others = sum(y for y, q in was if q is not o)
    if not same and abs(math.log(count / x)) > math.log(1.1):
        return now
    if count - x > others / 2 or count < x / 2:
        return now
    line = now[0][2] if now[0][2] is not None else o[2]
    return [(o[0], count, line, *now[0][3:]), *[q for q in old if q is not o]]


def class_market_cap(p, cf: pl.DataFrame | None = None, ciks=None,
                     stale: int = SHARES_STALE_DAYS, with_since: bool = False):  # fmt: skip
    """Company market cap from cover-page counts by class, (T, N) on panel ``p``.

    For each security, the latest filing with class counts known by the session (its CIKs
    bounded as in ``veyra.sec.fundamentals.asof``), if its cover date is at most ``stale``
    days old (``ANNUAL_STALE_DAYS`` for annual reports of foreign filers): the sum over classes
    of shares x the close of the line trading the class (``class_map``, turnover-checked; its
    last close for up to ``CLOSE_SESSIONS`` sessions without one), a class without a line on the
    panel (unlisted, or not identified) valued at the security's own close, i.e. one-for-one
    convertible, or as ``CLASS_UNITS`` has it. A page that names one class only is completed with
    the others of the page before (``_with_others``). A tracking stock takes the classes of its
    own group. Counts are carried through later splits of the line they are priced on. The figure
    is kept where the security's turnover against it (its own class where mapped) is within
    ``TURNOVER_OK``; lines of one company then take the figure of the most liquid line, as
    ``fundamentals.market_cap`` does. Whether the counts are credible beside the company's
    others is not judged here but there (``veyra.sec.caps``). ``with_since``: ``ClassCaps``."""
    from veyra.research.ops import ffill
    from veyra.research.panel import company_best
    from veyra.sec import caps
    from veyra.sec import ciks as cik_hist
    from veyra.sec.fundamentals import _cik_lists

    if cf is None:
        cf = class_filings(load("class_shares"), load("class_map"))
    if "alone" not in cf.columns:
        cf = cf.with_columns(
            pl.lit(False).alias("alone"), pl.lit(1.0).alias("units"),
            pl.lit(False).alias("own_units"), pl.lit(None, pl.String).alias("group"),
            pl.lit(False).alias("annual"),
        )  # fmt: skip
    ciks = cik_hist.for_ids(p.ids) if ciks is None else ciks
    lists = _cik_lists(ciks)
    col = {sid: j for j, sid in enumerate(p.ids)}
    d64 = p.dates.astype("datetime64[D]")
    dnum = d64.astype(np.int64)
    close = p.close.astype(np.float64)
    recent: dict[int, np.ndarray] = {}  # closes carried over a few sessions without one
    logsplit = np.cumsum(np.log(caps.share_splits(p.split, p.dates, p.ids)), axis=0)
    dv = caps.mean_dv(p.dv.astype(np.float64))
    mc = np.full(p.ret.shape, np.nan)
    since = np.full(p.ret.shape, -1.0)
    grouped = np.zeros(p.ret.shape, bool)
    pages: list[list[tuple[int, list[float]]]] = [[] for _ in lists]
    groups = _group_lines(list(p.ids))
    by_class = cf.filter(~pl.col("alone"))["cik"].unique().to_list()  # others need no look
    cols = ["cik", "accn", "member", "shares", "asof", "known", "line", "units", "own_units",
            "group", "annual"]  # fmt: skip
    by_cik = {
        k: g for (k,), g in cf.filter(pl.col("cik").is_in(by_class)).select(cols)
        .partition_by("cik", as_dict=True).items()
    }  # fmt: skip
    for j, bounds in enumerate(lists):
        parts = []
        for k, lo, hi in bounds:
            g = by_cik.get(k)
            if g is None:
                continue
            if lo is not None:
                g = g.filter(pl.col("known") >= lo)
            if hi is not None:
                g = g.filter(pl.col("known") <= hi)
            parts.append(g)
        if not parts:
            continue
        g = pl.concat(parts).sort("known", "asof", maintain_order=True)
        filings = g.partition_by("accn", maintain_order=True)
        filings.sort(key=lambda q: (q["known"][-1], q["asof"][-1]))  # stable: filing order
        filings = _in_turn(filings)
        kn = np.array([q["known"][-1] for q in filings], dtype="datetime64[D]")
        start = np.searchsorted(d64, kn, side="left")
        held = np.exp(logsplit[:, j])
        before = None
        for i, q in enumerate(filings):
            t0 = int(start[i])
            t1 = int(start[i + 1]) if i + 1 < len(start) else len(d64)
            if t0 >= len(d64):
                break
            rows = [(m, sh, line, u, own, t0) for m, sh, line, u, own in
                    q.select("member", "shares", "line", "units", "own_units").rows()]  # fmt: skip
            of = q["group"].to_list()
            mine = next((x for a, b, x in groups.get(j, ()) if a <= d64[t0] <= b), None)
            tracks = mine is not None and any(x is not None for x in of)
            if tracks:
                rows = [r for r, x in zip(rows, of, strict=True) if x == mine]
                grouped[t0:, j] = True
            else:
                grouped[t0:, j] = False
                whole = len(rows) > 1
                rows = _with_others(rows, before, held, t0, int(dnum[t0]))
                if len(rows) > 1:
                    before = (t0, int(dnum[t0]) if whole else before[1], rows)
                else:
                    before = None
            if not rows or (len(rows) == 1 and rows[0][0] is None):  # the company's count
                continue
            if len(rows) > 1:
                pages[j].append((t0, [r[1] * held[t0] / held[r[5]] for r in rows]))
            if t1 <= t0:
                continue
            limit = ANNUAL_STALE_DAYS if q["annual"][0] else stale
            fresh = (d64[t0:t1] - np.datetime64(q["asof"][-1], "D")).astype(np.int64) <= limit
            total = np.zeros(t1 - t0)
            own = np.full(t1 - t0, np.nan)
            for _, sh, line, units, own_units, r0 in rows:
                k = col.get(line, j) if line is not None else j
                sh = sh * (units if own_units or col.get(line) is None else 1.0)
                adj = sh * np.exp(logsplit[t0:t1, k] - logsplit[r0, k])
                part = adj * close[t0:t1, k]
                if k != j:
                    if k not in recent:
                        recent[k] = ffill(close[:, [k]], CLOSE_SESSIONS)[:, 0]
                    part = adj * recent[k][t0:t1]
                    mine_at = sh * np.exp(logsplit[t0:t1, j] - logsplit[r0, j]) * close[t0:t1, j]
                    part = np.where(np.isfinite(part), part, mine_at)
                total += part
                if k == j and line is not None:
                    own = np.nan_to_num(own) + part
            of_own = np.where(np.isfinite(own), own, total)
            ok = fresh & np.isfinite(total) & caps.in_band(of_own, dv[t0:t1, j])
            mc[t0:t1, j] = np.where(ok, total, np.nan)
            since[t0:t1, j] = np.where(ok, t0, -1)

    # lines of one company that session (``Panel.company``) take the most liquid line's figure
    liq = np.where(np.isfinite(mc), np.nan_to_num(dv), -1.0)
    if with_since:
        company_best(p, since, liq, np.isfinite(close))
        since = np.where(np.isfinite(since), since, -1).astype(np.int64)
    mc = company_best(p, mc, liq, np.isfinite(close))
    return ClassCaps(mc, since, pages, grouped) if with_since else mc
