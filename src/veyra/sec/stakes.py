"""Schedule 13D / 13G beneficial-ownership filings: who holds 5% or more, and why.

**What is filed.** Anyone who comes to own more than 5% of a class of a listed company's
voting equity files a Schedule 13D within 10 days (5 business days from 2025-02-05), or the
short-form Schedule 13G if they are a passive investor (institutions under Rule 13d-1(b),
passive investors under 13d-1(c), pre-IPO holders under 13d-1(d)). A 13D must be amended
promptly on any material change (1% or more); a 13G is amended after year end (45 days after
the calendar year until 2024, 45 days after the quarter from 2024-09-30), and a 13G holder
who turns active must switch to a 13D. Each filing has one cover page per reporting person
(name, type of reporting person: IA, IN, CO, PN, HC, BD, ...; aggregate shares owned;
percent of class) and items; 13D Item 4 ("Purpose of Transaction") is where activists say
what they want (board seats, a sale, buybacks, management change).

**Which filings.** Every SC 13D/13G (and SCHEDULE 13D/13G, the structured XML forms that
replaced them from 2024-12-18) that EDGAR lists on the submissions page of one of our
companies (``data/raw/sec/submissions``, cached by ``veyra.sec.filings``; 2008 on) or, for
2004-2007, in EDGAR's quarterly full index (``data/raw/sec/stakes/full_index``). A filing
is listed on the pages of its subject company *and* of its filers, so the subject is read
from the filing header (``SUBJECT COMPANY``), never assumed. ``targets`` orders the work:
filings about universe members first, 13D before 13G originals before 13G amendments.

**Raw documents.** The complete submission text (``<accn>.txt``: SEC header plus every
document) is fetched once per filing and kept gzipped in ``data/raw/sec/stakes/docs/<year>``
with binary documents (uuencoded images, PDFs) dropped and long exhibits truncated;
``manifest.jsonl`` records every attempt, so a rerun fetches only what is missing.

**Parsing.** Header: form, subject (name, CIK), filers (name, CIK), filing date. Cover
pages: XML forms are read field by field; text and HTML filings (HTML is flattened to text
with selectolax) are split into cover pages at "NAME(S) OF REPORTING PERSON", and each page's
rows are read by their captions ("AGGREGATE AMOUNT BENEFICIALLY OWNED", "PERCENT OF CLASS
REPRESENTED", "TYPE OF REPORTING PERSON"), which works whatever the row numbers (13D: 11,
13, 14; 13G: 9, 11, 12). The filing's ``percent`` is the largest cover-page percent (a
group's covers repeat the group total, and members' own stakes are smaller), ``shares`` its
amount. Item 4 of a 13D is kept (``item4``, first ``ITEM4_CHARS`` characters) with activist
flags matched on its sentences after dropping boilerplate (the recital of clauses (a)-(j)
and "no present plans" denials, and "may, from time to time" reservations). Fallbacks: a
13D amendment that restates items only gives its stake in Item 5 (``parse_method`` "item5"),
a 13G without cover pages in its Item 4 answers ("body"); ``percent_last`` carries a filer's
last stated percent through amendments that state none.

**Point in time.** ``known`` is the first session a 15:30 New York decision can use the
filing: EDGAR's acceptance time (``veyra.sec.filings.known_from``: the same day if accepted
before 15:30 ET, else the next day), rolled forward to a session, and never before the
filing date (a filing accepted after 17:30 gets the next business day as filing date and is
disseminated then). Where the submissions page has no acceptance time (2004-2007), the
header's ``<ACCEPTANCE-DATETIME>`` is used: it is Eastern wall-clock time (it matched the
submissions pages' UTC times on every one of the first 1,197 filings checked). With neither,
the filing counts from the session after its filing date. 13D/G filings are public as soon
as EDGAR disseminates them: there is no confidential-treatment delay for them.

**Securities.** The subject CIK maps to securities through the CIK history
(``veyra.sec.insider.security_map``). When the cover page gives a CUSIP that ``cusip_map``
assigns to one of those securities, the filing is pinned to that share class
(``class_match``); otherwise it maps to every line of the company. A line is used only from
``LIFE_SLACK_DAYS`` before its first bar to as long after its last (a company that emerged
from bankruptcy as a new line keeps its CIK).
"""

from __future__ import annotations

import contextlib
import gzip
import json
import logging
import re
import threading
import time
from collections.abc import Iterable
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.atomic import write_gz
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

SEC_WWW = "https://www.sec.gov"
RAW_DIR = config.RAW_DIR / "sec" / "stakes"
DOCS_DIR = RAW_DIR / "docs"
INDEX_DIR = RAW_DIR / "full_index"
MANIFEST = RAW_DIR / "manifest.jsonl"
CLEAN_SEC = config.DATA_DIR / "clean" / "sec"
TARGETS_PATH = CLEAN_SEC / "stakes_targets.parquet"
FILINGS_PATH = CLEAN_SEC / "stakes_filings.parquet"
PERSONS_PATH = CLEAN_SEC / "stakes_persons.parquet"

MAX_RPS = 2.0  # this module's share of the SEC's 10 requests a second
FORMS = (
    "SC 13D", "SC 13D/A", "SC 13G", "SC 13G/A",
    "SCHEDULE 13D", "SCHEDULE 13D/A", "SCHEDULE 13G", "SCHEDULE 13G/A",
)  # fmt: skip
EXHIBIT_CHARS = 300_000  # a long exhibit (a merger agreement) is truncated to this
ITEM4_CHARS = 20_000
LIFE_SLACK_DAYS = (
    180  # a filing maps to a line from this long before its first bar to after its last
)
BINARY_TYPES = ("GRAPHIC", "PDF", "ZIP", "EXCEL", "XLS", "JPG", "GIF", "PNG")


def base_form(form: str) -> str:
    """'13D' or '13G' for any of ``FORMS``."""
    return "13D" if "13D" in form else "13G"


def is_amendment(form: str) -> bool:
    return form.endswith("/A")


# --------------------------------------------------------------------------------------------
# Which filings: candidates from cached submissions pages and the 2004-2007 full index
# --------------------------------------------------------------------------------------------


def candidates_from_submissions(paths: Iterable[Path] | None = None) -> pl.DataFrame:
    """Every 13D/13G accession on the cached submissions pages of our CIKs, with the CIKs whose
    page lists it: (accn, cik, filed, accepted, form). ``filings.parquet`` keeps one CIK per
    accession, which loses the subject when a filer is also one of our companies (BlackRock
    filing on Apple), so the raw pages are read again here."""
    from veyra.sec.ciks import SUBMISSIONS_DIR

    paths = sorted(SUBMISSIONS_DIR.glob("CIK*.json.gz")) if paths is None else list(paths)
    rows: list[tuple] = []
    forms = set(FORMS)
    for p in paths:
        cik = p.name[3:13]
        with gzip.open(p, "rb") as fh:
            doc = json.loads(fh.read())
        block = (doc.get("filings") or {}).get("recent") or doc  # main page or extra page
        fs = block.get("form") or []
        acc = block.get("accessionNumber") or []
        fd = block.get("filingDate") or []
        at = block.get("acceptanceDateTime") or [None] * len(fs)
        for i, f in enumerate(fs):
            if f in forms:
                rows.append((acc[i], cik, fd[i], at[i], f))
    return (
        pl.DataFrame(
            rows,
            schema={
                "accn": pl.String,
                "cik": pl.String,
                "filed": pl.String,
                "accepted": pl.String,
                "form": pl.String,
            },
            orient="row",
        )  # fmt: skip
        .with_columns(
            pl.col("filed").str.to_date(strict=False),
            pl.col("accepted").str.to_datetime(
                "%Y-%m-%dT%H:%M:%S%.fZ", time_zone="UTC", strict=False
            ),
        )
        .unique(["accn", "cik"])
    )


def full_index_url(year: int, quarter: int) -> str:
    return f"{SEC_WWW}/Archives/edgar/full-index/{year}/QTR{quarter}/form.idx"


_IDX_LINE = re.compile(
    r"^(?P<form>SC 13[DG](?:/A)?)\s{2,}(?P<name>.+?)\s{2,}(?P<cik>\d+)\s+"
    r"(?P<filed>\d{4}-\d{2}-\d{2})\s+(?P<file>edgar/\S+)\s*$"
)


def parse_form_index(text: str) -> pl.DataFrame:
    """13D/13G rows of an EDGAR ``form.idx``: (accn, cik, filed, form). A filing is listed
    once per entity (subject and each filer)."""
    rows = []
    for line in text.splitlines():
        if not line.startswith("SC 13"):
            continue
        m = _IDX_LINE.match(line)
        if m is None:
            continue
        accn = m["file"].rsplit("/", 1)[-1].removesuffix(".txt")
        rows.append((accn, f"{int(m['cik']):010d}", m["filed"], m["form"]))
    return pl.DataFrame(
        rows,
        schema={"accn": pl.String, "cik": pl.String, "filed": pl.String, "form": pl.String},
        orient="row",
    ).with_columns(pl.col("filed").str.to_date())


def candidates_from_full_index(client, years: Iterable[int] = range(2004, 2008)) -> pl.DataFrame:
    """13D/13G rows of the quarterly full index for ``years`` (cached gzipped in
    ``INDEX_DIR``), restricted to our CIKs: (accn, cik, filed, accepted=null, form)."""
    from veyra.sec.insider import universe_ciks

    ours = sorted(universe_ciks())
    parts = []
    for y in years:
        for q in range(1, 5):
            path = INDEX_DIR / f"{y}q{q}_form.idx.gz"
            if not path.exists():
                body = client.get_bytes(full_index_url(y, q))
                write_gz(path, body)
            with gzip.open(path, "rb") as fh:
                text = fh.read().decode("latin-1")
            parts.append(parse_form_index(text))
    df = pl.concat(parts) if parts else parse_form_index("")
    return (
        df.filter(pl.col("cik").is_in(ours))
        .with_columns(pl.lit(None, pl.Datetime("us", "UTC")).alias("accepted"))
        .select("accn", "cik", "filed", "accepted", "form")
        .unique(["accn", "cik"])
    )


def membership_windows() -> pl.DataFrame:
    """(issuer_cik, start, end): when a CIK's security was a universe member."""
    from veyra.sec.insider import security_map

    mem = (
        pl.read_parquet(
            config.universe_path(),
            columns=["security_id", "effective_start", "effective_end", "member"],
        )
        .filter("member")
        .group_by("security_id")
        .agg(pl.col("effective_start").min().alias("start"),
             pl.col("effective_end").max().alias("end"))
    )  # fmt: skip
    return (
        security_map()
        .join(mem, on="security_id")
        .with_columns(
            pl.max_horizontal("start", pl.col("lo").fill_null(date(1990, 1, 1))).alias("start"),
            pl.min_horizontal("end", pl.col("hi").fill_null(date(2100, 1, 1))).alias("end"),
        )
        .filter(pl.col("start") <= pl.col("end"))
        .group_by("issuer_cik")
        .agg(pl.col("start").min(), pl.col("end").max())
    )


def targets(cands: pl.DataFrame, windows: pl.DataFrame, slack_days: int = 365) -> pl.DataFrame:
    """One row per accession worth fetching, with a priority (lower first).

    A CIK whose own number prefixes the accession filed it itself (BlackRock's thousands of
    13Gs), so it is not the subject; when the subject is ours too, its own page lists the
    accession as well. Filings whose candidate
    subject was a universe member on the filing date get tier 0, within ``slack_days`` of
    membership tier 1, the rest are dropped. Priority: tier, then 2008 to the end of the
    in-sample window (``config.SEALED_END``) before other years, then 13D, 13G originals,
    13G amendments."""
    c = cands.filter(pl.col("cik") != pl.col("accn").str.slice(0, 10))
    hit = (
        c.join(windows, left_on="cik", right_on="issuer_cik")
        .with_columns(
            pl.when(pl.col("filed").is_between(pl.col("start"), pl.col("end")))
            .then(0)
            .when(
                pl.col("filed").is_between(
                    pl.col("start") - timedelta(days=slack_days),
                    pl.col("end") + timedelta(days=slack_days),
                )
            )
            .then(1)
            .otherwise(None)
            .alias("tier")
        )
        .drop_nulls("tier")
    )
    form_rank = (
        pl.when(pl.col("form").str.contains("13D"))
        .then(0)
        .when(~pl.col("form").str.ends_with("/A"))
        .then(1)
        .otherwise(2)
    )
    core = pl.col("filed").dt.year().is_between(2008, config.SEALED_END.year)
    return (
        hit.group_by("accn")
        .agg(
            pl.col("cik").sort_by("tier").first().alias("cik"),
            pl.col("cik").unique().sort().alias("subject_ciks"),
            pl.col("filed").min(),
            pl.col("accepted").drop_nulls().first(),
            pl.col("form").first(),
            pl.col("tier").min(),
        )
        .with_columns(
            (pl.col("tier") * 10 + pl.when(core).then(0).otherwise(3) + form_rank)
            .cast(pl.Int32)
            .alias("priority")
        )
        .sort("priority", "filed", "accn")
    )


def build_targets(client=None, full_index_years: Iterable[int] = range(2004, 2008)) -> pl.DataFrame:
    """Candidates from submissions pages (and the full index when ``client`` is given), ranked
    by ``targets``; written to ``TARGETS_PATH``."""
    cands = candidates_from_submissions()
    if client is not None:
        old = candidates_from_full_index(client, full_index_years)
        cands = pl.concat([cands, old.filter(~pl.col("accn").is_in(cands["accn"].implode()))])
    t = targets(cands, membership_windows())
    write_parquet_atomic(t, TARGETS_PATH)
    log.info("stakes: %d target filings", t.height)
    return t


def missing(max_priority: int = 2) -> pl.DataFrame:
    """The filings up to ``max_priority`` (2: 13D and 13G on members in the in-sample years)
    that the submissions pages on disk list for our CIKs of today but that were never fetched:
    ``targets`` rows with ``ranked`` (whether ``TARGETS_PATH`` has them). Only ``update`` makes
    the targets file, so after a CIK review it still holds the old companies. Nothing is
    written."""
    now = targets(candidates_from_submissions(), membership_windows())
    now = now.filter(pl.col("priority") <= max_priority)
    old = pl.read_parquet(TARGETS_PATH, columns=["accn"])["accn"] if TARGETS_PATH.exists() else []
    done, old = _manifest_done(), set(old)
    accns = now["accn"].to_list()
    return now.with_columns(
        pl.Series("ranked", [a in old for a in accns], dtype=pl.Boolean),
        pl.Series("_have", [a in done or doc_path(a).exists() for a in accns], dtype=pl.Boolean),
    ).filter(~pl.col("_have")).drop("_have")  # fmt: skip


def warn_missing(max_priority: int = 2) -> pl.DataFrame:
    """Log what ``missing`` finds; returns it."""
    m = missing(max_priority)
    if m.height:
        log.warning("stakes: %d current target filings of %d companies are not on disk, %d of "
                    "them not in %s; `veyra sec stakes` fetches them", m.height,
                    m["cik"].n_unique(), (~m["ranked"]).sum(), TARGETS_PATH.name)  # fmt: skip
    return m


# --------------------------------------------------------------------------------------------
# Download: one complete submission text per filing
# --------------------------------------------------------------------------------------------


def doc_url(cik: str, accn: str) -> str:
    return f"{SEC_WWW}/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/{accn}.txt"


def doc_path(accn: str) -> Path:
    yy = int(accn[11:13])
    year = 2000 + yy if yy < 80 else 1900 + yy
    return DOCS_DIR / str(year) / f"{accn}.txt.gz"


_DOC_SPLIT = re.compile(r"(?=<DOCUMENT>)", re.I)
_TYPE = re.compile(r"<TYPE>[ \t]*([^\r\n<]+)", re.I)


def trim_submission(text: str) -> str:
    """Drop binary documents (uuencoded images, PDFs, spreadsheets) and truncate exhibits
    longer than ``EXHIBIT_CHARS``; the header and the schedule itself are kept whole."""
    parts = _DOC_SPLIT.split(text)
    out = [parts[0]]
    for i, d in enumerate(parts[1:]):
        m = _TYPE.search(d[:500])
        typ = (m.group(1) if m else "").upper()
        binary = any(typ.startswith(b) for b in BINARY_TYPES) or re.search(
            r"^begin [0-7]{3} ", d[:5000], re.M
        )
        if binary:
            out.append(f"<DOCUMENT>\n<TYPE>{typ}\n[binary document dropped]\n</DOCUMENT>\n")
        elif i > 0 and len(d) > EXHIBIT_CHARS:
            out.append(d[:EXHIBIT_CHARS] + "\n[truncated]\n</DOCUMENT>\n")
        else:
            out.append(d)
    return "".join(out)


def _manifest_done() -> dict[str, str]:
    done: dict[str, str] = {}
    if MANIFEST.exists():
        for line in MANIFEST.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            done[r["accn"]] = r["status"]
    return done


def download(
    tg: pl.DataFrame | None = None,
    max_priority: int | None = None,
    max_minutes: float | None = None,
    limit: int | None = None,
    max_rps: float = MAX_RPS,
    workers: int = 3,
    client=None,
) -> dict[str, int]:
    """Fetch the submission text of every target not yet on disk (in priority order),
    stopping after ``max_minutes`` or ``limit`` filings. Resumable and idempotent."""
    from veyra.sec.client import NotFound, SecClient

    tg = pl.read_parquet(TARGETS_PATH) if tg is None else tg
    if max_priority is not None:
        tg = tg.filter(pl.col("priority") <= max_priority)
    done = _manifest_done()
    todo = [
        (a, c)
        for a, c in tg.select("accn", "cik").iter_rows()
        if a not in done and not doc_path(a).exists()
    ]
    if limit is not None:
        todo = todo[:limit]
    log.info("stakes: %d of %d targets to fetch", len(todo), tg.height)
    own = client is None
    client = SecClient(max_rps=max_rps) if own else client
    lock = threading.Lock()
    stop_at = None if max_minutes is None else time.monotonic() + 60 * max_minutes
    counts = {"ok": 0, "missing": 0, "error": 0, "skipped": 0}
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)

    def one(item: tuple[str, str]) -> None:
        accn, cik = item
        if stop_at is not None and time.monotonic() > stop_at:
            counts["skipped"] += 1
            return
        status, n = "ok", 0
        try:
            body = client.get_bytes(doc_url(cik, accn))
            text = trim_submission(body.decode("utf-8", errors="replace"))
            write_gz(doc_path(accn), text.encode("utf-8"))
            n = len(body)
        except NotFound:
            status = "missing"
        except Exception as e:  # noqa: BLE001 - record and move on; a rerun retries errors
            log.warning("stakes: %s failed: %s", accn, e)
            status = "error"
        with lock:
            counts[status] += 1
            if status != "error":
                with MANIFEST.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps({"accn": accn, "status": status, "bytes": n}) + "\n")
            total = counts["ok"] + counts["missing"] + counts["error"]
            if total % 500 == 0:
                log.info("stakes: fetched %d / %d (%s)", total, len(todo), counts)

    try:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            list(ex.map(one, todo))
    finally:
        if own:
            client.close()
    log.info("stakes: download done %s", counts)
    return counts


def downloaded() -> list[Path]:
    return sorted(DOCS_DIR.glob("*/*.txt.gz"))


# --------------------------------------------------------------------------------------------
# Parse: header, documents, cover pages, Item 4
# --------------------------------------------------------------------------------------------


def split_submission(text: str) -> tuple[str, list[tuple[str, str]]]:
    """(SEC header, [(document type, document text)]) of a complete submission text."""
    end = text.find("</SEC-HEADER>")
    header = text[:end] if end >= 0 else text[:5000]
    docs = []
    for d in _DOC_SPLIT.split(text)[1:]:
        m = _TYPE.search(d[:500])
        body = re.search(r"<TEXT>(.*?)(?:</TEXT>|\Z)", d, re.S | re.I)
        docs.append(((m.group(1) if m else "").upper(), body.group(1) if body else d))
    return header, docs


def _entities(block: str) -> list[tuple[str | None, str | None]]:
    """(name, cik) of each COMPANY DATA section of a header block."""
    out = []
    for part in re.split(r"COMPANY DATA:", block)[1:]:
        name = re.search(r"COMPANY CONFORMED NAME:\s*(.+)", part)
        cik = re.search(r"CENTRAL INDEX KEY:\s*(\d+)", part)
        out.append(
            (
                name.group(1).strip() if name else None,
                f"{int(cik.group(1)):010d}" if cik else None,
            )
        )
    return out


def parse_header(header: str) -> dict:
    """Form, filing date, acceptance time (Eastern, naive), subject and filers of a filing."""
    form = re.search(r"CONFORMED SUBMISSION TYPE:\s*(.+)", header)
    if form and form.group(1).strip() not in FORMS:
        # a combined filing (an SC TO-T/A that is also the bidder's SC 13D/A) lists the
        # schedule as the filer's FORM TYPE
        alt = [f.strip() for f in re.findall(r"FORM TYPE:\s*(.+)", header) if f.strip() in FORMS]
        form = re.match(r"(.+)", alt[0]) if alt else form
    filed = re.search(r"FILED AS OF DATE:\s*(\d{8})", header)
    acc = re.search(r"<ACCEPTANCE-DATETIME>\s*(\d{14})", header)
    accn = re.search(r"ACCESSION NUMBER:\s*([\d-]+)", header)
    sections = re.split(r"\n(SUBJECT COMPANY|FILED BY|FILER|REPORTING-OWNER):", "\n" + header)
    subject, filers = [], []
    for role, block in zip(sections[1::2], sections[2::2], strict=True):
        (subject if role == "SUBJECT COMPANY" else filers).extend(_entities(block))
    group = [g.strip() for g in re.findall(r"GROUP MEMBERS:\s*(.+)", header)]
    return {
        "accn": accn.group(1) if accn else None,
        "form": form.group(1).strip() if form else None,
        "filed": date(int(filed[1][:4]), int(filed[1][4:6]), int(filed[1][6:])) if filed else None,
        "accepted_et": acc.group(1) if acc else None,
        "subject_name": subject[0][0] if subject else None,
        "subject_cik": subject[0][1] if subject else None,
        "filer_names": [f[0] for f in filers],
        "filer_ciks": [f[1] for f in filers],
        "group_members": group,
    }


_BLOCK_END = re.compile(r"(?i)<br\s*/?>|</p\s*>|</div\s*>|</tr\s*>|</h\d\s*>|</li\s*>|</table\s*>")
_CELL_END = re.compile(r"(?i)</t[dh]\s*>")


def html_to_text(html: str) -> str:
    """Visible text of an HTML document, block elements on their own lines, table cells
    separated by tabs."""
    from selectolax.lexbor import LexborHTMLParser

    html = _CELL_END.sub(" \t", _BLOCK_END.sub("\n", html))
    tree = LexborHTMLParser(html)
    for tag in ("script", "style"):
        for n in tree.css(tag):
            n.decompose()
    root = tree.body or tree.root
    return root.text(deep=True, separator="") if root is not None else ""


def doc_text(raw: str) -> str:
    """Plain text of a document, whether HTML or text."""
    if re.search(r"(?i)<(?:html|body|table|p|div|font)[\s>]", raw[:20000]):
        raw = html_to_text(raw)
    raw = re.sub(r"(?i)</?PAGE>", " ", raw)
    return raw.replace("\xa0", " ")


def flat(text: str) -> str:
    """Whitespace collapsed to single spaces."""
    return re.sub(r"\s+", " ", text).strip()


_C_NAME = r"names?\s+of\s+(?:the\s+)?reporting\s+persons?"
_C_AGG = (
    r"aggregate\s+amount\s+beneficially\s+owned(?:\s+by\s+(?:each|the)\s+reporting\s+persons?)?"
)
_C_PCT = (
    r"percent(?:age)?\s+of\s+(?:the\s+)?class\s+represented\s+by\s+(?:the\s+)?amount\s+in\s+"
    r"row\s*\(?\s*\d{1,2}\s*\)?"
)
_C_TYPE = r"type\s+of\s+reporting\s+persons?"
_C_ANY = re.compile(
    r"(?i)(" + "|".join([
        _C_NAME, _C_AGG, _C_PCT, _C_TYPE,
        r"check\s+the\s+appropriate\s+box", r"check\s+(?:box\s+)?if\s+the\s+aggregate",
        r"sec\s+use\s+only", r"source\s+of\s+funds", r"citizenship\s+or\s+place",
        r"sole\s+voting\s+power", r"shared\s+voting\s+power", r"sole\s+dispositive\s+power",
        r"shared\s+dispositive\s+power", r"check\s+(?:box\s+)?if\s+disclosure",
        r"cusip\s+no", r"\bitem\s+1\b",
    ]) + ")"
)  # fmt: skip
_SEE = re.compile(
    r"(?i)\(\s*see[^)]{0,80}\)|\bsee\s+(?:item|row|footnote|note)s?\s*[\w().,]{0,12}"
    r"|\(\s*(?:items?|rows?|footnotes?|notes?)\s*[\w.,\s]{0,12}\)"
)
_ROWNUM_TAIL = re.compile(r"(?<=\s)\(?\d{1,2}\s*[\.\)]?\s*$")  # the next row's number
_NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?")
_PCT_NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d+)?|\.\d+)\s*%")
TYPE_CODES = ("IA", "IN", "CO", "PN", "HC", "BD", "BK", "IC", "IV", "EP", "SA", "CP", "FI", "OO")
_TYPE_RE = re.compile(r"\b(" + "|".join(TYPE_CODES) + r")\b")


def _region(text: str, start: int, cap: int = 400) -> str:
    """Text from ``start`` up to the next cover-page caption (at most ``cap`` characters)."""
    seg = text[start : start + cap]
    m = _C_ANY.search(seg)
    return seg[: m.start()] if m else seg


def _clean_value(region: str) -> str:
    v = _SEE.sub(" ", region).strip(" :-*|\t")
    return _ROWNUM_TAIL.sub("", v).strip(" .")


_NONE = re.compile(r"(?i)^(?:none|nil|zero)\b")


def parse_shares(region: str) -> float | None:
    v = _clean_value(region)
    if _NONE.match(v):
        return 0.0
    m = _NUM.search(v)
    if m is None:
        return None
    return float(m.group(1).replace(",", ""))


_UNDER = re.compile(r"(?i)(?:<|less\s+than|under)\s*$")


def parse_percent(region: str) -> float | None:
    """The first percentage of ``region``. "Less than 5%" gives 4.99, not 5: that holder has
    left the 5% owners."""
    v = _clean_value(region)
    if _NONE.match(v):
        return 0.0
    m = _PCT_NUM.search(v) or _NUM.search(v)
    if m is None:
        return None
    s = m.group(0).replace("%", "").replace(",", "").strip()
    try:
        x = float(s)
    except ValueError:
        return None
    if x == 5.0 and _UNDER.search(v[: m.start()]):
        return 4.99
    return x if 0 <= x <= 100 else None


def parse_type(region: str) -> list[str]:
    v = _SEE.sub(" ", region[:120])
    return list(dict.fromkeys(_TYPE_RE.findall(v)))


def parse_name(region: str) -> str | None:
    v = re.sub(
        r"(?i)(?:s\.?\s*s\.?\s+or\s+)?i\.?\s*r\.?\s*s\.?\s+identification\s+nos?\.?"
        r"(?:\s+of\s+(?:the\s+)?above\s+persons?)?(?:\s*\(\s*entities\s+only\s*\))?",
        " ", region,
    )  # fmt: skip
    v = re.sub(r"\b\d{2}-\d{7}\b", " ", v)  # EIN
    v = _clean_value(re.sub(r"[|\t]", " ", v))
    v = re.sub(r"^[\s:.\-\d)]+", "", v)
    v = flat(v)
    return v[:200] or None


def parse_covers(text: str) -> list[dict]:
    """One dict per cover page (name, type, shares, percent) of a flattened schedule."""
    names = [m for m in re.finditer(r"(?i)" + _C_NAME, text)]
    covers = []
    for i, m in enumerate(names):
        end = names[i + 1].start() if i + 1 < len(names) else min(len(text), m.end() + 6000)
        seg = text[m.start() : end]
        agg = re.search(r"(?i)" + _C_AGG, seg)
        pct = re.search(r"(?i)" + _C_PCT, seg)
        if agg is None and pct is None:
            continue
        typ = re.search(r"(?i)" + _C_TYPE, seg)
        covers.append(
            {
                "name": parse_name(_region(seg, m.end() - m.start(), 300)),
                "shares": parse_shares(_region(seg, agg.end())) if agg else None,
                "percent": parse_percent(_region(seg, pct.end())) if pct else None,
                "type": parse_type(_region(seg, typ.end(), 160)) if typ else [],
            }
        )
    return covers


def parse_item5_ownership(text: str) -> dict | None:
    """Fallback for 13D amendments that restate items only: the aggregate stake as written
    in Item 5 ("... beneficially own in the aggregate 12,345,678 Shares, representing
    approximately 5.6% ...")."""
    m = _ITEM5.search(text) or _ITEM5_LOOSE.search(text)
    if m is None:
        return None
    seg = text[m.end() : m.end() + 4000]
    a = re.search(r"(?i)aggregate", seg)
    seg2 = seg[a.start() :] if a else seg
    p = _PCT_NUM.search(seg2)
    if p is None:
        return None
    pct = parse_percent(p.group(0))
    sh = re.findall(r"(\d{1,3}(?:,\d{3})+)\s+(?:shares|common|class)", seg2[: p.start() + 40], re.I)
    return {
        "name": None,
        "shares": float(sh[-1].replace(",", "")) if sh else None,
        "percent": pct,
        "type": [],
    }


def parse_body_ownership(text: str) -> dict | None:
    """Fallback for schedules without parsable cover pages: the 13G Item 4 "(a) Amount
    beneficially owned ... (b) Percent of class" answers."""
    a = re.search(r"(?i)amount\s+beneficially\s+owned\s*:?", text)
    p = re.search(r"(?i)percent\s+of\s+class\s*:?", text)
    if a is None and p is None:
        return None
    return {
        "name": None,
        "shares": parse_shares(text[a.end() : a.end() + 200]) if a else None,
        "percent": parse_percent(text[p.end() : p.end() + 120]) if p else None,
        "type": [],
    }


_CUSIP_TOKEN = r"([0-9A-Z]{3}\s?[0-9A-Z]{3}\s?[0-9A-Z]{2}\s?[0-9A-Z]?)"


def parse_cusip(text: str) -> str | None:
    """The subject class's CUSIP from the front page ("... (CUSIP Number)") or "CUSIP No."."""
    from veyra.sec.holdings13f import normalize_cusip

    head = text[:15000]
    m = re.search(r"(?i)\(\s*CUSIP\s+Numbers?\s*\)", head)
    cands = []
    if m:
        cands += re.findall(r"(?<![0-9A-Za-z])" + _CUSIP_TOKEN + r"(?![0-9A-Za-z])",
                            head[max(0, m.start() - 120) : m.start()])  # fmt: skip
        cands = cands[-1:]
    mm = re.search(r"(?i)CUSIP\s*(?:No\.?|Number|#)?\s*[:.]?\s*" + _CUSIP_TOKEN, head)
    if mm:
        cands.append(mm.group(1))
    for c in cands:
        c = c.replace(" ", "")
        if len(c) >= 8 and re.search(r"\d", c):
            return normalize_cusip(c)
    return None


_AMEND = re.compile(r"(?i)amendment\s+no\.?\s*:?\s*(\d{1,3})")
_MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
)}  # fmt: skip


def parse_date_text(s: str) -> date | None:
    """The last date written in ``s`` ("December 23, 2007", "12/23/2007", "2007-12-23")."""
    found: list[tuple[int, date]] = []
    for m in re.finditer(r"(?i)\b([a-z]{3,9})\.?\s+(\d{1,2}),?\s+(\d{4})", s):
        mon = next((v for k, v in _MONTHS.items() if k.startswith(m[1].lower())), None)
        if mon and len(m[1]) >= 3:
            with contextlib.suppress(ValueError):
                found.append((m.start(), date(int(m[3]), mon, int(m[2]))))
    for m in re.finditer(r"\b(\d{1,2})/(\d{1,2})/(\d{2,4})\b", s):
        y = int(m[3]) + (2000 if len(m[3]) == 2 else 0)
        with contextlib.suppress(ValueError):
            found.append((m.start(), date(y, int(m[1]), int(m[2]))))
    for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b", s):
        with contextlib.suppress(ValueError):
            found.append((m.start(), date(int(m[1]), int(m[2]), int(m[3]))))
    return max(found)[1] if found else None


def parse_event_date(text: str) -> date | None:
    m = re.search(r"(?i)\(\s*date\s+of\s+event", text[:20000])
    return parse_date_text(text[max(0, m.start() - 160) : m.start()]) if m else None


# --- Item 4 and activist flags -------------------------------------------------------------

_ITEM4 = re.compile(
    r"(?i)\bitem\s*(?:no\.?\s*)?4\s*[\.:\-–—]*\s*(?:\(?\s*\w?\s*\)?\s*)?"
    r"purpose\s+of\s+(?:the\s+)?transactions?"
)
_ITEM4_LOOSE = re.compile(r"(?i)\bitem\s*(?:no\.?\s*)?4\s*[\.:\-–—]")
_ITEM5 = re.compile(
    r"(?i)\bitem\s*(?:no\.?\s*)?5\s*[\.:\-–—]*\s*(?:\(?\s*\w?\s*\)?\s*)?interests?\b"
)
_ITEM5_LOOSE = re.compile(r"(?i)\bitem\s*(?:no\.?\s*)?5\s*[\.:\-–—]")


def item4(text: str) -> str | None:
    """Item 4 (Purpose of Transaction) of a flattened 13D, or None if not found."""
    m = _ITEM4.search(text) or _ITEM4_LOOSE.search(text)
    if m is None:
        return None
    rest = text[m.end() :]
    e = _ITEM5.search(rest) or _ITEM5_LOOSE.search(rest)
    body = rest[: e.start()] if e else rest[:ITEM4_CHARS]
    return body.strip(" .:-")[:ITEM4_CHARS] or None


_BOILER = re.compile(
    r"(?i)extraordinary\s+corporate\s+transaction|\(a\)\s*(?:through|-|to|–)\s*\(j\)"
    r"|clauses?\s+\(a\)|paragraphs?\s+\(a\)|subparagraphs?\s+\(a\)|items?\s+\(a\)"
    r"|plans?\s+or\s+proposals?|no\s+(?:present\s+|current\s+)?(?:plans?|intention)"
    r"|not\s+(?:currently\s+)?have\s+any\s+(?:present\s+)?(?:plans?|intention)"
    r"|reserves?\s+the\s+right|may,?\s+(?:from\s+time\s+to\s+time|at\s+any\s+time)"
    r"|may\s+in\s+the\s+future|depending\s+(?:up)?on\s+(?:various|market|overall|the\s+price"
    r"|its\s+evaluation|their\s+evaluation|such\s+factors)|intends?\s+to\s+review"
    r"|on\s+a\s+continuing\s+basis|consider\s+(?:their|its)\s+(?:position|options)"
)
ACTIVIST_FLAGS = {
    "flag_board": r"board\s+representation|board\s+seats?|seats?\s+on\s+the\s+(?:issuer'?s?\s+)?board"
    r"|nominat\w*\s+(?:\w+\s+){0,5}(?:directors?|candidates?|individuals?|slate|nominees?)"
    r"|director\s+(?:candidates?|nominees?)|slate\s+of|proxy\s+(?:contest|fight)"
    r"|solicit\w*\s+(?:of\s+)?proxies|consent\s+solicitation|special\s+meeting"
    r"|(?:cooperation|nomination|settlement|standstill)\s+agreement"
    r"|appoint\w*\s+(?:\w+\s+){0,5}to\s+the\s+board|reconstitut\w+\s+the\s+board"
    r"|declassif\w+",
    "flag_strategic": r"strategic\s+alternatives?|strategic\s+review|review\s+of\s+strategic"
    r"|spin[\s-]?off|separation\s+of|divest\w*|break[\s-]?up|split\s+(?:up|the\s+company)"
    r"|explore\s+(?:a\s+|the\s+)?(?:possible\s+|potential\s+)?(?:sale|strategic)",
    "flag_sale": r"sale\s+of\s+the\s+(?:company|issuer)|sell\s+the\s+(?:company|issuer)"
    r"|(?:acquisition|merger|buyout|going[\s-]private|take[\s-]private)\s+proposal"
    r"|proposal\s+to\s+acquire|offer\s+to\s+(?:acquire|purchase)\s+(?:all|the\s+(?:company|issuer))"
    r"|acquire\s+all\s+(?:of\s+)?the\s+(?:outstanding|remaining)|non[\s-]?binding\s+(?:proposal|indication|offer)"
    r"|indication\s+of\s+interest|take\s+the\s+(?:company|issuer)\s+private|go\s+private"
    r"|sale\s+process|sell\s+itself|be\s+sold|potential\s+acquirers?",
    "flag_buyback": r"repurchas\w+|buy[\s-]?backs?|return\w*\s+(?:of\s+)?capital|special\s+dividend"
    r"|capital\s+allocation|self[\s-]tender|dutch\s+auction",
    "flag_management": r"(?:replac\w*|remov\w*|chang\w*\s+(?:in|to|of)|new|terminat\w*)\s+"
    r"(?:the\s+|its\s+|current\s+|the\s+issuer'?s\s+|the\s+company'?s\s+)?"
    r"(?:chief\s+executive|ceo|cfo|chair\w*|senior\s+management|management\s+team|management|leadership)"
    r"|executive\s+compensation|compensation\s+practices|succession",
    # not activism: an agreed deal (the acquirer's or a voting-agreement 13D), to set apart
    "flag_deal": r"merger\s+agreement|agreement\s+and\s+plan\s+of\s+merger|voting\s+agreement"
    r"|support\s+agreement|tender\s+offer",
    "flag_engagement": r"letter\s+to\s+the\s+(?:board|company|issuer|ceo|chair\w*)"
    r"|(?:sent|delivered|issued)\s+(?:a|an\s+open)\s+letter|open\s+letter|press\s+release"
    r"|(?:met|meeting|meetings)\s+with\s+(?:\w+\s+){0,3}(?:management|board|directors|ceo)"
    r"|(?:discussions?|conversations?)\s+with\s+(?:\w+\s+){0,3}(?:management|board|issuer|company)",
}
_FLAG_RE = {k: re.compile(r"(?i)" + v) for k, v in ACTIVIST_FLAGS.items()}
_SENT = re.compile(r"(?<=[.;])\s+(?=[A-Z(\"“])")


def activist_flags(item4_text: str | None) -> dict[str, bool | None]:
    """Activist-intent flags from Item 4 sentences, boilerplate sentences dropped."""
    if not item4_text:
        return {k: None for k in ACTIVIST_FLAGS}
    sents = [s for s in _SENT.split(item4_text) if not _BOILER.search(s)]
    body = " ".join(sents)
    return {k: bool(r.search(body)) for k, r in _FLAG_RE.items()}


# --- known activists (hand list: hindsight in its selection, use as a filter, not a signal) --

KNOWN_ACTIVISTS = (
    "icahn", "elliott associates", "elliott international", "elliott investment management",
    "pershing square", "starboard value", "third point", "trian fund", "trian partners",
    "valueact", "jana partners", "sachem head", "corvex", "engaged capital", "land & buildings",
    "legion partners", "marcato", "barington", "relational investors", "glenview capital",
    "mantle ridge", "cevian", "ancora", "blue harbour", "carlson capital", "greenlight capital",
    "harbinger capital", "macellum", "politan", "scopia", "hudson executive", "impactive",
    "irenic", "elliott management", "biglari", "steel partners", "gamco", "gabelli funds",
    "clinton group", "lion point", "voce capital", "bulldog investors", "western investment",
    "anson funds", "oasis management", "hestia capital", "inclusive capital", "eminence capital",
)  # fmt: skip


def known_activist(names: Iterable[str | None]) -> bool:
    low = " ".join(n.lower() for n in names if n)
    return any(a in low for a in KNOWN_ACTIVISTS)


# --- structured XML schedules (2024-12-19 on) ---------------------------------------------


def _float(x: str | None) -> float | None:
    try:
        return float(x.replace(",", "").replace("%", "")) if x else None
    except ValueError:
        return None


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_xml_schedule(xml: str) -> dict | None:
    """Cover pages, CUSIP, amendment number, event date and Item 4 of a structured
    SCHEDULE 13D / 13G (``primary_doc.xml``). Element names are matched without namespace."""
    import xml.etree.ElementTree as ET

    m = re.search(r"<\?xml.*", xml, re.S) or re.search(r"<edgarSubmission.*", xml, re.S)
    if m is None:
        return None
    body = re.sub(r"</XML>.*", "", m.group(0), flags=re.S | re.I)
    try:
        root = ET.fromstring(body.encode("utf-8"))
    except ET.ParseError:
        return None

    def first(node, *names):
        for el in node.iter():
            if _local(el.tag) in names and (el.text or "").strip():
                return el.text.strip()
        return None

    covers = []
    for el in root.iter():
        tag = _local(el.tag)
        if tag in ("coverPageHeaderReportingPersonDetails", "reportingPersonInfo"):
            num = first(
                el,
                "aggregateAmountOwned",
                "reportingPersonBeneficiallyOwnedAggregateNumberOfShares",
            )
            pct = first(el, "classPercent", "percentOfClass")
            types = [
                (x.text or "").strip()
                for x in el.iter()
                if _local(x.tag) in ("typeOfReportingPerson", "reportingPersonType")
            ]
            name = first(el, "reportingPersonName", "nameOfReportingPerson")
            if name is None and tag == "coverPageHeaderReportingPersonDetails":
                continue
            covers.append(
                {
                    "name": name,
                    "shares": _float(num),
                    "percent": _float(pct)
                    if _float(pct) is not None
                    else (parse_percent(pct) if pct else None),
                    "type": [t for t in types if t],
                }
            )
    amend = first(root, "amendmentNo")
    purpose = first(root, "transactionPurpose", "purposeOfTransaction")
    event = first(root, "dateOfEvent", "eventDateRequiresFilingThisStatement")
    ev = None
    if event:
        ev = parse_date_text(event.replace(".", "/")) or parse_date_text(event)
    return {
        "covers": covers,
        "cusip": first(root, "issuerCUSIP", "cusipNumber", "issuerCusip", "issuerCusipNumber"),
        "amendment_no": int(amend) if amend and amend.isdigit() else None,
        "event_date": ev,
        "item4": purpose[:ITEM4_CHARS] if purpose else None,
    }


# --- one filing --------------------------------------------------------------------------


def _main_document(docs: list[tuple[str, str]]) -> tuple[str, str] | None:
    for typ, body in docs:
        if typ.startswith(("SC 13", "SCHEDULE 13")):
            return typ, body
    return docs[0] if docs else None


def parse_filing(text: str) -> tuple[dict, list[dict]]:
    """(filing row, cover-page rows) of a complete submission text."""
    from veyra.sec.holdings13f import normalize_cusip

    header, docs = split_submission(text)
    h = parse_header(header)
    form = h["form"] or ""
    main = _main_document(docs)
    raw = main[1] if main else ""
    xmlish = "<edgarSubmission" in raw[:3000] or (
        raw.lstrip().startswith("<XML>") and "edgarSubmission" in raw[:5000]
    )
    covers: list[dict] = []
    cusip = amend = event = it4 = None
    method = None
    if xmlish:
        x = parse_xml_schedule(raw)
        if x is not None:
            covers, it4 = x["covers"], x["item4"]
            cusip = normalize_cusip(x["cusip"]) if x["cusip"] else None
            amend, event, method = x["amendment_no"], x["event_date"], "xml"
    if method is None:
        txt = flat(doc_text(raw))
        covers = parse_covers(txt)
        method = "cover"
        if not any(c["percent"] is not None or c["shares"] is not None for c in covers):
            fb = parse_item5_ownership if "13D" in form else parse_body_ownership
            b = fb(txt)
            if b is not None and (b["percent"] is not None or b["shares"] is not None):
                covers, method = [b], "item5" if "13D" in form else "body"
        cusip = parse_cusip(txt)
        am = _AMEND.search(txt[:5000])
        amend = int(am.group(1)) if am else None
        event = parse_event_date(txt)
        if "13D" in form:
            it4 = item4(txt)
            if it4 is None:  # the purpose sometimes sits in an exhibit-free second document
                for typ, body in docs[1:]:
                    if typ.startswith("EX"):
                        continue
                    it4 = item4(flat(doc_text(body)))
                    if it4:
                        break
    pcts = [c for c in covers if c["percent"] is not None]
    top = max(pcts, key=lambda c: c["percent"]) if pcts else None
    shares_any = [c["shares"] for c in covers if c["shares"] is not None]
    types = list(dict.fromkeys(t for c in covers for t in c["type"]))
    is13d = "13D" in form
    flags = activist_flags(it4) if is13d else {k: None for k in ACTIVIST_FLAGS}
    names = [c["name"] for c in covers] + h["filer_names"]
    row = {
        **{k: h[k] for k in ("accn", "form", "filed", "accepted_et", "subject_name",
                             "subject_cik", "filer_names", "filer_ciks", "group_members")},
        "schedule": "13D" if is13d else "13G",
        "amendment": form.endswith("/A"),
        "amendment_no": amend,
        "cusip": cusip,
        "event_date": event,
        "n_persons": len(covers),
        "percent": top["percent"] if top else None,
        "shares": (top["shares"] if top and top["shares"] is not None
                   else (max(shares_any) if shares_any else None)),
        "person_types": types,
        "parse_method": method if (top or shares_any) else None,
        "item4": it4,
        **flags,
        "known_activist": known_activist(names),
    }  # fmt: skip
    persons = [
        {"accn": h["accn"], "order": i, "name": c["name"], "type": ",".join(c["type"]) or None,
         "shares": c["shares"], "percent": c["percent"]}
        for i, c in enumerate(covers)
    ]  # fmt: skip
    return row, persons


def parse_path(path: Path) -> tuple[dict, list[dict]] | None:
    try:
        with gzip.open(path, "rb") as fh:
            text = fh.read().decode("utf-8", errors="replace")
        return parse_filing(text)
    except Exception as e:  # noqa: BLE001 - one bad document must not stop a build
        log.warning("stakes: cannot parse %s: %s", path.name, e)
        return None


# --------------------------------------------------------------------------------------------
# Build: one row per (filing, security), point in time
# --------------------------------------------------------------------------------------------

FILING_SCHEMA = {
    "accn": pl.String, "form": pl.String, "filed": pl.Date, "accepted_et": pl.String,
    "subject_name": pl.String, "subject_cik": pl.String, "filer_names": pl.List(pl.String),
    "filer_ciks": pl.List(pl.String), "group_members": pl.List(pl.String),
    "schedule": pl.String, "amendment": pl.Boolean, "amendment_no": pl.Int32,
    "cusip": pl.String, "event_date": pl.Date, "n_persons": pl.Int32, "percent": pl.Float64,
    "shares": pl.Float64, "person_types": pl.List(pl.String), "parse_method": pl.String,
    "item4": pl.String, **{k: pl.Boolean for k in ACTIVIST_FLAGS}, "known_activist": pl.Boolean,
}  # fmt: skip
PERSON_SCHEMA = {
    "accn": pl.String, "order": pl.Int32, "name": pl.String, "type": pl.String,
    "shares": pl.Float64, "percent": pl.Float64,
}  # fmt: skip


def parse_all(
    paths: list[Path] | None = None, workers: int = 8
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Parse every downloaded submission (in parallel processes)."""
    from concurrent.futures import ProcessPoolExecutor

    paths = downloaded() if paths is None else paths
    rows, persons = [], []
    if workers > 1 and len(paths) > 200:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            results = list(ex.map(parse_path, paths, chunksize=64))
    else:
        results = [parse_path(p) for p in paths]
    for r in results:
        if r is None:
            continue
        rows.append(r[0])
        persons.extend(r[1])
    f = pl.DataFrame(rows, schema=FILING_SCHEMA, orient="row") if rows else pl.DataFrame(
        schema=FILING_SCHEMA)  # fmt: skip
    p = pl.DataFrame(persons, schema=PERSON_SCHEMA, orient="row") if persons else pl.DataFrame(
        schema=PERSON_SCHEMA)  # fmt: skip
    return f, p


def _accepted_utc(f: pl.DataFrame, cands: pl.DataFrame | None) -> pl.Expr:
    """EDGAR acceptance time (UTC): the submissions page's, else the header's Eastern time."""
    hdr = (
        pl.col("accepted_et")
        .str.to_datetime("%Y%m%d%H%M%S", strict=False)
        .dt.replace_time_zone("America/New_York", ambiguous="earliest", non_existent="null")
        .dt.convert_time_zone("UTC")
    )
    if cands is None:
        return hdr
    return pl.coalesce(pl.col("accepted_sub"), hdr)


def add_known(f: pl.DataFrame, cands: pl.DataFrame | None = None) -> pl.DataFrame:
    """``accepted`` (UTC) and ``known``: the 15:30 rule on acceptance (never before the filing
    date), rolled forward to a session; the session after the filing date without a time
    (``veyra.sec.events.known_expr``)."""
    from veyra.sec.events import known_expr

    if cands is not None:
        acc = cands.select("accn", pl.col("accepted").alias("accepted_sub")).drop_nulls()
        f = f.join(acc.unique("accn"), on="accn", how="left")
    f = f.with_columns(_accepted_utc(f, cands).alias("accepted"))
    f = f.with_columns(known_expr().alias("known"))
    return f.drop([c for c in ("accepted_sub",) if c in f.columns])


def map_securities(f: pl.DataFrame) -> pl.DataFrame:
    """One row per (filing, security) for subjects that are our companies. A cover-page
    CUSIP that ``cusip_map`` assigns to one of the company's lines pins the class."""
    from veyra.sec.holdings13f import CUSIP_MAP_PATH, map_intervals
    from veyra.sec.insider import security_map

    smap = security_map()
    m = (
        f.join(smap, left_on="subject_cik", right_on="issuer_cik", how="inner")
        .filter(
            (pl.col("lo").is_null() | (pl.col("filed") >= pl.col("lo")))
            & (pl.col("hi").is_null() | (pl.col("filed") <= pl.col("hi")))
        )
        .drop("lo", "hi")
    )
    # a reorganised company's new line keeps the master CIK: use each line only in its life
    life = pl.read_parquet(
        config.DATA_DIR / "clean" / "security_master.parquet",
        columns=["security_id", "first_date", "last_date"],
    )
    m = (
        m.join(life, on="security_id", how="left")
        .filter(
            pl.col("first_date").is_null()
            | pl.col("filed").is_between(
                pl.col("first_date") - timedelta(days=LIFE_SLACK_DAYS),
                pl.col("last_date") + timedelta(days=LIFE_SLACK_DAYS),
            )
        )
        .drop("first_date", "last_date")
    )
    iv = map_intervals(pl.read_parquet(CUSIP_MAP_PATH))
    # a CUSIP's securities, ignoring validity dates (a filing may predate 13F data, 2013)
    cus = iv.select("cusip", pl.col("security_id").alias("cusip_sid")).unique()
    m = m.join(cus, on="cusip", how="left")
    hit = (
        m.filter(pl.col("cusip_sid") == pl.col("security_id"))
        .select("accn", "security_id")
        .unique()
        .with_columns(pl.lit(True).alias("class_match"))
    )
    m = m.drop("cusip_sid").unique(["accn", "security_id"])
    m = m.join(hit, on=["accn", "security_id"], how="left").with_columns(
        pl.col("class_match").fill_null(False)
    )
    pinned = hit.select("accn").unique().with_columns(pl.lit(True).alias("_pinned"))
    m = m.join(pinned, on="accn", how="left")
    return m.filter(pl.col("_pinned").is_null() | pl.col("class_match")).drop("_pinned")


def add_switches(df: pl.DataFrame) -> pl.DataFrame:
    """Per (security, filer): the previous schedule of the same filer, a 13G->13D or 13D->13G
    switch, and whether the stake fell below 5% (an exit)."""
    df = df.sort("security_id", "filer_cik", "accepted", "filed", "accn")
    prev = pl.col("schedule").shift(1).over("security_id", "filer_cik")
    return df.with_columns(
        prev.alias("prev_schedule"),
        pl.when((prev == "13G") & (pl.col("schedule") == "13D"))
        .then(pl.lit("G_to_D"))
        .when((prev == "13D") & (pl.col("schedule") == "13G"))
        .then(pl.lit("D_to_G"))
        .alias("switch"),
        (pl.col("percent") < 5.0).alias("below5"),
        # items-only amendments restate no stake: carry the filer's last stated one
        pl.col("percent").forward_fill().over("security_id", "filer_cik").alias("percent_last"),
        pl.col("shares").forward_fill().over("security_id", "filer_cik").alias("shares_last"),
    )


def build(paths: list[Path] | None = None, workers: int = 8) -> pl.DataFrame:
    """Parse, date and map every downloaded filing; write ``stakes_filings.parquet`` (one
    row per filing and security) and ``stakes_persons.parquet`` (every cover page)."""
    f, persons = parse_all(paths, workers)
    cands = pl.read_parquet(TARGETS_PATH, columns=["accn", "accepted"]) if (
        TARGETS_PATH.exists()) else None  # fmt: skip
    f = add_known(f, cands)
    f = (
        f.with_columns(
            pl.coalesce(pl.col("filer_ciks").list.first(), pl.lit("?")).alias("filer_cik"),
            pl.coalesce(pl.col("filer_names").list.first(), pl.lit(None, pl.String)).alias(
                "filer_name"
            ),
            (pl.col("event_date") <= pl.col("filed")).alias("_ev_ok"),
        )
        .with_columns(pl.when(pl.col("_ev_ok")).then(pl.col("event_date")).alias("event_date"))
        .drop("_ev_ok")
    )
    out = add_switches(map_securities(f))
    first = ["security_id", "accn", "form", "schedule", "amendment", "amendment_no", "filed",
             "accepted", "known", "event_date", "subject_cik", "subject_name", "filer_cik",
             "filer_name", "percent", "shares", "cusip", "class_match", "person_types",
             "n_persons", "below5", "prev_schedule", "switch", "known_activist",
             *ACTIVIST_FLAGS]  # fmt: skip
    out = out.select(first + [c for c in out.columns if c not in first]).sort(
        "security_id", "known", "accn"
    )
    write_parquet_atomic(out, FILINGS_PATH)
    write_parquet_atomic(persons, PERSONS_PATH)
    log.info(
        "stakes: %d filings parsed, %d rows on %d securities; percent for %.1f%%",
        f.height, out.height, out["security_id"].n_unique(),
        100 * out["percent"].is_not_null().mean() if out.height else 0.0,
    )  # fmt: skip
    return out


def parse_rates(df: pl.DataFrame | None = None) -> pl.DataFrame:
    """Share of filings with a percent, shares, CUSIP, and (13D originals) Item 4, by year
    and schedule."""
    df = pl.read_parquet(FILINGS_PATH) if df is None else df
    d = df.unique("accn")
    return (
        d.group_by(pl.col("filed").dt.year().alias("year"), "schedule")
        .agg(
            pl.len().alias("n"),
            pl.col("percent").is_not_null().mean().alias("percent"),
            pl.col("shares").is_not_null().mean().alias("shares"),
            pl.col("cusip").is_not_null().mean().alias("cusip"),
            pl.col("item4").is_not_null().filter(~pl.col("amendment")).mean().alias("item4_orig"),
            pl.col("accepted").is_not_null().mean().alias("accepted"),
        )
        .sort("year", "schedule")
    )


# --------------------------------------------------------------------------------------------
# Point-in-time views
# --------------------------------------------------------------------------------------------


def holders_asof(
    asof: date,
    min_percent: float = 5.0,
    max_age_days: int | None = 3 * 365,
    df: pl.DataFrame | None = None,
) -> pl.DataFrame:
    """Current 5%+ holders as of ``asof`` (a session; rows ``known`` by then): for each
    (security, filer) the latest filing, kept if its percent is at least ``min_percent``.

    A 13G holder need not amend while nothing changes, so old filings stay current; with
    ``max_age_days`` a stake not refreshed for that long is dropped (default 3 years: a
    holder who sold below 5% must say so, but some never do). Filings without a parsed
    percent (amendments that restate items only) carry the filer's last stated percent."""
    df = pl.read_parquet(FILINGS_PATH) if df is None else df
    cur = (
        df.filter(pl.col("known") <= asof)
        .sort("known", "accepted", "accn")
        .unique(["security_id", "filer_cik"], keep="last")
    )
    if max_age_days is not None:
        cur = cur.filter(pl.col("known") >= asof - pl.duration(days=max_age_days))
    cur = cur.filter(pl.col("percent_last").is_null() | (pl.col("percent_last") >= min_percent))
    return cur.select(
        "security_id", "filer_cik", "filer_name", "schedule", "form",
        pl.col("percent_last").alias("percent"), pl.col("shares_last").alias("shares"),
        "filed", "known", "accn", "known_activist",
        (pl.lit(asof) - pl.col("known")).dt.total_days().alias("age_days"),
    ).sort("security_id", "percent", descending=[False, True], nulls_last=True)  # fmt: skip


def holder_summary(asof: date, df: pl.DataFrame | None = None) -> pl.DataFrame:
    """Per security as of ``asof``: number of 5%+ holders, their summed percent, and how many
    file 13D (active) or are known activists."""
    h = holders_asof(asof, df=df)
    return h.group_by("security_id").agg(
        pl.len().alias("n_holders"),
        pl.col("percent").sum().alias("sum_percent"),
        (pl.col("schedule") == "13D").sum().alias("n_13d"),
        pl.col("known_activist").sum().alias("n_activist"),
    )


def update(
    max_priority: int | None = None,
    max_minutes: float | None = None,
    full_index: bool = True,
    workers: int = 6,
) -> pl.DataFrame:
    """Rank targets (cached submissions pages, plus the 2004-2007 full index), fetch what is
    missing in priority order within ``max_minutes``, then rebuild the tables. One SEC client
    at ``MAX_RPS``; safe to stop and rerun at any point."""
    from veyra.sec.client import SecClient

    with SecClient(max_rps=MAX_RPS) as client:
        tg = build_targets(client if full_index else None)
        download(tg, max_priority=max_priority, max_minutes=max_minutes, client=client,
                 workers=workers)  # fmt: skip
    return build()
