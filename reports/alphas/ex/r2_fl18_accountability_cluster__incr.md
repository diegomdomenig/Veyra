# r2_fl18_accountability_cluster__incr

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only among names with a warning in the last 252 sessions (names outside at 0): does the 5.02 add to the warning alone?.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.20 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.14 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 20% / 136% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.03% / 1.93% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.12 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.19 | 0.09 |
| residual Sharpe after momentum and reversal | 0.20 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.08 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.49 | 1.66 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.28 |
| Sharpe, gross, best-net half-life | 0.22 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.04 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.22 | **0.20** | 0.12 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.19 | 0.17 | 0.12 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | -0.03 | 0.06 | -0.03 | -0.01 | 0.11 | 0.07 | 0.08 | 0.07 | -0.06 | -0.05 | -0.04 | -0.08 | 0.09 | 0.04 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.19 | -0.10% | 0.68% | 5.4% |
| 2 | 0.03 | 0.22 | 0.11% | 0.56% | 4.4% |
| 5 | -0.01 | 0.18 | -0.02% | 0.52% | 4.2% |
| 10 | -0.05 | 0.14 | -0.20% | 0.49% | 3.9% |
| 20 | -0.09 | 0.09 | -0.36% | 0.45% | 3.6% |
| 40 | -0.15 | 0.03 | -0.56% | 0.41% | 3.3% |
| 60 | -0.15 | 0.04 | -0.51% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.08 | 0.06 | 0.08 | 0.05 | 0.04 | 0.04 | 0.02 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -1.08 | -1.38 | -1.26 | -1.61 | -1.08 | -1.38 |
| 2013 | 0.28 | 1.57 | 1.31 | 1.71 | 1.42 | 1.57 | 1.31 |
| 2014 | -0.04 | -1.00 | -1.26 | -0.96 | -1.26 | -1.00 | -1.26 |
| 2015 | -0.08 | 1.09 | 0.86 | 1.03 | 0.76 | 1.09 | 0.86 |
| 2016 | -0.12 | -1.02 | -1.21 | -1.12 | -1.34 | -1.02 | -1.21 |
| 2017 | -0.09 | 0.04 | -0.16 | 0.05 | -0.18 | 0.04 | -0.16 |
| 2018 | 0.05 | -0.31 | -0.51 | -0.33 | -0.56 | -0.31 | -0.51 |
| 2019 | 0.17 | -1.03 | -1.25 | -1.08 | -1.32 | -1.03 | -1.25 |
| 2020 | 0.05 | 1.20 | 1.06 | 1.28 | 1.12 | 1.20 | 1.06 |
| 2021 | 0.38 | 1.33 | 1.17 | 1.21 | 1.03 | 1.33 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.22

- Top 1% of name-days: -63% of the gross P&L (20% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.57% against 0.92%).
- Against the market: long side -1.03% a year (Sharpe -0.26), short side 1.93% (Sharpe 0.48; positive = its names lagged the market); long share -115%. Raw: long 6.83%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.56% | -0.19 | 0.45 |
| mid | 113% | 1.04% | 0.37 | 0.33 |
| high | 47% | 0.44% | 0.21 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.456% | 49.6% | 439 |
| NTN@2004-01-02 | BTX | 0.292% | 31.8% | 127 |
| IRTC@2016-10-20 | IRTC | 0.270% | 29.5% | 715 |
| BE@2018-07-25 | BE | -0.251% | -27.4% | 475 |
| EXAS@2004-01-02 | EXAS | 0.239% | 26.0% | 1481 |
| CVM@2004-01-02 | CVM | 0.237% | 25.8% | 588 |
| SRNE@2013-10-25 | SRNE | 0.225% | 24.4% | 885 |
| MARA@2014-07-28 | MARA | -0.217% | -23.6% | 251 |
| TSE@2014-06-12 | TSE | 0.210% | 22.9% | 538 |
| UNT@2004-01-02 | UNT | -0.208% | -22.6% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.02013 | 72.5% | 1.4601% | 15.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01733 | 64.9% | -1.1239% | -12.3% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.02093 | 50.8% | 1.0625% | 11.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01282 | -75.9% | 0.9730% | 10.6% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02354 | -41.2% | 0.9687% | 10.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00547 | 170.8% | 0.9340% | 10.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01244 | 67.6% | 0.8414% | 9.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00926 | -85.4% | 0.7907% | 8.6% | yes |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.02309 | -32.2% | 0.7430% | 8.1% |  |
| 2020-06-25 | TPNL@2018-08-10 | PAYS | 0.01961 | 37.1% | 0.7280% | 7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -22% of the gross P&L (13% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.47% against 0.83%).
- Against the market: long side -1.08% a year (Sharpe -0.27), short side 1.89% (Sharpe 0.46; positive = its names lagged the market); long share -135%. Raw: long 6.79%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.64% | -0.21 | 0.45 |
| mid | 124% | 1.03% | 0.36 | 0.33 |
| high | 54% | 0.44% | 0.21 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.490% | 59.3% | 334 |
| NTN@2004-01-02 | BTX | 0.296% | 35.9% | 127 |
| SRNE@2013-10-25 | SRNE | 0.289% | 35.0% | 758 |
| IRTC@2016-10-20 | IRTC | 0.270% | 32.7% | 656 |
| BE@2018-07-25 | BE | -0.250% | -30.3% | 395 |
| CVM@2004-01-02 | CVM | 0.240% | 29.1% | 587 |
| MARA@2014-07-28 | MARA | -0.239% | -28.9% | 251 |
| EXAS@2004-01-02 | EXAS | 0.232% | 28.1% | 677 |
| TSE@2014-06-12 | TSE | 0.228% | 27.6% | 252 |
| NVAX@2004-01-02 | NVAX | -0.225% | -27.3% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.01991 | 72.5% | 1.4441% | 17.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01623 | -75.9% | 1.2316% | 14.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01829 | 64.9% | -1.1866% | -14.4% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.02097 | 50.8% | 1.0646% | 12.9% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02348 | -41.2% | 0.9663% | 11.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00557 | 170.8% | 0.9504% | 11.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01060 | 85.8% | -0.9100% | -11.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01293 | 67.6% | 0.8744% | 10.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00932 | -85.4% | 0.7952% | 9.6% | yes |
| 2020-03-18 | CIR@2004-01-02 | CIR | -0.02271 | -32.2% | 0.7308% | 8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **13,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
