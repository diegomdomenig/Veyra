import polars as pl
from datetime import date
from pathlib import Path
from veyra.research.intraday.alphas import r2_earnings as RE, news as NW
scr = Path("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/ph_groupA/paths_is_slice")
# 1) the in-memory earnings_releases equals the cached IS table on the columns paths use
isf = pl.read_parquet(RE.IX_NEWS / "earnings.parquet")
mem = NW.earnings_releases(date(2011, 12, 1), date(2019, 12, 31))
cols = ["benzinga_id", "security_id", "rel_ny", "timing", "session"]
a = isf.select(cols).sort(cols); b = mem.select(cols).sort(cols)
print("IS earnings.parquet", isf.height, "in-memory", mem.height, "equal on", cols, a.equals(b))
print("columns only in cache:", sorted(set(isf.columns) - set(mem.columns)))
# 2) build_paths for 2019 with the in-memory frame vs the cached IS paths
new = RE.build_paths([2019], scr, earn=mem)
old = RE.load_paths().filter(pl.col("session").dt.year() == 2019)
k = ["session", "security_id", "benzinga_id"]
j = new.join(old, on=k, suffix="_is")
print("2019 events new", new.height, "cached", old.height, "joined", j.height)
for c in ("p_n", "p_px", "h_px", "c_px", "h_n", "spy_p_px", "cv_dv", "t_r"):
    x, y = j[c], j[c + "_is"]
    eq = (x == y).fill_null(False) | (x.is_null() & y.is_null())
    print(c, "mismatch", int((~eq).sum()))
