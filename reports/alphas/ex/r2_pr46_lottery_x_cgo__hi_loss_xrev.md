# r2_pr46_lottery_x_cgo__hi_loss_xrev

As __hi_loss, after removing the 5- and 21-session returns.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.62 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.82 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -137% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.41 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.25 | 0.09 |
| residual Sharpe after momentum and reversal | 0.62 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.52 |
| rank IC x 100 | 0.37 | 0.46 |
| IC t-stat | 4.81 | 4.36 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.25 |
| Sharpe, gross, best-net half-life | 0.67 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.70 | **0.62** | 0.07 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.25 | 0.24 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | -0.26 | 0.10 | -0.04 | -0.18 | 0.19 | -0.04 | 0.17 | 0.28 | 0.04 | 0.00 | 0.27 | 0.06 | -0.05 | 0.29 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.37 | 0.25 | -3.65% | 3.79% | 30.1% |
| 2 | -0.84 | 0.40 | -1.31% | 1.69% | 13.4% |
| 5 | -0.37 | 0.51 | -0.59% | 1.13% | 8.9% |
| 10 | -0.05 | 0.63 | -0.09% | 0.83% | 6.6% |
| 20 | 0.16 | 0.70 | 0.26% | 0.62% | 4.9% |
| 40 | 0.24 | 0.69 | 0.40% | 0.48% | 3.8% |
| 60 | 0.26 | 0.67 | 0.44% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.38 | 0.39 | 0.36 | 0.37 | 0.33 | 0.35 | 0.33 | 0.36 | 0.35 | 0.34 | 0.39 | 0.32 | 0.36 | 0.38 | 0.39 | 0.41 | 0.41 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.80 | 0.15 | 0.34 | -2.82 | 0.80 | 0.31 |
| 2013 | 0.60 | -0.74 | -1.47 | 0.65 | -3.08 | -0.83 | -1.35 |
| 2014 | 0.61 | 0.99 | 0.31 | 1.86 | -1.84 | 0.81 | 0.34 |
| 2015 | 0.41 | 1.89 | 1.28 | 0.68 | -2.35 | 1.91 | 1.47 |
| 2016 | 0.50 | 2.18 | 1.63 | 1.80 | -1.07 | 1.97 | 1.57 |
| 2017 | 0.09 | -0.70 | -1.30 | -1.16 | -4.29 | -0.01 | -0.43 |
| 2018 | 0.12 | 0.99 | 0.44 | 0.10 | -2.97 | 1.13 | 0.73 |
| 2019 | 0.39 | 0.60 | 0.06 | 0.62 | -2.17 | 0.10 | -0.30 |
| 2020 | 0.01 | 0.60 | 0.17 | -1.13 | -2.61 | 0.22 | -0.16 |
| 2021 | 0.63 | 0.38 | -0.04 | 0.47 | -2.21 | 0.56 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.70

- Top 1% of name-days: -137% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.27% against 1.13%).
- Against the market: long side 0.81% a year (Sharpe 0.51), short side 0.30% (Sharpe 0.16; positive = its names lagged the market); long share 73%. Raw: long 8.69%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.38% | 0.31 | 0.35 |
| mid | 45% | 0.51% | 0.52 | 0.33 |
| high | 22% | 0.24% | 0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.058% | -5.1% | 1560 |
| BLUE@2013-06-19 | BLUE | 0.047% | 4.2% | 1690 |
| UNFI@2004-01-02 | UNFI | 0.045% | 3.9% | 2517 |
| OAS@2010-06-17 | OAS | -0.044% | -3.9% | 1875 |
| MTDR@2012-02-02 | MTDR | -0.041% | -3.6% | 1812 |
| ABMD@2004-01-02 | ABMD | 0.040% | 3.5% | 2516 |
| NFLX@2004-01-02 | NFLX | -0.038% | -3.3% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.036% | 3.2% | 636 |
| HOME@2016-08-04 |  | -0.036% | -3.2% | 492 |
| X@2004-01-02 | X | -0.034% | -3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00159 | 230.9% | -0.3680% | -3.3% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00305 | 70.5% | 0.2146% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00138 | 121.7% | -0.1678% | -1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00136 | 120.1% | -0.1638% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1618% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00105 | 145.0% | -0.1524% | -1.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00130 | 106.0% | -0.1373% | -1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00143 | 95.1% | -0.1357% | -1.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00168 | 78.7% | 0.1326% | 1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00155 | 85.3% | 0.1322% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -174% of the gross P&L (12% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.52% against 0.39%).
- Against the market: long side 0.71% a year (Sharpe 0.46), short side -0.32% (Sharpe -0.20; positive = its names lagged the market); long share 183%. Raw: long 8.60%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.12% | 0.12 | 0.35 |
| mid | 54% | 0.21% | 0.24 | 0.33 |
| high | 15% | 0.06% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | -0.041% | -10.6% | 2517 |
| APA@2004-01-02 | APA | 0.039% | 10.0% | 2496 |
| EQT@2004-01-02 | EQT | -0.039% | -10.0% | 2517 |
| RAD@2004-01-02 | RAD | -0.037% | -9.6% | 1308 |
| OMI@2004-01-02 | OMI | -0.037% | -9.5% | 2367 |
| OAS@2010-06-17 | OAS | -0.037% | -9.4% | 1875 |
| NFLX@2004-01-02 | NFLX | -0.035% | -9.1% | 2517 |
| MTDR@2012-02-02 | MTDR | -0.034% | -8.8% | 1812 |
| WLL@2004-01-02 | WLL | 0.034% | 8.6% | 2077 |
| MNK@2013-07-01 | MNK | -0.030% | -7.8% | 1122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 230.9% | -0.2460% | -6.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00106 | 168.1% | 0.1784% | 4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1652% | -4.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1528% | 3.9% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00196 | 70.5% | 0.1379% | 3.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00165 | 83.0% | 0.1368% | 3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00066 | 193.5% | -0.1284% | -3.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00149 | 85.3% | 0.1275% | 3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00108 | 114.4% | 0.1233% | 3.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00150 | -81.4% | -0.1218% | -3.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.45 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **28,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
