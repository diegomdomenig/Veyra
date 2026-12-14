"""Earnings reaction-session event frame with surprises and headline signs; cached."""
import polars as pl
from veyra.research.intraday.alphas import news as N

def build():
    O = N.load("opens")
    earn = pl.read_parquet(N.CACHE / "earnings.parquet").filter(pl.col("timing") != "dmh")
    E = O.join(earn, on=["security_id", "session"], how="inner")
    nev = N.load("news").filter(pl.col("kind") == "open").select("security_id", "session", "art_ids", "cats", "n_art")
    E = E.join(nev, on=["security_id", "session"], how="left")
    ids = E["art_ids"].explode().drop_nulls().unique().to_list()
    H = N.headline_table(ids)
    ex = E.select("security_id", "session", "art_ids").explode("art_ids").rename({"art_ids": "id"}).join(H, on="id", how="left")
    agg = ex.group_by("security_id", "session").agg(
        pl.col("hl_eps").drop_nulls().first(), pl.col("hl_rev").drop_nulls().first(),
        pl.col("hl_guide").drop_nulls().sum().sign().cast(pl.Int8).alias("hl_guide_sum"),
        pl.col("hl_guide").drop_nulls().len().alias("n_guide"),
        pl.col("hl_raise").drop_nulls().sum().sign().cast(pl.Int8).alias("hl_raise"))
    E = E.join(agg, on=["security_id", "session"], how="left").with_columns(
        pl.when(pl.col("n_guide") > 0).then(pl.col("hl_guide_sum")).otherwise(None).alias("hl_guide"),
        (pl.col("eps_surprise_raw") / pl.col("prev_close")).alias("sue"),
    )
    E.write_parquet(N.CACHE / "earn_events.parquet")
    return E

if __name__ == "__main__":
    E = build()
    print(E.height)
    print(E.select(pl.col("hl_eps").is_not_null().mean(), pl.col("hl_rev").is_not_null().mean(), pl.col("hl_guide").is_not_null().mean(), pl.col("hl_raise").is_not_null().mean(),
                   pl.col("eps_surprise_percent").is_not_null().mean(), pl.col("revenue_surprise_percent").is_not_null().mean()))
    # agreement of headline eps sign with table sign
    x = E.filter(pl.col("hl_eps").is_not_null() & pl.col("eps_surprise_raw").is_not_null())
    print("hl vs table eps sign agree", (x["hl_eps"] == x["eps_surprise_raw"].sign()).mean(), x.height)
    for c in ["hl_eps", "hl_rev", "hl_guide", "hl_raise"]:
        print(E.group_by(c).agg(pl.len(), (pl.col("g")*1e4).mean().alias("g_bp"), (pl.col("g_on")*1e4).mean().alias("gon_bp")).sort(c))
    print(E.group_by(pl.col("session").dt.year()).agg(pl.len(), pl.col("hl_eps").is_not_null().mean(), pl.col("hl_guide").is_not_null().mean()).sort("session"))
