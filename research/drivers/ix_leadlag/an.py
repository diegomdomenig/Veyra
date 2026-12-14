import numpy as np, polars as pl

def clust(df, y, by, day=("year", "d")):
    if "year" in by:
        df = df.with_columns(pl.col("year").alias("yr")); by = ["yr" if b == "year" else b for b in by]
    """Mean of y (bp) per group with a t-stat clustered by day (daily means)."""
    g = (df.filter(pl.col(y).is_finite())
         .group_by(*by, *day).agg(pl.col(y).mean().alias("m"), pl.len().alias("n"))
         .group_by(*by).agg(pl.col("n").sum(), (pl.col("m") * pl.col("n")).sum().alias("s"),
                            pl.col("m").mean().alias("dm"), pl.col("m").std().alias("sd"), pl.len().alias("days"))
         .with_columns((pl.col("s") / pl.col("n")).alias(f"{y}_bp"),
                       (pl.col("dm") / pl.col("sd") * pl.col("days").sqrt()).alias("t"))
         .drop("s", "dm", "sd").sort(*by))
    return g

def ols(df, y, xs):
    d = df.select(y, *xs).drop_nulls().filter(pl.all_horizontal(pl.col("*").is_finite()))
    Y = d[y].to_numpy().astype(float); X = np.column_stack([np.ones(d.height)] + [d[x].to_numpy().astype(float) for x in xs])
    b, *_ = np.linalg.lstsq(X, Y, rcond=None)
    e = Y - X @ b
    V = np.linalg.inv(X.T @ X) * e.var()
    return {"n": d.height, **{x: (round(float(b[i + 1]), 3), round(float(b[i + 1] / np.sqrt(V[i + 1, i + 1])), 1)) for i, x in enumerate(xs)}}
