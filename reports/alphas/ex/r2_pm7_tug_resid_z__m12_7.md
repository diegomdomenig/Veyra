# r2_pm7_tug_resid_z__m12_7

rk(Zi) - rk(Zo) over months 12-7.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 2.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.76% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.12 |
| residual Sharpe after momentum and reversal | 0.81 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.44 |
| rank IC x 100 | 0.21 | 0.33 |
| IC t-stat | 2.77 | 2.76 |
| P&L t-stat, gross, unsmoothed | 1.47 | 0.35 |
| Sharpe, gross, best-net half-life | 0.79 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.81** | 0.05 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.51 | 0.44 | 0.07 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.22 | 0.04 | -0.02 | -0.29 | 0.16 | 0.10 | 0.03 | 0.12 | -0.02 | -0.04 | 0.11 | 0.01 | -0.14 | 0.19 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.51 | -0.75% | 1.28% | 10.1% |
| 2 | -0.06 | 0.51 | -0.10% | 0.63% | 5.0% |
| 5 | 0.09 | 0.56 | 0.13% | 0.47% | 3.7% |
| 10 | 0.19 | 0.61 | 0.29% | 0.39% | 3.1% |
| 20 | 0.28 | 0.67 | 0.43% | 0.34% | 2.7% |
| 40 | 0.38 | 0.75 | 0.57% | 0.31% | 2.5% |
| 60 | 0.43 | 0.79 | 0.64% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.22 | 0.22 | 0.22 | 0.23 | 0.25 | 0.25 | 0.26 | 0.26 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 | 0.30 | 0.30 | 0.29 | 0.30 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.06 | 1.69 | 1.73 | 0.65 | 2.06 | 1.69 |
| 2013 | 0.23 | 1.86 | 1.44 | 1.67 | 0.30 | 1.86 | 1.44 |
| 2014 | 0.09 | 0.58 | 0.13 | -0.08 | -1.27 | 0.58 | 0.13 |
| 2015 | 0.15 | -0.13 | -0.53 | 0.56 | -0.53 | -0.13 | -0.53 |
| 2016 | 0.02 | 2.26 | 1.86 | 1.29 | 0.14 | 2.26 | 1.86 |
| 2017 | 0.03 | 0.82 | 0.43 | 1.27 | -0.04 | 0.82 | 0.43 |
| 2018 | 0.73 | 2.37 | 1.97 | 2.08 | 0.98 | 2.37 | 1.97 |
| 2019 | 0.15 | -0.80 | -1.12 | -0.58 | -1.58 | -0.80 | -1.12 |
| 2020 | 0.04 | 0.07 | -0.26 | -0.91 | -1.60 | 0.07 | -0.26 |
| 2021 | 0.19 | 0.06 | -0.24 | 0.01 | -0.81 | 0.06 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -12% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.18% against 1.19%).
- Against the market: long side 0.43% a year (Sharpe 0.52), short side 0.76% (Sharpe 0.85; positive = its names lagged the market); long share 36%. Raw: long 8.29%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 1.03% | 1.21 | 0.35 |
| mid | 14% | 0.17% | 0.20 | 0.33 |
| high | -0% | -0.00% | -0.00 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.053% | -4.5% | 525 |
| AVII@2004-01-02 | SRPT | -0.036% | -3.0% | 2328 |
| TGH@2007-10-10 | TGH | 0.035% | 3.0% | 2517 |
| APPY@2007-08-28 | RIOT | -0.035% | -3.0% | 439 |
| GME@2004-01-02 | GME | 0.035% | 2.9% | 2285 |
| W@2014-10-02 | W | 0.031% | 2.6% | 1574 |
| MU@2004-01-02 | MU | -0.030% | -2.6% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.030% | 2.5% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.029% | 2.5% | 903 |
| LPSN@2004-01-02 | LPSN | 0.029% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00191 | 145.0% | 0.2776% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 230.9% | -0.2050% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1781% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00120 | 146.0% | -0.1752% | -1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00147 | 109.7% | 0.1614% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1515% | -1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00176 | 85.8% | -0.1510% | -1.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00203 | 74.3% | -0.1507% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00074 | 199.7% | -0.1472% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00137 | 95.2% | -0.1304% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -18% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.74% against 0.78%).
- Against the market: long side 0.35% a year (Sharpe 0.43), short side 0.42% (Sharpe 0.48; positive = its names lagged the market); long share 46%. Raw: long 8.22%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.94% | 1.12 | 0.35 |
| mid | 22% | 0.17% | 0.21 | 0.33 |
| high | -43% | -0.33% | -0.40 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.042% | -5.4% | 525 |
| AVII@2004-01-02 | SRPT | -0.036% | -4.6% | 2328 |
| TGH@2007-10-10 | TGH | 0.034% | 4.3% | 2517 |
| TDSC@2004-01-02 | DDD | -0.033% | -4.2% | 2434 |
| LPSN@2004-01-02 | LPSN | 0.030% | 3.9% | 2517 |
| MU@2004-01-02 | MU | -0.028% | -3.6% | 2517 |
| X@2004-01-02 | X | 0.028% | 3.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.027% | -3.4% | 2331 |
| NAV@2004-01-02 |  | 0.026% | 3.3% | 2411 |
| CYTK@2004-04-29 | CYTK | 0.024% | 3.1% | 1155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1950% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1895% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00128 | 145.0% | 0.1852% | 2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00119 | 120.1% | 0.1423% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00066 | 193.5% | -0.1279% | -1.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00161 | 74.3% | -0.1200% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1135% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00055 | 199.7% | -0.1104% | -1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00116 | 91.1% | -0.1054% | -1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00100 | 103.9% | -0.1040% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.15 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **18,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
