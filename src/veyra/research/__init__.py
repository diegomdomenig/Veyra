"""Phase 4 research: returns panel, stat-arb signals and a vectorized backtester.

- ``panel``: dense (session x security) arrays of total returns, prices and membership.
- ``pca``: residual mean reversion against statistical factors (Avellaneda-Lee style).
- ``pairs``: cointegrated pairs within industries, re-formed monthly.
- ``backtest``: daily accounting with costs, borrow fees and an execution lag.
- ``report``: runs the strategies and writes ``reports/backtest_*.md``.

Research reads sessions through ``panel.SEALED_END`` (2023-12-31) only; 2024 onwards is the
holdout, opened only with ``VEYRA_HOLDOUT=open`` on its own data root (``research.ph``).
"""

import os

# Settings of the allocator inside polars, read when polars loads (worker processes inherit
# them): memory is committed as it is filled and given back when freed. By default a process
# kept 1 GB or more after one large table was read, and more after each further one.
for _k, _v in (("MIMALLOC_PURGE_DELAY", "0"), ("MIMALLOC_PAGE_COMMIT_ON_DEMAND", "1")):
    os.environ.setdefault(_k, _v)
