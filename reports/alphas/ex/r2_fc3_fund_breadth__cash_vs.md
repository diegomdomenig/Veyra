# r2_fc3_fund_breadth__cash_vs

__cash sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0054 / 6.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.65 | 0.54 |
| residual Sharpe after momentum and reversal | 0.52 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.57 |
| rank IC x 100 | 0.51 | 0.55 |
| IC t-stat | 6.49 | 6.36 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.63 |
| Sharpe, gross, best-net half-life | 0.66 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.52** | 0.19 | 0.01 | 0.37 |
| unsmoothed (h0) | 0.65 | 0.52 | 0.16 | 0.00 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.05 | 0.02 | -0.01 | -0.03 | 0.53 | -0.05 | 0.15 | 0.14 | -0.26 | -0.24 | -0.10 | -0.14 | 0.32 | 0.38 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.65 | -0.02% | 0.63% | 5.0% |
| 2 | -0.14 | 0.44 | -0.20% | 0.54% | 4.3% |
| 5 | -0.14 | 0.41 | -0.19% | 0.51% | 4.0% |
| 10 | -0.09 | 0.44 | -0.12% | 0.48% | 3.8% |
| 20 | 0.01 | 0.51 | 0.02% | 0.45% | 3.5% |
| 40 | 0.16 | 0.62 | 0.22% | 0.40% | 3.2% |
| 60 | 0.22 | 0.66 | 0.31% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.44 | 0.42 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.42 | 0.41 | 0.40 | 0.39 | 0.39 | 0.38 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.03 | 1.45 | 2.38 | 1.47 | 2.03 | 1.45 |
| 2013 | 0.27 | 1.29 | 0.60 | 1.26 | 0.20 | 1.29 | 0.60 |
| 2014 | 0.52 | 1.23 | 0.56 | 1.28 | 0.32 | 1.23 | 0.56 |
| 2015 | 0.73 | 1.34 | 0.80 | 1.14 | 0.31 | 1.34 | 0.80 |
| 2016 | 0.45 | -1.09 | -1.63 | -0.96 | -1.77 | -1.09 | -1.63 |
| 2017 | 1.04 | 2.02 | 1.57 | 2.34 | 1.57 | 2.02 | 1.57 |
| 2018 | 0.76 | 1.70 | 1.25 | 2.02 | 1.31 | 1.70 | 1.25 |
| 2019 | -0.03 | -1.62 | -2.04 | -0.01 | -0.70 | -1.62 | -2.04 |
| 2020 | -0.18 | -1.17 | -1.47 | -1.85 | -2.22 | -1.17 | -1.47 |
| 2021 | 0.80 | 3.16 | 2.76 | 2.75 | 2.08 | 3.16 | 2.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.92% against 0.95%).
- Against the market: long side 0.84% a year (Sharpe 0.48), short side 0.10% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 8.70%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.10% | -0.15 | 0.30 |
| mid | 87% | 0.83% | 1.06 | 0.31 |
| high | 24% | 0.22% | 0.27 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | -0.041% | -4.3% | 2517 |
| CRVL@2004-01-02 | CRVL | 0.036% | 3.8% | 2406 |
| FIZ@2004-01-02 | FIZZ | 0.031% | 3.3% | 1471 |
| SNAP@2017-03-02 | SNAP | 0.030% | 3.2% | 967 |
| DXCM@2005-04-14 | DXCM | 0.030% | 3.2% | 2480 |
| WPO@2004-01-02 | GHC | 0.029% | 3.1% | 2100 |
| IMMU@2004-01-02 |  | -0.029% | -3.1% | 840 |
| RTN@2004-01-02 |  | -0.029% | -3.0% | 2096 |
| ABMD@2004-01-02 | ABMD | 0.028% | 3.0% | 2410 |
| LPSN@2004-01-02 | LPSN | -0.028% | -3.0% | 2467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00105 | 130.0% | 0.1368% | 1.4% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00261 | -48.9% | 0.1277% | 1.4% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00192 | 58.5% | 0.1120% | 1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00113 | 98.0% | -0.1106% | -1.2% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | 0.00227 | -45.3% | -0.1029% | -1.1% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.00256 | 38.3% | -0.0982% | -1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00095 | 99.8% | -0.0951% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 130.4% | -0.0891% | -0.9% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00173 | 51.3% | -0.0889% | -0.9% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | 0.00184 | 47.6% | 0.0877% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -70% of the gross P&L (10% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.87% against 0.85%).
- Against the market: long side 0.74% a year (Sharpe 0.43), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 87%. Raw: long 8.60%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.12% | 0.18 | 0.29 |
| mid | 50% | 0.43% | 0.60 | 0.31 |
| high | 36% | 0.31% | 0.42 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRVL@2004-01-02 | CRVL | 0.028% | 3.3% | 2406 |
| REGN@2004-01-02 | REGN | -0.027% | -3.2% | 2517 |
| LPSN@2004-01-02 | LPSN | -0.027% | -3.2% | 2404 |
| PPC@2009-12-29 | PPC | 0.027% | 3.1% | 2333 |
| ABMD@2004-01-02 | ABMD | 0.027% | 3.1% | 2410 |
| FIZ@2004-01-02 | FIZZ | 0.026% | 3.1% | 1471 |
| RTN@2004-01-02 |  | -0.026% | -3.0% | 2096 |
| MANH@2004-01-02 | MANH | -0.025% | -2.9% | 2416 |
| GPI@2004-01-02 | GPI | -0.024% | -2.8% | 2425 |
| ALGN@2004-01-02 | ALGN | -0.023% | -2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00177 | 62.9% | 0.1114% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00046 | 230.9% | -0.1052% | -1.2% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00169 | -57.8% | 0.0977% | 1.1% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00182 | 51.2% | 0.0932% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00053 | 172.2% | 0.0914% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 130.4% | -0.0900% | -1.1% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00206 | -38.6% | -0.0795% | -0.9% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00154 | 51.3% | -0.0792% | -0.9% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00161 | -48.9% | 0.0789% | 0.9% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00111 | 64.0% | 0.0709% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.51 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **21,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
