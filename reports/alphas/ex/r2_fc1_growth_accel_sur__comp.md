# r2_fc1_growth_accel_sur__comp

Mean of the centred ranks of the revenue, gross-profit and operating-income accelerations (each held 60 sessions), over those available (FC1 d).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.24 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.43 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 4.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.31 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.39 | 0.28 |
| residual Sharpe after momentum and reversal | 0.24 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.34 |
| rank IC x 100 | 0.30 | 0.34 |
| IC t-stat | 4.09 | 4.01 |
| P&L t-stat, gross, unsmoothed | 1.21 | 0.87 |
| Sharpe, gross, best-net half-life | 0.42 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.42 | **0.24** | 0.27 | -0.00 | 0.42 |
| unsmoothed (h0) | 0.39 | 0.28 | 0.13 | -0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | 0.02 | -0.02 | 0.01 | -0.10 | 0.59 | -0.04 | 0.05 | 0.20 | -0.19 | -0.19 | -0.14 | -0.05 | 0.15 | 0.44 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.39 | -0.74% | 1.02% | 8.1% |
| 2 | -0.36 | 0.33 | -0.50% | 0.72% | 5.7% |
| 5 | -0.32 | 0.25 | -0.48% | 0.61% | 4.8% |
| 10 | -0.20 | 0.28 | -0.31% | 0.52% | 4.1% |
| 20 | -0.04 | 0.38 | -0.07% | 0.47% | 3.7% |
| 40 | 0.06 | 0.42 | 0.11% | 0.42% | 3.4% |
| 60 | 0.05 | 0.38 | 0.09% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.27 | 0.26 | 0.26 | 0.26 | 0.28 | 0.27 | 0.28 | 0.28 | 0.28 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.29 | 0.28 | 0.29 | 0.28 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.20 | 1.74 | 0.64 | -0.41 | 2.20 | 1.74 |
| 2013 | 0.49 | -0.48 | -1.08 | 0.31 | -0.99 | -0.48 | -1.08 |
| 2014 | 0.24 | 0.94 | 0.40 | 0.12 | -1.14 | 0.94 | 0.40 |
| 2015 | 0.63 | 0.95 | 0.58 | 1.69 | 0.72 | 0.95 | 0.58 |
| 2016 | 0.17 | -0.53 | -0.98 | -1.22 | -2.44 | -0.53 | -0.98 |
| 2017 | 0.40 | 1.26 | 0.76 | 1.68 | 0.41 | 1.26 | 0.76 |
| 2018 | 0.38 | -0.23 | -0.73 | 0.59 | -0.56 | -0.23 | -0.73 |
| 2019 | 0.05 | -0.32 | -0.71 | 0.18 | -0.84 | -0.32 | -0.71 |
| 2020 | 0.07 | -0.49 | -0.70 | -0.30 | -0.87 | -0.49 | -0.70 |
| 2021 | 0.48 | 2.18 | 1.84 | 0.85 | 0.05 | 2.18 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.42

- Top 1% of name-days: -94% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.78% against 0.79%).
- Against the market: long side 0.77% a year (Sharpe 0.62), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.64%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.14% | 0.15 | 0.31 |
| mid | 50% | 0.39% | 0.43 | 0.34 |
| high | 33% | 0.26% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -7.0% | 2285 |
| EDMC@2009-10-02 | EDMC | 0.048% | 6.1% | 125 |
| TSLA@2010-06-29 | TSLA | 0.038% | 4.9% | 2374 |
| SGMS@2004-01-02 | SGMS | -0.037% | -4.7% | 2517 |
| MU@2004-01-02 | MU | 0.036% | 4.6% | 2455 |
| TLRY@2018-07-19 | TLRY | -0.036% | -4.5% | 556 |
| COHR@2004-01-02 | COHR | 0.034% | 4.3% | 2307 |
| TUP@2004-01-02 | TUP | 0.032% | 4.0% | 2368 |
| W@2014-10-02 | W | -0.030% | -3.9% | 1474 |
| ENPH@2012-03-30 | ENPH | 0.028% | 3.6% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00144 | 146.0% | 0.2102% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1717% | 2.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00201 | 70.5% | -0.1420% | -1.8% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00234 | 59.0% | 0.1378% | 1.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00127 | 106.0% | 0.1348% | 1.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00150 | -85.4% | -0.1276% | -1.6% | yes |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00170 | 72.9% | -0.1240% | -1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00149 | -82.8% | -0.1236% | -1.6% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00131 | 92.5% | 0.1214% | 1.5% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00223 | -54.2% | -0.1207% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -90% of the gross P&L (11% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.49% against 0.53%).
- Against the market: long side 0.75% a year (Sharpe 0.79), short side -0.22% (Sharpe -0.24; positive = its names lagged the market); long share 143%. Raw: long 8.62%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.31% | 0.43 | 0.31 |
| mid | 47% | 0.25% | 0.34 | 0.34 |
| high | -5% | -0.03% | -0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.038% | -7.2% | 1414 |
| MRO@2004-01-02 | MRO | 0.035% | 6.7% | 2338 |
| BBBY@2004-01-02 | BBBY | -0.034% | -6.5% | 2438 |
| YELL@2004-01-02 | YRCW | -0.033% | -6.3% | 1306 |
| EDMC@2009-10-02 | EDMC | 0.032% | 6.1% | 125 |
| CWEI@2004-01-02 |  | 0.030% | 5.8% | 1029 |
| BE@2018-07-25 | BE | -0.030% | -5.6% | 500 |
| GME@2004-01-02 | GME | -0.029% | -5.5% | 2150 |
| W@2014-10-02 | W | -0.028% | -5.3% | 1366 |
| ARVN@2018-09-27 | ARVN | -0.028% | -5.3% | 457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00116 | 171.6% | 0.1999% | 3.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1672% | 3.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00156 | 91.1% | -0.1424% | -2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1185% | -2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00118 | 98.0% | 0.1160% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00079 | 146.0% | 0.1153% | 2.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1142% | -2.2% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00204 | 55.5% | 0.1130% | 2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00107 | 103.9% | 0.1115% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00134 | 83.0% | -0.1114% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.31 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **10,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
