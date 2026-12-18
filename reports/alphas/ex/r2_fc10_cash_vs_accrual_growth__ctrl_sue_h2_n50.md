# r2_fc10_cash_vs_accrual_growth__ctrl_sue_h2_n50

Control on the __h2_n50 book: the latest EPS SUE (from the release, older news by the 10-Q).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.51 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 17% / 33% |
| rank IC (1 session ahead), mean | 0.0130 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 3.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0124 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.61 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | 0.16 |
| residual Sharpe after momentum and reversal | 0.51 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.54 |
| rank IC x 100 | 1.30 | 1.33 |
| IC t-stat | 3.45 | 3.25 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.50 |
| Sharpe, gross, best-net half-life | 0.16 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.33 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.57 | **0.51** | 0.09 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.18 | 0.13 | 0.07 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.18 | 0.00 | 0.01 | -0.01 | -0.05 | 0.47 | -0.01 | 0.21 | 0.16 | -0.18 | -0.24 | 0.05 | -0.11 | 0.24 | 0.33 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 0.18 | -3.35% | 3.63% | 28.8% |
| 2 | -0.95 | 0.57 | -1.54% | 2.39% | 19.0% |
| 5 | -1.06 | 0.38 | -1.77% | 2.30% | 18.2% |
| 10 | -1.25 | 0.11 | -2.26% | 2.33% | 18.5% |
| 20 | -1.15 | 0.08 | -2.22% | 2.17% | 17.2% |
| 40 | -0.22 | 0.16 | -0.39% | 0.44% | 3.5% |
| 60 | -0.26 | 0.11 | -0.46% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.30 | 0.96 | 1.06 | 1.61 | 1.04 | 1.05 | 0.96 | 1.04 | 0.62 | 0.63 | 1.17 | 0.93 | 0.72 | 0.28 | 0.01 | 0.42 | 0.86 | 0.09 | 0.09 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.26 | -1.19 | -1.22 | -3.11 | 0.67 | 0.19 |
| 2013 | 0.72 | -0.02 | -2.06 | 0.82 | -2.06 | 0.32 | -0.22 |
| 2014 | 1.15 | -1.13 | -3.14 | -1.05 | -2.82 | 0.80 | 0.24 |
| 2015 | 2.27 | 0.99 | -0.58 | 1.13 | -1.19 | 1.66 | 1.30 |
| 2016 | 3.09 | 1.53 | -0.03 | 1.02 | -0.76 | -1.09 | -1.45 |
| 2017 | 3.02 | 1.47 | -0.44 | 2.05 | -0.19 | 0.87 | 0.47 |
| 2018 | 1.57 | 0.48 | -1.65 | 0.24 | -2.23 | -0.54 | -0.97 |
| 2019 | -0.51 | -0.03 | -2.15 | -1.26 | -4.19 | -1.82 | -2.23 |
| 2020 | 0.75 | 0.32 | -0.54 | -0.57 | -1.82 | -0.59 | -0.86 |
| 2021 | 0.74 | 1.68 | 0.29 | 0.84 | -1.21 | 1.59 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.57

- Top 1% of name-days: 5% of the gross P&L (17% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.76% against 0.92%).
- Against the market: long side 0.51% a year (Sharpe 0.35), short side 0.42% (Sharpe 0.33; positive = its names lagged the market); long share 55%. Raw: long 1.47%, short -0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.11% | 0.12 | 0.09 |
| mid | 12% | 0.11% | 0.11 | 0.09 |
| high | 77% | 0.71% | 0.77 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 | MNTA | 0.113% | 12.3% | 174 |
| CNC@2004-01-02 | CNC | 0.076% | 8.3% | 202 |
| NIHD@2004-01-02 | NIHD | 0.059% | 6.4% | 36 |
| TRTN@2016-07-13 | TRTN | 0.058% | 6.3% | 83 |
| ALLY@2014-04-10 | ALLY | 0.057% | 6.2% | 162 |
| DRNA@2014-01-30 | DRNA | 0.057% | 6.2% | 66 |
| GLUU@2007-03-22 | GLUU | -0.056% | -6.1% | 88 |
| CDIS@2004-01-02 | HLX | -0.055% | -6.0% | 148 |
| CEMP@2012-02-03 | CEMP | -0.055% | -6.0% | 48 |
| MYOV@2016-10-27 | MYOV | 0.055% | 6.0% | 33 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.01610 | 69.2% | 1.1134% | 12.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00737 | 78.7% | 0.5800% | 6.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00455 | 112.2% | -0.5105% | -5.5% |  |
| 2015-03-19 | GEB@2004-01-02 | INO | -0.03944 | 12.8% | -0.5036% | -5.5% |  |
| 2015-02-03 | AMCC@2004-01-02 | AMCC | -0.05042 | 9.7% | -0.4865% | -5.3% |  |
| 2020-04-30 | ALLY@2014-04-10 | ALLY | -0.05920 | -8.0% | 0.4731% | 5.1% |  |
| 2021-10-28 | MYOV@2016-10-27 | MYOV | 0.05412 | 7.8% | 0.4246% | 4.6% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | 0.04717 | -8.8% | -0.4163% | -4.5% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02092 | -18.3% | -0.3838% | -4.2% |  |
| 2014-03-21 | ANN@2004-01-02 | ANN | 0.02948 | 12.9% | 0.3817% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -106% of the gross P&L (14% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.23% against 0.33%).
- Against the market: long side 0.51% a year (Sharpe 0.35), short side -0.17% (Sharpe -0.13; positive = its names lagged the market); long share 151%. Raw: long 1.04%, short -0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 0.45% | 0.39 | 0.06 |
| mid | -76% | -0.25% | -0.24 | 0.07 |
| high | 42% | 0.14% | 0.13 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.093% | -27.8% | 53 |
| GTIV@2004-01-02 | GTIV | 0.090% | 27.1% | 8 |
| KPTI@2013-11-06 | KPTI | 0.073% | 21.8% | 40 |
| CBM@2004-01-02 | CBM | -0.072% | -21.7% | 37 |
| MXIM@2004-01-02 | MXIM | -0.069% | -20.8% | 29 |
| TNET@2014-03-27 | TNET | -0.062% | -18.8% | 42 |
| CRBP@2015-04-16 | CRBP | -0.059% | -17.8% | 21 |
| AMCC@2004-01-02 | AMCC | -0.055% | -16.6% | 19 |
| HUB.B@2004-01-02 | HUBB | -0.054% | -16.2% | 62 |
| Z@2011-07-20 | Z | -0.054% | -16.2% | 46 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.01397 | 61.9% | 0.8653% | 26.0% |  |
| 2016-02-10 | RDEN@2004-01-02 | RDEN | 0.06406 | 12.1% | 0.7740% | 23.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00942 | 69.6% | 0.6563% | 19.7% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | -0.06789 | 9.3% | -0.6286% | -18.9% |  |
| 2016-02-25 | TMH@2009-12-16 | TMH | -0.03473 | 17.1% | -0.5948% | -17.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.01015 | 51.3% | -0.5206% | -15.7% |  |
| 2014-10-29 | ORB@2004-01-02 | ORB | 0.02990 | -16.8% | -0.5020% | -15.1% |  |
| 2015-02-03 | AMCC@2004-01-02 | AMCC | -0.05042 | 9.7% | -0.4865% | -14.6% |  |
| 2020-04-30 | ALLY@2014-04-10 | ALLY | -0.05920 | -8.0% | 0.4731% | 14.2% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00680 | -69.3% | 0.4712% | 14.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.94 | 1.07 | 2.19 |

## Trials

Trials in this window, every evaluation counted: **50,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
