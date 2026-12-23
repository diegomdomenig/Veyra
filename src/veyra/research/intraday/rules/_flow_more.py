"""More order-flow fields per 5-minute bucket for the F8x-F9x rules, in ``Data.flow`` next to those of
``r3_flow`` and laid out like them (``r3/flow_more/<year>/<field>.npy``, 2011-2023).

Shares unless said: ``trf`` off exchange (``trf_n`` trades), ``odd_n`` odd-lot trades and ``odd_b`` / ``odd_s``
their signed volume, ``blk_b`` / ``blk_s`` signed blocks and ``blk_t`` blocks reported off exchange, ``iso_b``
/ ``iso_s`` signed intermarket sweeps, ``qct`` contingent trades (unsigned), ``sec01`` / ``sec30``
volume in the first two seconds of the minute and of its second half, ``reopen`` reopening prints.

Importing this module adds the fields to ``D.flow`` (``r3_flow.MORE``), so the look-ahead test
scrambles them with the rest. ``python -m veyra.research.intraday.rules._flow_more`` builds them.
"""

import logging

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import trade_buckets as TB
from veyra.intraday import trades as TR
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_flow
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
FIELDS = {
    "trf": "trf_vol", "trf_n": "trf_n", "odd_n": "odd_n", "odd_b": "odd_buy_vol", "odd_s": "odd_sell_vol",
    "blk_b": "block_buy_vol", "blk_s": "block_sell_vol", "blk_t": "block_trf_vol", "iso_b": "iso_buy_vol",
    "iso_s": "iso_sell_vol", "qct": "qct_vol", "sec01": "sec01_vol", "sec30": "sec3031_vol",
    "reopen": "n_reopen",
}  # fmt: skip
FIRST, LAST = 2011, config.RESEARCH_END.year
ROOT = R.ROOT / "flow_more"


def build(years=range(FIRST, LAST + 1)) -> None:
    for year in years:
        out = ROOT / str(year)
        if not FIRST <= year <= LAST:
            raise PermissionError("2011-2023 only")
        if (out / "done").exists() and MP.built(out / "trf.npy", year):
            continue
        out.mkdir(parents=True, exist_ok=True)
        (out / "done").unlink(missing_ok=True)
        m = B.load_year(year, fields=())
        D, N = len(m.dates), len(m.ids)
        x = (
            pl.scan_parquet(sorted(TR.parts_dir(year, TB.OUT_DIR).glob("*.parquet")))
            .filter(pl.col("bucket").is_between(0, B.NB - 1))
            .select("security_id", "session_date", "bucket", *FIELDS.values())
            .join(pl.LazyFrame({"security_id": list(m.ids), "j": np.arange(N)}), on="security_id")
            .join(pl.LazyFrame({"session_date": m.dates, "d": np.arange(D)}), on="session_date")
            .drop("security_id", "session_date").collect()
        )  # fmt: skip
        d, k, j = (x[c].to_numpy().astype(np.int64) for c in ("d", "bucket", "j"))
        have = np.zeros((D, N), bool)
        have[d, j] = True
        if not have[-1].any():
            raise RuntimeError(f"flow_more {year}: no trades on the last session, {m.dates[-1]}")
        for name, col in FIELDS.items():
            a = np.where(have[:, None, :], np.float32(0), np.float32(np.nan))
            a = np.repeat(a, B.NB, axis=1)
            a[d, k, j] = x[col].fill_null(0).to_numpy()
            np.save(out / f"{name}.npy", a)
        (out / "done").write_text("m1", encoding="utf-8")
        log.info("flow_more %d: %d buckets, %.1f%% of the grid", year, x.height, 100 * have.mean())


def load(year: int) -> dict[str, np.ndarray]:
    p = ROOT / str(year)
    if not (p / "done").exists():
        return {}
    return {f: np.load(p / f"{f}.npy", mmap_mode="r") for f in FIELDS}


r3_flow.MORE.append(load)


def window(D, name: str, t0: int, t1: int, w: int = 0) -> np.ndarray:
    """(w + D, N) sum of the field over minutes [t0, t1), with ``w`` sessions of the previous year
    in front."""
    a, z = t0 // 5, t1 // 5
    x = np.asarray(D.flow[name][:, a:z]).sum(axis=1, dtype=np.float64)
    return np.concatenate([_tail(D.year, name, a, z, w), x]) if w else x


def _tail(year: int, name: str, a: int, z: int, w: int) -> np.ndarray:
    """Like ``r3_data._flow_tail``, but 2011 exists for the fields of this module."""
    ids = MP.load_year(year, ()).ids
    out = np.full((w, len(ids)), np.nan)
    f = (load if name in FIELDS else r3_flow.load)(year - 1)
    if f:
        pos = {s: i for i, s in enumerate(B.load_year(year - 1, fields=()).ids)}
        take = np.array([pos.get(s, -1) for s in ids])
        x = np.asarray(f[name][-w:, a:z]).sum(axis=1, dtype=np.float64)
        out[:, take >= 0] = x[:, take[take >= 0]]
    return out


def bars(D, name: str, t0: int, t1: int, w: int = 0) -> np.ndarray:
    """The same for a field of the 5-minute bars (``volume``, ``trades``)."""
    k = slice(t0 // 5, t1 // 5)
    x = np.nansum(np.asarray(D.b.data[name][:, k], np.float64), axis=1)
    if not w:
        return x
    p = np.asarray(RD._tail(D.year, name, w)[:, k], np.float64)
    return np.concatenate([np.where(np.isfinite(p).any(axis=1), np.nansum(p, axis=1), np.nan), x])


def zscore(x: np.ndarray, w: int) -> np.ndarray:
    """(D, N) distance of the last D rows of ``x`` from the mean of the ``w`` rows before each, in
    their standard deviations."""
    m, sd = RD._past_moments(x, w)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (x[w:] - m[w:]) / sd[w:]


def past_quantile(x: np.ndarray, w: int, q: float, ok: np.ndarray | None = None) -> np.ndarray:
    """(D, N) quantile ``q`` of the ``w`` rows before each of the last D (at least half of them)."""
    n = len(x) - w
    out = np.full((n, x.shape[1]), np.nan)
    for d in range(n):
        c = np.arange(x.shape[1]) if ok is None else np.flatnonzero(ok[d])
        y = np.sort(x[d : d + w, c], axis=0)  # NaN last
        k = np.isfinite(y).sum(axis=0)
        i = q * np.maximum(k - 1, 0)
        a, b = np.floor(i).astype(int), np.ceil(i).astype(int)
        r = np.arange(c.size)
        v = y[a, r] + (i - a) * (y[b, r] - y[a, r])
        out[d, c] = np.where(k >= w // 2, v, np.nan)
    return out


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
