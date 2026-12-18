# r2_ma16_foreign_overnight_gap__c3

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form over t-3 .. t-1, orthogonal to the stock's residual return over the same sessions.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.61 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.55 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.23 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 11.2% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.28 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.49 | 0.18 |
| residual Sharpe after momentum and reversal | 0.61 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.31 |
| rank IC x 100 | 0.18 | 0.15 |
| IC t-stat | 2.06 | 1.15 |
| P&L t-stat, gross, unsmoothed | 1.46 | 0.53 |
| Sharpe, gross, best-net half-life | 0.44 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.50 | **0.61** | 0.06 | -0.08 | 0.07 |
| unsmoothed (h0) | 0.49 | 0.52 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | 0.10 | -0.01 | 0.00 | -0.05 | 0.37 | 0.15 | 0.22 | 0.08 | -0.17 | -0.27 | -0.22 | -0.23 | 0.16 | 0.22 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.83 | 0.49 | -9.05% | 9.54% | 75.7% |
| 2 | -3.52 | 0.48 | -5.54% | 6.04% | 47.9% |
| 5 | -2.23 | 0.50 | -3.63% | 4.20% | 33.3% |
| 10 | -1.62 | 0.37 | -2.66% | 3.02% | 24.0% |
| 20 | -1.14 | 0.32 | -1.92% | 2.21% | 17.5% |
| 40 | -0.71 | 0.39 | -1.23% | 1.65% | 13.1% |
| 60 | -0.49 | 0.44 | -0.87% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.06 | -0.02 | -0.01 | 0.09 | 0.10 | 0.24 | 0.16 | 0.10 | 0.05 | -0.09 | -0.09 | -0.01 | 0.03 | 0.05 | -0.00 | -0.05 | 0.07 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.96 | -4.90 | -0.84 | -10.80 | -0.26 | -1.45 |
| 2013 | -0.04 | -1.61 | -5.79 | -0.74 | -10.96 | 0.10 | -0.98 |
| 2014 | 0.01 | 0.68 | -2.83 | -0.09 | -9.00 | -0.18 | -1.36 |
| 2015 | 0.33 | 2.19 | -0.92 | 0.84 | -5.55 | 2.36 | 1.59 |
| 2016 | -0.15 | -0.13 | -2.67 | -0.83 | -6.05 | -0.96 | -2.07 |
| 2017 | 0.16 | 0.25 | -3.46 | 0.94 | -6.80 | -1.94 | -3.82 |
| 2018 | 0.54 | 1.88 | -1.24 | 2.26 | -5.14 | 1.44 | 0.17 |
| 2019 | 0.64 | -0.01 | -3.14 | 1.86 | -4.82 | -1.40 | -2.90 |
| 2020 | 0.18 | 0.64 | -0.94 | 0.40 | -3.52 | 1.75 | 1.26 |
| 2021 | 0.17 | 1.27 | -1.19 | 0.86 | -4.65 | 0.99 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.50

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.88% against 0.81%).
- Against the market: long side 0.81% a year (Sharpe 0.67), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.68%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.20% | 0.23 | 0.31 |
| mid | 64% | 0.52% | 0.65 | 0.32 |
| high | 11% | 0.09% | 0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.039% | -4.8% | 2077 |
| NKTR@2004-01-02 | NKTR | 0.030% | 3.7% | 2517 |
| PE@2014-05-23 |  | 0.028% | 3.5% | 1109 |
| CREE@2004-01-02 | WOLF | -0.028% | -3.4% | 2517 |
| GME@2004-01-02 | GME | -0.027% | -3.3% | 2285 |
| TROX@2012-06-18 | TROX | 0.026% | 3.2% | 1340 |
| WAB@2004-01-02 | WAB | -0.024% | -3.0% | 2517 |
| RRC@2004-01-02 | RRC | -0.024% | -2.9% | 2330 |
| WKHS@2016-01-07 | WKHS | 0.023% | 2.8% | 291 |
| FCNCA@2004-01-02 | FCNCA | -0.023% | -2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2071% | -2.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00133 | 119.6% | -0.1592% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1486% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1230% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00100 | 112.4% | -0.1123% | -1.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00185 | -60.0% | 0.1111% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00087 | 114.4% | -0.0995% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00090 | 103.9% | -0.0931% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00097 | 95.2% | -0.0920% | -1.1% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00132 | -69.6% | 0.0918% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.77% against 0.74%).
- Against the market: long side 0.96% a year (Sharpe 0.82), short side -0.22% (Sharpe -0.19; positive = its names lagged the market); long share 130%. Raw: long 8.84%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.20% | 0.24 | 0.30 |
| mid | 56% | 0.41% | 0.52 | 0.32 |
| high | 16% | 0.12% | 0.14 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.034% | -4.6% | 2077 |
| NBL@2004-01-02 |  | 0.033% | 4.5% | 2206 |
| GCO@2004-01-02 | GCO | 0.030% | 4.1% | 2517 |
| DY@2004-01-02 | DY | 0.028% | 3.8% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.027% | 3.7% | 1425 |
| TDSC@2004-01-02 | DDD | -0.027% | -3.6% | 2287 |
| ERI@2014-09-22 | CZR | -0.025% | -3.4% | 858 |
| OZRK@2004-01-02 | OZK | 0.025% | 3.4% | 2517 |
| ZUMZ@2005-05-06 | ZUMZ | 0.025% | 3.3% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.024% | 3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1976% | -2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1832% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00115 | 146.0% | 0.1678% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1645% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1452% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00062 | 170.8% | -0.1064% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00113 | 92.7% | -0.1050% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00082 | 120.1% | -0.0985% | -1.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00099 | 92.4% | -0.0912% | -1.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00100 | 89.7% | 0.0893% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.26 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **34,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
