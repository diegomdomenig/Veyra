# r2_ma16_foreign_overnight_gap__c2

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form over t-2 .. t-1, orthogonal to the stock's residual return over the same sessions.

Family MA, catalogue idea MA16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.18** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.27 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.09 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 10% / 38% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 15.0% |
| cost-model cost a year | 4.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.98 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.03 | -0.66 |
| residual Sharpe after momentum and reversal | 1.27 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.88 |
| rank IC x 100 | -0.20 | -0.40 |
| IC t-stat | -0.80 | -1.32 |
| P&L t-stat, gross, unsmoothed | -0.04 | -1.01 |
| Sharpe, gross, best-net half-life | 0.87 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.18 | **1.27** | -0.05 | -0.11 | 0.04 |
| unsmoothed (h0) | -0.03 | 0.04 | -0.06 | -0.10 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.01 | -0.04 | -0.04 | -0.07 | -0.03 | 0.08 | 0.01 | 0.01 | 0.11 | 0.07 | 0.04 | -0.01 | -0.05 | 0.04 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.06 | -0.03 | -11.87% | 11.57% | 91.8% |
| 2 | -2.61 | 0.77 | -6.09% | 7.63% | 60.5% |
| 5 | -1.12 | 1.12 | -2.68% | 5.09% | 40.4% |
| 10 | -0.46 | 1.18 | -1.07% | 3.57% | 28.3% |
| 20 | -0.15 | 1.06 | -0.34% | 2.51% | 19.9% |
| 40 | -0.06 | 0.87 | -0.15% | 1.89% | 15.0% |
| 60 | -0.54 | 0.32 | -1.15% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | 0.30 | 0.27 | -0.26 | -0.14 | 0.35 | 0.69 | 0.18 | -0.03 | 0.12 | 0.63 | 0.38 | -0.39 | -0.39 | 0.17 | 0.02 | 0.31 | 0.20 | -0.09 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 1.50 | 0.20 | 0.85 | -3.43 | 0.42 | -0.45 |
| 2023 | -0.66 | 0.80 | -1.28 | -1.20 | -7.36 | 1.43 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.18

- Top 1% of name-days: 57% of the gross P&L (10% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.40% against 2.75%).
- Against the market: long side 2.50% a year (Sharpe 1.41), short side 0.24% (Sharpe 0.15; positive = its names lagged the market); long share 91%. Raw: long 3.42%, short -0.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.58% | 1.26 | 0.31 |
| mid | 40% | 1.10% | 1.05 | 0.32 |
| high | 2% | 0.07% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.576% | 20.9% | 210 |
| MARA@2014-07-28 | MARA | 0.109% | 4.0% | 415 |
| SABR@2014-04-17 | SABR | 0.107% | 3.9% | 334 |
| TPL@2004-01-02 | TPL | 0.086% | 3.1% | 501 |
| SI@2019-11-07 | SI | -0.086% | -3.1% | 227 |
| NVCR@2015-10-02 | NVCR | 0.086% | 3.1% | 501 |
| PVH@2004-01-02 | PVH | 0.086% | 3.1% | 501 |
| FTN@2004-01-02 | FHN | 0.083% | 3.0% | 501 |
| RLGY@2012-10-11 | HOUS | 0.080% | 2.9% | 461 |
| MAXR@2017-10-10 |  | -0.080% | -2.9% | 355 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00810 | 135.8% | 1.1001% | 20.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00115 | 124.8% | -0.1431% | -2.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00059 | 198.9% | -0.1169% | -2.1% |  |
| 2023-10-03 | GRPN@2011-11-04 | GRPN | 0.00867 | -9.9% | -0.0858% | -1.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00075 | 109.2% | -0.0821% | -1.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00029 | 268.1% | -0.0790% | -1.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00030 | 259.7% | 0.0787% | 1.4% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00130 | -56.9% | 0.0738% | 1.4% |  |
| 2022-05-09 | SI@2019-11-07 | SI | 0.00378 | -19.2% | -0.0726% | -1.3% |  |
| 2023-11-08 | HOOD@2021-07-29 | HOOD | 0.00489 | -14.3% | -0.0699% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -2004% of the gross P&L (9% of the absolute contributions); top 10 names: 376%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against -0.06%).
- Against the market: long side 0.82% a year (Sharpe 0.51), short side -0.89% (Sharpe -0.52; positive = its names lagged the market); long share -1175%. Raw: long 1.76%, short -1.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 193% | -0.11% | -0.11 | 0.31 |
| mid | -472% | 0.27% | 0.26 | 0.32 |
| high | 379% | -0.22% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTRA@2015-07-02 | NTRA | -0.118% | 205.6% | 501 |
| MAXR@2017-10-10 |  | -0.101% | 175.9% | 337 |
| RUN@2015-08-05 | RUN | -0.099% | 172.0% | 501 |
| MARA@2014-07-28 | MARA | 0.093% | -161.8% | 415 |
| VRNS@2014-02-28 | VRNS | -0.093% | 161.7% | 501 |
| GSAH@2018-07-30 | VRT | 0.090% | -156.6% | 501 |
| IMGN@2004-01-02 | IMGN | 0.085% | -148.5% | 210 |
| ATRA@2014-10-16 | ATRA | 0.082% | -143.8% | 145 |
| AXNX@2018-10-31 | AXNX | -0.078% | 135.7% | 501 |
| ETSY@2015-04-16 | ETSY | -0.078% | 135.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00080 | 198.9% | -0.1587% | 139.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00099 | 135.8% | 0.1346% | -118.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00096 | 124.8% | -0.1193% | 104.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00039 | 268.1% | -0.1038% | 91.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00037 | 259.7% | 0.0961% | -84.4% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00131 | -61.5% | 0.0804% | -70.6% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00177 | 44.6% | -0.0790% | 69.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00077 | 93.9% | -0.0719% | 63.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00100 | 68.5% | -0.0682% | 59.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00052 | 118.4% | -0.0610% | 53.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.01 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **3,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
