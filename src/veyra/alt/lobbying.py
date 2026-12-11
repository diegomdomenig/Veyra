"""Federal lobbying disclosures (Lobbying Disclosure Act, LD-2 reports), point in time.

**Source.** Every LD-2 is filed once, electronically, to both the Secretary of the Senate
and the Clerk of the House. The Senate's REST API (``lda.gov/api/v1``, formerly
``lda.senate.gov``, which now answers "Site Under Maintenance") allows anonymous clients 15
requests a minute at 25 filings a page: about 45 hours for the 1.3M filings since 2008, and
an API key needs an account (not used). The House Clerk publishes the same filings as bulk
XML, one zip per quarter (``disclosurespreview.house.gov/data/LD/<year>_<n>Quarter_XML.zip``,
listed in ``data/LD/LdSearchPastFilings.json``; ``MidYear``/``YearEnd`` semi-annual files
before 2008), about 33 MB each. Each zip holds one XML per filing, amendments and
terminations included, re-issued as late filings arrive (the 2015 Q1 zip was last rebuilt in
2026). These zips are complete only from 2013: older ones hold a few late filings (87 for
2010 Q1). Filings received before 2013 come from the Senate Office of Public Records' former
quarterly bulk files (``soprweb.senate.gov/downloads/<year>_<q>.zip``, by quarter of
receipt), as captured by the Internet Archive (latest capture of each file, 2020-10). Zips
are parsed into ``data/raw/alt/gov/lda/<file>.parquet`` (``senate_<year>_<q>.parquet`` for
the Senate files; every field, issues and lobbyists as lists) and then deleted: they can be
fetched again. ``manifest.parquet`` records each House file's listing stamp, and a file is
re-read when it changes.

**Point in time.** House filings carry ``signedDate``, the time the registrant signed and
submitted the e-filing ("4/13/2015 4:23:34 PM", New York time; a few give the date only);
Senate files carry ``Received`` to the millisecond, which equals the API's ``dt_posted``
(e.g. filing D7507FE8...: Received 2010-03-31T22:22:38.493, dt_posted
2010-03-31T22:22:38.493-04:00, so New York time). Electronic filings are public on receipt.
Filings cluster on the deadline evening, after 15:30, so a filing is ``known`` on the
session after its filing date (``signed`` keeps the time). LD-2s are due 20 days after the
quarter (45 days after the half-year before 2008): the median report is filed 22 days after
quarter end. Amendments and late filings are separate rows with their own dates, so a
quarter's total grows as they arrive.

**Clean table** ``data/clean/alt/gov/lobbying.parquet``, one row per filing:
house_id (House file name, or "senate:<filing uuid>"), source (house/senate), registrant, client, self_filer (the client lobbies for itself:
``amount`` is then its total lobbying expenses, else the outside firm's income from this
client), report_year, quarter (1-4; semi-annual reports use 2 and 4), report_type (Q1,
1A amendment, 1T termination, 1@ amendment of a termination ...), amendment, termination,
no_lobbying, income, expenses, amount, issue_codes (general issue areas: DEF, TAX, HCR,
...), issues (specific issue text, joined), agencies, n_lobbyists, covered_lobbyists
(lobbyists who disclosed a former covered government position), signed, filing_date, known,
and the matched ``security_id`` / ``match_how`` (client name on the filing date; for
self-filers the registrant name is tried too).

**Use.** Amendments restate a report: for a quarter's spending keep, per (senate_id,
report_year, quarter), the latest filing with ``known`` <= t. ``quarterly(asof=...)``
does that and sums to security-quarters. ``senate_id`` is "registrant-client" in each
source's own numbering, so an amendment filed after 2012 to a pre-2013 report does not
replace the original (it is added).
"""

from __future__ import annotations

import io
import logging
import re
import tempfile
import time
import xml.etree.ElementTree as ET
import zipfile
from datetime import date, datetime
from pathlib import Path

import httpx
import polars as pl

from veyra.alt import names as nm
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

BASE = "https://disclosurespreview.house.gov/data/LD/"
LISTING = BASE + "LdSearchPastFilings.json"
RAW = nm.RAW_DIR / "lda"
MANIFEST = RAW / "manifest.parquet"
CLEAN = nm.CLEAN_DIR / "lobbying.parquet"

_FILE = re.compile(
    r"^(\d{4})_(1stQuarter|2ndQuarter|3rdQuarter|4thQuarter|MidYear|YearEnd)_XML\.zip$"
)
_QUARTER = {"1stQuarter": 1, "2ndQuarter": 2, "3rdQuarter": 3, "4thQuarter": 4, "MidYear": 2,
            "YearEnd": 4}  # fmt: skip


def listing(c=None) -> pl.DataFrame:
    """Report zips on the House site: file, year, quarter, stamp (last rebuild)."""
    own = c is None
    c = c or nm.client()
    try:
        items = nm.get(c, LISTING).json()
    finally:
        if own:
            c.close()
    rows = []
    for it in items:
        m = _FILE.match(it.get("file", ""))
        if not m:
            continue  # registrations
        stamp = re.search(r"\(([^)]*)\)", it.get("name", ""))
        rows.append(
            (it["file"], int(m.group(1)), _QUARTER[m.group(2)], stamp.group(1) if stamp else "")
        )
    return pl.DataFrame(rows, schema=["file", "year", "quarter", "stamp"], orient="row").sort(
        "year", "quarter"
    )


def _t(el: ET.Element | None, tag: str) -> str | None:
    if el is None:
        return None
    v = el.findtext(tag)
    v = v.strip() if v else ""
    return v or None


def _num(s: str | None) -> float | None:
    if not s:
        return None
    try:
        return float(s.replace(",", "").replace("$", ""))
    except ValueError:
        return None


def _signed(s: str | None) -> datetime | None:
    if not s:
        return None
    for fmt in ("%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y %H:%M:%S", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def parse_filing(xml: bytes, house_id: str) -> dict | None:
    """One LD-2 XML document as a flat record."""
    try:
        r = ET.fromstring(xml)
    except ET.ParseError:
        return None
    org = _t(r, "organizationName")
    if not org:  # individual registrant
        org = " ".join(x for x in (_t(r, "firstName"), _t(r, "lastName")) if x) or None
    codes, issues, agencies, lobbyists, covered = [], [], [], [], []
    for a in r.iter("ali_info"):
        code = _t(a, "issueAreaCode")
        if code:
            codes.append(code)
        desc = (
            _t(a.find("specific_issues"), "description")
            if a.find("specific_issues") is not None
            else None
        )
        if desc:
            issues.append(desc)
        ag = _t(a, "federal_agencies")
        if ag:
            agencies.extend(x.strip() for x in ag.split(",") if x.strip())
        for lb in a.iter("lobbyist"):
            nmx = " ".join(
                x for x in (_t(lb, "lobbyistFirstName"), _t(lb, "lobbyistLastName")) if x
            )
            if nmx:
                lobbyists.append(nmx)
                if _t(lb, "coveredPosition"):
                    covered.append(nmx)
    signed = _signed(_t(r, "signedDate"))
    return {
        "house_id": house_id,
        "registrant": org,
        "client": _t(r, "clientName"),
        "self_select": _t(r, "selfSelect"),
        "client_govt": _t(r, "clientGovtEntity"),
        "senate_id": _t(r, "senateID"),
        "house_registrant_id": _t(r, "houseID"),
        "report_year": int(_t(r, "reportYear") or 0) or None,
        "report_type": _t(r, "reportType"),
        "termination_date": _t(r, "terminationDate"),
        "no_lobbying": _t(r, "noLobbying"),
        "income": _num(_t(r, "income")),
        "expenses": _num(_t(r, "expenses")),
        "expenses_method": _t(r, "expensesMethod"),
        "signed": signed,
        "registrant_state": _t(r, "state"),
        "issue_codes": sorted(set(codes)),
        "issues": " | ".join(issues)[:20000] or None,
        "agencies": sorted(set(agencies)),
        "lobbyists": sorted(set(lobbyists)),
        "covered_lobbyists": sorted(set(covered)),
        "updates": _t(r, "updates"),
    }


_SCHEMA = {
    "house_id": pl.String, "registrant": pl.String, "client": pl.String,
    "self_select": pl.String, "client_govt": pl.String, "senate_id": pl.String,
    "house_registrant_id": pl.String, "report_year": pl.Int32, "report_type": pl.String,
    "termination_date": pl.String, "no_lobbying": pl.String, "income": pl.Float64,
    "expenses": pl.Float64, "expenses_method": pl.String, "signed": pl.Datetime("us"),
    "registrant_state": pl.String, "issue_codes": pl.List(pl.String), "issues": pl.String,
    "agencies": pl.List(pl.String), "lobbyists": pl.List(pl.String),
    "covered_lobbyists": pl.List(pl.String), "updates": pl.String,
}  # fmt: skip


def parse_zip(data: bytes | Path) -> pl.DataFrame:
    src = io.BytesIO(data) if isinstance(data, bytes) else data
    rows = []
    with zipfile.ZipFile(src) as z:
        for name in z.namelist():
            if not name.lower().endswith(".xml"):
                continue
            rec = parse_filing(z.read(name), Path(name).stem)
            if rec:
                rows.append(rec)
    return pl.DataFrame(rows, schema=_SCHEMA)


def _fetch_file(c, url: str, path: Path, tries: int = 5) -> None:
    """Stream ``url`` to ``path``, retrying dropped connections."""
    for attempt in range(tries):
        try:
            with c.stream("GET", url) as r:
                r.raise_for_status()
                with open(path, "wb") as fh:
                    for chunk in r.iter_bytes(1 << 20):
                        fh.write(chunk)
            return
        except httpx.HTTPError as e:
            if attempt == tries - 1:
                raise
            log.warning("lobbying: %s: %s, retrying", url, e)
            time.sleep(10 * (attempt + 1))


def download(from_year: int = 2004, to_year: int | None = None) -> pl.DataFrame:
    """Fetch and parse every report zip not on disk or rebuilt since (resumable)."""
    RAW.mkdir(parents=True, exist_ok=True)
    with nm.client(timeout=600) as c:
        lst = listing(c).filter(pl.col("year") >= from_year)
        if to_year:
            lst = lst.filter(pl.col("year") <= to_year)
        man = pl.read_parquet(MANIFEST) if MANIFEST.exists() else None
        done = {} if man is None else dict(man.select("file", "stamp").iter_rows())
        for file, year, quarter, stamp in lst.iter_rows():
            out = RAW / file.replace(".zip", ".parquet")
            if out.exists() and done.get(file) == stamp:
                continue
            log.info("lobbying: %s (%s)", file, stamp)
            with tempfile.TemporaryDirectory() as tmp:
                zpath = Path(tmp) / file
                _fetch_file(c, BASE + file, zpath)
                df = parse_zip(zpath).with_columns(
                    pl.lit(year).alias("file_year"), pl.lit(quarter).alias("file_quarter"),
                    pl.lit(file).alias("file"),
                )  # fmt: skip
            write_parquet_atomic(df, out)
            row = pl.DataFrame({"file": [file], "stamp": [stamp], "rows": [df.height],
                                "fetched": [datetime.now()]})  # fmt: skip
            man = row if man is None else pl.concat([man.filter(pl.col("file") != file), row])
            write_parquet_atomic(man, MANIFEST)
    return man if man is not None else pl.DataFrame()


# --------------------------------------------------------------------------------------
# Before 2013: the Senate's former bulk files, from the Internet Archive
#
# The House zips are complete only from report year 2013 (2010 Q1 holds 87 filings, 2012 Q1
# 1,467, against about 18,000 a quarter since). Until 2020 the Senate Office of Public Records
# published one zip per quarter of *receipt* (``soprweb.senate.gov/downloads/<year>_<q>.zip``,
# XML in UTF-16, every filing type, each with its ``Received`` timestamp to the millisecond).
# The site is gone; the Internet Archive kept captures of each file over the years, and the
# latest capture of a past quarter holds everything received in it. Those files supply
# filings received before ``SENATE_CUTOFF``; the House zips supply the rest.

SOPR = "soprweb.senate.gov/downloads/{year}_{q}.zip"
SENATE_CUTOFF = date(2013, 1, 1)
ISSUES_URL = "https://lda.gov/api/v1/constants/filing/lobbyingactivityissues/"
_PERIOD = {"1st": 1, "2nd": 2, "3rd": 3, "4th": 4, "Mid-Year": 2, "Year-End": 4}
_TYPE_Q = {"FIRST": 1, "SECOND": 2, "THIRD": 3, "FOURTH": 4, "MID-YEAR": 2, "YEAR-END": 4}


def _issue_codes() -> dict[str, str]:
    """General issue area name (upper case) -> three-letter code, from the LDA constants."""
    import json

    path = RAW / "issue_codes.json"
    if not path.exists():
        with nm.client() as c:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(nm.get(c, ISSUES_URL).content)
    return {d["name"].upper(): d["value"] for d in json.loads(path.read_bytes())}


def parse_senate_xml(xml: bytes, codes: dict[str, str] | None = None) -> list[dict]:
    """LD-2 filings of one Senate bulk XML file (registrations are skipped)."""
    codes = codes or {}
    out = []
    root = ET.fromstring(xml)
    for f in root.iter("Filing"):
        typ = (f.get("Type") or "").upper()
        if "REGISTRATION" in typ or not typ:
            continue
        q = _TYPE_Q.get(typ.split(" ")[0])
        if q is None:
            continue
        code = (
            str(q)
            + ("A" if "AMENDMENT" in typ and "TERMINATION" not in typ else "")
            + ("T" if "TERMINATION" in typ and "AMENDMENT" not in typ else "")
            + ("@" if "TERMINATION" in typ and "AMENDMENT" in typ else "")
        )
        code = "Q" + code if len(code) == 1 else code
        reg = f.find("Registrant")
        cli = f.find("Client")
        issues = [(i.get("Code") or "", i.get("SpecificIssue") or "") for i in f.iter("Issue")]
        lobs = [lb for lb in f.iter("Lobbyist") if lb.get("LobbyistName")]
        amount = f.get("Amount")
        self_filer = cli is not None and (cli.get("SelfFiler") or "").upper() == "TRUE"
        received = f.get("Received")
        try:
            signed = datetime.fromisoformat(received[:19]) if received else None
        except ValueError:
            signed = None
        out.append(
            {
                "house_id": "senate:" + (f.get("ID") or ""),
                "registrant": reg.get("RegistrantName") if reg is not None else None,
                "client": cli.get("ClientName") if cli is not None else None,
                "self_select": "Y" if self_filer else "N",
                "client_govt": "Y"
                if cli is not None and (cli.get("IsStateOrLocalGov") or "").upper() == "TRUE"
                else "N",
                "senate_id": f"{reg.get('RegistrantID') if reg is not None else ''}-"
                f"{cli.get('ClientID') if cli is not None else ''}",
                "house_registrant_id": None,
                "report_year": int(f.get("Year")) if (f.get("Year") or "").isdigit() else None,
                "report_type": code,
                "termination_date": None,
                "no_lobbying": "Y" if "NO ACTIVITY" in typ else None,
                "income": None if self_filer else _num(amount),
                "expenses": _num(amount) if self_filer else None,
                "expenses_method": None,
                "signed": signed,
                "registrant_state": None,
                "issue_codes": sorted({codes.get(c.upper(), c) for c, _ in issues if c}),
                "issues": " | ".join(x for _, x in issues if x)[:20000] or None,
                "agencies": sorted(
                    {
                        g.get("GovEntityName")
                        for g in f.iter("GovernmentEntity")
                        if g.get("GovEntityName")
                    }
                ),  # fmt: skip
                "lobbyists": sorted({lb.get("LobbyistName") for lb in lobs}),
                "covered_lobbyists": sorted(
                    {
                        lb.get("LobbyistName")
                        for lb in lobs
                        if (lb.get("LobbyistCoveredGovPositionIndicator") or "") == "COVERED"
                    }
                ),  # fmt: skip
                "updates": None,
                "file_year": int(f.get("Year")) if (f.get("Year") or "").isdigit() else None,
                "file_quarter": q,
            }
        )
    return out


def senate_archive_download(years: range = range(2004, 2013)) -> int:
    """Latest Internet Archive capture of each Senate quarterly file (resumable)."""
    import zipfile

    from veyra.alt.contracts import CDX, WAYBACK

    codes = _issue_codes()
    n = 0
    with nm.client(timeout=600) as c:
        for y in years:
            for q in range(1, 5):
                out = RAW / f"senate_{y}_{q}.parquet"
                if out.exists():
                    continue
                url = SOPR.format(year=y, q=q)
                rows = nm.get(c, CDX, params={"url": url, "fl": "timestamp,original,length",
                                              "filter": "statuscode:200",
                                              "output": "json"}).json()[1:]  # fmt: skip
                if not rows:
                    log.warning("lobbying: no capture of %s", url)
                    continue
                ts, original, _ = rows[-1]
                with tempfile.TemporaryDirectory() as tmp:
                    zpath = Path(tmp) / "f.zip"
                    _fetch_file(c, WAYBACK.format(ts=ts, url=original), zpath)
                    recs = []
                    with zipfile.ZipFile(zpath) as z:
                        for name in z.namelist():
                            if name.lower().endswith(".xml"):
                                recs += parse_senate_xml(z.read(name), codes)
                df = pl.DataFrame(recs, schema={**_SCHEMA, "file_year": pl.Int32,
                                                "file_quarter": pl.Int32})  # fmt: skip
                df = df.with_columns(pl.lit(f"senate_{y}_{q}@{ts}").alias("file"))
                write_parquet_atomic(df, out)
                n += 1
                log.info("lobbying: senate %d Q%d (capture %s): %d filings", y, q, ts, df.height)
    return n


def build(matcher: nm.NameMatcher | None = None) -> pl.DataFrame:
    files = sorted(RAW.glob("*_XML.parquet"))
    if not files:
        raise FileNotFoundError("no parsed LDA files: run download() first")
    house = pl.concat([pl.read_parquet(f) for f in files], how="diagonal_relaxed")
    house = house.filter(pl.col("signed").dt.date() >= SENATE_CUTOFF).with_columns(
        pl.lit("house").alias("source")
    )
    sen = sorted(RAW.glob("senate_*.parquet"))
    parts = [house]
    if sen:
        senate = pl.concat([pl.read_parquet(f) for f in sen], how="diagonal_relaxed")
        parts.append(
            senate.filter(pl.col("signed").dt.date() < SENATE_CUTOFF).with_columns(
                pl.lit("senate").alias("source")
            )
        )
    df = pl.concat(parts, how="diagonal_relaxed")
    rt = pl.col("report_type").fill_null("")
    df = (
        df.with_columns(
            pl.col("signed").dt.date().alias("filing_date"),
            pl.col("file_quarter").alias("quarter"),
            (rt.str.contains("A") | rt.str.contains("@")).alias("amendment"),
            (rt.str.contains("T") | rt.str.contains("@")).alias("termination"),
            (pl.col("self_select") == "Y").alias("self_filer"),
            (pl.col("no_lobbying") == "Y").alias("no_activity"),
        )
        .with_columns(
            pl.when(pl.col("self_filer"))
            .then(pl.coalesce("expenses", "income"))
            .otherwise(pl.coalesce("income", "expenses"))
            .fill_null(0.0)
            .alias("amount"),
            pl.col("covered_lobbyists").list.len().alias("n_covered"),
            pl.col("lobbyists").list.len().alias("n_lobbyists"),
        )
        .filter(pl.col("filing_date").is_not_null())
        .unique("house_id", keep="last")  # a filing listed in two files
    )
    df = nm.add_known(df, "filing_date")
    matcher = matcher or nm.NameMatcher.load()
    df = matcher.frame(df, "client", "filing_date")
    # self-filers whose client name failed: try the registrant's name
    miss = df.filter(pl.col("security_id").is_null() & pl.col("self_filer"))
    if miss.height:
        alt = matcher.frame(miss.drop("security_id", "match_how", "match_key"), "registrant",
                            "filing_date")  # fmt: skip
        df = pl.concat([df.join(alt.select("house_id"), on="house_id", how="anti"), alt],
                       how="diagonal_relaxed")  # fmt: skip
    df = df.sort("filing_date", "house_id")
    write_parquet_atomic(df, CLEAN)
    log.info(
        "lobbying: %d filings %s-%s, %.1f%% matched",
        df.height,
        df["report_year"].min(),
        df["report_year"].max(),
        100 * df["security_id"].is_not_null().mean(),
    )
    return df


def quarterly(asof: date | None = None, df: pl.DataFrame | None = None) -> pl.DataFrame:
    """Lobbying amount per (security_id, report_year, quarter) as known at ``asof`` (default:
    everything): per registrant-client report the latest filing known by then (amendments
    replace the original), summed over registrants. ``known`` is the date the last counted
    filing became public."""
    df = df if df is not None else pl.read_parquet(CLEAN)
    df = df.drop_nulls("security_id")
    if asof is not None:
        df = df.filter(pl.col("known") <= asof)
    latest = df.sort("signed").unique(["senate_id", "report_year", "quarter"], keep="last")
    return (
        latest.group_by("security_id", "report_year", "quarter")
        .agg(
            pl.col("amount").sum(),
            pl.col("registrant").n_unique().alias("n_registrants"),
            pl.col("issue_codes")
            .list.explode(keep_nulls=False, empty_as_null=False)
            .unique()
            .alias("issue_codes"),
            pl.col("n_covered").sum(),
            pl.col("known").max(),
        )
        .sort("security_id", "report_year", "quarter")
    )


def check_posting(n: int = 10) -> pl.DataFrame:
    """Compare House ``signed`` with the Senate API's ``dt_posted`` for ``n`` filings of a
    sample client (``n`` / 25 requests, within the anonymous limit)."""
    df = pl.read_parquet(CLEAN).filter(pl.col("client").str.to_uppercase().str.contains("BOEING"))
    out = []
    with nm.client() as c:
        r = nm.get(c, "https://lda.gov/api/v1/filings/",
                   params={"client_name": "Boeing", "filing_year": 2015, "page_size": 25})  # fmt: skip
        for f in r.json().get("results", [])[:n]:
            out.append((f["registrant"]["name"], f["client"]["name"], f["filing_period"],
                        f["filing_type"], f["dt_posted"]))  # fmt: skip
    api = pl.DataFrame(out, schema=["registrant", "client", "period", "type", "dt_posted"],
                       orient="row")  # fmt: skip
    return api.join(
        df.select("registrant", "client", "quarter", "report_type", "signed"),
        on=["registrant", "client"],
        how="left",
    )
