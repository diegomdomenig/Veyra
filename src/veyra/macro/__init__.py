"""Point-in-time macro and market-regime data.

- ``series``: the curated FRED series list (themes, known-date kind, caveats).
- ``fred``: every ALFRED vintage of those series -> ``data/clean/macro/vintages.parquet``.
- ``known``: the known-date rules (first session whose 15:30 decision can use a value).
- ``calendar``: release dates/times and FOMC meetings -> ``releases.parquet``, ``fomc.parquet``.
- ``cboe``: Cboe volatility index histories -> ``cboe.parquet``.
- ``surveys``: Philadelphia Fed SPF, NY Fed SCE, Atlanta Fed GDPNow -> ``surveys.parquet``.
- ``margin``: FINRA margin statistics (margin debt, free credits) -> ``finra_margin.parquet``,
  in the vintages layout (``asof(..., vintages=margin.load())``).
- ``asof``: what alphas call: the value of a series as known at each decision date.
"""
