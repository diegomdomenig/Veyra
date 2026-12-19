# r2_an35_pt_breadth__xown_w21

As xown over 21 sessions (breadth window and own return).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 14% / 42% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.50 |
| residual Sharpe after momentum and reversal | 0.25 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.50 |
| rank IC x 100 | 0.16 | 0.28 |
| IC t-stat | 2.23 | 3.20 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.54 |
| Sharpe, gross, best-net half-life | 0.47 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.25** | 0.34 | 0.08 | 0.37 |
| unsmoothed (h0) | 0.51 | 0.25 | 0.34 | 0.08 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.09 | 0.17 | 0.03 | -0.02 | -0.03 | 0.76 | -0.09 | 0.37 | 0.14 | -0.38 | -0.29 | -0.28 | -0.22 | 0.29 | 0.65 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.51 | -1.65% | 2.71% | 21.5% |
| 2 | -0.34 | 0.42 | -0.84% | 1.64% | 13.0% |
| 5 | -0.16 | 0.46 | -0.39% | 1.26% | 10.0% |
| 10 | -0.01 | 0.50 | -0.02% | 0.97% | 7.7% |
| 20 | 0.10 | 0.48 | 0.24% | 0.70% | 5.6% |
| 40 | 0.17 | 0.47 | 0.46% | 0.53% | 4.2% |
| 60 | 0.21 | 0.47 | 0.59% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.11 | 0.16 | 0.16 | 0.15 | 0.13 | 0.10 | 0.16 | 0.13 | 0.16 | 0.16 | 0.18 | 0.16 | 0.18 | 0.20 | 0.21 | 0.20 | 0.20 | 0.18 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.18 | -1.39 | 0.18 | -1.39 | -0.06 | -0.36 |
| 2013 | 0.51 | 1.70 | -0.17 | 1.70 | -0.17 | 1.17 | 0.77 |
| 2014 | 0.04 | 1.47 | -0.31 | 1.47 | -0.31 | 0.95 | 0.48 |
| 2015 | -0.04 | 1.47 | 0.20 | 1.47 | 0.20 | 0.83 | 0.47 |
| 2016 | -0.01 | -0.34 | -1.61 | -0.34 | -1.61 | -0.60 | -0.96 |
| 2017 | -0.24 | 1.58 | 0.45 | 1.58 | 0.45 | 1.06 | 0.73 |
| 2018 | 0.14 | -0.05 | -1.28 | -0.05 | -1.28 | 0.65 | 0.39 |
| 2019 | 0.25 | 0.21 | -0.96 | 0.21 | -0.96 | -0.75 | -0.99 |
| 2020 | 0.30 | -0.00 | -0.76 | -0.00 | -0.76 | 0.54 | 0.38 |
| 2021 | 0.39 | 0.00 | -0.94 | 0.00 | -0.94 | 1.42 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 49% of the gross P&L (14% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.22% against 1.30%).
- Against the market: long side 1.12% a year (Sharpe 0.54), short side 0.18% (Sharpe 0.10; positive = its names lagged the market); long share 86%. Raw: long 9.01%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.41% | 0.45 | 0.14 |
| mid | 37% | 0.48% | 0.34 | 0.29 |
| high | 32% | 0.42% | 0.21 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.103% | 7.9% | 2315 |
| NVDA@2004-01-02 | NVDA | 0.099% | 7.6% | 2187 |
| GPRO@2014-06-26 | GPRO | 0.089% | 6.8% | 779 |
| LCC@2005-09-27 | AAL | -0.072% | -5.6% | 1699 |
| INSM@2004-01-02 | INSM | 0.060% | 4.6% | 721 |
| CMG@2006-01-26 | CMG | 0.057% | 4.4% | 2344 |
| ACAD@2004-05-27 | ACAD | 0.054% | 4.2% | 1065 |
| MRTX@2013-07-15 | MRTX | 0.054% | 4.1% | 645 |
| AVII@2004-01-02 | SRPT | 0.049% | 3.8% | 1840 |
| PRTA@2012-12-21 | PRTA | 0.048% | 3.7% | 511 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01643 | -34.1% | -0.5599% | -4.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00435 | 119.6% | 0.5201% | 4.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00746 | -57.4% | 0.4284% | 3.3% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00700 | -57.4% | 0.4016% | 3.1% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01430 | -27.9% | 0.3995% | 3.1% |  |
| 2017-09-11 | TSLA@2010-06-29 | TSLA | 0.06396 | 5.9% | 0.3779% | 2.9% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | -0.02229 | -16.4% | 0.3649% | 2.8% |  |
| 2017-10-31 | UARM@2005-11-18 | UA | -0.01624 | -21.8% | 0.3537% | 2.7% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01694 | 20.8% | 0.3522% | 2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00234 | 140.1% | 0.3278% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.29 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **92,689**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
