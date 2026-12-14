"""Tick-rule order flow and the trade-size / venue mix (idea J16) from the tick-trade summary.

- tick-rule imbalance: signed (Lee-Ready tick rule) over total continuous volume;
- off-exchange (TRF) share of regular-session volume, its change against the previous 63
  sessions;
- odd-lot share of continuous volume (the tape has odd lots from 2013-12-09 only, so the
  signal is flat, and carries nothing, before 2014);
- mean trade size against its 63-session mean.

Findings: ``reports/intraday/ix.md``.
"""

from veyra.research.alphas.ix._ix_sig import register

register("ofi_1", "ofi_1", "J10,J16",
         "Tick-rule order-flow imbalance of the session (signed / total continuous volume)",
         horizon="1d")  # fmt: skip
register("ofi_1530_1", "ofi_1530_1", "J10,J16",
         "Tick-rule order-flow imbalance 09:30-15:30", horizon="1d")  # fmt: skip
register("ofi_last30_5", "ofi_last30_5", "J10,J16",
         "Minus the 5-session mean tick-rule imbalance of the last 30 minutes (15:30-16:00)",
         horizon="1w", sign=-1)  # fmt: skip
register("trf_chg1", "trf_chg1", "J16",
         "Today's off-exchange (TRF) volume share minus its mean over the previous 63 sessions",
         horizon="1d")  # fmt: skip
register("trf_chg1_1530", "trf_chg1_1530", "J16",
         "As ix_trf_chg1 with the TRF share of volume before 15:30", horizon="1d")  # fmt: skip
register("oddlot_lvl", "oddlot_lvl", "J16",
         "21-session mean odd-lot share of continuous volume (from 2014; flat before)",
         horizon="1m")  # fmt: skip
register("tsize_chg", "tsize_chg", "G11,J16",
         "Minus log of the 5-session over the previous 63-session mean trade size (tick data)",
         horizon="1w", sign=-1)  # fmt: skip
