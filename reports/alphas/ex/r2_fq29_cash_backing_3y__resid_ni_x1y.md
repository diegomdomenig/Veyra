# r2_fq29_cash_backing_3y__resid_ni_x1y

Rank of the main score less its fit on the ranks of 12-quarter net income / assets and the one-year score: what three years add at equal profitability.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.82 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.20 |
| residual Sharpe after momentum and reversal | 0.82 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.45 |
| rank IC x 100 | 0.07 | 0.13 |
| IC t-stat | 1.04 | 1.74 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.60 |
| Sharpe, gross, best-net half-life | 0.74 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.82** | 0.05 | -0.06 | 0.05 |
| unsmoothed (h0) | 0.45 | 0.50 | 0.05 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.14 | -0.00 | 0.04 | 0.03 | -0.01 | 0.11 | 0.16 | 0.09 | 0.04 | -0.11 | -0.26 | -0.12 | -0.15 | 0.11 | 0.11 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.45 | -0.04% | 0.39% | 3.1% |
| 2 | 0.07 | 0.51 | 0.10% | 0.32% | 2.6% |
| 5 | 0.13 | 0.55 | 0.17% | 0.31% | 2.4% |
| 10 | 0.17 | 0.58 | 0.22% | 0.29% | 2.3% |
| 20 | 0.23 | 0.63 | 0.30% | 0.28% | 2.2% |
| 40 | 0.30 | 0.69 | 0.40% | 0.27% | 2.1% |
| 60 | 0.36 | 0.74 | 0.48% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.12 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.07 | -0.54 | 0.17 | -0.43 | -0.07 | -0.54 |
| 2013 | -0.29 | -0.59 | -1.06 | -1.48 | -2.08 | -0.59 | -1.06 |
| 2014 | 0.24 | 1.56 | 1.15 | 0.83 | 0.29 | 1.56 | 1.15 |
| 2015 | 0.30 | 2.20 | 1.79 | 1.44 | 0.95 | 2.20 | 1.79 |
| 2016 | -0.02 | 0.31 | -0.03 | -0.37 | -0.80 | 0.31 | -0.03 |
| 2017 | 0.23 | 0.70 | 0.30 | 0.50 | -0.02 | 0.70 | 0.30 |
| 2018 | 0.06 | 1.45 | 1.02 | 0.95 | 0.41 | 1.45 | 1.02 |
| 2019 | -0.14 | -1.45 | -1.89 | -1.03 | -1.57 | -1.45 | -1.89 |
| 2020 | -0.10 | 0.37 | 0.05 | 0.50 | 0.10 | 0.37 | 0.05 |
| 2021 | 0.31 | 2.52 | 2.17 | 2.18 | 1.78 | 2.52 | 2.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.95% against 0.99%).
- Against the market: long side 0.44% a year (Sharpe 0.38), short side 0.54% (Sharpe 0.47; positive = its names lagged the market); long share 45%. Raw: long 8.31%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.16% | 0.18 | 0.33 |
| mid | 22% | 0.22% | 0.27 | 0.33 |
| high | 62% | 0.61% | 0.89 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.073% | 7.4% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.068% | -6.9% | 2426 |
| MED@2004-01-02 | MED | 0.054% | 5.4% | 2426 |
| WFR@2004-01-02 | SUNE | 0.053% | 5.4% | 671 |
| MRNA@2018-12-07 | MRNA | -0.048% | -4.9% | 525 |
| ABFS@2004-01-02 | ARCB | 0.046% | 4.6% | 2517 |
| BCEI@2011-12-15 |  | 0.043% | 4.4% | 1397 |
| ARWR@2004-09-03 | ARWR | 0.042% | 4.3% | 1429 |
| OMI@2004-01-02 | OMI | 0.042% | 4.2% | 2367 |
| NVAX@2004-01-02 | NVAX | 0.041% | 4.1% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00131 | 295.4% | 0.3865% | 3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00146 | 172.2% | -0.2520% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00130 | 170.8% | -0.2223% | -2.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00192 | 108.3% | 0.2079% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2024% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2012% | -2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00178 | 97.6% | -0.1740% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1695% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00119 | 121.7% | -0.1446% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00128 | 112.4% | 0.1438% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.58% against 0.59%).
- Against the market: long side 0.25% a year (Sharpe 0.21), short side 0.34% (Sharpe 0.29; positive = its names lagged the market); long share 42%. Raw: long 8.12%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.23% | 0.27 | 0.33 |
| mid | 3% | 0.02% | 0.02 | 0.33 |
| high | 57% | 0.34% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.070% | 11.7% | 2517 |
| WFR@2004-01-02 | SUNE | 0.051% | 8.7% | 671 |
| TSLA@2010-06-29 | TSLA | -0.049% | -8.3% | 2426 |
| CWEI@2004-01-02 |  | -0.049% | -8.3% | 1253 |
| MED@2004-01-02 | MED | 0.046% | 7.7% | 2426 |
| MGNX@2013-10-10 | MGNX | -0.044% | -7.4% | 1742 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 7.3% | 2331 |
| OMI@2004-01-02 | OMI | 0.043% | 7.3% | 2367 |
| EXAS@2004-01-02 | EXAS | -0.039% | -6.6% | 2430 |
| BCEI@2011-12-15 |  | 0.039% | 6.6% | 1397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2799% | 4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2774% | -4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00139 | 172.2% | -0.2389% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00129 | 170.8% | -0.2211% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00090 | 199.7% | -0.1795% | -3.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00164 | 108.3% | 0.1776% | 3.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00167 | 97.6% | -0.1634% | -2.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00153 | 92.4% | 0.1411% | 2.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00166 | 81.1% | 0.1349% | 2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00111 | 121.7% | -0.1349% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.02 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **52,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
