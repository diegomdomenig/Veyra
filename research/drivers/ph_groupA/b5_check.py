import numpy as np
from pathlib import Path
from veyra.research.intraday.alphas import r2_auction_orders as O
scr = Path("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/ph_groupA/b5_is_slice")
scr.mkdir(exist_ok=True)
ctx = O.Ctx()
ctx.root = scr
O.build_b5(ctx, [2018, 2019])
rows = (ctx.dates >= np.datetime64("2019-01-02")) & (ctx.dates <= np.datetime64("2019-12-31"))
for k in ("vw1", "vw6", "hs0", "hs1", "hs12", "spy_vw1", "spy_vw6"):
    a = np.load(scr / f"b5_{k}.npy")[rows]; b = np.load(O.ROOT / f"b5_{k}.npy")[rows]
    eq = (a == b) | (np.isnan(a) & np.isnan(b))
    print(k, "mismatch share", float(1 - eq.mean()), "max abs diff", float(np.nanmax(np.abs(a - b))) if (~eq).any() else 0)
