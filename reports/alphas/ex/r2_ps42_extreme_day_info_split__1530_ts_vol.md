# r2_ps42_extreme_day_info_split__1530_ts_vol

__1530_ts sized by volatility (scale='vol').

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 16% / 30% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 1.31 |
| residual Sharpe after momentum and reversal | 1.03 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 1.30 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.87 | 1.76 |
| P&L t-stat, gross, unsmoothed | 3.09 | 3.92 |
| Sharpe, gross, best-net half-life | 0.75 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.03** | 0.03 | 0.15 | 0.01 |
| unsmoothed (h0) | 1.09 | 1.03 | 0.03 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.14 | -0.02 | -0.04 | -0.01 | 0.17 | 0.09 | -0.16 | 0.11 | -0.01 | -0.03 | 0.03 | 0.09 | 0.07 | 0.05 | 0.11 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 1.09 | -7.38% | 15.17% | 120.4% |
| 2 | -0.67 | 0.95 | -2.60% | 6.08% | 48.2% |
| 5 | -0.42 | 0.92 | -1.05% | 3.11% | 24.7% |
| 10 | -0.42 | 0.61 | -0.85% | 1.84% | 14.6% |
| 20 | -0.17 | 0.64 | -0.29% | 1.11% | 8.8% |
| 40 | 0.06 | 0.74 | 0.09% | 0.72% | 5.7% |
| 60 | 0.13 | 0.75 | 0.18% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.06 | 0.02 | 0.04 | -0.01 | 0.12 | 0.11 | 0.00 | 0.01 | -0.02 | 0.03 | 0.04 | 0.02 | 0.01 | 0.01 | 0.06 | 0.03 | 0.09 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.42 | -0.72 | 1.42 | -0.72 | 2.39 | 1.48 |
| 2013 | 0.22 | 3.51 | 0.36 | 3.51 | 0.36 | 0.53 | -0.62 |
| 2014 | -0.29 | 0.07 | -2.81 | 0.07 | -2.81 | 0.27 | -0.67 |
| 2015 | 0.00 | 1.97 | -0.25 | 1.97 | -0.25 | 0.85 | -0.00 |
| 2016 | 0.13 | 0.45 | -1.36 | 0.45 | -1.36 | -0.22 | -1.02 |
| 2017 | 0.19 | 1.02 | -1.26 | 1.02 | -1.26 | 1.80 | 1.07 |
| 2018 | -0.07 | -1.53 | -4.08 | -1.53 | -4.08 | 0.72 | -0.16 |
| 2019 | 0.04 | 1.53 | -0.55 | 1.53 | -0.55 | 0.08 | -0.60 |
| 2020 | 0.86 | 1.30 | -0.17 | 1.30 | -0.17 | 1.20 | 0.89 |
| 2021 | 0.23 | 1.26 | -0.11 | 1.26 | -0.11 | 0.29 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 86% of the gross P&L (16% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 7.46% against 7.99%).
- Against the market: long side 2.01% a year (Sharpe 0.37), short side 5.94% (Sharpe 1.14; positive = its names lagged the market); long share 25%. Raw: long 7.63%, short 0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 3.43% | 0.80 | 0.28 |
| mid | 44% | 3.55% | 0.85 | 0.27 |
| high | 13% | 1.01% | 0.27 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.376% | 4.7% | 3 |
| ACXM@2004-01-02 | RAMP | 0.284% | 3.6% | 83 |
| ICPT@2012-10-11 | ICPT | 0.268% | 3.4% | 70 |
| AERI@2013-10-25 | AERI | 0.226% | 2.8% | 49 |
| I@2013-04-18 | I | 0.225% | 2.8% | 8 |
| IDIX@2004-07-22 | IDIX | 0.218% | 2.7% | 5 |
| GME@2004-01-02 | GME | 0.217% | 2.7% | 15 |
| REGI@2012-01-19 | REGI | 0.207% | 2.6% | 77 |
| LE@2014-04-07 | LE | 0.196% | 2.5% | 24 |
| EBIX@2004-01-02 | EBIX | 0.189% | 2.4% | 114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.05473 | 85.8% | 4.6971% | 5.9% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.08009 | 24.2% | 1.9401% | 2.4% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | -0.13338 | 14.3% | -1.9072% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01380 | 134.8% | 1.8612% | 2.3% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.06617 | -27.8% | -1.8403% | -2.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02465 | 72.0% | 1.7755% | 2.2% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.04805 | 35.2% | 1.6893% | 2.1% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | -0.06076 | -25.8% | 1.5652% | 2.0% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.05590 | 26.9% | 1.5050% | 1.9% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.04024 | -37.2% | -1.4965% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.14 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **38,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
