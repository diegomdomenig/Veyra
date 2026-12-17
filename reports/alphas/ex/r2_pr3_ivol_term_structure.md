# r2_pr3_ivol_term_structure

Minus ln(iv_21 / iv_252 before it): residual volatility against its own norm.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.05 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.05 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 13% / 140% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.16 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.00 | 0.02 |
| residual Sharpe after momentum and reversal | 0.05 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.08 |
| rank IC x 100 | 0.10 | 0.16 |
| IC t-stat | 1.31 | 2.10 |
| P&L t-stat, gross, unsmoothed | 0.00 | 0.05 |
| Sharpe, gross, best-net half-life | 0.07 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.32 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.17 | **0.05** | 0.13 | -0.00 | 0.11 |
| unsmoothed (h0) | 0.00 | -0.12 | 0.09 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.40 | -0.11 | 0.00 | 0.36 | 0.42 | -0.01 | 0.24 | -0.22 | -0.25 | -0.33 | -0.40 | -0.22 | 0.30 | 0.50 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | 0.00 | -2.49% | 2.24% | 17.8% |
| 2 | -0.99 | 0.03 | -1.57% | 1.36% | 10.8% |
| 5 | -0.66 | 0.12 | -1.12% | 1.07% | 8.5% |
| 10 | -0.44 | 0.17 | -0.81% | 0.87% | 6.9% |
| 20 | -0.32 | 0.14 | -0.64% | 0.67% | 5.3% |
| 40 | -0.26 | 0.10 | -0.54% | 0.51% | 4.1% |
| 60 | -0.25 | 0.07 | -0.54% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.03 | 0.05 | 0.09 | 0.06 | 0.06 | 0.05 | 0.03 | 0.03 | -0.00 | -0.01 | -0.00 | 0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.05 | -0.87 | 0.30 | -2.02 | -0.42 | -0.90 |
| 2013 | 0.11 | -0.09 | -1.09 | 0.04 | -2.31 | 0.47 | -0.04 |
| 2014 | 0.14 | 0.87 | -0.02 | 0.15 | -1.89 | 0.96 | 0.45 |
| 2015 | -0.02 | -0.01 | -0.65 | -0.95 | -2.68 | 0.27 | -0.03 |
| 2016 | 0.19 | -1.54 | -2.21 | -1.23 | -3.02 | -1.92 | -2.24 |
| 2017 | 0.37 | 0.29 | -0.51 | 1.17 | -1.09 | -0.23 | -0.70 |
| 2018 | 0.01 | 0.52 | -0.26 | -0.87 | -2.98 | 0.81 | 0.44 |
| 2019 | 0.00 | -0.43 | -1.30 | -0.96 | -3.08 | -0.41 | -0.86 |
| 2020 | 0.47 | 1.49 | 1.16 | 1.63 | 0.70 | 1.34 | 1.13 |
| 2021 | -0.42 | -0.46 | -0.90 | -0.64 | -1.95 | -0.64 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.17

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: 140%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.08% against 0.31%).
- Against the market: long side 0.70% a year (Sharpe 0.61), short side -0.33% (Sharpe -0.35; positive = its names lagged the market); long share 191%. Raw: long 8.50%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -128% | -0.40% | -0.40 | 0.32 |
| mid | 89% | 0.28% | 0.29 | 0.34 |
| high | 139% | 0.43% | 0.46 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.069% | 22.3% | 985 |
| AVII@2004-01-02 | SRPT | 0.065% | 20.7% | 2328 |
| STRP@2013-08-01 |  | 0.046% | 14.9% | 366 |
| OMI@2004-01-02 | OMI | 0.044% | 14.3% | 2367 |
| DXCM@2005-04-14 | DXCM | 0.039% | 12.4% | 2517 |
| NABI@2004-01-02 | VXRT | 0.037% | 11.8% | 316 |
| AMC@2013-12-18 | AMC | 0.036% | 11.7% | 1292 |
| NFLX@2004-01-02 | NFLX | 0.035% | 11.1% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.034% | 11.0% | 790 |
| GEB@2004-01-02 | INO | 0.030% | 9.7% | 1106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00206 | 151.2% | 0.3112% | 10.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00148 | 199.7% | 0.2951% | 9.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00127 | 229.0% | 0.2901% | 9.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00175 | 145.0% | 0.2538% | 8.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00157 | 119.6% | -0.1878% | -6.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00258 | -64.0% | -0.1654% | -5.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00132 | 121.7% | -0.1612% | -5.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00093 | 170.8% | -0.1581% | -5.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00164 | 95.2% | 0.1559% | 5.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00331 | 46.8% | 0.1549% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: -16122% of the gross P&L (12% of the absolute contributions); top 10 names: 16788%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.10% against 0.00%).
- Against the market: long side 0.54% a year (Sharpe 0.58), short side -0.51% (Sharpe -0.57; positive = its names lagged the market); long share 1725%. Raw: long 8.36%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38455% | -0.49% | -0.54 | 0.32 |
| mid | 26565% | 0.34% | 0.41 | 0.33 |
| high | 11990% | 0.15% | 0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | 4828.0% | 985 |
| OSTK@2004-01-02 | OSTK | -0.040% | -3123.6% | 2181 |
| AVII@2004-01-02 | SRPT | 0.036% | 2781.3% | 2328 |
| DXCM@2005-04-14 | DXCM | 0.034% | 2628.5% | 2517 |
| OMI@2004-01-02 | OMI | 0.033% | 2558.2% | 2367 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2507.0% | 1543 |
| KPTI@2013-11-06 | KPTI | 0.032% | 2468.7% | 1498 |
| ACAD@2004-05-27 | ACAD | 0.031% | 2391.3% | 2046 |
| RH@2012-11-02 | RH | 0.030% | 2384.7% | 1856 |
| NABI@2004-01-02 | VXRT | 0.030% | 2378.2% | 316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2716% | -2129.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00107 | 199.7% | 0.2141% | 1678.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00120 | 170.8% | -0.2058% | -1613.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00140 | 145.0% | 0.2030% | 1591.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00113 | 151.2% | 0.1716% | 1345.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00074 | 229.0% | 0.1693% | 1327.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1608% | -1260.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00117 | 119.6% | -0.1397% | -1095.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1378% | -1080.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00136 | 98.0% | 0.1334% | 1046.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.23 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
