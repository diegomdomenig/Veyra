"""Investor attention from English Wikipedia: daily page views per security.

Run ``uv run python -m veyra.alt.wikipedia all`` (or one step: ``map``, ``dumps``,
``redirects``, ``rest``, ``build``; ``edits`` is optional). Each step is resumable and skips
work already on disk.

**Why dumps, not the API.** Wikimedia throttles clients whose User-Agent carries no contact
details (we send the generic ``Veyra-research/0.1 (research)`` on purpose) to roughly 15-30
requests a minute per IP across the Action API and the REST pageviews API (HTTP 429 with
Retry-After 20-60 s, measured 2026-12-11), far too few for one request per title. So the
views come from the monthly "pageview complete" dumps (dumps.wikimedia.org, no account,
at most 3 connections per IP), and the APIs are used only for small jobs (page ids and
redirects, ~60 requests; the history of a few hundred redirects; recent days).

**Steps.**

1. ``map``: every security ever in the universe is matched to Wikidata items, then
   to the items' English articles. Candidates come from
   - the SEC CIK (P5531) against our validated CIK history (``sec/security_ciks``), over the
     months that CIK was the security's;
   - ISIN (P946) built from the 13F CUSIP map (``status == ok``), over its report periods;
   - the ticker (P249) on a US exchange (a qualifier of P414 "stock exchange", or the
     reverse), over our ticker segment cut to the statement's start/end dates;
   - for members left without any, an offline name match against every Wikidata company
     (listed, CIK, ISIN, ticker, LEI, or typed public company) with an English article.
   Each candidate passes a name check against our names dated within its window (label,
   aliases, official names, article title): identifiers need a loose match (score >= 0.5:
   EDGAR spellings such as "DOLLAR THRIFTY AUTOMTV GRP"), tickers, which get reused, a close
   score or a word-prefix name ("Sonoco Products" / "Sonoco"), name-only matches equal names
   after removing legal words. Where candidates overlap, a close name wins, then CIK > ISIN >
   ticker > name. One article can serve several securities (share classes, relistings) and a
   security can change article (Google -> Alphabet in 2015-10 through the CIK change), so
   the map has validity dates. Page ids and redirects come from the MediaWiki API.
2. ``dumps``: daily views per title from the monthly files
   ``other/pageview_complete/monthly/YYYY/YYYY-MM/pageviews-YYYYMM-user.bz2`` (daily totals
   per wiki, title and access method; 2012-01 to 2015-04 repackage the legacy pagecounts-ez
   counts, later months the current pageview definition, agent type user). A file is a
   single 2.5-5 GB bzip2 stream sorted by wiki and title; English Wikipedia is one run of
   about a third of it. Its start is found by binary search with small range requests (bzip2
   blocks begin with a 48-bit magic at any bit offset), only that run is downloaded to a
   temporary file, and only the blocks whose first titles bracket one of our titles are
   decompressed (bisection over blocks); the file is then deleted. Lines split across two
   blocks are rebuilt. Titles are matched after percent-decoding, so ``AT%26T`` counts for
   ``AT&T``. Wikimedia never published the monthly files for 2013-10 and 2014-12 (on no
   host or mirror); those months are built from the 28-31 daily files
   (``other/pageview_complete/YYYY/YYYY-MM/pageviews-YYYYMMDD-user.bz2``) the same way.
3. ``redirects``: views are recorded per requested title, and requests to a redirect are
   counted under the redirect, so an article's attention is its title plus its redirects.
   A redirect whose traffic was article-like in some month (>= 1,000 views and >= 10% of the
   current title's) is either a former title of the article (moved) or a separate article
   later turned into a redirect (a merged company). Its history (MediaWiki API) decides: a
   redirect page whose every revision is a redirect to the article counts over all dates; one
   with earlier article content counts from the day after it became a redirect.
4. ``rest``: days after the last monthly dump from the REST API (``per-article``, agent
   ``user``, all access), slowly.
5. ``build``: the clean tables below. ``edits`` (optional, slow: whole revision histories
   through the throttled API) adds daily edit counts and the article's own title history.

**Clean tables** (``data/clean/alt/wikipedia/``):

- ``article_map.parquet``: security_id, qid, page_id, title (current), valid_from, valid_to,
  how (cik / isin / ticker / name), name_score, wd_name, our_name.
- ``titles.parquet``: page_id, title, role (article / redirect), valid_from, valid_to, basis.
- ``article_views.parquet``: page_id, date, source, views, views_desktop, views_article,
  views_redirects, titles (``|``-joined titles with views that day).
- ``pageviews.parquet``: security_id, date, page_id, title_set, views, views_desktop
  (desktop site only: the one series defined the same way before and after 2015; null on
  days filled from the REST API), views_article, views_redirects, source (``pagecounts``
  before 2015-05, ``pageviews`` after), known, known_lag2.
- ``edits.parquet`` (only after ``edits``): security_id, page_id, date, edits, editors,
  anon_edits, reverts, bytes_added, bytes_removed, known.

**Point in time.** Views for UTC day d are complete at 00:00 UTC on d+1 (19:00 or 20:00 New
York time on d). Wikimedia posts the day's file at about 03:00 UTC on d+1 on most days (see
``PUBLICATION_NOTE``), so ``known`` for day d is the first NYSE session on or after d+1
(``KNOWN_LAG_DAYS``). About one day in thirty is posted a day late, so ``known_lag2`` (the
first session on or after d+2) is given for a robustness check. The dump values are the
same numbers the API serves (one pipeline). Before 2015-05 the counts were built later from
the legacy hourly pagecounts files, which were posted within about an hour of each hour in
real time, so the same rule is used. The map and redirect rules use hindsight (Wikidata and
page histories as of the download), like the 13F CUSIP map; the views and their dates do
not.

**Caveats.**

- Two definitions. Before 2015-05 the counts are legacy pagecounts: every request to the
  desktop site, spiders and bots included (no mobile rows at all). From 2015-05 the ``user``
  agent type of the current definition over desktop, mobile web and app; from 2020 automated
  traffic is also removed. At the switch desktop views fall by about a third (spiders out)
  while mobile adds back roughly as much. ``views_desktop`` is the closer like-for-like
  series; either way use within-security changes (abnormal views against a trailing window),
  not levels across 2015-05.
- The legacy counts carry bot bursts: "Amazon.com" drew 2.3 million views in 2014-03
  (daily peak 319,000 against a usual 12,000). Use robust measures (log, median windows,
  winsorising).
- The legacy files also shift in level for everyone at once. The median security's views
  run about 2x their 2014-06 level from late 2014-07 to 2014-11 and in 2015-01, and 1.5x in
  2015-04, while 2014-12 and 2015-02/03 are near 1x. This is in Wikimedia's files
  themselves (a monthly file equals the daily file on 2014-09-15). Dividing by the day's
  cross-sectional total or median removes it.
- No data exist for 2013-10-23/24 and 2014-12-03/04/24/25/31 (no file on any host); those
  days are absent, not zero.
- A security can change article (Google -> Alphabet in 2015-10), which shifts its level;
  restart trailing windows when ``page_id`` changes.
- Titles with fewer than 5 views in a month may be missing from the 2012-2015 files.
- Company articles often double as brand or product articles (Google, Facebook, Ford), so
  views measure attention to the name, not only to the stock.
- A former title that is no longer a redirect to the article (reused for another page) is
  only found by the optional ``edits`` step; without it its pre-move views are missing.
"""

from __future__ import annotations

import argparse
import bz2
import gzip
import hashlib
import json
import logging
import mmap
import os
import random
import re
import sys
import threading
import time
import unicodedata
from bisect import bisect_left
from collections import defaultdict
from collections.abc import Iterable
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote, unquote

import httpx
import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.atomic import write_bytes_atomic, write_json_gz
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

RAW = config.RAW_DIR / "alt" / "wikipedia"
CLEAN = config.DATA_DIR / "clean" / "alt" / "wikipedia"
UNIVERSE = config.universe_path()
TICKER_MAP = config.DATA_DIR / "clean" / "ticker_map.parquet"
SECURITY_MASTER = config.DATA_DIR / "clean" / "security_master.parquet"
SECURITY_CIKS = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
CUSIP_MAP = config.DATA_DIR / "clean" / "sec" / "cusip_map.parquet"

# Generic on purpose: no name or email (Wikimedia's policy asks for a contact; we send none).
USER_AGENT = "Veyra-research/0.1 (research)"
SPARQL_URL = "https://query.wikidata.org/sparql"
ENWIKI_API = "https://en.wikipedia.org/w/api.php"
REST_URL = (
    "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/"
    "all-access/user/{title}/daily/{start}/{end}"
)
DUMP_HOSTS = [
    "https://dumps.wikimedia.org",
    "https://dumps.wikimedia.your.org",  # mirrors, byte-identical (checked 2026-12-11)
    "https://mirror.accum.se/mirror/wikimedia.org",
]
DUMP_URL = "{host}/other/pageview_complete/monthly/{y}/{y}-{m:02d}/pageviews-{y}{m:02d}-user.bz2"
DAILY_URL = "{host}/other/pageview_complete/{y}/{y}-{m:02d}/pageviews-{y}{m:02d}{d:02d}-user.bz2"

REST_START = date(2015, 7, 1)
# First day of the current pageview definition in the dumps (checked: 2015-04 has desktop rows
# only, 2015-05 desktop, mobile-web and mobile-app; the desktop total falls about a third).
DEFINITION_START = date(2015, 5, 1)
DUMP_START = date(2012, 1, 1)  # first monthly file (daily files start 2011-12-01)
WIKI_CODES = {"en.wikipedia", "en.m.wikipedia"}

# Day d's views are usable from the first session on or after d + KNOWN_LAG_DAYS (known);
# ``known_lag2`` uses d + 2 for a robustness check. Evidence: PUBLICATION_NOTE.
KNOWN_LAG_DAYS = 1
CONSERVATIVE_LAG_DAYS = 2
PUBLISHED_AFTER_DAYS = 14  # a daily file still missing after this will not come
PUBLICATION_NOTE = (
    "Measured 2026-12-11. A UTC day d ends at 19:00/20:00 New York time on d; a decision at "
    "15:30 New York on d+1 is 19:30/20:30 UTC on d+1. (1) Daily dump files "
    "(pageview_complete/YYYY/YYYY-MM/, listing times on dumps.wikimedia.org) for 2026-11-01 "
    "to 2026-12-10: 39 of 40 posted on d+1, 35 of them between 02:51 and 03:25 UTC and the "
    "rest by 14:39 UTC; 2026-11-07 was posted on d+2 at 12:12 UTC. Mirrors trail the main "
    "server by hours. (2) The REST per-article API from 01:14 to 06:22 UTC on 2026-12-11 "
    "still ended at 2026-12-09 although the 2026-12-10 dump was posted at 03:08 UTC, so the "
    "API trails the dumps; the 'top' endpoint had 2026-12-10 by 03:11 UTC. (3) Before "
    "2015-05 the counts come from the hourly pagecounts files, posted within about an hour "
    "of each hour in real time. So d+1 holds on about 97% of days; the miss was a one-day "
    "processing delay."
)

API_RPS = 0.4  # MediaWiki / REST API requests per second (see api_http)
US_EXCHANGE_WORDS = ("nyse", "nasdaq", "new york stock exchange", "american stock exchange")
PRIORITY = {"cik": 4, "isin": 3, "ticker": 2, "name": 1}
MIN_SCORE = {"cik": 0.5, "isin": 0.5, "ticker": 0.6, "name": 0.95}
FAR = date(2099, 12, 31)


# --------------------------------------------------------------------------- HTTP


class Http:
    """Thread-safe GET client: generic User-Agent, a global request rate, retries on network
    errors, 429 and 5xx (honouring Retry-After). ``get`` returns None for 404."""

    def __init__(
        self,
        max_rps: float = 10.0,
        timeout: float = 120.0,
        max_retries: int = 6,
        transport: httpx.BaseTransport | None = None,
    ):
        self._http = httpx.Client(
            headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"},
            timeout=timeout,
            limits=httpx.Limits(max_connections=10, max_keepalive_connections=10),
            transport=transport,
            follow_redirects=True,
        )
        self.max_retries = max_retries
        self._interval = 1.0 / max_rps
        self._lock = threading.Lock()
        self._next = 0.0

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> Http:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _gate(self) -> None:
        with self._lock:
            now = time.monotonic()
            wait = self._next - now
            self._next = max(now, self._next) + self._interval
        if wait > 0:
            time.sleep(wait)

    def get(
        self, url: str, params: dict | None = None, headers: dict | None = None
    ) -> httpx.Response | None:
        attempt = 0
        while True:
            self._gate()
            try:
                resp = self._http.get(url, params=params, headers=headers)
            except (httpx.TransportError, httpx.TimeoutException) as e:
                if attempt >= self.max_retries:
                    raise
                self._sleep(attempt, type(e).__name__, url)
                attempt += 1
                continue
            if resp.status_code in (200, 206):
                return resp
            if resp.status_code == 404:
                return None
            if resp.status_code in (429, 500, 502, 503, 504) and attempt < self.max_retries:
                ra = resp.headers.get("retry-after", "")
                self._sleep(attempt, f"HTTP {resp.status_code}", url, ra)
                attempt += 1
                continue
            raise RuntimeError(f"HTTP {resp.status_code} for {url}: {resp.text[:300]}")

    def get_json(self, url: str, params: dict | None = None) -> dict | None:
        resp = self.get(url, params=params)
        return None if resp is None else resp.json()

    @staticmethod
    def _sleep(attempt: int, why: str, url: str, retry_after: str = "") -> None:
        delay = min(120.0, 2.0 ** (attempt + 1)) * (0.5 + random.random())
        if retry_after.isdigit():
            delay = max(delay, float(retry_after))
        log.warning("retrying in %.1fs (%s): %s", delay, why, url[:200])
        time.sleep(delay)


def api_http() -> Http:
    """Client for the MediaWiki Action and REST APIs. Wikimedia throttles clients whose
    User-Agent has no contact details to a few requests a minute per IP (429 with
    Retry-After 20-60s, measured 2026-12-11), so these calls go one at a time, slowly."""
    return Http(max_rps=API_RPS, max_retries=30)


def read_json_gz(path: Path) -> object:
    with gzip.open(path, "rb") as fh:
        return json.loads(fh.read())


# --------------------------------------------------------------------------- titles


def norm_title(t: str) -> str:
    """Canonical page title as the pageview data key it: underscores, first letter upper,
    percent-escapes decoded, no fragment."""
    t = unquote(t).split("#", 1)[0].strip().replace(" ", "_")
    while "__" in t:
        t = t.replace("__", "_")
    t = t.strip("_")
    return t[:1].upper() + t[1:] if t else t


def rest_title(t: str) -> str:
    return quote(norm_title(t), safe="")


# --------------------------------------------------------------------------- names

_SUFFIXES = {
    "inc",
    "incorporated",
    "corp",
    "corporation",
    "co",
    "company",
    "companies",
    "cos",
    "ltd",
    "limited",
    "plc",
    "llc",
    "lp",
    "llp",
    "holdings",
    "holding",
    "hldgs",
    "group",
    "grp",
    "the",
    "sa",
    "nv",
    "ag",
    "se",
    "ab",
    "asa",
    "spa",
    "bv",
    "de",
    "del",
    "new",
    "com",
    "common",
    "stock",
    "class",
    "cl",
    "shares",
    "ordinary",
    "intl",
    "international",
    "trust",
    "bancorp",
    "bancorporation",
    "financial",
    "fin",
    "finl",
    "services",
    "svcs",
    "technologies",
    "technology",
    "tech",
    "systems",
    "sys",
    "industries",
    "inds",
    "enterprises",
    "partners",
    "brands",
    "worldwide",
    "global",
    "usa",
    "us",
    "america",
    "american",
    "na",
    "n",
    "a",
    "b",
}
# Words kept for matching but expanded from EDGAR-style abbreviations first.
_ABBREV = {
    "intl": "international",
    "mfg": "manufacturing",
    "natl": "national",
    "amer": "american",
    "pharm": "pharmaceuticals",
    "pharma": "pharmaceuticals",
    "pharmaceutical": "pharmaceuticals",
    "labs": "laboratories",
    "lab": "laboratories",
    "comm": "communications",
    "communication": "communications",
    "svcs": "services",
    "sys": "systems",
    "tech": "technologies",
    "hldgs": "holdings",
    "grp": "group",
    "inds": "industries",
    "ent": "entertainment",
    "corp": "corporation",
    "cos": "companies",
    "bk": "bank",
    "mgmt": "management",
    "res": "resources",
    "petro": "petroleum",
    "elec": "electric",
    "chem": "chemical",
    "ins": "insurance",
    "invt": "investment",
    "mtrs": "motors",
    "sci": "sciences",
    "hlth": "health",
    "hlthcare": "healthcare",
    "med": "medical",
    "prods": "products",
    "prod": "products",
    "&": "and",
}
_LEGAL = {
    "inc",
    "incorporated",
    "corporation",
    "co",
    "company",
    "ltd",
    "limited",
    "plc",
    "llc",
    "lp",
    "the",
    "sa",
    "nv",
    "ag",
    "se",
    "de",
    "del",
    "new",
    "class",
    "cl",
    "a",
    "b",
    "com",
    "common",
    "stock",
}
_PAREN = re.compile(r"\s*\((?:company|corporation|business|retailer|bank|airline)[^)]*\)")


@lru_cache(maxsize=200_000)
def name_tokens(name: str) -> tuple[str, ...]:
    """Lower-case word tokens with accents, punctuation and abbreviations normalised."""
    s = unicodedata.normalize("NFKD", name or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = _PAREN.sub(" ", s.replace("_", " "))
    s = s.replace("&", " and ").replace("'", "").replace(".com", "com")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return tuple(_ABBREV.get(w, w) for w in s.split())


@lru_cache(maxsize=200_000)
def core_tokens(name: str) -> tuple[str, ...]:
    toks = name_tokens(name)
    core = tuple(w for w in toks if w not in _SUFFIXES and w != "and")
    return core or tuple(w for w in toks if w != "the")


@lru_cache(maxsize=1_000_000)
def name_score(a: str, b: str) -> float:
    """Similarity of two company names in [0, 1]: 1 for equal cores; high when one core
    contains the other and they share the first word, or for an acronym; else Jaccard."""
    ta, tb = core_tokens(a), core_tokens(b)
    if not ta or not tb:
        return 0.0
    if ta == tb or "".join(ta) == "".join(tb):
        return 1.0
    sa, sb = set(ta), set(tb)
    if ta[0] == tb[0] and (sa <= sb or sb <= sa):
        return 0.9 if min(len(sa), len(sb)) >= 2 else 0.75
    for x, yname in ((ta, b), (tb, a)):
        full = [w for w in name_tokens(yname) if w not in _LEGAL]
        if len(x) == 1 and len(x[0]) >= 2 and len(full) >= 2:
            initials = "".join(w[0] for w in full if w not in ("and", "of", "the"))
            if x[0] == initials or x[0] == "".join(w[0] for w in full):
                return 0.85
    if ta[0] == tb[0]:
        return max(0.6, len(sa & sb) / len(sa | sb))
    return len(sa & sb) / len(sa | sb)


def strict_key(name: str) -> str:
    """Name tokens without legal words only (Inc, Corp, Ltd, the, class...): the key for
    name-only matching, where generic words such as Industries or Group must agree."""
    return " ".join(w for w in name_tokens(name) if w not in _LEGAL and w != "and")


def prefix_match(a: str, b: str) -> bool:
    """One strict name is a word prefix of the other (Sonoco Products / Sonoco), and the
    shorter is not a single generic word."""
    ta, tb = strict_key(a).split(), strict_key(b).split()
    if not ta or not tb:
        return False
    short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    if len(short) == 1 and short[0] in _SUFFIXES:
        return False
    return long_[: len(short)] == short


def name_ok(how: str, score: float, ours: list[str], theirs: list[str]) -> bool:
    """Name check by evidence: an identifier match needs MIN_SCORE; a ticker match (tickers
    are reused) a close score or a word-prefix name; a name-only match equal strict keys."""
    if how == "name":
        keys = {strict_key(t) for t in theirs}
        return any(strict_key(o) in keys for o in ours if strict_key(o))
    if how == "ticker":
        return score >= 0.9 or any(prefix_match(o, t) for o in ours for t in theirs)
    return score >= MIN_SCORE[how]


def best_name_score(ours: Iterable[str], theirs: Iterable[str]) -> tuple[float, str, str]:
    best = (0.0, "", "")
    theirs = [t for t in theirs if t]
    for a in ours:
        if not a:
            continue
        for b in theirs:
            s = name_score(a, b)
            if s > best[0]:
                best = (s, a, b)
    return best


# --------------------------------------------------------------------------- identity


def universe_ids() -> pl.DataFrame:
    """security_id, member_from, member_to for every security ever a member."""
    u = pl.read_parquet(
        UNIVERSE, columns=["security_id", "member", "effective_start", "effective_end"]
    )
    return (
        u.filter(pl.col("member"))
        .group_by("security_id")
        .agg(member_from=pl.col("effective_start").min(), member_to=pl.col("effective_end").max())
        .sort("security_id")
    )


def our_names(ids: list[str]) -> pl.DataFrame:
    """Dated names of each security: security_id, name, start, end (null = undated)."""
    frames = []
    tm = pl.read_parquet(TICKER_MAP, columns=["security_id", "name", "start_date", "end_date"])
    frames.append(tm.rename({"start_date": "start", "end_date": "end"}))
    sc = pl.read_parquet(SECURITY_CIKS).explode("names")
    frames.append(sc.select("security_id", name="names", start="first", end="last"))
    u = pl.read_parquet(
        UNIVERSE, columns=["security_id", "name", "pit_name", "effective_start", "effective_end"]
    )
    for c in ("name", "pit_name"):
        frames.append(u.select("security_id", name=c, start="effective_start", end="effective_end"))
    sm = pl.read_parquet(
        SECURITY_MASTER, columns=["security_id", "name", "first_date", "last_date"]
    )
    frames.append(sm.select("security_id", "name", start="first_date", end="last_date"))
    out = (
        pl.concat(
            [
                f.with_columns(pl.col("start").cast(pl.Date), pl.col("end").cast(pl.Date))
                for f in frames
            ]
        )
        .filter(pl.col("security_id").is_in(ids) & pl.col("name").is_not_null())
        .group_by("security_id", "name")
        .agg(pl.col("start").min(), pl.col("end").max())
    )
    return out.sort("security_id", "start")


def security_spans() -> pl.DataFrame:
    return pl.read_parquet(SECURITY_MASTER, columns=["security_id", "first_date", "last_date"])


def cusip_isins(cusip: str) -> list[str]:
    """US and CA ISINs for a 9-character CUSIP."""
    out = []
    for cc in ("US", "CA"):
        body = cc + cusip
        digits = "".join(str(int(c, 36)) for c in body)
        total = 0
        for i, ch in enumerate(reversed(digits)):
            d = int(ch)
            if i % 2 == 0:
                d *= 2
                d = d // 10 + d % 10
            total += d
        out.append(body + str((10 - total % 10) % 10))
    return out


# --------------------------------------------------------------------------- Wikidata


def sparql(http: Http, query: str, tries: int = 4) -> list[dict[str, str]]:
    """Rows of a WDQS query. A query that hits the 60 s limit can come back as truncated
    JSON with status 200: retried, then an error."""
    for attempt in range(tries):
        resp = http.get(
            SPARQL_URL,
            params={"query": query},
            headers={"Accept": "application/sparql-results+json"},
        )
        if resp is None:
            return []
        try:
            bindings = resp.json()["results"]["bindings"]
        except (json.JSONDecodeError, KeyError) as e:
            log.warning("WDQS returned an incomplete result (%s), attempt %d", e, attempt + 1)
            time.sleep(10 * (attempt + 1))
            continue
        return [{k: v["value"] for k, v in b.items()} for b in bindings]
    raise RuntimeError("WDQS query failed repeatedly: " + query[:200])


def _qid(uri: str) -> str:
    return uri.rsplit("/", 1)[-1]


def _wd_date(v: str | None) -> date | None:
    if not v:
        return None
    m = re.match(r"^\+?(-?\d{4})-(\d\d)-(\d\d)", v)
    if not m or m.group(1).startswith("-"):
        return None
    y, mo, d = int(m.group(1)), max(1, int(m.group(2))), max(1, int(m.group(3)))
    try:
        return date(y, mo, d)
    except ValueError:
        return None


Q_CIK = """SELECT ?item ?cik ?rank WHERE { ?item p:P5531 ?s . ?s ps:P5531 ?cik ;
 wikibase:rank ?rank . }"""
Q_TICKER_A = """SELECT ?item ?ticker ?ex ?exLabel ?start ?end WHERE {
 ?item p:P414 ?s . ?s ps:P414 ?ex ; pq:P249 ?ticker .
 OPTIONAL { ?s pq:P580 ?start } OPTIONAL { ?s pq:P582 ?end }
 ?ex rdfs:label ?exLabel . FILTER(lang(?exLabel) = "en") }"""
Q_TICKER_B = """SELECT ?item ?ticker ?ex ?exLabel ?start ?end WHERE {
 ?item p:P249 ?s . ?s ps:P249 ?ticker ; pq:P414 ?ex .
 OPTIONAL { ?s pq:P580 ?start } OPTIONAL { ?s pq:P582 ?end }
 ?ex rdfs:label ?exLabel . FILTER(lang(?exLabel) = "en") }"""
Q_ISIN = """SELECT ?item ?isin WHERE { VALUES ?isin { %s } ?item wdt:P946 ?isin . }"""
Q_OFFICIAL = """SELECT ?item ?name ?start ?end WHERE { VALUES ?item { %s }
 ?item p:P1448 ?s . ?s ps:P1448 ?name . OPTIONAL { ?s pq:P580 ?start }
 OPTIONAL { ?s pq:P582 ?end } }"""


def _cached(path: Path, fetch, refresh: bool = False):
    if path.exists() and not refresh:
        return read_json_gz(path)
    obj = fetch()
    write_json_gz(path, obj)
    return obj


def fetch_wikidata(http: Http, isins: list[str], refresh: bool = False) -> dict:
    d = RAW / "wikidata"
    cik = _cached(d / "cik.json.gz", lambda: sparql(http, Q_CIK), refresh)
    ta = _cached(d / "ticker_a.json.gz", lambda: sparql(http, Q_TICKER_A), refresh)
    tb = _cached(d / "ticker_b.json.gz", lambda: sparql(http, Q_TICKER_B), refresh)

    def isin_fetch():
        rows = []
        for i in range(0, len(isins), 300):
            vals = " ".join(f'"{x}"' for x in isins[i : i + 300])
            rows += sparql(http, Q_ISIN % vals)
        return rows

    isin = _cached(d / "isin.json.gz", isin_fetch, refresh)
    return {"cik": cik, "ticker": ta + tb, "isin": isin}


def fetch_official_names(http: Http, qids: list[str], refresh: bool = False) -> list[dict]:
    path = RAW / "wikidata" / "official_names.json.gz"

    def fetch():
        rows = []
        qs = sorted(set(qids))
        for i in range(0, len(qs), 200):
            rows += sparql(http, Q_OFFICIAL % " ".join(f"wd:{q}" for q in qs[i : i + 200]))
        return rows

    return _cached(path, fetch, refresh)


# --------------------------------------------------------------------------- candidates


@dataclass
class Cand:
    security_id: str
    qid: str
    how: str
    start: date
    end: date


def _clip(a: date, b: date, lo: date | None, hi: date | None) -> tuple[date, date] | None:
    s = max(a, lo) if lo else a
    e = min(b, hi) if hi else b
    return (s, e) if s <= e else None


def candidates(wd: dict, ids: list[str]) -> list[Cand]:
    """Identifier matches (security, item, window), before the name check."""
    idset = set(ids)
    spans = {r[0]: (r[1], r[2]) for r in security_spans().iter_rows()}
    out: list[Cand] = []

    # CIK: the window is when that CIK was the security's (monthly snapshot evidence),
    # stretched to the security's first/last bar at the ends of its CIK history.
    sc = pl.read_parquet(SECURITY_CIKS).filter(pl.col("security_id").is_in(ids))
    by_cik: dict[str, list[str]] = defaultdict(list)
    for r in wd["cik"]:
        if r.get("rank", "").endswith("DeprecatedRank"):
            continue
        by_cik[r["cik"].strip().zfill(10)].append(_qid(r["item"]))
    for sid, g in sc.sort("first").group_by("security_id", maintain_order=True):
        rows = g.sort("first").to_dicts()
        lo, hi = spans.get(sid[0], (rows[0]["first"], rows[-1]["last"]))
        for i, r in enumerate(rows):
            s = lo if i == 0 else r["first"].replace(day=1)
            e = hi if i == len(rows) - 1 else r["last"]
            for q in by_cik.get(r["cik"], []):
                out.append(Cand(sid[0], q, "cik", s, e))

    # ISIN from the 13F CUSIP map.
    cm = pl.read_parquet(CUSIP_MAP).filter(
        (pl.col("status") == "ok") & pl.col("security_id").is_in(ids)
    )
    isin_items: dict[str, list[str]] = defaultdict(list)
    for r in wd["isin"]:
        isin_items[r["isin"]].append(_qid(r["item"]))
    for r in cm.iter_rows(named=True):
        for isin in cusip_isins(r["cusip"]):
            for q in isin_items.get(isin, []):
                lo, hi = spans.get(r["security_id"], (r["from_period"], r["to_period"]))
                s = max(lo, r["from_period"] - timedelta(days=92))
                e = min(hi, r["to_period"] + timedelta(days=92))
                out.append(Cand(r["security_id"], q, "isin", s, e))

    # Ticker on a US exchange.
    tick: dict[str, list[tuple[str, date | None, date | None]]] = defaultdict(list)
    for r in wd["ticker"]:
        ex = r.get("exLabel", "").lower()
        if not any(w in ex for w in US_EXCHANGE_WORDS):
            continue
        t = r["ticker"].strip().upper().replace("-", ".").replace("/", ".")
        tick[t].append((_qid(r["item"]), _wd_date(r.get("start")), _wd_date(r.get("end"))))
    tm = pl.read_parquet(TICKER_MAP, columns=["security_id", "ticker", "start_date", "end_date"])
    for r in tm.filter(pl.col("security_id").is_in(ids)).iter_rows(named=True):
        for q, s0, e0 in tick.get(r["ticker"].upper(), []):
            w = _clip(r["start_date"], r["end_date"], s0, e0)
            if w:
                out.append(Cand(r["security_id"], q, "ticker", *w))
    return [c for c in out if c.security_id in idset]


def wd_names(ent: dict, official: list[dict]) -> list[str]:
    names = [ent.get("label"), ent.get("enwiki"), *ent.get("aliases", [])]
    names += [o["name"] for o in official]
    return [n for n in names if n]


def validate(
    cands: list[Cand],
    ents: dict[str, dict],
    official: dict[str, list[dict]],
    names: pl.DataFrame,
) -> pl.DataFrame:
    """Name check of each candidate against our names dated within its window."""
    by_sec: dict[str, list[tuple[str, date | None, date | None]]] = defaultdict(list)
    for r in names.iter_rows():
        by_sec[r[0]].append((r[1], r[2], r[3]))
    rows = []
    for c in cands:
        ent = ents.get(c.qid) or {}
        if "merged_into" in ent:
            ent = ents.get(ent["merged_into"]) or {}
            qid = (ents[c.qid] or {}).get("merged_into", c.qid)
        else:
            qid = c.qid
        if not ent.get("enwiki"):
            continue
        ours = [
            n
            for n, s, e in by_sec.get(c.security_id, [])
            if (s is None or s <= c.end) and (e is None or e >= c.start)
        ]
        if not ours:
            ours = [n for n, _, _ in by_sec.get(c.security_id, [])]
        theirs = wd_names(ent, official.get(qid, []))
        sc, a, b = best_name_score(ours, theirs)
        rows.append(
            {
                "security_id": c.security_id,
                "qid": qid,
                "enwiki": ent["enwiki"],
                "how": c.how,
                "start": c.start,
                "end": c.end,
                "name_score": sc,
                "our_name": a,
                "wd_name": b,
                "ok": name_ok(c.how, sc, ours, theirs),
            }
        )
    schema = {
        "security_id": pl.String,
        "qid": pl.String,
        "enwiki": pl.String,
        "how": pl.String,
        "start": pl.Date,
        "end": pl.Date,
        "name_score": pl.Float64,
        "our_name": pl.String,
        "wd_name": pl.String,
        "ok": pl.Boolean,
    }
    return pl.DataFrame(rows, schema=schema)


def resolve(valid: pl.DataFrame) -> pl.DataFrame:
    """One article per security and day: candidates claim their windows in order (a close
    name match, score >= 0.9, first; then CIK > ISIN > ticker > name search; then score); a
    later one only fills days no earlier one covers."""
    out = []
    v = valid.filter(pl.col("ok")).with_columns(
        prio=pl.col("how").replace_strict(PRIORITY, return_dtype=pl.Int8),
        tier=(pl.col("name_score") >= 0.9).cast(pl.Int8),
    )
    for _, g in v.group_by("security_id"):
        taken: list[tuple[date, date]] = []
        order = g.sort(
            ["tier", "prio", "name_score", "start"], descending=[True, True, True, False]
        )
        for r in order.drop("tier").iter_rows(named=True):
            for s, e in _subtract((r["start"], r["end"]), taken):
                out.append({**r, "valid_from": s, "valid_to": e})
                taken.append((s, e))
    if not out:
        return v.head(0)
    df = pl.DataFrame(out).drop("prio", "ok", "start", "end").sort("security_id", "valid_from")
    # Merge touching windows of the same article and method.
    return _merge_windows(df, ["security_id", "qid", "enwiki", "how"])


def _subtract(w: tuple[date, date], taken: list[tuple[date, date]]) -> list[tuple[date, date]]:
    parts = [w]
    for ts, te in taken:
        nxt = []
        for s, e in parts:
            if te < s or ts > e:
                nxt.append((s, e))
                continue
            if s < ts:
                nxt.append((s, ts - timedelta(days=1)))
            if e > te:
                nxt.append((te + timedelta(days=1), e))
        parts = nxt
    return parts


def _merge_windows(df: pl.DataFrame, keys: list[str]) -> pl.DataFrame:
    df = df.sort([*keys, "valid_from"])
    rows: list[dict] = []
    for r in df.iter_rows(named=True):
        if (
            rows
            and all(rows[-1][k] == r[k] for k in keys)
            and r["valid_from"] <= rows[-1]["valid_to"] + timedelta(days=1)
        ):
            rows[-1]["valid_to"] = max(rows[-1]["valid_to"], r["valid_to"])
            rows[-1]["name_score"] = max(rows[-1]["name_score"], r["name_score"])
            continue
        rows.append(dict(r))
    return pl.DataFrame(rows, schema=df.schema).sort("security_id", "valid_from")


Q_ENTITIES = """SELECT ?item ?label ?alias ?title WHERE { VALUES ?item { %s }
 OPTIONAL { ?item rdfs:label ?label . FILTER(lang(?label) = "en") }
 OPTIONAL { ?item skos:altLabel ?alias . FILTER(lang(?alias) = "en") }
 OPTIONAL { ?a schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> ;
 schema:name ?title . } }"""


def wd_entities(http: Http, qids: list[str], refresh: bool = False) -> dict[str, dict]:
    """Label, aliases and enwiki sitelink of items (WDQS, 200 items a query), cached in one
    file. WDQS is used rather than the Wikidata API, which throttles generic clients hard."""
    path = RAW / "wikidata" / "entities.json.gz"
    have: dict[str, dict] = read_json_gz(path) if path.exists() and not refresh else {}
    todo = sorted({q for q in qids if q not in have})
    for i in range(0, len(todo), 200):
        batch = todo[i : i + 200]
        got: dict[str, dict] = {q: {"label": None, "aliases": [], "enwiki": None} for q in batch}
        for r in sparql(http, Q_ENTITIES % " ".join(f"wd:{q}" for q in batch)):
            e = got.setdefault(_qid(r["item"]), {"label": None, "aliases": [], "enwiki": None})
            e["label"] = e["label"] or r.get("label")
            e["enwiki"] = e["enwiki"] or r.get("title")
            if r.get("alias") and r["alias"] not in e["aliases"]:
                e["aliases"].append(r["alias"])
        have.update(got)
        if (i // 200) % 10 == 9:
            write_json_gz(path, have)
    write_json_gz(path, have)
    return have


Q_COMPANIES = """SELECT DISTINCT ?item ?title WHERE {
 { %s }
 ?a schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?title . }"""
COMPANY_PATTERNS = [f"?item wdt:{p} ?x ." for p in ("P414", "P5531", "P946", "P249", "P1278")]
COMPANY_PATTERNS.append("?item wdt:P31 wd:Q891723 .")  # instance of: public company


def company_articles(http: Http, refresh: bool = False) -> dict[str, str]:
    """{qid: enwiki title} of every item with a company identifier (exchange listing, CIK,
    ISIN, ticker, LEI) or typed public company, and an English article: the pool for name matching. (Revenue and
    employee-count statements would add more, but those queries exceed WDQS's time limit.)"""
    path = RAW / "wikidata" / "companies.json.gz"

    def fetch():
        out: dict[str, str] = {}
        for pattern in COMPANY_PATTERNS:
            for r in sparql(http, Q_COMPANIES % pattern):
                out[_qid(r["item"])] = r["title"]
        return out

    return _cached(path, fetch, refresh)


def name_search(
    http: Http, todo: pl.DataFrame, names: pl.DataFrame, refresh: bool = False
) -> list[Cand]:
    """Offline name match for members still without an article: our names against the
    titles and labels of company items with an English article. Only exact matches of the
    name core (legal and generic words removed) are kept, over the whole security span;
    ``_restrict_to_matching_names`` then cuts the window to the dated names that match."""
    comp = company_articles(http, refresh)
    ents = wd_entities(http, list(comp), refresh)
    index: dict[str, set[str]] = defaultdict(set)
    for q, t in comp.items():
        e = ents.get(q) or {}
        for n in (t, e.get("label"), *e.get("aliases", [])):
            if n:
                key = strict_key(n)
                if key:
                    index[key].add(q)
    spans = {r[0]: (r[1], r[2]) for r in security_spans().iter_rows()}
    want = set(todo["security_id"])
    out = []
    seen = set()
    for sid, n, _, _ in names.filter(pl.col("security_id").is_in(list(want))).iter_rows():
        for q in index.get(strict_key(n), ()):
            if (sid, q) not in seen:
                seen.add((sid, q))
                lo, hi = spans[sid]
                out.append(Cand(sid, q, "name", lo, hi))
    return out


def build_map(http: Http, refresh: bool = False) -> pl.DataFrame:
    """Steps: identifiers -> candidates -> name check -> resolve -> name search for the rest."""
    ids_df = universe_ids()
    ids = ids_df["security_id"].to_list()
    names = our_names(ids)
    cm = pl.read_parquet(CUSIP_MAP).filter(
        (pl.col("status") == "ok") & pl.col("security_id").is_in(ids)
    )
    isins = sorted({i for c in cm["cusip"].unique() for i in cusip_isins(c)})
    wd = fetch_wikidata(http, isins, refresh)
    cands = candidates(wd, ids)
    log.info("identifier candidates: %d", len(cands))
    ents = wd_entities(http, [c.qid for c in cands], refresh)
    off = fetch_official_names(http, sorted({c.qid for c in cands}), refresh)
    official: dict[str, list[dict]] = defaultdict(list)
    for r in off:
        official[_qid(r["item"])].append(r)
    valid = validate(cands, ents, official, names)
    resolved = resolve(valid)

    # Members whose membership is not covered at all by an identifier match.
    covered = set(resolved["security_id"])
    todo = ids_df.filter(~pl.col("security_id").is_in(list(covered)))
    log.info("name search for %d members without an identifier match", todo.height)
    ncands = name_search(http, todo, names, refresh)
    ents = wd_entities(http, [c.qid for c in ncands], refresh)
    # Name matches are valid only over the dated names that match.
    nvalid = validate(ncands, ents, {}, names)
    if nvalid.height:
        nvalid = _restrict_to_matching_names(nvalid, ents, names)
    allv = pl.concat([valid, nvalid])
    write_parquet_atomic(allv, CLEAN / "map_candidates.parquet")
    return resolve(allv)


def _restrict_to_matching_names(
    nvalid: pl.DataFrame, ents: dict[str, dict], names: pl.DataFrame
) -> pl.DataFrame:
    rows = []
    nm = names.group_by("security_id").agg(pl.struct("name", "start", "end").alias("n"))
    by_sec = {r[0]: r[1] for r in nm.iter_rows()}
    for r in nvalid.filter(pl.col("ok")).iter_rows(named=True):
        ent = ents.get(r["qid"]) or {}
        theirs = wd_names(ent, [])
        good = [
            x
            for x in by_sec.get(r["security_id"], [])
            if x["start"] is not None and strict_key(x["name"]) in {strict_key(t) for t in theirs}
        ]
        if not good:
            continue
        s = max(r["start"], min(x["start"] for x in good))
        e = min(r["end"], max(x["end"] or FAR for x in good))
        if s <= e:
            rows.append({**r, "start": s, "end": e})
    return pl.DataFrame(rows, schema=nvalid.schema) if rows else nvalid.head(0)


# --------------------------------------------------------------------------- MediaWiki


def page_info(http: Http, titles: list[str]) -> dict[str, dict]:
    """Current page id, title and redirects (main namespace) of articles, keyed by the title
    asked for. Titles that are themselves redirects are resolved."""
    out: dict[str, dict] = {}
    for i in range(0, len(titles), 50):
        batch = titles[i : i + 50]
        params = {
            "action": "query",
            "format": "json",
            "formatversion": 2,
            "redirects": 1,
            "prop": "info|redirects",
            "rdprop": "pageid|title",
            "rdnamespace": 0,
            "rdlimit": "max",
            "titles": "|".join(batch),
        }
        pages: dict[int, dict] = {}
        alias: dict[str, str] = {t: t for t in batch}
        while True:
            js = http.get_json(ENWIKI_API, params) or {}
            q = js.get("query", {})
            for n in q.get("normalized", []):
                for k, v in alias.items():
                    if v == n["from"]:
                        alias[k] = n["to"]
            for r in q.get("redirects", []):
                for k, v in alias.items():
                    if v == r["from"]:
                        alias[k] = r["to"]
            for p in q.get("pages", []):
                if p.get("missing") or "pageid" not in p:
                    continue
                cur = pages.setdefault(
                    p["pageid"], {"page_id": p["pageid"], "title": p["title"], "redirects": []}
                )
                cur["redirects"] += [r["title"] for r in p.get("redirects", [])]
            if "continue" not in js:
                break
            params = {**params, **js["continue"]}
        by_title = {p["title"]: p for p in pages.values()}
        for k, v in alias.items():
            if v in by_title:
                out[k] = by_title[v]
    return out


REV_PROPS = "ids|timestamp|user|size|comment|flags|tags"


def revisions(http: Http, page_id: int) -> list[dict]:
    """Every revision of a page, oldest first (id, parent, timestamp, user, anon, size,
    minor, comment, tags)."""
    params = {
        "action": "query",
        "format": "json",
        "formatversion": 2,
        "prop": "revisions",
        "pageids": page_id,
        "rvprop": REV_PROPS,
        "rvlimit": "max",
        "rvdir": "newer",
    }
    revs: list[dict] = []
    while True:
        js = http.get_json(ENWIKI_API, params) or {}
        for p in js.get("query", {}).get("pages", []):
            revs += p.get("revisions", [])
        if "continue" not in js:
            return revs
        params = {**params, **js["continue"]}


_MOVE = [
    re.compile(r"moved page \[\[([^\]|]+)\]\] to \[\[([^\]|]+)\]\]"),
    re.compile(r"moved \[\[([^\]|]+)\]\] to \[\[([^\]|]+)\]\]"),
    re.compile(r"\[\[([^\]|]+)\]\] moved to \[\[([^\]|]+)\]\]"),
]


def parse_move(comment: str) -> tuple[str, str] | None:
    for rx in _MOVE:
        m = rx.search(comment or "")
        if m:
            return norm_title(m.group(1)), norm_title(m.group(2))
    return None


def title_history(current: str, revs: list[dict]) -> list[tuple[str, date, date]]:
    """(title, from, to) intervals of an article's own title, from the move null revisions
    (a revision whose size equals its parent's and whose comment records a move). Walked from
    the current title backwards; a move whose target is not the title at that point is
    ignored and logged."""
    moves = []
    prev_size = None
    for r in revs:
        mv = parse_move(r.get("comment", ""))
        if mv and (prev_size is None or r.get("size") == prev_size):
            moves.append((datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")), *mv))
        prev_size = r.get("size", prev_size)
    cur = norm_title(current)
    out = []
    end = FAR
    for ts, a, b in sorted(moves, reverse=True):
        if b != cur:
            log.debug("move %s -> %s does not end at %s", a, b, cur)
            continue
        d = ts.date()
        out.append((cur, d, end))
        end = d - timedelta(days=1)
        cur = a
    first = (
        datetime.fromisoformat(revs[0]["timestamp"].replace("Z", "+00:00")).date()
        if revs
        else date(2001, 1, 1)
    )
    out.append((cur, min(first, end), end))
    # A move on day d: views that day are split between titles; give the day to both.
    return [(t, s, e) for t, s, e in sorted(out, key=lambda x: x[1])]


_REDIRECT = re.compile(r"^\s*#\s*redirect\s*:?\s*\[\[([^\]|]+)", re.I)


def redirect_since(http: Http, title: str, targets: set[str]) -> dict:
    """Since when ``title`` has been a redirect to one of ``targets`` (normalised titles):
    the oldest revision of the latest unbroken run of such redirect revisions."""
    params = {
        "action": "query",
        "format": "json",
        "formatversion": 2,
        "prop": "revisions",
        "titles": title,
        "rvprop": "ids|timestamp|size|content",
        "rvslots": "main",
        "rvlimit": 20,
    }
    since = None
    created = None
    n = 0
    while True:
        js = http.get_json(ENWIKI_API, params) or {}
        pages = js.get("query", {}).get("pages", [])
        if not pages or pages[0].get("missing"):
            return {"title": title, "since": None, "status": "missing"}
        for r in pages[0].get("revisions", []):
            n += 1
            text = ((r.get("slots") or {}).get("main") or {}).get("content", "")
            m = _REDIRECT.match(text or "")
            if m and norm_title(m.group(1)) in targets:
                since = r["timestamp"]
                continue
            return {"title": title, "since": since, "status": "since" if since else "other", "n": n}
        if "continue" not in js:
            created = since
            return {"title": title, "since": created, "status": "always", "n": n}
        params = {**params, **js["continue"]}


def fetch_pages(http: Http, titles: list[str], workers: int = 6) -> pl.DataFrame:
    """Page info for the mapped articles (cached) and each article's revision history
    (one gz JSON per page id under raw/alt/wikipedia/revisions/)."""
    info_path = RAW / "pages" / "info.json.gz"
    info: dict[str, dict] = read_json_gz(info_path) if info_path.exists() else {}
    todo = [t for t in titles if t not in info]
    if todo:
        info.update(page_info(http, todo))
        write_json_gz(info_path, info)
    pids = sorted({p["page_id"] for p in info.values()})
    rev_dir = RAW / "revisions"
    todo_p = [p for p in pids if not (rev_dir / f"{p}.json.gz").exists()]
    log.info("revision histories: %d to fetch of %d", len(todo_p), len(pids))

    def one(pid: int) -> int:
        revs = revisions(http, pid)
        write_json_gz(rev_dir / f"{pid}.json.gz", revs)
        return len(revs)

    done = 0
    with ThreadPoolExecutor(workers) as ex:
        futs = {ex.submit(one, p): p for p in todo_p}
        for f in as_completed(futs):
            f.result()
            done += 1
            if done % 100 == 0:
                log.info("revisions: %d/%d", done, len(todo_p))
    rows = [
        {"asked": k, "page_id": v["page_id"], "title": v["title"], "redirects": v["redirects"]}
        for k, v in info.items()
    ]
    return pl.DataFrame(
        rows,
        schema={
            "asked": pl.String,
            "page_id": pl.Int64,
            "title": pl.String,
            "redirects": pl.List(pl.String),
        },
    )


# --------------------------------------------------------------------------- REST


def rest_views(http: Http, title: str, start: date, end: date) -> list[tuple[str, int]]:
    url = REST_URL.format(title=rest_title(title), start=f"{start:%Y%m%d}00", end=f"{end:%Y%m%d}00")
    js = http.get_json(url)
    if not js:
        return []
    return [(it["timestamp"][:8], int(it["views"])) for it in js.get("items", [])]


def fetch_rest(
    http: Http,
    page_titles: dict[int, list[str]],
    end: date,
    workers: int = 8,
    refresh: bool = False,
) -> None:
    """Daily views from 2015-07-01 to ``end`` for every title of each article; one gz JSON
    per page id ({title: [[yyyymmdd, views], ...]}). A page is refetched only if its file is
    missing, its title list grew, or ``refresh``."""
    d = RAW / "rest"
    jobs = []
    for pid, titles in page_titles.items():
        path = d / f"{pid}.json.gz"
        if path.exists() and not refresh:
            have = read_json_gz(path)
            if set(have.get("views", {})) >= set(titles) and have.get("end") >= f"{end:%Y%m%d}":
                continue
        jobs.append((pid, titles, path))
    log.info("REST: %d pages to fetch", len(jobs))

    def one(job) -> None:
        pid, titles, path = job
        views = {t: rest_views(http, t, REST_START, end) for t in titles}
        write_json_gz(
            path,
            {
                "page_id": pid,
                "end": f"{end:%Y%m%d}",
                "views": views,
                "fetched": datetime.now(UTC).isoformat(),
            },
        )

    with ThreadPoolExecutor(workers) as ex:
        for i, f in enumerate(as_completed([ex.submit(one, j) for j in jobs])):
            f.result()
            if i % 200 == 199:
                log.info("REST: %d/%d pages", i + 1, len(jobs))


# --------------------------------------------------------------------------- dumps

BZ_MAGIC = 0x314159265359
_MAGIC_MID = [((BZ_MAGIC << (8 - k)).to_bytes(7, "big")[1:6], k) for k in range(8)]


def find_blocks(buf: bytes) -> list[int]:
    """Bit offsets in ``buf`` where a bzip2 block header (48-bit magic) starts."""
    out = set()
    for mid, k in _MAGIC_MID:
        i = buf.find(mid)
        while i >= 0:
            bit = (i - 1) * 8 + k
            j = bit // 8
            if bit >= 0 and j + 8 <= len(buf):
                v = (int.from_bytes(buf[j : j + 8], "big") >> (16 - bit % 8)) & ((1 << 48) - 1)
                if v == BZ_MAGIC:
                    out.add(bit)
            i = buf.find(mid, i + 1)
    return sorted(out)


class BitShifter:
    """Re-aligns a byte stream that starts ``k`` bits into its first byte."""

    def __init__(self, k: int):
        self.k = k
        self.carry: bytes = b""

    def feed(self, chunk: bytes) -> bytes:
        if self.k == 0:
            return chunk
        buf = self.carry + chunk
        if len(buf) < 2:
            self.carry = buf
            return b""
        a = np.frombuffer(buf, dtype=np.uint8).astype(np.uint16)
        out = (((a[:-1] << self.k) | (a[1:] >> (8 - self.k))) & 0xFF).astype(np.uint8)
        self.carry = buf[-1:]
        return out.tobytes()


def block_decompressor(first: bytes, bit: int) -> tuple[bz2.BZ2Decompressor, BitShifter, bytes]:
    """A decompressor primed to read a raw bzip2 stream from bit ``bit`` of ``first`` on."""
    sh = BitShifter(bit % 8)
    data = b"BZh9" + sh.feed(first[bit // 8 :])
    return bz2.BZ2Decompressor(), sh, data


def first_wiki_after(buf: bytes, bit: int) -> str | None:
    """Wiki code of the first whole line of the block starting at ``bit``."""
    dec, _, data = block_decompressor(buf, bit)
    try:
        out = dec.decompress(data, max_length=400_000)
    except (OSError, EOFError):
        return None
    lines = out.split(b"\n")
    if len(lines) < 3:
        return None
    return lines[1].split(b" ", 1)[0].decode("utf-8", "replace")


PROBE = 1_200_000


def locate_section(http: Http, url: str, size: int, key: str = "en.") -> tuple[int, int]:
    """(byte, bit) of a block at or shortly before the first line whose wiki code >= key.
    Binary search over byte offsets with small range requests."""
    lo, hi = 0, size - PROBE
    best = (4, 0)  # the first block starts right after the 4-byte stream header
    for _ in range(40):
        if hi - lo < PROBE:
            break
        mid = (lo + hi) // 2
        buf = http.get(url, headers={"Range": f"bytes={mid}-{mid + PROBE - 1}"}).content
        blocks = find_blocks(buf)
        wiki = first_wiki_after(buf, blocks[0]) if blocks else None
        if wiki is None:
            lo = mid + PROBE // 4
            continue
        if wiki < key:
            best = (mid + blocks[0] // 8, blocks[0] % 8)
            lo = mid
        else:
            hi = mid
    return best


def decode_days(enc: str, year: int, month: int) -> list[tuple[date, int]]:
    """Monthly pageview_complete encoding: day letter (A = 1st) then the count."""
    out = []
    for m in re.finditer(r"([A-Z\[\\\]\^_`])(\d+)", enc):
        day = ord(m.group(1)) - 64
        try:
            out.append((date(year, month, day), int(m.group(2))))
        except ValueError:
            continue
    return out


def filter_lines(
    text: str, wanted: set[str], year: int, month: int, day: int | None = None
) -> list[tuple]:
    """Rows (title, raw_title, access, date, views) of our titles in a run of dump lines
    (a monthly file's day-encoded counts, or with ``day`` a daily file's total).
    Vectorised first pass (wiki code, exact title or any percent-escaped title), then the
    few survivors are normalised in Python."""
    lines = pl.Series("l", text.split("\n"), dtype=pl.String)
    parts = lines.str.splitn(" ", 3).struct.rename_fields(["wiki", "title", "rest"])
    df = parts.struct.unnest().filter(
        pl.col("wiki").is_in(list(WIKI_CODES))
        & (pl.col("title").is_in(list(wanted)) | pl.col("title").str.contains("%", literal=True))
    )
    out = []
    for wiki, raw, rest in df.iter_rows():
        t = raw if raw in wanted else norm_title(raw)
        if t not in wanted or rest is None:
            continue
        fields = rest.split(" ")
        if len(fields) < 3:
            continue
        access = fields[-3] if wiki == "en.wikipedia" else "mobile"
        if day is not None:
            if fields[-2].isdigit():
                out.append((t, raw, access, date(year, month, day), int(fields[-2])))
            continue
        for d, v in decode_days(fields[-1], year, month):
            out.append((t, raw, access, d, v))
    return out


def title_variants(t: str) -> set[str]:
    """Spellings of a title a request log may hold: as is, as MediaWiki writes it in links
    (wfUrlencode: ``&``, ``'``, ``+``, ``=``, ``?`` and non-ASCII escaped) and fully
    escaped."""
    return {t, quote(t, safe=";@$!*(),/~:_-."), quote(t, safe="_-.~")}


def _dump_key(wiki: str, title: str) -> str:
    return f"{wiki} {title}"


@dataclass
class _Block:
    first: str  # key (wiki + title) of the block's first complete line
    head: str  # text before the first newline (end of the previous block's last line)
    tail: str  # text after the last newline (start of a line that continues)


class BlockFile:
    """Random access to the blocks of a raw bzip2 stream saved without its header."""

    def __init__(self, path: Path, base_bit: int = 0):
        self.path = path
        self._fh = open(path, "rb")  # noqa: SIM115 - closed in close()
        self.data = mmap.mmap(self._fh.fileno(), 0, access=mmap.ACCESS_READ)
        self.bits = [b for b in find_blocks_all(self.data) if b >= base_bit]

    def close(self) -> None:
        self.data.close()
        self._fh.close()

    def __len__(self) -> int:
        return len(self.bits)

    def text(self, i: int) -> str:
        start = self.bits[i]
        end = self.bits[i + 1] if i + 1 < len(self.bits) else len(self.data) * 8
        raw = self.data[start // 8 : end // 8 + 16]
        data = b"BZh9" + BitShifter(start % 8).feed(raw)
        try:
            out = bz2.BZ2Decompressor().decompress(data)
        except (OSError, EOFError):
            # The stream's last block runs into the end-of-stream CRC, which cannot match a
            # stream read from the middle: stop before it.
            try:
                out = bz2.BZ2Decompressor().decompress(data[:-10])
            except (OSError, EOFError):
                return ""
        return out.decode("utf-8", "replace")


def find_blocks_all(data: bytes, window: int = 64 << 20) -> list[int]:
    out: set[int] = set()
    for s in range(0, len(data), window):
        part = data[s : s + window + 16]
        out |= {s * 8 + b for b in find_blocks(part)}
    return sorted(out)


DECODE_THREADS = 4  # bz2 releases the GIL: blocks of one month decode in parallel


def sparse_scan(
    bf: BlockFile,
    wanted: set[str],
    year: int,
    month: int,
    day: int | None = None,
    threads: int = DECODE_THREADS,
) -> tuple[list[tuple], int]:
    """Rows for our titles, decoding only blocks whose key range can hold one.

    Lines are sorted by (wiki, title), so a run of blocks whose first keys bracket no wanted
    key is skipped; ranges are bisected down to single blocks, one level at a time with the
    level's blocks decoded in parallel. Each decoded block's complete lines are filtered; a
    line split across two blocks is rebuilt when both are decoded (a split line in a skipped
    range cannot be wanted, as its key lies inside that range)."""
    keys = sorted(
        _dump_key(wiki, v) for t in wanted for v in title_variants(t) for wiki in WIKI_CODES
    )
    n = len(bf)
    blocks: dict[int, _Block] = {n: _Block("\U0010ffff", "", "")}
    rows: list[tuple] = []

    def parse(i: int) -> tuple[int, _Block, list[tuple]]:
        text = bf.text(i)
        a, b = text.find("\n"), text.rfind("\n")
        if a < 0:  # no complete line (never seen in practice): bracket nothing out
            return i, _Block("", text, ""), []
        body = text[a + 1 : b + 1]
        first = body[: body.find("\n")].split(" ", 2)
        found = filter_lines(body, wanted, year, month, day)
        return i, _Block(" ".join(first[:2]), text[: a + 1], text[b + 1 :]), found

    def decode_many(idx: Iterable[int]) -> None:
        todo = sorted({i for i in idx if i not in blocks})
        for i, blk, found in pool.map(parse, todo):
            blocks[i] = blk
            rows.extend(found)

    def has_key(lo: str, hi: str) -> bool:
        if not lo or not hi:
            return True
        j = bisect_left(keys, lo)
        return j < len(keys) and keys[j] <= hi

    with ThreadPoolExecutor(threads) as pool:
        decode_many([0])
        frontier = [(0, n)]
        while frontier:
            nxt, mids = [], []
            for lo, hi in frontier:
                if hi - lo <= 1 or not has_key(blocks[lo].first, blocks[hi].first):
                    continue
                mid = (lo + hi) // 2
                mids.append(mid)
                nxt += [(lo, mid), (mid, hi)]
            decode_many(mids)
            frontier = nxt
        # Lines split across a block boundary: decode the next block where needed.
        need = [
            i + 1
            for i in sorted(blocks)
            if i < n and blocks[i].tail and _maybe_wanted(blocks[i].tail, wanted)
        ]
        decode_many([i for i in need if i < n])
    for i in sorted(blocks):
        if i < n and blocks[i].tail and i + 1 in blocks and i + 1 < n:
            rows.extend(filter_lines(blocks[i].tail + blocks[i + 1].head, wanted, year, month, day))
    return rows, sum(1 for i in blocks if i < n)


def _maybe_wanted(partial: str, wanted: set[str]) -> bool:
    parts = partial.split(" ")
    if len(parts) < 3:  # the title may be cut: decode the next block to be safe
        return partial.startswith("en.") or len(parts) < 2
    return parts[0] in WIKI_CODES and norm_title(parts[1]) in wanted


def download_section(http: Http, url: str, size: int, path: Path) -> tuple[int, int]:
    """Save the raw bytes from the block before English Wikipedia to just past its end.
    Returns (start byte, bit offset of the first block in the saved file)."""
    byte, bit = locate_section(http, url, size)
    path.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    check_every = 64 << 20
    next_check = check_every
    with (
        open(path, "wb") as fh,
        http._http.stream("GET", url, headers={"Range": f"bytes={byte}-"}) as resp,
    ):
        if resp.status_code != 206:
            raise RuntimeError(f"HTTP {resp.status_code} for {url}")
        recent = b""
        for chunk in resp.iter_bytes(1 << 20):
            fh.write(chunk)
            written += len(chunk)
            recent = (recent + chunk)[-(2 << 20) :]
            if written >= next_check:
                next_check += check_every
                blocks = find_blocks(recent)
                wiki = first_wiki_after(recent, blocks[0]) if blocks else None
                if wiki and wiki > "en.wikipedia" and not wiki.startswith("en.wikipedia"):
                    break
    return byte, bit


def scan_month(
    year: int,
    month: int,
    wanted: set[str],
    http: Http | None = None,
    tmp: Path | None = None,
    day: int | None = None,
    host: str = DUMP_HOSTS[0],
) -> pl.DataFrame:
    """Rows of our titles in one monthly file (or, with ``day``, one daily file): download
    the English run to a temporary file, decode only the blocks that can hold our titles,
    delete the file."""
    if day is None:
        url = DUMP_URL.format(host=host, y=year, m=month)
        tag = f"{year}-{month:02d}"
    else:
        url = DAILY_URL.format(host=host, y=year, m=month, d=day)
        tag = f"{year}-{month:02d}-{day:02d}"
    own = http is None
    http = http or Http(max_rps=2.0)
    # One file per process: two jobs that pick the same month must not share it.
    path = (tmp or RAW / "tmp") / f"{tag}.{os.getpid()}.bz2part"
    t0 = time.time()
    try:
        for attempt in range(8):
            try:
                head = http._http.head(url)
                # Mirrors are not complete (umu.se lacks 2013-10): try the others, the main
                # server (3 connections per IP) last.
                for alt in [*DUMP_HOSTS[1:], DUMP_HOSTS[0]]:
                    if head.status_code != 404 or alt == host:
                        continue
                    log.info("%s: not on %s, trying %s", tag, host, alt)
                    url, host = url.replace(host, alt), alt
                    head = http._http.head(url)
                if head.status_code == 404:
                    # Wikimedia never published some monthly files (2013-10, 2014-12).
                    raise FileNotFoundError(f"{tag}: on no dump host")
                if head.status_code == 429:  # the dump server allows 3 connections per IP
                    raise httpx.HTTPStatusError("429", request=head.request, response=head)
                size = int(head.headers["content-length"])
                byte, bit = download_section(http, url, size, path)
                break
            except (httpx.HTTPError, RuntimeError, KeyError) as e:
                if attempt == 7:
                    raise
                log.warning("%s: download failed (%s), retrying", tag, e)
                time.sleep(30 + 30 * attempt)
        t1 = time.time()
        bf = BlockFile(path, bit)
        rows, decoded = sparse_scan(bf, wanted, year, month, day)
        log.info(
            "%s: %.2f GB from byte %d of %.1f GB in %.0fs; decoded %d of %d blocks in "
            "%.0fs; %d rows",
            tag,
            path.stat().st_size / 1e9,
            byte,
            size / 1e9,
            t1 - t0,
            decoded,
            len(bf),
            time.time() - t1,
            len(rows),
        )
        bf.close()
        return pl.DataFrame(
            rows,
            schema={
                "title": pl.String,
                "raw_title": pl.String,
                "access": pl.String,
                "date": pl.Date,
                "views": pl.Int64,
            },
            orient="row",
        ).unique()
    finally:
        if own:
            http.close()
        path.unlink(missing_ok=True)


def _scan_month_to_file(
    year: int, month: int, tset_path: str, out_path: str, host: str = ""
) -> int:
    """Process-pool entry point: scan one month and write the filtered rows."""
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    wanted = set(read_json_gz(Path(tset_path)))
    out = Path(out_path)
    if _month_done(out.parent, out.stem, wanted):  # another run did it meanwhile
        return pl.scan_parquet(out).select(pl.len()).collect().item()
    t0 = time.time()
    host = host or DUMP_HOSTS[0]
    source, missing = "monthly", []
    try:
        df = scan_month(year, month, wanted, host=host)
    except FileNotFoundError:
        log.info("%d-%02d: no monthly file anywhere; using the daily files", year, month)
        df, missing = _month_from_days(year, month, wanted, host, out.parent)
        source = "daily"
    write_parquet_atomic(df, out)
    side = {
        "titles": Path(tset_path).name.removeprefix("titles_").removesuffix(".json.gz"),
        "rows": df.height,
        "host": host,
        "from": source,
        "missing_days": missing,
        "seconds": round(time.time() - t0),
        "done": datetime.now(UTC).isoformat(),
    }
    write_bytes_atomic(out.parent / f"{out.stem}.json", json.dumps(side, indent=1).encode())
    return df.height


def _month_from_days(
    year: int, month: int, wanted: set[str], host: str, d: Path
) -> tuple[pl.DataFrame, list[str]]:
    """A month built from its daily files (for months with no monthly file), and the days
    with no file anywhere (source outages: 2013-10-23/24; 2014-12-03/04/24/25/31; a recent
    day without a file is one not published yet, an error). Each
    day is kept under ``pagecounts/days/`` so an interrupted month resumes."""
    parts = d / "days"
    h = titles_hash(wanted)
    frames, missing = [], []
    day = date(year, month, 1)
    while day.month == month:
        out, mark = parts / f"{day:%Y-%m-%d}.parquet", parts / f"{day:%Y-%m-%d}.titles"
        if not (out.exists() and mark.exists() and mark.read_text() == h):
            try:
                df = scan_month(year, month, wanted, day=day.day, host=host)
            except FileNotFoundError:
                if day >= datetime.now(UTC).date() - timedelta(days=PUBLISHED_AFTER_DAYS):
                    # not published yet: a month written without it would count as done for good
                    raise RuntimeError(f"{day}: no file yet; run this month again later") from None
                log.warning("%s: no daily file on any host; day left out", day)
                missing.append(f"{day}")
                day += timedelta(days=1)
                continue
            write_parquet_atomic(df, out)
            mark.write_text(h)
        frames.append(pl.read_parquet(out))
        day += timedelta(days=1)
    return pl.concat(frames), missing


def titles_hash(titles: Iterable[str]) -> str:
    return hashlib.sha1("\n".join(sorted(set(titles))).encode()).hexdigest()[:12]


def _month_done(d: Path, key: str, wanted: set[str]) -> bool:
    """A month is done if its rows exist and were filtered for a superset of ``wanted``
    (per-month sidecar ``YYYY-MM.json``; ``manifest.json`` from older runs also counts)."""
    if not (d / f"{key}.parquet").exists():
        return False
    ent = None
    side = d / f"{key}.json"
    if side.exists():
        ent = json.loads(side.read_text())
    elif (d / "manifest.json").exists():
        ent = json.loads((d / "manifest.json").read_text()).get(key)
    if not ent:
        return False
    return wanted <= set(read_json_gz(d / f"titles_{ent['titles']}.json.gz"))


def fetch_dumps(
    wanted: set[str],
    months: list[tuple[int, int]],
    workers: int = 3,
    refresh: bool = False,
    hosts: list[str] | None = None,
) -> None:
    """Filter each monthly file to our titles: raw/alt/wikipedia/pagecounts/YYYY-MM.parquet
    plus a sidecar YYYY-MM.json (title-set hash, rows, seconds, host). A month is redone if
    the title set gained titles since it was filtered. Months are spread over ``hosts``
    (Wikimedia's server allows 3 connections per IP; mirrors carry identical files)."""
    d = RAW / "pagecounts"
    h = titles_hash(wanted)
    tset_path = d / f"titles_{h}.json.gz"
    if not tset_path.exists():
        write_json_gz(tset_path, sorted(wanted))
    todo = [(y, m) for y, m in months if refresh or not _month_done(d, f"{y}-{m:02d}", wanted)]
    hosts = hosts or [DUMP_HOSTS[0]]
    log.info("dumps: %d months to scan from %s", len(todo), ", ".join(hosts))
    with ProcessPoolExecutor(workers) as ex:
        futs = {}
        for i, (y, m) in enumerate(todo):
            host = hosts[i % len(hosts)]
            out = str(d / f"{y}-{m:02d}.parquet")
            f = ex.submit(_scan_month_to_file, y, m, str(tset_path), out, host)
            futs[f] = (y, m, host, time.time())
        failed = []
        for f in as_completed(futs):
            y, m, host, t0 = futs[f]
            try:
                n = f.result()  # the worker writes the rows and the sidecar
            except Exception as e:  # one bad month must not stop the others
                log.error("dumps: %d-%02d failed: %r", y, m, e)
                failed.append(f"{y}-{m:02d}")
                continue
            log.info("dumps: %d-%02d done (%d rows) in %.0fs", y, m, n, time.time() - t0)
    if failed:
        log.error("dumps: %d months failed (%s); rerun to retry them", len(failed), failed)


def fetch_daily(wanted: set[str], start: date, end: date) -> None:
    """Daily files for days not covered by a monthly file yet (the current month), one at a
    time: raw/alt/wikipedia/pagecounts/daily/YYYY-MM-DD.parquet. Stops at the first day not
    published. Days are redone if the title set grew."""
    d0 = RAW / "pagecounts" / "daily"
    h = titles_hash(wanted)
    with Http(max_rps=2.0) as http:
        d = start
        while d <= end:
            out = d0 / f"{d:%Y-%m-%d}.parquet"
            mark = d0 / f"{d:%Y-%m-%d}.titles"
            if out.exists() and mark.exists() and mark.read_text() == h:
                d += timedelta(days=1)
                continue
            head = http._http.head(
                DAILY_URL.format(host=DUMP_HOSTS[0], y=d.year, m=d.month, d=d.day)
            )
            if head.status_code == 404:
                log.info("daily: %s not published yet", d)
                return
            df = scan_month(d.year, d.month, wanted, http=http, day=d.day)
            write_parquet_atomic(df, out)
            mark.write_text(h)
            d += timedelta(days=1)


def dump_months(start: date = DUMP_START, end: date | None = None) -> list[tuple[int, int]]:
    """Months from ``start`` to ``end`` (default: the last complete month)."""
    end = end or (datetime.now(UTC).date().replace(day=1) - timedelta(days=1))
    out, y, m = [], start.year, start.month
    while date(y, m, 1) <= end:
        out.append((y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


# --------------------------------------------------------------------------- build


def load_map() -> pl.DataFrame:
    return pl.read_parquet(CLEAN / "article_map.parquet")


def load_page_info() -> dict[str, dict]:
    path = RAW / "pages" / "info.json.gz"
    return read_json_gz(path) if path.exists() else {}


def load_revisions(page_id: int) -> list[dict]:
    path = RAW / "revisions" / f"{page_id}.json.gz"
    return read_json_gz(path) if path.exists() else []


def article_titles(info: dict[str, dict]) -> pl.DataFrame:
    """Own-title intervals of every article: the current title over all dates, or, where
    the revision history was fetched (``edits`` step), the title it had on each date."""
    rows = []
    for p in {v["page_id"]: v for v in info.values()}.values():
        revs = load_revisions(p["page_id"])
        hist = (
            title_history(p["title"], revs)
            if revs
            else [(norm_title(p["title"]), date(2001, 1, 1), FAR)]
        )
        for t, s, e in hist:
            rows.append(
                {
                    "page_id": p["page_id"],
                    "title": t,
                    "role": "article",
                    "valid_from": s,
                    "valid_to": e,
                }
            )
    return pl.DataFrame(rows, schema=TITLE_SCHEMA)


TITLE_SCHEMA = {
    "page_id": pl.Int64,
    "title": pl.String,
    "role": pl.String,
    "valid_from": pl.Date,
    "valid_to": pl.Date,
}


def page_titles(info: dict[str, dict]) -> dict[int, list[str]]:
    """Every title to collect views for: the article's titles and its redirects."""
    out: dict[int, set[str]] = defaultdict(set)
    for pid, t in article_titles(info).select("page_id", "title").iter_rows():
        out[pid].add(t)
    for p in info.values():
        out[p["page_id"]] |= {norm_title(r) for r in p["redirects"]}
        out[p["page_id"]].add(norm_title(p["title"]))
    return {k: sorted(v) for k, v in out.items()}


def raw_title_views() -> pl.DataFrame:
    """Daily views per (page_id, title) from both sources: page_id, title, date, views,
    source. Dump rows are summed over access methods and spellings of a title; the REST
    API is used only after the last dump month."""
    frames = []
    pt = page_titles(load_page_info())
    title_pages = pl.DataFrame(
        [(pid, t) for pid, ts in pt.items() for t in ts],
        schema=["page_id", "title"],
        orient="row",
    )
    dump_files = sorted((RAW / "pagecounts").glob("????-??.parquet"))
    months = {f.stem for f in dump_files}  # daily files only for days no monthly file covers
    dump_files += sorted(
        f
        for f in (RAW / "pagecounts" / "daily").glob("????-??-??.parquet")
        if f.stem[:7] not in months
    )
    last_dump = None
    if dump_files:
        d = pl.concat([pl.read_parquet(f) for f in dump_files])
        last_dump = d["date"].max()
        d = (
            d.group_by("title", "date")
            .agg(
                pl.col("views").sum(),
                views_desktop=pl.col("views").filter(pl.col("access") == "desktop").sum(),
            )
            .join(title_pages, on="title")
            .with_columns(
                source=pl.when(pl.col("date") < DEFINITION_START)
                .then(pl.lit("pagecounts"))
                .otherwise(pl.lit("pageviews"))
            )
        )
        frames.append(d.select("page_id", "title", "date", "views", "views_desktop", "source"))
    rows = []
    for f in sorted((RAW / "rest").glob("*.json.gz")):
        js = read_json_gz(f)
        for t, items in js["views"].items():
            for ds, v in items:
                rows.append((js["page_id"], norm_title(t), ds, v))
    if rows:
        r = pl.DataFrame(rows, schema=["page_id", "title", "ds", "views"], orient="row")
        r = r.with_columns(
            date=pl.col("ds").str.to_date("%Y%m%d"), source=pl.lit("pageviews")
        ).filter(pl.col("date") >= REST_START)
        if last_dump is not None:
            r = r.filter(pl.col("date") > last_dump)
        frames.append(
            r.select(
                "page_id",
                "title",
                "date",
                pl.col("views").cast(pl.Int64),
                pl.lit(None, dtype=pl.Int64).alias("views_desktop"),
                "source",
            )
        )
    if not frames:
        return pl.DataFrame(
            schema={
                "page_id": pl.Int64,
                "title": pl.String,
                "date": pl.Date,
                "views": pl.Int64,
                "views_desktop": pl.Int64,
                "source": pl.String,
            }
        )
    return pl.concat([f.with_columns(pl.col("page_id").cast(pl.Int64)) for f in frames])


def suspicious_redirects(views: pl.DataFrame, current: pl.DataFrame) -> pl.DataFrame:
    """Redirects whose traffic in some month is article-like: at least SUSPECT_MIN_VIEWS and
    SUSPECT_SHARE of the current title's views that month. Such a title was the article's
    own title before a move, or a separate article (a merged company) later turned into a
    redirect; only its history tells which (``redirect_since``)."""
    cur = current.select(pl.col("page_id").cast(pl.Int64), "title")
    monthly = (
        views.with_columns(month=pl.col("date").dt.truncate("1mo"))
        .group_by("page_id", "title", "month")
        .agg(pl.col("views").sum())
    )
    own = monthly.join(cur, on=["page_id", "title"], how="semi").select(
        "page_id", "month", own=pl.col("views")
    )
    red = (
        monthly.join(cur, on=["page_id", "title"], how="anti")
        .join(own, on=["page_id", "month"], how="left")
        .with_columns(pl.col("own").fill_null(0))
    )
    flagged = red.filter(
        (pl.col("views") >= SUSPECT_MIN_VIEWS) & (pl.col("views") >= SUSPECT_SHARE * pl.col("own"))
    )
    return (
        flagged.group_by("page_id", "title")
        .agg(months=pl.len(), views=pl.col("views").sum())
        .sort("views", descending=True)
    )


SUSPECT_MIN_VIEWS = 1_000  # a month
SUSPECT_SHARE = 0.10


def fetch_redirects(http: Http, sus: pl.DataFrame, info: dict[str, dict]) -> None:
    """Since when each suspicious redirect has pointed at its article (cached per title)."""
    path = RAW / "pages" / "redirect_since.json.gz"
    have: dict[str, dict] = read_json_gz(path) if path.exists() else {}
    targets: dict[int, set[str]] = defaultdict(set)
    for pid, ts in page_titles(info).items():
        targets[pid] |= set(ts)
    jobs = [
        (pid, t)
        for pid, t in sus.select("page_id", "title").iter_rows()
        if f"{pid}|{t}" not in have
    ]
    log.info("redirect histories: %d to fetch", len(jobs))
    for i, (pid, t) in enumerate(jobs):
        have[f"{pid}|{t}"] = redirect_since(http, t.replace("_", " "), targets[pid])
        if i % 25 == 24:
            write_json_gz(path, have)
            log.info("redirect histories: %d/%d", i + 1, len(jobs))
    write_json_gz(path, have)


def title_table() -> pl.DataFrame:
    """``titles.parquet``: which titles count for each article on each date.

    - the article's own title(s);
    - every redirect to it, over all dates, unless its traffic was article-like in some
      month (``suspicious_redirects``). Those count only once their history is known
      (``redirect_since``): a redirect page whose every revision is a redirect to the article
      was created by a move or as a plain redirect, so the title meant the article before
      too and counts over all dates; one with earlier non-redirect content (a separate
      article) counts from the day after it became a redirect; unchecked ones not at all."""
    info = load_page_info()
    art = article_titles(info)
    path = RAW / "pages" / "redirect_since.json.gz"
    checked = read_json_gz(path) if path.exists() else {}
    sus_path = CLEAN / "suspicious_redirects.parquet"
    sus = (
        {f"{p}|{t}" for p, t in pl.read_parquet(sus_path).select("page_id", "title").iter_rows()}
        if sus_path.exists()
        else set()
    )
    own = {(p, t) for p, t in art.select("page_id", "title").iter_rows()}
    rows = []
    for p in {v["page_id"]: v for v in info.values()}.values():
        pid = p["page_id"]
        for r in {norm_title(x) for x in p["redirects"]}:
            if (pid, r) in own:
                continue
            key = f"{pid}|{r}"
            start = date(2001, 1, 1)
            basis = "redirect"
            if key in checked:
                v = checked[key]
                if v.get("status") == "always":
                    basis = "redirect_checked"
                elif v.get("status") == "since" and v.get("since"):
                    basis = "redirect_since"
                    start = datetime.fromisoformat(v["since"].replace("Z", "+00:00")).date()
                    start += timedelta(days=1)  # the day it changed is split: start after
                else:
                    continue
            elif key in sus:
                continue
            rows.append(
                {
                    "page_id": pid,
                    "title": r,
                    "role": "redirect",
                    "valid_from": start,
                    "valid_to": FAR,
                    "basis": basis,
                }
            )
    art = art.with_columns(basis=pl.lit("article"))
    schema = {**TITLE_SCHEMA, "basis": pl.String}
    return pl.concat([art, pl.DataFrame(rows, schema=schema)]).sort("page_id", "role", "title")


def article_views(views: pl.DataFrame, titles: pl.DataFrame) -> pl.DataFrame:
    """Daily views of each article: titles valid that day summed (``article_views``).
    From an article's first observed day, a day that the data cover (some article has
    views) but this article has none is a zero (the 2012-2015 files omit titles with
    fewer than 5 views in the month)."""
    if "views_desktop" not in views.columns:
        views = views.with_columns(views_desktop=pl.lit(None, dtype=pl.Int64))
    v = views.join(titles, on=["page_id", "title"]).filter(
        (pl.col("date") >= pl.col("valid_from")) & (pl.col("date") <= pl.col("valid_to"))
    )
    # One role per title-day (an own title wins over the same string as a redirect).
    v = v.sort("role").unique(["page_id", "title", "date"], keep="first")
    agg = v.group_by("page_id", "date", "source").agg(
        views=pl.col("views").sum(),
        # Null when no source split the day by access method (REST days).
        views_desktop=pl.when(pl.col("views_desktop").is_not_null().any()).then(
            pl.col("views_desktop").sum()
        ),
        views_article=pl.col("views").filter(pl.col("role") == "article").sum(),
        views_redirects=pl.col("views").filter(pl.col("role") == "redirect").sum(),
        titles=pl.col("title").sort().str.join("|"),
    )
    # Zero-fill: every date some article has data for, from the page's first observed day.
    days = views.group_by("date", "source").agg(split=pl.col("views_desktop").is_not_null().any())
    first = agg.group_by("page_id").agg(first=pl.col("date").min())
    grid = first.join(days, how="cross").filter(pl.col("date") >= pl.col("first")).drop("first")
    out = grid.join(agg, on=["page_id", "date", "source"], how="left").with_columns(
        pl.col("views", "views_article", "views_redirects").fill_null(0),
        pl.when(pl.col("split")).then(pl.col("views_desktop").fill_null(0)),
        pl.col("titles").fill_null(""),
    )
    return out.select(agg.columns).sort("page_id", "date")


def first_session_on_or_after(dates: pl.Series) -> pl.Series:
    lo, hi = dates.min(), dates.max()
    cal = []
    d = lo
    nxt = d if nyse_calendar.is_session(d) else nyse_calendar.next_session(d)
    while d <= hi:
        if d > nxt:
            nxt = nyse_calendar.next_session(d - timedelta(days=1))
        cal.append((d, nxt))
        d += timedelta(days=1)
    m = pl.DataFrame(cal, schema=["d", "s"], orient="row")
    return dates.to_frame("d").join(m, on="d", how="left")["s"]


def with_known(df: pl.DataFrame, lag_days: int) -> pl.DataFrame:
    if df.is_empty():
        return df.with_columns(known=pl.lit(None, dtype=pl.Date))
    tgt = df["date"] + timedelta(days=lag_days)
    return df.with_columns(known=first_session_on_or_after(tgt))


def security_views(av: pl.DataFrame, amap: pl.DataFrame) -> pl.DataFrame:
    """pageviews.parquet: each security's article views over its map windows."""
    m = amap.select("security_id", pl.col("page_id").cast(pl.Int64), "valid_from", "valid_to")
    out = (
        av.join(m, on="page_id")
        .filter((pl.col("date") >= pl.col("valid_from")) & (pl.col("date") <= pl.col("valid_to")))
        .select(
            "security_id",
            "date",
            "page_id",
            pl.col("titles").alias("title_set"),
            "views",
            "views_desktop",
            "views_article",
            "views_redirects",
            "source",
        )
        .unique(["security_id", "date"], keep="first")
        .sort("security_id", "date")
    )
    lag2 = with_known(out, CONSERVATIVE_LAG_DAYS)["known"]
    return with_known(out, KNOWN_LAG_DAYS).with_columns(known_lag2=lag2)


_REVERT = re.compile(r"\b(revert|reverted|reverting|rv|rvv|undid|undo|rollback)\b", re.I)


def edit_counts(page_ids: Iterable[int]) -> pl.DataFrame:
    """Daily (UTC) edit counts per article from the revision histories."""
    rows = []
    for pid in page_ids:
        revs = load_revisions(pid)
        prev = 0
        for r in revs:
            size = r.get("size", prev)
            if parse_move(r.get("comment", "")) and size == prev:
                continue  # move null revision
            tags = r.get("tags") or []
            rows.append(
                (
                    pid,
                    r["timestamp"][:10],
                    r.get("user"),
                    bool(r.get("anon")),
                    bool(_REVERT.search(r.get("comment") or ""))
                    or any(t in ("mw-undo", "mw-rollback", "mw-manual-revert") for t in tags),
                    size - prev,
                )
            )
            prev = size
    df = pl.DataFrame(
        rows, schema=["page_id", "ds", "user", "anon", "revert", "delta"], orient="row"
    )
    return (
        df.with_columns(date=pl.col("ds").str.to_date("%Y-%m-%d"))
        .group_by("page_id", "date")
        .agg(
            edits=pl.len(),
            editors=pl.col("user").n_unique(),
            anon_edits=pl.col("anon").sum(),
            reverts=pl.col("revert").sum(),
            bytes_added=pl.col("delta").clip(lower_bound=0).sum(),
            bytes_removed=(-pl.col("delta")).clip(lower_bound=0).sum(),
        )
        .sort("page_id", "date")
    )


def security_edits(ec: pl.DataFrame, amap: pl.DataFrame) -> pl.DataFrame:
    m = amap.select("security_id", pl.col("page_id").cast(pl.Int64), "valid_from", "valid_to")
    out = (
        ec.join(m, on="page_id")
        .filter((pl.col("date") >= pl.col("valid_from")) & (pl.col("date") <= pl.col("valid_to")))
        .drop("valid_from", "valid_to")
        .unique(["security_id", "date"], keep="first")
        .sort("security_id", "date")
    )
    return with_known(out, 1)


# --------------------------------------------------------------------------- steps


def step_map(refresh: bool = False) -> pl.DataFrame:
    with Http(max_rps=5) as http:
        amap = build_map(http, refresh)
    write_parquet_atomic(amap, CLEAN / "map_resolved.parquet")
    info_path = RAW / "pages" / "info.json.gz"
    info: dict[str, dict] = read_json_gz(info_path) if info_path.exists() else {}
    todo = sorted(set(amap["enwiki"]) - set(info))
    with api_http() as http:
        for i in range(0, len(todo), 500):
            info.update(page_info(http, todo[i : i + 500]))
            write_json_gz(info_path, info)
            log.info("page info: %d/%d titles", min(i + 500, len(todo)), len(todo))
    pid = {k: v["page_id"] for k, v in info.items()}
    cur = {k: v["title"] for k, v in info.items()}
    amap = amap.with_columns(
        page_id=pl.col("enwiki").replace_strict(pid, default=None, return_dtype=pl.Int64),
        title=pl.col("enwiki").replace_strict(cur, default=None, return_dtype=pl.String),
    ).filter(pl.col("page_id").is_not_null())
    amap = amap.select(
        "security_id",
        "qid",
        "page_id",
        "title",
        "valid_from",
        "valid_to",
        "how",
        "name_score",
        "wd_name",
        "our_name",
    )
    write_parquet_atomic(amap, CLEAN / "article_map.parquet")
    log.info(
        "map: %d rows, %d securities, %d articles",
        amap.height,
        amap["security_id"].n_unique(),
        amap["page_id"].n_unique(),
    )
    return amap


def step_edits(workers: int = 1) -> None:
    """Optional and slow: full revision histories (edit counts, title history)."""
    amap = load_map()
    with api_http() as http:
        fetch_pages(http, sorted(set(amap["title"])), workers)


def step_rest(end: date | None = None, refresh: bool = False) -> None:
    """Daily views after the last monthly dump, from the REST API: current titles and
    their checked or unflagged redirects with material traffic only, as the API is
    throttled for generic clients."""
    end = end or (datetime.now(UTC).date() - timedelta(days=1))
    info = load_page_info()
    tt = (
        title_table() if (CLEAN / "suspicious_redirects.parquet").exists() else article_titles(info)
    )
    titles: dict[int, list[str]] = defaultdict(list)
    for pid, t in tt.select("page_id", "title").iter_rows():
        titles[pid].append(t)
    with api_http() as http:
        fetch_rest(http, dict(titles), end, workers=1, refresh=refresh)


def step_dumps(
    months: list[tuple[int, int]],
    workers: int = 3,
    refresh: bool = False,
    hosts: list[str] | None = None,
) -> None:
    wanted = {t for ts in page_titles(load_page_info()).values() for t in ts}
    fetch_dumps(wanted, months, workers, refresh, hosts)


def step_daily(end: date | None = None) -> None:
    """Days after the last monthly file, from the daily files."""
    end = end or (datetime.now(UTC).date() - timedelta(days=1))
    done = sorted((RAW / "pagecounts").glob("????-??.parquet"))
    if done:
        y, m = map(int, done[-1].stem.split("-"))
        start = date(y + m // 12, m % 12 + 1, 1)
    else:
        start = end.replace(day=1)
    wanted = {t for ts in page_titles(load_page_info()).values() for t in ts}
    fetch_daily(wanted, start, end)


def step_redirects() -> None:
    info = load_page_info()
    views = raw_title_views()
    cur = pl.DataFrame(
        [(v["page_id"], norm_title(v["title"])) for v in info.values()],
        schema=["page_id", "title"],
        orient="row",
    ).unique()
    sus = suspicious_redirects(views, cur)
    write_parquet_atomic(sus, CLEAN / "suspicious_redirects.parquet")
    log.info("suspicious redirects: %d", sus.height)
    with api_http() as http:
        fetch_redirects(http, sus, info)


def step_build() -> dict[str, int]:
    amap = load_map()
    titles = title_table()
    write_parquet_atomic(titles, CLEAN / "titles.parquet")
    views = raw_title_views()
    av = article_views(views, titles)
    write_parquet_atomic(av, CLEAN / "article_views.parquet")
    sv = security_views(av, amap)
    write_parquet_atomic(sv, CLEAN / "pageviews.parquet")
    out = {"titles": titles.height, "article_views": av.height, "pageviews": sv.height}
    have = {int(f.name.split(".")[0]) for f in (RAW / "revisions").glob("*.json.gz")}
    if have:  # optional: only where the ``edits`` step fetched revision histories
        ec = edit_counts(sorted(have & set(amap["page_id"])))
        se = security_edits(ec, amap)
        write_parquet_atomic(se, CLEAN / "edits.parquet")
        out["edits"] = se.height
    return out


def _months(spec: str | None) -> list[tuple[int, int]]:
    if not spec:
        return dump_months()
    a, _, b = spec.partition(":")
    s = date.fromisoformat(a + "-01")
    e = date.fromisoformat((b or a) + "-01")
    return dump_months(s, e)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.alt.wikipedia")
    ap.add_argument(
        "step", choices=["map", "dumps", "daily", "redirects", "rest", "build", "edits", "all"]
    )
    ap.add_argument("--months", help="dump months, e.g. 2012-01:2014-12 (default all)")
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument(
        "--hosts", help="comma-separated dump hosts (default: dumps.wikimedia.org only)"
    )
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    steps = ["map", "dumps", "daily", "redirects", "build"] if a.step == "all" else [a.step]
    for s in steps:
        t0 = time.time()
        if s == "map":
            step_map(a.refresh)
        elif s == "edits":
            step_edits()
        elif s == "rest":
            step_rest(refresh=a.refresh)
        elif s == "daily":
            step_daily()
        elif s == "dumps":
            hosts = a.hosts.split(",") if a.hosts else None
            step_dumps(_months(a.months), a.workers or 3, a.refresh, hosts)
        elif s == "redirects":
            step_redirects()
        elif s == "build":
            log.info("build: %s", step_build())
        log.info("%s done in %.0fs", s, time.time() - t0)


if __name__ == "__main__":
    main(sys.argv[1:])
