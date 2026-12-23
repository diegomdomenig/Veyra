"""Signed order flow for round-3 rules on the grid of ``r3_data`` (``r3/flow/<year>/<field>.npy``).

From ``veyra.intraday.trade_buckets``: shares per 5-minute bucket, (D, 78, N) single precision;
bucket k is known at minute 5(k + 1), like the bars. 0 where a bucket had no such trade, NaN on
sessions without any trade data for the name.

- ``buy`` / ``sell``: continuous-session trades signed by the tick rule (auctions excluded);
- ``rbuy`` / ``rsell``: the retail part (off-exchange prints at a sub-penny price).

``build(years)`` writes them; ``Data.flow`` opens them.
"""

from __future__ import annotations

import logging

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import trade_buckets as TB
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

FIELDS = {
    "buy": "buy_vol",
    "sell": "sell_vol",
    "rbuy": "retail_buy_vol",
    "rsell": "retail_sell_vol",
}
LAST = config.RESEARCH_END.year


def flow_dir(year: int):
    return R.ROOT / "flow" / str(year)


def build(years=range(2012, LAST + 1), again: bool = False) -> None:
    for year in years:
        if year > LAST:
            raise PermissionError("2024 on is sealed")
        out = flow_dir(year)
        src = TB.OUT_DIR / ("parts" if year < 2022 else "parts_holdout") / str(year)
        if (out / "done").exists() and MP.built(out / "buy.npy", year) and not again:
            continue
        out.mkdir(parents=True, exist_ok=True)
        (out / "done").unlink(missing_ok=True)
        m = MP.load_year(year, ())
        D, N = len(m.dates), len(m.ids)
        x = (
            pl.scan_parquet(sorted(src.glob("*.parquet")))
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
            raise RuntimeError(f"flow {year}: no trades on the last session, {m.dates[-1]}")
        for name, col in FIELDS.items():
            a = np.where(have[:, None, :], np.float32(0), np.float32(np.nan))
            a = np.repeat(a, B.NB, axis=1)
            a[d, k, j] = x[col].fill_null(0).to_numpy()
            np.save(out / f"{name}.npy", a)
        (out / "done").write_text("f1", encoding="utf-8")
        log.info("flow %d: %d buckets, %.1f%% of the grid", year, x.height, 100 * have.mean())


# functions year -> more fields laid out the same way, registered by rule helpers on import
MORE: list = []


def load(year: int) -> dict[str, np.ndarray]:
    """field -> (D, 78, N), on disk until read, with those of ``MORE``; empty when the year isn't built."""
    p = flow_dir(year)
    if not (p / "done").exists():
        return {}
    out = {f: np.load(p / f"{f}.npy", mmap_mode="r") for f in FIELDS}
    for more in MORE:
        out |= more(year)
    return out


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
