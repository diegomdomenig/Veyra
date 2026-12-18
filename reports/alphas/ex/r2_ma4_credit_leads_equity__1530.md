# r2_ma4_credit_leads_equity__1530

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: 15:30 form: Bw(HYG purged of SPY and TLT) x today's 15:30 purged HYG move, orthogonal to the stock's industry-relative move to 15:30.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.12 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.04 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -189% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.52 |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -3.97 |
| annual return, net of 5 bps | -3.29% |
| daily turnover | 17.2% |
| cost-model cost a year | 6.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -1.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.38 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.38 |
| residual Sharpe after momentum and reversal | 0.12 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.38 |
| rank IC x 100 | -0.06 | 0.18 |
| IC t-stat | -0.73 | 1.44 |
| P&L t-stat, gross, unsmoothed | -0.33 | 1.19 |
| Sharpe, gross, best-net half-life | -0.47 | -0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.76 | -1.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.04 | **0.12** | -0.02 | -0.04 | 0.01 |
| unsmoothed (h0) | -0.10 | -0.03 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.10 | -0.12 | -0.03 | 0.07 | -0.05 | -0.08 | -0.03 | -0.12 | 0.08 | 0.08 | 0.06 | 0.10 | 0.06 | -0.12 | 0.06 | -1.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.89 | -0.10 | -12.35% | 11.94% | 94.8% |
| 2 | -4.52 | 0.04 | -8.39% | 8.22% | 65.2% |
| 5 | -3.69 | -0.29 | -6.73% | 5.98% | 47.4% |
| 10 | -3.25 | -0.54 | -5.92% | 4.73% | 37.5% |
| 20 | -2.48 | -0.38 | -4.42% | 3.51% | 27.8% |
| 40 | -1.92 | -0.40 | -3.57% | 2.58% | 20.5% |
| 60 | -1.76 | -0.47 | -3.29% | 2.17% | 17.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.02 | -0.03 | 0.00 | 0.16 | 0.15 | -0.08 | -0.10 | 0.04 | 0.06 | 0.04 | -0.15 | -0.33 | 0.01 | 0.08 | -0.20 | 0.01 | 0.06 | -0.22 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.70 | -7.05 | -0.61 | -10.60 | -0.19 | -0.92 |
| 2013 | -0.09 | -0.23 | -7.37 | 0.09 | -11.14 | 1.39 | -0.75 |
| 2014 | -0.12 | -0.05 | -7.17 | 0.21 | -9.42 | -0.23 | -1.77 |
| 2015 | -0.15 | -0.18 | -4.06 | -0.29 | -5.92 | -0.02 | -1.80 |
| 2016 | 0.02 | -0.19 | -3.44 | 0.65 | -3.94 | 0.74 | -0.15 |
| 2017 | -0.07 | 0.22 | -4.37 | -0.51 | -7.04 | 0.35 | -1.08 |
| 2018 | 0.12 | 2.58 | -3.88 | 1.09 | -7.10 | 0.31 | -1.80 |
| 2019 | 0.06 | 0.42 | -6.38 | 0.12 | -9.98 | -0.72 | -2.37 |
| 2020 | -0.22 | -0.41 | -3.32 | -1.13 | -6.04 | -2.34 | -3.36 |
| 2021 | -0.02 | -0.21 | -4.11 | -0.29 | -6.30 | -1.99 | -3.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.04

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.07%).
- Against the market: long side 0.74% a year (Sharpe 0.60), short side -0.67% (Sharpe -0.57; positive = its names lagged the market); long share 1036%. Raw: long 8.60%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -457% | -0.34% | -0.36 | 0.31 |
| mid | 274% | 0.20% | 0.23 | 0.33 |
| high | 282% | 0.21% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.053% | -71.3% | 1278 |
| JBLU@2004-01-02 | JBLU | 0.041% | 54.5% | 2434 |
| APPY@2007-08-28 | RIOT | 0.035% | 47.2% | 251 |
| GES@2004-01-02 | GES | -0.034% | -45.7% | 2517 |
| CWEI@2004-01-02 |  | -0.034% | -45.2% | 1340 |
| CLR@2007-05-15 | CLR | -0.033% | -43.5% | 2517 |
| NLS@2004-01-02 | NLS | -0.030% | -40.0% | 793 |
| GPI@2004-01-02 | GPI | -0.029% | -39.1% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.029% | -38.3% | 1595 |
| ASH@2004-01-02 | ASH | 0.024% | 32.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00522 | 74.1% | -0.3873% | -51.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00178 | 193.5% | -0.3441% | -46.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 230.9% | 0.2941% | 39.4% |  |
| 2012-09-20 | QSC@2004-01-02 | QCOR | -0.01847 | 15.1% | -0.2791% | -37.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00352 | -68.8% | 0.2423% | 32.5% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.00743 | 28.8% | -0.2143% | -28.7% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | 0.00713 | -29.0% | -0.2066% | -27.7% |  |
| 2021-02-19 | APPY@2007-08-28 | RIOT | 0.01305 | 15.0% | 0.1956% | 26.2% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | -0.00697 | -26.3% | 0.1832% | 24.6% |  |
| 2016-11-09 | CEMP@2012-02-03 | CEMP | 0.00896 | 19.5% | 0.1746% | 23.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -15% of the gross P&L (11% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.17% against -0.16%).
- Against the market: long side 0.70% a year (Sharpe 0.59), short side -0.86% (Sharpe -0.76; positive = its names lagged the market); long share -442%. Raw: long 8.59%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 150% | -0.24% | -0.26 | 0.31 |
| mid | -18% | 0.03% | 0.03 | 0.33 |
| high | -32% | 0.05% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | 27.4% | 2285 |
| HBHC@2004-01-02 | HWC | 0.039% | -24.7% | 2517 |
| MRO@2004-01-02 | MRO | 0.034% | -21.4% | 2454 |
| BECN@2004-09-23 | BECN | 0.030% | -19.0% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.029% | -18.5% | 1508 |
| VDSI@2004-01-02 | OSPN | -0.029% | 18.5% | 1803 |
| CIT@2009-12-10 | CIT | 0.028% | -17.3% | 2475 |
| MTZ@2004-01-02 | MTZ | 0.027% | -17.1% | 2517 |
| GVA@2004-01-02 | GVA | -0.027% | 17.0% | 2517 |
| MRC@2012-04-12 | MRC | 0.026% | -16.6% | 1445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00185 | 88.3% | 0.1636% | -10.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1606% | -10.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00119 | 134.8% | -0.1599% | 10.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1414% | 8.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00160 | -84.5% | 0.1355% | -8.5% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00181 | -60.9% | -0.1101% | 6.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00126 | -86.4% | -0.1091% | 6.9% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00142 | 74.1% | -0.1052% | 6.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00078 | 114.4% | 0.0895% | -5.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00097 | 91.1% | -0.0884% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.20 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **14,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
