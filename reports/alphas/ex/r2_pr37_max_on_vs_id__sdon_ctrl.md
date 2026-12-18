# r2_pr37_max_on_vs_id__sdon_ctrl

Control: ln of the 63-session std of overnight returns (the denominator).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.72 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.71 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 13% / -4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.07.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.30 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.58 | 0.26 |
| residual Sharpe after momentum and reversal | 0.72 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.21 |
| rank IC x 100 | -0.04 | -0.74 |
| IC t-stat | -0.61 | -3.09 |
| P&L t-stat, gross, unsmoothed | 1.88 | 0.81 |
| Sharpe, gross, best-net half-life | 0.65 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.18 |
| best-net half-life | 20 | 10 |
| style R² | 0.12 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.69 | **0.72** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.62 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.10 | -0.06 | 0.15 | -0.09 | 0.20 | -0.04 | 0.05 | -0.03 | 0.02 | -0.11 | 0.02 | 0.10 | -0.01 | 0.02 | 0.12 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.58 | -0.52% | 1.11% | 8.8% |
| 2 | -0.04 | 0.60 | -0.05% | 0.68% | 5.4% |
| 5 | 0.10 | 0.65 | 0.15% | 0.55% | 4.4% |
| 10 | 0.19 | 0.69 | 0.28% | 0.47% | 3.8% |
| 20 | 0.20 | 0.65 | 0.29% | 0.41% | 3.3% |
| 40 | 0.13 | 0.53 | 0.19% | 0.36% | 2.8% |
| 60 | 0.04 | 0.42 | 0.06% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.01 | -0.01 | -0.02 | -0.01 | 0.00 | 0.01 | 0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.04 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.82 | -1.48 | -0.91 | -2.21 | -0.51 | -1.09 |
| 2013 | 0.02 | 1.83 | 1.13 | 1.40 | 0.11 | 1.50 | 0.86 |
| 2014 | 0.04 | 0.80 | 0.14 | 0.86 | -0.39 | 0.64 | 0.05 |
| 2015 | 0.00 | 1.43 | 0.87 | 1.67 | 0.58 | 1.09 | 0.58 |
| 2016 | -0.12 | -0.76 | -1.28 | -0.39 | -1.37 | -0.75 | -1.20 |
| 2017 | -0.17 | 0.04 | -0.66 | 0.17 | -1.11 | 0.10 | -0.53 |
| 2018 | -0.17 | 0.91 | 0.21 | 1.02 | -0.24 | 0.66 | 0.05 |
| 2019 | -0.17 | 0.64 | 0.13 | -0.26 | -1.24 | 0.88 | 0.43 |
| 2020 | 0.11 | 1.37 | 1.05 | 1.29 | 0.69 | 1.52 | 1.22 |
| 2021 | 0.20 | 1.08 | 0.68 | 0.64 | -0.11 | 0.86 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.69

- Top 1% of name-days: -16% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.01% against 1.01%).
- Against the market: long side 0.27% a year (Sharpe 0.28), short side 0.78% (Sharpe 0.76; positive = its names lagged the market); long share 26%. Raw: long 8.10%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.13% | -0.10 | 0.36 |
| mid | 63% | 0.63% | 0.77 | 0.34 |
| high | 50% | 0.50% | 0.54 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOGI@2004-01-02 | LOGI | 0.045% | 4.5% | 2517 |
| LE@2014-04-07 | LE | -0.035% | -3.5% | 1701 |
| MGNX@2013-10-10 | MGNX | 0.034% | 3.4% | 1742 |
| STM@2004-01-02 | STM | 0.033% | 3.3% | 2517 |
| AMC@2013-12-18 | AMC | -0.032% | -3.2% | 1491 |
| MRNA@2018-12-07 | MRNA | 0.032% | 3.2% | 525 |
| CWEI@2004-01-02 |  | -0.031% | -3.1% | 1340 |
| ASF@2004-01-02 | NSP | -0.031% | -3.1% | 2517 |
| GIII@2004-01-02 | GIII | -0.029% | -2.9% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.027% | -2.7% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1919% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1475% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1433% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1418% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1340% | 1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00119 | 110.5% | -0.1313% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1308% | -1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00138 | -89.9% | 0.1238% | 1.2% | yes |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00196 | -62.3% | 0.1221% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1215% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 20% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.88% against 0.84%).
- Against the market: long side 0.32% a year (Sharpe 0.33), short side 0.57% (Sharpe 0.52; positive = its names lagged the market); long share 36%. Raw: long 8.15%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.17% | -0.12 | 0.36 |
| mid | 57% | 0.48% | 0.57 | 0.34 |
| high | 63% | 0.53% | 0.58 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOGI@2004-01-02 | LOGI | 0.042% | 4.9% | 2517 |
| ECPG@2004-01-02 | ECPG | -0.038% | -4.6% | 2517 |
| LE@2014-04-07 | LE | -0.038% | -4.5% | 1701 |
| MGNX@2013-10-10 | MGNX | 0.033% | 4.0% | 1742 |
| MRNA@2018-12-07 | MRNA | 0.033% | 3.9% | 525 |
| ASF@2004-01-02 | NSP | -0.031% | -3.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.030% | -3.6% | 1491 |
| CWEI@2004-01-02 |  | -0.029% | -3.4% | 1340 |
| STM@2004-01-02 | STM | 0.028% | 3.3% | 2517 |
| MIDD@2004-01-02 | MIDD | -0.027% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00381 | 57.0% | -0.2173% | -2.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00219 | 81.4% | -0.1782% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1631% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1546% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00114 | 130.0% | 0.1480% | 1.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00237 | -61.9% | 0.1467% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00080 | 172.2% | -0.1371% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1339% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00116 | 110.5% | -0.1279% | -1.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00167 | -75.9% | 0.1269% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.05 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **19,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
