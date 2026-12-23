"""Intraday research. The numbers r3 to r6 are the rounds in which a module was written; later rounds build on earlier ones.

- **Grids and costs:** ``bars`` (5 minutes), ``minute_panel`` (1 minute), ``calendar``, ``costs``.
- **Engine:** ``r3`` prices a list of trades; ``r3_ref`` are its daily reference tables.
- **What a rule may read:** ``r3_data`` (``Data``, and the look-ahead test), fed by ``r3_events``, ``r3_events_more``, ``r3_flow``,
  ``r3_retail`` and the tables of ``r4_*``. ``r6_extend`` brings the tables to later years.
- **Rules:** ``rules``, a file for each family; files with an underscore are their helpers.
- **Runs:** ``r3_run`` and ``r5_run`` (2012-2021), ``r3_confirm`` and ``r6_confirm`` (2022-2023), ``r6_holdout`` (2024-2026).
- **Books:** ``r3_book`` (sizes, daily marks, statistics) and ``r6_book``.
- **The strategy that is traded:** ``strategy`` (its 15 trades) and ``strategy_mvo`` (their weights). ``live_trading`` follows them.
- **Records, used by nothing else:** ``l04_entry``, ``r3_report``, ``r6_store``.
- **Before round 3:** the backtester ``events`` with ``minute_events``, ``calibrate`` and ``features``, and the alphas in ``alphas``.
"""
