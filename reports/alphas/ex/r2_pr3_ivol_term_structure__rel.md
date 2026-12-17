# r2_pr3_ivol_term_structure__rel

As the main one on industry-relative log returns (the old ivol's basis).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.10 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.09 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 378% / 13% / 700% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.06 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.18 | -0.12 |
| residual Sharpe after momentum and reversal | -0.10 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.02 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.86 | 1.22 |
| P&L t-stat, gross, unsmoothed | -0.52 | -0.38 |
| Sharpe, gross, best-net half-life | -0.00 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.40 |
| best-net half-life | 60 | 40 |
| style R² | 0.47 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.03 | **-0.10** | 0.13 | -0.00 | 0.11 |
| unsmoothed (h0) | -0.18 | -0.30 | 0.09 | 0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | 0.37 | -0.11 | 0.02 | 0.32 | 0.38 | -0.02 | 0.23 | -0.22 | -0.26 | -0.34 | -0.39 | -0.23 | 0.30 | 0.47 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | -0.18 | -2.79% | 2.28% | 18.1% |
| 2 | -1.22 | -0.16 | -1.84% | 1.36% | 10.8% |
| 5 | -0.86 | -0.04 | -1.38% | 1.07% | 8.5% |
| 10 | -0.60 | 0.03 | -1.05% | 0.86% | 6.8% |
| 20 | -0.45 | 0.03 | -0.86% | 0.66% | 5.2% |
| 40 | -0.36 | 0.01 | -0.73% | 0.51% | 4.0% |
| 60 | -0.34 | -0.00 | -0.70% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | -0.00 | 0.03 | 0.06 | 0.04 | 0.04 | 0.04 | 0.03 | 0.01 | -0.01 | -0.02 | -0.01 | 0.00 | -0.02 | -0.03 | -0.04 | -0.05 | -0.05 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | -0.47 | -1.45 | 0.17 | -2.29 | -1.38 | -1.92 |
| 2013 | 0.21 | 0.02 | -1.01 | 0.26 | -2.13 | 0.52 | -0.02 |
| 2014 | 0.06 | 0.75 | -0.14 | -0.02 | -2.12 | 1.11 | 0.59 |
| 2015 | -0.07 | -0.09 | -0.72 | -0.99 | -2.69 | 0.53 | 0.22 |
| 2016 | 0.15 | -1.52 | -2.17 | -1.47 | -3.28 | -1.72 | -2.02 |
| 2017 | 0.33 | 0.46 | -0.43 | 1.04 | -1.37 | -0.16 | -0.69 |
| 2018 | -0.03 | 0.68 | -0.16 | -0.60 | -2.77 | 0.93 | 0.51 |
| 2019 | -0.00 | -0.17 | -1.04 | -0.90 | -3.03 | -0.19 | -0.65 |
| 2020 | 0.34 | 0.87 | 0.52 | 0.93 | -0.08 | 0.93 | 0.72 |
| 2021 | -0.45 | -0.53 | -1.02 | -0.72 | -2.17 | -0.84 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.03

- Top 1% of name-days: 378% of the gross P&L (13% of the absolute contributions); top 10 names: 700%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.15% against 0.05%).
- Against the market: long side 0.61% a year (Sharpe 0.58), short side -0.51% (Sharpe -0.52; positive = its names lagged the market); long share 580%. Raw: long 8.41%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -558% | -0.30% | -0.33 | 0.32 |
| mid | 234% | 0.13% | 0.13 | 0.34 |
| high | 425% | 0.23% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.059% | 108.8% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.058% | 106.1% | 985 |
| STRP@2013-08-01 |  | 0.040% | 73.3% | 367 |
| DXCM@2005-04-14 | DXCM | 0.037% | 67.8% | 2517 |
| NABI@2004-01-02 | VXRT | 0.033% | 60.6% | 316 |
| GDOT@2010-07-22 | GDOT | 0.033% | 60.2% | 2425 |
| OMI@2004-01-02 | OMI | 0.032% | 58.8% | 2367 |
| ALNY@2004-05-28 | ALNY | 0.030% | 55.9% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.030% | 54.6% | 791 |
| WFR@2004-01-02 | SUNE | 0.030% | 54.1% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00132 | 229.0% | 0.3028% | 55.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00190 | 151.2% | 0.2870% | 52.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00136 | 170.8% | -0.2322% | -42.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2299% | 42.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00155 | 112.4% | 0.1747% | 32.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00143 | 119.6% | -0.1711% | -31.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00172 | 98.0% | 0.1686% | 31.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00194 | 84.4% | 0.1640% | 30.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00131 | 121.7% | -0.1596% | -29.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00163 | 96.0% | 0.1568% | 28.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 146% of the gross P&L (12% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.37% against -0.26%).
- Against the market: long side 0.37% a year (Sharpe 0.41), short side -0.60% (Sharpe -0.68; positive = its names lagged the market); long share -159%. Raw: long 8.19%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 210% | -0.55% | -0.64 | 0.33 |
| mid | -85% | 0.22% | 0.27 | 0.34 |
| high | -25% | 0.06% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.052% | -20.1% | 985 |
| OSTK@2004-01-02 | OSTK | -0.037% | 14.3% | 2181 |
| ACAD@2004-05-27 | ACAD | 0.036% | -14.0% | 2047 |
| AVII@2004-01-02 | SRPT | 0.034% | -13.0% | 2328 |
| DXCM@2005-04-14 | DXCM | 0.033% | -12.5% | 2517 |
| CRC@2014-12-01 | CRC | -0.032% | 12.1% | 745 |
| NVDA@2004-01-02 | NVDA | 0.031% | -11.9% | 2517 |
| KPTI@2013-11-06 | KPTI | 0.029% | -11.0% | 1499 |
| CCXI@2012-02-08 | CCXI | 0.028% | -10.8% | 285 |
| NABI@2004-01-02 | VXRT | 0.028% | -10.7% | 316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00125 | 170.8% | -0.2135% | 8.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00133 | 145.0% | 0.1923% | -7.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00083 | 229.0% | 0.1894% | -7.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1885% | 7.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1538% | -5.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1495% | 5.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1486% | 5.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00120 | 119.6% | -0.1431% | 5.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00135 | 98.0% | 0.1325% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1309% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.20 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
