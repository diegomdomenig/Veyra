# r2_an79_sr_confirmed_move__h10

As main, DECAY over 10 sessions.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.23 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.53 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 17% / 21% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.59 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.08 |
| residual Sharpe after momentum and reversal | 0.23 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.64 |
| rank IC x 100 | 0.08 | 0.15 |
| IC t-stat | 1.46 | 2.35 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.25 |
| Sharpe, gross, best-net half-life | 0.48 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.50 | **0.23** | 0.15 | 0.11 | 0.15 |
| unsmoothed (h0) | 0.20 | -0.06 | 0.19 | 0.27 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.07 | 0.13 | -0.06 | 0.01 | 0.09 | 0.34 | -0.21 | 0.21 | 0.01 | -0.16 | -0.09 | -0.04 | -0.07 | 0.20 | 0.20 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.20 | -5.25% | 5.85% | 46.4% |
| 2 | -0.97 | 0.01 | -3.44% | 3.22% | 25.6% |
| 5 | -0.73 | 0.07 | -2.11% | 2.06% | 16.3% |
| 10 | -0.42 | 0.23 | -1.04% | 1.35% | 10.7% |
| 20 | -0.10 | 0.43 | -0.22% | 0.88% | 7.0% |
| 40 | 0.06 | 0.50 | 0.12% | 0.62% | 4.9% |
| 60 | 0.08 | 0.48 | 0.15% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.11 | 0.10 | 0.14 | 0.13 | 0.09 | 0.06 | 0.11 | 0.16 | 0.12 | 0.11 | 0.08 | 0.07 | 0.12 | 0.14 | 0.16 | 0.06 | 0.04 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.44 | -0.02 | -0.24 | -1.88 | 0.45 | 0.05 |
| 2013 | 0.10 | 1.41 | 0.78 | -0.45 | -2.37 | 1.30 | 0.74 |
| 2014 | 0.11 | 0.41 | -0.05 | -1.21 | -3.03 | 0.52 | 0.08 |
| 2015 | -0.03 | 0.35 | -0.13 | -1.09 | -2.57 | 0.20 | -0.24 |
| 2016 | 0.31 | -0.15 | -0.60 | 1.14 | -0.16 | -0.26 | -0.67 |
| 2017 | 0.05 | 0.37 | -0.13 | -0.17 | -1.71 | 0.50 | 0.03 |
| 2018 | -0.13 | 1.82 | 1.30 | -1.77 | -3.55 | 1.69 | 1.22 |
| 2019 | -0.11 | -0.88 | -1.30 | -0.74 | -2.27 | -0.96 | -1.34 |
| 2020 | 0.11 | 0.32 | -0.03 | 1.19 | 0.29 | 0.38 | 0.03 |
| 2021 | 0.46 | 1.29 | 0.95 | 3.29 | 1.96 | 1.27 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.50

- Top 1% of name-days: -51% of the gross P&L (17% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.02% against 0.99%).
- Against the market: long side 0.95% a year (Sharpe 0.50), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 96%. Raw: long 8.81%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.05% | -0.06 | 0.15 |
| mid | 41% | 0.41% | 0.36 | 0.33 |
| high | 64% | 0.63% | 0.47 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.117% | -11.8% | 2323 |
| TSLA@2010-06-29 | TSLA | 0.097% | 9.8% | 2517 |
| SOLR@2008-07-24 |  | 0.084% | 8.5% | 438 |
| CWEI@2004-01-02 |  | -0.062% | -6.2% | 1194 |
| ICPT@2012-10-11 | ICPT | 0.060% | 6.0% | 2006 |
| FSLR@2006-11-17 | FSLR | 0.051% | 5.2% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.048% | -4.9% | 1650 |
| AYX@2017-03-24 | AYX | 0.047% | 4.8% | 912 |
| ATW@2004-01-02 |  | 0.047% | 4.7% | 1469 |
| BCEI@2011-12-15 |  | 0.046% | 4.7% | 1169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00407 | -92.8% | 0.3780% | 3.8% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00449 | 74.1% | -0.3331% | -3.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00736 | -44.4% | 0.3270% | 3.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00467 | -55.0% | 0.2568% | 2.6% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00555 | -38.1% | -0.2114% | -2.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00302 | 69.2% | 0.2087% | 2.1% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.00401 | 51.9% | -0.2079% | -2.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00400 | 51.2% | -0.2048% | -2.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00385 | -51.9% | 0.1995% | 2.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00392 | 50.0% | -0.1963% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -85% of the gross P&L (15% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.76% against 0.85%).
- Against the market: long side 0.72% a year (Sharpe 0.19), short side 0.17% (Sharpe 0.05; positive = its names lagged the market); long share 81%. Raw: long 8.57%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.01 | 0.15 |
| mid | 14% | 0.12% | 0.04 | 0.34 |
| high | 83% | 0.70% | 0.24 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.281% | 32.9% | 209 |
| AVII@2004-01-02 | SRPT | -0.235% | -27.6% | 390 |
| FD@2004-01-02 | M | -0.225% | -26.4% | 324 |
| PCG@2004-01-02 | PCG | -0.160% | -18.8% | 462 |
| SPWRA@2008-09-30 | SPWR | 0.154% | 18.1% | 518 |
| MYGN@2004-01-02 | MYGN | -0.151% | -17.7% | 423 |
| CTMX@2015-10-08 | CTMX | 0.147% | 17.2% | 143 |
| HZNP@2011-07-28 | HZNP | 0.144% | 17.0% | 301 |
| FTCH@2018-09-21 | FTCH | 0.135% | 15.8% | 60 |
| RETA@2016-05-26 | RETA | 0.135% | 15.8% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00893 | 230.9% | 2.0631% | 24.2% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.02835 | -40.7% | 1.1530% | 13.5% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.02350 | 44.9% | -1.0550% | -12.4% |  |
| 2020-06-25 | SPOT@2018-04-03 | SPOT | 0.09996 | 10.1% | 1.0129% | 11.9% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.02661 | -38.1% | -1.0124% | -11.9% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01879 | 45.6% | -0.8573% | -10.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01148 | 74.6% | -0.8566% | -10.1% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01344 | -62.2% | -0.8352% | -9.8% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.03018 | 26.3% | -0.7934% | -9.3% |  |
| 2021-01-06 | SPWRA@2008-09-30 | SPWR | 0.03777 | 20.2% | 0.7618% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **94,551**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
