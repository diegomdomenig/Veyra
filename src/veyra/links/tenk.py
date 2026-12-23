"""Peers from our own reading of the 10-K business descriptions (Hoberg-Phillips' method).

**Why.** TNIC-3 (``veyra.links.hp``) ends with 2023 data and appears a year or more late, so it cannot
be used live. This list is built from the Item 1 texts we already keep
(``data/clean/sec/text/sections``), changes every month, and a new month takes seconds.

**Method.** Every filing becomes a vector of its words, without stopwords, names of places and
boilerplate paragraphs, and without words used by more than a quarter of the companies or by fewer
than three. A word weighs 1 + log(times used), vectors have length one, and two companies'
``cosine`` is their product. The ``weight``, by which peers rank, is the cosine less the average of
the two companies' median cosines with all others: long and general texts are a little like
everyone's. Only positive weights are kept. Chosen on 2012-2017 by agreement with TNIC-3, share of
peers in the same SIC3 and correlation of daily residual returns; about twenty settings were tried
and most hardly differ. Keeping only nouns, joining plurals and dropping rarer words gained
nothing; weighting by rarity (idf) and hub corrections moved the lists away from TNIC.

**Point in time.** A list of day ``d`` (``peers_on``) uses each company's latest 10-K with ``known``
<= d, at most ``MAX_AGE`` days old; the word statistics are those of these filings alone. The list is
``known`` the session after. ``build`` makes one list per universe formation date (the last session
of a month), among that date's members, so neither a later filing nor a later member changes an
earlier list. ``period`` is the formation date.

**Companies.** A security reads the filings of its own CIKs in their time (``sec.ciks.for_ids``), so
Alphabet has Google's 10-K. Share classes of one company all get its list, never each other; as
neighbours they count as one of the ``TOP_K`` companies (both lines are listed). Members without a
10-K (foreign filers on 20-F or 40-F, new listings before their first 10-K) have no list. Blank-check
companies are left out: they all describe the same business. ``shared_text`` marks pairs above
``SHARED_TEXT``: nearly one text, such as a partnership and its general partner.

**Sealed years.** Nothing filed after ``config.SEALED_END`` is read unless ``live=True`` (``--live``).

``python -m veyra.links.tenk`` reads the new filings and adds the missing months;
``--date 2020-03-13`` prints the size of one day's list; ``--rebuild`` starts again.
"""

from __future__ import annotations

import argparse
import logging
import re
from collections import Counter
from datetime import date, timedelta

import numpy as np
import polars as pl
from scipy import sparse

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.links import common
from veyra.sec.ciks import for_ids
from veyra.sec.text_parse import STOPWORDS

log = logging.getLogger(__name__)

KIND = "tenk"
SECTIONS = config.DATA_DIR / "clean" / "sec" / "text" / "sections"
WORDS = common.CLEAN / "tenk_words"  # the words of every filing, by filing year
FIRST_YEAR = 2004

MAX_AGE = 456  # days: a 10-K older than 15 months no longer describes the company
MIN_WORDS = 200  # shorter texts say too little
MAX_SHARE = 0.25  # a word in more than this share of the companies' texts is dropped
MIN_DOCS = 3  # and one in fewer texts than this (names of people, misprints)
TOP_K = 50
SHARED_TEXT = 0.8
BLANK_CHECK = 5  # mentions that make a text a blank-check company's

_TOKEN = re.compile(r"[a-z]+")
_BLANK = re.compile(r"blank check|initial business combination", re.I)
# paragraphs that say nothing of the business: where to find filings, codes of conduct,
# forward-looking statements, the careers of the officers
_BOILER = re.compile(
    r"free of charge|www\.sec\.gov|forward[- ]looking statement|annual reports? on form 10-k"
    r"|code of (?:business )?(?:conduct|ethics)|section 13\(a\)|\byears old\b"
    r"|\b(?:has (?:been|served)|served as|was (?:appointed|elected|named|promoted)|joined)\b.*"
    r"\b(?:president|officer|director|chairman|counsel|controller|treasurer)\b",
    re.I,
)
# words of names of places ("new" and "united" are common enough to go by themselves)
PLACES = frozenset(
    """africa african aires alabama alaska albany alberta albuquerque alto america american americas
    amsterdam anaheim angeles antonio arabia arabian argentina argentine arizona arkansas
    arlington asia asian atlanta atlantic augusta austin australia australian austria austrian
    aviv bahamas bahrain bakersfield baltimore bangalore bangkok bangladesh barbados baton
    beijing belgian belgium berlin bermuda birmingham bogota boise bolivia boston boulder
    brazil brazilian britain british bronx brooklyn brussels budapest buenos buffalo bulgaria
    burlington calgary california cambodia cambridge canada canadian caribbean carolina cayman
    charleston charlotte chattanooga chicago chile chilean china chinese cincinnati cities
    city cleveland coast coastal colombia colombian colorado columbia connecticut copenhagen
    counties county croatia cyprus czech dakota dallas danish dayton delaware delhi denmark
    denver detroit diego dubai dublin durham dutch east eastern ecuador egypt egyptian
    emirates england english estonia europe european fargo finland finnish florida fort france
    francisco frankfurt french fresno geneva georgia german germany ghana greece greek
    greensboro greenville guam guangdong guatemala gulf hampshire hartford hawaii helsinki
    honduras hong honolulu houston hungarian hungary huntsville hyderabad iceland idaho
    illinois india indian indiana indianapolis indonesia indonesian iowa iran iraq ireland
    irish irvine israel israeli istanbul italian italy jacksonville jakarta jamaica janeiro
    japan japanese jersey jiangsu johannesburg jordan jose kansas kazakhstan kentucky kenya
    knoxville kong korea korean kuala kuwait lanka latin latvia lauderdale lebanon lexington
    lima lincoln lithuania london los louis louisiana louisville lumpur luxembourg macau
    madison madrid maine malaysia malaysian manhattan manila manitoba maryland massachusetts
    melbourne memphis mexican mexico miami michigan midwest midwestern milan milwaukee
    minneapolis minnesota mississippi missouri montana monterrey montreal morocco moscow
    mumbai munich nashville nebraska netherlands nevada newark nicaragua nigeria norfolk north
    northeast northeastern northern northwest northwestern norway norwegian oakland ohio
    oklahoma omaha oman ontario oregon orlando orleans osaka oslo pacific pakistan palo panama
    paraguay paris paso paul paulo pennsylvania peru peruvian philadelphia philippine
    philippines phoenix pittsburgh poland polish portland portugal portuguese prague prc
    providence puerto qatar quebec raleigh region regional regions reno republic rhode rican
    richmond rico rochester romania romanian rome rouge russia russian sacramento san santa
    santiago saskatchewan saudi savannah scotland scottish scottsdale seattle seoul serbia
    shanghai shenzhen singapore slovakia slovenia south southeast southeastern southern
    southwest southwestern spain spanish spokane springfield sri stamford state states
    stockholm suzhou sweden swedish swiss switzerland sydney taipei taiwan taiwanese tampa
    tennessee texas thai thailand tijuana tokyo toledo toronto town trinidad tucson tulsa
    tunisia turkey turkish ukraine uruguay utah vancouver venezuela vermont vienna vietnam
    vietnamese virginia wales warsaw washington west western wichita wilmington wisconsin
    worth wyoming york zambia zealand zhejiang zurich""".split()  # noqa: SIM905
)


# --------------------------------------------------------------------------------------------
# Words of a filing
# --------------------------------------------------------------------------------------------


def words_of(text: str) -> dict:
    """The words of a business description and how often each occurs, without boilerplate paragraphs,
    stopwords and places; ``blank``: how often it speaks of a blank check."""
    lines = [x for x in text.split("\n") if not _BOILER.search(x)]
    c = Counter(_TOKEN.findall("\n".join(lines).lower()))
    words = sorted(w for w in c if len(w) > 2 and w not in STOPWORDS and w not in PLACES)
    return {"words": words, "n": [min(c[w], 65535) for w in words],
            "blank": len(_BLANK.findall(text))}  # fmt: skip


WORD_SCHEMA = {"words": pl.List(pl.String), "n": pl.List(pl.UInt16), "blank": pl.Int32}


def _guard(day: date, live: bool) -> None:
    if day > config.SEALED_END and not live:
        raise PermissionError(f"{day}: filings after {config.SEALED_END} are sealed")


def update_words(until: date, rebuild: bool = False, live: bool = False) -> int:
    """Read the business descriptions known by ``until`` that ``WORDS`` does not have yet (or has
    with another length: the section was parsed again). Returns how many."""
    _guard(until, live)
    done = 0
    for y in range(FIRST_YEAR, until.year + 1):
        src, dst = SECTIONS / f"year={y}" / "10-K.parquet", WORDS / f"year={y}.parquet"
        if not src.exists():
            continue
        old = pl.read_parquet(dst) if dst.exists() and not rebuild else None
        lf = pl.scan_parquet(src).filter((pl.col("section") == "1") & (pl.col("known") <= until))
        if old is not None:
            new = lf.select("accn", "n_words").collect()
            new = new.join(old, on=["accn", "n_words"], how="anti")["accn"]
            if new.is_empty():
                continue
            lf = lf.filter(pl.col("accn").is_in(new.to_list()))
            old = old.filter(~pl.col("accn").is_in(new.to_list()))
        d = lf.select("cik", "accn", "known", "n_words", "text").collect()
        w = pl.DataFrame([words_of(t) for t in d["text"]], schema=WORD_SCHEMA)
        out = pl.concat([d.drop("text"), w], how="horizontal")
        out = out if old is None else pl.concat([old, out])
        write_parquet_atomic(out.sort("known", "accn"), dst)
        done += d.height
        log.info("tenk: words of %d filings of %d", d.height, y)
    return done


# --------------------------------------------------------------------------------------------
# One day's list
# --------------------------------------------------------------------------------------------


def texts_on(day: date) -> pl.DataFrame:
    """The usable filings known by ``day`` and at most ``MAX_AGE`` days old."""
    lo = day - timedelta(days=MAX_AGE)
    files = [
        f for y in range(lo.year - 1, day.year + 1) if (f := WORDS / f"year={y}.parquet").exists()
    ]
    if not files:
        return pl.DataFrame(schema={"cik": pl.String, "accn": pl.String, "known": pl.Date,
                                    "n_words": pl.Int64, **WORD_SCHEMA})  # fmt: skip
    return (
        pl.scan_parquet(files)
        .filter((pl.col("known") <= day) & (pl.col("known") > lo))
        .filter((pl.col("n_words") >= MIN_WORDS) & (pl.col("blank") < BLANK_CHECK))
        .collect()
        .sort("known", "accn")
    )


def filing_of(ids: list[str], x: pl.DataFrame) -> pl.DataFrame:
    """(security_id, accn, known): the latest of the filings ``x`` made by each security's company."""
    rows = [(s, *b) for s, bs in zip(ids, for_ids(ids), strict=True) for b in bs]
    n = pl.DataFrame(rows, orient="row", schema={"security_id": pl.String, "cik": pl.String,
                                                 "lo": pl.Date, "hi": pl.Date})  # fmt: skip
    k = pl.col("known")
    return (
        n.join(x.select("cik", "accn", "known"), on="cik")
        .filter((k >= pl.col("lo")).fill_null(True) & (k <= pl.col("hi")).fill_null(True))
        .sort("security_id", "known", "accn")
        .group_by("security_id", maintain_order=True)
        .last()
        .select("security_id", "accn", "known")
    )


def similarity(x: pl.DataFrame, accns: list[str]) -> np.ndarray:
    """(n, n) scores between the filings ``accns`` of ``x``; the word statistics are those of each
    company's latest filing in ``x``."""
    latest = x.group_by("cik", maintain_order=True).last()["accn"].to_list()
    use = sorted(set(latest) | set(accns))
    x = (
        x.unique("accn")
        .join(pl.DataFrame({"accn": use}), on="accn")
        .sort("accn")
        .with_row_index("r")
    )
    w = x.select("r", "words", "n").explode("words", "n")
    v = (
        w.group_by("words").len()
        .filter((pl.col("len") >= MIN_DOCS) & (pl.col("len") <= MAX_SHARE * x.height))
        .sort("words").with_row_index("c")
    )  # fmt: skip
    w = w.join(v, on="words").sort("r", "c")
    val = 1 + np.log(w["n"].to_numpy().astype(np.float32))
    m = sparse.csr_matrix((val, (w["r"].to_numpy(), w["c"].to_numpy())), shape=(x.height, v.height))
    at = {a: i for i, a in enumerate(x["accn"].to_list())}
    m = m[[at[a] for a in accns]]
    size = np.sqrt(np.asarray(m.multiply(m).sum(axis=1)).ravel())
    m = sparse.diags_array(1 / np.maximum(size, 1e-9)).tocsr() @ m
    return np.asarray((m @ m.T).todense(), dtype=np.float32)


def peers_on(day: date, ids: list[str] | None = None, live: bool = False) -> pl.DataFrame:
    """The edges of the list made on ``day`` among ``ids`` (default: the members formed last by
    then), from the filings known that day; usable from the session after."""
    _guard(day, live)
    if ids is None:
        m = common.members().filter(pl.col("formation_date") <= day)
        ids = m.filter(pl.col("formation_date") == pl.col("formation_date").max())["security_id"].to_list()  # fmt: skip # noqa: E501
    x = texts_on(day)
    of = filing_of(sorted(ids), x)
    accns = of["accn"].unique().sort().to_list()  # one row per company
    if len(accns) < 2:
        return _edges([], [], [], [], day, of)
    s = similarity(x, accns)
    np.fill_diagonal(s, np.nan)
    usual = np.nanmedian(s, axis=1)  # high for long and general texts
    score = np.nan_to_num(s - (usual[:, None] + usual[None]) / 2, nan=-np.inf)
    k = min(TOP_K, len(accns) - 1)
    top = np.argsort(-score, axis=1, kind="stable")[:, :k]
    row = np.repeat(np.arange(len(accns)), k)
    col = top.ravel()
    ok = score[row, col] > 0
    row, col = row[ok], col[ok]
    a = np.array(accns)
    return _edges(a[row], a[col], score[row, col], s[row, col], day, of)


def _edges(a, b, weight, cosine, day: date, of: pl.DataFrame) -> pl.DataFrame:
    """Edges between filings to edges between securities."""
    e = pl.DataFrame({"a": a, "b": b, "weight": weight, "cosine": cosine}, schema={
        "a": pl.String, "b": pl.String, "weight": pl.Float64, "cosine": pl.Float64})  # fmt: skip
    src = of.select(a="accn", src_id="security_id", src_filed="known")
    dst = of.select(b="accn", dst_id="security_id", dst_filed="known")
    e = e.join(src, on="a").join(dst, on="b").drop("a", "b").with_columns(
        period=pl.lit(day), known=pl.lit(common.session_after(day)),
        shared_text=pl.col("cosine") > SHARED_TEXT)  # fmt: skip
    return common.finish(e)


# --------------------------------------------------------------------------------------------
# The file
# --------------------------------------------------------------------------------------------


def build(until: date | None = None, rebuild: bool = False, live: bool = False) -> pl.DataFrame:
    """Add to ``edges_tenk.parquet`` the lists of the formation dates up to ``until`` (default:
    the end of the open years) that it lacks. Months written before are not touched."""
    until = config.SEALED_END if until is None else until
    update_words(until, rebuild, live)
    days = common.members()["formation_date"].unique().sort().to_list()
    old = common.load_edges(KIND) if common.edges_path(KIND).exists() and not rebuild else None
    have = set() if old is None else set(old["period"].unique().to_list())
    parts = [] if old is None else [old]
    for d in days:
        if d <= until and d not in have:
            parts.append(peers_on(d, live=live))
            log.info("tenk: %s: %d edges", d, parts[-1].height)
    e = pl.concat(parts).sort("period", "src_id", "rank")
    common.write_edges(KIND, e)
    return e


def main() -> None:
    p = argparse.ArgumentParser(description="Peers from 10-K business descriptions.")
    p.add_argument("--until", type=date.fromisoformat, help="last day of filings and lists")
    p.add_argument("--date", type=date.fromisoformat, help="only make this day's list, unsaved")
    p.add_argument("--rebuild", action="store_true", help="read every filing and month again")
    p.add_argument("--live", action="store_true", help="allow days after the open years")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    if a.date:
        update_words(a.date, live=a.live)
        e = peers_on(a.date, live=a.live)
    else:
        e = build(a.until, a.rebuild, a.live)
    print(f"{e['src_id'].n_unique()} securities, {e.height} edges, {e['period'].n_unique()} lists")


if __name__ == "__main__":
    main()
