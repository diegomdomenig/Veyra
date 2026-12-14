import re, random
import polars as pl
from veyra.news import jev
from veyra import config
nt = pl.read_parquet(jev.BZ/"news_tickers.parquet", columns=["id","security_id","n_tickers","published"])
nt = nt.filter(pl.col("security_id").is_not_null() & (pl.col("n_tickers")<=2) & (pl.col("published").dt.year()==2015))
ids = nt["id"].unique().sample(400, seed=1).to_list()
u = jev.units(ids)
txt = jev._texts(u, named=False)
m = pl.read_parquet(config.DATA_DIR/"clean"/"security_master.parquet").select("security_id","name")
nm = dict(zip(m["security_id"], m["name"]))
STOP = {"the","first","united","american","general","national","international","new","global","bank","energy","capital","health","financial","group"}
res_t = res_n = 0; ex = []
for r, t in zip(u.iter_rows(named=True), txt):
    tk = r["ticker"]
    if re.search(r"(?i)(?<![\w])"+re.escape(tk)+r"(?![\w])", t) and len(tk)>1: res_t += 1
    name = nm.get(r["security_id"]) or ""
    w = [x for x in re.findall(r"[A-Za-z][A-Za-z&'-]+", name) if x.lower() not in STOP and len(x)>=4]
    if w and re.search(r"(?i)\b"+re.escape(w[0])+r"\b", t):
        res_n += 1; ex.append((tk, name, w[0]))
print("units", u.height, "ticker residue", res_t, "name-word residue", res_n)
for e in ex[:25]: print(e)
