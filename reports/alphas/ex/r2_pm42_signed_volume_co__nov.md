# r2_pm42_signed_volume_co__nov

Control: the recency-weighted sign balance of blocks 2-13 without volume.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -123% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0070 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.13 |
| residual Sharpe after momentum and reversal | -0.08 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.22 |
| rank IC x 100 | 0.68 | 0.77 |
| IC t-stat | 4.35 | 3.78 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.42 |
| Sharpe, gross, best-net half-life | 0.35 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **-0.08** | 0.83 | 0.02 | 0.89 |
| unsmoothed (h0) | 0.26 | -0.23 | 0.71 | -0.01 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.14 | 0.02 | -0.03 | -0.03 | 0.89 | -0.05 | 0.43 | 0.17 | -0.37 | -0.38 | -0.24 | -0.28 | 0.32 | 0.87 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 0.26 | -6.18% | 6.84% | 54.3% |
| 2 | -0.44 | 0.23 | -1.70% | 2.35% | 18.6% |
| 5 | -0.13 | 0.24 | -0.50% | 1.21% | 9.6% |
| 10 | 0.02 | 0.26 | 0.07% | 0.73% | 5.8% |
| 20 | 0.10 | 0.29 | 0.41% | 0.49% | 3.9% |
| 40 | 0.16 | 0.32 | 0.63% | 0.38% | 3.0% |
| 60 | 0.20 | 0.35 | 0.78% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.64 | 0.67 | 0.66 | 0.62 | 0.64 | 0.63 | 0.63 | 0.69 | 0.67 | 0.70 | 0.71 | 0.66 | 0.66 | 0.68 | 0.65 | 0.74 | 0.75 | 0.72 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.22 | 0.01 | -0.79 | -3.75 | 0.22 | 0.01 |
| 2013 | 0.37 | 0.61 | 0.34 | 0.36 | -3.37 | 0.61 | 0.34 |
| 2014 | 0.50 | -0.28 | -0.53 | 0.30 | -3.20 | -0.28 | -0.53 |
| 2015 | 1.62 | 1.57 | 1.44 | 1.21 | -0.54 | 1.57 | 1.44 |
| 2016 | -0.03 | -1.31 | -1.47 | -1.06 | -3.70 | -1.31 | -1.47 |
| 2017 | 0.95 | 0.94 | 0.75 | 1.36 | -1.13 | 0.94 | 0.75 |
| 2018 | 0.99 | 1.01 | 0.84 | 0.97 | -1.36 | 1.01 | 0.84 |
| 2019 | 0.35 | -0.54 | -0.68 | -0.47 | -2.66 | -0.54 | -0.68 |
| 2020 | 0.82 | 0.20 | 0.10 | -0.17 | -1.33 | 0.20 | 0.10 |
| 2021 | 1.16 | 1.15 | 1.01 | 1.10 | -0.87 | 1.15 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -123% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.40% against 1.38%).
- Against the market: long side 1.11% a year (Sharpe 0.55), short side 0.26% (Sharpe 0.13; positive = its names lagged the market); long share 81%. Raw: long 8.98%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.10% | -0.08 | 0.31 |
| mid | 66% | 0.91% | 0.54 | 0.34 |
| high | 41% | 0.57% | 0.31 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.061% | 4.5% | 762 |
| NVDA@2004-01-02 | NVDA | 0.047% | 3.4% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.042% | 3.1% | 1824 |
| AMC@2013-12-18 | AMC | -0.041% | -3.0% | 1264 |
| HZNP@2011-07-28 | HZNP | 0.041% | 2.9% | 1993 |
| WLT@2004-01-02 | WLT | 0.038% | 2.8% | 670 |
| AVII@2004-01-02 | SRPT | 0.038% | 2.8% | 2101 |
| MPWR@2004-11-19 | MPWR | 0.037% | 2.7% | 2517 |
| PDC@2004-01-05 | PES | -0.037% | -2.7% | 817 |
| RNG@2013-09-27 | RNG | 0.037% | 2.7% | 1389 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2269% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00150 | 145.0% | 0.2174% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00124 | 170.8% | -0.2114% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00099 | 172.2% | 0.1700% | 1.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00176 | -85.4% | -0.1503% | -1.1% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00201 | 73.9% | 0.1483% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00160 | 92.4% | -0.1480% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00116 | 124.5% | 0.1446% | 1.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00250 | 55.9% | 0.1398% | 1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00143 | 97.6% | -0.1396% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -191% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.82% against 0.90%).
- Against the market: long side 0.93% a year (Sharpe 0.54), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.80%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.21% | -0.19 | 0.32 |
| mid | 72% | 0.65% | 0.46 | 0.33 |
| high | 51% | 0.46% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.037% | 4.1% | 2517 |
| PENN@2004-01-02 | PENN | 0.036% | 4.0% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.036% | 3.9% | 1686 |
| ENPH@2012-03-30 | ENPH | 0.035% | 3.8% | 762 |
| LL@2007-11-09 | LL | 0.034% | 3.8% | 2075 |
| TUP@2004-01-02 | TUP | 0.034% | 3.7% | 2368 |
| HZNP@2011-07-28 | HZNP | 0.033% | 3.7% | 1993 |
| MBI@2004-01-02 | MBI | -0.033% | -3.6% | 2517 |
| CATM@2007-12-11 |  | -0.032% | -3.6% | 2269 |
| ADPT@2014-06-25 | ADPT | 0.031% | 3.4% | 215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00139 | 145.0% | 0.2017% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1819% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00129 | 130.0% | -0.1675% | -1.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00211 | 77.5% | 0.1633% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1594% | 1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00127 | 124.5% | 0.1576% | 1.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00127 | 108.3% | 0.1374% | 1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00116 | 114.4% | -0.1323% | -1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00144 | 83.0% | -0.1195% | -1.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00192 | -61.8% | 0.1186% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.69 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **36,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
