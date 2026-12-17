"""Daily features from minute bars, one row per security-session.

``data/clean/intraday/daily_features.parquet`` (sessions before ``HOLDOUT_START_YEAR``, 2024)
and ``daily_features_holdout.parquet`` (2024 onwards, sealed for research: research code reads
only the first). Built one month at a time from the merged minute bars (``flat.month_bars``: REST
bars where downloaded, flat-file bars otherwise) into monthly parts
(``data/clean/intraday/parts/<year>/<YYYY-MM>.parquet``); a month is rebuilt when its flat
file or a REST partition of its year is newer than its part, or when the part was written by
another ``VERSION`` of this module (stored in the part's parquet metadata).

Columns (prices unadjusted, as traded that day):

- ``open/high/low/close/volume/vwap/trades/n_minutes``: regular session only (09:30-16:00 ET,
  13:00 on early-close days); ``close`` is the last regular minute's close.
- ``last_min_close``: close of the 15:59 bar (12:59 on early closes), null if no trade then.
- ``close_auction`` / ``close_auction_volume``: open and volume of the 16:00 bar (13:00 on early
  closes). Nasdaq's closing cross prints at 16:00:00 and lands in this bar; the NYSE closing
  auction is in no minute bar at all (only in the daily bar), so for NYSE names this is the
  first after-hours trade, or null. Use the daily close as the official close.
- ``vwap_last30`` / ``volume_last30``: the last 30 regular minutes (15:30-16:00, the execution
  window; 12:30-13:00 on early closes). ``share_last30 = volume_last30 / volume`` (the cross is
  outside it).
- ``vwap_method``: ``bar`` when every regular bar has Massive's per-bar VWAP (REST bars), so
  ``vwap``/``vwap_last30`` are exact; ``hlc3`` when none has (flat-file bars), so each bar's
  price is (high + low + close) / 3, volume-weighted; ``mixed`` otherwise. ``vwap_hlc3`` and
  ``vwap_last30_hlc3`` are always the approximation, to measure its error where both exist.
- ``source``: ``rest`` or ``flat``, where the session's bars came from.
- ``ret_first30``: last close before 10:00 over ``open``, minus 1.
- The 15:30 snapshot (round-2 decision 1), from the regular bars that start before the cutoff
  (15:30 ET, 12:30 on early closes): ``last_1530`` (close of the last such bar),
  ``high_1530``, ``low_1530``, ``volume_1530``, ``trades_1530``, ``n_minutes_1530``,
  ``vwap_1530`` (bar VWAP where present, else hlc3, as ``vwap``) with ``vwap_1530_method``
  (``bar``/``hlc3``/``mixed`` over those bars) and ``vwap_1530_hlc3``. All null when no bar
  starts before the cutoff (``n_minutes_1530 = 0``): no trade by 15:30, no snapshot. Compare
  them with the same window on earlier days, never with the daily bar (which includes the
  closing auction and extended hours). ``veyra.research.snapshot`` puts them on the panel.
- ``pre_volume`` (04:00-09:30), ``post_volume`` (from the close to 20:00), ``overnight_volume``
  (20:00 the evening before; Massive's overnight session from 2026-12-07).
- ``daily_*``: the raw daily bar from the clean layer, for comparison;
  ``last_min_vs_close_bp`` = 15:59 close vs the daily (official) close; ``unbarred_volume`` =
  daily volume minus all minute volume (mostly the NYSE closing auction).

Run ``uv run python -m veyra.intraday.features --help``.
"""

from __future__ import annotations

import argparse
import logging
import os
from collections.abc import Iterable, Sequence
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import flat as FL
from veyra.intraday import minute as M

log = logging.getLogger(__name__)

OUT_DIR = config.DATA_DIR / "clean" / "intraday"
PARTS_DIR = OUT_DIR / "parts"
FEATURES = OUT_DIR / "daily_features.parquet"
FEATURES_HOLDOUT = OUT_DIR / "daily_features_holdout.parquet"
HOLDOUT_START_YEAR = config.HOLDOUT_START.year
WINDOW_MIN = 30
CUTOFF_BEFORE_CLOSE_MIN = 30  # the 15:30 snapshot: 30 minutes before the close (12:30 early)
VERSION = 2  # bump when the columns change: every part is rebuilt
CHUNKS = 8  # security groups per month: about 2.7 GB peak a month (one pass: 8.4 GB)
SNAPSHOT_COLS = (
    "last_1530", "high_1530", "low_1530", "volume_1530", "trades_1530", "vwap_1530",
    "vwap_1530_hlc3", "vwap_1530_method",
)  # fmt: skip


def session_features(bars: pl.DataFrame) -> pl.DataFrame:
    """One row per (security_id, session_date) from minute bars with session flags."""
    if "source" not in bars.columns:
        bars = bars.with_columns(pl.lit("rest").alias("source"))
    ts = pl.col("ts").dt.convert_time_zone(M.NY_TZ)
    df = bars.with_columns(
        (ts.dt.hour().cast(pl.Int32) * 60 + ts.dt.minute().cast(pl.Int32)).alias("_m"),
        (ts.dt.date() == pl.col("session_date")).alias("_day"),
    )
    early = (
        sorted(M.early_closes(df["session_date"].min().year, df["session_date"].max().year))
        if df.height
        else []
    )
    hlc3 = (
        pl.col("high").cast(pl.Float64)
        + pl.col("low").cast(pl.Float64)
        + pl.col("close").cast(pl.Float64)
    ) / 3
    df = df.with_columns(
        pl.when(pl.col("session_date").is_in(pl.Series(early, dtype=pl.Date).implode()))
        .then(M.EARLY_CLOSE_MIN)
        .otherwise(M.REG_CLOSE_MIN)
        .alias("_cm"),
        (pl.coalesce(pl.col("vwap").cast(pl.Float64), hlc3) * pl.col("volume")).alias("_pv"),
        (hlc3 * pl.col("volume")).alias("_pv3"),
    )
    reg = pl.col("regular")
    m, cm, day, v = pl.col("_m"), pl.col("_cm"), pl.col("_day"), pl.col("volume")
    last30 = reg & (m >= cm - WINDOW_MIN)
    snap = reg & (m < cm - CUTOFF_BEFORE_CLOSE_MIN)  # bars starting before 15:30 (12:30)
    auction = day & (m == cm)
    out = (
        df.sort("security_id", "ts")
        .group_by("security_id", "session_date", maintain_order=True)
        .agg(
            pl.col("ticker").last(),
            pl.col("source").first(),
            (pl.col("_cm").first() == M.EARLY_CLOSE_MIN).alias("early_close"),
            reg.sum().cast(pl.Int32).alias("n_minutes"),
            pl.col("vwap").filter(reg).is_not_null().sum().alias("_n_vw"),
            pl.col("open").filter(reg).first().alias("open"),
            pl.col("high").filter(reg).max().alias("high"),
            pl.col("low").filter(reg).min().alias("low"),
            pl.col("close").filter(reg).last().alias("close"),
            v.filter(reg).sum().alias("volume"),
            (pl.col("_pv").filter(reg).sum() / v.filter(reg).sum()).alias("vwap"),
            (pl.col("_pv3").filter(reg).sum() / v.filter(reg).sum()).alias("vwap_hlc3"),
            pl.col("trades").filter(reg).sum().alias("trades"),
            pl.col("close").filter(reg & (m == cm - 1)).first().alias("last_min_close"),
            pl.col("open").filter(auction).first().alias("close_auction"),
            v.filter(auction).sum().alias("close_auction_volume"),
            (pl.col("_pv").filter(last30).sum() / v.filter(last30).sum()).alias("vwap_last30"),
            (pl.col("_pv3").filter(last30).sum() / v.filter(last30).sum()).alias(
                "vwap_last30_hlc3"
            ),
            v.filter(last30).sum().alias("volume_last30"),
            pl.col("close").filter(reg & (m < 10 * 60)).last().alias("_c10"),
            snap.sum().cast(pl.Int32).alias("n_minutes_1530"),
            pl.col("vwap").filter(snap).is_not_null().sum().alias("_n_vw_1530"),
            pl.col("close").filter(snap).last().alias("last_1530"),
            pl.col("high").filter(snap).max().alias("high_1530"),
            pl.col("low").filter(snap).min().alias("low_1530"),
            v.filter(snap).sum().alias("volume_1530"),
            pl.col("trades").filter(snap).sum().alias("trades_1530"),
            (pl.col("_pv").filter(snap).sum() / v.filter(snap).sum()).alias("vwap_1530"),
            (pl.col("_pv3").filter(snap).sum() / v.filter(snap).sum()).alias("vwap_1530_hlc3"),
            v.filter(day & (m < M.REG_OPEN_MIN)).sum().alias("pre_volume"),
            v.filter(day & (m >= cm)).sum().alias("post_volume"),
            v.filter(~day).sum().alias("overnight_volume"),
        )
        .with_columns(
            (pl.col("_c10") / pl.col("open") - 1).alias("ret_first30"),
            (pl.col("volume_last30") / pl.col("volume")).alias("share_last30"),
            pl.when(pl.col("_n_vw") == 0)
            .then(pl.lit("hlc3"))
            .when(pl.col("_n_vw") == pl.col("n_minutes"))
            .then(pl.lit("bar"))
            .otherwise(pl.lit("mixed"))
            .alias("vwap_method"),
            pl.when(pl.col("_n_vw_1530") == 0)
            .then(pl.lit("hlc3"))
            .when(pl.col("_n_vw_1530") == pl.col("n_minutes_1530"))
            .then(pl.lit("bar"))
            .otherwise(pl.lit("mixed"))
            .alias("vwap_1530_method"),
        )
        .drop("_c10", "_n_vw", "_n_vw_1530")
    )
    # no bar before the cutoff: no snapshot at all (not a zero volume or a stale price)
    none = pl.col("n_minutes_1530") == 0
    out = out.with_columns(
        *[pl.when(none).then(None).otherwise(pl.col(c)).alias(c) for c in SNAPSHOT_COLS]
    )
    f32 = ["open", "high", "low", "close", "last_min_close", "close_auction", "last_1530",
           "high_1530", "low_1530"]  # fmt: skip
    vw = ["vwap", "vwap_hlc3", "vwap_last30", "vwap_last30_hlc3", "share_last30", "vwap_1530",
          "vwap_1530_hlc3"]  # fmt: skip
    return out.with_columns(
        *[pl.col(c).cast(pl.Float32) for c in f32],
        *[pl.col(c).fill_nan(None) for c in vw],
        pl.col("trades").cast(pl.Int64),
        pl.col("trades_1530").cast(pl.Int64),
    )


def _attach_daily(df: pl.DataFrame) -> pl.DataFrame:
    from veyra.clean import prices

    lo, hi = df["session_date"].min(), df["session_date"].max()
    daily = (
        prices.scan()
        .filter(pl.col("date").is_between(lo, hi))
        .select(
            "security_id",
            pl.col("date").alias("session_date"),
            *[pl.col(c).alias(f"daily_{c}") for c in ("open", "high", "low", "close", "volume")],
            pl.col("vwap").alias("daily_vwap"),
        )
        .collect()
    )
    minute_volume = (
        pl.col("volume") + pl.col("pre_volume") + pl.col("post_volume") + pl.col("overnight_volume")
    )
    return df.join(daily, on=["security_id", "session_date"], how="left").with_columns(
        ((pl.col("last_min_close") / pl.col("daily_close") - 1) * 1e4).alias(
            "last_min_vs_close_bp"
        ),
        # trades in the daily bar but in no minute bar: mostly the NYSE closing auction
        (pl.col("daily_volume") - minute_volume).alias("unbarred_volume"),
    )


def build_month(
    year: int,
    month: int,
    parts: Path = PARTS_DIR,
    flat_root: Path = FL.FLAT_DIR,
    rest_root: Path = M.MINUTE_DIR,
    rest_mtime: float = 0.0,
    chunks: int = CHUNKS,
) -> Path | None:
    """Features of one month from the merged bars; skipped if the part is up to date (newer
    than its inputs and written by this ``VERSION``)."""
    src = FL.month_path(year, month, flat_root)
    out = parts / str(year) / f"{year}-{month:02d}.parquet"
    if not src.exists():
        return None
    if (
        out.exists()
        and out.stat().st_mtime >= max(src.stat().st_mtime, rest_mtime)
        and part_version(out) == VERSION
    ):
        return out
    frames = []
    for ids in _id_chunks(year, src, rest_root, chunks):
        bars = FL.month_bars(year, month, flat_root, rest_root, ids=ids)
        if not bars.is_empty():
            frames.append(session_features(bars))
        del bars
    if not frames:
        return None
    df = _attach_daily(pl.concat(frames)).sort("session_date", "security_id")
    write_parquet_atomic(df, out, metadata={"veyra_features_version": str(VERSION)})
    return out


def _id_chunks(year: int, flat_file: Path, rest_root: Path, chunks: int) -> list[list[str]]:
    """The month's securities (flat file and REST partitions of the year) in ``chunks`` groups:
    features are per security-session, so a month is built a group at a time (a whole month
    of bars at once peaks near 9 GB in 2021)."""
    ids = set(pl.scan_parquet(flat_file).select("security_id").unique().collect()["security_id"])
    ids |= {f.stem for f in (rest_root / str(year)).glob("*.parquet")}
    ordered = sorted(ids)
    n = max(1, min(chunks, len(ordered)))
    return [ordered[i::n] for i in range(n)]


def part_version(path: Path) -> int:
    """``VERSION`` a part was written by (0 before versions were stored)."""
    try:
        return int(pl.read_parquet_metadata(path).get("veyra_features_version", 0))
    except (OSError, ValueError):
        return 0


def build(
    years: Iterable[int] | None = None,
    holdout: bool = True,
    flat_root: Path = FL.FLAT_DIR,
    rest_root: Path = M.MINUTE_DIR,
    out_dir: Path = OUT_DIR,
    workers: int = 1,
) -> list[Path]:
    """Monthly parts for every downloaded flat month of ``years`` (default: all), then
    ``daily_features.parquet`` (before ``HOLDOUT_START_YEAR``) and, with ``holdout``,
    ``daily_features_holdout.parquet`` (from it on). A combined file is rewritten when this
    run touched one of its years, from every part on disk for its years (not only ``years``).
    ``workers`` > 1 builds months in that many processes (about 2.7 GB each)."""
    man = FL.read_manifest(flat_root).filter(pl.col("n_bars") > 0)
    months = sorted(man.select("year", "month").iter_rows())
    if years is not None:
        keep = set(years)
        months = [(y, m) for y, m in months if y in keep]
    parts_dir = out_dir / "parts"
    rest_mtime: dict[int, float] = {}
    built: dict[int, list[Path]] = {}
    for y, _ in months:
        if y not in rest_mtime:
            files = list((rest_root / str(y)).glob("*.parquet"))
            rest_mtime[y] = max((f.stat().st_mtime for f in files), default=0.0)
    args = [(y, m, parts_dir, flat_root, rest_root, rest_mtime[y]) for y, m in months]
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(build_month, *a): a[:2] for a in args}
            done = []
            for f in as_completed(futs):
                done.append((futs[f], f.result()))
                log.info("features: %d-%02d (%d/%d)", *futs[f], len(done), len(args))
    else:
        done = [(a[:2], build_month(*a)) for a in args]
    for (y, _), p in sorted(done, key=lambda d: d[0]):
        if p is not None:
            built.setdefault(y, []).append(p)
    log.info("features: %d months, %d with bars", len(done), sum(p is not None for _, p in done))
    written: list[Path] = []
    groups = (
        ([y for y in built if y < HOLDOUT_START_YEAR], out_dir / FEATURES.name),
        (
            [y for y in built if y >= HOLDOUT_START_YEAR] if holdout else [],
            out_dir / FEATURES_HOLDOUT.name,
        ),
    )
    on_disk = sorted(int(d.name) for d in parts_dir.glob("*") if d.name.isdigit())
    for ys, path in groups:
        if not ys:
            continue
        # every part on disk for the file's years, not only this run's
        research = path.name == FEATURES.name
        keep = [y for y in on_disk if (y < HOLDOUT_START_YEAR) == research]
        files = sorted(f for y in keep for f in (parts_dir / str(y)).glob("*.parquet"))
        tmp = path.with_name(f".{path.name}.tmp")
        pl.scan_parquet(files).sink_parquet(tmp, compression="zstd")
        os.replace(tmp, path)
        written.append(path)
        log.info("%s: %d months", path, len(files))
    return written


def _bps(a: str, b: str) -> pl.Expr:
    return ((pl.col(a).cast(pl.Float64) / pl.col(b) - 1).abs() * 1e4).alias(f"{a}_vs_{b}")


def validate(df: pl.DataFrame) -> pl.DataFrame:
    """Per year: how the minute-built session compares with the daily bar.

    ``*_gt_Xbp`` are the shares of sessions (with both values) that differ by more than X basis
    points; ``*_eq`` the shares equal to the cent."""
    d = df.filter(pl.col("daily_close").is_not_null(), pl.col("n_minutes") > 0)
    d = d.with_columns(
        _bps("close_auction", "daily_close"),
        _bps("last_min_close", "daily_close"),
        _bps("close", "daily_close"),
        _bps("open", "daily_open"),
        _bps("high", "daily_high"),
        _bps("low", "daily_low"),
        (pl.col("volume") / pl.col("daily_volume")).alias("reg_vol_share"),
        (
            (pl.col("volume") + pl.col("pre_volume") + pl.col("post_volume")
             + pl.col("overnight_volume")) / pl.col("daily_volume")
        ).alias("all_vol_ratio"),
        (pl.col("n_minutes") / pl.when(pl.col("early_close")).then(210).otherwise(390)).alias(
            "minute_fill"
        ),
    )  # fmt: skip

    def eq(a: str, b: str) -> pl.Expr:
        return ((pl.col(a).cast(pl.Float64) - pl.col(b)).abs() < 0.005).mean().alias(f"{a}_eq")

    def gt(c: str, x: float) -> pl.Expr:
        return (pl.col(c).drop_nulls() > x).mean().alias(f"{c}_gt_{x:g}bp")

    return (
        d.group_by(pl.col("session_date").dt.year().alias("year"))
        .agg(
            pl.len().alias("sessions"),
            eq("close_auction", "daily_close"),
            gt("close_auction_vs_daily_close", 10),
            pl.col("close_auction").is_null().mean().alias("close_auction_missing"),
            eq("last_min_close", "daily_close"),
            gt("last_min_close_vs_daily_close", 10),
            gt("last_min_close_vs_daily_close", 50),
            pl.col("last_min_close").is_null().mean().alias("last_min_missing"),
            eq("open", "daily_open"),
            gt("open_vs_daily_open", 10),
            eq("high", "daily_high"),
            eq("low", "daily_low"),
            pl.col("reg_vol_share").median(),
            pl.col("all_vol_ratio").median(),
            pl.col("minute_fill").median().alias("minute_fill_med"),
            (pl.col("minute_fill") < 0.9).mean().alias("minute_fill_lt90"),
            pl.col("share_last30").median().alias("share_last30_med"),
            (pl.col("close_auction_volume") / pl.col("volume")).median().alias("auction_share_med"),
            (pl.col("vwap_method") == "bar").mean().alias("vwap_exact_share"),
        )
        .sort("year")
    )


def vwap_approx_error(df: pl.DataFrame) -> pl.DataFrame:
    """Where Massive's per-bar VWAP exists: the error of the (h+l+c)/3 approximation, in bps,
    for the full session and the last 30 minutes, per year."""
    d = df.filter(pl.col("vwap_method") == "bar")
    err = {
        "session": ((pl.col("vwap_hlc3") / pl.col("vwap") - 1).abs() * 1e4),
        "last30": ((pl.col("vwap_last30_hlc3") / pl.col("vwap_last30") - 1).abs() * 1e4),
    }
    aggs = [pl.len().alias("sessions")]
    for k, e in err.items():
        aggs += [
            e.median().alias(f"{k}_med_bp"),
            e.quantile(0.9).alias(f"{k}_p90_bp"),
            e.quantile(0.99).alias(f"{k}_p99_bp"),
            e.max().alias(f"{k}_max_bp"),
        ]
    by_year = d.group_by(pl.col("session_date").dt.year().alias("year")).agg(aggs).sort("year")
    total = d.select(aggs).with_columns(pl.lit(None, pl.Int32).alias("year"))
    return pl.concat([by_year, total.select(by_year.columns)], how="vertical_relaxed")


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.intraday.features", description=__doc__)
    ap.add_argument("--years", help="e.g. 2012-2023 (default: every downloaded year)")
    ap.add_argument("--no-holdout", action="store_true", help="skip the sealed holdout file")
    ap.add_argument("--validate", action="store_true", help="print the daily-bar comparison")
    ap.add_argument("--workers", type=int, default=1, help="months built in parallel")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    years = M._years(args.years) if args.years else None
    paths = build(years, holdout=not args.no_holdout, workers=args.workers)
    research = [p for p in paths if p.name == FEATURES.name]
    if args.validate and research:
        cols = [
            "session_date", "n_minutes", "early_close", "open", "high", "low", "close", "close_auction",
            "last_min_close", "volume", "pre_volume", "post_volume", "overnight_volume",
            "share_last30", "close_auction_volume", "vwap_method", "vwap", "vwap_hlc3",
            "vwap_last30", "vwap_last30_hlc3", "daily_open", "daily_high", "daily_low",
            "daily_close", "daily_volume",
        ]  # fmt: skip
        df = pl.read_parquet(research[0], columns=cols)  # research years only
        with pl.Config(tbl_rows=40, tbl_cols=30, tbl_width_chars=250):
            print(validate(df))
            print(vwap_approx_error(df))


if __name__ == "__main__":
    main()
