# r2_ps42_extreme_day_info_split__1530_ts_z

__1530_ts with the winsorised z transform.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 17% / 25% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 2.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 1.31 |
| residual Sharpe after momentum and reversal | 1.08 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.32 |
| rank IC x 100 | 0.16 | 0.23 |
| IC t-stat | 2.01 | 2.37 |
| P&L t-stat, gross, unsmoothed | 3.30 | 3.89 |
| Sharpe, gross, best-net half-life | 0.37 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.08** | 0.02 | 0.21 | 0.01 |
| unsmoothed (h0) | 1.15 | 1.08 | 0.02 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.14 | -0.01 | -0.05 | -0.02 | 0.14 | 0.08 | -0.12 | 0.08 | -0.01 | -0.04 | 0.03 | 0.10 | 0.07 | 0.02 | 0.09 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 1.15 | -5.09% | 15.12% | 120.0% |
| 2 | -0.35 | 0.87 | -1.73% | 5.73% | 45.5% |
| 5 | -0.32 | 0.63 | -1.04% | 2.86% | 22.7% |
| 10 | -0.45 | 0.30 | -1.16% | 1.68% | 13.3% |
| 20 | -0.26 | 0.34 | -0.55% | 1.01% | 8.0% |
| 40 | -0.13 | 0.37 | -0.24% | 0.66% | 5.3% |
| 60 | -0.08 | 0.37 | -0.15% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.08 | 0.03 | 0.09 | -0.01 | 0.07 | 0.11 | 0.04 | 0.01 | -0.02 | 0.05 | 0.01 | -0.01 | -0.03 | 0.02 | 0.15 | 0.04 | 0.13 | 0.00 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.18 | -0.67 | 1.18 | -0.67 | 1.59 | 0.94 |
| 2013 | 0.22 | 3.24 | 0.50 | 3.24 | 0.50 | 0.00 | -0.80 |
| 2014 | -0.29 | 0.27 | -2.24 | 0.27 | -2.24 | -0.08 | -0.58 |
| 2015 | 0.04 | 1.66 | -0.12 | 1.66 | -0.12 | 0.11 | -0.46 |
| 2016 | 0.10 | 0.30 | -1.13 | 0.30 | -1.13 | -0.45 | -1.04 |
| 2017 | 0.18 | 1.05 | -0.69 | 1.05 | -0.69 | 0.89 | 0.39 |
| 2018 | 0.00 | -1.24 | -3.36 | -1.24 | -3.36 | 0.37 | -0.25 |
| 2019 | -0.01 | 1.75 | 0.01 | 1.75 | 0.01 | 0.04 | -0.45 |
| 2020 | 0.97 | 1.89 | 0.64 | 1.89 | 0.64 | 0.99 | 0.72 |
| 2021 | 0.30 | 1.52 | 0.44 | 1.52 | 0.44 | -0.00 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 59% of the gross P&L (17% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 9.60% against 10.24%).
- Against the market: long side 2.97% a year (Sharpe 0.46), short side 7.23% (Sharpe 1.14; positive = its names lagged the market); long share 29%. Raw: long 8.59%, short 1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 3.94% | 0.74 | 0.29 |
| mid | 45% | 4.57% | 0.89 | 0.27 |
| high | 17% | 1.73% | 0.40 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.421% | 4.1% | 3 |
| ICPT@2012-10-11 | ICPT | 0.417% | 4.1% | 70 |
| GME@2004-01-02 | GME | 0.416% | 4.1% | 15 |
| DPII@2004-01-02 | INFI | -0.355% | -3.5% | 28 |
| ITCI@2014-01-31 | ITCI | 0.323% | 3.2% | 41 |
| IDIX@2004-07-22 | IDIX | 0.311% | 3.0% | 5 |
| ACXM@2004-01-02 | RAMP | 0.292% | 2.8% | 83 |
| I@2013-04-18 | I | 0.287% | 2.8% | 8 |
| REGI@2012-01-19 | REGI | 0.257% | 2.5% | 77 |
| EBIX@2004-01-02 | EBIX | 0.236% | 2.3% | 114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06474 | 85.8% | 5.5563% | 5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02484 | 134.8% | 3.3498% | 3.3% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.11500 | 24.2% | 2.7856% | 2.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03360 | 72.0% | 2.4201% | 2.4% |  |
| 2017-02-14 | CYNO@2005-12-09 | CYNO | -0.08488 | 28.0% | -2.3776% | -2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02863 | 79.9% | -2.2891% | -2.2% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | -0.14619 | 14.3% | -2.0903% | -2.0% |  |
| 2017-03-15 | CLVS@2011-11-16 | CLVS | 0.27095 | 7.4% | 2.0154% | 2.0% |  |
| 2015-09-09 | THRX@2004-10-05 | THRX | -0.09430 | -21.1% | 1.9864% | 1.9% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.07346 | 26.9% | 1.9777% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **37,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
