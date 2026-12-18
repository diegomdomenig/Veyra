# r2_ma16_foreign_overnight_gap__k3

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: the foreign move from the close of t-3 to the open of t (daily moves of t-2 and t-1 plus today's overnight), orthogonal to the stock's residual move over the same span.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.59 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 11.0% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.66 |
| residual Sharpe after momentum and reversal | 1.09 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.65 |
| rank IC x 100 | 0.29 | 0.25 |
| IC t-stat | 3.39 | 2.07 |
| P&L t-stat, gross, unsmoothed | 3.32 | 1.99 |
| Sharpe, gross, best-net half-life | 0.41 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **1.09** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.07 | 1.09 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | 0.10 | -0.01 | 0.02 | -0.04 | 0.33 | 0.16 | 0.19 | 0.07 | -0.16 | -0.26 | -0.23 | -0.23 | 0.14 | 0.20 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.59 | 1.07 | -8.72% | 10.09% | 80.1% |
| 2 | -3.55 | 0.72 | -5.55% | 6.42% | 51.0% |
| 5 | -2.13 | 0.77 | -3.45% | 4.44% | 35.3% |
| 10 | -1.50 | 0.61 | -2.46% | 3.20% | 25.4% |
| 20 | -1.09 | 0.45 | -1.80% | 2.30% | 18.2% |
| 40 | -0.73 | 0.38 | -1.26% | 1.66% | 13.2% |
| 60 | -0.51 | 0.41 | -0.91% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.09 | -0.00 | 0.04 | -0.01 | 0.12 | 0.14 | 0.19 | 0.15 | 0.03 | 0.08 | -0.06 | -0.13 | 0.01 | 0.04 | 0.04 | 0.02 | -0.03 | 0.10 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.43 | -9.19 | 0.43 | -9.19 | -0.31 | -1.47 |
| 2013 | -0.09 | -0.41 | -11.34 | -0.41 | -11.34 | -0.25 | -1.50 |
| 2014 | 0.28 | 1.33 | -8.51 | 1.33 | -8.51 | -0.09 | -1.34 |
| 2015 | 0.10 | 0.07 | -6.61 | 0.07 | -6.61 | 2.11 | 1.30 |
| 2016 | 0.04 | -0.01 | -5.89 | -0.01 | -5.89 | -1.32 | -2.56 |
| 2017 | 0.32 | 1.24 | -6.83 | 1.24 | -6.83 | -2.18 | -3.75 |
| 2018 | 0.40 | 1.60 | -6.33 | 1.60 | -6.33 | 1.37 | 0.14 |
| 2019 | 1.04 | 2.79 | -3.76 | 2.79 | -3.76 | -1.21 | -2.61 |
| 2020 | 0.38 | 1.64 | -2.44 | 1.64 | -2.44 | 2.02 | 1.49 |
| 2021 | 0.15 | 1.47 | -4.22 | 1.47 | -4.22 | 1.16 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.60% against 1.62%).
- Against the market: long side 1.43% a year (Sharpe 1.22), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 88%. Raw: long 9.32%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.28% | 0.33 | 0.30 |
| mid | 61% | 1.00% | 1.24 | 0.32 |
| high | 21% | 0.35% | 0.40 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAN@2008-02-01 | DAN | 0.032% | 2.0% | 2517 |
| CCw@2015-06-19 | CC | 0.030% | 1.8% | 1068 |
| LAZ@2005-05-05 | LAZ | 0.029% | 1.8% | 2517 |
| AL@2011-04-19 | AL | 0.028% | 1.7% | 2139 |
| DY@2004-01-02 | DY | 0.027% | 1.7% | 2517 |
| ZUMZ@2005-05-06 | ZUMZ | 0.027% | 1.7% | 2517 |
| CVI@2007-10-23 | CVI | 0.025% | 1.6% | 2517 |
| UNT@2004-01-02 | UNT | -0.025% | -1.5% | 1929 |
| BZH@2004-01-02 | BZH | -0.024% | -1.5% | 1992 |
| CLVS@2011-11-16 | CLVS | 0.024% | 1.5% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1986% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00124 | 134.8% | -0.1665% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1547% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1367% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1341% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1119% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00088 | 120.1% | -0.1051% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00102 | -89.9% | 0.0912% | 0.6% | yes |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00129 | 69.1% | 0.0895% | 0.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00128 | 69.6% | -0.0889% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.39 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **33,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
