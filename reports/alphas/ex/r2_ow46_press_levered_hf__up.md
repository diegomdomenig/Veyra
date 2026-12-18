# r2_ow46_press_levered_hf__up

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; only sessions after a rising market.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 18% / 10% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 2.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.80% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.72 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.69 | 0.71 |
| residual Sharpe after momentum and reversal | 0.63 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.73 |
| rank IC x 100 | 0.25 | 0.25 |
| IC t-stat | 2.61 | 2.12 |
| P&L t-stat, gross, unsmoothed | 2.19 | 2.23 |
| Sharpe, gross, best-net half-life | 0.73 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.63** | 0.23 | 0.00 | 0.21 |
| unsmoothed (h0) | 0.69 | 0.81 | 0.01 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.10 | 0.01 | -0.01 | 0.11 | 0.42 | -0.01 | 0.27 | 0.04 | -0.27 | -0.24 | -0.26 | -0.22 | 0.21 | 0.26 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 0.69 | -3.81% | 4.82% | 38.3% |
| 2 | -0.80 | 0.65 | -1.50% | 2.52% | 20.0% |
| 5 | -0.59 | 0.41 | -1.19% | 1.78% | 14.1% |
| 10 | -0.24 | 0.44 | -0.51% | 1.19% | 9.4% |
| 20 | 0.08 | 0.58 | 0.17% | 0.85% | 6.8% |
| 40 | 0.26 | 0.68 | 0.59% | 0.68% | 5.4% |
| 60 | 0.35 | 0.73 | 0.80% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.14 | 0.14 | 0.09 | 0.08 | 0.09 | 0.09 | 0.05 | 0.17 | 0.03 | 0.10 | 0.19 | 0.16 | 0.24 | 0.15 | 0.06 | 0.07 | 0.08 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.76 | 0.15 | 2.25 | -2.43 | 0.76 | 0.15 |
| 2013 | -0.10 | -0.26 | -0.94 | -1.52 | -7.09 | -0.26 | -0.94 |
| 2014 | 0.10 | 2.63 | 2.19 | 1.64 | -1.82 | 2.63 | 2.19 |
| 2015 | 0.85 | 1.00 | 0.76 | 1.22 | -1.70 | 1.00 | 0.76 |
| 2016 | 0.36 | -0.97 | -1.34 | 1.44 | -0.97 | -0.97 | -1.34 |
| 2017 | -0.28 | -0.43 | -0.92 | -0.27 | -3.59 | -0.43 | -0.92 |
| 2018 | 0.42 | 1.55 | 1.19 | 0.79 | -2.53 | 1.55 | 1.19 |
| 2019 | 0.77 | 0.93 | 0.44 | 1.09 | -1.55 | 0.93 | 0.44 |
| 2020 | 0.26 | 1.01 | 0.71 | -0.37 | -2.52 | 1.01 | 0.71 |
| 2021 | 0.05 | 1.06 | 0.67 | 0.92 | -1.55 | 1.06 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: 44% of the gross P&L (18% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.59% against 1.66%).
- Against the market: long side 0.86% a year (Sharpe 0.40), short side 0.80% (Sharpe 0.52; positive = its names lagged the market); long share 52%. Raw: long 8.71%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.44% | 0.33 | 0.38 |
| mid | 40% | 0.66% | 0.53 | 0.34 |
| high | 34% | 0.56% | 0.63 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRY@2018-07-26 | BRY | 0.089% | 5.4% | 35 |
| DFNS@2020-03-23 | IRNT | -0.085% | -5.1% | 37 |
| APPY@2007-08-28 | RIOT | 0.074% | 4.4% | 434 |
| AAVL@2014-07-31 | ADVM | 0.073% | 4.4% | 644 |
| NBIX@2004-01-02 | NBIX | 0.064% | 3.9% | 2452 |
| CDLX@2018-02-09 | CDLX | 0.064% | 3.9% | 583 |
| AQMS@2015-07-31 | AQMS | -0.062% | -3.7% | 124 |
| SOLR@2008-07-24 |  | 0.060% | 3.6% | 506 |
| CWEI@2004-01-02 |  | -0.060% | -3.6% | 1340 |
| AEGR@2010-10-22 | AEGR | -0.054% | -3.3% | 812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00203 | 295.4% | 0.6006% | 3.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00572 | 68.6% | -0.3925% | -2.4% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00715 | 51.3% | 0.3668% | 2.2% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00541 | -63.6% | -0.3443% | -2.1% |  |
| 2020-03-19 | AKBA@2014-03-20 | AKBA | -0.00971 | 34.9% | -0.3388% | -2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00319 | 101.1% | -0.3226% | -1.9% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.00987 | -31.5% | -0.3107% | -1.9% |  |
| 2016-01-19 | HDP@2014-12-12 | HDP | 0.00699 | -37.0% | -0.2584% | -1.6% |  |
| 2017-05-10 | AQMS@2015-07-31 | AQMS | 0.00920 | -26.1% | -0.2397% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00214 | 112.2% | 0.2397% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 25% of the gross P&L (16% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.21% against 1.16%).
- Against the market: long side 0.71% a year (Sharpe 0.56), short side 0.45% (Sharpe 0.35; positive = its names lagged the market); long share 61%. Raw: long 5.04%, short -3.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.39% | 0.40 | 0.22 |
| mid | 21% | 0.24% | 0.26 | 0.20 |
| high | 46% | 0.54% | 0.74 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.060% | 5.2% | 966 |
| NVRO@2014-11-06 | NVRO | 0.048% | 4.1% | 949 |
| AXSM@2015-11-19 | AXSM | 0.047% | 4.1% | 434 |
| PCG@2004-01-02 | PCG | -0.041% | -3.5% | 1518 |
| AXK@2004-01-02 | AXDX | 0.040% | 3.5% | 824 |
| OCGN@2019-09-30 | OCGN | 0.037% | 3.2% | 120 |
| ARQL@2004-01-02 |  | 0.035% | 3.0% | 110 |
| MBI@2004-01-02 | MBI | 0.033% | 2.9% | 1518 |
| TRGP@2010-12-07 | TRGP | 0.033% | 2.8% | 1518 |
| PTCT@2013-06-20 | PTCT | -0.032% | -2.8% | 1095 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00231 | 172.2% | 0.3975% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00252 | 151.2% | 0.3806% | 3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00216 | 120.1% | -0.2594% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00215 | 114.4% | -0.2464% | -2.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00275 | 88.3% | -0.2426% | -2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00211 | 103.9% | 0.2193% | 1.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00201 | 106.0% | 0.2127% | 1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00212 | 96.0% | -0.2038% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00208 | 95.2% | -0.1980% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 130.4% | -0.1955% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.21 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **42,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
