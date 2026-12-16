"""Dense 5-minute bar panel of the regular session, one memory-mapped block per year.

**Layout.** ``data/research/intraday/bars5/<year>/``: ``meta.json`` (ids, daily-panel columns,
ETF tickers), ``dates.npy`` (D,) and one ``(D, 78, N_y)`` float32 ``.npy`` per field. The
columns of a year are the securities that were universe members on any session of that year
(the daily panel's order) followed by the ETFs (SPY, QQQ, sector SPDRs, ...).

**Buckets.** Bucket k holds the minute bars that *start* in [09:30 + 5k, 09:30 + 5k + 5)
(Massive's minute ``ts`` is the start of the minute), so its values are known at
``09:30 + 5(k + 1)``: bucket 0 ends at 09:35, bucket 71 at 15:30, bucket 77 at 16:00. On early
closes (13:00) buckets 42+ are NaN. The opening auction print is in bucket 0; the closing
auction is not in the minute bars at all (use the daily panel's ``close``).

**Fields.**

- ``open``, ``high``, ``low``: of the trades in the bucket (NaN: no trade);
- ``close``: last trade price at the end of the bucket, carried forward within the session
  (NaN before the session's first trade; ``trades == 0`` marks a stale price);
- ``vwap``: Massive's per-bar VWAP where present (REST minute bars), else the volume-weighted
  (h + l + c) / 3 of the minute bars; NaN without volume;
- ``volume``, ``trades``: shares and trade count in the bucket (0 without trades).

Prices are raw (as traded): compare them within a session only; across sessions use the daily
panel's returns (``r_on``: previous close to open, with splits and dividends).

**Spread inputs** (``ar_num``, ``ar_n``, shape ``(D, 13, N_y)``): per half hour, the sum and
count of the Abdi-Ranaldo products ``4 (c_t - m_t)(c_t - m_{t+1})`` over consecutive minute
bars (log close c, log mid-range m = (h + l) / 2), the raw material of
``costs.spread_estimate``.

**Holdout.** Only years up to ``LAST_YEAR`` (the daily panel's last year, ``panel.DEV_END``)
can be built or loaded; the research windows are those of ``veyra.research.panel``.

**Panel columns.** ``col`` indexes the daily panel the year was built against. A panel with
other columns (a new universe, say) is refused by :meth:`Bars.rows_in` (and so by
:meth:`Bars.daily`): rebuild the year with :func:`build_year`.
"""

from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import flat
from veyra.intraday import minute as M
from veyra.research import panel as P

log = logging.getLogger(__name__)

ROOT = config.DATA_DIR / "research" / "intraday" / "bars5"
VERSION = 2  # 2: bucket VWAP from bars.minute_price (out-of-range minute VWAPs dropped)
BUCKET_MIN = 5
NB = (M.REG_CLOSE_MIN - M.REG_OPEN_MIN) // BUCKET_MIN  # 78
NB_EARLY = (M.EARLY_CLOSE_MIN - M.REG_OPEN_MIN) // BUCKET_MIN  # 42
NH = NB // 6  # 13 half hours
FIELDS = ("open", "high", "low", "close", "vwap", "volume", "trades")
SPREAD_FIELDS = ("ar_num", "ar_n")
LAST_YEAR = P.DEV_END.year  # the sealed holdout is never built


def bucket_end(k: int) -> str:
    """Clock time ("HH:MM") at which bucket k is complete."""
    m = M.REG_OPEN_MIN + BUCKET_MIN * (k + 1)
    return f"{m // 60:02d}:{m % 60:02d}"


def bucket_of(hhmm: str) -> int:
    """The bucket that ends at ``hhmm`` (e.g. "15:30" -> 71)."""
    h, m = map(int, hhmm.split(":"))
    k = (h * 60 + m - M.REG_OPEN_MIN) // BUCKET_MIN - 1
    if not 0 <= k < NB or (h * 60 + m - M.REG_OPEN_MIN) % BUCKET_MIN:
        raise ValueError(f"{hhmm} is not a bucket end")
    return k


@dataclass
class Bars:
    """One year of 5-minute bars (arrays are read-only memory maps)."""

    year: int
    dates: np.ndarray  # (D,) datetime64[D]
    ids: list[str]  # (N,)
    col: np.ndarray  # (N,) column in the daily panel, -1 for ETFs
    etf: dict[str, int]  # ticker -> column, for the ETFs
    early: np.ndarray  # (D,) bool, 13:00 close
    data: dict[str, np.ndarray] = field(repr=False)

    def __getattr__(self, name: str) -> np.ndarray:
        d = self.__dict__.get("data", {})
        if name in d:
            return d[name]
        raise AttributeError(name)

    @property
    def D(self) -> int:  # noqa: N802
        return len(self.dates)

    @property
    def N(self) -> int:  # noqa: N802
        return len(self.ids)

    def rows_in(self, p: P.Panel) -> np.ndarray:
        """(D,) row of each session in the daily panel (which must have the columns the bars
        were built against)."""
        self._check_columns(p)
        r = np.searchsorted(p.dates, self.dates)
        if not np.array_equal(p.dates[r], self.dates):
            raise ValueError("bar sessions missing from the daily panel")
        return r

    def _check_columns(self, p: P.Panel) -> None:
        """``col`` must point at the same securities in ``p``: a panel built on another
        universe would otherwise silently feed every daily array to the wrong names."""
        if self.__dict__.get("_checked_ids") is p.ids:
            return
        m = self.col >= 0
        cols = self.col[m]
        ids = np.asarray(self.ids, dtype=object)[m]
        if cols.size and (cols.max() >= len(p.ids) or not all(
                p.ids[c] == s for c, s in zip(cols.tolist(), ids, strict=True))):  # fmt: skip
            raise ValueError(
                f"bars5 {self.year} was built against another daily panel (other "
                f"columns): rebuild it with bars.build_year({self.year})"
            )
        self.__dict__["_checked_ids"] = p.ids

    def daily(self, p: P.Panel, arr: np.ndarray, fill=np.nan) -> np.ndarray:
        """(D, N) slice of a daily-panel array (T, N_panel) on this year's sessions and
        columns (``fill`` for the ETFs)."""
        r = self.rows_in(p)
        out = np.full((self.D, self.N), fill, dtype=np.result_type(arr.dtype, type(fill)))
        m = self.col >= 0
        out[:, m] = arr[r][:, self.col[m]]
        return out


def year_dir(year: int, root: Path = ROOT) -> Path:
    return root / str(year)


def load_year(year: int, root: Path = ROOT, fields=FIELDS + SPREAD_FIELDS) -> Bars:
    if year > LAST_YEAR:
        raise PermissionError(f"{year} is in the holdout")
    d = year_dir(year, root)
    meta = json.loads((d / "meta.json").read_text())
    if meta.get("version") != VERSION:
        raise RuntimeError(f"bars5 {year} is version {meta.get('version')}; rebuild it")
    data = {f: np.load(d / f"{f}.npy", mmap_mode="r") for f in fields}
    return Bars(
        year=year,
        dates=np.load(d / "dates.npy"),
        ids=meta["ids"],
        col=np.array(meta["col"], dtype=np.int64),
        etf=meta["etf"],
        early=np.load(d / "early.npy"),
        data=data,
    )


def years_built(root: Path = ROOT) -> list[int]:
    return sorted(int(d.name) for d in root.glob("[0-9]" * 4) if (d / "meta.json").exists())


# --------------------------------------------------------------------------- build


def _columns(p: P.Panel, year: int, etf_ids: dict[str, str]) -> tuple[list[str], list[int]]:
    rows = (p.dates >= np.datetime64(f"{year}-01-01")) & (p.dates <= np.datetime64(f"{year}-12-31"))
    mem = np.flatnonzero(p.member[rows].any(axis=0))
    ids = [p.ids[c] for c in mem] + list(etf_ids.values())
    return ids, [int(c) for c in mem] + [-1] * len(etf_ids)


def _etf_ids(year: int) -> dict[str, str]:
    """ticker -> security_id of the ETFs that have bars in the year."""
    f = flat.month_path(year, 6)
    lf = pl.scan_parquet(f if f.exists() else flat.month_path(year, 1))
    got = (
        lf.filter(pl.col("ticker").is_in(list(M.ETF_TICKERS)))
        .select("ticker", "security_id")
        .unique()
        .collect()
    )
    return dict(sorted(zip(got["ticker"], got["security_id"], strict=True)))


def minute_price() -> pl.Expr:
    """A minute bar's average trade price: Massive's VWAP when it lies inside the bar's
    [low, high], else (h + l + c) / 3. Massive's VWAP falls outside the range on 0.4-10% of
    minute bars (2-4% for SPY, more late in the day), apparently from off-price prints that
    count in the VWAP but not in the high / low, and the error leans against the day's move."""
    v = pl.col("vwap").cast(pl.Float64)
    hlc3 = (pl.col("high") + pl.col("low") + pl.col("close")).cast(pl.Float64) / 3
    ok = (v > 0) & (v >= pl.col("low").cast(pl.Float64) * (1 - 1e-6)) & (
        v <= pl.col("high").cast(pl.Float64) * (1 + 1e-6))  # fmt: skip
    return pl.when(ok.fill_null(False)).then(v).otherwise(hlc3)


def _bucketise(bars: pl.DataFrame) -> pl.DataFrame:
    """Regular-session minute bars -> one row per (security, session, bucket), plus the
    Abdi-Ranaldo products per (security, session, half hour)."""
    ts = pl.col("ts").dt.convert_time_zone(M.NY_TZ)
    mod = ts.dt.hour().cast(pl.Int32) * 60 + ts.dt.minute().cast(pl.Int32)
    return (
        bars.filter(pl.col("regular"))
        .with_columns(
            ((mod - M.REG_OPEN_MIN) // BUCKET_MIN).alias("k"),
            (minute_price() * pl.col("volume")).alias("pv"),
        )
        .filter(pl.col("k").is_between(0, NB - 1))
    )


def _ar_products(b: pl.DataFrame) -> pl.DataFrame:
    """Abdi-Ranaldo products of consecutive minute bars (both present, same session)."""
    ts = pl.col("ts").dt.convert_time_zone(M.NY_TZ)
    mod = ts.dt.hour().cast(pl.Int32) * 60 + ts.dt.minute().cast(pl.Int32)
    c = pl.col("close").cast(pl.Float64).log()
    m = ((pl.col("high").cast(pl.Float64) + pl.col("low").cast(pl.Float64)) / 2).log()
    g = ["security_id", "session_date"]
    return (
        b.sort("security_id", "ts")
        .with_columns(mod.alias("mod"), c.alias("c"), m.alias("m"))
        .with_columns(
            pl.col("m").shift(-1).over(g).alias("m1"),
            pl.col("mod").shift(-1).over(g).alias("mod1"),
        )
        .filter((pl.col("mod1") - pl.col("mod")) == 1)
        .with_columns(
            (4 * (pl.col("c") - pl.col("m")) * (pl.col("c") - pl.col("m1"))).alias("ar"),
            ((pl.col("mod") - M.REG_OPEN_MIN) // 30).alias("h"),
        )
        .filter(pl.col("h").is_between(0, NH - 1) & pl.col("ar").is_finite())
        .group_by("security_id", "session_date", "h")
        .agg(pl.col("ar").sum().alias("ar_num"), pl.len().alias("ar_n"))
    )


def build_year(year: int, p: P.Panel | None = None, root: Path = ROOT) -> Path:
    """Build one year (months merged REST-first, see ``flat.month_bars``)."""
    if year > LAST_YEAR:
        raise PermissionError(f"{year} is in the holdout")
    t0 = time.time()
    p = p or P.cached()
    etf = _etf_ids(year)
    ids, cols = _columns(p, year, etf)
    pos = {s: i for i, s in enumerate(ids)}
    sessions = [d for d in M.trading_sessions() if d.year == year]
    dates = np.array(sessions, dtype="datetime64[D]")
    drow = {d: i for i, d in enumerate(sessions)}
    early_set = M.early_closes(year, year)
    early = np.array([d in early_set for d in sessions])
    D, N = len(sessions), len(ids)
    arr = {f: np.full((D, NB, N), np.nan, dtype=np.float32) for f in FIELDS}
    arr["volume"][:] = 0
    arr["trades"][:] = 0
    sp = {f: np.zeros((D, NH, N), dtype=np.float32) for f in SPREAD_FIELDS}
    idf = pl.DataFrame({"security_id": ids, "j": np.arange(N, dtype=np.int64)})
    for month in range(1, 13):
        raw = flat.month_bars(year, month)
        if raw.is_empty():
            continue
        raw = raw.join(idf, on="security_id", how="semi")
        b = _bucketise(raw)
        agg = (
            b.sort("security_id", "ts")
            .group_by("security_id", "session_date", "k")
            .agg(
                pl.col("open").first(),
                pl.col("high").max(),
                pl.col("low").min(),
                pl.col("close").last(),
                pl.col("volume").sum(),
                pl.col("pv").sum(),
                pl.col("trades").sum(),
            )  # fmt: skip
            .with_columns((pl.col("pv") / pl.col("volume")).alias("vwap"))
            .join(idf, on="security_id")
        )
        di = np.array([drow[d] for d in agg["session_date"].to_list()], dtype=np.int64)
        ki = agg["k"].to_numpy().astype(np.int64)
        ji = agg["j"].to_numpy()
        for f in FIELDS:
            v = agg[f].cast(pl.Float64).to_numpy()
            if f == "vwap":
                v = np.where(agg["volume"].to_numpy() > 0, v, np.nan)
            arr[f][di, ki, ji] = v
        ar = _ar_products(b).join(idf, on="security_id")
        di = np.array([drow[d] for d in ar["session_date"].to_list()], dtype=np.int64)
        hi, ji = ar["h"].to_numpy().astype(np.int64), ar["j"].to_numpy()
        sp["ar_num"][di, hi, ji] = ar["ar_num"].to_numpy()
        sp["ar_n"][di, hi, ji] = ar["ar_n"].to_numpy()
        log.info("bars5 %d-%02d: %d bars -> %d buckets", year, month, raw.height, agg.height)
    # carry the last trade price forward within each session
    c = arr["close"]
    idx = np.where(np.isfinite(c), np.arange(NB)[None, :, None], -1)
    np.maximum.accumulate(idx, axis=1, out=idx)
    c[:] = np.where(idx >= 0, np.take_along_axis(c, np.clip(idx, 0, None), axis=1), np.nan)
    c[early, NB_EARLY:, :] = np.nan
    out = year_dir(year, root)
    tmp = out.with_name(f"{year}.tmp{os.getpid()}")
    tmp.mkdir(parents=True, exist_ok=True)
    for f, a in {**arr, **sp}.items():
        np.save(tmp / f"{f}.npy", a)
    np.save(tmp / "dates.npy", dates)
    np.save(tmp / "early.npy", early)
    meta = {"version": VERSION, "year": year, "ids": ids, "col": cols, "etf": {
        t: pos[s] for t, s in etf.items()}, "built": date.today().isoformat()}  # fmt: skip
    (tmp / "meta.json").write_text(json.dumps(meta))
    if out.exists():
        import shutil

        shutil.rmtree(out)
    tmp.rename(out)
    log.info("bars5 %d: %d sessions x %d names in %.0fs", year, D, N, time.time() - t0)
    return out


def build(years: list[int], root: Path = ROOT) -> None:
    p = P.cached()
    for y in years:
        build_year(y, p, root)
