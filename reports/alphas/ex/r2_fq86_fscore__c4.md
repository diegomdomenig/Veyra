# r2_fq86_fscore__c4

Control (one check alone): CFO > NI.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -164% / 18% / -37% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.70 |
| residual Sharpe after momentum and reversal | 0.87 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.71 |
| rank IC x 100 | 0.04 | 0.23 |
| IC t-stat | 0.30 | 1.99 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.12 |
| Sharpe, gross, best-net half-life | 0.77 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.39 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.87** | -0.05 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.77 | 0.87 | -0.05 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | -0.12 | -0.02 | -0.02 | -0.19 | -0.15 | 0.06 | -0.22 | 0.02 | 0.06 | 0.06 | -0.02 | 0.06 | -0.18 | 0.13 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.77 | 0.71% | 0.41% | 3.3% |
| 2 | 0.27 | 0.61 | 0.48% | 0.36% | 2.9% |
| 5 | 0.20 | 0.54 | 0.36% | 0.34% | 2.7% |
| 10 | 0.16 | 0.48 | 0.27% | 0.33% | 2.6% |
| 20 | 0.11 | 0.44 | 0.20% | 0.31% | 2.5% |
| 40 | 0.03 | 0.35 | 0.05% | 0.30% | 2.4% |
| 60 | -0.03 | 0.29 | -0.05% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | -0.02 | -0.03 | -0.02 | -0.02 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.67 | 0.20 | 0.67 | 0.20 | 0.67 | 0.20 |
| 2013 | 0.50 | 0.39 | -0.09 | 0.39 | -0.09 | 0.39 | -0.09 |
| 2014 | 0.15 | 1.91 | 1.50 | 1.91 | 1.50 | 1.91 | 1.50 |
| 2015 | -0.02 | 0.24 | -0.17 | 0.24 | -0.17 | 0.24 | -0.17 |
| 2016 | 0.11 | 2.23 | 1.88 | 2.23 | 1.88 | 2.23 | 1.88 |
| 2017 | 0.62 | 1.23 | 0.88 | 1.23 | 0.88 | 1.23 | 0.88 |
| 2018 | -0.42 | 0.72 | 0.31 | 0.72 | 0.31 | 0.72 | 0.31 |
| 2019 | 0.05 | 1.33 | 0.87 | 1.33 | 0.87 | 1.33 | 0.87 |
| 2020 | 0.03 | -0.96 | -1.28 | -0.96 | -1.28 | -0.96 | -1.28 |
| 2021 | -0.79 | 0.71 | 0.43 | 0.71 | 0.43 | 0.71 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -164% of the gross P&L (18% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.30% against 1.37%).
- Against the market: long side 0.81% a year (Sharpe 0.55), short side 0.57% (Sharpe 0.25; positive = its names lagged the market); long share 59%. Raw: long 8.68%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.80% | 0.72 | 0.34 |
| mid | 42% | 0.57% | 0.51 | 0.34 |
| high | 0% | 0.01% | 0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | 0.112% | 8.1% | 442 |
| EBIX@2004-01-02 | EBIX | -0.112% | -8.1% | 2465 |
| NFLX@2004-01-02 | NFLX | -0.102% | -7.5% | 2517 |
| RUN@2015-08-05 | RUN | -0.100% | -7.3% | 1300 |
| CVNA@2017-04-28 | CVNA | -0.092% | -6.7% | 903 |
| IPOA@2017-09-29 | SPCE | -0.076% | -5.5% | 545 |
| AIMT@2015-08-06 |  | -0.075% | -5.5% | 945 |
| MGPI@2004-01-02 | MGPI | -0.065% | -4.7% | 1300 |
| LL@2007-11-09 | LL | 0.064% | 4.7% | 2039 |
| AVII@2004-01-02 | SRPT | -0.064% | -4.7% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00404 | 171.6% | -0.6934% | -5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00236 | 199.7% | -0.4723% | -3.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00430 | 72.9% | -0.3135% | -2.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00426 | -69.4% | 0.2954% | 2.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00416 | -68.0% | 0.2831% | 2.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00277 | 95.9% | -0.2657% | -1.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00279 | 92.4% | -0.2578% | -1.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00287 | 89.7% | -0.2577% | -1.9% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00449 | -57.4% | 0.2575% | 1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00266 | 86.9% | -0.2308% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.16 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **83,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
