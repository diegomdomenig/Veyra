"""Every CIK a security has filed under.

A security keeps its ticker when its issuer reorganises under a new holding company (Google
into Alphabet in 2015, Cigna in 2018, BlackRock in 2024), but SEC filings move to the new
entity's CIK. The security master holds only the latest CIK, so history would be lost. The
monthly ticker snapshots and ticker details record the CIK as of each month; joined to the
ticker map's date ranges (which keep reused tickers apart), they give each security's CIKs.

Those CIKs are often wrong: XRAY carried Danaher's CIK for twelve years, Symantec a shell
company's, L-3 JetBlue's. So a CIK is kept only when

- it is the master CIK or was seen in at least ``MIN_MONTHS`` monthly records, and
- a distinctive word of the security's name in those months appears in one of the CIK's
  EDGAR names, current or former (``data.sec.gov/submissions``, cached raw under
  ``data/raw/sec/submissions``). Old Cigna (now "Cigna Holding Co") matches CIGNA;
  Danaher does not match Dentsply.

``veyra.sec.fundamentals.asof`` merges the filings of all of a security's CIKs: the latest
reported period wins, so a successor's filings continue the predecessor's.
"""

from __future__ import annotations

import glob
import gzip
import json
import logging
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from difflib import SequenceMatcher

import polars as pl

from veyra import config
from veyra.clean import cik_overrides
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

PATH = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
SUBMISSIONS_DIR = config.RAW_DIR / "sec" / "submissions"
MIN_MONTHS = 3

# words too common in company names to identify one
_STOP = """
    THE AND OF FOR INC INCORPORATED CORP CORPORATION CO COMPANY COS LTD LIMITED PLC LLC LP
    NV SA AG SE AB HOLDINGS HOLDING GROUP INTERNATIONAL INTL GLOBAL WORLDWIDE NEW CLASS
    COMMON STOCK SHARES SHARE ORDINARY ADR DEPOSITARY TRUST FUND BANCORP BANCSHARES BANK
    BANKS FINANCIAL FINANCE CAPITAL PARTNERS ENERGY AMERICAN AMERICA NATIONAL FIRST UNITED
    GENERAL SERVICES SERVICE SYSTEMS TECHNOLOGIES TECHNOLOGY RESOURCES INDUSTRIES
    ENTERPRISES PROPERTIES REALTY INVESTMENT INVESTMENTS MANAGEMENT SOLUTIONS BRANDS PRODUCTS
    COMMUNICATIONS HEALTH THERAPEUTICS PHARMACEUTICALS STORES PETROLEUM OIL GAS POWER
    ELECTRIC MEDICAL INSURANCE INDUSTRIAL INTERNATIONALE DEL DE LA"""
STOPWORDS = frozenset(_STOP.split())


def _norm(col: str) -> pl.Expr:
    c = pl.col(col).cast(pl.String).str.strip_chars()
    return pl.when(c.str.contains(r"^\d{1,10}$")).then(c.str.zfill(10)).otherwise(None)


# legal forms and share descriptions: not part of what a company is called
_LEGAL = """
    INC INCORPORATED CORP CORPORATION CO COMPANY COS LTD LIMITED PLC LLC LP NV SA AG SE AB
    THE NEW OLD COM COMMON STK STOCK ORD SHS SHARES ORDINARY DEPOSITARY ADR ADS HOLDING
    HOLDINGS HLDGS HLDG DEL DE AND"""
LEGAL = frozenset(_LEGAL.split())


def words(name: str | None) -> list[str]:
    """A company name's words without parentheticals, state suffixes (/DE/), share classes
    ("CL-A") and legal forms. "&" and "AND" separate words, so M&T and M AND T agree."""
    if not name:
        return []
    s = name.upper().replace("&", " ").replace("'", "")
    s = re.sub(r"\(.*?\)|[/\\][A-Z]{2,3}[/\\]?", " ", s)
    s = re.sub(r"\b(CL|CLASS|SER|SERIES)\b[ -]?[A-Z]?\b", " ", s)
    return [w for w in re.split(r"[^A-Z0-9]+", s) if w and w not in LEGAL]


def tokens(name: str | None) -> set[str]:
    """Distinctive words of a company name (``STOPWORDS`` and words under 3 letters out)."""
    return {w for w in words(name) if len(w) >= 3 and w not in STOPWORDS}


def _same_name(a: str, b: str) -> bool:
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return False
    ca, cb = "".join(wa), "".join(wb)
    if len(ca) >= 2 and ca == cb:  # BANK OF AMERICA, 3M, M&T BANK, PG&E
        return True
    if tokens(a) & tokens(b):  # a distinctive word in common: CIGNA, DENTSPLY
        return True
    if len(ca) >= 8 and SequenceMatcher(None, ca, cb).ratio() >= 0.9:  # QUI(C)KSILVER
        return True
    # word by word abbreviations: GEN ELEC, HEALTH MGMT ASSOC, GLOBAL INDS
    return (
        len(wa) == len(wb)
        and len(ca) >= 4
        and all(_abbrev(x, y) or _abbrev(y, x) for x, y in zip(wa, wb, strict=True))
    )


def _abbrev(short: str, long: str) -> bool:
    """``short`` abbreviates ``long``: same first letter, its letters in order in ``long``."""
    if short == long:
        return True
    if not short or short[0] != long[0] or len(short) >= len(long):
        return False
    it = iter(long)
    return all(ch in it for ch in short)


def names_match(a: list[str], b: list[str]) -> bool:
    """Whether any name in ``a`` is the same company name as any in ``b``."""
    return any(_same_name(x, y) for x in a for y in b)


def _monthly() -> pl.DataFrame:
    frames = []
    for f in sorted(glob.glob(str(config.RAW_DIR / "tickers_snapshots" / "*.parquet"))):
        frames.append(
            pl.read_parquet(f, columns=["ticker", "name", "cik", "snapshot_date"]).rename(
                {"snapshot_date": "date"}
            )
        )
    for f in sorted(glob.glob(str(config.RAW_DIR / "ticker_details" / "monthly" / "*.parquet"))):
        frames.append(pl.read_parquet(f, columns=["ticker", "name", "cik", "date"]))
    return (
        pl.concat(frames, how="diagonal_relaxed")
        .with_columns(_norm("cik").alias("cik"))
        .drop_nulls(["ticker", "cik", "date"])
        .unique()
    )


def submissions_page(client, name: str) -> dict:
    """A submissions document (``CIK##########.json`` or an extra page), from the raw cache
    ``SUBMISSIONS_DIR`` or EDGAR (cached there; ``{}`` when EDGAR has none)."""
    from veyra.sec.client import DATA_URL, NotFound

    name = name.removesuffix(".gz")
    path = SUBMISSIONS_DIR / f"{name}.gz"
    if not path.exists():
        try:
            body = client.get_bytes(f"{DATA_URL}/submissions/{name}")
        except NotFound:
            body = b"{}"
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(gzip.compress(body))
        tmp.replace(path)
    with gzip.open(path, "rb") as fh:
        return json.loads(fh.read())


def _fetch_names(client, cik: str) -> list[str]:
    doc = submissions_page(client, f"CIK{cik}.json")
    return [doc.get("name") or ""] + [f.get("name") or "" for f in doc.get("formerNames") or []]


def edgar_names(ciks: list[str], workers: int = 8) -> dict[str, list[str]]:
    """Current and former EDGAR names of each CIK."""
    from veyra.sec.client import SecClient

    with SecClient() as client, ThreadPoolExecutor(max_workers=workers) as ex:
        return dict(zip(ciks, ex.map(lambda c: _fetch_names(client, c), ciks), strict=True))


def first_filing(doc: dict) -> date | None:
    """The date of a submissions document's oldest filing: the earliest ``filingFrom`` of its
    extra pages, or the oldest of its recent filings."""
    f = doc.get("filings") or {}
    days = [x.get("filingFrom") for x in f.get("files") or [] if x.get("filingFrom")]
    recent = (f.get("recent") or {}).get("filingDate") or []
    days += [min(recent)] if recent else []
    return date.fromisoformat(min(days)) if days else None


def filer_since(ciks: list[str], workers: int = 8) -> pl.DataFrame:
    """(cik, filer_since): each CIK's first EDGAR filing (``first_filing``; null when EDGAR
    has none). A CIK cannot be a security's issuer before it (``research.panel.company_keys``:
    Alphabet before 2015, a Massive record giving an old line a later company's CIK). Reads
    the cached submissions; fetches only documents not cached yet."""
    from veyra.sec.client import SecClient

    with SecClient() as client, ThreadPoolExecutor(max_workers=workers) as ex:
        docs = ex.map(lambda c: first_filing(submissions_page(client, f"CIK{c}.json")), ciks)
        return pl.DataFrame(
            {"cik": ciks, "filer_since": list(docs)},
            schema={"cik": pl.String, "filer_since": pl.Date},
        )


def _members() -> list[str]:
    """Securities that were ever universe members: the only ones fundamentals are used for."""
    u = pl.read_parquet(config.universe_path(),
                        columns=["security_id", "member"])  # fmt: skip
    return u.filter(pl.col("member"))["security_id"].unique().to_list()


def build() -> pl.DataFrame:
    """CIKs of every security that was ever a universe member, with each CIK's first EDGAR
    filing (``filer_since``)."""
    tm = pl.read_parquet(
        config.DATA_DIR / "clean" / "ticker_map.parquet",
        columns=["security_id", "ticker", "start_date", "end_date"],
    )
    seen = (
        _monthly()
        .join(tm, on="ticker")
        .filter(pl.col("date").is_between(pl.col("start_date"), pl.col("end_date")))
        .group_by("security_id", "cik")
        .agg(
            pl.col("date").n_unique().alias("months"),
            pl.col("date").min().alias("first"),
            pl.col("date").max().alias("last"),
            pl.col("name").drop_nulls().unique().alias("names"),
        )
    )
    master = (
        cik_overrides.apply(
            pl.read_parquet(
                config.DATA_DIR / "clean" / "security_master.parquet",
                columns=["security_id", "cik"],
            )
        )
        .with_columns(_norm("cik").alias("cik"))
        .drop_nulls()
        .with_columns(pl.lit(True).alias("master"))
    )
    cand = (
        seen.join(master, on=["security_id", "cik"], how="full", coalesce=True)
        .with_columns(pl.col("master").fill_null(False), pl.col("months").fill_null(0))
        .filter(pl.col("master") | (pl.col("months") >= MIN_MONTHS))
        .filter(pl.col("security_id").is_in(_members()))
    )
    allc = sorted(cand["cik"].unique().to_list())
    log.info("security CIKs: checking the EDGAR names of %d CIKs", len(allc))
    names = edgar_names(allc)
    # a master CIK seen in no monthly record (so no name to check) is kept, and so is one
    # set by hand (``clean.cik_overrides``)
    reviewed = set(cik_overrides.table().drop_nulls().iter_rows())
    ok = [
        (m and (not ns or (s, c) in reviewed)) or names_match(ns or [], names[c])
        for s, c, m, ns in cand.select("security_id", "cik", "master", "names").iter_rows()
    ]
    out = cand.with_columns(pl.Series("name_ok", ok)).sort("security_id", "first")
    rej = out.filter(~pl.col("name_ok"))
    log.info("security CIKs: %d rejected on name (%d master)", rej.height,
             rej["master"].sum())  # fmt: skip
    out = reviewed_rows(out.filter(pl.col("name_ok")).drop("name_ok"), tm)
    none = sorted(set(_members()) - set(out["security_id"].to_list()))
    if none:  # banks that file with their regulator, or a master nobody has found yet
        log.warning("security CIKs: %d members without any CIK: %s", len(none), ", ".join(none))
    out = out.join(filer_since(out["cik"].unique().sort().to_list()), on="cik", how="left")
    write_parquet_atomic(out, PATH)
    return out


def reviewed_rows(out: pl.DataFrame, tm: pl.DataFrame) -> pl.DataFrame:
    """Apply the hand lists of ``clean.cik_overrides`` to the checked (security, CIK) rows:
    drop ``CIK_REJECTS`` pairs, and replace every row of a ``DATED_CIKS`` security with its
    dated rows (``dated`` true; ``first``/``last`` the exact filing-date window; ``master``
    where the CIK is the security's master; ``names`` those of the replaced rows). Both lists
    follow the identity re-cut (``cik_overrides.with_recut``), except where a moved row
    contradicts the new security's own master CIK: the hand list names the old line's company,
    and the line a break hands over to is often the very company the pair was rejected for
    (Antero Midstream Corp lost its only CIK that way)."""
    masters = out.filter(pl.col("master")).select("security_id", "cik", pl.lit(True).alias("m"))
    named = cik_overrides.rejects()
    moved = cik_overrides.with_recut(named, tm).join(named, on=["security_id", "cik"], how="anti")
    rj = pl.concat([named, moved.join(masters, on=["security_id", "cik"], how="anti")])
    n0 = out.height
    out = out.join(rj, on=["security_id", "cik"], how="anti")
    named = cik_overrides.dated()
    dt = cik_overrides.with_recut(named, tm).filter(
        pl.col("security_id").is_in(out["security_id"].unique().implode())
    )
    agree = dt.join(masters, on=["security_id", "cik"], how="semi")["security_id"].unique()
    dt = dt.filter(
        pl.col("security_id").is_in(named["security_id"].unique().implode())
        | pl.col("security_id").is_in(agree.implode())
    )
    called = (
        out.select("security_id", pl.col("names").cast(pl.List(pl.String)))
        .explode("names")
        .drop_nulls()
        .group_by("security_id")
        .agg(pl.col("names").unique().sort())
    )
    dt = (
        dt.join(masters, on=["security_id", "cik"], how="left")
        .join(called, on="security_id", how="left")
        .with_columns(
            pl.col("m").fill_null(False).alias("master"),
            pl.lit(0, out.schema.get("months", pl.UInt32)).alias("months"),
            pl.col("names").fill_null(pl.lit([], pl.List(pl.String))),
            pl.lit(True).alias("dated"),
        )
        .drop("m")
    )
    kept = out.filter(~pl.col("security_id").is_in(dt["security_id"].unique().implode()))
    log.info("security CIKs: %d pairs rejected by hand, %d dated rows for %d securities",
             n0 - out.height, dt.height, dt["security_id"].n_unique())  # fmt: skip
    return pl.concat(
        [kept.with_columns(pl.lit(False).alias("dated")), dt.select(kept.columns + ["dated"])],
        how="vertical_relaxed",
    ).sort("security_id", "first")


BEFORE_DAYS = 92  # a predecessor's filings are used from this long before its first month
AFTER_DAYS = 120  # ... until this long after its last month (its final 10-K)


def for_ids(ids: list[str]) -> list[list[tuple[str, date | None, date | None]]]:
    """CIKs of each security, in ``ids`` order, as (cik, first, last) availability bounds:
    any CIK other than the master only around the months it was the security's
    (``BEFORE_DAYS``, ``AFTER_DAYS``), since a predecessor can go on filing as another
    company (Alcoa Inc. became Arconic when Alcoa Corp. took the AA ticker); the master CIK
    unbounded, or, for a line that carried another CIK before its master while another line
    among ``ids`` carried the master (a merger joined two companies under the master), from
    the day after that CIK's last month: Johnson Controls reads Tyco's filings only from
    the 2016 merger.

    Securities among ``ids`` that share a master CIK (lines of one company) pool their CIK
    histories: the snapshots know Google Inc.'s CIK only for GOOG, not for GOOGL. A line
    takes another line's CIK only if it carried no other CIK over that CIK's months, so two
    companies a merger later put under one CIK do not read each other's filings (ACE and
    Chubb Corp before 2016). This is the point-in-time company of
    ``research.panel.company_keys``. Only ``ids`` pool, so a preferred share of an acquired
    company does not lend the acquirer its CIK."""
    df = pl.read_parquet(PATH) if PATH.exists() else build()
    return _bounds(df, ids)


def _bounds(df: pl.DataFrame, ids: list[str]) -> list[list[tuple[str, date | None, date | None]]]:
    """``for_ids`` on a ``security_ciks`` table. Rows marked ``dated`` (``DATED_CIKS``: a
    security with two issuers in its life) keep their exact window, master or not, and are
    neither pooled nor bound the master. A window counts from its CIK's first EDGAR filing
    (``filer_since``, when present)."""
    df = df.filter(pl.col("security_id").is_in(ids))
    if "dated" not in df.columns:
        df = df.with_columns(pl.lit(False).alias("dated"))
    if "filer_since" not in df.columns:
        df = df.with_columns(pl.lit(None, pl.Date).alias("filer_since"))
    df = df.with_columns(pl.col("dated").fill_null(False))
    dated = df.filter(pl.col("dated"))
    df = df.filter(~pl.col("dated")).with_columns(
        # a window starts no earlier than its CIK's first filing
        pl.when(pl.col("first").is_not_null() & pl.col("filer_since").is_not_null())
        .then(pl.max_horizontal("first", "filer_since"))
        .otherwise(pl.col("first"))
        .alias("first")
    )
    df = df.filter(
        pl.col("first").is_null() | pl.col("last").is_null() | (pl.col("first") <= pl.col("last"))
    )
    master = df.filter(pl.col("master")).select("security_id", pl.col("cik").alias("company"))
    df = df.join(master, on="security_id", how="left").with_columns(
        pl.col("company").fill_null(pl.col("security_id"))
    )
    rows: dict[str, list[tuple]] = {}
    company: dict[str, str] = {}
    for sid, cik, first, last, is_master, co in df.select(
        "security_id", "cik", "first", "last", "master", "company"
    ).iter_rows():
        rows.setdefault(sid, []).append((cik, first, last, bool(is_master)))
        company[sid] = co
    lines: dict[str, list[str]] = {}
    for sid, co in company.items():
        lines.setdefault(co, []).append(sid)

    def other_at(sid: str, cik: str, first, last) -> bool:
        """Whether ``sid`` carried a CIK other than ``cik`` over [first, last]."""
        for c, f, l_, _ in rows[sid]:
            if c == cik or f is None or l_ is None:
                continue
            if f <= last and l_ >= first:
                return True
        return False

    m: dict[str, set[tuple]] = {}
    for sid, own in rows.items():
        out = m.setdefault(sid, set())
        mc = next((c for c, _, _, is_m in own if is_m), None)
        # the master: from the day after the last other CIK that ended before it, if
        # another line carried the master CIK over those months (the master was then
        # another company: a merger); a subsidiary's or an old filer's window before a
        # master that filed all along (Chesapeake, Spire, McClatchy) leaves it open
        if mc is not None:
            starts = [f for c, f, _, _ in own if c == mc and f is not None]
            lo = None
            if starts:
                prev = [(f, l_) for c, f, l_, _ in own if c != mc and l_ is not None
                        and f is not None and l_ < min(starts)]  # fmt: skip
                held = [(f, l_) for t in lines[company[sid]] if t != sid
                        for c, f, l_, _ in rows[t]
                        if c == mc and f is not None and l_ is not None]  # fmt: skip
                if any(f <= l2 and l_ >= f2 for f, l_ in prev for f2, l2 in held):
                    lo = max(l_ for _, l_ in prev) + timedelta(days=1)
            out.add((mc, lo, None))
        # every other CIK: own windows and the windows of lines of the same company that
        # carried it while this line carried no other CIK
        pool: dict[str, list[tuple]] = {}
        for t in lines[company[sid]]:
            for c, f, l_, is_m in rows[t]:
                if c == mc or is_m:
                    continue
                if t != sid and f is not None and l_ is not None and other_at(sid, c, f, l_):
                    continue
                pool.setdefault(c, []).append((f, l_))
        for c, ws in pool.items():
            fs = [f for f, _ in ws]
            ls = [l_ for _, l_ in ws]
            if any(f is None for f in fs) or any(l_ is None for l_ in ls):
                out.add((c, None, None))
            else:
                out.add((c, min(fs) - timedelta(days=BEFORE_DAYS),
                         max(ls) + timedelta(days=AFTER_DAYS)))  # fmt: skip
    for sid, cik, lo, hi in dated.select("security_id", "cik", "first", "last").iter_rows():
        m.setdefault(sid, set()).add((cik, lo, hi))
    return [sorted(m.get(i, ()), key=lambda t: (t[0], t[1] or date.min)) for i in ids]
