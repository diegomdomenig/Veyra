import sys, time
from veyra.research import slots
slots.acquire_slot()
from veyra.research import panel as P
from veyra.research.intraday.alphas import leadlag as L
p = P.cached()
for g in sys.argv[1:]:
    t0 = time.time()
    G = L.get_graph(p, g)
    ne = G.n_edges()
    import numpy as np
    r = np.searchsorted(p.dates, np.datetime64("2016-06-01"))
    print(g, len(G.segments), 'edges 2016-06', ne[r], 'time', round(time.time() - t0), flush=True)
