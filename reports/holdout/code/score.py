"""Open mode: 15:30 scores of the 70 strategy alphas through 2026, evaluated in-sample only."""
import logging
import time

from veyra import config
from veyra.research import exec1530
from veyra.research.strategies import DX_NET

if __name__ == "__main__":
    assert config.HOLDOUT_OPEN
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    t0 = time.time()
    df = exec1530.score_all(sorted(DX_NET), "is", workers=3)
    print(f"scored {df.height} alphas in {time.time() - t0:.0f}s", flush=True)
