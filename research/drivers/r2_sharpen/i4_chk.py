import polars as pl, numpy as np
from veyra.research.intraday.alphas import r2_sharpen as R, _auction_data as AD
ev = pl.read_parquet(R.ROOT / "i4_c1_candidates.parquet")
b = ev.filter(pl.col("n_bef") > 0)
print("blocked events", b.height, "with inf_bef==0:", (b["inf_bef"] == 0).sum())
# how many blocked by unscored only?
ids = ev["security_id"].unique().to_list()
art = R.article_flags(ids)
print(art.group_by(pl.col("category").is_null().alias("unscored"), "informative").len())
print(art.filter(pl.col("category").is_not_null()).group_by("category").len().sort("len"))
