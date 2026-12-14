import polars as pl, sys
sys.path.insert(0, '.')
from common import jump_sets
from veyra.research.intraday.alphas import news as N

def opens_full():
    O = N.load("opens")
    earn = pl.read_parquet(N.CACHE / "earnings.parquet").filter(pl.col("timing") != "dmh").select("security_id", "session", "timing")
    O = O.join(earn, on=["security_id", "session"], how="left")
    nev = N.load("news").filter(pl.col("kind") == "open").select("security_id", "session", pl.col("cats").alias("ncats"), "n_art", "gap_days", "min_tickers", "headline_only", "source", "tokens", "art_ids")
    return O.join(nev, on=["security_id", "session"], how="left")

def cand_sets(O=None, dec=1):
    O = opens_full() if O is None else O
    follow = pl.col("g").sign().cast(pl.Int8).alias("side")
    fade = (-pl.col("g").sign()).cast(pl.Int8).alias("side")
    earn = pl.col("timing").is_not_null()
    za = pl.col("zg").abs()
    guide = (pl.col("over_cats") & N.BIT["guidance"]) > 0
    s = {
        "c1_earn_big_vol": O.filter(earn & (za > 8) & (pl.col("vs_open") > 6)).with_columns(follow),
        "c1b_earn_big": O.filter(earn & (za > 8)).with_columns(follow),
        "c2_earn_mid_fade": O.filter(earn & za.is_between(2, 4)).with_columns(fade),
        "c3_guide_gap": O.filter(~earn & guide & (za > 2)).with_columns(follow),
        "c5_novel_gap": O.filter(~earn & (pl.col("over_news") > 0) & (pl.col("gap_days") > 30) & (za > 2)).with_columns(follow),
    }
    return {k: v.with_columns(pl.lit(dec).alias("dec_bucket")) for k, v in s.items()}

def intraday_guidance():
    nw, _ = jump_sets()
    return nw.filter((pl.col("cats_win") & N.BIT["guidance"]) > 0)
