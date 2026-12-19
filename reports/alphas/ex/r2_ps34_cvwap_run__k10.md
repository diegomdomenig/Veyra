# r2_ps34_cvwap_run__k10

Minus 2^(-j/5) c over the 10 newest full days.

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.37 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 12.0% |
| cost-model cost a year | 3.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.77% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.96 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.19 | 0.92 |
| residual Sharpe after momentum and reversal | 0.96 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 0.98 |
| rank IC x 100 | 0.07 | 0.14 |
| IC t-stat | 0.65 | 0.94 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.46 |
| Sharpe, gross, best-net half-life | 0.84 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.13 |
| best-net half-life | 10 | 5 |
| style R² | 0.43 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **0.96** | -0.03 | 0.50 | 0.60 |
| unsmoothed (h0) | 1.19 | 0.96 | -0.03 | 0.50 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.27 | 0.04 | -0.11 | 0.05 | 0.29 | -0.24 | -0.49 | -0.11 | -0.20 | 0.15 | 0.25 | 0.19 | 0.18 | -0.03 | 0.43 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 1.19 | -3.34% | 6.00% | 47.6% |
| 2 | -0.22 | 1.18 | -0.49% | 2.88% | 22.8% |
| 5 | 0.02 | 1.05 | 0.04% | 2.02% | 16.0% |
| 10 | 0.06 | 0.84 | 0.12% | 1.51% | 12.0% |
| 20 | -0.03 | 0.55 | -0.07% | 1.12% | 8.9% |
| 40 | -0.14 | 0.28 | -0.36% | 0.84% | 6.6% |
| 60 | -0.20 | 0.17 | -0.52% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.09 | 0.03 | 0.07 | 0.10 | 0.01 | 0.08 | 0.06 | 0.11 | 0.15 | 0.06 | -0.00 | -0.05 | -0.07 | -0.15 | -0.19 | -0.18 | -0.25 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.08 | -3.48 | 1.08 | -3.48 | 1.96 | 0.72 |
| 2013 | 0.19 | 1.98 | -3.43 | 1.98 | -3.43 | 0.29 | -1.15 |
| 2014 | 0.02 | 0.26 | -3.26 | 0.26 | -3.26 | 0.12 | -0.92 |
| 2015 | 0.25 | 1.63 | -1.63 | 1.63 | -1.63 | -0.10 | -0.91 |
| 2016 | -0.24 | 0.62 | -2.80 | 0.62 | -2.80 | 0.50 | -0.53 |
| 2017 | 0.23 | 0.93 | -3.15 | 0.93 | -3.15 | 0.47 | -0.56 |
| 2018 | -0.10 | 0.31 | -3.97 | 0.31 | -3.97 | -0.37 | -1.35 |
| 2019 | -0.10 | 0.42 | -3.50 | 0.42 | -3.50 | 2.10 | 1.22 |
| 2020 | 0.60 | 2.47 | 1.30 | 2.47 | 1.30 | 1.16 | 0.74 |
| 2021 | 0.01 | 1.55 | -0.70 | 1.55 | -0.70 | 2.06 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.88% against 2.91%).
- Against the market: long side 1.66% a year (Sharpe 1.22), short side 1.26% (Sharpe 1.05; positive = its names lagged the market); long share 57%. Raw: long 9.54%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.71% | 0.62 | 0.34 |
| mid | 49% | 1.41% | 1.26 | 0.34 |
| high | 27% | 0.79% | 0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CZR@2012-02-08 |  | -0.042% | -1.4% | 1819 |
| AVII@2004-01-02 | SRPT | -0.035% | -1.2% | 2327 |
| PCR@2004-01-02 | TPC | 0.034% | 1.2% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.033% | 1.1% | 2517 |
| SIG@2004-11-16 | SIG | 0.033% | 1.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 1.0% | 2054 |
| AXSM@2015-11-19 | AXSM | -0.028% | -1.0% | 695 |
| ALNY@2004-05-28 | ALNY | -0.027% | -0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.9% | 901 |
| BAS@2005-12-09 | BAS | 0.027% | 0.9% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2646% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1623% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1536% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1463% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1422% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1384% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00125 | 109.7% | 0.1375% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1348% | -0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00199 | 67.9% | -0.1348% | -0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00138 | 92.7% | -0.1283% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.21 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **80,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
