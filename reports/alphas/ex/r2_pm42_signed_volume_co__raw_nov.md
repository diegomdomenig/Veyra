# r2_pm42_signed_volume_co__raw_nov

Control: the plain monthly sign balance of blocks 2-13 without volume.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.83 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0077 / 4.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.24 |
| residual Sharpe after momentum and reversal | 0.29 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.41 |
| rank IC x 100 | 0.73 | 0.97 |
| IC t-stat | 4.83 | 4.87 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.76 |
| Sharpe, gross, best-net half-life | 0.46 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.29** | 0.86 | 0.01 | 0.91 |
| unsmoothed (h0) | 0.34 | -0.03 | 0.68 | -0.00 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.14 | 0.02 | -0.03 | -0.03 | 0.91 | -0.03 | 0.43 | 0.16 | -0.37 | -0.37 | -0.26 | -0.29 | 0.29 | 0.88 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 0.34 | -6.93% | 7.79% | 61.8% |
| 2 | -0.43 | 0.35 | -1.62% | 2.71% | 21.5% |
| 5 | -0.03 | 0.38 | -0.12% | 1.39% | 11.0% |
| 10 | 0.14 | 0.41 | 0.55% | 0.83% | 6.6% |
| 20 | 0.22 | 0.42 | 0.90% | 0.54% | 4.3% |
| 40 | 0.27 | 0.43 | 1.10% | 0.40% | 3.2% |
| 60 | 0.30 | 0.46 | 1.24% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.71 | 0.73 | 0.73 | 0.70 | 0.68 | 0.70 | 0.65 | 0.71 | 0.73 | 0.71 | 0.74 | 0.76 | 0.77 | 0.72 | 0.71 | 0.71 | 0.68 | 0.72 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.19 | -0.01 | -0.39 | -3.90 | 0.19 | -0.01 |
| 2013 | 0.62 | 0.53 | 0.31 | 0.53 | -2.98 | 0.53 | 0.31 |
| 2014 | 0.50 | -0.25 | -0.50 | 0.05 | -3.85 | -0.25 | -0.50 |
| 2015 | 1.47 | 1.40 | 1.26 | 1.05 | -1.07 | 1.40 | 1.26 |
| 2016 | 0.03 | -1.22 | -1.38 | -0.71 | -3.71 | -1.22 | -1.38 |
| 2017 | 0.94 | 1.30 | 1.13 | 1.01 | -1.73 | 1.30 | 1.13 |
| 2018 | 0.87 | 0.79 | 0.62 | 0.85 | -1.76 | 0.79 | 0.62 |
| 2019 | 0.48 | -0.07 | -0.20 | -0.02 | -2.48 | -0.07 | -0.20 |
| 2020 | 0.82 | 0.53 | 0.42 | 0.02 | -1.53 | 0.53 | 0.42 |
| 2021 | 1.27 | 1.13 | 1.00 | 0.96 | -1.25 | 1.13 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -75% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.86% against 1.85%).
- Against the market: long side 1.02% a year (Sharpe 0.44), short side 0.83% (Sharpe 0.43; positive = its names lagged the market); long share 55%. Raw: long 8.89%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.34% | 0.26 | 0.32 |
| mid | 58% | 1.07% | 0.62 | 0.34 |
| high | 24% | 0.44% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.048% | 2.6% | 695 |
| AVII@2004-01-02 | SRPT | 0.046% | 2.5% | 2328 |
| PCYC@2004-01-02 |  | 0.046% | 2.5% | 857 |
| ENPH@2012-03-30 | ENPH | 0.040% | 2.2% | 989 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.1% | 1407 |
| CTRN@2005-05-18 | CTRN | 0.036% | 1.9% | 2517 |
| TUP@2004-01-02 | TUP | 0.036% | 1.9% | 2368 |
| NVDA@2004-01-02 | NVDA | 0.035% | 1.9% | 2517 |
| MOXC@2016-11-15 | MOXC | -0.035% | -1.9% | 85 |
| BLDP@2004-01-02 | BLDP | 0.035% | 1.9% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2682% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00142 | 145.0% | 0.2065% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1753% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00156 | 110.5% | 0.1723% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00167 | 97.6% | -0.1631% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00081 | 199.7% | 0.1617% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00210 | 70.5% | 0.1482% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1460% | -0.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00196 | 73.9% | 0.1450% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00129 | 108.0% | 0.1394% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -117% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.13% against 1.11%).
- Against the market: long side 0.65% a year (Sharpe 0.37), short side 0.46% (Sharpe 0.29; positive = its names lagged the market); long share 58%. Raw: long 8.52%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.06 | 0.33 |
| mid | 73% | 0.82% | 0.59 | 0.34 |
| high | 20% | 0.23% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.039% | -3.5% | 1951 |
| AXSM@2015-11-19 | AXSM | 0.035% | 3.2% | 695 |
| MBI@2004-01-02 | MBI | -0.033% | -3.0% | 2517 |
| PCYC@2004-01-02 |  | 0.032% | 2.9% | 857 |
| OMER@2009-10-08 | OMER | -0.032% | -2.8% | 1742 |
| AVII@2004-01-02 | SRPT | 0.030% | 2.7% | 2328 |
| MGNX@2013-10-10 | MGNX | -0.030% | -2.7% | 1742 |
| AEGR@2010-10-22 | AEGR | 0.029% | 2.6% | 817 |
| PTCT@2013-06-20 | PTCT | 0.028% | 2.5% | 1826 |
| FLR@2004-01-02 | FLR | -0.027% | -2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00107 | 295.4% | -0.3172% | -2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2070% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00148 | 130.0% | -0.1930% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1726% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1347% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00122 | 109.7% | -0.1343% | -1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00148 | -89.9% | 0.1334% | 1.2% | yes |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00160 | -81.2% | -0.1297% | -1.2% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00123 | 103.9% | 0.1274% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00175 | 70.5% | 0.1238% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.84 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **37,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
