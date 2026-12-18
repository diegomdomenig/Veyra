# r2_ma15_overnight_macro_gap__oil

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the OIL term alone (joint exposure), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.01 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.05 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 12% / 98% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.44 |
| Sharpe, net, traded one session later | -1.31 |
| Sharpe, net of the cost model ($100M) | -3.61 |
| annual return, net of 5 bps | -2.47% |
| daily turnover | 16.7% |
| cost-model cost a year | 6.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.08 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.12 | -0.08 |
| residual Sharpe after momentum and reversal | 0.01 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.11 |
| rank IC x 100 | -0.07 | -0.03 |
| IC t-stat | -0.77 | -0.22 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.28 |
| Sharpe, gross, best-net half-life | -0.07 | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.41 | -1.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.05 | **0.01** | 0.04 | -0.06 | 0.03 |
| unsmoothed (h0) | -0.12 | -0.14 | 0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.00 | -0.05 | 0.07 | 0.00 | 0.17 | 0.15 | 0.15 | -0.09 | -0.09 | -0.17 | -0.06 | -0.12 | 0.09 | 0.11 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.76 | -0.12 | -13.15% | 12.68% | 100.7% |
| 2 | -5.03 | -0.43 | -9.83% | 8.80% | 69.9% |
| 5 | -3.50 | -0.26 | -6.74% | 6.02% | 47.8% |
| 10 | -2.44 | -0.05 | -4.72% | 4.38% | 34.8% |
| 20 | -2.06 | -0.08 | -3.76% | 3.37% | 26.7% |
| 40 | -1.65 | -0.09 | -2.92% | 2.51% | 19.9% |
| 60 | -1.41 | -0.07 | -2.47% | 2.11% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | 0.06 | 0.01 | -0.05 | -0.06 | 0.18 | -0.04 | 0.17 | 0.05 | -0.05 | -0.06 | 0.06 | -0.01 | -0.00 | 0.09 | -0.06 | -0.06 | -0.17 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.01 | -2.80 | 0.42 | -11.14 | 0.41 | -1.46 |
| 2013 | 0.03 | -1.04 | -4.02 | -0.04 | -11.40 | 0.79 | -0.69 |
| 2014 | -0.13 | 0.48 | -3.17 | -0.03 | -10.00 | 0.31 | -1.37 |
| 2015 | -0.26 | 1.06 | -0.90 | -0.22 | -4.47 | 1.29 | 0.65 |
| 2016 | -0.29 | -0.13 | -1.71 | -0.30 | -4.63 | -0.79 | -1.33 |
| 2017 | -0.24 | -2.50 | -5.83 | -0.79 | -8.82 | -1.64 | -4.37 |
| 2018 | -0.23 | 0.54 | -3.52 | -1.16 | -9.39 | -0.56 | -2.60 |
| 2019 | 0.06 | -0.12 | -4.14 | 0.07 | -7.89 | -0.21 | -2.40 |
| 2020 | 0.14 | 0.61 | -0.83 | 0.33 | -4.59 | 0.42 | -0.16 |
| 2021 | 0.08 | -0.61 | -2.80 | 0.55 | -7.30 | -0.41 | -2.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.05

- Top 1% of name-days: 131% of the gross P&L (12% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.09% against -0.09%).
- Against the market: long side 0.41% a year (Sharpe 0.30), short side -0.52% (Sharpe -0.41; positive = its names lagged the market); long share -380%. Raw: long 8.27%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -84% | 0.08% | 0.08 | 0.31 |
| mid | 464% | -0.43% | -0.39 | 0.33 |
| high | -281% | 0.26% | 0.30 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.114% | 123.9% | 1173 |
| DBRN@2004-01-02 | ASNA | 0.062% | -67.4% | 1258 |
| CLF@2004-01-02 | CLF | -0.054% | 58.1% | 2223 |
| BCEI@2011-12-15 |  | -0.051% | 55.3% | 1275 |
| OSUR@2004-01-02 | OSUR | -0.043% | 47.1% | 1177 |
| MRO@2004-01-02 | MRO | 0.040% | -43.4% | 2454 |
| BCRX@2004-01-02 | BCRX | -0.039% | 41.9% | 987 |
| DEPO@2004-01-02 | ASRT | 0.037% | -39.6% | 1116 |
| MGNX@2013-10-10 | MGNX | 0.036% | -39.2% | 1425 |
| BLUE@2013-06-19 | BLUE | 0.036% | -38.5% | 1551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.02336 | -41.2% | -0.9625% | 104.6% |  |
| 2016-12-02 | DBRN@2004-01-02 | ASNA | 0.02894 | 20.2% | 0.5857% | -63.6% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.03006 | 18.4% | -0.5530% | 60.1% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | 0.03488 | -11.1% | -0.3885% | 42.2% |  |
| 2015-11-03 | BCEI@2011-12-15 | BCEI | -0.01219 | 26.8% | -0.3265% | 35.5% |  |
| 2015-05-05 | CDE@2004-01-02 | CDE | 0.05073 | -6.4% | -0.3258% | 35.4% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.01564 | 20.1% | -0.3139% | 34.1% |  |
| 2014-04-03 | DEPO@2004-01-02 | DEPO | -0.04787 | -6.0% | 0.2865% | -31.1% |  |
| 2017-12-04 | ESIO@2004-01-02 | ESIO | -0.02999 | -9.1% | 0.2714% | -29.5% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | 0.02334 | -10.8% | -0.2526% | 27.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.30% against -0.22%).
- Against the market: long side 0.25% a year (Sharpe 0.20), short side -0.47% (Sharpe -0.36; positive = its names lagged the market); long share -115%. Raw: long 8.13%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -65% | 0.14% | 0.16 | 0.30 |
| mid | 119% | -0.26% | -0.25 | 0.33 |
| high | 46% | -0.10% | -0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FD@2004-01-02 | M | -0.030% | 13.6% | 2496 |
| MTDR@2012-02-02 | MTDR | 0.030% | -13.5% | 1677 |
| AHC@2004-01-02 | HES | -0.027% | 12.1% | 2517 |
| GME@2004-01-02 | GME | -0.025% | 11.5% | 2285 |
| IMO@2004-01-02 | IMO | -0.025% | 11.1% | 2517 |
| GTLS@2006-07-26 | GTLS | -0.022% | 10.0% | 2517 |
| WNC@2004-01-02 | WNC | -0.022% | 10.0% | 2517 |
| RSC@2004-01-02 | REX | -0.021% | 9.6% | 1298 |
| AMHC@2004-01-02 | TVTY | 0.021% | -9.6% | 2517 |
| FTI@2004-01-02 | FTI | -0.021% | 9.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1403% | -6.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00160 | -84.5% | 0.1351% | -6.1% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00111 | 99.8% | 0.1109% | -5.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00119 | 92.7% | -0.1105% | 5.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00075 | 146.0% | 0.1092% | -5.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00126 | -86.4% | 0.1092% | -5.0% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00120 | 84.2% | 0.1009% | -4.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00080 | 124.5% | -0.0993% | 4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0948% | 4.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00096 | 98.0% | 0.0938% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.02 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **23,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
