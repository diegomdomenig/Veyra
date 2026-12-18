# r2_pa15_ou_expected_drift__w120

PA15 with a 120-session fit (window plateau).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.64 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.00 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.82 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.94 | 0.73 |
| residual Sharpe after momentum and reversal | 0.64 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.83 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 1.61 | 1.53 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.16 |
| Sharpe, gross, best-net half-life | 0.94 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.29 |
| best-net half-life | 10 | 20 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.94 | **0.64** | 0.03 | 0.16 | 0.19 |
| unsmoothed (h0) | 0.94 | 0.54 | 0.02 | 0.27 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.19 | 0.06 | -0.07 | 0.04 | 0.26 | 0.05 | -0.30 | 0.14 | -0.18 | -0.03 | 0.03 | 0.02 | -0.01 | 0.05 | 0.18 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.94 | -2.01% | 3.27% | 25.9% |
| 2 | -0.27 | 0.92 | -0.38% | 1.43% | 11.4% |
| 5 | 0.05 | 0.94 | 0.07% | 0.97% | 7.7% |
| 10 | 0.20 | 0.94 | 0.27% | 0.75% | 6.0% |
| 20 | 0.19 | 0.81 | 0.25% | 0.60% | 4.7% |
| 40 | 0.09 | 0.62 | 0.12% | 0.50% | 4.0% |
| 60 | 0.01 | 0.50 | 0.01% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.16 | 0.15 | 0.16 | 0.16 | 0.14 | 0.09 | 0.08 | 0.08 | 0.07 | 0.06 | 0.04 | 0.04 | 0.03 | 0.06 | 0.05 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.32 | 1.11 | 2.25 | -1.03 | 2.39 | 1.43 |
| 2013 | 0.05 | -1.01 | -2.55 | -0.87 | -5.16 | -0.57 | -1.82 |
| 2014 | 0.16 | 0.50 | -0.81 | 0.15 | -3.45 | 0.56 | -0.49 |
| 2015 | -0.17 | -0.07 | -1.22 | -0.65 | -3.95 | -0.10 | -1.01 |
| 2016 | 0.22 | 0.89 | -0.12 | 0.71 | -2.01 | 0.99 | 0.18 |
| 2017 | 0.11 | 1.02 | -0.19 | 0.63 | -2.91 | 1.31 | 0.33 |
| 2018 | 0.01 | 0.75 | -0.35 | 0.73 | -2.55 | 0.81 | -0.08 |
| 2019 | 0.22 | 0.49 | -0.51 | 0.29 | -2.55 | 0.53 | -0.31 |
| 2020 | 0.17 | 1.47 | 1.02 | 1.89 | 0.87 | 1.30 | 0.90 |
| 2021 | 0.31 | 2.42 | 1.52 | 2.59 | 0.44 | 1.95 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.94

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.35% against 1.30%).
- Against the market: long side 0.65% a year (Sharpe 0.88), short side 0.65% (Sharpe 0.77; positive = its names lagged the market); long share 50%. Raw: long 8.52%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.35% | 0.48 | 0.33 |
| mid | 45% | 0.59% | 0.81 | 0.33 |
| high | 28% | 0.36% | 0.54 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FARO@2004-01-02 | FARO | 0.032% | 2.5% | 2511 |
| LL@2007-11-09 | LL | 0.031% | 2.4% | 2049 |
| PTLA@2013-05-22 | PTLA | -0.027% | -2.1% | 1237 |
| NNBR@2004-02-06 | NNBR | 0.026% | 2.0% | 1042 |
| ICPT@2012-10-11 | ICPT | -0.026% | -2.0% | 1849 |
| ANGI@2011-11-17 | ANGI | -0.025% | -2.0% | 1754 |
| QDEL@2004-01-02 | QDEL | 0.024% | 1.9% | 2502 |
| INSP@2004-01-02 | BCOR | -0.023% | -1.8% | 2426 |
| SABR@2014-04-17 | SABR | -0.023% | -1.8% | 1584 |
| WLL@2004-01-02 | WLL | -0.023% | -1.8% | 1832 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2217% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1617% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00120 | 130.0% | -0.1556% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1316% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00110 | 120.1% | -0.1316% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00121 | 96.0% | -0.1158% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00073 | 151.2% | -0.1110% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1011% | 0.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00131 | 72.0% | -0.0942% | -0.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00127 | 73.9% | -0.0936% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.56% against 1.50%).
- Against the market: long side 0.65% a year (Sharpe 0.78), short side 0.86% (Sharpe 0.87; positive = its names lagged the market); long share 43%. Raw: long 8.53%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.41% | 0.54 | 0.33 |
| mid | 40% | 0.60% | 0.73 | 0.33 |
| high | 33% | 0.50% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.035% | 2.3% | 1957 |
| BOOT@2014-10-30 | BOOT | -0.031% | -2.1% | 1273 |
| FARO@2004-01-02 | FARO | 0.029% | 2.0% | 2488 |
| OII@2004-01-02 | OII | -0.029% | -1.9% | 1951 |
| CAKE@2004-01-02 | CAKE | 0.028% | 1.9% | 2465 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.8% | 1499 |
| MGEE@2004-01-02 | MGEE | 0.026% | 1.7% | 2426 |
| VRX@2004-01-02 | BHC | -0.026% | -1.7% | 2427 |
| PII@2004-01-02 | PII | 0.025% | 1.6% | 2409 |
| GCO@2004-01-02 | GCO | 0.025% | 1.6% | 2415 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2279% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00083 | 170.8% | 0.1416% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1401% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00105 | 121.7% | 0.1272% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1222% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00120 | 99.8% | 0.1195% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1184% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1167% | -0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00114 | 96.0% | -0.1094% | -0.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00119 | -82.8% | -0.0989% | -0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **28,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
