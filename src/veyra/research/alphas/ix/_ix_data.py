"""Daily (T, N) panels built from intraday data, for the ``ix`` alphas (ideas J13, J16).

Three sources, each laid on the daily panel's rows (sessions) and columns (securities) and
cached as float32 ``.npy`` under ``<panel.research_dir()>/ix/<key>/``. The key (:func:`_key`)
hashes, like the dx and rx caches (``research.sources``):

- ``VERSION``;
- the input files the builders read, by path, size and modification time (``input_patterns``:
  the tick-trade parts, the minute-bar daily features and their monthly parts, the 5-minute
  bar years), for the years research reads; frozen for a whole ``library.run`` (``STAMP_ENV``);
- the code of this module and of the modules it imports (``sources.code``);
- the panel (``sources.panel_tag``: sessions, securities, prices, dollar volume, membership).

So a rebuilt input, a builder change or another panel starts a new folder and the arrays are
built again on first use; old folders are left unread. The dx FL group reads the trade
arrays through :func:`_path` (``_fl_data.trades``), so it follows the same key, and its own
key carries :func:`input_stamp` (its arrays built from trade columns follow the files too).

- :func:`trades` - a column of the tick-trade summary (``veyra.intraday.trades.scan``);
- :func:`feats` - a column of the minute-bar daily features (``veyra.intraday.features``);
- :func:`bars` - per-session statistics of the 5-minute bars (:func:`build_bar_stats`), for
  the years the bar panel is built (``veyra.research.intraday.bars.years_built``); other
  rows are NaN.

**Point in time.** Row t holds session t's value. The harness uses row t at the close of
session t, so whole-session values are "through 16:00" (they include the last half hour and,
for some trade-summary columns, the closing auction). The ``*_1530`` / ``*_first30`` trade
columns and the bar statistics named ``*_e`` (buckets up to 15:30; 12:30 on early closes)
are known by 15:30. After-hours volume (``volume_post``, ``post_volume``) is known only after
the close: alphas must lag it a session.
"""

from __future__ import annotations

import hashlib
import os
import warnings
from collections.abc import Callable
from functools import cache
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import sources
from veyra.research.panel import Panel, research_dir

ROOT = research_dir() / "ix"
VERSION = 2  # 2: keyed on the input files, the code and the panel's content
NB = 78
CUT = 71  # bucket that ends at 15:30
CUT_EARLY = 35  # bucket that ends at 12:30 (early closes, 13:00)


def input_patterns() -> tuple[str, ...]:
    """Glob patterns (under ``config.DATA_DIR``) of the files the builders read: the
    tick-trade parts and the minute-bar features (with the monthly parts they are built from)
    of the years ``trades.scan`` and :func:`feats` read (the holdout years only when the
    holdout is open), and the 5-minute bar years. Hundreds of files: hashed by size and
    modification time only."""
    from veyra.intraday import trades as tr

    stop = config.HOLDOUT_END.year + 1 if config.HOLDOUT_OPEN else tr.HOLDOUT_START_YEAR
    years = range(2004, stop)
    # parts/ before 2022, parts_holdout/ from 2022 (``trades.parts_dir``)
    pats = [(tr.parts_dir(y, Path("clean/intraday/trades")) / "*.parquet").as_posix()
            for y in years]  # fmt: skip
    pats += [f"clean/intraday/parts/{y}/*.parquet" for y in years]
    pats += ["clean/intraday/daily_features.parquet"]
    if config.HOLDOUT_OPEN:
        pats += ["clean/intraday/daily_features_holdout.parquet"]
    pats += ["research/intraday/bars5/*/meta.json", "research/intraday/bars5/*/*.npy"]
    return tuple(pats)


# A run of many processes (``library.run``) computes the stamp once, in the parent, and
# passes it to every worker through this environment variable, so a part rewritten while the
# run goes on cannot give two workers two keys.
STAMP_ENV = "VEYRA_IX_INPUT_STAMP"


def input_stamp() -> str:
    """Hash of the input files (``input_patterns``; once per process), or the value of the
    environment variable ``STAMP_ENV`` when it is set (a run's frozen stamp)."""
    return os.environ.get(STAMP_ENV) or sources.files(input_patterns())


@cache
def _tag() -> str:
    """Hash of everything but the panel (once per process; :func:`clear` forgets it)."""
    h = hashlib.blake2b(digest_size=8)
    h.update(f"ix|v{VERSION}|".encode())
    h.update(input_stamp().encode())
    h.update(sources.code((__name__,)).encode())
    return h.hexdigest()


def _key(p: Panel) -> str:
    """Folder name of the arrays of panel ``p`` (see the module docstring)."""
    h = hashlib.blake2b(digest_size=8)
    h.update(_tag().encode())
    h.update(sources.panel_tag(p).encode())
    return h.hexdigest()


def clear() -> None:
    """Forget the memoised key parts (tests; a long session after a data rebuild)."""
    _tag.cache_clear()
    sources.clear()


def _path(p: Panel, name: str):
    return ROOT / _key(p) / f"{name}.npy"


def _cached(p: Panel, name: str, fn: Callable[[], np.ndarray]) -> np.ndarray:
    path = _path(p, name)
    if path.exists():
        return np.load(path, mmap_mode="r")
    a = np.asarray(fn(), dtype=np.float32)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{name}.{os.getpid()}.tmp.npy")
    np.save(tmp, a)
    try:
        os.replace(tmp, path)
    except OSError:
        tmp.unlink(missing_ok=True)
    return np.load(path, mmap_mode="r")


def _lay(p: Panel, df: pl.DataFrame, cols: list[str], date_col: str) -> dict[str, np.ndarray]:
    """Long (security_id, date, cols...) -> {col: (T, N)} on the panel's rows and columns. A
    (security_id, date) that appears more than once keeps its last row in ``df``'s order (two
    in the 2011 minute-bar features)."""
    pos = pl.DataFrame({"security_id": p.ids, "_c": np.arange(p.N, dtype=np.int64)})
    df = df.unique(["security_id", date_col], keep="last", maintain_order=True)
    df = df.join(pos, on="security_id", how="inner")
    d = df[date_col].to_numpy().astype("datetime64[D]")
    r = np.searchsorted(p.dates, d)
    ok = (r < p.T) & (p.dates[np.minimum(r, p.T - 1)] == d)
    c = df["_c"].to_numpy()
    out = {}
    for col in cols:
        a = np.full((p.T, p.N), np.nan, dtype=np.float32)
        v = df[col].cast(pl.Float64).to_numpy()
        a[r[ok], c[ok]] = v[ok]
        out[col] = a
    return out


def trades(p: Panel, col: str) -> np.ndarray:
    """(T, N) column of the tick-trade summary (NaN where the security has no row)."""

    def f():
        from veyra.intraday import trades as tr

        last = p.dates[-1].astype("datetime64[D]").item()
        df = (
            tr.scan()
            .filter(pl.col("session_date") <= last)
            .select("security_id", "session_date", col)
            .collect()
        )
        return _lay(p, df, [col], "session_date")[col]

    return _cached(p, f"tr_{col}", f)


def feats(p: Panel, col: str) -> np.ndarray:
    """(T, N) column of the minute-bar daily features (``veyra.intraday.features``): the
    research file, and the holdout file too when the holdout is open."""

    def f():
        from veyra.intraday import features as F

        last = p.dates[-1].astype("datetime64[D]").item()
        paths = [F.FEATURES]
        if config.HOLDOUT_OPEN and F.FEATURES_HOLDOUT.exists():
            paths.append(F.FEATURES_HOLDOUT)
        df = (
            pl.scan_parquet(paths)
            .filter(pl.col("session_date") <= last)
            .select("security_id", "session_date", col)
            .collect()
        )
        return _lay(p, df, [col], "session_date")[col]

    return _cached(p, f"ft_{col}", f)


# --------------------------------------------------------------------------- bar statistics

BAR_STATS = (
    # realised moments of 5-minute log returns (bucket 0 from the official open), full session
    # (_f, buckets 0-77) and through 15:30 (_e, buckets 0-71)
    "rv", "rskew", "rkurt", "rsneg", "sjv", "jump", "njump", "ac1", "nobs",
    # returns over parts of the session
    "r_first30",  # open -> 10:00
    "r_cut",  # open -> 15:30 (12:30 early)
    "r_pre_cut",  # 15:00 -> 15:30 (12:00 -> 12:30 early)
    # volume profile
    "vs_first30",  # share of volume (to the cut) in the first 30 minutes
    "vs_pre_cut",  # share of volume (to the cut) in the half hour before the cut
    "vhhi",  # Herfindahl of the bucket volume shares (to the cut)
    # range and close location, to the cut
    "range_cut",  # log(high / low)
    "clv_cut",  # (last - low) / (high - low) at the cut
)  # fmt: skip


def moments(r: np.ndarray) -> dict[str, np.ndarray]:
    """Realised moments over axis 1 of r (D, K, N) of log returns (NaN skipped).

    - ``rv``: sum r^2; ``rskew``: sqrt(n) sum r^3 / rv^1.5 and ``rkurt``: n sum r^4 / rv^2
      (Amaya, Christoffersen, Jacobs & Vasquez 2015);
    - ``rsneg``: downside semivariance share sum r^2 1(r<0) / rv; ``sjv``: signed jump
      variation (RS+ - RS-) / rv (Patton & Sheppard 2015);
    - ``jump``: max(rv - bv, 0) / rv with bipower variation bv = (pi/2) n/(n-1) sum |r_k||r_k-1|;
      ``njump``: count of |r_k| > 4 sqrt(bv / n);
    - ``ac1``: first-order autocorrelation sum r_k r_k-1 / rv; ``nobs``: returns used.
    """
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        ok = np.isfinite(r)
        x = np.where(ok, r, 0.0)
        n = ok.sum(axis=1).astype(np.float64)
        x2 = x * x
        rv = x2.sum(axis=1)
        s3 = (x2 * x).sum(axis=1)
        s4 = (x2 * x2).sum(axis=1)
        neg = (x2 * (x < 0)).sum(axis=1)
        pos = rv - neg
        ax = np.abs(x)
        prod = (ax[:, 1:] * ax[:, :-1]).sum(axis=1)
        npair = (ok[:, 1:] & ok[:, :-1]).sum(axis=1)
        bv = (np.pi / 2) * np.where(npair > 0, prod * n / np.maximum(npair, 1), np.nan)
        thr = 4.0 * np.sqrt(bv / np.maximum(n, 1))
        nj = (ax > thr[:, None, :]).sum(axis=1).astype(np.float64)
        ac = (x[:, 1:] * x[:, :-1]).sum(axis=1)
        good = (n >= 10) & (rv > 0)
        out = {
            "rv": rv,
            "rskew": np.sqrt(n) * s3 / rv**1.5,
            "rkurt": n * s4 / rv**2,
            "rsneg": neg / rv,
            "sjv": (pos - neg) / rv,
            "jump": np.clip(rv - bv, 0, None) / rv,
            "njump": nj,
            "ac1": ac / rv,
            "nobs": n,
        }
    return {k: np.where(good | (k == "nobs"), v, np.nan) for k, v in out.items()}


def _year_stats(b, p: Panel) -> dict[str, np.ndarray]:
    """{stat: (D, N_members)} for one year of bars (members only, ETFs dropped)."""
    from veyra.research.intraday import features as F

    m = b.col >= 0
    r = F.ret5(b, p)[:, :, m]
    c = np.asarray(b.close, dtype=np.float64)[:, :, m]
    hi = np.asarray(b.high, dtype=np.float64)[:, :, m]
    lo = np.asarray(b.low, dtype=np.float64)[:, :, m]
    v = np.asarray(b.volume, dtype=np.float64)[:, :, m]
    o = b.daily(p, p.open)[:, m].astype(np.float64)
    D = r.shape[0]
    early = np.asarray(b.early, dtype=bool)
    cut = np.where(early, CUT_EARLY, CUT)
    k = np.arange(NB)
    # bucket masks: full session and up to the cut
    upto = k[None, :] <= cut[:, None]  # (D, 78)
    out: dict[str, np.ndarray] = {}
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for tag, mask in (("_f", np.ones((D, NB), bool)), ("_e", upto)):
            mo = moments(np.where(mask[:, :, None], r, np.nan))
            for s, a in mo.items():
                out[s + tag] = a
        dd = np.arange(D)
        lo_ = np.log
        out["r_first30"] = lo_(c[:, 5] / o)
        out["r_cut"] = lo_(c[dd, cut] / o)
        out["r_pre_cut"] = lo_(c[dd, cut] / c[dd, cut - 6])
        vm = np.where(upto[:, :, None], v, np.nan)
        vt = np.nansum(vm, axis=1)
        out["vs_first30"] = np.nansum(vm[:, :6], axis=1) / vt
        pre = (k[None, :] > (cut - 6)[:, None]) & upto
        out["vs_pre_cut"] = np.nansum(np.where(pre[:, :, None], v, 0.0), axis=1) / vt
        sh = vm / vt[:, None, :]
        out["vhhi"] = np.nansum(sh * sh, axis=1)
        H = np.nanmax(np.where(upto[:, :, None], hi, np.nan), axis=1)
        L = np.nanmin(np.where(upto[:, :, None], lo, np.nan), axis=1)
        out["range_cut"] = lo_(H / L)
        out["clv_cut"] = (c[dd, cut] - L) / (H - L)
        for s in ("vs_first30", "vs_pre_cut", "vhhi"):
            out[s] = np.where(vt > 0, out[s], np.nan)
        out["clv_cut"] = np.where(H > L, out["clv_cut"], np.nan)
    return out


def bar_stat_names() -> list[str]:
    tagged = {"rv", "rskew", "rkurt", "rsneg", "sjv", "jump", "njump", "ac1", "nobs"}
    out = []
    for s in BAR_STATS:
        out += [s + "_f", s + "_e"] if s in tagged else [s]
    return out


def build_bar_stats(p: Panel, years: list[int] | None = None) -> None:
    """Compute every bar statistic for the built bar years and cache them (one pass)."""
    from veyra.research.intraday import bars as B

    names = bar_stat_names()
    if all(_path(p, f"bs_{s}").exists() for s in names):
        return
    acc = {s: np.full((p.T, p.N), np.nan, dtype=np.float32) for s in names}
    for y in years or B.years_built():
        b = B.load_year(y, fields=("open", "high", "low", "close", "volume"))
        st = _year_stats(b, p)
        rows = b.rows_in(p)
        cols = b.col[b.col >= 0]
        for s in names:
            acc[s][np.ix_(rows, cols)] = st[s].astype(np.float32)
        del b, st
    for s in names:
        _cached(p, f"bs_{s}", lambda s=s: acc[s])


def bars(p: Panel, stat: str) -> np.ndarray:
    """(T, N) bar statistic (see ``BAR_STATS``; NaN outside the bar years)."""
    path = _path(p, f"bs_{stat}")
    if not path.exists():
        if stat not in bar_stat_names():
            raise KeyError(f"unknown bar statistic {stat!r}")
        build_bar_stats(p)
    return np.load(path, mmap_mode="r")
