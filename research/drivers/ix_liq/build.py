"""Build the liq event tables: uv run python build.py 2012 [2013 ...]"""
import logging
import sys
import time
from pathlib import Path

from veyra.research import panel as P
from veyra.research import slots
from veyra.research.intraday import costs as C
from veyra.research.intraday.alphas import liq

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
OUT = Path(__file__).parent / "cache"
slots.acquire_slot()
t0 = time.time()
p = P.cached()
risk = C.daily_risk(p)
print("panel", time.time() - t0, flush=True)
for y in map(int, sys.argv[1:]):
    t1 = time.time()
    liq.build_year(y, OUT, p, risk)
    print(y, "built in", round(time.time() - t1), "s", flush=True)
