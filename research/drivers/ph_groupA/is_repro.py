import sys, json, time
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday import ph_auction_books as PB
books = sys.argv[1].split(",")
out = {}
v = PB.view("is")
for b in books:
    t = time.time()
    fn = {"a3": PB.a3, "a1": PB.a1, "a2": PB.a2, "n78": PB.n7_n8}.get(b)
    res = PB.a4("is") if b == "a4" else fn("is", v=v)
    for k, r in res.items():
        s = PB.stats(r); ys = PB.year_stats(r)
        out[k] = {"stats": s, "years": {y: round(x["gross_bps"], 1) for y, x in ys.items()}}
        print(k, {x: round(y, 3) for x, y in s.items()}, "yrs+", sum(x["gross_bps"] > 0 for x in ys.values()), "/", len(ys), round(time.time() - t), "s", flush=True)
        print("   ", out[k]["years"], flush=True)
json.dump(out, open(f"C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/ph_groupA/is_{'_'.join(books)}.json", "w"), indent=1, default=float)
