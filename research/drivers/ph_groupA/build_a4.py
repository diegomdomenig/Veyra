import logging, time, sys
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s", stream=sys.stdout)
from veyra.research.intraday.alphas import r2_auction_orders as R
t = time.time()
print(R.build_ph(), time.time() - t, flush=True)
