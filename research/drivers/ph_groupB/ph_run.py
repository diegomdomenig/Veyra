"""One frozen PH run of a group-B book: python ph_run.py n1n2|n10|n3|n4|n9"""
import json, logging, sys
import polars as pl
from veyra.research import ph
from veyra.research.intraday import ph_news as N
from veyra.research.intraday.alphas import r2_edgar as X
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
which = sys.argv[1]
OUT = sys.argv[2]
books = {"n1n2": N.N1_BOOK, "n10": N.N10_BOOK, "n3": N.N3_BOOK, "n4": N.N4_BOOK, "n9": N.N9_BOOK}
book = books[which]
ph.check_not_run(book)
code = N.save_code_diff(which)
print("commit", code, flush=True)
note = "window 2020-01-02..2021-12-31; gross first; quote cost model / 1 bp auction sides as in-sample"
if which == "n1n2":
    cx = X.Ctx(window="ph", allow_ph=True)
    ev = N.n1_events(cx)
    res = N.n1("ph", allow_ph=True, cx=cx, ev=ev)
    res |= N.n2("ph", allow_ph=True, cx=cx, ev=ev)
    head = ["I11 all MOO->MOC+0", "I11 all +1min->close"]
    frozen, fam = N.N1_FROZEN, "r2_edgar"
elif which == "n10":
    res = N.n10("ph", allow_ph=True)
    ev = res.pop("_events"); ev.drop("text").write_parquet(ph.cache_root(X.OUT, "ph") / "i14_events.parquet")
    head = ["I14 all convertibles short MOO->MOC"]
    frozen, fam = N.N10_FROZEN, "r2_edgar"
    note += "; Jev soft look-ahead (typed 8-K classification by a post-2021 model, anonymised)"
elif which == "n3":
    res = N.n3("ph", allow_ph=True)
    jb = N.jb_0935("ph", allow_ph=True)
    res["J-B 09:35 reference (gap z>2)"] = jb["result"]
    head = ["I1 z2 MOO-MOC"]
    frozen, fam = N.N3_FROZEN, "r2_sharpen"
    note += "; Jev soft look-ahead (post-2021 model, anonymised text)"
elif which == "n4":
    res = N.n4("ph", allow_ph=True)
    head = ["i16_call"]; frozen, fam = N.N4_FROZEN, "r2_earnings"
elif which == "n9":
    res = N.n9("ph", allow_ph=True)
    res = {k: v for k, v in res.items() if not k.startswith("_")}
    head = ["i18_untyped"]; frozen, fam = N.N9_FROZEN, "r2_earnings"
    note += "; Jev soft look-ahead (earnings/guidance article flag, anonymised)"
line = N.log_book(book, res, head, frozen, fam, note)
import re as _re
for k, r in res.items():
    if not k.startswith("_") and r.trades.height:
        r.trades.write_parquet(OUT.replace(".json", "") + "__" + _re.sub(r"[^A-Za-z0-9]+", "_", k) + ".parquet")
rows = N.table(res)
json.dump({"book": book, "commit": code, "rows": rows}, open(OUT, "w"), default=str, indent=1)
for r in rows:
    print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
print(line)
