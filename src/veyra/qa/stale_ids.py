"""Post-rebuild id check: are the security ids of every table on disk current?

After identity is re-cut (``security_master``), every table keyed by ``security_id`` must
be rebuilt or re-keyed; one that was not still carries ids the master no longer has. Two
checks, read-only and light on memory (one column of one file at a time):

- ``id_report``: for every parquet under ``data/clean`` and ``data/research`` (recursive:
  intraday parts, trade parts and ``parts_holdout``, sec/, alt/, finra/, links/, ...), each
  security-id column (``ID_COLUMNS``, plus string columns whose values look like security
  ids, ``SID_PATTERN``) must be a subset of ``security_master``. One row per (file,
  column): distinct ids, how many are not in the master, a few examples.
- ``ticker_report``: for the minute-feature and trade-feature parts that carry a ticker,
  per (security_id, date) the part's ticker must equal the daily bar's ticker in
  ``data/clean/bars`` (a part keyed with old ids puts one company's features on another's
  id). One row per (root, year).

Holdout: only ids, dates and tickers are read, in every year (2024+ included); never
prices, returns or results. Array caches (``.npy``/``.npz``) are not parquet and are not
read. Backup copies (``SKIP_PATTERNS``: ``*_before_*``, ``u1000``, ``_stale*``) are
skipped unless ``include_backups``.

Run: ``python -m veyra.qa.stale_ids`` (prints both reports; exit code 1 if anything is
stale) or call ``check()``.
"""

from __future__ import annotations

import re
import sys
from collections.abc import Iterable
from pathlib import Path

import polars as pl

from veyra import config

ID_COLUMNS = (
    "security_id",
    "security_ids",  # list of ids (links/customer_matches)
    "citing_sid",  # alt/patents firm_citation_links
    "cited_sid",
    "src_id",  # links/edges_*
    "dst_id",
)
SID_PATTERN = r"^[A-Za-z0-9.\-/]+@\d{4}-\d{2}-\d{2}$"  # TICKER@first-date
SNIFF_ROWS = 200  # rows sampled to tell whether a string column holds security ids
SNIFF_SHARE = 0.5  # share of sampled values that must look like ids
SKIP_PATTERNS = (r"_before_", r"(^|[/._])u1000([/._]|$)", r"(^|/)_stale")
N_EXAMPLES = 5
# Roots whose parts carry a ticker per (security_id, date), relative to data/clean.
TICKER_ROOTS = ("intraday/parts", "intraday/trades/parts", "intraday/trades/parts_holdout")
DATE_COLUMNS = ("session_date", "date")


def _rel(p: Path, base: Path) -> str:
    return p.relative_to(base).as_posix()


def _is_backup(rel: str) -> bool:
    return any(re.search(p, rel) for p in SKIP_PATTERNS)


def parquet_files(
    data_dir: Path, roots: Iterable[str] = ("clean", "research"), include_backups: bool = False
) -> tuple[list[Path], list[Path]]:
    """(files to check, backup files skipped) under ``data_dir/<root>`` for each root."""
    keep: list[Path] = []
    skipped: list[Path] = []
    for r in roots:
        base = data_dir / r
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.parquet")):
            rel = _rel(p, data_dir)
            if p.name.endswith(".tmp.parquet"):
                continue
            (skipped if (not include_backups and _is_backup(rel)) else keep).append(p)
    return keep, skipped


def id_columns(path: Path, schema: pl.Schema | None = None, sniff: bool = True) -> list[str]:
    """Columns of ``path`` holding security ids: ``ID_COLUMNS`` present with a string or
    list-of-string type, then (``sniff``) any other string column whose first
    ``SNIFF_ROWS`` non-null values mostly match ``SID_PATTERN``."""
    schema = schema or pl.read_parquet_schema(path)
    ok = (pl.String, pl.List(pl.String), pl.Categorical)
    cols = [c for c in ID_COLUMNS if c in schema and schema[c] in ok]
    if not sniff:
        return cols
    other = [c for c, t in schema.items() if c not in cols and t in ok]
    if not other:
        return cols
    head = pl.scan_parquet(path).select(other).head(SNIFF_ROWS).collect()
    for c in other:
        s = head[c]
        if s.dtype == pl.List(pl.String):
            s = s.explode()
        s = s.cast(pl.String).drop_nulls()
        if s.len() and s.str.contains(SID_PATTERN).mean() > SNIFF_SHARE:
            cols.append(c)
    return cols


def distinct_ids(path: Path, col: str) -> pl.Series:
    """Distinct non-null ids of one column, read lazily (lists exploded)."""
    lf = pl.scan_parquet(path).select(pl.col(col))
    if lf.collect_schema()[col] == pl.List(pl.String):
        lf = lf.explode(col)
    return lf.select(pl.col(col).cast(pl.String)).unique().collect()[col].drop_nulls()


def master_ids(data_dir: Path) -> pl.Series:
    p = data_dir / "clean" / "security_master.parquet"
    return pl.read_parquet(p, columns=["security_id"])["security_id"].unique()


def id_report(
    data_dir: Path | None = None,
    roots: Iterable[str] = ("clean", "research"),
    include_backups: bool = False,
    sniff: bool = True,
) -> pl.DataFrame:
    """One row per (file, id column): ``file`` (relative to ``data_dir``), ``column``,
    ``ids`` (distinct), ``missing`` (not in ``security_master``) and ``examples`` (up to
    ``N_EXAMPLES`` missing ids, sorted). Files with no id column are not listed; a file
    that cannot be read gets ``error``."""
    data_dir = Path(data_dir or config.DATA_DIR)
    master = master_ids(data_dir).implode()
    master_path = data_dir / "clean" / "security_master.parquet"
    files, _ = parquet_files(data_dir, roots, include_backups)
    rows = []
    for p in files:
        if p == master_path:
            continue
        rel = _rel(p, data_dir)
        try:
            cols = id_columns(p, sniff=sniff)
        except Exception as e:  # a corrupt or partial file is itself worth reporting
            rows.append((rel, None, None, None, [], f"{type(e).__name__}: {e}"[:200]))
            continue
        for c in cols:
            ids = distinct_ids(p, c)
            miss = ids.filter(~ids.is_in(master)).sort()
            rows.append((rel, c, ids.len(), miss.len(), miss.head(N_EXAMPLES).to_list(), None))
    return pl.DataFrame(
        rows,
        schema={
            "file": pl.String,
            "column": pl.String,
            "ids": pl.Int64,
            "missing": pl.Int64,
            "examples": pl.List(pl.String),
            "error": pl.String,
        },
        orient="row",
    )


def _year_of(path: Path) -> int | None:
    m = re.search(r"(?:^|[/\\])(\d{4})(?:[/\\-]|$)", str(path.parent)) or re.match(
        r"(\d{4})", path.name
    )
    return int(m.group(1)) if m else None


def _bar_tickers(data_dir: Path, year: int) -> pl.DataFrame:
    """(security_id, date, bar_ticker) of the daily bars of ``year``: ids, dates and tickers
    only."""
    files = sorted((data_dir / "clean" / "bars" / str(year)).glob("*.parquet"))
    if not files:
        return pl.DataFrame(
            schema={"security_id": pl.String, "date": pl.Date, "bar_ticker": pl.String}
        )
    return (
        pl.scan_parquet(files)
        .select("security_id", "date", pl.col("ticker").alias("bar_ticker"))
        .unique(["security_id", "date"])
        .collect()
    )


def _ticker_parts(data_dir: Path, roots: Iterable[str]) -> dict[int, list[tuple[str, Path, str]]]:
    """Parts with security_id, ticker and a date column, by year of their directory (-1:
    none): (root, path, date column)."""
    by_year: dict[int, list[tuple[str, Path, str]]] = {}
    for root in roots:
        base = data_dir / "clean" / root
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.parquet")):
            if p.name.endswith(".tmp.parquet"):
                continue
            s = pl.read_parquet_schema(p)
            dc = next((c for c in DATE_COLUMNS if c in s), None)
            if "security_id" in s and "ticker" in s and dc is not None:
                y = _year_of(p.relative_to(base))
                by_year.setdefault(y if y is not None else -1, []).append((root, p, dc))
    return by_year


def ticker_report(
    data_dir: Path | None = None, roots: Iterable[str] = TICKER_ROOTS
) -> pl.DataFrame:
    """One row per (root, year) of the parts under ``data/clean/<root>`` that have
    security_id, ticker and a date column: ``rows`` compared, ``no_bar`` (no daily bar for
    the id and date), ``mismatch`` (ticker differs from the bar's), ``mismatch_ids`` and up
    to ``N_EXAMPLES`` ``examples`` ("id date part_ticker/bar_ticker"). Reads ids, dates and
    tickers only; one year of parts and bar tickers in memory at a time."""
    data_dir = Path(data_dir or config.DATA_DIR)
    out = []
    for year, parts in sorted(_ticker_parts(data_dir, roots).items()):
        frames = {
            root: pl.concat(
                [
                    pl.scan_parquet(p)
                    .select("security_id", pl.col(dc).cast(pl.Date).alias("date"), "ticker")
                    .collect()
                    for r, p, dc in parts
                    if r == root
                ]
            )
            for root in dict.fromkeys(r for r, _, _ in parts)
        }
        years = sorted(
            set().union(*(f["date"].dt.year().drop_nulls().unique() for f in frames.values()))
        )
        bt = pl.concat([_bar_tickers(data_dir, y) for y in years] or [_bar_tickers(data_dir, -1)])
        for root, f in frames.items():
            j = f.join(bt, on=["security_id", "date"], how="left")
            mm = j.filter(
                pl.col("bar_ticker").is_not_null() & (pl.col("ticker") != pl.col("bar_ticker"))
            )
            ex = (
                mm.sort("security_id", "date")
                .unique("security_id", keep="first", maintain_order=True)
                .head(N_EXAMPLES)
                .select(pl.format("{} {} {}/{}", "security_id", "date", "ticker", "bar_ticker"))
                .to_series()
                .to_list()
            )
            out.append(
                (
                    root,
                    year if year != -1 else None,
                    j.height,
                    j.filter(pl.col("bar_ticker").is_null()).height,
                    mm.height,
                    mm["security_id"].n_unique(),
                    ex,
                )
            )
        del frames, bt
    return pl.DataFrame(
        out,
        schema={
            "root": pl.String,
            "year": pl.Int32,
            "rows": pl.Int64,
            "no_bar": pl.Int64,
            "mismatch": pl.Int64,
            "mismatch_ids": pl.Int64,
            "examples": pl.List(pl.String),
        },
        orient="row",
    ).sort("root", "year")


def check(
    data_dir: Path | None = None, include_backups: bool = False
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(``id_report``, ``ticker_report``) over ``data_dir`` (default ``config.DATA_DIR``)."""
    return id_report(data_dir, include_backups=include_backups), ticker_report(data_dir)


def summarize(ids: pl.DataFrame, tickers: pl.DataFrame) -> str:
    """Text summary: stale files (and unreadable ones), then ticker mismatches per year."""
    lines = []
    stale = ids.filter((pl.col("missing") > 0) | pl.col("error").is_not_null())
    n_files = ids["file"].n_unique()
    lines.append(
        f"id check: {n_files} files with security ids, {stale['file'].n_unique()} with ids "
        "not in security_master"
    )
    for r in stale.sort("file", "column").iter_rows(named=True):
        if r["error"]:
            lines.append(f"  {r['file']}: ERROR {r['error']}")
        else:
            lines.append(
                f"  {r['file']} [{r['column']}]: {r['missing']}/{r['ids']} missing, "
                f"e.g. {', '.join(r['examples'])}"
            )
    lines.append("ticker check (part ticker vs daily bar ticker per security_id and date):")
    for r in tickers.iter_rows(named=True):
        lines.append(
            f"  {r['root']} {r['year']}: rows {r['rows']}, no bar {r['no_bar']}, "
            f"mismatch {r['mismatch']} ({r['mismatch_ids']} ids)"
            + (f", e.g. {'; '.join(r['examples'])}" if r["mismatch"] else "")
        )
    return "\n".join(lines)


def is_clean(ids: pl.DataFrame, tickers: pl.DataFrame) -> bool:
    return (
        ids.filter((pl.col("missing") > 0) | pl.col("error").is_not_null()).height == 0
        and tickers.filter(pl.col("mismatch") > 0).height == 0
    )


def main(argv: list[str] | None = None) -> int:
    import argparse

    ap = argparse.ArgumentParser(prog="python -m veyra.qa.stale_ids", description=__doc__)
    ap.add_argument("--data-dir", type=Path, default=None, help="default: config.DATA_DIR")
    ap.add_argument("--include-backups", action="store_true", help="also *_before_*, u1000")
    ap.add_argument("--skip-tickers", action="store_true", help="id check only")
    a = ap.parse_args(argv)
    ids = id_report(a.data_dir, include_backups=a.include_backups)
    tickers = ticker_report(a.data_dir) if not a.skip_tickers else ticker_report(a.data_dir, ())
    print(summarize(ids, tickers))
    return 0 if is_clean(ids, tickers) else 1


if __name__ == "__main__":
    sys.exit(main())
