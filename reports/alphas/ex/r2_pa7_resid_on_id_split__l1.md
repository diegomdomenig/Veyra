# r2_pa7_resid_on_id_split__l1

PA7 with lambda 1.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.14 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / 9% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 11.7% |
| cost-model cost a year | 3.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.72% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.98 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.97 | 0.86 |
| residual Sharpe after momentum and reversal | 0.85 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.97 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.35 | -0.17 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.04 |
| Sharpe, gross, best-net half-life | 0.85 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.34 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.15 | **0.85** | 0.01 | 0.28 | 0.38 |
| unsmoothed (h0) | 0.97 | 0.56 | 0.01 | 0.33 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.24 | 0.02 | -0.16 | 0.10 | 0.25 | -0.14 | -0.48 | -0.03 | -0.13 | 0.09 | 0.16 | 0.14 | 0.12 | 0.02 | 0.34 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.17 | 0.97 | -5.49% | 6.91% | 54.9% |
| 2 | -1.35 | 1.12 | -2.27% | 3.90% | 30.9% |
| 5 | -0.64 | 1.15 | -1.07% | 2.76% | 21.9% |
| 10 | -0.28 | 1.09 | -0.46% | 2.04% | 16.2% |
| 20 | -0.19 | 0.85 | -0.31% | 1.48% | 11.7% |
| 40 | -0.27 | 0.54 | -0.44% | 1.07% | 8.5% |
| 60 | -0.38 | 0.32 | -0.62% | 0.90% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.06 | 0.10 | 0.08 | 0.06 | 0.04 | 0.05 | 0.05 | 0.08 | 0.17 | 0.18 | 0.16 | 0.17 | 0.18 | 0.10 | 0.08 | -0.03 | -0.08 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.73 | -2.09 | 0.81 | -6.71 | 1.66 | 0.22 |
| 2013 | 0.01 | 2.41 | -0.99 | 2.39 | -5.80 | 2.06 | 0.20 |
| 2014 | 0.01 | 0.94 | -1.25 | 0.58 | -5.17 | -0.38 | -1.55 |
| 2015 | 0.05 | 0.64 | -1.84 | 0.82 | -5.18 | -0.57 | -1.83 |
| 2016 | -0.20 | 0.25 | -2.04 | 0.18 | -5.93 | 0.15 | -1.09 |
| 2017 | 0.60 | 2.34 | -0.32 | 4.06 | -2.72 | 1.57 | 0.12 |
| 2018 | -0.31 | -1.91 | -4.47 | -0.92 | -7.01 | -2.40 | -3.61 |
| 2019 | -0.44 | 0.87 | -1.50 | -1.64 | -7.92 | 0.52 | -0.75 |
| 2020 | -0.01 | 1.51 | 0.66 | 1.73 | -0.08 | 1.63 | 1.07 |
| 2021 | 0.22 | 3.75 | 2.14 | 1.94 | -1.98 | 4.06 | 3.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.15

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.83% against 1.94%).
- Against the market: long side 1.02% a year (Sharpe 1.10), short side 0.93% (Sharpe 1.02; positive = its names lagged the market); long share 52%. Raw: long 8.89%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.55% | 0.58 | 0.34 |
| mid | 40% | 0.77% | 0.92 | 0.33 |
| high | 32% | 0.61% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.068% | 3.5% | 2199 |
| TGI@2004-01-02 | TGI | 0.036% | 1.9% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.036% | 1.9% | 1553 |
| INSM@2004-01-02 | INSM | 0.032% | 1.6% | 1994 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.5% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.5% | 1471 |
| ZGNX@2010-11-23 | ZGNX | 0.028% | 1.5% | 1532 |
| PBYI@2012-10-19 | PBYI | -0.028% | -1.4% | 1910 |
| ONCE@2015-01-30 |  | -0.027% | -1.4% | 893 |
| UNFI@2004-01-02 | UNFI | -0.025% | -1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00137 | 193.5% | 0.2657% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00139 | 170.8% | 0.2377% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00123 | 172.2% | 0.2112% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00136 | 146.0% | 0.1979% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00151 | 120.1% | -0.1818% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00133 | 130.0% | 0.1735% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00121 | 103.9% | 0.1263% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00092 | 134.8% | 0.1241% | 0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00116 | 106.0% | 0.1232% | 0.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00139 | 85.3% | -0.1187% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.62% against 1.67%).
- Against the market: long side 0.90% a year (Sharpe 0.95), short side 0.78% (Sharpe 0.83; positive = its names lagged the market); long share 54%. Raw: long 8.78%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.55% | 0.58 | 0.33 |
| mid | 44% | 0.74% | 0.85 | 0.33 |
| high | 23% | 0.38% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.031% | -1.9% | 1338 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.8% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.028% | -1.7% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 1.7% | 2517 |
| NBL@2004-01-02 |  | 0.027% | 1.6% | 2206 |
| CLNE@2007-05-25 | CLNE | 0.026% | 1.5% | 1048 |
| BWS@2004-01-02 | CAL | 0.024% | 1.5% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.024% | 1.5% | 2091 |
| NPO@2004-01-02 | NPO | 0.024% | 1.4% | 2517 |
| AMC@2013-12-18 | AMC | -0.024% | -1.4% | 1404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1852% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1817% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00110 | 120.1% | -0.1322% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1273% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1221% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00070 | 168.1% | 0.1172% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1145% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00115 | 95.1% | -0.1097% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00102 | 103.9% | 0.1055% | 0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00122 | -85.4% | 0.1044% | 0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.06 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **19,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
