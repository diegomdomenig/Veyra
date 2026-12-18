# r2_ma15_overnight_macro_gap__usd_k3

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term summed over the last 3 sessions' overnight moves, orthogonal to the own residual move over the same span.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 28% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.37 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -2.12 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.47 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.22 |
| residual Sharpe after momentum and reversal | 0.48 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.43 |
| rank IC x 100 | 0.06 | 0.03 |
| IC t-stat | 0.74 | 0.27 |
| P&L t-stat, gross, unsmoothed | 1.23 | 0.73 |
| Sharpe, gross, best-net half-life | 0.32 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.48** | -0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.40 | 0.48 | -0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.01 | 0.05 | -0.02 | 0.07 | 0.01 | -0.03 | 0.07 | -0.00 | -0.05 | -0.09 | -0.11 | -0.10 | -0.01 | 0.04 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.37 | 0.40 | -6.72% | 7.03% | 55.8% |
| 2 | -3.49 | 0.29 | -5.30% | 5.46% | 43.3% |
| 5 | -2.81 | 0.10 | -4.10% | 3.99% | 31.6% |
| 10 | -2.30 | 0.04 | -3.36% | 3.16% | 25.1% |
| 20 | -1.68 | 0.05 | -2.37% | 2.19% | 17.4% |
| 40 | -1.00 | 0.28 | -1.37% | 1.50% | 11.9% |
| 60 | -0.76 | 0.32 | -1.01% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.08 | 0.03 | -0.04 | 0.05 | 0.04 | 0.14 | 0.02 | -0.03 | -0.06 | -0.04 | -0.01 | -0.01 | 0.02 | -0.00 | 0.03 | -0.05 | -0.04 | 0.01 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.82 | -6.31 | -0.82 | -6.31 | -0.19 | -0.93 |
| 2013 | -0.30 | -0.99 | -7.88 | -0.99 | -7.88 | 0.20 | -1.32 |
| 2014 | 0.10 | 0.51 | -7.52 | 0.51 | -7.52 | 1.10 | -0.86 |
| 2015 | 0.10 | 0.04 | -6.34 | 0.04 | -6.34 | 1.45 | 0.41 |
| 2016 | 0.23 | 1.88 | -3.69 | 1.88 | -3.69 | -0.61 | -1.76 |
| 2017 | 0.11 | 0.33 | -5.61 | 0.33 | -5.61 | -0.82 | -2.63 |
| 2018 | 0.05 | -0.27 | -5.41 | -0.27 | -5.41 | 0.81 | -0.66 |
| 2019 | 0.30 | 1.19 | -2.93 | 1.19 | -2.93 | -0.46 | -1.16 |
| 2020 | 0.01 | 0.68 | -1.50 | 0.68 | -1.50 | 0.75 | 0.34 |
| 2021 | 0.21 | 0.66 | -3.88 | 0.66 | -3.88 | 0.74 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.53% against 0.56%).
- Against the market: long side 0.87% a year (Sharpe 0.72), short side -0.31% (Sharpe -0.27; positive = its names lagged the market); long share 155%. Raw: long 8.75%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.05% | 0.07 | 0.31 |
| mid | 76% | 0.42% | 0.56 | 0.33 |
| high | 14% | 0.08% | 0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -7.2% | 2285 |
| DK@2006-05-04 | DK | 0.032% | 5.7% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.029% | 5.1% | 2517 |
| CLR@2007-05-15 | CLR | 0.028% | 5.1% | 2517 |
| CFX@2008-05-08 | CFX | 0.028% | 5.0% | 2286 |
| EQT@2004-01-02 | EQT | 0.028% | 5.0% | 2517 |
| LTD@2004-01-02 |  | 0.025% | 4.5% | 2413 |
| VECO@2004-01-02 | VECO | 0.025% | 4.4% | 2517 |
| GGC@2004-01-02 |  | -0.024% | -4.3% | 1175 |
| FLR@2004-01-02 | FLR | 0.024% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00139 | 134.8% | -0.1879% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1767% | 3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1337% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00143 | 92.7% | -0.1323% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00068 | 171.6% | 0.1169% | 2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00066 | 170.8% | -0.1131% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0966% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00099 | 95.2% | -0.0942% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00080 | 112.4% | -0.0895% | -1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00086 | 92.6% | 0.0799% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.19 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **24,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
