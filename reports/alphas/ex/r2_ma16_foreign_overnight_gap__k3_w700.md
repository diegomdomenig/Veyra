# r2_ma16_foreign_overnight_gap__k3_w700

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` with exposures fitted over 700 sessions.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.62 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 11.0% |
| cost-model cost a year | 3.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.59 |
| residual Sharpe after momentum and reversal | 1.00 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.58 |
| rank IC x 100 | 0.29 | 0.26 |
| IC t-stat | 3.28 | 2.04 |
| P&L t-stat, gross, unsmoothed | 3.07 | 1.82 |
| Sharpe, gross, best-net half-life | 0.32 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **1.00** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.98 | 1.00 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | 0.11 | -0.04 | 0.03 | -0.03 | 0.32 | 0.14 | 0.16 | 0.06 | -0.14 | -0.25 | -0.22 | -0.23 | 0.15 | 0.19 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.62 | 0.98 | -8.79% | 10.05% | 79.7% |
| 2 | -3.56 | 0.73 | -5.51% | 6.39% | 50.7% |
| 5 | -2.19 | 0.76 | -3.46% | 4.42% | 35.1% |
| 10 | -1.60 | 0.54 | -2.56% | 3.17% | 25.2% |
| 20 | -1.20 | 0.36 | -1.95% | 2.28% | 18.1% |
| 40 | -0.85 | 0.30 | -1.41% | 1.66% | 13.2% |
| 60 | -0.64 | 0.32 | -1.09% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.11 | 0.02 | 0.04 | 0.02 | 0.15 | 0.13 | 0.21 | 0.15 | 0.06 | 0.08 | -0.03 | -0.12 | 0.04 | 0.05 | 0.04 | 0.02 | -0.04 | 0.13 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.40 | -9.33 | 0.40 | -9.33 | 0.34 | -0.90 |
| 2013 | -0.17 | -0.63 | -11.25 | -0.63 | -11.25 | -0.38 | -1.71 |
| 2014 | 0.30 | 1.15 | -7.71 | 1.15 | -7.71 | -0.22 | -1.48 |
| 2015 | -0.01 | -0.29 | -6.45 | -0.29 | -6.45 | 1.42 | 0.65 |
| 2016 | 0.18 | 0.08 | -5.75 | 0.08 | -5.75 | -0.64 | -1.85 |
| 2017 | 0.38 | 1.57 | -6.45 | 1.57 | -6.45 | -2.08 | -3.66 |
| 2018 | 0.61 | 2.13 | -5.73 | 2.13 | -5.73 | 1.45 | 0.23 |
| 2019 | 0.98 | 2.97 | -3.74 | 2.97 | -3.74 | -1.55 | -2.95 |
| 2020 | 0.31 | 1.11 | -3.06 | 1.11 | -3.06 | 1.25 | 0.68 |
| 2021 | 0.15 | 1.32 | -4.38 | 1.32 | -4.38 | 1.53 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.47% against 1.50%).
- Against the market: long side 1.38% a year (Sharpe 1.12), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 92%. Raw: long 9.26%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.28% | 0.32 | 0.30 |
| mid | 66% | 0.99% | 1.25 | 0.32 |
| high | 16% | 0.24% | 0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DY@2004-01-02 | DY | 0.037% | 2.5% | 2517 |
| PBF@2012-12-13 | PBF | 0.036% | 2.4% | 1532 |
| DAN@2008-02-01 | DAN | 0.030% | 2.0% | 2517 |
| GCO@2004-01-02 | GCO | 0.029% | 2.0% | 2517 |
| CCw@2015-06-19 | CC | 0.029% | 1.9% | 942 |
| AL@2011-04-19 | AL | 0.029% | 1.9% | 2013 |
| FOE@2004-01-02 | FOE | 0.028% | 1.9% | 2311 |
| WPXw@2011-12-12 |  | -0.028% | -1.8% | 1513 |
| CVI@2007-10-23 | CVI | 0.027% | 1.8% | 2517 |
| HUN@2005-02-11 | HUN | 0.025% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2057% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00124 | 134.8% | -0.1671% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1497% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00159 | 92.7% | -0.1475% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1297% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00090 | 120.1% | -0.1087% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00109 | 95.2% | 0.1034% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1005% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00105 | 92.6% | 0.0974% | 0.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00142 | -64.1% | 0.0909% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.44 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **34,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
