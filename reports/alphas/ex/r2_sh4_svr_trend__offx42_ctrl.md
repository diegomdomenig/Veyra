# r2_sh4_svr_trend__offx42_ctrl

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: (42, 168), T of the off-exchange share offx = TV / V (the venue-mix shift, no shorting).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.36 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.26 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 12% / -20% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.40 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.29 | -0.45 |
| residual Sharpe after momentum and reversal | -0.36 | -0.49 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.46 |
| rank IC x 100 | -0.04 | -0.11 |
| IC t-stat | -0.61 | -1.47 |
| P&L t-stat, gross, unsmoothed | -0.89 | -1.48 |
| Sharpe, gross, best-net half-life | -0.31 | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.21 | **-0.36** | 0.11 | -0.00 | 0.13 |
| unsmoothed (h0) | -0.29 | -0.43 | 0.11 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.37 | 0.00 | -0.08 | 0.17 | 0.46 | 0.03 | 0.24 | -0.18 | -0.23 | -0.27 | -0.26 | -0.29 | 0.25 | 0.37 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.29 | -1.87% | 1.22% | 9.6% |
| 2 | -0.93 | -0.22 | -1.31% | 0.75% | 5.9% |
| 5 | -0.81 | -0.21 | -1.16% | 0.61% | 4.8% |
| 10 | -0.76 | -0.22 | -1.11% | 0.53% | 4.2% |
| 20 | -0.73 | -0.26 | -1.10% | 0.46% | 3.7% |
| 40 | -0.72 | -0.32 | -1.19% | 0.41% | 3.2% |
| 60 | -0.67 | -0.31 | -1.18% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.06 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.11 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.81 | -1.56 | -0.85 | -2.10 | -1.43 | -1.95 |
| 2013 | -0.33 | -1.57 | -2.52 | -2.16 | -3.81 | 0.51 | -0.07 |
| 2014 | -0.21 | -0.64 | -1.36 | -0.99 | -2.22 | 0.46 | -0.04 |
| 2015 | -0.15 | -0.43 | -1.21 | -0.64 | -1.97 | -0.28 | -0.74 |
| 2016 | 0.14 | -1.40 | -2.06 | -0.99 | -2.11 | -2.81 | -3.27 |
| 2017 | -0.02 | -1.02 | -1.84 | -1.27 | -2.70 | -0.33 | -0.82 |
| 2018 | 0.29 | 0.87 | 0.06 | 0.84 | -0.60 | 0.94 | 0.49 |
| 2019 | -0.05 | 0.40 | -0.40 | 0.53 | -0.87 | 0.52 | 0.05 |
| 2020 | 0.64 | 1.39 | 1.01 | 1.30 | 0.68 | 1.05 | 0.81 |
| 2021 | -0.44 | -0.70 | -1.11 | -0.57 | -1.27 | -1.93 | -2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.21

- Top 1% of name-days: -54% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.37% against -0.30%).
- Against the market: long side -0.08% a year (Sharpe -0.09), short side -0.21% (Sharpe -0.30; positive = its names lagged the market); long share 28%. Raw: long 7.77%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.01% | 0.01 | 0.33 |
| mid | 80% | -0.24% | -0.30 | 0.34 |
| high | 23% | -0.07% | -0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.053% | -17.6% | 985 |
| GME@2004-01-02 | GME | -0.048% | 16.1% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.032% | -10.6% | 989 |
| RUBI@2014-04-02 | MGNI | -0.030% | 10.1% | 944 |
| TNDM@2013-11-14 | TNDM | 0.029% | -9.7% | 903 |
| QDEL@2004-01-02 | QDEL | -0.029% | 9.7% | 2517 |
| MW@2004-01-02 | TLRD | 0.027% | -9.0% | 1948 |
| WTW@2004-01-02 | WW | 0.027% | -9.0% | 2411 |
| AMHC@2004-01-02 | TVTY | 0.026% | -8.7% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.025% | 8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1501% | -5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 130.4% | -0.1323% | 4.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00109 | 119.6% | -0.1302% | 4.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00075 | 172.2% | -0.1287% | 4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00094 | 134.8% | -0.1264% | 4.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00113 | 103.9% | -0.1179% | 3.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00092 | 120.1% | 0.1108% | -3.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00098 | 112.2% | -0.1095% | 3.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00116 | -89.9% | 0.1045% | -3.5% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00037 | 281.1% | 0.1043% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.43% against -0.40%).
- Against the market: long side -0.13% a year (Sharpe -0.15), short side -0.26% (Sharpe -0.38; positive = its names lagged the market); long share 33%. Raw: long 7.73%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.00 | 0.33 |
| mid | 78% | -0.31% | -0.39 | 0.34 |
| high | 22% | -0.09% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.056% | -13.9% | 985 |
| GME@2004-01-02 | GME | -0.050% | 12.5% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.033% | 8.3% | 1742 |
| OMER@2009-10-08 | OMER | -0.029% | 7.2% | 1742 |
| ENPH@2012-03-30 | ENPH | 0.028% | -7.1% | 989 |
| RUBI@2014-04-02 | MGNI | -0.028% | 7.1% | 944 |
| FSLR@2006-11-17 | FSLR | 0.027% | -6.6% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.026% | -6.4% | 903 |
| QDEL@2004-01-02 | QDEL | -0.025% | 6.4% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.025% | -6.3% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1496% | -3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1395% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00081 | 172.2% | -0.1388% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1333% | 3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00118 | 103.9% | -0.1221% | 3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00100 | 119.6% | -0.1196% | 3.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1112% | 2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00090 | 120.1% | 0.1077% | -2.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00117 | 92.4% | -0.1077% | 2.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00111 | 92.8% | 0.1032% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **62,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
