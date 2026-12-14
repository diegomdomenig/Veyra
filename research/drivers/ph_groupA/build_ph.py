import logging, time, sys
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", stream=sys.stdout)
from veyra.research.intraday.alphas import _auction_data as AD
t = time.time()
print("root", AD.root_for("ph"), flush=True)
AD.build_ph()
print("done", time.time() - t, flush=True)
