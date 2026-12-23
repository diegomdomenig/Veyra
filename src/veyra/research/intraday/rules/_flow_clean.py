"""Retail flow signed like all other flow, and with it a clean "flow without retail" (2012-2021).

``D.flow`` signs all trades by the tick rule and retail by the sub-penny digit; the two agree on little
more than half of the retail prints. ``buy - rbuy`` therefore leans against retail by arithmetic. It also
takes off retail odd lots (and ``_r4book.flow3`` all odd lots), which ``buy`` never held. Here, from
``veyra.intraday.retail_prints``: ``tbuy`` / ``tsell``, the shares of retail prints inside ``buy`` / ``sell``,
so ``buy - tbuy`` is the rest, exactly. Laid out like ``r3_flow`` (``r3/flow_clean/<year>/<field>.npy``).

``without_retail(rule)`` runs an old rule on the clean fields. ``python -m
veyra.research.intraday.rules._flow_clean`` builds them once the pass over the trade files is done.
"""

import functools
import logging
from dataclasses import replace

import numpy as np
import polars as pl

from veyra.intraday import retail_prints as RP
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_flow
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
FIELDS = {"tbuy": "tick_buy_vol", "tsell": "tick_sell_vol"}
FIRST, LAST = 2012, 2021
ROOT = R.ROOT / "flow_clean"


def build(years=range(FIRST, LAST + 1)) -> None:
    for year in years:
        if not FIRST <= year <= LAST:
            raise PermissionError("2012-2021 only")
        out = ROOT / str(year)
        if (out / "done").exists():
            continue
        out.mkdir(parents=True, exist_ok=True)
        m = MP.load_year(year, ())
        D, N = len(m.dates), len(m.ids)
        x = (
            RP.scan([year]).filter(pl.col("bucket").is_between(0, B.NB - 1))
            .select("security_id", "session_date", "bucket", *FIELDS.values())
            .join(pl.LazyFrame({"security_id": list(m.ids), "j": np.arange(N)}), on="security_id")
            .join(pl.LazyFrame({"session_date": m.dates, "d": np.arange(D)}), on="session_date")
            .drop("security_id", "session_date").collect()
        )  # fmt: skip
        d, k, j = (x[c].to_numpy().astype(np.int64) for c in ("d", "bucket", "j"))
        if np.unique(d).size < D:
            raise ValueError(f"{year}: {D - np.unique(d).size} sessions have no retail print")
        total = r3_flow.load(year)
        for (name, col), all_ in zip(FIELDS.items(), ("buy", "sell"), strict=True):
            a = np.where(np.isfinite(total[all_]), np.float32(0), np.float32(np.nan))
            a[d, k, j] = x[col].to_numpy()
            over = np.nanmax(a - np.asarray(total[all_]))
            if over > 1 + 1e-6 * np.nanmax(a):
                raise ValueError(f"{year} {name}: retail exceeds all flow by {over:.0f} shares")
            np.save(out / f"{name}.npy", a)
        (out / "done").write_text("c1", encoding="utf-8")
        log.info("clean flow %d: %d buckets", year, x.height)


def load(year: int) -> dict:
    p = ROOT / str(year)
    if not (p / "done").exists():
        return {}
    return {f: np.load(p / f"{f}.npy", mmap_mode="r") for f in FIELDS}


r3_flow.MORE.append(load)


def clean(D):
    """``D`` with retail signed by the tick rule in place of ``rbuy`` / ``rsell`` and no odd lots to take off."""
    f = dict(D.flow)
    if "tbuy" not in f:
        raise FileNotFoundError(f"no clean flow for {D.year}: run {__name__}")
    none = np.zeros_like(np.asarray(f["buy"]))
    f |= {"rbuy": f["tbuy"], "rsell": f["tsell"], "odd_b": none, "odd_s": none}
    return replace(D, flow=f)


def _clean(D, fn):
    return fn(clean(D))


def without_retail(fn):
    return functools.partial(_clean, fn=fn)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
