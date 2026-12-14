"""Returns, VWAP slippage, volume and range within the session (idea J16).

Prices from the tick-trade summary (last trade and VWAP at 15:30, price-eligible trades
only; the opening-auction print) and the 5-minute bars (15:00-15:30 return, range and volume
profile to 15:30). Signals that use the official close (``rev_last30``, ``vwap_slip_*`` without
``_1530``) are only known at 16:00. Findings: ``reports/intraday/ix.md``.
"""

from veyra.research.alphas.ix._ix_sig import register

register("rev_last30", "rev_last30", "J16",
         "Minus the last-half-hour return: log(official close / last trade before 15:30)",
         horizon="1d")  # fmt: skip
register("rev_last30_5", "rev_last30_5", "J16",
         "Minus the 5-session sum of last-half-hour returns (15:30 -> close)",
         horizon="1w")  # fmt: skip
register("rev_pre_cut", "rev_pre_cut", "J16",
         "Minus the 15:00-15:30 return (12:00-12:30 on early closes), 5-minute bars",
         horizon="1d")  # fmt: skip
register("vwap_slip_last30", "vwap_slip_last30", "A8,J16",
         "Minus log(official close / 15:30-16:00 VWAP of price-eligible trades)",
         horizon="1d")  # fmt: skip
register("vwap_slip_tr", "vwap_slip_tr", "A8,J16",
         "Minus log(closing auction / session VWAP of price-eligible trades)",
         horizon="1d")  # fmt: skip
register("vwap_slip_reg", "vwap_slip_reg", "A8,J16",
         "Minus log(official close / regular-session VWAP of price-eligible trades): "
         "rev_close_vwap without the after-hours trades in the daily-bar VWAP",
         horizon="1d")  # fmt: skip
register("vwap_slip_1530", "vwap_slip_1530", "A8,J16",
         "Minus log(last trade / VWAP) at 15:30, price-eligible trades", horizon="1d")  # fmt: skip
register("rev_on_1", "rev_on_1", "J1",
         "Minus the overnight return, previous close -> opening auction print", horizon="1d")  # fmt: skip
register("range_shock_e", "range_cut_shock", "J16",
         "Minus log of today's 09:30-15:30 high/low range over its previous 63-session mean",
         horizon="1d", sign=-1)  # fmt: skip
register("range_shock_f", "range_full_shock", "J16",
         "Minus log of today's daily high/low range over its previous 63-session mean",
         horizon="1d", sign=-1)  # fmt: skip
register("pre_vol_shock5", "pre_vol_shock5", "J16",
         "Minus log of 5-session pre-market (04:00-09:30) volume over its previous 63-session "
         "mean", horizon="1w", sign=-1)  # fmt: skip
register("vs_pre_cut_shock", "vs_pre_cut_shock", "J16",
         "Share of volume (to 15:30) traded 15:00-15:30, 5-session over previous 63-session "
         "mean (log)", horizon="1w")  # fmt: skip
