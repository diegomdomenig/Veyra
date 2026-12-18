# r2_ps42_extreme_day_info_split__1530_ts

Term structure: every big move followed at age 0 (day t at 15:30), low-info big moves (info < 0.25) faded at ages 1 .. 5.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 17% / 21% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 1.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 1.22 |
| residual Sharpe after momentum and reversal | 0.98 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 1.26 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.87 | 1.76 |
| P&L t-stat, gross, unsmoothed | 3.02 | 3.73 |
| Sharpe, gross, best-net half-life | 0.45 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **0.98** | 0.01 | 0.17 | 0.01 |
| unsmoothed (h0) | 1.04 | 0.98 | 0.01 | 0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.13 | -0.02 | -0.04 | -0.02 | 0.12 | 0.10 | -0.11 | 0.09 | 0.01 | -0.03 | 0.03 | 0.10 | 0.06 | 0.01 | 0.09 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 1.04 | -6.30% | 15.22% | 120.8% |
| 2 | -0.41 | 0.83 | -1.99% | 5.79% | 45.9% |
| 5 | -0.35 | 0.64 | -1.10% | 2.88% | 22.9% |
| 10 | -0.43 | 0.35 | -1.07% | 1.69% | 13.4% |
| 20 | -0.25 | 0.37 | -0.51% | 1.01% | 8.0% |
| 40 | -0.08 | 0.43 | -0.14% | 0.66% | 5.3% |
| 60 | -0.02 | 0.45 | -0.04% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.06 | 0.02 | 0.04 | -0.01 | 0.12 | 0.11 | 0.00 | 0.01 | -0.02 | 0.03 | 0.04 | 0.02 | 0.01 | 0.01 | 0.06 | 0.03 | 0.09 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.11 | -0.80 | 1.11 | -0.80 | 1.05 | 0.41 |
| 2013 | 0.22 | 3.27 | 0.57 | 3.27 | 0.57 | 0.19 | -0.62 |
| 2014 | -0.29 | 0.31 | -2.34 | 0.31 | -2.34 | -0.09 | -0.65 |
| 2015 | 0.00 | 1.55 | -0.25 | 1.55 | -0.25 | 0.45 | -0.12 |
| 2016 | 0.13 | 0.24 | -1.31 | 0.24 | -1.31 | -0.48 | -1.07 |
| 2017 | 0.19 | 0.78 | -1.00 | 0.78 | -1.00 | 0.74 | 0.23 |
| 2018 | -0.07 | -1.41 | -3.62 | -1.41 | -3.62 | 0.70 | 0.03 |
| 2019 | 0.04 | 1.77 | 0.04 | 1.77 | 0.04 | 0.12 | -0.38 |
| 2020 | 0.86 | 1.48 | 0.22 | 1.48 | 0.22 | 1.21 | 0.93 |
| 2021 | 0.23 | 1.34 | 0.26 | 1.34 | 0.26 | 0.12 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 64% of the gross P&L (17% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 8.60% against 9.12%).
- Against the market: long side 2.42% a year (Sharpe 0.38), short side 6.67% (Sharpe 1.07; positive = its names lagged the market); long share 27%. Raw: long 8.04%, short 1.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 4.22% | 0.82 | 0.29 |
| mid | 45% | 4.12% | 0.80 | 0.27 |
| high | 9% | 0.78% | 0.18 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.399% | -4.4% | 67 |
| IPOC@2020-06-12 | CLOV | 0.397% | 4.4% | 3 |
| GME@2004-01-02 | GME | 0.387% | 4.2% | 15 |
| ICPT@2012-10-11 | ICPT | 0.351% | 3.8% | 70 |
| DPII@2004-01-02 | INFI | -0.342% | -3.7% | 28 |
| ITCI@2014-01-31 | ITCI | 0.314% | 3.4% | 41 |
| I@2013-04-18 | I | 0.309% | 3.4% | 8 |
| REGI@2012-01-19 | REGI | 0.304% | 3.3% | 77 |
| ACXM@2004-01-02 | RAMP | 0.298% | 3.3% | 83 |
| IDIX@2004-07-22 | IDIX | 0.283% | 3.1% | 5 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06138 | 85.8% | 5.2679% | 5.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02478 | 134.8% | 3.3417% | 3.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.03676 | 74.1% | -2.7254% | -3.0% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.09277 | 26.9% | 2.4977% | 2.7% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.10299 | 24.2% | 2.4948% | 2.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.03016 | 79.9% | -2.4115% | -2.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03117 | 72.0% | 2.2450% | 2.5% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.07947 | -27.8% | -2.2103% | -2.4% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.05775 | 35.2% | 2.0306% | 2.2% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.05424 | -37.2% | -2.0169% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.14 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **37,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
