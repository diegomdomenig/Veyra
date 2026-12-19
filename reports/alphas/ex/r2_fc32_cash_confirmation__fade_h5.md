# r2_fc32_cash_confirmation__fade_h5

__fade (e x conf = |e| c) held 5 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.57** |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.59 / 1.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.64 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 4.64 |
| IC t-stat (Newey-West, 10 lags) | 7.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0225 / 7.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.57 | 1.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.57 | 1.30 |
| residual Sharpe after momentum and reversal | 1.59 | 1.39 |
| Sharpe, gross, returns clipped at ±30% | 1.64 | 1.39 |
| rank IC x 100 | 0.66 | 0.65 |
| IC t-stat | 7.96 | 7.36 |
| P&L t-stat, gross, unsmoothed | 5.14 | 4.22 |
| Sharpe, gross, best-net half-life | 0.49 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.57 | **1.59** | 0.09 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.57 | 1.59 | 0.09 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.02 | 0.01 | -0.01 | -0.09 | 0.48 | -0.02 | 0.21 | 0.08 | -0.19 | -0.22 | -0.02 | -0.14 | 0.31 | 0.33 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 1.57 | 0.20% | 4.15% | 33.0% |
| 2 | -0.11 | 1.04 | -0.25% | 2.55% | 20.2% |
| 5 | -0.52 | 0.68 | -0.82% | 1.70% | 13.5% |
| 10 | -0.64 | 0.49 | -0.89% | 1.35% | 10.7% |
| 20 | -0.15 | 0.46 | -0.22% | 0.64% | 5.1% |
| 40 | 0.02 | 0.47 | 0.04% | 0.46% | 3.6% |
| 60 | 0.08 | 0.49 | 0.14% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.40 | 0.31 | 0.21 | 0.15 | 0.10 | 0.11 | 0.16 | 0.13 | 0.12 | 0.11 | 0.09 | 0.15 | 0.11 | 0.06 | 0.07 | 0.06 | 0.03 | -0.02 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.61 | -0.56 | 1.61 | -0.56 | 1.77 | 1.35 |
| 2013 | 0.69 | 2.31 | -0.29 | 2.31 | -0.29 | 0.88 | 0.32 |
| 2014 | 0.46 | 2.24 | -0.28 | 2.24 | -0.28 | 0.86 | 0.28 |
| 2015 | 1.16 | 3.85 | 2.09 | 3.85 | 2.09 | 1.94 | 1.50 |
| 2016 | 0.81 | 2.91 | 1.08 | 2.91 | 1.08 | -0.95 | -1.35 |
| 2017 | 1.34 | 3.54 | 1.54 | 3.54 | 1.54 | 0.78 | 0.37 |
| 2018 | 0.79 | 2.47 | 0.86 | 2.47 | 0.86 | 2.37 | 1.93 |
| 2019 | 0.51 | 0.47 | -1.49 | 0.47 | -1.49 | -0.95 | -1.38 |
| 2020 | 0.35 | 0.54 | -0.27 | 0.54 | -0.27 | -1.68 | -2.00 |
| 2021 | -0.01 | -0.16 | -1.47 | -0.16 | -1.47 | 1.62 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.57

- Top 1% of name-days: 38% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 4.53% against 4.45%).
- Against the market: long side 2.74% a year (Sharpe 1.22), short side 1.71% (Sharpe 0.71; positive = its names lagged the market); long share 62%. Raw: long 2.96%, short 1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 2.97% | 1.63 | 0.12 |
| mid | 24% | 1.08% | 0.64 | 0.13 |
| high | 9% | 0.41% | 0.27 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMTL@2004-01-02 | CMTL | 0.233% | 5.2% | 105 |
| CTRN@2005-05-18 | CTRN | 0.157% | 3.5% | 79 |
| TDSC@2004-01-02 | DDD | -0.156% | -3.5% | 164 |
| ITEK@2015-02-18 | RCKT | -0.154% | -3.4% | 40 |
| LORL@2005-12-08 | LORL | 0.148% | 3.3% | 152 |
| HQY@2014-07-31 | HQY | 0.143% | 3.2% | 67 |
| DDS@2004-01-02 | DDS | 0.143% | 3.2% | 106 |
| FRAN@2011-07-22 | FRAN | -0.143% | -3.2% | 59 |
| TGI@2004-01-02 | TGI | 0.140% | 3.1% | 158 |
| FLEX@2004-01-02 | FLEX | 0.128% | 2.9% | 108 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.05575 | -26.2% | 1.4606% | 3.3% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04667 | -29.9% | -1.3947% | -3.1% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02216 | 58.4% | -1.2940% | -2.9% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.03907 | -32.2% | 1.2596% | 2.8% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.04264 | 22.9% | 0.9752% | 2.2% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.04746 | -19.6% | -0.9290% | -2.1% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.04134 | -21.8% | 0.9014% | 2.0% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.03663 | 23.6% | -0.8653% | -1.9% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.05553 | -15.5% | 0.8612% | 1.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01812 | 46.8% | -0.8486% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.11 | 0.38 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **78,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
