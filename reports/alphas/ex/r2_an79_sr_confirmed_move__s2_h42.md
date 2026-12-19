# r2_an79_sr_confirmed_move__s2_h42

As s2, DECAY over 42 sessions.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.43 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.68 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 17% / -6% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.29% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.65 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.37 |
| residual Sharpe after momentum and reversal | 0.43 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.72 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 3.42 | 3.35 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.23 |
| Sharpe, gross, best-net half-life | 0.63 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.36 |
| best-net half-life | 20 | 60 |
| style R² | 0.16 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.63 | **0.43** | 0.15 | 0.07 | 0.13 |
| unsmoothed (h0) | 0.55 | 0.19 | 0.17 | 0.22 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.06 | 0.10 | -0.04 | 0.00 | 0.05 | 0.33 | -0.15 | 0.20 | 0.01 | -0.16 | -0.10 | -0.05 | -0.06 | 0.19 | 0.16 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.55 | -0.62% | 1.74% | 13.8% |
| 2 | -0.20 | 0.42 | -0.47% | 1.20% | 9.5% |
| 5 | -0.06 | 0.48 | -0.13% | 0.95% | 7.6% |
| 10 | 0.09 | 0.57 | 0.18% | 0.76% | 6.0% |
| 20 | 0.20 | 0.63 | 0.40% | 0.59% | 4.6% |
| 40 | 0.19 | 0.57 | 0.36% | 0.46% | 3.6% |
| 60 | 0.16 | 0.51 | 0.29% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.17 | 0.17 | 0.17 | 0.19 | 0.16 | 0.15 | 0.15 | 0.17 | 0.19 | 0.17 | 0.16 | 0.17 | 0.17 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.21 | 0.78 | 0.60 | -0.36 | 1.21 | 0.78 |
| 2013 | 0.46 | 1.67 | 1.02 | 1.04 | -0.15 | 1.67 | 1.02 |
| 2014 | 0.20 | 0.13 | -0.32 | 0.00 | -0.92 | 0.13 | -0.32 |
| 2015 | -0.19 | 0.79 | 0.34 | 0.02 | -0.90 | 0.79 | 0.34 |
| 2016 | 0.28 | 0.08 | -0.34 | 0.43 | -0.37 | 0.08 | -0.34 |
| 2017 | 0.26 | 0.26 | -0.24 | 0.66 | -0.34 | 0.26 | -0.24 |
| 2018 | 0.12 | 2.19 | 1.72 | 1.22 | 0.18 | 2.19 | 1.72 |
| 2019 | 0.01 | -1.11 | -1.52 | -0.36 | -1.22 | -1.11 | -1.52 |
| 2020 | 0.16 | 0.81 | 0.44 | 0.70 | 0.20 | 0.81 | 0.44 |
| 2021 | 0.50 | 0.80 | 0.47 | 1.39 | 0.67 | 0.80 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.63

- Top 1% of name-days: -25% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.30% against 1.23%).
- Against the market: long side 0.94% a year (Sharpe 0.51), short side 0.29% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 8.81%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.19% | 0.25 | 0.14 |
| mid | 33% | 0.40% | 0.37 | 0.33 |
| high | 52% | 0.64% | 0.46 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.091% | 7.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.078% | -6.3% | 2324 |
| SOLR@2008-07-24 |  | 0.071% | 5.7% | 439 |
| CWEI@2004-01-02 |  | -0.065% | -5.2% | 1195 |
| URBN@2004-01-02 | URBN | -0.053% | -4.3% | 2517 |
| MNTA@2004-06-22 |  | 0.052% | 4.3% | 2224 |
| SFIX@2017-11-17 | SFIX | -0.052% | -4.2% | 768 |
| FB@2012-05-18 | FB | 0.050% | 4.1% | 2123 |
| X@2004-01-02 | X | -0.049% | -4.0% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.047% | -3.8% | 1651 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00485 | 74.1% | -0.3594% | -2.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00419 | 69.2% | 0.2899% | 2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00293 | -92.8% | 0.2714% | 2.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00233 | 114.4% | -0.2667% | -2.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00335 | 74.6% | -0.2497% | -2.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00468 | 50.0% | -0.2344% | -1.9% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.00446 | 50.7% | 0.2262% | 1.8% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00523 | 43.2% | -0.2258% | -1.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00405 | -55.0% | 0.2230% | 1.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00446 | 48.1% | 0.2147% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -59% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.42% against 1.37%).
- Against the market: long side 1.05% a year (Sharpe 0.45), short side 0.33% (Sharpe 0.17; positive = its names lagged the market); long share 76%. Raw: long 8.91%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.41% | 0.40 | 0.14 |
| mid | 23% | 0.31% | 0.23 | 0.33 |
| high | 47% | 0.64% | 0.37 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.147% | -10.7% | 1251 |
| TSLA@2010-06-29 | TSLA | 0.111% | 8.1% | 760 |
| SOLR@2008-07-24 |  | 0.106% | 7.7% | 272 |
| NVAX@2004-01-02 | NVAX | 0.083% | 6.1% | 304 |
| FTCH@2018-09-21 | FTCH | 0.074% | 5.4% | 236 |
| FTNT@2009-11-18 | FTNT | 0.069% | 5.1% | 1369 |
| CWEI@2004-01-02 | CWEI | -0.066% | -4.9% | 382 |
| BE@2018-07-25 | BE | -0.060% | -4.4% | 125 |
| ESPR@2013-06-26 | ESPR | -0.060% | -4.4% | 942 |
| P@2011-06-15 |  | -0.058% | -4.2% | 736 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00536 | -92.8% | 0.4977% | 3.6% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00530 | -87.3% | 0.4625% | 3.4% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00556 | 74.1% | -0.4119% | -3.0% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00922 | 43.2% | -0.3982% | -2.9% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01426 | 26.3% | -0.3748% | -2.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00636 | -55.0% | 0.3499% | 2.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00462 | 74.6% | -0.3447% | -2.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00554 | -62.2% | -0.3443% | -2.5% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00853 | -38.1% | -0.3245% | -2.4% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00882 | 35.7% | -0.3148% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.16 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **94,761**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
