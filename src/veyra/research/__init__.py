"""Phase 4 research: returns panel, stat-arb signals and a vectorized backtester.

- ``panel``: dense (session x security) arrays of total returns, prices and membership.
- ``pca``: residual mean reversion against statistical factors (Avellaneda-Lee style).
- ``pairs``: cointegrated pairs within industries, re-formed monthly.
- ``backtest``: daily accounting with costs, borrow fees and an execution lag.
- ``report``: runs the strategies and writes ``reports/backtest_*.md``.

Development uses 2005-2021 only (``panel.DEV_END``); 2022 onwards is a holdout that is
loaded only by ``veyra backtest --holdout``.
"""
