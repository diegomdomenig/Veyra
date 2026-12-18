# r2_pr2_lowrisk_short_leg_kink__xrv

Main score, neutral also to residual volatility (not turnover).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 11% / -28% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.73 |
| IC t-stat (Newey-West, 10 lags) | 5.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 5.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style:beta,vol,size,resvol** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.11 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.11 |
| residual Sharpe after momentum and reversal | 0.43 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.21 |
| rank IC x 100 | 0.41 | 0.77 |
| IC t-stat | 5.32 | 5.60 |
| P&L t-stat, gross, unsmoothed | 1.96 | 0.33 |
| Sharpe, gross, best-net half-life | 0.27 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.63 | **0.43** | -0.01 | 0.12 | 0.08 |
| unsmoothed (h0) | 0.63 | 0.34 | 0.00 | 0.17 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.08 | -0.33 | -0.03 | 0.11 | -0.62 | -0.21 | -0.04 | 0.03 | 0.03 | 0.12 | 0.09 | 0.22 | 0.09 | -0.15 | 0.51 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.63 | -1.67% | 2.39% | 18.9% |
| 2 | -0.40 | 0.63 | -0.62% | 1.33% | 10.5% |
| 5 | -0.22 | 0.57 | -0.34% | 0.98% | 7.8% |
| 10 | -0.14 | 0.50 | -0.22% | 0.76% | 6.1% |
| 20 | -0.11 | 0.40 | -0.18% | 0.59% | 4.7% |
| 40 | -0.11 | 0.30 | -0.18% | 0.46% | 3.7% |
| 60 | -0.10 | 0.27 | -0.18% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.39 | 0.38 | 0.38 | 0.38 | 0.35 | 0.35 | 0.34 | 0.33 | 0.30 | 0.27 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.24 | 0.23 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.05 | 0.84 | 2.18 | 0.04 | 1.97 | 1.56 |
| 2013 | 0.12 | -0.46 | -1.81 | -0.61 | -3.01 | 0.07 | -0.39 |
| 2014 | 0.28 | 1.23 | -0.16 | 1.02 | -1.42 | 1.05 | 0.64 |
| 2015 | 0.34 | 0.83 | -0.43 | 0.98 | -1.08 | 1.01 | 0.59 |
| 2016 | 0.32 | 0.46 | -0.66 | 0.06 | -1.82 | 0.09 | -0.33 |
| 2017 | 0.46 | 0.18 | -1.05 | -0.05 | -2.11 | 0.97 | 0.53 |
| 2018 | 0.17 | 0.23 | -0.94 | 0.50 | -1.52 | 0.16 | -0.23 |
| 2019 | 0.60 | 1.47 | 0.21 | 1.68 | -0.53 | 0.49 | 0.03 |
| 2020 | 0.40 | 0.17 | -0.47 | 0.49 | -0.53 | -1.78 | -2.06 |
| 2021 | 0.64 | 0.82 | -0.00 | 0.66 | -0.74 | 0.50 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.63

- Top 1% of name-days: -65% of the gross P&L (11% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.04% against 0.96%).
- Against the market: long side 0.52% a year (Sharpe 0.58), short side 0.42% (Sharpe 0.43; positive = its names lagged the market); long share 55%. Raw: long 8.39%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 1.49% | 1.03 | 0.32 |
| mid | 11% | 0.10% | 0.12 | 0.33 |
| high | -66% | -0.63% | -0.58 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.040% | -4.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.038% | -4.0% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.036% | -3.8% | 2517 |
| MU@2004-01-02 | MU | -0.033% | -3.5% | 2517 |
| CROX@2006-02-08 | CROX | -0.030% | -3.2% | 2517 |
| TTD@2016-09-21 | TTD | -0.030% | -3.1% | 1024 |
| EXAS@2004-01-02 | EXAS | -0.028% | -2.9% | 2517 |
| NOW@2012-06-29 | NOW | 0.028% | 2.9% | 2096 |
| TTWO@2004-01-02 | TTWO | -0.028% | -2.9% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.027% | -2.9% | 1403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00179 | 112.2% | 0.2009% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1690% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1674% | -1.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00136 | -81.4% | -0.1111% | -1.2% | yes |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00131 | 83.9% | 0.1098% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00062 | 172.2% | -0.1063% | -1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00126 | 83.4% | 0.1047% | 1.1% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00141 | 72.9% | 0.1029% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00114 | 89.7% | 0.1023% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00082 | 124.5% | -0.1016% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -49% of the gross P&L (11% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.05% against 0.97%).
- Against the market: long side 0.52% a year (Sharpe 0.57), short side 0.43% (Sharpe 0.40; positive = its names lagged the market); long share 55%. Raw: long 8.39%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 139% | 1.34% | 0.99 | 0.32 |
| mid | 24% | 0.23% | 0.29 | 0.33 |
| high | -63% | -0.61% | -0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.037% | -3.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.036% | -3.7% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.031% | -3.2% | 2517 |
| MU@2004-01-02 | MU | -0.030% | -3.1% | 2517 |
| CROX@2006-02-08 | CROX | -0.030% | -3.1% | 2517 |
| NOW@2012-06-29 | NOW | 0.029% | 3.0% | 2096 |
| BKE@2004-01-02 | BKE | 0.028% | 2.9% | 2517 |
| GTLS@2006-07-26 | GTLS | 0.028% | 2.9% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.027% | -2.8% | 1087 |
| TTD@2016-09-21 | TTD | -0.027% | -2.8% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00162 | 112.2% | 0.1813% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1680% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1624% | -1.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00123 | 83.9% | 0.1029% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00124 | -81.4% | -0.1006% | -1.0% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00117 | 83.4% | 0.0979% | 1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00109 | 89.7% | 0.0974% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00056 | 172.2% | -0.0965% | -1.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00126 | 72.9% | 0.0915% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00078 | 112.4% | -0.0872% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.51 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **9,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
