"""FDA actions mapped to universe companies: drug approvals, complete response letters,
recalls, device approvals and adverse-event report counts.

**Sources** (openFDA, no key; bulk files from ``download.open.fda.gov`` listed in
``api.fda.gov/download.json``, kept zipped in ``data/raw/alt/fda/``):

- ``drug/drugsfda``: Drugs@FDA, every NDA, ANDA and BLA (CDER) with all its submissions
  (original and supplements), their action status (AP approved, TA tentative approval),
  action date, class (TYPE 1 = new molecular entity, EFFICACY, LABELING, ...), review
  priority and the posted letter and label documents with their dates.
- ``transparency/crl``: complete response letters FDA released from July 2025 on (about
  470 letters from 2002 on, with company name and letter date).
- ``drug|device|food/enforcement``: the weekly Enforcement Report (recalls) from 2004 on,
  with report date and classification (Class I most serious).
- ``device/pma`` (premarket approvals and supplements) and ``device/510k`` (clearances).
- ``drug/event`` (FAERS) through the API's count endpoint: reports first received per
  quarter by suspect-or-concomitant brand name (all and serious), mapped to companies
  through the Drugs@FDA brand -> sponsor table (``faers_counts``). The bulk FAERS files
  are 115 GB, so they are not downloaded.

**Point in time.** All dates are calendar dates without a time of day.

- *Approvals* (``approvals.parquet``). ``action_date`` is the FDA action date. Original
  NDA/BLA approvals and efficacy supplements are material and announced by the company
  (press release, often after the close) or by FDA (novel approvals), usually the same day:
  ``known`` = the session after the action date. Other submissions (ANDAs, labeling, CMC,
  ...) are not announced and become public when Drugs@FDA posts them; the database is
  updated each weekday morning (FDA's Drugs@FDA Data Files page) and the first posted
  document (letter or label) is dated a median 3 days after the action (quartiles 1 and 6
  days; ``doc_lag_days``), so for them ``known`` = the session after that document date
  when it is within 7 days of the action, else the session after action date + 7 days.
  ``known_basis`` records which rule applied. Openly announced events can be known
  earlier than this; none is known later than its rule allows.
- The **sponsor is the present application holder**, not the holder on the action date
  (``sponsor_current = True`` everywhere): Celgene's Revlimid of 2005 says Bristol-Myers.
  Rows are mapped by ``holder_then``, the holder on the action date by the dated list of
  ``fda_owners``. That list cannot be complete, generics (ANDAs) least of all.
- *CRLs* (``crls.parquet``). FDA itself published them only from 2025-07-10, so on the
  letter date they were public only if the company disclosed them, which listed companies
  generally do promptly (material event). ``known`` = the session after the letter date is
  therefore an assumption (``known_basis = 'company_disclosure_assumed'``);
  ``fda_published`` holds the first FDA release date for a stricter rule.
- *Recalls* (``recalls.parquet``). Usable from the session after the Enforcement Report's
  ``report_date`` (the weekly report, published Wednesdays). The firm's own recall notice
  (``recall_initiation_date``) is often earlier but not always public.
- *Device decisions* (``device_pma.parquet``, ``device_510k.parquet``). ``known`` = the
  session after ``decision_date`` for original PMAs (announced); 510(k) clearances and PMA
  supplements are posted in FDA's database weekly, so ``known`` = decision date + 7 days,
  rolled to the next session (conservative; FDA posts 510(k) decisions in the following
  week's list). The **PMA applicant is the present holder** too, on every row back to the
  first ("ABBOTT MEDICAL" on St. Jude's pacemakers of 2005): mapped by ``holder_then`` from
  ``fda_owners``. A 510(k) keeps the applicant of its day.
- *FAERS counts* (``faers_quarterly.parquet``). By FDA receipt quarter of the first version
  of each report. openFDA had receipts through 2026-09-30 by 2026-10-28 (a month), but FDA's
  quarterly FAERS extracts historically trailed by two to three months, so ``known`` = the
  session after quarter end + 120 days.

**Companies.** ``veyra.alt.sponsors.Matcher`` maps sponsor, applicant and recalling-firm
names to universe securities at the event date (curated aliases for subsidiaries, exact and
generic-suffix prefix name matches). ``security_id`` is null for firms outside the universe.

**Limit for research.** A former holder that ``fda_owners`` misses leaves a company that was
bought with too few approvals or PMAs, and only such a company. "None" is therefore not a fact
of its time: do not use the lack of approvals, PMAs or clearances as a signal or a filter
(measured in ``docs/alpha_research/data_fixes/rebuild_runbook.md``, section 7).
"""

from __future__ import annotations

import io
import json
import logging
import re
import zipfile
from collections.abc import Iterator
from datetime import date, datetime, timedelta
from pathlib import Path

import polars as pl

from veyra.alt import fda_owners
from veyra.alt.sponsors import (
    CLEAN_ALT,
    RAW_ALT,
    Matcher,
    by_date,
    client,
    download_file,
    get_json,
    known_after,
    read_json_gz,
)
from veyra.ingest.atomic import write_json_gz
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

RAW = RAW_ALT / "fda"
CLEAN = CLEAN_ALT / "fda"
BULK = "https://download.open.fda.gov/{ep}/{a}-{b}-0001-of-0001.json.zip"
ENDPOINTS = [
    "drug/drugsfda",
    "transparency/crl",
    "drug/enforcement",
    "device/enforcement",
    "food/enforcement",
    "device/pma",
    "device/510k",
]
EVENT_API = "https://api.fda.gov/drug/event.json"
FDA_CRL_FIRST_RELEASE = date(2025, 7, 10)
UNANNOUNCED_LAG_DAYS = 7
FAERS_LAG_DAYS = 120
MATERIAL_CLASSES = ("EFFICACY",)


def bulk_path(ep: str) -> Path:
    a, b = ep.split("/")
    return RAW / a / f"{a}-{b}-0001-of-0001.json.zip"


def download(refresh: bool = False) -> None:
    """Download the bulk files (skipped when on disk unless ``refresh``). openFDA rebuilds
    them weekly in place, so a refresh replaces the whole history with current values."""
    with client(900.0) as http:
        for ep in ENDPOINTS:
            p = bulk_path(ep)
            a, b = ep.split("/")
            download_file(BULK.format(ep=ep, a=a, b=b), p, http, refresh=refresh)
            log.info("openFDA %s: %.0f MB", ep, p.stat().st_size / 1e6)


def iter_results(path: Path, chunk: int = 1 << 22) -> Iterator[dict]:
    """Stream the records of an openFDA bulk zip (``{"meta":..., "results": [...]}``)
    without loading the whole file (the 510(k) file is 1.6 GB of JSON)."""
    dec = json.JSONDecoder()
    start = re.compile(r'"results"\s*:\s*\[')  # meta.results is an object, not a list
    with zipfile.ZipFile(path) as z, z.open(z.namelist()[0]) as raw:
        f = io.TextIOWrapper(raw, encoding="utf-8")
        buf, eof = "", False
        while not (m := start.search(buf)):
            more = f.read(chunk)
            if not more:
                return
            buf += more
        buf, pos = buf[m.end() :], 0
        while True:
            while pos < len(buf) and buf[pos] in " \r\n\t,":
                pos += 1
            if not eof and len(buf) - pos < chunk // 4:
                more = f.read(chunk)
                eof = not more
                buf, pos = buf[pos:] + more, 0
                continue
            if pos >= len(buf) or buf[pos] == "]":
                return
            try:
                obj, pos = dec.raw_decode(buf, pos)
            except json.JSONDecodeError:
                if eof:
                    raise
                more = f.read(chunk)
                eof = not more
                buf, pos = buf[pos:] + more, 0
                continue
            yield obj


def _d(s: str | None) -> date | None:
    """openFDA dates: YYYYMMDD, YYYY-MM-DD or MM/DD/YYYY."""
    if not s:
        return None
    s = s.strip()
    for fmt in ("%Y%m%d", "%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def _plus_days_next_session(col: str, days: int) -> pl.Expr:
    return by_date(pl.col(col), lambda d: nyse_calendar.next_session(d + timedelta(days=days)))


# -------------------------------------------------------------------------- Drugs@FDA


def parse_drugsfda(path: Path | None = None) -> pl.DataFrame:
    """One row per application submission (all statuses)."""
    rows = []
    for app in iter_results(path or bulk_path("drug/drugsfda")):
        appno = app.get("application_number") or ""
        products = app.get("products", []) or []
        brands = sorted({p.get("brand_name") for p in products if p.get("brand_name")})
        ingredients = sorted(
            {
                i.get("name")
                for p in products
                for i in (p.get("active_ingredients") or [])
                if i.get("name")
            }
        )
        for s in app.get("submissions", []) or []:
            docs = s.get("application_docs") or []
            doc_dates = [d for d in (_d(x.get("date")) for x in docs) if d]
            rows.append(
                {
                    "application_number": appno,
                    "application_type": appno[:3].rstrip("0123456789") or None,
                    "sponsor_name": app.get("sponsor_name"),
                    "submission_type": s.get("submission_type"),
                    "submission_number": s.get("submission_number"),
                    "status": s.get("submission_status"),
                    "action_date": _d(s.get("submission_status_date")),
                    "submission_class": s.get("submission_class_code"),
                    "review_priority": s.get("review_priority"),
                    "first_doc_date": min(doc_dates) if doc_dates else None,
                    "brand_names": brands,
                    "active_ingredients": ingredients,
                }
            )
    return pl.DataFrame(
        rows,
        schema={
            "application_number": pl.String,
            "application_type": pl.String,
            "sponsor_name": pl.String,
            "submission_type": pl.String,
            "submission_number": pl.String,
            "status": pl.String,
            "action_date": pl.Date,
            "submission_class": pl.String,
            "review_priority": pl.String,
            "first_doc_date": pl.Date,
            "brand_names": pl.List(pl.String),
            "active_ingredients": pl.List(pl.String),
        },
        orient="row",
    )


def approvals_known(df: pl.DataFrame) -> pl.DataFrame:
    """Adds ``material``, ``doc_lag_days``, ``known`` and ``known_basis`` (module doc)."""
    material = pl.col("application_type").is_in(["NDA", "BLA"]) & (
        (pl.col("submission_type") == "ORIG") | pl.col("submission_class").is_in(MATERIAL_CLASSES)
    )
    df = df.with_columns(
        material.alias("material"),
        (pl.col("first_doc_date") - pl.col("action_date")).dt.total_days().alias("doc_lag_days"),
    )
    after_action = known_after("action_date")
    after_doc = known_after("first_doc_date")
    lagged = _plus_days_next_session("action_date", UNANNOUNCED_LAG_DAYS)
    # a posted letter within the lag shows the action was public by then; one dated before
    # the action is a data error, and one posted years later (labels re-posted) says
    # nothing about when the action itself appeared: both fall back to the lag rule
    doc_ok = pl.col("first_doc_date").is_not_null() & pl.col("doc_lag_days").is_between(
        0, UNANNOUNCED_LAG_DAYS
    )
    return df.with_columns(
        pl.when(pl.col("material"))
        .then(after_action)
        .when(doc_ok)
        .then(after_doc)
        .otherwise(lagged)
        .alias("known"),
        pl.when(pl.col("material"))
        .then(pl.lit("action_date+1"))
        .when(doc_ok)
        .then(pl.lit("first_doc_date+1"))
        .otherwise(pl.lit(f"action_date+{UNANNOUNCED_LAG_DAYS}d"))
        .alias("known_basis"),
        pl.lit(True).alias("sponsor_current"),
    )


# -------------------------------------------------------------------------------- CRLs


def parse_crls(path: Path | None = None) -> pl.DataFrame:
    rows = []
    for r in iter_results(path or bulk_path("transparency/crl")):
        apps = r.get("application_number") or []
        rows.append(
            {
                "letter_date": _d(r.get("letter_date")),
                "letter_type": r.get("letter_type"),
                "company_name": r.get("company_name"),
                "application_numbers": [a.replace(" ", "") for a in apps],
                "approval_status": r.get("approval_status"),
                "file_name": r.get("file_name"),
                "approver_center": "; ".join(r.get("approver_center") or []),
            }
        )
    df = pl.DataFrame(
        rows,
        schema={
            "letter_date": pl.Date,
            "letter_type": pl.String,
            "company_name": pl.String,
            "application_numbers": pl.List(pl.String),
            "approval_status": pl.String,
            "file_name": pl.String,
            "approver_center": pl.String,
        },
        orient="row",
    )
    return df.with_columns(
        known_after("letter_date").alias("known"),
        pl.lit("company_disclosure_assumed").alias("known_basis"),
        pl.lit(FDA_CRL_FIRST_RELEASE).alias("fda_published"),
    )


# ----------------------------------------------------------------------------- recalls


def parse_enforcement(kind: str, path: Path | None = None) -> pl.DataFrame:
    rows = []
    for r in iter_results(path or bulk_path(f"{kind}/enforcement")):
        of = r.get("openfda") or {}
        rows.append(
            {
                "kind": kind,
                "recall_number": r.get("recall_number"),
                "event_id": r.get("event_id"),
                "recalling_firm": r.get("recalling_firm"),
                "manufacturer_names": of.get("manufacturer_name") or [],
                "classification": r.get("classification"),
                "status": r.get("status"),
                "voluntary_mandated": r.get("voluntary_mandated"),
                "country": r.get("country"),
                "distribution_pattern": (r.get("distribution_pattern") or "")[:500],
                "product_description": (r.get("product_description") or "")[:500],
                "reason_for_recall": (r.get("reason_for_recall") or "")[:1000],
                "product_quantity": r.get("product_quantity"),
                "recall_initiation_date": _d(r.get("recall_initiation_date")),
                "center_classification_date": _d(r.get("center_classification_date")),
                "report_date": _d(r.get("report_date")),
                "termination_date": _d(r.get("termination_date")),
            }
        )
    df = pl.DataFrame(rows, infer_schema_length=None)
    return df.with_columns(known_after("report_date").alias("known"))


# ----------------------------------------------------------------------------- devices


def parse_pma(path: Path | None = None) -> pl.DataFrame:
    rows = []
    for r in iter_results(path or bulk_path("device/pma")):
        rows.append(
            {
                "pma_number": r.get("pma_number"),
                "supplement_number": r.get("supplement_number") or "",
                "supplement_type": r.get("supplement_type"),
                "supplement_reason": r.get("supplement_reason"),
                "applicant": r.get("applicant"),
                "trade_name": r.get("trade_name"),
                "generic_name": r.get("generic_name"),
                "product_code": r.get("product_code"),
                "advisory_committee": r.get("advisory_committee_description"),
                "expedited": r.get("expedited_review_flag") == "Y",
                "date_received": _d(r.get("date_received")),
                "decision_date": _d(r.get("decision_date")),
                "decision_code": r.get("decision_code"),
            }
        )
    df = pl.DataFrame(rows, infer_schema_length=None)
    original = pl.col("supplement_number") == ""
    return df.with_columns(
        original.alias("original"),
        pl.when(original)
        .then(known_after("decision_date"))
        .otherwise(_plus_days_next_session("decision_date", UNANNOUNCED_LAG_DAYS))
        .alias("known"),
    )


def parse_510k(path: Path | None = None) -> pl.DataFrame:
    rows = []
    for r in iter_results(path or bulk_path("device/510k")):
        rows.append(
            {
                "k_number": r.get("k_number"),
                "applicant": r.get("applicant"),
                "device_name": r.get("device_name"),
                "product_code": r.get("product_code"),
                "advisory_committee": r.get("advisory_committee_description"),
                "clearance_type": r.get("clearance_type"),
                "decision_code": r.get("decision_code"),
                "date_received": _d(r.get("date_received")),
                "decision_date": _d(r.get("decision_date")),
                "third_party": r.get("third_party_flag") == "Y",
            }
        )
    df = pl.DataFrame(rows, infer_schema_length=None)
    return df.with_columns(
        _plus_days_next_session("decision_date", UNANNOUNCED_LAG_DAYS).alias("known")
    )


# -------------------------------------------------------------------------------- FAERS


def quarters(start: date, end: date) -> list[tuple[date, date]]:
    out, y, q = [], start.year, (start.month - 1) // 3
    while True:
        a = date(y, 3 * q + 1, 1)
        b = date(y + (q == 3), (3 * q + 3) % 12 + 1, 1) - timedelta(days=1)
        if a > end:
            return out
        if b <= end:
            out.append((a, b))
        y, q = (y + 1, 0) if q == 3 else (y, q + 1)


def download_faers(start: date = date(2004, 1, 1), end: date | None = None) -> Path:
    """FAERS report counts by brand name per receipt quarter (all and serious), one
    gzipped JSON per quarter and filter in ``raw/alt/fda/faers/``. Skips files on disk, so a
    quarter is asked for only ``FAERS_LAG_DAYS`` after its end, when its reports are in.
    Without an API key openFDA allows 240 requests a minute and 1,000 a day; this needs
    two per quarter."""
    end = min(end or date.today(), date.today() - timedelta(days=FAERS_LAG_DAYS))
    d = RAW / "faers"
    with client() as http:
        for a, b in quarters(start, end):
            for tag, extra in (("all", ""), ("serious", " AND serious:1")):
                p = d / f"{a:%Y}q{(a.month - 1) // 3 + 1}_{tag}.json.gz"
                if p.exists():
                    continue
                search = f"receivedate:[{a:%Y%m%d} TO {b:%Y%m%d}]{extra}"
                params = {
                    "search": search,
                    "count": "patient.drug.openfda.brand_name.exact",
                    "limit": 999,  # 1000 needs an API key (API_KEY_MISSING)
                }
                res = get_json(http, EVENT_API, params, pause=0.3, ok_404=True)
                total = get_json(
                    http, EVENT_API, {"search": search, "limit": 1}, pause=0.3, ok_404=True
                )
                n = (total or {}).get("meta", {}).get("results", {}).get("total")
                write_json_gz(
                    p,
                    {
                        "search": search,
                        "total_reports": n,
                        "results": (res or {}).get("results", []),
                    },
                )
                log.info("FAERS %s %s: %s reports", p.stem, search, n)
    return d


def brand_sponsors(apps: pl.DataFrame) -> pl.DataFrame:
    """brand_name -> sponsor of NDA/BLA applications and its first application number (brands
    of several sponsors are dropped: generic names and shared brands are not attributable)."""
    b = (
        apps.filter(pl.col("application_type").is_in(["NDA", "BLA"]))
        .select(pl.col("brand_names").alias("brand"), "sponsor_name", "application_number")
        .explode("brand")
        .drop_nulls()
        .with_columns(pl.col("brand").str.to_uppercase())
        .group_by("brand", "sponsor_name")
        .agg(pl.col("application_number").min())
    )
    ings = set(
        apps.select(pl.col("active_ingredients").explode().str.to_uppercase()).drop_nulls()[
            "active_ingredients"
        ]
    )
    b = b.filter(~pl.col("brand").is_in(list(ings)))
    n = b.group_by("brand").agg(pl.col("sponsor_name").n_unique().alias("n"))
    return b.join(n.filter(pl.col("n") == 1), on="brand").drop("n")


def parse_faers(apps: pl.DataFrame) -> pl.DataFrame:
    rows = []
    for p in sorted((RAW / "faers").glob("*.json.gz")):
        y, rest = p.name.split("q", 1)
        q, tag = int(rest[0]), rest.split("_", 1)[1].split(".")[0]
        r = read_json_gz(p)
        for x in r["results"]:
            rows.append((int(y), q, tag, x["term"].upper(), x["count"], r["total_reports"]))
    df = pl.DataFrame(
        rows,
        schema={
            "year": pl.Int32,
            "quarter": pl.Int32,
            "subset": pl.String,
            "brand": pl.String,
            "reports": pl.Int64,
            "quarter_total": pl.Int64,
        },
        orient="row",
    )
    df = df.with_columns(
        pl.date(
            pl.col("year") + (pl.col("quarter") == 4).cast(pl.Int32),
            (3 * pl.col("quarter")) % 12 + 1,
            1,
        )
        .dt.offset_by("-1d")
        .alias("quarter_end")
    )
    df = df.with_columns(_plus_days_next_session("quarter_end", FAERS_LAG_DAYS).alias("known"))
    return df.join(brand_sponsors(apps), on="brand", how="left")


# ------------------------------------------------------------------------------- build


def build(matcher: Matcher | None = None, faers: bool = True) -> dict[str, pl.DataFrame]:
    """Parse everything on disk, map to securities and write ``data/clean/alt/fda/``."""
    matcher = matcher or Matcher.load()
    out: dict[str, pl.DataFrame] = {}

    apps = approvals_known(parse_drugsfda())
    out["approvals"] = matcher.map_events(
        fda_owners.approvals_then(apps), "holder_then", "action_date"
    )

    out["crls"] = matcher.map_events(parse_crls(), "company_name", "letter_date")

    rec = pl.concat(
        [parse_enforcement(k) for k in ("drug", "device", "food")], how="diagonal_relaxed"
    )
    out["recalls"] = matcher.map_events(rec, "recalling_firm", "report_date")

    out["device_pma"] = matcher.map_events(
        fda_owners.pma_then(parse_pma()), "holder_then", "decision_date"
    )
    out["device_510k"] = matcher.map_events(parse_510k(), "applicant", "decision_date")

    if faers and (RAW / "faers").exists():
        fa = fda_owners.approvals_then(parse_faers(apps), day="quarter_end")
        out["faers_quarterly"] = matcher.map_events(fa, "holder_then", "quarter_end")

    for name, df in out.items():
        write_parquet_atomic(df, CLEAN / f"{name}.parquet")
        log.info("fda %s: %d rows, %d mapped", name, len(df), df["security_id"].is_not_null().sum())
    return out
