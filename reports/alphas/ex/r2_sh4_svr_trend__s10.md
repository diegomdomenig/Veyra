# r2_sh4_svr_trend__s10

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (10, 63) (window curve).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 15% / -27% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.91 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.49 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.49 |
| residual Sharpe after momentum and reversal | 0.48 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.64 |
| rank IC x 100 | -0.05 | -0.04 |
| IC t-stat | -0.91 | -0.70 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.51 |
| Sharpe, gross, best-net half-life | 0.57 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.48** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.44 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.21 | -0.05 | 0.01 | 0.00 | 0.01 | 0.03 | -0.12 | -0.07 | 0.18 | -0.02 | -0.03 | -0.02 | -0.02 | 0.01 | 0.11 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.53 | 0.55 | -2.67% | 3.01% | 23.9% |
| 2 | -1.58 | 0.38 | -1.70% | 1.86% | 14.8% |
| 5 | -1.12 | 0.39 | -1.25% | 1.43% | 11.4% |
| 10 | -0.78 | 0.44 | -0.90% | 1.16% | 9.2% |
| 20 | -0.52 | 0.46 | -0.64% | 0.96% | 7.6% |
| 40 | -0.29 | 0.51 | -0.39% | 0.83% | 6.6% |
| 60 | -0.13 | 0.57 | -0.19% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.07 | -0.06 | -0.04 | -0.02 | -0.00 | 0.00 | 0.00 | 0.01 | 0.01 | -0.00 | 0.01 | 0.01 | 0.03 | 0.05 | 0.06 | 0.06 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.02 | 0.12 | 1.06 | -2.94 | 1.02 | 0.12 |
| 2013 | 0.31 | 0.74 | -0.22 | 1.31 | -3.14 | 0.74 | -0.22 |
| 2014 | 0.56 | 0.88 | 0.30 | 3.24 | -0.17 | 0.88 | 0.30 |
| 2015 | 0.10 | -1.11 | -1.92 | 0.57 | -2.82 | -1.11 | -1.92 |
| 2016 | -0.20 | 1.13 | 0.30 | 0.30 | -2.91 | 1.13 | 0.30 |
| 2017 | 0.04 | 0.29 | -0.55 | 1.56 | -2.13 | 0.29 | -0.55 |
| 2018 | -0.37 | 1.01 | 0.21 | 0.08 | -3.21 | 1.01 | 0.21 |
| 2019 | -0.35 | 0.31 | -0.43 | -1.62 | -4.57 | 0.31 | -0.43 |
| 2020 | -0.13 | -0.01 | -0.51 | 0.17 | -1.83 | -0.01 | -0.51 |
| 2021 | -0.19 | 1.58 | 1.02 | -0.14 | -2.64 | 1.58 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 8% of the gross P&L (15% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.06% against 0.84%).
- Against the market: long side 0.72% a year (Sharpe 0.72), short side 0.13% (Sharpe 0.12; positive = its names lagged the market); long share 85%. Raw: long 8.58%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.18% | -0.20 | 0.33 |
| mid | 52% | 0.43% | 0.43 | 0.34 |
| high | 70% | 0.59% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.125% | -14.9% | 2014 |
| AGIO@2013-07-24 | AGIO | 0.042% | 5.1% | 1868 |
| CLR@2007-05-15 | CLR | -0.040% | -4.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.038% | -4.6% | 545 |
| CODX@2017-07-12 | CODX | 0.036% | 4.3% | 442 |
| ADXS@2013-10-17 | ADXS | -0.035% | -4.2% | 653 |
| TNDM@2013-11-14 | TNDM | -0.035% | -4.2% | 903 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -4.2% | 1574 |
| X@2004-01-02 | X | 0.034% | 4.1% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.034% | -4.0% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00423 | 281.1% | -1.1904% | -14.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00394 | -91.8% | 0.3615% | 4.3% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00368 | 86.9% | 0.3200% | 3.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00330 | 87.3% | 0.2885% | 3.4% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00411 | 61.9% | -0.2543% | -3.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00413 | 61.6% | -0.2542% | -3.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00179 | 140.1% | -0.2504% | -3.0% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00320 | 72.7% | -0.2329% | -2.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00302 | 76.3% | 0.2303% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2084% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 30% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.76% against 0.58%).
- Against the market: long side 0.46% a year (Sharpe 0.79), short side 0.13% (Sharpe 0.21; positive = its names lagged the market); long share 78%. Raw: long 8.33%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.03% | 0.04 | 0.33 |
| mid | 48% | 0.28% | 0.41 | 0.34 |
| high | 47% | 0.27% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.036% | -6.3% | 1574 |
| HP@2004-01-02 | HP | 0.032% | 5.5% | 2517 |
| GME@2004-01-02 | GME | 0.030% | 5.1% | 2285 |
| AERI@2013-10-25 | AERI | 0.026% | 4.5% | 1723 |
| YELL@2004-01-02 | YRCW | -0.025% | -4.3% | 1386 |
| CTMX@2015-10-08 | CTMX | -0.025% | -4.3% | 946 |
| AGIO@2013-07-24 | AGIO | 0.025% | 4.2% | 1868 |
| SNTA@2007-02-06 | MDGL | -0.024% | -4.1% | 1319 |
| ZINC@2007-08-10 | ZINC | -0.023% | -4.0% | 943 |
| IIVI@2004-01-02 | IIVI | 0.023% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2380% | -4.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2341% | -4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00116 | 146.0% | -0.1692% | -2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1633% | -2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1179% | -2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00098 | 119.6% | -0.1171% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00092 | 114.4% | 0.1056% | 1.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00102 | 101.1% | 0.1031% | 1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00105 | 87.3% | 0.0914% | 1.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00111 | 81.6% | -0.0902% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.01 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **60,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
