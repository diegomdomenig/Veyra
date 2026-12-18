# r2_pr3_ivol_term_structure__xrev

Main score after removing the 5- and 21-session returns, cross-sectionally.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.04 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.04 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 13% / 144% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.20 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.04 | 0.10 |
| residual Sharpe after momentum and reversal | -0.04 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.16 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 1.10 | 1.94 |
| P&L t-stat, gross, unsmoothed | 0.10 | 0.29 |
| Sharpe, gross, best-net half-life | 0.02 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.39 |
| best-net half-life | 60 | 40 |
| style R² | 0.52 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.13 | **-0.04** | 0.13 | 0.02 | 0.11 |
| unsmoothed (h0) | 0.04 | -0.17 | 0.09 | 0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | 0.44 | -0.10 | -0.01 | 0.39 | 0.41 | -0.03 | 0.23 | -0.20 | -0.32 | -0.32 | -0.37 | -0.35 | 0.30 | 0.52 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 0.04 | -2.55% | 2.36% | 18.7% |
| 2 | -1.07 | -0.01 | -1.65% | 1.37% | 10.9% |
| 5 | -0.74 | 0.07 | -1.21% | 1.08% | 8.6% |
| 10 | -0.50 | 0.13 | -0.89% | 0.87% | 6.9% |
| 20 | -0.39 | 0.09 | -0.75% | 0.67% | 5.3% |
| 40 | -0.32 | 0.05 | -0.66% | 0.51% | 4.1% |
| 60 | -0.31 | 0.02 | -0.66% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | 0.01 | 0.05 | 0.09 | 0.07 | 0.05 | 0.05 | 0.03 | 0.03 | 0.00 | -0.01 | -0.00 | 0.01 | -0.01 | -0.00 | -0.02 | -0.02 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.27 | -1.23 | -0.02 | -2.49 | -0.67 | -1.18 |
| 2013 | 0.05 | -0.39 | -1.38 | -0.19 | -2.65 | 0.07 | -0.45 |
| 2014 | 0.20 | 0.59 | -0.34 | 0.23 | -2.04 | 0.40 | -0.12 |
| 2015 | -0.01 | 0.36 | -0.33 | -0.72 | -2.63 | 0.44 | 0.10 |
| 2016 | 0.18 | -1.45 | -2.14 | -1.10 | -2.97 | -1.84 | -2.18 |
| 2017 | 0.38 | 0.39 | -0.43 | 1.24 | -1.08 | -0.03 | -0.50 |
| 2018 | -0.01 | 0.54 | -0.24 | -0.74 | -2.96 | 0.81 | 0.44 |
| 2019 | 0.00 | 0.05 | -0.83 | -0.57 | -2.72 | -0.31 | -0.78 |
| 2020 | 0.49 | 1.44 | 1.08 | 2.05 | 1.02 | 1.26 | 1.05 |
| 2021 | -0.51 | -0.77 | -1.19 | -1.25 | -2.62 | -0.69 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.13

- Top 1% of name-days: 108% of the gross P&L (13% of the absolute contributions); top 10 names: 144%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.22%).
- Against the market: long side 0.52% a year (Sharpe 0.48), short side -0.24% (Sharpe -0.26; positive = its names lagged the market); long share 187%. Raw: long 8.35%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -182% | -0.41% | -0.42 | 0.33 |
| mid | 95% | 0.21% | 0.23 | 0.33 |
| high | 187% | 0.42% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.064% | 28.6% | 981 |
| STRP@2013-08-01 |  | 0.045% | 20.2% | 366 |
| OMI@2004-01-02 | OMI | 0.041% | 18.4% | 2366 |
| DXCM@2005-04-14 | DXCM | 0.039% | 17.2% | 2444 |
| ABMD@2004-01-02 | ABMD | 0.037% | 16.7% | 2515 |
| ENPH@2012-03-30 | ENPH | 0.035% | 15.6% | 787 |
| NFLX@2004-01-02 | NFLX | 0.034% | 15.2% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.034% | -15.0% | 1543 |
| TSLA@2010-06-29 | TSLA | 0.031% | 13.8% | 2444 |
| GMCR@2004-01-02 |  | 0.031% | 13.7% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00201 | 151.2% | 0.3034% | 13.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2581% | 11.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00111 | 172.2% | -0.1913% | -8.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00144 | 119.6% | -0.1728% | -7.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00096 | 170.8% | -0.1648% | -7.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00256 | -64.0% | -0.1641% | -7.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00128 | 121.7% | -0.1557% | -6.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00137 | 112.4% | 0.1540% | 6.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00154 | 98.0% | 0.1514% | 6.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00169 | 81.4% | 0.1378% | 6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -314% of the gross P&L (12% of the absolute contributions); top 10 names: 252%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.06%).
- Against the market: long side 0.55% a year (Sharpe 0.60), short side -0.48% (Sharpe -0.55; positive = its names lagged the market); long share 852%. Raw: long 8.42%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -800% | -0.46% | -0.51 | 0.33 |
| mid | 604% | 0.34% | 0.43 | 0.33 |
| high | 296% | 0.17% | 0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.056% | 98.0% | 981 |
| MGNX@2013-10-10 | MGNX | -0.034% | -60.6% | 1543 |
| DXCM@2005-04-14 | DXCM | 0.034% | 59.7% | 2444 |
| ENPH@2012-03-30 | ENPH | 0.033% | 58.2% | 787 |
| OSTK@2004-01-02 | OSTK | -0.031% | -55.1% | 2179 |
| OMI@2004-01-02 | OMI | 0.029% | 51.7% | 2366 |
| ACAD@2004-05-27 | ACAD | 0.029% | 51.4% | 2046 |
| RUBI@2014-04-02 | MGNI | -0.029% | -51.2% | 744 |
| KPTI@2013-11-06 | KPTI | 0.029% | 51.1% | 1498 |
| RH@2012-11-02 | RH | 0.028% | 49.0% | 1856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00124 | 230.9% | -0.2859% | -50.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00125 | 170.8% | -0.2138% | -37.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00144 | 145.0% | 0.2087% | 36.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1771% | -31.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00111 | 151.2% | 0.1683% | 29.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1495% | -26.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1421% | -25.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1366% | -24.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1336% | -23.5% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00200 | -64.7% | -0.1296% | -22.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.18 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **6,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
