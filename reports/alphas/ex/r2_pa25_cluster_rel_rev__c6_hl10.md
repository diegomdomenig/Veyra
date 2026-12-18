# r2_pa25_cluster_rel_rev__c6_hl10

PA25 (a) with clusters of ~6 and the half-life capped at 10.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.91 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.79% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.17 | 0.89 |
| residual Sharpe after momentum and reversal | 0.91 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 0.94 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 1.21 | 0.93 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.45 |
| Sharpe, gross, best-net half-life | 0.94 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **0.91** | -0.02 | 0.40 | 0.52 |
| unsmoothed (h0) | 1.17 | 0.91 | -0.02 | 0.40 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.02 | -0.11 | 0.06 | 0.24 | -0.27 | -0.43 | -0.04 | -0.32 | 0.16 | 0.25 | 0.13 | 0.16 | -0.04 | 0.40 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 1.17 | -3.93% | 6.09% | 48.4% |
| 2 | -0.45 | 1.10 | -0.89% | 2.81% | 22.3% |
| 5 | -0.11 | 1.08 | -0.21% | 1.93% | 15.3% |
| 10 | -0.01 | 0.94 | -0.01% | 1.40% | 11.1% |
| 20 | -0.09 | 0.57 | -0.15% | 0.91% | 7.3% |
| 40 | -0.16 | 0.27 | -0.32% | 0.60% | 4.8% |
| 60 | -0.26 | 0.12 | -0.53% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.10 | 0.02 | 0.02 | 0.06 | 0.02 | 0.01 | 0.02 | 0.04 | -0.00 | -0.07 | -0.08 | -0.07 | -0.05 | -0.06 | -0.04 | -0.13 | -0.16 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.67 | -2.93 | 1.67 | -2.93 | 1.83 | 0.63 |
| 2013 | -0.04 | -0.23 | -5.43 | -0.23 | -5.43 | -0.32 | -1.78 |
| 2014 | 0.01 | 0.38 | -4.05 | 0.38 | -4.05 | 0.24 | -0.94 |
| 2015 | 0.22 | 0.99 | -3.03 | 0.99 | -3.03 | -0.38 | -1.43 |
| 2016 | 0.25 | 0.77 | -3.03 | 0.77 | -3.03 | 1.91 | 0.86 |
| 2017 | 0.11 | 1.11 | -3.41 | 1.11 | -3.41 | 1.28 | -0.10 |
| 2018 | -0.08 | 0.47 | -3.72 | 0.47 | -3.72 | -0.59 | -1.80 |
| 2019 | -0.06 | 0.22 | -3.74 | 0.22 | -3.74 | 0.99 | -0.15 |
| 2020 | 0.60 | 2.86 | 1.37 | 2.86 | 1.37 | 1.76 | 1.26 |
| 2021 | 0.13 | 1.56 | -1.01 | 1.56 | -1.01 | 1.91 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.47% against 2.41%).
- Against the market: long side 1.07% a year (Sharpe 0.88), short side 1.35% (Sharpe 1.06; positive = its names lagged the market); long share 44%. Raw: long 8.95%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.76% | 0.73 | 0.33 |
| mid | 33% | 0.80% | 0.78 | 0.33 |
| high | 36% | 0.86% | 0.88 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DBD@2004-01-02 | DBD | -0.037% | -1.5% | 784 |
| FSLR@2006-11-17 | FSLR | -0.035% | -1.5% | 987 |
| NXPI@2010-08-06 | NXPI | 0.035% | 1.4% | 1408 |
| TTD@2016-09-21 | TTD | 0.034% | 1.4% | 442 |
| ARM@2004-01-02 | MTOR | 0.034% | 1.4% | 1163 |
| VECO@2004-01-02 | VECO | 0.034% | 1.4% | 1328 |
| KRYS@2017-09-20 | KRYS | 0.033% | 1.4% | 236 |
| ZUMZ@2005-05-06 | ZUMZ | -0.033% | -1.3% | 1296 |
| PHM@2004-01-02 | PHM | 0.032% | 1.3% | 1185 |
| CLW@2008-12-17 | CLW | 0.032% | 1.3% | 1255 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00136 | 170.8% | 0.2321% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00227 | 99.8% | 0.2269% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00177 | 121.7% | 0.2152% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00193 | 106.0% | 0.2048% | 0.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00246 | 81.1% | -0.1997% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00145 | 120.1% | -0.1745% | -0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00210 | -81.4% | -0.1713% | -0.7% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00206 | 81.6% | -0.1684% | -0.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00182 | 84.2% | 0.1536% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00188 | 80.4% | -0.1508% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **49,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
