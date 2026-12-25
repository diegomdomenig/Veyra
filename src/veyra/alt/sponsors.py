"""Company names of FDA sponsors, trial sponsors and patent assignees -> our securities.

Shared by ``veyra.alt.fda``, ``veyra.alt.trials`` and ``veyra.alt.patents``.

**Names we know a security by** (``_security_names``). For every security that was ever a
universe member, with the dates the company had each name (``held_from``, ``held_to``):

- the EDGAR names, present and former, of its CIKs (``security_ciks.parquet`` for the CIKs,
  the cached submissions files for the names and their dates),
- its point-in-time names in the universe table (``pit_name``, by month),
- its ticker-map segment names, if neither of the others has them.

A name counts from ``valid_from`` to ``valid_to``: the dates it was held, and around them the
margins of ``_margins``, since units go on filing under an old name for years. Four rules:

- a name never points at a security outside its trading life;
- when another company takes the name, it is that one's from its first day ("Ingersoll-Rand"
  is Trane Technologies' until 2020, "Alcoa" the new Alcoa's from 2016-11);
- the name of a private company that merged into a listed shell (or into an old listed company,
  ``MERGER_NAMES``) does not count before the merger;
- a rule that guesses from one word (*core*, *prefix*, *core_prefix*) works only while the
  company has a name with that word (``_guess_window``).

*Point in time.* A row is matched by the company names of its own date. One look back stays, as
it always was: a later name of the same company leads its earlier rows back to it, because the
trials and Drugs@FDA files write the sponsor's present name on old rows. That finds the owner
of a row known at the time, not a fact from later; it cannot tell who will merge or rename.

**Matching** (``Matcher``). A raw name is normalised (``norm``: ``veyra.sec.ciks.words``
with dots and commas as separators, so legal forms, share classes and state suffixes go),
then every rule below is tried; ``map_events`` keeps, at each event date, the best rule
whose window covers it:

1. *alias*: the curated ``ALIASES`` table (about 500 rows: subsidiaries, former names,
   acquired companies with the deal-closing dates, and big foreign firms marked as outside
   the universe). Janssen -> JNJ; Wyeth -> WYE until the Pfizer deal closed on
   2009-10-15, PFE after; Genentech -> DNA until 2009-03-25, then Roche (not in our
   universe, so unmapped on purpose). Multi-word aliases match the leading words of a
   name; one-word aliases only take generic words after them ("Cooper Tire" is not
   CooperVision's parent) unless listed in ``LOOSE`` ("Medtronic Cardiac Rhythm").
   FDA's "IVAX SUB TEVA PHARMS" style maps through the parent after "SUB".
2. *exact* / *compact*: the normalised name equals a security's (compact: ignoring
   spaces, 8+ letters: "Nu Vasive" = NuVasive).
3. *core*: equals a security's name without trailing generic words ("Cisco Systems" ->
   CISCO).
4. *prefix* / *core_prefix*: a security's (core) name followed only by generic words
   (``GENERIC``: LABS, PHARMACEUTICALS, RESEARCH, USA, TECHNOLOGY LICENSING...):
   "Pfizer Labs" -> PFE, "Microsoft Technology Licensing" -> MSFT, but not
   "Merck KGaA" (``BLOCK``) or "Merck Sharp & Dohme" (an alias), and not a name that is
   another security's own ("Spire Global" is not Spire Inc.'s). A one-word head too common
   to name a company (``PREFIX_AMBIGUOUS``: Summit, Universal, Orion, Rubicon...) matches
   only through ``core_prefix`` with trailing words that agree with the security's own
   ("Eagle Pharms" -> Eagle Pharmaceuticals; "Summit Medical" is not Summit Therapeutics).
5. *abbreviations*: Drugs@FDA abbreviates sponsor words ("SAREPTA THERAPS INC", "ACADIA
   PHARMS INC"); the rules above run again on the name with ``ABBREVIATIONS`` spelled out
   (a prefix rule only with a head that keeps a spelled-out word). Added 2026-12-18: 77
   more material approvals mapped in 2008-2023.
6. *short names* (method *exact*): a name of two or three letters ("NCR", "3Com", "RTX";
   ``short_name``) counts only where the whole raw name is equal to it, and not with a foreign
   legal form ("KAR Co., Ltd").
7. *owner phrases*: the registers add the owner of today to an old name ("Cubist
   Pharmaceuticals LLC, a subsidiary of Merck & Co."; ``split_owner``). The name before the
   phrase is matched by the rules above, and the owner (method *owner*, the last choice) only
   from the day after that company's own listing ended.

On the days a company has a longer full name of its own, that name beats an alias of its first
words ("Coca-Cola Consolidated" is not Coca-Cola's).

A security name is used in the rules above 6 only if ``distinctive`` (4+ letters and two words,
or one word outside the stop-lists), so "General" or "First" match nothing. If the best rule points
at two companies at that date the row stays unmapped. Matches are company-level: every
security of one master CIK (GOOG and GOOGL) gets the row, counted by ``n_lines``.

Validation (see the report of each dataset): big pharma names in trials and Drugs@FDA,
and for patents the agreement with the KPSS permno match (``veyra.alt.patents.validate``).
"""

from __future__ import annotations

import gzip
import json
import logging
import re
import time
from collections.abc import Callable
from datetime import date, timedelta
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.alt.names import AMBIGUOUS, _edgar_names
from veyra.alt.names import session_on_or_after as session_on_or_after  # re-export
from veyra.qa import nyse_calendar
from veyra.sec import ciks

log = logging.getLogger(__name__)

USER_AGENT = "Veyra-research/0.1"
RAW_ALT = config.RAW_DIR / "alt"
CLEAN_ALT = config.DATA_DIR / "clean" / "alt"

# how long a name counts around the dates a company had it (``_margins``)
NAME_SLACK_DAYS = 400  # before a name only the monthly lists have
SHELL_DAYS = 4 * 365  # a CIK younger than this at a change of name may have been a shell
FORMER_NAME_DAYS = 5 * 365  # after a name given up before the security traded
SHORT_NAME_DAYS = 2 * 365  # a name had for less counts only as long again
SAME_STRETCH_DAYS = 400  # two sources' dates of one name closer than this are one stretch
HANDOVER_DAYS = 120  # a new owner's first days of a name can overlap the old one's last
OPEN_FROM, OPEN_TO = date(1990, 1, 1), date(2100, 1, 1)

# --------------------------------------------------------------------------- HTTP helpers


def client(timeout: float = 120.0) -> httpx.Client:
    return httpx.Client(
        headers={"User-Agent": USER_AGENT},
        timeout=httpx.Timeout(timeout, connect=30.0),
        follow_redirects=True,
    )


def download_file(
    url: str,
    dest: Path,
    http: httpx.Client | None = None,
    retries: int = 5,
    refresh: bool = False,
) -> Path:
    """Stream ``url`` to ``dest`` (resumable through ``dest.part`` and HTTP Range).
    Skips the download when ``dest`` exists, unless ``refresh``: the old file then stays until
    the new one is whole."""
    if dest.exists() and not refresh:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    if refresh:  # a part left by an earlier run may be of an older version of the file
        part.unlink(missing_ok=True)
    own = http is None
    http = http or client(600.0)
    try:
        for attempt in range(retries):
            have = part.stat().st_size if part.exists() else 0
            headers = {"Range": f"bytes={have}-"} if have else {}
            try:
                with http.stream("GET", url, headers=headers) as r:
                    if r.status_code == 416:  # already complete
                        break
                    r.raise_for_status()
                    mode = "ab" if have and r.status_code == 206 else "wb"
                    with open(part, mode) as f:
                        for chunk in r.iter_bytes(1 << 20):
                            f.write(chunk)
                break
            except (httpx.HTTPError, OSError) as e:
                log.warning("download %s failed (%s), attempt %d", url, e, attempt + 1)
                time.sleep(2 + 5 * attempt)
        else:
            raise RuntimeError(f"could not download {url}")
        part.replace(dest)
    finally:
        if own:
            http.close()
    return dest


def get_json(
    http: httpx.Client,
    url: str,
    params: dict | None = None,
    retries: int = 6,
    pause: float = 0.0,
    ok_404: bool = False,
) -> dict | None:
    """GET JSON with retries on 429/5xx (exponential back-off). ``None`` on 404 when
    ``ok_404``."""
    for attempt in range(retries):
        try:
            r = http.get(url, params=params)
        except httpx.HTTPError as e:
            log.warning("GET %s: %s", url, e)
            time.sleep(2 * 2**attempt)
            continue
        if r.status_code == 404 and ok_404:
            return None
        if r.status_code in (429, 500, 502, 503, 504):
            wait = float(r.headers.get("Retry-After", 0) or 0) or 2 * 2**attempt
            log.info("GET %s -> %d, waiting %.0fs", url, r.status_code, wait)
            time.sleep(min(wait, 120))
            continue
        r.raise_for_status()
        if pause:
            time.sleep(pause)
        return r.json()
    raise RuntimeError(f"GET {url} failed after {retries} attempts")


def read_json_gz(path: Path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------------------------------ point in time


def known_after(col: str) -> pl.Expr:
    """The first session strictly after the date in ``col`` (an event dated d with no time
    of day is usable from the next session's 15:30 decision)."""
    return by_date(pl.col(col), nyse_calendar.next_session)


def by_date(col: pl.Expr, fn: Callable[[date], date]) -> pl.Expr:
    """``fn`` of a date column, called once per distinct date (null stays null)."""

    def f(s: pl.Series) -> pl.Series:
        m = {d: fn(d) for d in s.drop_nulls().unique().to_list()}
        return s.replace_strict(m, default=None, return_dtype=pl.Date)

    return col.map_batches(f, return_dtype=pl.Date)


# ------------------------------------------------------------------------- name matching

# extra words allowed after a company's name in the prefix rule
_GENERIC = """
    LAB LABS LABORATORIES LABORATORY PHARMA PHARMACEUTICAL PHARMACEUTICALS PHARMS PHARM
    PHARMACEUTICA RESEARCH DEVELOPMENT RD R D USA US U S NORTH AMERICA AMERICAS
    MANUFACTURING MFG SALES DIVISION DIV OPERATIONS INTERNATIONAL INTL GLOBAL
    WORLDWIDE CORP CORPORATION INC CO COMPANY LTD LIMITED LLC LP PLC GMBH BV SA SAS SPA AG
    KK HOLDINGS HOLDING GROUP SUBSIDIARY SUBSIDIARIES PRODUCTS PRODUCT CONSUMER HEALTHCARE
    HEALTH CARE MEDICAL BIOLOGICS BIOLOGICALS BIOPHARMA BIOPHARMACEUTICALS BIOSCIENCES
    THERAPEUTICS TECHNOLOGIES TECHNOLOGY TECH DIAGNOSTICS DEVICES SURGICAL SYSTEMS SERVICES
    CLINICAL TRIALS PATENT PATENTS LICENSING IP INTELLECTUAL PROPERTY ENTERPRISES
    BIOTECH BIOTECHNOLOGY ONCOLOGY VACCINES SCIENCES SCIENCE MEDICINES SPECIALTY
    NEUROSCIENCE NEUROSCIENCES IMMUNOLOGY CORPORATE ANIMAL GENERICS DISTRIBUTION
    HLTHCARE HLTH PHARMS INDS MEDCL PRODS LABORATORIES
    OF AND THE A AN IN FOR I II III"""
GENERIC = frozenset(_GENERIC.split())

# Curated subsidiaries, brands and former names -> ticker of the listed parent, with the
# dates the relation holds (deal closing dates from the companies' press releases).
# A ``None`` ticker means "known company, not in our universe": the name stays unmapped
# on purpose (Genentech is Roche's from 2009-03-26; Roche trades as an OTC ADR).
# Rows: (normalised name prefix, ticker, from, to)
D = date
ALIASES: list[tuple[str, str | None, date | None, date | None]] = [
    # units KPSS puts on a former or a wrong owner (2026-12-24)
    ("ADVANCED TECHNOLOGY MATERIALS", "ATMI", None, D(2014, 4, 29)),
    ("ADVANCED TECHNOLOGY MATERIALS", "ENTG", D(2014, 4, 30), None),
    ("ADVANCED BIONICS", None, None, D(2004, 5, 31)),
    ("ADVANCED BIONICS", "BSX", D(2004, 6, 1), D(2008, 1, 3)),
    ("ADVANCED BIONICS", None, D(2008, 1, 4), None),  # its founders', then Sonova's
    ("AMBRX", None, None, D(2021, 6, 17)),
    ("AMBRX", "AMAM", D(2021, 6, 18), None),
    ("BORGWARNER", "BWA", None, None),
    ("CREDO TECHNOLOGY", None, None, D(2022, 1, 26)),  # Bosch's drill bits
    ("CREDO TECHNOLOGY", "CRDO", D(2022, 1, 27), None),
    ("DANISCO", None, None, D(2011, 5, 18)),
    ("DANISCO", "DD", D(2011, 5, 19), D(2017, 8, 31)),
    ("DANISCO", None, D(2017, 9, 1), None),
    ("FIDELITY INFORMATION SERVICES", None, None, D(2006, 2, 1)),
    ("FIDELITY INFORMATION SERVICES", "FIS", D(2006, 2, 2), None),
    ("FISHER CONTROLS", "EMR", None, None),
    ("GLOBALFOUNDRIES", None, None, D(2021, 10, 27)),
    ("GLOBALFOUNDRIES", "GFS", D(2021, 10, 28), None),
    ("HUGHES NETWORK SYSTEMS", "HUGH", D(2006, 2, 21), D(2011, 6, 8)),
    ("HUGHES NETWORK SYSTEMS", "SATS", D(2011, 6, 9), None),
    ("LUMILEDS", "A", None, D(2005, 11, 27)),
    ("LUMILEDS", "PHG", D(2005, 11, 28), D(2017, 6, 29)),
    ("LUMILEDS", None, D(2017, 6, 30), None),
    ("PHILIPS LUMILEDS", "PHG", None, None),
    ("PRECOR", None, None, D(2021, 3, 31)),
    ("PRECOR", "PTON", D(2021, 4, 1), None),
    ("SANYO ELECTRIC", None, None, None),
    ("SANYO SEMICONDUCTOR", None, None, D(2010, 12, 31)),
    ("SANYO SEMICONDUCTOR", "ONNN", D(2011, 1, 1), D(2015, 4, 5)),
    ("SANYO SEMICONDUCTOR", "ON", D(2015, 4, 6), None),
    ("SCHLAGE LOCK", "IR", None, D(2013, 11, 30)),
    ("SCHLAGE LOCK", "ALLE", D(2013, 12, 1), None),
    ("SKYPE", None, None, D(2005, 10, 13)),
    ("SKYPE", "EBAY", D(2005, 10, 14), D(2009, 11, 18)),
    ("SKYPE", None, D(2009, 11, 19), D(2011, 10, 12)),
    ("SKYPE", "MSFT", D(2011, 10, 13), None),
    ("TRW AUTOMOTIVE", "TRW", None, D(2015, 5, 14)),
    ("TRW AUTOMOTIVE", None, D(2015, 5, 15), None),  # ZF
    ("TRW VEHICLE SAFETY SYSTEMS", "TRW", None, D(2015, 5, 14)),
    ("TRW VEHICLE SAFETY SYSTEMS", None, D(2015, 5, 15), None),
    # Johnson & Johnson
    ("JANSSEN", "JNJ", None, None),
    ("JANSSEN CILAG", "JNJ", None, None),
    ("JOHNSON JOHNSON", "JNJ", None, None),
    ("ORTHO MCNEIL", "JNJ", None, None),
    ("ORTHO MCNEIL JANSSEN", "JNJ", None, None),
    ("ORTHO CLINICAL DIAGNOSTICS", "JNJ", None, D(2014, 6, 30)),
    ("ORTHO BIOTECH", "JNJ", None, None),
    ("CENTOCOR", "JNJ", None, None),
    ("TIBOTEC", "JNJ", None, None),
    ("MCNEIL", "JNJ", None, D(2023, 8, 23)),
    ("ETHICON", "JNJ", None, None),
    ("DEPUY", "JNJ", None, None),
    ("CORDIS", "JNJ", None, D(2015, 10, 2)),
    ("LIFESCAN", "JNJ", None, D(2018, 10, 1)),
    ("ANIMAS", "JNJ", D(2006, 2, 1), D(2019, 10, 1)),
    ("ACCLARENT", "JNJ", D(2010, 1, 1), D(2022, 4, 1)),
    ("BIOSENSE WEBSTER", "JNJ", None, None),
    ("ACTELION", "JNJ", D(2017, 6, 16), None),
    ("AUTIS", "JNJ", D(2019, 1, 1), None),
    ("ABIOMED", "JNJ", D(2022, 12, 22), None),
    ("JOHNSON JOHNSON VISION", "JNJ", None, None),
    ("VISTAKON", "JNJ", None, None),
    ("NEUTROGENA", "JNJ", None, D(2023, 8, 23)),
    ("KENVUE", "KVUE", D(2023, 5, 4), None),
    # Pfizer
    ("PFIZER", "PFE", None, None),
    ("WYETH", "WYE", None, D(2009, 10, 14)),
    ("WYETH", "PFE", D(2009, 10, 15), None),
    ("WYETH IS NOW", "WYE", None, D(2009, 10, 14)),
    ("WYETH IS NOW", "PFE", D(2009, 10, 15), None),
    ("PHARMACIA", "PFE", None, None),
    ("PARKE DAVIS", "PFE", None, None),
    ("GREENSTONE", "PFE", None, D(2020, 11, 16)),
    ("HOSPIRA", "HSP", None, D(2015, 9, 2)),
    ("HOSPIRA", "PFE", D(2015, 9, 3), None),
    ("KING PHARMACEUTICALS", "KG", None, D(2011, 2, 27)),
    ("KING PHARMACEUTICALS", "PFE", D(2011, 2, 28), None),
    ("MERIDIAN MEDICAL TECHNOLOGIES", "PFE", D(2011, 2, 28), D(2021, 12, 31)),
    ("MEDIVATION", "PFE", D(2016, 9, 28), None),
    ("ANACOR", "PFE", D(2016, 6, 24), None),
    ("ARRAY BIOPHARMA", "PFE", D(2019, 7, 30), None),
    ("ARENA PHARMACEUTICALS", "PFE", D(2022, 3, 11), None),
    ("GLOBAL BLOOD THERAPEUTICS", "PFE", D(2022, 10, 5), None),
    ("SEAGEN", "PFE", D(2023, 12, 14), None),
    ("SEATTLE GENETICS", "PFE", D(2023, 12, 14), None),
    # the listed company sold; Biohaven Ltd., spun off that day, kept the name and the pipeline
    ("BIOHAVEN PHARMACEUTICAL HOLDING", "PFE", D(2022, 10, 4), None),
    ("UPJOHN", "PFE", None, D(2020, 11, 16)),
    ("UPJOHN", "VTRS", D(2020, 11, 17), None),
    ("PFIZERS UPJOHN", "PFE", None, D(2020, 11, 15)),
    ("PFIZERS UPJOHN", "VTRS", D(2020, 11, 16), None),
    ("VIATRIS", "VTRS", D(2020, 11, 16), None),
    ("MYLAN", "MYL", None, D(2020, 11, 15)),
    ("MYLAN", "VTRS", D(2020, 11, 16), None),
    # Merck & Co. (Merck Sharp & Dohme is its US operating company; Merck KGaA is not)
    ("MERCK SHARP DOHME", "MRK", None, None),
    ("MSD", "MRK", None, None),
    ("SCHERING PLOUGH", "SGP", None, D(2009, 11, 3)),
    ("SCHERING PLOUGH", "MRK", D(2009, 11, 4), None),
    ("SCHERING CORP", "SGP", None, D(2009, 11, 3)),
    ("SCHERING CORP", "MRK", D(2009, 11, 4), None),
    ("ORGANON", "SGP", D(2007, 11, 19), D(2009, 11, 3)),
    ("ORGANON", "MRK", D(2009, 11, 4), D(2021, 6, 2)),
    ("ORGANON", "OGN", D(2021, 6, 3), None),
    ("INTERVET", "MRK", D(2009, 11, 4), None),
    ("CUBIST", "MRK", D(2015, 1, 21), None),
    ("IDENIX", "MRK", D(2014, 8, 5), None),
    ("INSPIRE PHARMACEUTICALS", "MRK", D(2011, 5, 16), None),
    ("ACCELERON", "MRK", D(2021, 11, 22), None),
    ("PROMETHEUS BIOSCIENCES", "MRK", D(2023, 6, 16), None),
    # Bristol-Myers Squibb
    ("BRISTOL MYERS", "BMY", None, None),
    ("BRISTOL", "BMY", None, None),
    ("E R SQUIBB", "BMY", None, None),
    ("ER SQUIBB", "BMY", None, None),
    ("SQUIBB", "BMY", None, None),
    ("CELGENE", "CELG", None, D(2019, 11, 19)),
    ("CELGENE", "BMY", D(2019, 11, 20), None),
    ("JUNO THERAPEUTICS", "CELG", D(2018, 3, 6), D(2019, 11, 19)),
    ("JUNO THERAPEUTICS", "BMY", D(2019, 11, 20), None),
    ("RECEPTOS", "CELG", D(2015, 8, 27), D(2019, 11, 19)),
    ("RECEPTOS", "BMY", D(2019, 11, 20), None),
    ("MYOKARDIA", "BMY", D(2020, 11, 17), None),
    ("KARUNA", "BMY", D(2024, 3, 18), None),
    ("MIRATI", "BMY", D(2024, 1, 23), None),
    ("AMYLIN", "BMY", D(2012, 8, 8), D(2014, 2, 1)),
    # AbbVie / Abbott (AbbVie spun off 2013-01-01)
    ("ABBVIE", "ABBV", D(2013, 1, 1), None),
    ("ABBVIE", "ABT", None, D(2012, 12, 31)),  # trials Abbott ran before the spin-off
    ("ABBOTT", "ABT", None, None),
    ("ALLERGAN", "ABBV", D(2020, 5, 8), None),
    ("PHARMACYCLICS", "ABBV", D(2015, 5, 26), None),
    ("STEMCENTRX", "ABBV", D(2016, 6, 1), None),
    ("ST JUDE MEDICAL", "STJ", None, D(2017, 1, 3)),
    ("ST JUDE MEDICAL", "ABT", D(2017, 1, 4), None),
    ("ALERE", "ABT", D(2017, 10, 3), None),
    ("ALERE", "ALR", None, D(2017, 10, 2)),
    ("THORATEC", "ABT", D(2017, 1, 4), None),
    ("ADVANCED MEDICAL OPTICS", "ABT", D(2009, 2, 26), D(2017, 2, 27)),
    ("ABBOTT MEDICAL OPTICS", "ABT", None, D(2017, 2, 27)),
    ("JOHNSON JOHNSON SURGICAL VISION", "JNJ", D(2017, 2, 27), None),
    ("TOBIRA", "AGN", D(2016, 11, 1), D(2020, 5, 7)),
    ("FOREST LABORATORIES", "FRX", None, D(2014, 7, 1)),
    ("FOREST LABORATORIES", "ACT", D(2014, 7, 2), D(2015, 6, 14)),
    ("FOREST LABORATORIES", "AGN", D(2015, 6, 15), D(2020, 5, 7)),
    ("FOREST LABORATORIES", "ABBV", D(2020, 5, 8), None),
    ("WATSON", "WPI", None, D(2013, 1, 23)),
    ("WATSON", "ACT", D(2013, 1, 24), D(2015, 6, 14)),
    ("WATSON", "AGN", D(2015, 6, 15), D(2016, 8, 1)),
    ("WATSON", "TEVA", D(2016, 8, 2), None),  # Allergan generics sold to Teva
    ("PF PRISM", "PFE", None, None),  # Pfizer's application-holding subsidiary
    ("SPECGX", "MNK", D(2013, 7, 1), None),  # Mallinckrodt generics
    ("SYNTHES", "JNJ", D(2012, 6, 14), None),
    ("MEDOS", "JNJ", None, None),
    ("CORDIS", "CAH", D(2015, 10, 3), D(2021, 8, 1)),
    ("BIOMET", "ZBH", D(2015, 6, 24), None),
    ("ACTAVIS", "ACT", D(2012, 10, 31), D(2015, 6, 14)),
    ("ACTAVIS", "AGN", D(2015, 6, 15), D(2016, 8, 1)),
    ("ACTAVIS", "TEVA", D(2016, 8, 2), None),
    ("WARNER CHILCOTT", "WCRX", None, D(2013, 9, 30)),
    ("WARNER CHILCOTT", "ACT", D(2013, 10, 1), D(2015, 6, 14)),
    ("WARNER CHILCOTT", "AGN", D(2015, 6, 15), D(2020, 5, 7)),
    ("WARNER CHILCOTT", "ABBV", D(2020, 5, 8), None),
    # Eli Lilly
    ("LILLY", "LLY", None, None),
    ("ELI LILLY", "LLY", None, None),
    ("IMCLONE", "IMCL", None, D(2008, 11, 23)),
    ("IMCLONE", "LLY", D(2008, 11, 24), None),
    ("ELANCO", "LLY", None, D(2019, 3, 10)),
    ("ELANCO", "ELAN", D(2019, 3, 11), None),
    ("LOXO ONCOLOGY", "LLY", D(2019, 2, 15), None),
    ("DERMIRA", "LLY", D(2020, 2, 21), None),
    ("AVID RADIOPHARMACEUTICALS", "LLY", D(2010, 12, 20), None),
    # Amgen
    ("AMGEN", "AMGN", None, None),
    ("IMMUNEX", "AMGN", None, None),
    ("ONYX PHARMACEUTICALS", "AMGN", D(2013, 10, 1), None),
    ("ONYX PHARMACEUTICALS", "ONXX", None, D(2013, 9, 30)),
    ("HORIZON THERAPEUTICS", "AMGN", D(2023, 10, 6), None),
    ("HORIZON PHARMA", "HZNP", None, D(2023, 10, 5)),
    ("HORIZON THERAPEUTICS", "HZNP", None, D(2023, 10, 5)),
    ("CHEMOCENTRYX", "AMGN", D(2022, 10, 20), None),
    ("BIOVEX", "AMGN", D(2011, 3, 1), None),
    # Gilead
    ("GILEAD", "GILD", None, None),
    ("KITE PHARMA", "GILD", D(2017, 10, 3), None),
    ("KITE A GILEAD", "KITE", None, D(2017, 10, 2)),  # "Kite, A Gilead Company"
    ("KITE A GILEAD", "GILD", D(2017, 10, 3), None),
    ("IMMUNOMEDICS", "GILD", D(2020, 10, 23), None),
    ("PHARMASSET", "GILD", D(2012, 1, 17), None),
    ("ASSET HOLDINGS", "GILD", D(2012, 1, 17), None),
    ("CV THERAPEUTICS", "GILD", D(2009, 4, 17), None),
    ("CV THERAPEUTICS", "CVTX", None, D(2009, 4, 16)),
    ("FORTY SEVEN", "GILD", D(2020, 4, 7), None),
    # Medtronic and devices
    ("MEDTRONIC", "MDT", None, None),
    ("COVIDIEN", "COV", D(2007, 7, 2), D(2015, 1, 25)),
    ("COVIDIEN", "MDT", D(2015, 1, 26), None),
    ("TYCO HEALTHCARE", "TYC", None, D(2007, 7, 1)),
    ("TYCO HEALTHCARE", "COV", D(2007, 7, 2), D(2015, 1, 25)),  # name kept to ~2012
    ("TYCO HEALTHCARE", "MDT", D(2015, 1, 26), None),
    ("NELLCOR", "MDT", D(2015, 1, 26), None),
    ("KYPHON", "MDT", D(2007, 11, 2), None),
    ("ARDIAN", "MDT", D(2011, 1, 13), None),
    ("BOSTON SCIENTIFIC", "BSX", None, None),
    ("GUIDANT", "GDT", None, D(2006, 4, 20)),
    ("GUIDANT", "BSX", D(2006, 4, 21), None),
    ("CARDIAC PACEMAKERS", "BSX", D(2006, 4, 21), None),
    ("STRYKER", "SYK", None, None),
    ("HOWMEDICA", "SYK", None, None),
    ("ZIMMER", "ZBH", None, None),
    ("BIOMET", "ZBH", D(2015, 6, 24), None),
    ("BECTON DICKINSON", "BDX", None, None),
    ("C R BARD", "BCR", None, D(2017, 12, 28)),
    ("C R BARD", "BDX", D(2017, 12, 29), None),
    ("BARD", "BCR", None, D(2017, 12, 28)),
    ("BARD", "BDX", D(2017, 12, 29), None),
    ("CAREFUSION", "CFN", D(2009, 9, 1), D(2015, 3, 16)),
    ("CAREFUSION", "BDX", D(2015, 3, 17), None),
    ("BAXTER", "BAX", None, None),
    ("BAXALTA", "BXLT", D(2015, 7, 1), D(2016, 6, 2)),
    ("HILL ROM", "HB", None, D(2008, 3, 31)),  # Hillenbrand Industries, renamed Hill-Rom
    ("HILL ROM", "HRC", D(2008, 4, 1), D(2021, 12, 12)),
    ("BATESVILLE", "HB", None, D(2008, 3, 31)),
    ("BATESVILLE", "HI", D(2008, 4, 1), D(2023, 2, 1)),
    ("HILL ROM", "BAX", D(2021, 12, 13), None),
    ("EDWARDS LIFESCIENCES", "EW", None, None),
    ("INTUITIVE SURGICAL", "ISRG", None, None),
    ("GE HEALTHCARE", "GE", None, D(2023, 1, 3)),
    ("GE HEALTHCARE", "GEHC", D(2023, 1, 4), None),
    ("GE MEDICAL SYSTEMS", "GE", None, D(2023, 1, 3)),
    ("GE MEDICAL SYSTEMS", "GEHC", D(2023, 1, 4), None),
    ("SIEMENS", None, None, None),
    # Philips (New York registry shares) is a member; it was an outsider here until 2026-12-24
    ("PHILIPS", "PHG", None, None),
    ("KONINKLIJKE PHILIPS", "PHG", None, None),
    ("PHILIPS LIGHTING", "PHG", None, D(2016, 5, 26)),
    ("PHILIPS LIGHTING", None, D(2016, 5, 27), None),  # Signify
    ("SIGNIFY", None, None, None),
    ("PHILIPS RESPIRONICS", "RESP", None, D(2008, 3, 10)),
    ("PHILIPS RESPIRONICS", "PHG", D(2008, 3, 11), None),
    ("RESPIRONICS", "PHG", D(2008, 3, 11), None),
    ("VOLCANO CORPORATION", "PHG", D(2015, 2, 18), None),
    ("SPECTRANETICS", "PHG", D(2017, 8, 10), None),
    ("DENTSPLY", "XRAY", None, None),
    ("SIRONA", "XRAY", D(2016, 2, 29), None),
    ("HOLOGIC", "HOLX", None, None),
    ("CYTYC", "HOLX", D(2007, 10, 22), None),
    # Varian Associates split in 1999: medical systems (VAR), instruments (Varian, Inc., VARI,
    # Agilent's from 2010-05-14) and semiconductor equipment (its own name). The bare name is
    # the instruments company's; "Varian, a Siemens Healthineers Company" is the medical one
    ("VARIAN MEDICAL", "VAR", None, D(2021, 4, 14)),
    ("VARIAN A SIEMENS HEALTHINEERS", "VAR", None, D(2021, 4, 14)),
    ("VARIAN", "VARI", None, D(2010, 5, 14)),
    ("VARIAN", "A", D(2010, 5, 15), None),
    ("VARIAN AUSTRALIA", "VARI", None, D(2010, 5, 14)),
    ("VARIAN AUSTRALIA", "A", D(2010, 5, 15), None),
    ("ST JUDE", "STJ", None, D(2017, 1, 3)),
    ("ST JUDE", "ABT", D(2017, 1, 4), None),
    ("ALCON", "ACL", None, D(2011, 4, 8)),  # listed under Nestle, then all Novartis's
    ("ALCON", None, D(2011, 4, 9), D(2019, 4, 8)),
    ("ALCON", "ALC", D(2019, 4, 9), None),
    ("VALEANT", "VRX", None, D(2018, 7, 13)),
    ("VALEANT", "BHC", D(2018, 7, 14), None),
    ("BAUSCH HEALTH", "VRX", None, D(2018, 7, 13)),
    ("BAUSCH HEALTH", "BHC", D(2018, 7, 14), None),
    ("BAUSCH LOMB", "BOL", None, D(2007, 10, 26)),
    ("BAUSCH LOMB", None, D(2007, 10, 27), D(2013, 8, 4)),
    ("BAUSCH LOMB", "VRX", D(2013, 8, 5), D(2018, 7, 13)),
    ("BAUSCH LOMB", "BHC", D(2018, 7, 14), D(2022, 5, 5)),
    ("BAUSCH LOMB", "BLCO", D(2022, 5, 6), None),
    ("SMITH NEPHEW", None, None, None),
    ("OLYMPUS", None, None, None),
    ("TERUMO", None, None, None),
    ("FRESENIUS", None, None, None),
    ("ROCHE", None, None, None),
    ("HOFFMANN LA ROCHE", None, None, None),
    ("GENENTECH", "DNA", None, D(2009, 3, 25)),
    ("GENENTECH", None, D(2009, 3, 26), None),
    ("NOVARTIS", None, None, None),
    ("SANDOZ", None, None, None),
    ("SANOFI", None, None, None),
    ("AVENTIS", None, None, None),
    ("GENZYME", "GENZ", None, D(2011, 4, 3)),
    ("GENZYME", None, D(2011, 4, 4), None),
    ("GLAXO", None, None, None),
    ("GLAXOSMITHKLINE", None, None, None),
    ("SMITHKLINE", None, None, None),
    # an ADR outside the universe until its ordinary shares were listed in 2026
    ("ASTRAZENECA", None, None, D(2026, 1, 31)),
    ("ASTRAZENECA", "AZN", D(2026, 2, 1), None),
    ("MEDIMMUNE", "MEDI", None, D(2007, 6, 18)),
    ("MEDIMMUNE", None, D(2007, 6, 19), D(2026, 1, 31)),
    ("MEDIMMUNE", "AZN", D(2026, 2, 1), None),
    ("ALEXION", "ALXN", None, D(2021, 7, 20)),
    ("ALEXION", None, D(2021, 7, 21), D(2026, 1, 31)),
    ("ALEXION", "AZN", D(2026, 2, 1), None),
    ("NOVO NORDISK", None, None, None),
    ("BAYER", None, None, None),
    ("BOEHRINGER", None, None, None),
    ("TAKEDA", None, None, None),
    ("MILLENNIUM PHARMACEUTICALS", "MLNM", None, D(2008, 5, 13)),
    ("MILLENNIUM PHARMACEUTICALS", None, D(2008, 5, 14), None),
    ("SHIRE", None, None, None),
    ("BAXALTA", None, D(2016, 6, 3), None),
    ("ASTELLAS", None, None, None),
    ("DAIICHI", None, None, None),
    ("EISAI", None, None, None),
    ("OTSUKA", None, None, None),
    ("TEVA", "TEVA", None, None),
    ("MERCK KGAA", None, None, None),
    ("EMD SERONO", None, None, None),
    ("SERONO", None, None, None),
    ("UCB", None, None, None),
    ("LUNDBECK", None, None, None),
    ("IPSEN", None, None, None),
    ("GRIFOLS", None, None, None),
    ("CSL", None, None, None),
    ("NOVO", None, None, None),
    # other US large caps and their units
    ("REGENERON", "REGN", None, None),
    ("VERTEX", "VRTX", None, None),
    ("BIOGEN", "BIIB", None, None),
    ("BIOGEN IDEC", "BIIB", None, None),
    ("LIFECELL", None, D(2008, 5, 28), D(2017, 1, 31)),  # Kinetic Concepts', then Acelity's
    ("LIFECELL", "AGN", D(2017, 2, 1), D(2020, 5, 7)),
    ("LIFECELL", "ABBV", D(2020, 5, 8), None),
    # units that trade under another name than the listed holding company
    ("K2M", "KTWO", D(2014, 5, 8), D(2018, 11, 8)),
    ("K2M", "SYK", D(2018, 11, 9), None),
    ("ALPHATEC SPINE", "ATEC", D(2006, 6, 2), None),
    ("LDR SPINE", "LDRH", D(2013, 10, 9), D(2016, 7, 12)),
    ("LDR SPINE", "ZBH", D(2016, 7, 13), D(2022, 2, 28)),  # then ZimVie's
    ("LDR MEDICAL", "LDRH", D(2013, 10, 9), D(2016, 7, 12)),
    ("LDR MEDICAL", "ZBH", D(2016, 7, 13), D(2022, 2, 28)),
    ("CAMBREX CHARLES CITY", "CBM", None, D(2019, 12, 3)),
    ("CAMBREX KARLSKOGA", "CBM", None, D(2019, 12, 3)),
    ("CAMBREX BIO SCIENCE", "CBM", None, D(2019, 12, 3)),
    ("CONNETICS AUSTRALIA", "CNCT", None, D(2006, 12, 27)),
    ("BIOENVISION", "GENZ", D(2007, 10, 23), D(2011, 4, 3)),
    ("K GROUP ALPHA", "ZNTL", D(2020, 4, 3), None),
    ("K GROUP BETA", "ZNTL", D(2020, 4, 3), None),
    ("TRILINK BIOTECHNOLOGIES", "MRVI", D(2020, 11, 20), None),
    # bought around the turn of 2011; KPSS gives all its patents to Qualcomm
    ("PIXTRONIX", None, None, D(2011, 12, 31)),
    ("PIXTRONIX", "QCOM", D(2012, 1, 1), None),
    ("ALLERGAN", "AGN", None, D(2015, 3, 16)),
    ("ALLERGAN", "ACT", D(2015, 3, 17), D(2015, 6, 14)),  # Actavis until it took the name
    ("ALLERGAN", "AGN", D(2015, 6, 15), D(2020, 5, 7)),
    ("ZOETIS", "ZTS", D(2013, 2, 1), None),
    ("PFIZER ANIMAL HEALTH", "PFE", None, D(2013, 1, 31)),
    ("MALLINCKRODT", "MNK", D(2013, 7, 1), None),
    ("COVIDIEN MALLINCKRODT", "COV", None, D(2013, 6, 30)),
    ("ENDO", "ENDP", None, None),
    ("PERRIGO", "PRGO", None, None),
    ("JAZZ", "JAZZ", None, None),
    ("UNITED THERAPEUTICS", "UTHR", None, None),
    ("INCYTE", "INCY", None, None),
    ("ALKERMES", "ALKS", None, None),
    ("HUMAN GENOME SCIENCES", "HGSI", None, D(2012, 8, 2)),
    ("BIOMARIN", "BMRN", None, None),
    ("ALNYLAM", "ALNY", None, None),
    ("NEUROCRINE", "NBIX", None, None),
    ("EXELIXIS", "EXEL", None, None),
    ("SAREPTA", "SRPT", None, None),
    ("MODERNA", "MRNA", D(2018, 12, 7), None),
    ("MODERNATX", "MRNA", D(2018, 12, 7), None),
    ("MCKESSON", "MCK", None, None),
    ("CARDINAL HEALTH", "CAH", None, None),
    ("PROCTER GAMBLE", "PG", None, None),
    ("COLGATE", "CL", None, None),
    ("KIMBERLY CLARK", "KMB", None, None),
    ("3M", "MMM", None, None),
    ("MINNESOTA MINING", "MMM", None, None),
    ("THERMO FISHER", "TMO", None, None),
    ("DANAHER", "DHR", None, None),
    ("BECKMAN COULTER", "BEC", None, D(2011, 6, 29)),
    ("BECKMAN COULTER", "DHR", D(2011, 6, 30), None),
    ("RADIOMETER", "DHR", None, None),
    ("AGILENT", "A", None, None),
    ("QUEST DIAGNOSTICS", "DGX", None, None),
    ("LABCORP", "LH", None, None),
    ("LABORATORY CORPORATION OF AMERICA", "LH", None, None),
    ("ILLUMINA", "ILMN", None, None),
    ("IDEXX", "IDXX", None, None),
    ("RESMED", "RMD", None, None),
    ("TELEFLEX", "TFX", None, None),
    ("COOPER", "COO", None, None),
    ("COOPERVISION", "COO", None, None),
    ("COOPERSURGICAL", "COO", None, None),
    ("DEXCOM", "DXCM", None, None),
    ("INSULET", "PODD", None, None),
    ("ABIOMED", "ABMD", None, D(2022, 12, 21)),
    ("MASIMO", "MASI", None, None),
    ("STERIS", "STE", None, None),
    ("WEST PHARMACEUTICAL", "WST", None, None),
    ("CONMED", "CNMD", None, None),
    ("INTEGRA", "IART", None, None),
    ("NUVASIVE", "NUVA", None, None),
    ("GLOBUS MEDICAL", "GMED", None, None),
    ("PENUMBRA", "PEN", None, None),
    ("NOVOCURE", "NVCR", None, None),
    ("ALIGN TECHNOLOGY", "ALGN", None, None),
    ("HENRY SCHEIN", "HSIC", None, None),
    ("OWENS MINOR", "OMI", None, None),
    ("CR BARD", "BCR", None, D(2017, 12, 28)),
    ("CR BARD", "BDX", D(2017, 12, 29), None),
    ("NESTLE", None, None, None),
    ("UNILEVER", "UN", None, None),  # the N.V. New York shares, a member until 2020
    ("RECKITT", None, None, None),
    ("MEAD JOHNSON", "MJN", D(2009, 2, 10), D(2017, 6, 15)),
    ("CONAGRA", "CAG", None, None),
    ("GENERAL MILLS", "GIS", None, None),
    ("KELLOGG", "K", None, None),
    ("KRAFT", "KHC", D(2015, 7, 6), None),
    ("TYSON", "TSN", None, None),
    ("HORMEL", "HRL", None, None),
    ("PEPSICO", "PEP", None, None),
    ("COCA COLA", "KO", None, None),
    # the bottlers are companies of their own
    ("COCA COLA ENTERPRISES", "CCE", None, None),
    ("COCA COLA EUROPEAN PARTNERS", "CCE", None, D(2018, 11, 6)),
    ("COCA COLA EUROPEAN PARTNERS", "CCEP", D(2018, 11, 7), None),
    ("COCA COLA EUROPACIFIC PARTNERS", "CCE", None, D(2018, 11, 6)),
    ("COCA COLA EUROPACIFIC PARTNERS", "CCEP", D(2018, 11, 7), None),
    ("COCA COLA BOTTLING CONSOLIDATED", "COKE", None, None),
    ("COCA COLA BOTTLING CONS", "COKE", None, None),
    ("COCA COLA CONSOLIDATED", "COKE", None, None),
    ("WALMART", "WMT", None, None),
    ("WAL MART", "WMT", None, None),
    ("KROGER", "KR", None, None),
    ("WALGREEN", "WBA", D(2014, 12, 31), None),
    ("WALGREEN", "WAG", None, D(2014, 12, 30)),
    ("CVS", "CVS", None, None),
    ("COSTCO", "COST", None, None),
    ("TARGET", "TGT", None, None),
    ("SMUCKER", "SJM", None, None),
    ("CAMPBELL SOUP", "CPB", None, None),
    ("DEAN FOODS", "DF", None, None),
    ("WHOLE FOODS", "WFM", None, D(2017, 8, 27)),
    # large patent assignees whose name differs from the listed parent's
    ("GOOGLE", "GOOG", None, D(2014, 4, 2)),
    ("GOOGLE", "GOOGL", D(2014, 4, 3), None),
    ("WAYMO", "GOOGL", D(2016, 12, 13), None),
    ("VERILY", "GOOGL", D(2015, 12, 7), None),
    ("X DEVELOPMENT", "GOOGL", D(2016, 1, 1), None),
    ("DEEPMIND", "GOOGL", D(2014, 1, 27), None),
    ("AT T", "T", None, None),
    # SBC bought AT&T Corp. (the ticker T until then) in November 2005 and took its name
    ("SBC KNOWLEDGE VENTURES", "SBC", None, D(2005, 11, 30)),
    ("SBC KNOWLEDGE VENTURES", "T", D(2005, 12, 1), None),
    ("SBC PROPERTIES", "SBC", None, D(2005, 11, 30)),
    ("SBC PROPERTIES", "T", D(2005, 12, 1), None),
    ("BELLSOUTH INTELLECTUAL PROPERTY", "BLS", None, D(2006, 12, 28)),
    ("BELLSOUTH INTELLECTUAL PROPERTY", "T", D(2006, 12, 29), None),
    ("FORD GLOBAL TECHNOLOGIES", "F", None, None),
    ("GM GLOBAL TECHNOLOGY OPERATIONS", "GM", None, D(2009, 7, 10)),  # Motors Liquidation
    ("GM GLOBAL TECHNOLOGY OPERATIONS", "GM", D(2010, 11, 18), None),
    ("GENERAL MOTORS", "GM", None, D(2009, 7, 10)),
    ("GENERAL MOTORS", "GM", D(2010, 11, 18), None),
    ("DOW GLOBAL TECHNOLOGIES", "DOW", None, D(2017, 8, 31)),
    ("DOW GLOBAL TECHNOLOGIES", "DWDP", D(2017, 9, 1), D(2019, 3, 31)),
    ("DOW GLOBAL TECHNOLOGIES", "DOW", D(2019, 4, 1), None),
    ("ROHM HAAS", "ROH", None, D(2009, 3, 31)),
    ("ROHM HAAS", "DOW", D(2009, 4, 1), D(2017, 8, 31)),
    ("E I DU PONT DE NEMOURS", "DD", None, D(2017, 8, 31)),
    ("DUPONT", "DD", None, D(2017, 8, 31)),
    ("HALLIBURTON ENERGY SERVICES", "HAL", None, None),
    ("SCHLUMBERGER TECHNOLOGY", "SLB", None, None),
    ("BAKER HUGHES", "BHI", None, D(2017, 7, 3)),
    ("BAKER HUGHES", "BHGE", D(2017, 7, 5), D(2019, 10, 17)),
    ("BAKER HUGHES", "BKR", D(2019, 10, 18), None),
    ("UNITED TECHNOLOGIES", "UTX", None, D(2020, 4, 2)),
    ("RAYTHEON TECHNOLOGIES", "RTX", D(2020, 4, 3), None),
    ("PRATT WHITNEY", "UTX", None, D(2020, 4, 2)),
    ("PRATT WHITNEY", "RTX", D(2020, 4, 3), None),
    ("CARRIER", "UTX", None, D(2020, 4, 2)),
    ("CARRIER", "CARR", D(2020, 4, 3), None),
    ("OTIS ELEVATOR", "UTX", None, D(2020, 4, 2)),
    ("OTIS ELEVATOR", "OTIS", D(2020, 4, 3), None),
    ("SIKORSKY", "UTX", None, D(2015, 11, 5)),
    ("SIKORSKY", "LMT", D(2015, 11, 6), None),
    ("HAMILTON SUNDSTRAND", "UTX", None, D(2020, 4, 2)),
    ("HAMILTON SUNDSTRAND", "RTX", D(2020, 4, 3), None),
    ("GOODRICH", "GR", None, D(2012, 7, 26)),
    ("GOODRICH", "UTX", D(2012, 7, 27), D(2020, 4, 2)),
    ("ROCKWELL COLLINS", "COL", None, D(2018, 11, 26)),
    ("ROCKWELL COLLINS", "UTX", D(2018, 11, 27), D(2020, 4, 2)),
    ("ROCKWELL COLLINS", "RTX", D(2020, 4, 3), None),
    ("HEWLETT PACKARD ENTERPRISE", "HPE", D(2015, 11, 2), None),
    ("HEWLETT PACKARD", "HPQ", None, None),
    ("HP DEVELOPMENT", "HPQ", None, None),
    ("HP INDIGO", "HPQ", None, None),
    ("MICROSOFT", "MSFT", None, None),
    ("AMAZON", "AMZN", None, None),
    ("META PLATFORMS", "META", None, None),
    ("FACEBOOK", "META", None, None),
    ("NVIDIA", "NVDA", None, None),
    ("BROADCOM", "AVGO", D(2016, 2, 1), None),
    ("AVAGO TECHNOLOGIES", "AVGO", None, None),
    ("EMC IP HOLDING", "EMC", None, D(2016, 9, 6)),
    ("EMC IP HOLDING", None, D(2016, 9, 7), D(2018, 12, 27)),  # private Dell, see DELL
    ("EMC IP HOLDING", "DELL", D(2018, 12, 28), None),
    ("EMC", "EMC", None, D(2016, 9, 6)),
    ("VMWARE", "VMW", None, D(2023, 11, 21)),
    ("VMWARE", "AVGO", D(2023, 11, 22), None),
    ("SALESFORCE", "CRM", None, None),
    ("ORACLE", "ORCL", None, None),
    ("SUN MICROSYSTEMS", "JAVA", None, D(2010, 1, 26)),
    ("SUN MICROSYSTEMS", "ORCL", D(2010, 1, 27), None),
    ("APPLIED MATERIALS", "AMAT", None, None),
    ("ADVANCED MICRO DEVICES", "AMD", None, None),
    ("ATI TECHNOLOGIES", "AMD", D(2006, 10, 25), None),
    ("XILINX", "XLNX", None, D(2022, 2, 13)),
    ("XILINX", "AMD", D(2022, 2, 14), None),
    ("ALTERA", "ALTR", None, D(2015, 12, 27)),
    ("ALTERA", "INTC", D(2015, 12, 28), None),
    ("CISCO", "CSCO", None, None),
    ("YAHOO", "YHOO", None, D(2017, 6, 13)),
    ("EBAY", "EBAY", None, None),
    ("PAYPAL", "PYPL", D(2015, 7, 6), None),
    ("NETFLIX", "NFLX", None, None),
    ("BOEING", "BA", None, None),
    ("LOCKHEED MARTIN", "LMT", None, None),
    ("NORTHROP GRUMMAN", "NOC", None, None),
    ("GENERAL DYNAMICS", "GD", None, None),
    ("HONEYWELL", "HON", None, None),
    ("CATERPILLAR", "CAT", None, None),
    ("DEERE", "DE", None, None),
    ("WHIRLPOOL", "WHR", None, None),
    ("EASTMAN KODAK", "EK", None, D(2012, 1, 19)),
    ("XEROX", "XRX", None, None),
    ("CORNING", "GLW", None, None),
    ("MOTOROLA MOBILITY", "MMI", D(2011, 1, 4), D(2012, 5, 22)),
    ("MOTOROLA MOBILITY", "GOOG", D(2012, 5, 23), D(2014, 10, 29)),
    ("MOTOROLA MOBILITY", None, D(2014, 10, 30), None),  # Lenovo
    ("MOTOROLA SOLUTIONS", "MSI", D(2011, 1, 4), None),
    ("MOTOROLA", "MOT", None, D(2011, 1, 3)),
    ("MOTOROLA", "MSI", D(2011, 1, 4), None),
    ("TEXAS INSTRUMENTS", "TXN", None, None),
    ("QUALCOMM", "QCOM", None, None),
    ("MICRON", "MU", None, None),
    ("SEAGATE", "STX", None, None),
    ("WESTERN DIGITAL", "WDC", None, None),
    ("SANDISK", "SNDK", None, D(2016, 5, 12)),
    ("SANDISK", "WDC", D(2016, 5, 13), D(2025, 2, 23)),
    ("LUCENT", "LU", None, D(2006, 11, 30)),
    ("ALCATEL LUCENT", None, None, None),
    ("NOKIA", None, None, None),
    ("SAMSUNG", None, None, None),
    ("SONY", None, None, None),
    ("TOYOTA", None, None, None),
    ("HONDA", None, None, None),
    ("CANON", None, None, None),
    ("PANASONIC", None, None, None),
    ("HITACHI", None, None, None),
    ("LG", None, None, None),
    ("SAP", None, None, None),
    ("TAIWAN SEMICONDUCTOR", None, None, None),
    ("TELEFONAKTIEBOLAGET LM ERICSSON", None, None, None),
    ("BASF", None, None, None),
    ("SIEMENS HEALTHCARE", None, None, None),
    ("3M INNOVATIVE PROPERTIES", "MMM", None, None),
    ("BROADCOM", "BRCM", None, D(2016, 1, 31)),
    ("VERIZON", "VZ", None, None),
    ("CELLCO PARTNERSHIP", "VZ", None, None),
    ("EXXONMOBIL", "XOM", None, None),
    ("EXXON MOBIL", "XOM", None, None),
    ("SPRINT", "FON", None, D(2005, 8, 14)),
    ("SPRINT", "S", D(2005, 8, 15), D(2020, 3, 31)),
    ("SEMICONDUCTOR COMPONENTS INDUSTRIES", "ONNN", None, D(2015, 4, 5)),
    ("SEMICONDUCTOR COMPONENTS INDUSTRIES", "ON", D(2015, 4, 6), None),
    ("DISNEY ENTERPRISES", "DIS", None, None),
    ("WELLS FARGO", "WFC", None, None),
    ("CAPITAL ONE", "COF", None, None),
    ("JPMORGAN CHASE", "JPM", None, None),
    ("AMERICAN EXPRESS", "AXP", None, None),
    ("ALLSTATE", "ALL", None, None),
    ("PPG INDUSTRIES", "PPG", None, None),
    ("CA INC", "CA", None, D(2018, 11, 4)),
    ("COMCAST", "CMCSA", None, None),
    # Dell was private from 2013-10-30 to 2018-12-27. Its Class V shares (DVMT, 2016-09 to
    # 2018-12) tracked Dell's stake in VMware, not the computer business whose names these
    # are, so nothing goes to DVMT
    ("DELL PRODUCTS", "DELL", None, D(2013, 10, 29)),
    ("DELL PRODUCTS", None, D(2013, 10, 30), D(2018, 12, 27)),
    ("DELL PRODUCTS", "DELL", D(2018, 12, 28), None),
    ("DELL", "DELL", None, D(2013, 10, 29)),
    ("DELL", None, D(2013, 10, 30), D(2018, 12, 27)),
    ("DELL", "DELL", D(2018, 12, 28), None),
    ("DELL LABS", None, None, None),  # a drug maker
    ("DELL TECHNOLOGIES", None, D(2013, 10, 30), D(2018, 12, 27)),  # DVMT tracked VMware only
    ("DELL TECHNOLOGIES", "DELL", D(2018, 12, 28), None),
    ("PIONEER HI BRED", "DD", None, D(2019, 5, 31)),
    ("PIONEER HI BRED", "CTVA", D(2019, 6, 3), None),
    ("MONSANTO", "MON", None, D(2018, 6, 6)),
    ("UOP", "HON", D(2005, 11, 28), None),
    ("WARSAW ORTHOPEDIC", "MDT", None, None),
    ("BLACK DECKER", "BDK", None, D(2010, 3, 11)),
    ("BLACK DECKER", "SWK", D(2010, 3, 12), None),
    ("AVAYA", "AV", None, D(2007, 10, 25)),
    ("LSI", "LSI", None, D(2014, 5, 5)),
    ("IGT", "IGT", None, D(2015, 4, 6)),
    ("FREESCALE", "FSL", None, D(2015, 12, 6)),
    ("FREEESCALE", "FSL", None, D(2015, 12, 6)),
    ("LINCOLN GLOBAL", "LECO", None, None),
    # subsidiaries a one-word head no longer reaches by prefix (``PREFIX_AMBIGUOUS``)
    ("SOUTHERN COMPANY SERVICES", "SO", None, None),
    ("BRADY WORLDWIDE", "BRC", None, None),
    ("CAMERON SYSTEMS", "CAM", None, D(2016, 4, 1)),
    ("CONOPCO", "UN", None, None),  # Unilever's American arm
    ("NXP", None, None, D(2010, 8, 5)),  # private until its listing
    ("NXP", "NXPI", D(2010, 8, 6), None),
    # true matches the ``PREFIX_AMBIGUOUS`` rule dropped (reviewed 2026-12-17). Not Harris
    # Research Inc. (Chem-Dry's parent, a Home Depot unit).
    ("EAGLE BIOLOGICS", "EGRX", D(2016, 9, 1), None),
    ("HARRIS TECHNOLOGY", "HRS", None, D(2019, 6, 28)),
    ("HARRIS TECHNOLOGY", "LHX", D(2019, 7, 1), None),
    ("HARRIS INTELLECTUAL PROPERTY", "HRS", None, D(2019, 6, 28)),
    ("HARRIS INTELLECTUAL PROPERTY", "LHX", D(2019, 7, 1), None),
    ("QUALITY IP", "QSII", None, D(2018, 9, 7)),
    ("QUALITY IP", "NXGN", D(2018, 9, 10), None),
    ("CARDINAL IP", "CAH", None, None),
    # one-word prefix matches reviewed 2026-12-17 (top heads by mapped rows): the subsidiary
    # is plainly the security's company; dated by the security's ticker segments
    ("MARVELL", "MRVL", D(2004, 1, 2), None),
    ("INTERDIGITAL", "IDCC", D(2004, 1, 2), None),
    ("DOLBY", "DLB", D(2005, 2, 17), None),
    ("COMMSCOPE", "CTV", D(2004, 1, 2), D(2011, 1, 13)),
    ("COMMSCOPE", "COMM", D(2013, 10, 25), None),
    ("COMMSCOPE", "VISN", D(2026, 1, 14), None),
    ("MASTERCARD", "MA", D(2006, 5, 25), None),
    ("CHEVRON", "CVX", D(2004, 1, 2), None),
    ("FACEBOOK", "FB", D(2012, 5, 18), D(2022, 6, 8)),
    ("FACEBOOK", "META", D(2022, 6, 9), None),
    ("ECOLAB", "ECL", D(2004, 1, 2), None),
    ("INTEL", "INTC", D(2004, 1, 2), None),
    ("LEXMARK", "LXK", D(2004, 1, 2), D(2016, 11, 28)),
    ("ACCENTURE", "ACN", D(2004, 1, 2), None),
    ("QORVO", "QRVO", D(2015, 1, 2), None),
    ("RF MICRO DEVICES", "QRVO", D(2015, 1, 2), None),
    ("TRIQUINT SEMICONDUCTOR", "QRVO", D(2015, 1, 2), None),
    ("CENTURYLINK", "CTL", D(2004, 1, 2), D(2020, 9, 17)),
    ("CENTURYLINK", "LUMN", D(2020, 9, 18), None),
    ("AUTOLIV", "ALV", D(2004, 1, 2), None),
    ("APTIV", "APTV", D(2017, 12, 5), None),
    ("ECHOSTAR", "SATS", D(2008, 1, 2), None),
    ("ECHOSTAR", "ECHO", D(2026, 6, 24), None),
    ("VISTEON", "VC", D(2004, 1, 2), D(2009, 3, 5)),
    ("VISTEON", "VC", D(2011, 1, 10), None),
    ("INTERSIL", "ISIL", D(2004, 1, 2), D(2017, 2, 23)),
    ("PRAXAIR", "PX", D(2004, 1, 2), D(2018, 10, 30)),
    ("PRAXAIR", "LIN", D(2018, 10, 31), None),
    ("ARRIS", "ARRS", D(2004, 1, 2), D(2019, 4, 3)),
    ("GLOBALFOUNDRIES", "GFS", D(2021, 10, 28), None),
    ("TERADATA", "TDC", D(2007, 10, 1), None),
    ("AMNEAL", "AMRX", D(2018, 5, 7), None),
    ("SONOCO", "SON", D(2004, 1, 2), None),
    ("CELANESE", "CE", D(2005, 1, 21), None),
    ("VISA", "V", D(2008, 3, 19), None),
    ("ARVINMERITOR", "ARM", D(2004, 1, 2), D(2011, 3, 29)),
    ("ARVINMERITOR", "MTOR", D(2011, 3, 30), D(2022, 8, 2)),
    ("SKECHERS", "SKX", D(2004, 1, 2), D(2025, 9, 11)),
    ("VERINT", "VRNT", D(2004, 1, 2), D(2025, 11, 25)),
    ("WEATHERFORD", "WFT", D(2004, 1, 2), D(2019, 5, 10)),
    ("WEATHERFORD", "WFRD", D(2021, 6, 2), None),
    ("AMDOCS", "DOX", D(2004, 1, 2), None),
    ("LIVANOVA", "CYBX", D(2004, 1, 2), D(2015, 10, 16)),
    ("LIVANOVA", "LIVN", D(2015, 10, 19), None),
    ("LUMENTUM", "LITE", D(2015, 8, 4), None),
    ("PERKINELMER", "PKI", D(2004, 1, 2), D(2023, 5, 15)),
    ("PERKINELMER", "RVTY", D(2023, 5, 16), None),
    ("IMPAX", "IPXL", D(2004, 1, 2), D(2018, 5, 4)),
    ("HUNTSMAN", "HUN", D(2005, 2, 11), None),
    ("TELLABS", "TLAB", D(2004, 1, 2), D(2013, 12, 3)),
    ("FLUOR", "FLR", D(2004, 1, 2), None),
    ("FEDEX", "FDX", D(2004, 1, 2), None),
    ("INTERMEC", "UNA", D(2004, 1, 2), D(2005, 12, 30)),
    ("INTERMEC", "IN", D(2006, 1, 3), D(2013, 9, 16)),
    ("AGCO", "AG", D(2004, 1, 2), D(2009, 5, 1)),
    ("AGCO", "AGCO", D(2009, 5, 4), None),
    ("STEELCASE", "SCS", D(2004, 1, 2), D(2025, 12, 9)),
    ("AMBARELLA", "AMBA", D(2012, 10, 10), None),
    ("ATLASSIAN", "TEAM", D(2015, 12, 10), None),
    ("CUMMINS", "CMI", D(2004, 1, 2), None),
    ("COLLEGIUM", "COLL", D(2015, 5, 7), None),
    # Drugs@FDA lists BioDelivery Sciences as "BDSI"; Collegium closed its purchase 2022-03-22
    ("BDSI", "BDSI", D(2004, 1, 2), D(2022, 3, 22)),
    ("BDSI", "COLL", D(2022, 3, 23), None),
    ("ZIMMER", "ZMH", D(2004, 1, 2), D(2015, 6, 26)),
    ("ZIMMER", "ZBH", D(2015, 6, 29), None),
    ("WRIGHT MEDICAL", "WMGI", D(2004, 1, 2), D(2020, 11, 10)),
    ("WATERS TECHNOLOGIES", "WAT", D(2004, 1, 2), None),
    ("ICON CLINICAL RESEARCH", "ICLR", D(2004, 1, 2), None),
    ("HORIZON GLOBAL", "HZN", D(2015, 7, 1), D(2023, 2, 7)),
    # names that changed owner (2026-12-24): the dates decide, and a unit's name says less
    # than the parent's, so the rules cannot tell
    ("DELPHI TECHNOLOGIES", "DPH", None, D(2005, 10, 11)),  # old Delphi's patent holder
    ("DELPHI TECHNOLOGIES", "DLPH", D(2011, 11, 17), D(2020, 10, 1)),  # new Delphi's; from
    # 2017-12-05 the ticker is that of the spun-off Delphi Technologies PLC (old one: Aptiv)
    ("DELPHI TECHNOLOGIES", "BWA", D(2020, 10, 2), None),
    ("TYCO ELECTRONICS", "TYC", None, D(2007, 7, 1)),
    ("TYCO ELECTRONICS", "TEL", D(2007, 7, 2), None),
    ("TRANE", "ASD", None, D(2007, 11, 27)),  # American Standard, renamed Trane Inc.
    ("TRANE", "TT", D(2007, 11, 28), D(2008, 6, 5)),
    ("TRANE", "IR", D(2008, 6, 6), D(2020, 2, 28)),
    ("TRANE", "TT", D(2020, 3, 2), None),
    # not Viacom Inc. alone: ViacomCBS (now Paramount) took it over in 2019
    ("VIACOM", "VIAC", D(2019, 12, 5), D(2022, 2, 16)),
    ("VIACOM", "PARA", D(2022, 2, 17), D(2025, 8, 6)),
    ("TESSERA", "TSRA", None, D(2017, 2, 22)),
    ("TESSERA", "XPER", D(2017, 2, 23), D(2022, 9, 30)),
    ("TESSERA", "ADEA", D(2022, 10, 3), None),
    ("TESSERA TECHNOLOGIES", "TSRA", None, D(2017, 2, 22)),
    ("TESSERA TECHNOLOGIES", "XPER", D(2017, 2, 23), D(2022, 9, 30)),
    ("TESSERA TECHNOLOGIES", "ADEA", D(2022, 10, 3), None),
    ("TESSERA THERAPEUTICS", None, None, None),  # gene writing, private
    ("RAYTHEON", "RTN", None, D(2020, 4, 2)),
    ("RAYTHEON", "RTX", D(2020, 4, 3), None),
    ("PHILIP MORRIS USA", "MO", None, None),  # Altria's; not Philip Morris International's
    ("MASTERCRAFT BOAT", "MCFT", D(2015, 7, 17), None),
    ("ELASTICSEARCH", "ESTC", D(2018, 10, 5), None),
    # the software went to Sonic Solutions; the company that sold it became Napster
    ("ROXIO", "ROXI", None, D(2004, 12, 16)),
    ("ROXIO", "SNIC", D(2004, 12, 17), D(2011, 2, 17)),
    ("ROXIO", None, D(2011, 2, 18), None),
    # the boiler business and the name went to Babcock & Wilcox Enterprises
    ("BABCOCK WILCOX", "BWC", D(2010, 8, 2), D(2015, 6, 30)),
    ("BABCOCK WILCOX", "BW", D(2015, 7, 1), None),
    # Kraft Foods R & D is Mondelez's (the old Kraft Foods), not Kraft Foods Group's
    ("KRAFT FOODS R D", "KFT", None, D(2012, 10, 1)),
    ("KRAFT FOODS R D", "MDLZ", D(2012, 10, 2), None),
    # Theravance's trials of before the spin-off carry the name of the company that has them now
    ("THERAVANCE BIOPHARMA", "THRX", None, D(2014, 6, 2)),
    ("THERAVANCE BIOPHARMA", "TBPH", D(2014, 6, 3), None),
    # units under a name the parent gave up or shares with others
    ("BERRY GLOBAL", "BERY", D(2012, 10, 4), None),
    ("CORN PRODUCTS", "CPO", None, D(2012, 6, 4)),
    ("CORN PRODUCTS", "INGR", D(2012, 6, 5), None),
    ("AMERITRADE", "AMTD", None, None),
    ("COACH IP HOLDINGS", "COH", None, D(2017, 10, 30)),
    ("COACH IP HOLDINGS", "TPR", D(2017, 10, 31), None),
    ("MERITOR", "ARM", None, D(2011, 3, 29)),
    ("MERITOR", "MTOR", D(2011, 3, 30), D(2022, 8, 2)),
    ("YORK INTERNATIONAL", "JCI", D(2005, 12, 10), None),
    ("ALTRIA CLIENT", "MO", None, None),
    ("ABL IP HOLDING", "AYI", None, None),  # Acuity Brands Lighting
    ("ELPIDA MEMORY", None, None, D(2013, 7, 30)),
    ("ELPIDA MEMORY", "MU", D(2013, 7, 31), None),
    # Fresh Del Monte's, unlike Del Monte Corp.
    ("DEL MONTE INTERNATIONAL", "FDP", None, D(2026, 6, 28)),
    ("DEL MONTE INTERNATIONAL", "DMC", D(2026, 6, 29), None),
    ("COHERENT", "IIVI", D(2022, 7, 1), D(2022, 9, 7)),  # bought 2022-07-01, renamed in September
    # Linde plc took Praxair's place on 2018-10-31; it had registered with the SEC in 2017
    ("LINDE", None, None, D(2018, 10, 30)),
    ("LINDE", "LIN", D(2018, 10, 31), None),
    # AMD sold the last of its chip plants' shares in 2012
    ("GLOBALFOUNDRIES", None, D(2012, 3, 5), D(2021, 10, 27)),
    # the patent business and its name were sold in 2016; the seller became Great Elm Capital
    ("UNWIRED PLANET", None, D(2016, 7, 1), None),
    ("NICIRA", "VMW", D(2012, 8, 24), D(2023, 11, 21)),
    ("NICIRA", "AVGO", D(2023, 11, 22), None),
    # FireEye's from the end of 2013; it took the name itself only in 2021
    ("MANDIANT", "FEYE", D(2013, 12, 30), D(2021, 10, 4)),
    ("MANDIANT", "MNDT", D(2021, 10, 5), D(2022, 9, 11)),
    # audit of 2026-12-24: units the KPSS bridge or a rule left on the wrong company
    ("AOL", "TWX", None, D(2009, 12, 9)),
    ("AOL", "AOL", D(2009, 12, 10), D(2015, 6, 22)),
    ("AOL", "VZ", D(2015, 6, 23), D(2021, 8, 31)),
    ("AOL", None, D(2021, 9, 1), None),
    ("AMERICA ONLINE", "TWX", None, D(2009, 12, 9)),
    ("AMERICA ONLINE", "AOL", D(2009, 12, 10), D(2015, 6, 22)),
    ("AMERICA ONLINE", "VZ", D(2015, 6, 23), D(2021, 8, 31)),
    ("WARNER BROS", "TWX", None, D(2018, 6, 14)),
    ("WARNER BROS", "T", D(2018, 6, 15), D(2022, 4, 8)),
    ("WARNER BROS", "WBD", D(2022, 4, 11), None),
    ("HOME BOX OFFICE", "TWX", None, D(2018, 6, 14)),
    ("HOME BOX OFFICE", "T", D(2018, 6, 15), D(2022, 4, 8)),
    ("HOME BOX OFFICE", "WBD", D(2022, 4, 11), None),
    ("ASTEC AMERICA", None, None, None),
    ("ASTEC INTERNATIONAL", None, None, None),  # power supplies, not Astec Industries
    ("ADVANCED CARDIOVASCULAR SYSTEMS", "GDT", None, D(2006, 4, 20)),  # Guidant's stents
    ("ADVANCED CARDIOVASCULAR SYSTEMS", "ABT", D(2006, 4, 21), None),
    ("MERIAL", "MRK", None, D(2009, 9, 16)),
    ("MERIAL", None, D(2009, 9, 17), None),  # half Merck's until then, Sanofi's after
    ("HRL LABORATORIES", None, None, None),  # owned by several (Boeing, GM, once Raytheon)
    # the government's laboratory, run by Lockheed and then Honeywell, as Los Alamos
    ("SANDIA", None, None, None),
    ("NATIONAL TECHNOLOGY ENGINEERING SOLUTIONS OF SANDIA", None, None, None),
    ("AMERICAN AIRLINES", "AMR", None, D(2013, 12, 8)),
    ("WEST SERVICES", "TOC", None, D(2008, 4, 16)),  # West Publishing's, Eagan, Minnesota
    ("WEST SERVICES", "TRI", D(2008, 4, 17), None),
    ("WEST PUBLISHING", "TOC", None, D(2008, 4, 16)),
    ("WEST PUBLISHING", "TRI", D(2008, 4, 17), None),
    ("DEL MONTE", "DLM", None, D(2011, 3, 8)),
    ("DEL MONTE FRESH", "FDP", None, D(2026, 6, 28)),
    ("DEL MONTE FRESH", "DMC", D(2026, 6, 29), None),
    ("NORTHROP GRUMMAN INNOVATION SYSTEMS", "OA", None, D(2018, 6, 5)),  # Orbital ATK
    ("NORTHROP GRUMMAN INNOVATION SYSTEMS", "NOC", D(2018, 6, 6), None),
    ("AMERICAN EXPRESS FINANCIAL", "AXP", None, D(2005, 9, 30)),
    ("AMERICAN EXPRESS FINANCIAL", "AMP", D(2005, 10, 1), None),
]

# Independent firms, not in our universe, whose patents KPSS gives to the permno of a listed
# company (Bosch, BMW and Audi to Parker Hannifin, Nitto Denko to Intel, Elkem to Alcoa,
# Interface Biologics to AngioDynamics). As aliases to nobody they also keep the KPSS bridge
# of ``veyra.alt.patents`` away. From the 650 largest names the bridge mapped (2026-12-24).
_OUTSIDE = """ROBERT BOSCH|BOSCH|BAYERISCHE MOTOREN WERKE|VOLKSWAGEN|AUDI|PORSCHE|ZF LENKSYSTEME|
    CONTI TEMIC|HELLA KGAA|NITTO DENKO|DAI NIPPON PRINTING|SUMITOMO CHEMICAL|SUMITOMO BAKELITE|
    UNICHARM|DIC|ISHIHARA SANGYO|TAKASAGO INTERNATIONAL|NIKON|SEIKO INSTRUMENTS|ASIA OPTICAL|
    FUJIKURA|EBARA|TOKYO SEIMITSU|DENSO|NTT DOCOMO|FANUC|TOSHIBA|KABUSHIKI KAISHA TOSHIBA|
    MACRONIX|VANGUARD INTERNATIONAL SEMICONDUCTOR|SAUDI ARABIAN OIL|SAUDI BASIC INDUSTRIES|
    SABIC|S C JOHNSON|W L GORE|JOHNSON MATTHEY|STINE SEED|SNECMA|SEB|GALDERMA|NOVOZYMES|
    BASELL POLYOLEFINE|COVESTRO|SCHOTT|VERMEER MANUFACTURING|SPIN MASTER|BTG INTERNATIONAL|
    HUNTERS MANUFACTURING|HYDRO QUEBEC|LAWRENCE LIVERMORE|LOS ALAMOS|TRIAD NATIONAL SECURITY|
    UNITED STATES OF AMERICA|UNITED STATES DEPARTMENT|BLACK HILLS MEDIA|XERO|ELKEM|
    INTERFACE BIOLOGICS|OMRON|CHARTERED SEMICONDUCTOR|DENKA|S O I TEC|AREVA NP|COHERENT LOGIX|
    AUTONOMOUS SOLUTIONS|FUJI ELECTRIC|KITAGAWA INDUSTRIES|SHIBUYA KOGYO|MULTIMATIC|MARQUARDT|
    BEHR KG|ORION ELECTRIC|PEARSON EDUCATION|SARNOFF|SANTEN|COMMISSARIAT A LENERGIE ATOMIQUE|
    CENTRE NATIONAL|CITY OF HOPE|YEDA RESEARCH|VIRGINIA TECH|GEORGIA TECH|ETH ZURICH|IMEC|
    CHILDRENS MEDICAL CENTER|ELECTRIC POWER RESEARCH INSTITUTE|GAS TECHNOLOGY INSTITUTE|
    COLD SPRING HARBOR|CARNEGIE INSTITUTION|SANFORD BURNHAM"""
ALIASES += [(" ".join(n.split()), None, None, None) for n in _OUTSIDE.split("|")]

# Names a listed company took from the private one it merged with (a reverse merger, or a
# purchase whose name won). Before that date the name was the private company's, which a rule
# cannot see: the listed company's CIK is as old as any that only changed its name (Seattle
# Genetics to Seagen). Such a name does not count before the company had it. Found by reading
# all 403 names matched before their date (2026-12-24). Not here: a name the listed company
# coined itself at the merger (Astex Pharmaceuticals, from SuperGen; ReShape Lifesciences, from
# EnteroMedics), because the sources rewrote its own old rows to it. DEL MONTE: Fresh Del
# Monte's name from 2026, for a century that of Del Monte Foods.
_MERGER_NAMES = """ANI PHARMACEUTICALS|ACTAVIS|T MOBILE US|T MOBILE|SILICON GRAPHICS INTERNATIONAL|
    SILICON GRAPHICS|MELINTA THERAPEUTICS|AMERICAN AIRLINES GROUP|AMERICAN AIRLINES|LINDE|VAXART|
    SYNAGEVA BIOPHARMA|MADRIGAL PHARMACEUTICALS|CATALYST BIOSCIENCES|PALVELLA THERAPEUTICS|
    TVARDI THERAPEUTICS|Q32 BIO|ONCTERNAL THERAPEUTICS|MILLENDO THERAPEUTICS|LARIMAR THERAPEUTICS|
    MOLECULAR TEMPLATES|ALTIMMUNE|ARS PHARMACEUTICALS|ENLIVEN THERAPEUTICS|
    BROOKLYN IMMUNOTHERAPEUTICS|SELLAS LIFE SCIENCES|ROCKET PHARMACEUTICALS|NUVATION BIO|
    INFINITY PHARMACEUTICALS|DEL MONTE|CARDIOVASCULAR SYSTEMS|MICROMET|PANACOS|
    PANACOS PHARMACEUTICALS|CELLDEX THERAPEUTICS|PRIMO WATER|EXPRO|COHERENT|
    INNOVEX|INNOVEX INTERNATIONAL|OPTION CARE HEALTH|OPTION CARE|MANDIANT|
    CLARUS|TREELINE BIOSCIENCES|JADE BIOSCIENCES|CRESCENT BIOPHARMA|BIOTA PHARMACEUTICALS|ACERAGEN"""

# names that must never match by rule (only through an alias)
# one-word aliases that take any words after them ("Medtronic Cardiac Rhythm", "Teva
# Branded Pharmaceutical Products"); other one-word aliases take only generic words
_LOOSE = """BORGWARNER LUMILEDS
    JANSSEN MEDTRONIC PFIZER WYETH GENENTECH CELGENE ABBVIE AMGEN GILEAD BIOGEN REGENERON
    LILLY ALLERGAN MEDIMMUNE GENZYME NOVARTIS ASTRAZENECA GLAXOSMITHKLINE SANOFI BAYER ROCHE
    TAKEDA ASTELLAS OTSUKA EISAI BOEHRINGER ALCON SHIRE IPSEN LUNDBECK DAIICHI NESTLE TEVA
    STRYKER ZIMMER BAXTER ABBOTT HOSPIRA COVIDIEN ETHICON DEPUY CENTOCOR IMCLONE MYLAN
    SAMSUNG SIEMENS PHILIPS NOVO SERONO ORGANON VALEANT ACTAVIS VERIZON EXXONMOBIL COMCAST SPRINT VISTAKON CORDIS BARD
    HOWMEDICA BIOMET SYNTHES MEDOS DEPUY ROCHE
    BOSCH VOLKSWAGEN AUDI PORSCHE UNICHARM UNILEVER NIKON FUJIKURA EBARA DENSO FANUC TOSHIBA MACRONIX
    SNECMA GALDERMA NOVOZYMES COVESTRO ELKEM SABIC OMRON DENKA"""
LOOSE = frozenset(_LOOSE.split())

BLOCK = frozenset(
    {"MERCK KGAA", "EMD", "MERCK SERONO", "MERCK SANTE", "MERCK SA", "MERCK GMBH", "SCHERING AG",
     # unrelated firms whose name starts with a security's (reviewed 2026-12-17)
     "WATERS MEDICAL",
     # Merck KGaA's patent and life-science units; Technicolor's licensing arm (2026-12-17)
     "MERCK PATENT", "MERCK BIOSCIENCES", "THOMSON LICENSING",
     # a Chinese drug maker, not China Resources Development, a rubber trader (2026-12-24)
     "CHINA RESOURCES",
     # Merck KGaA's holding (2026-12-24)
     "MERCK PATENTGESELLSCHAFT",
     # to whose patents KPSS gives the permno of another company, 50 patents or more each, or a
     # name one letter from it (2026-12-24): TDK, Parker Hannifin, Intel, Cummins, Philips,
     # General Electric, Clorox, Lockheed, Lindsay, Hill-Rom, Chevron, Omnicare, Donaldson,
     # Monsanto, Apple, Headwaters, Textron, Micron, Switch, Lincoln Electric
     "SEMICONDUCTOR ENERGY LABORATORY", "KONICA", "MINOLTA", "ADVICS", "NHK SPRING",
     "NSK WARNER", "TULA ETECHNOLOGY", "BEMIS ASSOCIATES", "GENTEX OPTICS", "KONINKLIJKE DOUWE EGBERTS", "HITACHI GE",
     "PRINCE CASTLE", "SANDIA NATIONAL", "SARGENT MANUFACTURING", "MEDECO SECURITY",
     "FORO ENERGY", "MICELL TECHNOLOGIES", "MULTISORB", "MENDEL BIOTECHNOLOGY",
     "CRUCIBLE INTELLECTUAL PROPERTY", "HEADWATER PARTNERS", "LEXTRON", "JMICRON", "SWITCHLAB",
     "LINDSEY MANUFACTURING", "LINCOLN INDUSTRIES", "LINCOLN INDUSTRIAL"}
)  # fmt: skip

# Whole raw names that reduce to a security's name but are another firm: the legal form or the
# country is the only difference, and most such names ("Garmin Ltd.", "Dana Limited") are right
NOT_OURS = frozenset(
    {"DISCOVERY LIMITED",  # the South African insurer, on Discovery Inc.
     "TITAN COMPANY LIMITED",  # Indian watches, on Titan Pharmaceuticals and Titan International
     "GAIA AG",  # Hamburg, digital therapies, on Gaiam
     "KEYCORP LIMITED",  # Australian payment terminals, on the bank
     "PLEXUS HOLDINGS PLC",  # British wellheads, on the electronics maker
     "MOVE COMPANY LIMITED", "CREO CO., LTD.", "HUMANA CO.LTD.", "TIME CO., LTD.",  # Asian firms
     "THOMSON INTERNATIONAL, INC.",  # onions, on Thomson Reuters
     "PEOPLE'S LTD",  # on Peoples Holding, a bank
     "MERCK LTD.",  # Merck KGaA's in Thailand
     "ADURO A/S",  # Danish stoves, on Chinook, once Aduro Biotech
     "NEWS PATENT LLC",  # on News Corp
     "COHERENT TECHNOLOGIES, INC.",  # laser radar, later Lockheed's, on Coherent
     "SANTA FE SCIENCE AND TECHNOLOGY, INC.",  # on GlobalSantaFe
     "APPLIED PHARMACEUTICAL SCIENCE, INC.",  # Chinese drugs, on Applied Digital
     "APPLIED SCIENCE, INC.",  # blood collection, on Applied Digital
     # short names (2026-12-24)
     "ITC LIMITED",  # Indian tobacco, on ITC Holdings
     "GTX CORP",  # shoes with GPS, on the drug maker GTx
     "CNS COMPANY",  # on CNS Inc., Breathe Right
     "FHC, INC.",  # laboratory tools, on Francesca's last name
     "SI/TKO HOLDINGS, INC.",  # on Sonic Innovations
     "ACE, LLC",  # on ACE Ltd., the insurer
     "MDC",  # on M.D.C. Holdings, the builder
     "SPIRE, INC.", "SPIRE, INC. D/B/A SPIRE HEALTH",  # wearables, on the gas utility
     "IGT, LLC DBA EIGEN",  # prostate imaging, on International Game Technology
     "THE WRIGHT GROUP DBA WRIGHT ENRICHMENT, INC.",  # food additives, on Wright Medical
     # Drugs@FDA's one-word names: Woodward Pharma, Verity Pharma
     "WOODWARD", "VERITY",
     # given to another by KPSS (``patents.units``)
     "BEHR GMBH & CO.", "BEHR GMBH & CO. KG",  # car coolers, on Cummins
     "MERCK & CIE", "SCHERING OY",  # of Merck KGaA and Schering AG
     }
)  # fmt: skip

# A whole raw name (capitals) whose company no key can tell: (security's ticker or None, from, to).
# "Crane & Co." of Dalton, Massachusetts (banknote paper) is "CRANE" once "& Co." is gone; Crane
# Co. bought its currency business in January 2018, which stayed with Crane NXT in 2023.
RAW_NAMES: dict[str, list[tuple[str | None, date | None, date | None]]] = {
    "CRANE & CO., INC.": [
        (None, None, D(2018, 1, 9)),
        ("CR", D(2018, 1, 10), D(2023, 4, 3)),
        ("CXT", D(2023, 4, 4), None),
    ],
    # PatentsView's label for ATMI's own patents (275 of the 291 to 2014 have ATMI's permno, the
    # later ones are its cleaners and vessels); from 2018 on the steel institute of that name
    "ADVANCED TECHNOLOGY & MATERIALS CO., LTD.": [
        ("ATMI", None, D(2014, 4, 29)),
        ("ENTG", D(2014, 4, 30), D(2017, 12, 31)),
        (None, D(2018, 1, 1), None),
    ],
    # drilling fluids, of Smith International (60%) and Schlumberger, not Marshall & Ilsley
    "M-I L.L.C.": [(None, None, D(2010, 8, 26)), ("SLB", D(2010, 8, 27), None)],
}

# One word too common to name a company when only generic words follow it: in the prefix
# rules such a head matches only if the words after it agree with the security's own
# trailing words ("EAGLE PHARMS" -> Eagle Pharmaceuticals, but "SUMMIT MEDICAL" is not Summit
# Therapeutics and "UNIVERSAL ENTERPRISES" not Universal Corp). ``veyra.alt.names.AMBIGUOUS``
# plus names found matched to the wrong company (2026-12-17): Rubicon Research (India) and
# Natco Pharma (India) to Rubicon Technology and Natco Group, Magenta Medical to Magenta
# Therapeutics, Celadon Systems to Celadon Group, Tower Manufacturing to Tower Group, Buckeye
# International to Buckeye Technologies, Mueller Medical to Mueller Industries; and, in the
# review of one-word prefix matches (2026-12-17), Astec International (power supplies) to
# Astec Industries, Progressive Medical to Progressive Corp, Sage Products to Sage
# Therapeutics, Noble Systems to Noble Corp, Vector Products to Vector Group, Cameron Health
# to Cameron International, Titan Medical to Titan International, Reliance Worldwide to
# Reliance Steel, Interface Technology (Chengdu) to Interface Inc, ESCO Group to ESCO
# Technologies, ICON Health/IP to ICON plc and Horizon International to Horizon Pharma (ICON
# Clinical Research and Horizon Global go through ``ALIASES``). The last lines came from the
# review of 2026-12-24: Discovery Technology International, Spire Metering, Aqua Medical, Polymer
# Technology Systems, Skyline Medical, Hancock Medical, Scripps Health, Square Pharmaceuticals
# (Bangladesh) and others on Discovery, Spire, Aqua America, Polymer Group and so on; ACACIA to
# RADIANT from a second look: Acacia Pharma on Acacia Research, Aspen Surgical and Aspen Pharmacare
# on Aspen Technology, Cadence Health on Cadence Pharmaceuticals, Millennium Medical Products,
# Radiant Medical on Radiant Systems, Validus Pharmaceuticals on Validus Holdings.
_PREFIX_AMBIGUOUS = """RUBICON NATCO MAGENTA CELADON TOWER BUCKEYE MUELLER
    ASTEC PROGRESSIVE SAGE NOBLE VECTOR CAMERON TITAN RELIANCE INTERFACE ESCO ICON HORIZON
    ACCESS ACUITY ALLIANCE APPAREL AQUA APOLLO AVATAR BERRY BIOTA BLACKSTONE BRILLIAN CARA CELL CHASE
    CLARUS COOL CRESCENT DENALI DISCOVERY EARTH ENCOMPASS EVEREST FLEX FORGE GEMINI GENESIS GIANT GRACE
    HANCOCK HARBINGER HARROW HENDERSON HORTON HUDSON INNOVEX INTERACTIVE JADE KNIGHT LIFE LUMEN
    MERCURY MERITAGE MONTE NOVA OPTION PACER PEOPLE PEOPLES PLATFORM POLARIS POLYMER PUMA RADIANCE EDISON KITE ATI
    ROCKET SCRIPPS SINCLAIR SIGNET SKYLINE SMART SONUS SPIRE SQUARE STRATEGY SUPPORT TANGO WEST
    ACACIA ASPEN CADENCE MILLENNIUM RADIANT VALIDUS"""
PREFIX_AMBIGUOUS = AMBIGUOUS | frozenset(_PREFIX_AMBIGUOUS.split())
# such a word standing alone does not match a longer company name either ("ORION CORPORATION",
# the Finnish drug maker, is not Orion Group Holdings), but Drugs@FDA's "HORIZON" is Horizon Pharma
BARE_OK = frozenset({"HORIZON"})
# trailing words that say nothing about what a company does: never evidence of agreement
_NEUTRAL = """
    US USA NORTH AMERICA AMERICAS OF AND THE A AN IN FOR I II III INTERNATIONAL INTL GLOBAL
    WORLDWIDE CORP CORPORATION INC CO COMPANY LTD LIMITED LLC LP PLC GMBH BV SA SAS SPA AG KK
    HOLDINGS HOLDING GROUP SUBSIDIARY SUBSIDIARIES CORPORATE ENTERPRISES"""
_NEUTRAL_TAIL = frozenset(_NEUTRAL.split())


def _tail_agrees(raw_tail: list[str], sec_tail: tuple[str, ...]) -> bool:
    """Whether the generic words after a raw name's head and after the security's core share
    a word that says what the company does, the same or abbreviated ("PHARMS" ~
    "PHARMACEUTICALS", "HEALTHCARE" ~ "HEALTH")."""
    a = [w for w in raw_tail if len(w) >= 3 and w not in _NEUTRAL_TAIL]
    b = [w for w in sec_tail if len(w) >= 3 and w not in _NEUTRAL_TAIL]
    return any(
        x == y
        or (len(x) >= 5 and len(y) >= 5 and x[:5] == y[:5])  # TECHNOLOGY ~ TECHNOLOGIES
        or ciks._abbrev(x, y)
        or ciks._abbrev(y, x)
        for x in a
        for y in b
    )


def norm(name: str | None) -> str:
    """Normalised name: ``ciks.words`` joined by single spaces (dots and commas split words,
    accents dropped, foreign legal forms out)."""
    if not name:
        return ""
    s = name.upper()
    for a, b in (("Ü", "U"), ("É", "E"), ("È", "E"), ("Ö", "O"), ("Ä", "A"), ("Ó", "O")):
        s = s.replace(a, b)
    s = re.sub(r"[.,\-+;:]", " ", s)
    del_ = re.match(r"\s*DEL\s+\w", s) is not None  # "Del Monte": a name, not Delaware
    s = re.sub(r"\bL L C\b", "LLC", s)
    s = re.sub(
        r"\b(AKTIENGESELLSCHAFT|GMBH|B V|N V|P L C|L P|S A|S P A|K K|S A S|A S|A G)\b", " ", s
    )
    out = " ".join(ciks.words(s))
    return f"DEL {out}" if del_ and out else out


# "Cubist Pharmaceuticals LLC, a subsidiary of Merck & Co., Inc. (Rahway, New Jersey USA)": the
# registers add the owner of today to an old name. What stands before the phrase is the company.
_KIN = r"(?:subsidiary|affiliate|division|unit|member|part|sub|div)"
_OWNER = [
    re.compile(p, re.I)
    for p in (
        # ", a (now wholly owned) subsidiary of X", "is now a wholly owned ... of X", "part of X"
        r"^(?P<head>.+?)[\s,;(:-]*(?:[\s,;(]|\b)(?:is\s+)?(?:now\s+)?(?:an?\s+)?"
        rf"(?:(?:in)?direct\s+)?(?:wholly[\s-]*owned\s+)?{_KIN}\s+of\s+(?P<owner>.+)$",
        # ", a Sanofi Company", ", an Allergan affiliate", ", A Bristol-Myers Squibb R&D Company"
        r"^(?P<head>.+?)\s*[,(]\s*(?:now\s+)?an?\s+(?P<owner>[^,()]{2,60}?)\s+"
        r"(?:R&D\s+|acquired\s+|healthcare\s+|group\s+)?(?:company|affiliate|subsidiary)[\s.)]*$",
        r"^(?P<head>.+?)\s+an?\s+(?P<owner>\S+)\s+acquired\s+company[\s.)]*$",
        # trade names and former names: the owner is not named
        r"^(?P<head>.+?)[\s,(]+(?:d\s*[/.]?\s*b\s*[/.]?\s*a\b|formerly\b).+$",
    )
]


def split_owner(raw: str | None) -> tuple[str, str] | None:
    """(company, owner) of a name that ends with its owner ("Kite, A Gilead Company" ->
    "Kite", "Gilead"), with an empty owner after "dba" and "formerly"; None for other names."""
    if not raw:
        return None
    for pattern in _OWNER:
        m = pattern.match(raw)
        if m and norm(m["head"]):
            head = m["head"].strip(" ,;(:-")
            owner = m.groupdict().get("owner") or ""
            return (head, owner.strip(" ,;)")) if head and head != raw else None
    return None


# Drugs@FDA's abbreviated sponsor words ("SAREPTA THERAPS INC", "ACADIA PHARMS INC", "KERYX
# BIOPHARMS"), spelled out. A name rule only: ``Matcher.candidates`` tries the spelled-out name
# with the same rules and date windows as the raw one, so nothing depends on later events.
ABBREVIATIONS = {
    "THERAPS": "THERAPEUTICS",
    "THERAP": "THERAPEUTICS",
    "BIOPHARMS": "BIOPHARMACEUTICALS",
    "PHARMS": "PHARMACEUTICALS",
    "PHARM": "PHARMACEUTICALS",
    "PHARMA": "PHARMACEUTICALS",
    "HLTHCARE": "HEALTHCARE",
    "HLTH": "HEALTH",
    "LABS": "LABORATORIES",
    "BIOSCI": "BIOSCIENCES",
    "BIOSCIS": "BIOSCIENCES",
    "PRODS": "PRODUCTS",
    "INTL": "INTERNATIONAL",
    "MEDCL": "MEDICAL",
    "INDS": "INDUSTRIES",
}


def expand(key: str) -> str:
    """A normalised name with the ``ABBREVIATIONS`` spelled out ("SAREPTA THERAPS" ->
    "SAREPTA THERAPEUTICS")."""
    return " ".join(ABBREVIATIONS.get(w, w) for w in key.split())


def distinctive(key: str) -> bool:
    """A name usable on its own: 4+ letters and two words, or one word outside the
    stop-lists ("GENERAL ELECTRIC" yes, "GENERAL" no)."""
    letters = sum(ch.isalpha() for ch in key)
    ws = key.split()
    return letters >= 4 and (
        len(ws) >= 2 or any(w not in ciks.STOPWORDS and w not in GENERIC for w in ws)
    )


# A generic word that is still one company's whole name
WHOLE_OK = frozenset({"MEDICINES"})  # The Medicines Company


def short_name(key: str) -> bool:
    """A name too short or too plain for ``distinctive`` that can still be a company's whole
    name: "NCR", "3COM", "RTX", "F N B". Two letters or digits at least and a word that is
    neither legal nor generic. It counts only for a raw name that is equal to it
    (``Matcher.by_short``), never as the head or the core of a longer one."""
    ws = key.split()
    return not distinctive(key) and (
        key in WHOLE_OK
        or (
            sum(ch.isalnum() for ch in key) >= 2
            and sum(ch.isalpha() for ch in key) < 4
            and any(w not in ciks.STOPWORDS and w not in GENERIC for w in ws)
        )
    )


# Foreign legal forms. "KAR Co., Ltd", "ACE GmbH": with only two or three letters to go by, the
# form says that it is another firm.
_FOREIGN = re.compile(
    r"\bCO\.?,?\s*LTD|\bLIMITED\b|\bGMBH\b|\bS\.?\s?P\.?\s?A\b|\bS\.?\s?A\.?(\s?S\.?)?\s*$"
    r"|\bK\.?\s?K\b|\bPTY\b|\bA/S\b|\bOY\b|\bB\.V\b",
    re.I,
)


def core(key: str) -> str:
    """The name without trailing generic words ("CISCO SYSTEMS" -> "CISCO"), or "" if
    what is left is not distinctive."""
    ws = key.split()
    while len(ws) > 1 and ws[-1] in GENERIC and not _initial(ws):
        ws.pop()
    c = " ".join(ws)
    return c if c != key and distinctive(c) and len(ws) >= 1 and _single_ok(ws) else ""


def _initial(ws: list[str]) -> bool:
    """Whether the last word is a person's initial ("HORTON D R", EDGAR's order for D.R.
    Horton), not half of "R D" or "U S"."""
    return ws[-1] in ("R", "D", "U", "S") and ws[-2:] not in (["R", "D"], ["U", "S"])


def _single_ok(ws: list[str]) -> bool:
    return len(ws) >= 2 or (ws[0] not in ciks.STOPWORDS and len(ws[0]) >= 4)


def universe_ids() -> list[str]:
    u = pl.read_parquet(config.universe_path(), columns=["security_id", "member"])
    return sorted(u.filter(pl.col("member"))["security_id"].unique().to_list())


def _edgar_held(cik: str, since: date | None) -> list[tuple[str, date, date]]:
    """(name, from, to) of a CIK's current and former EDGAR names, without holes: the oldest
    name EDGAR lists counts from the first filing (GE's list starts in 2024, with a change of
    capitals), and a name lasts until the next begins."""
    names = sorted(_edgar_names(cik), key=lambda x: x[1] or OPEN_FROM)
    out = []
    for i, (n, a, b) in enumerate(names):
        a = a or since or OPEN_FROM
        if i == 0 and since:
            a = min(a, since)
        b = b or OPEN_TO
        if i + 1 < len(names) and names[i + 1][1]:
            b = max(b, names[i + 1][1] - timedelta(days=1))
        if n and a <= b:
            out.append((n, a, b))
    return out


def _names_held(ids: list[str]) -> pl.DataFrame:
    """(security_id, n, key, a, b, since, source): every name of ``ids`` with the dates the
    company had it. EDGAR's current and former names (``_edgar_held``) of each CIK, inside
    the CIK's window on the security (``sec.ciks.for_ids``), with the CIK's first filing
    (``since``); the universe's monthly ``pit_name`` (its ``name`` is today's name on every
    row, so not used); and a ticker-map segment's one name, only when neither of the others
    has it: a segment keeps its last name for its whole length (Discovery Communications,
    renamed Discovery in 2018, is "Discovery, Inc." from 2008 there)."""
    sc = pl.read_parquet(ciks.PATH)
    since = (
        dict(sc.select("cik", "filer_since").unique("cik").iter_rows())
        if "filer_since" in sc.columns
        else {}
    )
    rows = []
    known = set(sc["security_id"])
    have = [i for i in ids if i in known]
    nameless = set()
    for sid, windows in zip(have, ciks.for_ids(have), strict=True):
        for cik, lo, hi in windows:
            names = _edgar_held(cik, since.get(cik))
            if not names:
                nameless.add(cik)
            for n, a, b in names:
                a, b = max(a, lo or a), min(b, hi or b)
                if a <= b:
                    rows.append((sid, n, a, b, since.get(cik), "edgar"))
    if nameless:  # no cached submissions file: the company has only its listed names
        log.warning("no EDGAR names for %d CIKs: %s", len(nameless), sorted(nameless)[:20])
    schema = {"security_id": pl.String, "n": pl.String, "a": pl.Date, "b": pl.Date,
              "since": pl.Date, "source": pl.String}  # fmt: skip
    edgar = pl.DataFrame(rows, schema=schema, orient="row")
    uni = (
        pl.read_parquet(
            config.universe_path(),
            columns=["security_id", "effective_start", "effective_end", "pit_name"],
        )
        .filter(pl.col("security_id").is_in(ids))
        .drop_nulls("pit_name")
        .group_by("security_id", pl.col("pit_name").alias("n"))
        .agg(pl.col("effective_start").min().alias("a"), pl.col("effective_end").max().alias("b"))
        .with_columns(pl.lit("universe").alias("source"))
    )
    seg = (
        pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
        .filter(pl.col("security_id").is_in(ids))
        .drop_nulls("name")
        .select(
            "security_id",
            pl.col("name").alias("n"),
            pl.col("start_date").alias("a"),
            pl.col("end_date").alias("b"),
            pl.lit("ticker_map").alias("source"),
        )
    )
    # the first filing of the CIK the security had at the time, for the other sources too
    cik_since = edgar.group_by("security_id", "since").agg(
        pl.col("a").min().alias("_lo"), pl.col("b").max().alias("_hi")
    )
    uni, seg = (
        x.join(
            x.join(cik_since, on="security_id")
            .filter(pl.col("a").is_between(pl.col("_lo"), pl.col("_hi")))
            .group_by("security_id", "n", "a")
            .agg(pl.col("since").min()),
            on=["security_id", "n", "a"],
            how="left",
        ).select(list(schema))
        for x in (uni, seg)
    )
    dated = _with_key(pl.concat([edgar, uni], how="vertical_relaxed"))
    seg = _with_key(seg).join(dated, on=["security_id", "head"], how="anti")
    return pl.concat([dated, seg], how="vertical_relaxed")


def _with_key(df: pl.DataFrame) -> pl.DataFrame:
    """``df`` with the normalised name ``key`` of ``n`` (usable ones only), its words in
    alphabetical order (``same``: EDGAR's "MILLER HERMAN" is Herman Miller) and those of its
    ``core`` (``head``: "METTLER TOLEDO INTERNATIONAL" and "Mettler Toledo")."""
    keys = {n: norm(n) for n in df["n"].unique().to_list()}
    df = df.with_columns(pl.col("n").replace_strict(keys, return_dtype=pl.String).alias("key"))
    usable = [k for k in df["key"].unique().to_list() if distinctive(k) or short_name(k)]
    df = df.filter(pl.col("key").is_in(usable))
    uniq = df["key"].unique().to_list()
    same = {k: " ".join(sorted(k.split())) for k in uniq}
    head = {k: " ".join(sorted(_head(k).split())) for k in uniq}
    return df.with_columns(
        pl.col("key").replace_strict(same, return_dtype=pl.String).alias("same"),
        pl.col("key").replace_strict(head, return_dtype=pl.String).alias("head"),
    )


def _head(key: str) -> str:
    """The name without generic words, "Companies" and "Industries" at its end, abbreviated or
    not ("ESTEE LAUDER" = "ESTEE LAUDER COMPANIES", "TARO PHARMACEUTICAL INDS")."""
    ws = expand(key).split()
    while len(ws) > 2 and ws[-1] in ("COMPANIES", "COS", "INDUSTRIES"):
        ws.pop()
    k = " ".join(ws)
    return core(k) or k


MERGER_NAMES = frozenset(_head(" ".join(n.split())) for n in _MERGER_NAMES.split("|"))


def _stretches(held: pl.DataFrame) -> pl.DataFrame:
    """The dates of each (security, key), one row per stretch. Names with the same words share
    their dates, and a spelling only the monthly lists have takes those of the EDGAR name with
    the same core. Windows that overlap or are less than ``SAME_STRETCH_DAYS`` apart are one
    stretch; a name dropped and taken again years later keeps two."""
    k = ["security_id", "same"]
    edgar = held.filter(pl.col("source") == "edgar")
    listed = held.join(edgar.select(k).unique(), on=k, how="anti").select(*k, "head").unique()
    lent = listed.join(edgar.drop("same", "key", "n"), on=["security_id", "head"])
    cols = [*k, "a", "b", "since", "source"]
    st = (
        pl.concat([held.select(cols), lent.select(cols)])
        .sort(*k, "a", "b")
        .with_columns(pl.col("b").cum_max().shift(1).over(k).alias("_before"))
        .with_columns(
            (pl.col("a") > pl.col("_before") + timedelta(days=SAME_STRETCH_DAYS))
            .fill_null(True)
            .cum_sum()
            .over(k)
            .alias("_s")
        )
        .group_by(*k, "_s")
        .agg(
            pl.col("a").min().alias("held_from"),
            pl.col("b").max().alias("held_to"),
            pl.col("since").min(),
            pl.col("source").unique().sort().str.join("+"),
        )
        .drop("_s")
    )
    word = ["security_id", pl.col("key").str.split(" ").list.first().alias("_w")]
    return (
        held.select(*k, "key", "head")
        .unique()
        .join(st, on=k)
        .drop("same")
        .with_columns(
            pl.col("held_from").min().over(word).alias("word_from"),
            pl.col("held_to").max().over(word).alias("word_to"),
        )
        .sort("key", "held_from", "security_id")
    )


def _margins(key: str, x: dict, life: tuple[date, date]) -> tuple[int, int]:
    """Days a name counts before and after its dates (at most: ``_windows`` cuts them where
    another company has the name).

    *Before*. The trials and Drugs@FDA files carry the sponsor's present name on old rows
    (Seagen on Seattle Genetics' trials of 2008), and PatentsView one spelling for all years,
    so a later name leads back to the company, as it always did here. Not when its CIK first
    filed less than ``SHELL_DAYS`` before it took the name: most of these were a blank-cheque
    company, and the name was that of a private company it had yet to merge with (Vertiv, QuantumScape).
    Not for a word too common to be sure of (``PREFIX_AMBIGUOUS``), nor for the name of a
    private company it merged with (``MERGER_NAMES``). A name only the monthly lists have
    counts ``NAME_SLACK_DAYS`` before. A name counts at least from the day the company first
    had one with the same first word (Interactive Intelligence Group, a new holding company's
    name in 2011, from the day of Interactive Intelligence).

    *After*. Subsidiaries go on filing under the old name for decades (Chicago Mercantile
    Exchange Inc. under CME Group, Tyco Electronics under TE Connectivity), so there is no
    limit for a name the company had while it traded, for ``SHORT_NAME_DAYS`` or more. A name
    given up before that counts ``FORMER_NAME_DAYS`` more (The Dial Corp. was Viad's until
    1996, another company after), and one it had for a shorter time only that long again: the
    name of a merger vehicle ("Arrow", four months of Ameritrade's life). A name of two or three
    letters (``short_name``) counts ``SHORT_NAME_DAYS`` more, and not at all once given up before
    the company traded."""
    held = (x["held_to"] - x["held_from"]).days
    age = (x["held_from"] - x["since"]).days if x["since"] else -1  # of the CIK
    if key in PREFIX_AMBIGUOUS or _head(key) in MERGER_NAMES:
        before = 0
    elif age < 0:
        before = NAME_SLACK_DAYS
    else:
        before = 36500 if age >= SHELL_DAYS else 0
    if key not in PREFIX_AMBIGUOUS:
        before = max(before, (x["held_from"] - x["word_from"]).days)
    if held < SHORT_NAME_DAYS and x["held_to"] < life[0]:
        after = 0
    elif held < SHORT_NAME_DAYS and x["held_from"] > life[0]:
        after = held
    elif short_name(key):  # three letters are soon another's
        after = 0 if x["held_to"] < life[0] else SHORT_NAME_DAYS
    elif x["held_to"] < life[0]:
        after = FORMER_NAME_DAYS
    else:
        after = 36500
    return before, after


def _windows(
    held: pl.DataFrame, company: dict[str, str], life: dict[str, tuple[date, date]]
) -> pl.DataFrame:
    """The dates a name counts for each security (``valid_from``, ``valid_to``): while it had
    the name (``held_from``, ``held_to``) and around it (``_margins``), but never on a day
    after another company took the name, nor before that one gave it up, nor outside the
    security's trading life; a name taken after its last session (an acquirer's: Integrated
    Device Technology became Renesas Electronics America) never counts. When a company takes
    over a name (Alcoa Corp. from the old Alcoa, now Howmet), the sources can overlap by some
    weeks: the name is the new owner's from its first day. Two companies with one name for
    longer than ``HANDOVER_DAYS`` both keep it (and ``map_events`` leaves the name unmapped)."""
    rows = []
    day = timedelta(days=1)
    # "Babcock & Wilcox Enterprises" takes over from "Babcock & Wilcox", but one word is not
    # enough to say so
    name = pl.when(pl.col("head").str.contains(" ")).then("head").otherwise("key")
    for _, g in held.group_by(name.alias("name"), maintain_order=True):
        hs = [
            dict(r, co=company.get(r["security_id"], r["security_id"]))
            for r in g.iter_rows(named=True)
            if r["security_id"] in life and r["held_from"] <= life[r["security_id"]][1]
        ]
        for x in hs:  # a delisted company keeps its EDGAR name for ever: not against the next one
            x["held_to"] = min(x["held_to"], life[x["security_id"]][1])
        others = {id(x): [y for y in hs if y["co"] != x["co"]] for x in hs}
        for x in hs:
            x["before"], x["after"] = _margins(x["key"], x, life[x["security_id"]])
            lag = x["held_to"] - timedelta(days=HANDOVER_DAYS)
            starts = [y["held_from"] for y in others[id(x)]
                      if y["held_from"] > x["held_from"] and y["held_from"] >= lag]  # fmt: skip
            x["next"] = min(starts, default=None)
        for x in hs:
            if x["next"] and x["next"] <= x["held_to"]:
                x["held_to"] = x["next"] - day
        for x in hs:
            after = min((OPEN_TO - x["held_to"]).days, x["after"])
            x["hi"] = x["held_to"] + timedelta(days=max(after, 0))
            # the name is another's on the day after: no margin
            if any(y["held_from"] <= x["held_to"] < y["held_to"] for y in others[id(x)]):
                x["hi"] = x["held_to"]
            if x["next"]:
                x["hi"] = min(x["hi"], x["next"] - day)
            x["hi"] = min(x["hi"], life[x["security_id"]][1])
        for x in hs:
            before = min((x["held_from"] - OPEN_FROM).days, x["before"])
            lo = x["held_from"] - timedelta(days=max(before, 0))
            taken = [y["hi"] + day for y in others[id(x)] if y["held_from"] < x["held_from"]]
            lo = min(max([lo, *taken]), x["held_from"])
            lo = max(lo, life[x["security_id"]][0])
            if lo <= x["hi"]:
                near = min(x["word_from"], x["held_from"]), max(x["word_to"], x["held_to"])
                rows.append((x["key"], x["security_id"], lo, x["hi"], x["held_from"],
                             x["held_to"], *near, x["source"]))  # fmt: skip
    return pl.DataFrame(rows, schema=SPAN_SCHEMA, orient="row").sort(
        "key", "security_id", "held_from"
    )


SPAN_SCHEMA = {
    "key": pl.String,
    "security_id": pl.String,
    "valid_from": pl.Date,
    "valid_to": pl.Date,
    "held_from": pl.Date,
    "held_to": pl.Date,
    "word_from": pl.Date,  # first and last day of any name with the same first word
    "word_to": pl.Date,
    "source": pl.String,
}


def _security_names(ids: list[str]) -> tuple[pl.DataFrame, dict[str, list[str]]]:
    """The names of ``ids`` with their dates (``SPAN_SCHEMA``), and the lines of each
    company (``_company_lines``)."""
    held = _stretches(_names_held(ids))
    life = (
        _ticker_spans(ids)
        .group_by("security_id")
        .agg(pl.col("start_date").min().alias("lo"), pl.col("end_date").max().alias("hi"))
    )
    lines = _company_lines(ids, held, life)
    spans = _windows(
        held, {s: x[0] for s, x in lines.items()}, {s: (a, b) for s, a, b in life.iter_rows()}
    )
    return spans, lines


def _company_lines(ids: list[str], held: pl.DataFrame, life: pl.DataFrame) -> dict[str, list[str]]:
    """security_id -> all universe securities of the same company: a shared master CIK
    *and* one company name, today's or one both had while they traded side by side (GOOG and GOOGL, BRK.A
    and BRK.B, the A shares of CBS and the B shares that are Paramount today). The name check
    keeps apart securities that share a CIK only through a reverse merger: Merck & Co. files
    under old Schering-Plough's CIK, but SGP was another company until 2009."""
    sc = pl.read_parquet(ciks.PATH)
    m = sc.filter(pl.col("master") & pl.col("security_id").is_in(ids))
    sm = pl.read_parquet(
        config.DATA_DIR / "clean" / "security_master.parquet", columns=["security_id", "name"]
    )
    names = dict(sm.filter(pl.col("security_id").is_in(ids)).iter_rows())
    both = (
        held.join(life, on="security_id")
        .with_columns(
            pl.max_horizontal("held_from", "lo").alias("a"),
            pl.min_horizontal("held_to", "hi").alias("b"),
        )
        .select("security_id", "key", "a", "b")
    )
    days = pl.min_horizontal("b", "b_o") - pl.max_horizontal("a", "a_o")
    both = both.join(both, on="key", suffix="_o").filter(
        (pl.col("security_id") != pl.col("security_id_o")) & (days > timedelta(days=HANDOVER_DAYS))
    )
    shared = set(both.select("security_id", "security_id_o").iter_rows())
    groups = m.group_by("cik").agg(pl.col("security_id").unique())
    out = {i: [i] for i in ids}
    for _, members in groups.iter_rows():
        for s in members:
            same = [
                t
                for t in members
                if t == s
                or (s, t) in shared
                or ciks.names_match([names.get(s) or ""], [names.get(t) or ""])
            ]
            out[s] = sorted(same)
    return out


def _ticker_spans(ids: list[str]) -> pl.DataFrame:
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    return tm.filter(pl.col("security_id").is_in(ids)).select(
        "ticker", "security_id", "start_date", "end_date"
    )


def _guess_window(x: dict) -> tuple[date, date] | None:
    """The dates a one-word name counts for the rules that guess (*core*, *prefix*,
    *core_prefix*): only while the company has a name that starts with it, and
    ``NAME_SLACK_DAYS`` after. "Tessera Therapeutics" of 2025 is not the Tessera Technologies
    that gave the name up in 2017; "Newmont USA" of 2010 is Newmont Mining's."""
    if not x.get("word_from"):
        return x["valid_from"], x["valid_to"]
    lo = max(x["valid_from"], x["word_from"])
    end = min(x["word_to"], OPEN_TO - timedelta(days=NAME_SLACK_DAYS))
    hi = min(x["valid_to"], end + timedelta(days=NAME_SLACK_DAYS))
    return (lo, hi) if lo <= hi else None


METHOD_RANK = {
    "alias": 0, "exact": 1, "compact": 1, "core": 2, "prefix": 3, "core_prefix": 4, "owner": 5,
}  # fmt: skip
MATCH_SCHEMA = {
    "raw_name": pl.String,
    "security_id": pl.String,
    "company": pl.String,
    "valid_from": pl.Date,
    "valid_to": pl.Date,
    "method": pl.String,
}


class Matcher:
    """Maps raw names to securities over time. Build once (``Matcher.load()``), then
    ``match_names`` a list of raw names and ``map_events`` an events frame.
    ``expand_abbrev = False`` (set before the first match) turns off the ``ABBREVIATIONS``
    rule, for a before/after comparison."""

    expand_abbrev = True

    def __init__(self, spans: pl.DataFrame, tickers: pl.DataFrame, lines: dict[str, list[str]]):
        self.spans = spans
        self.by_key: dict[str, list[tuple[str, date, date]]] = {}
        self.by_core: dict[str, list[tuple[str, date, date]]] = {}
        self.by_compact: dict[str, list[tuple[str, date, date]]] = {}
        # core -> (security, from, to, the generic words its key had after the core)
        self.core_tails: dict[str, list[tuple[str, date, date, tuple[str, ...]]]] = {}
        # one-word key -> its windows for the prefix rule (``_guess_window``)
        self.by_word: dict[str, list[tuple[str, date, date]]] = {}
        # names of two or three letters, for a raw name equal to one (``short_name``)
        self.by_short: dict[str, list[tuple[str, date, date]]] = {}
        # full name -> the dates its company had it: there it beats an alias of its first words
        self.held: dict[str, list[tuple[str, date, date]]] = {}
        self.owners: dict[str, list[tuple[str, date]]] = {}
        for x in spans.iter_rows(named=True):
            key, sid, a, b = x["key"], x["security_id"], x["valid_from"], x["valid_to"]
            if short_name(key):
                self.by_short.setdefault(key, []).append((sid, a, b))
                continue
            self.by_key.setdefault(key, []).append((sid, a, b))
            lo, hi = max(a, x.get("held_from") or a), min(b, x.get("held_to") or b)
            if lo <= hi:
                self.held.setdefault(key, []).append((sid, lo, hi))
            until = min(b, x.get("held_to") or b)
            self.owners.setdefault(key.replace(" ", ""), []).append((sid, until))
            c = core(key)
            near = _guess_window(x)
            if " " not in key and near:
                self.by_word.setdefault(key, []).append((sid, *near))
            lo_hi = near if c and " " not in c else (a, b)
            if c and lo_hi:
                self.by_core.setdefault(c, []).append((sid, *lo_hi))
                tail = tuple(key.split()[len(c.split()) :])
                self.core_tails.setdefault(c, []).append((sid, *lo_hi, tail))
            if len(key.replace(" ", "")) >= 8:  # NU VASIVE = NUVASIVE
                self.by_compact.setdefault(key.replace(" ", ""), []).append((sid, a, b))
        self.tickers = tickers
        self.life = {
            sid: (a, b)
            for sid, a, b in tickers.group_by("security_id")
            .agg(pl.col("start_date").min(), pl.col("end_date").max())
            .iter_rows()
        }
        self.last_day = max((b for _, b in self.life.values()), default=OPEN_TO)
        self.lines = lines
        self.alias_rows = self._resolve_aliases()
        self.raw_rows = {
            raw: self._resolve([(raw, *r) for r in rows]) for raw, rows in RAW_NAMES.items()
        }
        self.alias_keys = sorted({k for k, *_ in self.alias_rows}, key=len, reverse=True)
        self.alias_by_word: dict[str, list[str]] = {}
        for ak in self.alias_keys:
            self.alias_by_word.setdefault(ak.split()[0], []).append(ak)
        self._cache: dict[str, list[tuple[str | None, date, date, str]]] = {}

    @classmethod
    def load(cls, ids: list[str] | None = None) -> Matcher:
        ids = ids or universe_ids()
        spans, lines = _security_names(ids)
        return cls(spans, _ticker_spans(ids), lines)

    def _resolve_aliases(self) -> list[tuple[str, str | None, date, date]]:
        """ALIASES with tickers resolved to universe securities over the alias window."""
        return self._resolve([(norm(key), *row) for key, *row in ALIASES])

    def _resolve(
        self, rows: list[tuple[str, str | None, date | None, date | None]]
    ) -> list[tuple[str, str | None, date, date]]:
        out: list[tuple[str, str | None, date, date]] = []
        lo_all, hi_all = date(1990, 1, 1), date(2100, 1, 1)
        for k, ticker, a, b in rows:
            a, b = a or lo_all, b or hi_all
            if ticker is None:
                out.append((k, None, a, b))
                continue
            segs = self.tickers.filter(
                (pl.col("ticker") == ticker)
                & (pl.col("start_date") <= b)
                & (pl.col("end_date") >= a)
            )
            if segs.is_empty():
                continue  # parent not in our universe then: let the other rules decide
            for sid, s, e in segs.select("security_id", "start_date", "end_date").iter_rows():
                out.append((k, sid, max(a, s), min(b, e)))
        return out

    def _company(self, sid: str) -> str:
        return self.lines.get(sid, [sid])[0]

    @staticmethod
    def _blocked(raw: str) -> bool:
        padded = norm(raw) + " "
        return raw.strip().upper() in NOT_OURS or any(padded.startswith(b + " ") for b in BLOCK)

    def company_names(self) -> dict[str, dict[str, date]]:
        """company (first line) -> every name we know it or its units by, with the first day
        each counts."""
        out: dict[str, dict[str, date]] = {}
        rows = list(self.spans.select("key", "security_id", "valid_from").iter_rows())
        for key, sid, a in rows + [(k, s, a) for k, s, a, _ in self.alias_rows if s]:
            own = out.setdefault(self._company(sid), {})
            own[key] = min(own.get(key, a), a)
        return out

    def outside(self, names: list[str]) -> pl.DataFrame:
        """The names known to be of a company outside the universe, with the dates: aliases to
        nobody, ``BLOCK`` and ``NOT_OURS`` (raw_name, valid_from, valid_to). A name with an
        alias counts as outside on every date: when its alias is over or not yet valid, the
        unit is not its company's (Acclarent before J&J bought it)."""
        rows = []
        for raw in sorted({n for n in names if n}):
            if self._blocked(raw) or any(how == "alias" for *_, how in self.candidates(raw)):
                rows.append((raw, OPEN_FROM, OPEN_TO))
        return pl.DataFrame(
            rows,
            schema={"raw_name": pl.String, "valid_from": pl.Date, "valid_to": pl.Date},
            orient="row",
        )

    def candidates(self, raw: str, min_head: int = 1) -> list[tuple[str | None, date, date, str]]:
        """(security_id or None, valid_from, valid_to, method) for one raw name, every rule
        that fires (``map_events`` keeps the best one valid at the event date). A None
        security marks a known non-universe company (alias to an unlisted parent).
        ``min_head``: the prefix rules use heads of at least this many words."""
        if min_head == 1 and raw in self._cache:
            return self._cache[raw]
        if raw.strip().upper() in self.raw_rows:
            return [(sid, a, b, "alias") for _, sid, a, b in self.raw_rows[raw.strip().upper()]]
        out: list[tuple[str | None, date, date, str]] = []
        k = norm(raw)
        padded = k + " "
        own = self.owners.get(k.replace(" ", ""), [])  # whose full name it is, and until when

        def guesses(xs: list) -> list:
            """The guesses, but not on days before another company, whose full name this is,
            gave it up or stopped trading ("SPIRE GLOBAL" is not a unit of Spire Inc.; "WebMD"
            is WebMD Health's once WebMD Corp. was renamed HLTH)."""
            res = []
            for sid, a, b, *how in xs:
                co = self._company(sid)
                if all(self._company(s) != co for s, _ in own):
                    a = max([a, *(end + timedelta(days=1) for _, end in own)])
                if a <= b:
                    res.append((sid, a, b, *how))
            return res

        alias = ""
        for ak in self.alias_by_word.get(k.split()[0] if k else "", []):  # longest first
            if not padded.startswith(ak + " "):
                continue
            # a one-word alias only takes generic words after it ("COOPER TIRE" is not
            # CooperVision's parent, "WATSON WYATT" not Watson Pharmaceuticals)
            tail = k[len(ak) :].split()
            if " " not in ak and ak not in LOOSE and not all(w in GENERIC for w in tail):
                continue
            rows = [(sid, a, b) for kk, sid, a, b in self.alias_rows if kk == ak]
            if ak != k:  # "COCA COLA CONSOLIDATED" is itself while it has the name, not KO's
                rows = self._minus_held(rows, k)
            out += [(sid, a, b, "alias") for sid, a, b in rows]
            alias = ak
            break
        blocked = self._blocked(raw)
        parent = padded.split(" SUB ")[-1].strip() if " SUB " in padded else ""
        if parent and parent != k and not out:  # FDA style "IVAX SUB TEVA PHARMS"
            out += [(sid, a, b, "alias") for sid, a, b, _ in self.candidates(parent)]
        if k and not blocked and not _FOREIGN.search(raw):
            out += [(sid, a, b, "exact") for sid, a, b in self.by_short.get(k, [])]
        if k and not blocked:
            out += [
                (sid, a, b, "compact") for sid, a, b in self.by_compact.get(k.replace(" ", ""), [])
            ]
            out += [(sid, a, b, "exact") for sid, a, b in self.by_key.get(k, [])]
            if k not in PREFIX_AMBIGUOUS or k in BARE_OK:
                out += guesses([(sid, a, b, "core") for sid, a, b in self.by_core.get(k, [])])
            ws = k.split()
            for n in range(len(ws) - 1, min_head - 1, -1):
                head, tail = " ".join(ws[:n]), ws[n:]
                if not all(w in GENERIC for w in tail):
                    break
                # a too-common single word needs agreeing tails (``PREFIX_AMBIGUOUS``)
                weak = " " not in head and head in PREFIX_AMBIGUOUS
                if not weak:
                    named = self.by_key if " " in head else self.by_word
                    out += guesses([(sid, a, b, "prefix") for sid, a, b in named.get(head, [])])
                out += guesses(
                    [
                        (sid, a, b, "core_prefix")
                        for sid, a, b, st in self.core_tails.get(head, [])
                        if not weak or _tail_agrees(tail, st)
                    ]
                )
        kx = expand(k)
        if self.expand_abbrev and kx != k:
            # FDA abbreviations spelled out ("SAREPTA THERAPS" -> "SAREPTA THERAPEUTICS"): the
            # same rules again on the spelled-out name (``map_events`` keeps the best one), but
            # a prefix rule only with a head that keeps a spelled-out word: as a generic tail
            # it would add guesses ("EDISON THERAPS" is not Edison International)
            first = next(i for i, w in enumerate(k.split()) if w in ABBREVIATIONS)
            out += self.candidates(kx, min_head=first + 1)
        if min_head == 1:
            named = split_owner(raw)
            # an alias that reaches into the phrase knows better ("Varian, a Siemens
            # Healthineers Company" is not the Varian Inc. that Agilent bought)
            if named and not (alias and len(alias.split()) > len(norm(named[0]).split())):
                out += self._head_and_owner(*named)
            self._cache[raw] = out
        return out

    def _minus_held(
        self, rows: list[tuple[str | None, date, date]], key: str
    ) -> list[tuple[str | None, date, date]]:
        """``rows`` without the days on which another company has ``key`` as its full name."""
        day = timedelta(days=1)
        for own, lo, hi in self.held.get(key, []):
            left = []
            for sid, a, b in rows:
                if b < lo or a > hi or (sid and self._company(sid) == self._company(own)):
                    left.append((sid, a, b))
                    continue
                left += [(sid, x, y) for x, y in ((a, lo - day), (hi + day, b)) if x <= y]
            rows = left
        return rows

    def _head_and_owner(self, head: str, owner: str) -> list[tuple[str | None, date, date, str]]:
        """The matches of a name without its owner phrase (``split_owner``). The phrase is of
        today, so the owner counts only after the company's own listing ended (Array BioPharma's
        studies are Pfizer's from the day after its last session); a company that was never
        listed says nothing of when it was bought and stays nobody's."""
        out = list(self.candidates(head))
        ends = [self.life[sid][1] for sid, *_ in out if sid in self.life]
        if owner and ends and max(ends) < self.last_day - timedelta(days=HANDOVER_DAYS):
            start = max(ends) + timedelta(days=1)
            out += [
                (sid, max(a, start), b, "owner")
                for sid, a, b, _ in self.candidates(owner)
                if b >= start
            ]
        return out

    def match_names(self, names: list[str]) -> pl.DataFrame:
        """One row per (raw name, security, window, rule): raw_name, security_id, company
        (first line of the company), valid_from, valid_to, method. Known non-universe
        parents give security_id null."""
        rows = []
        for raw in sorted({n for n in names if n}):
            for sid, a, b, how in self.candidates(raw):
                lines = self.lines.get(sid, [sid]) if sid else [None]
                for line in lines:
                    lo, hi = a, b
                    if line is not None and line != sid and line in self.life:
                        # another line of the company counts only while it trades
                        # (SGP shares Merck's CIK but stopped trading in 2009)
                        lo, hi = max(a, self.life[line][0]), min(b, self.life[line][1])
                        if lo > hi:
                            continue
                    rows.append((raw, line, lines[0] if sid else "_none", lo, hi, how))
        return pl.DataFrame(rows, schema=MATCH_SCHEMA, orient="row")

    def map_events(self, df: pl.DataFrame, name_col: str, date_col: str) -> pl.DataFrame:
        """Join ``df`` to securities on ``name_col``, using the best rule valid at
        ``date_col`` (alias, then exact, core, prefix). If that rule points at two
        companies the row stays unmapped (ambiguous). Adds security_id (null when unmapped),
        map_method and n_lines (securities of the company: rows are repeated per line)."""
        m = self.match_names(df[name_col].drop_nulls().unique().to_list())
        m = m.with_columns(pl.col("method").replace_strict(METHOD_RANK).alias("rank"))
        idx = df.with_row_index("_row")
        j = (
            idx.select("_row", name_col, date_col)
            .join(m, left_on=name_col, right_on="raw_name", how="inner")
            .filter(
                (pl.col(date_col) >= pl.col("valid_from"))
                & (pl.col(date_col) <= pl.col("valid_to"))
            )
        )
        j = j.filter(pl.col("rank") == pl.col("rank").min().over("_row"))
        j = j.filter(pl.col("company").n_unique().over("_row") == 1)
        j = (
            j.filter(pl.col("security_id").is_not_null())
            .select("_row", "security_id", pl.col("method").alias("map_method"))
            # "exact" and "compact" tie in rank and fire together: one row per security
            .sort("_row", "security_id", pl.col("map_method") == "compact")
            .unique(["_row", "security_id"], keep="first", maintain_order=True)
            .with_columns(pl.len().over("_row").cast(pl.Int32).alias("n_lines"))
        )
        return idx.join(j, on="_row", how="left").drop("_row")


HEALTH_SIC = [str(s) for s in (*range(2834, 2837), *range(3841, 3846), 8731)]


def coverage(df: pl.DataFrame, date_col: str = "known", health_only: bool = False) -> pl.DataFrame:
    """Share of universe members (security-years with membership) that have at least one
    row of ``df`` dated in that year: year, members, covered, share. ``health_only``
    restricts members to pharma, biotech and medical-device SIC codes."""
    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "member", "sic_code"],
    ).filter(pl.col("member"))
    if health_only:
        u = u.filter(pl.col("sic_code").is_in(HEALTH_SIC))
    mem = u.select("security_id", pl.col("effective_start").dt.year().alias("year")).unique()
    ev = (
        df.filter(pl.col("security_id").is_not_null())
        .select("security_id", pl.col(date_col).dt.year().alias("year"))
        .unique()
        .with_columns(pl.lit(True).alias("hit"))
    )
    return (
        mem.join(ev, on=["security_id", "year"], how="left")
        .group_by("year")
        .agg(pl.len().alias("members"), pl.col("hit").fill_null(False).sum().alias("covered"))
        .with_columns((pl.col("covered") / pl.col("members")).round(3).alias("share"))
        .sort("year")
    )
