# r2_an79_sr_confirmed_move__c1

As main with one net confirming broker enough (conf >= 1: x = 0.5 s).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 16% / -1% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.87 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | 0.03 |
| residual Sharpe after momentum and reversal | 0.28 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.61 |
| rank IC x 100 | 0.20 | 0.22 |
| IC t-stat | 3.87 | 3.75 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.11 |
| Sharpe, gross, best-net half-life | 0.50 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.28** | 0.23 | 0.04 | 0.33 |
| unsmoothed (h0) | 0.06 | -0.25 | 0.21 | 0.14 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.05 | 0.13 | 0.00 | -0.01 | -0.02 | 0.54 | -0.11 | 0.28 | 0.09 | -0.26 | -0.20 | -0.13 | -0.16 | 0.24 | 0.35 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.06 | -3.10% | 3.02% | 23.9% |
| 2 | -0.85 | 0.02 | -2.14% | 1.94% | 15.4% |
| 5 | -0.62 | 0.11 | -1.42% | 1.42% | 11.2% |
| 10 | -0.38 | 0.25 | -0.78% | 1.03% | 8.2% |
| 20 | -0.12 | 0.41 | -0.22% | 0.73% | 5.8% |
| 40 | 0.06 | 0.49 | 0.11% | 0.54% | 4.3% |
| 60 | 0.12 | 0.50 | 0.21% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.16 | 0.15 | 0.13 | 0.12 | 0.12 | 0.09 | 0.12 | 0.12 | 0.11 | 0.13 | 0.11 | 0.15 | 0.15 | 0.14 | 0.13 | 0.08 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.50 | 0.14 | 0.16 | -1.22 | 0.50 | 0.14 |
| 2013 | 0.28 | 1.70 | 1.15 | 1.15 | -0.56 | 1.70 | 1.15 |
| 2014 | 0.17 | 0.81 | 0.28 | -0.12 | -1.69 | 0.81 | 0.28 |
| 2015 | 0.02 | 1.30 | 0.82 | -0.27 | -1.67 | 1.30 | 0.82 |
| 2016 | 0.25 | -1.08 | -1.52 | 0.29 | -0.88 | -1.08 | -1.52 |
| 2017 | 0.15 | 0.79 | 0.26 | 0.21 | -1.30 | 0.79 | 0.26 |
| 2018 | 0.06 | 1.53 | 1.11 | -1.28 | -2.85 | 1.53 | 1.11 |
| 2019 | 0.36 | -0.75 | -1.09 | 0.47 | -0.85 | -0.75 | -1.09 |
| 2020 | -0.04 | 0.02 | -0.29 | -0.81 | -1.56 | 0.02 | -0.29 |
| 2021 | 0.57 | 1.11 | 0.84 | 1.20 | 0.17 | 1.11 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -95% of the gross P&L (16% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.00% against 0.93%).
- Against the market: long side 0.82% a year (Sharpe 0.51), short side 0.11% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 8.69%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.03 | 0.19 |
| mid | 33% | 0.31% | 0.30 | 0.33 |
| high | 64% | 0.60% | 0.44 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.085% | 9.2% | 2517 |
| SOLR@2008-07-24 |  | 0.074% | 7.9% | 470 |
| SFIX@2017-11-17 | SFIX | -0.048% | -5.2% | 767 |
| AVII@2004-01-02 | SRPT | -0.046% | -4.9% | 2323 |
| BE@2018-07-25 | BE | -0.044% | -4.7% | 536 |
| HUBS@2014-10-09 | HUBS | 0.043% | 4.6% | 1497 |
| AYX@2017-03-24 | AYX | 0.041% | 4.4% | 912 |
| CWEI@2004-01-02 |  | -0.040% | -4.3% | 1194 |
| RCPT@2013-05-09 |  | -0.040% | -4.3% | 319 |
| URBN@2004-01-02 | URBN | -0.039% | -4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00290 | -92.8% | 0.2687% | 2.9% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00353 | 74.1% | -0.2614% | -2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00182 | 114.4% | -0.2086% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.2000% | 2.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00390 | 50.0% | -0.1952% | -2.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00321 | -55.0% | 0.1766% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1734% | 1.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00249 | 69.2% | 0.1725% | 1.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00214 | 78.6% | -0.1683% | -1.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00180 | 92.6% | 0.1667% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -945% of the gross P&L (14% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.32% against 0.16%).
- Against the market: long side 0.78% a year (Sharpe 0.32), short side -0.60% (Sharpe -0.27; positive = its names lagged the market); long share 435%. Raw: long 8.64%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 0.20% | 0.16 | 0.17 |
| mid | -145% | -0.23% | -0.14 | 0.34 |
| high | 122% | 0.20% | 0.11 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.152% | -93.9% | 832 |
| FTCH@2018-09-21 | FTCH | 0.112% | 69.5% | 160 |
| SOLR@2008-07-24 |  | 0.101% | 62.6% | 213 |
| FD@2004-01-02 | M | -0.096% | -59.5% | 834 |
| P@2011-06-15 |  | -0.095% | -59.1% | 512 |
| SPLK@2012-04-19 | SPLK | -0.086% | -53.1% | 692 |
| TSLA@2010-06-29 | TSLA | 0.084% | 52.1% | 754 |
| BCEI@2011-12-15 | BCEI | 0.082% | 51.0% | 489 |
| SPWRA@2008-09-30 | SPWR | 0.079% | 49.0% | 1032 |
| HZNP@2011-07-28 | HZNP | 0.076% | 46.9% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00732 | -92.8% | 0.6789% | 42.1% | yes |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02372 | 26.3% | -0.6235% | -38.7% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01477 | 35.7% | -0.5273% | -32.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00515 | -89.9% | -0.4630% | -28.7% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00726 | -62.2% | -0.4511% | -28.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00502 | -86.4% | -0.4334% | -26.9% | yes |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01103 | -38.1% | -0.4198% | -26.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00795 | -51.5% | 0.4089% | 25.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00464 | 87.0% | -0.4040% | -25.1% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.00984 | -40.7% | 0.4002% | 24.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.30 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **94,425**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
