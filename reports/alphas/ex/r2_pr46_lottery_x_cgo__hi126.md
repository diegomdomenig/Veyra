# r2_pr46_lottery_x_cgo__hi126

Lot x xr(gain against the 126-session high) (plateau).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -279% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 5.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 5.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.35 |
| residual Sharpe after momentum and reversal | 0.36 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.72 |
| rank IC x 100 | 0.33 | 0.32 |
| IC t-stat | 5.45 | 5.00 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.10 |
| Sharpe, gross, best-net half-life | 0.51 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.36** | 0.13 | 0.03 | 0.11 |
| unsmoothed (h0) | 0.43 | 0.41 | 0.07 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.37 | 0.12 | 0.01 | -0.26 | 0.26 | -0.07 | 0.14 | 0.36 | -0.05 | -0.03 | 0.27 | 0.08 | -0.02 | 0.42 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 0.43 | -2.53% | 2.93% | 23.2% |
| 2 | -0.72 | 0.38 | -1.10% | 1.44% | 11.4% |
| 5 | -0.47 | 0.33 | -0.74% | 1.01% | 8.0% |
| 10 | -0.25 | 0.38 | -0.41% | 0.77% | 6.1% |
| 20 | -0.05 | 0.44 | -0.09% | 0.58% | 4.6% |
| 40 | 0.09 | 0.49 | 0.15% | 0.46% | 3.6% |
| 60 | 0.14 | 0.51 | 0.26% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.29 | 0.28 | 0.28 | 0.26 | 0.25 | 0.22 | 0.22 | 0.22 | 0.24 | 0.22 | 0.19 | 0.21 | 0.22 | 0.26 | 0.25 | 0.26 | 0.28 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.61 | 0.14 | 1.28 | -1.29 | 0.61 | 0.14 |
| 2013 | 0.67 | 1.20 | 0.69 | 1.89 | -1.84 | 1.20 | 0.69 |
| 2014 | 0.64 | 1.00 | 0.58 | 2.37 | -0.27 | 1.00 | 0.58 |
| 2015 | 0.28 | 1.51 | 1.07 | 0.60 | -1.68 | 1.51 | 1.07 |
| 2016 | 0.32 | 0.59 | 0.20 | 0.87 | -1.28 | 0.59 | 0.20 |
| 2017 | 0.11 | -0.25 | -0.65 | -0.64 | -3.20 | -0.25 | -0.65 |
| 2018 | -0.01 | 1.14 | 0.73 | 0.28 | -2.49 | 1.14 | 0.73 |
| 2019 | 0.23 | -0.02 | -0.40 | -0.06 | -2.44 | -0.02 | -0.40 |
| 2020 | 0.12 | -0.28 | -0.60 | -1.01 | -2.32 | -0.28 | -0.60 |
| 2021 | 0.52 | 0.51 | 0.28 | 0.73 | -0.98 | 0.51 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -279% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.22% against 0.92%).
- Against the market: long side 0.29% a year (Sharpe 0.36), short side 0.63% (Sharpe 0.47; positive = its names lagged the market); long share 31%. Raw: long 8.15%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.53% | 0.40 | 0.32 |
| mid | 25% | 0.23% | 0.25 | 0.33 |
| high | 17% | 0.16% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.063% | -6.8% | 383 |
| AEGR@2010-10-22 | AEGR | 0.047% | 5.1% | 636 |
| MGNX@2013-10-10 | MGNX | -0.044% | -4.8% | 1560 |
| BE@2018-07-25 | BE | -0.044% | -4.8% | 430 |
| ITCI@2014-01-31 | ITCI | -0.041% | -4.5% | 1415 |
| CLVS@2011-11-16 | CLVS | 0.041% | 4.5% | 1731 |
| SOLR@2008-07-24 |  | 0.040% | 4.4% | 506 |
| DVAX@2004-02-19 | DVAX | 0.039% | 4.2% | 1009 |
| NVDA@2004-01-02 | NVDA | 0.039% | 4.2% | 2517 |
| HOME@2016-08-04 |  | -0.037% | -4.1% | 492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00203 | 151.2% | -0.3072% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00126 | 230.9% | -0.2910% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00143 | 193.5% | -0.2776% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00156 | 168.1% | -0.2630% | -2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00164 | 145.0% | -0.2373% | -2.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00227 | 95.1% | -0.2155% | -2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00196 | 95.9% | -0.1883% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00195 | 92.5% | -0.1804% | -2.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00206 | 86.9% | -0.1793% | -2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00228 | 76.3% | -0.1742% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -257% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.82% against 0.64%).
- Against the market: long side 0.51% a year (Sharpe 0.61), short side 0.13% (Sharpe 0.14; positive = its names lagged the market); long share 79%. Raw: long 8.39%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.25% | 0.23 | 0.32 |
| mid | 16% | 0.10% | 0.12 | 0.33 |
| high | 46% | 0.30% | 0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.034% | -5.3% | 2391 |
| CLVS@2011-11-16 | CLVS | 0.034% | 5.2% | 1731 |
| OAS@2010-06-17 | OAS | -0.033% | -5.2% | 1875 |
| OMER@2009-10-08 | OMER | -0.032% | -5.0% | 1560 |
| ITCI@2014-01-31 | ITCI | -0.032% | -5.0% | 1415 |
| LXU@2004-01-02 | LXU | -0.032% | -4.9% | 1592 |
| KRA@2009-12-17 | KRA | -0.031% | -4.8% | 2517 |
| UIS@2004-01-02 | UIS | 0.031% | 4.8% | 2517 |
| WLL@2004-01-02 | WLL | 0.031% | 4.7% | 2077 |
| PCR@2004-01-02 | TPC | -0.029% | -4.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2423% | -3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00117 | 170.8% | -0.2002% | -3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1936% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00106 | 172.2% | -0.1823% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00103 | 145.0% | -0.1498% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1443% | -2.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00210 | 65.2% | -0.1370% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1223% | 1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00143 | 85.3% | 0.1218% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00127 | 95.9% | -0.1214% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.40 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **28,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
