# r2_nw3_bad_news_drift_asymmetry__ctrl_neg_all

Control for __neg: the negative leg on every name with z <= -1, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.17 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 637% / 15% / -899% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.19% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.15 |
| residual Sharpe after momentum and reversal | -0.17 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.17 |
| rank IC x 100 | 0.07 | -0.07 |
| IC t-stat | 0.84 | -0.74 |
| P&L t-stat, gross, unsmoothed | -0.94 | -0.54 |
| Sharpe, gross, best-net half-life | -0.02 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.17** | 0.36 | -0.13 | 0.49 |
| unsmoothed (h0) | -0.29 | 0.25 | 0.02 | -0.33 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.30 | 0.02 | 0.04 | -0.01 | -0.08 | 0.62 | 0.16 | 0.21 | 0.19 | -0.27 | -0.36 | -0.24 | -0.28 | 0.11 | 0.52 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | -0.29 | -4.77% | 3.97% | 31.5% |
| 2 | -2.03 | -0.51 | -3.87% | 2.65% | 21.0% |
| 5 | -1.76 | -0.57 | -3.34% | 2.01% | 15.9% |
| 10 | -1.45 | -0.54 | -2.84% | 1.53% | 12.2% |
| 20 | -1.07 | -0.40 | -2.26% | 1.17% | 9.3% |
| 40 | -0.67 | -0.17 | -1.56% | 0.91% | 7.2% |
| 60 | -0.45 | -0.02 | -1.10% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.01 | -0.03 | 0.01 | 0.05 | 0.09 | 0.08 | 0.05 | 0.02 | -0.04 | -0.09 | -0.04 | 0.03 | -0.02 | -0.02 | -0.03 | -0.03 | -0.02 | -0.04 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.75 | -1.27 | -1.02 | -4.67 | -0.75 | -1.27 |
| 2013 | 0.56 | 1.30 | 0.74 | 2.46 | -1.05 | 1.30 | 0.74 |
| 2014 | 0.55 | 1.57 | 1.14 | 2.01 | -0.54 | 1.57 | 1.14 |
| 2015 | 0.46 | 1.58 | 1.26 | 0.84 | -1.70 | 1.58 | 1.26 |
| 2016 | -0.04 | -2.09 | -2.58 | -0.84 | -3.50 | -2.09 | -2.58 |
| 2017 | -0.07 | -0.01 | -0.58 | 0.16 | -3.02 | -0.01 | -0.58 |
| 2018 | -0.31 | 0.52 | -0.02 | -1.82 | -5.06 | 0.52 | -0.02 |
| 2019 | -0.09 | -1.23 | -1.71 | -0.60 | -3.50 | -1.23 | -1.71 |
| 2020 | 0.03 | -1.04 | -1.36 | -0.81 | -1.92 | -1.04 | -1.36 |
| 2021 | -0.36 | 0.08 | -0.33 | -1.93 | -3.89 | 0.08 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 637% of the gross P&L (15% of the absolute contributions); top 10 names: -899%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.32% against -0.05%).
- Against the market: long side 0.19% a year (Sharpe 0.13), short side -0.19% (Sharpe -0.14; positive = its names lagged the market); long share 5091%. Raw: long 8.02%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 924% | -0.42% | -0.41 | 0.34 |
| mid | -790% | 0.36% | 0.30 | 0.34 |
| high | -33% | 0.02% | 0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.076% | -166.5% | 2285 |
| AMC@2013-12-18 | AMC | 0.062% | -136.9% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.058% | -128.4% | 2014 |
| MARA@2014-07-28 | MARA | -0.052% | 114.3% | 251 |
| IFRX@2017-11-08 | IFRX | 0.050% | -109.7% | 20 |
| MOXC@2016-11-15 | MOXC | 0.046% | -100.8% | 85 |
| AVII@2004-01-02 | SRPT | 0.046% | -100.5% | 2328 |
| ACAD@2004-05-27 | ACAD | 0.043% | -94.2% | 2245 |
| BLNK@2018-02-14 | BLNK | 0.041% | -90.9% | 336 |
| SDRL@2010-04-15 | SDRL | 0.039% | -85.2% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00219 | 281.1% | 0.6153% | -135.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00617 | -91.8% | 0.5660% | -124.8% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00159 | 199.7% | 0.3178% | -70.1% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00745 | -35.6% | 0.2654% | -58.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00349 | 68.6% | 0.2395% | -52.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00250 | 87.3% | 0.2185% | -48.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00229 | 95.2% | 0.2178% | -48.0% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01023 | -21.1% | 0.2154% | -47.5% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | -0.00758 | -24.7% | 0.1875% | -41.3% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.00563 | 31.8% | -0.1792% | 39.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 100% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.54% against -0.55%).
- Against the market: long side -0.59% a year (Sharpe -0.64), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 113%. Raw: long 7.26%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.19% | -0.22 | 0.34 |
| mid | 87% | -0.48% | -0.48 | 0.34 |
| high | -22% | 0.12% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.042% | 7.7% | 943 |
| MXWL@2004-01-02 | MXWL | 0.041% | -7.4% | 901 |
| WVE@2015-11-11 | WVE | 0.037% | -6.7% | 632 |
| IMMU@2004-01-02 |  | -0.037% | 6.7% | 926 |
| SPWRA@2008-09-30 | SPWR | -0.033% | 6.0% | 2331 |
| RCII@2004-01-02 | RCII | -0.033% | 6.0% | 2517 |
| MAXR@2017-10-10 | MAXR | -0.031% | 5.7% | 756 |
| ARIA@2004-01-02 |  | 0.028% | -5.1% | 1257 |
| STRP@2013-08-01 |  | 0.027% | -4.8% | 565 |
| ICPT@2012-10-11 | ICPT | 0.026% | -4.8% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00223 | 121.7% | -0.2718% | 5.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00240 | 99.8% | -0.2396% | 4.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00220 | 96.0% | -0.2107% | 3.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00196 | -87.3% | 0.1712% | -3.1% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00055 | 281.1% | 0.1558% | -2.8% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00240 | -60.9% | 0.1459% | -2.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00198 | 69.2% | -0.1370% | 2.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00219 | -61.9% | 0.1356% | -2.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00147 | -91.8% | 0.1346% | -2.5% | yes |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00236 | 57.0% | -0.1344% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.02 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **33,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
