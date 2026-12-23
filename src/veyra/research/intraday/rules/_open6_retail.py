"""Round 6 (F428): retail trades bought and sold in every five minutes of the session, by count.

``D.flow["r6_rbn"]`` / ``["r6_rsn"]`` (D, 78, N), from ``trade_buckets``, 2012-2023; known at the bucket's end, like the
bars. Importing this module adds them when a year is loaded (``r3_flow.MORE``), so the look-ahead test scrambles
them. NaN on sessions without trade data. ``python -m veyra.research.intraday.rules._open6_retail`` builds them."""

import logging

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import trade_buckets as TB
from veyra.intraday import trades as TR
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_flow
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
ROOT = R.ROOT.parent / "r6" / "tables" / "openings_retail_n"
FIELDS = {"r6_rbn": "retail_buy_n", "r6_rsn": "retail_sell_n"}
FIRST, LAST = 2012, config.RESEARCH_END.year


def build(years=range(FIRST, LAST + 1)) -> None:
    for year in years:
        if not FIRST <= year <= LAST:
            raise PermissionError("2012-2023 only")
        out = ROOT / str(year)
        if (out / "done").exists() and MP.built(out / "r6_rbn.npy", year):
            continue
        out.mkdir(parents=True, exist_ok=True)
        (out / "done").unlink(missing_ok=True)
        m = MP.load_year(year, ())
        D, N = len(m.dates), len(m.ids)
        a = {
            f: np.lib.format.open_memmap(out / f"{f}.npy", "w+", np.float32, (D, B.NB, N))
            for f in FIELDS
        }
        for x in a.values():
            x[:] = np.nan
        ids = pl.LazyFrame({"security_id": list(m.ids), "j": np.arange(N)})
        days = pl.LazyFrame({"session_date": m.dates, "d": np.arange(D)})
        for part in sorted(TR.parts_dir(year, TB.OUT_DIR).glob("*.parquet")):
            x = (
                pl.scan_parquet(part).filter(pl.col("bucket").is_between(0, B.NB - 1))
                .select("security_id", "session_date", "bucket", *FIELDS.values())
                .join(ids, on="security_id").join(days, on="session_date")
                .drop("security_id", "session_date").collect()
            )  # fmt: skip
            d, k, j = (x[c].to_numpy().astype(np.int64) for c in ("d", "bucket", "j"))
            u = np.unique(d * N + j)
            for f, c in FIELDS.items():
                for q in np.unique(d):  # a name without any trade that day stays NaN
                    a[f][q][:, u[u // N == q] % N] = 0
                a[f][d, k, j] = x[c].fill_null(0).to_numpy()
        for x in a.values():
            x.flush()
        if not np.isfinite(a["r6_rbn"][-1]).any():
            raise RuntimeError(
                f"retail counts {year}: no trades on the last session, {m.dates[-1]}"
            )
        (out / "done").write_text("o1", encoding="utf-8")
        log.info("retail counts %d", year)


def load(year: int) -> dict[str, np.ndarray]:
    p = ROOT / str(year)
    if not (p / "done").exists():
        return {}
    return {f: np.load(p / f"{f}.npy", mmap_mode="r") for f in FIELDS}


r3_flow.MORE.append(load)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
