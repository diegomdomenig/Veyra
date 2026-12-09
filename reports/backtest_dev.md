# Phase 4 backtest: development period

Generated 2026-12-09 22:12 UTC from commit 4a94d18. Sessions 2005-01-03 to 2021-12-31.

Data after 2021-12-31 was not loaded. The holdout (2022-01-03 on) is run once, with the headline strategies fixed, by `veyra backtest --holdout`.

**Setup.** Universe: the point-in-time top 1000 US common stocks, one line per company. Signals use data up to each close and trade **at that same close** (market-on-close orders computed just before the close; optimistic, see the next-close column). Costs: 5 bps per side on traded value, plus 50 bps a year on the short book. Returns are on capital equal to gross exposure 1 (half long, half short when fully invested); no leverage, no cash interest.

## Results

| config | strategy | Sharpe | Sharpe, next close | net return | vol | max DD | gross return | costs | daily turnover | names long | beta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `pca` | PCA residuals, dollar-neutral (headline) | -0.43 | -0.75 | -1.2% | 2.9% | -22.9% | 2.3% | 3.5% | 26% | 187 | 0.03 |
| `pca_market` | PCA, market-factor hedge | -0.52 | -0.84 | -1.4% | 2.7% | -24.8% | 2.0% | 3.4% | 25% | 272 | 0.03 |
| `pca_factors` | PCA, all-factor hedge (paper) | -1.13 | -1.46 | -2.7% | 2.4% | -37.2% | 1.9% | 4.6% | 34% | 462 | 0.03 |
| `pca_s1.0` | PCA, open at |s| > 1.0 | -0.66 | -1.00 | -1.7% | 2.6% | -27.5% | 2.1% | 3.8% | 28% | 233 | 0.02 |
| `pca_s1.5` | PCA, open at |s| > 1.5 | -0.15 | -0.59 | -0.5% | 3.3% | -16.4% | 2.9% | 3.4% | 25% | 140 | 0.03 |
| `pca_k5` | PCA, 5 factors | -0.00 | -0.31 | -0.0% | 3.8% | -23.2% | 3.3% | 3.3% | 24% | 189 | 0.05 |
| `pairs` | Pairs within 2-digit SIC (headline) | -0.12 | -0.52 | -0.5% | 3.9% | -24.7% | 2.5% | 3.0% | 22% | 25 | 0.04 |
| `pairs_z1.5` | Pairs, open at |z| > 1.5 | -0.06 | -0.48 | -0.2% | 3.7% | -23.5% | 3.0% | 3.2% | 23% | 36 | 0.03 |
| `pairs_z2.5` | Pairs, open at |z| > 2.5 | -0.15 | -0.42 | -0.6% | 4.0% | -27.2% | 1.9% | 2.5% | 18% | 16 | 0.04 |
| `blend` | 50/50 PCA + pairs | -0.32 |  | -0.8% | 2.7% | -21.2% |  |  |  |  | 0.03 |

Annualized. *Gross return* is before costs and borrow; *costs* is both. *Daily turnover* is traded value over capital (100% = the whole book once). *Beta* is to the equal-weighted universe. *Sharpe, next close* trades the same signals one session later.

Correlation of the two headline strategies: 0.20.

## Costs

| config | 0 bps | 2 bps | 5 bps | 10 bps | 20 bps |
|---|---|---|---|---|---|
| `pca` | 0.71 (2.0%) | 0.26 (0.7%) | -0.43 (-1.2%) | -1.56 (-4.5%) | -3.85 (-11.0%) |
| `pca_market` | 0.66 (1.8%) | 0.19 (0.5%) | -0.52 (-1.4%) | -1.70 (-4.6%) | -4.07 (-11.0%) |
| `pca_factors` | 0.70 (1.7%) | -0.03 (-0.1%) | -1.13 (-2.7%) | -2.97 (-7.0%) | -6.62 (-15.6%) |
| `pca_s1.0` | 0.73 (1.9%) | 0.18 (0.5%) | -0.66 (-1.7%) | -2.05 (-5.2%) | -4.83 (-12.3%) |
| `pca_s1.5` | 0.79 (2.6%) | 0.42 (1.4%) | -0.15 (-0.5%) | -1.09 (-3.6%) | -2.97 (-9.9%) |
| `pca_k5` | 0.80 (3.0%) | 0.48 (1.8%) | -0.00 (-0.0%) | -0.81 (-3.1%) | -2.42 (-9.2%) |
| `pairs` | 0.58 (2.3%) | 0.30 (1.2%) | -0.12 (-0.5%) | -0.82 (-3.2%) | -2.20 (-8.8%) |
| `pairs_z1.5` | 0.73 (2.7%) | 0.42 (1.5%) | -0.06 (-0.2%) | -0.85 (-3.1%) | -2.39 (-9.0%) |
| `pairs_z2.5` | 0.43 (1.7%) | 0.20 (0.8%) | -0.15 (-0.6%) | -0.74 (-2.9%) | -1.89 (-7.6%) |

Sharpe (net annual return) at each cost per side, borrow included.

## By year

| year | `pca` | `pairs` | `blend` |
|---|---|---|---|
| 2005 | -3.5% | -5.1% | -4.3% |
| 2006 | -4.7% | -1.5% | -3.1% |
| 2007 | 0.2% | -3.5% | -1.7% |
| 2008 | 1.3% | 5.5% | 3.5% |
| 2009 | -0.7% | 14.5% | 6.7% |
| 2010 | -0.4% | -1.3% | -0.8% |
| 2011 | -2.5% | -5.1% | -3.8% |
| 2012 | 0.8% | -2.1% | -0.6% |
| 2013 | -1.5% | 0.5% | -0.5% |
| 2014 | -1.6% | -1.4% | -1.5% |
| 2015 | -2.9% | 2.2% | -0.4% |
| 2016 | 1.6% | -1.6% | -0.0% |
| 2017 | -3.4% | -0.9% | -2.2% |
| 2018 | -0.2% | -6.9% | -3.5% |
| 2019 | -1.3% | -2.5% | -1.9% |
| 2020 | 1.9% | 5.7% | 3.8% |
| 2021 | -3.9% | -4.1% | -4.0% |

Net return per calendar year.

## Capacity and data checks

| config | median trade / volume | 95th pct | trades > 5% of volume | P&L from suspect bars | names scored / pairs formed |
|---|---|---|---|---|---|
| `pca` | 0.02% | 0.80% | 0.1% | -0.18% | 977 |
| `pca_market` | 0.00% | 0.24% | 0.0% | -0.17% | 977 |
| `pca_factors` | 0.02% | 0.31% | 0.0% | -0.09% | 977 |
| `pca_s1.0` | 0.01% | 0.70% | 0.0% | -0.16% | 977 |
| `pca_s1.5` | 0.02% | 1.01% | 0.1% | -0.21% | 977 |
| `pca_k5` | 0.02% | 0.73% | 0.0% | -0.15% | 979 |
| `pairs` | 0.10% | 3.31% | 2.8% | 0.00% | 98 |
| `pairs_z1.5` | 0.08% | 2.49% | 1.8% | 0.05% | 98 |
| `pairs_z2.5` | 0.09% | 4.56% | 4.5% | 0.00% | 98 |

Trades are sized for $100M of capital and compared with that day's dollar volume. *P&L from suspect bars* is the annual return earned on `ret_suspect` bars (unexplained moves beyond 5x), which may be data errors.

## Parameters

- `pca`: window=252, n_factors=15, resid_window=60, min_obs=200, kappa_min=8.4, s_open=1.25, s_close_long=0.5, s_close_short=0.75, hedge=dollar, min_names=50
- `pca_market`: window=252, n_factors=15, resid_window=60, min_obs=200, kappa_min=8.4, s_open=1.25, s_close_long=0.5, s_close_short=0.75, hedge=market, min_names=50
- `pca_factors`: window=252, n_factors=15, resid_window=60, min_obs=200, kappa_min=8.4, s_open=1.25, s_close_long=0.5, s_close_short=0.75, hedge=factors, min_names=50
- `pca_s1.0`: window=252, n_factors=15, resid_window=60, min_obs=200, kappa_min=8.4, s_open=1.0, s_close_long=0.5, s_close_short=0.75, hedge=dollar, min_names=50
- `pca_s1.5`: window=252, n_factors=15, resid_window=60, min_obs=200, kappa_min=8.4, s_open=1.5, s_close_long=0.5, s_close_short=0.75, hedge=dollar, min_names=50
- `pca_k5`: window=252, n_factors=5, resid_window=60, min_obs=200, kappa_min=8.4, s_open=1.25, s_close_long=0.5, s_close_short=0.75, hedge=dollar, min_names=50
- `pairs`: window=252, min_corr=0.5, adf_max=-3.34, half_life=(3.0, 40.0), beta_range=(0.2, 5.0), n_pairs=100, max_per_stock=2, z_open=2.0, z_close=0.5, z_stop=4.0, min_pairs=20, min_obs=240
- `pairs_z1.5`: window=252, min_corr=0.5, adf_max=-3.34, half_life=(3.0, 40.0), beta_range=(0.2, 5.0), n_pairs=100, max_per_stock=2, z_open=1.5, z_close=0.5, z_stop=4.0, min_pairs=20, min_obs=240
- `pairs_z2.5`: window=252, min_corr=0.5, adf_max=-3.34, half_life=(3.0, 40.0), beta_range=(0.2, 5.0), n_pairs=100, max_per_stock=2, z_open=2.5, z_close=0.5, z_stop=4.0, min_pairs=20, min_obs=240

## Caveats

- Same-close execution assumes the signal can be computed and traded in the closing auction; the next-close Sharpe shows how much depends on that.
- No delisting returns: a stock that stops trading earns nothing after its last bar.
- Costs are a flat rate per side; spreads and impact are larger in small, volatile names and in crises. Borrow is a flat fee; hard-to-borrow names are not modelled.
- Security identity and some bad-print repairs in the clean layer used hindsight (see the README); the universe and the signals do not.
