# r2_ma15_overnight_macro_gap__usd_mkt

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term alone with the un-demeaned exposure, market (and style) neutral.

Family MA, catalogue idea MA15; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / 29% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.98 |
| Sharpe, net, traded one session later | -1.21 |
| Sharpe, net of the cost model ($100M) | -3.17 |
| annual return, net of 5 bps | -2.39% |
| daily turnover | 15.5% |
| cost-model cost a year | 6.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.78.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.36 |
| residual Sharpe after momentum and reversal | 0.43 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.32 |
| rank IC x 100 | 0.04 | 0.10 |
| IC t-stat | 0.39 | 0.66 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.17 |
| Sharpe, gross, best-net half-life | -0.09 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.19 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.43** | -0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.43 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | -0.02 | -0.05 | 0.01 | 0.13 | -0.05 | -0.17 | -0.04 | 0.00 | 0.05 | 0.07 | 0.14 | 0.08 | -0.06 | 0.07 | -1.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.98 | 0.42 | -12.72% | 13.31% | 105.7% |
| 2 | -4.24 | 0.25 | -9.04% | 9.30% | 73.8% |
| 5 | -3.10 | 0.13 | -6.58% | 6.60% | 52.4% |
| 10 | -2.28 | 0.21 | -4.87% | 5.06% | 40.2% |
| 20 | -1.95 | -0.02 | -4.12% | 3.84% | 30.5% |
| 40 | -1.47 | -0.11 | -2.99% | 2.51% | 19.9% |
| 60 | -1.19 | -0.09 | -2.39% | 1.95% | 15.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.10 | 0.01 | 0.04 | -0.04 | 0.03 | 0.19 | 0.04 | 0.06 | -0.08 | -0.04 | 0.02 | -0.10 | 0.06 | -0.04 | -0.05 | 0.03 | -0.04 | -0.11 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.15 | -5.87 | 1.15 | -5.87 | -0.12 | -0.68 |
| 2013 | -0.17 | -0.78 | -10.03 | -0.78 | -10.03 | 0.21 | -0.90 |
| 2014 | -0.06 | -0.02 | -7.88 | -0.02 | -7.88 | -1.71 | -3.11 |
| 2015 | -0.18 | -0.29 | -7.41 | -0.29 | -7.41 | -0.79 | -1.75 |
| 2016 | 0.02 | 1.35 | -5.23 | 1.35 | -5.23 | -0.62 | -1.69 |
| 2017 | -0.19 | 0.00 | -6.34 | 0.00 | -6.34 | -0.99 | -2.14 |
| 2018 | 0.49 | 1.56 | -5.73 | 1.56 | -5.73 | 1.09 | -0.45 |
| 2019 | 0.49 | 1.99 | -4.62 | 1.99 | -4.62 | 0.59 | -1.38 |
| 2020 | -0.28 | -0.61 | -4.15 | -0.61 | -4.15 | 0.31 | -0.21 |
| 2021 | 0.03 | 0.50 | -7.22 | 0.50 | -7.22 | 0.87 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.73% against 0.85%).
- Against the market: long side 0.75% a year (Sharpe 0.53), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 88%. Raw: long 8.63%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.18% | 0.20 | 0.31 |
| mid | 51% | 0.44% | 0.49 | 0.33 |
| high | 27% | 0.23% | 0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.039% | 4.6% | 1970 |
| DDS@2004-01-02 | DDS | 0.032% | 3.8% | 2517 |
| CFX@2008-05-08 | CFX | 0.030% | 3.5% | 2286 |
| CDIS@2004-01-02 | HLX | 0.029% | 3.5% | 1968 |
| MFRM@2011-11-18 |  | 0.029% | 3.4% | 641 |
| ROG@2004-01-02 | ROG | 0.028% | 3.3% | 2517 |
| VECO@2004-01-02 | VECO | 0.027% | 3.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.027% | 3.2% | 2012 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 3.2% | 1003 |
| DFSw@2007-06-14 | DFS | -0.027% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1823% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1707% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00107 | 151.2% | 0.1613% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00138 | 114.4% | 0.1576% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00097 | 124.5% | 0.1204% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00124 | 92.7% | -0.1152% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1083% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00074 | 134.8% | 0.1000% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00094 | 103.9% | -0.0980% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00071 | 130.0% | 0.0919% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.07 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **24,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
