# r2_fc3_fund_breadth__cash_vs

__cash sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 10% / 0% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 6.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0055 / 6.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.57 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.66 | 0.55 |
| residual Sharpe after momentum and reversal | 0.53 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.57 |
| rank IC x 100 | 0.52 | 0.56 |
| IC t-stat | 6.56 | 6.43 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.67 |
| Sharpe, gross, best-net half-life | 0.66 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.53** | 0.16 | 0.00 | 0.32 |
| unsmoothed (h0) | 0.66 | 0.53 | 0.16 | 0.00 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.05 | 0.01 | -0.01 | -0.03 | 0.53 | -0.05 | 0.15 | 0.14 | -0.26 | -0.24 | -0.10 | -0.14 | 0.32 | 0.38 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.66 | -0.00% | 0.63% | 5.0% |
| 2 | -0.13 | 0.45 | -0.18% | 0.54% | 4.3% |
| 5 | -0.13 | 0.42 | -0.18% | 0.51% | 4.0% |
| 10 | -0.08 | 0.44 | -0.11% | 0.48% | 3.8% |
| 20 | 0.02 | 0.52 | 0.03% | 0.45% | 3.5% |
| 40 | 0.16 | 0.62 | 0.23% | 0.40% | 3.2% |
| 60 | 0.21 | 0.66 | 0.31% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.45 | 0.43 | 0.42 | 0.43 | 0.41 | 0.42 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.43 | 0.42 | 0.40 | 0.39 | 0.39 | 0.39 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.37 | 1.47 | 2.37 | 1.47 | 1.97 | 1.39 |
| 2013 | 0.29 | 1.26 | 0.20 | 1.26 | 0.20 | 1.31 | 0.63 |
| 2014 | 0.52 | 1.25 | 0.29 | 1.25 | 0.29 | 1.15 | 0.48 |
| 2015 | 0.73 | 1.12 | 0.29 | 1.12 | 0.29 | 1.36 | 0.81 |
| 2016 | 0.44 | -0.93 | -1.73 | -0.93 | -1.73 | -1.13 | -1.66 |
| 2017 | 1.04 | 2.37 | 1.60 | 2.37 | 1.60 | 2.04 | 1.60 |
| 2018 | 0.76 | 2.05 | 1.34 | 2.05 | 1.34 | 1.71 | 1.26 |
| 2019 | -0.01 | -0.02 | -0.70 | -0.02 | -0.70 | -1.65 | -2.07 |
| 2020 | -0.16 | -1.82 | -2.19 | -1.82 | -2.19 | -1.20 | -1.49 |
| 2021 | 0.81 | 2.89 | 2.21 | 2.89 | 2.21 | 3.24 | 2.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -67% of the gross P&L (10% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.90% against 0.88%).
- Against the market: long side 0.75% a year (Sharpe 0.43), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 86%. Raw: long 8.61%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.13% | 0.19 | 0.29 |
| mid | 50% | 0.44% | 0.62 | 0.31 |
| high | 35% | 0.31% | 0.42 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRVL@2004-01-02 | CRVL | 0.028% | 3.2% | 2406 |
| REGN@2004-01-02 | REGN | -0.027% | -3.1% | 2517 |
| LPSN@2004-01-02 | LPSN | -0.027% | -3.1% | 2404 |
| ABMD@2004-01-02 | ABMD | 0.027% | 3.1% | 2410 |
| FIZ@2004-01-02 | FIZZ | 0.026% | 3.0% | 1471 |
| RTN@2004-01-02 |  | -0.026% | -2.9% | 2096 |
| PPC@2009-12-29 | PPC | 0.025% | 2.9% | 2397 |
| MANH@2004-01-02 | MANH | -0.025% | -2.8% | 2416 |
| VRSN@2004-01-02 | VRSN | 0.024% | 2.7% | 2517 |
| GPI@2004-01-02 | GPI | -0.024% | -2.7% | 2425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00177 | 62.9% | 0.1112% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00046 | 230.9% | -0.1066% | -1.2% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00169 | -57.8% | 0.0974% | 1.1% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00182 | 51.2% | 0.0931% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00053 | 172.2% | 0.0919% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 130.4% | -0.0899% | -1.0% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00163 | -48.9% | 0.0794% | 0.9% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00205 | -38.6% | -0.0793% | -0.9% |  |
| 2016-02-23 | NEWP@2004-01-02 | NEWP | -0.00154 | 51.3% | -0.0790% | -0.9% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00110 | 64.0% | 0.0705% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.51 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **58,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
