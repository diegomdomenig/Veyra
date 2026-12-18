# r2_pa25_cluster_rel_rev__c4_nohl

__c4 without the half-life gate (any 0 < b < 1).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.40 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.21 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.00 |
| residual Sharpe after momentum and reversal | 1.08 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.02 |
| rank IC x 100 | 0.17 | 0.15 |
| IC t-stat | 2.33 | 1.81 |
| P&L t-stat, gross, unsmoothed | 3.56 | 2.85 |
| Sharpe, gross, best-net half-life | 1.09 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.08** | 0.04 | 0.25 | 0.38 |
| unsmoothed (h0) | 1.37 | 1.08 | 0.04 | 0.25 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | 0.05 | -0.03 | 0.05 | 0.14 | -0.06 | -0.07 | 0.05 | -0.19 | 0.01 | -0.02 | -0.03 | -0.06 | -0.00 | 0.06 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | 1.37 | -3.34% | 5.16% | 40.9% |
| 2 | -0.66 | 1.25 | -0.95% | 2.47% | 19.6% |
| 5 | -0.24 | 1.36 | -0.31% | 1.82% | 14.4% |
| 10 | -0.11 | 1.31 | -0.14% | 1.51% | 12.0% |
| 20 | 0.07 | 1.14 | 0.08% | 1.06% | 8.4% |
| 40 | 0.25 | 1.04 | 0.31% | 0.72% | 5.8% |
| 60 | 0.42 | 1.09 | 0.53% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.15 | 0.09 | 0.10 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.08 | 0.05 | 0.07 | 0.07 | 0.10 | 0.09 | 0.06 | 0.02 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.10 | -2.87 | 2.10 | -2.87 | 1.13 | 0.40 |
| 2013 | 0.01 | 0.12 | -5.92 | 0.12 | -5.92 | 0.74 | -0.18 |
| 2014 | 0.22 | 1.35 | -3.54 | 1.35 | -3.54 | 2.28 | 1.59 |
| 2015 | 0.32 | 2.04 | -2.36 | 2.04 | -2.36 | 0.75 | 0.16 |
| 2016 | 0.13 | -0.10 | -4.66 | -0.10 | -4.66 | -0.11 | -0.86 |
| 2017 | 0.13 | 0.69 | -3.92 | 0.69 | -3.92 | 1.37 | 0.54 |
| 2018 | -0.09 | 0.49 | -4.68 | 0.49 | -4.68 | 1.43 | 0.64 |
| 2019 | 0.01 | 1.22 | -3.15 | 1.22 | -3.15 | 0.07 | -0.60 |
| 2020 | 0.60 | 2.80 | 1.01 | 2.80 | 1.01 | 1.67 | 1.18 |
| 2021 | 0.17 | 1.65 | -1.44 | 1.65 | -1.44 | 1.55 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.07% against 2.07%).
- Against the market: long side 0.96% a year (Sharpe 0.90), short side 1.10% (Sharpe 0.92; positive = its names lagged the market); long share 47%. Raw: long 8.85%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.61% | 0.79 | 0.29 |
| mid | 26% | 0.54% | 0.61 | 0.33 |
| high | 44% | 0.92% | 1.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.035% | -1.7% | 2090 |
| UAUA@2006-02-02 | UAL | 0.034% | 1.7% | 2439 |
| SEDG@2015-03-26 | SEDG | 0.034% | 1.6% | 1397 |
| CLR@2007-05-15 | CLR | 0.033% | 1.6% | 2069 |
| ARMK@2013-12-12 | ARMK | 0.032% | 1.6% | 434 |
| BE@2018-07-25 | BE | 0.031% | 1.5% | 432 |
| ABMD@2004-01-02 | ABMD | 0.030% | 1.5% | 1554 |
| CXO@2007-08-03 |  | 0.030% | 1.5% | 2093 |
| BANR@2004-01-02 | BANR | 0.030% | 1.5% | 1576 |
| MBI@2004-01-02 | MBI | -0.030% | -1.5% | 1733 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00171 | 119.6% | -0.2048% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00188 | 95.1% | -0.1784% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00151 | 114.4% | 0.1731% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00197 | 83.0% | -0.1637% | -0.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00218 | 72.0% | -0.1568% | -0.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00182 | -85.4% | 0.1556% | 0.8% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00218 | 64.9% | 0.1417% | 0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00159 | -81.4% | -0.1297% | -0.6% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00168 | -72.3% | -0.1215% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00110 | 108.0% | -0.1188% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.11 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **48,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
