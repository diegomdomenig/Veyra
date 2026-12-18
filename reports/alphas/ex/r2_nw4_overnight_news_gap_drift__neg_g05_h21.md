# r2_nw4_overnight_news_gap_drift__neg_g05_h21

As __neg_h21 with g[t] <= -0.5 (more events).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -144% / 29% / 3% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.58 |
| residual Sharpe after momentum and reversal | 0.66 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.48 |
| rank IC x 100 | -0.18 | -0.23 |
| IC t-stat | -1.13 | -1.68 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.95 |
| Sharpe, gross, best-net half-life | 0.51 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.66** | -0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.60 | 0.66 | -0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | -0.08 | 0.10 | -0.12 | -0.16 | 0.10 | 0.02 | 0.00 | 0.02 | -0.02 | 0.03 | 0.11 | 0.06 | -0.05 | 0.09 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.60 | -0.54% | 1.59% | 12.6% |
| 2 | -0.14 | 0.53 | -0.29% | 1.12% | 8.9% |
| 5 | -0.17 | 0.45 | -0.32% | 0.94% | 7.5% |
| 10 | -0.20 | 0.37 | -0.36% | 0.77% | 6.1% |
| 20 | -0.10 | 0.42 | -0.16% | 0.59% | 4.7% |
| 40 | 0.05 | 0.51 | 0.08% | 0.46% | 3.6% |
| 60 | 0.08 | 0.51 | 0.12% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.21 | -0.21 | -0.28 | -0.24 | -0.18 | -0.10 | -0.03 | -0.03 | -0.04 | 0.01 | 0.06 | 0.07 | 0.08 | 0.10 | 0.14 | 0.18 | 0.20 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.14 | -0.96 | 0.14 | -0.96 | -0.90 | -1.41 |
| 2013 | -0.45 | 2.43 | 1.46 | 2.43 | 1.46 | -0.18 | -0.75 |
| 2014 | -0.19 | -1.15 | -2.29 | -1.15 | -2.29 | -0.36 | -0.90 |
| 2015 | 0.44 | 0.51 | -0.51 | 0.51 | -0.51 | 0.67 | 0.16 |
| 2016 | -1.01 | -0.53 | -1.29 | -0.53 | -1.29 | 0.70 | 0.25 |
| 2017 | -0.14 | 0.58 | -0.35 | 0.58 | -0.35 | 1.55 | 1.11 |
| 2018 | 0.22 | 1.66 | 0.86 | 1.66 | 0.86 | 2.55 | 2.12 |
| 2019 | 0.35 | -0.42 | -1.25 | -0.42 | -1.25 | -0.09 | -0.52 |
| 2020 | 0.19 | 1.79 | 1.12 | 1.79 | 1.12 | 0.03 | -0.33 |
| 2021 | -1.19 | 0.50 | -0.24 | 0.50 | -0.24 | 0.77 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -144% of the gross P&L (29% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.03% against 1.30%).
- Against the market: long side -0.63% a year (Sharpe -0.45), short side 1.93% (Sharpe 0.75; positive = its names lagged the market); long share -48%. Raw: long 7.24%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.54% | 0.42 | 0.26 |
| mid | 62% | 0.81% | 0.59 | 0.32 |
| high | -4% | -0.05% | -0.04 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.091% | 7.0% | 1257 |
| MCRB@2015-06-26 | MCRB | 0.088% | 6.8% | 710 |
| NVAX@2004-01-02 | NVAX | -0.086% | -6.6% | 985 |
| BWS@2004-01-02 | CAL | 0.077% | 5.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.075% | -5.7% | 2328 |
| MPET@2004-01-02 | TELL | 0.071% | 5.5% | 522 |
| OSTK@2004-01-02 | OSTK | 0.071% | 5.4% | 2181 |
| PENN@2004-01-02 | PENN | -0.070% | -5.4% | 2517 |
| RLYP@2013-11-15 |  | -0.068% | -5.2% | 421 |
| ADXS@2013-10-17 | ADXS | -0.065% | -5.0% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00709 | 88.3% | -0.6267% | -4.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00701 | 73.9% | -0.5177% | -4.0% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00713 | -61.8% | 0.4408% | 3.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00580 | 74.6% | -0.4325% | -3.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00504 | -85.4% | 0.4304% | 3.3% | yes |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.00809 | 45.9% | -0.3715% | -2.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00552 | 65.2% | -0.3596% | -2.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00680 | 51.7% | -0.3518% | -2.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00788 | -44.4% | 0.3504% | 2.7% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00635 | -54.2% | 0.3440% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.16 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **43,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
