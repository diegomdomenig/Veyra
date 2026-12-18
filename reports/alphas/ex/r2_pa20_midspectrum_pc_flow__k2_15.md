# r2_pa20_midspectrum_pc_flow__k2_15

__k2_15_1530 at the catalogue's timing (2 full sessions to t-1): does the main-factor continuation need the partial day?.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 16% / 7% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 12.2% |
| cost-model cost a year | 5.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.65% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.23 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.23 |
| residual Sharpe after momentum and reversal | 0.59 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.21 |
| rank IC x 100 | -0.09 | -0.04 |
| IC t-stat | -0.56 | -0.18 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.68 |
| Sharpe, gross, best-net half-life | 0.44 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.59** | 0.46 | -0.27 | 0.42 |
| unsmoothed (h0) | 0.08 | 0.45 | 0.02 | -0.38 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.24 | 0.05 | 0.11 | -0.04 | -0.05 | 0.52 | 0.26 | 0.32 | 0.17 | -0.32 | -0.34 | -0.27 | -0.26 | 0.22 | 0.46 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.68 | 0.08 | -12.15% | 12.18% | 96.7% |
| 2 | -2.16 | -0.01 | -7.38% | 7.10% | 56.3% |
| 5 | -1.41 | 0.06 | -4.84% | 4.81% | 38.2% |
| 10 | -0.92 | 0.16 | -3.18% | 3.47% | 27.5% |
| 20 | -0.52 | 0.28 | -1.78% | 2.48% | 19.7% |
| 40 | -0.22 | 0.37 | -0.75% | 1.80% | 14.3% |
| 60 | -0.06 | 0.44 | -0.21% | 1.53% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.25 | -0.01 | 0.12 | 0.01 | 0.09 | 0.13 | 0.14 | 0.11 | 0.02 | -0.01 | -0.07 | 0.10 | 0.27 | 0.07 | 0.02 | -0.17 | -0.23 | -0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.11 | -0.95 | 0.08 | -5.78 | -0.11 | -0.95 |
| 2013 | -0.43 | 0.41 | -0.60 | -0.30 | -7.57 | 0.41 | -0.60 |
| 2014 | 0.01 | 1.90 | 1.28 | 0.61 | -4.44 | 1.90 | 1.28 |
| 2015 | -0.34 | 1.63 | 1.30 | 0.10 | -3.95 | 1.63 | 1.30 |
| 2016 | 0.08 | -0.53 | -1.18 | -0.06 | -4.17 | -0.53 | -1.18 |
| 2017 | 0.71 | 0.48 | -0.13 | 0.95 | -3.70 | 0.48 | -0.13 |
| 2018 | 0.10 | 0.07 | -0.55 | 0.69 | -3.86 | 0.07 | -0.55 |
| 2019 | 0.29 | -0.56 | -1.14 | 0.79 | -3.10 | -0.56 | -1.14 |
| 2020 | -1.17 | 0.81 | 0.54 | -1.25 | -3.35 | 0.81 | 0.54 |
| 2021 | -0.07 | -0.28 | -0.76 | 0.50 | -2.54 | -0.28 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -7% of the gross P&L (16% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.61% against 1.57%).
- Against the market: long side 0.91% a year (Sharpe 0.41), short side 0.65% (Sharpe 0.34; positive = its names lagged the market); long share 58%. Raw: long 8.78%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.31% | 0.21 | 0.35 |
| mid | 36% | 0.56% | 0.37 | 0.34 |
| high | 44% | 0.70% | 0.47 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.074% | 4.7% | 958 |
| ICPT@2012-10-11 | ICPT | -0.063% | -4.0% | 2013 |
| BODY@2010-10-15 | BODY | -0.056% | -3.6% | 398 |
| BTAI@2018-03-08 | BTAI | 0.055% | 3.5% | 438 |
| TROX@2012-06-18 | TROX | 0.049% | 3.1% | 1650 |
| NABI@2004-01-02 | VXRT | 0.049% | 3.1% | 313 |
| AFFY@2006-12-15 | AFFY | 0.045% | 2.9% | 270 |
| SI@2019-11-07 | SI | -0.044% | -2.8% | 228 |
| BLNK@2018-02-14 | BLNK | -0.040% | -2.5% | 333 |
| CVM@2004-01-02 | CVM | 0.039% | 2.5% | 585 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01266 | 47.2% | 0.5970% | 3.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00211 | 281.1% | -0.5938% | -3.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00878 | 46.8% | 0.4107% | 2.6% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00808 | -48.6% | -0.3924% | -2.5% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00892 | 43.1% | -0.3841% | -2.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00980 | 37.5% | 0.3673% | 2.3% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00636 | 51.3% | -0.3262% | -2.1% |  |
| 2012-03-05 | BVSN@2004-01-02 | BVSN | 0.02379 | 12.9% | 0.3065% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00202 | 145.0% | 0.2924% | 1.9% |  |
| 2012-03-06 | BVSN@2004-01-02 | BVSN | 0.01933 | -14.0% | -0.2708% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 226% of the gross P&L (13% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.22% against 0.28%).
- Against the market: long side 0.22% a year (Sharpe 0.12), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 82%. Raw: long 8.11%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -125% | -0.34% | -0.23 | 0.35 |
| mid | 150% | 0.41% | 0.29 | 0.34 |
| high | 75% | 0.21% | 0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.053% | -19.4% | 2008 |
| W@2014-10-02 | W | 0.046% | 16.9% | 1572 |
| ENPH@2012-03-30 | ENPH | 0.038% | 13.8% | 957 |
| PVG@2012-01-12 | PVG | 0.035% | 12.6% | 1404 |
| SA@2004-04-20 | SA | 0.034% | 12.4% | 2389 |
| Z@2011-07-20 | Z | 0.033% | 12.1% | 2318 |
| MTW@2004-01-02 | MTW | 0.033% | 12.1% | 2408 |
| AG@2010-12-15 | AG | 0.033% | 11.9% | 2238 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 11.6% | 2325 |
| ABX@2004-01-02 | GOLD | 0.030% | 10.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00155 | 281.1% | -0.4351% | -15.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1813% | 6.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00100 | 172.2% | -0.1715% | -6.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00195 | 83.0% | 0.1621% | 5.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1557% | 5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1329% | -4.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00140 | 92.8% | -0.1297% | -4.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00210 | 60.8% | 0.1275% | 4.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00112 | 108.0% | 0.1207% | 4.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00158 | -75.5% | 0.1192% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.08 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **38,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
