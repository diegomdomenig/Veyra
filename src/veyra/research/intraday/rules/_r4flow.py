"""Round 4: retail and total flow outside the session and retail trade counts inside it, from
``trade_buckets`` (``r4/ext/<year>/<field>.npy``, 2011-2023).

- before the open (bucket -1), known at 09:30: ``D.flow["pm_*"]`` (D, 1, N), used from minute 5 on;
- after the close (bucket 78), public by 20:00: ``D.after["ev_*"]`` (D, N), for the next session only;
- ``D.flow["rn"]`` (D, 78, N): retail trades in five minutes, known at the bucket's end.

``rbn`` / ``rsn``: retail trades bought / sold, ``n``: all trades. Retail marks before 09:30 are rare until 2018.
Importing this module adds them when a year is loaded, so the look-ahead test scrambles them.
``python -m veyra.research.intraday.rules._r4flow`` builds them."""

import logging

import numpy as np
import polars as pl

from veyra import config
from veyra.intraday import trade_buckets as TB
from veyra.intraday import trades as TR
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_data as RD

log = logging.getLogger(__name__)
ROOT = config.DATA_DIR / "research" / "intraday" / "r4" / "ext"
FIRST, LAST = 2011, config.RESEARCH_END.year
SIDES = {"pm": -1, "ev": 78}
# trade counts: outside the session the sub-penny volume is mostly a few very large reported prints, and
# trades are not signed there
FIELDS = {"rbn": "retail_buy_n", "rsn": "retail_sell_n", "n": "n_trades"}


def _rows(year: int, m, pick: pl.Expr, *cols) -> pl.DataFrame:
    D, N = len(m.dates), len(m.ids)
    return (
        pl.scan_parquet(sorted(TR.parts_dir(year, TB.OUT_DIR).glob("*.parquet")))
        .filter(pick)
        .select("security_id", "session_date", "bucket", *cols)
        .join(pl.LazyFrame({"security_id": list(m.ids), "j": np.arange(N)}), on="security_id")
        .join(pl.LazyFrame({"session_date": m.dates, "d": np.arange(D)}), on="session_date")
        .drop("security_id", "session_date").collect()
    )  # fmt: skip


def build(years=range(FIRST, LAST + 1)) -> None:
    for year in years:
        out = ROOT / str(year)
        if not FIRST <= year <= LAST:
            raise PermissionError("2011-2023 only")
        if (out / "done2").exists() and MP.built(out / "rn.npy", year):
            continue
        out.mkdir(parents=True, exist_ok=True)
        (out / "done2").unlink(missing_ok=True)
        m = B.load_year(year, fields=())
        D, N = len(m.dates), len(m.ids)
        if not MP.built(out / "rn.npy", year):
            x = _rows(year, m, pl.col("bucket").is_between(0, B.NB - 1),
                      (pl.col("retail_buy_n") + pl.col("retail_sell_n")).alias("rn"))  # fmt: skip
            d, k, j = (x[c].to_numpy().astype(np.int64) for c in ("d", "bucket", "j"))
            have = np.zeros((D, N), bool)
            have[d, j] = True
            if not have[-1].any():
                raise RuntimeError(f"r4 ext {year}: no trades on the last session, {m.dates[-1]}")
            a = np.where(have[:, None, :], np.float32(0), np.float32(np.nan))
            a = np.repeat(a, B.NB, axis=1)
            a[d, k, j] = x["rn"].fill_null(0).to_numpy()
            np.save(out / "rn.npy", a)
        have = np.isfinite(np.load(out / "rn.npy", mmap_mode="r")[:, 0])
        for side, b in SIDES.items():
            x = _rows(year, m, pl.col("bucket") == b, *FIELDS.values())
            d, j = (x[c].to_numpy().astype(np.int64) for c in ("d", "j"))
            for f, c in FIELDS.items():
                a = np.where(have, np.float32(0), np.float32(np.nan))
                a[d, j] = x[c].fill_null(0).to_numpy()
                np.save(out / f"{side}_{f}.npy", a)
        (out / "done2").write_text("e2", encoding="utf-8")
        log.info("r4 ext %d", year)


def read(year: int, name: str) -> np.ndarray:
    return np.load(ROOT / str(year) / f"{name}.npy", mmap_mode="r")


def front(D, name: str, w: int, k: int | None = None) -> np.ndarray:
    """(w, N) the field's last ``w`` sessions of the previous year on this year's columns (``k``: bucket)."""
    out = np.full((w, D.N), np.nan)
    if D.year - 1 < FIRST:
        return out
    pos = {s: i for i, s in enumerate(B.load_year(D.year - 1, fields=()).ids)}
    take = np.array([pos.get(s, -1) for s in D.ids])
    x = read(D.year - 1, name)[-w:]
    x = np.asarray(x if k is None else x[:, k])
    out[:, take >= 0] = x[:, take[take >= 0]]
    return out


def _add(D):
    if not (ROOT / str(D.year) / "done2").exists():
        return
    for f in FIELDS:
        D.flow[f"pm_{f}"] = np.asarray(read(D.year, f"pm_{f}"))[:, None]
        D.after[f"ev_{f}"] = np.asarray(read(D.year, f"ev_{f}"))
    D.flow["rn"] = read(D.year, "rn")


RD.MORE.append(_add)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
