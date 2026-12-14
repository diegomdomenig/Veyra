# Diagnostics (not logged): ext-hours moves, overlaps, I7 score table with the real EX-99 flag.
import json, numpy as np, polars as pl
from veyra.research.intraday.alphas import r2_edgar as X
from veyra.research.intraday.alphas import r2_sharpen as SH
cx = X.Ctx(); ids = np.asarray(cx.ids); out = {}
# I7 table
ev = pl.read_parquet(X.OUT / "i6_events.parquet").with_columns((~pl.col("has_ex99").fill_null(False)).alias("no_ex"))
sc = sum(pl.col(c).cast(pl.Int8) for c in ("after1730", "pre_break", "late_for_firm", "on_deadline", "bad_item", "no_ex"))
ev = ev.with_columns(sc.alias("burial"), pl.lit(-1, pl.Int8).alias("side")).sort("burial", descending=True).unique(["cik", "d"], keep="first")
r = X.eval_overnight(cx, cx.to_signal(ev), "diag", "diag", log_run=False)
key = ev.filter(pl.col("kind") == X.OVERNIGHT & pl.col("member")) if False else ev.filter((pl.col("kind") == X.OVERNIGHT) & pl.col("member"))
key = key.group_by("d", "col").agg(pl.col("burial").max())
t = r.trades.with_columns(pl.Series("d", np.searchsorted(cx.dates, r.trades["session"].cast(pl.Date).to_numpy().astype("datetime64[D]"))))
t = t.join(key, on=["d", "col"], how="left")
tab = t.group_by("burial").agg(pl.len(), (pl.col("gross").mean() * 1e4).round(1)).sort("burial"); print(tab)
out["i7_table"] = tab.to_dicts(); print("no_ex share", ev["no_ex"].mean())
# I14 / I8 / I15 events
i14 = pl.read_parquet(X.OUT / "i14_events.parquet")
ty = pl.read_parquet(X.OUT / "typed_events.parquet")
conf = pl.col("event_conf") >= 0.6
sets = {"I14 all": cx.one_per_company(i14.filter(pl.col("kind") == X.OVERNIGHT)),
        "I14 big": cx.one_per_company(i14.filter((pl.col("kind") == X.OVERNIGHT) & (pl.col("size") >= 0.03) & ~pl.col("buyback"))),
        "I8 pooled": cx.one_per_company(ty.filter(pl.col("event").is_in(list(X.I8_CLASSES)) & conf & (pl.col("kind") == X.OVERNIGHT))),
        "I15": cx.one_per_company(ty.filter((pl.col("event") == "stock_acquisition") & (pl.col("deal_size") == "large") & conf & (pl.col("kind") == X.OVERNIGHT)))}
books = SH.reference_books(cx.v)
i11 = cx.one_per_company(pl.read_parquet(X.OUT / "i11_events.parquet").filter(pl.col("member") & (pl.col("kind") == X.OVERNIGHT)))
def book(r):
    t = r.trades.with_columns(pl.Series("security_id", ids[r.trades["col"].to_numpy()]))
    return t.with_columns(pl.col("session").cast(pl.Date), pl.col("side").cast(pl.Int8)).select("session", "security_id", "side", "gross")
books["I11 overnight"] = book(X.eval_overnight(cx, cx.to_signal(i11), "i11", "x", log_run=False))
for nm, e in sets.items():
    out[nm] = {"ext": X.ext_move(cx, e)}; print(nm, "ext", {k: round(v, 1) for k, v in out[nm]["ext"].items()})
    if nm in ("I14 all", "I8 pooled"):
        b = book(X.eval_overnight(cx, cx.to_signal(e), nm, "x", log_run=False))
        out[nm]["overlap"] = {k: SH.overlap(b, x) for k, x in books.items()}
        for k, v in out[nm]["overlap"].items(): print("  ", k, v)
        books[nm] = b
# I14 by source and by acceptance time
e = sets["I14 all"]
for src in ("424B", "8k_on"):
    r = X.eval_overnight(cx, cx.to_signal(e.filter(pl.col("src") == src)), src, "x", log_run=False); print("I14 src", src, r.summary["n_trades"], round(r.summary["gross_bps"], 1), round(r.summary["t_gross"], 2))
# I8 by class with years
json.dump(out, open(X.OUT / "diag2.json", "w"), indent=1, default=str)
