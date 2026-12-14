import polars as pl, json
from veyra.sec import r2_overnight as R
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
tg = R.targets()
tg = cx.place(tg.rename({"accepted": "ts"}))
print(tg.group_by("kind", pl.col("ts").dt.year() <= 2019).agg(pl.len(), pl.col("member").sum()))
ok = tg.filter(pl.col("member") & (pl.col("kind") == X.OVERNIGHT))
print("member overnight 2012-2019:", ok.height, ok["accn"].n_unique())
it = ok.with_columns(pl.col("items").fill_null("").alias("items"))
print(it.group_by("items").agg(pl.len()).sort("len", descending=True).head(25))
accns = ok.sort("ts")["accn"].unique(maintain_order=True).to_list()
json.dump(accns, open(str(X.OUT / "prio_8k.json"), "w"))
