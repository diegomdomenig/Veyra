# r2_pr3_ivol_term_structure__xrev

Main score after removing the 5- and 21-session returns, cross-sectionally.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.01 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.05 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 13% / 113% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.28 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.05 | 0.13 |
| residual Sharpe after momentum and reversal | 0.01 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.19 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 1.08 | 1.87 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.37 |
| Sharpe, gross, best-net half-life | 0.11 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.26 |
| best-net half-life | 60 | 40 |
| style R² | 0.51 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.18 | **0.01** | 0.13 | 0.02 | 0.12 |
| unsmoothed (h0) | 0.05 | -0.16 | 0.09 | 0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | 0.44 | -0.12 | -0.01 | 0.39 | 0.42 | -0.03 | 0.23 | -0.22 | -0.24 | -0.31 | -0.38 | -0.22 | 0.31 | 0.51 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.05 | -2.53% | 2.36% | 18.7% |
| 2 | -1.06 | 0.00 | -1.62% | 1.38% | 10.9% |
| 5 | -0.71 | 0.10 | -1.16% | 1.08% | 8.6% |
| 10 | -0.45 | 0.18 | -0.80% | 0.87% | 6.9% |
| 20 | -0.31 | 0.16 | -0.60% | 0.67% | 5.3% |
| 40 | -0.23 | 0.14 | -0.48% | 0.51% | 4.1% |
| 60 | -0.22 | 0.11 | -0.47% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | 0.00 | 0.04 | 0.09 | 0.06 | 0.05 | 0.04 | 0.01 | 0.01 | -0.01 | -0.02 | -0.01 | 0.00 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.14 | -0.76 | 0.31 | -2.08 | -0.23 | -0.70 |
| 2013 | 0.10 | -0.08 | -1.08 | 0.01 | -2.43 | 0.48 | -0.04 |
| 2014 | 0.17 | 0.88 | -0.06 | 0.36 | -1.91 | 0.82 | 0.30 |
| 2015 | -0.09 | 0.06 | -0.64 | -1.08 | -2.99 | 0.25 | -0.10 |
| 2016 | 0.17 | -1.53 | -2.23 | -1.11 | -2.98 | -1.94 | -2.27 |
| 2017 | 0.36 | 0.35 | -0.46 | 1.17 | -1.16 | -0.13 | -0.59 |
| 2018 | -0.01 | 0.42 | -0.37 | -0.88 | -3.10 | 0.76 | 0.39 |
| 2019 | 0.01 | 0.04 | -0.82 | -0.70 | -2.85 | -0.18 | -0.65 |
| 2020 | 0.46 | 1.52 | 1.15 | 2.06 | 1.04 | 1.37 | 1.16 |
| 2021 | -0.49 | -0.63 | -1.05 | -1.10 | -2.47 | -0.54 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.18

- Top 1% of name-days: 98% of the gross P&L (13% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against 0.32%).
- Against the market: long side 0.64% a year (Sharpe 0.58), short side -0.27% (Sharpe -0.28; positive = its names lagged the market); long share 172%. Raw: long 8.44%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -132% | -0.42% | -0.43 | 0.32 |
| mid | 97% | 0.31% | 0.33 | 0.34 |
| high | 135% | 0.43% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.071% | 22.5% | 2327 |
| NVAX@2004-01-02 | NVAX | 0.064% | 20.2% | 981 |
| STRP@2013-08-01 |  | 0.046% | 14.6% | 366 |
| OMI@2004-01-02 | OMI | 0.041% | 12.9% | 2366 |
| DXCM@2005-04-14 | DXCM | 0.038% | 12.0% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.035% | 11.1% | 787 |
| NFLX@2004-01-02 | NFLX | 0.035% | 11.1% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.034% | -10.7% | 1543 |
| GMCR@2004-01-02 |  | 0.031% | 9.8% | 1068 |
| TSLA@2010-06-29 | TSLA | 0.031% | 9.7% | 2444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00173 | 199.7% | 0.3447% | 10.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00205 | 151.2% | 0.3097% | 9.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00177 | 145.0% | 0.2560% | 8.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00107 | 229.0% | 0.2441% | 7.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00145 | 119.6% | -0.1740% | -5.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00256 | -64.0% | -0.1636% | -5.2% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00281 | -57.8% | -0.1623% | -5.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00129 | 121.7% | -0.1570% | -5.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00158 | 98.0% | 0.1547% | 4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1499% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: 194%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.08%).
- Against the market: long side 0.56% a year (Sharpe 0.61), short side -0.48% (Sharpe -0.54; positive = its names lagged the market); long share 676%. Raw: long 8.41%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -616% | -0.48% | -0.54 | 0.32 |
| mid | 543% | 0.42% | 0.51 | 0.33 |
| high | 173% | 0.13% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.056% | 72.2% | 981 |
| AVII@2004-01-02 | SRPT | 0.037% | 47.8% | 2327 |
| MGNX@2013-10-10 | MGNX | -0.034% | -43.8% | 1543 |
| ENPH@2012-03-30 | ENPH | 0.034% | 43.5% | 787 |
| OSTK@2004-01-02 | OSTK | -0.033% | -42.3% | 2179 |
| DXCM@2005-04-14 | DXCM | 0.032% | 41.4% | 2517 |
| OSUR@2004-01-02 | OSUR | -0.030% | -38.5% | 1361 |
| OMI@2004-01-02 | OMI | 0.029% | 38.0% | 2366 |
| ACAD@2004-05-27 | ACAD | 0.029% | 38.0% | 2046 |
| KPTI@2013-11-06 | KPTI | 0.029% | 37.2% | 1497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2883% | -37.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00110 | 199.7% | 0.2189% | 28.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00142 | 145.0% | 0.2065% | 26.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00120 | 170.8% | -0.2043% | -26.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00113 | 151.2% | 0.1702% | 22.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00099 | 146.0% | -0.1444% | -18.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1364% | -17.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1363% | -17.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1357% | -17.6% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00204 | -64.7% | -0.1322% | -17.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.21 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
