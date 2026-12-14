import pickle, polars as pl
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_earnings as R
v = N.view("is")
t = N.n4_table(v, "is")
old = pl.read_parquet(R.ROOT / "path_table.parquet")
print("path_table rows", t.height, old.height, "equal:", t.select(old.columns).equals(old))
r = N.n4("is", v=v, t=t)["i16_call"]
ref = pl.read_parquet(R.ROOT / "earnings_rows.parquet").filter(pl.col("name") == "i16_call").to_dicts()[0]
s = N.stats(r); print("N4", s, "ref", {k: ref[k] for k in ("n", "gross", "t", "net", "per_day")}, flush=True)
src = N.n9_sources(v, "is")
old = pl.read_parquet(R.ROOT / "driver_sources.parquet")
print("sources", src.height, old.height, "equal:", src.select(old.columns).equals(old))
peers = R.peer_lists(v)
oldp = pickle.loads((R.ROOT / "peers.pkl").read_bytes())
print("peers equal:", peers == oldp)
r = N.n9("is", v=v, src=src, peers=peers)["i18_untyped"]
ref = pl.read_parquet(R.ROOT / "i18_rows.parquet").filter(pl.col("name") == "i18_untyped").to_dicts()[0]
print("N9", N.stats(r), "ref", {k: ref[k] for k in ("n", "gross", "t", "net", "per_day")})
