"""Company names of FDA sponsors, trial sponsors and patent assignees -> our securities.

Shared by ``veyra.alt.fda``, ``veyra.alt.trials`` and ``veyra.alt.patents``.

**Names we know a security by.** For every security that was ever a universe member:

- its point-in-time names in the universe table (``name`` and ``pit_name``, by month),
- its ticker-map segment names,
- the EDGAR names of its validated CIKs, current and former (``security_ciks.parquet``).

Each name is valid from the first to the last session of the security (a name never
points at a security outside its trading life), and from when the name was first seen
minus ``NAME_SLACK_DAYS`` for universe names (so "Allergan" means the old Allergan Inc.
until 2015 and Actavis-renamed-Allergan plc after).

**Matching** (``Matcher``). A raw name is normalised (``norm``: ``veyra.sec.ciks.words``
with dots and commas as separators, so legal forms, share classes and state suffixes go),
then every rule below is tried; ``map_events`` keeps, at each event date, the best rule
whose window covers it:

1. *alias*: the curated ``ALIASES`` table (about 400 rows: subsidiaries, former names,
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
   "Merck KGaA" (``BLOCK``) or "Merck Sharp & Dohme" (an alias). A one-word head too common
   to name a company (``PREFIX_AMBIGUOUS``: Summit, Universal, Orion, Rubicon...) matches
   only through ``core_prefix`` with trailing words that agree with the security's own
   ("Eagle Pharms" -> Eagle Pharmaceuticals; "Summit Medical" is not Summit Therapeutics).
5. *abbreviations*: Drugs@FDA abbreviates sponsor words ("SAREPTA THERAPS INC", "ACADIA
   PHARMS INC"); the rules above run again on the name with ``ABBREVIATIONS`` spelled out
   (a prefix rule only with a head that keeps a spelled-out word). Added 2026-12-18: 77
   more material approvals mapped in 2008-2023.

A security name is used only if ``distinctive`` (4+ letters and two words, or one word
outside the stop-lists), so "General" or "First" match nothing. If the best rule points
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
from veyra.alt.names import AMBIGUOUS
from veyra.alt.names import session_on_or_after as session_on_or_after  # re-export
from veyra.qa import nyse_calendar
from veyra.sec import ciks

log = logging.getLogger(__name__)

USER_AGENT = "Veyra-research/0.1"
RAW_ALT = config.RAW_DIR / "alt"
CLEAN_ALT = config.DATA_DIR / "clean" / "alt"

NAME_SLACK_DAYS = 400  # a universe name is valid from this long before first seen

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
    ("BIOHAVEN", "PFE", D(2022, 10, 3), None),
    ("UPJOHN", "PFE", None, D(2020, 11, 16)),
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
    ("HILL ROM", "HRC", None, D(2021, 12, 12)),
    ("HILL ROM", "BAX", D(2021, 12, 13), None),
    ("EDWARDS LIFESCIENCES", "EW", None, None),
    ("INTUITIVE SURGICAL", "ISRG", None, None),
    ("GE HEALTHCARE", "GE", None, D(2023, 1, 3)),
    ("GE HEALTHCARE", "GEHC", D(2023, 1, 4), None),
    ("GE MEDICAL SYSTEMS", "GE", None, D(2023, 1, 3)),
    ("GE MEDICAL SYSTEMS", "GEHC", D(2023, 1, 4), None),
    ("SIEMENS", None, None, None),
    ("PHILIPS", None, None, None),
    ("DENTSPLY", "XRAY", None, None),
    ("SIRONA", "XRAY", D(2016, 2, 29), None),
    ("HOLOGIC", "HOLX", None, None),
    ("CYTYC", "HOLX", D(2007, 10, 22), None),
    ("VARIAN", "VAR", None, D(2021, 4, 14)),
    ("ST JUDE", "STJ", None, D(2017, 1, 3)),
    ("ST JUDE", "ABT", D(2017, 1, 4), None),
    ("ALCON", None, None, D(2019, 4, 8)),
    ("ALCON", "ALC", D(2019, 4, 9), None),
    ("VALEANT", "VRX", None, None),
    ("BAUSCH HEALTH", "VRX", None, None),  # Valeant renamed, same company
    ("BAUSCH LOMB", "BOL", None, D(2007, 10, 26)),
    ("BAUSCH LOMB", None, D(2007, 10, 27), D(2013, 8, 4)),
    ("BAUSCH LOMB", "VRX", D(2013, 8, 5), None),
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
    ("ASTRAZENECA", None, None, None),
    ("MEDIMMUNE", "MEDI", None, D(2007, 6, 18)),
    ("MEDIMMUNE", None, D(2007, 6, 19), None),
    ("ALEXION", "ALXN", None, D(2021, 7, 20)),
    ("ALEXION", None, D(2021, 7, 21), None),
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
    ("ALLERGAN", "AGN", None, D(2020, 5, 7)),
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
    ("MODERNA", "MRNA", None, None),
    ("MODERNATX", "MRNA", None, None),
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
    ("UNILEVER", None, None, None),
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
    ("SBC KNOWLEDGE VENTURES", "T", None, None),
    ("BELLSOUTH INTELLECTUAL PROPERTY", "BLS", None, D(2006, 12, 28)),
    ("BELLSOUTH INTELLECTUAL PROPERTY", "T", D(2006, 12, 29), None),
    ("FORD GLOBAL TECHNOLOGIES", "F", None, None),
    ("GM GLOBAL TECHNOLOGY OPERATIONS", "GM", D(2010, 11, 18), None),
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
    ("KONINKLIJKE PHILIPS", None, None, None),
    ("TELEFONAKTIEBOLAGET LM ERICSSON", None, None, None),
    ("BASF", None, None, None),
    ("SIEMENS HEALTHCARE", None, None, None),
    ("3M INNOVATIVE PROPERTIES", "MMM", None, None),
    ("BROADCOM", "BRCM", None, D(2016, 1, 31)),
    ("VERIZON", "VZ", None, None),
    ("CELLCO PARTNERSHIP", "VZ", None, None),
    ("EXXONMOBIL", "XOM", None, None),
    ("EXXON MOBIL", "XOM", None, None),
    ("SPRINT", "S", None, D(2020, 3, 31)),
    ("SEMICONDUCTOR COMPONENTS INDUSTRIES", "ON", None, None),
    ("DISNEY ENTERPRISES", "DIS", None, None),
    ("WELLS FARGO", "WFC", None, None),
    ("CAPITAL ONE", "COF", None, None),
    ("JPMORGAN CHASE", "JPM", None, None),
    ("AMERICAN EXPRESS", "AXP", None, None),
    ("ALLSTATE", "ALL", None, None),
    ("PPG INDUSTRIES", "PPG", None, None),
    ("CA INC", "CA", None, D(2018, 11, 4)),
    ("COMCAST", "CMCSA", None, None),
    ("DELL PRODUCTS", "DELL", None, None),
    ("DELL", "DELL", None, None),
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
    ("CONOPCO", None, None, None),
    ("NXP", None, None, None),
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
]

# names that must never match by rule (only through an alias)
# one-word aliases that take any words after them ("Medtronic Cardiac Rhythm", "Teva
# Branded Pharmaceutical Products"); other one-word aliases take only generic words
_LOOSE = """JANSSEN MEDTRONIC PFIZER WYETH GENENTECH CELGENE ABBVIE AMGEN GILEAD BIOGEN REGENERON
    LILLY ALLERGAN MEDIMMUNE GENZYME NOVARTIS ASTRAZENECA GLAXOSMITHKLINE SANOFI BAYER ROCHE
    TAKEDA ASTELLAS OTSUKA EISAI BOEHRINGER ALCON SHIRE IPSEN LUNDBECK DAIICHI NESTLE TEVA
    STRYKER ZIMMER BAXTER ABBOTT HOSPIRA COVIDIEN ETHICON DEPUY CENTOCOR IMCLONE MYLAN
    SAMSUNG SIEMENS PHILIPS NOVO SERONO ORGANON VALEANT ACTAVIS VERIZON EXXONMOBIL COMCAST SPRINT VISTAKON CORDIS BARD
    HOWMEDICA BIOMET SYNTHES MEDOS DEPUY ROCHE"""
LOOSE = frozenset(_LOOSE.split())

BLOCK = frozenset(
    {"MERCK KGAA", "EMD", "MERCK SERONO", "MERCK SANTE", "MERCK SA", "MERCK GMBH", "SCHERING AG",
     # unrelated firms whose name starts with a security's (reviewed 2026-12-17)
     "WATERS MEDICAL",
     # Merck KGaA's patent and life-science units; Technicolor's licensing arm (2026-12-17)
     "MERCK PATENT", "MERCK BIOSCIENCES", "THOMSON LICENSING"}
)  # fmt: skip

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
# Clinical Research and Horizon Global go through ``ALIASES``).
_PREFIX_AMBIGUOUS = """RUBICON NATCO MAGENTA CELADON TOWER BUCKEYE MUELLER
    ASTEC PROGRESSIVE SAGE NOBLE VECTOR CAMERON TITAN RELIANCE INTERFACE ESCO ICON HORIZON"""
PREFIX_AMBIGUOUS = AMBIGUOUS | frozenset(_PREFIX_AMBIGUOUS.split())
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
    s = re.sub(r"\bL L C\b", "LLC", s)
    s = re.sub(r"\b(AKTIENGESELLSCHAFT|GMBH|B V|S A|S P A|K K|S A S|A S|A G)\b", " ", s)
    return " ".join(ciks.words(s))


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


def core(key: str) -> str:
    """The name without trailing generic words ("CISCO SYSTEMS" -> "CISCO"), or "" if
    what is left is not distinctive."""
    ws = key.split()
    while len(ws) > 1 and ws[-1] in GENERIC:
        ws.pop()
    c = " ".join(ws)
    return c if c != key and distinctive(c) and len(ws) >= 1 and _single_ok(ws) else ""


def _single_ok(ws: list[str]) -> bool:
    return len(ws) >= 2 or (ws[0] not in ciks.STOPWORDS and len(ws[0]) >= 4)


def universe_ids() -> list[str]:
    u = pl.read_parquet(config.universe_path(), columns=["security_id", "member"])
    return sorted(u.filter(pl.col("member"))["security_id"].unique().to_list())


def _security_names(ids: list[str]) -> pl.DataFrame:
    """(key, security_id, valid_from, valid_to, source) for every name of ``ids``."""
    u = pl.read_parquet(
        config.universe_path(),
        columns=["security_id", "effective_start", "effective_end", "name", "pit_name"],
    ).filter(pl.col("security_id").is_in(ids))
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet").filter(
        pl.col("security_id").is_in(ids)
    )
    life = tm.group_by("security_id").agg(
        pl.col("start_date").min().alias("lo"), pl.col("end_date").max().alias("hi")
    )
    uni = (
        pl.concat(
            [
                u.select("security_id", "effective_start", "effective_end", pl.col(c).alias("n"))
                for c in ("name", "pit_name")
            ]
        )
        .drop_nulls("n")
        .group_by("security_id", "n")
        .agg(pl.col("effective_start").min().alias("a"), pl.col("effective_end").max().alias("b"))
        .with_columns(
            (pl.col("a") - timedelta(days=NAME_SLACK_DAYS)).alias("a"),
            (pl.col("b") + timedelta(days=NAME_SLACK_DAYS)).alias("b"),
            pl.lit("universe").alias("source"),
        )
    )
    seg = tm.drop_nulls("name").select(
        "security_id",
        pl.col("name").alias("n"),
        pl.col("start_date").alias("a"),
        pl.col("end_date").alias("b"),
        pl.lit("ticker_map").alias("source"),
    )
    sc = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet").filter(
        pl.col("security_id").is_in(ids)
    )
    edgar = (
        sc.explode("names")
        .drop_nulls("names")
        .select(
            "security_id",
            pl.col("names").alias("n"),
            # a predecessor CIK's names hold only around its months; the master's always
            pl.when(pl.col("master"))
            .then(pl.lit(None, pl.Date))
            .otherwise(pl.col("first") - timedelta(days=ciks.BEFORE_DAYS))
            .alias("a"),
            pl.when(pl.col("master"))
            .then(pl.lit(None, pl.Date))
            .otherwise(pl.col("last") + timedelta(days=ciks.AFTER_DAYS))
            .alias("b"),
            pl.lit("edgar").alias("source"),
        )
    )
    allx = pl.concat([uni, seg, edgar], how="vertical_relaxed").join(life, on="security_id")
    allx = allx.with_columns(
        pl.max_horizontal(pl.col("a").fill_null(pl.col("lo")), pl.col("lo")).alias("valid_from"),
        pl.min_horizontal(pl.col("b").fill_null(pl.col("hi")), pl.col("hi")).alias("valid_to"),
    )
    keys = {n: norm(n) for n in allx["n"].unique().to_list()}
    allx = allx.with_columns(pl.col("n").replace_strict(keys, return_dtype=pl.String).alias("key"))
    return (
        allx.filter(pl.col("key").map_elements(distinctive, return_dtype=pl.Boolean))
        .group_by("key", "security_id")
        .agg(
            pl.col("valid_from").min(),
            pl.col("valid_to").max(),
            pl.col("source").unique().sort().str.join("+"),
        )
        .filter(pl.col("valid_from") <= pl.col("valid_to"))
    )


def _company_lines(ids: list[str]) -> dict[str, list[str]]:
    """security_id -> all universe securities of the same company: a shared master CIK
    *and* the same company name (GOOG and GOOGL, BRK.A and BRK.B). The name check keeps
    apart securities that share a CIK only through a reverse merger: Merck & Co. files
    under old Schering-Plough's CIK, but SGP was another company until 2009."""
    sc = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet")
    m = sc.filter(pl.col("master") & pl.col("security_id").is_in(ids))
    sm = pl.read_parquet(
        config.DATA_DIR / "clean" / "security_master.parquet", columns=["security_id", "name"]
    )
    names = dict(sm.filter(pl.col("security_id").is_in(ids)).iter_rows())
    groups = m.group_by("cik").agg(pl.col("security_id"))
    out = {i: [i] for i in ids}
    for _, members in groups.iter_rows():
        for s in members:
            same = [
                t
                for t in members
                if t == s or ciks.names_match([names.get(s) or ""], [names.get(t) or ""])
            ]
            out[s] = sorted(same)
    return out


def _ticker_spans(ids: list[str]) -> pl.DataFrame:
    tm = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    return tm.filter(pl.col("security_id").is_in(ids)).select(
        "ticker", "security_id", "start_date", "end_date"
    )


METHOD_RANK = {"alias": 0, "exact": 1, "compact": 1, "core": 2, "prefix": 3, "core_prefix": 4}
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
        for key, sid, a, b in spans.select(
            "key", "security_id", "valid_from", "valid_to"
        ).iter_rows():
            self.by_key.setdefault(key, []).append((sid, a, b))
            c = core(key)
            if c:
                self.by_core.setdefault(c, []).append((sid, a, b))
                tail = tuple(key.split()[len(c.split()) :])
                self.core_tails.setdefault(c, []).append((sid, a, b, tail))
            if len(key.replace(" ", "")) >= 8:  # NU VASIVE = NUVASIVE
                self.by_compact.setdefault(key.replace(" ", ""), []).append((sid, a, b))
        self.tickers = tickers
        self.life = {
            sid: (a, b)
            for sid, a, b in tickers.group_by("security_id")
            .agg(pl.col("start_date").min(), pl.col("end_date").max())
            .iter_rows()
        }
        self.lines = lines
        self.alias_rows = self._resolve_aliases()
        self.alias_keys = sorted({k for k, *_ in self.alias_rows}, key=len, reverse=True)
        self.alias_by_word: dict[str, list[str]] = {}
        for ak in self.alias_keys:
            self.alias_by_word.setdefault(ak.split()[0], []).append(ak)
        self._cache: dict[str, list[tuple[str | None, date, date, str]]] = {}

    @classmethod
    def load(cls, ids: list[str] | None = None) -> Matcher:
        ids = ids or universe_ids()
        return cls(_security_names(ids), _ticker_spans(ids), _company_lines(ids))

    def _resolve_aliases(self) -> list[tuple[str, str | None, date, date]]:
        """ALIASES with tickers resolved to universe securities over the alias window."""
        out: list[tuple[str, str | None, date, date]] = []
        lo_all, hi_all = date(1990, 1, 1), date(2100, 1, 1)
        for key, ticker, a, b in ALIASES:
            a, b = a or lo_all, b or hi_all
            k = norm(key)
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

    def candidates(self, raw: str, min_head: int = 1) -> list[tuple[str | None, date, date, str]]:
        """(security_id or None, valid_from, valid_to, method) for one raw name, every rule
        that fires (``map_events`` keeps the best one valid at the event date). A None
        security marks a known non-universe company (alias to an unlisted parent).
        ``min_head``: the prefix rules use heads of at least this many words."""
        if min_head == 1 and raw in self._cache:
            return self._cache[raw]
        out: list[tuple[str | None, date, date, str]] = []
        k = norm(raw)
        padded = k + " "
        for ak in self.alias_by_word.get(k.split()[0] if k else "", []):  # longest first
            if not padded.startswith(ak + " "):
                continue
            # a one-word alias only takes generic words after it ("COOPER TIRE" is not
            # CooperVision's parent, "WATSON WYATT" not Watson Pharmaceuticals)
            tail = k[len(ak) :].split()
            if " " not in ak and ak not in LOOSE and not all(w in GENERIC for w in tail):
                continue
            out += [(sid, a, b, "alias") for kk, sid, a, b in self.alias_rows if kk == ak]
            break
        blocked = any(padded.startswith(bk + " ") for bk in BLOCK)
        parent = padded.split(" SUB ")[-1].strip() if " SUB " in padded else ""
        if parent and parent != k and not out:  # FDA style "IVAX SUB TEVA PHARMS"
            out += [(sid, a, b, "alias") for sid, a, b, _ in self.candidates(parent)]
        if k and not blocked:
            out += [
                (sid, a, b, "compact") for sid, a, b in self.by_compact.get(k.replace(" ", ""), [])
            ]
            out += [(sid, a, b, "exact") for sid, a, b in self.by_key.get(k, [])]
            out += [(sid, a, b, "core") for sid, a, b in self.by_core.get(k, [])]
            ws = k.split()
            for n in range(len(ws) - 1, min_head - 1, -1):
                head, tail = " ".join(ws[:n]), ws[n:]
                if not all(w in GENERIC for w in tail):
                    break
                # a too-common single word needs agreeing tails (``PREFIX_AMBIGUOUS``)
                weak = " " not in head and head in PREFIX_AMBIGUOUS
                if head in self.by_key and not weak:
                    out += [(sid, a, b, "prefix") for sid, a, b in self.by_key[head]]
                if head in self.by_core:
                    out += [
                        (sid, a, b, "core_prefix")
                        for sid, a, b, st in self.core_tails[head]
                        if not weak or _tail_agrees(tail, st)
                    ]
        kx = expand(k)
        if self.expand_abbrev and kx != k:
            # FDA abbreviations spelled out ("SAREPTA THERAPS" -> "SAREPTA THERAPEUTICS"): the
            # same rules again on the spelled-out name (``map_events`` keeps the best one), but
            # a prefix rule only with a head that keeps a spelled-out word: as a generic tail
            # it would add guesses ("EDISON THERAPS" is not Edison International)
            first = next(i for i, w in enumerate(k.split()) if w in ABBREVIATIONS)
            out += self.candidates(kx, min_head=first + 1)
        if min_head == 1:
            self._cache[raw] = out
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
