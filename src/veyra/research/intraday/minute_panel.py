"""One-minute panel for round 3: every member's and ETF's minutes, laid out by name-day.

``build_year(y)`` writes ``data/research/intraday/bars1/<year>/`` on the grid of the 5-minute
panel (``bars``: the same sessions and columns), as float32 memory maps:

- regular session, ``(D, N, 390)``: ``px`` (``bars.minute_price``, the minute's VWAP), ``high``,
  ``low`` and ``volume``. Minute i holds trades in [09:30 + i, 09:30 + i + 1) and is
  known at its end. A minute without a bar has volume 0 and NaN prices: nothing is carried
  forward. On early closes the minutes from 210 on are empty. The NYSE closing auction is in no
  minute; Nasdaq's is in the 16:00 bar, which is not regular and so in ``ext``;
- extended hours, ``(D, N, 114)``: ``ext_close`` (last price), ``ext_px`` (VWAP) and
  ``ext_volume`` in 5-minute buckets: 0..65 cover 04:00-09:30 of the session, 66..113 cover
  16:00-20:00. ``ext_bucket`` converts a clock time.

One name-day is contiguous on disk, so picking events is cheap: ``m.px[d, j]`` with index arrays
reads only those name-days. Prices are raw, as traded that session.

Years after ``config.RESEARCH_END`` are refused: the holdout, unless it is open on its own data root.

Run ``uv run python -m veyra.research.intraday.minute_panel build --years 2012-2021``.
"""

from __future__ import annotations

import argparse
import json
import logging
import shutil
import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import flat as FL
from veyra.intraday import minute as M
from veyra.research.intraday import bars as B

log = logging.getLogger(__name__)

ROOT = config.DATA_DIR / "research" / "intraday" / "bars1"
VERSION = 1
NMIN = 390
NPRE, NPOST = 66, 48
NEXT_ = NPRE + NPOST
PRE_OPEN = 4 * 60  # 04:00, minute of day
CLOSE = M.REG_CLOSE_MIN
REGULAR = ("px", "high", "low", "volume")
EXTENDED = ("ext_close", "ext_px", "ext_volume")
FIELDS = REGULAR + EXTENDED
COLS = ("security_id", "ts", "session_date", "regular", "high", "low", "close", "volume", "vwap")
CHUNK = 550  # names read at once


def ext_bucket(hhmm: str) -> int:
    """The extended-hours bucket that starts at ``hhmm`` (04:00-09:25 or 16:00-19:55)."""
    h, m = map(int, hhmm.split(":"))
    t = h * 60 + m
    if PRE_OPEN <= t < M.REG_OPEN_MIN:
        return (t - PRE_OPEN) // 5
    if CLOSE <= t < CLOSE + 5 * NPOST:
        return NPRE + (t - CLOSE) // 5
    raise ValueError(f"{hhmm} is not in extended hours")


@dataclass(frozen=True)
class Minutes:
    year: int
    dates: np.ndarray  # (D,) datetime64[D]
    ids: list[str]
    etf: dict[str, int]
    early: np.ndarray  # (D,) bool
    data: dict[str, np.ndarray] = field(repr=False)

    def __getattr__(self, name: str) -> np.ndarray:
        try:
            return self.__dict__["data"][name]
        except KeyError:
            raise AttributeError(name) from None


def year_dir(year: int, root: Path | None = None) -> Path:
    return (root or ROOT) / str(year)


def _check(year: int) -> None:
    if year > config.RESEARCH_END.year:
        raise PermissionError(f"{year} is in the sealed holdout")


def load_year(year: int, fields=FIELDS, root: Path | None = None) -> Minutes:
    """The year's panel as read-only memory maps."""
    _check(year)
    d = year_dir(year, root)
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    if meta["version"] != VERSION:
        raise ValueError(f"{d} has version {meta['version']}, not {VERSION}: rebuild it")
    return Minutes(
        year,
        np.array(meta["dates"], dtype="datetime64[D]"),
        meta["ids"],
        meta["etf"],
        np.array(meta["early"], dtype=bool),
        {f: np.load(d / f"{f}.npy", mmap_mode="r") for f in fields},
    )


def built(f: Path, year: int) -> bool:
    """Whether the array ``f`` ((D, ..., N)) exists with the present sessions and names of the year. The
    grid of an unfinished year grows: an array with fewer sessions has to be built again."""
    if not f.exists():
        return False
    b, shape = B.load_year(year, fields=()), np.load(f, mmap_mode="r").shape
    return (shape[0], shape[-1]) == (b.D, b.N)


def same_grid(year: int) -> bool:
    """Whether the year's minutes have the sessions and names of the 5-minute panel."""
    m, b = load_year(year, ()), B.load_year(year, fields=())
    return np.array_equal(m.dates, b.dates.astype("datetime64[D]")) and list(m.ids) == list(b.ids)


def years_built(root: Path | None = None) -> list[int]:
    r = root or ROOT
    return sorted(int(p.parent.name) for p in r.glob("????/meta.json"))


def lay_out(bars: pl.DataFrame, di: pl.DataFrame, ji: pl.DataFrame, early: np.ndarray,
            out: dict[str, np.ndarray]) -> None:  # fmt: skip
    """Write minute ``bars`` (``COLS``) into the ``out`` arrays. ``di``: session_date -> _d;
    ``ji``: security_id -> _j; bars of other sessions or names are left out."""
    minute = pl.col("ts").dt.hour().cast(pl.Int32) * 60 + pl.col("ts").dt.minute().cast(pl.Int32)
    x = (
        bars.join(di, on="session_date").join(ji, on="security_id")
        # an evening bar of the day before belongs to this session's date but not to its clock
        .filter(pl.col("ts").dt.date() == pl.col("session_date"))
        .select("_d", "_j", minute.alias("_t"), "regular", "high", "low", "close", "volume",
                B.minute_price().alias("px"))
    )  # fmt: skip
    r = x.filter(pl.col("regular")).with_columns((pl.col("_t") - M.REG_OPEN_MIN).alias("_i"))
    r = r.filter(pl.col("_i").is_between(0, NMIN - 1))
    d, j, i = (r[c].to_numpy() for c in ("_d", "_j", "_i"))
    for f in REGULAR:
        out[f][d, j, i] = r[f].to_numpy()
    e = x.filter(~pl.col("regular")).with_columns(
        pl.when(pl.col("_t").is_between(PRE_OPEN, M.REG_OPEN_MIN - 1))
        .then((pl.col("_t") - PRE_OPEN) // 5)
        .when(pl.col("_t").is_between(CLOSE, CLOSE + 5 * NPOST - 1))
        .then(NPRE + (pl.col("_t") - CLOSE) // 5)
        .alias("_b")
    )
    e = e.filter(pl.col("_b").is_not_null()).sort("_d", "_j", "_t")
    g = e.group_by("_d", "_j", "_b", maintain_order=True).agg(
        pl.col("close").last().alias("ext_close"),
        ((pl.col("px") * pl.col("volume")).sum() / pl.col("volume").sum()).alias("ext_px"),
        pl.col("volume").sum().alias("ext_volume"),
    )
    d, j, k = (g[c].to_numpy() for c in ("_d", "_j", "_b"))
    for f in EXTENDED:
        out[f][d, j, k] = g[f].to_numpy()


def build_year(year: int, root: Path | None = None, chunk: int = CHUNK) -> Path:
    """Build one year (atomic: written beside the target, then renamed)."""
    _check(year)
    b = B.load_year(year, fields=("close",))
    dst = year_dir(year, root)
    tmp = dst.with_name(f"{dst.name}.tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    out = {}
    for f in FIELDS:
        n = NMIN if f in REGULAR else NEXT_
        a = np.lib.format.open_memmap(tmp / f"{f}.npy", "w+", np.float32, (b.D, b.N, n))
        a[:] = 0.0 if f.endswith("volume") else np.nan
        out[f] = a
    dates = np.asarray(b.dates).astype("datetime64[D]")
    di = pl.DataFrame({"session_date": dates, "_d": np.arange(b.D)})
    ji = pl.DataFrame({"security_id": list(b.ids), "_j": np.arange(b.N)})
    months = sorted({int(m) for m in dates.astype("datetime64[M]").astype(int) % 12 + 1})
    for mo in months:
        t0 = time.time()
        n = 0
        for lo in range(0, b.N, chunk):
            x = FL.month_bars(year, mo, ids=b.ids[lo : lo + chunk], columns=COLS)
            n += x.height
            lay_out(x, di, ji, b.early, out)
            del x
        for a in out.values():
            a.flush()
        log.info("bars1 %d-%02d: %d bars, %.0f s", year, mo, n, time.time() - t0)
    del out, a
    meta = {"version": VERSION, "dates": [str(d) for d in dates], "ids": list(b.ids),
            "etf": {k: int(v) for k, v in b.etf.items()},
            "early": [bool(x) for x in b.early]}  # fmt: skip
    (tmp / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
    shutil.rmtree(dst, ignore_errors=True)
    tmp.rename(dst)
    return dst


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    bp = sub.add_parser("build")
    bp.add_argument("--years", default="2012-2023", help="e.g. 2012-2021 or 2019")
    bp.add_argument("--redo", action="store_true", help="rebuild years already built")
    args = ap.parse_args()
    lo, _, hi = args.years.partition("-")
    for y in range(int(lo), int(hi or lo) + 1):
        if y in years_built() and same_grid(y) and not args.redo:
            log.info("bars1 %d: built", y)
            continue
        build_year(y)


if __name__ == "__main__":
    main()
