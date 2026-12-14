import os
os.environ.setdefault("VEYRA_EVAL_SLOTS", "4")
from veyra.research import slots
slots.acquire_slot()
from veyra.research.intraday.alphas import eod
OUT = os.path.dirname(os.path.abspath(__file__))
tk = ("SPY", "QQQ", "IWM", "DIA", "MDY", "XLK", "XLF", "XLE", "XLV", "XLI", "XLY", "XLP", "XLU", "XLB")
eod.spy_days(list(range(2012, 2020)), None, tk).write_parquet(f"{OUT}/etf_days.parquet")
print("done")
