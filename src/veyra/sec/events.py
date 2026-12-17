"""EDGAR corporate-event calendar: one row per (filing or 8-K item, security).

**Sources.**

- ``data/clean/sec/filings.parquet`` (``veyra.sec.filings``): every filing of our
  security CIKs from their submissions pages, with the EDGAR acceptance time (UTC) and the
  8-K items. Complete from 2008 (older pages were not fetched).
- The EDGAR quarterly full-index (``master.gz``, 2004 onward): every filing of every filer,
  date only, with one line per party. Multi-party forms (Schedules 13D/13G, tender offers,
  Rule 425, contested proxies) are listed under the subject company *and* each filer, which
  is how the filer of a 13D on one of our companies is found. Filtered quarters are kept as
  Parquet in ``data/raw/sec/full-index/``.
- Filing headers (``<accn>-index-headers.html``, one request each) for the multi-party
  filings whose subject cannot be told from the index alone; cached in ``data/raw/events``.

**Subject and filer.** The index does not say which party is the subject. Rules, in order
(``assign_roles``): the filing header when fetched; a single party; else the only party that
files periodic reports (10-K, 10-Q, 20-F, 40-F, N-CSR around that year), since 13D/13G
subjects are registered issuers and filers are mostly funds and people; else the only such
party that does not file 13F (listed asset managers and banks: BlackRock, Ameriprise,
Goldman); else the one left after dropping the accession-prefix CIK (a self-filed
schedule); else the one with by far the least 13D/13G activity; else unresolved
(``role = 'party'``). On 149 filings checked against their headers the index rules agreed
on 147 (both misses one 425 between two insurers that file 13F).

**Event rows** (``FORM_EVENTS``, ``ITEM_NAMES``): one per (filing, our security), or per 8-K
item (all but 2.02, covered by ``veyra.sec.filings.announcements``, and 9.01), with
``amendment``, ``role``/``side`` (target, acquirer, dissident; heuristic for merger proxies)
and the counterparty (the 13D filer, the bidder). Left out: 424B2 of banks' structured-note
programs (``note_program``: 50+ a year), 13G and Form 144 rows where our company is the
filer (asset managers' and insiders' own filings). IPOs, lock-up expiries and spin-off
listings are derived (``ipos``, ``ipo_events``) -> also ``events_ipos.parquet``.

**Point in time.** ``known`` is the first session a 15:30 New York decision can use the row:
with an acceptance time, the acceptance day if accepted before 15:30 ET, else the next day,
never before the filing date, rolled forward to a session; without one (most pre-2008 rows
and filers outside our CIK set), the session after the filing date. ``event_date`` is the
filing date, except for derived rows (IPO = first trading day, lock-up expiry = estimated
expiry, known from the IPO). -> ``data/clean/sec/events.parquet``
"""

from __future__ import annotations

import gzip
import io
import json
import logging
import re
from collections.abc import Iterable
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

SEC_WWW = "https://www.sec.gov"
INDEX_DIR = config.RAW_DIR / "sec" / "full-index"
RAW_EVENTS = config.RAW_DIR / "events"
HEADERS_PATH = RAW_EVENTS / "headers.parquet"
DOCS_PATH = RAW_EVENTS / "documents.parquet"
CLEAN = config.DATA_DIR / "clean" / "sec"
EVENTS_PATH = CLEAN / "events.parquet"
PARTIES_PATH = CLEAN / "events_parties.parquet"
IPO_PATH = CLEAN / "events_ipos.parquet"
FIRST_YEAR = 2004
MAX_RPS = 1.0  # this dataset's share of the SEC's 10 requests a second

# --------------------------------------------------------------------------- form taxonomy

#: form -> event_type. Amendments ("/A") map to their base form's type with ``amendment``.
FORM_EVENTS: dict[str, str] = {
    # registration and offerings
    "S-1": "registration",
    "F-1": "registration",
    "424B4": "offering",
    "424B5": "offering",
    "424B2": "offering",
    "424B7": "resale_offering",
    "S-3": "shelf_registration",
    "S-3ASR": "shelf_registration",
    "F-3": "shelf_registration",
    "F-3ASR": "shelf_registration",
    # M&A
    "425": "merger_communication",
    "PREM14A": "merger_proxy",
    "DEFM14A": "merger_proxy",
    "PREM14C": "merger_proxy",
    "DEFM14C": "merger_proxy",
    "S-4": "merger_registration",
    "F-4": "merger_registration",
    "SC TO-T": "tender_offer_third_party",
    "SC 14D1": "tender_offer_third_party",  # pre-2000 name
    "SC TO-I": "tender_offer_issuer",
    "SC 13E4": "tender_offer_issuer",  # pre-2000 name
    "SC 14D9": "tender_offer_response",
    "SC 13E3": "going_private",
    # proxy fights
    "DFAN14A": "proxy_fight",
    "PREC14A": "proxy_fight",
    "DEFC14A": "proxy_fight",
    "PRRN14A": "proxy_fight",
    "DFRN14A": "proxy_fight",
    "PREN14A": "proxy_fight",
    "DEFN14A": "proxy_fight",
    # ownership stakes (new form names from 2024-12-18, EDGAR Next / structured 13D/G)
    "SC 13D": "stake_13d",
    "SCHEDULE 13D": "stake_13d",
    "SC 13G": "stake_13g",
    "SCHEDULE 13G": "stake_13g",
    # distress, structure, insiders
    "NT 10-K": "late_filing",
    "NT 10-Q": "late_filing",
    "NT 20-F": "late_filing",
    "10-12B": "spinoff_registration",
    "10-12G": "spinoff_registration",
    "15-12B": "deregistration",
    "15-12G": "deregistration",
    "15-15D": "deregistration",
    "25-NSE": "delisting",
    "25": "delisting",
    "144": "form_144",
    "10-K/A": "periodic_amendment",
    "10-Q/A": "periodic_amendment",
    "10-K405/A": "periodic_amendment",
    "20-F/A": "periodic_amendment",
}

#: forms whose full-index entry is listed under a subject company and its filer(s)
SUBJECT_FORMS = frozenset(
    {"SC 13D", "SCHEDULE 13D", "SC 13G", "SCHEDULE 13G", "SC TO-T", "SC 14D1", "SC TO-I",
     "SC 13E4", "SC 14D9", "SC 13E3", "425", "DFAN14A", "PREC14A", "DEFC14A", "PRRN14A",
     "DFRN14A", "PREN14A", "DEFN14A", "SC TO-C", "SC14D9C", "144"}
)  # fmt: skip

#: forms that show a CIK is a registered issuer (files periodic reports)
PERIODIC_FORMS = frozenset(
    {"10-K", "10-Q", "10-K405", "10-KSB", "10-QSB", "10-KT", "20-F", "40-F", "N-CSR",
     "N-CSRS", "10-K/A", "10-Q/A", "20-F/A", "40-F/A"}
)  # fmt: skip

#: forms that show a CIK is an institutional investment manager (a filer, not a subject)
MANAGER_FORMS = frozenset({"13F-HR", "13F-HR/A", "13F-NT", "13F-NT/A"})

#: 8-K items kept (all but 2.02 earnings, covered by veyra.sec.filings, and 9.01 exhibits)
ITEM_NAMES: dict[str, str] = {
    "1.01": "material agreement",
    "1.02": "termination of material agreement",
    "1.03": "bankruptcy or receivership",
    "1.04": "mine safety",
    "1.05": "cybersecurity incident",
    "2.01": "acquisition or disposition completed",
    "2.03": "direct financial obligation",
    "2.04": "triggering event (debt acceleration)",
    "2.05": "exit or restructuring costs",
    "2.06": "material impairment",
    "3.01": "delisting notice or transfer",
    "3.02": "unregistered sale of equity",
    "3.03": "modification of holders' rights",
    "4.01": "auditor change",
    "4.02": "non-reliance on financials (restatement)",
    "5.01": "change in control",
    "5.02": "officer or director change",
    "5.03": "charter or bylaw amendment, fiscal year change",
    "5.04": "benefit plan trading suspension",
    "5.05": "code of ethics change",
    "5.06": "change in shell status",
    "5.07": "shareholder vote results",
    "5.08": "shareholder director nominations",
    "7.01": "Regulation FD disclosure",
    "8.01": "other events",
}


def base_form(form: str) -> tuple[str, bool]:
    """(form without the amendment suffix, is an amendment). 10-K/A and 10-Q/A are event
    forms of their own (restatements), so they keep the suffix."""
    if form in FORM_EVENTS:
        return form, False
    if form.endswith("/A") and form[:-2] in FORM_EVENTS:
        return form[:-2], True
    return form, False


def event_type_expr(form: pl.Expr) -> tuple[pl.Expr, pl.Expr]:
    """(event_type, amendment) expressions for a form column (null for other forms)."""
    base = (
        pl.when(form.is_in(list(FORM_EVENTS)))
        .then(form)
        .when(form.str.ends_with("/A") & form.str.slice(0, form.str.len_chars() - 2).is_in(
            list(FORM_EVENTS)))
        .then(form.str.slice(0, form.str.len_chars() - 2))
    )  # fmt: skip
    return (
        base.replace_strict(FORM_EVENTS, default=None, return_dtype=pl.String),
        base.is_not_null() & (base != form),
    )


# --------------------------------------------------------------------------- full-index


def quarters(start: int = FIRST_YEAR, today: date | None = None) -> list[str]:
    today = today or date.today()
    out = []
    for y in range(start, today.year + 1):
        for q in range(1, 5):
            if date(y, 3 * q - 2, 1) <= today:
                out.append(f"{y}Q{q}")
    return out


def quarter_end(qtr: str) -> date:
    y, q = int(qtr[:4]), int(qtr[-1])
    return date(y + (q == 4), (3 * q) % 12 + 1, 1) - timedelta(days=1)


def index_url(qtr: str, name: str = "master.gz") -> str:
    return f"{SEC_WWW}/Archives/edgar/full-index/{qtr[:4]}/QTR{qtr[-1]}/{name}"


INDEX_SCHEMA = {
    "cik": pl.String, "company": pl.String, "form": pl.String, "filed": pl.Date,
    "accn": pl.String,
}  # fmt: skip
_ACCN = re.compile(r"(\d{10}-\d{2}-\d{6})")


def parse_master(raw: bytes) -> pl.DataFrame:
    """A ``master.idx`` (bytes, gzipped or not) -> (cik, company, form, filed, accn)."""
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    text = raw.decode("latin-1")
    start = text.find("\n-----")
    body = text[text.index("\n", start + 1) + 1 :] if start >= 0 else text
    if not body.strip():
        return pl.DataFrame(schema=INDEX_SCHEMA)
    df = pl.read_csv(
        io.StringIO(body),
        separator="|",
        has_header=False,
        new_columns=["cik", "company", "form", "filed", "file"],
        schema_overrides={c: pl.String for c in ("cik", "company", "form", "filed", "file")},
        quote_char=None,
        truncate_ragged_lines=True,
    )
    return (
        df.drop_nulls("file")
        .with_columns(
            pl.col("cik").str.zfill(10),
            pl.col("company").str.strip_chars(),
            pl.col("form").str.strip_chars(),
            pl.col("filed").str.replace_all("-", "").str.to_date("%Y%m%d", strict=False),
            pl.col("file").str.extract(_ACCN.pattern, 1).alias("accn"),
        )
        .drop("file")
        .drop_nulls(["accn", "filed"])
    )


def our_ciks() -> set[str]:
    from veyra.sec import ciks as sec_ciks

    return set(pl.read_parquet(sec_ciks.PATH, columns=["cik"])["cik"].to_list())


def filter_index(df: pl.DataFrame, ciks: set[str]) -> pl.DataFrame:
    """Keep every row of our CIKs, every party of an event or subject form (any filer), and
    periodic-report rows of anyone (to tell registered issuers from filers)."""
    keep_forms = (
        set(FORM_EVENTS) | {f"{f}/A" for f in FORM_EVENTS} | SUBJECT_FORMS
        | {f"{f}/A" for f in SUBJECT_FORMS} | PERIODIC_FORMS | MANAGER_FORMS
    )  # fmt: skip
    return df.filter(pl.col("cik").is_in(sorted(ciks)) | pl.col("form").is_in(sorted(keep_forms)))


def _index_path(qtr: str) -> Path:
    return INDEX_DIR / f"{qtr}.parquet"


def _manifest() -> dict[str, str]:
    p = INDEX_DIR / "manifest.json"
    return json.loads(p.read_text()) if p.exists() else {}


def _save_manifest(m: dict[str, str]) -> None:
    p = INDEX_DIR / "manifest.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(m, indent=1, sort_keys=True))
    tmp.replace(p)


def download_index(qtrs: Iterable[str] | None = None, client=None, force: bool = False) -> int:
    """Fetch, filter and store each quarter's ``master.gz``. A quarter is final once fetched
    more than a week after it ended; open quarters are fetched again. Returns the count
    fetched."""
    from veyra.sec.client import SecClient

    qtrs = list(qtrs or quarters())
    man = _manifest()
    todo = [
        q for q in qtrs
        if force or not _index_path(q).exists() or q not in man
        or date.fromisoformat(man[q][:10]) <= quarter_end(q) + timedelta(days=7)
    ]  # fmt: skip
    if not todo:
        return 0
    ciks = our_ciks()
    own = client is None
    client = client or SecClient(max_rps=MAX_RPS)
    try:
        for q in todo:
            raw = client.get_bytes(index_url(q))
            full = parse_master(raw)
            if full.height < 1000:  # 2012Q2-Q4 quarterly files are empty: use the daily ones
                full = _from_daily(client, q)
            df = filter_index(full, ciks)
            write_parquet_atomic(df, _index_path(q))
            man[q] = datetime.now(UTC).isoformat(timespec="seconds")
            _save_manifest(man)
            log.info("full-index %s: %d rows kept (%.1f MB raw)", q, df.height, len(raw) / 1e6)
    finally:
        if own:
            client.close()
    return len(todo)


def _from_daily(client, qtr: str) -> pl.DataFrame:
    """A quarter assembled from the daily master indexes (every master/form/company file of
    2012 Q2-Q4 in full-index is served empty, checked 2026-12-10)."""
    base = f"{SEC_WWW}/Archives/edgar/daily-index/{qtr[:4]}/QTR{qtr[-1]}/"
    items = json.loads(client.get_bytes(base + "index.json"))["directory"]["item"]
    names = sorted(i["name"] for i in items if re.fullmatch(r"master\.\d{8}\.idx", i["name"]))
    log.info("full-index %s: assembling from %d daily files", qtr, len(names))
    parts = [parse_master(client.get_bytes(base + n)) for n in names]
    return pl.concat(parts) if parts else pl.DataFrame(schema=INDEX_SCHEMA)


def load_index() -> pl.DataFrame:
    files = sorted(INDEX_DIR.glob("*Q*.parquet"))
    if not files:
        raise RuntimeError(f"no full-index quarters in {INDEX_DIR}: run download_index()")
    return pl.concat([pl.read_parquet(f) for f in files]).unique(["accn", "cik", "form"])


# --------------------------------------------------------------------------- known


def roll_to_session(col: pl.Expr) -> pl.Expr:
    """``col`` (a date) if it is an NYSE session, else the next session."""
    from veyra.qa import nyse_calendar as cal

    def _roll(s: pl.Series) -> pl.Series:
        uniq = {d: d if cal.is_session(d) else cal.next_session(d) for d in s.drop_nulls().unique()}
        return s.replace_strict(uniq, default=None, return_dtype=pl.Date)

    return col.map_batches(_roll, return_dtype=pl.Date)


def known_expr(filed: str = "filed", accepted: str = "accepted") -> pl.Expr:
    """The first session a 15:30 ET decision can use a filing: the acceptance day if accepted
    before 15:30 ET, else the next day, never before the filing date (a few hundred filings
    are accepted days before dissemination); without an acceptance time, the day after the
    filing date. Rolled forward to a session."""
    from veyra.sec.filings import known_from

    raw = (
        pl.when(pl.col(accepted).is_not_null())
        .then(pl.max_horizontal(known_from(pl.col(accepted)), pl.col(filed)))
        .otherwise(pl.col(filed) + pl.duration(days=1))
    )
    return roll_to_session(raw)


# --------------------------------------------------------------------------- headers

_TAG = re.compile(r"<(SUBJECT-COMPANY|FILED-BY|FILER|REPORTING-OWNER|ISSUER)>(.*?)</\1>", re.S)
_CIK = re.compile(r"<CIK>(\d+)")
_ACCEPT = re.compile(r"<ACCEPTANCE-DATETIME>(\d{14})")
ROLE_OF_TAG = {
    "SUBJECT-COMPANY": "subject",
    "ISSUER": "subject",
    "FILED-BY": "filer",
    "FILER": "filer",
    "REPORTING-OWNER": "filer",
}
HEADER_SCHEMA = {"accn": pl.String, "cik": pl.String, "role": pl.String,
                 "accepted": pl.Datetime("us", "UTC")}  # fmt: skip


def header_url(cik: str, accn: str) -> str:
    return f"{SEC_WWW}/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/{accn}-index-headers.html"


def parse_header(accn: str, text: str) -> pl.DataFrame:
    """Party roles and acceptance time (header time is New York local) of one filing."""
    m = _ACCEPT.search(text)
    acc = None
    if m:
        acc = datetime.strptime(m.group(1), "%Y%m%d%H%M%S")
    rows = [
        (accn, _CIK.search(body).group(1).zfill(10), ROLE_OF_TAG[tag], acc)
        for tag, body in _TAG.findall(text)
        if _CIK.search(body)
    ]
    df = pl.DataFrame(rows, schema={**HEADER_SCHEMA, "accepted": pl.Datetime("us")}, orient="row")
    return df.with_columns(
        pl.col("accepted")
        .dt.replace_time_zone("America/New_York", ambiguous="earliest")
        .dt.convert_time_zone("UTC")
    ).unique(["accn", "cik", "role"])


def load_headers() -> pl.DataFrame:
    if not HEADERS_PATH.exists():
        return pl.DataFrame(schema=HEADER_SCHEMA)
    return pl.read_parquet(HEADERS_PATH)


def fetch_headers(pairs: list[tuple[str, str]], client=None, flush_every: int = 200) -> int:
    """Fetch the headers of ``pairs`` (cik, accn) not yet cached. Resumable: the cache is
    written every ``flush_every`` filings; a filing without a header page is cached with
    no parties. Returns the number fetched."""
    from veyra.sec.client import NotFound, SecClient, SecError

    have = set(load_headers()["accn"].to_list())
    done_empty = RAW_EVENTS / "headers_missing.txt"
    missing = set(done_empty.read_text().split()) if done_empty.exists() else set()
    todo = [(c, a) for c, a in dict((a, (c, a)) for c, a in pairs).values()
            if a not in have and a not in missing]  # fmt: skip
    if not todo:
        return 0
    own = client is None
    client = client or SecClient(max_rps=MAX_RPS)
    buf: list[pl.DataFrame] = []
    lost: list[str] = []

    def flush() -> None:
        if buf:
            write_parquet_atomic(pl.concat([load_headers(), *buf]), HEADERS_PATH)
            buf.clear()
        if lost:
            done_empty.parent.mkdir(parents=True, exist_ok=True)
            with done_empty.open("a") as fh:
                fh.write("".join(f"{a}\n" for a in lost))
            lost.clear()

    try:
        for i, (cik, accn) in enumerate(todo, 1):
            try:
                text = client.get_bytes(header_url(cik, accn)).decode("latin-1")
                df = parse_header(accn, text)
                (buf.append(df) if df.height else lost.append(accn))
            except NotFound:
                lost.append(accn)
            except SecError as e:  # a persistent 5xx after retries: skip, a rerun retries it
                log.warning("headers: %s skipped (%s)", accn, e)
            if i % flush_every == 0:
                flush()
                log.info("headers: %d / %d", i, len(todo))
    finally:
        flush()
        if own:
            client.close()
    return len(todo)


# --------------------------------------------------------------------------- parties


def _years(index: pl.DataFrame, forms: frozenset[str], flag: str, spread: tuple) -> pl.DataFrame:
    base = (
        index.filter(pl.col("form").is_in(sorted(forms)))
        .select("cik", pl.col("filed").dt.year().alias("y"))
        .unique()
    )
    return (
        pl.concat([base.with_columns(pl.col("y") + k) for k in spread])
        .unique()
        .with_columns(pl.lit(True).alias(flag))
    )


def periodic_years(index: pl.DataFrame) -> pl.DataFrame:
    """(cik, y, periodic): years a CIK filed a periodic report, spread to the year before and
    the two after: a registered issuer, i.e. a possible subject company."""
    return _years(index, PERIODIC_FORMS, "periodic", (-1, 0, 1, 2))


def manager_years(index: pl.DataFrame) -> pl.DataFrame:
    """(cik, y, manager): years around a 13F filing: an institutional investment manager."""
    return _years(index, MANAGER_FORMS, "manager", (-1, 0, 1))


def parties(index: pl.DataFrame, ciks: set[str], headers: pl.DataFrame | None = None,
            ratio: float = 5.0, busy: int = 100) -> pl.DataFrame:  # fmt: skip
    """Every party of each subject-form filing that involves one of ``ciks``, with its role:
    'subject', 'filer' or 'party' (unresolved). Columns: accn, form, filed, cik, company,
    role, basis (header, single, periodic, manager, prefix, activity)."""
    headers = load_headers() if headers is None else headers
    stem = pl.col("form").str.replace(r"/A$", "")
    sub = index.filter(stem.is_in(sorted(SUBJECT_FORMS)))
    touch = sub.filter(pl.col("cik").is_in(sorted(ciks)))["accn"].unique()
    sub = sub.filter(pl.col("accn").is_in(touch.implode())).with_columns(
        pl.col("filed").dt.year().alias("y")
    )
    # activity: 13D/13G filings a CIK is party to that year (big filers: hundreds)
    act = (
        index.filter(stem.is_in(["SC 13D", "SC 13G", "SCHEDULE 13D", "SCHEDULE 13G"]))
        .with_columns(pl.col("filed").dt.year().alias("y"))
        .group_by("cik", "y").agg(pl.col("accn").n_unique().alias("activity"))
    )  # fmt: skip
    df = (
        sub.unique(["accn", "cik"])
        .join(periodic_years(index), on=["cik", "y"], how="left")
        .join(manager_years(index), on=["cik", "y"], how="left")
        .join(act, on=["cik", "y"], how="left")
        .with_columns(
            pl.col("periodic").fill_null(False),
            pl.col("manager").fill_null(False),
            pl.col("activity").fill_null(0),
            (pl.col("cik") == pl.col("accn").str.slice(0, 10)).alias("pre"),
        )
    )
    out = assign_roles(df, ratio=ratio, busy=busy).select(
        "accn", "form", "filed", "cik", "company", "role", "basis"
    )
    if headers.height:
        h = headers.group_by("accn", "cik").agg(
            # a CIK both subject and filer (an issuer tender offer, a 14D-9) is the subject
            pl.when((pl.col("role") == "subject").any()).then(pl.lit("subject"))
            .otherwise(pl.lit("filer")).alias("hrole")
        )  # fmt: skip
        hacc = h["accn"].unique().implode()
        out = (
            out.join(h, on=["accn", "cik"], how="left")
            .with_columns(
                pl.when(pl.col("accn").is_in(hacc))
                .then(pl.col("hrole").fill_null("filer"))
                .otherwise(pl.col("role")).alias("role"),
                pl.when(pl.col("accn").is_in(hacc)).then(pl.lit("header"))
                .otherwise(pl.col("basis")).alias("basis"),
            )
            .drop("hrole")
        )  # fmt: skip
    return out.sort("filed", "accn", "role")


def assign_roles(df: pl.DataFrame, ratio: float = 5.0, busy: int = 100) -> pl.DataFrame:
    """Roles from the index alone. ``df`` has one row per (accn, cik) with ``periodic`` (a
    registered issuer that year), ``manager`` (files 13F), ``pre`` (the CIK is the accession
    prefix: the filer's own EDGAR account) and ``activity`` (13D/13G filings it is party to
    that year). The subject is the only candidate left after each step: periodic filers;
    minus 13F managers; minus the accession-prefix CIK; else the one with by far the least
    activity. Adds ``role`` ('subject', 'filer', 'party' if unresolved) and ``basis``."""
    a = pl.col("accn")
    per, man, pre = pl.col("periodic"), pl.col("manager"), pl.col("pre")
    df = df.with_columns(
        pl.len().over(a).alias("n"),
        per.sum().over(a).alias("n_per"),
        (per & ~man).sum().over(a).alias("n_nm"),
    )
    c1 = per & (~man | (pl.col("n_nm") == 0))  # periodic, not a manager (unless all are)
    df = df.with_columns(c1.alias("c1"), (c1 & ~pre).sum().over(a).alias("n_np"))
    c2 = pl.col("c1") & (~pre | (pl.col("n_np") == 0))
    df = df.with_columns(c2.alias("cand"))
    cand_act = pl.when(pl.col("cand")).then(pl.col("activity"))
    df = df.with_columns(pl.col("cand").sum().over(a).alias("n_cand"),
                         cand_act.min().over(a).alias("a0"))  # fmt: skip
    df = df.with_columns(
        (pl.col("cand") & (pl.col("activity") == pl.col("a0"))).sum().over(a).alias("n_a0"),
        pl.when(pl.col("cand") & (pl.col("activity") > pl.col("a0")))
        .then(pl.col("activity")).min().over(a).alias("a1"),
    )  # fmt: skip
    by_act = (
        (pl.col("n_cand") > 1) & (pl.col("n_a0") == 1)
        & (pl.col("a1") >= busy) & (pl.col("a1") >= ratio * pl.max_horizontal("a0", 1))
    )  # fmt: skip
    basis = (
        pl.when(pl.col("n") == 1).then(pl.lit("single"))
        .when(pl.col("n_per") == 1).then(pl.lit("periodic"))
        .when(pl.col("n_nm") == 1).then(pl.lit("manager"))
        .when(pl.col("n_cand") == 1).then(pl.lit("prefix"))
        .when(by_act).then(pl.lit("activity"))
    )  # fmt: skip
    is_subj = (
        pl.when(pl.col("n") == 1).then(per)
        .when(pl.col("n_cand") == 1).then(pl.col("cand"))
        .when(by_act).then(pl.col("cand") & (pl.col("activity") == pl.col("a0")))
    )  # fmt: skip
    return df.with_columns(basis.alias("basis")).with_columns(
        pl.when(pl.col("basis").is_null()).then(pl.lit("party"))
        .when(is_subj).then(pl.lit("subject")).otherwise(pl.lit("filer")).alias("role")
    )  # fmt: skip


def unresolved(p: pl.DataFrame, ciks: set[str]) -> list[tuple[str, str]]:
    """(cik, accn) of subject-form filings whose roles are unresolved and involve ``ciks``."""
    bad = p.filter((pl.col("role") == "party") & pl.col("cik").is_in(sorted(ciks)))
    return [(c, a) for c, a in bad.select("cik", "accn").unique("accn").iter_rows()]


# --------------------------------------------------------------------------- filing events

#: pre-August-2004 8-K item numbers -> today's (2.02's predecessor 12 and exhibits 7 drop)
LEGACY_ITEMS = {"1": "5.01", "2": "2.01", "3": "1.03", "4": "4.01", "5": "8.01", "6": "5.02",
                "8": "5.03", "9": "7.01", "10": "5.05", "11": "5.04"}  # fmt: skip
NOTE_PROGRAM_MIN = 50  # 424B2 filings a year that mark a structured-note program (banks)

EVENT_SCHEMA = {
    "security_id": pl.String,
    "cik": pl.String,
    "event_type": pl.String,
    "form": pl.String,
    "amendment": pl.Boolean,
    "item": pl.String,
    "filed": pl.Date,
    "accepted": pl.Datetime("us", "UTC"),
    "known": pl.Date,
    "event_date": pl.Date,
    "accn": pl.String,
    "role": pl.String,
    "side": pl.String,
    "counterparty_cik": pl.String,
    "counterparty": pl.String,
    "note_program": pl.Boolean,
    "estimated": pl.Boolean,
    "detail": pl.String,
    "source": pl.String,
}


def note_programs(index: pl.DataFrame) -> pl.DataFrame:
    """(cik, y): issuer-years with at least ``NOTE_PROGRAM_MIN`` 424B2 filings, i.e. banks'
    structured-note programs rather than equity issuers (median issuer: 1-2 a year)."""
    return (
        index.filter(pl.col("form") == "424B2")
        .group_by("cik", pl.col("filed").dt.year().alias("y"))
        .agg(pl.col("accn").n_unique().alias("n424b2"))
        .filter(pl.col("n424b2") >= NOTE_PROGRAM_MIN)
        .select("cik", "y", pl.lit(True).alias("note_program"))
    )


def base_rows(index: pl.DataFrame, filings: pl.DataFrame, ciks: set[str]) -> pl.DataFrame:
    """(cik, accn, form, filed, accepted, items, source) for every filing of ``ciks``: the
    full-index rows of our CIKs plus submissions rows the index lacks; acceptance time and
    8-K items from the submissions (by accession, whichever party it was listed under)."""
    ours = sorted(ciks)
    idx = index.filter(pl.col("cik").is_in(ours)).select(
        "cik", "accn", "form", "filed", pl.lit("full_index").alias("source")
    )
    sub = filings.filter(pl.col("cik").is_in(ours)).select(
        "cik", "accn", "form", "filed", pl.lit("submissions").alias("source")
    )
    rows = pl.concat([idx, sub.join(idx, on=["cik", "accn"], how="anti")])
    acc = filings.select("accn", "accepted", "items").unique("accn")
    rows = rows.join(acc, on="accn", how="left").with_columns(
        pl.when(pl.col("accepted").is_not_null() & (pl.col("source") == "full_index"))
        .then(pl.lit("full_index+submissions")).otherwise(pl.col("source")).alias("source")
    )  # fmt: skip
    return rows.unique(["cik", "accn", "form"])


def form_events(rows: pl.DataFrame, part: pl.DataFrame, notes: pl.DataFrame) -> pl.DataFrame:
    """Event rows of the event forms, one per (accn, our CIK). Subject-form rows take their
    role from ``part``; the counterparty is the first party on the other side."""
    et, amend = event_type_expr(pl.col("form"))
    ev = rows.with_columns(et.alias("event_type"), amend.alias("amendment")).filter(
        pl.col("event_type").is_not_null()
    )
    roles = part.select("accn", "cik", "role")
    ev = ev.join(roles, on=["accn", "cik"], how="left")
    # the other side: for a subject, the first filer; for a filer, the subject
    other = part.select(
        "accn", pl.col("cik").alias("counterparty_cik"), pl.col("company").alias("counterparty"),
        pl.col("role").alias("orole"),
    )  # fmt: skip
    ev = (
        ev.join(other, on="accn", how="left")
        .filter(
            pl.col("counterparty_cik").is_null()
            | ((pl.col("counterparty_cik") != pl.col("cik")) & (
                ((pl.col("role") == "subject") & (pl.col("orole") == "filer"))
                | ((pl.col("role") == "filer") & (pl.col("orole") == "subject"))
                | ((pl.col("role") == "party") & (pl.col("orole") == "party"))
            ))
        )
        .sort("accn", "cik", "counterparty_cik")
        .unique(["accn", "cik", "form"], keep="first")
        .drop("orole")
    )  # fmt: skip
    # rows of subject forms whose other side fell away above come back without a counterparty
    back = (
        rows.with_columns(et.alias("event_type"), amend.alias("amendment"))
        .filter(pl.col("event_type").is_not_null())
        .join(ev.select("accn", "cik", "form"), on=["accn", "cik", "form"], how="anti")
        .join(roles, on=["accn", "cik"], how="left")
    )
    ev = pl.concat([ev, back], how="diagonal_relaxed")
    side = (
        pl.when(pl.col("event_type").is_in(["tender_offer_third_party", "merger_communication"])
                & pl.col("role").is_in(["subject", "filer"]))  # fmt: skip
        .then(pl.when(pl.col("role") == "subject").then(pl.lit("target")).otherwise(
            pl.lit("acquirer")))
        .when(pl.col("event_type") == "tender_offer_response").then(pl.lit("target"))
        .when(pl.col("event_type") == "merger_registration").then(pl.lit("acquirer"))
        .when((pl.col("event_type") == "proxy_fight") & (pl.col("role") == "subject"))
        .then(pl.lit("target"))
        .when((pl.col("event_type") == "proxy_fight") & (pl.col("role") == "filer"))
        .then(pl.lit("dissident"))
    )  # fmt: skip
    ev = (
        ev.with_columns(side.alias("side"), pl.col("filed").dt.year().alias("y"))
        .join(notes, on=["cik", "y"], how="left")
        .with_columns(
            (pl.col("note_program").fill_null(False) & (pl.col("event_type") == "offering")).alias(
                "note_program"
            )
        )  # fmt: skip
        # banks' note programs: hundreds of 424B2 a year each; keep their 424B5 (flagged)
        .filter(~(pl.col("note_program") & (pl.col("form") == "424B2")))
        # passive 13G stakes filed BY one of our companies (asset managers) are not events
        # of that company; 13D stakes filed by a company stay (a corporate stake, M&A)
        .filter(~((pl.col("event_type") == "stake_13g") & (pl.col("role") == "filer")))
        .filter(~((pl.col("event_type") == "form_144") & (pl.col("role") == "filer")))
        .drop("y")
    )
    return _merger_proxy_side(ev)


def _merger_proxy_side(ev: pl.DataFrame) -> pl.DataFrame:
    """A merger proxy is filed by the company whose holders vote: the target, or an acquirer
    issuing shares. 'acquirer' when the company filed an S-4/F-4 in the 180 days before or
    30 after, else 'target' (a heuristic)."""
    s4 = ev.filter(pl.col("event_type") == "merger_registration").select(
        "cik", pl.col("filed").alias("s4")
    )
    mp = ev.filter(pl.col("event_type") == "merger_proxy").select("accn", "cik", "filed")
    hit = (
        mp.join(s4, on="cik")
        .filter(
            pl.col("s4").is_between(
                pl.col("filed") - timedelta(days=180), pl.col("filed") + timedelta(days=30)
            )
        )  # fmt: skip
        .select("accn", "cik")
        .unique()
        .with_columns(pl.lit(True).alias("_acq"))
    )
    return (
        ev.join(hit, on=["accn", "cik"], how="left")
        .with_columns(
            pl.when(pl.col("event_type") == "merger_proxy")
            .then(pl.when(pl.col("_acq")).then(pl.lit("acquirer")).otherwise(pl.lit("target")))
            .otherwise(pl.col("side")).alias("side")
        )
        .drop("_acq")
    )  # fmt: skip


def item_events(rows: pl.DataFrame) -> pl.DataFrame:
    """One row per 8-K (and 8-K/A) item, except 2.02 (earnings) and 9.01 (exhibits).
    Pre-August-2004 item numbers are mapped to today's (``detail = 'legacy item N'``)."""
    k = rows.filter(pl.col("form").is_in(["8-K", "8-K/A"]) & pl.col("items").is_not_null())
    k = k.with_columns(pl.col("items").str.split(",").alias("item")).explode("item")
    k = k.with_columns(pl.col("item").str.strip_chars()).filter(pl.col("item") != "")
    legacy = ~pl.col("item").str.contains(".", literal=True)
    k = k.with_columns(
        pl.when(legacy).then(pl.lit("legacy item ") + pl.col("item")).alias("detail"),
        pl.when(legacy).then(pl.col("item").replace_strict(LEGACY_ITEMS, default=None))
        .otherwise(pl.col("item")).alias("item"),
    )  # fmt: skip
    return (
        k.filter(pl.col("item").is_in(list(ITEM_NAMES)))
        .with_columns(
            (pl.lit("8k_") + pl.col("item")).alias("event_type"),
            (pl.col("form") == "8-K/A").alias("amendment"),
        )
        .unique(["accn", "cik", "item"])
    )


# --------------------------------------------------------------------------- IPOs

REG_FORMS = ("S-1", "F-1", "SB-2", "S-11")  # public IPO registration statements
PRICING_FORMS = ("424B4", "424B1")  # final IPO prospectus
LOCKUP_DEFAULT = 180
_WORDS = {"thirty": 30, "forty-five": 45, "sixty": 60, "ninety": 90,
          "one hundred twenty": 120, "one hundred and twenty": 120,
          "one hundred fifty": 150, "one hundred and fifty": 150,
          "one hundred eighty": 180, "one hundred and eighty": 180,
          "two hundred seventy": 270, "three hundred sixty-five": 365,
          "three hundred sixty five": 365}  # fmt: skip
_DAYS = re.compile(
    r"(\d{2,3}|" + "|".join(sorted(map(re.escape, _WORDS), key=len, reverse=True))
    + r")(?:\s*\(\d{2,3}\))?[\s-]+(?:calendar\s+)?days?\s+(?:after|following|from)"
    r"\s+the\s+date\s+of\s+(?:this|the\s+final)\s+prospectus",
    re.I,
)  # fmt: skip
_LOCK = re.compile(r"lock[\s-]*up|locked[\s-]*up|market\s+stand[\s-]*off", re.I)


def lockup_days(text: str) -> tuple[int | None, int]:
    """(the lock-up length in days, number of matches) from a prospectus: from the phrases
    "N days after the date of this prospectus" within 1,500 characters of a lock-up mention,
    180 when it is among them (the standard term; 90-day and earnings-linked early-release
    windows and longer holder-specific terms sit beside it in many 2019+ prospectuses), else
    the most common (ties: the longer). None when no such phrase is found."""
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&nbsp;|&#160;|&#xa0;", " ", text, flags=re.I)
    text = re.sub(r"\s+", " ", text)
    locks = [m.start() for m in _LOCK.finditer(text)]
    if not locks:
        return None, 0
    found: list[int] = []
    for m in _DAYS.finditer(text):
        if any(abs(m.start() - p) < 1500 for p in locks):
            w = m.group(1).lower().replace("‑", "-")
            n = int(w) if w.isdigit() else _WORDS.get(re.sub(r"\s+", " ", w))
            if n and 30 <= n <= 730:
                found.append(n)
    if not found:
        return None, 0
    counts = {n: found.count(n) for n in set(found)}
    best = LOCKUP_DEFAULT if LOCKUP_DEFAULT in counts else max(counts, key=lambda n: (counts[n], n))
    return best, len(found)


def first_sessions() -> pl.DataFrame:
    """(security_id, first_date): each security's first trading day in our bars."""
    return pl.read_parquet(
        config.DATA_DIR / "clean" / "security_master.parquet",
        columns=["security_id", "first_date"],
    )


def ipos(rows: pl.DataFrame, smap: pl.DataFrame, first: pl.DataFrame,
         start: date = date(2004, 2, 1)) -> pl.DataFrame:  # fmt: skip
    """One row per security that started trading after ``start``: how it listed and when.
    ``kind``: 'ipo' (a 424B4/424B1 from 7 days before to 3 after the first trade), 'spinoff'
    (a Form 10 in the two prior years), 'registered_other' (an S-1/F-1 in the prior three
    years but no final IPO prospectus: direct listings, SPAC mergers, uplistings), 'other'."""
    sec = first.filter(pl.col("first_date") > start).join(
        smap.select("security_id", pl.col("issuer_cik").alias("cik")), on="security_id"
    )
    r = rows.select("cik", "accn", "form", "filed", "accepted")
    j = sec.join(r, on="cik", how="inner")
    lag = (pl.col("filed") - pl.col("first_date")).dt.total_days()
    pricing = (
        j.filter(pl.col("form").is_in(PRICING_FORMS) & lag.is_between(-7, 3))
        .sort("filed").unique("security_id", keep="first")
        .select("security_id", pl.col("accn").alias("pricing_accn"),
                pl.col("cik").alias("pricing_cik"), pl.col("filed").alias("pricing_filed"),
                pl.col("accepted").alias("pricing_accepted"))
    )  # fmt: skip
    reg = (
        j.filter(pl.col("form").is_in(REG_FORMS) & lag.is_between(-3 * 365, 0))
        .sort("filed").unique("security_id", keep="first")
        .select("security_id", pl.col("accn").alias("reg_accn"), pl.col("cik").alias("reg_cik"),
                pl.col("filed").alias("reg_filed"), pl.col("accepted").alias("reg_accepted"))
    )  # fmt: skip
    spin = (
        j.filter(pl.col("form").str.starts_with("10-12") & lag.is_between(-2 * 365, 0))
        .sort("filed").unique("security_id", keep="first")
        .select("security_id", pl.col("accn").alias("form10_accn"),
                pl.col("filed").alias("form10_filed"))
    )  # fmt: skip
    out = (
        sec.select("security_id", "first_date").unique()
        .join(pricing, on="security_id", how="left")
        .join(reg, on="security_id", how="left")
        .join(spin, on="security_id", how="left")
    )  # fmt: skip
    kind = (
        pl.when(pl.col("pricing_accn").is_not_null() & pl.col("form10_accn").is_null())
        .then(pl.lit("ipo"))
        .when(pl.col("form10_accn").is_not_null()).then(pl.lit("spinoff"))
        .when(pl.col("reg_accn").is_not_null()).then(pl.lit("registered_other"))
        .otherwise(pl.lit("other"))
    )  # fmt: skip
    return out.with_columns(kind.alias("kind")).sort("first_date")


def _prev_session(d: date) -> date:
    from veyra.qa import nyse_calendar as cal

    d -= timedelta(days=1)
    while not cal.is_session(d):
        d -= timedelta(days=1)
    return d


def ipo_events(ipo: pl.DataFrame, lockups: pl.DataFrame | None = None) -> pl.DataFrame:
    """Event rows from ``ipos()``: 'ipo_registration' (first public S-1/F-1), 'ipo' (first
    trading day, known that day) and 'lockup_expiry' (first session the locked-up shares
    can trade: the pricing date, taken as the session before the first trade, plus the
    lock-up length, then the next session; the length is parsed from the final prospectus
    where ``lockups`` has it, else 180 days, ``estimated``). Lock-up rows are known on the
    first trading day: the term is in the prospectus. Spin-offs get registration and
    listing rows ('spinoff_listing'), no lock-up."""
    from veyra.qa import nyse_calendar as cal

    lk = (lockups if lockups is not None else load_documents()).select(
        pl.col("accn").alias("pricing_accn"), "lockup_days"
    )
    x = ipo.filter(pl.col("kind").is_in(["ipo", "spinoff"])).join(lk, on="pricing_accn", how="left")
    out = []
    for r in x.iter_rows(named=True):
        sid, d0, kind = r["security_id"], r["first_date"], r["kind"]
        if r["reg_accn"] and kind == "ipo":
            out.append(dict(security_id=sid, cik=r["reg_cik"], event_type="ipo_registration",
                            form=None, accn=r["reg_accn"], filed=r["reg_filed"],
                            accepted=r["reg_accepted"], event_date=r["reg_filed"],
                            source="derived"))  # fmt: skip
        if kind == "spinoff":
            out.append(dict(security_id=sid, cik=None, event_type="spinoff_listing", form=None,
                            accn=r["form10_accn"], filed=r["form10_filed"], accepted=None,
                            known=d0, event_date=d0, source="derived"))  # fmt: skip
            continue
        out.append(dict(security_id=sid, cik=r["pricing_cik"], event_type="ipo",
                        form=None, accn=r["pricing_accn"], filed=r["pricing_filed"],
                        accepted=r["pricing_accepted"], known=d0, event_date=d0,
                        source="derived"))  # fmt: skip
        days = r["lockup_days"]
        exp = cal.next_session(_prev_session(d0) + timedelta(days=days or LOCKUP_DEFAULT))
        out.append(dict(security_id=sid, cik=r["pricing_cik"], event_type="lockup_expiry",
                        form=None, accn=r["pricing_accn"], filed=r["pricing_filed"],
                        accepted=r["pricing_accepted"], known=d0, event_date=exp,
                        estimated=days is None,
                        detail=f"lockup_days={days or LOCKUP_DEFAULT}", source="derived"))  # fmt: skip
    if not out:
        return pl.DataFrame(schema=EVENT_SCHEMA)
    df = pl.DataFrame(out, schema_overrides={k: v for k, v in EVENT_SCHEMA.items()},
                      infer_schema_length=None)  # fmt: skip
    # A lock-up length parsed from the final prospectus is only known once that prospectus
    # is public (424B4s are often filed one to three days after the first trade).
    parsed = (
        (pl.col("event_type") == "lockup_expiry")
        & ~pl.col("estimated").fill_null(False)
        & pl.col("filed").is_not_null()
    )
    return df.with_columns(
        pl.col("estimated").fill_null(False),
        pl.when(parsed)
        .then(pl.max_horizontal("known", known_expr()))
        .otherwise(pl.col("known"))
        .alias("known"),
    )


DOC_SCHEMA = {"accn": pl.String, "lockup_days": pl.Int32, "n_matches": pl.Int32,
              "bytes": pl.Int64}  # fmt: skip


def load_documents() -> pl.DataFrame:
    if not DOCS_PATH.exists():
        return pl.DataFrame(schema=DOC_SCHEMA)
    return pl.read_parquet(DOCS_PATH)


def _get_range(client, url: str, max_bytes: int) -> bytes:
    """The first ``max_bytes`` of a document (HTTP Range, uncompressed), via the shared
    client's rate gate. Falls back to the whole document if the range is refused."""
    import httpx

    from veyra.sec.client import NotFound, SecError

    for attempt in range(4):
        client._gate()
        try:
            r = client._http.get(url, headers={"Range": f"bytes=0-{max_bytes - 1}",
                                               "Accept-Encoding": "identity"})  # fmt: skip
        except httpx.HTTPError:
            continue
        if r.status_code in (200, 206):
            return r.content[:max_bytes]
        if r.status_code == 404:
            raise NotFound(404, url)
        if r.status_code not in (429, 500, 502, 503, 504):
            raise SecError(r.status_code, url)
        import time

        time.sleep(2.0 * (attempt + 1))
    raise SecError(503, url)


def fetch_lockups(accns: list[tuple[str, str]], client=None, max_bytes: int = 4_000_000,
                  flush_every: int = 25) -> int:  # fmt: skip
    """Parse the lock-up length from each final prospectus (cik, accn) not yet cached: the
    first ``max_bytes`` of the complete submission text. Resumable."""
    from veyra.sec.client import SecClient, SecError

    done = set(load_documents()["accn"].to_list())
    todo = [(c, a) for c, a in accns if a not in done]
    if not todo:
        return 0
    own = client is None
    client = client or SecClient(max_rps=MAX_RPS)
    buf: list[dict] = []

    def flush() -> None:
        if buf:
            new = pl.DataFrame(buf, schema=DOC_SCHEMA)
            write_parquet_atomic(pl.concat([load_documents(), new]).unique("accn"), DOCS_PATH)
            buf.clear()

    try:
        for i, (cik, accn) in enumerate(todo, 1):
            url = (f"{SEC_WWW}/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/"
                   f"{accn}.txt")  # fmt: skip
            try:
                raw = _get_range(client, url, max_bytes)
            except SecError as e:
                log.warning("lockup %s: %s", accn, e)
                continue
            days, n = lockup_days(raw.decode("latin-1"))
            buf.append(dict(accn=accn, lockup_days=days, n_matches=n, bytes=len(raw)))
            if i % flush_every == 0:
                flush()
                log.info("lockups: %d / %d", i, len(todo))
    finally:
        flush()
        if own:
            client.close()
    return len(todo)


# --------------------------------------------------------------------------- build

START = date(2004, 1, 1)


def _filings() -> pl.DataFrame:
    from veyra.sec.filings import _per_cik

    # one row per (accession, CIK): a co-registrant's filing is also its own
    return _per_cik()


def _conform(df: pl.DataFrame) -> pl.DataFrame:
    return df.select(
        [(pl.col(c) if c in df.columns else pl.lit(None)).cast(t).alias(c)
         for c, t in EVENT_SCHEMA.items()]
    )  # fmt: skip


def build(index: pl.DataFrame | None = None, filings: pl.DataFrame | None = None,
          smap: pl.DataFrame | None = None) -> pl.DataFrame:  # fmt: skip
    """Assemble the event table from what is on disk (full-index quarters, filings.parquet,
    cached headers and lock-ups) and write ``events.parquet``, ``events_parties.parquet``
    and ``events_ipos.parquet``."""
    from veyra.sec.insider import security_map, with_security

    index = load_index() if index is None else index
    filings = _filings() if filings is None else filings
    smap = security_map() if smap is None else smap
    ciks = set(smap["issuer_cik"].unique().to_list())
    part = parties(index, ciks)
    write_parquet_atomic(part, PARTIES_PATH)
    rows = base_rows(index, filings, ciks)
    hdr = (
        load_headers()
        .drop_nulls("accepted")
        .unique("accn")
        .select("accn", pl.col("accepted").alias("h_acc"))
    )
    rows = (
        rows.join(hdr, on="accn", how="left")
        .with_columns(pl.coalesce("accepted", "h_acc").alias("accepted"))
        .drop("h_acc")
    )
    ev = pl.concat(
        [form_events(rows, part, note_programs(index)), item_events(rows)], how="diagonal_relaxed"
    )
    ev = (
        ev.filter(pl.col("filed") >= START)
        .with_columns(known_expr().alias("known"), pl.col("filed").alias("event_date"))
        .rename({"cik": "issuer_cik"})
    )
    ev = with_security(ev, smap).rename({"issuer_cik": "cik"})
    ipo = ipos(rows, smap, first_sessions())
    write_parquet_atomic(ipo, IPO_PATH)
    iev = ipo_events(ipo).with_columns(
        pl.coalesce("known", known_expr()).alias("known"),
        pl.col("source").fill_null("derived"),
    )
    out = (
        pl.concat([_conform(ev), _conform(iev)])
        .with_columns(
            pl.col("amendment").fill_null(False),
            pl.col("note_program").fill_null(False),
            pl.col("estimated").fill_null(False),
        )  # fmt: skip
        .unique(["security_id", "accn", "event_type", "item", "event_date"], keep="first")
        .sort("security_id", "known", "event_type")
    )
    write_parquet_atomic(out, EVENTS_PATH)
    log.info("events: %d rows, %d securities", out.height, out["security_id"].n_unique())
    return out


def load(event_types: list[str] | None = None, since: date | None = None) -> pl.DataFrame:
    lf = pl.scan_parquet(EVENTS_PATH)
    if event_types:
        lf = lf.filter(pl.col("event_type").is_in(event_types))
    if since is not None:
        lf = lf.filter(pl.col("known") >= since)
    return lf.collect()


# --------------------------------------------------------------------------- QA


def member_events(ev: pl.DataFrame) -> pl.DataFrame:
    """Rows of ``ev`` whose security is a universe member on the ``known`` session."""
    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "effective_end", "member"],
    )
    u = u.filter(pl.col("member")).drop("member")  # fmt: skip
    return (
        ev.join(u, on="security_id")
        .filter(pl.col("known").is_between(pl.col("effective_start"), pl.col("effective_end")))
        .drop("effective_start", "effective_end")
    )


def by_year(ev: pl.DataFrame, members_only: bool = True) -> pl.DataFrame:
    """Events per year (of ``known``) by type, for universe members."""
    e = member_events(ev) if members_only else ev
    return (
        e.group_by("event_type", pl.col("known").dt.year().alias("y")).len()
        .pivot(on="y", index="event_type", values="len", sort_columns=True).sort("event_type")
    )  # fmt: skip


def coverage(ev: pl.DataFrame) -> pl.DataFrame:
    """Per year: share of universe member-months with at least one event, and with an
    8-K item, a 13D/13G and a known acceptance time."""
    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "member"],
    )
    u = u.filter(pl.col("member")).select("security_id", pl.col("effective_start").alias("m"))
    e = member_events(ev).with_columns(pl.col("known").dt.truncate("1mo").alias("m"))
    um = u.with_columns(pl.col("m").dt.truncate("1mo"))
    g = e.group_by("security_id", "m").agg(
        pl.col("event_type").str.starts_with("8k_").any().alias("k8"),
        pl.col("event_type").str.starts_with("stake_").any().alias("stake"),
    )  # fmt: skip
    return (
        um.join(g, on=["security_id", "m"], how="left")
        .group_by(pl.col("m").dt.year().alias("y"))
        .agg(
            pl.len().alias("member_months"),
            pl.col("k8").is_not_null().mean().alias("any_event"),
            pl.col("k8").fill_null(False).mean().alias("any_8k_item"),
            pl.col("stake").fill_null(False).mean().alias("any_13d_13g"),
        )
        .sort("y")
    )


def cross_check(index: pl.DataFrame | None = None, filings: pl.DataFrame | None = None,
                ciks: set[str] | None = None) -> pl.DataFrame:  # fmt: skip
    """Per year, for our CIKs: accessions in the full-index and in the submissions pages,
    the share of each found in the other, and the share of common ones whose filing
    dates agree."""
    index = load_index() if index is None else index
    filings = _filings() if filings is None else filings
    ciks = our_ciks() if ciks is None else ciks
    ours = sorted(ciks)
    i = index.filter(pl.col("cik").is_in(ours)).select("accn", pl.col("filed").alias("fi"))
    i = i.unique("accn")
    s = filings.filter(pl.col("cik").is_in(ours) & (pl.col("filed") >= START))
    s = s.select("accn", pl.col("filed").alias("fs")).unique("accn")
    j = i.join(s, on="accn", how="full", coalesce=True)
    return (
        j.with_columns(pl.coalesce("fi", "fs").dt.year().alias("y"))
        .group_by("y")
        .agg(
            pl.col("fi").is_not_null().sum().alias("index"),
            pl.col("fs").is_not_null().sum().alias("submissions"),
            (pl.col("fs").is_not_null() & pl.col("fi").is_not_null()).sum().alias("both"),
            (pl.col("fi") == pl.col("fs")).sum().alias("same_date"),
        )
        .with_columns(
            (pl.col("both") / pl.col("index")).alias("index_in_subs"),
            (pl.col("both") / pl.col("submissions")).alias("subs_in_index"),
            (pl.col("same_date") / pl.col("both")).alias("date_agree"),
        )
        .sort("y")
    )


# --------------------------------------------------------------------------- update

#: unresolved subject-form filings get their header fetched in this order (425 and SC TO-C
#: are left as 'party': both sides of a merger are involved either way)
HEADER_PRIORITY = ("SC 13D", "SCHEDULE 13D", "SC TO-T", "DFAN14A", "PREC14A", "DEFC14A",
                   "SC 13E3", "SC 13G", "SCHEDULE 13G", "144", "SC TO-I", "SC 14D9")  # fmt: skip


def header_queue(part: pl.DataFrame, ciks: set[str], holdout: date = config.HOLDOUT_START):
    """(cik, accn) of unresolved filings, by ``HEADER_PRIORITY``, before ``holdout`` first
    and newest first within each block."""
    stem = pl.col("form").str.replace(r"/A$", "")
    order = {f: i for i, f in enumerate(HEADER_PRIORITY)}
    q = (
        part.filter((pl.col("role") == "party") & pl.col("cik").is_in(sorted(ciks))
                    & (pl.col("filed") >= START))
        .with_columns(stem.alias("stem"))
        .filter(pl.col("stem").is_in(list(HEADER_PRIORITY)))
        .with_columns(pl.col("stem").replace_strict(order).alias("o"),
                      (pl.col("filed") >= holdout).alias("late"))
        .sort(["late", "o", "filed"], descending=[False, False, True])
        .unique("accn", keep="first", maintain_order=True)
    )  # fmt: skip
    return list(q.select("cik", "accn").iter_rows())


def update(max_headers: int | None = 2000, lockups: bool = True) -> pl.DataFrame:
    """Fetch what is missing (open full-index quarters, up to ``max_headers`` filing headers,
    lock-up lengths of new IPOs) with one rate-limited client, then ``build()``. Every step
    is resumable; run again to continue the header queue."""
    from veyra.sec.client import SecClient
    from veyra.sec.insider import security_map

    with SecClient(max_rps=MAX_RPS) as client:
        download_index(client=client)
        index, filings, smap = load_index(), _filings(), security_map()
        ciks = set(smap["issuer_cik"].unique().to_list())
        if max_headers:
            queue = header_queue(parties(index, ciks), ciks)
            log.info("headers: %d unresolved filings queued, fetching %d", len(queue),
                     min(len(queue), max_headers))  # fmt: skip
            fetch_headers(queue[:max_headers], client=client)
        if lockups:
            ipo = ipos(base_rows(index, filings, ciks), smap, first_sessions())
            ipo = ipo.filter(pl.col("kind") == "ipo")
            fetch_lockups(list(ipo.select("pricing_cik", "pricing_accn").iter_rows()), client)
    return build(index, filings, smap)
