# r2_pm7_tug_resid_z__on_lowpx

Overnight leg alone, below-median nominal price only (retail-heavy names).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.94 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 14% / 9% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.06 |
| residual Sharpe after momentum and reversal | 0.94 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.24 |
| rank IC x 100 | -0.03 | 0.02 |
| IC t-stat | -0.43 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.19 |
| Sharpe, gross, best-net half-life | 0.40 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.94** | -0.36 | -0.05 | 0.44 |
| unsmoothed (h0) | 0.29 | 0.91 | -0.43 | -0.04 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.11 | -0.30 | 0.03 | 0.00 | -0.19 | -0.64 | 0.10 | -0.36 | 0.01 | 0.29 | 0.31 | 0.27 | 0.28 | -0.30 | 0.51 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.29 | -0.46% | 0.98% | 7.8% |
| 2 | -0.01 | 0.30 | -0.03% | 0.56% | 4.5% |
| 5 | 0.04 | 0.31 | 0.10% | 0.45% | 3.6% |
| 10 | 0.08 | 0.33 | 0.19% | 0.40% | 3.2% |
| 20 | 0.12 | 0.36 | 0.30% | 0.36% | 2.8% |
| 40 | 0.16 | 0.40 | 0.41% | 0.33% | 2.6% |
| 60 | 0.17 | 0.40 | 0.42% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 | -0.04 | -0.03 | -0.00 | -0.01 | -0.01 | -0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.05 | 1.74 | 1.51 | 0.88 | 2.05 | 1.74 |
| 2013 | 0.05 | 1.36 | 1.03 | 0.73 | 0.09 | 1.36 | 1.03 |
| 2014 | 0.05 | 0.98 | 0.67 | 0.79 | 0.17 | 0.98 | 0.67 |
| 2015 | -0.47 | -0.85 | -1.03 | -0.49 | -0.84 | -0.85 | -1.03 |
| 2016 | 0.16 | 2.59 | 2.38 | 2.43 | 1.98 | 2.59 | 2.38 |
| 2017 | -0.24 | 0.02 | -0.25 | 0.17 | -0.39 | 0.02 | -0.25 |
| 2018 | 0.37 | 1.78 | 1.51 | 1.64 | 1.03 | 1.78 | 1.51 |
| 2019 | 0.16 | -0.10 | -0.37 | 0.72 | 0.20 | -0.10 | -0.37 |
| 2020 | -0.42 | -0.77 | -0.95 | -0.83 | -1.16 | -0.77 | -0.95 |
| 2021 | -0.37 | -0.96 | -1.20 | -1.67 | -2.17 | -0.96 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 124% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.00% against 0.99%).
- Against the market: long side 0.18% a year (Sharpe 0.07), short side 0.82% (Sharpe 0.41; positive = its names lagged the market); long share 18%. Raw: long 8.04%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 1.19% | 0.83 | 0.49 |
| mid | 5% | 0.05% | 0.04 | 0.33 |
| high | -25% | -0.24% | -0.28 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.075% | 7.5% | 2517 |
| BCEI@2011-12-15 |  | -0.070% | -7.0% | 1590 |
| MU@2004-01-02 | MU | -0.054% | -5.4% | 2517 |
| OMI@2004-01-02 | OMI | -0.049% | -4.9% | 2367 |
| GSM@2009-07-30 | GSM | 0.048% | 4.8% | 1742 |
| PCR@2004-01-02 | TPC | 0.046% | 4.7% | 2517 |
| AVM@2004-01-02 |  | 0.045% | 4.5% | 2244 |
| UNFI@2004-01-02 | UNFI | 0.045% | 4.5% | 1471 |
| AXSM@2015-11-19 | AXSM | -0.044% | -4.4% | 695 |
| CAND@2004-01-02 | ICON | 0.043% | 4.4% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00239 | 171.6% | -0.4094% | -4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00231 | 146.0% | -0.3377% | -3.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00312 | 87.3% | -0.2722% | -2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00122 | 199.7% | -0.2445% | -2.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00217 | 110.5% | 0.2395% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00217 | 103.9% | -0.2258% | -2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00166 | 130.0% | 0.2156% | 2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00222 | 91.1% | -0.2019% | -2.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00208 | 96.0% | 0.1998% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00224 | 87.7% | 0.1968% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 167% of the gross P&L (11% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.80% against 0.77%).
- Against the market: long side 0.44% a year (Sharpe 0.16), short side 0.33% (Sharpe 0.15; positive = its names lagged the market); long share 57%. Raw: long 8.32%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | 1.04% | 0.71 | 0.49 |
| mid | -4% | -0.03% | -0.02 | 0.33 |
| high | -30% | -0.23% | -0.24 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.073% | 9.5% | 2079 |
| BCEI@2011-12-15 |  | -0.058% | -7.6% | 1127 |
| MU@2004-01-02 | MU | -0.052% | -6.8% | 1750 |
| MGNX@2013-10-10 | MGNX | 0.052% | 6.7% | 1742 |
| RUBI@2014-04-02 | MGNI | -0.051% | -6.6% | 933 |
| OMI@2004-01-02 | OMI | -0.051% | -6.6% | 2133 |
| PETS@2004-01-23 | PETS | -0.046% | -6.0% | 2441 |
| HAL@2004-01-02 | HAL | -0.045% | -5.8% | 1070 |
| XON@2013-08-08 |  | -0.043% | -5.6% | 1182 |
| EROS@2013-11-13 | EROS | 0.043% | 5.5% | 963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00172 | 230.9% | 0.3971% | 5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00214 | 171.6% | -0.3666% | -4.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00234 | 146.0% | -0.3411% | -4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00218 | 130.0% | 0.2828% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00130 | 199.7% | -0.2606% | -3.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00273 | 87.3% | -0.2385% | -3.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00349 | -61.9% | -0.2161% | -2.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00205 | 103.9% | -0.2128% | -2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00185 | 112.4% | 0.2080% | 2.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00183 | 110.5% | 0.2024% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.02 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **18,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
