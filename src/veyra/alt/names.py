"""Shared helpers for the government datasets (``veyra.alt.contracts``, ``.lobbying``,
``.congress``): polite HTTP, gzip storage, session rolling and, above all, matching the
free-text company names those sources carry to our securities, point in time.

**Name index.** Every security that was ever a universe member (or eligible) gets its names
by date: the monthly point-in-time names of the universe table (``pit_name``), the ticker
map's names, and the current and former EDGAR names of its validated CIKs (cached under
``data/raw/sec/submissions``), each with the dates it applied. A name is reduced to a
*key*: its words without legal forms, share classes, parentheticals and punctuation
(``veyra.sec.ciks.words``), so "L-3 Communications Corp." and "L3 COMMUNICATIONS HOLDINGS
INC" become ``L 3 COMMUNICATIONS`` and ``L3 COMMUNICATIONS``.

**Matching** (``NameMatcher.match(name, on)``), strongest first:

1. ``alias``: a curated subsidiary or brand (``ALIASES``) with the dates its parent owned it
   (Sikorsky: United Technologies until 2015-11-06, then Lockheed Martin).
2. ``exact``: the source name's key equals a key some security carried around ``on``.
3. ``prefix``: a security's key is the leading words of the source name ("Lockheed Martin
   Rotary and Mission Systems" -> LOCKHEED MARTIN), for keys of at least two words or one
   distinctive word of 5+ letters not in ``AMBIGUOUS`` or ``NOT_ALONE``.

A key is used only within ``SLACK_DAYS`` of the dates a security carried it (``near_from``,
``near_to``) and of its trading life, and only when it points to one company at that date (share
classes of one company count as one; the most liquid line, the universe member, is returned).
Ambiguous names are left unmatched. A name the company took later counts for its earlier years
only for the whole name (``exact_from``, see ``_later_name_from``): "Eli Lilly and Company" of
2010 is LILLY ELI & CO's, "Acuity Consulting" of 2010 is not Acuity Brands'.
Every match records ``match_how`` so research can restrict itself to exact and alias matches.
"""

from __future__ import annotations

import gzip
import json
import logging
import re
import time
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.ingest.atomic import write_gz as write_gz  # re-export
from veyra.qa import nyse_calendar
from veyra.sec import ciks

log = logging.getLogger(__name__)

USER_AGENT = "Veyra-research/0.1"
RAW_DIR = config.RAW_DIR / "alt" / "gov"
CLEAN_DIR = config.DATA_DIR / "clean" / "alt" / "gov"
NAME_INDEX = CLEAN_DIR / "name_index.parquet"

MERGED = frozenset({"HORNBECK OFFSHORE SERVICES"})  # Helix's name since they merged in 2026
SLACK_DAYS = 365  # a name is matched up to this long outside the dates it was seen
NEW_NAME_DAYS = 60  # a name taken so shortly before a merger belongs to the merged company
FIRST_SESSION = date(2004, 1, 2)  # of the price data: a line that starts here is older
OPEN_FIRST, OPEN_LAST = date(2000, 1, 1), date(2099, 12, 31)  # open ends of security_ciks


# --------------------------------------------------------------------------------------
# HTTP and storage


def client(timeout: float = 60.0, **kw) -> httpx.Client:
    return httpx.Client(
        headers={"User-Agent": USER_AGENT},
        timeout=timeout,
        follow_redirects=True,
        **kw,
    )


class Gone(Exception):
    """The resource does not exist (404/410)."""


def get(
    c: httpx.Client,
    url: str,
    *,
    params: dict | None = None,
    tries: int = 6,
    pause: float = 0.0,
    method: str = "GET",
    data: dict | None = None,
) -> httpx.Response:
    """GET (or POST) with retries on 429, 5xx and network errors; backs off exponentially and
    honours Retry-After. 404/410 raise ``Gone``."""
    wait = 5.0
    for attempt in range(tries):
        try:
            r = c.request(method, url, params=params, data=data)
        except httpx.HTTPError as e:
            if attempt == tries - 1:
                raise
            log.warning("%s: %s, retrying in %.0fs", url, e, wait)
            time.sleep(wait)
            wait = min(wait * 2, 300)
            continue
        if r.status_code in (404, 410):
            raise Gone(url)
        if r.status_code == 429 or r.status_code >= 500:
            if attempt == tries - 1:
                r.raise_for_status()
            ra = r.headers.get("Retry-After")
            delay = float(ra) if ra and ra.isdigit() else wait
            log.warning("%s: HTTP %d, retrying in %.0fs", url, r.status_code, delay)
            time.sleep(delay)
            wait = min(wait * 2, 300)
            continue
        r.raise_for_status()
        if pause:
            time.sleep(pause)
        return r
    raise RuntimeError("unreachable")


def read_gz(path: Path) -> bytes:
    with gzip.open(path, "rb") as fh:
        return fh.read()


def decode(body: bytes) -> str:
    try:
        return body.decode("utf-8")
    except UnicodeDecodeError:
        return body.decode("cp1252", errors="replace")


# --------------------------------------------------------------------------------------
# Sessions


def session_on_or_after(d: date) -> date:
    return d if nyse_calendar.is_session(d) else nyse_calendar.next_session(d)


def session_after(d: date) -> date:
    """The first session strictly after day ``d``: the ``known`` date of anything published
    after the 15:30 decision time on ``d`` (or on a non-session day)."""
    return nyse_calendar.next_session(d)


def add_known(df: pl.DataFrame, col: str, out: str = "known") -> pl.DataFrame:
    """``out`` = the first session strictly after date column ``col``."""
    days = df[col].drop_nulls().unique().to_list()
    m = {d: session_after(d) for d in days}
    return df.with_columns(
        pl.col(col).replace_strict(m, default=None, return_dtype=pl.Date).alias(out)
    )


# --------------------------------------------------------------------------------------
# Name keys

_SUFFIX = re.compile(
    r"\b(D/?B/?A|DBA|F/?K/?A|FKA|A/?K/?A|AKA|FORMERLY)\b.*$"  # "X dba Y": keep X
)
_EXTRA_LEGAL = {"LLP", "PLLC", "PC", "LLLP", "NA", "N", "A", "USA", "US", "U", "S", "INCORPORATED"}


def key_words(name: str | None) -> list[str]:
    """Words of a company name used for matching: ``ciks.words`` (no legal forms, share
    classes or parentheticals), "dba"/"fka" tails cut, and trailing USA/US/NA dropped."""
    return list(_key_words(name)) if name else []


@lru_cache(maxsize=1 << 17)  # the bulk files repeat a name on many dates
def _key_words(name: str) -> tuple[str, ...]:
    s = name.upper()
    s = _SUFFIX.sub(" ", s)
    s = re.sub(r"(?<![A-Z0-9])([A-Z])\.", r"\1", s)  # "L.L.C." -> LLC, "U.S." -> US
    w = ciks.words(s)
    while w and w[-1] in _EXTRA_LEGAL:
        w.pop()
    return tuple(w)


def name_key(name: str | None) -> str:
    return " ".join(key_words(name))


# generic trailing words: "American Airlines Group" and "Honeywell International" are also
# known as AMERICAN AIRLINES and HONEYWELL
_GENERIC_TAIL = """GROUP COMPANIES INTERNATIONAL INTL WORLDWIDE GLOBAL INDUSTRIES ENTERPRISES
    CORPORATION SERVICES AMERICA AMERICAS NORTH USA US ENERGY TECHNOLOGIES TECHNOLOGY
    SYSTEMS SOLUTIONS PRODUCTS"""
GENERIC_TAIL = frozenset(_GENERIC_TAIL.split())


def core_words(kw: list[str]) -> list[str]:
    """``kw`` without one generic trailing word, if what remains still names a company (two
    words, or one distinctive word of 5+ letters); else ``kw``."""
    if len(kw) < 2 or kw[-1] not in GENERIC_TAIL:
        return kw
    w = kw[:-1]  # one word only: HEALTHCARE SERVICES GROUP -> HEALTHCARE SERVICES
    if len(w) >= 2 or (len(w[0]) >= 5 and w[0] not in ciks.STOPWORDS and w[0] not in AMBIGUOUS):
        return w
    return kw


# names of trade associations, charities and governments: when one of these words follows the
# first word, the name is matched only exactly or by alias, never by prefix or core ("Edison
# Electric Institute" is not Edison International; "Alliance Data Systems" still matches)
_ORG = """
    ASSOCIATION ASSN ASSOC INSTITUTE COUNCIL COALITION FEDERATION SOCIETY CAMPAIGN
    FOUNDATION LEAGUE ALLIANCE CENTER CENTRE UNIVERSITY COLLEGE PILOTS COMMITTEE CHAMBER
    TRIBE TRIBAL AUTHORITY CITY COUNTY DISTRICT COMMISSION BOARD DEPARTMENT CONFERENCE
    ACADEMY ROUNDTABLE GUILD SCHOOL HOSPITAL CLINIC MANUFACTURERS PRODUCERS GROWERS
    WORKERS EMPLOYEES RETIREES CONSORTIUM CHURCH
    """
ORG_WORDS = frozenset(_ORG.split())

# single words too generic to identify a company by prefix ("Apple Valley Construction")
_AMBIGUOUS = """
    AMERICAN AMERICA NATIONAL GENERAL UNITED FIRST GLOBAL INTERNATIONAL ADVANCED APPLIED
    SOUTHERN NORTHERN WESTERN EASTERN PACIFIC ATLANTIC CENTRAL CONTINENTAL STANDARD
    SECURITY PREMIER STRATEGIC INTEGRATED DIGITAL DYNAMIC TARGET APPLE ALLIED UNIVERSAL
    PRECISION SUMMIT LIBERTY PIONEER EAGLE PHOENIX DELTA ALPHA OMEGA APEX VECTOR VISION
    FEDERAL CAPITAL SIGNATURE SUPERIOR QUALITY ENVIRONMENTAL ENGINEERING CONSTRUCTION
    MEDICAL HEALTH SCIENTIFIC TECHNICAL SOLUTIONS SERVICES SYSTEMS ENERGY POWER
    MARINE AEROSPACE DEFENSE RESEARCH DATA NETWORK CLEAN GREEN BLUE STAR SUN ROYAL
    COLUMBIA HARRIS BALL CROWN CARDINAL MERIDIAN CENTURY FRONTIER HERITAGE
    HEALTHCARE INDEPENDENCE NORTHWESTERN COMMUNITY SOUTHWEST NORTHWEST SOUTHEAST MIDWEST
    MERCER BRADY GUARDIAN PROGRESSIVE PRINCIPAL INTEGRA CATALYST ENTERPRISE HAWAIIAN
    GOLDEN CHEROKEE NOBLE INSIGHT FORWARD TOTAL ORION SMITH CAMERON GEORGIA TAPESTRY
    VIRGINIA CAROLINA TEXAS FLORIDA ALASKA HAWAII MISSION SIERRA NEVADA ATLAS TITAN
    PATRIOT FREEDOM SENTINEL GUARDIAN PINNACLE KEYSTONE BEACON HORIZON
    """
AMBIGUOUS = frozenset(_AMBIGUOUS.split())


# single words that led to the wrong company in the contract and lobbying files (Express Scripts
# is not Express Inc., Alliant Techsystems not Alliant Energy; judged by hand, 2026-12-21): alone
# they count only as the whole name, exactly, never as a prefix or a core. Not in ``AMBIGUOUS``,
# which ``sponsors`` uses too.
_NOT_ALONE = """
    ALLIANT SUPREME EVERGREEN INTELLIGENT FOSTER EXPRESS WISCONSIN STEWART RELIANCE WILLIAMS
    PROFESSIONAL APOGEE MERCURY TRINITY SUPPORT QUANTUM VERTEX CONCEPT SKYLINE BERRY EPSILON
    SABRE PRIDE NEXGEN TOWER MILLER TRITON COOPER INSIGNIA WESTAR HAYNES ASHFORD PERFORMANCE
    ENSIGN COMPASS SMART RESOURCE OBSIDIAN SWIFT EDGEWATER RAVEN OXFORD JOINT CAMBER PEERLESS
    KEANE MATTHEWS GENESIS GRIFFON MOSAIC COHERENT SQUARE CHESAPEAKE THOMAS GROVE ROGERS
    SOUTHWESTERN POWELL INTER TYLER CARTERS ALLOY MYERS FRONTLINE URANIUM LEAPFROG
    SERVICESOURCE INTEGRAL INNOVATE ARQ JONES CALUMET
    """
NOT_ALONE = frozenset(_NOT_ALONE.split())


@lru_cache(maxsize=1)
def _common_words() -> frozenset[str]:
    """Words that name many firms (Acuity, Avatar, Nova), from the health names' own list."""
    from veyra.alt.sponsors import PREFIX_AMBIGUOUS  # imports this module

    return PREFIX_AMBIGUOUS


def _prefix_ok(kw: list[str]) -> bool:
    if len(kw) >= 2:  # "21st Century" is as common as one word
        return len("".join(kw)) >= 6 and not all(
            w in AMBIGUOUS or len(w) < 3 or w[0].isdigit() for w in kw
        )
    return (
        len(kw) == 1
        and len(kw[0]) >= 5
        and kw[0] not in AMBIGUOUS
        and kw[0] not in NOT_ALONE
        and kw[0] not in _common_words()
        and kw[0] not in ciks.STOPWORDS
    )


# --------------------------------------------------------------------------------------
# Curated aliases: subsidiaries and brands that do not carry the parent's name.
# (alias key prefix, parent ticker as of `start`, start, end). The parent is resolved to a
# security through the ticker map on `start` (or the alias's own first valid day). Without a
# ticker the name is a firm that is none of ours.

ALIASES: list[tuple[str, str | None, date, date]] = [
    # General Dynamics
    ("ELECTRIC BOAT", "GD", date(2000, 1, 1), date(2099, 1, 1)),
    ("BATH IRON WORKS", "GD", date(2000, 1, 1), date(2099, 1, 1)),
    ("NATIONAL STEEL AND SHIPBUILDING", "GD", date(2000, 1, 1), date(2099, 1, 1)),
    ("NASSCO", "GD", date(2000, 1, 1), date(2099, 1, 1)),
    ("GULFSTREAM AEROSPACE", "GD", date(2000, 1, 1), date(2099, 1, 1)),
    # Huntington Ingalls (spun off from Northrop Grumman 2011-03-31)
    ("NORTHROP GRUMMAN SHIPBUILDING", "NOC", date(2000, 1, 1), date(2011, 3, 30)),
    ("INGALLS SHIPBUILDING", "NOC", date(2000, 1, 1), date(2011, 3, 30)),
    ("NORTHROP GRUMMAN SHIPBUILDING", "HII", date(2011, 3, 31), date(2099, 1, 1)),
    ("INGALLS SHIPBUILDING", "HII", date(2011, 3, 31), date(2099, 1, 1)),
    ("NEWPORT NEWS SHIPBUILDING", "HII", date(2011, 3, 31), date(2099, 1, 1)),
    ("HUNTINGTON INGALLS", "HII", date(2011, 3, 31), date(2099, 1, 1)),
    # United Technologies / Raytheon Technologies / Lockheed Martin
    ("SIKORSKY", "UTX", date(2000, 1, 1), date(2015, 11, 5)),
    ("SIKORSKY", "LMT", date(2015, 11, 6), date(2099, 1, 1)),
    ("PRATT AND WHITNEY", "UTX", date(2000, 1, 1), date(2020, 4, 2)),
    ("PRATT WHITNEY", "UTX", date(2000, 1, 1), date(2020, 4, 2)),
    ("UNITED TECHNOLOGIES", "UTX", date(2000, 1, 1), date(2020, 4, 2)),
    ("PRATT AND WHITNEY", "RTX", date(2020, 4, 3), date(2099, 1, 1)),
    ("PRATT WHITNEY", "RTX", date(2020, 4, 3), date(2099, 1, 1)),
    ("HAMILTON SUNDSTRAND", "UTX", date(2000, 1, 1), date(2020, 4, 2)),
    ("COLLINS AEROSPACE", "UTX", date(2018, 11, 26), date(2020, 4, 2)),
    ("COLLINS AEROSPACE", "RTX", date(2020, 4, 3), date(2099, 1, 1)),
    ("GOODRICH", "GR", date(2000, 1, 1), date(2012, 7, 26)),
    ("GOODRICH", "UTX", date(2012, 7, 27), date(2020, 4, 2)),
    ("RAYTHEON", "RTN", date(2000, 1, 1), date(2020, 4, 2)),
    ("RAYTHEON", "RTX", date(2020, 4, 3), date(2099, 1, 1)),
    # Textron
    ("BELL HELICOPTER", "TXT", date(2000, 1, 1), date(2099, 1, 1)),
    ("BELL BOEING", "TXT", date(2000, 1, 1), date(2099, 1, 1)),  # JV with Boeing: Bell leads
    ("BELL TEXTRON", "TXT", date(2000, 1, 1), date(2099, 1, 1)),
    ("AAI=", "TXT", date(2007, 12, 1), date(2099, 1, 1)),
    ("TEXTRON SYSTEMS", "TXT", date(2000, 1, 1), date(2099, 1, 1)),
    ("BALL AEROSPACE", "BLL", date(2000, 1, 1), date(2024, 2, 15)),
    ("GE HEALTHCARE", "GE", date(2000, 1, 1), date(2023, 1, 3)),
    ("GE HEALTHCARE", "GEHC", date(2023, 1, 4), date(2099, 1, 1)),
    ("GE", "GE", date(2000, 1, 1), date(2099, 1, 1)),
    ("GENERAL ELECTRIC", "GE", date(2000, 1, 1), date(2099, 1, 1)),
    ("CARDINAL HEALTH", "CAH", date(2000, 1, 1), date(2099, 1, 1)),
    ("AMERISOURCEBERGEN", "ABC", date(2001, 8, 29), date(2023, 8, 29)),
    ("MOTOROLA SOLUTIONS", "MSI", date(2011, 1, 4), date(2099, 1, 1)),
    ("DELL", "DELL", date(2000, 1, 1), date(2013, 10, 29)),
    ("HEWLETT PACKARD ENTERPRISE", "HPE", date(2015, 11, 2), date(2099, 1, 1)),
    ("HEWLETT PACKARD", "HPQ", date(2000, 1, 1), date(2015, 10, 31)),
    ("HP ENTERPRISE", "HPE", date(2015, 11, 2), date(2099, 1, 1)),
    ("HP INC", "HPQ", date(2015, 11, 1), date(2099, 1, 1)),
    ("ACCENTURE FEDERAL", "ACN", date(2001, 7, 19), date(2099, 1, 1)),
    ("NAVISTAR", "NAV", date(2000, 1, 1), date(2021, 7, 1)),
    ("CESSNA", "TXT", date(2000, 1, 1), date(2099, 1, 1)),
    ("BEECHCRAFT", "TXT", date(2014, 3, 14), date(2099, 1, 1)),
    ("TEXTRON", "TXT", date(2000, 1, 1), date(2099, 1, 1)),
    # Boeing
    ("INSITU", "BA", date(2008, 9, 1), date(2099, 1, 1)),
    ("MCDONNELL DOUGLAS", "BA", date(2000, 1, 1), date(2099, 1, 1)),
    # Lockheed Martin
    ("LOCKHEED", "LMT", date(2000, 1, 1), date(2099, 1, 1)),
    # Northrop Grumman
    ("ORBITAL ATK", "OA", date(2015, 2, 10), date(2018, 6, 5)),
    ("ORBITAL ATK", "NOC", date(2018, 6, 6), date(2099, 1, 1)),
    ("NORTHROP GRUMMAN INNOVATION SYSTEMS", "NOC", date(2018, 6, 6), date(2099, 1, 1)),
    ("ALLIANT TECHSYSTEMS", "ATK", date(2000, 1, 1), date(2015, 2, 9)),
    ("ALLIANT TECHSYSTEMS", "OA", date(2015, 2, 10), date(2018, 6, 5)),
    ("ALLIANT TECHSYSTEMS", "NOC", date(2018, 6, 6), date(2099, 1, 1)),
    ("ATK LAUNCH SYSTEMS", "ATK", date(2000, 1, 1), date(2015, 2, 9)),
    ("NORTHROP GRUMMAN", "NOC", date(2000, 1, 1), date(2099, 1, 1)),
    # L3 / Harris
    ("L 3", "LLL", date(2000, 1, 1), date(2019, 6, 28)),
    ("L3", "LLL", date(2000, 1, 1), date(2019, 6, 28)),
    ("L3HARRIS", "LHX", date(2019, 6, 29), date(2099, 1, 1)),
    ("L3 HARRIS", "LHX", date(2019, 6, 29), date(2099, 1, 1)),
    ("L3 TECHNOLOGIES", "LHX", date(2019, 6, 29), date(2099, 1, 1)),
    ("HARRIS=", "HRS", date(2000, 1, 1), date(2019, 6, 28)),
    ("HARRIS CORP=", "HRS", date(2000, 1, 1), date(2019, 6, 28)),
    ("HARRIS IT SERVICES", "HRS", date(2000, 1, 1), date(2019, 6, 28)),
    ("EXELIS", "XLS", date(2011, 10, 31), date(2015, 5, 28)),
    ("EXELIS", "HRS", date(2015, 5, 29), date(2019, 6, 28)),
    ("ITT EXELIS", "XLS", date(2011, 10, 31), date(2015, 5, 28)),
    # Health and services
    ("HUMANA MILITARY", "HUM", date(2000, 1, 1), date(2099, 1, 1)),
    ("HEALTH NET FEDERAL SERVICES", "HNT", date(2000, 1, 1), date(2016, 3, 23)),
    ("HEALTH NET FEDERAL SERVICES", "CNC", date(2016, 3, 24), date(2099, 1, 1)),
    ("MERCK SHARP AND DOHME", "MRK", date(2000, 1, 1), date(2099, 1, 1)),
    ("MCKESSON", "MCK", date(2000, 1, 1), date(2099, 1, 1)),
    ("KELLOGG BROWN AND ROOT", "KBR", date(2006, 11, 16), date(2099, 1, 1)),
    ("KBR", "KBR", date(2006, 11, 16), date(2099, 1, 1)),
    ("SCIENCE APPLICATIONS INTERNATIONAL", "SAI", date(2006, 10, 17), date(2013, 9, 27)),
    ("SCIENCE APPLICATIONS INTERNATIONAL", "SAIC", date(2013, 9, 30), date(2099, 1, 1)),
    ("LEIDOS", "LDOS", date(2013, 9, 30), date(2099, 1, 1)),
    ("BOOZ ALLEN HAMILTON", "BAH", date(2010, 11, 17), date(2099, 1, 1)),
    ("HONEYWELL", "HON", date(2000, 1, 1), date(2099, 1, 1)),
    ("ROCKWELL COLLINS", "COL", date(2001, 6, 29), date(2018, 11, 26)),
    ("ROCKWELL COLLINS", "UTX", date(2018, 11, 27), date(2020, 4, 2)),
    ("ROCKWELL COLLINS", "RTX", date(2020, 4, 3), date(2099, 1, 1)),
    ("UPS=", "UPS", date(2000, 1, 1), date(2099, 1, 1)),
    ("UNITED PARCEL SERVICE", "UPS", date(2000, 1, 1), date(2099, 1, 1)),
    ("PMI GLOBAL SERVICES", "PM", date(2008, 3, 17), date(2099, 1, 1)),
    ("PHILIP MORRIS INTERNATIONAL", "PM", date(2008, 3, 17), date(2099, 1, 1)),
    ("ALTRIA CLIENT SERVICES", "MO", date(2003, 1, 27), date(2099, 1, 1)),
    ("URS", "ACM", date(2014, 10, 17), date(2099, 1, 1)),
    ("DYNCORP", "DCP", date(2006, 5, 4), date(2010, 7, 7)),
    ("ALLIANT TECHSYSTEM", "ATK", date(2000, 1, 1), date(2015, 2, 9)),
    ("VALERO", "VLO", date(2000, 1, 1), date(2099, 1, 1)),
    ("FEDERAL EXPRESS", "FDX", date(2000, 1, 1), date(2099, 1, 1)),
    ("OSHKOSH", "OSK", date(2000, 1, 1), date(2099, 1, 1)),
    ("NAVISTAR DEFENSE", "NAV", date(2000, 1, 1), date(2021, 7, 1)),
    ("IBM", "IBM", date(2000, 1, 1), date(2099, 1, 1)),
    ("INTERNATIONAL BUSINESS MACHINES", "IBM", date(2000, 1, 1), date(2099, 1, 1)),
    ("AT AND T", "T", date(2005, 11, 21), date(2099, 1, 1)),
    ("VERIZON", "VZ", date(2000, 1, 1), date(2099, 1, 1)),
    ("AEROJET ROCKETDYNE", "AJRD", date(2013, 6, 14), date(2023, 7, 27)),
    ("AEROJET", "GY", date(2000, 1, 1), date(2015, 4, 26)),
    ("FLUOR", "FLR", date(2000, 1, 1), date(2099, 1, 1)),
    ("JACOBS", "J", date(2000, 1, 1), date(2099, 1, 1)),
    ("AECOM", "ACM", date(2007, 5, 10), date(2099, 1, 1)),
    ("URS", "URS", date(2000, 1, 1), date(2014, 10, 16)),
    ("CH2M HILL", "J", date(2017, 12, 15), date(2099, 1, 1)),
    ("MANTECH", "MANT", date(2002, 2, 7), date(2022, 9, 13)),
    ("CACI", "CACI", date(2000, 1, 1), date(2099, 1, 1)),
    ("VECTRUS", "VEC", date(2014, 9, 29), date(2022, 7, 5)),
    ("ENGILITY", "EGL", date(2012, 7, 18), date(2019, 1, 14)),
    ("DXC TECHNOLOGY", "DXC", date(2017, 4, 3), date(2099, 1, 1)),
    ("COMPUTER SCIENCES", "CSC", date(2000, 1, 1), date(2017, 4, 2)),
    ("CSRA", "CSRA", date(2015, 11, 30), date(2018, 4, 3)),
    ("CSRA", "GD", date(2018, 4, 4), date(2099, 1, 1)),
    ("GENERAL DYNAMICS", "GD", date(2000, 1, 1), date(2099, 1, 1)),
    # Yahoo's business went to Verizon, the listed company became Altaba
    ("YAHOO", "VZ", date(2017, 6, 13), date(2021, 8, 31)),
    ("YAHOO JAPAN", None, date(2000, 1, 1), date(2099, 1, 1)),
    ("MANPOWER DEMONSTRATION", None, date(2000, 1, 1), date(2099, 1, 1)),  # MDRC, a non-profit
    # the injectables half of the old Abraxis; the ABII line is the other half
    ("APP PHARMACEUTICALS", "APPX", date(2007, 11, 14), date(2008, 9, 9)),
    # Fresh Del Monte is "Del Monte" only from 2026; Del Monte Foods is another company
    ("DEL MONTE FRESH", "FDP", date(2000, 1, 1), date(2026, 6, 28)),
    # two companies' lines had this name until 2024, so the index gives it to neither
    ("LIBERTY MEDIA=", "FWONK", date(2017, 1, 25), date(2099, 1, 1)),
    ("APPLE=", "AAPL", date(2000, 1, 1), date(2099, 1, 1)),  # "Apple Computer" until 2007
    ("RACKSPACE", "RXT", date(2020, 8, 5), date(2099, 1, 1)),
    # units of companies whose first word alone is too common to guess from
    ("BLACKSTONE ADMINISTRATIVE SERVICES", "BX", date(2007, 6, 22), date(2099, 1, 1)),
    ("CALUMET MONTANA", "CLMT", date(2012, 10, 1), date(2099, 1, 1)),  # bought as Montana Refining
    ("CALUMET SHREVEPORT", "CLMT", date(2006, 1, 26), date(2099, 1, 1)),
    ("CALUMET SAN ANTONIO", "CLMT", date(2006, 1, 26), date(2099, 1, 1)),
    ("EDISON MISSION", "EIX", date(2000, 1, 1), date(2014, 4, 1)),  # until its sale to NRG
    ("DOMINION=", "D", date(2000, 1, 1), date(2099, 1, 1)),
    ("JACOBS GOVERNMENT SERVICES", "JEC", date(2000, 1, 1), date(2019, 12, 9)),
    ("JACOBS PROJECT MANAGEMENT", "JEC", date(2000, 1, 1), date(2019, 12, 9)),
    ("JACOBS TECHNOLOGY", "JEC", date(2000, 1, 1), date(2019, 12, 9)),
    ("NORTHWESTERN ENERGY", "NWE", date(2008, 5, 1), date(2099, 1, 1)),
    ("POLARIS DEFENSE", "PII", date(2000, 1, 1), date(2099, 1, 1)),
    ("POLARIS SALES", "PII", date(2000, 1, 1), date(2099, 1, 1)),
    ("SINCLAIR BROADCAST", "SBGI", date(2000, 1, 1), date(2099, 1, 1)),
    ("SPIRE ALABAMA", "SR", date(2016, 4, 29), date(2099, 1, 1)),
    ("SPIRE ENERGY", "SR", date(2016, 4, 29), date(2099, 1, 1)),
    ("SPIRE MISSOURI", "SR", date(2016, 4, 29), date(2099, 1, 1)),
    ("TRANE", "IR", date(2008, 6, 6), date(2020, 2, 28)),
    ("TRIMBLE MILITARY", "TRMB", date(2000, 1, 1), date(2099, 1, 1)),
    ("TRAVELERS COS", "TRV", date(2007, 2, 27), date(2099, 1, 1)),
]

# Whole raw names (``_raw_key``) whose company no key can tell, because the words that tell it are
# legal words: (ticker or None for a firm that is none of ours, from, to).
_ALWAYS = (date(2000, 1, 1), date(2099, 1, 1))
_CSC_HOLDINGS = [  # Cablevision's operating company, not Computer Sciences
    ("CVC", date(2000, 1, 1), date(2016, 6, 20)),
    ("ATUS", date(2017, 6, 22), date(2099, 1, 1)),
]
RAW_NAMES: dict[str, list[tuple[str | None, date, date]]] = {
    "CSC HOLDINGS": _CSC_HOLDINGS,
    "CSC HOLDINGS LLC": _CSC_HOLDINGS,
    "CSC HOLDINGS INC": _CSC_HOLDINGS,
    "CABLEVISION SA": [(None, *_ALWAYS)],  # Argentina
    "NOVA CORP": [(None, *_ALWAYS)],  # a Navajo Nation contractor, not Nova Ltd.
    "NOVA CORPORATION": [(None, *_ALWAYS)],
}


def _raw_key(name: str) -> str:
    return " ".join(re.sub(r"[^A-Z0-9 ]", " ", name.upper().replace(".", "")).split())


@dataclass(frozen=True)
class Match:
    security_id: str
    how: str  # alias / exact / prefix
    key: str  # the key that matched


class NameMatcher:
    """Point-in-time map from company names to securities. Build once with ``load()``."""

    def __init__(self, index: pl.DataFrame, tickers: pl.DataFrame | None = None):
        # index: security_id, key, first, last, company (CIK or security_id), liquidity, and the
        # wider windows near_from, near_to, exact_from (else ``SLACK_DAYS`` around first, last)
        slack = timedelta(days=SLACK_DAYS)
        if "near_from" not in index.columns:
            index = index.with_columns(
                (pl.col("first") - slack).alias("near_from"),
                (pl.col("last") + slack).alias("near_to"),
                (pl.col("first") - slack).alias("exact_from"),
            )
        self._by_key: dict[str, list[tuple]] = defaultdict(list)
        for key, *row in index.select(
            "key", "security_id", "first", "last", "company", pl.col("liquidity").fill_null(0.0),
            "near_from", "near_to", "exact_from",
        ).iter_rows():  # fmt: skip
            if key:
                self._by_key[key].append(tuple(row))
        self._company = {r[0]: r[3] for rows in self._by_key.values() for r in rows}
        self._first_word: dict[str, list[str]] = defaultdict(list)
        for key in self._by_key:
            self._first_word[key.split(" ")[0]].append(key)
        # ticker -> its segments (security, start, end), the latest end first
        self._segments: dict[str, list[tuple[str, date, date]]] = defaultdict(list)
        if tickers is not None:
            raw = [r[0] for rows in RAW_NAMES.values() for r in rows if r[0]]
            t = tickers.filter(pl.col("ticker").is_in([a[1] for a in ALIASES if a[1]] + raw))
            for tk, sid, a, b in (
                t.select("ticker", "security_id", "start_date", "end_date")
                .sort("end_date", descending=True, maintain_order=True)
                .iter_rows()
            ):
                self._segments[tk].append((sid, a, b))
        # first word -> its aliases, the longest first
        self._alias: dict[str, list[tuple[str, bool, str | None, date, date]]] = defaultdict(list)
        for a, t, s, e in ALIASES:
            k = name_key(a.rstrip("=")) or a.rstrip("=")
            self._alias[k.split(" ")[0]].append((k, a.endswith("="), t, s, e))
        for rows in self._alias.values():
            rows.sort(key=lambda x: -len(x[0]))
        self._by_core: dict[str, list[tuple]] = defaultdict(list)
        for key, rows in self._by_key.items():
            core = " ".join(core_words(key.split(" ")))
            if core != key:
                self._by_core[core].extend(rows)
        self._ticker_cache: dict[tuple[str, date], str | None] = {}

    # ---- construction

    @classmethod
    def load(cls, rebuild: bool = False) -> NameMatcher:
        if rebuild or not NAME_INDEX.exists():
            build_index()
        tm = pl.read_parquet(
            config.DATA_DIR / "clean" / "ticker_map.parquet",
            columns=["security_id", "ticker", "start_date", "end_date"],
        )
        return cls(pl.read_parquet(NAME_INDEX), tm)

    # ---- lookups

    def _resolve_ticker(self, ticker: str, on: date) -> str | None:
        """The line with the ticker on the day, else one within three months of it."""
        k = (ticker, on)
        if k not in self._ticker_cache:
            slack = timedelta(days=SLACK_DAYS // 4)
            rows = self._segments.get(ticker, [])
            held = [sid for sid, a, b in rows if a <= on <= b]
            near = [sid for sid, a, b in rows if a <= on + slack and b >= on - slack]
            self._ticker_cache[k] = next(iter(held + near), None)
        return self._ticker_cache[k]

    def _candidates(
        self, key: str, on: date, core: bool = False, exact: bool = False
    ) -> str | None:
        """The security of ``key`` on a day. ``exact``: ``key`` is the whole name, so a name the
        company took later counts too (from ``exact_from``)."""
        rows = (self._by_core if core else self._by_key).get(key)
        if not rows:
            return None
        live = [r for r in rows if (r[7] if exact else r[5]) <= on <= r[6]]
        if not live:
            return None
        inside = [r for r in live if r[1] <= on <= r[2]]
        pool = inside or live
        companies = {r[3] for r in pool}
        if len(companies) != 1:
            return None
        return max(pool, key=lambda r: r[4])[0]

    def match(self, name: str | None, on: date) -> Match | None:
        kw = key_words(name)
        if not kw:
            return None
        raw = _raw_key(name or "")
        if raw in RAW_NAMES:
            t = next((t for t, a, b in RAW_NAMES[raw] if a <= on <= b), None)
            sid = self._resolve_ticker(t, on) if t else None
            return Match(sid, "alias", raw) if sid else None
        key = " ".join(kw)
        for akey, exact_only, ticker, s, e in self._alias.get(kw[0], ()):
            if s <= on <= e and (key == akey or (not exact_only and key.startswith(akey + " "))):
                if ticker is None:
                    return None
                sid = self._resolve_ticker(ticker, on)
                if sid:
                    return Match(sid, "alias", akey)
        sid = self._candidates(key, on, exact=True)
        if sid:
            return Match(sid, "exact", key)
        if ORG_WORDS.intersection(kw[1:]):
            return None
        # the whole name is a company's own, today or before: no prefix may give it to another
        # one (Motorola Mobility to Motorola Solutions), nor a core on a day two lines have it
        # ("Coca-Cola Enterprises" to Coca-Cola)
        own = [r for r in self._by_key.get(key, ()) if r[1] <= on]
        m = self._guess(kw, on, {r[3] for r in own})
        if m:
            other = own and self._company[m.security_id] not in {r[3] for r in own}
            if other and (m.how == "prefix" or any(on <= r[6] for r in own)):
                return None
            return m
        # "UPS (UNITED PARCEL SERVICE)": try the parenthetical as a name
        inner = re.findall(r"\(([^()]{3,})\)", name or "")
        for x in inner:
            if len(key_words(x)) >= 2:
                m = self.match(x, on)
                if m:
                    return Match(m.security_id, "paren_" + m.how, m.key)
        return None

    def _guess(self, kw: list[str], on: date, own: set[str]) -> Match | None:
        """*core* and *prefix*: the name without generic words, or its leading words. A word many
        firms use counts only for a company in ``own``, which had the whole name before
        ("Polaris Industries" is Polaris Inc.)."""
        sid = None
        # generic tails dropped on either side: AMERICAN AIRLINES ~ AMERICAN AIRLINES GROUP
        core = " ".join(core_words(kw))
        if core not in NOT_ALONE:
            sid = self._candidates(core, on) or self._candidates(core, on, core=True)
        if sid and core in _common_words() and self._company[sid] not in own:
            sid = None
        if sid:
            return Match(sid, "core", core)
        # longest security key that is a word prefix of the name
        for n in range(len(kw) - 1, 0, -1):
            sub = kw[:n]
            if not _prefix_ok(sub):
                continue
            k = " ".join(sub)
            sid = self._candidates(k, on) or self._candidates(k, on, core=True)
            if sid:
                return Match(sid, "prefix", k)
        return None

    def match_many(self, names: list[str | None], dates: list[date]) -> list[Match | None]:
        """``match`` for each pair. A name is matched on the first and the last day of a block of
        30 days; when both agree the block has one answer, else every day is matched itself, so
        the result does not depend on the order of the rows."""
        cache: dict[tuple[str, int], tuple[bool, Match | None]] = {}
        out: list[Match | None] = []
        for n, d in zip(names, dates, strict=True):
            if not n:
                out.append(None)
                continue
            name, block = n.upper(), d.toordinal() // 30
            if (name, block) not in cache:
                a = self.match(n, date.fromordinal(max(block * 30, 1)))
                b = self.match(n, date.fromordinal(block * 30 + 29))
                cache[name, block] = (a == b, a)
            one, m = cache[name, block]
            out.append(m if one else self.match(n, d))
        return out

    def frame(self, df: pl.DataFrame, name_col: str, date_col: str) -> pl.DataFrame:
        """Add ``security_id``, ``match_how`` and ``match_key`` to ``df``."""
        ms = self.match_many(df[name_col].to_list(), df[date_col].to_list())
        return df.with_columns(
            pl.Series("security_id", [m.security_id if m else None for m in ms], pl.String),
            pl.Series("match_how", [m.how if m else None for m in ms], pl.String),
            pl.Series("match_key", [m.key if m else None for m in ms], pl.String),
        )


# --------------------------------------------------------------------------------------
# Index construction


def _edgar_names(cik: str) -> list[tuple[str, date | None, date | None]]:
    """(name, from, to) of a CIK from the cached submissions JSON (no download)."""
    path = ciks.SUBMISSIONS_DIR / f"CIK{cik}.json.gz"
    if not path.exists():
        return []
    try:
        doc = json.loads(read_gz(path))
    except (OSError, ValueError):
        return []
    out: list[tuple[str, date | None, date | None]] = []
    lo = None
    for f in doc.get("formerNames") or []:
        a = _d(f.get("from"))
        b = _d(f.get("to"))
        out.append((f.get("name") or "", a, b))
        lo = b if lo is None or (b and b > lo) else lo
    if doc.get("name"):
        out.append((doc["name"], lo, None))
    return out


def _d(s: str | None) -> date | None:
    if not s:
        return None
    try:
        return date.fromisoformat(s[:10])
    except ValueError:
        return None


def _dated_names(cik: str, since: date | None) -> list[tuple[str, date, date]]:
    """(name, from, to) of a CIK's EDGAR names. The oldest one listed counts from the first
    filing: EDGAR's list often starts with a change of capitals (GE's in 2024)."""
    names = sorted(_edgar_names(cik), key=lambda x: x[1] or OPEN_FIRST)
    out = []
    for i, (n, a, z) in enumerate(names):
        a = a or since or OPEN_FIRST
        if i == 0 and since:
            a = min(a, since)
        out.append((n, a, z or OPEN_LAST))
    return out


def _took_over(sid: str, cik: str, seen: dict, listed: dict, start: date) -> date | None:
    """The first month ``cik`` was seen on the line, if that is more than ``SLACK_DAYS`` after
    its first session and the names of ``cik`` until then are not the line's: another company,
    which took the line over (Henderson Group, Janus Capital's from 2017). Else None: the
    names of all years count. The names it took for the merger itself, in its last weeks
    ("Janus Henderson Group", six days before), say nothing about who it was."""
    own = [a for c, a in seen.get(sid, ()) if c == cik]
    if not own or min(own) <= start + timedelta(days=SLACK_DAYS):
        return None
    before = [n for n, a in listed.get(sid, ()) if a < min(own)]
    mine = [(n, a) for n, a, _ in _edgar_names(cik) if n and (a is None or a < min(own))]
    old = min(own) - timedelta(days=NEW_NAME_DAYS)
    mine = [n for n, a in mine if a is None or a < old] or [n for n, _ in mine]
    return min(own) if before and not ciks.names_match(before, mine) else None


def _cik_window(first: date | None, last: date | None, start: date, end: date) -> tuple[date, date]:
    """The dates a CIK's names may count for a security that traded from ``start`` to
    ``end``. A row set by hand (``security_ciks.dated``) has open ends
    (2000-01-01, 2099-12-31): taken as they are, a dead company's name would go on for ever
    and catch a later company of that name (Frontier Airlines, gone 2009, back 2021)."""
    lo = start if first is None or first <= OPEN_FIRST else first
    hi = end if last is None or last >= OPEN_LAST else last
    return lo, hi


def _segment_dates(df: pl.DataFrame) -> pl.DataFrame:
    """``df`` with the ticker map's rows that date a name marked as such (``source``
    "ticker_map" stays, ``sure`` true). A segment has its last name for its whole length: the
    name was the company's on the last day, and on the first one if no other source shows
    another name inside the segment ("Strategy" is MicroStrategy's name of 2025 only)."""
    k = pl.col("key").str.split(" ").list.sort().list.join("")
    df = df.with_columns(k.alias("_k"), pl.col("source").eq("ticker_map").not_().alias("sure"))
    seg = df.filter(pl.col("source") == "ticker_map").with_row_index("_i")
    other = df.filter("sure").select("security_id", o="_k", of="first", ol="last")
    mixed = (
        seg.join(other, on="security_id")
        .filter((pl.col("o") != pl.col("_k")) & (pl.col("of") < pl.col("last"))
                & (pl.col("ol") > pl.col("first")))
        ["_i"].unique()
    )  # fmt: skip
    seg = seg.with_columns(
        pl.when(pl.col("_i").is_in(mixed.implode())).then("last").otherwise("first").alias("first"),
        pl.lit(True).alias("sure"),
    ).drop("_i")
    return pl.concat([df.filter("sure"), seg]).drop("_k")


def _held_dates(df: pl.DataFrame) -> pl.DataFrame:
    """One row per (security, key) with the dates the company had the name: those of EDGAR and
    of the monthly lists, and what the ticker map adds (``_segment_dates``). Names with the same
    words in another order (EDGAR's "LILLY ELI") or other spaces ("EXXONMOBIL") share their
    dates. ``since`` and ``cik_from`` are those of the CIK that brought the name."""
    words = pl.col("key").str.split(" ")
    df = _segment_dates(df)
    held = df.with_columns(pl.col("sure").alias("dated"))
    for form in (words.list.sort().list.join(""), words.list.join("")):
        by = ["security_id", form.alias("form")]
        d = held.filter("dated").group_by(by).agg(
            pl.col("first").min().alias("f"), pl.col("last").max().alias("l"),
            pl.col("since").min().alias("s"), pl.col("cik_from").min().alias("c"),
        )  # fmt: skip
        held = (
            held.with_columns(form.alias("form"))
            .join(d, on=["security_id", "form"], how="left")
            .with_columns(
                pl.coalesce("f", "first").alias("first"),
                pl.coalesce("l", "last").alias("last"),
                pl.coalesce("s", "since").alias("since"),
                pl.coalesce("c", "cik_from").alias("cik_from"),
                (pl.col("dated") | pl.col("f").is_not_null()).alias("dated"),
            )
            .drop("form", "f", "l", "s", "c")
        )
    return (
        held.sort("security_id", "key", "name", "source")
        .group_by("security_id", "key", maintain_order=True)
        .agg(
            pl.col("first").min(),
            pl.col("last").max(),
            pl.col("name").first(),
            pl.col("source").unique().sort().str.join(",").alias("sources"),
            pl.col("since").min(),
            pl.col("cik_from").min(),
        )
    )


def _later_name_from(x: dict) -> date:
    """The first day the whole name of index row ``x`` counts. The sources sometimes write a
    company's later name on its earlier rows, so an exact match leads back to it, to its first
    session. Not for a name

    - of one word that many firms use (Acuity, Nova, Strategy);
    - of a private company the listed one merged with (``sponsors.MERGER_NAMES``,
      ``MERGED``), or one taken within ``SHELL_DAYS`` of the CIK's first filing (where that is
      not known, of the first session): mostly a blank-cheque company (PAE, once Gores
      Holdings III);
    - of a new owner's CIK, before that CIK's days on the line (Linde plc on Praxair's).

    The oldest name of a line older than the price data is no later name: it leads back to the
    first session (Oracle's CIK is of 2005, and the monthly names begin in 2005 too)."""
    from veyra.alt import sponsors  # imports this module

    lo = x["life_from"]
    if not lo:
        return x["near_from"]
    if x["oldest"] and lo <= FIRST_SESSION:
        return min(lo, x["near_from"])
    slack = timedelta(days=SLACK_DAYS)
    since = x["since"] or (lo if lo > FIRST_SESSION else OPEN_FIRST)
    young = (x["first"] - since).days < sponsors.SHELL_DAYS
    if (
        (young and x["first"] > lo + slack)
        or x["key"] in MERGED
        or sponsors._head(x["key"]) in sponsors.MERGER_NAMES
    ):
        return x["first"]
    if x["key"] in _common_words() or x["key"] in NOT_ALONE:
        return x["near_from"]
    if x["cik_from"] and x["cik_from"] > lo + slack:
        lo = x["cik_from"]
    return min(lo, x["near_from"])


def _match_windows(ix: pl.DataFrame) -> pl.DataFrame:
    """The dates a name counts: ``near_from`` to ``near_to`` (``SLACK_DAYS`` around ``first`` and
    ``last``, and never further from the trading life), and ``exact_from``
    (``_later_name_from``), never before ``first`` if another company had the name before."""
    # a name only EDGAR has, for less than half a year (a merger vehicle's), counts only as long
    # again around its days
    held = pl.col("last") - pl.col("first")
    brief = (pl.col("sources") == "edgar") & (held < timedelta(days=180))
    slack = pl.when(brief).then(held).otherwise(pl.lit(timedelta(days=SLACK_DAYS)))
    ix = ix.with_columns(
        (pl.col("first") == pl.col("first").min().over("security_id")).alias("oldest"),
        pl.max_horizontal(
            pl.col("first") - slack, pl.col("life_from") - timedelta(days=SLACK_DAYS)
        ).alias("near_from"),
        pl.min_horizontal(pl.col("last") + slack, pl.col("life_to") + slack).alias("near_to"),
    )
    holders: dict[str, list[tuple]] = defaultdict(list)
    for r in ix.select("key", "company", "first", "last").iter_rows():
        holders[r[0]].append(r[1:])
    near, exact = [], []
    for x in ix.iter_rows(named=True):
        others = [(a, b) for c, a, b in holders[x["key"]] if c != x["company"] and a < x["first"]]
        e = x["first"] if others else _later_name_from(x)
        exact.append(e)
        # a margin only over days nobody else had the name
        gap = max([b + timedelta(days=1) for _, b in others], default=x["near_from"])
        near.append(min(x["first"], max(x["near_from"], gap)) if others else max(x["near_from"], e))
    return ix.drop("oldest").with_columns(
        pl.Series("near_from", near, pl.Date), pl.Series("exact_from", exact, pl.Date)
    )


def build_index() -> pl.DataFrame:
    """Every (security, name key, first, last) of ever-eligible universe securities, with the
    dates each counts for a match (``_match_windows``)."""
    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "effective_end", "name", "pit_name",
                 "eligible", "member", "adv", "cik"],
    )  # fmt: skip
    u = u.filter(pl.col("eligible") | pl.col("member"))
    ids = u["security_id"].unique().to_list()
    # preference among lines of one company: months as a universe member, then dollar volume
    liq = u.group_by("security_id").agg(
        (pl.col("member").sum() + pl.col("adv").median().fill_null(0) / 1e15).alias("liquidity")
    )
    # the names the company had by date: the universe's monthly ``pit_name`` (its ``name`` is the
    # latest name on every month) and the EDGAR names of its CIKs, each inside the CIK's window
    rows: list[tuple] = []
    g = (
        u.drop_nulls("pit_name")
        .group_by("security_id", "pit_name")
        .agg(
            pl.col("effective_start").min().alias("first"),
            pl.col("effective_end").max().alias("last"),
        )  # fmt: skip
    )
    rows += [(sid, n, a, b, "pit_name", None, None) for sid, n, a, b in g.iter_rows()]
    tm = pl.read_parquet(
        config.DATA_DIR / "clean" / "ticker_map.parquet",
        columns=["security_id", "name", "start_date", "end_date"],
    ).filter(pl.col("security_id").is_in(ids))
    life = tm.group_by("security_id").agg(
        pl.col("start_date").min().alias("life_from"), pl.col("end_date").max().alias("life_to")
    )
    lives = {s: (a, z) for s, a, z in life.iter_rows()}
    sc = pl.read_parquet(ciks.PATH)
    filed = dict(sc.select("cik", "filer_since").unique("cik").iter_rows())
    known = set(sc["security_id"])
    have = [s for s in ids if s in known and s in lives]
    seen: dict[str, list[tuple]] = defaultdict(list)
    for sid, cik, a in sc.drop_nulls("first").select("security_id", "cik", "first").iter_rows():
        seen[sid].append((cik, a))
    listed: dict[str, list[tuple]] = defaultdict(list)
    for sid, n, a, *_ in rows:
        listed[sid].append((n, a))
    for sid, windows in zip(have, ciks.for_ids(have), strict=True):
        for cik, first, last in windows:
            first = first or _took_over(sid, cik, seen, listed, lives[sid][0])
            # a CIK's names apply only in the CIK's own days on the security (a new holding
            # company's only name, "Sinclair, Inc.", must not reach back to 2004)
            lo, hi = _cik_window(first, last, *lives[sid])
            for n, a, z in _dated_names(cik, filed.get(cik)):
                if max(a, lo) <= min(z, hi):
                    rows.append((sid, n, max(a, lo), min(z, hi), "edgar", filed.get(cik), lo))
    # a ticker-map segment has one name, its last, for its whole length: it gives a name, and
    # dates only if the company has that name from no other source
    rows += [(sid, n, a, b, "ticker_map", None, None)
             for sid, n, a, b in tm.drop_nulls("name").iter_rows()]  # fmt: skip
    df = pl.DataFrame(rows, orient="row", schema={
        "security_id": pl.String, "name": pl.String, "first": pl.Date, "last": pl.Date,
        "source": pl.String, "since": pl.Date, "cik_from": pl.Date})  # fmt: skip
    df = df.with_columns(
        pl.col("name").map_elements(name_key, return_dtype=pl.String).alias("key")
    ).filter(pl.col("key").str.len_chars() >= 2)
    df = df.sort("security_id", "key", "first", "last", "name")  # one pick of ``name`` per build
    master = pl.read_parquet(
        config.DATA_DIR / "clean" / "security_master.parquet", columns=["security_id", "cik"]
    ).with_columns(pl.col("cik").cast(pl.String).str.zfill(10))  # fmt: skip
    out = (
        _held_dates(df)
        .join(master, on="security_id", how="left")
        .join(liq, on="security_id", how="left")
        .with_columns(pl.coalesce("cik", "security_id").alias("company"))
        .drop("cik")
        .join(life, on="security_id", how="left")
        .sort("security_id", "first", "key")
    )
    out = _match_windows(out).drop("since", "cik_from", "life_from", "life_to")
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    from veyra.ingest.storage import write_parquet_atomic

    write_parquet_atomic(out, NAME_INDEX)
    log.info("name index: %d keys for %d securities", out.height, out["security_id"].n_unique())
    return out
