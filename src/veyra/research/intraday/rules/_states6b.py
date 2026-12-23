"""Pairs of F461 (BL-01): two names of one industry with the same gap, one in households' hands, one in institutions'.

``matched`` pairs a session's movers by any gap array: the 09:25 rule gives it the last pre-market price, ``measure`` the opening
print. ``measure`` is no rule: it chooses on the print it is filled at and its control uses mornings after the pair's own.
It writes ``r6/tables/states6b_pairs.parquet`` (2012-2017 only), one row a pair."""

import gc
import logging

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _moves5 as W
from . import ratio
from .f407_jumps_sold import OIL
from .f453_deepest_gaps import kinds

log = logging.getLogger(__name__)
OUT = R.ROOT.parent / "r6" / "tables" / "states6b_pairs.parquet"
GAP, APART, QUIET = 0.015, 0.015, 0.01


def codes(D) -> np.ndarray:
    return np.nan_to_num(np.asarray(D.pre["sic"], np.float64)).astype(int)


def able(D) -> np.ndarray:
    """(D, N) ranks 1-1500 over $5 with a known industry and no item since the last close at 09:25."""
    return D.top(1500) & (D.pre["pc"] > 5) & (codes(D) > 0) & (kinds(D) == 0) & ~D.early[:, None]


def matched(D, gap: np.ndarray):
    """d, household name, institutions' name, industry and sign of pairs that gap alike; nearest volatility first, each
    name once a session."""
    sic, who = codes(D) // 10, W.group(W.household(D), 3)
    ok, vol, pc = able(D), D.pre["sigma"], D.pre["pc"]
    with np.errstate(invalid="ignore"):
        ok = ok & (np.abs(gap) >= GAP) & (vol > 0)
    out = []
    for d in np.flatnonzero(ok.any(axis=1)):
        j = np.flatnonzero(ok[d])
        h, i = j[who[d, j] == 2], j[who[d, j] == 0]
        if not h.size or not i.size:
            continue
        a, b = (x.ravel() for x in np.meshgrid(h, i, indexing="ij"))
        far = np.abs(np.log(vol[d, a] / vol[d, b]))
        q = (sic[d, a] == sic[d, b]) & (gap[d, a] * gap[d, b] > 0)
        q &= (np.abs(gap[d, a] - gap[d, b]) <= APART) & (far <= -np.log(0.7))
        q &= np.abs(np.log(pc[d, a] / pc[d, b])) < np.log(3)
        a, b, far = a[q], b[q], far[q]
        used = set()
        for k in np.lexsort((b, a, far)):
            if a[k] not in used and b[k] not in used:
                used |= {a[k], b[k]}
                out.append((d, a[k], b[k], sic[d, a[k]], np.sign(gap[d, a[k]])))
    return np.array(out, np.int64).reshape(-1, 5).T


def measure(D, k: int = 10, least: int = 5) -> pl.DataFrame:
    """Institutions' name less household name, open to close, on the mornings of the pair (``now``) and on its ``k`` nearest
    mornings of the year without a gap or an item (``quiet``)."""
    op = np.where(D.at_open["open_ok"], D.at_open["open"], np.nan)
    gap, day = ratio(op, D.pre["pc"]) - 1, ratio(D.after["close"], op) - 1
    d, h, i, sic, up = matched(D, gap)
    with np.errstate(invalid="ignore"):
        calm = able(D) & (np.abs(gap) < QUIET) & np.isfinite(day)
    rows = []
    for a, x, y, s, u in zip(d, h, i, sic, up, strict=True):
        e = np.flatnonzero(calm[:, x] & calm[:, y])
        e = e[np.argsort(np.abs(e - a), kind="stable")][:k]
        q = np.mean(day[e, y] - day[e, x]) if e.size >= least else np.nan
        rows.append((D.dates[a].astype("datetime64[D]").astype(object), str(D.ids[x]), str(D.ids[y]), int(s), int(u),
                     float(day[a, y] - day[a, x]), float(q), int(e.size), float(gap[a, x]), float(gap[a, y]),
                     int(codes(D)[a, x]) in OIL))  # fmt: skip
    return pl.DataFrame(rows, orient="row", schema={
        "session": pl.Date, "house": pl.String, "inst": pl.String, "sic3": pl.Int64, "up": pl.Int64, "now": pl.Float64,
        "quiet": pl.Float64, "n": pl.Int64, "gap_h": pl.Float64, "gap_i": pl.Float64, "oil": pl.Boolean})  # fmt: skip


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    parts = []
    for year in range(2012, 2018):
        D = RD.load(year)
        parts.append(measure(D))
        log.info("%d: %d pairs", year, parts[-1].height)
        del D
        gc.collect()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(pl.concat(parts), OUT)
