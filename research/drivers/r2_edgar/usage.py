import polars as pl
from veyra import config
from veyra.news import jev
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.sec import r2_overnight as R
r = pl.read_parquet(config.DATA_DIR / "research" / "intraday" / "runs.parquet").filter(pl.col("family") == X.FAMILY)
print("runs logged:", r.height)
print(r.group_by("idea").agg(pl.len()).sort("idea"))
tot = 0.0
s = jev.cached(source="8k_overnight"); c = float(s["cost"].sum()); tot += c; print("8k_overnight", s.height, round(c, 4))
for src in ("nt", "typed"):
    s = X.jev_cached(src); c = float(s["cost"].sum()); tot += c; print(src, s.height, round(c, 4))
print("my Jev total $", round(tot, 3), jev.key_status())
for k in ("nt", "offer", "8k", "offer2"):
    p = R.manifest_path(k)
    if p.exists():
        lines = p.read_text(encoding="utf-8").splitlines(); print(k, len(lines), sum("\"error\"" in x for x in lines), "error-like lines")
