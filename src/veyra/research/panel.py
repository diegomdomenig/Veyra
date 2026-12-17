"""Dense daily panel of universe members for vectorized research.

Rows are NYSE sessions, columns are the securities that were ever universe members. All
arrays are aligned: ``ret[t, i]`` is security i's total return from the close of session t-1
to the close of session t.

Point in time: ``load(end=...)`` drops every bar after ``end`` before anything is computed,
so a development run cannot see the holdout. Within a run, strategies must use row t only
for decisions taken at the close of session t (see ``backtest``).
"""

from __future__ import annotations

import logging
import struct
import zipfile
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config, universe
from veyra.clean import identity, prices

log = logging.getLogger(__name__)

DEV_START = date(2005, 1, 3)  # first session with a universe (formed 2004-12-31)
SEALED_END = config.SEALED_END  # last session before the holdout (2023-12-31 since 2026-12-16)
HOLDOUT_START = config.HOLDOUT_START  # first session of the holdout (2024-01-02)
# The panel's last session: SEALED_END, or the holdout end in open mode (config.HOLDOUT_OPEN).
DEV_END = config.HOLDOUT_END if config.HOLDOUT_OPEN else SEALED_END
# Last month end whose monthly data builders may use (the panel's last November).
LAST_MONTH_END = date(DEV_END.year, 11, 30)

# Alpha research windows (decided 2026-12-16). Earlier sessions are only used as look-back
# history for signals; results are never reported on them. Model selection inside the
# in-sample window is by walk-forward validation; there is no separate pseudo-holdout.
IS_START = date(2012, 1, 3)  # in-sample: exploration, tuning, walk-forward validation
IS_END = SEALED_END
# The 2020-2021 pseudo-holdout of the top-1000 work (2026-12-10 to 12-14) is inside the
# in-sample window now. Its bounds stay for the intraday modules that still name them; "ph" is
# no longer a window, so nothing can run on it.
PH_START = date(2020, 1, 2)
PH_END = date(2021, 12, 31)
# Round-2 alpha implementation (decision 9, 2026-12-16): agents explore on "ex" (2012-2021)
# and check their chosen expressions on "cf" (2022-2023). Every "cf" evaluation is recorded
# in the registry (summary_cf.parquet), which is the log of confirmation views.
EX_END = date(2021, 12, 31)
CF_START = date(2022, 1, 3)
WINDOWS = {"is": (IS_START, IS_END), "ex": (IS_START, EX_END), "cf": (CF_START, IS_END)}
if config.HOLDOUT_OPEN:
    WINDOWS["ho"] = (HOLDOUT_START, DEV_END)  # holdout: strategy test runs only, logged


def research_dir(size: int | None = None) -> Path:
    """Root of the research artefacts built on the universe of ``size`` (default
    ``config.UNIVERSE_SIZE``): panels, derived arrays, fundamentals on the panel, scores, the
    trial registry, forecasts and books. Every universe has its own, so nothing built on one
    is ever read for another: ``data/research`` for the top-1000 work (git tag u1000-final),
    ``data/research/u<size>`` for any other size."""
    size = size or config.UNIVERSE_SIZE
    base = config.DATA_DIR / "research"
    return base if size == 1000 else base / f"u{size}"


@dataclass
class Panel:
    dates: np.ndarray  # (T,) datetime64[D]
    ids: list[str]  # (N,) security_id
    ret: np.ndarray  # (T, N) total return; NaN where the security has no bar
    logp: np.ndarray  # (T, N) log total-return index; NaN where no bar
    dv: np.ndarray  # (T, N) dollar volume; NaN where no bar
    suspect: np.ndarray  # (T, N) bool, ``ret_suspect`` bars
    member: np.ndarray  # (T, N) bool, universe member that session
    primary: np.ndarray  # (T, N) bool, member and the most liquid line of its company
    sic2: np.ndarray  # (T, N) int16, 2-digit SIC as of the formation date; -1 unknown
    cik: list[str | None]  # (N,) latest CIK, to recognise two lines of one company
    formation: np.ndarray  # (T,) bool, session is a universe formation date
    # Bar detail (float32). Prices are as traded that session (not split-adjusted): use them
    # within a session only, or through the return series below across sessions.
    open: np.ndarray | None = None
    high: np.ndarray | None = None
    low: np.ndarray | None = None
    close: np.ndarray | None = None  # repaired close (``close_clean``)
    vwap: np.ndarray | None = None  # regular session (tick summary); daily bar only as fallback
    volume: np.ndarray | None = None
    trades: np.ndarray | None = None  # number of transactions
    split: np.ndarray | None = None  # new shares per old share taking effect this session
    div: np.ndarray | None = None  # cash dividend per share going ex this session
    # Return decomposition (float64). (1 + r_on) * (1 + r_id) = 1 + ret exactly.
    r_on: np.ndarray | None = None  # previous close -> open, with split and dividend
    r_id: np.ndarray | None = None  # open -> close
    r_vwap: np.ndarray | None = None  # previous VWAP -> VWAP, with split and dividend

    @property
    def T(self) -> int:  # noqa: N802
        return len(self.dates)

    @property
    def N(self) -> int:  # noqa: N802
        return len(self.ids)

    def index(self, d: date) -> int:
        """Row of the last session on or before d."""
        return int(np.searchsorted(self.dates, np.datetime64(d, "D"), side="right")) - 1


def _wide(long: pl.DataFrame, cal: pl.DataFrame, ids: list[str], col: str) -> pl.DataFrame:
    w = long.pivot(on="security_id", index="date", values=col)
    missing = [i for i in ids if i not in w.columns]
    if missing:
        w = w.with_columns([pl.lit(None, dtype=long[col].dtype).alias(i) for i in missing])
    return cal.join(w, on="date", how="left").select(ids)


def load(end: date | None = DEV_END, size: int = universe.SIZE) -> Panel:
    """The panel from the first session through ``end`` (default: the end of the development
    period; ``None`` for all data, which includes the holdout)."""
    cal = identity.load_calendar().select("date")
    if end is not None:
        cal = cal.filter(pl.col("date") <= end)
    first = cal["date"].min()

    u = universe.load(size).filter(pl.col("member"))
    if end is not None:
        u = u.filter(pl.col("effective_start") <= end)
    # One line per company: where two classes of one company are members (GOOG/GOOGL,
    # BRK.A/BRK.B), only the better-ranked one is "primary".
    u = u.with_columns(
        (
            pl.col("cik").is_null()
            | (pl.col("rank") == pl.col("rank").min().over("formation_date", "cik"))
        ).alias("primary"),
        pl.col("sic_code").str.slice(0, 2).cast(pl.Int16, strict=False).fill_null(-1).alias("sic2"),
    )
    ids = sorted(u["security_id"].unique().to_list())
    log.info("panel: %d sessions, %d securities ever members", cal.height, len(ids))

    days = universe.daily(size).filter(pl.col("date").is_between(first, cal["date"].max()))
    mem = days.join(
        u.select("formation_date", "security_id", "primary", "sic2"),
        on=["formation_date", "security_id"],
    ).with_columns(pl.lit(True).alias("member"))

    bars = (
        prices.scan()
        .filter(
            pl.col("security_id").is_in(ids) & pl.col("date").is_between(first, cal["date"].max())
        )
        .join(
            _session_vwap(ids, first, cal["date"].max(), end),
            on=["security_id", "date"],
            how="left",
        )
        .with_columns(pl.coalesce("_rth_vwap", "vwap").alias("vwap"))
        .sort("security_id", "date")
        .with_columns(
            pl.col("close_clean").shift(1).over("security_id").alias("_pc"),
            pl.col("vwap").shift(1).over("security_id").alias("_pv"),
            pl.when(pl.col("open") > 0).then(pl.col("open")).alias("_o"),
        )
        .with_columns(
            (
                (pl.col("_o") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pc") - 1
            ).alias("r_on"),
            (
                (pl.col("vwap") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pv") - 1
            ).alias("r_vwap"),
        )
        .with_columns(((1 + pl.col("ret")) / (1 + pl.col("r_on")) - 1).alias("r_id"))
        .select(
            "date",
            "security_id",
            "ret",
            pl.col("tr_index").log().alias("logp"),
            "dollar_volume",
            "ret_suspect",
            "open",
            "high",
            "low",
            pl.col("close_clean").alias("close"),
            "vwap",
            "volume",
            pl.col("transactions").cast(pl.Float64).alias("trades"),
            pl.col("split_factor").alias("split"),
            pl.col("dividend").alias("div"),
            "r_on",
            "r_id",
            "r_vwap",
        )
        .collect()
    )

    def arr(df: pl.DataFrame, col: str, dtype, fill) -> np.ndarray:
        w = _wide(df, cal, ids, col)
        return (
            w.fill_null(fill).to_numpy().astype(dtype)
            if fill is not None
            else w.to_numpy().astype(dtype)
        )

    ret = arr(bars, "ret", np.float64, None)
    logp = arr(bars, "logp", np.float64, None)
    dv = arr(bars, "dollar_volume", np.float64, None)
    suspect = arr(bars, "ret_suspect", bool, False)
    member = arr(mem, "member", bool, False)
    primary = arr(mem, "primary", bool, False)
    sic2 = arr(mem, "sic2", np.int16, -1)

    cik_of = dict(
        u.sort("formation_date").group_by("security_id").agg(pl.col("cik").last()).iter_rows()
    )
    forms = set(u["formation_date"].unique().to_list())
    dates = cal["date"].to_numpy().astype("datetime64[D]")
    formation = np.array([d in forms for d in cal["date"].to_list()])
    extra = {c: arr(bars, c, np.float32, None) for c in BAR_COLS}
    extra |= {c: arr(bars, c, np.float64, None) for c in RET_COLS}
    return Panel(
        dates=dates,
        ids=ids,
        ret=ret,
        logp=logp,
        dv=dv,
        suspect=suspect,
        member=member,
        primary=primary & member,
        sic2=sic2,
        cik=[cik_of.get(i) for i in ids],
        formation=formation,
        **extra,
    )


def _session_vwap(ids: list[str], first: date, last: date, end: date | None) -> pl.LazyFrame:
    """Regular-session VWAP (09:30 to the close, closing auction included, price-eligible
    trades only) from the tick-trade summary. The daily bar's ``vwap`` also weights after-hours
    trades, which are not known at the close: the panel uses it only where this has no row."""
    from veyra.intraday import trades as tr

    frames = [tr.scan()]  # includes the holdout parts when the holdout is open
    if (end is None or end.year >= tr.HOLDOUT_START_YEAR) and not config.HOLDOUT_OPEN:
        frames.append(tr.scan_holdout())
    return (
        pl.concat([f.select("security_id", "session_date", "vwap") for f in frames])
        .filter(
            pl.col("security_id").is_in(ids)
            & pl.col("session_date").is_between(first, last)
            & (pl.col("vwap") > 0)
        )
        .select(
            "security_id", pl.col("session_date").alias("date"), pl.col("vwap").alias("_rth_vwap")
        )
    )


BAR_COLS = ("open", "high", "low", "close", "vwap", "volume", "trades", "split", "div")
RET_COLS = ("r_on", "r_id", "r_vwap")
CACHE_VERSION = 6  # bump when the panel's content changes


def cache_path(end: date | None = DEV_END, size: int = universe.SIZE) -> Path:
    """File of ``cached(end, size)``: under the universe's ``research_dir``, named by the
    panel's last session."""
    tag = "all" if end is None else end.isoformat()
    return research_dir(size) / f"panel_v{CACHE_VERSION}_{tag}.npz"


def cached(end: date | None = DEV_END, size: int = universe.SIZE) -> Panel:
    """``load(end, size)``, read from ``cache_path(end, size)`` if it was built before, else
    built and saved there. Delete the file (or bump ``CACHE_VERSION``) after rebuilding the
    clean layer or the universe."""
    path = cache_path(end, size)
    if path.exists():
        return load_file(path)
    p = load(end, size)
    path.parent.mkdir(parents=True, exist_ok=True)
    save(p, path)
    return p


def market_return(p: Panel, mask: np.ndarray | None = None) -> np.ndarray:
    """Equal-weighted return of the members held at the previous close: the benchmark for
    beta. Row t is the return earned over session t by the members of session t-1."""
    held = p.member if mask is None else mask
    prev = np.zeros_like(held)
    prev[1:] = held[:-1]
    r = np.where(prev, np.nan_to_num(p.ret), 0.0)
    n = prev.sum(axis=1)
    return np.divide(r.sum(axis=1), n, out=np.zeros(p.T), where=n > 0)


_ARRAYS = ("dates", "ret", "logp", "dv", "suspect", "member", "primary", "sic2", "formation")


def save(p: Panel, path) -> None:
    """Write the panel to an .npz file (for worker processes and the cache)."""
    opt = {k: getattr(p, k) for k in BAR_COLS + RET_COLS if getattr(p, k) is not None}
    np.savez(
        path,
        **{k: getattr(p, k) for k in _ARRAYS},
        **opt,
        ids=np.array(p.ids),
        cik=np.array(["" if c is None else c for c in p.cik]),
    )


def load_file(path) -> Panel:
    """The panel of a ``save`` file. Its arrays are memory-mapped read-only (``_mapped``):
    processes share one copy through the page cache, and writing to one fails."""
    z = np.load(path, allow_pickle=False)
    m = _mapped(path)

    def get(k):
        return m[k] if k in m else z[k]

    opt = {k: get(k) for k in BAR_COLS + RET_COLS if k in z.files}
    return Panel(
        **{k: get(k) for k in _ARRAYS},
        **opt,
        ids=[str(i) for i in z["ids"]],
        cik=[str(c) or None for c in z["cik"]],
    )


def _mapped(path) -> dict[str, np.ndarray]:
    """Read-only memory maps of the numeric members of an .npz written by ``np.savez``, which
    stores each member uncompressed as a .npy file: the array starts after the member's zip
    local header and its .npy header. (Most start at an offset that is not a multiple of
    their item size; numpy handles such unaligned arrays, a little more slowly.)"""
    out = {}
    with zipfile.ZipFile(path) as zf, open(path, "rb") as fh:
        for info in zf.infolist():
            if info.compress_type != zipfile.ZIP_STORED or not info.filename.endswith(".npy"):
                continue
            fh.seek(info.header_offset)
            head = fh.read(30)
            if head[:4] != b"PK\x03\x04":
                continue
            name_len, extra_len = struct.unpack("<HH", head[26:30])
            fh.seek(info.header_offset + 30 + name_len + extra_len)
            version = np.lib.format.read_magic(fh)
            if version not in ((1, 0), (2, 0)):
                continue
            read = np.lib.format.read_array_header_1_0 if version == (1, 0) else (
                np.lib.format.read_array_header_2_0)  # fmt: skip
            shape, fortran, dtype = read(fh)
            if dtype.hasobject or dtype.kind not in "biufcmM" or 0 in shape:
                continue
            mm = np.memmap(path, dtype=dtype, mode="r", offset=fh.tell(), shape=shape,
                           order="F" if fortran else "C")  # fmt: skip
            out[info.filename[:-4]] = np.asarray(mm)  # a plain read-only ndarray view
    return out
