# r2_ma4_credit_leads_equity__baa_k1

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(-dBAA10Y; 1): the news known at the last decision only.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.92 |
| Sharpe, net, traded one session later | -1.18 |
| Sharpe, net of the cost model ($100M) | -3.76 |
| annual return, net of 5 bps | -2.11% |
| daily turnover | 19.6% |
| cost-model cost a year | 7.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.65 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.31 |
| residual Sharpe after momentum and reversal | 0.55 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.63 |
| rank IC x 100 | 0.15 | 0.10 |
| IC t-stat | 1.57 | 0.74 |
| P&L t-stat, gross, unsmoothed | 1.72 | 0.97 |
| Sharpe, gross, best-net half-life | 0.35 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.55** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.55 | 0.55 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.01 | 0.03 | 0.01 | -0.06 | 0.13 | 0.02 | 0.14 | -0.01 | -0.14 | -0.17 | -0.12 | -0.13 | 0.09 | 0.07 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.92 | 0.55 | -11.84% | 12.47% | 98.9% |
| 2 | -4.92 | 0.15 | -8.63% | 8.64% | 68.5% |
| 5 | -3.56 | 0.06 | -6.20% | 6.04% | 48.0% |
| 10 | -2.97 | -0.02 | -5.22% | 4.94% | 39.2% |
| 20 | -1.97 | 0.33 | -3.42% | 3.73% | 29.6% |
| 40 | -1.43 | 0.38 | -2.50% | 2.90% | 23.0% |
| 60 | -1.20 | 0.35 | -2.11% | 2.47% | 19.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.06 | 0.01 | 0.26 | 0.01 | 0.11 | 0.11 | -0.01 | -0.03 | -0.03 | -0.14 | 0.09 | -0.04 | 0.02 | -0.02 | 0.10 | 0.25 | -0.07 | -0.08 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.59 | -10.84 | -0.59 | -10.84 | 0.26 | -1.61 |
| 2013 | -0.13 | -0.88 | -11.61 | -0.88 | -11.61 | 0.95 | -2.36 |
| 2014 | -0.17 | -0.92 | -12.56 | -0.92 | -12.56 | 0.40 | -1.89 |
| 2015 | -0.39 | -0.42 | -8.18 | -0.42 | -8.18 | 2.48 | 1.82 |
| 2016 | 0.91 | 2.36 | -3.93 | 2.36 | -3.93 | -0.51 | -1.13 |
| 2017 | -0.14 | 0.22 | -10.39 | 0.22 | -10.39 | 0.80 | -1.50 |
| 2018 | 0.46 | 0.78 | -6.55 | 0.78 | -6.55 | 0.29 | -1.79 |
| 2019 | 0.21 | -0.29 | -6.78 | -0.29 | -6.78 | -0.69 | -2.28 |
| 2020 | 0.59 | 2.41 | -2.26 | 2.41 | -2.26 | 1.02 | 0.05 |
| 2021 | 0.30 | 0.50 | -7.71 | 0.50 | -7.71 | -1.25 | -3.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 14% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.93% against 0.86%).
- Against the market: long side 0.98% a year (Sharpe 0.82), short side -0.11% (Sharpe -0.09; positive = its names lagged the market); long share 113%. Raw: long 8.69%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.29 |
| mid | 72% | 0.62% | 0.84 | 0.30 |
| high | 26% | 0.22% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.030% | 3.5% | 2328 |
| AEL@2004-01-02 | AEL | -0.028% | -3.2% | 2328 |
| KRA@2009-12-17 | KRA | 0.025% | 2.9% | 2265 |
| CERN@2004-01-02 | CERN | 0.024% | 2.8% | 2328 |
| PNR@2004-01-02 | PNR | 0.024% | 2.8% | 2328 |
| DK@2006-05-04 | DK | -0.024% | -2.7% | 2328 |
| IBOC@2004-01-02 | IBOC | 0.023% | 2.7% | 2328 |
| Z@2011-07-20 | Z | -0.023% | -2.7% | 1870 |
| PCR@2004-01-02 | TPC | 0.023% | 2.7% | 2328 |
| MRO@2004-01-02 | MRO | -0.023% | -2.7% | 2268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00118 | 171.6% | -0.2021% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1285% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1263% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00124 | 92.7% | -0.1149% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00087 | 112.2% | 0.0981% | 1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00112 | 84.4% | -0.0944% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00045 | 193.5% | -0.0861% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00050 | 172.2% | 0.0860% | 1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00092 | -89.9% | 0.0826% | 1.0% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00088 | 92.6% | -0.0814% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.20 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **15,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
