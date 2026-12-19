# r2_pa57_ll_big_small_ind__g1_mkt

PA57 (ON-t) with gamma = 1: the leaders' residual of t-1 plus overnight / the follower's sd, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.99 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 14.3% |
| cost-model cost a year | 5.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.24% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 60% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.84.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.48 |
| residual Sharpe after momentum and reversal | 0.68 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.50 |
| rank IC x 100 | 0.16 | 0.23 |
| IC t-stat | 0.90 | 1.04 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.52 |
| Sharpe, gross, best-net half-life | 0.33 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.68** | -0.03 | -0.20 | 0.07 |
| unsmoothed (h0) | 0.45 | 0.68 | -0.03 | -0.20 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.24 | 0.12 | 0.06 | -0.04 | 0.02 | 0.51 | 0.17 | 0.29 | 0.15 | -0.34 | -0.36 | -0.26 | -0.28 | 0.28 | 0.42 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.99 | 0.45 | -13.86% | 15.18% | 120.5% |
| 2 | -2.52 | 0.08 | -9.26% | 9.29% | 73.8% |
| 5 | -1.72 | 0.03 | -6.45% | 6.30% | 50.0% |
| 10 | -1.14 | 0.12 | -4.31% | 4.53% | 35.9% |
| 20 | -0.65 | 0.26 | -2.46% | 3.21% | 25.4% |
| 40 | -0.31 | 0.34 | -1.18% | 2.23% | 17.7% |
| 60 | -0.21 | 0.33 | -0.80% | 1.81% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.21 | -0.30 | 0.09 | -0.04 | -0.08 | 0.16 | -0.11 | 0.15 | 0.07 | -0.17 | 0.21 | -0.21 | -0.22 | 0.16 | -0.04 | 0.36 | -0.01 | -0.40 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 1.02 | -6.50 | 1.02 | -6.50 | -0.42 | -1.49 |
| 2013 | -0.31 | -0.62 | -9.65 | -0.62 | -9.65 | 1.87 | 0.60 |
| 2014 | -0.33 | 0.49 | -5.02 | 0.49 | -5.02 | -0.17 | -0.92 |
| 2015 | -0.73 | -0.75 | -5.62 | -0.75 | -5.62 | 0.29 | -0.22 |
| 2016 | -0.67 | -1.44 | -5.66 | -1.44 | -5.66 | -1.10 | -1.82 |
| 2017 | 1.38 | 1.67 | -3.07 | 1.67 | -3.07 | 0.42 | -0.12 |
| 2018 | 0.36 | 0.43 | -4.84 | 0.43 | -4.84 | 1.87 | 1.20 |
| 2019 | 0.27 | 0.82 | -4.13 | 0.82 | -4.13 | 0.10 | -0.50 |
| 2020 | 0.97 | 1.77 | -0.60 | 1.77 | -0.60 | 1.01 | 0.81 |
| 2021 | -0.06 | 0.11 | -4.38 | 0.11 | -4.38 | -0.62 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.62% against 1.58%).
- Against the market: long side 0.78% a year (Sharpe 0.35), short side 0.80% (Sharpe 0.37; positive = its names lagged the market); long share 50%. Raw: long 8.66%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.51% | 0.79 | 0.48 |
| mid | 3% | 0.04% | 0.03 | 0.43 |
| high | 2% | 0.03% | 0.03 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ERI@2014-09-22 | CZR | 0.041% | 2.6% | 809 |
| AAWW@2006-05-31 | AAWW | -0.040% | -2.6% | 2517 |
| CBT@2004-01-02 | CBT | -0.038% | -2.4% | 2517 |
| VECO@2004-01-02 | VECO | -0.034% | -2.2% | 2517 |
| KSS@2004-01-02 | KSS | -0.034% | -2.1% | 2143 |
| WATT@2014-03-28 | WATT | -0.033% | -2.1% | 611 |
| MTX@2004-01-02 | MTX | -0.032% | -2.1% | 2517 |
| BKE@2004-01-02 | BKE | -0.032% | -2.0% | 2517 |
| THO@2004-01-02 | THO | 0.032% | 2.0% | 1921 |
| BYD@2004-01-02 | BYD | 0.031% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2646% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00143 | 168.1% | -0.2397% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1709% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00100 | 130.0% | 0.1306% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1247% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1246% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 130.4% | -0.1148% | -0.7% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00184 | 61.9% | 0.1141% | 0.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00125 | -89.9% | 0.1126% | 0.7% | yes |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00125 | 86.9% | -0.1086% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.16 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **85,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
