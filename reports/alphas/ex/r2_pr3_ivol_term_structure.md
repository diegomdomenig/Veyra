# r2_pr3_ivol_term_structure

Minus ln(iv_21 / iv_252 before it): residual volatility against its own norm.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.01 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 13% / 161% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.09 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.01 | -0.01 |
| residual Sharpe after momentum and reversal | -0.01 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.06 |
| rank IC x 100 | 0.10 | 0.16 |
| IC t-stat | 1.35 | 2.17 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.02 |
| Sharpe, gross, best-net half-life | -0.02 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.43 |
| best-net half-life | 60 | 40 |
| style R² | 0.51 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.11 | **-0.01** | 0.13 | -0.00 | 0.11 |
| unsmoothed (h0) | -0.01 | -0.13 | 0.09 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.41 | -0.08 | -0.00 | 0.36 | 0.40 | -0.01 | 0.23 | -0.20 | -0.33 | -0.34 | -0.39 | -0.36 | 0.29 | 0.51 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | -0.01 | -2.50% | 2.24% | 17.8% |
| 2 | -1.01 | 0.01 | -1.59% | 1.36% | 10.8% |
| 5 | -0.70 | 0.09 | -1.17% | 1.07% | 8.5% |
| 10 | -0.49 | 0.11 | -0.91% | 0.87% | 6.9% |
| 20 | -0.39 | 0.06 | -0.79% | 0.67% | 5.3% |
| 40 | -0.35 | 0.01 | -0.73% | 0.51% | 4.0% |
| 60 | -0.34 | -0.02 | -0.73% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.03 | 0.06 | 0.09 | 0.08 | 0.06 | 0.06 | 0.04 | 0.04 | 0.01 | -0.01 | 0.01 | 0.02 | -0.01 | -0.01 | -0.03 | -0.03 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.29 | -1.25 | -0.03 | -2.42 | -0.74 | -1.26 |
| 2013 | 0.05 | -0.42 | -1.42 | -0.19 | -2.57 | 0.05 | -0.47 |
| 2014 | 0.18 | 0.52 | -0.38 | -0.01 | -2.07 | 0.45 | -0.07 |
| 2015 | 0.07 | 0.28 | -0.34 | -0.57 | -2.28 | 0.44 | 0.15 |
| 2016 | 0.19 | -1.47 | -2.13 | -1.25 | -3.03 | -1.85 | -2.16 |
| 2017 | 0.40 | 0.30 | -0.51 | 1.22 | -1.02 | -0.14 | -0.61 |
| 2018 | 0.01 | 0.65 | -0.12 | -0.71 | -2.81 | 0.86 | 0.50 |
| 2019 | -0.02 | -0.49 | -1.37 | -0.82 | -2.94 | -0.56 | -1.01 |
| 2020 | 0.52 | 1.43 | 1.09 | 1.67 | 0.74 | 1.23 | 1.02 |
| 2021 | -0.44 | -0.58 | -1.02 | -0.83 | -2.17 | -0.78 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.11

- Top 1% of name-days: 46% of the gross P&L (13% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.21%).
- Against the market: long side 0.58% a year (Sharpe 0.52), short side -0.32% (Sharpe -0.33; positive = its names lagged the market); long share 221%. Raw: long 8.41%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -187% | -0.39% | -0.40 | 0.33 |
| mid | 83% | 0.17% | 0.19 | 0.33 |
| high | 204% | 0.43% | 0.46 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.070% | 33.2% | 985 |
| STRP@2013-08-01 |  | 0.045% | 21.6% | 366 |
| OMI@2004-01-02 | OMI | 0.045% | 21.5% | 2367 |
| DXCM@2005-04-14 | DXCM | 0.040% | 18.8% | 2444 |
| AMC@2013-12-18 | AMC | 0.037% | 17.6% | 1292 |
| ABMD@2004-01-02 | ABMD | 0.036% | 17.3% | 2516 |
| NFLX@2004-01-02 | NFLX | 0.034% | 16.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.034% | 16.1% | 790 |
| RUBI@2014-04-02 | MGNI | -0.033% | -15.9% | 745 |
| GEB@2004-01-02 | INO | 0.031% | 14.7% | 1106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00201 | 151.2% | 0.3046% | 14.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2553% | 12.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00114 | 172.2% | -0.1968% | -9.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00155 | 119.6% | -0.1852% | -8.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1718% | -8.2% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00259 | -64.0% | -0.1660% | -7.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00132 | 121.7% | -0.1602% | -7.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00163 | 95.2% | 0.1552% | 7.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00136 | 112.4% | 0.1525% | 7.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00154 | 98.0% | 0.1508% | 7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 3043% of the gross P&L (12% of the absolute contributions); top 10 names: -1604%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.05% against -0.01%).
- Against the market: long side 0.51% a year (Sharpe 0.56), short side -0.49% (Sharpe -0.55; positive = its names lagged the market); long share 2336%. Raw: long 8.36%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5024% | -0.47% | -0.51 | 0.33 |
| mid | -2986% | 0.28% | 0.34 | 0.33 |
| high | -1938% | 0.18% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | -663.5% | 985 |
| OSTK@2004-01-02 | OSTK | -0.039% | 416.8% | 2181 |
| DXCM@2005-04-14 | DXCM | 0.035% | -381.8% | 2444 |
| OMI@2004-01-02 | OMI | 0.033% | -355.6% | 2367 |
| MGNX@2013-10-10 | MGNX | -0.033% | 350.7% | 1543 |
| KPTI@2013-11-06 | KPTI | 0.032% | -343.1% | 1500 |
| RUBI@2014-04-02 | MGNI | -0.032% | 341.6% | 745 |
| ACAD@2004-05-27 | ACAD | 0.030% | -327.6% | 2046 |
| ENPH@2012-03-30 | ENPH | 0.030% | -321.3% | 790 |
| RH@2012-11-02 | RH | 0.030% | -320.7% | 1856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2682% | 289.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00125 | 170.8% | -0.2136% | 230.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00141 | 145.0% | 0.2039% | -220.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00103 | 172.2% | -0.1773% | 191.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00111 | 151.2% | 0.1677% | -180.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1581% | 170.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00116 | 119.6% | -0.1386% | 149.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1365% | 147.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00135 | 98.0% | 0.1319% | -142.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00202 | 64.9% | 0.1311% | -141.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.21 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **6,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
