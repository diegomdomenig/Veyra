# r2_ow46_press_levered_hf__hfact

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; HF filers with at most 500 positions.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.29 / 1.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.76 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.97 |
| residual Sharpe after momentum and reversal | 1.29 | 1.38 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.03 |
| rank IC x 100 | 0.22 | 0.29 |
| IC t-stat | 2.88 | 2.82 |
| P&L t-stat, gross, unsmoothed | 3.27 | 3.16 |
| Sharpe, gross, best-net half-life | 0.60 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **1.29** | -0.01 | -0.12 | 0.05 |
| unsmoothed (h0) | 1.07 | 1.29 | -0.01 | -0.12 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.09 | 0.05 | -0.05 | 0.05 | 0.35 | 0.06 | 0.18 | 0.08 | -0.20 | -0.19 | -0.23 | -0.18 | 0.16 | 0.17 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 1.07 | -3.67% | 5.66% | 44.9% |
| 2 | -0.71 | 0.78 | -1.44% | 2.78% | 22.1% |
| 5 | -0.51 | 0.60 | -1.02% | 1.98% | 15.7% |
| 10 | -0.37 | 0.51 | -0.75% | 1.51% | 12.0% |
| 20 | -0.18 | 0.52 | -0.36% | 1.14% | 9.0% |
| 40 | 0.03 | 0.58 | 0.05% | 0.86% | 6.8% |
| 60 | 0.12 | 0.60 | 0.24% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.14 | 0.10 | 0.11 | 0.07 | 0.08 | 0.09 | 0.05 | 0.08 | 0.04 | 0.10 | 0.14 | 0.15 | 0.12 | 0.04 | -0.00 | 0.01 | 0.03 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.76 | -2.78 | 1.76 | -2.78 | 0.50 | -0.30 |
| 2013 | -0.22 | -1.82 | -7.57 | -1.82 | -7.57 | -0.23 | -1.10 |
| 2014 | 0.31 | 2.53 | -0.82 | 2.53 | -0.82 | 2.09 | 1.48 |
| 2015 | 0.70 | 1.69 | -0.79 | 1.69 | -0.79 | 1.29 | 0.90 |
| 2016 | 0.11 | 0.99 | -1.20 | 0.99 | -1.20 | -0.28 | -0.82 |
| 2017 | -0.03 | 1.17 | -2.18 | 1.17 | -2.18 | 0.74 | 0.12 |
| 2018 | 0.24 | 0.87 | -2.63 | 0.87 | -2.63 | 0.71 | 0.14 |
| 2019 | 0.54 | 1.90 | -1.15 | 1.90 | -1.15 | -1.00 | -1.61 |
| 2020 | 0.09 | -0.42 | -2.43 | -0.42 | -2.43 | 1.24 | 0.95 |
| 2021 | 0.40 | 2.09 | -0.36 | 2.09 | -0.36 | 0.29 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 42% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.32% against 2.24%).
- Against the market: long side 1.39% a year (Sharpe 0.99), short side 0.85% (Sharpe 0.54; positive = its names lagged the market); long share 62%. Raw: long 9.27%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.91% | 0.72 | 0.37 |
| mid | 27% | 0.61% | 0.52 | 0.34 |
| high | 32% | 0.71% | 0.82 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.062% | -2.8% | 1946 |
| ZGNX@2010-11-23 | ZGNX | 0.054% | 2.4% | 1569 |
| NVRO@2014-11-06 | NVRO | 0.048% | 2.1% | 1547 |
| AXSM@2015-11-19 | AXSM | 0.045% | 2.0% | 690 |
| TRGP@2010-12-07 | TRGP | 0.044% | 2.0% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.043% | 1.9% | 1863 |
| XON@2013-08-08 |  | 0.042% | 1.9% | 1338 |
| MXWL@2004-01-02 | MXWL | -0.038% | -1.7% | 901 |
| FPRX@2013-09-18 | FPRX | -0.037% | -1.7% | 1150 |
| AXK@2004-01-02 | AXDX | 0.035% | 1.6% | 1297 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00159 | 295.4% | -0.4700% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00192 | 172.2% | 0.3301% | 1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00294 | 85.3% | -0.2508% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00157 | 151.2% | 0.2373% | 1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00267 | 88.3% | -0.2360% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00193 | 120.1% | -0.2314% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00201 | 112.2% | -0.2252% | -1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00196 | 101.1% | -0.1978% | -0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00170 | 108.0% | -0.1831% | -0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00187 | 96.0% | -0.1798% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.26 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **41,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
