"""Import first: every bars.load_year in this process returns clean-VWAP bars (eod.robust_vwap)."""
from veyra.research.intraday.alphas import eod
_ctx = eod.robust_vwap()
_ctx.__enter__()
