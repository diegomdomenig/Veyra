# r2_ma15_overnight_macro_gap__usd_small

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term in half S only (the less liquid half).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.59 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.53 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 13% / -34% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.79 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -3.99 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 14.0% |
| cost-model cost a year | 6.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.76 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.42 | 0.39 |
| residual Sharpe after momentum and reversal | 0.59 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.76 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.85 | 0.84 |
| P&L t-stat, gross, unsmoothed | 1.27 | 1.24 |
| Sharpe, gross, best-net half-life | 0.48 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.56 | **0.59** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.44 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.02 | 0.02 | -0.00 | 0.02 | 0.01 | -0.02 | 0.07 | -0.04 | -0.02 | -0.08 | -0.08 | -0.09 | -0.01 | 0.03 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.33 | 0.42 | -12.95% | 13.37% | 106.1% |
| 2 | -5.17 | 0.23 | -9.36% | 9.50% | 75.4% |
| 5 | -3.94 | 0.20 | -6.63% | 6.71% | 53.2% |
| 10 | -2.79 | 0.56 | -4.45% | 5.07% | 40.2% |
| 20 | -2.13 | 0.40 | -3.38% | 3.76% | 29.8% |
| 40 | -1.19 | 0.51 | -1.82% | 2.35% | 18.7% |
| 60 | -0.86 | 0.48 | -1.29% | 1.77% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | -0.04 | 0.08 | -0.10 | -0.06 | 0.04 | 0.03 | 0.03 | -0.03 | -0.01 | 0.02 | -0.02 | -0.01 | -0.09 | -0.04 | -0.02 | -0.09 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.60 | -3.24 | -1.46 | -10.62 | -0.72 | -1.37 |
| 2013 | 0.09 | 0.97 | -2.74 | 0.71 | -9.20 | 1.40 | 0.12 |
| 2014 | 0.19 | 1.29 | -3.64 | 1.01 | -8.47 | 0.80 | -1.26 |
| 2015 | 0.19 | 0.06 | -3.72 | 0.91 | -8.49 | 0.41 | -0.78 |
| 2016 | -0.19 | -0.18 | -4.41 | 0.34 | -8.97 | -0.84 | -2.45 |
| 2017 | -0.05 | -0.87 | -5.55 | -0.53 | -9.27 | -0.96 | -2.51 |
| 2018 | 0.27 | 2.42 | -1.53 | 1.70 | -6.55 | 1.94 | 0.20 |
| 2019 | 0.12 | -0.70 | -4.58 | 0.90 | -6.30 | -0.89 | -3.41 |
| 2020 | -0.02 | 1.35 | -0.08 | 0.26 | -4.14 | 1.09 | 0.50 |
| 2021 | 0.09 | 1.35 | -1.70 | 0.55 | -6.98 | 1.81 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.56

- Top 1% of name-days: 40% of the gross P&L (13% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.80% against 0.86%).
- Against the market: long side 1.09% a year (Sharpe 0.48), short side -0.23% (Sharpe -0.11; positive = its names lagged the market); long share 127%. Raw: long 8.97%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.12% | 0.09 | 0.63 |
| mid | 84% | 0.73% | 0.73 | 0.37 |
| high | 2% | 0.01% | 0.20 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | -0.064% | -7.5% | 1383 |
| GGC@2004-01-02 |  | -0.060% | -7.0% | 1175 |
| DK@2006-05-04 | DK | 0.056% | 6.5% | 2517 |
| EGHT@2004-01-02 | EGHT | -0.054% | -6.3% | 1992 |
| PRTA@2012-12-21 | PRTA | 0.050% | 5.8% | 1593 |
| ANDE@2004-01-02 | ANDE | -0.046% | -5.3% | 2517 |
| GKOS@2015-06-25 | GKOS | -0.045% | -5.2% | 1026 |
| PLT@2004-01-02 | POLY | -0.045% | -5.2% | 2517 |
| UIS@2004-01-02 | UIS | -0.045% | -5.2% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.043% | -5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00203 | 230.9% | 0.4686% | 5.4% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00525 | 55.2% | -0.2898% | -3.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00393 | 71.6% | -0.2810% | -3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00161 | 171.6% | 0.2766% | 3.2% |  |
| 2012-05-08 | SWB@2004-01-02 | SWHC | 0.01789 | -14.7% | -0.2628% | -3.0% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01057 | 23.1% | 0.2443% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00211 | 112.4% | 0.2371% | 2.7% |  |
| 2015-11-06 | BCEI@2011-12-15 | BCEI | 0.01100 | 21.6% | 0.2371% | 2.7% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.00697 | 32.9% | -0.2291% | -2.7% |  |
| 2014-12-17 | BBG@2004-12-10 | BBG | -0.01174 | 19.1% | -0.2244% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.49% against 0.67%).
- Against the market: long side 1.12% a year (Sharpe 0.48), short side -0.45% (Sharpe -0.20; positive = its names lagged the market); long share 167%. Raw: long 9.00%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.30% | 0.22 | 0.66 |
| mid | 55% | 0.36% | 0.38 | 0.34 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VECO@2004-01-02 | VECO | 0.054% | 8.1% | 2164 |
| ATRA@2014-10-16 | ATRA | 0.054% | 8.0% | 1231 |
| ASPS@2009-08-10 | ASPS | 0.050% | 7.5% | 1659 |
| ROG@2004-01-02 | ROG | 0.050% | 7.5% | 2418 |
| PDX@2004-01-02 | MD | 0.050% | 7.5% | 710 |
| ALGT@2006-12-08 | ALGT | -0.044% | -6.6% | 2230 |
| HA@2004-01-02 | HA | 0.043% | 6.5% | 1536 |
| HRIw@2016-06-20 | HRI | 0.043% | 6.5% | 788 |
| THRX@2004-10-05 | INVA | 0.043% | 6.4% | 2131 |
| XENT@2014-07-24 | XENT | 0.043% | 6.4% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00186 | 230.9% | 0.4298% | 6.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00160 | 170.8% | 0.2735% | 4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00157 | 171.6% | 0.2696% | 4.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00223 | 114.4% | 0.2548% | 3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00163 | 130.0% | 0.2119% | 3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00188 | 112.4% | 0.2117% | 3.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00208 | 83.9% | -0.1743% | -2.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00231 | 71.6% | 0.1656% | 2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00188 | 87.7% | 0.1646% | 2.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00173 | 89.7% | -0.1555% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.03 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **25,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
