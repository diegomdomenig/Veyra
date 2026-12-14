"""Open mode: tick-summary and 5-minute-bar panels the dx/ix alphas read, for both panels."""
import logging
import time

from veyra import config
from veyra.research import exec1530
from veyra.research import panel as P
from veyra.research.alphas.ix import _ix_data as X

COLS = ["last_1530", "low_1530", "retail_buy_volume", "retail_buy_volume_1530",
        "retail_sell_volume", "retail_sell_volume_1530", "trf_volume_share", "volume_1530"]

if __name__ == "__main__":
    assert config.HOLDOUT_OPEN
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    for label, p in (("1530", exec1530.cached()[0]), ("close", P.cached())):
        for c in COLS:
            t0 = time.time()
            X.trades(p, c)
            print(f"{label} tr_{c} {time.time() - t0:.0f}s", flush=True)
        t0 = time.time()
        X.build_bar_stats(p)
        print(f"{label} bar stats {time.time() - t0:.0f}s", flush=True)
