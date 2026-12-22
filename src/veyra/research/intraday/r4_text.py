"""Round 4, F211: links made from text and segment tables, 2012-2021 (``r4/``).

- ``alike.parquet`` (LK14): for each results 8-K exhibit the 25 other companies whose latest results exhibit of the
  120 days before reads most like it: cosine of log counts x inverse document frequency over 8,192 hashed
  words of three letters or more, numbers and words in over 40% of the documents left out; the
  frequencies come from the year before. ``prev``: the 25 most like the company's own previous exhibit.
  Known at acceptance.
- ``geo.parquet`` (LK9): share of revenue by country in the latest 10-K. ``known``: the day after acceptance.
- ``named_edges.parquet`` (LK13, LK60): who names whom in item 1 of the 10-K, as monthly links: ``src_id`` the named
  company, ``dst_id`` the one that names it, ``known`` the first day of a month, filings of the 456 days
  before it. ``old_edges.parquet``: named in filings 27 to 51 months old and not since (the control).
"""

from __future__ import annotations

import gc
import sys
from datetime import date

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.links import common
from veyra.research.intraday import r3_events, r4_names
from veyra.research.intraday.r4_links import ROOT

ALIKE, GEO, NAMED, OLD = (
    ROOT / f"{x}.parquet" for x in ("alike", "geo", "named_edges", "old_edges")
)
DIM, K = 8192, 25


def _docs(y: int) -> tuple[pl.DataFrame, np.ndarray]:
    """The year's results exhibits by acceptance and their word counts."""
    ev = (
        pl.scan_parquet(r3_events.EVENTS).filter((pl.col("kind") == "8-K") & pl.col("flag") & (pl.col("session").dt.year() == y))
        .select(accn="ref", sid="security_id").unique("accn").collect()
    )  # fmt: skip
    x = pl.scan_parquet(r4_names.SECTIONS / f"year={y}" / "8-K.parquet").filter(pl.col("accepted").is_not_null()).select(
        "accn", "cik", "accepted", text=pl.col("text").str.slice(0, 24_000)).join(ev.lazy(), on="accn").collect()  # fmt: skip
    x = x.unique("accn").sort("accepted", "accn").with_columns(text=r4_names.clean("text"))
    M = np.zeros((x.height, DIM), np.float32)
    for a in range(0, x.height, 500):
        t = (
            x.slice(a, 500)
            .select(i=pl.int_range(pl.len()) + a, w=pl.col("text").str.extract_all(r"[a-z]{3,}"))
            .explode("w")
        )
        t = (
            t.drop_nulls()
            .with_columns(h=(pl.col("w").hash(1) % DIM).cast(pl.Int64))
            .group_by("i", "h")
            .agg(n=pl.len())
        )
        M[t["i"].to_numpy(), t["h"].to_numpy()] = np.log1p(t["n"].to_numpy())
    return x.drop("text"), M


def alike(years=range(2012, 2022)) -> None:
    out = []
    old, M0 = _docs(years[0] - 1)
    for y in years:
        x, M = _docs(y)
        df = (M0 > 0).mean(axis=0)
        idf = np.where((df > 0.002) & (df < 0.4), -np.log(np.maximum(df, 1e-6)), 0).astype(
            np.float32
        )
        z = pl.concat([old, x])
        Z = np.concatenate([M0, M]) * idf
        Z /= np.maximum(np.linalg.norm(Z, axis=1, keepdims=True), 1e-9)
        at = z["accepted"].cast(pl.Int64).to_numpy() / 86400e6
        cik = (
            z["cik"].to_physical().to_numpy()
            if z["cik"].dtype != pl.String
            else np.unique(z["cik"].to_numpy(), return_inverse=True)[1]
        )
        sid = z["sid"].to_numpy()
        n0 = old.height
        last: dict[int, int] = {}
        for i in range(n0):
            last[cik[i]] = i
        for a in range(n0, z.height, 100):  # similarities in blocks, the choice document by document
            b = min(a + 100, z.height)
            lo = int(np.searchsorted(at, at[a] - 120))
            q0, live = [], dict(last)
            for i in range(a, b):
                q0.append(live.get(cik[i]))
                live[cik[i]] = i
            now = Z[lo:b] @ Z[a:b].T
            prev = Z[lo:b] @ Z[[i if q is None else q for i, q in zip(range(a, b), q0, strict=True)]].T
            for i in range(a, b):
                c = np.fromiter((v for k, v in last.items() if k != cik[i]), np.int64)
                c = c[at[c] >= at[i] - 120]
                last[cik[i]] = i
                if c.size < 100:
                    continue
                for kind, S in (("now", now), ("prev", prev)):
                    if kind == "prev" and q0[i - a] is None:
                        continue
                    s = S[c - lo, i - a]
                    top = np.argpartition(-s, K)[:K]
                    top = top[np.argsort(-s[top])]
                    out.append(pl.DataFrame({"accn": z["accn"][i], "accepted": z["accepted"][i], "src_id": sid[i], "kind": kind,
                                             "dst_id": sid[c[top]], "sim": s[top], "rank": np.arange(1, K + 1)}))  # fmt: skip
        print(y, x.height, len(out), flush=True)
        out = [pl.concat(out)]
        old, M0 = x, M
        gc.collect()
    write_parquet_atomic(out[0], ALIKE)


def geo() -> None:
    x = pl.scan_parquet(r4_names.CLEAN / "sec" / "fsds" / "segments.parquet").filter(
        (pl.col("axis") == "Geographical") & (pl.col("item") == "revenue") & (pl.col("form") == "10-K") & pl.col("axis2").is_null()
        & (pl.col("qtrs") == 4) & (pl.col("filed").dt.year() < 2022) & (pl.col("end") == pl.col("period")) & (pl.col("value") > 0)
    ).select("cik", "accn", "member", "value", "accepted").collect()  # fmt: skip
    names = {"CN": "china", "China": "china", "JP": "japan", "Japan": "japan", "DE": "germany", "Germany": "germany",
             "BR": "brazil", "Brazil": "brazil", "MX": "mexico", "Mexico": "mexico", "CA": "canada", "Canada": "canada",
             "GB": "uk", "UnitedKingdom": "uk", "Europe": "europe", "EMEA": "europe", "EuropeMiddleEastAndAfrica": "europe"}  # fmt: skip
    group = (
        "NonUs",
        "International",
        "OtherInternational",
        "Foreign",
        "ForeignCountries",
        "NorthAmerica",
        "Americas",
        "Asia",
    )
    x = x.group_by("cik", "accn", "accepted", "member").agg(pl.col("value").max())
    total = (
        x.filter(~pl.col("member").is_in(list(group)))
        .group_by("accn")
        .agg(t=pl.col("value").sum(), m=pl.len())
    )
    big = x.group_by("accn").agg(b=pl.col("value").max())
    x = (
        x.join(total, on="accn")
        .join(big, on="accn")
        .with_columns(country=pl.col("member").replace_strict(names, default=None))
    )
    x = (
        x.drop_nulls("country")
        .filter(pl.col("m") >= 2)
        .with_columns(share=pl.col("value") / pl.max_horizontal("t", "b"))
    )
    x = x.group_by("cik", "accn", "accepted", "country").agg(pl.col("share").max())
    s = pl.read_parquet(r4_names.CLEAN / "sec" / "security_ciks.parquet").select(
        "security_id", "cik", "first", "last"
    )
    x = x.with_columns(pl.col("cik").str.zfill(10)).join(
        s.with_columns(pl.col("cik").str.zfill(10)), on="cik"
    )
    x = x.filter(pl.col("accepted").dt.date().is_between(pl.col("first"), pl.col("last")))
    x = x.select(
        "security_id", "country", "share", known=pl.col("accepted").dt.date() + pl.duration(days=1)
    )
    write_parquet_atomic(x.sort("known"), GEO)
    print(x.filter(pl.col("share") >= 0.2).group_by(pl.col("known").dt.year(), "country").agg(pl.col("security_id").n_unique()).sort("known").pivot("country", index="known", values="security_id"))  # fmt: skip


def named() -> None:
    e = pl.read_parquet(r4_names.ANNUAL).filter(~pl.col("key").is_in(list(r4_names.STOP)))
    s = pl.read_parquet(r4_names.CLEAN / "sec" / "security_ciks.parquet").select(
        pl.col("cik").str.zfill(10), dst_id="security_id", lo="first", hi="last")  # fmt: skip
    e = (
        e.with_columns(pl.col("cik").str.zfill(10))
        .join(s, on="cik")
        .filter(pl.col("day").is_between("lo", "hi"))
    )
    e = e.rename({"security_id": "src_id"}).select(
        "src_id", "dst_id", "known", "n", "rival", "client", "partner"
    )
    e = common.drop_same_company(e)
    now, old = [], []
    for y in range(2012, 2022):
        for m in range(1, 13):
            d = date(y, m, 1)
            age = (pl.lit(d) - pl.col("known")).dt.total_days()
            a = (
                e.filter(age.is_between(0, 456))
                .sort("known")
                .unique(["src_id", "dst_id"], keep="last", maintain_order=True)
            )
            b = (
                e.filter(age.is_between(820, 1550))
                .sort("known")
                .unique(["src_id", "dst_id"], keep="last", maintain_order=True)
            )
            b = b.join(e.filter(age.is_between(0, 819)), on=["src_id", "dst_id"], how="anti")
            for x, o in ((a, now), (b, old)):
                o.append(x.with_columns(known=pl.lit(d), weight=pl.col("n").cast(pl.Float64)))
    for o, path in ((now, NAMED), (old, OLD)):
        x = pl.concat(o)
        write_parquet_atomic(x, path)
        print(path.name, x.group_by(pl.col("known").dt.year()).agg(pl.len() / 12, pl.col("rival").mean(), pl.col("client").mean(), pl.col("partner").mean(), pl.col("dst_id").n_unique()).sort("known"))  # fmt: skip


if __name__ == "__main__":
    for what in sys.argv[1:]:
        {"alike": alike, "geo": geo, "named": named}[what]()
