"""Industry clinical trials from ClinicalTrials.gov, mapped to universe sponsors.

**Source.** ClinicalTrials.gov API v2 (``/api/v2/studies``, no key), every study with an
industry lead sponsor or collaborator (``AREA[LeadSponsorClass]INDUSTRY OR
AREA[CollaboratorClass]INDUSTRY``, about 171k studies in 2026-12), selected fields only,
1000 per page. Each download is a dated snapshot of gzipped pages in
``data/raw/alt/trials/<YYYY-MM-DD>/`` with a manifest (the next page token), so an
interrupted download resumes and successive snapshots can be diffed.

**No record history.** The version history behind the site's "record history" tab lives on
an internal endpoint (``/api/int/studies/<nct>/history``) that answers 403 to scripted
clients, and the documented v2 API serves only the current version. So status changes are
dated from the dates the current record carries, conservatively, and exactly from our
own snapshots once there are two of them (``snapshot_changes``).

**Point in time** (``events``). ClinicalTrials.gov stamps posting dates without a time of
day, so every event is known from the session after its date:

- ``registered``: ``study_first_post_date`` (the record went public that day).
- ``results_posted``: ``results_first_post_date``.
- ``stopped`` (TERMINATED, WITHDRAWN, SUSPENDED) and ``completed`` (COMPLETED with an
  actual primary completion date): the current record cannot say when the status was first
  posted, only that it was public by ``last_update_post_date``. That date is an upper
  bound, so ``known`` is never early but can be years late for old records edited since
  (``date_basis = 'last_update_bound'``). Use ``primary_completion_date`` (ACTUAL) for the
  economic timing and ``known`` for tradability.
- Everything else in the record (phase, conditions, enrollment, sponsor names) is the
  *current* version. Trials of a company bought later show the buyer (Medivation's, Pfizer).
  Where the study's own id (or, for a collaborator, the drug) proves whose it was,
  ``trial_owners`` maps the sponsor by the name of the event's date; where the old name was
  kept, alone or before "a subsidiary of", ``sponsors`` does. The rest count for the present
  name's company before the deal too (``trial_owners.unknown_owners`` counts what looks like
  it). So a company bought later still shows fewer trials than it ran: having none is not a
  fact of its time and must not serve as a signal or a filter.

**Clean tables** in ``data/clean/alt/trials/``: ``studies.parquet`` (one row per study,
latest snapshot), ``study_sponsors.parquet`` (study x industry sponsor role x security, mapped
at ``study_first_post_date``), ``events.parquet`` (study x event x security, mapped at the
event date, with ``known``).
"""

from __future__ import annotations

import logging
from datetime import date
from pathlib import Path

import polars as pl

from veyra.alt.sponsors import (
    CLEAN_ALT,
    RAW_ALT,
    Matcher,
    client,
    get_json,
    known_after,
    read_json_gz,
)
from veyra.alt.trial_owners import names_then
from veyra.ingest.atomic import write_json_gz
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

RAW = RAW_ALT / "trials"
CLEAN = CLEAN_ALT / "trials"
API = "https://clinicaltrials.gov/api/v2/studies"
QUERY = "AREA[LeadSponsorClass]INDUSTRY OR AREA[CollaboratorClass]INDUSTRY"
FIELDS = [
    "NCTId",
    "BriefTitle",
    "Acronym",
    "OrgStudyId",
    "LeadSponsorName",
    "LeadSponsorClass",
    "CollaboratorName",
    "CollaboratorClass",
    "StudyType",
    "Phase",
    "Condition",
    "InterventionType",
    "InterventionName",
    "OverallStatus",
    "WhyStopped",
    "StartDate",
    "PrimaryCompletionDate",
    "PrimaryCompletionDateType",
    "CompletionDate",
    "StudyFirstSubmitDate",
    "StudyFirstPostDate",
    "ResultsFirstSubmitDate",
    "ResultsFirstPostDate",
    "LastUpdateSubmitDate",
    "LastUpdatePostDate",
    "StatusVerifiedDate",
    "EnrollmentCount",
    "EnrollmentType",
    "DesignPrimaryPurpose",
    "DesignAllocation",
    "HasResults",
]
PAGE_SIZE = 1000
STOPPED = ("TERMINATED", "WITHDRAWN", "SUSPENDED")


def download(snapshot: date | None = None, pause: float = 1.3) -> Path:
    """Download (or resume) the snapshot of ``snapshot`` (default: today's, else the
    latest unfinished one). Returns the snapshot directory. ~171 requests; the API
    allows about 50 a minute, so ``pause`` keeps us under it."""
    snapshot = snapshot or _unfinished() or date.today()
    d = RAW / snapshot.isoformat()
    manifest_path = d / "manifest.json.gz"
    m = read_json_gz(manifest_path) if manifest_path.exists() else {"pages": 0, "token": None}
    if m.get("done"):
        return d
    params = {"query.term": QUERY, "fields": ",".join(FIELDS), "pageSize": PAGE_SIZE}
    with client() as http:
        if m["pages"] == 0:
            first = get_json(http, API, {**params, "countTotal": "true", "pageSize": 1})
            m["total"] = first.get("totalCount")
            log.info("trials: %s studies to fetch", m["total"])
        while True:
            p = dict(params)
            if m["token"]:
                p["pageToken"] = m["token"]
            page = get_json(http, API, p, pause=pause)
            n = m["pages"] + 1
            write_json_gz(d / f"page_{n:04d}.json.gz", page["studies"])
            m["pages"], m["token"] = n, page.get("nextPageToken")
            if not m["token"]:
                m["done"] = True
            write_json_gz(manifest_path, m)
            if n % 20 == 0:
                log.info("trials: %d pages", n)
            if m.get("done"):
                break
    return d


def _unfinished() -> date | None:
    for d in sorted(RAW.glob("20*"), reverse=True):
        mp = d / "manifest.json.gz"
        if mp.exists() and not read_json_gz(mp).get("done"):
            return date.fromisoformat(d.name)
    return None


def snapshots() -> list[Path]:
    return [
        d
        for d in sorted(RAW.glob("20*"))
        if (d / "manifest.json.gz").exists() and read_json_gz(d / "manifest.json.gz").get("done")
    ]


# ----------------------------------------------------------------------------- parsing


def _date(s: str | None) -> date | None:
    """ClinicalTrials.gov dates: YYYY-MM-DD or YYYY-MM (taken as the month's first day)."""
    if not s:
        return None
    try:
        if len(s) == 7:
            return date(int(s[:4]), int(s[5:7]), 1)
        return date.fromisoformat(s[:10])
    except ValueError:
        return None


def parse_study(s: dict) -> dict:
    p = s.get("protocolSection", {})
    ident = p.get("identificationModule", {})
    st = p.get("statusModule", {})
    sp = p.get("sponsorCollaboratorsModule", {})
    de = p.get("designModule", {})
    lead = sp.get("leadSponsor", {}) or {}
    collab = sp.get("collaborators", []) or []
    phases = de.get("phases", []) or []
    interventions = p.get("armsInterventionsModule", {}).get("interventions", []) or []

    def struct(k: str) -> dict:
        return st.get(k, {}) or {}

    return {
        "nct_id": ident.get("nctId"),
        "org_study_id": (ident.get("orgStudyIdInfo") or {}).get("id"),
        "title": ident.get("briefTitle"),
        "acronym": ident.get("acronym"),
        "lead_sponsor": lead.get("name"),
        "lead_class": lead.get("class"),
        "collaborators": [c.get("name") for c in collab],
        "collaborator_classes": [c.get("class") for c in collab],
        "study_type": de.get("studyType"),
        "phases": phases,
        "phase": _phase(phases),
        "conditions": p.get("conditionsModule", {}).get("conditions", []) or [],
        "intervention_types": sorted({i.get("type") for i in interventions if i.get("type")}),
        "interventions": [i.get("name") for i in interventions if i.get("name")],
        "status": st.get("overallStatus"),
        "why_stopped": st.get("whyStopped"),
        "start_date": _date(struct("startDateStruct").get("date")),
        "primary_completion_date": _date(struct("primaryCompletionDateStruct").get("date")),
        "primary_completion_type": struct("primaryCompletionDateStruct").get("type"),
        "completion_date": _date(struct("completionDateStruct").get("date")),
        "first_submit_date": _date(st.get("studyFirstSubmitDate")),
        "first_post_date": _date(struct("studyFirstPostDateStruct").get("date")),
        "results_first_submit_date": _date(st.get("resultsFirstSubmitDate")),
        "results_first_post_date": _date(struct("resultsFirstPostDateStruct").get("date")),
        "last_update_submit_date": _date(st.get("lastUpdateSubmitDate")),
        "last_update_post_date": _date(struct("lastUpdatePostDateStruct").get("date")),
        "status_verified_month": _date(st.get("statusVerifiedDate")),
        "enrollment": (de.get("enrollmentInfo") or {}).get("count"),
        "enrollment_type": (de.get("enrollmentInfo") or {}).get("type"),
        "primary_purpose": (de.get("designInfo") or {}).get("primaryPurpose"),
        "allocation": (de.get("designInfo") or {}).get("allocation"),
        "has_results": bool(s.get("hasResults")),
    }


def _phase(phases: list[str]) -> str | None:
    """One label: the highest phase (PHASE2/PHASE3 trials count as PHASE3), EARLY_PHASE1,
    or NA for device and behavioural studies."""
    order = ["NA", "EARLY_PHASE1", "PHASE1", "PHASE2", "PHASE3", "PHASE4"]
    ps = [p for p in phases if p in order]
    return max(ps, key=order.index) if ps else None


STUDY_SCHEMA = {
    "nct_id": pl.String,
    "org_study_id": pl.String,
    "title": pl.String,
    "acronym": pl.String,
    "lead_sponsor": pl.String,
    "lead_class": pl.String,
    "collaborators": pl.List(pl.String),
    "collaborator_classes": pl.List(pl.String),
    "study_type": pl.String,
    "phases": pl.List(pl.String),
    "phase": pl.String,
    "conditions": pl.List(pl.String),
    "intervention_types": pl.List(pl.String),
    "interventions": pl.List(pl.String),
    "status": pl.String,
    "why_stopped": pl.String,
    "start_date": pl.Date,
    "primary_completion_date": pl.Date,
    "primary_completion_type": pl.String,
    "completion_date": pl.Date,
    "first_submit_date": pl.Date,
    "first_post_date": pl.Date,
    "results_first_submit_date": pl.Date,
    "results_first_post_date": pl.Date,
    "last_update_submit_date": pl.Date,
    "last_update_post_date": pl.Date,
    "status_verified_month": pl.Date,
    "enrollment": pl.Int64,
    "enrollment_type": pl.String,
    "primary_purpose": pl.String,
    "allocation": pl.String,
    "has_results": pl.Boolean,
}


def read_snapshot(d: Path) -> pl.DataFrame:
    rows = []
    for f in sorted(d.glob("page_*.json.gz")):
        rows.extend(parse_study(s) for s in read_json_gz(f))
    df = pl.DataFrame(rows, schema=STUDY_SCHEMA, orient="row")
    return df.unique("nct_id", keep="last").with_columns(
        pl.lit(date.fromisoformat(d.name)).alias("snapshot")
    )


def sponsors_long(studies: pl.DataFrame) -> pl.DataFrame:
    """One row per study and industry sponsor: nct_id, role (lead/collaborator), sponsor."""
    lead = studies.filter(pl.col("lead_class") == "INDUSTRY").select(
        "nct_id", pl.lit("lead").alias("role"), pl.col("lead_sponsor").alias("sponsor")
    )
    col = (
        studies.select("nct_id", "collaborators", "collaborator_classes")
        .explode("collaborators", "collaborator_classes")
        .filter(pl.col("collaborator_classes") == "INDUSTRY")
        .select(
            "nct_id", pl.lit("collaborator").alias("role"), pl.col("collaborators").alias("sponsor")
        )
    )
    return pl.concat([lead, col]).drop_nulls("sponsor").unique()


def study_text(studies: pl.DataFrame) -> pl.DataFrame:
    """nct_id and ``text``: the title and the interventions, by which ``trial_owners`` knows a
    drug or device."""
    return studies.select(
        "nct_id",
        pl.concat_str(
            pl.col("title"),
            pl.col("interventions").list.join("; "),
            separator=" | ",
            ignore_nulls=True,
        ).alias("text"),
    )


def _map_then(matcher, sp: pl.DataFrame, studies: pl.DataFrame, day: str) -> pl.DataFrame:
    """``matcher.map_events`` of ``sponsors_long`` rows on the date ``day``, by the name of that
    day where the study shows that it was bought with its company (``trial_owners``): the lead
    sponsor by the study id, which is the lead's own, a collaborator by the drug. ``sponsor``
    itself stays as the register shows it."""
    x = sp.join(studies.select("nct_id", "org_study_id"), on="nct_id", how="left")
    x = x.join(study_text(studies), on="nct_id", how="left")
    x = names_then(x, "sponsor", "org_study_id", day, "text", "role")
    return matcher.map_events(x.drop("text"), "sponsor_then", day).drop(
        "sponsor_then", "org_study_id"
    )


def events(studies: pl.DataFrame) -> pl.DataFrame:
    """Dated trial events (see module docstring): nct_id, event, event_date, date_basis."""
    s = studies
    reg = s.select(
        "nct_id",
        pl.lit("registered").alias("event"),
        pl.col("first_post_date").alias("event_date"),
        pl.lit("posted").alias("date_basis"),
    )
    res = s.filter(pl.col("results_first_post_date").is_not_null()).select(
        "nct_id",
        pl.lit("results_posted").alias("event"),
        pl.col("results_first_post_date").alias("event_date"),
        pl.lit("posted").alias("date_basis"),
    )
    stop = s.filter(pl.col("status").is_in(STOPPED)).select(
        "nct_id",
        pl.col("status").str.to_lowercase().alias("event"),
        pl.col("last_update_post_date").alias("event_date"),
        pl.lit("last_update_bound").alias("date_basis"),
    )
    done = s.filter(
        (pl.col("status") == "COMPLETED") & (pl.col("primary_completion_type") == "ACTUAL")
    ).select(
        "nct_id",
        pl.lit("completed").alias("event"),
        pl.col("last_update_post_date").alias("event_date"),
        pl.lit("last_update_bound").alias("date_basis"),
    )
    return pl.concat([reg, res, stop, done]).drop_nulls("event_date")


def snapshot_changes(old: pl.DataFrame, new: pl.DataFrame) -> pl.DataFrame:
    """Status changes and newly posted results between two snapshots, dated by the newer
    record's ``last_update_post_date`` when it falls after the old snapshot, else by the
    new snapshot date: nct_id, event, event_date, date_basis = 'snapshot'."""
    j = new.join(
        old.select(
            "nct_id",
            pl.col("status").alias("old_status"),
            pl.col("has_results").alias("old_results"),
        ),
        on="nct_id",
        how="left",
    )
    when = (
        pl.when(pl.col("last_update_post_date") > old["snapshot"][0])
        .then(pl.col("last_update_post_date"))
        .otherwise(pl.col("snapshot"))
    )
    status = j.filter(
        pl.col("old_status").is_not_null() & (pl.col("status") != pl.col("old_status"))
    ).select(
        "nct_id",
        (pl.lit("status_") + pl.col("status").str.to_lowercase()).alias("event"),
        when.alias("event_date"),
        pl.lit("snapshot").alias("date_basis"),
    )
    res = j.filter(pl.col("has_results") & ~pl.col("old_results").fill_null(True)).select(
        "nct_id",
        pl.lit("results_posted").alias("event"),
        when.alias("event_date"),
        pl.lit("snapshot").alias("date_basis"),
    )
    return pl.concat([status, res])


def build(matcher: Matcher | None = None) -> dict[str, pl.DataFrame]:
    snaps = snapshots()
    if not snaps:
        raise RuntimeError("no finished trials snapshot: run trials.download() first")
    studies = read_snapshot(snaps[-1])
    matcher = matcher or Matcher.load()
    sp = sponsors_long(studies).join(studies.select("nct_id", "first_post_date"), on="nct_id")
    sp = _map_then(matcher, sp, studies, "first_post_date")
    ev = events(studies)
    for a, b in zip(snaps[:-1], snaps[1:], strict=False):
        ev = pl.concat([ev, snapshot_changes(read_snapshot(a), read_snapshot(b))])
    ev = ev.with_columns(known_after("event_date").alias("known"))
    # map each event through every industry sponsor of the study at the event date
    evs = ev.join(sponsors_long(studies), on="nct_id")
    evs = _map_then(matcher, evs, studies, "event_date").filter(pl.col("security_id").is_not_null())
    evs = evs.join(
        studies.select(
            "nct_id",
            "phase",
            "study_type",
            "status",
            "enrollment",
            "primary_completion_date",
            "conditions",
        ),
        on="nct_id",
    )
    out = {
        "studies": studies,
        "study_sponsors": sp,
        "events": evs.sort("known", "nct_id"),
    }
    for name, df in out.items():
        write_parquet_atomic(df, CLEAN / f"{name}.parquet")
        log.info("trials %s: %d rows", name, len(df))
    return out
