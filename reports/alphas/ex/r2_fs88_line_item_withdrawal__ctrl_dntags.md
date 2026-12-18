# r2_fs88_line_item_withdrawal__ctrl_dntags

Control (FS89's idea): change in log distinct XBRL tags against the same-form filing a year earlier, whole universe (more detail long).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.19** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.31 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.17 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 12% / 20% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.19 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.20 |
| residual Sharpe after momentum and reversal | -0.31 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.09 |
| rank IC x 100 | -0.10 | -0.21 |
| IC t-stat | -1.80 | -2.85 |
| P&L t-stat, gross, unsmoothed | -1.10 | -0.57 |
| Sharpe, gross, best-net half-life | -0.19 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.19 | **-0.31** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | -0.37 | -0.51 | 0.03 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | 0.17 | -0.03 | -0.02 | 0.19 | 0.10 | -0.11 | 0.20 | -0.10 | -0.07 | -0.10 | -0.12 | -0.06 | 0.17 | 0.11 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.37 | -1.14% | 0.48% | 3.8% |
| 2 | -0.94 | -0.36 | -1.05% | 0.40% | 3.2% |
| 5 | -0.91 | -0.36 | -1.03% | 0.37% | 2.9% |
| 10 | -0.85 | -0.33 | -0.98% | 0.35% | 2.7% |
| 20 | -0.76 | -0.27 | -0.88% | 0.32% | 2.6% |
| 40 | -0.69 | -0.23 | -0.82% | 0.30% | 2.4% |
| 60 | -0.64 | -0.19 | -0.78% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.08 | -0.08 | -0.08 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.28 | 0.87 | 0.60 | -0.07 | 1.28 | 0.87 |
| 2013 | 0.01 | -0.20 | -0.74 | -0.17 | -0.92 | -0.20 | -0.74 |
| 2014 | -0.15 | -0.09 | -0.63 | -0.43 | -1.22 | -0.09 | -0.63 |
| 2015 | -0.03 | 0.00 | -0.54 | -0.81 | -1.55 | 0.00 | -0.54 |
| 2016 | -0.13 | 0.68 | 0.14 | 1.28 | 0.52 | 0.68 | 0.14 |
| 2017 | -0.10 | -0.58 | -1.13 | -0.79 | -1.51 | -0.58 | -1.13 |
| 2018 | -0.15 | -0.28 | -0.82 | -1.09 | -1.87 | -0.28 | -0.82 |
| 2019 | -0.17 | 0.95 | 0.49 | 0.02 | -0.67 | 0.95 | 0.49 |
| 2020 | -0.14 | -1.61 | -1.98 | -1.25 | -1.79 | -1.61 | -1.98 |
| 2021 | -0.22 | -1.10 | -1.44 | -0.68 | -1.18 | -1.10 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.19

- Top 1% of name-days: -16% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.19% against -0.23%).
- Against the market: long side 0.09% a year (Sharpe 0.10), short side -0.32% (Sharpe -0.43; positive = its names lagged the market); long share -39%. Raw: long 7.95%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | -0.21% | -0.24 | 0.33 |
| mid | 83% | -0.19% | -0.23 | 0.33 |
| high | -71% | 0.17% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | -0.050% | 21.3% | 2331 |
| APPY@2007-08-28 | RIOT | -0.046% | 19.4% | 439 |
| EDMC@2009-10-02 | EDMC | 0.039% | -16.5% | 147 |
| ALNY@2004-05-28 | ALNY | -0.038% | 16.1% | 2517 |
| IMMU@2004-01-02 |  | -0.037% | 15.9% | 926 |
| AXSM@2015-11-19 | AXSM | -0.034% | 14.4% | 695 |
| ABMD@2004-01-02 | ABMD | 0.031% | -13.3% | 2366 |
| TGTX@2013-05-30 | TGTX | 0.030% | -12.7% | 1579 |
| MRNA@2018-12-07 | MRNA | 0.029% | -12.4% | 465 |
| RCPT@2013-05-09 |  | 0.029% | -12.3% | 329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.00357 | 53.0% | -0.1891% | 8.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1818% | -7.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1456% | 6.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00150 | 95.9% | -0.1440% | 6.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00133 | 108.0% | 0.1437% | -6.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00181 | -74.4% | 0.1349% | -5.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00208 | 61.9% | -0.1285% | 5.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1191% | -5.1% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00147 | -78.8% | 0.1155% | -4.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00118 | 92.8% | -0.1098% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.38% against -0.41%).
- Against the market: long side -0.06% a year (Sharpe -0.08), short side -0.34% (Sharpe -0.49; positive = its names lagged the market); long share 16%. Raw: long 7.80%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | -0.35% | -0.44 | 0.32 |
| mid | 93% | -0.38% | -0.45 | 0.33 |
| high | -78% | 0.32% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.041% | 10.1% | 439 |
| EDMC@2009-10-02 | EDMC | 0.036% | -8.8% | 147 |
| MTDR@2012-02-02 | MTDR | -0.034% | 8.3% | 1992 |
| UNFI@2004-01-02 | UNFI | -0.032% | 7.8% | 2517 |
| LPI@2011-12-15 | LPI | 0.032% | -7.7% | 1509 |
| ALNY@2004-05-28 | ALNY | -0.031% | 7.5% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.029% | 7.2% | 695 |
| ABMD@2004-01-02 | ABMD | 0.028% | -6.9% | 2366 |
| SPWRA@2008-09-30 | SPWR | -0.028% | 6.8% | 2331 |
| NLNK@2011-11-11 | NLNK | -0.028% | 6.7% | 1049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1516% | 3.7% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.00278 | 53.0% | -0.1476% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1461% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1458% | -3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1420% | 3.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00131 | 87.0% | -0.1139% | 2.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00104 | 108.0% | 0.1124% | -2.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00137 | 76.2% | 0.1046% | -2.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00100 | 101.1% | 0.1015% | -2.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00136 | -74.4% | 0.1011% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.23 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **51,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
