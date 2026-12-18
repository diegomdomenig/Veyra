# r2_nw7_large_move_no_news_reversal__up_z2_hold42

__up_hold42 with z[k] >= 2.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.98 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.18 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.84 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.05 | 0.56 |
| residual Sharpe after momentum and reversal | 0.98 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.87 |
| rank IC x 100 | 0.09 | 0.19 |
| IC t-stat | 1.30 | 2.24 |
| P&L t-stat, gross, unsmoothed | 3.00 | 1.73 |
| Sharpe, gross, best-net half-life | 1.13 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.37 |
| best-net half-life | 10 | 20 |
| style R² | 0.20 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.13 | **0.98** | 0.01 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.05 | 0.74 | 0.03 | 0.17 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.07 | -0.08 | 0.06 | 0.33 | 0.06 | -0.17 | 0.16 | -0.18 | -0.07 | -0.08 | 0.02 | -0.07 | 0.15 | 0.20 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 1.05 | 0.26% | 0.98% | 7.8% |
| 2 | 0.34 | 1.09 | 0.45% | 0.75% | 6.0% |
| 5 | 0.40 | 1.13 | 0.51% | 0.67% | 5.3% |
| 10 | 0.43 | 1.13 | 0.54% | 0.61% | 4.9% |
| 20 | 0.43 | 1.06 | 0.55% | 0.55% | 4.4% |
| 40 | 0.38 | 0.92 | 0.52% | 0.47% | 3.8% |
| 60 | 0.36 | 0.85 | 0.51% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.07 | 0.04 | 0.05 | 0.03 | 0.03 | 0.04 | 0.03 | 0.05 | 0.04 | 0.04 | 0.02 | 0.01 | 0.02 | 0.00 | -0.03 | -0.04 | -0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.21 | 1.36 | 2.42 | 1.15 | 2.21 | 1.36 |
| 2013 | 0.43 | 1.16 | 0.20 | 1.30 | -0.16 | 1.16 | 0.20 |
| 2014 | -0.02 | 0.97 | -0.01 | 0.88 | -0.44 | 0.97 | -0.01 |
| 2015 | 0.15 | 1.16 | 0.28 | 0.83 | -0.41 | 1.16 | 0.28 |
| 2016 | 0.18 | -0.88 | -1.47 | -0.60 | -1.61 | -0.88 | -1.47 |
| 2017 | -0.05 | 1.74 | 0.98 | 0.79 | -0.36 | 1.74 | 0.98 |
| 2018 | -0.03 | 2.39 | 1.53 | 2.65 | 1.48 | 2.39 | 1.53 |
| 2019 | -0.02 | 0.74 | -0.05 | -0.01 | -1.07 | 0.74 | -0.05 |
| 2020 | 0.04 | 1.56 | 1.06 | 1.85 | 1.35 | 1.56 | 1.06 |
| 2021 | 0.04 | 1.27 | 0.72 | 1.07 | 0.28 | 1.27 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.13

- Top 1% of name-days: 28% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.43% against 1.41%).
- Against the market: long side 0.73% a year (Sharpe 0.99), short side 0.69% (Sharpe 0.88; positive = its names lagged the market); long share 51%. Raw: long 8.59%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.59% | 0.79 | 0.35 |
| mid | 27% | 0.38% | 0.47 | 0.34 |
| high | 31% | 0.43% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.061% | 4.3% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.055% | -3.9% | 1951 |
| NVAX@2004-01-02 | NVAX | 0.048% | 3.4% | 985 |
| MVIS@2004-01-02 | MVIS | -0.034% | -2.4% | 232 |
| ENDP@2004-01-02 | ENDP | -0.031% | -2.2% | 1948 |
| ZONA@2004-01-02 | RPRX | 0.030% | 2.1% | 674 |
| GME@2004-01-02 | GME | -0.028% | -2.0% | 2285 |
| PTLA@2013-05-22 |  | 0.027% | 2.0% | 1446 |
| WTW@2004-01-02 | WW | -0.027% | -1.9% | 2411 |
| HEES@2006-01-31 | HEES | -0.027% | -1.9% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00093 | 295.4% | -0.2747% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00117 | 130.0% | 0.1516% | 1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00161 | 88.3% | -0.1426% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00080 | 172.2% | -0.1372% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1371% | -1.0% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00241 | -54.9% | 0.1321% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00093 | 134.8% | -0.1253% | -0.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00165 | 72.5% | -0.1196% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00102 | 114.4% | -0.1170% | -0.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00108 | 108.3% | -0.1165% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: -6% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.53% against 1.50%).
- Against the market: long side 0.69% a year (Sharpe 0.95), short side 0.82% (Sharpe 0.89; positive = its names lagged the market); long share 46%. Raw: long 8.55%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.46% | 0.58 | 0.36 |
| mid | 38% | 0.57% | 0.74 | 0.34 |
| high | 32% | 0.47% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.044% | 2.9% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.036% | -2.4% | 1951 |
| NVAX@2004-01-02 | NVAX | 0.031% | 2.1% | 985 |
| GME@2004-01-02 | GME | -0.031% | -2.1% | 2285 |
| WTW@2004-01-02 | WW | -0.030% | -2.0% | 2411 |
| ZONA@2004-01-02 | RPRX | 0.030% | 2.0% | 674 |
| MVIS@2004-01-02 | MVIS | -0.029% | -2.0% | 232 |
| W@2014-10-02 | W | 0.028% | 1.9% | 1574 |
| SN@2011-12-14 | SN | -0.028% | -1.8% | 1116 |
| HEES@2006-01-31 | HEES | -0.026% | -1.7% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00156 | 193.5% | -0.3020% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00076 | 295.4% | -0.2257% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1607% | -1.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00182 | 85.3% | -0.1553% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00111 | 130.0% | 0.1446% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1419% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1269% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1249% | -0.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00191 | 65.4% | -0.1249% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00044 | 281.1% | -0.1247% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.10 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **55,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
