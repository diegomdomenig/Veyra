# r2_pa25_cluster_rel_rev__c3_hl10

PA25 (a) with clusters cut to n / 3 and the half-life capped at 10.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.18 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.34 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.19 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 14.8% |
| cost-model cost a year | 5.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 1.06% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.04 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.32 | 1.04 |
| residual Sharpe after momentum and reversal | 1.18 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.09 |
| rank IC x 100 | 0.17 | 0.13 |
| IC t-stat | 1.83 | 1.41 |
| P&L t-stat, gross, unsmoothed | 3.19 | 2.77 |
| Sharpe, gross, best-net half-life | 1.32 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.01 |
| best-net half-life | 5 | 5 |
| style R² | 0.36 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.32 | **1.18** | -0.07 | 0.23 | 0.31 |
| unsmoothed (h0) | 1.32 | 1.11 | -0.02 | 0.34 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.30 | 0.01 | -0.08 | 0.06 | 0.23 | -0.14 | -0.48 | 0.01 | -0.26 | 0.11 | 0.20 | 0.07 | 0.14 | 0.03 | 0.36 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | 1.32 | -3.88% | 6.04% | 47.9% |
| 2 | -0.50 | 1.22 | -0.87% | 2.76% | 21.9% |
| 5 | -0.01 | 1.32 | -0.01% | 1.87% | 14.8% |
| 10 | -0.02 | 1.03 | -0.03% | 1.34% | 10.6% |
| 20 | -0.11 | 0.63 | -0.17% | 0.89% | 7.1% |
| 40 | -0.11 | 0.39 | -0.18% | 0.60% | 4.8% |
| 60 | -0.32 | 0.12 | -0.57% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.12 | 0.05 | 0.04 | 0.09 | 0.09 | 0.02 | 0.05 | 0.06 | 0.06 | 0.00 | 0.02 | -0.00 | 0.00 | 0.04 | -0.03 | -0.09 | -0.09 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.63 | 0.77 | 3.22 | -2.08 | 2.63 | 0.77 |
| 2013 | 0.02 | 0.04 | -2.02 | 0.39 | -5.66 | 0.04 | -2.02 |
| 2014 | 0.01 | 0.53 | -1.22 | -0.23 | -4.99 | 0.53 | -1.22 |
| 2015 | 0.42 | 0.98 | -0.70 | 1.57 | -3.03 | 0.98 | -0.70 |
| 2016 | 0.30 | 1.74 | 0.30 | 0.92 | -3.21 | 1.74 | 0.30 |
| 2017 | 0.29 | 1.44 | -0.49 | 2.10 | -2.70 | 1.44 | -0.49 |
| 2018 | -0.19 | -0.00 | -1.71 | 0.65 | -4.12 | -0.00 | -1.71 |
| 2019 | -0.11 | 1.67 | 0.03 | 0.06 | -3.92 | 1.67 | 0.03 |
| 2020 | 0.50 | 2.28 | 1.63 | 2.99 | 1.30 | 2.28 | 1.63 |
| 2021 | -0.01 | 1.51 | 0.22 | 0.79 | -2.16 | 1.51 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.32

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.08% against 2.11%).
- Against the market: long side 1.06% a year (Sharpe 1.17), short side 1.06% (Sharpe 1.12; positive = its names lagged the market); long share 50%. Raw: long 8.92%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.54% | 0.64 | 0.33 |
| mid | 45% | 0.95% | 1.10 | 0.33 |
| high | 29% | 0.62% | 0.90 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.049% | 2.3% | 1932 |
| RLYP@2013-11-15 | RLYP | 0.037% | 1.8% | 341 |
| LCC@2005-09-27 | AAL | 0.035% | 1.7% | 1630 |
| BE@2018-07-25 | BE | 0.035% | 1.6% | 427 |
| OLG@2004-01-02 | BRS | 0.034% | 1.6% | 1258 |
| PCR@2004-01-02 | TPC | 0.032% | 1.5% | 1809 |
| ASPS@2009-08-10 | ASPS | 0.031% | 1.5% | 1524 |
| AMC@2013-12-18 | AMC | -0.031% | -1.5% | 1027 |
| INGN@2014-02-14 | INGN | -0.031% | -1.5% | 1017 |
| RCII@2004-01-02 | RCII | -0.031% | -1.5% | 1656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2077% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00139 | 121.7% | 0.1689% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 130.4% | 0.1603% | 0.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00171 | 92.5% | 0.1583% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00118 | 130.0% | 0.1536% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1481% | -0.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00166 | 86.9% | -0.1439% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00143 | 98.0% | 0.1402% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00141 | 95.2% | -0.1342% | -0.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00154 | 83.9% | 0.1296% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.32

- Top 1% of name-days: 67% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.46% against 2.41%).
- Against the market: long side 1.00% a year (Sharpe 0.95), short side 1.41% (Sharpe 1.21; positive = its names lagged the market); long share 42%. Raw: long 8.88%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.46% | 0.49 | 0.33 |
| mid | 42% | 1.01% | 0.99 | 0.33 |
| high | 39% | 0.94% | 1.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URI@2004-01-02 | URI | 0.041% | 1.7% | 1558 |
| MOV@2004-01-02 | MOV | 0.040% | 1.7% | 1533 |
| BE@2018-07-25 | BE | 0.040% | 1.7% | 343 |
| SEDG@2015-03-26 | SEDG | 0.038% | 1.6% | 897 |
| LCC@2005-09-27 | AAL | 0.032% | 1.3% | 1268 |
| ABMD@2004-01-02 | ABMD | 0.031% | 1.3% | 1287 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.3% | 1347 |
| TGTX@2013-05-30 | TGTX | 0.031% | 1.3% | 727 |
| WYNw@2006-07-19 | TNL | 0.030% | 1.3% | 1553 |
| AMHC@2004-01-02 | TVTY | -0.030% | -1.2% | 1374 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00197 | 99.8% | 0.1966% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 130.4% | 0.1920% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1741% | -0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00141 | 114.4% | 0.1614% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00163 | 98.0% | 0.1601% | 0.7% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00214 | 72.4% | -0.1548% | -0.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00180 | 83.9% | 0.1506% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00175 | -81.4% | -0.1425% | -0.6% | yes |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00207 | 67.1% | -0.1392% | -0.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00164 | 83.4% | -0.1368% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.21 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **50,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
