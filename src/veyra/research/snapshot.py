"""The 15:30 snapshot on the research panel's grid (round-2 decision 1).

A round-2 score for session t is computed at 15:30 ET (12:30 on early closes) and filled at the
close of t. Day t is cut at the cutoff: its numbers come from the minute bars that start before
it (``veyra.intraday.features``: ``last_1530``, ``high_1530``, ``low_1530``, ``volume_1530``,
``trades_1530``, ``vwap_1530``, ``n_minutes_1530``), never from the daily bar. Sessions before
t keep their full daily bars; the open of t and ``r_on[t]`` (previous close -> open) are
usable. Derived arrays:

- ``q_1530 = last_1530 / close`` (same session, both as traded: no split adjustment needed);
- ``r_1530[t] = (1 + ret[t]) * q_1530[t] - 1``: close of t-1 -> 15:30 of t, with splits and
  dividends (the dividend is scaled by ``q``, a negligible approximation; the close of t
  cancels out);
- ``logp_1530[t] = logp[t] + log q_1530[t]`` (so ``logp_1530[t] - logp[t-k]`` is the log
  return from the close of t-k to 15:30 of t);
- ``r_id_1530 = last_1530 / open - 1`` (the daily bar's official open).

**No fallback.** Where a stock has no regular bar before the cutoff, every snapshot value is
NaN that session (``exec1530`` lets the close stand in with q = 1, which leaks the close into
the 15:30 panel; this module does not). Compare partial-session numbers with the same
09:30-15:30 window on earlier days, not with full-day bars: daily volume includes the closing
auction and extended hours.

Arrays are cached as ``.npy`` files (memory-mapped on load) under
``panel.research_dir()/snapshot/v<VERSION>_<panel tag>``, named like the close panel they are
built from (as ``exec1530._paths``), so another panel builds new files; a rebuilt features
file also triggers a rebuild. ``Ctx.snap`` (``veyra.research.alphas.base``) reads them, and
``Ctx.mcap_1530`` is the market capitalisation at 15:30 (``fund mcap * q_1530``).

**ETFs.** The minute-bar scope includes the ETFs of ``veyra.intraday.minute.ETF_TICKERS``
(33: broad market, sector SPDRs, industry, rates, credit and commodity funds), each over its
full history under the security that holds the ticker today. They are not universe members,
so they are not on the panel grid: ``etf_series`` gives their (T,) snapshot series on the
panel's sessions (``last_1530``, ``q_1530``, ``r_1530``, ``r_id_1530`` and the daily ``ret``,
``close``, ``open``), selected by security_id (tickers are resolved to the security that holds
them today, as the minute download did). This replaces the six ETFs with confirmed 15:30 prices
from the tick trades that the round-2 macro agents had.

**Checks on real data** (``checks()``, top-2000 panel, primary universe name-sessions
2012-2023, run 2026-12-16 after rebuilding the minute features):

- coverage, share with a snapshot: 99.7-99.8% every year (2012 99.82%, 2013 99.83%,
  2014 99.84%, 2015 99.78%, 2016 99.71%, 2017 99.75%, 2018 99.75%, 2019 99.79%,
  2020 99.81%, 2021 99.79%, 2022 99.81%, 2023 99.80%; about 497,000 a year);
- ``last_1530`` against the tick-trade ``last_1530`` (``veyra.intraday.trades``) where both
  exist (3.16 million name-sessions): median absolute difference 0.0002 bp, 99th percentile
  0.0005 bp; equal to the cent on 99.7%;
- full-session minute close against the daily close (5.96 million): median 2.2 bp,
  99th percentile 31 bp, 11.4% differ by more than 10 bp (the minute close is the last
  regular trade; the official close is the closing auction);
- median share of regular-session minute volume traded by the cutoff: 78.1%;
- ETFs: every minute-scope ETF has a snapshot on 100% of the sessions it has a daily bar.

Run ``uv run python -m veyra.research.snapshot --help``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import shutil
import time
from collections.abc import Mapping, Sequence
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel

log = logging.getLogger(__name__)

# 2 (2026-12-17, decision 12): derived fields other than ``logp_1530`` in the panel's float
# type (float32 by default)
VERSION = 2  # bump when the arrays change
KEEP = 3  # cache directories kept
ROOT = panel.research_dir() / "snapshot"
# from the minute features, float32, as traded
RAW = (
    "last_1530", "high_1530", "low_1530", "vwap_1530", "volume_1530", "trades_1530",
    "n_minutes_1530",
)  # fmt: skip
# computed in float64; stored in the panel's float type, ``logp_1530`` (a log price) in float64
DERIVED = ("q_1530", "r_1530", "logp_1530", "r_id_1530")
FIELDS = RAW + DERIVED


# --------------------------------------------------------------------------- building


def features_paths() -> list[Path]:
    """The minute features research code may read: the research file, and the holdout file
    only when the holdout is open (``config.HOLDOUT_OPEN``)."""
    from veyra.intraday import features as F

    paths = [F.FEATURES]
    if config.HOLDOUT_OPEN and F.FEATURES_HOLDOUT.exists():
        paths.append(F.FEATURES_HOLDOUT)
    return paths


def _session_frame(dates: np.ndarray) -> pl.DataFrame:
    return pl.DataFrame(
        {"session_date": dates.astype("datetime64[D]"), "_t": np.arange(len(dates))}
    ).with_columns(pl.col("session_date").cast(pl.Date))


def _read_features(ids: Sequence[str], dates: np.ndarray) -> pl.DataFrame:
    first = dates[0].astype("datetime64[D]").item()
    last = dates[-1].astype("datetime64[D]").item()
    return (
        pl.scan_parquet(features_paths())
        .filter(
            pl.col("session_date").is_between(first, last)
            & pl.col("security_id").is_in(pl.Series(list(ids), dtype=pl.String).implode())
        )
        .select("security_id", "session_date", *RAW)
        .collect()
    )


def grid(p: panel.Panel, df: pl.DataFrame | None = None) -> dict[str, np.ndarray]:
    """(T, N) float32 arrays of ``RAW`` on the panel's grid from the minute features (or
    ``df``, same columns); NaN where there is no snapshot (no regular bar before the cutoff,
    or no positive ``last_1530``), in every field at once."""
    if df is None:
        df = _read_features(p.ids, p.dates)
    idx = pl.DataFrame({"security_id": p.ids, "_i": np.arange(p.N, dtype=np.int64)})
    df = (
        df.join(idx, on="security_id")
        .join(_session_frame(p.dates), on="session_date")
        .filter((pl.col("n_minutes_1530") > 0) & (pl.col("last_1530") > 0))
    )
    t, i = df["_t"].to_numpy(), df["_i"].to_numpy()
    out = {}
    for c in RAW:
        a = np.full((p.T, p.N), np.nan, dtype=np.float32)
        a[t, i] = df[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
        out[c] = a
    return out


def derive(p: panel.Panel, raw: Mapping[str, np.ndarray]) -> dict[str, np.ndarray]:
    """``DERIVED`` from the raw snapshot and the panel's close, return, log price and open;
    NaN wherever an input is missing. Computed in float64; ``logp_1530`` is float64, the
    others in the panel's float type (``Panel.float_dtype``: float32 by default)."""
    last = np.asarray(raw["last_1530"], dtype=np.float64)
    close = p.close.astype(np.float64)
    opn = p.open.astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        q = np.where((close > 0) & (last > 0), last / close, np.nan)
        r_id = np.where((opn > 0) & (last > 0), last / opn - 1.0, np.nan)
        dt = p.ret.dtype if p.ret.dtype.kind == "f" else np.dtype(np.float64)
        return {
            "q_1530": q.astype(dt, copy=False),
            "r_1530": ((1.0 + p.ret.astype(np.float64)) * q - 1.0).astype(dt, copy=False),
            "logp_1530": p.logp.astype(np.float64) + np.log(q),
            "r_id_1530": r_id.astype(dt, copy=False),
        }


def build(p: panel.Panel, df: pl.DataFrame | None = None) -> dict[str, np.ndarray]:
    """Every field of ``FIELDS`` on the panel's grid."""
    raw = grid(p, df)
    return raw | derive(p, raw)


# --------------------------------------------------------------------------- cache


def cache_dir(p: panel.Panel) -> Path:
    """Directory of ``cached(p)``: named like the close panel (``panel.cache_path()``, as
    ``exec1530._paths``), by a hash of ``p``'s grid and prices, so another panel (end,
    universe, version or contents) never reads these files, and by the minute features'
    modification time, so a rebuilt features file builds new ones (files in use are
    memory-mapped and cannot be replaced on Windows)."""
    tag = panel.cache_path().stem.removeprefix("panel_")  # v<panel version>_<last session>
    src = hashlib.blake2b(repr(_source_stamp()).encode(), digest_size=3).hexdigest()
    return ROOT / f"v{VERSION}_{tag}_{_content_tag(p)}_{src}"


def _content_tag(p: panel.Panel) -> str:
    from veyra.research.alphas.base import price_tag

    h = hashlib.blake2b(digest_size=5)
    h.update(f"{p.T}|{p.N}|{p.dates[0]}|{p.dates[-1]}|{price_tag(p)}|".encode())
    h.update("\n".join(p.ids).encode())
    return h.hexdigest()


def _source_stamp() -> list[float]:
    return [round(f.stat().st_mtime, 3) for f in features_paths() if f.exists()]


def _load_dir(d: Path, names: Sequence[str] = FIELDS) -> dict[str, np.ndarray]:
    return {n: np.load(d / f"{n}.npy", mmap_mode="r") for n in names}


def cached(p: panel.Panel | None = None) -> dict[str, np.ndarray]:
    """``build(p)`` (default: the cached close panel, ``panel.cached()``), memory-mapped from
    ``cache_dir(p)``. Only the ``KEEP`` most recent directories are kept (those still
    mapped by another process stay until a later call)."""
    p = panel.cached() if p is None else p
    d = cache_dir(p)
    if (d / "meta.json").exists():
        return _load_dir(d)
    arrays = build(p)
    # one folder per process: two that build at once must not write into each other's
    tmp = d.with_name(f"{d.name}.{os.getpid()}.tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    for k, v in arrays.items():
        np.save(tmp / f"{k}.npy", v)
    meta = {"version": VERSION, "T": p.T, "N": p.N, "first": str(p.dates[0]),
            "last": str(p.dates[-1]), "sources": _source_stamp()}  # fmt: skip
    (tmp / "meta.json").write_text(json.dumps(meta))
    if (d / "meta.json").exists():  # another process finished first, and may be mapping it
        shutil.rmtree(tmp, ignore_errors=True)
        return _load_dir(d)
    if d.exists():  # a half-deleted old copy
        shutil.rmtree(d)
    os.replace(tmp, d)
    log.info("snapshot: wrote %s", d)
    old = sorted((x for x in ROOT.glob("v*") if x.is_dir() and not x.name.endswith(".tmp")),
                 key=lambda x: x.stat().st_mtime)[:-KEEP]  # fmt: skip
    day = time.time() - 86400
    left = [x for x in ROOT.glob("v*.tmp") if x.is_dir() and x.stat().st_mtime < day]
    for x in old + left:  # ``left``: folders of builds that were killed
        shutil.rmtree(x, ignore_errors=True)
    return _load_dir(d)


def arrays(p: panel.Panel) -> dict[str, np.ndarray]:
    """The snapshot of ``p`` (what ``Ctx.snap`` reads): ``cached(p)``."""
    return cached(p)


# --------------------------------------------------------------------------- ETFs


def etf_ids(tickers: Sequence[str] | None = None) -> dict[str, str]:
    """{ticker: security_id} of the minute-scope ETFs: the security that holds the ticker
    today, as the minute download chose it."""
    from veyra.intraday import minute as M

    tickers = list(M.ETF_TICKERS if tickers is None else tickers)
    tmap = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet")
    out = {}
    for tk in tickers:
        cur = tmap.filter(pl.col("ticker") == tk).sort("end_date")
        if cur.height:
            out[tk] = cur["security_id"][-1]
    return out


def etf_series(
    p: panel.Panel, ids: Mapping[str, str] | Sequence[str] | None = None
) -> dict[str, dict[str, np.ndarray]]:
    """15:30 snapshot series of ETFs on the panel's sessions: {label: {field: (T,) float64}}
    with fields ``last_1530``, ``q_1530``, ``r_1530``, ``r_id_1530``, ``ret``, ``close`` and
    ``open`` (daily clean bar). ``ids``: {label: security_id} (preferred), a list of
    security_ids (labels are the ids), or None for every minute-scope ETF by ticker. NaN
    where the ETF has no bar or no snapshot; nothing after the panel's last session is read."""
    from veyra.clean import prices

    if ids is None:
        ids = etf_ids()
    elif not isinstance(ids, Mapping):
        ids = {s: s for s in ids}
    sids = sorted(set(ids.values()))
    first = p.dates[0].astype("datetime64[D]").item()
    last = p.dates[-1].astype("datetime64[D]").item()
    sel = pl.Series(sids, dtype=pl.String).implode()
    daily = (
        prices.scan_research()
        .filter(pl.col("security_id").is_in(sel) & pl.col("date").is_between(first, last))
        .select(
            "security_id",
            pl.col("date").alias("session_date"),
            "ret",
            pl.col("close_clean").alias("close"),
            "open",
        )
        .collect()
    )
    feats = _read_features(sids, p.dates).filter(
        (pl.col("n_minutes_1530") > 0) & (pl.col("last_1530") > 0)
    )
    df = daily.join(
        feats.select("security_id", "session_date", "last_1530"),
        on=["security_id", "session_date"],
        how="left",
    ).join(_session_frame(p.dates), on="session_date")
    out: dict[str, dict[str, np.ndarray]] = {}
    for label, sid in ids.items():
        s = df.filter(pl.col("security_id") == sid)
        cols = {}
        for c in ("last_1530", "ret", "close", "open"):
            a = np.full(p.T, np.nan)
            a[s["_t"].to_numpy()] = s[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
            cols[c] = a
        with np.errstate(divide="ignore", invalid="ignore"):
            q = np.where(cols["close"] > 0, cols["last_1530"] / cols["close"], np.nan)
            cols["q_1530"] = q
            cols["r_1530"] = (1.0 + cols["ret"]) * q - 1.0
            cols["r_id_1530"] = np.where(
                cols["open"] > 0, cols["last_1530"] / cols["open"] - 1.0, np.nan
            )
        out[label] = cols
    return out


# --------------------------------------------------------------------------- checks


def coverage(p: panel.Panel, last_1530: np.ndarray) -> pl.DataFrame:
    """Share of primary universe name-sessions with a snapshot, by year."""
    years = p.dates.astype("datetime64[Y]").astype(int) + 1970
    rows = []
    for y in np.unique(years):
        s = years == y
        u = p.primary[s]
        n = int(u.sum())
        has = int((u & np.isfinite(last_1530[s])).sum())
        rows.append({"year": int(y), "names": n, "with_1530": has / max(n, 1)})
    return pl.DataFrame(rows)


def _universe_keys(p: panel.Panel, lo: int, hi: int) -> pl.DataFrame:
    t, i = np.nonzero(p.primary[lo : hi + 1])
    return pl.DataFrame(
        {
            "security_id": np.asarray(p.ids)[i],
            "session_date": p.dates[lo : hi + 1][t].astype("datetime64[D]"),
        }
    ).with_columns(pl.col("session_date").cast(pl.Date))


def checks(start_year: int = 2012, end_year: int = 2023) -> dict:
    """The real-data checks of the module docstring (coverage, tick-trade agreement, minute vs
    daily close, share of minute volume by the cutoff), on the primary universe."""
    from veyra.intraday import trades as TR

    end_year = min(end_year, config.HOLDOUT_START.year - 1)  # never the holdout
    # the cached panel, else one built in memory (not saved: the panel cache is not this
    # module's to create)
    p = panel.cached() if panel.cache_path().exists() else panel.load()
    snap = build(p)
    lo = p.index(np.datetime64(f"{start_year}-01-01", "D").item())
    if p.dates[lo] < np.datetime64(f"{start_year}-01-01", "D"):
        lo += 1
    hi = p.index(np.datetime64(f"{end_year}-12-31", "D").item())
    cov = coverage(p, np.asarray(snap["last_1530"])).filter(
        pl.col("year").is_between(start_year, end_year)
    )
    keys = _universe_keys(p, lo, hi)
    first, last = keys["session_date"].min(), keys["session_date"].max()
    feats = (
        pl.scan_parquet(features_paths())
        .filter(pl.col("session_date").is_between(first, last))
        .select(
            "security_id",
            "session_date",
            "last_1530",
            "close",
            "daily_close",
            "volume",
            "volume_1530",
            "n_minutes_1530",
        )  # fmt: skip
        .collect()
        .join(keys, on=["security_id", "session_date"])
    )
    ticks = (
        TR.scan()
        .filter(pl.col("session_date").is_between(first, last))
        .select("security_id", "session_date", pl.col("last_1530").alias("tick_last_1530"))
        .collect()
    )
    both = feats.join(ticks, on=["security_id", "session_date"]).filter(
        (pl.col("last_1530") > 0) & (pl.col("tick_last_1530") > 0)
    )
    bp = (pl.col("last_1530").cast(pl.Float64) / pl.col("tick_last_1530") - 1).abs() * 1e4
    agree = both.select(
        pl.len().alias("n"),
        bp.median().alias("median_bp"),
        bp.quantile(0.99).alias("p99_bp"),
        ((pl.col("last_1530").cast(pl.Float64) - pl.col("tick_last_1530")).abs() < 0.005)
        .mean()
        .alias("eq_cent"),
    ).row(0, named=True)
    cbp = (pl.col("close").cast(pl.Float64) / pl.col("daily_close") - 1).abs() * 1e4
    close = (
        feats.filter((pl.col("close") > 0) & (pl.col("daily_close") > 0))
        .select(
            pl.len().alias("n"),
            cbp.median().alias("median_bp"),
            cbp.quantile(0.99).alias("p99_bp"),
            (cbp > 10).mean().alias("gt_10bp"),
        )
        .row(0, named=True)
    )
    share = (
        feats.filter((pl.col("volume") > 0) & (pl.col("n_minutes_1530") > 0))
        .select((pl.col("volume_1530") / pl.col("volume")).median())
        .item()
    )
    etf = etf_series(p)
    w = slice(lo, hi + 1)
    etf_cov = {k: float(np.isfinite(v["last_1530"][w]).sum() / max(np.isfinite(v["close"][w]).sum(), 1))
               for k, v in etf.items()}  # fmt: skip
    return {
        "coverage": cov,
        "tick_agreement": agree,
        "minute_vs_daily_close": close,
        "volume_share_by_cutoff_median": share,
        "etf_coverage": etf_cov,
    }


def main(argv: Sequence[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="python -m veyra.research.snapshot", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build", help="build (or refresh) the cached snapshot arrays")
    sub.add_parser("checks", help="print the real-data checks")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.cmd == "build":
        p = panel.cached()
        snap = cached(p)
        print(f"{cache_dir(p)}: {', '.join(snap)}")
    else:
        r = checks()
        with pl.Config(tbl_rows=40):
            for k, v in r.items():
                print(f"{k}: {v}")


if __name__ == "__main__":
    main()
