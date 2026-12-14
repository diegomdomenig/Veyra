import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
from veyra.research.intraday import ph_news as N
r = N.jb_0935("is")
print("J-B IS", r["stats"], "open trades", r["n_open_trades"], flush=True)
print({y: round(s["gross_bps"], 1) for y, s in N.year_stats(r["result"]).items()})
