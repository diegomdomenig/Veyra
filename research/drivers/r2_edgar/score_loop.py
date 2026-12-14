# Score fetched overnight 8-Ks as they arrive (I6, standard questions) and prefilter + score the
# typed set (I8/I14/I15). Stops at CAP dollars of 8k_overnight spend; final pass after the fetch.
import json, logging, subprocess, time
import polars as pl
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("veyra.news.jev").setLevel(logging.WARNING)
from veyra.news import jev
from veyra.research.intraday.alphas import r2_edgar as X
CAP, TCAP = 4.6, 0.9

def fetching():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
        "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -match 'fetch4.py' } | Measure-Object | % Count"],
        capture_output=True, text=True).stdout.strip()
    return out not in ("", "0")

def one_pass():
    u = X.eightk_units()
    spent = jev.cached(source="8k_overnight")
    s0 = float(spent["cost"].sum()) if spent.height else 0.0
    if s0 < CAP:
        s = jev.run(u.select("id", "security_id", "published", "text"), budget=CAP - s0, source="8k_overnight")
        logging.info("8k_overnight: %d scored, $%.3f total", s.height, s["cost"].sum())
    u.select("id", "security_id", "has_ex99").write_parquet(X.OUT / "i6_units_meta.parquet")
    keep = [X.typed_prefilter(t, t[:150]) for t in u["text"].to_list()]
    tu = u.filter(pl.Series(keep))
    tu.write_parquet(X.OUT / "typed_units_overnight.parquet")
    tc = X.jev_cached("typed")
    t0 = float(tc["cost"].sum()) if tc.height else 0.0
    if t0 < TCAP:
        X.jev_custom(tu.select("id", "security_id", "published", "text"), X.TYPED_QUESTIONS, "typed", budget=TCAP - t0)
    logging.info("pass done: %d units, %d typed candidates; key %s", u.height, tu.height, jev.key_status())

while fetching():
    one_pass()
    time.sleep(900)
one_pass()
logging.info("final pass done")
