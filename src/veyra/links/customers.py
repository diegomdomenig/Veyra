"""Supplier -> customer edges from 10-K major-customer disclosures (research idea B6).

US GAAP (ASC 280, formerly SFAS 131) makes a company disclose customers above 10% of revenue;
many name them. The sec-text pipeline extracts those mentions into
``data/clean/sec/text/major_customers.parquet`` (supplier CIK, fiscal year, customer name as
written, percent of revenue, accession, ``known``). This module turns the free-text names into
our securities and writes ``edges_customer.parquet``: ``src_id`` the supplier, ``dst_id`` the
customer, ``weight`` the revenue share (0.10 where no percent is given, the disclosure
threshold; ``pct_imputed`` marks those).

**Name matching** (``match_names``) against every name our securities carried (EDGAR names,
current and former, from the CIK validation; Massive names by ticker segment; universe
names), normalised with ``veyra.sec.ciks.words`` (legal forms, classes and punctuation out,
"&" as a separator):
- ``exact``: the same words (WAL-MART STORES INC = Wal-Mart Stores);
- ``prefix``: the shorter name's letters equal the longer name's first words joined, at a
  word boundary, with at least 4 letters and a distinctive word (Walmart -> WAL MART
  STORES; Apple -> APPLE COMPUTER; but Target is not TARGETED GENETICS);
- ``tokens``: at least half the distinctive words shared, two or more of them.
The candidate must be listed on the record's ``known`` date. A name matching several companies at
its best rule is ambiguous and dropped (``ambiguous`` in the match table). Governments,
agencies and anonymous customers ("Customer A") are dropped before matching.

**Point in time.** ``known`` is the record's (the 10-K's acceptance roll from sec-text);
``period`` is the fiscal year end (Dec 31 of the fiscal year when only the year is given).
Name matching uses our full name history (hindsight in identities only, as elsewhere).
"""

from __future__ import annotations

import logging
import re
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.links import common
from veyra.sec import ciks as cikmod

log = logging.getLogger(__name__)

SOURCE_PATH = config.DATA_DIR / "clean" / "sec" / "text" / "major_customers.parquet"
MATCHES_PATH = common.CLEAN / "customer_matches.parquet"
DEFAULT_PCT = 10.0

# column aliases the sec-text table may use
ALIASES = {
    "cik": ("cik", "filer_cik", "supplier_cik"),
    "fiscal_year": ("fiscal_year", "fy", "year"),
    "period_end": ("period_end", "fiscal_year_end", "period", "report_date"),
    "customer": ("customer", "customer_name", "name"),
    "percent": ("percent", "pct", "share", "revenue_pct"),
    "accn": ("accn", "accession"),
    "known": ("known",),
}

NOT_A_COMPANY = re.compile(
    r"\b(GOVERNMENT|GOVT|DEPARTMENT|DEPT|AGENCY|MINISTRY|MEDICARE|MEDICAID|FEDERAL|STATE OF|"
    r"MILITARY|ARMY|NAVY|AIR FORCE|DOD|CUSTOMER [A-Z0-9]\b|CUSTOMERS?$|DISTRIBUTORS?$|"
    r"WHOLESALERS?$|UNAFFILIATED|ONE CUSTOMER|TWO CUSTOMERS|LARGEST)",
)


def words(name: str | None) -> list[str]:
    """Name words for matching: ``ciks.words`` with dots dropped first (U.S. -> US)."""
    if not name:
        return []
    return cikmod.words(name.replace(".", ""))


def distinctive(ws: list[str]) -> list[str]:
    return [w for w in ws if len(w) >= 3 and w not in cikmod.STOPWORDS]


# --------------------------------------------------------------------------------------------
# Candidate names
# --------------------------------------------------------------------------------------------


def candidate_names(ids: list[str] | None = None) -> pl.DataFrame:
    """(security_id, cik, name, first_date, last_date) for every name of our securities."""
    from veyra.clean import identity

    master = identity.load_master().select("security_id", "first_date", "last_date", "cik", "name")
    ids = common.ever_members() if ids is None else ids
    master = master.filter(pl.col("security_id").is_in(ids))
    span = master.select("security_id", "first_date", "last_date")
    sc = common.security_ciks().filter(pl.col("security_id").is_in(ids))
    edgar = sc.select("security_id", "cik", pl.col("names").alias("name")).explode("name")
    tmap = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet").filter(
        pl.col("security_id").is_in(ids)
    )
    seg = tmap.select("security_id", "cik", "name")
    uni = common.members().select("security_id", "cik", "name").unique()
    pit = (
        pl.read_parquet(common.UNIVERSE_PATH, columns=["security_id", "cik", "pit_name"])
        .filter(pl.col("security_id").is_in(ids))
        .rename({"pit_name": "name"})
        .unique()
    )
    allnames = pl.concat([
        master.select("security_id", "cik", "name"), edgar, seg, uni, pit,
    ], how="vertical_relaxed").filter(pl.col("name").is_not_null()).unique()  # fmt: skip
    # one company key per security: its master CIK, else its latest validated CIK
    comp = sc.sort("last").group_by("security_id").agg(pl.col("cik").last().alias("company"))
    return (
        allnames.drop("cik")
        .unique()
        .join(span, on="security_id")
        .join(comp, on="security_id", how="left")
        .with_columns(pl.coalesce("company", "security_id").alias("company"))
    )


def _keys(names: pl.DataFrame) -> pl.DataFrame:
    rows = []
    for r in names.iter_rows(named=True):
        ws = words(r["name"])
        if not ws:
            continue
        rows.append({**r, "ws": ws, "key": "".join(ws), "tok": distinctive(ws)})
    return pl.DataFrame(rows)


# --------------------------------------------------------------------------------------------
# Matching
# --------------------------------------------------------------------------------------------


def _rule(cw: list[str], ck: str, ctok: list[str], nw: list[str], nk: str, ntok: list[str]
          ) -> tuple[str, float] | None:  # fmt: skip
    if ck == nk and len(ck) >= 2:
        return "exact", 1.0
    short, long_ = (cw, nw) if len(ck) <= len(nk) else (nw, cw)
    sk = "".join(short)
    # the shorter name's letters equal the longer's first words joined, at a word boundary
    # (WALMART = WAL+MART of WAL MART STORES; TARGET is not TARGETED GENETICS)
    # and it holds at least half the longer name's distinctive words (SOUTHERN CO is not
    # Southern Wine and Spirits; TESORO is Tesoro Alaska Petroleum)
    heads = {"".join(long_[: n + 1]) for n in range(len(long_))}
    ds, dl = distinctive(short), distinctive(long_)
    # (a one-word name needs 5 letters: NEW GOLD INC reduces to GOLD, not Gold Peak)
    min_len = 5 if len(short) == 1 else 4
    if len(sk) >= min_len and (ds or len(short) == 1) and sk in heads and 2 * len(ds) >= len(dl):
        return "prefix", 0.9
    a, b = set(ctok), set(ntok)
    if len(a & b) >= 2 and len(a & b) / max(len(a), len(b)) >= 0.5:
        return "tokens", 0.7
    return None


def match_names(queries: pl.DataFrame, cands: pl.DataFrame | None = None) -> pl.DataFrame:
    """Match customer names to securities.

    ``queries``: customer (name as written) and on (date the name must be listed on).
    Returns one row per query: customer, on, security_ids (every line of the matched
    company listed that day), company, rule, score, status (matched / ambiguous /
    no_match / not_company)."""
    cands = candidate_names() if cands is None else cands
    ck = _keys(cands)
    # index candidates by the first letters of their key and by distinctive tokens
    by_first: dict[str, list[int]] = {}
    by_tok: dict[str, list[int]] = {}
    recs = ck.to_dicts()
    for i, r in enumerate(recs):
        by_first.setdefault(r["key"][:3], []).append(i)
        for t in r["tok"]:
            by_tok.setdefault(t, []).append(i)
    out = []
    for q in queries.select("customer", "on").unique().iter_rows(named=True):
        name, on = q["customer"], q["on"]
        base = {"customer": name, "on": on, "security_ids": [], "company": None,
                "rule": None, "score": None}  # fmt: skip
        up = (name or "").upper()
        cw = words(name)
        if not cw or NOT_A_COMPANY.search(up):
            out.append({**base, "status": "not_company"})
            continue
        ckey, ctok = "".join(cw), distinctive(cw)
        pool = set(by_first.get(ckey[:3], []))
        for t in ctok:
            pool.update(by_tok.get(t, []))
        best: dict[str, tuple[str, float, set[str]]] = {}
        for i in pool:
            r = recs[i]
            if on is not None and not (r["first_date"] <= on <= r["last_date"]):
                continue
            m = _rule(cw, ckey, ctok, r["ws"], r["key"], r["tok"])
            if m is None:
                continue
            comp = r["company"]
            prev = best.get(comp)
            if prev is None or m[1] > prev[1]:
                best[comp] = (m[0], m[1], {r["security_id"]})
            elif m[1] == prev[1]:
                prev[2].add(r["security_id"])
        if not best:
            out.append({**base, "status": "no_match"})
            continue
        top = max(v[1] for v in best.values())
        winners = [(c, v) for c, v in best.items() if v[1] == top]
        if len(winners) > 1:
            out.append({**base, "rule": winners[0][1][0], "score": top, "status": "ambiguous"})
            continue
        comp, (rule, score, sids) = winners[0]
        out.append({**base, "security_ids": sorted(sids), "company": comp, "rule": rule,
                    "score": score, "status": "matched"})  # fmt: skip
    return pl.DataFrame(out, schema={
        "customer": pl.String, "on": pl.Date, "security_ids": pl.List(pl.String),
        "company": pl.String, "rule": pl.String, "score": pl.Float64, "status": pl.String,
    })  # fmt: skip


# --------------------------------------------------------------------------------------------
# Edges
# --------------------------------------------------------------------------------------------


def normalise(raw: pl.DataFrame) -> pl.DataFrame:
    """Rename the source columns to cik (int), fiscal_year, period, customer, percent, accn,
    known."""
    ren = {}
    for want, alts in ALIASES.items():
        for a in alts:
            if a in raw.columns:
                ren[a] = want
                break
    df = raw.rename(ren)
    for c in ("cik", "customer", "known"):
        if c not in df.columns:
            raise ValueError(f"major customers: no {c} column in {raw.columns}")
    if "percent" not in df.columns:
        df = df.with_columns(pl.lit(None, pl.Float64).alias("percent"))
    if "accn" not in df.columns:
        df = df.with_columns(pl.lit(None, pl.String).alias("accn"))
    if "period_end" in df.columns:
        period = pl.col("period_end").cast(pl.Date)
    elif "fiscal_year" in df.columns:
        period = pl.date(pl.col("fiscal_year").cast(pl.Int32), 12, 31)
    else:
        period = pl.col("known").cast(pl.Date).dt.offset_by("-1d")
    pct = pl.col("percent").cast(pl.Float64)
    # EDGAR's reportDate is occasionally the filing date or later for a 10-K (about 1 in 600):
    # the period must end before the edge is known, so cap it at the day before.
    known = pl.col("known").cast(pl.Date)
    period = pl.when(period < known).then(period).otherwise(known.dt.offset_by("-1d"))
    return df.with_columns(
        pl.col("cik").cast(pl.String).str.replace_all(r"\D", "").cast(pl.Int64).alias("cik"),
        period.alias("period"),
        pl.col("known").cast(pl.Date),
        # fractions (0.12) and percents (12) both occur in extractions
        pl.when(pct <= 1.0).then(pct * 100).otherwise(pct).alias("percent"),
    )


def supplier_ids(df: pl.DataFrame) -> pl.DataFrame:
    """Add src_id: securities whose validated CIK history covers the filing's known date
    (a month's slack either side)."""
    sc = common.security_ciks().select(
        "security_id", pl.col("cik_int").alias("cik"),
        pl.col("first").dt.offset_by("-1mo").alias("sf"),
        pl.col("last").dt.offset_by("2mo").alias("sl"),
    )  # fmt: skip
    return (
        df.join(sc, on="cik")
        .filter((pl.col("known") >= pl.col("sf")) & (pl.col("known") <= pl.col("sl")))
        .drop("sf", "sl")
        .rename({"security_id": "src_id"})
    )


def edges_from(
    raw: pl.DataFrame, cands: pl.DataFrame | None = None
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(edges, matches) from major-customer rows."""
    df = normalise(raw).filter(pl.col("customer").is_not_null())
    # the customer must be listed when the edge becomes usable (the filing's known date)
    q = df.select("customer", pl.col("known").alias("on"))
    matches = match_names(q, cands)
    e = df.join(matches.rename({"on": "known"}), on=["customer", "known"], how="left").filter(
        pl.col("status") == "matched"
    )
    e = supplier_ids(e).explode("security_ids").rename({"security_ids": "dst_id"})
    e = e.with_columns(
        pl.col("percent").is_null().alias("pct_imputed"),
        (pl.col("percent").fill_null(DEFAULT_PCT) / 100.0).alias("weight"),
    )
    keep = ["src_id", "dst_id", "weight", "period", "known", "customer", "percent",
            "pct_imputed", "rule", "score", "accn"]  # fmt: skip
    e = (
        e.select(keep)
        .sort("known")
        .group_by("src_id", "dst_id", "period")
        .agg(pl.all().sort_by("weight", descending=True).first())
    )
    return common.finish(e, k=None), matches


def build(path: Path = SOURCE_PATH) -> pl.DataFrame | None:
    """Write ``edges_customer.parquet`` and ``customer_matches.parquet`` if the sec-text
    table exists; return the edges (None if the source is missing)."""
    if not path.exists():
        log.warning("customers: %s not built yet", path)
        return None
    from veyra.ingest.storage import write_parquet_atomic

    raw = pl.read_parquet(path)
    edges, matches = edges_from(raw)
    write_parquet_atomic(matches, MATCHES_PATH)
    log.info("customers: %d names, %d matched, %d edges", matches.height,
             (matches["status"] == "matched").sum(), edges.height)  # fmt: skip
    common.write_edges("customer", edges)
    return edges


def demo_queries() -> list[tuple[str, date]]:
    """A few real-world customer strings, for a quick check of the matcher."""
    d = date(2015, 12, 31)
    return [(n, d) for n in ("Wal-Mart Stores, Inc.", "Walmart", "The Home Depot",
                             "Lowe's Companies", "Apple Inc.", "AT&T", "McKesson Corporation",
                             "Cardinal Health", "AmerisourceBergen", "U.S. Government",
                             "Customer A", "General Motors", "Best Buy Co.")]  # fmt: skip
