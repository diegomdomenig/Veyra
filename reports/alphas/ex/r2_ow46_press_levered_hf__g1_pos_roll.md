# r2_ow46_press_levered_hf__g1_pos_roll

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; __g1_pos, ROLL clock.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.28 / 1.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 18% / 11% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.81 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 1.16 |
| residual Sharpe after momentum and reversal | 1.28 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.16 |
| rank IC x 100 | 0.39 | 0.38 |
| IC t-stat | 3.92 | 3.34 |
| P&L t-stat, gross, unsmoothed | 3.91 | 3.82 |
| Sharpe, gross, best-net half-life | 0.65 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.23 | **1.28** | 0.07 | -0.07 | 0.03 |
| unsmoothed (h0) | 1.23 | 1.28 | 0.07 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.28 | 0.02 | -0.05 | 0.21 | 0.47 | -0.09 | 0.39 | 0.02 | -0.40 | -0.33 | -0.46 | -0.32 | 0.36 | 0.51 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 1.23 | -4.59% | 7.44% | 59.0% |
| 2 | -0.43 | 0.96 | -1.07% | 3.18% | 25.2% |
| 5 | -0.30 | 0.66 | -0.72% | 2.03% | 16.1% |
| 10 | -0.17 | 0.54 | -0.40% | 1.43% | 11.3% |
| 20 | 0.07 | 0.58 | 0.18% | 0.99% | 7.9% |
| 40 | 0.27 | 0.64 | 0.69% | 0.71% | 5.7% |
| 60 | 0.33 | 0.65 | 0.88% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.21 | 0.10 | 0.08 | 0.05 | 0.06 | 0.06 | 0.01 | 0.04 | 0.01 | 0.09 | 0.05 | 0.13 | 0.17 | 0.05 | -0.02 | 0.11 | 0.06 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 3.10 | -1.83 | 3.10 | -1.83 | 0.59 | -0.05 |
| 2013 | -0.30 | -0.79 | -6.73 | -0.79 | -6.73 | -0.34 | -0.93 |
| 2014 | 0.50 | 2.76 | -1.18 | 2.76 | -1.18 | 2.37 | 1.95 |
| 2015 | 1.01 | 1.98 | -1.00 | 1.98 | -1.00 | 0.94 | 0.71 |
| 2016 | 0.23 | 1.93 | -1.14 | 1.93 | -1.14 | -1.60 | -1.94 |
| 2017 | 0.35 | 2.21 | -1.31 | 2.21 | -1.31 | 1.37 | 0.98 |
| 2018 | 0.68 | 1.36 | -2.85 | 1.36 | -2.85 | 0.87 | 0.54 |
| 2019 | 0.71 | 2.04 | -1.14 | 2.04 | -1.14 | 1.53 | 1.11 |
| 2020 | 0.07 | -0.64 | -2.20 | -0.64 | -2.20 | 1.04 | 0.84 |
| 2021 | 0.37 | 1.04 | -2.18 | 1.04 | -2.18 | -0.06 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.23

- Top 1% of name-days: 61% of the gross P&L (18% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.01% against 3.10%).
- Against the market: long side 2.30% a year (Sharpe 0.96), short side 0.79% (Sharpe 0.50; positive = its names lagged the market); long share 74%. Raw: long 10.33%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.89% | 0.70 | 0.36 |
| mid | 45% | 1.39% | 1.07 | 0.34 |
| high | 27% | 0.83% | 0.70 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.087% | 2.8% | 1553 |
| ANAC@2010-11-24 |  | 0.076% | 2.5% | 550 |
| SOLR@2008-07-24 |  | -0.075% | -2.4% | 494 |
| INCY@2004-01-02 | INCY | 0.059% | 1.9% | 2498 |
| PCG@2004-01-02 | PCG | -0.059% | -1.9% | 2498 |
| TRGP@2010-12-07 | TRGP | 0.054% | 1.7% | 2498 |
| IMMU@2004-01-02 |  | 0.053% | 1.7% | 909 |
| EBIX@2004-01-02 | EBIX | 0.051% | 1.6% | 2498 |
| AVII@2004-01-02 | SRPT | 0.050% | 1.6% | 2302 |
| IRWD@2010-02-03 | IRWD | 0.050% | 1.6% | 2498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01050 | 55.9% | 0.5872% | 1.9% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.00992 | 40.0% | 0.3962% | 1.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00633 | -55.0% | -0.3480% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00196 | 172.2% | 0.3382% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00218 | 151.2% | 0.3290% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00177 | 170.8% | 0.3030% | 1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00298 | -89.9% | -0.2677% | -0.9% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00510 | -51.9% | -0.2645% | -0.9% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00573 | 45.1% | 0.2581% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00209 | 120.1% | -0.2515% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.38 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **42,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
