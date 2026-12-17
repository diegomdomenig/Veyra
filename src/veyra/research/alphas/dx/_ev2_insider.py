"""IN7 (``insider_plan_redflag``) event tables for the EV2 group (``dx/ev2_insider.py``).

Before April 2023 a Form 4 disclosed a Rule 10b5-1 plan only in a footnote, often with the
date the plan was adopted ("... pursuant to a Rule 10b5-1 trading plan adopted by the
reporting person on May 15, 2014"). The clean insider table keeps only a ``plan_fn`` flag, so
the adoption date is re-parsed here from the FOOTNOTES table of the raw SEC insider data sets
(``data/raw/sec/insider/YYYYqN_form345.zip``, quarters from 2006 to ``LAST_YEAR``, the panel's
last year: nothing filed after it is read).

Point in time: an adoption date comes from the footnote of the Form 4 that reports the sale,
so it is public at that Form 4's ``known`` session (15:30 ET acceptance rule, never before the
filing date). The plan's *first observed sale* is the earliest sale line in any Form 4 that
cites the plan; a later Form 4 that reveals an earlier sale (late filing) cannot move an event
backwards, because each plan's event is placed at the ``known`` session of the first Form 4
that cites it.
"""

from __future__ import annotations

import re
import zipfile
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research.alphas.dx import _ev_common as E

CACHE = config.DATA_DIR / "research" / "dx_ev2"
LAST_YEAR = P.DEV_END.year  # builders read nothing filed after the panel's last year


def plan_dates_path() -> Path:
    """File of ``plan_dates()``: named by its inputs (the Form 3/4/5 zips, the insider trades
    table) and this module's code."""
    from veyra.research.alphas.dx import _cache as K

    tag = K.stamp(("raw/sec/insider/*_form345.zip", "clean/sec/insider_trades.parquet"),
                  (__name__,))  # fmt: skip
    return CACHE / f"in7_plan_dates_v1_{LAST_YEAR}_{tag}.parquet"


_PLAN = re.compile(r"(?i)10\s*b\s*-?\s*5\s*-?\s*1")
_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8,
    "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}  # fmt: skip
_MON = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
_DATE = (
    rf"(?:{_MON}\s+(\d{{1,2}})(?:st|nd|rd|th)?,?\s+(\d{{4}})"  # May 15, 2014
    rf"|(\d{{1,2}})(?:st|nd|rd|th)?\s+(?:day\s+of\s+)?{_MON},?\s+(\d{{4}})"  # 15 May 2014
    r"|(\d{1,2})/(\d{1,2})/(\d{2,4})"  # 5/15/2014, 05/15/14
    r"|(\d{4})-(\d{2})-(\d{2}))"  # 2014-05-15
)
# a date counts as the plan's date only if it follows an adoption word within 80 characters
# of the same sentence (so "shares sold on May 3, 2015 pursuant to a 10b5-1 plan" is not one)
_ADOPT = re.compile(
    r"(?i)\b(adopt|enter|establish|dated|amend|modif|execut|implement)\w*[^.;]{0,80}?" + _DATE
)


def _mk(y: int, m: int, d: int) -> date | None:
    if y < 100:
        y += 2000
    try:
        return date(y, m, d)
    except ValueError:
        return None


def adoption_dates(text: str) -> list[date]:
    """Dates that follow an adoption word ("adopted", "entered into", "amended", ...) in a
    footnote that mentions Rule 10b5-1; [] when it does not mention a plan."""
    if not text or not _PLAN.search(text):
        return []
    out = []
    for m in _ADOPT.finditer(text):
        g = m.groups()[1:]
        if g[0]:
            d = _mk(int(g[2]), _MONTHS[g[0][:3].lower()], int(g[1]))
        elif g[4]:
            d = _mk(int(g[5]), _MONTHS[g[4][:3].lower()], int(g[3]))
        elif g[6]:
            d = _mk(int(g[8]), int(g[6]), int(g[7]))
        else:
            d = _mk(int(g[9]), int(g[10]), int(g[11]))
        if d is not None and 2000 <= d.year <= LAST_YEAR + 1:
            out.append(d)
    return out


def _zip_paths() -> list[Path]:
    from veyra.sec import insider as INS

    return sorted(
        p for p in INS.RAW_DIR.glob("*_form345.zip") if int(p.name[:4]) <= LAST_YEAR
    )  # fmt: skip


def _footnotes(path: Path) -> pl.DataFrame:
    from veyra.sec import insider as INS

    with zipfile.ZipFile(path) as z:
        name = [n for n in z.namelist() if n.upper().startswith("FOOTNOTES")]
        if not name:
            return pl.DataFrame(schema={"accn": pl.String, "txt": pl.String})
        fn = INS._read(z, name[0])
    return fn.select(
        pl.col("ACCESSION_NUMBER").str.strip_chars().alias("accn"),
        pl.col("FOOTNOTE_TXT").alias("txt"),
    ).filter(pl.col("txt").str.contains(r"(?i)10\s*b\s*-?\s*5\s*-?\s*1"))


def plan_dates(rebuild: bool = False) -> pl.DataFrame:
    """Per Form 4 accession: ``plan_date`` = the latest adoption/amendment date parsed from
    its 10b5-1 footnotes. Cached in ``plan_dates_path()``."""
    path = plan_dates_path()
    if path.exists() and not rebuild:
        return pl.read_parquet(path)
    rows: list[tuple[str, date]] = []
    for zp in _zip_paths():
        fn = _footnotes(zp)
        for accn, txt in fn.iter_rows():
            ds = adoption_dates(txt)
            if ds:
                rows.append((accn, max(ds)))
    df = (
        pl.DataFrame(rows, schema={"accn": pl.String, "plan_date": pl.Date}, orient="row")
        .group_by("accn")
        .agg(pl.col("plan_date").max())
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(path)
    return df


def plan_sales() -> pl.DataFrame:
    """Original Form 4 open-market sale lines (code S, non-derivative) flagged as 10b5-1 sales,
    with the plan date of their filing. Rows: accn, issuer_cik, owner_cik, filed, known, trans_date,
    value, is_officer, plan_date."""
    from veyra.sec import insider as INS

    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            (pl.col("code") == "S"),
            ~pl.col("derivative"),
            pl.col("form") == "4",
            ~pl.col("amendment"),
            pl.col("plan_fn"),
            pl.col("filed").dt.year() <= LAST_YEAR,
        )  # fmt: skip
        .select(
            "accn",
            "issuer_cik",
            "owner_cik",
            "filed",
            "known",
            "trans_date",
            "is_officer",
            (pl.col("shares") * pl.col("price")).fill_null(0.0).alias("value"),
        )  # fmt: skip
        .collect()
    )
    return t.join(plan_dates(), on="accn", how="inner")


def redflag_events(max_gap_days: int = 30) -> pl.DataFrame:
    """IN7 events: one per plan, i.e. (issuer, owner, plan date). The plan's first observed
    sale is its earliest sale line in the first Form 4 that cites it; the plan is flagged when
    that sale came 0..``max_gap_days`` calendar days after the adoption (or amendment) date, a
    short cooling-off. Event at the ``known`` session of that first Form 4. Rows:
    (security_id, known, n)."""
    s = plan_sales().filter(
        (pl.col("trans_date") >= pl.col("plan_date"))
        & ((pl.col("trans_date") - pl.col("plan_date")).dt.total_days() <= 730)
    )
    first = (
        s.sort("known", "trans_date")
        .group_by("issuer_cik", "owner_cik", "plan_date")
        .agg(pl.col("known").first(), pl.col("accn").first())
    )
    # earliest sale line of that first filing
    fs = s.join(first.select("accn", "plan_date"), on=["accn", "plan_date"], how="semi")
    t0 = fs.group_by("accn", "plan_date").agg(pl.col("trans_date").min().alias("first_sale"))
    ev = first.join(t0, on=["accn", "plan_date"], how="left").with_columns(
        (pl.col("first_sale") - pl.col("plan_date")).dt.total_days().alias("gap")
    )
    ev = ev.filter(pl.col("gap").is_between(0, max_gap_days))
    ev = E.with_security(ev, "issuer_cik")
    return ev.group_by("security_id", "known").agg(pl.len().cast(pl.Float64).alias("n"))
