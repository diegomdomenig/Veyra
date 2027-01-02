"""Minute bars of stocks that joined the universe after the minute bars had been downloaded.

The flat files of a past month are kept when the universe or the security ids change (``flat``), so a
stock that a rebuild makes a member of 2015 has no bar of 2015, and no price at 09:25 and 15:45. On
2027-01-02 that was 1.5-2.8% of the members' stock-days of each year: stocks that joined with the
universe of 2026-12-19 (PDCO, NLSN), and the years after a change of name of stocks whose two lines
had become one (AA, ARNC, HWM).

``download`` asks Massive's REST endpoint for the sessions that are missing and for nothing else, and
keeps them in a folder of their own, ``data/raw/minute/gaps/<year>/<security_id>.parquet`` (layout of
``minute``, with its manifest). Two reasons: a stock may have a REST file of the year already, and
``features``, ``flat.month_bars`` and the intraday research take every file of ``raw/minute/<year>``, so
their stored results would change. Only ``premarket`` and ``preclose`` read the gaps; their rows say
``source = "gap"``.

``build`` writes the two tables with the new rows into ``premarket_new`` and ``preclose_new`` beside the
real ones: the old rows as they are, to the bit, and the new ones. Putting them in place is a renaming by
hand, when nobody reads them.

``check`` tells which members have no minute bars (exit code 1 if some were never asked for, or are not
in the tables). Run it after each rebuild of the universe; ``veyra universe`` does so too.

Only years before the holdout: ``python -m veyra.intraday.gaps check | plan | download | build``.
"""

from __future__ import annotations

import argparse
import logging
from collections.abc import Iterable, Sequence
from datetime import date
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import minute as M
from veyra.intraday import preclose as PC
from veyra.intraday import premarket as PM

log = logging.getLogger(__name__)

DIR = M.MINUTE_DIR / "gaps"
WORKERS = 8
KEYS = PM.KEYS
YEARS = range(PM.FIRST_YEAR, config.HOLDOUT_START.year)
TABLES = {"premarket": (PM, PM.before_open, "0925"), "preclose": (PC, PC.before_close, "1545")}


def _in_sample(years: Iterable[int] | None) -> list[int]:
    out = sorted(set(YEARS if years is None else years))
    if out and out[-1] >= config.HOLDOUT_START.year:
        raise PermissionError(f"{out[-1]} is in the holdout")
    return out


def wanted(years: Iterable[int] | None = None) -> pl.DataFrame:
    """(``security_id``, ``session_date``, ``ticker``, ``member``) with a daily bar: the members' sessions
    and the few around them that ``minute`` takes as well (``member`` is false)."""
    from veyra import universe
    from veyra.clean import prices

    years, sessions = _in_sample(years), M.trading_sessions()
    days = pl.DataFrame({"session_date": [d for d in sessions if d.year in set(years)]},
                        schema={"session_date": pl.Date})  # fmt: skip
    u = universe.load()
    tickers = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    windows = M.member_windows(u, tickers, sessions, sessions[-1])
    day = pl.col("session_date")
    near = windows.join_where(days, day >= pl.col("start"), day <= pl.col("end"))
    member = u.filter("member").join_where(
        days, day >= pl.col("effective_start"), day <= pl.col("effective_end")).select(KEYS)  # fmt: skip
    bars = prices.scan().filter(pl.col("date").dt.year().is_in(years))
    bars = bars.select("security_id", pl.col("date").alias("session_date")).collect()
    return (
        near.select(*KEYS, "ticker").unique(KEYS).join(bars, on=KEYS, how="semi")
        .join(member.unique().with_columns(member=pl.lit(True)), on=KEYS, how="left")
        .with_columns(pl.col("member").fill_null(False))
    )  # fmt: skip


def missing(years: Iterable[int] | None = None) -> pl.DataFrame:
    """The rows of ``wanted`` without a row in ``preclose`` from the REST or flat files. ``filled``: with one
    from a gap file."""
    years = _in_sample(years)
    have = [pl.scan_parquet(f).select(*KEYS, filled=pl.col("source") == "gap").collect()
            for y in years if (f := PC.path(y)).exists()]  # fmt: skip
    have = pl.concat(have) if have else pl.DataFrame(schema={**_KEYS, "filled": pl.Boolean})
    out = wanted(years).join(have, on=KEYS, how="left")
    return out.filter(pl.col("filled").is_null() | pl.col("filled")).with_columns(
        pl.col("filled").fill_null(False)).sort(KEYS)  # fmt: skip


_KEYS = {"security_id": pl.String, "session_date": pl.Date}


def tasks(gone: pl.DataFrame) -> list[M.Task]:
    """A task per security-year of ``missing``, with a piece for each run of sessions."""
    days = M.trading_sessions()
    at = {d: i for i, d in enumerate(days)}
    pieces: dict[tuple[str, int], list[tuple[str, date, date]]] = {}
    for sid, d, ticker in gone.sort(KEYS).select(*KEYS, "ticker").iter_rows():
        got = pieces.setdefault((sid, d.year), [])
        if got and got[-1][0] == ticker and at[d] == at[got[-1][2]] + 1:
            got[-1] = (ticker, got[-1][1], d)
        else:
            got.append((ticker, d, d))
    return [M.Task(sid, y, "stock", tuple(p)) for (sid, y), p in sorted(pieces.items())]


def download(years: Iterable[int] | None = None, client=None) -> dict:
    """Fetch what is missing and was not asked for yet."""
    return M.download(tasks(missing(years)), workers=WORKERS, client=client, root=DIR)


def build(years: Iterable[int] | None = None) -> list[Path]:
    """The two tables with the gap rows, in ``<table>_new``. Years without a gap file are copied."""
    out = []
    for name, (module, make, tag) in TABLES.items():
        for y in _in_sample(years):
            old = pl.read_parquet(module.path(y))
            new = PM.gap_rows(DIR, y, make, old.select(KEYS))
            df = old
            if new is not None:
                df = pl.concat([old, new.select(pl.col(c).cast(t) for c, t in PM.schema(tag).items())])
                df = df.sort("session_date", "security_id")
            f = module.DIR.with_name(f"{module.DIR.name}_new") / f"{y}.parquet"
            write_parquet_atomic(df, f, metadata={"veyra_premarket_version": str(module.VERSION)})
            log.info("%s %d: %d rows, %d of them new", name, y, df.height, df.height - old.height)
            out.append(f)
    return out


def check(years: Iterable[int] | None = None) -> pl.DataFrame:
    """Per year, of the members' stock-days with a daily bar: how many have no minute row (``missing``),
    how many of these were never asked for (``not_asked``), or have bars in the gap files that are not in
    the table (``not_built``); for the rest Massive has no bars. And the securities of the first two."""
    years = _in_sample(years)
    gone = missing(years)
    open_ = M.pending(tasks(gone), M.read_manifest(DIR / "_manifest.parquet"), DIR)
    ask = pl.DataFrame([(t.security_id, t.year, True) for t in open_], orient="row",
                       schema={"security_id": pl.String, "year": pl.Int32, "not_asked": pl.Boolean})  # fmt: skip
    files = sorted(f for y in years for f in (DIR / str(y)).glob("*.parquet"))
    bars = pl.DataFrame(schema=_KEYS)
    if files:
        bars = PC.before_close(pl.scan_parquet(files), "gap").select(KEYS)
    year = pl.col("session_date").dt.year().alias("year")
    gone = (
        gone.filter(pl.col("member") & ~pl.col("filled")).with_columns(year)
        .join(ask, on=["security_id", "year"], how="left")
        .join(bars.with_columns(got=pl.lit(True)), on=KEYS, how="left")
        .with_columns(pl.col("not_asked", "got").fill_null(False))
        .with_columns(not_built=pl.col("got") & ~pl.col("not_asked"))
    )  # fmt: skip
    todo = pl.col("not_asked") | pl.col("not_built")
    return (
        wanted(years).filter("member").group_by(year).len("stock_days")
        .join(gone.group_by("year").agg(
            pl.len().alias("missing"), pl.col("not_asked", "not_built").sum(),
            pl.col("security_id").filter(todo).n_unique().alias("securities")), on="year", how="left")
        .with_columns(pl.exclude("year", "stock_days").fill_null(0))
        .with_columns(share=pl.col("missing") / pl.col("stock_days")).sort("year")
    )  # fmt: skip


def warning(t: pl.DataFrame) -> str:
    """What to tell about a table of ``check``; empty when there is nothing to do."""
    n = {c: int(t[c].sum()) for c in ("not_asked", "not_built")}
    if not any(n.values()):
        return ""
    return (f"members without minute bars: {n['not_asked']:,} stock-days never asked for, {n['not_built']:,} "
            f"not in the tables, up to {t['securities'].max()} stocks a year; no price at 09:25 or 15:45 in "
            "the lab. See python -m veyra.intraday.gaps --help")  # fmt: skip


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.gaps", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    ap.add_argument("command", choices=("check", "plan", "download", "build"))
    ap.add_argument("--years", help=f"e.g. 2012-2014 (default {YEARS[0]}-{YEARS[-1]})")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    years = M._years(args.years) if args.years else None
    if args.command == "check":
        t = check(years)
        with pl.Config(tbl_rows=40, tbl_cols=12):
            print(t)
        print(warning(t) or "every member has its minute bars, as far as Massive has them")
        return int(bool(warning(t)))
    if args.command == "plan":
        todo = M.pending(tasks(missing(years)), M.read_manifest(DIR / "_manifest.parquet"), DIR)
        n = sum(len(t.pieces) for t in todo)
        print(f"{len(todo)} security-years in {n} pieces, each of one to three requests")
    elif args.command == "download":
        print(got := download(years))
        return int(got["errors"] > 0)
    else:
        print(f"{len(build(years))} files written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
