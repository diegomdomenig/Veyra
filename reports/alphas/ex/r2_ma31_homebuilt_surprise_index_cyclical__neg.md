# r2_ma31_homebuilt_surprise_index_cyclical__neg

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: only on sessions with zESI < 0 (short the cyclical exposure after weak data; no position otherwise).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.61 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.56 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.09 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.51 | 0.01 |
| residual Sharpe after momentum and reversal | 0.61 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.11 |
| rank IC x 100 | 0.35 | 0.49 |
| IC t-stat | 1.97 | 1.69 |
| P&L t-stat, gross, unsmoothed | 1.50 | 0.04 |
| Sharpe, gross, best-net half-life | 0.57 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.39 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.57 | **0.61** | 0.16 | -0.08 | 0.17 |
| unsmoothed (h0) | 0.51 | 0.43 | 0.09 | -0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.25 | 0.16 | -0.04 | 0.13 | -0.03 | 0.34 | 0.17 | 0.32 | -0.00 | -0.25 | -0.39 | -0.38 | -0.37 | 0.21 | 0.39 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.51 | -0.29% | 0.90% | 7.1% |
| 2 | -0.17 | 0.32 | -0.26% | 0.60% | 4.7% |
| 5 | -0.32 | 0.06 | -0.52% | 0.45% | 3.6% |
| 10 | -0.25 | 0.09 | -0.42% | 0.38% | 3.0% |
| 20 | 0.11 | 0.41 | 0.20% | 0.31% | 2.4% |
| 40 | 0.32 | 0.57 | 0.61% | 0.26% | 2.1% |
| 60 | 0.25 | 0.51 | 0.49% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.33 | 0.25 | 0.25 | 0.16 | 0.19 | 0.12 | 0.12 | 0.07 | 0.06 | 0.10 | 0.17 | 0.19 | 0.11 | 0.12 | 0.14 | 0.23 | 0.15 | 0.14 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.76 | 0.23 | -0.15 | 1.80 | 1.05 | 0.23 | -0.15 |
| 2013 | 0.06 | 1.19 | 0.80 | 0.89 | -0.22 | 1.19 | 0.80 |
| 2014 | 0.56 | 0.81 | 0.46 | 0.82 | -0.72 | 0.81 | 0.46 |
| 2015 | 0.84 | 2.28 | 2.02 | 1.17 | 0.64 | 2.28 | 2.02 |
| 2016 | 0.13 | -0.75 | -0.93 | 0.01 | -0.50 | -0.75 | -0.93 |
| 2017 | 0.46 | 0.61 | 0.34 | 1.27 | 0.58 | 0.61 | 0.34 |
| 2018 | 0.34 | 0.67 | 0.36 | 0.95 | -0.56 | 0.67 | 0.36 |
| 2019 | 0.18 | 0.06 | -0.16 | -0.34 | -0.90 | 0.06 | -0.16 |
| 2020 | -0.62 | 1.34 | 1.13 | -0.32 | -0.55 | 1.34 | 1.13 |
| 2021 | 0.44 | -0.40 | -0.74 | -0.08 | -0.85 | -0.40 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.57

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.08% against 1.11%).
- Against the market: long side 1.06% a year (Sharpe 0.94), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 7.57%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.56% | 0.64 | 0.29 |
| mid | -7% | -0.08% | -0.08 | 0.31 |
| high | 57% | 0.63% | 0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.038% | 3.4% | 2381 |
| MPWR@2004-11-19 | MPWR | 0.038% | 3.4% | 2403 |
| CRVL@2004-01-02 | CRVL | 0.037% | 3.3% | 2403 |
| ODFL@2004-01-02 | ODFL | -0.035% | -3.2% | 2403 |
| NVAX@2004-01-02 | NVAX | -0.034% | -3.1% | 905 |
| WTW@2004-01-02 | WW | 0.033% | 2.9% | 2299 |
| ARWR@2004-09-03 | ARWR | 0.032% | 2.9% | 974 |
| FDX@2004-01-02 | FDX | -0.030% | -2.7% | 2403 |
| RGEN@2004-01-02 | RGEN | 0.029% | 2.7% | 1522 |
| NBIX@2004-01-02 | NBIX | 0.029% | 2.6% | 2381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2139% | -1.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00189 | -84.5% | -0.1600% | -1.4% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00128 | 121.7% | 0.1560% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1373% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00110 | 119.6% | 0.1320% | 1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00138 | 88.3% | 0.1219% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1164% | -1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00122 | 91.1% | 0.1112% | 1.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00167 | -64.1% | -0.1068% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00076 | 124.5% | 0.0951% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.67% against 0.73%).
- Against the market: long side 0.62% a year (Sharpe 0.76), short side 0.10% (Sharpe 0.11; positive = its names lagged the market); long share 86%. Raw: long 4.95%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.54% | 0.76 | 0.16 |
| mid | -3% | -0.02% | -0.04 | 0.16 |
| high | 29% | 0.21% | 0.25 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.033% | 4.5% | 733 |
| ANGI@2011-11-17 | ANGI | -0.027% | -3.7% | 808 |
| NVAX@2004-01-02 | NVAX | -0.025% | -3.4% | 501 |
| MCFT@2015-07-17 | MCFT | 0.024% | 3.2% | 164 |
| MPWR@2004-11-19 | MPWR | 0.022% | 3.0% | 1258 |
| UCO@2004-01-02 | AROC | 0.021% | 2.9% | 1050 |
| CRVL@2004-01-02 | CRVL | 0.021% | 2.8% | 1258 |
| SPLK@2012-04-19 | SPLK | -0.020% | -2.8% | 933 |
| ODFL@2004-01-02 | ODFL | -0.020% | -2.7% | 1258 |
| RAME@2006-05-09 | HK | -0.020% | -2.7% | 257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -2.2% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 1.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | -1.7% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 1.6% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00087 | 119.6% | 0.1044% | 1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00110 | -82.8% | -0.0909% | -1.2% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00081 | 112.2% | 0.0908% | 1.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00118 | -75.5% | 0.0894% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.16 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **71,717**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
