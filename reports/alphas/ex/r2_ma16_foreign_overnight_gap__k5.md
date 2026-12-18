# r2_ma16_foreign_overnight_gap__k5

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: the foreign move from the close of t-5 to the open of t, orthogonal to the stock's residual move over the same span.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.59 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.40 |
| residual Sharpe after momentum and reversal | 0.64 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.42 |
| rank IC x 100 | 0.19 | 0.19 |
| IC t-stat | 2.13 | 1.49 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.22 |
| Sharpe, gross, best-net half-life | 0.37 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.64** | 0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.57 | 0.64 | 0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.19 | 0.10 | -0.01 | 0.01 | -0.02 | 0.36 | 0.12 | 0.21 | 0.06 | -0.16 | -0.26 | -0.22 | -0.22 | 0.15 | 0.20 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.59 | 0.57 | -7.15% | 7.78% | 61.7% |
| 2 | -2.57 | 0.47 | -4.10% | 4.60% | 36.5% |
| 5 | -1.67 | 0.45 | -2.76% | 3.25% | 25.8% |
| 10 | -1.25 | 0.35 | -2.07% | 2.40% | 19.0% |
| 20 | -0.91 | 0.30 | -1.52% | 1.77% | 14.1% |
| 40 | -0.56 | 0.34 | -0.98% | 1.32% | 10.5% |
| 60 | -0.40 | 0.37 | -0.71% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.10 | -0.03 | 0.05 | 0.03 | 0.16 | 0.19 | 0.09 | 0.11 | 0.01 | -0.05 | -0.03 | -0.00 | -0.06 | 0.01 | 0.05 | 0.04 | -0.01 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -2.10 | -9.60 | -2.10 | -9.60 | 0.07 | -0.94 |
| 2013 | -0.19 | -0.73 | -9.11 | -0.73 | -9.11 | 0.08 | -0.94 |
| 2014 | 0.22 | 1.05 | -6.77 | 1.05 | -6.77 | -0.37 | -1.40 |
| 2015 | 0.30 | 0.97 | -4.53 | 0.97 | -4.53 | 2.08 | 1.40 |
| 2016 | -0.05 | 0.07 | -4.29 | 0.07 | -4.29 | -1.26 | -2.24 |
| 2017 | 0.25 | 1.20 | -5.24 | 1.20 | -5.24 | -2.59 | -4.01 |
| 2018 | 0.60 | 2.67 | -3.29 | 2.67 | -3.29 | 1.30 | 0.38 |
| 2019 | 0.79 | 1.86 | -3.08 | 1.86 | -3.08 | -1.57 | -2.71 |
| 2020 | 0.09 | -0.03 | -3.23 | -0.03 | -3.23 | 2.05 | 1.60 |
| 2021 | 0.12 | 0.61 | -3.92 | 0.61 | -3.92 | 0.84 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 12% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.95% against 0.88%).
- Against the market: long side 0.89% a year (Sharpe 0.74), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.78%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.30 |
| mid | 74% | 0.65% | 0.81 | 0.32 |
| high | 26% | 0.23% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.036% | -4.1% | 2285 |
| LAZ@2005-05-05 | LAZ | 0.030% | 3.4% | 2517 |
| TDSC@2004-01-02 | DDD | -0.029% | -3.3% | 2287 |
| MGNX@2013-10-10 | MGNX | 0.029% | 3.3% | 1425 |
| ACHC@2011-11-01 | ACHC | 0.028% | 3.2% | 1950 |
| WLL@2004-01-02 | WLL | -0.028% | -3.2% | 2077 |
| DY@2004-01-02 | DY | 0.028% | 3.2% | 2517 |
| RAD@2004-01-02 | RAD | -0.028% | -3.1% | 1196 |
| TROX@2012-06-18 | TROX | 0.026% | 3.0% | 1340 |
| DAN@2008-02-01 | DAN | 0.026% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00137 | 134.8% | -0.1847% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1767% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1444% | -1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00154 | 92.7% | -0.1431% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1411% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00056 | 170.8% | -0.0963% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00055 | 172.2% | 0.0943% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00098 | 92.4% | -0.0908% | -1.0% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00123 | 69.6% | -0.0859% | -1.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00092 | 89.7% | 0.0822% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.32 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **34,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
