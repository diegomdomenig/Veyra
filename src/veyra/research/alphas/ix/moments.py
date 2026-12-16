"""Realised moments of 5-minute returns (idea J16; Amaya, Christoffersen, Jacobs & Vasquez
2015 for realised skewness). Returns are 5-minute log returns of bucket closes, bucket 0 from
the official open (``veyra.research.intraday.features.ret5``); ``_e`` uses buckets up to 15:30
(12:30 on early closes), ``_f`` the whole session. The signals are NaN in years without a
built bar panel (``veyra.research.intraday.bars``). Findings: ``reports/intraday/ix.md``.
"""

from veyra.research.alphas.ix._ix_sig import register

for _t, _when in (("e", "to 15:30"), ("f", "whole session")):
    register(f"rskew_{_t}_21", f"rskew_{_t}_21", "J16",
             f"Minus the 21-session mean realised skewness of 5-minute returns ({_when})",
             horizon="1m", sign=-1)  # fmt: skip
    register(f"rkurt_{_t}_21", f"rkurt_{_t}_21", "J16",
             f"21-session mean realised kurtosis of 5-minute returns ({_when})",
             horizon="1m")  # fmt: skip
register("rv_e_21", "rv_e_21", "J16",
         "Minus the 21-session mean realised variance of 5-minute returns (to 15:30)",
         horizon="1m", sign=-1)  # fmt: skip
