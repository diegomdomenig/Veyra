# r2_ma16_foreign_overnight_gap__c1

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form: six-country joint exposures times the purged country moves of t-1 (closes), orthogonal to the stock's residual return of t-1.

Family MA, catalogue idea MA16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.26 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.15 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 10% / -2% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 20.5% |
| cost-model cost a year | 6.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.82 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.34 | -0.60 |
| residual Sharpe after momentum and reversal | 1.26 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.79 |
| rank IC x 100 | -0.03 | -0.31 |
| IC t-stat | -0.11 | -0.86 |
| P&L t-stat, gross, unsmoothed | 0.46 | -0.75 |
| Sharpe, gross, best-net half-life | 0.74 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.35 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.18 | **1.26** | -0.03 | -0.12 | 0.04 |
| unsmoothed (h0) | 0.34 | 0.40 | -0.05 | -0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.01 | -0.06 | -0.03 | -0.09 | 0.07 | 0.07 | -0.04 | 0.04 | 0.16 | 0.13 | 0.09 | 0.06 | -0.05 | 0.06 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.92 | 0.34 | -15.68% | 16.19% | 128.5% |
| 2 | -3.70 | 0.97 | -8.58% | 10.58% | 84.0% |
| 5 | -2.01 | 1.08 | -4.64% | 6.88% | 54.6% |
| 10 | -1.05 | 1.18 | -2.44% | 4.92% | 39.1% |
| 20 | -0.58 | 1.06 | -1.35% | 3.56% | 28.3% |
| 40 | -0.51 | 0.74 | -1.15% | 2.58% | 20.5% |
| 60 | -0.92 | 0.19 | -2.00% | 2.17% | 17.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.10 | 0.60 | -0.27 | -0.05 | 0.09 | 0.55 | 0.53 | -0.22 | 0.08 | 0.35 | 0.72 | -0.20 | -0.69 | 0.08 | 0.13 | -0.15 | 0.34 | -0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 1.67 | -0.06 | 0.68 | -5.70 | 0.95 | -0.17 |
| 2023 | -0.29 | 0.57 | -2.35 | -0.10 | -8.56 | 0.50 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.18

- Top 1% of name-days: 22% of the gross P&L (10% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.60% against 2.74%).
- Against the market: long side 2.18% a year (Sharpe 1.25), short side 0.56% (Sharpe 0.35; positive = its names lagged the market); long share 80%. Raw: long 3.09%, short -0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.85% | 0.78 | 0.31 |
| mid | 58% | 1.60% | 1.50 | 0.32 |
| high | 11% | 0.29% | 0.27 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.312% | 11.4% | 210 |
| HCAT@2019-07-25 | HCAT | -0.135% | -4.9% | 162 |
| SILK@2019-04-04 | SILK | -0.115% | -4.2% | 501 |
| CVNA@2017-04-28 | CVNA | -0.111% | -4.1% | 481 |
| PODD@2007-05-15 | PODD | -0.110% | -4.0% | 501 |
| SABR@2014-04-17 | SABR | 0.110% | 4.0% | 334 |
| PVH@2004-01-02 | PVH | 0.096% | 3.5% | 501 |
| MAXR@2017-10-10 |  | -0.091% | -3.3% | 355 |
| EXPE@2005-08-09 | EXPE | 0.086% | 3.1% | 501 |
| SEDG@2015-03-26 | SEDG | -0.084% | -3.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00451 | 135.8% | 0.6125% | 11.3% |  |
| 2023-05-10 | HCAT@2019-07-25 | HCAT | 0.01345 | -17.5% | -0.2352% | -4.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00107 | 124.8% | -0.1338% | -2.5% |  |
| 2023-11-08 | HOOD@2021-07-29 | HOOD | 0.00889 | -14.3% | -0.1270% | -2.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00040 | 268.1% | -0.1078% | -2.0% |  |
| 2023-05-10 | PHR@2019-07-18 | PHR | 0.01160 | 7.7% | 0.0891% | 1.6% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | 0.00235 | -35.0% | -0.0824% | -1.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00032 | 259.7% | 0.0823% | 1.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00128 | -61.5% | 0.0787% | 1.4% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.00307 | 24.5% | -0.0752% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 212% of the gross P&L (9% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.71% against 0.75%).
- Against the market: long side 0.88% a year (Sharpe 0.53), short side -0.13% (Sharpe -0.08; positive = its names lagged the market); long share 118%. Raw: long 1.81%, short -1.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.51% | 0.54 | 0.31 |
| mid | 67% | 0.50% | 0.48 | 0.32 |
| high | -35% | -0.26% | -0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.110% | -14.6% | 501 |
| VRNS@2014-02-28 | VRNS | -0.106% | -14.1% | 501 |
| MAXR@2017-10-10 |  | -0.090% | -11.9% | 337 |
| NTRA@2015-07-02 | NTRA | -0.080% | -10.6% | 501 |
| RETA@2016-05-26 |  | 0.078% | 10.4% | 437 |
| NCR@2004-01-02 | VYX | 0.073% | 9.6% | 500 |
| AMBA@2012-10-10 | AMBA | 0.070% | 9.3% | 501 |
| MRTX@2013-07-15 | MRTX | -0.069% | -9.2% | 501 |
| ENPH@2012-03-30 | ENPH | -0.069% | -9.2% | 501 |
| EB@2018-09-20 | EB | 0.067% | 8.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00073 | 198.9% | 0.1459% | 9.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00078 | 124.8% | -0.0971% | -6.5% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00088 | 81.8% | 0.0720% | 4.8% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00115 | -61.5% | 0.0707% | 4.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00027 | 259.7% | 0.0705% | 4.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00068 | 93.9% | -0.0641% | -4.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00069 | 87.8% | 0.0605% | 4.0% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00089 | 67.7% | 0.0602% | 4.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00063 | 92.9% | 0.0584% | 3.9% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00134 | -42.1% | -0.0564% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.11 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **2,416**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
