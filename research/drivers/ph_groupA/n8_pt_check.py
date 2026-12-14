import polars as pl
from veyra.research.intraday.alphas import r2_earnings as RE, auction as A
v = A.View()
cached = pl.read_parquet(RE.ROOT / "path_table.parquet")
book = pl.DataFrame(schema={"session": pl.Date, "security_id": pl.String, "book_side": pl.Int8, "book_leg": pl.String})
t = RE.path_table(v, RE.load_paths(), book=book)
a, _ = RE.earnings_sets(cached)["c_tape30"]; b, _ = RE.earnings_sets(t)["c_tape30"]
k = ["session", "security_id", "side"]
print("cached rows", cached.height, "rebuilt", t.height, "c_tape30", a.height, b.height, "same set", a.select(k).sort(k).equals(b.select(k).sort(k)))
