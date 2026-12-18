# r2_pa25_cluster_rel_rev__1530_c2

(b) with the partial day t and clusters cut to n / 2.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.21** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.94 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.10 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 14% / 8% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -1.31 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 1.66% |
| daily turnover | 8.7% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 1.58% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.87 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.27 | 0.31 |
| residual Sharpe after momentum and reversal | 1.94 | 1.59 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.75 |
| rank IC x 100 | -0.24 | -0.13 |
| IC t-stat | -1.31 | -0.66 |
| P&L t-stat, gross, unsmoothed | -0.39 | 0.47 |
| Sharpe, gross, best-net half-life | 1.21 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.21 | **1.94** | -0.31 | 0.18 | 0.54 |
| unsmoothed (h0) | -0.27 | -0.58 | -0.02 | 0.33 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.44 | 0.36 | 0.02 | -0.05 | -0.11 | 0.36 | -0.63 | -0.30 | -0.07 | -0.41 | 0.12 | 0.15 | -0.09 | 0.11 | -0.01 | 0.62 | 1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.45 | -0.27 | -8.25% | 7.50% | 59.5% |
| 2 | -2.30 | -0.10 | -4.70% | 4.24% | 33.6% |
| 5 | -1.31 | 0.23 | -2.87% | 3.12% | 24.7% |
| 10 | -0.74 | 0.45 | -1.68% | 2.45% | 19.4% |
| 20 | -0.12 | 0.74 | -0.30% | 1.81% | 14.4% |
| 40 | 0.49 | 1.13 | 1.22% | 1.32% | 10.4% |
| 60 | 0.67 | 1.21 | 1.66% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.49 | -0.26 | -0.21 | -0.19 | -0.15 | -0.07 | -0.16 | -0.14 | -0.05 | 0.12 | 0.12 | 0.31 | 0.22 | 0.10 | -0.02 | -0.06 | -0.12 | -0.17 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | 0.82 | 0.32 | -0.54 | -4.14 | 0.82 | 0.32 |
| 2023 | -0.16 | 1.67 | 1.08 | 0.11 | -5.07 | 1.67 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.21

- Top 1% of name-days: 112% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.65% against 3.01%).
- Against the market: long side 1.42% a year (Sharpe 0.86), short side 1.58% (Sharpe 1.21; positive = its names lagged the market); long share 47%. Raw: long 2.33%, short 0.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.53% | 1.33 | 0.33 |
| mid | 35% | 1.06% | 0.92 | 0.34 |
| high | 14% | 0.42% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.220% | -7.3% | 258 |
| VKTX@2015-04-29 | VKTX | 0.172% | 5.7% | 192 |
| JBLU@2004-01-02 | JBLU | -0.153% | -5.1% | 265 |
| CCXI@2012-02-08 |  | 0.148% | 4.9% | 81 |
| CVNA@2017-04-28 | CVNA | 0.145% | 4.8% | 349 |
| PRVB@2018-07-24 |  | 0.137% | 4.5% | 57 |
| RBLX@2021-03-10 | RBLX | 0.125% | 4.2% | 366 |
| MNDL@2013-06-12 | APPS | -0.118% | -3.9% | 365 |
| KIDS@2017-10-12 | KIDS | 0.117% | 3.9% | 411 |
| AEHR@2004-01-02 | AEHR | -0.115% | -3.8% | 303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00504 | 69.3% | 0.3492% | 5.8% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00265 | 109.2% | 0.2893% | 4.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00484 | 57.7% | 0.2791% | 4.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00104 | 259.7% | 0.2691% | 4.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00241 | -83.1% | -0.2006% | -3.4% | yes |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00349 | 57.5% | 0.2006% | 3.4% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00299 | 65.7% | -0.1968% | -3.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00195 | 93.9% | 0.1830% | 3.1% |  |
| 2022-06-24 | ZEN@2014-05-15 | ZEN | 0.00506 | 28.0% | 0.1415% | 2.4% |  |
| 2022-10-12 | OMI@2004-01-02 | OMI | 0.00384 | -35.0% | -0.1342% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 35% of the gross P&L (10% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.64% against -0.50%).
- Against the market: long side -0.08% a year (Sharpe -0.07), short side -0.42% (Sharpe -0.33; positive = its names lagged the market); long share 17%. Raw: long 0.85%, short -1.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | -0.31% | -0.35 | 0.28 |
| mid | 25% | -0.12% | -0.13 | 0.33 |
| high | 14% | -0.07% | -0.07 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | -0.135% | 27.1% | 501 |
| PAGS@2018-01-24 | PAGS | -0.123% | 24.7% | 501 |
| MARA@2014-07-28 | MARA | -0.120% | 24.1% | 477 |
| FVRR@2019-06-13 | FVRR | 0.114% | -22.9% | 438 |
| PRVB@2018-07-24 | PRVB | 0.111% | -22.3% | 36 |
| SEDG@2015-03-26 | SEDG | -0.091% | 18.2% | 501 |
| FOUR@2020-06-05 | FOUR | -0.087% | 17.4% | 255 |
| CFLT@2021-06-24 | CFLT | 0.086% | -17.2% | 288 |
| BE@2018-07-25 | BE | -0.085% | 17.0% | 456 |
| APPY@2007-08-28 | RIOT | -0.083% | 16.7% | 410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00095 | 259.7% | 0.2466% | -24.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00113 | 81.7% | 0.0927% | -9.4% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00158 | 57.5% | 0.0905% | -9.1% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00153 | 58.8% | 0.0900% | -9.1% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00129 | 69.3% | 0.0896% | -9.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00081 | 109.2% | 0.0889% | -9.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00159 | 53.7% | -0.0852% | 8.6% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00147 | 57.7% | 0.0845% | -8.5% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00174 | -47.1% | 0.0817% | -8.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00091 | 87.8% | -0.0797% | 8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.25 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **3,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
