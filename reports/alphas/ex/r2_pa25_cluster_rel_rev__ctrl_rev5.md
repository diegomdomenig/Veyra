# r2_pa25_cluster_rel_rev__ctrl_rev5

Control: plain 5-day reversal, minus the sum of x over the last 5 sessions (guards as PA25).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.28% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.67 |
| residual Sharpe after momentum and reversal | 0.31 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.68 |
| rank IC x 100 | 0.03 | 0.13 |
| IC t-stat | 0.16 | 0.60 |
| P&L t-stat, gross, unsmoothed | 1.90 | 1.69 |
| Sharpe, gross, best-net half-life | 0.69 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.31** | -0.00 | 0.99 | 1.00 |
| unsmoothed (h0) | 0.79 | 0.31 | -0.00 | 0.99 | 1.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.03 | -0.11 | 0.06 | 0.25 | -0.28 | -0.58 | -0.05 | -0.31 | 0.16 | 0.27 | 0.17 | 0.19 | -0.04 | 0.55 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.79 | -4.93% | 7.62% | 60.5% |
| 2 | -0.42 | 0.76 | -1.59% | 4.22% | 33.5% |
| 5 | -0.11 | 0.74 | -0.42% | 3.02% | 23.9% |
| 10 | 0.06 | 0.69 | 0.23% | 2.27% | 18.0% |
| 20 | 0.01 | 0.48 | 0.06% | 1.69% | 13.5% |
| 40 | -0.13 | 0.21 | -0.59% | 1.29% | 10.2% |
| 60 | -0.22 | 0.06 | -1.06% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | -0.01 | -0.06 | -0.12 | -0.14 | -0.11 | -0.04 | 0.01 | 0.05 | 0.03 | 0.01 | -0.07 | -0.12 | -0.04 | 0.04 | -0.03 | -0.06 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.59 | -2.02 | 2.59 | -2.02 | 1.93 | 0.93 |
| 2013 | 0.46 | 2.24 | -2.78 | 2.24 | -2.78 | -0.09 | -1.35 |
| 2014 | -0.25 | -0.59 | -3.77 | -0.59 | -3.77 | -0.66 | -1.47 |
| 2015 | -0.37 | -0.10 | -3.12 | -0.10 | -3.12 | -0.75 | -1.48 |
| 2016 | -0.59 | -0.86 | -3.90 | -0.86 | -3.90 | 1.21 | 0.36 |
| 2017 | 0.20 | 0.78 | -3.08 | 0.78 | -3.08 | 1.31 | 0.26 |
| 2018 | 0.21 | 1.25 | -2.25 | 1.25 | -2.25 | 0.04 | -0.94 |
| 2019 | -0.57 | -0.58 | -3.74 | -0.58 | -3.74 | 1.68 | 0.78 |
| 2020 | 0.72 | 2.07 | 1.14 | 2.07 | 1.14 | 1.14 | 0.83 |
| 2021 | 0.16 | 0.97 | -0.78 | 0.97 | -0.78 | 1.27 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.93% against 2.94%).
- Against the market: long side 1.50% a year (Sharpe 0.70), short side 1.44% (Sharpe 0.75; positive = its names lagged the market); long share 51%. Raw: long 9.38%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.56% | 0.40 | 0.35 |
| mid | 46% | 1.35% | 0.89 | 0.34 |
| high | 35% | 1.03% | 0.68 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.051% | -1.7% | 1338 |
| AVII@2004-01-02 | SRPT | -0.048% | -1.6% | 2323 |
| ICPT@2012-10-11 | ICPT | -0.043% | -1.5% | 2009 |
| GME@2004-01-02 | GME | -0.043% | -1.5% | 2285 |
| CHRS@2014-11-06 | CHRS | 0.039% | 1.3% | 1491 |
| MGNX@2013-10-10 | MGNX | 0.037% | 1.3% | 1503 |
| MXWL@2004-01-02 | MXWL | -0.034% | -1.2% | 901 |
| SGMS@2004-01-02 | SGMS | -0.032% | -1.1% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.032% | 1.1% | 2390 |
| VECO@2004-01-02 | VECO | 0.031% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2889% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00195 | 140.1% | 0.2729% | 0.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00221 | 88.3% | 0.1952% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1913% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00132 | 145.0% | 0.1910% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00093 | 199.7% | -0.1862% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1771% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00141 | 109.7% | 0.1549% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1526% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00138 | 108.0% | -0.1487% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.03 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **46,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
