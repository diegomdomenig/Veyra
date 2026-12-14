"""BEA input-output accounts: Use and Make tables and the BEA-NAICS concordance, for
industry-level customer and supplier weights.

**Source.** The BEA's static "all tables" archives (``apps.bea.gov/industry/iTables Static
Files/AllTablesIO.zip`` and ``AllTablesSUP.zip``; free, no key), kept untouched in
``data/raw/alt/bea/`` with their HTTP headers. Used from ``AllTablesIO.zip``, before
redefinitions, producer prices:

- summary level (71 industries / commodities), every year 1997-2023
  (``IOUse_Before_Redefinitions_PRO_1997-2023_Summary.xlsx``, ``IOMake_...Summary.xlsx``);
- detail level (about 400), benchmark years 2007, 2012 and 2017
  (``IOUse_Before_Redefinitions_PRO_2017_Detail.xlsx``, ``IOMake_Before_Redefinitions_2017_
  Detail.xlsx``), whose ``NAICS Codes`` sheet is the concordance of the four BEA levels to
  2017 NAICS codes.

``AllTablesSUP.zip`` (supply-use framework and total requirements) is kept raw for later.

**Tables** (``data/clean/alt/bea/``):

- ``io_use.parquet``: level, year, commodity, commodity_name, industry (a using industry, a
  final-demand column ``F...`` or a total ``T...``), industry_name, value ($ millions;
  suppressed cells '...' are null).
- ``io_make.parquet``: level, year, industry, industry_name, commodity, value.
- ``naics_concordance.parquet``: sector, summary, u_summary, detail, title, naics (as
  printed: '11111-2', '3361MV' ...), naics_prefixes (list of NAICS prefixes it covers).
- ``io_links.parquet``: supplier -> customer industry pairs (commodity codes equal industry
  codes at both levels): flow, ``supplier_share`` (the customer's purchases from the
  supplier over its total intermediate inputs) and ``customer_share`` (the supplier's sales
  to the customer over the supplier's total commodity output: the row sum of intermediate
  and final uses, imports netted), plus
  ``known_est``.

**Point in time.** Only the current vintage is free (released 2024-09-26 for the annual
tables, 2023-09 for the 2017 benchmark); every year's values carry later revisions, and the
2007 and 2012 detail tables are BEA's re-estimates on the 2017 basis, not the originals.
``known_est`` is a conservative estimate of when each year's table was first published:
January 1 two years after the data year for annual tables (current lag is about 9 months),
and after the benchmark release for detail tables (2007: 2014-01-31, 2012: 2018-12-31,
2017: 2023-10-31). Use the tables as slow-moving structure, lagged, not as news.
"""

from __future__ import annotations

import logging
import re
import zipfile
from datetime import date
from pathlib import Path

import polars as pl

from veyra.alt.sponsors import CLEAN_ALT, RAW_ALT, client, download_file
from veyra.ingest.storage import write_parquet_atomic
from veyra.macro.xlsx import read_sheets

log = logging.getLogger(__name__)

RAW = RAW_ALT / "bea"
CLEAN = CLEAN_ALT / "bea"
BASE = "https://apps.bea.gov/industry/iTables%20Static%20Files/"
ZIPS = ["AllTablesIO.zip", "AllTablesSUP.zip"]
USE_SUMMARY = "IOUse_Before_Redefinitions_PRO_1997-2023_Summary.xlsx"
MAKE_SUMMARY = "IOMake_Before_Redefinitions_PRO_1997-2023_Summary.xlsx"
USE_DETAIL = "IOUse_Before_Redefinitions_PRO_2017_Detail.xlsx"
MAKE_DETAIL = "IOMake_Before_Redefinitions_2017_Detail.xlsx"
DETAIL_KNOWN = {2007: date(2014, 1, 31), 2012: date(2018, 12, 31), 2017: date(2023, 10, 31)}


def download(refresh: bool = False) -> None:
    with client(300.0) as http:
        for name in ZIPS:
            dest = RAW / name
            if refresh:
                dest.unlink(missing_ok=True)
            if dest.exists():
                continue
            r = http.head(BASE + name)
            download_file(BASE + name, dest, http)
            (RAW / name.replace(".zip", ".headers")).write_text(
                "\n".join(f"{k}: {v}" for k, v in r.headers.items()), encoding="utf-8"
            )


def _code(x) -> str | None:
    """Cell -> code string: 111200.0 -> '111200'; strings stripped."""
    if x is None:
        return None
    if isinstance(x, float):
        return str(int(x)) if x == int(x) else str(x)
    s = str(x).strip()
    return s or None


def _val(x) -> float | None:
    if isinstance(x, float):
        return x
    try:
        return float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None


def parse_matrix(rows: list[list], row_label: str, col_label: str) -> pl.DataFrame:
    """A BEA table sheet -> long (row code, row name, column code, column name, value).
    The header is the row holding column codes: its first cells read 'Commodities/
    Industries', 'Industries/Commodities', 'Code' or 'IOCode'; column names are the row
    after it (summary tables) or before it (detail tables)."""
    hdr = None
    for i, r in enumerate(rows[:12]):
        first = [str(x).strip() if x is not None else "" for x in (list(r) + [None, None])[:2]]
        if any(f in ("Commodities/Industries", "Industries/Commodities") for f in first):
            hdr, names, start = i, (rows[i + 1] if i + 1 < len(rows) else []), i + 2
            break
        if first[0] in ("Code", "IOCode") and len(r) > 3 and _code(r[2]) is not None:
            prev = rows[i - 1] if i > 0 else []
            hdr, names, start = i, prev, i + 1
            break
    if hdr is None:
        return pl.DataFrame()
    codes = [_code(x) for x in rows[hdr]]
    out = []
    for r in rows[start:]:
        if not r or _code(r[0]) is None:
            continue
        rc = _code(r[0])
        if not re.match(r"^[A-Z0-9][A-Za-z0-9]*$", rc):
            continue
        rn = str(r[1]).strip() if len(r) > 1 and r[1] is not None else None
        for j in range(2, min(len(r), len(codes))):
            cc = codes[j]
            if cc is None:
                continue
            v = _val(r[j])
            cn = names[j] if j < len(names) else None
            out.append((rc, rn, cc, str(cn).strip() if cn is not None else None, v))
    return pl.DataFrame(
        out,
        schema={
            row_label: pl.String,
            f"{row_label}_name": pl.String,
            col_label: pl.String,
            f"{col_label}_name": pl.String,
            "value": pl.Float64,
        },  # fmt: skip
        orient="row",
    )


def _sheets(zip_name: str, member: str) -> dict[str, list[list]]:
    with zipfile.ZipFile(RAW / zip_name) as z:
        target = next(n for n in z.namelist() if n.strip() == member or n.replace(" ", "") ==
                      member)  # fmt: skip
        tmp = RAW / f".{member}.tmp.xlsx"
        tmp.write_bytes(z.read(target))
    try:
        return read_sheets(tmp)
    finally:
        tmp.unlink(missing_ok=True)


def tables(member: str, level: str, kind: str) -> pl.DataFrame:
    rl, cl = ("commodity", "industry") if kind == "use" else ("industry", "commodity")
    frames = []
    for sheet, rows in _sheets("AllTablesIO.zip", member).items():
        if not re.fullmatch(r"\d{4}", sheet):
            continue
        df = parse_matrix(rows, rl, cl)
        if df.height:
            frames.append(df.with_columns(pl.lit(level).alias("level"),
                                          pl.lit(int(sheet)).alias("year")))  # fmt: skip
    return pl.concat(frames).select("level", "year", rl, f"{rl}_name", cl, f"{cl}_name", "value")


def naics_prefixes(s: str | None) -> list[str]:
    """'11111-2' -> ['11111', '11112']; '3361MV' -> ['3361']; '1112' -> ['1112'];
    '5241, 5242' -> both. Only the numeric prefixes are kept."""
    if not s:
        return []
    out = []
    for part in re.split(r"[,;]\s*", str(s)):
        part = part.strip().split(".")[0] if re.fullmatch(r"\d+\.0", part.strip()) else part.strip()
        m = re.fullmatch(r"(\d+)-(\d+)", part)
        if m:
            a, b = m.groups()
            stem = a[: len(a) - len(b)]
            lo, hi = int(a[len(stem) :]), int(b)
            out += [f"{stem}{k}" for k in range(lo, hi + 1)]
            continue
        m = re.match(r"(\d{2,6})", part)
        if m:
            out.append(m.group(1))
    return out


def concordance(rows: list[list]) -> pl.DataFrame:
    """The 'NAICS Codes' sheet -> one row per detail industry with its parents."""
    sector = summary = usum = None
    out = []
    for r in rows:
        r = list(r) + [None] * (7 - len(r))
        c0, c1, c2, c3 = (_code(x) for x in r[:4])
        if c0 and re.fullmatch(r"[0-9A-Z]{1,4}", c0) and r[1]:
            sector = c0
        if c1 and r[2] is not None and c0 is None:
            summary = c1
        if c2 and r[3] is not None and c1 is None:
            usum = c2
        if c3 and c0 is None and c1 is None and c2 is None:
            out.append({"sector": sector, "summary": summary, "u_summary": usum, "detail": c3,
                        "title": str(r[4]).strip() if r[4] else None,
                        "naics": _code(r[6])})  # fmt: skip
    df = pl.DataFrame(out, infer_schema_length=None)
    return df.with_columns(
        pl.col("naics")
        .map_elements(naics_prefixes, return_dtype=pl.List(pl.String))
        .alias("naics_prefixes")
    )


def links(use: pl.DataFrame) -> pl.DataFrame:
    """Supplier -> customer industry weights from a Use table (see module docstring)."""
    inds = set(use.filter(~pl.col("industry").str.contains(r"^[FT]"))["industry"].unique())
    u = use.filter(pl.col("value").is_not_null())
    # total commodity output = intermediate uses + final demand (imports enter negative);
    # computed here because the total columns are not labelled consistently across sheets
    total_out = (
        u.filter(~pl.col("industry").str.starts_with("T"))
        .group_by("level", "year", "commodity")
        .agg(pl.col("value").sum().alias("_out"))
    )
    inter = u.filter(pl.col("industry").is_in(list(inds)) & pl.col("commodity").is_in(list(inds)))
    tot_in = inter.group_by("level", "year", "industry").agg(pl.col("value").sum().alias("_in"))
    x = inter.join(tot_in, on=["level", "year", "industry"]).join(
        total_out, on=["level", "year", "commodity"], how="left"
    )
    x = x.with_columns(
        (pl.col("value") / pl.col("_in")).alias("supplier_share"),
        (pl.col("value") / pl.col("_out")).alias("customer_share"),
    )
    known = (
        pl.when(pl.col("level") == "detail")
        .then(pl.col("year").replace_strict(DETAIL_KNOWN, default=None, return_dtype=pl.Date))
        .otherwise(pl.date(pl.col("year") + 2, 1, 1))
    )
    return x.select(
        "level", "year", pl.col("commodity").alias("supplier"),
        pl.col("commodity_name").alias("supplier_name"), pl.col("industry").alias("customer"),
        pl.col("industry_name").alias("customer_name"), pl.col("value").alias("flow"),
        "supplier_share", "customer_share", known.alias("known_est"),
    ).sort("level", "year", "supplier", "customer")  # fmt: skip


def build() -> dict[str, pl.DataFrame]:
    use = pl.concat([tables(USE_SUMMARY, "summary", "use"), tables(USE_DETAIL, "detail", "use")])
    make = pl.concat(
        [tables(MAKE_SUMMARY, "summary", "make"), tables(MAKE_DETAIL, "detail", "make")]
    )
    conc = concordance(_sheets("AllTablesIO.zip", USE_DETAIL)["NAICS Codes"])
    lk = links(use)
    out = {"io_use": use, "io_make": make, "naics_concordance": conc, "io_links": lk}
    for name, df in out.items():
        write_parquet_atomic(df, CLEAN / f"{name}.parquet")
        log.info("%s: %d rows", name, df.height)
    return out


def raw_files() -> list[Path]:
    return sorted(RAW.glob("*.zip"))
