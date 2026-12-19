# r2_ps33_clv_resid__wide

Main with u weighted by 0.5 + U(range / its 63-day median): wide-range days more.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.44 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.75 |
| residual Sharpe after momentum and reversal | 1.03 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.72 |
| rank IC x 100 | -0.15 | -0.26 |
| IC t-stat | -2.43 | -3.27 |
| P&L t-stat, gross, unsmoothed | 3.30 | 2.26 |
| Sharpe, gross, best-net half-life | 0.31 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **1.03** | -0.04 | 0.09 | 0.11 |
| unsmoothed (h0) | 1.13 | 1.03 | -0.04 | 0.09 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.11 | -0.03 | -0.05 | -0.01 | 0.15 | -0.66 | -0.04 | -0.39 | -0.20 | 0.31 | 0.29 | 0.16 | 0.23 | -0.23 | 0.56 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.44 | 1.13 | -8.99% | 10.11% | 80.3% |
| 2 | -3.61 | 0.84 | -4.71% | 5.56% | 44.1% |
| 5 | -2.04 | 0.79 | -2.89% | 3.76% | 29.9% |
| 10 | -1.18 | 0.72 | -1.85% | 2.72% | 21.6% |
| 20 | -0.70 | 0.54 | -1.24% | 1.95% | 15.5% |
| 40 | -0.41 | 0.39 | -0.85% | 1.41% | 11.2% |
| 60 | -0.34 | 0.31 | -0.75% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.24 | -0.28 | -0.20 | -0.11 | -0.10 | -0.16 | -0.14 | -0.10 | -0.11 | -0.15 | -0.12 | -0.04 | -0.01 | -0.05 | -0.08 | -0.14 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 3.56 | -6.00 | 3.56 | -6.00 | 1.27 | 0.59 |
| 2013 | -0.22 | 2.02 | -10.14 | 2.02 | -10.14 | 2.17 | 1.21 |
| 2014 | 0.14 | 2.89 | -7.94 | 2.89 | -7.94 | 0.87 | -0.14 |
| 2015 | -0.19 | -0.08 | -8.90 | -0.08 | -8.90 | -1.15 | -1.73 |
| 2016 | -0.62 | 0.04 | -9.31 | 0.04 | -9.31 | 0.87 | 0.12 |
| 2017 | -0.20 | 0.70 | -10.24 | 0.70 | -10.24 | -0.03 | -0.91 |
| 2018 | -0.05 | 0.38 | -9.60 | 0.38 | -9.60 | -1.27 | -1.99 |
| 2019 | 0.06 | 0.83 | -8.62 | 0.83 | -8.62 | 0.98 | 0.28 |
| 2020 | -0.16 | 0.91 | -4.58 | 0.91 | -4.58 | -0.28 | -0.71 |
| 2021 | -0.42 | 1.19 | -5.72 | 1.19 | -5.72 | 0.91 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.33% against 1.37%).
- Against the market: long side 0.56% a year (Sharpe 0.80), short side 0.81% (Sharpe 1.12; positive = its names lagged the market); long share 41%. Raw: long 8.44%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.37% | 0.49 | 0.34 |
| mid | 21% | 0.29% | 0.40 | 0.33 |
| high | 52% | 0.71% | 1.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | 3.7% | 2283 |
| AVII@2004-01-02 | SRPT | -0.040% | -2.9% | 2326 |
| ICPT@2012-10-11 | ICPT | 0.040% | 2.9% | 2012 |
| CSTM@2013-05-23 | CSTM | 0.032% | 2.3% | 1699 |
| ERI@2014-09-22 | CZR | 0.028% | 2.1% | 1176 |
| FTK@2005-07-27 | FTK | -0.028% | -2.0% | 1447 |
| REGI@2012-01-19 | REGI | -0.024% | -1.7% | 2097 |
| IGT@2004-01-02 | IGT | 0.023% | 1.7% | 2517 |
| SRCL@2004-01-02 | SRCL | -0.022% | -1.6% | 2517 |
| EXPE@2005-08-09 | EXPE | -0.022% | -1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2501% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00105 | 199.7% | -0.2088% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00117 | 121.7% | -0.1419% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1347% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00140 | 92.7% | 0.1297% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1292% | 0.9% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00170 | 69.1% | -0.1178% | -0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00134 | 84.4% | -0.1131% | -0.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00138 | 77.5% | -0.1071% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00079 | 134.8% | 0.1069% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.25 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **79,739**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
