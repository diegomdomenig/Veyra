# r2_fc8_profit_trend__xlvl

The main slope minus its cross-sectional fit on the rank of the gross-profitability level: the trend beyond the level (the paper's claim).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.14 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.11 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 388% / 13% / 191% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.10 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.07 | -0.30 |
| residual Sharpe after momentum and reversal | 0.14 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | -0.10 |
| rank IC x 100 | -0.15 | -0.16 |
| IC t-stat | -1.27 | -1.16 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.89 |
| Sharpe, gross, best-net half-life | 0.12 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.37 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.12 | **0.14** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.07 | -0.07 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.00 | 0.02 | -0.03 | 0.02 | -0.01 | 0.02 | -0.13 | 0.00 | 0.09 | 0.17 | 0.01 | 0.11 | 0.05 | 0.06 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.07 | -0.92% | 0.52% | 4.1% |
| 2 | -0.45 | -0.09 | -0.92% | 0.49% | 3.9% |
| 5 | -0.41 | -0.06 | -0.84% | 0.46% | 3.7% |
| 10 | -0.22 | 0.12 | -0.44% | 0.44% | 3.5% |
| 20 | -0.27 | 0.06 | -0.54% | 0.41% | 3.2% |
| 40 | -0.33 | -0.02 | -0.67% | 0.38% | 3.0% |
| 60 | -0.30 | 0.00 | -0.61% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.14 | -0.17 | -0.14 | -0.11 | -0.12 | -0.13 | -0.10 | -0.09 | -0.11 | -0.14 | -0.12 | -0.13 | -0.11 | -0.11 | -0.12 | -0.12 | -0.12 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 2.03 | 1.57 | 0.96 | 0.39 | 2.03 | 1.57 |
| 2013 | 0.14 | 0.08 | -0.43 | -0.28 | -0.80 | 0.08 | -0.43 |
| 2014 | 0.71 | 2.66 | 2.27 | 2.08 | 1.61 | 2.66 | 2.27 |
| 2015 | -0.46 | -0.26 | -0.62 | -0.40 | -0.74 | -0.26 | -0.62 |
| 2016 | 0.29 | 0.29 | 0.06 | 0.62 | 0.34 | 0.29 | 0.06 |
| 2017 | 0.08 | 0.58 | 0.25 | 0.52 | 0.13 | 0.58 | 0.25 |
| 2018 | -1.31 | -2.20 | -2.48 | -2.05 | -2.37 | -2.20 | -2.48 |
| 2019 | -0.34 | -0.36 | -0.69 | -0.64 | -1.02 | -0.36 | -0.69 |
| 2020 | -0.57 | -1.64 | -1.95 | -1.81 | -2.15 | -1.64 | -1.95 |
| 2021 | -0.07 | 0.66 | 0.37 | 0.63 | 0.28 | 0.66 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.12

- Top 1% of name-days: 388% of the gross P&L (13% of the absolute contributions); top 10 names: 191%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.22% against 0.25%).
- Against the market: long side 1.34% a year (Sharpe 0.77), short side -1.09% (Sharpe -0.60; positive = its names lagged the market); long share 550%. Raw: long 9.21%, short -8.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.01% | -0.01 | 0.30 |
| mid | 40% | 0.10% | 0.10 | 0.32 |
| high | 65% | 0.16% | 0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DV@2004-01-02 | ATGE | 0.068% | 27.6% | 2517 |
| NVCR@2015-10-02 | NVCR | 0.068% | 27.3% | 1051 |
| SOLR@2008-07-24 |  | 0.067% | 27.1% | 317 |
| LE@2014-04-07 | LE | 0.061% | 24.7% | 1653 |
| LRW@2004-01-02 | TBI | -0.058% | -23.3% | 2350 |
| RUBI@2014-04-02 | MGNI | 0.057% | 23.1% | 795 |
| FLGT@2016-09-29 | FLGT | 0.056% | 22.7% | 442 |
| ITMN@2004-01-02 |  | 0.053% | 21.3% | 290 |
| GPAC@2015-10-29 | PRPL | 0.051% | 20.6% | 442 |
| OMER@2009-10-08 | OMER | 0.050% | 20.0% | 1460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00285 | 151.2% | -0.4311% | -17.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00230 | 170.8% | 0.3924% | 15.9% |  |
| 2017-08-25 | BW@2015-07-01 | BW | 0.01910 | 18.2% | 0.3473% | 14.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00199 | 172.2% | 0.3428% | 13.8% |  |
| 2017-08-24 | BW@2015-07-01 | BW | 0.03168 | 10.7% | 0.3375% | 13.6% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | -0.01111 | 22.1% | -0.2451% | -9.9% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01309 | 18.5% | 0.2427% | 9.8% |  |
| 2013-07-09 | ZLC@2004-01-02 | ZLC | -0.02710 | 8.7% | -0.2358% | -9.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00171 | 130.0% | 0.2224% | 9.0% |  |
| 2012-07-24 | DV@2004-01-02 | DV | -0.00896 | -24.5% | 0.2197% | 8.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -483% of the gross P&L (13% of the absolute contributions); top 10 names: -292%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.18% against -0.15%).
- Against the market: long side 0.99% a year (Sharpe 0.56), short side -1.14% (Sharpe -0.63; positive = its names lagged the market); long share -639%. Raw: long 8.86%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -0.09% | -0.09 | 0.30 |
| mid | 63% | -0.09% | -0.09 | 0.32 |
| high | -24% | 0.04% | 0.03 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.070% | 47.8% | 2294 |
| NVCR@2015-10-02 | NVCR | 0.067% | -45.9% | 1051 |
| LE@2014-04-07 | LE | 0.063% | -43.0% | 1653 |
| SOLR@2008-07-24 |  | 0.057% | -39.3% | 317 |
| CEY@2004-01-02 | FIS | 0.056% | -38.5% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.053% | -36.5% | 442 |
| ITMN@2004-01-02 |  | 0.051% | -34.8% | 290 |
| ENPH@2012-03-30 | ENPH | 0.050% | -34.1% | 989 |
| TNDM@2013-11-14 | TNDM | 0.050% | -34.0% | 903 |
| RUBI@2014-04-02 | MGNI | 0.049% | -33.9% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00234 | 170.8% | 0.3992% | -27.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00251 | 151.2% | -0.3801% | 26.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3388% | -23.2% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | -0.01157 | 22.1% | -0.2552% | 17.5% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01279 | 18.5% | 0.2371% | -16.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00167 | 130.0% | 0.2176% | -14.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00308 | 68.6% | 0.2111% | -14.5% |  |
| 2012-07-24 | DV@2004-01-02 | DV | 0.00860 | -24.5% | -0.2108% | 14.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00196 | -92.8% | 0.1819% | -12.5% | yes |
| 2012-04-02 | AVP@2004-01-02 | AVP | -0.01036 | 17.3% | -0.1788% | 12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.06 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **49,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
