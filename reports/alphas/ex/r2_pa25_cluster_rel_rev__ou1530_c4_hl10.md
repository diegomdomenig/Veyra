# r2_pa25_cluster_rel_rev__ou1530_c4_hl10

__c4_hl10 with the 15:30 gap of day t added to the last cumulative value.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.65** |
| Sharpe, gross, unsmoothed | 1.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.52 / 1.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.67 / 1.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / 1.22% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.65 | 1.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.65 | 1.29 |
| residual Sharpe after momentum and reversal | 1.52 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.67 | 1.31 |
| rank IC x 100 | 0.37 | 0.33 |
| IC t-stat | 3.17 | 2.67 |
| P&L t-stat, gross, unsmoothed | 4.24 | 3.59 |
| Sharpe, gross, best-net half-life | 1.46 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.13 |
| best-net half-life | 5 | 5 |
| style R² | 0.46 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.65 | **1.52** | -0.01 | 0.42 | 0.45 |
| unsmoothed (h0) | 1.65 | 1.52 | -0.01 | 0.42 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.32 | 0.05 | -0.09 | 0.07 | 0.22 | -0.11 | -0.60 | 0.01 | -0.24 | 0.09 | 0.20 | 0.11 | 0.12 | 0.03 | 0.46 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 1.65 | -3.30% | 6.84% | 54.3% |
| 2 | -0.01 | 1.42 | -0.02% | 3.02% | 24.0% |
| 5 | 0.28 | 1.46 | 0.56% | 2.10% | 16.7% |
| 10 | 0.20 | 1.21 | 0.35% | 1.57% | 12.4% |
| 20 | 0.21 | 0.99 | 0.34% | 1.04% | 8.2% |
| 40 | 0.02 | 0.54 | 0.03% | 0.67% | 5.3% |
| 60 | -0.03 | 0.40 | -0.05% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.15 | 0.14 | 0.11 | 0.04 | 0.06 | 0.12 | 0.08 | 0.17 | 0.11 | 0.09 | 0.07 | 0.03 | 0.01 | -0.02 | -0.01 | 0.03 | 0.00 | -0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.57 | -2.42 | 2.57 | -2.42 | 1.56 | -0.21 |
| 2013 | 0.30 | 0.72 | -5.01 | 0.72 | -5.01 | 0.40 | -1.79 |
| 2014 | 0.31 | 0.76 | -3.74 | 0.76 | -3.74 | 0.79 | -0.87 |
| 2015 | 0.53 | 1.94 | -2.10 | 1.94 | -2.10 | 1.04 | -0.43 |
| 2016 | 0.62 | 2.38 | -1.56 | 2.38 | -1.56 | 2.34 | 0.80 |
| 2017 | 0.40 | 2.40 | -2.39 | 2.40 | -2.39 | 1.90 | -0.04 |
| 2018 | -0.08 | 0.81 | -3.69 | 0.81 | -3.69 | 0.21 | -1.61 |
| 2019 | 0.17 | 1.49 | -2.75 | 1.49 | -2.75 | 2.15 | 0.54 |
| 2020 | 1.10 | 2.90 | 1.50 | 2.90 | 1.50 | 2.53 | 2.00 |
| 2021 | -0.03 | 0.94 | -1.74 | 0.94 | -1.74 | 1.50 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.65

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.67 (return a year 3.78% against 3.80%).
- Against the market: long side 1.90% a year (Sharpe 1.27), short side 1.90% (Sharpe 1.18; positive = its names lagged the market); long share 50%. Raw: long 9.78%, short -5.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.67% | 1.46 | 0.28 |
| mid | 25% | 0.94% | 0.79 | 0.33 |
| high | 31% | 1.18% | 1.00 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WYNw@2006-07-19 | TNL | 0.059% | 1.6% | 1580 |
| HP@2004-01-02 | HP | 0.052% | 1.4% | 1412 |
| SCHN@2004-01-02 | SCHN | 0.051% | 1.4% | 1307 |
| SEDG@2015-03-26 | SEDG | 0.051% | 1.3% | 833 |
| VRX@2004-01-02 | BHC | -0.048% | -1.3% | 773 |
| CAKE@2004-01-02 | CAKE | 0.048% | 1.3% | 1798 |
| AEL@2004-01-02 | AEL | 0.046% | 1.2% | 970 |
| PHM@2004-01-02 | PHM | 0.045% | 1.2% | 1206 |
| SPWRA@2008-09-30 | SPWR | 0.044% | 1.2% | 1269 |
| PATK@2004-01-02 | PATK | 0.044% | 1.2% | 762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00493 | 60.8% | 0.2998% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00228 | 108.0% | 0.2463% | 0.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00338 | 72.4% | -0.2448% | -0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00296 | -81.4% | -0.2407% | -0.6% | yes |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00311 | -73.9% | 0.2300% | 0.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00394 | 55.7% | -0.2193% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00190 | 114.4% | 0.2174% | 0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00236 | -89.9% | 0.2123% | 0.6% | yes |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00390 | 50.8% | -0.1978% | -0.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00221 | 87.7% | -0.1936% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.28 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **48,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
