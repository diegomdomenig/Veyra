# r2_nw71_busy_day_distraction__tot_h21

Post-hoc: as __tot, decayed over 21 sessions.

Family NW, catalogue idea NW71; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.83** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.98 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.47 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 21% / 39% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.47 |
| Sharpe, net, traded one session later | 1.46 |
| Sharpe, net of the cost model ($100M) | 1.00 |
| annual return, net of 5 bps | 3.54% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 3.57% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.83 | 1.57 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.09 | -0.22 |
| residual Sharpe after momentum and reversal | 1.98 | 2.05 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.28 |
| rank IC x 100 | 0.08 | 0.05 |
| IC t-stat | 0.82 | 0.52 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.37 |
| Sharpe, gross, best-net half-life | 1.83 | 1.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.47 | 1.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.83 | **1.98** | 0.20 | -0.09 | 0.21 |
| unsmoothed (h0) | -0.09 | -0.06 | 0.05 | -0.26 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.33 | -0.08 | -0.04 | -0.05 | -0.25 | 0.42 | 0.15 | 0.03 | 0.24 | -0.04 | -0.00 | 0.20 | 0.00 | -0.03 | 0.27 | 1.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.09 | -3.88% | 3.24% | 25.7% |
| 2 | -0.24 | 0.46 | -0.79% | 2.06% | 16.3% |
| 5 | 0.56 | 1.16 | 1.67% | 1.52% | 12.0% |
| 10 | 1.13 | 1.62 | 3.12% | 1.12% | 8.9% |
| 20 | 1.35 | 1.76 | 3.47% | 0.81% | 6.4% |
| 40 | 1.47 | 1.83 | 3.54% | 0.61% | 4.8% |
| 60 | 1.24 | 1.58 | 2.92% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.04 | 0.07 | 0.00 | 0.07 | 0.24 | 0.16 | 0.13 | 0.16 | 0.25 | 0.19 | 0.19 | 0.18 | 0.21 | 0.19 | 0.25 | 0.23 | 0.21 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 1.95 | 1.59 | 1.23 | 0.34 | 1.95 | 1.59 |
| 2023 | -0.10 | 1.70 | 1.35 | -1.29 | -2.12 | 1.70 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.83

- Top 1% of name-days: 87% of the gross P&L (21% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 3.29% against 4.39%).
- Against the market: long side 0.85% a year (Sharpe 0.51), short side 3.57% (Sharpe 1.85; positive = its names lagged the market); long share 19%. Raw: long 1.72%, short 2.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.58% | 1.28 | 0.28 |
| mid | 62% | 2.73% | 1.71 | 0.34 |
| high | 2% | 0.08% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.349% | 7.9% | 20 |
| TPTX@2019-04-17 |  | 0.329% | 7.5% | 168 |
| SI@2019-11-07 | SI | 0.312% | 7.1% | 314 |
| IMGN@2004-01-02 | IMGN | 0.262% | 6.0% | 199 |
| TPIC@2016-07-22 | TPIC | 0.237% | 5.4% | 439 |
| DWAC@2021-09-30 | DWAC | 0.230% | 5.2% | 312 |
| TGTX@2013-05-30 | TGTX | 0.220% | 5.0% | 355 |
| PTIE@2004-01-02 | SAVA | -0.212% | -4.8% | 501 |
| CUTR@2004-03-31 | CUTR | -0.196% | -4.5% | 461 |
| RYTM@2017-10-05 | RYTM | 0.193% | 4.4% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.01082 | 66.5% | 0.7190% | 8.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00518 | 118.4% | 0.6133% | 7.0% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | 0.01052 | 35.6% | 0.3743% | 4.3% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00532 | 65.7% | 0.3494% | 4.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00237 | 135.8% | 0.3218% | 3.7% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00489 | -63.8% | 0.3122% | 3.6% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.01326 | 19.7% | -0.2609% | -3.0% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00687 | 32.0% | -0.2196% | -2.5% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00268 | -80.6% | 0.2163% | 2.5% | yes |
| 2022-10-20 | APRN@2017-06-29 | APRN | -0.01931 | 10.7% | -0.2063% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -203% of the gross P&L (15% of the absolute contributions); top 10 names: 554%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.52% against -0.39%).
- Against the market: long side -0.74% a year (Sharpe -0.28), short side 0.22% (Sharpe 0.06; positive = its names lagged the market); long share 142%. Raw: long 0.20%, short -0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -320% | 1.23% | 0.52 | 0.26 |
| mid | 100% | -0.39% | -0.13 | 0.33 |
| high | 320% | -1.23% | -0.57 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -1.373% | 356.3% | 112 |
| PTIE@2004-01-02 | SAVA | -0.723% | 187.6% | 166 |
| CUTR@2004-03-31 | CUTR | -0.534% | 138.5% | 156 |
| EBS@2006-11-15 | EBS | -0.470% | 121.9% | 127 |
| CVNA@2017-04-28 | CVNA | 0.469% | -121.7% | 165 |
| ATRA@2014-10-16 | ATRA | 0.458% | -119.0% | 63 |
| MRTX@2013-07-15 | MRTX | -0.417% | 108.2% | 126 |
| COIN@2021-04-14 | COIN | 0.416% | -107.9% | 222 |
| SMTC@2004-01-02 | SMTC | 0.342% | -88.7% | 97 |
| NGM@2019-04-04 | NGM | -0.302% | 78.3% | 111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.01423 | 198.9% | -2.8300% | 369.5% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | 0.01170 | -40.5% | -0.4745% | 62.0% |  |
| 2022-11-03 | AUPH@2014-09-02 | AUPH | -0.01354 | -31.9% | 0.4324% | -56.5% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00817 | 49.2% | -0.4025% | 52.6% |  |
| 2022-09-09 | FHC@2007-07-09 | VERU | -0.01824 | 21.9% | -0.4000% | 52.2% |  |
| 2022-04-25 | AXSM@2015-11-19 | AXSM | 0.01804 | -22.0% | -0.3969% | 51.8% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | 0.01294 | -30.7% | -0.3966% | 51.8% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | -0.00979 | -40.4% | 0.3960% | -51.7% |  |
| 2023-08-09 | CUTR@2004-03-31 | CUTR | 0.01737 | -22.5% | -0.3912% | 51.1% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.01235 | 30.0% | -0.3705% | 48.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.29 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **6,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
