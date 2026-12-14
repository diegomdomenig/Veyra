import logging, time
from veyra.research.intraday.alphas import r2_sharpen as R
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
t = time.time()
R.build_premarket()
print("premarket", time.time() - t, flush=True)
R.build_extra()
print("extra", time.time() - t, flush=True)
