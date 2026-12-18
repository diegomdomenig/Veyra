# r2_ps3_rev_open_to_open__v2o_top

__v2o within the more liquid half (63-session dollar volume through t-1): mostly names with a tick VWAP.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.84 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.34 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 12.8% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.25% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.71 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.89 | 0.37 |
| residual Sharpe after momentum and reversal | 0.84 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.75 |
| rank IC x 100 | 0.29 | 0.30 |
| IC t-stat | 3.40 | 2.50 |
| P&L t-stat, gross, unsmoothed | 2.77 | 1.36 |
| Sharpe, gross, best-net half-life | 0.10 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.07 | **0.84** | -0.11 | 0.55 | 0.50 |
| unsmoothed (h0) | 0.89 | 0.70 | -0.02 | 0.22 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.21 | -0.07 | -0.10 | 0.07 | 0.12 | -0.73 | -0.24 | -0.40 | -0.22 | 0.37 | 0.39 | 0.31 | 0.29 | -0.27 | 0.72 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.68 | 0.89 | -15.02% | 17.14% | 136.0% |
| 2 | -2.34 | 1.07 | -7.00% | 9.95% | 79.0% |
| 5 | -1.22 | 0.98 | -3.76% | 6.52% | 51.7% |
| 10 | -0.74 | 0.75 | -2.38% | 4.51% | 35.8% |
| 20 | -0.53 | 0.43 | -1.81% | 3.05% | 24.2% |
| 40 | -0.41 | 0.20 | -1.53% | 2.03% | 16.1% |
| 60 | -0.39 | 0.10 | -1.50% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.10 | 0.09 | 0.02 | 0.07 | 0.06 | -0.13 | -0.00 | -0.09 | -0.02 | 0.03 | -0.07 | 0.09 | -0.01 | -0.16 | -0.13 | -0.18 | 0.04 | -0.01 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.23 | -4.57 | 0.55 | -9.67 | 1.64 | 0.82 |
| 2013 | 0.70 | 2.36 | -4.13 | 2.71 | -9.61 | -0.17 | -0.93 |
| 2014 | 0.40 | 0.30 | -4.25 | 0.41 | -8.22 | 0.17 | -0.59 |
| 2015 | 0.64 | 1.38 | -2.76 | 1.88 | -5.78 | -1.07 | -1.46 |
| 2016 | 0.15 | 1.90 | -2.46 | 1.19 | -6.47 | 1.83 | 1.20 |
| 2017 | 0.55 | 0.25 | -4.99 | 1.13 | -9.48 | -0.63 | -1.24 |
| 2018 | 0.11 | 0.61 | -4.70 | 0.35 | -9.57 | 0.30 | -0.33 |
| 2019 | -0.32 | -0.66 | -5.20 | -1.31 | -9.48 | 1.31 | 0.72 |
| 2020 | 0.46 | 2.52 | 0.83 | 1.62 | -1.91 | -0.52 | -0.81 |
| 2021 | -0.02 | 0.48 | -2.03 | 0.88 | -3.56 | -0.11 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.07

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.30% against 3.20%).
- Against the market: long side 1.36% a year (Sharpe 0.61), short side 1.84% (Sharpe 0.79; positive = its names lagged the market); long share 43%. Raw: long 9.24%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.13 | 0.00 |
| mid | 41% | 1.32% | 1.01 | 0.34 |
| high | 59% | 1.87% | 0.84 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.063% | -2.0% | 1007 |
| NVAX@2004-01-02 | NVAX | 0.061% | 1.9% | 906 |
| CRZO@2004-01-02 |  | 0.060% | 1.9% | 2013 |
| IPOA@2017-09-29 | SPCE | -0.057% | -1.8% | 518 |
| GME@2004-01-02 | GME | -0.050% | -1.6% | 2283 |
| MUR@2004-01-02 | MUR | 0.049% | 1.5% | 2517 |
| WEN@2004-01-02 | WEN | 0.048% | 1.5% | 2285 |
| MELI@2007-08-10 | MELI | -0.047% | -1.5% | 2517 |
| TDSC@2004-01-02 | DDD | -0.044% | -1.4% | 2266 |
| SKX@2004-01-02 | SKX | -0.043% | -1.3% | 2365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00589 | 95.2% | -0.5608% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00346 | 103.9% | -0.3593% | -1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00375 | -84.5% | 0.3170% | 1.0% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00126 | 199.7% | -0.2514% | -0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00262 | 92.7% | -0.2432% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00276 | 85.8% | -0.2368% | -0.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00346 | 61.9% | -0.2142% | -0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00323 | 65.5% | -0.2116% | -0.7% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00364 | -57.8% | 0.2105% | 0.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00396 | -52.4% | -0.2074% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.38% against 2.36%).
- Against the market: long side 0.65% a year (Sharpe 0.30), short side 1.71% (Sharpe 0.77; positive = its names lagged the market); long share 28%. Raw: long 8.53%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 37% | 0.89% | 0.73 | 0.34 |
| high | 63% | 1.48% | 0.75 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.054% | -2.3% | 559 |
| MRO@2004-01-02 | MRO | 0.049% | 2.1% | 2452 |
| GME@2004-01-02 | GME | 0.049% | 2.1% | 2249 |
| NUS@2004-01-02 | NUS | -0.043% | -1.8% | 1744 |
| BLUE@2013-06-19 | BLUE | 0.042% | 1.8% | 1628 |
| NVAX@2004-01-02 | NVAX | 0.042% | 1.8% | 904 |
| TEAM@2015-12-10 | TEAM | 0.041% | 1.7% | 1055 |
| SKX@2004-01-02 | SKX | -0.041% | -1.7% | 1929 |
| SGEN@2004-01-02 | SGEN | -0.040% | -1.7% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.038% | 1.6% | 319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00487 | 95.2% | -0.4635% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00299 | 103.9% | -0.3103% | -1.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00420 | 57.0% | 0.2390% | 1.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00288 | 71.9% | -0.2073% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00227 | 85.8% | -0.1944% | -0.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00345 | -55.0% | 0.1898% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00168 | 112.2% | 0.1884% | 0.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00299 | 61.9% | -0.1849% | -0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00275 | 66.3% | 0.1824% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00169 | 108.0% | 0.1824% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.24 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **7,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
