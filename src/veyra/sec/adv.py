"""Form ADV: investment-adviser filings, point in time, and a hedge-fund classification of
13F filers.

**Sources** (SEC, free; requests carry ``config.sec_user_agent()`` and stay under 5 a second):

- *Form ADV Part 1 data files* (``FOIA_PAGE``): every ADV filing of SEC-registered advisers
  (RIAs) from 2000-10-19 to 2024-12-31 and of exempt reporting advisers (ERAs) from
  2011-11-05, as CSV tables in three zips (``adv-filing-data-*.zip``, 1.4 GB, kept untouched
  in ``data/raw/sec/adv/``). Used: the base tables (identity, Items 5.D client types, 5.F
  assets under management, 7.B private funds), the 2011-2012 Item 5.D versions, Schedule D
  7.B.(1) (one row per private fund: type and gross asset value) and Item 1.D(3) CIKs.
- *Monthly registered-adviser rosters* (``ROSTER_PAGE``, ``ia{MMDDYY}.zip``) from 2025 on,
  where the filing files stop: one row per registered adviser with its latest ADV. Each
  roster counts as one pseudo-filing per adviser, dated by the file's ``Last-Modified``.

**Point in time.** A filing is public on the SEC's adviser site once submitted; it is
``known`` on the first session strictly after the submission date. A roster row is known the
session after the roster file was posted. Values are as filed (amendments are new filings;
nothing is overwritten).

**Classification** (``adv_filings.parquet``, per filing). Shares of regulatory assets under
management (RAUM):
- ``share_pooled``: pooled vehicles other than registered funds (Item 5.D(f): hedge, private
  equity and other private funds); ``share_ic``: registered investment companies and BDCs
  (5.D(d)+(e)). From 10/2017 these are dollar amounts over 5.F(2)(c); 2011-2017 they are the
  percent-of-AUM bands of the 2011 form (band midpoints); before 2011-11 the form only gave
  percent-of-*clients* bands (``share_basis = 'clients'``), a much weaker signal.
- ``hf_gav``, ``pf_gav``: gross asset value of the adviser's private funds that are hedge
  funds / all types (Schedule D 7.B.(1), 2011-11 on); ``hf_share = min(hf_gav / RAUM, 1)``
  (for ERAs, which report no RAUM, over ``pf_gav``).
- ``adviser_type``: ``hedge_fund`` if ``hf_share >= 0.5``; else ``private_fund`` if
  ``share_pooled >= 0.5`` or (ERA) private funds only; else ``mutual_fund`` if
  ``share_ic >= 0.5``; else ``other``. Before 2011-11 there is no fund type, so a pooled
  majority is ``private_fund`` (which there includes hedge funds).
  ``hf_any`` marks any reported hedge fund.

**13F link** (``adv_13f_map.parquet``). A 13F filer CIK is matched to an adviser CRD by (1)
the CIKs the adviser lists in Item 1.D(3) (from the 10/2017 form) or the roster's CIK, else
(2) an exact match of normalised names (legal or business name against any name the 13F
filer used; word order ignored), kept only when the name points at one CRD and the filer's
largest 13F portfolio is at most ``MAX_13F_TO_RAUM`` times the adviser's largest RAUM. The link is an identity fitted on the
whole history (like the 13F CUSIP map); classifications are point in time:
``filer_class_13f.parquet`` gives each 13F filing the latest ADV filing known by the 13F
filing's ``known`` date (``adv_age_days`` says how old it was). Banks, insurers, pension
funds and broker-dealers that are not registered advisers do not match, by design.
"""

from __future__ import annotations

import csv
import io
import logging
import re
import zipfile
from collections.abc import Iterator
from datetime import UTC, date, datetime
from email.utils import parsedate_to_datetime
from pathlib import Path

import httpx
import polars as pl

from veyra import config
from veyra.alt.sponsors import download_file
from veyra.ingest.storage import write_parquet_atomic
from veyra.qa import nyse_calendar

log = logging.getLogger(__name__)

RAW = config.RAW_DIR / "sec" / "adv"
ROSTER_DIR = RAW / "roster"
MANIFEST = RAW / "manifest.parquet"
CLEAN = config.DATA_DIR / "clean" / "sec" / "adv"
FILINGS_PATH = CLEAN / "adv_filings.parquet"
CIKS_PATH = CLEAN / "adv_ciks.parquet"
MAP_PATH = CLEAN / "adv_13f_map.parquet"
CLASS_PATH = CLEAN / "filer_class_13f.parquet"

SEC_WWW = "https://www.sec.gov"
FOIA_PAGE = f"{SEC_WWW}/foia-services/frequently-requested-documents/form-adv-data"
ROSTER_PAGE = (
    f"{SEC_WWW}/data-research/sec-markets-data/"
    "information-about-registered-investment-advisers-exempt-reporting-advisers"
)
FILES = [
    "adv-filing-data-20001019-20111104.zip",
    "adv-filing-data-20111105-20241231-part1.zip",
    "adv-filing-data-20111105-20241231-part2.zip",
]
ROSTER_FROM = date(2025, 1, 1)
MAX_RPS = 5.0
HF_CUT = 0.5
MAX_13F_TO_RAUM = 3.0
STALE_DAYS = 730

# Percent bands -> midpoint. Pre-2011 and 2011 "clients" bands; 2011-2012 "AUM" bands.
BANDS = {
    "none": 0.0, "up to 10%": 0.05, "11-25%": 0.18, "26-50%": 0.38, "51-75%": 0.63,
    "76-99%": 0.875, "more than 75%": 0.875, ">75%": 0.875, "100%": 1.0,
    "up to 25%": 0.125, "up to 50%": 0.375, "up to 75%": 0.625,
}  # fmt: skip


# --------------------------------------------------------------------------------- download


def _client() -> httpx.Client:
    return httpx.Client(
        headers={"User-Agent": config.sec_user_agent()},
        follow_redirects=True,
        timeout=httpx.Timeout(600.0, connect=30.0),
    )


def roster_links(page_html: str) -> list[tuple[str, date]]:
    """Registered-adviser roster zips on the SEC page from ``ROSTER_FROM``: (url, date).
    File names are ``ia{MMDDYY}``, ``ia{MMDDYYYY}`` or ``ia{MMYYYY}`` with optional suffixes; exempt
    reporting adviser files are skipped."""
    out = {}
    for href in re.findall(r'href="([^"\s]+\.zip)\s*"', page_html):
        name = href.rsplit("/", 1)[-1].lower()
        if "exempt" in name:
            continue
        m = re.match(r"ia(\d{6}|\d{8})(?!\d)", name)
        if not m:
            continue
        g = m.group(1)
        try:
            if len(g) == 8:  # MMDDYYYY
                d = date(int(g[4:]), int(g[:2]), int(g[2:4]))
            elif g[2:4] == "20" and int(g[2:]) >= 2020:  # MMYYYY ('ia122025')
                d = date(int(g[2:]), int(g[:2]), 1)
            else:  # MMDDYY
                d = date(2000 + int(g[4:]), int(g[:2]), int(g[2:4]))
        except ValueError:
            continue
        if d >= ROSTER_FROM:
            url = href if href.startswith("http") else SEC_WWW + href
            out.setdefault(d, url)
    return sorted(((u, d) for d, u in out.items()), key=lambda x: x[1])


def download(rosters: bool = True) -> pl.DataFrame:
    """Fetch the three filing-data zips and the 2025+ monthly rosters (skipping files on
    disk) and rewrite the manifest."""
    import time

    with _client() as http:
        for name in FILES:
            download_file(f"{SEC_WWW}/files/{name}", RAW / name, http)
            time.sleep(1 / MAX_RPS)
        if rosters:
            r = http.get(ROSTER_PAGE)
            r.raise_for_status()
            for url, d in roster_links(r.text):
                dest = ROSTER_DIR / f"ia_{d:%Y%m%d}.zip"
                if dest.exists():
                    continue
                time.sleep(1 / MAX_RPS)
                h = http.head(url)
                lm = h.headers.get("last-modified")
                download_file(url, dest, http)
                if lm:
                    dest.with_suffix(".lastmod").write_text(lm, encoding="utf-8")
    return write_manifest()


def write_manifest() -> pl.DataFrame:
    rows = []
    for p in sorted(RAW.glob("*.zip")) + sorted(ROSTER_DIR.glob("*.zip")):
        lm = p.with_suffix(".lastmod")
        rows.append((p.relative_to(RAW).as_posix(), p.stat().st_size,
                     lm.read_text(encoding="utf-8").strip() if lm.exists() else None,
                     datetime.fromtimestamp(p.stat().st_mtime, UTC)))  # fmt: skip
    df = pl.DataFrame(
        rows,
        schema={
            "file": pl.String,
            "bytes": pl.Int64,
            "last_modified": pl.String,
            "fetched_at": pl.Datetime("us", "UTC"),
        },  # fmt: skip
        orient="row",
    )
    write_parquet_atomic(df, MANIFEST)
    return df


# --------------------------------------------------------------------------------- reading


def _members(prefix: str) -> list[tuple[Path, str]]:
    """(zip, member) of every CSV whose base name starts with ``prefix``."""
    out = []
    for z in FILES:
        p = RAW / z
        if not p.exists():
            continue
        with zipfile.ZipFile(p) as zf:
            for n in zf.namelist():
                if n.rsplit("/", 1)[-1].startswith(prefix) and n.lower().endswith(".csv"):
                    out.append((p, n))
    return out


def read_csv_columns(
    stream: io.IOBase, columns: dict[str, str], chunk: int = 200_000
) -> Iterator[pl.DataFrame]:
    """Stream a CSV (bytes) and yield frames of the wanted ``columns`` (source -> output
    name), all strings. Python's csv module is used because some ADV tables hold quoted line
    breaks and stray quotes that trip fast parsers. Missing columns come back null; rows
    with the wrong field count are skipped and counted in the log."""
    text = io.TextIOWrapper(stream, encoding="latin-1", newline="")
    r = csv.reader(text)
    try:
        header = [h.strip().lstrip("﻿").lstrip("ï»¿") for h in next(r)]
    except StopIteration:
        return
    idx = {out: (header.index(src) if src in header else None) for src, out in columns.items()}
    width = len(header)
    buf: dict[str, list] = {k: [] for k in idx}
    n = skipped = 0
    for row in r:
        if len(row) != width:
            skipped += 1
            continue
        for k, i in idx.items():
            v = row[i].strip() if i is not None else ""
            buf[k].append(v or None)
        n += 1
        if n >= chunk:
            yield pl.DataFrame(buf, schema={k: pl.String for k in idx})
            buf, n = {k: [] for k in idx}, 0
    if n:
        yield pl.DataFrame(buf, schema={k: pl.String for k in idx})
    if skipped:
        log.warning("adv: %d rows with a wrong field count left out", skipped)


def _read(prefix: str, columns: dict[str, str]) -> pl.DataFrame:
    frames = []
    for p, member in _members(prefix):
        with zipfile.ZipFile(p) as zf, zf.open(member) as f:
            frames.extend(read_csv_columns(f, columns))
    if not frames:
        return pl.DataFrame(schema={v: pl.String for v in columns.values()})
    return pl.concat(frames)


def num(e: pl.Expr) -> pl.Expr:
    """A number written with commas, spaces or a dollar sign -> Float64."""
    return e.str.replace_all(r"[,\s$]", "").cast(pl.Float64, strict=False)


def band(e: pl.Expr) -> pl.Expr:
    """A percent band ('Up to 10%', '26-50%', '>75%', ...) -> its midpoint."""
    return (
        e.str.strip_chars()
        .str.to_lowercase()
        .replace_strict(BANDS, default=None, return_dtype=pl.Float64)
    )


def parse_submitted(e: pl.Expr) -> pl.Expr:
    """'03/03/2006 05:20:46 PM' (or '1/7/2013 15:03') -> Datetime."""
    return pl.coalesce(
        e.str.to_datetime("%m/%d/%Y %I:%M:%S %p", strict=False),
        e.str.to_datetime("%m/%d/%Y %H:%M", strict=False),
        e.str.to_datetime("%m/%d/%Y", strict=False),
    )


BASE_COLS = {
    "FilingID": "filing_id", "FormVersion": "form_version", "DateSubmitted": "submitted",
    "1A": "legal_name", "1B1": "business_name", "1D": "sec_number", "1E1": "crd",
    "1F1-State": "state", "5F2a": "raum_disc", "5F2b": "raum_nondisc", "5F2c": "raum",
    "5D1d": "n_ic", "5D3d": "raum_ic", "5D3e": "raum_bdc", "5D1f": "n_pooled",
    "5D3f": "raum_pooled", "5D4": "old_ic", "5D6": "old_pooled", "7B": "private_funds",
}  # fmt: skip
V5D_COLS = {"FilingID": "filing_id", "5D2d": "v_ic", "5D2e": "v_bdc", "5D2f": "v_pooled"}
FUND_COLS = {"FilingID": "filing_id", "Fund Type": "fund_type", "Gross Asset Value": "gav"}
CIK_COLS = {"FilingID": "filing_id", "CIK": "cik"}


def base_filings() -> pl.DataFrame:
    """RIA filings (2000-2024) and ERA filings (2011-2024): identity and Item 5/7 fields."""
    ia = _read("IA_ADV_Base_A", BASE_COLS).with_columns(pl.lit("ria").alias("filer_kind"))
    era = _read("ERA_ADV_Base", BASE_COLS).with_columns(pl.lit("era").alias("filer_kind"))
    df = pl.concat([ia, era])
    v5d = _read("IA_ADV_5D_Versions", V5D_COLS).unique("filing_id")
    return df.join(v5d, on="filing_id", how="left")


def fund_totals() -> pl.DataFrame:
    """Per filing: private funds by type from Schedule D 7.B.(1)."""
    parts = []
    for prefix in ("IA_Schedule_D_7B1_", "ERA_Schedule_D_7B1_"):
        f = _read(prefix, FUND_COLS)
        parts.append(f)
    f = pl.concat(parts).with_columns(num(pl.col("gav")).alias("gav"))
    return f.group_by("filing_id").agg(
        pl.len().cast(pl.Int32).alias("n_private_funds"),
        (pl.col("fund_type") == "Hedge Fund").sum().cast(pl.Int32).alias("n_hedge_funds"),
        pl.col("gav").filter(pl.col("fund_type") == "Hedge Fund").sum().alias("hf_gav"),
        pl.col("gav").sum().alias("pf_gav"),
    )


def filing_ciks() -> pl.DataFrame:
    return pl.concat([_read("IA_1D3_CIK", CIK_COLS), _read("ERA_1D3_CIK", CIK_COLS)]).with_columns(
        pl.col("cik").str.replace_all(r"\D", "").cast(pl.Int64, strict=False)
    )


ROSTER_COLS = {
    "Organization CRD#": "crd", "SEC#": "sec_number", "CIK#": "cik",
    "Legal Name": "legal_name", "Primary Business Name": "business_name",
    "Main Office State": "state", "Latest ADV Filing Date": "latest_adv",
    "Form Version": "form_version", "5F(2)(a)": "raum_disc", "5F(2)(b)": "raum_nondisc",
    "5F(2)(c)": "raum", "5D(d)(1)": "n_ic", "5D(d)(3)": "raum_ic", "5D(e)(3)": "raum_bdc",
    "5D(f)(1)": "n_pooled", "5D(f)(3)": "raum_pooled", "7B": "private_funds",
}  # fmt: skip


def roster_filings() -> pl.DataFrame:
    """2025+ monthly rosters as pseudo-filings (``filing_id`` = 'R<date>-<crd>')."""
    frames = []
    for p in sorted(ROSTER_DIR.glob("ia_*.zip")):
        d = datetime.strptime(p.stem[3:], "%Y%m%d").date()
        lm = p.with_suffix(".lastmod")
        posted = parsedate_to_datetime(lm.read_text().strip()).date() if lm.exists() else d
        with zipfile.ZipFile(p) as zf:
            member = next(n for n in zf.namelist() if n.lower().endswith(".csv"))
            with zf.open(member) as f:
                for fr in read_csv_columns(f, ROSTER_COLS):
                    frames.append(fr.with_columns(
                        pl.lit(d).alias("roster_date"), pl.lit(max(posted, d)).alias("posted")
                    ))  # fmt: skip
    if not frames:
        return pl.DataFrame()
    df = pl.concat(frames)
    return df.with_columns(
        pl.format("R{}-{}", pl.col("roster_date").dt.strftime("%Y%m%d"), pl.col("crd")).alias(
            "filing_id"
        ),
        pl.lit("ria").alias("filer_kind"),
        pl.lit("roster").alias("source"),
    )


def classify(df: pl.DataFrame) -> pl.DataFrame:
    """Add share_ic, share_pooled, share_basis, hf_share, hf_any, adviser_type (see module
    docstring). Expects the numeric columns of ``build_filings``."""
    amounts = pl.col("raum_pooled").is_not_null() | pl.col("raum_ic").is_not_null()
    raum_ok = pl.col("raum").fill_null(0) > 0
    share_ic_amt = (pl.col("raum_ic").fill_null(0) + pl.col("raum_bdc").fill_null(0)) / pl.col(
        "raum"
    )
    share_pool_amt = pl.col("raum_pooled").fill_null(0) / pl.col("raum")
    v5d = pl.col("v_pooled").is_not_null() | pl.col("v_ic").is_not_null()
    old = pl.col("old_pooled").is_not_null() | pl.col("old_ic").is_not_null()
    df = df.with_columns(
        pl.when(amounts & raum_ok)
        .then(pl.lit("aum"))
        .when(v5d)
        .then(pl.lit("aum_band"))
        .when(old)
        .then(pl.lit("clients"))
        .alias("share_basis"),
    ).with_columns(
        pl.when(pl.col("share_basis") == "aum")
        .then(share_ic_amt.clip(0, 1))
        .when(pl.col("share_basis") == "aum_band")
        .then((pl.col("v_ic").fill_null(0) + pl.col("v_bdc").fill_null(0)).clip(0, 1))
        .when(pl.col("share_basis") == "clients")
        .then(pl.col("old_ic"))
        .alias("share_ic"),
        pl.when(pl.col("share_basis") == "aum")
        .then(share_pool_amt.clip(0, 1))
        .when(pl.col("share_basis") == "aum_band")
        .then(pl.col("v_pooled"))
        .when(pl.col("share_basis") == "clients")
        .then(pl.col("old_pooled"))
        .alias("share_pooled"),
        pl.when(raum_ok & pl.col("hf_gav").is_not_null())
        .then((pl.col("hf_gav") / pl.col("raum")).clip(0, 1))
        .when((pl.col("filer_kind") == "era") & (pl.col("pf_gav").fill_null(0) > 0))
        .then((pl.col("hf_gav").fill_null(0) / pl.col("pf_gav")).clip(0, 1))
        .when(pl.col("n_private_funds").is_not_null() & raum_ok)
        .then(pl.lit(0.0))
        .alias("hf_share"),
        (pl.col("n_hedge_funds").fill_null(0) > 0).alias("hf_any"),
    )
    era_pf = (pl.col("filer_kind") == "era") & (pl.col("n_private_funds").fill_null(0) > 0)
    return df.with_columns(
        pl.when(pl.col("hf_share") >= HF_CUT)
        .then(pl.lit("hedge_fund"))
        .when((pl.col("share_pooled") >= 0.5) | era_pf)
        .then(pl.lit("private_fund"))
        .when(pl.col("share_ic") >= 0.5)
        .then(pl.lit("mutual_fund"))
        .otherwise(pl.lit("other"))
        .alias("adviser_type")
    )


def _next_session(d: date) -> date:
    return nyse_calendar.next_session(d)


def build_filings() -> pl.DataFrame:
    base = base_filings().with_columns(pl.lit("filing_data").alias("source"))
    funds = fund_totals()
    df = base.join(funds, on="filing_id", how="left").with_columns(
        parse_submitted(pl.col("submitted")).alias("submitted")
    )
    df = df.with_columns(pl.col("submitted").dt.date().alias("filed"))
    ros = roster_filings()
    if ros.height:
        ros = ros.with_columns(
            pl.col("latest_adv").str.to_date("%m/%d/%Y", strict=False).alias("filed"),
            pl.col("posted").alias("_kdate"),
        )
        df = pl.concat([df, ros.drop("latest_adv", "roster_date", "posted")], how="diagonal")
    numeric = ["raum", "raum_disc", "raum_nondisc", "raum_ic", "raum_bdc", "raum_pooled",
               "n_ic", "n_pooled"]  # fmt: skip
    df = df.with_columns(
        *[num(pl.col(c)).alias(c) for c in numeric],
        *[band(pl.col(c)).alias(c) for c in ("old_ic", "old_pooled", "v_ic", "v_bdc", "v_pooled")],
        pl.col("crd").str.replace_all(r"\D", "").cast(pl.Int64, strict=False),
        (pl.col("cik") if "cik" in df.columns else pl.lit(None, pl.String))
        .str.replace_all(r"\D", "")
        .cast(pl.Int64, strict=False)
        .alias("roster_cik"),
        pl.when(pl.col("private_funds").is_in(["Y", "N"]) & (pl.col("filed") >= date(2011, 11, 5)))
        .then(pl.col("private_funds") == "Y")
        .alias("private_funds"),
    )
    if "_kdate" not in df.columns:
        df = df.with_columns(pl.lit(None, pl.Date).alias("_kdate"))
    base_k = pl.coalesce(pl.col("_kdate"), pl.col("filed"))
    days = df.select(base_k.alias("d"))["d"].drop_nulls().unique().to_list()
    nxt = {d: _next_session(d) for d in days}
    df = df.with_columns(
        base_k.replace_strict(nxt, default=None, return_dtype=pl.Date).alias("known")
    ).drop("_kdate")
    df = classify(df)
    cols = ["filing_id", "source", "filer_kind", "crd", "sec_number", "legal_name",
            "business_name", "state", "form_version", "submitted", "filed", "known", "raum",
            "raum_disc", "raum_ic", "raum_bdc", "raum_pooled", "n_ic", "n_pooled",
            "share_basis", "share_ic", "share_pooled", "private_funds", "n_private_funds",
            "n_hedge_funds", "hf_gav", "pf_gav", "hf_share", "hf_any", "adviser_type",
            "roster_cik"]  # fmt: skip
    df = df.select([c for c in cols if c in df.columns]).sort("crd", "filed", "filing_id")
    write_parquet_atomic(df, FILINGS_PATH)
    return df


# --------------------------------------------------------------------------------- 13F link

_SUFFIX = {
    "LLC", "L", "C", "LP", "P", "INC", "INCORPORATED", "CORP", "CORPORATION", "CO", "COMPANY",
    "LTD", "LIMITED", "PLC", "LLP", "NA", "N", "A", "THE", "SA", "AG", "AND", "GMBH", "PC",
    "LLLP", "ADV", "DE", "NY", "MA", "CA", "CT",
}  # fmt: skip


def norm_name(s: str | None) -> str | None:
    """Comparable firm name: upper case, EDGAR '/XX/' tags and punctuation removed, '&' as
    AND, legal-form words dropped, remaining tokens sorted (EDGAR inverts some names:
    'PRICE T ROWE ASSOCIATES INC /MD/' is 'T. Rowe Price Associates, Inc.')."""
    if not s:
        return None
    s = s.upper()
    s = re.sub(r"/[A-Z ]{1,6}/?\s*$", " ", s)
    s = s.replace("&", " AND ").replace("'", "")
    s = re.sub(r"[^A-Z0-9]+", " ", s)
    toks = sorted(t for t in s.split() if t not in _SUFFIX)
    return " ".join(toks) or None


def cik_links(filings: pl.DataFrame, ciks: pl.DataFrame) -> pl.DataFrame:
    """cik -> crd from Item 1.D(3) and the rosters' CIK column; a CIK claimed by several
    CRDs goes to the CRD that listed it in most filings (``n_crds`` > 1 marks it)."""
    a = ciks.join(filings.select("filing_id", "crd", "filed"), on="filing_id", how="inner")
    links = (
        a.drop_nulls(["cik", "crd"])
        .group_by("cik", "crd")
        .agg(
            pl.len().alias("n"),
            pl.col("filed").min().alias("first"),
            pl.col("filed").max().alias("last"),
        )
    )
    return (
        links.with_columns(pl.col("crd").n_unique().over("cik").alias("n_crds"))
        .sort("n", "last", descending=True)
        .unique("cik", keep="first")
    )


def name_links(filings: pl.DataFrame) -> pl.DataFrame:
    """norm name -> crd, only names that point at one CRD."""
    names = pl.concat(
        [
            filings.select("crd", pl.col("legal_name").alias("name")),
            filings.select("crd", pl.col("business_name").alias("name")),
        ]
    ).drop_nulls()
    names = names.unique().with_columns(
        pl.col("name").map_elements(norm_name, return_dtype=pl.String).alias("key")
    )
    names = names.filter(pl.col("key").str.len_chars() >= 4)
    k = names.group_by("key").agg(pl.col("crd").unique().alias("crds"), pl.col("name").first())
    return k.filter(pl.col("crds").list.len() == 1).select(
        "key", pl.col("crds").list.first().alias("crd"), pl.col("name").alias("adv_name")
    )


def filers_13f() -> pl.DataFrame:
    """Every 13F filing (XML era and text era): accession, filer_cik, filer_name, period,
    filed, known, value_total."""
    clean = config.DATA_DIR / "clean" / "sec"
    cols = ["accession", "filer_cik", "filer_name", "period", "filed", "known", "value_total"]
    parts = []
    for p in (clean / "filings_13f.parquet", clean / "13f_text" / "filings_13f_text.parquet"):
        if p.exists():
            parts.append(
                pl.read_parquet(p, columns=cols).with_columns(pl.col("filer_cik").cast(pl.Int64))
            )
    return pl.concat(parts).unique("accession", keep="first")


def build_map(filings: pl.DataFrame, ciks: pl.DataFrame, f13: pl.DataFrame) -> pl.DataFrame:
    """filer_cik -> crd with ``match_how`` ('cik' or 'name'). ``ciks``: (filing_id, cik)."""
    by_cik = cik_links(filings, ciks)
    filer_names = f13.select("filer_cik", "filer_name").drop_nulls().unique()
    filer_names = filer_names.with_columns(
        pl.col("filer_name").map_elements(norm_name, return_dtype=pl.String).alias("key")
    )
    by_name = (
        filer_names.join(name_links(filings), on="key", how="inner")
        .group_by("filer_cik")
        .agg(
            pl.col("crd").unique().alias("crds"),
            pl.col("adv_name").first(),
            pl.col("filer_name").first(),
        )  # fmt: skip
        .filter(pl.col("crds").list.len() == 1)
        .select("filer_cik", pl.col("crds").list.first().alias("crd"), "adv_name", "filer_name")
    )
    # A name match must be plausible in size: the filer's largest 13F portfolio may not
    # exceed MAX_13F_TO_RAUM times the adviser's largest reported RAUM.
    big13 = f13.group_by("filer_cik").agg(pl.col("value_total").max().alias("_v13"))
    bigadv = filings.group_by("crd").agg(pl.col("raum").max().alias("_raum"))
    by_name = (
        by_name.join(big13, on="filer_cik", how="left")
        .join(bigadv, on="crd", how="left")
        .filter(
            pl.col("_v13").is_null()
            | pl.col("_raum").is_null()
            | (pl.col("_raum") <= 0)
            | (pl.col("_v13") <= MAX_13F_TO_RAUM * pl.col("_raum"))
        )
        .drop("_v13", "_raum")
    )
    all_filers = f13.group_by("filer_cik").agg(
        pl.col("filer_name").last(), pl.len().alias("n_13f_filings")
    )
    m = all_filers.join(
        by_cik.select(
            pl.col("cik").alias("filer_cik"), pl.col("crd").alias("crd_cik"), pl.col("n_crds")
        ),  # fmt: skip
        on="filer_cik",
        how="left",
    ).join(by_name.select("filer_cik", pl.col("crd").alias("crd_name")), on="filer_cik", how="left")
    return m.with_columns(
        pl.coalesce("crd_cik", "crd_name").alias("crd"),
        pl.when(pl.col("crd_cik").is_not_null())
        .then(pl.lit("cik"))
        .when(pl.col("crd_name").is_not_null())
        .then(pl.lit("name"))
        .alias("match_how"),
        (
            pl.col("crd_cik").is_not_null()
            & pl.col("crd_name").is_not_null()
            & (pl.col("crd_cik") != pl.col("crd_name"))
        ).alias("cik_name_disagree"),
    ).sort("filer_cik")


def classify_13f(f13: pl.DataFrame, fmap: pl.DataFrame, filings: pl.DataFrame) -> pl.DataFrame:
    """Each 13F filing with the latest ADV filing of its matched adviser known by the 13F
    filing's ``known`` date."""
    adv = (
        filings.filter(pl.col("filer_kind").is_not_null() & pl.col("known").is_not_null())
        .select(
            "crd",
            pl.col("known").alias("adv_known"),
            "filing_id",
            pl.col("filed").alias("adv_filed"),
            "filer_kind",
            "raum",
            "share_basis",
            "share_ic",
            "share_pooled",
            "private_funds",
            "hf_share",
            "hf_any",
            "adviser_type",
        )  # fmt: skip
        .sort("crd", "adv_known", "filing_id")
        .unique(["crd", "adv_known"], keep="last")
        .sort("adv_known")
    )
    x = (
        f13.join(fmap.select("filer_cik", "crd", "match_how"), on="filer_cik", how="left")
        .filter(pl.col("known").is_not_null())
        .sort("known")
    )
    out = x.join_asof(
        adv,
        left_on="known",
        right_on="adv_known",
        by="crd",
        strategy="backward",
        check_sortedness=False,
    ).with_columns(
        (pl.col("known") - pl.col("adv_filed")).dt.total_days().alias("adv_age_days"),
    )
    return out.with_columns((pl.col("adv_age_days") > STALE_DAYS).alias("adv_stale")).sort(
        "filer_cik", "known", "accession"
    )


def build() -> dict[str, pl.DataFrame]:
    filings = build_filings()
    log.info("ADV filings: %d (%d advisers)", filings.height, filings["crd"].n_unique())
    ciks = filing_ciks()
    if "roster_cik" in filings.columns:  # rosters (2025+) carry the adviser's CIK too
        ros = filings.filter(pl.col("roster_cik").is_not_null()).select(
            "filing_id", pl.col("roster_cik").alias("cik")
        )
        ciks = pl.concat([ciks, ros])
    out_ciks = cik_links(filings, ciks)
    write_parquet_atomic(out_ciks, CIKS_PATH)
    f13 = filers_13f()
    fmap = build_map(filings, ciks, f13)
    write_parquet_atomic(fmap, MAP_PATH)
    cls = classify_13f(f13, fmap, filings)
    write_parquet_atomic(cls, CLASS_PATH)
    log.info("13F filers matched: %.1f%%", 100 * fmap["crd"].is_not_null().mean())
    return {"filings": filings, "ciks": out_ciks, "map": fmap, "class": cls}


def classify_asof(asof: date, filer_ciks: list[int] | None = None) -> pl.DataFrame:
    """The adviser type of matched 13F filers as known on ``asof`` (latest ADV filing with
    ``known <= asof``)."""
    filings = pl.read_parquet(FILINGS_PATH)
    fmap = pl.read_parquet(MAP_PATH).filter(pl.col("crd").is_not_null())
    if filer_ciks is not None:
        fmap = fmap.filter(pl.col("filer_cik").is_in(filer_ciks))
    adv = (
        filings.filter(pl.col("known") <= asof)
        .sort("known", "filing_id")
        .unique("crd", keep="last")
    )
    return fmap.select("filer_cik", "crd", "match_how").join(adv, on="crd", how="left")
