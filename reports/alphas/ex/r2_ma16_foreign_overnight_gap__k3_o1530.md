# r2_ma16_foreign_overnight_gap__k3_o1530

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` orthogonal to the stock's residual move from the close of t-3 to 15:30 of t (what it has done by the decision).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.69 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 11.0% |
| cost-model cost a year | 3.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.63 |
| residual Sharpe after momentum and reversal | 1.06 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.64 |
| rank IC x 100 | 0.29 | 0.26 |
| IC t-stat | 3.47 | 2.12 |
| P&L t-stat, gross, unsmoothed | 3.28 | 1.94 |
| Sharpe, gross, best-net half-life | 0.38 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **1.06** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.03 | 1.06 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | 0.10 | -0.01 | 0.02 | -0.04 | 0.33 | 0.15 | 0.20 | 0.07 | -0.16 | -0.26 | -0.23 | -0.23 | 0.14 | 0.20 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.69 | 1.03 | -8.78% | 10.09% | 80.1% |
| 2 | -3.57 | 0.73 | -5.55% | 6.42% | 51.0% |
| 5 | -2.12 | 0.81 | -3.39% | 4.44% | 35.2% |
| 10 | -1.48 | 0.64 | -2.41% | 3.20% | 25.4% |
| 20 | -1.07 | 0.46 | -1.78% | 2.30% | 18.2% |
| 40 | -0.75 | 0.36 | -1.29% | 1.66% | 13.2% |
| 60 | -0.55 | 0.38 | -0.97% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.10 | 0.00 | 0.05 | -0.01 | 0.12 | 0.14 | 0.19 | 0.15 | 0.03 | 0.09 | -0.07 | -0.13 | 0.02 | 0.06 | 0.06 | 0.02 | -0.05 | 0.09 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.53 | -9.05 | 0.53 | -9.05 | -0.27 | -1.44 |
| 2013 | -0.12 | -0.54 | -11.34 | -0.54 | -11.34 | -0.30 | -1.55 |
| 2014 | 0.28 | 1.37 | -8.55 | 1.37 | -8.55 | -0.08 | -1.31 |
| 2015 | 0.07 | -0.18 | -6.80 | -0.18 | -6.80 | 2.12 | 1.32 |
| 2016 | 0.05 | -0.01 | -5.94 | -0.01 | -5.94 | -1.34 | -2.58 |
| 2017 | 0.34 | 1.08 | -7.13 | 1.08 | -7.13 | -2.53 | -4.12 |
| 2018 | 0.44 | 1.77 | -6.18 | 1.77 | -6.18 | 1.20 | -0.03 |
| 2019 | 1.05 | 2.75 | -3.82 | 2.75 | -3.82 | -1.20 | -2.61 |
| 2020 | 0.37 | 1.62 | -2.56 | 1.62 | -2.56 | 2.11 | 1.58 |
| 2021 | 0.19 | 1.46 | -4.33 | 1.46 | -4.33 | 0.99 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.57% against 1.55%).
- Against the market: long side 1.39% a year (Sharpe 1.19), short side 0.16% (Sharpe 0.14; positive = its names lagged the market); long share 89%. Raw: long 9.28%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.27% | 0.32 | 0.30 |
| mid | 63% | 0.99% | 1.23 | 0.33 |
| high | 19% | 0.29% | 0.34 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAN@2008-02-01 | DAN | 0.032% | 2.1% | 2517 |
| CCw@2015-06-19 | CC | 0.031% | 2.0% | 1068 |
| DY@2004-01-02 | DY | 0.030% | 1.9% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.029% | 1.9% | 2517 |
| ZUMZ@2005-05-06 | ZUMZ | 0.028% | 1.8% | 2517 |
| AL@2011-04-19 | AL | 0.028% | 1.8% | 2139 |
| BZH@2004-01-02 | BZH | -0.026% | -1.7% | 1992 |
| CVI@2007-10-23 | CVI | 0.026% | 1.7% | 2517 |
| FOE@2004-01-02 | FOE | 0.025% | 1.6% | 2311 |
| UNT@2004-01-02 | UNT | -0.025% | -1.6% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1950% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1931% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1366% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00090 | 119.6% | 0.1080% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00089 | 120.1% | -0.1065% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00102 | 92.7% | -0.0946% | -0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00102 | -89.9% | 0.0916% | 0.6% | yes |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00131 | 69.6% | -0.0909% | -0.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00130 | -69.2% | -0.0897% | -0.6% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00128 | 69.1% | 0.0887% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.38 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **34,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
