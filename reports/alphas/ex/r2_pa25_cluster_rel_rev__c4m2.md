# r2_pa25_cluster_rel_rev__c4m2

PA25 (a) with clusters cut to n / 4, groups of 2 or more kept (at least 1 other).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.26 / 1.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.46 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.48 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.54 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 1.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 1.07 |
| residual Sharpe after momentum and reversal | 1.26 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.12 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 1.72 | 1.29 |
| P&L t-stat, gross, unsmoothed | 3.48 | 3.00 |
| Sharpe, gross, best-net half-life | 1.15 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.24 |
| best-net half-life | 10 | 10 |
| style R² | 0.39 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.26** | -0.03 | 0.37 | 0.55 |
| unsmoothed (h0) | 1.40 | 1.26 | -0.03 | 0.37 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | -0.00 | -0.11 | 0.07 | 0.25 | -0.29 | -0.38 | -0.04 | -0.32 | 0.16 | 0.24 | 0.15 | 0.17 | -0.04 | 0.39 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 1.40 | -2.89% | 5.28% | 41.9% |
| 2 | -0.08 | 1.32 | -0.16% | 2.41% | 19.1% |
| 5 | 0.19 | 1.28 | 0.33% | 1.63% | 12.9% |
| 10 | 0.28 | 1.15 | 0.47% | 1.17% | 9.3% |
| 20 | 0.14 | 0.75 | 0.25% | 0.82% | 6.5% |
| 40 | 0.06 | 0.51 | 0.12% | 0.63% | 5.0% |
| 60 | 0.01 | 0.41 | 0.02% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.13 | 0.08 | 0.07 | 0.13 | 0.09 | 0.08 | 0.08 | 0.08 | 0.04 | -0.01 | -0.00 | 0.01 | 0.02 | 0.06 | 0.01 | -0.06 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 3.22 | -1.55 | 3.22 | -1.55 | 2.30 | 1.23 |
| 2013 | -0.01 | -0.04 | -5.58 | -0.04 | -5.58 | 0.08 | -1.23 |
| 2014 | 0.06 | -0.04 | -4.16 | -0.04 | -4.16 | 0.76 | -0.32 |
| 2015 | 0.22 | 1.46 | -2.42 | 1.46 | -2.42 | -0.33 | -1.34 |
| 2016 | 0.31 | 1.53 | -2.24 | 1.53 | -2.24 | 2.38 | 1.39 |
| 2017 | 0.18 | 1.42 | -3.17 | 1.42 | -3.17 | 0.60 | -0.62 |
| 2018 | -0.14 | 1.30 | -3.16 | 1.30 | -3.16 | -0.04 | -1.17 |
| 2019 | -0.04 | 0.40 | -3.43 | 0.40 | -3.43 | 1.64 | 0.57 |
| 2020 | 0.50 | 2.60 | 1.22 | 2.60 | 1.22 | 1.90 | 1.45 |
| 2021 | 0.11 | 1.74 | -0.75 | 1.74 | -0.75 | 1.61 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.70% against 2.64%).
- Against the market: long side 1.19% a year (Sharpe 1.20), short side 1.45% (Sharpe 1.27; positive = its names lagged the market); long share 45%. Raw: long 9.07%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.79% | 0.87 | 0.34 |
| mid | 32% | 0.83% | 0.85 | 0.33 |
| high | 38% | 1.01% | 1.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.035% | 1.3% | 1066 |
| RUBI@2014-04-02 | MGNI | 0.033% | 1.3% | 692 |
| WRLD@2004-01-02 | WRLD | 0.033% | 1.2% | 1847 |
| ARVN@2018-09-27 | ARVN | -0.031% | -1.2% | 215 |
| PCR@2004-01-02 | TPC | 0.031% | 1.2% | 1766 |
| ARMK@2013-12-12 | ARMK | 0.031% | 1.2% | 1237 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.2% | 1683 |
| AEL@2004-01-02 | AEL | 0.029% | 1.1% | 1685 |
| GBX@2004-01-02 | GBX | 0.029% | 1.1% | 1799 |
| TPNL@2018-08-10 | PAYS | 0.029% | 1.1% | 283 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2161% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00124 | 145.0% | 0.1802% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00169 | 99.8% | 0.1684% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00156 | 95.1% | -0.1484% | -0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00153 | 95.9% | 0.1469% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00124 | 112.4% | -0.1391% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1383% | 0.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00121 | 98.0% | 0.1187% | 0.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00139 | -81.4% | -0.1132% | -0.4% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00119 | 92.5% | 0.1097% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.15 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **51,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
