import time, numpy as np
from veyra.research import slots, panel
slots.acquire_slot()
p = panel.cached()
from veyra.research.alphas.ix import _ix_data as X
t=time.time()
X.build_bar_stats(p)
print("bars", time.time()-t, flush=True)
TR = """retail_oib retail_oib_1530 retail_oib_trades retail_volume_share retail_buy_volume retail_sell_volume
retail_buy_volume_1530 retail_sell_volume_1530 retail_buy_trades retail_sell_trades retail_buy_trades_1530 retail_sell_trades_1530
ofi_tick ofi_tick_first30 ofi_tick_1530 ofi_tick_1500_1530 ofi_tick_last30
odd_lot_volume_share odd_lot_trade_share block_volume_share trf_volume_share trf_volume_share_1530 mean_trade_size
close_auction_share open_auction_volume close_auction_volume volume volume_pre volume_post volume_1530 last_1530 vwap_1530 vwap vwap_all
last_regular open_auction_price close_auction_price high_1530 low_1530 n_trades_1530 n_trades n_block""".split()
for c in TR:
    a = X.trades(p, c)
    print(c, f"cov2015={np.isfinite(a[p.index(__import__('datetime').date(2015,6,30))]).sum()}", flush=True)
for c in "pre_volume post_volume overnight_volume volume share_last30 ret_first30".split():
    a = X.feats(p, c)
    print("ft", c, flush=True)
print("done", time.time()-t)
