"""Federal contract awards: DoD daily contract announcements and USAspending obligations.

**(a) DoD daily announcements.** Each business day around 17:00 ET the Department of Defense
publishes every contract action of $7.5 million or more (defense.gov/News/Contracts; the
threshold was $6.5M before 2018, $7M before 2020). defense.gov's CDN (Akamai) refuses
non-browser clients with HTTP 403, so pages are read from the Internet Archive's copies:
the Wayback CDX index lists every archived page, and ``web.archive.org/web/<ts>id_/<url>``
returns the page as archived, byte for byte. Two URL schemes exist:

- ``defense.gov/contracts/contract.aspx?contractid=N`` (N up to about 5,600, through
  2015), with the header "FOR RELEASE AT 5 p.m. ET ... No. 029-10 January 14, 2010";
- ``defense.gov/News/Contracts/Contract/Article/N/`` (from late 2015), titled
  "Contracts For Nov. 9, 2016".

Raw pages are kept gzipped in ``data/raw/alt/gov/dod/pages/``; the CDX listing in
``dod/index.parquet``. Days the Archive never captured are missing (coverage by year is in
the report of ``dod_build``).

**Point in time.** Pages are released at 5 p.m. ET ("FOR RELEASE AT 5 p.m. ET" on every
pre-2016 page; the post-2016 pages are posted in the late afternoon), after the 15:30
decision, so an award announced on day d is ``known`` on the next session. Corrections
("CORRECTION: The contract announced on ...") are kept as their own rows, dated by the page
that carries them.

**Parsing.** A page is a list of paragraphs under agency headings (ARMY, NAVY, AIR FORCE,
DEFENSE LOGISTICS AGENCY, ...). An award paragraph names one or more awardees
("Company, City, State (contract no.)", separated by ";"), then "is being/has been/was
awarded" and a dollar amount. One row per awardee: ``company`` (text before the first
comma), ``amount`` (the first dollar figure: the face value, for multiple-award contracts
the combined ceiling shared by ``n_awardees``), ``modification``, ``multiple_award``,
``small_business`` (the asterisk DoD puts after small businesses), ``agency``, contract
numbers and the paragraph text.

**(b) USAspending.gov.** See ``usaspending_*`` below.
"""

from __future__ import annotations

import logging
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, timedelta
from pathlib import Path

import polars as pl
from selectolax.lexbor import LexborHTMLParser as HTMLParser

from veyra.alt import names as nm
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

DOD_DIR = nm.RAW_DIR / "dod"
DOD_PAGES = DOD_DIR / "pages"
DOD_INDEX = DOD_DIR / "index.parquet"
DOD_FAILED = DOD_DIR / "failed.parquet"
DOD_CLEAN = nm.CLEAN_DIR / "dod_contracts.parquet"
DOD_DAYS = nm.CLEAN_DIR / "dod_pages.parquet"

CDX = "https://web.archive.org/cdx/search/cdx"
WAYBACK = "https://web.archive.org/web/{ts}id_/{url}"
OLD_PREFIXES = [
    "defense.gov/contracts/contract.aspx",
    "archive.defense.gov/contracts/contract.aspx",
]
NEW_PREFIX = "defense.gov/News/Contracts/Contract/Article/"
WAYBACK_PAUSE = 1.5  # seconds after each Wayback request: 3 workers stay under 2 a second
MAX_AMOUNT = 1e11  # no single DoD announcement exceeds $100B; larger parses are errors
OLD_MIN_ID = 2550  # about January 2004; ids rise by one per business day (4200 = 2010-01-14)

# --------------------------------------------------------------------------------------
# Index and download


def _cdx(c, prefix: str) -> list[list[str]]:
    r = nm.get(
        c,
        CDX,
        params={
            "url": prefix,
            "matchType": "prefix",
            "fl": "urlkey,timestamp,original,statuscode,length",
            "filter": "statuscode:200",
            "output": "json",
        },
    )
    rows = r.json()
    return rows[1:] if rows else []


_ID = re.compile(r"(?:article/|contractid=)(\d+)(?:/|$)", re.I)


def dod_index(refresh: bool = False) -> pl.DataFrame:
    """Archived pages per (scheme, id): up to five 200 captures, earliest first."""
    if DOD_INDEX.exists() and not refresh:
        return pl.read_parquet(DOD_INDEX)
    rows = []
    with nm.client(timeout=300) as c:
        for scheme, prefixes in (("old", OLD_PREFIXES), ("new", [NEW_PREFIX])):
            for p in prefixes:
                for urlkey, ts, original, _status, length in _cdx(c, p):
                    m = _ID.search(urlkey)
                    if not m:
                        continue
                    rows.append((scheme, int(m.group(1)), ts, original, int(length or 0)))
    df = (
        pl.DataFrame(rows, schema=["scheme", "id", "ts", "url", "length"], orient="row")
        .filter(pl.col("length") > 3000)  # error and redirect stubs
        .sort("scheme", "id", "ts")
        .group_by("scheme", "id", maintain_order=True)
        .agg(pl.col("ts").head(5), pl.col("url").head(5))
    )
    write_parquet_atomic(df, DOD_INDEX)
    log.info("dod index: %d pages (%s)", df.height, df.group_by("scheme").len().rows())
    return df


def _page_path(scheme: str, pid: int):
    return DOD_PAGES / scheme / f"{pid // 1000:04d}" / f"{pid}.html.gz"


def _fetch_one(c, scheme: str, pid: int, tss: list[str], urls: list[str]) -> str:
    """Download the first capture that parses to a dated page. Returns a status."""
    for ts, url in zip(tss, urls, strict=True):
        try:
            body = nm.get(c, WAYBACK.format(ts=ts, url=url), tries=5, pause=WAYBACK_PAUSE).content
        except nm.Gone:
            continue
        except Exception as e:  # noqa: BLE001 - recorded and retried on the next run
            return f"error: {e}"
        if parse_page(body)[0] is not None:
            nm.write_gz(_page_path(scheme, pid), body)
            return "ok"
    return "unparsed"


def dod_download(
    workers: int = 3, priority_from: date = date(2010, 1, 1), limit: int | None = None
) -> dict[str, int]:
    """Download every indexed page not yet on disk (resumable). Order: old-scheme pages from
    ``priority_from`` on, then the new scheme, then older pages."""
    idx = dod_index()
    first_id = 4200 - (date(2010, 1, 14) - priority_from).days * 252 // 365
    old = idx.filter((pl.col("scheme") == "old") & (pl.col("id") >= OLD_MIN_ID))
    order = pl.concat(
        [
            old.filter(pl.col("id") >= first_id).sort("id"),
            idx.filter(pl.col("scheme") == "new").sort("id"),
            old.filter(pl.col("id") < first_id).sort("id", descending=True),
        ]
    )
    failed = (
        set(pl.read_parquet(DOD_FAILED).select("scheme", "id").iter_rows())
        if DOD_FAILED.exists()
        else set()
    )
    todo = [
        r
        for r in order.iter_rows()
        if not _page_path(r[0], r[1]).exists() and (r[0], r[1]) not in failed
    ]
    if limit:
        todo = todo[:limit]
    log.info("dod download: %d pages to fetch", len(todo))
    counts: dict[str, int] = {}
    bad: list[tuple[str, int, str]] = []
    with nm.client(timeout=120) as c, ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_fetch_one, c, s, i, t, u): (s, i) for s, i, t, u in todo}
        for n, f in enumerate(as_completed(futs), 1):
            st = f.result()
            key = st.split(":")[0]
            counts[key] = counts.get(key, 0) + 1
            if st == "unparsed":
                bad.append((*futs[f], st))
            if n % 100 == 0:
                log.info("dod download: %d/%d %s", n, len(todo), counts)
    if bad:
        prev = pl.read_parquet(DOD_FAILED) if DOD_FAILED.exists() else None
        new = pl.DataFrame(bad, schema=["scheme", "id", "status"], orient="row")
        write_parquet_atomic(pl.concat([prev, new]) if prev is not None else new, DOD_FAILED)
    return counts


# --------------------------------------------------------------------------------------
# Parsing

_MONTHS = {
    m: i + 1
    for i, ms in enumerate(
        [
            ("jan", "january"),
            ("feb", "february"),
            ("mar", "march"),
            ("apr", "april"),
            ("may",),
            ("jun", "june"),
            ("jul", "july"),
            ("aug", "august"),
            ("sep", "sept", "september"),
            ("oct", "october"),
            ("nov", "november"),
            ("dec", "december"),
        ]
    )
    for m in ms
}
_DATE = re.compile(r"\b([A-Z][a-z]{2,8})\.?\s+(\d{1,2}),\s*(\d{4})\b")


def _parse_date(s: str) -> date | None:
    m = _DATE.search(s)
    if not m:
        return None
    mo = _MONTHS.get(m.group(1).lower())
    if not mo:
        return None
    try:
        return date(int(m.group(3)), mo, int(m.group(2)))
    except ValueError:
        return None


_AGENCY = re.compile(r"^[A-Z][A-Z .,&'/()\-]{2,80}$")
_AWARD = re.compile(
    r"\b(?:is|are|was|were|has|have|had)\s+(?:each\s+|all\s+|both\s+)?(?:been\s+)?"
    r"(?:being\s+)?(?:jointly\s+)?awarded\b",
    re.I,
)
_AMOUNT = re.compile(r"\$\s?(\d{1,3}(?:,\s?\d{3})+|\d+)(?:\.(\d+))?(\s*(?:million|billion))?", re.I)
_CONTRACT_NO = re.compile(r"\(([A-Z0-9]{5,7}-\d{2}-[A-Z]-[A-Z0-9]{4,6})\)")
_ANY_CONTRACT = re.compile(r"\b([A-Z0-9]{5,7}-?\d{2}-?[A-Z]-?[A-Z0-9]{4,6})\b")


def _amount(text: str) -> float | None:
    m = _AMOUNT.search(text)
    if not m:
        return None
    v = float(m.group(1).replace(",", "").replace(" ", ""))
    if m.group(2):
        v += float("0." + m.group(2))
    mult = (m.group(3) or "").strip().lower()
    return v * (1e6 if mult == "million" else 1e9 if mult == "billion" else 1.0)


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\xa0", " ").replace("​", "")).strip()


_NOT_A_NAME = re.compile(
    r"\b(companies|contractors|firms|vendors|awardees|small businesses)\b|^(On|In|The following)\b",
    re.I,
)


def _awardees(lead: str) -> list[tuple[str, bool]]:
    """(company, small business) for each "Company, City, State (contract)" in ``lead``."""
    parts = re.split(r";\s*(?:and\s+)?", lead)
    out = []
    for p in parts:
        p = re.sub(r"^\s*(?:and|AND)\s+", "", p.strip())
        p = re.sub(r"^\(?\d+\)\s*", "", p)  # "(1) Company"
        if not p:
            continue
        # company = up to the first comma that is not part of ", Inc." / ", LLC" etc.
        m = re.match(
            r"(.+?(?:,\s*(?:Inc|LLC|L\.L\.C|Ltd|Co|Corp|Corporation|LP|L\.P|LLP|PLLC|N\.A|"
            r"Incorporated|Company|Limited|JV|A Joint Venture)\b\.?)*)\s*\*?\s*,",
            p,
        )
        name = m.group(1) if m else p.split(",")[0]
        cut = m.end() if m else len(p.split(",")[0]) + 1
        small = "*" in p[: cut + 2]  # "Corp.*," and "Corp.,*"
        name = _clean(name.replace("*", ""))
        if 2 <= len(name) <= 150 and not _NOT_A_NAME.search(name):
            out.append((name, small))
    return out


def parse_page(body: bytes | str) -> tuple[date | None, list[dict]]:
    """Release date and award rows of one announcement page."""
    html = nm.decode(body) if isinstance(body, bytes) else body
    tree = HTMLParser(html)
    d = None
    for sel in ("h1.maintitle", "meta[property='og:title']", "title"):
        node = tree.css_first(sel)
        if node is None:
            continue
        txt = node.attributes.get("content") if node.tag == "meta" else node.text()
        if txt and "ontract" in txt:
            d = _parse_date(_clean(txt))
            if d:
                break
    if d is None:  # old scheme: "No. 029-10<br>January 14, 2010"
        m = re.search(
            r"No\.\s*\d{2,4}-\d{2}\s*(?:<br\s*/?>)?\s*([A-Z][a-z]+\.? \d{1,2}, \d{4})", html
        )
        if m:
            d = _parse_date(m.group(1))
    if d is None:
        return None, []
    body_node = (
        tree.css_first("div.body")
        or tree.css_first("div.ntext")
        or tree.css_first("div[itemprop='articleBody']")
        or tree.body
    )
    if body_node is None:
        return d, []
    blocks = []
    for n in body_node.css("p, div"):
        # leaf-ish blocks only: skip containers whose text is mostly in child blocks
        if any(x.tag in ("p", "div") for x in list(n.traverse())[1:]):
            continue
        t = _clean(n.text(separator=""))
        if t:
            blocks.append(t)
    agency = None
    rows: list[dict] = []
    for t in blocks:
        if len(t) < 90 and _AGENCY.match(t) and "$" not in t:
            if t not in ("CONTRACTS", "CONTRACT", "CORRECTION", "CORRECTIONS"):
                agency = t.title() if t.isupper() else t
            continue
        m = _AWARD.search(t)
        if not m or "$" not in t:
            continue
        lead = re.sub(
            r"^On\s+[A-Z][a-z]+\.?\s+\d{1,2}(?:,\s*\d{4})?,\s*(?:the\s+)?", "", t[: m.start()]
        )
        correction = t.upper().startswith("CORRECTION")
        if correction:
            continue  # corrections restate earlier awards: not new information
        who = _awardees(lead)
        if not who:
            continue
        amount = _amount(t[m.start() :]) or _amount(t)
        if amount is not None and not (1e5 <= amount <= MAX_AMOUNT):
            amount = None  # a stray figure (dates, contract counts), not the award
        low = t.lower()
        contract_nos = _CONTRACT_NO.findall(t) or _ANY_CONTRACT.findall(t)
        for company, small in who:
            rows.append(
                {
                    "company": company,
                    "amount": amount,
                    "n_awardees": len(who),
                    "multiple_award": len(who) > 1
                    or "multiple-award" in low
                    or "multiple award" in low,
                    "modification": "modification" in low[: m.end() + 200],
                    "small_business": small,
                    "agency": agency,
                    "contract_numbers": contract_nos,
                    "text": t[:4000],
                }
            )
    return d, rows


# --------------------------------------------------------------------------------------
# Build


def dod_build(matcher: nm.NameMatcher | None = None) -> pl.DataFrame:
    """Parse every page on disk, match awardees to securities, write the clean table."""
    rows = []
    pages = []
    for path in sorted(DOD_PAGES.rglob("*.html.gz")):
        scheme = path.parent.parent.name
        pid = int(path.name.split(".")[0])
        d, rs = parse_page(nm.read_gz(path))
        pages.append((scheme, pid, d, len(rs)))
        for i, r in enumerate(rs):
            rows.append({"scheme": scheme, "page_id": pid, "release_date": d, "seq": i, **r})
    pg = pl.DataFrame(pages, schema=["scheme", "page_id", "release_date", "n_awards"],
                      orient="row")  # fmt: skip
    # one page per release date: the later id wins (re-issued pages)
    pg = pg.drop_nulls("release_date").sort("release_date", "page_id")
    keep = pg.unique("release_date", keep="last").select("scheme", "page_id")
    df = pl.DataFrame(
        rows,
        schema={
            "scheme": pl.String, "page_id": pl.Int64, "release_date": pl.Date, "seq": pl.Int32,
            "company": pl.String, "amount": pl.Float64, "n_awardees": pl.Int32,
            "multiple_award": pl.Boolean, "modification": pl.Boolean,
            "small_business": pl.Boolean, "agency": pl.String,
            "contract_numbers": pl.List(pl.String), "text": pl.String,
        },
    ).join(keep, on=["scheme", "page_id"], how="semi")  # fmt: skip
    df = nm.add_known(df, "release_date")
    matcher = matcher or nm.NameMatcher.load()
    df = matcher.frame(df, "company", "release_date")
    df = df.with_columns(
        pl.when(pl.col("multiple_award") & (pl.col("n_awardees") > 1))
        .then(pl.col("amount") / pl.col("n_awardees"))
        .otherwise(pl.col("amount"))
        .alias("amount_share")
    ).sort("release_date", "page_id", "seq")
    write_parquet_atomic(df, DOD_CLEAN)
    write_parquet_atomic(pg.join(keep, on=["scheme", "page_id"], how="semi"), DOD_DAYS)
    log.info(
        "dod build: %d award rows on %d days, %.1f%% matched",
        df.height,
        df["release_date"].n_unique(),
        100 * df["security_id"].is_not_null().mean() if df.height else 0,
    )
    return df


# --------------------------------------------------------------------------------------
# (b) USAspending.gov
#
# Source: the public API (api.usaspending.gov, no key), bulk transaction downloads
# (``/api/v2/download/transactions/``: the server builds a zip of CSVs, a few minutes per
# request, polled through ``/download/status``), one per calendar quarter from 2007-10-01
# (the API's earliest search date), contracts only (award types A-D), for awards of at least
# ``MIN_AWARD`` dollars (awards of $1M+ carry most contract dollars). Each quarter is slimmed
# to ``USA_COLUMNS`` and kept as ``data/raw/alt/gov/usaspending/<YYYY>Q<n>.parquet``; the
# zip is not kept.
#
# Names. The search endpoints label recipients with their *current* name (2007 Raytheon
# actions read "RTX CORPORATION", HP Enterprise Services' read "PERATON"), so only the bulk
# files' ``recipient_name_raw`` and ``recipient_parent_name_raw`` (as reported on the
# action) are matched: the parent first, then the recipient.
#
# Point in time. FAR 4.604 requires actions to be reported to FPDS within 3 business days,
# and FPDS withholds DoD actions from public view for 90 days ("DoD and USACE data is delayed
# by 90 days", FPDS and USAspending data notes). Each action carries ``initial_report_date``
# (its first FPDS report): an action is known from the session after
# max(initial report, action date) + 90 days for DoD awarding agencies, + 5 days otherwise.
# Values are current: later corrections (``last_modified_date``) are not as first published.
# Pre-2017 data were loaded from FPDS archives. Quarterly totals take the latest ``known``
# of their actions; ``usaspending_quarterly(asof=...)`` sums only actions known by then.

USA_API = "https://api.usaspending.gov/api/v2"
USA_DIR = nm.RAW_DIR / "usaspending"
USA_CLEAN = nm.CLEAN_DIR / "usaspending_actions.parquet"
CONTRACT_TYPES = ["A", "B", "C", "D"]
MIN_AWARD = 1_000_000
LARGE_NEW_AWARD = 25_000_000
USA_START = date(2007, 10, 1)
DOD_DELAY_DAYS = 90
CIVIL_DELAY_DAYS = 5
USA_COLUMNS = [
    "contract_transaction_unique_key", "award_id_piid", "modification_number",
    "parent_award_id_piid", "federal_action_obligation", "action_date",
    "awarding_agency_name", "awarding_sub_agency_name", "funding_agency_name",
    "recipient_uei", "recipient_duns", "recipient_name", "recipient_name_raw",
    "recipient_parent_uei", "recipient_parent_name", "recipient_parent_name_raw",
    "action_type_code", "transaction_description", "naics_code", "product_or_service_code",
    "base_and_all_options_value", "initial_report_date", "last_modified_date",
]  # fmt: skip


def _quarters(end: date) -> list[tuple[date, date]]:
    out = []
    y, q = USA_START.year, (USA_START.month - 1) // 3 + 1
    while True:
        s = date(y, 3 * q - 2, 1)
        e = date(y + (q == 4), (3 * q) % 12 + 1, 1) - timedelta(days=1)
        if s > end:
            return out
        out.append((s, e))
        y, q = (y + 1, 1) if q == 4 else (y, q + 1)


def _usa_path(s: date):
    return USA_DIR / f"{s:%Y}Q{(s.month - 1) // 3 + 1}.parquet"


def _request_download(c, s: date, e: date) -> str:
    import json

    body = {
        "filters": {
            "time_period": [{"start_date": f"{s}", "end_date": f"{e}"}],
            "award_type_codes": CONTRACT_TYPES,
            "award_amounts": [{"lower_bound": MIN_AWARD}],
        },
        "file_format": "csv",
        "limit": 500000,
    }
    r = c.post(USA_API + "/download/transactions/", content=json.dumps(body),
               headers={"Content-Type": "application/json"})  # fmt: skip
    r.raise_for_status()
    return r.json()["file_name"]


def _slim(zpath) -> pl.DataFrame:
    import zipfile

    with zipfile.ZipFile(zpath) as z:
        names = [n for n in z.namelist() if "Contracts_PrimeTransactions" in n]
        frames = []
        for n in names:
            with z.open(n) as fh:
                df = pl.read_csv(fh.read(), infer_schema_length=0)
            frames.append(df.select([c for c in USA_COLUMNS if c in df.columns]))
    return pl.concat(frames, how="diagonal_relaxed") if frames else pl.DataFrame()


def usaspending_download(
    start: date = USA_START, end: date | None = None, parallel: int = 3, poll: float = 20.0
) -> int:
    """Quarterly bulk files from ``start`` to ``end`` not yet on disk (resumable; the last
    two quarters before ``end`` are always re-fetched). ``parallel`` requests are queued at
    a time. Returns the number of quarters written."""
    import tempfile
    import time

    end = end or date.today()
    recent = end - timedelta(days=200)
    todo = [(s, e) for s, e in _quarters(end) if s >= start
            and (not _usa_path(s).exists() or e >= recent)]  # fmt: skip
    log.info("usaspending: %d quarters to fetch", len(todo))
    done = 0
    pending: dict[str, tuple[date, date, float]] = {}
    with nm.client(timeout=600) as c:
        while todo or pending:
            while todo and len(pending) < parallel:
                s, e = todo.pop(0)
                pending[_request_download(c, s, e)] = (s, e, time.time())
            time.sleep(poll)
            for fname, (s, e, t0) in list(pending.items()):
                st = nm.get(c, USA_API + "/download/status", params={"file_name": fname}).json()
                if st.get("status") == "failed":
                    log.warning("usaspending %s: failed (%s), re-queued", s, st.get("message"))
                    del pending[fname]
                    todo.append((s, e))
                    continue
                if st.get("status") != "finished":
                    continue
                with tempfile.TemporaryDirectory() as tmp:
                    zpath = Path(tmp) / fname
                    with c.stream("GET", st["file_url"]) as r:
                        r.raise_for_status()
                        with open(zpath, "wb") as fh:
                            for chunk in r.iter_bytes(1 << 20):
                                fh.write(chunk)
                    df = _slim(zpath)
                write_parquet_atomic(df, _usa_path(s))
                del pending[fname]
                done += 1
                log.info("usaspending %s: %d actions (%.0fs)", _usa_path(s).stem, df.height,
                         time.time() - t0)  # fmt: skip
    return done


def usaspending_build(matcher: nm.NameMatcher | None = None) -> pl.DataFrame:
    """One row per contract action (awards of ``MIN_AWARD``+), with ``known`` and the
    matched ``security_id`` (parent name as reported, else recipient name as reported)."""
    files = sorted(USA_DIR.glob("*Q*.parquet"))
    df = pl.concat([pl.read_parquet(f) for f in files], how="diagonal_relaxed")
    df = df.with_columns(
        pl.col("action_date").str.to_date(strict=False),
        pl.col("federal_action_obligation").cast(pl.Float64, strict=False).alias("obligation"),
        pl.col("base_and_all_options_value").cast(pl.Float64, strict=False),
        pl.col("initial_report_date").str.slice(0, 10).str.to_date(strict=False)
        .alias("initial_report"),
        pl.col("last_modified_date").str.slice(0, 10).str.to_date(strict=False)
        .alias("last_modified"),
        (pl.col("awarding_agency_name") == "Department of Defense").alias("dod"),
    ).unique("contract_transaction_unique_key", keep="last")  # fmt: skip
    base = pl.max_horizontal(
        "action_date", pl.col("initial_report").fill_null(pl.col("action_date"))
    )
    df = df.with_columns(
        pl.when(pl.col("dod"))
        .then(base + timedelta(days=DOD_DELAY_DAYS))
        .otherwise(base + timedelta(days=CIVIL_DELAY_DAYS))
        .alias("_pub"),
        (pl.col("modification_number").fill_null("0").str.replace_all(r"^[0P]*$", "") == "").alias(
            "new_award"
        ),
    )
    df = nm.add_known(df.drop_nulls("_pub"), "_pub").drop("_pub")
    matcher = matcher or nm.NameMatcher.load()
    a = matcher.frame(df, "recipient_parent_name_raw", "action_date")
    miss = a.filter(pl.col("security_id").is_null()).drop("security_id", "match_how", "match_key")
    b = matcher.frame(miss, "recipient_name_raw", "action_date")
    df = pl.concat(
        [
            a.filter(pl.col("security_id").is_not_null()).with_columns(
                pl.lit("parent").alias("matched_on")
            ),
            b.with_columns(pl.lit("recipient").alias("matched_on")),
        ],
        how="diagonal_relaxed",
    ).sort("action_date", "contract_transaction_unique_key")
    write_parquet_atomic(df, USA_CLEAN)
    log.info("usaspending: %d actions, %.1f%% of dollars matched", df.height,
             100 * df.filter(pl.col("security_id").is_not_null())["obligation"].sum()
             / max(df["obligation"].sum(), 1))  # fmt: skip
    return df


def usaspending_quarterly(asof: date | None = None, df: pl.DataFrame | None = None) -> pl.DataFrame:
    """Contract obligations per (security_id, calendar quarter of the action) from actions
    known by ``asof`` (default: all), plus the dollars of new awards of ``LARGE_NEW_AWARD``+."""
    df = df if df is not None else pl.read_parquet(USA_CLEAN)
    df = df.drop_nulls("security_id")
    if asof is not None:
        df = df.filter(pl.col("known") <= asof)
    return (
        df.with_columns(pl.col("action_date").dt.truncate("1q").alias("quarter"))
        .group_by("security_id", "quarter")
        .agg(
            pl.col("obligation").sum(),
            pl.col("obligation").filter(pl.col("dod")).sum().alias("dod_obligation"),
            pl.col("obligation")
            .filter(pl.col("new_award") & (pl.col("obligation") >= LARGE_NEW_AWARD))
            .sum()
            .alias("large_new_awards"),
            pl.len().alias("n_actions"),
            pl.col("known").max(),
        )
        .sort("security_id", "quarter")
    )


def large_new_awards(
    df: pl.DataFrame | None = None, threshold: float = LARGE_NEW_AWARD
) -> pl.DataFrame:
    """New awards (base modification) with an initial obligation of ``threshold``+."""
    df = df if df is not None else pl.read_parquet(USA_CLEAN)
    return df.filter(pl.col("new_award") & (pl.col("obligation") >= threshold)).sort("known")
