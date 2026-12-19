# r2_ps33_clv_resid__dec_fit

Decomposition of the retimed clv_5d: minus the 5-day mean of CLV - u (the explained part).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.78 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 16.6% |
| cost-model cost a year | 5.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 0.94% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.77 |
| residual Sharpe after momentum and reversal | 0.84 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.80 |
| rank IC x 100 | 0.03 | 0.00 |
| IC t-stat | 0.20 | 0.03 |
| P&L t-stat, gross, unsmoothed | 2.56 | 1.94 |
| Sharpe, gross, best-net half-life | 0.88 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.01 |
| best-net half-life | 10 | 20 |
| style R² | 0.54 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **0.84** | -0.01 | 0.63 | 0.77 |
| unsmoothed (h0) | 1.08 | 0.84 | -0.01 | 0.63 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.02 | -0.12 | 0.06 | 0.30 | -0.26 | -0.58 | -0.11 | -0.24 | 0.16 | 0.27 | 0.20 | 0.21 | -0.04 | 0.54 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 1.08 | -4.75% | 7.39% | 58.6% |
| 2 | -0.55 | 1.05 | -1.47% | 4.03% | 31.9% |
| 5 | -0.14 | 1.00 | -0.38% | 2.82% | 22.4% |
| 10 | 0.04 | 0.88 | 0.10% | 2.09% | 16.6% |
| 20 | 0.02 | 0.62 | 0.05% | 1.53% | 12.1% |
| 40 | -0.08 | 0.36 | -0.24% | 1.13% | 8.9% |
| 60 | -0.14 | 0.22 | -0.48% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.12 | 0.04 | -0.03 | -0.07 | -0.10 | -0.08 | 0.01 | 0.03 | 0.08 | 0.12 | 0.08 | 0.05 | 0.03 | 0.01 | -0.03 | -0.19 | -0.20 | -0.21 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.67 | -3.68 | 1.67 | -3.68 | 1.99 | 0.57 |
| 2013 | 0.12 | 2.20 | -4.07 | 2.20 | -4.07 | 0.46 | -1.25 |
| 2014 | -0.14 | -0.10 | -4.21 | -0.10 | -4.21 | 0.21 | -0.90 |
| 2015 | 0.30 | 1.94 | -2.06 | 1.94 | -2.06 | -0.18 | -1.16 |
| 2016 | -0.43 | -0.16 | -4.14 | -0.16 | -4.14 | 0.54 | -0.64 |
| 2017 | 0.26 | 1.55 | -3.51 | 1.55 | -3.51 | 0.77 | -0.48 |
| 2018 | -0.08 | 0.40 | -4.34 | 0.40 | -4.34 | -0.63 | -1.80 |
| 2019 | -0.39 | -0.45 | -4.92 | -0.45 | -4.92 | 2.12 | 1.02 |
| 2020 | 0.44 | 2.11 | 0.86 | 2.11 | 0.86 | 1.28 | 0.88 |
| 2021 | 0.17 | 1.73 | -0.84 | 1.73 | -0.84 | 2.20 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.89% against 2.89%).
- Against the market: long side 1.72% a year (Sharpe 1.19), short side 1.17% (Sharpe 0.88; positive = its names lagged the market); long share 59%. Raw: long 9.60%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.83% | 0.72 | 0.34 |
| mid | 43% | 1.25% | 1.06 | 0.34 |
| high | 28% | 0.82% | 0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.043% | -1.5% | 1948 |
| HOLI@2008-08-01 | HOLI | 0.031% | 1.1% | 2390 |
| WATT@2014-03-28 | WATT | 0.030% | 1.0% | 666 |
| CZR@2012-02-08 |  | -0.030% | -1.0% | 1817 |
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1338 |
| PCR@2004-01-02 | TPC | 0.026% | 0.9% | 2517 |
| BAS@2005-12-09 | BAS | 0.025% | 0.9% | 1380 |
| CCXI@2012-02-08 | CCXI | 0.025% | 0.9% | 480 |
| GME@2004-01-02 | GME | -0.024% | -0.8% | 2279 |
| ITMN@2004-01-02 |  | 0.024% | 0.8% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2454% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2017% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00070 | 281.1% | -0.1975% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00144 | 109.7% | 0.1576% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1556% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1487% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 130.4% | -0.1448% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1439% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1439% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00110 | 120.1% | -0.1323% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.13 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **79,935**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
