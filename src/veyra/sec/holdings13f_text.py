"""Form 13F holdings before the XML data sets (text and HTML filings, 2004-Q1 to 2013-Q2).

Until 20 May 2013 the 13F information table was a free-format document: fixed-width text
(often wrapped in SGML ``<TABLE>`` / ``<S>`` / ``<C>`` markers), an HTML table, or both in
one submission. ``veyra.sec.holdings13f`` covers the XML era from the SEC's data sets; this
module rebuilds the earlier quarters from EDGAR in the same schema, so research code can
concatenate the two eras (``source`` tells them apart).

**Listing** (``download_index`` -> ``listing``). EDGAR's quarterly full index
(``Archives/edgar/full-index/YYYY/QTRn/master.gz``, kept untouched in ``RAW/full-index``)
lists every 13F-HR and 13F-HR/A by filer CIK, filing date and path, for filing quarters
2004-Q1 to 2013-Q2. Submissions already in the XML data sets (``filings_13f.parquet``) are
left out, so a 2013-Q2 filing is in exactly one era.

**Priority** (``filer_sizes`` -> ``plan``). About 110k filings at 2 requests a second is
15 hours, so filers are fetched largest first. Size is the filer's median reported total in
its first XML quarters (2013-2014) when it continued into the XML era, else (it stopped
before mid-2013) the total of its latest text filing, fetched first as a probe.

**Fetching** (``fetch``). Each filing's complete submission text
(``Archives/edgar/data/<cik>/<accession>.txt``: SEC header with ACCEPTANCE-DATETIME, then
every document) is stored gzipped in ``RAW/filings/<filing quarter>/``. A file on disk is
done; a 404 is recorded in ``RAW/missing.jsonl`` and not asked again. Resumable and
idempotent.

**Parsing** (``parse_submission``). Every text or HTML document of the submission is turned
into lines (an HTML table row becomes one line, cells separated by ``|``). A holding row is
a line with a CUSIP-shaped token whose check digit validates (``cusip_valid``; also the
spaced ``037833 10 0`` form and, in HTML cells, CUSIPs whose leading zeros the spreadsheet
dropped), followed by value and shares. Form 13F fixes the column order (issuer, class,
CUSIP, value, shares or principal, SH/PRN, PUT/CALL, discretion, other managers, voting
sole / shared / none), so the first number after the CUSIP is the value ($000 in this era)
and the second the share count; numbers that wrapped onto the next line are joined back.
Issuer and class come from the text before the CUSIP (or the line above, when the name
wrapped). A submission that carries the same table twice (text and HTML) is counted once.
Parse quality is measured per filing against the cover page's "Form 13F Information Table
Value Total" (``parse_ratio``: parsed / cover total).

**Point in time.** EDGAR's ACCEPTANCE-DATETIME (Eastern time, in the submission header) is
converted to UTC (``accepted``) and ``known`` is ``veyra.sec.filings.known_from`` rolled
forward to an NYSE session: the acceptance day if accepted before 15:30 New York time, else
the next session. EDGAR gives a filing accepted after 17:30 the next business day as its
filing date, so ``known`` is never before the filing date + 0 and usually a day earlier than
the XML-era rule (first session after the filing date), which has no acceptance time.
Amendments are separate records as in the XML era: the cover page says whether a 13F-HR/A
"is a restatement" or "adds new holdings entries"; when it says neither, the type is
inferred from the amendment's size against the original known before it
(``amendment_type_source``).

**Mapping and units.** CUSIPs are mapped to securities by the price fingerprint of
``holdings13f`` (consensus price per CUSIP-quarter, ``build_map``), fitted on the text-era
quarters; pairs the XML-era map accepted enter as confirmed candidates (they still need
price agreement in this era), so CUSIPs that changed before 2013 are found by prices and
names alone. CUSIP-quarters the text-era map leaves open fall back to the XML-era map.
Values are $000 by date rule, then checked per filing against our closes (``unit_fix``) and
flagged by ``scale_suspects`` and ``px_ratio`` as in the XML era.
"""

from __future__ import annotations

import functools
import gzip
import json
import logging
import re
import shutil
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.atomic import read_jsonl, write_bytes_atomic, write_gz
from veyra.ingest.storage import write_parquet_atomic
from veyra.sec.holdings13f import cusip_valid as _cusip_ok

log = logging.getLogger(__name__)

SEC_WWW = "https://www.sec.gov"
RAW = config.RAW_DIR / "sec" / "13f_text"
INDEX_DIR = RAW / "full-index"
DOCS_DIR = RAW / "filings"
MISSING_LOG = RAW / "missing.jsonl"
CLEAN = config.DATA_DIR / "clean" / "sec" / "13f_text"
STAGE_DIR = CLEAN / "stage"
LISTING_PATH = CLEAN / "listing.parquet"
SIZES_PATH = CLEAN / "filer_sizes.parquet"
HOLDINGS_PATH = CLEAN / "holdings_13f_text.parquet"
FILINGS_PATH = CLEAN / "filings_13f_text.parquet"
CUSIP_MAP_PATH = CLEAN / "cusip_map_text.parquet"
XML_FILINGS_PATH = config.DATA_DIR / "clean" / "sec" / "filings_13f.parquet"

FIRST_Q = (2004, 1)
LAST_Q = (2013, 2)
FORMS = ("13F-HR", "13F-HR/A")
SEC_RPS = 2.0  # this module's share of the SEC's 10 requests a second
TOP_FILERS = 1500  # fetched first; they hold the bulk of the value
MAX_FAIL_STREAK = 50  # consecutive failed downloads that stop a fetch


# --------------------------------------------------------------------------------------------
# Listing: EDGAR quarterly full index
# --------------------------------------------------------------------------------------------


def quarters(first: tuple[int, int] = FIRST_Q, last: tuple[int, int] = LAST_Q):
    y, q = first
    while (y, q) <= last:
        yield y, q
        y, q = (y, q + 1) if q < 4 else (y + 1, 1)


def index_path(y: int, q: int) -> Path:
    return INDEX_DIR / f"{y}QTR{q}.master.gz"


def daily_index_path(y: int, q: int) -> Path:
    return INDEX_DIR / f"{y}QTR{q}.daily-master.gz"


def _has_rows(gz_body: bytes) -> bool:
    return b"|" in gzip.decompress(gz_body).split(b"-" * 20, 1)[-1]


def download_index(client, refresh: bool = False) -> list[Path]:
    """Fetch the master index of every filing quarter in range (skipping those on disk).

    EDGAR's quarterly ``master.gz`` is empty for 2012 Q2-Q4 (header only, checked
    2026-12-10); for such a quarter the daily master indexes (``daily-index/YYYY/QTRn/
    master.YYYYMMDD.idx``) are fetched and concatenated into ``daily_index_path``."""
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    out = []
    for y, q in quarters():
        path = index_path(y, q)
        if refresh or not path.exists():
            body = client.get_bytes(f"{SEC_WWW}/Archives/edgar/full-index/{y}/QTR{q}/master.gz")
            gzip.decompress(body)  # raises on a truncated download
            write_bytes_atomic(path, body)
            log.info("13F text: index %d-Q%d (%.1f MB)", y, q, len(body) / 1e6)
        out.append(path)
        if _has_rows(path.read_bytes()):
            continue
        dpath = daily_index_path(y, q)
        if refresh or not dpath.exists():
            base = f"{SEC_WWW}/Archives/edgar/daily-index/{y}/QTR{q}/"
            items = json.loads(client.get_bytes(base + "index.json"))["directory"]["item"]
            names = sorted(
                i["name"] for i in items if re.fullmatch(r"master\.\d{8}\.idx", i["name"])
            )
            parts = [client.get_bytes(base + n) for n in names]
            write_bytes_atomic(dpath, gzip.compress(b"\n".join(parts)))
            log.info("13F text: daily index %d-Q%d (%d days)", y, q, len(names))
        out.append(dpath)
    return out


def parse_index(raw: bytes, forms: tuple[str, ...] = FORMS) -> pl.DataFrame:
    """(filer_cik, filer_name, form, filed, accession, path) of ``forms`` in a master index
    (pipe-separated: CIK|Company Name|Form Type|Date Filed|Filename)."""
    text = raw.decode("latin-1")
    rows = []
    for line in text.splitlines():
        parts = line.split("|")
        if len(parts) != 5 or parts[2] not in forms:
            continue
        cik, name, form, filed, fname = parts
        d = filed.replace("-", "")
        if not (cik.isdigit() and len(d) == 8 and d.isdigit()):
            continue
        rows.append(
            {
                "filer_cik": int(cik),
                "filer_name": name.strip(),
                "form": form,
                "filed": date(int(d[:4]), int(d[4:6]), int(d[6:])),
                "accession": Path(fname).stem,
                "path": fname.strip(),
            }
        )
    schema = {"filer_cik": pl.Int64, "filer_name": pl.String, "form": pl.String,
              "filed": pl.Date, "accession": pl.String, "path": pl.String}  # fmt: skip
    return pl.DataFrame(rows, schema=schema)


def listing(xml_filings: pl.DataFrame | None = None) -> pl.DataFrame:
    """Every 13F-HR / 13F-HR/A of the indexed quarters not in the XML data sets."""
    parts = [
        parse_index(gzip.decompress(p.read_bytes()))
        for y, q in quarters()
        for p in (index_path(y, q), daily_index_path(y, q))
        if p.exists()
    ]
    df = pl.concat(parts).unique("accession", keep="first").sort("filed", "accession")
    if xml_filings is None and XML_FILINGS_PATH.exists():
        xml_filings = pl.read_parquet(XML_FILINGS_PATH, columns=["accession"])
    if xml_filings is not None:
        df = df.join(xml_filings.select("accession"), on="accession", how="anti")
    df = df.with_columns(pl.col("filer_cik").cast(pl.Int32))
    write_parquet_atomic(df, LISTING_PATH)
    return df


def raw_path(accession: str, filed: date) -> Path:
    return DOCS_DIR / f"{filed.year}Q{(filed.month - 1) // 3 + 1}" / f"{accession}.txt.gz"


# --------------------------------------------------------------------------------------------
# Priority: filer sizes and the fetch plan
# --------------------------------------------------------------------------------------------


def xml_sizes(xml_filings: pl.DataFrame | None = None) -> pl.DataFrame:
    """(filer_cik, size): median total value, in dollars, of a filer's sound original
    13F-HR reports for periods 2013-03-31 to 2014-12-31 (its first XML quarters)."""
    f = pl.read_parquet(XML_FILINGS_PATH) if xml_filings is None else xml_filings
    return (
        f.filter(
            (pl.col("form") == "13F-HR")
            & ~pl.col("scale_suspect").fill_null(False)
            & pl.col("period").is_between(date(2013, 3, 31), date(2014, 12, 31))
            & (pl.col("value_total") > 0)
        )
        .group_by("filer_cik")
        .agg(pl.col("value_total").median().alias("size"))
        .with_columns(pl.col("filer_cik").cast(pl.Int32), pl.lit("xml").alias("size_source"))
    )


def text_sizes(lst: pl.DataFrame, staged: pl.DataFrame | None = None) -> pl.DataFrame:
    """(filer_cik, size): the reported total of each filer's latest parsed text filing, in
    dollars ($000 x 1000): the smaller of the cover total and the parsed total, so a table
    filed in dollars does not make a small filer look large."""
    f = staged_filings() if staged is None else staged
    if f.is_empty():
        return pl.DataFrame(schema={"filer_cik": pl.Int32, "size": pl.Float64,
                                    "size_source": pl.String})  # fmt: skip
    pos = pl.when(pl.col("value_parsed") > 0).then(pl.col("value_parsed"))
    cov = pl.when(pl.col("table_value_filed") > 0).then(pl.col("table_value_filed"))
    return (
        f.join(lst.select("accession", "filer_cik", "form", "filed"), on="accession")
        .filter(pl.col("form") == "13F-HR")
        .with_columns((pl.min_horizontal(pos, cov.cast(pl.Float64)) * 1000).alias("size"))
        .drop_nulls("size")
        .sort("filed")
        .group_by("filer_cik")
        .agg(pl.col("size").last())
        .with_columns(pl.col("filer_cik").cast(pl.Int32), pl.lit("text").alias("size_source"))
    )


def filer_sizes(lst: pl.DataFrame, xml_filings: pl.DataFrame | None = None,
                staged: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """(filer_cik, n_filings, last_filed, size, size_source, rank) for every filer listed:
    XML-era size if the filer continued, else the size of its latest parsed text filing,
    else null (not probed yet). Rank 1 is the largest."""
    filers = lst.group_by("filer_cik").agg(
        pl.len().alias("n_filings"), pl.col("filed").max().alias("last_filed")
    )
    sz = pl.concat([xml_sizes(xml_filings), text_sizes(lst, staged)])
    sz = sz.sort("size_source", descending=True).unique("filer_cik", keep="first")  # xml first
    out = filers.join(sz, on="filer_cik", how="left").sort(
        "size", "n_filings", descending=True, nulls_last=True
    )
    return out.with_columns(
        pl.when(pl.col("size").is_not_null())
        .then(pl.int_range(1, pl.len() + 1))
        .alias("rank")
        .cast(pl.Int32)
    )


def plan(lst: pl.DataFrame, sizes: pl.DataFrame, top: int = TOP_FILERS) -> pl.DataFrame:
    """The fetch queue, in order (``step``):

    1. probes: the latest original 13F-HR of every filer with no size yet (filers that
       stopped before the XML era), those with most filings first;
    2. every filing of the ``top`` largest filers, largest filer first, oldest filing first;
    3. every filing of the other sized filers, by size;
    4. the rest (filers whose probe gave no size)."""
    s = sizes.select("filer_cik", "rank", "n_filings")
    q = lst.join(s, on="filer_cik", how="left")
    unsized = q.filter(pl.col("rank").is_null())
    probes = (
        unsized.filter(pl.col("form") == "13F-HR")
        .sort("filed")
        .group_by("filer_cik")
        .agg(pl.all().last())
        .sort("n_filings", "filer_cik", descending=[True, False])
        .with_columns(pl.lit(1).alias("step"))
    )
    ranked = q.filter(pl.col("rank").is_not_null()).with_columns(
        pl.when(pl.col("rank") <= top).then(2).otherwise(3).alias("step")
    )
    rest = unsized.join(probes, on="accession", how="anti").with_columns(pl.lit(4).alias("step"))
    out = pl.concat(
        [
            probes.select(q.columns + ["step"]),
            ranked.sort("rank", "filed", "accession").select(q.columns + ["step"]),
            rest.sort("n_filings", "filer_cik", "filed", descending=[True, False, False]).select(
                q.columns + ["step"]
            ),
        ]
    )
    return out.with_columns(pl.col("step").cast(pl.Int8))


# --------------------------------------------------------------------------------------------
# Fetching complete submissions
# --------------------------------------------------------------------------------------------


def _missing() -> set[str]:
    return {r["accession"] for r in read_jsonl(MISSING_LOG)}


def fetch(
    queue: pl.DataFrame,
    max_minutes: float | None = None,
    max_items: int | None = None,
    client=None,
    workers: int = 4,
) -> dict:
    """Download the complete submission of every queued filing not on disk, in queue order,
    until ``max_minutes`` or ``max_items``. Threads share one rate-limited ``SecClient``."""
    import httpx

    from veyra.sec.client import NotFound, SecClient, SecError

    missing = _missing()
    todo = [
        r
        for r in queue.select("accession", "filed", "path").iter_rows(named=True)
        if r["accession"] not in missing and not raw_path(r["accession"], r["filed"]).exists()
    ]
    if max_items is not None:
        todo = todo[:max_items]
    log.info("13F text: %d filings to fetch (%d queued)", len(todo), queue.height)
    deadline = None if max_minutes is None else time.monotonic() + max_minutes * 60
    lock = threading.Lock()
    stats = {"fetched": 0, "missing": 0, "failed": 0, "bytes": 0, "stopped": False}
    streak = [0]  # consecutive failures: EDGAR down or refusing us -> stop
    own = client is None
    client = SecClient(max_rps=SEC_RPS) if own else client
    t0 = time.monotonic()

    def one(r: dict) -> None:
        if (deadline is not None and time.monotonic() > deadline) or streak[0] >= MAX_FAIL_STREAK:
            stats["stopped"] = True
            return
        path = raw_path(r["accession"], r["filed"])
        try:
            body = client.get_bytes(f"{SEC_WWW}/Archives/{r['path']}")
        except NotFound:
            with lock, MISSING_LOG.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"accession": r["accession"], "path": r["path"]}) + "\n")
                stats["missing"] += 1
            return
        except (SecError, httpx.TransportError, httpx.TimeoutException) as e:
            # the client already retried: skip, the next run asks again
            log.warning("13F text: %s failed: %s", r["accession"], e)
            with lock:
                stats["failed"] += 1
                streak[0] += 1
            return
        write_gz(path, body)
        with lock:
            streak[0] = 0
            stats["fetched"] += 1
            stats["bytes"] += len(body)
            if stats["fetched"] % 500 == 0:
                rate = stats["fetched"] / (time.monotonic() - t0)
                log.info("13F text: %d fetched (%.2f/s, %.0f MB)", stats["fetched"], rate,
                         stats["bytes"] / 1e6)  # fmt: skip

    try:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            list(ex.map(one, todo))
    finally:
        if own:
            client.close()
    stats["left"] = len(todo) - stats["fetched"] - stats["missing"]
    log.info("13F text: fetch done %s", stats)
    return stats


# --------------------------------------------------------------------------------------------
# Parsing one complete submission
# --------------------------------------------------------------------------------------------

PARSER_VERSION = 4

_DOC_RE = re.compile(r"<DOCUMENT>(.*?)(?:</DOCUMENT>|\Z)", re.S | re.I)
_TYPE_RE = re.compile(r"<TYPE>([^\r\n<]*)", re.I)
_TEXT_RE = re.compile(r"<TEXT>(.*?)(?:</TEXT>|\Z)", re.S | re.I)
_SGML_RE = re.compile(r"</?(?:S|C|CAPTION|TABLE|PAGE|FN|F\d+|PRE)>", re.I)
_TAG_RE = re.compile(r"<[^>]{0,2000}>", re.S)
_HTML_RE = re.compile(r"<(?:td|tr|th)\b", re.I)
_SKIP_TYPES = ("GRAPHIC", "ZIP", "PDF", "EXCEL", "XML", "JPG", "GIF")

# a contiguous 9-character CUSIP, or one written 6-2-1 / 6-3 with spaces or dashes
_CUSIP9 = re.compile(r"(?<![0-9A-Z])([0-9A-Z]{9})(?![0-9A-Z])")
_CUSIP_SPACED = re.compile(r"(?<![0-9A-Z])([0-9A-Z]{6})[ -]([0-9A-Z]{2})[ -]?([0-9])(?![0-9A-Z])")
_NUM = re.compile(r"^\(?\$?(-?\d{1,3}(?:,\d{3})+|-?\d+)(\.\d+)?\)?$")
_NUM_SH = re.compile(r"^\$?(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(SH|PRN)$")
# Larger than any share count or position value (in dollars or thousands) a 13F can hold.
MAX_NUMBER = 1e13
_DISCRETION = {
    "SOLE": "SOLE", "SHARED": "OTR", "SHR": "OTR", "OTHER": "OTR", "OTR": "OTR", "DEFINED": "DFND",
    "DFND": "DFND", "DEF": "DFND", "SH-DEF": "DFND", "SHR-DEF": "DFND", "SHARED-DEFINED": "DFND",
    "SHD": "DFND", "SHARED-OTHER": "OTR", "SH-OTHER": "OTR", "DSCRETN": None,
}  # fmt: skip
_CHECK = r"[\[\(|]\s*[XxVv✓√☒■\*]\s*[\]\)|]"


@functools.lru_cache(maxsize=1 << 16)
def cusip_valid(c: str) -> bool:
    """A 9-character CUSIP with a valid check digit and at least 5 digits (words and codes
    in the text that happen to check out are rare once letters are limited)."""
    return sum(ch.isdigit() for ch in c) >= 5 and c[8].isdigit() and _cusip_ok(c)


def _number(tok: str) -> float | None:
    if tok.isdigit():
        return float(tok)
    m = _NUM.match(tok)
    if not m:
        return None
    return float((m[1] + (m[2] or "")).replace(",", ""))


def find_cusip(line: str, cells: list[str] | None = None) -> tuple[str, int, int] | None:
    """(cusip, start, end) of the valid CUSIP of an upper-case line: the first one directly
    followed by a number (the value column), else the first one (names can hold CUSIPs or
    ISINs that check out: "SEE CUSIP 060505104", "ISIN#CA8627031..."). In an HTML row
    (``cells``) a cell of 5-8 digits / letters left-padded with zeros also counts (a
    spreadsheet that dropped the leading zeros), if the padded CUSIP validates."""
    hits = [(m.start(), m.end(), m[1]) for m in _CUSIP9.finditer(line) if cusip_valid(m[1])]
    if len(hits) == 1:
        nxt = _tokens(line[hits[0][1] :])[:1]
        if nxt and (_number(nxt[0]) is not None or _NUM_SH.match(nxt[0])):
            return hits[0][2], hits[0][0], hits[0][1]
    for m in _CUSIP_SPACED.finditer(line):
        c = m[1] + m[2] + m[3]
        if cusip_valid(c):
            hits.append((m.start(), m.end(), c))
    if hits:
        hits.sort()
        for a, b, c in hits:
            nxt = _tokens(line[b:])[:1]
            if nxt and (_number(nxt[0]) is not None or _NUM_SH.match(nxt[0])):
                return c, a, b
        a, b, c = hits[0]
        return c, a, b
    if cells:
        pos = 0
        for cell in cells:
            start = line.find(cell, pos)
            pos = max(pos, start + len(cell)) if start >= 0 else pos
            c = re.sub(r"[ -]", "", cell)
            if 5 <= len(c) <= 8 and c.isalnum() and sum(ch.isdigit() for ch in c) >= 4:
                z = c.zfill(9)
                if cusip_valid(z) and start >= 0:
                    return z, start, start + len(cell)
    return None


def _tokens(s: str) -> list[str]:
    return s.replace("|", " ").replace("$", " ").replace('"', " ").split()


def _row_fields(tokens: list[str]) -> dict | None:
    """Value, shares, SH/PRN, PUT/CALL, discretion and votes from the tokens after a CUSIP:
    the first two numbers are value and shares (Form 13F column order).

    In fixed-width tables a wide value can run into the share count ("185921725426941SH":
    value 1859217, shares 25426941). When a single number precedes SH/PRN, it is split
    where its digits end with the voting columns' total (sole + shared + none, which
    restate the share count); without that evidence the row is dropped."""
    nums: list[tuple[float, float]] = []
    sh_prn = put_call = discretion = None
    disc_at = sh_at = None
    for i, t in enumerate(tokens):
        m = _NUM_SH.match(t)
        if m:
            nums.append((i, float(m[1].replace(",", ""))))
            if sh_prn is None:
                sh_prn, sh_at = m[2], i + 0.5
            continue
        v = _number(t)
        if v is not None:
            nums.append((i, v))
            continue
        u = t.strip(".,;:")
        if not nums:
            continue
        if u in ("SH", "SHS", "SHARES", "PRN") and sh_prn is None:
            sh_prn, sh_at = ("PRN" if u == "PRN" else "SH"), i
        elif u in ("PUT", "PUTS", "CALL", "CALLS") and put_call is None:
            put_call = "PUT" if u.startswith("PUT") else "CALL"
        elif u in _DISCRETION and discretion is None:
            discretion, disc_at = _DISCRETION[u], i
    if not nums:
        return None
    votes = [v for i, v in nums if disc_at is not None and i > disc_at]
    before = [v for i, v in nums if sh_at is not None and i < sh_at]
    if sh_at is not None and len(before) == 1:
        g, tot = before[0], sum(votes[-3:])
        gs, ts = f"{g:.0f}", f"{tot:.0f}"
        if not (len(votes) >= 3 and g.is_integer() and tot > 0 and len(gs) > len(ts)
                and gs.endswith(ts)):  # fmt: skip
            return None
        n1, n2 = float(gs[: -len(ts)]), tot
    elif len(nums) < 2:
        return None
    else:
        n1, n2 = nums[0][1], nums[1][1]
    if max(abs(n1), abs(n2), *(abs(v) for v in votes[-3:])) > MAX_NUMBER:
        return None  # digits of several columns run together: no real position is this big
    out = {
        "n1": n1, "n2": n2, "sh_prn": sh_prn, "put_call": put_call,
        "discretion": discretion, "vote_sole": None, "vote_shared": None, "vote_none": None,
    }  # fmt: skip
    if len(votes) >= 3:
        out["vote_sole"], out["vote_shared"], out["vote_none"] = (int(v) for v in votes[-3:])
    return out


_TITLE_TAIL = re.compile(
    r"\s+((?:COM|COMMON|CL\s+[A-Z]|CLASS\s+[A-Z]|SHS|ORD|SH\s+BEN\s+INT|UNITS?|SPONSORED\s+ADR|"
    r"SPON\s+ADR|ADR|ADS|NOTE|NOTES|PFD|CALL|PUT|DBCV|SDCV|BOND)\b.*)$"
)


def _issuer_title(pre: str, html: bool) -> tuple[str | None, str | None]:
    parts = [p.strip() for p in (pre.split("|") if html else re.split(r"\s{2,}|\t", pre))]
    parts = [p for p in parts if p]
    if not parts:
        return None, None
    if len(parts) >= 2:
        return parts[0], " ".join(parts[1:])
    m = _TITLE_TAIL.search(parts[0])
    if m and m.start() > 0:
        return parts[0][: m.start()].strip(), m[1].strip()
    return parts[0], None


_ROWLIKE = re.compile(r"\b(SH|SHS|PRN)\b|\d(SH|PRN)\b")
_SHORT = re.compile(r"(?<![0-9A-Z,.])([0-9A-Z]{5,8})(?![0-9A-Z,.])")
_OPT9 = re.compile(r"(?<![0-9A-Z])([0-9A-Z]{9})(?![0-9A-Z])")


_DISC_WORD = re.compile(r"\b(SOLE|DEFINED|SHARED|OTHER|DFND|OTR|SH-DEF)\b")


def _rowlike(text: str) -> bool:
    """Two numbers and an SH/PRN or investment-discretion word."""
    return bool(_ROWLIKE.search(text) or _DISC_WORD.search(text)) and (
        sum(_number(t) is not None for t in _tokens(text)) >= 2
    )


def _starts_numeric(text: str) -> bool:
    toks = _tokens(text)
    return bool(toks) and (_number(toks[0]) is not None or bool(_NUM_SH.match(toks[0])))


def _complete(tok: str, mode: str) -> str | None:
    """A short CUSIP made whole: leading zeros restored (``zfill``), or, for 8 characters,
    the check digit appended (``append``; zero-padding as fallback)."""
    from veyra.sec.holdings13f import cusip_check_digit

    if sum(ch.isdigit() for ch in tok) < 4:
        return None
    z = tok.zfill(9)
    if mode == "append" and len(tok) == 8:
        d = cusip_check_digit(tok)
        if d is not None and cusip_valid(tok + d):
            return tok + d
    return z if cusip_valid(z) else None


def _short_cusips(lines, found) -> dict[int, tuple[str, int, int]]:
    """CUSIPs filed short (leading zeros dropped, or no check digit) where a filing does it
    systematically: among row-like lines with no valid CUSIP, the first 5-8 character token
    followed by value and shares, at one column (text: character position; HTML: cell
    index) for at least 3 lines and half of such lines.

    Any 8 characters can be given a check digit, and about one in ten zero-padded tokens
    checks out by chance, so the mode is set per column: zero-padding if it validates
    most tokens there, else appending the check digit to 8-character tokens."""
    cand: dict[int, tuple[str, int, int, tuple]] = {}
    named: set[int] = set()  # lines with text before the numbers: they vote on the column
    for i, ((text, cells), hit) in enumerate(zip(lines, found, strict=True)):
        if hit is not None or not _rowlike(text):
            continue
        if not _starts_numeric(text):
            named.add(i)
        for m in _SHORT.finditer(text):
            if _row_fields(_tokens(text[m.end() :])) is None:
                break
            if _complete(m[1], "append") is None:
                continue
            key = ("cell", text[: m.start()].count("|")) if cells else ("col", m.start())
            cand[i] = (m[1], m.start(), m.end(), key)
            break
    counts: dict[tuple, int] = {}
    for i, (*_, key) in cand.items():
        if i in named:
            counts[key] = counts.get(key, 0) + 1
    if not counts:
        return {}
    best, n = max(counts.items(), key=lambda kv: kv[1])
    if n < 3 or n < 0.5 * len(named):
        return {}
    toks = [c for c, _, _, key in cand.values() if key == best]
    zfill_ok = sum(cusip_valid(c.zfill(9)) for c in toks) / len(toks)
    mode = "zfill" if zfill_ok >= 0.6 else "append"
    out = {}
    for i, (tok, a, b, key) in cand.items():
        c = _complete(tok, mode) if key == best else None
        if c is not None:
            out[i] = (c, a, b)
    return out


def _option_cusip(text: str) -> tuple[str, int, int] | None:
    """An option row's CUSIP as filed when its check digit fails (filers make up option
    CUSIPs, e.g. issue codes 9xx): only on lines that say PUT or CALL."""
    if not re.search(r"\b(PUTS?|CALLS?)\b", text):
        return None
    for m in _OPT9.finditer(text):
        if sum(ch.isdigit() for ch in m[1]) >= 6 and _row_fields(_tokens(text[m.end() :])):
            return m[1], m.start(), m.end()
    return None


def parse_lines(lines: list[tuple[str, list[str] | None]]) -> tuple[list[dict], int]:
    """Holding rows of a list of lines (upper-case text; ``cells`` for HTML rows), and the
    number of row-like lines (two numbers and SH/PRN) left without a CUSIP.

    Rows whose numbers wrapped onto the next lines are joined; a line that starts with
    the numbers (no name, no CUSIP) right after a row is another row of the same security
    (filers list one line per discretion or manager under the name). ``cusip_checked`` is
    False for option rows whose made-up CUSIP fails the check digit."""
    rows: list[dict] = []
    found: list = [find_cusip(t, c) for t, c in lines]
    checked = [h is not None for h in found]
    for i, h in _short_cusips(lines, found).items():
        found[i], checked[i] = h, True
    for i, (text, _) in enumerate(lines):
        if found[i] is None:
            found[i] = _option_cusip(text)
    used = [False] * len(lines)
    last: dict | None = None
    gap = 0
    for i, (text, cells) in enumerate(lines):
        if used[i]:
            continue
        hit = found[i]
        if hit is None:
            if last is not None and gap <= 1 and _rowlike(text) and _starts_numeric(text):
                f = _row_fields(_tokens(text))
                if f is not None:
                    rows.append({**last, **f})
                    gap = 0
                    continue
            gap += 1 if text.strip(" |-=_") else 0
            continue
        cusip, a, b = hit
        toks = _tokens(text[b:])
        f = _row_fields(toks)
        j = i + 1
        while f is None and j < len(lines) and j <= i + 3 and found[j] is None:
            toks += _tokens(lines[j][0])
            used[j] = True
            f = _row_fields(toks)
            j += 1
        if f is None:
            for k in range(i + 1, j):
                used[k] = False
            continue
        issuer, title = _issuer_title(text[:a], cells is not None)
        if issuer is None and last is not None and last["cusip"] == cusip:
            issuer, title = last["issuer"], last["title"]
        elif issuer is None and i > 0 and found[i - 1] is None:
            prev = lines[i - 1][0].strip(" |-=")
            if prev and not re.search(r"\d{3}", prev):
                issuer, title = _issuer_title(prev, lines[i - 1][1] is not None)
        last = {"cusip": cusip, "issuer": issuer, "title": title, "cusip_checked": checked[i]}
        rows.append({**last, **f})
        gap = 0
    orphans = sum(
        1
        for i, (t, _) in enumerate(lines)
        if found[i] is None and not used[i] and _rowlike(t) and not _starts_numeric(t)
    )
    return rows, orphans


def _html_lines(html: str) -> tuple[list[tuple[str, list[str] | None]], str]:
    """(table rows as lines with cells, the text outside tables) of an HTML document."""
    from selectolax.lexbor import LexborHTMLParser

    tree = LexborHTMLParser(html)
    lines: list[tuple[str, list[str] | None]] = []
    for tr in tree.css("tr"):
        if tr.css_first("table") is not None:
            continue
        cells = [
            " ".join(c.text(separator=" ").replace("\xa0", " ").split()).upper()
            for c in tr.css("td, th")
        ]
        cells = [c for c in cells if c]
        if cells:
            lines.append((" | ".join(cells), cells))
    outside = re.sub(r"<table\b.*?</table>", "\n", html, flags=re.S | re.I)
    return lines, _html_text(outside)


def _html_text(html: str) -> str:
    import html as html_mod

    s = re.sub(r"<br\s*/?>|</p>|</div>|</tr>|</h\d>|</li>", "\n", html, flags=re.I)
    s = html_mod.unescape(_TAG_RE.sub(" ", s)).replace("\xa0", " ")
    return s


def _text_lines(text: str) -> list[tuple[str, list[str] | None]]:
    return [(ln, None) for ln in _SGML_RE.sub(" ", text).upper().splitlines()]


def _cover(text: str) -> dict:
    """Cover and summary page fields from a document's text (upper case)."""
    t = re.sub(r"[ \t]+", " ", text)
    # unit annotations hold digits: "(x$1000)", "(in 000's)", "($000)" -> "(THOUSANDS)"
    t = re.sub(r"\(\s*(?:X|IN)?\s*\$?\s*1?,?000'?S?\s*\)|X\s*\$\s*1,?000", " (THOUSANDS) ", t)
    out: dict = {}
    m = re.search(
        r"VALUE\s+TOTAL((?:(?!LIST\s+OF|MANAGERS|ENTRY)[^0-9$]){0,120}?)\$?\s*(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(.{0,80})",
        t,
        re.S,
    )
    if m:
        out["table_value_filed"] = round(float(m[2].replace(",", "") + (m[3] or "")))
        around = m[1] + " " + m[4]
        out["cover_unit"] = "thousands" if re.search(r"THOUSAND|000'?S|IN 000", around) else None
    m = re.search(
        r"ENTRY\s+TOTAL(?:(?!LIST\s+OF|MANAGERS|VALUE)[^0-9]){0,120}?(\d{1,3}(?:,\d{3})+|\d+)",
        t,
        re.S,
    )
    if m:
        out["table_entries"] = int(m[1].replace(",", ""))
    m = re.search(r"OTHER\s+INCLUDED\s+MANAGERS\s*[:\-|]?[^0-9A-Z]{0,40}(\d+|NONE)", t)
    if m:
        out["n_other_managers"] = 0 if m[1] == "NONE" else int(m[1])
    m = re.search(r"AMENDMENT\s+(?:NUMBER|NO\.?)\s*[:\-|]?\s*(\d+)", t)
    if m:
        out["amendment_no"] = int(m[1])
    if re.search(_CHECK + r"[\s|]*IS\s+A\s+RESTATEMENT", t):
        out["amendment_type"] = "RESTATEMENT"
    elif re.search(_CHECK + r"[\s|]*ADDS\s+NEW\s+HOLDINGS", t):
        out["amendment_type"] = "NEW HOLDINGS"
    for kind in ("HOLDINGS REPORT", "NOTICE", "COMBINATION REPORT"):
        if re.search(_CHECK + r"[\s|]*(?:FORM\s+)?13F\s+" + kind, t):
            out["report_type"] = "13F " + kind
            break
    d = _cover_period(t)
    if d is not None:
        out["period_cover"] = d
    return out


_MONTHS = {m: i for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}  # fmt: skip


def _cover_period(t: str) -> date | None:
    """The cover page's "Report for the Calendar Year or Quarter Ended:" date."""
    m = re.search(
        r"(?:QUARTER|YEAR)\s+ENDED\s*[:\-|]?\s*[\s|]*"
        r"(?:([A-Z]{3})[A-Z]*\.?\s+(\d{1,2}),?\s+(\d{4})|(\d{1,2})[/-](\d{1,2})[/-](\d{2,4}))",
        t[:20000],
    )
    if not m:
        return None
    try:
        if m[1]:
            if m[1] not in _MONTHS:
                return None
            y, mo, d = int(m[3]), _MONTHS[m[1]], int(m[2])
        else:
            y, mo, d = int(m[6]), int(m[4]), int(m[5])
            y += 2000 if y < 100 else 0
        return date(y, mo, d)
    except ValueError:
        return None


def _header(raw: str) -> dict:
    h = raw[: raw.find("</SEC-HEADER>")] if "</SEC-HEADER>" in raw else raw[:5000]

    def get(pat: str) -> str | None:
        m = re.search(pat, h)
        return m[1].strip() if m else None

    acc = get(r"<ACCEPTANCE-DATETIME>\s*(\d{14})")
    per = get(r"CONFORMED PERIOD OF REPORT:\s*(\d{8})")
    filed = get(r"FILED AS OF DATE:\s*(\d{8})")
    return {
        "accepted_et": datetime.strptime(acc, "%Y%m%d%H%M%S") if acc else None,
        "period": datetime.strptime(per, "%Y%m%d").date() if per else None,
        "filed_hdr": datetime.strptime(filed, "%Y%m%d").date() if filed else None,
        "form_hdr": get(r"CONFORMED SUBMISSION TYPE:\s*([^\r\n]+)"),
        "filer_name": get(r"COMPANY CONFORMED NAME:\s*([^\r\n]+)"),
        "file_number": get(r"SEC FILE NUMBER:\s*([^\r\n]+)"),
    }


def _close(a: float, c: float) -> float:
    """|log| distance of a parsed total from a cover total, allowing a $000 / $ mix-up."""
    import math

    if a <= 0 or c <= 0:
        return math.inf
    return min(abs(math.log(a * k / c)) for k in (1.0, 1e3, 1e-3))


def parse_submission(raw: str) -> tuple[dict, list[dict]]:
    """(filing record, holding rows) of one complete submission text."""
    head = _header(raw)
    pseudo: list[list[dict]] = []
    cover: dict = {}
    formats = set()
    orphans = 0
    n_docs = 0
    for d in _DOC_RE.findall(raw):
        typ = (_TYPE_RE.search(d)[1] if _TYPE_RE.search(d) else "").strip().upper()
        m = _TEXT_RE.search(d)
        body = m[1] if m else d
        if any(typ.startswith(s) for s in _SKIP_TYPES) or re.match(r"\s*begin \d{3} ", body):
            continue
        if "<PDF>" in body[:200].upper():
            continue
        n_docs += 1
        if _HTML_RE.search(body):
            formats.add("html")
            tlines, outside = _html_lines(body)
            olines = _text_lines(outside)
            text_all = outside.upper() + "\n" + "\n".join(t for t, _ in tlines)
            groups = [tlines, olines]
        else:
            formats.add("text")
            olines = _text_lines(body)
            text_all = "\n".join(t for t, _ in olines)
            groups = [olines]
        for k, v in _cover(text_all).items():
            cover.setdefault(k, v)
        for g in groups:
            rows, orph = parse_lines(g)
            orphans += orph
            if rows:
                pseudo.append(rows)
    # a table carried twice (text and HTML copies, or a <pre> copy) is counted once
    pseudo.sort(key=len, reverse=True)
    kept: list[dict] = []
    seen: dict[tuple, int] = {}
    for rows in pseudo:
        sig = [(r["cusip"], r["n1"], r["n2"]) for r in rows]
        avail = dict(seen)
        hit = 0
        for s in sig:
            if avail.get(s, 0) > 0:
                avail[s] -= 1
                hit += 1
        if kept and hit >= 0.5 * len(sig):
            continue
        kept += rows
        for s in sig:
            seen[s] = seen.get(s, 0) + 1
    total = cover.get("table_value_filed")
    s1 = sum(r["n1"] for r in kept)
    s2 = sum(r["n2"] for r in kept)
    swapped = bool(total and kept and _close(s1, total) > 0.02 and _close(s2, total) <= 0.02)
    out_rows = []
    for r in kept:
        v, s = (r["n2"], r["n1"]) if swapped else (r["n1"], r["n2"])
        out_rows.append(
            {
                "cusip": r["cusip"], "cusip_checked": r["cusip_checked"],
                "issuer": r["issuer"], "title": r["title"], "value_filed": v, "shares": round(s), "sh_prn": r["sh_prn"] or "SH",
                "put_call": r["put_call"], "discretion": r["discretion"],
                "vote_sole": r["vote_sole"], "vote_shared": r["vote_shared"],
                "vote_none": r["vote_none"],
            }
        )  # fmt: skip
    value_parsed = sum(r["value_filed"] for r in out_rows)
    rec = {
        **head,
        **cover,
        "n_docs": n_docs,
        "doc_format": "+".join(sorted(formats)) or None,
        "rows_parsed": len(out_rows),
        "rows_orphan": orphans,
        "value_parsed": value_parsed,
        "swapped": swapped,
        "parse_ratio": value_parsed / total if total else None,
        "parser_version": PARSER_VERSION,
    }
    return rec, out_rows


# --------------------------------------------------------------------------------------------
# Staging: parse fetched submissions into chunks
# --------------------------------------------------------------------------------------------

FILING_SCHEMA = {
    "accession": pl.String, "accepted_et": pl.Datetime("us"), "period": pl.Date,
    "filed_hdr": pl.Date, "form_hdr": pl.String, "filer_name": pl.String,
    "file_number": pl.String, "table_value_filed": pl.Int64, "cover_unit": pl.String,
    "table_entries": pl.Int64, "n_other_managers": pl.Int64, "amendment_no": pl.Int64,
    "amendment_type": pl.String, "report_type": pl.String, "n_docs": pl.Int32,
    "doc_format": pl.String, "rows_parsed": pl.Int32, "rows_orphan": pl.Int32,
    "value_parsed": pl.Float64, "swapped": pl.Boolean, "parse_ratio": pl.Float64,
    "parser_version": pl.Int32, "error": pl.String, "period_cover": pl.Date,
}  # fmt: skip
ROW_SCHEMA = {
    "accession": pl.String, "cusip": pl.String, "cusip_checked": pl.Boolean,
    "issuer": pl.String, "title": pl.String, "value_filed": pl.Float64, "shares": pl.Int64, "sh_prn": pl.String, "put_call": pl.String,
    "discretion": pl.String, "vote_sole": pl.Int64, "vote_shared": pl.Int64,
    "vote_none": pl.Int64,
}  # fmt: skip


def parse_file(path: str) -> tuple[dict, list[dict]]:
    """Parse one stored submission; a failure becomes a record with ``error``."""
    acc = Path(path).name.removesuffix(".txt.gz")
    try:
        with gzip.open(path, "rb") as fh:
            raw = fh.read().decode("latin-1")
        rec, rows = parse_submission(raw)
    except Exception as e:  # noqa: BLE001 - one bad filing must not stop the batch
        return {"accession": acc, "parser_version": PARSER_VERSION, "error": repr(e)[:300]}, []
    rec["accession"] = acc
    for r in rows:
        r["accession"] = acc
    return rec, rows


def _parse_batch(paths: list[str]) -> tuple[list[dict], list[dict]]:
    recs, rows = [], []
    for p in paths:
        r, rr = parse_file(p)
        recs.append(r)
        rows += rr
    return recs, rows


def staged_filings() -> pl.DataFrame:
    """Every staged filing record (one per parsed submission, latest parse)."""
    parts = sorted(STAGE_DIR.glob("*.filings.parquet"))
    if not parts:
        return pl.DataFrame(schema=FILING_SCHEMA)
    return pl.concat([pl.read_parquet(p) for p in parts], how="diagonal_relaxed")


def staged_rows() -> pl.LazyFrame:
    return pl.scan_parquet(sorted(STAGE_DIR.glob("*.rows.parquet")))


def stage(refresh: bool = False, workers: int = 6, chunk: int = 500) -> dict:
    """Parse every fetched submission not staged yet (all if ``refresh`` or the parser
    version changed) into ``STAGE_DIR`` chunks of ``chunk`` filings."""
    from concurrent.futures import ProcessPoolExecutor

    STAGE_DIR.mkdir(parents=True, exist_ok=True)
    done = staged_filings()
    if refresh or (done.height and done["parser_version"].min() < PARSER_VERSION):
        for p in STAGE_DIR.glob("*.parquet"):
            p.unlink()
        done = staged_filings()
    have = set(done["accession"].to_list())
    paths = sorted(
        str(p) for p in DOCS_DIR.glob("*/*.txt.gz") if p.name.removesuffix(".txt.gz") not in have
    )
    log.info("13F text: %d submissions to parse (%d staged)", len(paths), len(have))
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S")
    n = 0
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for k in range(0, len(paths), chunk):
            part = paths[k : k + chunk]
            batches = [part[i : i + 50] for i in range(0, len(part), 50)]
            recs, rows = [], []
            for r, rr in ex.map(_parse_batch, batches):
                recs += r
                rows += rr
            name = f"{stamp}-{k // chunk:04d}"
            write_parquet_atomic(
                pl.DataFrame(rows, schema=ROW_SCHEMA, orient="row") if rows
                else pl.DataFrame(schema=ROW_SCHEMA),
                STAGE_DIR / f"{name}.rows.parquet",
            )  # fmt: skip
            # filings last: a chunk counts as staged only once its rows are on disk
            write_parquet_atomic(
                pl.DataFrame(recs, schema=FILING_SCHEMA), STAGE_DIR / f"{name}.filings.parquet"
            )
            n += len(recs)
            log.info("13F text: staged %d / %d", n, len(paths))
    return {"parsed": n, "staged": len(have) + n}


# --------------------------------------------------------------------------------------------
# Filings: one record per submission, with point-in-time dates
# --------------------------------------------------------------------------------------------

AMEND_RESTATE_SHARE = 0.5  # an untyped amendment with this share of the original's rows restates


def first_session_on_or_after(d: pl.Expr, sess: pl.Series) -> pl.Expr:
    """The first session on or after a date (null past the last session we have)."""
    s = sess.sort()
    return d.map_batches(
        lambda x: pl.Series(
            [
                None if v is None or i >= len(s) else s[i]
                for v, i in zip(x, s.search_sorted(x, side="left"), strict=True)
            ],
            dtype=pl.Date,
        ),
        return_dtype=pl.Date,
    )


def _qe_back(col: str) -> pl.Expr:
    """The calendar quarter end on or before a date."""
    d = pl.col(col)
    q = pl.date(d.dt.year(), (d.dt.month() - 1) // 3 * 3 + 1, 1)  # first day of its quarter
    return (
        pl.when(d == q.dt.offset_by("3mo").dt.offset_by("-1d"))
        .then(d)
        .otherwise(q.dt.offset_by("-1d"))
    )


def report_periods(f: pl.DataFrame) -> pl.DataFrame:
    """``period``: the quarter the report is for, always a calendar quarter end before the
    filing date. The header's CONFORMED PERIOD OF REPORT is used when it is such a date;
    some filers typed the signing or filing date there instead (2005-02-14 for the
    2004-12-31 report), which rolled forward to a quarter end would date the holdings
    after they were public. Then the cover page's "Quarter Ended" date, then the quarter
    end on or before the header date, then the last quarter end before the filing date;
    ``period_filed`` keeps the header value and ``period_source`` says which was used."""
    from veyra.sec.holdings13f import is_quarter_end

    f = f.with_columns(pl.col("period").alias("period_filed"))
    ok = lambda c: is_quarter_end(c) & (pl.col(c) < pl.col("filed"))  # noqa: E731
    f = f.with_columns(
        _qe_back("period_cover").alias("_cq"),
        _qe_back("period").alias("_hq"),
        (pl.col("filed") - pl.duration(days=1)).alias("_fd"),
    ).with_columns(_qe_back("_fd").alias("_fq"))
    order = [("period", "header"), ("_cq", "cover"), ("_hq", "header_rolled_back"),
             ("_fq", "before_filing")]  # fmt: skip
    per = pl.when(ok(order[0][0])).then(pl.col(order[0][0]))
    src = pl.when(ok(order[0][0])).then(pl.lit(order[0][1]))
    for c, name in order[1:]:
        per = per.when(ok(c)).then(pl.col(c))
        src = src.when(ok(c)).then(pl.lit(name))
    return f.with_columns(per.alias("period"), src.alias("period_source")).drop(
        "_cq", "_hq", "_fd", "_fq"
    )


def known_dates(f: pl.DataFrame, sess: pl.Series) -> pl.DataFrame:
    """``accepted`` (UTC) from the header's ACCEPTANCE-DATETIME (EDGAR's clock is Eastern
    time) and ``known``: ``filings.known_from`` (same day before 15:30 ET, else the next
    day) rolled to the first session on or after it, and never before the first session on
    or after the EDGAR filing date. EDGAR dates a filing accepted after 17:30 to its next
    business day and is closed on federal holidays when the NYSE trades (Veterans Day,
    Columbus Day): a filing accepted on such an evening counts from its filing date.
    Without an acceptance time, the first session after the filing date (XML-era rule)."""
    from veyra.sec.filings import known_from
    from veyra.sec.holdings13f import known_after

    f = f.with_columns(
        pl.col("accepted_et")
        .dt.replace_time_zone("America/New_York", ambiguous="earliest", non_existent="null")
        .dt.convert_time_zone("UTC")
        .alias("accepted")
    )
    by_acc = first_session_on_or_after(known_from(pl.col("accepted")), sess)
    by_filed = first_session_on_or_after(pl.col("filed"), sess)
    return f.with_columns(
        pl.when(pl.col("accepted").is_not_null())
        .then(pl.max_horizontal(by_acc, by_filed))
        .otherwise(known_after(pl.col("filed"), sess))
        .alias("known"),
        pl.when(pl.col("accepted").is_not_null())
        .then(pl.lit("acceptance"))
        .otherwise(pl.lit("filing_date"))
        .alias("known_source"),
    )


def infer_amendment_types(f: pl.DataFrame) -> pl.DataFrame:
    """``amendment_type`` of 13F-HR/A filings whose cover page checks neither box: a
    RESTATEMENT if it has at least ``AMEND_RESTATE_SHARE`` of the rows of the filer's
    latest original for the period known before it (or there is none), else NEW HOLDINGS.
    Uses only filings known before the amendment, so the type is point in time."""
    is_a = pl.col("form").str.ends_with("/A")
    f = f.with_columns(
        pl.when(is_a).then(pl.col("amendment_type")).alias("amendment_type"),
    ).with_columns(
        pl.when(is_a & pl.col("amendment_type").is_not_null())
        .then(pl.lit("cover"))
        .when(is_a)
        .then(pl.lit("inferred"))
        .alias("amendment_type_source")
    )
    orig = f.filter(pl.col("form") == "13F-HR").select(
        "filer_cik", "period", pl.col("known").alias("o_known"),
        pl.col("rows_parsed").alias("o_rows"),
    )  # fmt: skip
    todo = f.filter(is_a & pl.col("amendment_type").is_null()).select(
        "accession", "filer_cik", "period", "known", "rows_parsed"
    )
    ref = (
        todo.join(orig, on=["filer_cik", "period"], how="left")
        .filter(pl.col("o_known").is_null() | (pl.col("o_known") <= pl.col("known")))
        .sort("o_known", nulls_last=False)
        .group_by("accession")
        .agg(pl.col("o_rows").last(), pl.col("rows_parsed").first())
        .with_columns(
            pl.when(
                pl.col("o_rows").is_null()
                | (pl.col("rows_parsed") >= AMEND_RESTATE_SHARE * pl.col("o_rows"))
            )
            .then(pl.lit("RESTATEMENT"))
            .otherwise(pl.lit("NEW HOLDINGS"))
            .alias("inferred")
        )
        .select("accession", "inferred")
    )
    return (
        f.join(ref, on="accession", how="left")
        .with_columns(pl.coalesce("amendment_type", "inferred").alias("amendment_type"))
        .drop("inferred")
    )


def parse_quality() -> pl.Expr:
    """Per filing: parsed value total against the cover page's table value total."""
    r = pl.col("parse_ratio")
    lr = r.log10()
    return (
        pl.when(pl.col("error").is_not_null())
        .then(pl.lit("error"))
        .when(pl.col("rows_parsed").fill_null(0) == 0)
        .then(pl.lit("no_rows"))
        .when(r.is_null() | (pl.col("table_value_filed").fill_null(0) <= 0))
        .then(pl.lit("no_total"))
        .when((r - 1).abs() <= 0.01)
        .then(pl.lit("match"))
        .when((r - 1).abs() <= 0.05)
        .then(pl.lit("close"))
        .when((lr.abs() - 3).abs() <= 0.005)
        .then(pl.lit("unit_mismatch"))
        .when(r < 1)
        .then(pl.lit("partial"))
        .otherwise(pl.lit("excess"))
    )


def build_filings(sess: pl.Series, lst: pl.DataFrame | None = None) -> pl.DataFrame:
    """Every staged submission with listing data, dates, amendment types and parse quality,
    in the column layout of ``filings_13f.parquet`` (before unit checks)."""
    lst = pl.read_parquet(LISTING_PATH) if lst is None else lst
    st = staged_filings().sort("parser_version").unique("accession", keep="last")
    f = (
        st.rename({"filer_name": "filer_name_hdr"})
        .join(
            lst.select("accession", "filer_cik", "filer_name", "form", "filed"),
            on="accession",
            how="inner",
        )
        .with_columns(
            pl.col("filer_name").fill_null(pl.col("filer_name_hdr")),
            pl.when(pl.col("form").str.ends_with("/A")).then(pl.lit("Y")).alias("is_amendment"),
            pl.format("{}Q{}", pl.col("filed").dt.year(), pl.col("filed").dt.quarter()).alias(
                "dataset"
            ),
            # $000 by date rule; a table that sums to 1000x the cover's "(thousands)" total
            # was filed in dollars (prices confirm or override this in ``build``)
            pl.when(
                (pl.col("parse_ratio").log10() - 3).abs().le(0.005).fill_null(False)
                & pl.col("cover_unit").eq("thousands").fill_null(False)
            )
            .then(1.0)
            .otherwise(1000.0)
            .alias("scale_rule"),
            pl.lit("edgar_text").alias("source"),
        )
    )
    f = report_periods(f)
    f = known_dates(f, sess)
    f = infer_amendment_types(f)
    for c, t in (("conf_denied_expired", pl.String), ("date_denied_expired", pl.Date),
                 ("date_reported", pl.Date), ("reason_non_conf", pl.String),
                 ("conf_omitted", pl.String)):  # fmt: skip
        f = f.with_columns(pl.lit(None, t).alias(c))
    return f.with_columns(parse_quality().alias("parse_quality")).sort("filed", "accession")


# --------------------------------------------------------------------------------------------
# Mapping, units and the clean tables
# --------------------------------------------------------------------------------------------

FIRST_PRICED = date(2004, 3, 31)  # our closes start 2004-01-02: 2003-12-31 cannot be priced


def xml_pairs() -> pl.DataFrame:
    """(cusip, security_id) pairs the XML-era map accepted."""
    from veyra.sec.holdings13f import CUSIP_MAP_PATH as XML_MAP

    return (
        pl.read_parquet(XML_MAP)
        .filter(pl.col("status") == "ok")
        .select("cusip", "security_id")
        .unique()
    )


def cached_figi_pairs() -> pl.DataFrame:
    """(cusip, security_id) from OpenFIGI answers already cached by ``holdings13f`` (read
    only: no request is made)."""
    from veyra.sec.holdings13f import _figi_cache, figi_pairs

    rows = [
        {"cusip": c, "composite_figi": d.get("compositeFIGI")}
        for c, a in _figi_cache().items()
        for d in (a or {}).get("data") or []
    ]
    if not rows:
        return pl.DataFrame(schema={"cusip": pl.String, "security_id": pl.String})
    return figi_pairs(pl.DataFrame(rows, schema={"cusip": pl.String, "composite_figi": pl.String}))


def first_session_proxy(ids: list[str], sess: pl.Series) -> pl.DataFrame:
    """Closes of 2004-01-02 (our first session) labelled 2003-12-31, the report date of the
    first text-era quarter, which we cannot price. One session apart: fine for the unit
    check (powers of ten) and ``px_ratio`` (0.5-2x band), never used to map CUSIPs."""
    from veyra.sec.holdings13f import period_closes

    first = sess.sort()[0]
    return period_closes([first], ids, sess).with_columns(
        pl.lit(date(2003, 12, 31)).alias("period")
    )


def text_intervals(cmap: pl.DataFrame, xml_map: pl.DataFrame | None = None) -> pl.DataFrame:
    """Validity intervals for text-era rows: the text-era map's accepted pairs (an interval
    that starts at the first priced quarter also covers 2003-12-31, which we cannot price),
    plus the XML-era intervals of CUSIPs the text-era map never accepted."""
    from veyra.sec.holdings13f import map_intervals

    iv = map_intervals(cmap).with_columns(
        pl.when(pl.col("from_period") == FIRST_PRICED)
        .then(pl.lit(date(2003, 12, 31)))
        .otherwise(pl.col("from_period"))
        .alias("from_period")
    )
    if xml_map is not None:
        extra = map_intervals(xml_map).join(iv.select("cusip").unique(), on="cusip", how="anti")
        iv = pl.concat([iv, extra])
    return iv


def build(figi: bool = True, ids: list[str] | None = None) -> dict:
    """Stage, map, fix units and write the clean text-era tables.

    Mirrors ``holdings13f.build``: (1) filings and a consensus price per CUSIP-quarter with
    the $000 date rule; (2) a first map; (3) a per-filing unit check against our closes;
    (4) consensus and map again with fixed units; (5) ``filings_13f_text.parquet``,
    ``cusip_map_text.parquet`` and ``holdings_13f_text.parquet`` (mapped rows only)."""
    from veyra.sec import holdings13f as h13

    stage()
    sess = h13.sessions()
    filings = build_filings(sess)
    acc = filings.select("accession")
    rows = staged_rows().join(acc.lazy(), on="accession", how="semi")
    map_rows = rows.filter(pl.col("cusip_checked"))
    ids = h13.candidate_ids() if ids is None else ids
    names = h13.security_names(ids)
    pairs = pl.concat([xml_pairs(), cached_figi_pairs()]).unique() if figi else None
    xml_set = xml_pairs().with_columns(pl.lit(True).alias("in_xml"))

    filings = filings.with_columns(pl.col("scale_rule").alias("scale"))
    cq = h13.consensus(map_rows, filings)
    periods = sorted(cq["period"].unique().to_list())
    closes = h13.period_closes(periods, ids, sess)
    # 2003-12-31 has no close of ours: the first session's close checks units and rows
    proxy = pl.concat([closes, first_session_proxy(ids, sess)])
    log.info("13F text: %d CUSIP-quarters, %d security-quarters", cq.height, closes.height)
    m1 = h13.build_map(cq, closes, names, figi=pairs)
    fix = h13.unit_fix(h13.price_ratios(map_rows, filings, text_intervals(m1), proxy))
    filings = (
        filings.join(fix, on="accession", how="left")
        .with_columns(pl.col("unit_fix").fill_null(1.0))
        .with_columns((pl.col("scale_rule") * pl.col("unit_fix")).alias("scale"))
    )
    log.info("13F text: %d filings rescaled", filings.filter(pl.col("unit_fix") != 1).height)

    cq = h13.consensus(map_rows, filings)
    cmap = h13.build_map(cq, closes, names, figi=pairs)
    cmap = (
        cmap.join(xml_set, on=["cusip", "security_id"], how="left")
        .with_columns(
            pl.when(pl.col("in_xml").fill_null(False) & (pl.col("method") == "figi+price"))
            .then(pl.lit("xmlmap+price"))
            .otherwise(pl.col("method"))
            .alias("method")
        )
        .drop("in_xml")
    )
    tick = closes.sort("period").group_by("security_id").agg(pl.col("ticker").last())
    cmap = cmap.join(tick, on="security_id", how="left")
    write_parquet_atomic(cmap, CUSIP_MAP_PATH)
    iv = text_intervals(cmap, pl.read_parquet(h13.CUSIP_MAP_PATH))

    filings = filings.join(h13.filing_totals(rows, filings), on="accession", how="left")
    fits = None  # as in ``holdings13f.build``: a sound broad book may jump 20-100 times
    if (jumps := h13.large_jumps(filings)) and h13.MCAP_PATH.exists():
        rows_j = rows.filter(pl.col("accession").is_in(jumps))
        plain = filings.with_columns(pl.lit(False).alias("scale_suspect"))
        fits = h13.book_checks(
            h13.holdings_part(rows_j, plain, iv, proxy).collect(), pl.read_parquet(h13.MCAP_PATH)
        )
    filings = filings.join(
        h13.scale_suspects(filings, fits=fits), on="accession", how="left"
    ).with_columns(pl.col("scale_suspect").fill_null(False))
    log.info("13F text: %d filings with suspect totals", filings["scale_suspect"].sum())
    out = filings.drop("scale_rule").rename({"scale": "value_scale"})
    write_parquet_atomic(out.select(FILING_COLS), FILINGS_PATH)
    # A batch of report periods at a time, then a streaming concat of the part files: one
    # collect over every staged row reached about 20 GB on the top-2000 candidates.
    tmp = HOLDINGS_PATH.with_name(f".{HOLDINGS_PATH.name}.tmp")
    part_dir = HOLDINGS_PATH.with_name(f".{HOLDINGS_PATH.stem}.parts")
    shutil.rmtree(part_dir, ignore_errors=True)
    part_dir.mkdir(parents=True)
    per = sorted(filings["period"].drop_nulls().unique().to_list())
    batches = [
        per[i : i + h13.PERIODS_PER_BATCH] for i in range(0, len(per), h13.PERIODS_PER_BATCH)
    ]
    early = n = 0
    for i, b in enumerate([*batches, None]):
        f = filings.filter(pl.col("period").is_null() if b is None else pl.col("period").is_in(b))
        if f.is_empty():
            continue
        part = (
            h13.holdings_part(
                rows.join(f.select("accession").lazy(), on="accession", how="semi"),
                filings,
                iv,
                proxy,
            )  # fmt: skip
            .with_columns(
                pl.lit("edgar_text").alias("source"),
                # negative rows (shorts some filers listed) are not 13F positions
                (pl.col("suspect") | (pl.col("shares") < 0) | (pl.col("value") < 0)).alias(
                    "suspect"
                ),
            )
            .collect()
        )
        # a report cannot be public before its quarter ends (report_periods makes this hold;
        # the guard keeps any future parser slip out of the table)
        early += part.filter(pl.col("known") <= pl.col("period")).height
        part = part.filter(pl.col("known") > pl.col("period"))
        n += part.height
        part.write_parquet(part_dir / f"{i:04d}.parquet", compression="zstd")
    pl.scan_parquet(sorted(part_dir.glob("*.parquet"))).sink_parquet(
        tmp, compression="zstd", row_group_size=1 << 20
    )
    tmp.replace(HOLDINGS_PATH)
    shutil.rmtree(part_dir, ignore_errors=True)
    log.info("13F text: %d holding rows written (%d known too early dropped)", n, early)
    return {
        "filings": filings.height,
        "cusip_pairs_ok": iv.height,
        "holding_rows": n,
        "dropped_known_before_period": early,
    }


FILING_COLS = (
    # the layout of filings_13f.parquet ...
    "accession", "filer_cik", "form", "period", "filed", "filer_name", "report_type",
    "is_amendment", "amendment_no", "amendment_type", "conf_denied_expired",
    "date_denied_expired", "date_reported", "reason_non_conf", "file_number",
    "n_other_managers", "table_entries", "table_value_filed", "conf_omitted", "dataset",
    "known", "value_scale", "med_ratio", "n_priced", "unit_fix", "value_total",
    "value_shares", "total_vs_usual", "scale_suspect",
    # ... and what only the text era has
    "source", "period_filed", "period_source", "accepted", "known_source", "amendment_type_source", "cover_unit", "n_docs",
    "doc_format", "rows_parsed", "rows_orphan", "value_parsed", "swapped", "parse_ratio",
    "parse_quality", "parser_version", "error",
)  # fmt: skip


# --------------------------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------------------------


def summary() -> dict[str, pl.DataFrame]:
    """Per report quarter: filings, parse quality, value parsed and mapped, coverage of
    universe members; the filing lag; mapping methods."""
    from veyra.sec.holdings13f import quarter_end

    f = pl.read_parquet(FILINGS_PATH).with_columns(quarter_end().alias("q"))
    orig = f.filter(pl.col("form") == "13F-HR")
    per_q = (
        orig.group_by("q")
        .agg(
            pl.col("filer_cik").n_unique().alias("filers"),
            pl.col("rows_parsed").sum().alias("rows"),
            (pl.col("parse_quality").is_in(["match", "close", "unit_mismatch"]))
            .mean()
            .alias("share_total_ok"),
            pl.col("value_total").filter(~pl.col("scale_suspect")).sum().alias("value_all"),
            pl.col("value_shares").filter(~pl.col("scale_suspect")).sum().alias("value_shares"),
            pl.col("scale_suspect").sum().alias("suspect_filings"),
            (pl.col("unit_fix") != 1).sum().alias("unit_fixed"),
        )  # fmt: skip
        .sort("q")
    )
    h = pl.scan_parquet(HOLDINGS_PATH)
    mapped = (
        h.filter(pl.col("put_call").is_null() & (pl.col("form") == "13F-HR") & ~pl.col("suspect"))
        .group_by("period")
        .agg(
            pl.len().alias("rows_mapped"),
            pl.col("value").sum().alias("value_mapped"),
            pl.col("security_id").n_unique().alias("securities"),
        )
        .collect()
        .rename({"period": "q"})
    )
    per_q = per_q.join(mapped, on="q", how="left").with_columns(
        (pl.col("value_mapped") / pl.col("value_shares")).alias("mapped_of_shares")
    )
    quality = f.group_by("parse_quality").agg(
        pl.len().alias("filings"), pl.col("value_total").sum().alias("value")
    )
    lag = orig.with_columns(
        (pl.col("filed") - pl.col("period")).dt.total_days().alias("lag"),
        (pl.col("known") - pl.col("filed")).dt.total_days().alias("known_minus_filed"),
    ).select(
        pl.col("lag").median().alias("median_filing_lag_days"),
        (pl.col("lag") > 45).mean().alias("share_after_45d"),
        (pl.col("known_minus_filed") <= 0).mean().alias("share_known_on_filing_date"),
        (pl.col("known_source") == "acceptance").mean().alias("share_with_acceptance"),
    )
    methods = pl.read_parquet(CUSIP_MAP_PATH).group_by("status", "method").len().sort("len")
    return {"per_quarter": per_q, "quality": quality, "lag": lag, "map_methods": methods}


def coverage_by_year() -> pl.DataFrame:
    """Share of universe member-months whose security appears in at least one original
    13F-HR position of the latest report quarter ended before the month starts."""
    u = pl.read_parquet(config.universe_path(),
                        columns=["effective_start", "security_id", "member"])  # fmt: skip
    u = u.filter("member").with_columns(
        (pl.col("effective_start").dt.month_start() - pl.duration(days=1)).alias("d")
    )
    u = u.with_columns(
        pl.date(pl.col("d").dt.year(), (pl.col("d").dt.month() - 1) // 3 * 3 + 1, 1)
        .dt.offset_by("-1d")
        .alias("q")
    )
    held = (
        pl.scan_parquet(HOLDINGS_PATH)
        .filter(pl.col("put_call").is_null() & ~pl.col("suspect"))
        .select(pl.col("period").alias("q"), "security_id")
        .unique()
        .collect()
        .with_columns(pl.lit(True).alias("held"))
    )
    return (
        u.join(held, on=["q", "security_id"], how="left")
        .group_by(pl.col("effective_start").dt.year().alias("year"))
        .agg(pl.col("held").fill_null(False).mean().alias("covered"), pl.len().alias("n"))
        .sort("year")
    )


def seam_check(text_q: date = date(2012, 12, 31), xml_q: date = date(2013, 6, 30)) -> dict:
    """Continuity at the 2013 seam, for filers in both eras: total reported value of each
    filer's original report in the last full text quarter vs the first full XML quarter
    (log ratio), and per position (filer, security) the share-count ratio."""
    from veyra.sec.holdings13f import FILINGS_PATH as XF
    from veyra.sec.holdings13f import HOLDINGS_PATH as XH
    from veyra.sec.holdings13f import quarter_end

    def tot(path, q):
        return (
            pl.read_parquet(
                path,
                columns=["filer_cik", "form", "period", "value_total", "scale_suspect", "filed"],
            )  # fmt: skip
            .with_columns(quarter_end().alias("q"))
            .filter((pl.col("q") == q) & (pl.col("form") == "13F-HR") & ~pl.col("scale_suspect"))
            .sort("filed")
            .group_by("filer_cik")
            .agg(pl.col("value_total").last())
        )

    t = tot(FILINGS_PATH, text_q).join(tot(XF, xml_q), on="filer_cik", suffix="_xml")
    t = t.with_columns((pl.col("value_total_xml") / pl.col("value_total")).log10().alias("lr"))
    totals = t.select(
        pl.len().alias("filers"),
        pl.col("lr").median().alias("median_log10_ratio"),
        (pl.col("lr").abs() <= 0.3).mean().alias("share_within_2x"),
        (pl.col("lr").abs() >= 2.5).mean().alias("share_unit_jump"),
        pl.col("value_total").sum().alias("value_text"),
        pl.col("value_total_xml").sum().alias("value_xml"),
    )

    def pos(path, q):
        return (
            pl.scan_parquet(path)
            .filter((pl.col("period") == q) & (pl.col("form") == "13F-HR"))
            .filter(pl.col("put_call").is_null() & ~pl.col("suspect"))
            .group_by("filer_cik", "security_id")
            .agg(pl.col("shares").sum())
            .collect()
        )

    p = pos(HOLDINGS_PATH, text_q).join(
        pos(XH, xml_q), on=["filer_cik", "security_id"], how="full", coalesce=True, suffix="_xml"
    )
    both = p.filter(pl.col("filer_cik").is_in(t["filer_cik"].implode()))
    positions = both.select(
        pl.len().alias("positions"),
        (pl.col("shares").is_not_null() & pl.col("shares_xml").is_not_null()).mean()
        .alias("share_in_both"),
        (pl.col("shares_xml") / pl.col("shares")).log10().abs().le(0.3).mean()
        .alias("share_within_2x_of_matched"),
        (pl.col("shares_xml") / pl.col("shares")).median().alias("median_share_ratio"),
    )  # fmt: skip
    return {"totals": totals, "positions": positions, "per_filer": t}


# --------------------------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------------------------


def run_fetch(max_minutes: float | None = None, top: int = TOP_FILERS,
              steps: tuple[int, ...] = (1, 2, 3, 4)) -> dict:  # fmt: skip
    """Index, listing, sizes, plan, then fetch in plan order (resumable)."""
    from veyra.sec.client import SecClient

    with SecClient(max_rps=SEC_RPS) as client:
        download_index(client)
        lst = listing()
        sizes = filer_sizes(lst)
        write_parquet_atomic(sizes, SIZES_PATH)
        queue = plan(lst, sizes, top).filter(pl.col("step").is_in(steps))
        return fetch(queue, max_minutes=max_minutes, client=client)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(prog="python -m veyra.sec.holdings13f_text")
    ap.add_argument("action", choices=["fetch", "stage", "build", "all"])
    ap.add_argument("--minutes", type=float, default=None, help="fetch time budget")
    ap.add_argument("--top", type=int, default=TOP_FILERS)
    ap.add_argument("--steps", default="1,2,3,4", help="plan steps to fetch")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    steps = tuple(int(s) for s in a.steps.split(","))
    if a.action in ("fetch", "all"):
        print(run_fetch(a.minutes, a.top, steps))
    if a.action in ("stage", "all"):
        print(stage())
    if a.action in ("build", "all"):
        print(build())
