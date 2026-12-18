# r2_ps42_extreme_day_info_split__1530_ts_f15

__1530_ts with the live-name floor at 15 instead of 30.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 18% / 24% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.74 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.95 | 0.73 |
| residual Sharpe after momentum and reversal | 0.89 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.72 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.75 | 1.79 |
| P&L t-stat, gross, unsmoothed | 2.74 | 2.21 |
| Sharpe, gross, best-net half-life | 0.39 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.89** | 0.01 | 0.20 | 0.01 |
| unsmoothed (h0) | 0.95 | 0.89 | 0.01 | 0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.11 | -0.01 | -0.05 | -0.01 | 0.13 | 0.12 | -0.10 | 0.08 | 0.02 | -0.04 | 0.02 | 0.09 | 0.05 | 0.02 | 0.08 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.95 | -7.94% | 17.07% | 135.5% |
| 2 | -0.58 | 0.74 | -2.93% | 6.44% | 51.1% |
| 5 | -0.41 | 0.60 | -1.42% | 3.23% | 25.7% |
| 10 | -0.38 | 0.41 | -1.02% | 1.88% | 14.9% |
| 20 | -0.25 | 0.42 | -0.50% | 1.09% | 8.7% |
| 40 | -0.17 | 0.37 | -0.31% | 0.73% | 5.8% |
| 60 | -0.10 | 0.39 | -0.18% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.05 | 0.05 | 0.06 | -0.00 | 0.10 | 0.11 | -0.04 | -0.01 | -0.01 | 0.04 | 0.03 | -0.00 | 0.00 | 0.03 | 0.05 | 0.03 | 0.06 | -0.03 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.05 | -0.92 | 1.05 | -0.92 | 0.67 | 0.02 |
| 2013 | 0.19 | 3.01 | 0.31 | 3.01 | 0.31 | 0.26 | -0.56 |
| 2014 | -0.24 | 0.16 | -2.38 | 0.16 | -2.38 | -0.30 | -0.91 |
| 2015 | 0.04 | 1.91 | 0.11 | 1.91 | 0.11 | 0.59 | -0.01 |
| 2016 | 0.01 | -0.06 | -1.65 | -0.06 | -1.65 | -0.50 | -1.14 |
| 2017 | 0.12 | 0.27 | -1.55 | 0.27 | -1.55 | 0.71 | 0.17 |
| 2018 | -0.05 | -1.38 | -3.58 | -1.38 | -3.58 | 0.53 | -0.18 |
| 2019 | 0.13 | 2.72 | 0.88 | 2.72 | 0.88 | 0.46 | -0.07 |
| 2020 | 0.57 | 0.76 | -0.43 | 0.76 | -0.43 | 1.02 | 0.73 |
| 2021 | 0.16 | 1.26 | 0.11 | 1.26 | 0.11 | 0.04 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 59% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 8.79% against 9.35%).
- Against the market: long side 2.80% a year (Sharpe 0.40), short side 6.52% (Sharpe 0.94; positive = its names lagged the market); long share 30%. Raw: long 9.08%, short 0.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 5.14% | 0.87 | 0.32 |
| mid | 29% | 2.72% | 0.47 | 0.30 |
| high | 16% | 1.49% | 0.31 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.432% | 4.6% | 77 |
| IPOC@2020-06-12 | CLOV | 0.397% | 4.2% | 3 |
| GME@2004-01-02 | GME | 0.385% | 4.1% | 18 |
| HZNP@2011-07-28 | HZNP | 0.375% | 4.0% | 73 |
| ACXM@2004-01-02 | RAMP | 0.328% | 3.5% | 89 |
| ITCI@2014-01-31 | ITCI | 0.325% | 3.5% | 53 |
| REGI@2012-01-19 | REGI | 0.321% | 3.4% | 86 |
| ESPR@2013-06-26 | ESPR | -0.318% | -3.4% | 76 |
| DVAX@2004-02-19 | DVAX | -0.312% | -3.3% | 32 |
| I@2013-04-18 | I | 0.309% | 3.3% | 8 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06138 | 85.8% | 5.2679% | 5.6% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.13193 | 28.3% | -3.7367% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02478 | 134.8% | 3.3417% | 3.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.03676 | 74.1% | -2.7254% | -2.9% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.06841 | 37.3% | 2.5539% | 2.7% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.09277 | 26.9% | 2.4977% | 2.7% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.10299 | 24.2% | 2.4948% | 2.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.03016 | 79.9% | -2.4115% | -2.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03117 | 72.0% | 2.2450% | 2.4% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.07947 | -27.8% | -2.2103% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.05 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **38,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
