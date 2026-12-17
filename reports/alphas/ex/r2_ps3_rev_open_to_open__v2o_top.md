# r2_ps3_rev_open_to_open__v2o_top

__v2o within the more liquid half (63-session dollar volume through t-1): mostly names with a tick VWAP.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.84 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 16% / 0% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.36 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 12.8% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.26% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.70 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.89 | 0.37 |
| residual Sharpe after momentum and reversal | 0.84 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.74 |
| rank IC x 100 | 0.29 | 0.30 |
| IC t-stat | 3.46 | 2.45 |
| P&L t-stat, gross, unsmoothed | 2.77 | 1.33 |
| Sharpe, gross, best-net half-life | 0.10 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.84** | -0.11 | 0.55 | 0.50 |
| unsmoothed (h0) | 0.89 | 0.70 | -0.02 | 0.22 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.22 | -0.06 | -0.09 | 0.06 | 0.10 | -0.74 | -0.25 | -0.41 | -0.21 | 0.30 | 0.37 | 0.31 | 0.17 | -0.29 | 0.72 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.68 | 0.89 | -15.03% | 17.13% | 136.0% |
| 2 | -2.36 | 1.05 | -7.05% | 9.94% | 78.9% |
| 5 | -1.24 | 0.97 | -3.79% | 6.51% | 51.7% |
| 10 | -0.76 | 0.74 | -2.42% | 4.51% | 35.8% |
| 20 | -0.53 | 0.43 | -1.83% | 3.05% | 24.2% |
| 40 | -0.41 | 0.20 | -1.53% | 2.03% | 16.1% |
| 60 | -0.39 | 0.10 | -1.47% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.09 | 0.10 | 0.01 | 0.06 | 0.06 | -0.12 | -0.00 | -0.09 | -0.01 | 0.03 | -0.08 | 0.11 | -0.02 | -0.17 | -0.11 | -0.18 | 0.03 | -0.02 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.32 | -4.49 | 0.56 | -9.53 | 1.68 | 0.85 |
| 2013 | 0.66 | 2.21 | -4.28 | 2.63 | -9.68 | -0.15 | -0.92 |
| 2014 | 0.40 | 0.35 | -4.20 | 0.46 | -8.18 | 0.23 | -0.51 |
| 2015 | 0.66 | 1.41 | -2.71 | 1.92 | -5.74 | -1.04 | -1.44 |
| 2016 | 0.16 | 1.88 | -2.48 | 1.12 | -6.55 | 1.92 | 1.28 |
| 2017 | 0.56 | 0.33 | -4.97 | 1.22 | -9.47 | -0.58 | -1.19 |
| 2018 | 0.13 | 0.59 | -4.68 | 0.39 | -9.50 | 0.32 | -0.32 |
| 2019 | -0.34 | -0.74 | -5.25 | -1.26 | -9.36 | 1.32 | 0.74 |
| 2020 | 0.43 | 2.43 | 0.73 | 1.52 | -2.01 | -0.64 | -0.93 |
| 2021 | -0.01 | 0.52 | -1.99 | 0.91 | -3.52 | -0.08 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 56% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 3.26% against 3.15%).
- Against the market: long side 1.41% a year (Sharpe 0.65), short side 1.74% (Sharpe 0.75; positive = its names lagged the market); long share 45%. Raw: long 9.25%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.33 | 0.00 |
| mid | 41% | 1.29% | 0.98 | 0.34 |
| high | 59% | 1.87% | 0.84 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.063% | -2.0% | 1007 |
| NVAX@2004-01-02 | NVAX | 0.062% | 2.0% | 905 |
| CRZO@2004-01-02 |  | 0.060% | 1.9% | 2013 |
| IPOA@2017-09-29 | SPCE | -0.056% | -1.8% | 517 |
| MUR@2004-01-02 | MUR | 0.048% | 1.5% | 2517 |
| WEN@2004-01-02 | WEN | 0.048% | 1.5% | 2285 |
| GME@2004-01-02 | GME | -0.048% | -1.5% | 2283 |
| MELI@2007-08-10 | MELI | -0.046% | -1.5% | 2517 |
| PENN@2004-01-02 | PENN | 0.044% | 1.4% | 2517 |
| TDSC@2004-01-02 | DDD | -0.043% | -1.4% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00595 | 95.2% | -0.5668% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00348 | 103.9% | -0.3620% | -1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00358 | -84.5% | 0.3029% | 1.0% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00126 | 199.7% | -0.2526% | -0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00259 | 92.7% | -0.2401% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00276 | 85.8% | -0.2368% | -0.8% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00366 | -57.8% | 0.2114% | 0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00313 | 65.5% | -0.2051% | -0.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00391 | -52.4% | -0.2045% | -0.7% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.00605 | 32.4% | 0.1958% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.39% against 2.35%).
- Against the market: long side 0.69% a year (Sharpe 0.33), short side 1.66% (Sharpe 0.76; positive = its names lagged the market); long share 29%. Raw: long 8.54%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 36% | 0.84% | 0.69 | 0.34 |
| high | 64% | 1.52% | 0.76 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.054% | -2.3% | 554 |
| GME@2004-01-02 | GME | 0.050% | 2.1% | 2248 |
| MRO@2004-01-02 | MRO | 0.047% | 2.0% | 2452 |
| NUS@2004-01-02 | NUS | -0.044% | -1.9% | 1740 |
| BLUE@2013-06-19 | BLUE | 0.042% | 1.8% | 1628 |
| TEAM@2015-12-10 | TEAM | 0.041% | 1.7% | 1055 |
| SGEN@2004-01-02 | SGEN | -0.040% | -1.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.040% | 1.7% | 902 |
| SKX@2004-01-02 | SKX | -0.039% | -1.7% | 1926 |
| IRBT@2005-11-09 | IRBT | 0.038% | 1.6% | 1309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00488 | 95.2% | -0.4645% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00299 | 103.9% | -0.3111% | -1.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00433 | 57.0% | 0.2466% | 1.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00287 | 71.9% | -0.2064% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00223 | 85.8% | -0.1917% | -0.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00346 | -55.0% | 0.1900% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00168 | 112.2% | 0.1883% | 0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00278 | 66.3% | 0.1846% | 0.8% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00407 | -44.3% | 0.1804% | 0.8% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.00415 | 42.9% | -0.1782% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.22 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **1,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
