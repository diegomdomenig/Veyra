# r2_ps56_rev_gate_ac_lag__1530_w21_pos

__1530_w21, the follow side only (rho_1 > 0).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 132% / 15% / 41% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.82 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 16.2% |
| cost-model cost a year | 6.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.14% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.36 |
| residual Sharpe after momentum and reversal | 0.55 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.36 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 0.73 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.72 | 1.23 |
| Sharpe, gross, best-net half-life | 0.16 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.55** | -0.04 | -0.23 | 0.11 |
| unsmoothed (h0) | 0.23 | 0.55 | -0.04 | -0.23 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.32 | -0.02 | 0.11 | -0.06 | -0.17 | 0.58 | 0.44 | 0.23 | 0.28 | -0.28 | -0.34 | -0.23 | -0.24 | 0.15 | 0.63 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.82 | 0.23 | -14.86% | 15.20% | 120.6% |
| 2 | -3.75 | -0.33 | -11.44% | 10.19% | 80.9% |
| 5 | -2.84 | -0.47 | -8.46% | 6.80% | 54.0% |
| 10 | -2.20 | -0.45 | -6.31% | 4.77% | 37.8% |
| 20 | -1.51 | -0.25 | -4.29% | 3.33% | 26.4% |
| 40 | -0.89 | 0.02 | -2.60% | 2.40% | 19.0% |
| 60 | -0.59 | 0.16 | -1.79% | 2.04% | 16.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.03 | -0.03 | 0.22 | 0.05 | -0.07 | -0.03 | 0.03 | 0.19 | 0.12 | -0.06 | 0.02 | -0.11 | 0.12 | 0.00 | -0.02 | -0.06 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.19 | -11.20 | -0.19 | -11.20 | -1.03 | -2.16 |
| 2013 | 0.33 | 1.76 | -11.01 | 1.76 | -11.01 | 0.52 | -0.77 |
| 2014 | 0.08 | 0.74 | -8.30 | 0.74 | -8.30 | 0.97 | 0.04 |
| 2015 | -0.26 | 0.14 | -7.84 | 0.14 | -7.84 | 1.90 | 1.15 |
| 2016 | -0.30 | -1.50 | -9.29 | -1.50 | -9.29 | -1.19 | -2.22 |
| 2017 | -0.30 | -1.03 | -11.16 | -1.03 | -11.16 | 0.08 | -1.07 |
| 2018 | 0.21 | -0.29 | -9.91 | -0.29 | -9.91 | 1.45 | 0.42 |
| 2019 | 0.69 | 3.26 | -5.83 | 3.26 | -5.83 | -1.06 | -1.89 |
| 2020 | 0.09 | 0.58 | -2.11 | 0.58 | -2.11 | 0.14 | -0.24 |
| 2021 | -0.01 | -0.42 | -5.35 | -0.42 | -5.35 | -0.13 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 132% of the gross P&L (15% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.54% against 0.59%).
- Against the market: long side 0.25% a year (Sharpe 0.19), short side 0.34% (Sharpe 0.22; positive = its names lagged the market); long share 42%. Raw: long 8.13%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.19% | 0.18 | 0.32 |
| mid | 22% | 0.13% | 0.10 | 0.34 |
| high | 46% | 0.27% | 0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.069% | 11.7% | 1383 |
| AMC@2013-12-18 | AMC | 0.040% | 6.7% | 1491 |
| RAD@2004-01-02 | RAD | 0.037% | 6.3% | 1488 |
| WRLD@2004-01-02 | WRLD | 0.034% | 5.7% | 2480 |
| XON@2013-08-08 |  | -0.034% | -5.7% | 1343 |
| Z@2011-07-20 | Z | 0.033% | 5.6% | 2391 |
| KMRT@2004-01-02 | SHLD | 0.032% | 5.4% | 1490 |
| PTEN@2004-01-02 | PTEN | 0.032% | 5.4% | 2096 |
| PBYI@2012-10-19 | PBYI | -0.031% | -5.3% | 1951 |
| HIIQ@2013-02-08 |  | 0.031% | 5.2% | 747 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00116 | 295.4% | -0.3413% | -5.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 230.9% | 0.3010% | 5.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00181 | 134.8% | 0.2436% | 4.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00225 | 95.2% | 0.2139% | 3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00103 | 199.7% | -0.2049% | -3.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00157 | 108.0% | -0.1699% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1681% | 2.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00133 | 110.5% | -0.1475% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1400% | -2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00160 | 87.0% | -0.1392% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.12 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **67,587**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
