"""Retail order-flow imbalance (idea J13, Boehmer, Jones, Zhang & Zhang 2021).

Retail trades are TRF prints with a sub-penny price: fraction of a cent in (0, 0.4) a retail
sell, in (0.6, 1) a retail buy (``veyra.intraday.trades``). The imbalance is
(buy - sell) / (buy + sell) shares per session; it predicts returns over days to weeks. The
``_1530`` versions count only trades before 15:30. Before 2013-12-09 the tape has no odd lots,
which understates retail flow. Findings: ``reports/intraday/ix.md``.
"""

from veyra.research.alphas.ix._ix_sig import register

for _w, _h in ((1, "1d"), (5, "1w"), (20, "1m")):
    register(f"retail_oib_{_w}", f"retail_oib_{_w}", "J13",
             f"Retail (BJZZ sub-penny TRF) share imbalance, {_w}-session mean of the daily "
             "imbalance, whole session", horizon=_h)  # fmt: skip
    register(f"retail_oib_1530_{_w}", f"retail_oib_1530_{_w}", "J13",
             f"Retail (BJZZ) share imbalance from trades before 15:30, {_w}-session mean",
             horizon=_h)  # fmt: skip
