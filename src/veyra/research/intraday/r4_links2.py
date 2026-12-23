"""Round 4, F209: tables beside the coverage graph (``r4/``), 2012-2021.

- ``tech_edges.parquet``: patent neighbours. Cosine of the CPC-subclass shares of the patents granted in the
  five years before the quarter (at least 10 patents), 40 nearest; ``cites``: times the source was cited
  by the neighbour in the last three. ``known``: the first day of the quarter, after every grant used.
- ``peer_days.parquet``: past behaviour of linked names: one row per session and name with an
  implied move at 09:25 (``rules._night4``): ``y`` (the implied move), ``gap`` and ``day`` (the name's residual
  overnight and close-to-close move), all in daily volatilities. Known after that session.
- ``reporter_days.parquet``: per session and reporter: its residual day move ``r`` and the mean of its
  text and coverage peers' ``m`` (both in daily volatilities), ``n`` peers. Known after that session.
"""

from __future__ import annotations

import gc
import sys
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.links import common
from veyra.research.intraday.r4_links import ROOT

PAT = config.DATA_DIR / "clean" / "alt" / "patents"
TECH, PEERS, REPORTERS = (
    ROOT / f"{x}.parquet" for x in ("tech_edges", "peer_days", "reporter_days")
)


def tech(years=range(2012, config.RESEARCH_END.year + 1), keep=40, least=10) -> pl.DataFrame:
    a = (
        pl.scan_parquet(PAT / "firm_cpc.parquet")
        .filter(pl.col("known").is_between(date(2006, 12, 1), config.RESEARCH_END) & (pl.col("source") == "current"))
        .select("patent_id", "security_id", "known", "cpc_subclass").unique().collect()
    )  # fmt: skip
    c = pl.read_parquet(PAT / "firm_citation_links.parquet").filter(
        ~pl.col("self_cite") & (pl.col("known") <= config.RESEARCH_END))  # fmt: skip
    pairs = common.company_pairs()
    out = []
    for y in years:
        for m in (1, 4, 7, 10):
            d1 = date(y, m, 1)
            mem = common.members_on(d1)["security_id"].unique().to_list()
            x = a.filter((pl.col("known") < d1) & (pl.col("known") >= date(y - 5, m, 1))
                         & pl.col("security_id").is_in(mem))  # fmt: skip
            n = (
                x.group_by("security_id")
                .agg(p=pl.col("patent_id").n_unique())
                .filter(pl.col("p") >= least)
            )
            x = (
                x.join(n, on="security_id", how="semi")
                .group_by("security_id", "cpc_subclass")
                .agg(v=pl.len())
            )
            ids, cls = x["security_id"].unique().sort(), x["cpc_subclass"].unique().sort()
            M = np.zeros((len(ids), len(cls)), np.float32)
            M[ids.search_sorted(x["security_id"]), cls.search_sorted(x["cpc_subclass"])] = x["v"]
            M /= np.linalg.norm(M, axis=1, keepdims=True)
            w = M @ M.T
            np.fill_diagonal(w, 0)
            top = np.argpartition(-w, keep, axis=1)[:, :keep]
            i, o = np.repeat(np.arange(len(ids)), keep), top.ravel()
            e = pl.DataFrame({"src_id": ids.gather(i), "dst_id": ids.gather(o), "weight": w[i, o]})
            e = e.filter(pl.col("weight") > 0.1).join(
                pairs, left_on=["src_id", "dst_id"], right_on=["a", "b"], how="anti"
            )
            q = c.filter((pl.col("known") < d1) & (pl.col("known") >= date(y - 3, m, 1))).group_by(
                "citing_sid", "cited_sid").agg(pl.col("cites").sum())  # fmt: skip
            e = e.join(
                q, left_on=["dst_id", "src_id"], right_on=["citing_sid", "cited_sid"], how="left"
            )
            out.append(e.with_columns(pl.col("cites").fill_null(0.0), known=pl.lit(d1)))
    return pl.concat(out)


def days(years=range(2012, 2022)) -> tuple[pl.DataFrame, pl.DataFrame]:
    from veyra.research.intraday import r3_data as RD
    from veyra.research.intraday.rules import _night4 as N

    a, b = [], []
    for y in years:
        D = RD.load(y)
        x = N.pairs(D).filter(pl.col("y").is_finite())
        with np.errstate(invalid="ignore", divide="ignore"):
            day = D.resid(D.after["ret"], "SPY") / D.pre["sigma"]
            gap = D.resid(D.at_open["r_on"], "SPY") / D.pre["sigma"]

        def put(g, D=D, **cols):
            d, j = g["d"].to_numpy(), g["j"].to_numpy()
            return pl.DataFrame({"session": D.dates[d], "security_id": D.ids[j].astype(str), **{
                k: v[d, j] if isinstance(v, np.ndarray) else g[v] for k, v in cols.items()}})  # fmt: skip

        g = N.total(x.filter(pl.col("ok")))
        a.append(put(g, y="y", k="k", gap=gap, day=day, rank=D.pre["rank"]))
        p = x.filter(pl.col("ev").is_in(["E", "M"]) & (pl.col("tnic3") | pl.col("cover")))
        p = p.with_columns(m=pl.Series(day[p["d"].to_numpy(), p["j"].to_numpy()])).filter(
            pl.col("m").is_finite()
        )
        p = (
            p.group_by("d", "src")
            .agg(pl.col("m").clip(-5, 5).mean(), n=pl.len())
            .filter(pl.col("n") >= 5)
        )
        p = p.rename({"src": "j"}).sort("d", "j")
        b.append(put(p, m="m", n="n", r=day, sic2=D.pre["sic2"].astype(float)))
        print(y, a[-1].height, b[-1].height, flush=True)
        del D, x, p, g
        gc.collect()
    return pl.concat(a), pl.concat(b)


if __name__ == "__main__":
    if "tech" in sys.argv:
        e = tech()
        write_parquet_atomic(e, TECH)
        print(e.group_by("known").agg(pl.len(), pl.col("src_id").n_unique(), pl.col("weight").mean(), (pl.col("cites") > 0).mean()).sort("known")[::6])  # fmt: skip
    if "days" in sys.argv:
        p, r = days()
        write_parquet_atomic(p, PEERS)
        write_parquet_atomic(r, REPORTERS)
        print(p.describe(), r.describe())
