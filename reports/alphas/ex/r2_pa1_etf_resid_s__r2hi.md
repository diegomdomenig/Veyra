# r2_pa1_etf_resid_s__r2hi

PA1 only where the best-fit (SPY, ETF) R^2 is above 0.4: names an ETF can really hedge.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.67 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.95 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.50% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.94 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.79 | 0.83 |
| residual Sharpe after momentum and reversal | 0.67 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.94 |
| rank IC x 100 | 0.14 | 0.18 |
| IC t-stat | 1.70 | 2.09 |
| P&L t-stat, gross, unsmoothed | 1.88 | 2.13 |
| Sharpe, gross, best-net half-life | 0.87 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.38 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.97 | **0.67** | -0.02 | 0.28 | 0.29 |
| unsmoothed (h0) | 0.79 | 0.31 | 0.02 | 0.47 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.25 | 0.02 | -0.08 | 0.04 | 0.24 | -0.23 | -0.31 | -0.02 | -0.21 | 0.08 | 0.18 | 0.14 | 0.11 | -0.01 | 0.25 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.79 | -2.29% | 3.98% | 31.6% |
| 2 | -0.08 | 0.92 | -0.17% | 1.92% | 15.3% |
| 5 | 0.14 | 0.97 | 0.27% | 1.39% | 11.0% |
| 10 | 0.19 | 0.92 | 0.36% | 1.12% | 8.9% |
| 20 | 0.24 | 0.89 | 0.44% | 0.93% | 7.4% |
| 40 | 0.29 | 0.87 | 0.51% | 0.77% | 6.1% |
| 60 | 0.27 | 0.81 | 0.48% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.16 | 0.12 | 0.13 | 0.14 | 0.12 | 0.09 | 0.03 | 0.07 | 0.08 | 0.08 | 0.08 | 0.04 | 0.08 | 0.07 | 0.07 | 0.05 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.46 | 0.09 | 2.10 | -1.55 | 1.61 | 0.89 |
| 2013 | 0.14 | -0.23 | -1.67 | 0.51 | -3.27 | -0.10 | -1.06 |
| 2014 | 0.18 | -0.32 | -1.28 | -0.80 | -3.09 | -0.89 | -1.42 |
| 2015 | 0.14 | 0.13 | -1.03 | 1.15 | -1.57 | -0.18 | -0.80 |
| 2016 | 0.11 | 1.00 | -0.01 | 0.51 | -1.89 | 1.44 | 0.77 |
| 2017 | -0.09 | 0.26 | -0.84 | -0.21 | -3.01 | 1.07 | 0.41 |
| 2018 | 0.16 | 0.54 | -0.55 | 0.92 | -1.95 | 0.15 | -0.55 |
| 2019 | -0.05 | 2.34 | 1.26 | 0.19 | -2.35 | 2.45 | 1.77 |
| 2020 | 0.26 | 1.91 | 1.51 | 1.84 | 1.11 | 1.74 | 1.39 |
| 2021 | 0.32 | 1.95 | 1.00 | 1.29 | -0.84 | 1.13 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.97

- Top 1% of name-days: 64% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.84% against 1.91%).
- Against the market: long side 0.99% a year (Sharpe 0.49), short side 0.92% (Sharpe 0.47; positive = its names lagged the market); long share 52%. Raw: long 8.87%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.38% | 0.41 | 0.26 |
| mid | 41% | 0.78% | 0.80 | 0.32 |
| high | 39% | 0.74% | 0.61 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.060% | -3.1% | 2517 |
| HP@2004-01-02 | HP | 0.051% | 2.7% | 2517 |
| PETD@2004-01-02 | PDCE | 0.046% | 2.4% | 2517 |
| QEPw@2010-06-16 | QEP | 0.045% | 2.4% | 1907 |
| FOLD@2007-05-31 | FOLD | -0.045% | -2.4% | 1599 |
| WLL@2004-01-02 | WLL | -0.041% | -2.2% | 2077 |
| MDR@2004-01-02 | MDR | 0.039% | 2.0% | 1576 |
| TMSTw@2014-06-19 | TMST | 0.038% | 2.0% | 1156 |
| PTCT@2013-06-20 | PTCT | 0.036% | 1.9% | 1826 |
| OAS@2010-06-17 | OAS | -0.035% | -1.9% | 1907 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00195 | 170.8% | 0.3323% | 1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00223 | 92.6% | -0.2068% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00180 | 112.2% | -0.2017% | -1.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00233 | 80.4% | 0.1874% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1809% | 0.9% |  |
| 2017-11-07 | FPRX@2013-09-18 | FPRX | -0.00433 | -40.9% | 0.1773% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00157 | 108.0% | -0.1698% | -0.9% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00315 | 51.7% | 0.1631% | 0.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00218 | 68.1% | -0.1483% | -0.8% |  |
| 2017-11-17 | ANF@2004-01-02 | ANF | 0.00617 | 23.9% | 0.1474% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 35% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.92% against 1.95%).
- Against the market: long side 0.96% a year (Sharpe 0.44), short side 0.98% (Sharpe 0.46; positive = its names lagged the market); long share 50%. Raw: long 8.85%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.56% | 0.55 | 0.26 |
| mid | 32% | 0.62% | 0.52 | 0.32 |
| high | 39% | 0.76% | 0.56 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.053% | -2.7% | 2496 |
| WOR@2004-01-02 | WOR | -0.048% | -2.5% | 2241 |
| AHC@2004-01-02 | HES | 0.046% | 2.4% | 2512 |
| OAS@2010-06-17 | OAS | -0.045% | -2.3% | 1819 |
| SPN@2004-01-02 | SPN | 0.044% | 2.3% | 1758 |
| HP@2004-01-02 | HP | 0.044% | 2.2% | 2512 |
| QEPw@2010-06-16 | QEP | 0.042% | 2.1% | 1822 |
| DSW@2005-06-29 | DBI | 0.041% | 2.1% | 1170 |
| MTX@2004-01-02 | MTX | -0.040% | -2.1% | 2298 |
| ITMN@2004-01-02 | ITMN | 0.039% | 2.0% | 471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00236 | 170.8% | 0.4030% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00224 | 121.7% | 0.2723% | 1.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00267 | 89.7% | -0.2392% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00213 | 112.2% | -0.2390% | -1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00208 | 92.6% | -0.1922% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1830% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00161 | 108.0% | -0.1736% | -0.9% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00320 | 51.7% | 0.1655% | 0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00191 | 85.3% | -0.1632% | -0.8% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | 0.00249 | -59.7% | -0.1487% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.07 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **7,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
