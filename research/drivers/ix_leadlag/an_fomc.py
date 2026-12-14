import numpy as np, polars as pl
from an import clust
from veyra.research.intraday import bars as B
pl.Config.set_tbl_rows(50); pl.Config.set_tbl_width_chars(200)
f = pl.read_parquet("C:/Users/diego/Documents/Dev/Veyra/data/clean/macro/fomc.parquet").filter(pl.col("statement_date").dt.year().is_between(2012, 2019) & pl.col("statement_et").is_not_null())
rows = []
for y in range(2012, 2020):
    b = B.load_year(y, fields=("close",))
    for sd, et in zip(f["statement_date"], f["statement_et"]):
        if sd.year != y: continue
        d = int(np.searchsorted(b.dates, np.datetime64(sd)))
        h, m = map(int, et.split(":")); k = (h * 60 + m - 570) // 5  # bucket containing the release
        rows.append((y, d, k))
fd = pl.DataFrame(rows, schema=["year", "d", "kr"], orient="row").with_columns(pl.col("year").cast(pl.Int16), pl.col("d").cast(pl.Int16))
print(fd.height, "FOMC statements")
s = pl.read_parquet("j4_sample.parquet").join(fd, on=["year", "d"])
s = s.filter((pl.col("k") >= pl.col("kr")) & (pl.col("k") <= pl.col("kr") + 6) & (pl.col("ze").abs() > 3))
s = s.with_columns((pl.col("zo") / pl.col("ze")).alias("fol"), pl.col("ze").sign().alias("sg"))
s = s.filter(pl.col("fol") < 0.5)
for h in ("f1", "f3", "f6", "f12", "fclose"):
    s = s.with_columns((pl.col(h) * pl.col("sg")).alias("s" + h[1:]))
for h in ("s1", "s3", "s6", "s12", "sclose"):
    print(clust(s, h, ["L"]))
