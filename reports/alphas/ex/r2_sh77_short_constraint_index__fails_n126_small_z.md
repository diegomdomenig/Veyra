# r2_sh77_short_constraint_index__fails_n126_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), fd_126 in component 1, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 16% / -11% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 2.34% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.98% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.65 |
| residual Sharpe after momentum and reversal | 1.01 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.74 |
| rank IC x 100 | 0.13 | 0.33 |
| IC t-stat | 1.26 | 2.96 |
| P&L t-stat, gross, unsmoothed | 2.90 | 1.88 |
| Sharpe, gross, best-net half-life | 0.95 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.50 |
| best-net half-life | 5 | 10 |
| style R² | 0.48 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **1.01** | -0.08 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.98 | 1.01 | -0.08 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.00 | -0.41 | -0.04 | 0.17 | -0.55 | -0.11 | -0.02 | -0.06 | 0.17 | 0.13 | 0.19 | 0.30 | 0.16 | -0.23 | 0.48 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.69 | 0.98 | 2.23% | 0.69% | 5.5% |
| 2 | 0.72 | 0.96 | 2.31% | 0.52% | 4.1% |
| 5 | 0.73 | 0.95 | 2.34% | 0.46% | 3.6% |
| 10 | 0.73 | 0.94 | 2.30% | 0.42% | 3.3% |
| 20 | 0.70 | 0.90 | 2.19% | 0.39% | 3.1% |
| 40 | 0.65 | 0.85 | 2.01% | 0.37% | 3.0% |
| 60 | 0.62 | 0.82 | 1.92% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.14 | 0.13 | 0.13 | 0.14 | 0.13 | 0.12 | 0.13 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 3.24 | 2.87 | 3.24 | 2.87 | 3.13 | 2.85 |
| 2013 | 0.36 | 0.38 | 0.02 | 0.38 | 0.02 | 0.25 | -0.02 |
| 2014 | -0.12 | 2.00 | 1.62 | 2.00 | 1.62 | 2.04 | 1.76 |
| 2015 | 0.02 | 1.13 | 0.82 | 1.13 | 0.82 | 1.40 | 1.16 |
| 2016 | 0.97 | 3.09 | 2.78 | 3.09 | 2.78 | 3.05 | 2.81 |
| 2017 | -0.09 | 0.37 | 0.06 | 0.37 | 0.06 | 0.16 | -0.07 |
| 2018 | 0.08 | 0.71 | 0.37 | 0.71 | 0.37 | 0.62 | 0.36 |
| 2019 | -0.08 | 0.69 | 0.34 | 0.69 | 0.34 | 0.65 | 0.37 |
| 2020 | -0.61 | -1.24 | -1.47 | -1.24 | -1.47 | -1.32 | -1.50 |
| 2021 | 0.25 | 1.29 | 1.08 | 1.29 | 1.08 | 1.32 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: -36% of the gross P&L (16% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.25% against 3.18%).
- Against the market: long side 1.15% a year (Sharpe 0.46), short side 2.01% (Sharpe 0.67; positive = its names lagged the market); long share 37%. Raw: long 9.03%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 3.99% | 1.07 | 0.66 |
| mid | -26% | -0.84% | -0.29 | 0.34 |
| high | 1% | 0.02% | 0.40 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.126% | -4.0% | 495 |
| MGNX@2013-10-10 | MGNX | 0.097% | 3.1% | 1658 |
| ALLK@2018-07-19 | ALLK | -0.094% | -3.0% | 485 |
| PRTA@2012-12-21 | PRTA | 0.090% | 2.8% | 1907 |
| PTC@2004-01-02 | PAR | -0.085% | -2.7% | 441 |
| USNA@2004-01-02 | USNA | -0.084% | -2.6% | 2501 |
| SPWRA@2008-09-30 | SPWR | -0.078% | -2.4% | 819 |
| VPRT@2005-09-30 | CMPR | -0.076% | -2.4% | 2165 |
| KERX@2004-01-02 | KERX | 0.075% | 2.4% | 695 |
| GKOS@2015-06-25 | GKOS | -0.074% | -2.3% | 1143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00448 | 171.6% | -0.7690% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00243 | 230.9% | 0.5600% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00322 | 168.1% | -0.5417% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00357 | 151.2% | -0.5396% | -1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00462 | 110.5% | -0.5108% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00172 | 281.1% | 0.4825% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00302 | 146.0% | 0.4413% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00299 | 130.0% | -0.3889% | -1.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00470 | 82.2% | -0.3866% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00265 | 130.4% | 0.3451% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.27 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **77,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
