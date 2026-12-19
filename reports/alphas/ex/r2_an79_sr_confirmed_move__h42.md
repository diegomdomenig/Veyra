# r2_an79_sr_confirmed_move__h42

As main, DECAY over 42 sessions.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.43 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.67 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 18% / -6% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.29% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.64 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.19 |
| residual Sharpe after momentum and reversal | 0.43 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.71 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 3.08 | 3.49 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.62 |
| Sharpe, gross, best-net half-life | 0.62 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.36 |
| best-net half-life | 20 | 60 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.62 | **0.43** | 0.14 | 0.06 | 0.12 |
| unsmoothed (h0) | 0.33 | -0.02 | 0.18 | 0.18 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.06 | 0.10 | -0.04 | -0.00 | 0.04 | 0.33 | -0.13 | 0.20 | 0.01 | -0.16 | -0.10 | -0.05 | -0.06 | 0.18 | 0.15 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.33 | -1.18% | 1.74% | 13.8% |
| 2 | -0.28 | 0.35 | -0.65% | 1.20% | 9.5% |
| 5 | -0.09 | 0.46 | -0.20% | 0.95% | 7.6% |
| 10 | 0.07 | 0.56 | 0.14% | 0.76% | 6.0% |
| 20 | 0.19 | 0.62 | 0.37% | 0.59% | 4.6% |
| 40 | 0.18 | 0.56 | 0.34% | 0.46% | 3.6% |
| 60 | 0.15 | 0.50 | 0.27% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.18 | 0.17 | 0.18 | 0.18 | 0.17 | 0.18 | 0.18 | 0.17 | 0.16 | 0.15 | 0.17 | 0.19 | 0.17 | 0.16 | 0.17 | 0.16 | 0.15 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.22 | 0.79 | 0.57 | -0.41 | 1.22 | 0.79 |
| 2013 | 0.42 | 1.68 | 1.03 | 0.81 | -0.39 | 1.68 | 1.03 |
| 2014 | 0.21 | 0.14 | -0.32 | 0.14 | -0.78 | 0.14 | -0.32 |
| 2015 | -0.18 | 0.82 | 0.36 | -0.48 | -1.38 | 0.82 | 0.36 |
| 2016 | 0.37 | 0.02 | -0.40 | 0.19 | -0.62 | 0.02 | -0.40 |
| 2017 | 0.28 | 0.25 | -0.25 | 0.74 | -0.26 | 0.25 | -0.25 |
| 2018 | 0.12 | 2.20 | 1.73 | 0.76 | -0.31 | 2.20 | 1.73 |
| 2019 | -0.14 | -1.15 | -1.56 | -0.79 | -1.66 | -1.15 | -1.56 |
| 2020 | 0.08 | 0.78 | 0.39 | 0.29 | -0.24 | 0.78 | 0.39 |
| 2021 | 0.50 | 0.76 | 0.43 | 1.30 | 0.58 | 0.76 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.62

- Top 1% of name-days: -25% of the gross P&L (18% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.27% against 1.20%).
- Against the market: long side 0.91% a year (Sharpe 0.49), short side 0.29% (Sharpe 0.19; positive = its names lagged the market); long share 76%. Raw: long 8.78%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.18% | 0.23 | 0.14 |
| mid | 33% | 0.39% | 0.36 | 0.33 |
| high | 52% | 0.63% | 0.45 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.090% | 7.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.073% | -6.1% | 2323 |
| SOLR@2008-07-24 |  | 0.069% | 5.7% | 438 |
| CWEI@2004-01-02 |  | -0.064% | -5.3% | 1194 |
| MNTA@2004-06-22 |  | 0.054% | 4.5% | 2224 |
| URBN@2004-01-02 | URBN | -0.053% | -4.4% | 2517 |
| SFIX@2017-11-17 | SFIX | -0.053% | -4.4% | 767 |
| X@2004-01-02 | X | -0.051% | -4.2% | 2517 |
| FB@2012-05-18 | FB | 0.050% | 4.2% | 2122 |
| ESPR@2013-06-26 | ESPR | -0.046% | -3.8% | 1650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00479 | 74.1% | -0.3555% | -3.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00428 | 69.2% | 0.2958% | 2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00241 | 114.4% | -0.2762% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00281 | -92.8% | 0.2607% | 2.2% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00330 | 74.6% | -0.2461% | -2.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00472 | 50.0% | -0.2360% | -2.0% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.00451 | 50.7% | 0.2287% | 1.9% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00511 | 43.2% | -0.2206% | -1.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00447 | 48.1% | 0.2152% | 1.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00389 | -55.0% | 0.2140% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -166% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.86% against 0.80%).
- Against the market: long side 0.97% a year (Sharpe 0.43), short side -0.15% (Sharpe -0.08; positive = its names lagged the market); long share 119%. Raw: long 8.83%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.26% | 0.25 | 0.14 |
| mid | 13% | 0.10% | 0.08 | 0.33 |
| high | 55% | 0.44% | 0.26 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.171% | -21.3% | 1251 |
| TSLA@2010-06-29 | TSLA | 0.114% | 14.1% | 761 |
| SOLR@2008-07-24 |  | 0.113% | 14.1% | 271 |
| NVAX@2004-01-02 | NVAX | 0.095% | 11.8% | 301 |
| FTCH@2018-09-21 | FTCH | 0.083% | 10.3% | 235 |
| CWEI@2004-01-02 | CWEI | -0.077% | -9.6% | 382 |
| FTNT@2009-11-18 | FTNT | 0.062% | 7.7% | 1368 |
| SPWRA@2008-09-30 | SPWR | 0.061% | 7.6% | 1562 |
| P@2011-06-15 |  | -0.061% | -7.6% | 734 |
| ESPR@2013-06-26 | ESPR | -0.060% | -7.4% | 941 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00542 | -92.8% | 0.5026% | 6.3% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00558 | 74.1% | -0.4139% | -5.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00746 | -55.0% | 0.4105% | 5.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00543 | 74.6% | -0.4052% | -5.0% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00910 | 43.2% | -0.3929% | -4.9% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01434 | 26.3% | -0.3769% | -4.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00693 | -51.9% | 0.3591% | 4.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00544 | -62.2% | -0.3382% | -4.2% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00873 | -38.1% | -0.3321% | -4.1% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00919 | 35.7% | -0.3280% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.16 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **94,565**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
