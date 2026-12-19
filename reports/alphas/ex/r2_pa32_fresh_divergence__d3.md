# r2_pa32_fresh_divergence__d3

PA32 with the age decay at 3 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 11% / -6% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.40 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.64 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.27% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.48 |
| residual Sharpe after momentum and reversal | 0.53 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.49 |
| rank IC x 100 | -0.17 | -0.20 |
| IC t-stat | -1.40 | -1.42 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.38 |
| Sharpe, gross, best-net half-life | 0.11 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.74 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.53** | -0.30 | 0.41 | 0.70 |
| unsmoothed (h0) | 0.57 | 0.53 | -0.30 | 0.41 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.31 | -0.08 | -0.09 | 0.07 | 0.17 | -0.71 | -0.28 | -0.22 | -0.34 | 0.30 | 0.35 | 0.28 | 0.27 | -0.18 | 0.74 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | 0.57 | -3.99% | 5.13% | 40.7% |
| 2 | -0.61 | 0.36 | -1.63% | 2.35% | 18.7% |
| 5 | -0.36 | 0.24 | -1.02% | 1.44% | 11.4% |
| 10 | -0.30 | 0.11 | -0.92% | 0.99% | 7.9% |
| 20 | -0.33 | -0.04 | -1.08% | 0.70% | 5.6% |
| 40 | -0.38 | -0.17 | -1.38% | 0.53% | 4.2% |
| 60 | -0.42 | -0.23 | -1.58% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.20 | -0.20 | -0.28 | -0.24 | -0.23 | -0.22 | -0.24 | -0.24 | -0.25 | -0.20 | -0.20 | -0.25 | -0.28 | -0.25 | -0.26 | -0.26 | -0.28 | -0.36 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 2.90 | -0.41 | 2.90 | -0.41 | 1.55 | 1.00 |
| 2013 | -0.19 | 0.25 | -4.07 | 0.25 | -4.07 | -0.09 | -0.80 |
| 2014 | -0.21 | -0.22 | -3.52 | -0.22 | -3.52 | -0.08 | -0.69 |
| 2015 | -0.77 | -1.40 | -4.37 | -1.40 | -4.37 | -1.62 | -2.11 |
| 2016 | 0.03 | 1.12 | -1.91 | 1.12 | -1.91 | 1.62 | 1.04 |
| 2017 | -0.23 | -0.09 | -3.46 | -0.09 | -3.46 | -0.63 | -1.17 |
| 2018 | -0.51 | -0.10 | -3.27 | -0.10 | -3.27 | -0.76 | -1.28 |
| 2019 | 0.12 | 0.47 | -2.31 | 0.47 | -2.31 | 0.61 | 0.15 |
| 2020 | -0.16 | 1.28 | 0.21 | 1.28 | 0.21 | 0.39 | 0.18 |
| 2021 | -0.31 | 0.90 | -1.34 | 0.90 | -1.34 | -0.05 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 95% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.40% against 1.38%).
- Against the market: long side 0.98% a year (Sharpe 0.77), short side 0.41% (Sharpe 0.30; positive = its names lagged the market); long share 71%. Raw: long 8.86%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.70% | 0.72 | 0.33 |
| mid | 25% | 0.35% | 0.36 | 0.33 |
| high | 24% | 0.33% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -3.4% | 2273 |
| ICPT@2012-10-11 | ICPT | -0.032% | -2.3% | 1987 |
| SEDG@2015-03-26 | SEDG | -0.031% | -2.3% | 1446 |
| AMC@2013-12-18 | AMC | -0.029% | -2.1% | 1464 |
| SPN@2004-01-02 | SPN | 0.028% | 2.0% | 1756 |
| DALw@2007-04-26 | DAL | 0.026% | 1.9% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.026% | 1.8% | 1485 |
| GHQ@2008-03-20 | IRDM | 0.026% | 1.8% | 2495 |
| FPRX@2013-09-18 | FPRX | -0.025% | -1.8% | 1151 |
| TDSC@2004-01-02 | DDD | -0.024% | -1.8% | 2406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2476% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1842% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1321% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1256% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00125 | 99.8% | -0.1250% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1209% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1169% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00086 | 134.8% | -0.1165% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00121 | 95.2% | -0.1152% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1150% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.21 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **73,173**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
