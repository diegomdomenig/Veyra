"""Release calendar: publication dates and times of the macro releases, and FOMC meetings.

- **FRED releases**: ``release/dates`` over the whole real-time range lists every date FRED
  recorded a release as published (history back to the start of ALFRED tracking for the
  release, plus scheduled future dates). Times of day are not in the API; ``RELEASE_TIMES``
  records the agency's usual release time (Eastern). A time of ``None`` means unknown or
  varying, which the known-date rule treats as after 15:30.
- **FOMC** (federalreserve.gov ``fomccalendars.htm`` for recent years and
  ``fomchistorical<year>.htm`` back to 1994, when the Committee began announcing decisions):
  every meeting, conference call and notation vote, with the date of the statement (taken
  from the statement's own URL, so a statement issued the morning after a call is dated
  right), whether a Summary of Economic Projections was released, and the minutes' release
  date. Statement times: 14:15 ET through 2012 (12:30 on the 2011-2012 press-conference
  days), 14:00 ET from 2013; unscheduled statements carry their known time where listed in
  ``UNSCHEDULED_TIMES``, else ``None``.

-> ``data/clean/macro/releases.parquet`` (release, date, time_et, known, source) and
``data/clean/macro/fomc.parquet`` (one row per meeting/call).
"""

from __future__ import annotations

import gzip
import logging
import re
from datetime import date, datetime, timedelta

import httpx
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.macro import known as K

log = logging.getLogger(__name__)

RAW_RELEASES = config.RAW_DIR / "macro" / "fred_releases"
RAW_FOMC = config.RAW_DIR / "macro" / "fomc"
CLEAN_DIR = config.DATA_DIR / "clean" / "macro"
RELEASES_PATH = CLEAN_DIR / "releases.parquet"
FOMC_PATH = CLEAN_DIR / "fomc.parquet"

FED_URL = "https://www.federalreserve.gov/monetarypolicy"
FOMC_FIRST_YEAR = 1994
UA = "Mozilla/5.0 (compatible; veyra-research)"

# FRED release id -> (usual release time ET or None if unknown/varying, comment).
RELEASE_TIMES: dict[int, tuple[str | None, str]] = {
    9: ("08:30", "Census advance retail sales"),
    10: ("08:30", "BLS CPI"),
    11: ("08:30", "BLS employment cost index"),
    13: ("09:15", "Fed G.17 industrial production"),
    17: ("16:15", "Fed H.10 FX rates, weekly on Mondays"),
    20: ("16:30", "Fed H.4.1 balance sheet, Thursdays"),
    18: ("16:15", "Fed H.15 (daily rates are 'close' series anyway)"),
    21: (None, "Fed H.6 money stock: Thursdays 16:30 until 2020, Tuesdays 13:00 since"),
    22: ("16:15", "Fed H.8 bank assets, Fridays"),
    25: ("10:00", "Census manufacturing and trade inventories and sales"),
    27: ("08:30", "Census new residential construction"),
    46: ("08:30", "BLS PPI"),
    50: ("08:30", "BLS Employment Situation"),
    53: ("08:30", "BEA GDP"),
    54: ("08:30", "BEA personal income and outlays (10:00 before the mid-2000s: still < 15:30)"),
    91: ("10:00", "University of Michigan surveys of consumers (FRED posts with a delay)"),
    92: (None, "FRED-computed real retail sales"),
    93: (None, "BEA motor vehicle supplemental estimates"),
    95: ("10:00", "Census M3 (durable goods advance report at 08:30)"),
    97: ("10:00", "Census new residential sales"),
    101: ("14:00", "FOMC statement (14:15 before 2013)"),
    109: (None, "Philadelphia Fed state coincident indexes"),
    183: ("17:00", "EIA gasoline and diesel fuel update, Mondays (Tuesday after holidays)"),
    180: ("08:30", "DOL weekly claims, Thursdays"),
    187: (None, "St. Louis Fed financial stress index, weekly"),
    188: ("08:30", "BLS import/export prices"),
    190: ("12:00", "Freddie Mac PMMS, Thursdays (10:00 in early years)"),
    191: ("14:00", "Fed senior loan officer survey"),
    192: ("10:00", "BLS JOLTS"),
    194: ("08:15", "ADP national employment report"),
    198: (None, "Kansas City Fed financial stress index, monthly"),
    200: (None, "Cboe market statistics ('close' series)"),
    205: (None, "OECD Main Economic Indicators"),
    208: (None, "Philadelphia Fed state leading indexes"),
    212: (None, "EIA spot prices ('close' series)"),
    219: ("08:30", "Chicago Fed national activity index"),
    221: ("08:30", "Chicago Fed NFCI, Wednesdays"),
    229: ("10:00", "Census construction spending"),
    242: (None, "NBER-based recession indicators (FRED)"),
    261: (None, "Chauvet-Piger recession probabilities"),
    279: (None, "Economic policy uncertainty (Baker, Bloom, Davis)"),
    304: (None, "FRED-computed interest rate spreads"),
    313: (None, "Atlanta Fed sticky-price CPI (CPI day, time varies)"),
    315: ("11:00", "Cleveland Fed median CPI (CPI day, late morning)"),
    321: ("08:30", "NY Fed Empire State manufacturing survey"),
    323: (None, "Dallas Fed trimmed-mean PCE (PCE day, time varies)"),
    351: ("08:30", "Philadelphia Fed manufacturing business outlook survey"),
    342: (None, "EIA natural gas spot prices ('close' series)"),
    365: (None, "IMF primary commodity prices, monthly"),
    374: ("10:30", "Dallas Fed Texas manufacturing outlook survey"),
    379: ("13:15", "NY Fed temporary open market operations (ON RRP results ~13:15)"),
    386: (None, "Atlanta Fed GDPNow: updated several times a month at varying times"),
    427: (None, "Moody's daily bond yields ('close' series)"),
    445: ("08:00", "NY Fed SOFR, for the previous business day"),
    456: (None, "FRED-computed real-time Sahm rule"),
    465: (None, "NY Fed weekly economic index"),
    500: (None, "Cleveland Fed inflation expectations model"),
}

# 'close' series whose FRED vintage date is a publication day after 15:30 (checked on the
# lag between observation and realtime_start): H.10 FX, published Mondays 16:15 ET.
LATE_CLOSE_RELEASES = {17}

# Statements issued outside scheduled meetings, with their release time (ET).
UNSCHEDULED_TIMES = {
    date(2007, 8, 10): "09:15",
    date(2007, 8, 17): "08:15",
    date(2008, 1, 22): "08:20",
    date(2008, 3, 11): "07:30",
    date(2008, 3, 16): "18:30",
    date(2008, 10, 8): "07:00",
    date(2010, 5, 9): "21:15",
    date(2020, 3, 3): "10:00",
    date(2020, 3, 15): "17:00",
    date(2020, 3, 23): "08:00",
}
PRESS_CONF_1230 = {
    date(2011, 4, 27), date(2011, 6, 22), date(2011, 11, 2), date(2012, 1, 25),
    date(2012, 4, 25), date(2012, 6, 20), date(2012, 9, 13), date(2012, 12, 12),
}  # fmt: skip


def release_time(release_id: int | None, kind: str) -> str | None:
    """Usual release time (ET) of a series' FRED release, None if unknown."""
    if release_id is None:
        return None
    return RELEASE_TIMES.get(int(release_id), (None, ""))[0]


def is_late(release_id: int | None, kind: str) -> bool:
    """Whether the publication date (ALFRED ``realtime_start``) is usable only from the next
    session. 'close' series: only for sources FRED dates on an after-15:30 publication day."""
    if kind == "close":
        return release_id is not None and int(release_id) in LATE_CLOSE_RELEASES
    return K.after_cutoff(release_time(release_id, kind))


def known_rule_text(kind: str, release_et: str | None, late: bool) -> str:
    if kind == "close":
        pub = "the session after publication" if late else "the publication date"
        return f"close: first session after the observation date, and not before {pub}"
    if late:
        when = "unknown time" if release_et is None else f"{release_et} ET"
        return f"release at {when}: first session after the publication date"
    return f"release at {release_et} ET: publication date (next session if not a session)"


# --------------------------------------------------------------------------- FRED releases


def download_release_dates(client, release_ids: list[int], refresh: bool = False) -> None:
    for rid in release_ids:
        path = RAW_RELEASES / f"{rid}.json.gz"
        if path.exists() and not refresh:
            continue
        info = client.get("release", release_id=rid)
        dates: list[dict] = []
        while True:
            page = client.get(
                "release/dates",
                release_id=rid,
                realtime_start="1776-07-04",
                realtime_end="9999-12-31",
                include_release_dates_with_no_data="true",
                sort_order="asc",
                limit=10000,
                offset=len(dates),
            )
            got = page.get("release_dates") or []
            dates += got
            if not got or len(dates) >= int(page.get("count", 0)):
                break
        import json

        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f".{path.name}.tmp")
        tmp.write_bytes(gzip.compress(json.dumps({"release": info, "dates": dates}).encode()))
        tmp.replace(path)


def fred_releases() -> pl.DataFrame:
    import json

    rows = []
    for path in sorted(RAW_RELEASES.glob("*.json.gz")):
        with gzip.open(path, "rb") as fh:
            doc = json.loads(fh.read())
        rel = (doc["release"].get("releases") or [{}])[0]
        rid = int(rel.get("id", path.name.split(".")[0]))
        et = RELEASE_TIMES.get(rid, (None, ""))[0]
        for d in doc["dates"]:
            rows.append(
                {
                    "release_id": rid,
                    "release": rel.get("name"),
                    "date": date.fromisoformat(d["date"]),
                    "time_et": et,
                    "source": "FRED",
                }
            )
    schema = {"release_id": pl.Int64, "release": pl.String, "date": pl.Date,
              "time_et": pl.String, "source": pl.String}  # fmt: skip
    return pl.DataFrame(rows, schema=schema).unique(["release_id", "date"])


# --------------------------------------------------------------------------- FOMC

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], 1)}  # fmt: skip


def _month(name: str) -> int:
    name = name.strip().lower().rstrip(".")
    for full, i in MONTHS.items():
        if full.startswith(name[:3]):
            return i
    raise ValueError(name)


def _parse_long_date(s: str) -> date | None:
    m = re.search(r"([A-Za-z]+)\.?\s+(\d{1,2}),\s*(\d{4})", s)
    if not m:
        return None
    try:
        return date(int(m.group(3)), _month(m.group(1)), int(m.group(2)))
    except ValueError:
        return None


def _meeting_days(year: int, month_txt: str, days_txt: str) -> tuple[date, date]:
    """('April/May', '30-1') or ('January', '27-28') or ('March', '15') -> (first, last)."""
    months = [_month(x) for x in re.split(r"[/-]", month_txt) if x.strip()]
    days = [int(x) for x in re.findall(r"\d+", days_txt)]
    first = date(year, months[0], days[0])
    # Two months only when the meeting crosses a month end ('April/May', '30-1').
    month_last = months[-1] if days[-1] < days[0] else months[0]
    return first, date(year, month_last, days[-1])


# A statement link carries its release date: monetary20150128a.htm,
# press/monetary/20080122b.htm, boarddocs/press/monetary/2003/20030129/default.htm,
# fomc/19960131DEFAULT.htm.
_DATED_HREF = re.compile(r'href="[^"]*?((?:19|20)\d{6})[^"/]*(?:/default)?\.(?:htm|pdf)"', re.I)


def _statement_date(section: str) -> date | None:
    """Date of the first dated link at or after the first 'Statement' label."""
    i = section.find("Statement")
    while i != -1:
        m = _DATED_HREF.search(section, max(0, i - 200), i + 400)
        if m:
            try:
                return datetime.strptime(m.group(1), "%Y%m%d").date()
            except ValueError:
                pass
        i = section.find("Statement", i + 1)
    return None


def _minutes_released(section: str) -> date | None:
    m = re.search(r"Released\s+([A-Za-z]+\.?\s+\d{1,2},\s*\d{4})", section)
    return _parse_long_date(m.group(1)) if m else None


def parse_historical(html: str, year: int) -> list[dict]:
    """fomchistorical<year>.htm: one panel per meeting/call, heading 'March 18 Meeting - 2008'."""
    out = []
    parts = re.split(r"<h5[^>]*>", html)[1:]
    for p in parts:
        head, _, body = p.partition("</h5>")
        m = re.match(r"\s*(.+?)\s+(Meeting|Conference Call|\(?notation vote\)?)[^-]*-\s*(\d{4})",
                     head, re.I)  # fmt: skip
        if not m:
            continue
        mt = re.match(r"([A-Za-z/\- ]+?)\s+([\d\-]+)", m.group(1).replace("–", "-"))
        if not mt:
            continue
        month_txt, days_txt = mt.group(1), mt.group(2)
        if re.search(r"[A-Za-z]+\s*\d+\s*-\s*[A-Za-z]+", m.group(1)):  # 'July 31-August 1'
            ms = re.findall(r"([A-Za-z]+)\s*(\d+)", m.group(1))
            first = date(year, _month(ms[0][0]), int(ms[0][1]))
            last = date(year, _month(ms[-1][0]), int(ms[-1][1]))
        else:
            first, last = _meeting_days(year, month_txt, days_txt)
        out.append(_row(first, last, m.group(2), body))
    return out


def parse_current(html: str) -> list[dict]:
    """fomccalendars.htm: per-year panels of fomc-meeting rows (month, days[*], links)."""
    out = []
    years = list(re.finditer(r"<h4><a id=\"\d+\">(\d{4}) FOMC Meetings</a></h4>", html))
    for i, y in enumerate(years):
        year = int(y.group(1))
        block = html[y.end() : years[i + 1].start() if i + 1 < len(years) else len(html)]
        rows = re.split(r'<div class="[^"]*\bfomc-meeting"', block)[1:]
        if not rows:
            rows = re.split(r'class="[^"]*row fomc-meeting[^"]*"', block)[1:]
        for r in rows:
            mm = re.search(r"fomc-meeting__month[^>]*>\s*<strong>([^<]+)</strong>", r)
            dd = re.search(r"fomc-meeting__date[^>]*>([^<]+)<", r)
            if not (mm and dd):
                continue
            days_txt = dd.group(1)
            first, last = _meeting_days(year, mm.group(1), days_txt)
            kind = "notation vote" if "notation" in days_txt.lower() else (
                "Conference Call" if "call" in days_txt.lower() or "unscheduled" in r.lower()
                else "Meeting")  # fmt: skip
            row = _row(first, last, kind, r)
            row["sep"] = row["sep"] or "*" in days_txt
            out.append(row)
    return out


def _row(first: date, last: date, kind: str, body: str) -> dict:
    stmt = _statement_date(body)
    k = kind.lower().strip("()")
    scheduled = k == "meeting"
    if stmt is not None and not (first <= stmt <= last + timedelta(days=3)):
        # A wrong link on the Fed's page (2007-06-28 points to a 2007-06-18 release).
        log.debug("FOMC %s: statement link dated %s; using the last meeting day", last, stmt)
        stmt = last
    if stmt is not None and scheduled and stmt < last:
        stmt = last  # scheduled statements come at the end of the meeting (1999-06-30)
    if stmt is None:
        et = None
    elif stmt in UNSCHEDULED_TIMES:
        et = UNSCHEDULED_TIMES[stmt]
    elif not scheduled or stmt != last:
        et = None  # unscheduled, time not recorded: counted from the next session
    elif stmt in PRESS_CONF_1230:
        et = "12:30"
    elif stmt.year >= 2013:
        et = "14:00"
    else:
        et = "14:15"
    return {
        "meeting_start": first,
        "meeting_end": last,
        "type": "meeting" if scheduled else ("notation vote" if "notation" in k else "call"),
        "statement_date": stmt,
        "statement_et": et,
        "sep": "SEP" in body or "Projection" in body,
        "minutes_released": _minutes_released(body),
    }


def _fetch(url: str, path, refresh: bool) -> str:
    if path.exists() and not refresh:
        with gzip.open(path, "rb") as fh:
            return fh.read().decode("utf-8", "replace")
    r = httpx.get(url, headers={"User-Agent": UA}, timeout=60, follow_redirects=True)
    r.raise_for_status()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_bytes(gzip.compress(r.content))
    tmp.replace(path)
    return r.text


def fomc(refresh: bool = False) -> pl.DataFrame:
    """Every FOMC meeting/call since 1994. Historical pages are cached for good; the current
    calendar page is re-fetched when ``refresh``."""
    rows = []
    html = _fetch(f"{FED_URL}/fomccalendars.htm", RAW_FOMC / "fomccalendars.htm.gz", refresh)
    current = parse_current(html)
    covered = {r["meeting_end"].year for r in current}
    rows += current
    for year in range(FOMC_FIRST_YEAR, date.today().year + 1):
        if year in covered:
            continue
        path = RAW_FOMC / f"fomchistorical{year}.htm.gz"
        try:
            html = _fetch(f"{FED_URL}/fomchistorical{year}.htm", path, False)
        except httpx.HTTPStatusError as e:
            log.warning("FOMC %d: %s", year, e.response.status_code)
            continue
        rows += parse_historical(html, year)
    df = pl.DataFrame(rows, infer_schema_length=None).unique("meeting_start").sort("meeting_start")
    return df


# --------------------------------------------------------------------------- build


def build(refresh: bool = False) -> pl.DataFrame:
    """Download (if needed) release dates of every release behind a curated series plus the
    FOMC calendar, and write releases.parquet and fomc.parquet."""
    from veyra.macro import fred

    ids = set()
    for sid_dir in fred.RAW_DIR.glob("*"):
        p = sid_dir / "series.json.gz"
        if p.exists():
            rid = (fred._read_gz(p)["release"] or {}).get("id")
            if rid is not None:
                ids.add(int(rid))
    ids |= set(RELEASE_TIMES)
    with fred.FredClient() as client:
        download_release_dates(client, sorted(ids), refresh=refresh)
    rel = fred_releases()
    fo = fomc(refresh=refresh)
    write_parquet_atomic(fo, FOMC_PATH)
    stmts = fo.drop_nulls("statement_date").select(
        pl.lit(None, pl.Int64).alias("release_id"),
        pl.concat_str(pl.lit("FOMC statement ("), pl.col("type"), pl.lit(")")).alias("release"),
        pl.col("statement_date").alias("date"),
        pl.col("statement_et").alias("time_et"),
        pl.lit("federalreserve.gov").alias("source"),
    )
    minutes = fo.drop_nulls("minutes_released").select(
        pl.lit(None, pl.Int64).alias("release_id"),
        pl.lit("FOMC minutes").alias("release"),
        pl.col("minutes_released").alias("date"),
        pl.lit("14:00").alias("time_et"),
        pl.lit("federalreserve.gov").alias("source"),
    )
    out = pl.concat([rel, stmts, minutes]).sort("date", "release")
    late = pl.Series(
        [K.after_cutoff(t, d) for t, d in zip(out["time_et"], out["date"], strict=True)]
    )
    on = K.session_on_or_after(out["date"], strict=False)
    after = K.session_on_or_after(out["date"], strict=True)
    out = out.with_columns(pl.when(late).then(after).otherwise(on).alias("known"))
    write_parquet_atomic(out, RELEASES_PATH)
    log.info("releases: %d rows, %d releases; FOMC rows %d", out.height,
             out["release"].n_unique(), fo.height)  # fmt: skip
    return out
