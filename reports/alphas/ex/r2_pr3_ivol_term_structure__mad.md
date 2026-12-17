# r2_pr3_ivol_term_structure__mad

Minus ln of the ratio of mean absolute residuals (21 vs 252 before it).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.08 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.03 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 13% / 416% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.39% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.03 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.09 | -0.10 |
| residual Sharpe after momentum and reversal | -0.08 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.01 |
| rank IC x 100 | 0.11 | 0.23 |
| IC t-stat | 1.50 | 2.95 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.33 |
| Sharpe, gross, best-net half-life | 0.03 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.35 |
| best-net half-life | 60 | 40 |
| style R² | 0.59 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.05 | **-0.08** | 0.19 | -0.03 | 0.18 |
| unsmoothed (h0) | -0.09 | -0.22 | 0.13 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.14 | 0.41 | -0.09 | 0.01 | 0.32 | 0.51 | -0.01 | 0.28 | -0.18 | -0.28 | -0.36 | -0.44 | -0.23 | 0.35 | 0.59 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | -0.09 | -3.13% | 2.73% | 21.7% |
| 2 | -1.11 | -0.08 | -1.84% | 1.46% | 11.5% |
| 5 | -0.74 | 0.01 | -1.34% | 1.11% | 8.8% |
| 10 | -0.52 | 0.05 | -1.04% | 0.89% | 7.1% |
| 20 | -0.38 | 0.04 | -0.84% | 0.69% | 5.5% |
| 40 | -0.29 | 0.04 | -0.68% | 0.54% | 4.2% |
| 60 | -0.26 | 0.03 | -0.65% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.04 | 0.06 | 0.08 | 0.06 | 0.05 | 0.05 | 0.04 | 0.02 | -0.01 | -0.02 | -0.00 | 0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.78 | -1.76 | -0.07 | -2.98 | -1.13 | -1.64 |
| 2013 | 0.08 | 0.20 | -0.87 | 0.10 | -2.95 | 0.79 | 0.27 |
| 2014 | 0.22 | 0.65 | -0.21 | 0.08 | -2.31 | 0.83 | 0.35 |
| 2015 | 0.09 | 0.17 | -0.41 | -0.64 | -2.55 | 0.39 | 0.13 |
| 2016 | 0.09 | -2.52 | -3.16 | -2.12 | -4.18 | -2.73 | -3.02 |
| 2017 | 0.33 | 0.17 | -0.64 | 1.07 | -1.66 | 0.20 | -0.22 |
| 2018 | 0.03 | 0.69 | -0.07 | -0.43 | -2.88 | 1.10 | 0.74 |
| 2019 | 0.05 | -0.75 | -1.62 | -1.20 | -3.82 | -0.26 | -0.67 |
| 2020 | 0.62 | 1.69 | 1.40 | 1.65 | 0.71 | 1.43 | 1.26 |
| 2021 | -0.51 | -0.87 | -1.33 | -1.12 | -2.72 | -1.10 | -1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.05

- Top 1% of name-days: 94% of the gross P&L (13% of the absolute contributions); top 10 names: 416%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.07% against 0.10%).
- Against the market: long side 0.45% a year (Sharpe 0.40), short side -0.31% (Sharpe -0.28; positive = its names lagged the market); long share 305%. Raw: long 8.26%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -462% | -0.46% | -0.47 | 0.32 |
| mid | 111% | 0.11% | 0.11 | 0.33 |
| high | 451% | 0.45% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.071% | 70.7% | 985 |
| STRP@2013-08-01 |  | 0.053% | 53.1% | 366 |
| OMI@2004-01-02 | OMI | 0.046% | 45.7% | 2367 |
| SEDG@2015-03-26 | SEDG | 0.039% | 38.6% | 1250 |
| DXCM@2005-04-14 | DXCM | 0.038% | 37.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.036% | 35.8% | 790 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 34.6% | 2331 |
| AVII@2004-01-02 | SRPT | 0.034% | 33.6% | 2328 |
| NABI@2004-01-02 | VXRT | 0.033% | 33.2% | 316 |
| GEB@2004-01-02 | INO | 0.033% | 33.1% | 1106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00238 | 151.2% | 0.3594% | 35.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00110 | 229.0% | 0.2515% | 25.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00169 | 119.6% | -0.2021% | -20.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00165 | 112.4% | 0.1858% | 18.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00107 | 168.1% | 0.1798% | 18.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00147 | 121.7% | -0.1786% | -17.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00286 | -57.8% | -0.1652% | -16.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00201 | 81.4% | 0.1639% | 16.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1538% | 15.4% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | 0.00289 | 49.8% | 0.1439% | 14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 264% of the gross P&L (12% of the absolute contributions); top 10 names: -190%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.20% against -0.15%).
- Against the market: long side 0.30% a year (Sharpe 0.32), short side -0.42% (Sharpe -0.45; positive = its names lagged the market); long share -245%. Raw: long 8.13%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 311% | -0.46% | -0.50 | 0.32 |
| mid | -163% | 0.24% | 0.27 | 0.33 |
| high | -48% | 0.07% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.071% | -48.5% | 985 |
| OSTK@2004-01-02 | OSTK | -0.041% | 27.9% | 2181 |
| NABI@2004-01-02 | VXRT | 0.035% | -23.6% | 316 |
| DXCM@2005-04-14 | DXCM | 0.035% | -23.6% | 2517 |
| OMI@2004-01-02 | OMI | 0.033% | -22.5% | 2367 |
| VSTO@2015-02-10 | VSTO | 0.033% | -22.3% | 1292 |
| NVDA@2004-01-02 | NVDA | 0.029% | -19.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.028% | -19.5% | 790 |
| RAD@2004-01-02 | RAD | 0.028% | -19.3% | 1488 |
| RH@2012-11-02 | RH | 0.028% | -19.1% | 1856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00122 | 170.8% | -0.2091% | 14.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00136 | 151.2% | 0.2055% | -14.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1600% | -11.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1577% | -10.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00132 | 119.6% | -0.1573% | 10.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1564% | 10.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00114 | 121.7% | -0.1384% | 9.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00122 | 112.4% | 0.1367% | -9.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00209 | 64.9% | 0.1355% | -9.3% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00207 | -64.7% | -0.1339% | 9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.29 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
