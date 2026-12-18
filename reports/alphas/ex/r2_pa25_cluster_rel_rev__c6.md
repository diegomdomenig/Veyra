# r2_pa25_cluster_rel_rev__c6

PA25 (a) with PA5's clusters of about 6 names.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.20 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.89% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.16 | 0.82 |
| residual Sharpe after momentum and reversal | 0.96 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.85 |
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 1.09 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.75 | 2.27 |
| Sharpe, gross, best-net half-life | 1.00 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.41 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.17 | **0.96** | -0.06 | 0.35 | 0.46 |
| unsmoothed (h0) | 1.16 | 0.90 | -0.03 | 0.40 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.32 | 0.01 | -0.10 | 0.06 | 0.26 | -0.30 | -0.40 | -0.04 | -0.33 | 0.16 | 0.24 | 0.14 | 0.16 | -0.05 | 0.41 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 1.16 | -3.22% | 5.31% | 42.2% |
| 2 | -0.20 | 1.17 | -0.40% | 2.46% | 19.5% |
| 5 | 0.03 | 1.07 | 0.05% | 1.70% | 13.5% |
| 10 | 0.16 | 1.00 | 0.29% | 1.26% | 10.0% |
| 20 | -0.04 | 0.54 | -0.07% | 0.84% | 6.6% |
| 40 | -0.11 | 0.29 | -0.24% | 0.61% | 4.8% |
| 60 | -0.23 | 0.13 | -0.50% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.10 | 0.01 | 0.04 | 0.05 | 0.02 | 0.04 | 0.02 | 0.04 | -0.02 | -0.07 | -0.07 | -0.07 | -0.03 | -0.05 | -0.04 | -0.12 | -0.13 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.43 | -0.69 | 2.12 | -2.14 | 1.79 | 0.71 |
| 2013 | -0.14 | -0.21 | -2.68 | -0.69 | -5.84 | -0.44 | -1.74 |
| 2014 | 0.07 | 0.59 | -1.20 | 0.21 | -3.73 | 0.53 | -0.54 |
| 2015 | 0.20 | 0.73 | -1.02 | 1.21 | -2.55 | -0.21 | -1.15 |
| 2016 | 0.24 | 1.28 | -0.42 | 0.94 | -2.56 | 1.86 | 0.89 |
| 2017 | 0.08 | 1.30 | -0.91 | 0.98 | -3.38 | 1.26 | 0.00 |
| 2018 | -0.12 | 0.51 | -1.55 | 0.45 | -3.65 | -0.00 | -1.11 |
| 2019 | -0.04 | 0.87 | -0.98 | 0.47 | -3.18 | 1.23 | 0.20 |
| 2020 | 0.50 | 2.15 | 1.52 | 2.69 | 1.39 | 1.58 | 1.15 |
| 2021 | 0.14 | 2.10 | 0.85 | 1.41 | -0.88 | 1.97 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.17

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.34% against 2.31%).
- Against the market: long side 1.06% a year (Sharpe 0.97), short side 1.26% (Sharpe 1.11; positive = its names lagged the market); long share 46%. Raw: long 8.94%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.45% | 0.47 | 0.33 |
| mid | 46% | 1.07% | 1.17 | 0.33 |
| high | 34% | 0.79% | 0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EPAY@2004-01-02 | EPAY | -0.030% | -1.3% | 1841 |
| ONCE@2015-01-30 |  | -0.030% | -1.3% | 601 |
| VECO@2004-01-02 | VECO | 0.030% | 1.3% | 1737 |
| KBH@2004-01-02 | KBH | -0.029% | -1.3% | 2003 |
| HA@2004-01-02 | HA | -0.029% | -1.2% | 1798 |
| INGN@2014-02-14 | INGN | -0.027% | -1.2% | 869 |
| ARVN@2018-09-27 | ARVN | -0.027% | -1.1% | 271 |
| FSLR@2006-11-17 | FSLR | -0.026% | -1.1% | 1649 |
| BOLD@2016-07-20 | BOLD | 0.026% | 1.1% | 310 |
| LCC@2005-09-27 | AAL | 0.026% | 1.1% | 1975 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1814% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00146 | 106.0% | 0.1547% | 0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00188 | 81.1% | -0.1527% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00148 | 95.1% | -0.1406% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00112 | 121.7% | 0.1358% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00168 | 80.4% | -0.1351% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1304% | -0.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00134 | 92.5% | 0.1237% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1225% | -0.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00163 | -73.9% | 0.1206% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.39% against 2.34%).
- Against the market: long side 1.05% a year (Sharpe 0.92), short side 1.30% (Sharpe 1.09; positive = its names lagged the market); long share 45%. Raw: long 8.93%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.71% | 0.74 | 0.33 |
| mid | 32% | 0.76% | 0.79 | 0.33 |
| high | 37% | 0.87% | 0.94 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.035% | -1.5% | 1436 |
| ASF@2004-01-02 | NSP | -0.035% | -1.5% | 1356 |
| PCR@2004-01-02 | TPC | 0.034% | 1.5% | 1790 |
| VECO@2004-01-02 | VECO | 0.033% | 1.4% | 1546 |
| ZUMZ@2005-05-06 | ZUMZ | -0.032% | -1.4% | 1637 |
| ARVN@2018-09-27 | ARVN | -0.032% | -1.3% | 219 |
| NXPI@2010-08-06 | NXPI | 0.030% | 1.3% | 1759 |
| TTD@2016-09-21 | TTD | 0.028% | 1.2% | 623 |
| ONCE@2015-01-30 |  | -0.027% | -1.2% | 506 |
| AEL@2004-01-02 | AEL | 0.026% | 1.1% | 1697 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.1994% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00187 | 99.8% | 0.1866% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00185 | 95.1% | -0.1759% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00156 | 106.0% | 0.1657% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00134 | 121.7% | 0.1631% | 0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00189 | 81.1% | -0.1532% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00118 | 120.1% | -0.1423% | -0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00166 | -81.4% | -0.1352% | -0.6% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00160 | 81.6% | -0.1302% | -0.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00153 | 84.2% | 0.1287% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.07 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **48,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
