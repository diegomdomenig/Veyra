# r2_ps11_voltime_rev__z5_top

-Z_5 to t-1 within the more liquid half (control for __top).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.44 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 15% / 1% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 17.7% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 1.47% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.62 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.62 |
| residual Sharpe after momentum and reversal | 0.44 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.64 |
| rank IC x 100 | 0.14 | 0.24 |
| IC t-stat | 1.28 | 1.66 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.68 |
| Sharpe, gross, best-net half-life | 0.74 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | -0.01 |
| best-net half-life | 10 | 20 |
| style R² | 0.50 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.44** | -0.04 | 0.86 | 0.75 |
| unsmoothed (h0) | 0.80 | 0.26 | 0.01 | 0.92 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.01 | -0.10 | 0.06 | 0.20 | -0.30 | -0.56 | -0.09 | -0.26 | 0.14 | 0.26 | 0.20 | 0.08 | -0.06 | 0.50 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.80 | -4.85% | 7.52% | 59.7% |
| 2 | -0.34 | 0.85 | -1.27% | 4.19% | 33.3% |
| 5 | -0.01 | 0.84 | -0.05% | 2.99% | 23.7% |
| 10 | 0.11 | 0.74 | 0.45% | 2.22% | 17.7% |
| 20 | 0.06 | 0.52 | 0.27% | 1.63% | 12.9% |
| 40 | -0.07 | 0.25 | -0.33% | 1.19% | 9.5% |
| 60 | -0.17 | 0.10 | -0.79% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.17 | 0.13 | 0.15 | 0.12 | -0.01 | 0.01 | 0.02 | -0.00 | 0.02 | -0.02 | -0.04 | -0.06 | -0.08 | -0.02 | 0.04 | 0.02 | -0.04 | -0.06 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.82 | -0.40 | 1.66 | -2.73 | 2.28 | 1.30 |
| 2013 | 0.59 | 2.18 | -0.35 | 2.53 | -2.39 | 1.21 | 0.12 |
| 2014 | 0.02 | 0.13 | -1.51 | -0.54 | -3.84 | -0.73 | -1.50 |
| 2015 | -0.17 | -0.33 | -1.83 | 0.02 | -2.91 | -1.00 | -1.70 |
| 2016 | -0.03 | 0.64 | -1.09 | 0.44 | -2.45 | 1.69 | 0.79 |
| 2017 | 0.33 | 1.79 | -0.40 | 1.67 | -2.19 | 1.25 | 0.14 |
| 2018 | 0.07 | 0.78 | -1.12 | 0.56 | -2.86 | 0.08 | -0.82 |
| 2019 | -0.33 | 0.62 | -0.92 | -0.33 | -3.15 | 2.00 | 1.14 |
| 2020 | 0.43 | 1.35 | 0.78 | 1.84 | 0.84 | 0.80 | 0.49 |
| 2021 | 0.32 | 1.00 | 0.15 | 0.75 | -0.80 | 1.28 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 55% of the gross P&L (15% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.21% against 3.18%).
- Against the market: long side 1.63% a year (Sharpe 0.64), short side 1.54% (Sharpe 0.62; positive = its names lagged the market); long share 51%. Raw: long 9.48%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.44 | 0.00 |
| mid | 39% | 1.24% | 0.89 | 0.34 |
| high | 61% | 1.92% | 0.69 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.083% | -2.6% | 2283 |
| TDSC@2004-01-02 | DDD | -0.050% | -1.6% | 2433 |
| IPOA@2017-09-29 | SPCE | -0.048% | -1.5% | 517 |
| PLNT@2015-08-06 | PLNT | 0.044% | 1.4% | 1157 |
| PCG@2004-01-02 | PCG | 0.044% | 1.4% | 2517 |
| NBL@2004-01-02 |  | 0.041% | 1.3% | 2224 |
| LBTYK@2005-09-07 | LBTYK | 0.040% | 1.3% | 1822 |
| HOC@2004-01-02 | HFC | -0.039% | -1.2% | 2517 |
| MOH@2004-01-02 | MOH | 0.039% | 1.2% | 2475 |
| SPN@2004-01-02 | SPN | 0.038% | 1.2% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00291 | 134.8% | -0.3928% | -1.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00324 | 87.0% | 0.2816% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00284 | 92.7% | -0.2635% | -0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00352 | 74.6% | 0.2625% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00268 | 95.2% | -0.2553% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00182 | 140.1% | 0.2544% | 0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00272 | -84.5% | 0.2299% | 0.7% | yes |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00375 | -60.0% | 0.2251% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00111 | 199.7% | -0.2214% | -0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00324 | 67.9% | -0.2198% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.98% against 2.92%).
- Against the market: long side 1.48% a year (Sharpe 0.59), short side 1.44% (Sharpe 0.59; positive = its names lagged the market); long share 51%. Raw: long 9.33%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 38% | 1.10% | 0.79 | 0.34 |
| high | 62% | 1.82% | 0.69 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.130% | -4.5% | 2248 |
| AVII@2004-01-02 | SRPT | -0.053% | -1.8% | 2220 |
| CLVS@2011-11-16 | CLVS | 0.047% | 1.6% | 1613 |
| CLF@2004-01-02 | CLF | -0.043% | -1.5% | 2219 |
| PLNT@2015-08-06 | PLNT | 0.041% | 1.4% | 1101 |
| TDSC@2004-01-02 | DDD | -0.040% | -1.4% | 1795 |
| DB@2004-01-02 | DB | -0.040% | -1.4% | 2430 |
| SCTY@2012-12-13 |  | -0.039% | -1.3% | 750 |
| BMRN@2004-01-02 | BMRN | 0.039% | 1.3% | 2515 |
| CRZO@2004-01-02 |  | 0.038% | 1.3% | 2000 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00227 | 134.8% | -0.3064% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00321 | 95.2% | -0.3058% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00131 | 199.7% | -0.2607% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00177 | 140.1% | 0.2479% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00266 | 92.7% | -0.2467% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00275 | -84.5% | 0.2327% | 0.8% | yes |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00382 | -52.4% | -0.1998% | -0.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00305 | -60.0% | 0.1828% | 0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00183 | 97.6% | 0.1788% | 0.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00223 | 77.5% | 0.1731% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.12 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **4,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
