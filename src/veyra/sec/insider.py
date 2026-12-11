"""Insider transactions (SEC Forms 3, 4 and 5), point in time.

**Source.** The SEC's "Insider Transactions Data Sets"
(``sec.gov/data-research/sec-markets-data/insider-transactions-data-sets``): one zip per
calendar quarter of filing, January 2006 onward, flattened from the XML of every Form 3, 4
and 5 (and their amendments) filed on EDGAR, for all issuers. Each zip holds tab-separated
SUBMISSION (one row per filing: form, filing date, issuer), REPORTINGOWNER (one row per
owner of a filing; joint filings have several), NONDERIV_TRANS / DERIV_TRANS (Table I and II
transaction lines), NONDERIV_HOLDING / DERIV_HOLDING (holdings reported without a
transaction, mostly Form 3), FOOTNOTES and OWNER_SIGNATURE. Values are as filed: amendments
are separate filings and nothing is revised in place. The zips are kept untouched in
``data/raw/sec/insider/YYYYqN_form345.zip``; the download skips quarters on disk. Electronic
Form 4 filing began mid-2003, but the data sets start in 2006, so 2004-2005 are not covered.

**Output** (``build``):

- ``data/clean/sec/insider_trades.parquet``: one row per transaction line (Table I and II),
  with the filing's form, amendment flag, issuer, reporting owner(s) and relationship,
  transaction code, acquired/disposed, shares, price, shares owned after, direct/indirect,
  the derivative's underlying, the Rule 10b5-1 indicators, and the dates below.
- ``data/clean/sec/insider_holdings.parquet``: holding lines (no transaction), same keys.
- ``data/clean/sec/insider_owners.parquet``: every reporting owner of every filing.

**Point in time.** ``accepted`` is EDGAR's acceptance time (UTC), joined on accession number
from ``data/clean/sec/filings.parquet`` (the submissions of the companies we use). ``known``
is the first date whose session can use the filing, ``veyra.sec.filings.known_from``: the
acceptance date if accepted before 15:30 New York time, else the next day (weekends and
holidays roll forward when joined to sessions). Where the acceptance time is unknown (issuers
outside our CIK list, or filings older than the submissions pages we keep), ``known`` is the
filing date plus one day; it is never before the filing date. That is exact for late filings and conservative otherwise: EDGAR
dates Section 16 filings accepted up to 22:00 ET with the same day. Amendments (``3/A``,
``4/A``, ``5/A``) are kept as separate rows with their own dates and never overwrite the
original; most re-report the whole form, so counting both double-counts (filter on
``amendment``). The data sets themselves are published only after each quarter ends; a live
strategy would need EDGAR's real-time feed to see filings at ``accepted``.

**Joint filings.** A filing can list several reporting owners (a fund and its general
partner, a family trust and its trustee). Lines are not repeated per owner: ``owner_cik`` /
``owner_name`` are the first owner listed, ``n_owners`` counts them and the relationship
flags are true if any owner has the role. Every owner is in ``insider_owners.parquet``.

**Rule 10b5-1.** ``aff10b5one`` is the filing-level checkbox added to Forms 4 and 5 from
April 2023 (transactions under a plan meant to satisfy Rule 10b5-1(c)); null before, or when
not answered. ``plan_fn`` is true when a footnote attached to the line, or the filing's
remarks, mentions 10b5-1, which is how plans were disclosed before 2023; it is a text match
and also fires on "not pursuant to a 10b5-1 plan".

**Caveats.** Values are as typed by filers: a few prices are off by orders of magnitude, about
150 lines have transaction dates before 1990 and a few thousand after the filing date. One
execution can be one line (common before 2009) or many executions one line at a weighted
price, so count filings or sum shares, not lines. Foreign private issuers are exempt from
Section 16 and file nothing. Joint filings: filter on ``insider_owners`` to find every
filing an owner is on, not on ``owner_cik``. The latest quarter is posted only after it
ends, so the table trails EDGAR by up to three months.

**Securities.** ``in_universe`` marks issuers among the CIKs of securities ever in the
universe; ``with_security`` maps rows to ``security_id`` through ``veyra.sec.ciks.for_ids``
(a predecessor CIK counts only around the months it was the security's; both share classes
of one company get the same rows).
"""

from __future__ import annotations

import io
import logging
import re
import zipfile
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic

log = logging.getLogger(__name__)

PAGE_URL = "https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets"
SEC_URL = "https://www.sec.gov"
RAW_DIR = config.RAW_DIR / "sec" / "insider"
CLEAN_DIR = config.DATA_DIR / "clean" / "sec"
TRADES_PATH = CLEAN_DIR / "insider_trades.parquet"
HOLDINGS_PATH = CLEAN_DIR / "insider_holdings.parquet"
OWNERS_PATH = CLEAN_DIR / "insider_owners.parquet"

_LINK = re.compile(r'href="(/files/[^"]*?/(\d{4}q[1-4])_form345\.zip)"')
_PLAN = r"(?i)10\s*b\s*-?\s*5\s*-?\s*1"  # 10b5-1, 10b-5-1, 10b5 1, 10b51
DATE_FMT = "%d-%b-%Y"  # 31-MAR-2006

# --------------------------------------------------------------------------- download


def quarter_links(client) -> dict[str, str]:
    """``{"2006q1": url, ...}`` from the data sets page (the folder differs by quarter)."""
    page = client.get_bytes(PAGE_URL).decode("utf-8", "replace")
    links = {q: SEC_URL + path for path, q in _LINK.findall(page)}
    if not links:
        raise RuntimeError(f"no quarterly zips found on {PAGE_URL}: page layout changed?")
    return dict(sorted(links.items()))


def zip_path(quarter: str) -> Path:
    return RAW_DIR / f"{quarter}_form345.zip"


def download(quarters: list[str] | None = None, force: bool = False) -> list[Path]:
    """Download the quarterly zips (all listed, or ``quarters``) not yet on disk.

    Files are written whole (temp file, then rename), so an interrupted run resumes cleanly.
    ``force`` re-downloads, e.g. a quarter the SEC re-posted."""
    from veyra.sec.client import SecClient

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    with SecClient(max_rps=4) as client:
        links = quarter_links(client)
        todo = [q for q in links if quarters is None or q in quarters]
        for q in todo:
            path = zip_path(q)
            if path.exists() and not force:
                continue
            body = client.get_bytes(links[q])
            zipfile.ZipFile(io.BytesIO(body)).testzip()  # a truncated body raises here
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(body)
            tmp.replace(path)
            log.info("insider: %s (%.1f MB)", q, len(body) / 1e6)
    return [zip_path(q) for q in todo]


def downloaded() -> list[Path]:
    return sorted(RAW_DIR.glob("*_form345.zip"))


# --------------------------------------------------------------------------- parse


def _read(z: zipfile.ZipFile, name: str) -> pl.DataFrame:
    """One table of a quarter, every column as a string."""
    return pl.read_csv(
        z.read(name),
        separator="\t",
        infer_schema=False,
        quote_char=None,
        encoding="utf8-lossy",
        truncate_ragged_lines=True,
    )


def _date(col: str) -> pl.Expr:
    return pl.col(col).str.strip_chars().str.to_date(DATE_FMT, strict=False)


def _num(col: str) -> pl.Expr:
    return pl.col(col).str.strip_chars().cast(pl.Float64, strict=False)


def _flag(col: str) -> pl.Expr:
    """'1'/'true' -> True, '0'/'false' -> False, else null."""
    c = pl.col(col).str.strip_chars().str.to_lowercase()
    return pl.when(c.is_in(["1", "true"])).then(True).when(c.is_in(["0", "false"])).then(False)


def _ensure(df: pl.DataFrame, cols: list[str]) -> pl.DataFrame:
    """Add any of ``cols`` the file lacks as nulls (columns vary a little across years)."""
    miss = [c for c in cols if c not in df.columns]
    return df.with_columns(pl.lit(None, pl.String).alias(c) for c in miss) if miss else df


def submissions(sub: pl.DataFrame) -> pl.DataFrame:
    """SUBMISSION -> one row per filing."""
    sub = _ensure(sub, ["PERIOD_OF_REPORT", "DATE_OF_ORIG_SUB", "ISSUERNAME",
                        "ISSUERTRADINGSYMBOL", "NOT_SUBJECT_SEC16", "REMARKS"])  # fmt: skip
    form = pl.col("DOCUMENT_TYPE").str.strip_chars()
    return sub.select(
        pl.col("ACCESSION_NUMBER").str.strip_chars().alias("accn"),
        form.alias("form"),
        form.str.ends_with("/A").alias("amendment"),
        _date("FILING_DATE").alias("filed"),
        _date("PERIOD_OF_REPORT").alias("period"),
        _date("DATE_OF_ORIG_SUB").alias("orig_filed"),
        pl.col("ISSUERCIK").str.strip_chars().str.zfill(10).alias("issuer_cik"),
        pl.col("ISSUERNAME").str.strip_chars().alias("issuer_name"),
        pl.col("ISSUERTRADINGSYMBOL").str.strip_chars().str.to_uppercase().alias("issuer_ticker"),
        _flag("NOT_SUBJECT_SEC16").alias("not_subject_sec16"),
        (_flag("AFF10B5ONE") if "AFF10B5ONE" in sub.columns else pl.lit(None, pl.Boolean)).alias(
            "aff10b5one"
        ),
        pl.col("REMARKS").str.contains(_PLAN).fill_null(False).alias("remarks_plan"),
    )


def owners(own: pl.DataFrame) -> pl.DataFrame:
    """REPORTINGOWNER -> one row per (filing, owner), relationships as flags. The relationship
    field joins roles with commas ("Director,Officer"); 2006-era files sometimes run "Other"
    on without one ("OfficerOther"), hence substring tests."""
    own = _ensure(own, ["RPTOWNERNAME", "RPTOWNER_RELATIONSHIP", "RPTOWNER_TITLE", "RPTOWNER_TXT"])
    rel = pl.col("RPTOWNER_RELATIONSHIP").fill_null("")
    return own.with_row_index("order").select(
        pl.col("ACCESSION_NUMBER").str.strip_chars().alias("accn"),
        "order",
        pl.col("RPTOWNERCIK").str.strip_chars().str.zfill(10).alias("owner_cik"),
        pl.col("RPTOWNERNAME").str.strip_chars().alias("owner_name"),
        rel.str.contains("Director").alias("is_director"),
        rel.str.contains("Officer").alias("is_officer"),
        rel.str.contains("TenPercentOwner").alias("is_ten_pct"),
        rel.str.contains("Other").alias("is_other"),
        pl.col("RPTOWNER_TITLE").str.strip_chars().alias("officer_title"),
        pl.col("RPTOWNER_TXT").str.strip_chars().alias("other_text"),
    )


def _per_filing_owner(own: pl.DataFrame) -> pl.DataFrame:
    """Owners collapsed to one row per filing: first owner listed, any-owner role flags."""
    return (
        own.sort("order")
        .group_by("accn", maintain_order=True)
        .agg(
            pl.col("owner_cik").first(),
            pl.col("owner_name").first(),
            pl.len().cast(pl.Int16).alias("n_owners"),
            pl.col("is_director").any(),
            pl.col("is_officer").any(),
            pl.col("is_ten_pct").any(),
            pl.col("is_other").any(),
            pl.col("officer_title").drop_nulls().first(),
            pl.col("other_text").drop_nulls().first(),
        )
    )


def _plan_lines(lines: pl.DataFrame, fns: pl.DataFrame) -> pl.Series:
    """Per line: does any footnote it references mention 10b5-1?"""
    fn_cols = [c for c in lines.columns if c.endswith("_FN")]
    if not fn_cols or fns.is_empty():
        return pl.Series("plan_fn", [False] * lines.height)
    plan = (
        fns.select(
            pl.col("ACCESSION_NUMBER").str.strip_chars().alias("accn"),
            pl.col("FOOTNOTE_ID").str.strip_chars().alias("fn"),
            pl.col("FOOTNOTE_TXT").str.contains(_PLAN).fill_null(False).alias("hit"),
        )
        .filter("hit")
        .unique(["accn", "fn"])
    )
    refs = (
        lines.with_row_index("i")
        .select(
            "i",
            pl.col("ACCESSION_NUMBER").str.strip_chars().alias("accn"),
            pl.concat_str([pl.col(c).fill_null("") for c in fn_cols], separator=",")
            .str.extract_all(r"F\d+")
            .alias("fn"),
        )
        .explode("fn")
        .drop_nulls("fn")
        .join(plan, on=["accn", "fn"], how="semi")
    )
    return (
        pl.int_range(lines.height, dtype=pl.UInt32, eager=True)
        .is_in(refs["i"].implode())
        .alias("plan_fn")
    )


def _lines(raw: pl.DataFrame, derivative: bool, trans: bool, fns: pl.DataFrame) -> pl.DataFrame:
    """A NONDERIV_/DERIV_ TRANS/HOLDING table -> clean line rows."""
    sk = [c for c in raw.columns if c.endswith("_SK")][0]
    ex = "EXCERCISE_DATE" if "EXCERCISE_DATE" in raw.columns else "EXERCISE_DATE"
    raw = _ensure(raw, [
        "SECURITY_TITLE", "TRANS_FORM_TYPE", "SHRS_OWND_FOLWNG_TRANS", "VALU_OWND_FOLWNG_TRANS",
        "DIRECT_INDIRECT_OWNERSHIP", "NATURE_OF_OWNERSHIP", "TRANS_DATE", "DEEMED_EXECUTION_DATE",
        "TRANS_CODE", "TRANS_ACQUIRED_DISP_CD", "TRANS_SHARES", "TRANS_PRICEPERSHARE",
        "EQUITY_SWAP_INVOLVED", "TRANS_TIMELINESS", "CONV_EXERCISE_PRICE", ex, "EXPIRATION_DATE",
        "UNDLYNG_SEC_TITLE", "UNDLYNG_SEC_SHARES",
    ])  # fmt: skip
    cols = [
        pl.col("ACCESSION_NUMBER").str.strip_chars().alias("accn"),
        pl.col(sk).cast(pl.Int64, strict=False).alias("line_sk"),
        pl.lit(derivative).alias("derivative"),
        pl.col("SECURITY_TITLE").str.strip_chars().alias("security_title"),
        pl.col("TRANS_FORM_TYPE").str.strip_chars().alias("trans_form_type"),
        _num("SHRS_OWND_FOLWNG_TRANS").alias("shares_after"),
        _num("VALU_OWND_FOLWNG_TRANS").alias("value_after"),
        pl.col("DIRECT_INDIRECT_OWNERSHIP").str.strip_chars().str.to_uppercase().alias("ownership"),
        pl.col("NATURE_OF_OWNERSHIP").str.strip_chars().alias("nature"),
    ]
    if trans:
        cols += [
            _date("TRANS_DATE").alias("trans_date"),
            _date("DEEMED_EXECUTION_DATE").alias("deemed_date"),
            pl.col("TRANS_CODE").str.strip_chars().str.to_uppercase().alias("code"),
            pl.col("TRANS_ACQUIRED_DISP_CD").str.strip_chars().str.to_uppercase().alias("acq_disp"),
            _num("TRANS_SHARES").alias("shares"),
            _num("TRANS_PRICEPERSHARE").alias("price"),
            _flag("EQUITY_SWAP_INVOLVED").alias("equity_swap"),
            pl.col("TRANS_TIMELINESS").str.strip_chars().str.to_uppercase().alias("timeliness"),
        ]
    if derivative:
        cols += [
            _num("CONV_EXERCISE_PRICE").alias("exercise_price"),
            _date(ex).alias("exercisable_date"),
            _date("EXPIRATION_DATE").alias("expiration_date"),
            pl.col("UNDLYNG_SEC_TITLE").str.strip_chars().alias("underlying_title"),
            _num("UNDLYNG_SEC_SHARES").alias("underlying_shares"),
        ]
    out = raw.select(cols)
    return out.with_columns(_plan_lines(raw, fns)) if trans else out


TRADE_SCHEMA = {
    "accn": pl.String, "line_sk": pl.Int64, "derivative": pl.Boolean,
    "security_title": pl.String, "trans_date": pl.Date, "deemed_date": pl.Date,
    "trans_form_type": pl.String, "code": pl.String, "acq_disp": pl.String,
    "shares": pl.Float64, "price": pl.Float64, "shares_after": pl.Float64,
    "value_after": pl.Float64, "ownership": pl.String, "nature": pl.String,
    "equity_swap": pl.Boolean, "timeliness": pl.String, "exercise_price": pl.Float64,
    "exercisable_date": pl.Date, "expiration_date": pl.Date, "underlying_title": pl.String,
    "underlying_shares": pl.Float64, "plan_fn": pl.Boolean,
}  # fmt: skip
HOLDING_SCHEMA = {
    k: v
    for k, v in TRADE_SCHEMA.items()
    if k
    not in {"trans_date", "deemed_date", "code", "acq_disp", "shares", "price", "equity_swap",
            "timeliness", "plan_fn"}
}  # fmt: skip


def _conform(df: pl.DataFrame, schema: dict) -> pl.DataFrame:
    return df.select(
        [
            (pl.col(c) if c in df.columns else pl.lit(None)).cast(t).alias(c)
            for c, t in schema.items()
        ]
    )


def parse_tables(tables: dict[str, pl.DataFrame]) -> dict[str, pl.DataFrame]:
    """One quarter's raw tables (name -> all-string frame) -> ``trades``, ``holdings`` and
    ``owners`` with the filing and owner fields attached (no acceptance times yet)."""
    empty = pl.DataFrame()
    fns = tables.get("FOOTNOTES", empty)
    sub = submissions(tables["SUBMISSION"])
    own = owners(tables["REPORTINGOWNER"])
    per = _per_filing_owner(own)

    def lines(names: list[str], trans: bool, schema: dict) -> pl.DataFrame:
        parts = [
            _conform(_lines(tables[n], n.startswith("DERIV"), trans, fns), schema)
            for n in names
            if n in tables and tables[n].height
        ]
        df = pl.concat(parts) if parts else pl.DataFrame(schema=schema)
        df = df.join(sub, on="accn", how="inner").join(per, on="accn", how="left")
        if trans:
            df = df.with_columns(pl.col("plan_fn") | pl.col("remarks_plan"))
        return df.drop("remarks_plan")

    return {
        "trades": lines(["NONDERIV_TRANS", "DERIV_TRANS"], True, TRADE_SCHEMA),
        "holdings": lines(["NONDERIV_HOLDING", "DERIV_HOLDING"], False, HOLDING_SCHEMA),
        "owners": own.join(sub.select("accn", "issuer_cik", "form", "filed"), on="accn"),
    }


TABLES = (
    "SUBMISSION", "REPORTINGOWNER", "NONDERIV_TRANS", "DERIV_TRANS", "NONDERIV_HOLDING",
    "DERIV_HOLDING", "FOOTNOTES",
)  # fmt: skip


def parse_zip(path: Path) -> dict[str, pl.DataFrame]:
    with zipfile.ZipFile(path) as z:
        names = {n.removesuffix(".tsv").upper(): n for n in z.namelist() if n.endswith(".tsv")}
        tables = {t: _read(z, names[t]) for t in TABLES if t in names}
    return parse_tables(tables)


# --------------------------------------------------------------------------- point in time


def add_known(df: pl.DataFrame, accepted: pl.DataFrame) -> pl.DataFrame:
    """Attach ``accepted`` (UTC, from ``accepted``: accn -> accepted) and ``known``: the
    15:30-ET rule on acceptance, else the filing date plus one day. A few hundred filings
    carry a filing date days after their acceptance (held before dissemination); those
    count from the filing date."""
    from veyra.sec.filings import known_from

    acc = accepted.select("accn", "accepted").drop_nulls().unique("accn")
    return df.join(acc, on="accn", how="left").with_columns(
        pl.when(pl.col("accepted").is_not_null())
        .then(pl.max_horizontal(known_from(pl.col("accepted")), pl.col("filed")))
        .otherwise(pl.col("filed") + pl.duration(days=1))
        .alias("known")
    )


def _acceptance() -> pl.DataFrame:
    from veyra.sec.filings import FILINGS_PATH

    if not FILINGS_PATH.exists():
        log.warning("insider: %s missing; every known date falls back to filed + 1", FILINGS_PATH)
        return pl.DataFrame(schema={"accn": pl.String, "accepted": pl.Datetime("us", "UTC")})
    return pl.read_parquet(FILINGS_PATH, columns=["accn", "accepted"])


def universe_ciks() -> set[str]:
    from veyra.sec import ciks as sec_ciks

    if not sec_ciks.PATH.exists():
        return set()
    return set(pl.read_parquet(sec_ciks.PATH, columns=["cik"])["cik"].to_list())


# --------------------------------------------------------------------------- build


def build(paths: list[Path] | None = None) -> dict[str, pl.DataFrame]:
    """Parse every downloaded quarter (or ``paths``) and write the three tables."""
    paths = downloaded() if paths is None else paths
    if not paths:
        raise RuntimeError(f"no insider zips in {RAW_DIR}: run download() first")
    parts: dict[str, list[pl.DataFrame]] = {"trades": [], "holdings": [], "owners": []}
    for p in paths:
        for k, v in parse_zip(p).items():
            parts[k].append(v)
        log.info("insider: parsed %s", p.name)
    acc = _acceptance()
    ours = universe_ciks()
    out = {}
    for k, frames in parts.items():
        df = pl.concat(frames, how="vertical_relaxed")
        # a filing appears in one quarter only; guard against a re-posted overlap anyway
        if k == "owners":
            df = df.unique(["accn", "owner_cik"], keep="first", maintain_order=True).drop("order")
        else:
            df = df.unique(["accn", "derivative", "line_sk"], keep="first", maintain_order=True)
        df = add_known(df, acc).with_columns(
            pl.col("issuer_cik").is_in(sorted(ours)).alias("in_universe")
        )
        first = ["accn", "form", "filed", "accepted", "known", "issuer_cik"]
        df = df.select(first + [c for c in df.columns if c not in first])
        out[k] = df.sort("issuer_cik", "known", "accn")
    write_parquet_atomic(out["trades"], TRADES_PATH)
    write_parquet_atomic(out["holdings"], HOLDINGS_PATH)
    write_parquet_atomic(out["owners"], OWNERS_PATH)
    t = out["trades"]
    log.info(
        "insider: %d trade lines, %d holdings, %d filings; acceptance time for %.1f%%",
        t.height, out["holdings"].height, t["accn"].n_unique(),
        100 * t["accepted"].is_not_null().mean(),
    )  # fmt: skip
    return out


def update(force: bool = False) -> dict[str, pl.DataFrame]:
    """Download missing quarters, then rebuild the tables."""
    download(force=force)
    return build()


# --------------------------------------------------------------------------- securities


def security_map(ids: list[str] | None = None) -> pl.DataFrame:
    """(security_id, issuer_cik, lo, hi): which issuer CIK's filings count for a security and
    when (``veyra.sec.ciks.for_ids``; null bounds are open). Default: every security ever in
    the universe."""
    from veyra.sec import ciks as sec_ciks

    if ids is None:
        ids = pl.read_parquet(sec_ciks.PATH, columns=["security_id"])["security_id"].unique()
        ids = sorted(ids.to_list())
    rows = [
        (sid, cik, lo, hi)
        for sid, cs in zip(ids, sec_ciks.for_ids(ids), strict=True)
        for cik, lo, hi in cs
    ]
    return pl.DataFrame(
        rows,
        schema={"security_id": pl.String, "issuer_cik": pl.String, "lo": pl.Date, "hi": pl.Date},
        orient="row",
    )


def with_security(df: pl.DataFrame, smap: pl.DataFrame | None = None) -> pl.DataFrame:
    """Rows of ``df`` (with ``issuer_cik`` and ``known``) for securities, one per
    (row, security): a row maps to a security when its issuer CIK is one of the security's
    and ``known`` falls within that CIK's bounds. Unmapped rows are dropped."""
    smap = security_map() if smap is None else smap
    return (
        df.join(smap, on="issuer_cik", how="inner")
        .filter(
            (pl.col("lo").is_null() | (pl.col("known") >= pl.col("lo")))
            & (pl.col("hi").is_null() | (pl.col("known") <= pl.col("hi")))
        )
        .drop("lo", "hi")
    )


def load(columns: list[str] | None = None, since: date | None = None) -> pl.DataFrame:
    """The trades table, optionally a column subset and from a ``known`` date."""
    lf = pl.scan_parquet(TRADES_PATH)
    if since is not None:
        lf = lf.filter(pl.col("known") >= since)
    return (lf.select(columns) if columns else lf).collect()
