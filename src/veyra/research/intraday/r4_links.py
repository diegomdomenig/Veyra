"""Round 4: the broker-coverage graph (``r4/coverage_edges.parquet``), monthly, 2012-2023.

Two members are linked when at least two brokers have written on both in the 24 months before the month
starts. ``weight``: common brokers over the square root of the product of the two broker counts;
``known``: the first day of the month (items up to the day before are used; revised articles count at
their own date, blank broker names are left out). The 40 heaviest links of each name are kept.
"""

from __future__ import annotations

from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.links import common

ROOT = config.DATA_DIR / "research" / "intraday" / "r4"
COVER = ROOT / "coverage_edges.parquet"
ITEMS = config.DATA_DIR / "research" / "intraday" / "r2_earnings" / "analyst_articles.parquet"
KEEP, MONTHS, LEAST = 40, 24, 2


def coverage(years=range(2012, config.RESEARCH_END.year + 1)) -> pl.DataFrame:
    a = pl.read_parquet(ITEMS, columns=["security_id", "ny", "broker"]).filter(
        (pl.col("broker") != "") & (pl.col("ny").dt.year() <= config.RESEARCH_END.year)
    )
    a = a.with_columns(day=pl.col("ny").dt.date())
    pairs = common.company_pairs()
    out = []
    for y in years:
        for m in range(1, 13):
            d1 = date(y, m, 1)
            d0 = date(y - MONTHS // 12, m, 1)
            mem = common.members_on(d1)["security_id"].unique().to_list()
            x = a.filter(pl.col("day").is_between(d0, d1, closed="left")
                         & pl.col("security_id").is_in(mem)).select("security_id", "broker").unique()  # fmt: skip
            ids, brs = x["security_id"].unique().sort(), x["broker"].unique().sort()
            M = np.zeros((len(ids), len(brs)), np.float32)
            M[ids.search_sorted(x["security_id"]), brs.search_sorted(x["broker"])] = 1
            n = M.sum(axis=1)
            c = M @ M.T
            np.fill_diagonal(c, 0)
            w = np.where(c >= LEAST, c / np.sqrt(n[:, None] * n[None]), 0)
            top = np.argpartition(-w, KEEP + 5, axis=1)[:, : KEEP + 5]
            i = np.repeat(np.arange(len(ids)), KEEP + 5)
            o = top.ravel()
            k = w[i, o] > 0
            e = pl.DataFrame({
                "src_id": ids.gather(i[k]), "dst_id": ids.gather(o[k]), "weight": w[i, o][k],
                "common": c[i, o][k].astype(np.int16)}).with_columns(known=pl.lit(d1))  # fmt: skip
            e = e.join(pairs, left_on=["src_id", "dst_id"], right_on=["a", "b"], how="anti")
            e = e.sort("src_id", "weight", "dst_id", descending=[False, True, False])
            out.append(e.group_by("src_id", maintain_order=True).head(KEEP))
    return pl.concat(out)


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    e = coverage()
    write_parquet_atomic(e, COVER)
    print(e.group_by(pl.col("known").dt.year()).agg(
        pl.len(), pl.col("src_id").n_unique(), pl.col("common").mean(), pl.col("weight").mean()).sort("known"))  # fmt: skip


if __name__ == "__main__":
    main()
