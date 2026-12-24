"""Registered alphas that cannot be traded as they are scored. They stay in the library as
comparisons; strategies and the dashboard's selections leave them out. (A module of its own:
the caches of the alpha arrays are keyed on the code of ``alphas.base``.)"""

from __future__ import annotations

# the window comes from the date of the actual next release
READS_FUTURE = frozenset({
    "r2_ea24_surp_carry_next_window__act",
    "r2_ea24_surp_carry_next_window__act_rx",
})  # fmt: skip
# they use the close of day t, although the r2 alphas are decided at 15:30
USES_CLOSE = frozenset({
    "r2_in25_sell_abnormal_breadth__ctrl_dxclu",
    "r2_in25_sell_abnormal_breadth__ctrl_dxclu_ev",
})  # fmt: skip
