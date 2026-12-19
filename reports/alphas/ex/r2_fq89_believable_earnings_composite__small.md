# r2_fq89_believable_earnings_composite__small

The composite outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 11% / 29% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 5.4% |
| cost-model cost a year | 3.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.10 |
| residual Sharpe after momentum and reversal | 0.42 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.28 |
| rank IC x 100 | 0.32 | 0.43 |
| IC t-stat | 4.13 | 4.41 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.29 |
| Sharpe, gross, best-net half-life | 0.38 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.12 |
| best-net half-life | 0 | 2 |
| style R² | 0.42 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.42** | -0.07 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.38 | 0.42 | -0.07 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.43 | -0.04 | 0.10 | -0.27 | -0.14 | -0.00 | -0.16 | 0.18 | 0.22 | 0.15 | 0.52 | 0.25 | -0.20 | 0.42 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.38 | 0.09% | 0.68% | 5.4% |
| 2 | 0.03 | 0.30 | 0.08% | 0.46% | 3.6% |
| 5 | 0.01 | 0.25 | 0.01% | 0.40% | 3.2% |
| 10 | -0.04 | 0.20 | -0.09% | 0.37% | 2.9% |
| 20 | -0.08 | 0.16 | -0.19% | 0.34% | 2.7% |
| 40 | -0.09 | 0.14 | -0.24% | 0.33% | 2.6% |
| 60 | -0.10 | 0.13 | -0.24% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.31 | 0.31 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.31 | 0.30 | 0.31 | 0.29 | 0.29 | 0.30 | 0.29 | 0.29 | 0.29 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 0.90 | 0.41 | 0.90 | 0.41 | 0.90 | 0.41 |
| 2013 | 0.27 | 0.24 | -0.24 | 0.24 | -0.24 | 0.24 | -0.24 |
| 2014 | 0.44 | 0.28 | -0.12 | 0.28 | -0.12 | 0.28 | -0.12 |
| 2015 | 0.49 | 1.27 | 0.88 | 1.27 | 0.88 | 1.27 | 0.88 |
| 2016 | 0.41 | 1.24 | 0.87 | 1.24 | 0.87 | 1.24 | 0.87 |
| 2017 | 0.14 | -0.83 | -1.20 | -0.83 | -1.20 | -0.83 | -1.20 |
| 2018 | 0.34 | 1.13 | 0.78 | 1.13 | 0.78 | 1.13 | 0.78 |
| 2019 | -0.13 | -1.09 | -1.47 | -1.09 | -1.47 | -1.09 | -1.47 |
| 2020 | -0.19 | -1.22 | -1.50 | -1.22 | -1.50 | -1.22 | -1.50 |
| 2021 | 0.92 | 2.06 | 1.79 | 2.06 | 1.79 | 2.06 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -116% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.44% against 1.01%).
- Against the market: long side 0.85% a year (Sharpe 0.31), short side 0.10% (Sharpe 0.03; positive = its names lagged the market); long share 89%. Raw: long 8.71%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 1.70% | 0.88 | 0.64 |
| mid | -42% | -0.43% | -0.28 | 0.33 |
| high | -26% | -0.26% | -0.45 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.091% | 9.0% | 562 |
| ITCI@2014-01-31 | ITCI | -0.091% | -9.0% | 1592 |
| AXSM@2015-11-19 | AXSM | 0.086% | 8.5% | 563 |
| MED@2004-01-02 | MED | 0.075% | 7.4% | 2465 |
| USNA@2004-01-02 | USNA | 0.074% | 7.3% | 2431 |
| SPWRA@2008-09-30 | SPWR | -0.070% | -6.9% | 1376 |
| ASF@2004-01-02 | NSP | 0.067% | 6.6% | 2021 |
| ATKR@2016-06-10 | ATKR | 0.065% | 6.4% | 1115 |
| RUN@2015-08-05 | RUN | -0.064% | -6.4% | 925 |
| IRBT@2005-11-09 | IRBT | 0.062% | 6.1% | 2407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00319 | 171.6% | -0.5479% | -5.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00298 | 146.0% | 0.4353% | 4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00187 | 193.5% | -0.3612% | -3.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00304 | 110.5% | -0.3362% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00231 | 145.0% | -0.3345% | -3.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00267 | 121.7% | -0.3254% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00189 | 172.2% | -0.3248% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00210 | 151.2% | 0.3171% | 3.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00303 | 101.1% | -0.3066% | -3.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00383 | 70.5% | 0.2701% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.25 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **89,259**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
