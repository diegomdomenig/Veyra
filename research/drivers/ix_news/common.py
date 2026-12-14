import polars as pl
from veyra.research.intraday.alphas import news as N

def jump_sets(J=None, thr=4.07):
    J = N.load("jumps") if J is None else J
    pre_art = (pl.col("first_art_bucket") >= 0) & (pl.col("first_art_bucket") <= pl.col("jump_bucket"))
    big = pl.col("z").abs() > thr
    nw = (J.filter(big & (pl.col("n_win") > 0))
          .with_columns(pl.max_horizontal(pl.col("jump_bucket").cast(pl.Int64),
                                          pl.col("first_art_bucket") + 1).alias("dec_bucket"))
          .filter(pl.col("dec_bucket") <= 70)
          .sort("session", "security_id", "jump_bucket")
          .unique(["session", "security_id"], keep="first", maintain_order=True)
          .with_columns(pl.col("x").sign().cast(pl.Int8).alias("side")))
    nn = (J.filter(big & (pl.col("prior_news") == 0) & ~pre_art & (pl.col("nth") == 0))
          .with_columns(pl.col("jump_bucket").cast(pl.Int64).alias("dec_bucket"),
                        (-pl.col("x").sign()).cast(pl.Int8).alias("side")))
    return nw, nn

def trades(name, ex):
    return pl.read_parquet(N.CACHE / "trades" / f"{name}__{str(ex).replace('+','p')}.parquet")

def joined(name, ex, ev):
    t = trades(name, ex).with_columns(pl.col("bucket").cast(pl.Int64))
    e = ev.with_columns(pl.col("dec_bucket").cast(pl.Int64)).unique(["session","dec_bucket","security_id"], keep="first", maintain_order=True)
    return t.join(e, left_on=["session","bucket","security_id"], right_on=["session","dec_bucket","security_id"], how="left")

def show(df, key, col="gross"):
    pl.Config.set_tbl_rows(60); pl.Config.set_tbl_width_chars(200)
    print(N.by(df, key, col))

def catcol(c="cats_win"):
    return pl.col(c).map_elements(N.cat_of, return_dtype=pl.String)

def compact(df, key, col="gross", label=None):
    r = N.by(df, key, col)
    s = " | ".join(f"{g}: n{n} {m:.1f}bp t{t:.1f}" for g, n, m, t in zip(r["grp"], r["n"], r["gross_bp"], r["t"]))
    print(f"  [{label or key}] {s}")

def yearly(df, col="gross"):
    y = df.group_by(pl.col("session").dt.year().alias("y")).agg((pl.col(col).mean()*1e4).round(1)).sort("y")
    return y[col].to_list()
