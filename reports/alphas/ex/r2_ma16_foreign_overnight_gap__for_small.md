# r2_ma16_foreign_overnight_gap__for_small

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__for`` in half S only (the less liquid half).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 11% / 30% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.23 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -3.81 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 12.9% |
| cost-model cost a year | 6.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.33 |
| residual Sharpe after momentum and reversal | 0.63 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.36 |
| rank IC x 100 | 0.13 | 0.11 |
| IC t-stat | 2.10 | 1.43 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.14 |
| Sharpe, gross, best-net half-life | 0.12 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -1.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.63** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.63 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | -0.08 | -0.02 | -0.00 | -0.14 | 0.03 | 0.14 | -0.00 | 0.07 | 0.06 | -0.09 | 0.00 | -0.07 | -0.03 | 0.06 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.23 | 0.56 | -12.21% | 12.97% | 102.9% |
| 2 | -4.68 | 0.19 | -9.22% | 9.32% | 73.9% |
| 5 | -3.57 | -0.04 | -6.72% | 6.40% | 50.8% |
| 10 | -2.72 | -0.14 | -5.02% | 4.52% | 35.9% |
| 20 | -1.80 | 0.13 | -3.19% | 3.16% | 25.1% |
| 40 | -1.35 | 0.03 | -2.36% | 2.16% | 17.2% |
| 60 | -0.98 | 0.12 | -1.68% | 1.62% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.03 | 0.01 | -0.00 | -0.03 | -0.09 | 0.08 | -0.07 | 0.12 | 0.02 | 0.01 | -0.02 | 0.06 | -0.09 | -0.05 | 0.00 | -0.01 | 0.06 | 0.02 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.47 | -8.71 | 0.47 | -8.71 | -1.64 | -2.61 |
| 2013 | -0.09 | 0.21 | -9.04 | 0.21 | -9.04 | 0.46 | -0.75 |
| 2014 | -0.13 | -0.03 | -7.96 | -0.03 | -7.96 | 0.56 | -0.18 |
| 2015 | 0.11 | 0.43 | -7.86 | 0.43 | -7.86 | 2.16 | 1.00 |
| 2016 | -0.04 | -0.53 | -6.23 | -0.53 | -6.23 | -0.20 | -1.09 |
| 2017 | 0.23 | 0.49 | -6.39 | 0.49 | -6.39 | 0.32 | -1.03 |
| 2018 | 0.38 | 1.59 | -5.48 | 1.59 | -5.48 | -0.83 | -2.07 |
| 2019 | 0.33 | 0.96 | -5.20 | 0.96 | -5.20 | -1.48 | -3.30 |
| 2020 | 0.40 | 1.49 | -3.13 | 1.49 | -3.13 | 1.22 | 0.30 |
| 2021 | -0.07 | -0.01 | -6.95 | -0.01 | -6.95 | 0.28 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.04% against 1.01%).
- Against the market: long side 1.41% a year (Sharpe 0.63), short side -0.40% (Sharpe -0.18; positive = its names lagged the market); long share 140%. Raw: long 9.29%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.93% | 0.63 | 0.66 |
| mid | 8% | 0.08% | 0.08 | 0.34 |
| high | 0% | 0.00% | 0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSE@2014-06-12 | TSE | 0.067% | 6.6% | 1001 |
| USNA@2004-01-02 | USNA | 0.057% | 5.6% | 2517 |
| NAV@2004-01-02 |  | 0.053% | 5.2% | 1441 |
| KRA@2009-12-17 | KRA | 0.046% | 4.6% | 2475 |
| EDIT@2016-02-03 | EDIT | 0.042% | 4.2% | 544 |
| IVC@2004-01-02 | IVC | -0.042% | -4.2% | 1761 |
| LAYN@2004-01-02 | LAYN | 0.042% | 4.2% | 965 |
| MGNX@2013-10-10 | MGNX | 0.042% | 4.2% | 1332 |
| FLOWw@2015-09-14 | FLOW | -0.042% | -4.2% | 1026 |
| AIMT@2015-08-06 | AIMT | 0.041% | 4.1% | 510 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00206 | 230.9% | 0.4767% | 4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00252 | 171.6% | 0.4326% | 4.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00274 | 121.7% | -0.3329% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00139 | 193.5% | -0.2694% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00138 | 172.2% | 0.2369% | 2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00135 | 170.8% | -0.2300% | -2.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00220 | 89.7% | 0.1971% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00149 | 130.4% | -0.1943% | -1.9% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00344 | 55.2% | -0.1902% | -1.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00206 | 92.4% | 0.1901% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.17 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **33,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
