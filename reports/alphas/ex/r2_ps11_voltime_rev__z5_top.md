# r2_ps11_voltime_rev__z5_top

-Z_5 to t-1 within the more liquid half (control for __top).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.42 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 17.6% |
| cost-model cost a year | 3.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 1.58% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.64 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.64 |
| residual Sharpe after momentum and reversal | 0.42 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.65 |
| rank IC x 100 | 0.15 | 0.25 |
| IC t-stat | 1.33 | 1.68 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.71 |
| Sharpe, gross, best-net half-life | 0.77 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.00 |
| best-net half-life | 10 | 20 |
| style R² | 0.51 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.42** | -0.04 | 0.87 | 0.75 |
| unsmoothed (h0) | 0.81 | 0.20 | 0.01 | 0.92 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | 0.00 | -0.10 | 0.08 | 0.23 | -0.29 | -0.55 | -0.07 | -0.27 | 0.17 | 0.27 | 0.20 | 0.19 | -0.05 | 0.51 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.81 | -4.82% | 7.52% | 59.7% |
| 2 | -0.32 | 0.87 | -1.19% | 4.19% | 33.3% |
| 5 | 0.01 | 0.86 | 0.05% | 2.99% | 23.7% |
| 10 | 0.14 | 0.77 | 0.55% | 2.22% | 17.6% |
| 20 | 0.08 | 0.54 | 0.35% | 1.63% | 12.9% |
| 40 | -0.06 | 0.26 | -0.27% | 1.19% | 9.5% |
| 60 | -0.16 | 0.11 | -0.76% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.13 | 0.15 | 0.13 | 0.00 | 0.01 | 0.03 | 0.00 | 0.01 | -0.03 | -0.04 | -0.06 | -0.07 | -0.01 | 0.03 | 0.02 | -0.04 | -0.06 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.80 | -0.41 | 1.61 | -2.78 | 2.26 | 1.29 |
| 2013 | 0.62 | 2.36 | -0.16 | 2.80 | -2.12 | 1.27 | 0.18 |
| 2014 | -0.01 | 0.09 | -1.56 | -0.57 | -3.89 | -0.74 | -1.52 |
| 2015 | -0.13 | -0.30 | -1.81 | 0.04 | -2.90 | -0.97 | -1.67 |
| 2016 | -0.02 | 0.60 | -1.13 | 0.38 | -2.49 | 1.66 | 0.76 |
| 2017 | 0.33 | 1.81 | -0.37 | 1.70 | -2.15 | 1.23 | 0.14 |
| 2018 | 0.07 | 0.86 | -1.03 | 0.66 | -2.75 | 0.18 | -0.72 |
| 2019 | -0.34 | 0.66 | -0.88 | -0.35 | -3.19 | 2.02 | 1.16 |
| 2020 | 0.41 | 1.37 | 0.80 | 1.83 | 0.84 | 0.85 | 0.54 |
| 2021 | 0.33 | 0.99 | 0.14 | 0.73 | -0.83 | 1.29 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.30% against 3.25%).
- Against the market: long side 1.61% a year (Sharpe 0.62), short side 1.64% (Sharpe 0.65; positive = its names lagged the market); long share 49%. Raw: long 9.48%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.27 | 0.00 |
| mid | 40% | 1.31% | 0.94 | 0.34 |
| high | 60% | 1.94% | 0.70 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -2.5% | 2283 |
| TDSC@2004-01-02 | DDD | -0.050% | -1.5% | 2270 |
| IPOA@2017-09-29 | SPCE | -0.048% | -1.5% | 518 |
| PLNT@2015-08-06 | PLNT | 0.044% | 1.4% | 1158 |
| PCG@2004-01-02 | PCG | 0.044% | 1.4% | 2517 |
| NBL@2004-01-02 |  | 0.042% | 1.3% | 2224 |
| MOH@2004-01-02 | MOH | 0.040% | 1.2% | 2475 |
| LBTYK@2005-09-07 | LBTYK | 0.040% | 1.2% | 1822 |
| HOC@2004-01-02 | HFC | -0.038% | -1.2% | 2517 |
| SPN@2004-01-02 | SPN | 0.038% | 1.2% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00293 | 134.8% | -0.3955% | -1.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00319 | 87.0% | 0.2779% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00287 | 92.7% | -0.2661% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00187 | 140.1% | 0.2621% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00349 | 74.6% | 0.2600% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00260 | 95.2% | -0.2472% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00275 | -84.5% | 0.2327% | 0.7% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2260% | -0.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00377 | -60.0% | 0.2260% | 0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00326 | 67.9% | -0.2214% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.01% against 2.95%).
- Against the market: long side 1.46% a year (Sharpe 0.57), short side 1.50% (Sharpe 0.61; positive = its names lagged the market); long share 49%. Raw: long 9.33%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 38% | 1.13% | 0.81 | 0.34 |
| high | 62% | 1.82% | 0.69 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.131% | -4.5% | 2249 |
| AVII@2004-01-02 | SRPT | -0.052% | -1.8% | 2224 |
| CLVS@2011-11-16 | CLVS | 0.045% | 1.5% | 1619 |
| CLF@2004-01-02 | CLF | -0.043% | -1.4% | 2219 |
| PLNT@2015-08-06 | PLNT | 0.041% | 1.4% | 1105 |
| DB@2004-01-02 | DB | -0.040% | -1.4% | 2435 |
| TDSC@2004-01-02 | DDD | -0.039% | -1.3% | 1798 |
| SCTY@2012-12-13 |  | -0.039% | -1.3% | 750 |
| BMRN@2004-01-02 | BMRN | 0.038% | 1.3% | 2515 |
| CRZO@2004-01-02 |  | 0.037% | 1.3% | 2008 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00228 | 134.8% | -0.3080% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00316 | 95.2% | -0.3012% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00133 | 199.7% | -0.2654% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00180 | 140.1% | 0.2524% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00268 | 92.7% | -0.2486% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00278 | -84.5% | 0.2354% | 0.8% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00189 | 108.0% | -0.2041% | -0.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00379 | -52.4% | -0.1985% | -0.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00305 | -60.0% | 0.1828% | 0.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00227 | 77.5% | 0.1757% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.14 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **10,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
