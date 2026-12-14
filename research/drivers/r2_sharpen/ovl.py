import pickle, polars as pl
from veyra.research.intraday.alphas import r2_sharpen as R
refs = pickle.load(open("refs.pkl", "rb"))
i1 = pickle.load(open("i1_logs.pkl", "rb")); m6 = pickle.load(open("m6_logs.pkl", "rb")); m31 = pickle.load(open("m31_logs.pkl", "rb"))
def tl(x): return x[0] if isinstance(x, tuple) else x
books = {"I1 z2": tl(i1["I1 z2 MOO-MOC"]), "I1 z3": tl(i1["I1 z3 MOO-MOC"]),
         "I3 conf": pl.read_parquet(R.ROOT / "i3_jc_close.parquet").filter(pl.col("cell") == "confirmed"),
         "C1'": m31["C1 Jev no-news (a2) + no 8-K, close, quote costs"], "C2'": m31["C2 Jev no-news (a2) + no 8-K, close, quote costs"],
         "M6": tl(m6["M6 attention top decile, gap>1.5 sigma, short MOO-MOC"])}
for k, t in books.items():
    t = t.with_columns(pl.col("session").cast(pl.Date), pl.col("side").cast(pl.Int8))
    print(k, {n: (o["share"], o["same_side"], o["daily_corr"]) for n, o in ((n, R.overlap(t, b)) for n, b in refs.items())})
