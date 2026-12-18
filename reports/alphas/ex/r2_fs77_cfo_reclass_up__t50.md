# r2_fs77_cfo_reclass_up__t50

As the main score, event threshold 0.5% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.48 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.34 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 254% / 47% / 161% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.40 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.23 | 0.31 |
| residual Sharpe after momentum and reversal | 0.48 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.37 |
| rank IC x 100 | -0.17 | 0.02 |
| IC t-stat | -0.99 | 0.14 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.98 |
| Sharpe, gross, best-net half-life | 0.39 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.39 | **0.48** | -0.11 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.23 | 0.29 | -0.11 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.03 | -0.00 | 0.00 | -0.04 | -0.13 | 0.05 | -0.07 | 0.02 | 0.14 | 0.07 | 0.10 | 0.05 | -0.09 | 0.04 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.23 | 0.04% | 0.44% | 3.5% |
| 2 | 0.08 | 0.28 | 0.26% | 0.38% | 3.0% |
| 5 | 0.10 | 0.29 | 0.31% | 0.36% | 2.9% |
| 10 | 0.13 | 0.31 | 0.41% | 0.34% | 2.7% |
| 20 | 0.21 | 0.39 | 0.65% | 0.33% | 2.6% |
| 40 | 0.19 | 0.38 | 0.60% | 0.32% | 2.6% |
| 60 | 0.19 | 0.37 | 0.57% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.15 | -0.15 | -0.19 | -0.17 | -0.17 | -0.17 | -0.16 | -0.16 | -0.14 | -0.13 | -0.12 | -0.12 | -0.08 | -0.11 | -0.14 | -0.14 | -0.14 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.50 | -0.61 | -0.83 | -0.39 | -0.66 | -0.61 | -0.83 |
| 2013 | -0.24 | 2.62 | 2.40 | 2.94 | 2.67 | 2.62 | 2.40 |
| 2014 | -0.11 | 0.16 | -0.10 | -0.19 | -0.51 | 0.16 | -0.10 |
| 2015 | -0.32 | -0.62 | -0.81 | -0.84 | -1.06 | -0.62 | -0.81 |
| 2016 | 0.18 | 1.56 | 1.37 | 1.19 | 0.96 | 1.56 | 1.37 |
| 2017 | 1.16 | 1.64 | 1.42 | 1.22 | 0.95 | 1.64 | 1.42 |
| 2018 | 0.98 | -1.77 | -1.98 | -1.87 | -2.09 | -1.77 | -1.98 |
| 2019 | -1.01 | 0.71 | 0.59 | 0.84 | 0.67 | 0.71 | 0.59 |
| 2020 | -1.24 | -0.99 | -1.15 | -1.37 | -1.55 | -0.99 | -1.15 |
| 2021 | -0.61 | 1.71 | 1.55 | 1.46 | 1.28 | 1.71 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.39

- Top 1% of name-days: 254% of the gross P&L (47% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.06% against 1.22%).
- Against the market: long side 0.91% a year (Sharpe 0.34), short side 0.34% (Sharpe 0.13; positive = its names lagged the market); long share 73%. Raw: long 8.80%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.75% | 0.36 | 0.32 |
| mid | 31% | 0.38% | 0.19 | 0.32 |
| high | 7% | 0.08% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.526% | 43.3% | 1803 |
| DVN@2004-01-02 | DVN | 0.523% | 43.1% | 2391 |
| RUN@2015-08-05 | RUN | -0.398% | -32.8% | 1174 |
| AMD@2004-01-02 | AMD | 0.398% | 32.8% | 1406 |
| PETD@2004-01-02 | PDCE | 0.340% | 28.0% | 2349 |
| PZZA@2004-01-02 | PZZA | -0.301% | -24.8% | 2391 |
| CATS@2017-04-26 | OTRK | 0.235% | 19.3% | 315 |
| MUR@2004-01-02 | MUR | 0.217% | 17.9% | 2391 |
| TSLA@2010-06-29 | TSLA | 0.212% | 17.5% | 2352 |
| SI@2019-11-07 | SI | 0.211% | 17.3% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04413 | -24.7% | 1.0904% | 9.0% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02677 | 38.8% | -1.0376% | -8.5% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02943 | -33.7% | 0.9919% | 8.2% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02290 | -39.9% | -0.9133% | -7.5% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01908 | -47.8% | 0.9112% | 7.5% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03838 | -23.2% | 0.8917% | 7.3% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02235 | -39.7% | 0.8866% | 7.3% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02461 | 35.8% | 0.8807% | 7.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01810 | 47.8% | 0.8655% | 7.1% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02779 | -31.0% | 0.8626% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 342% of the gross P&L (49% of the absolute contributions); top 10 names: 239%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.63% against 0.71%).
- Against the market: long side 0.40% a year (Sharpe 0.14), short side 0.35% (Sharpe 0.13; positive = its names lagged the market); long share 53%. Raw: long 8.21%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.86% | 0.42 | 0.31 |
| mid | 18% | 0.13% | 0.06 | 0.31 |
| high | -39% | -0.28% | -0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.477% | 66.8% | 1743 |
| PETD@2004-01-02 | PDCE | 0.395% | 55.3% | 2289 |
| RUN@2015-08-05 | RUN | -0.382% | -53.5% | 1114 |
| PZZA@2004-01-02 | PZZA | -0.333% | -46.6% | 2331 |
| AMD@2004-01-02 | AMD | 0.285% | 39.8% | 1346 |
| CATS@2017-04-26 | OTRK | 0.261% | 36.5% | 315 |
| EBIX@2004-01-02 | EBIX | 0.253% | 35.4% | 2279 |
| DVN@2004-01-02 | DVN | 0.252% | 35.3% | 2331 |
| TSLA@2010-06-29 | TSLA | 0.251% | 35.1% | 2292 |
| SI@2019-11-07 | SI | 0.247% | 34.6% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04418 | -24.7% | 1.0918% | 15.3% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.02329 | -42.5% | -0.9898% | -13.9% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02523 | 35.8% | 0.9031% | 12.7% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02655 | -33.7% | 0.8949% | 12.5% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02235 | -39.7% | 0.8865% | 12.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01834 | 47.8% | 0.8770% | 12.3% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01947 | -44.5% | 0.8668% | 12.2% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02169 | -39.9% | -0.8653% | -12.1% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.02297 | -37.4% | -0.8592% | -12.0% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02177 | 38.8% | -0.8437% | -11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.24 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **32,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
