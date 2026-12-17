# r2_pr17_predicted_jump_premium__annual_q12_w14

Any event 364, 728 or 1,092 days back, window -14..+3.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.94 |
| residual Sharpe after momentum and reversal | 0.92 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.83 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 2.37 | 2.58 |
| P&L t-stat, gross, unsmoothed | 2.94 | 2.74 |
| Sharpe, gross, best-net half-life | 0.42 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.92** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.97 | 0.92 | -0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.13 | 0.04 | 0.01 | 0.08 | -0.18 | -0.01 | -0.33 | 0.10 | 0.08 | 0.12 | 0.22 | 0.10 | -0.17 | 0.18 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.97 | -1.60% | 2.46% | 19.5% |
| 2 | -0.84 | 0.88 | -1.00% | 1.78% | 14.1% |
| 5 | -0.88 | 0.59 | -1.05% | 1.51% | 12.0% |
| 10 | -0.93 | 0.33 | -1.13% | 1.27% | 10.1% |
| 20 | -0.73 | 0.25 | -0.95% | 1.02% | 8.1% |
| 40 | -0.37 | 0.34 | -0.53% | 0.76% | 6.0% |
| 60 | -0.16 | 0.42 | -0.25% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.15 | 0.13 | 0.05 | -0.04 | -0.10 | -0.14 | -0.15 | -0.17 | -0.23 | -0.24 | -0.23 | -0.27 | -0.26 | -0.25 | -0.24 | -0.21 | -0.21 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 2.26 | -0.41 | 2.26 | -0.41 | -0.17 | -0.77 |
| 2013 | 0.08 | -1.11 | -4.54 | -1.11 | -4.54 | 0.90 | 0.13 |
| 2014 | 0.30 | 0.68 | -2.33 | 0.68 | -2.33 | 0.39 | -0.36 |
| 2015 | 0.56 | 0.64 | -1.90 | 0.64 | -1.90 | 0.33 | -0.25 |
| 2016 | 0.65 | 2.59 | -0.10 | 2.59 | -0.10 | 2.15 | 1.64 |
| 2017 | -0.05 | 0.35 | -2.29 | 0.35 | -2.29 | -0.82 | -1.48 |
| 2018 | 0.07 | 0.36 | -2.32 | 0.36 | -2.32 | -0.82 | -1.52 |
| 2019 | 0.11 | 1.06 | -1.51 | 1.06 | -1.51 | -0.92 | -1.58 |
| 2020 | 0.03 | 2.34 | 0.82 | 2.34 | 0.82 | -0.25 | -0.74 |
| 2021 | -0.04 | -0.31 | -2.40 | -0.31 | -2.40 | 2.32 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 71% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 0.92% against 1.11%).
- Against the market: long side 1.09% a year (Sharpe 1.05), short side 0.03% (Sharpe 0.05; positive = its names lagged the market); long share 97%. Raw: long 8.92%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.54% | 0.71 | 0.32 |
| mid | 36% | 0.40% | 0.57 | 0.33 |
| high | 15% | 0.17% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.060% | 5.4% | 1412 |
| GEB@2004-01-02 | INO | 0.035% | 3.1% | 1122 |
| SYNA@2004-01-02 | SYNA | 0.034% | 3.1% | 2517 |
| CIR@2004-01-02 | CIR | 0.033% | 2.9% | 2454 |
| PTCT@2013-06-20 | PTCT | -0.031% | -2.8% | 1643 |
| AL@2011-04-19 | AL | 0.031% | 2.8% | 2271 |
| GIII@2004-01-02 | GIII | 0.029% | 2.7% | 2517 |
| TDSC@2004-01-02 | DDD | -0.029% | -2.6% | 2420 |
| OPK@2007-06-13 | OPK | -0.029% | -2.6% | 1301 |
| VSTO@2015-02-10 | VSTO | 0.029% | 2.6% | 1308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00223 | 193.5% | 0.4315% | 3.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00138 | 229.0% | 0.3166% | 2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00197 | 146.0% | 0.2882% | 2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2216% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1983% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1918% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00128 | 121.7% | 0.1562% | 1.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00179 | 86.9% | 0.1552% | 1.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00186 | 76.6% | 0.1425% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1317% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.18 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **4,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
