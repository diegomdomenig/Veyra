# r2_fs88_line_item_withdrawal__ctrl_mom

Control: 12-1 month momentum (log return over sessions t-252..t-22).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.27 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.37 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.11 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.11 |
| residual Sharpe after momentum and reversal | 0.27 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.11 |
| rank IC x 100 | 0.92 | 0.94 |
| IC t-stat | 4.45 | 3.60 |
| P&L t-stat, gross, unsmoothed | 1.28 | 0.37 |
| Sharpe, gross, best-net half-life | 0.38 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.01 |
| best-net half-life | 10 | 60 |
| style R² | 0.93 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.39 | **0.27** | 1.00 | -0.01 | 1.00 |
| unsmoothed (h0) | 0.38 | 0.19 | 1.00 | -0.00 | 1.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.17 | 0.00 | -0.04 | -0.01 | 0.94 | -0.00 | 0.35 | 0.18 | -0.34 | -0.36 | -0.27 | -0.28 | 0.28 | 0.93 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.38 | 0.30% | 1.18% | 9.3% |
| 2 | 0.20 | 0.38 | 0.89% | 0.59% | 4.7% |
| 5 | 0.23 | 0.39 | 1.05% | 0.45% | 3.6% |
| 10 | 0.24 | 0.38 | 1.08% | 0.39% | 3.1% |
| 20 | 0.23 | 0.36 | 1.03% | 0.34% | 2.7% |
| 40 | 0.22 | 0.35 | 0.98% | 0.32% | 2.5% |
| 60 | 0.23 | 0.36 | 1.02% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.89 | 0.87 | 0.88 | 0.87 | 0.89 | 0.89 | 0.89 | 0.88 | 0.86 | 0.87 | 0.87 | 0.86 | 0.84 | 0.83 | 0.83 | 0.83 | 0.83 | 0.83 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 0.52 | 0.30 | 0.52 | 0.06 | 0.52 | 0.32 |
| 2013 | 0.76 | 0.91 | 0.66 | 0.88 | 0.36 | 0.94 | 0.71 |
| 2014 | 0.59 | 0.42 | 0.16 | 0.67 | 0.13 | 0.31 | 0.07 |
| 2015 | 2.28 | 1.49 | 1.36 | 1.50 | 1.23 | 1.45 | 1.33 |
| 2016 | -0.05 | -1.14 | -1.33 | -1.13 | -1.52 | -1.19 | -1.35 |
| 2017 | 1.10 | 0.70 | 0.50 | 0.85 | 0.43 | 0.72 | 0.54 |
| 2018 | 1.30 | 0.71 | 0.53 | 1.00 | 0.65 | 0.61 | 0.44 |
| 2019 | 0.28 | -0.40 | -0.55 | -0.43 | -0.73 | -0.40 | -0.53 |
| 2020 | 1.03 | 0.19 | 0.09 | 0.04 | -0.14 | 0.23 | 0.14 |
| 2021 | 1.06 | 1.01 | 0.85 | 0.82 | 0.47 | 1.06 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.39

- Top 1% of name-days: -43% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.67% against 1.75%).
- Against the market: long side 1.24% a year (Sharpe 0.46), short side 0.53% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 9.09%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.03 | 0.35 |
| mid | 66% | 1.16% | 0.60 | 0.35 |
| high | 36% | 0.64% | 0.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.050% | 2.9% | 1579 |
| AXSM@2015-11-19 | AXSM | 0.047% | 2.7% | 695 |
| ARIA@2004-01-02 |  | 0.041% | 2.3% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.039% | 2.2% | 442 |
| GPAC@2015-10-29 | PRPL | 0.038% | 2.2% | 442 |
| ENPH@2012-03-30 | ENPH | 0.037% | 2.1% | 989 |
| PENN@2004-01-02 | PENN | 0.037% | 2.1% | 2517 |
| AAVL@2014-07-31 | ADVM | 0.035% | 2.0% | 650 |
| SHOP@2015-05-21 | SHOP | 0.035% | 2.0% | 1407 |
| TROX@2012-06-18 | TROX | 0.034% | 1.9% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00131 | 199.7% | 0.2607% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00185 | 140.1% | 0.2586% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 230.9% | -0.2060% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2045% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00069 | 281.1% | 0.1926% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00138 | 130.0% | -0.1794% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00158 | 103.9% | 0.1636% | 0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00238 | 68.6% | 0.1633% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1614% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00153 | 98.0% | 0.1495% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -48% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.70% against 1.73%).
- Against the market: long side 1.23% a year (Sharpe 0.45), short side 0.52% (Sharpe 0.23; positive = its names lagged the market); long share 71%. Raw: long 9.09%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.11% | -0.07 | 0.35 |
| mid | 70% | 1.21% | 0.62 | 0.35 |
| high | 37% | 0.63% | 0.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.045% | 2.6% | 1579 |
| AXSM@2015-11-19 | AXSM | 0.044% | 2.6% | 695 |
| ARIA@2004-01-02 |  | 0.041% | 2.4% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.038% | 2.2% | 442 |
| GPAC@2015-10-29 | PRPL | 0.038% | 2.2% | 442 |
| ENPH@2012-03-30 | ENPH | 0.037% | 2.2% | 989 |
| CCw@2015-06-19 | CC | 0.035% | 2.0% | 1385 |
| TROX@2012-06-18 | TROX | 0.034% | 2.0% | 1658 |
| IMMU@2004-01-02 |  | 0.034% | 2.0% | 926 |
| AAVL@2014-07-31 | ADVM | 0.034% | 2.0% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3118% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00129 | 199.7% | 0.2576% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00177 | 140.1% | 0.2477% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2181% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00072 | 281.1% | 0.2020% | 1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00283 | 68.6% | 0.1939% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00149 | 130.0% | -0.1937% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1622% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00152 | 103.9% | 0.1575% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1573% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.93 | 1.23 |

## Trials

Trials in this window, every evaluation counted: **51,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
