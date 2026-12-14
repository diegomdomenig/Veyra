"""Open mode: (1) in-sample results on the longer panel vs the sealed run, per alpha;
(2) share of universe name-days each alpha scores, by year, 2019-2026 (no returns read)."""
import numpy as np
import polars as pl

from veyra import config
from veyra.research import exec1530
from veyra.research.strategies import DX_NET

assert config.HOLDOUT_OPEN
SEALED = config.PROJECT_ROOT / "data" / "research" / "exec1530" / "alphas_is.parquet"
new = pl.read_parquet(exec1530.OUT_DIR / "alphas_is.parquet")
old = pl.read_parquet(SEALED).filter(pl.col("alpha").is_in(list(DX_NET)))
k = ["sharpe_gross_vwap", "sharpe_net_model_vwap"]
j = old.select("alpha", *k).join(new.select("alpha", *k), on="alpha", suffix="_ho")
j = j.with_columns(*[(pl.col(f"{c}_ho") - pl.col(c)).alias(f"d_{c}") for c in k])
with pl.Config(tbl_rows=80, tbl_width_chars=200, float_precision=3):
    print(j.select(pl.col("d_sharpe_gross_vwap").abs().max().alias("max |d gross|"),
                   pl.col("d_sharpe_net_model_vwap").abs().max().alias("max |d net|"),
                   pl.col("d_sharpe_net_model_vwap").abs().median().alias("median |d net|")))
    print(j.filter(pl.col("d_sharpe_net_model_vwap").abs() > 0.02).sort("d_sharpe_net_model_vwap"))

p, _, _ = exec1530.cached()
yrs = p.dates.astype("datetime64[Y]").astype(int) + 1970
rows = []
for n in sorted(DX_NET):
    x = np.load(exec1530.SCORES_DIR / f"{n}.npy", mmap_mode="r")
    r = {"alpha": n}
    for y in range(2019, 2027):
        s = yrs == y
        u = p.member[s]
        v = np.asarray(x[s])
        r[str(y)] = float((np.isfinite(v) & (v != 0) & u).sum() / u.sum())
    rows.append(r)
cov = pl.DataFrame(rows)
cov.write_parquet(exec1530.OUT_DIR / "coverage_by_year.parquet")
late = [str(y) for y in range(2022, 2027)]
flag = cov.filter(pl.min_horizontal(*[pl.col(c) for c in late]) < 0.5 * pl.col("2021"))
with pl.Config(tbl_rows=80, tbl_width_chars=200, float_precision=2):
    print(f"\n{flag.height} alphas whose coverage in some 2022+ year is under half of 2021:")
    print(flag)
    print("\nmedian coverage by year:", {c: round(cov[c].median(), 2) for c in cov.columns[1:]})
