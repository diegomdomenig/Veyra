# r2_fc1_growth_accel_sur__comp

Mean of the centred ranks of the revenue, gross-profit and operating-income accelerations (each held 60 sessions), over those available (FC1 d).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.46 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.33 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.44 | 0.33 |
| residual Sharpe after momentum and reversal | 0.29 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.36 |
| rank IC x 100 | 0.31 | 0.35 |
| IC t-stat | 4.31 | 4.17 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.00 |
| Sharpe, gross, best-net half-life | 0.46 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.46 | **0.29** | 0.27 | -0.01 | 0.42 |
| unsmoothed (h0) | 0.44 | 0.34 | 0.13 | -0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | 0.02 | -0.02 | 0.01 | -0.10 | 0.59 | -0.03 | 0.05 | 0.20 | -0.19 | -0.19 | -0.14 | -0.06 | 0.15 | 0.44 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.44 | -0.67% | 1.02% | 8.1% |
| 2 | -0.31 | 0.37 | -0.44% | 0.72% | 5.7% |
| 5 | -0.29 | 0.28 | -0.43% | 0.61% | 4.8% |
| 10 | -0.16 | 0.32 | -0.25% | 0.52% | 4.1% |
| 20 | -0.00 | 0.42 | -0.00% | 0.47% | 3.7% |
| 40 | 0.10 | 0.46 | 0.18% | 0.42% | 3.4% |
| 60 | 0.09 | 0.42 | 0.17% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.27 | 0.28 | 0.27 | 0.29 | 0.29 | 0.30 | 0.30 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.28 | 0.30 | 0.29 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 2.12 | 1.66 | 0.75 | -0.30 | 2.12 | 1.66 |
| 2013 | 0.52 | -0.27 | -0.86 | 0.53 | -0.78 | -0.27 | -0.86 |
| 2014 | 0.26 | 1.22 | 0.67 | 0.25 | -1.01 | 1.22 | 0.67 |
| 2015 | 0.62 | 0.91 | 0.53 | 1.74 | 0.77 | 0.91 | 0.53 |
| 2016 | 0.17 | -0.49 | -0.94 | -1.17 | -2.40 | -0.49 | -0.94 |
| 2017 | 0.38 | 0.97 | 0.47 | 1.53 | 0.26 | 0.97 | 0.47 |
| 2018 | 0.37 | -0.10 | -0.60 | 0.55 | -0.59 | -0.10 | -0.60 |
| 2019 | 0.09 | -0.11 | -0.49 | 0.41 | -0.60 | -0.11 | -0.49 |
| 2020 | 0.09 | -0.45 | -0.66 | -0.31 | -0.88 | -0.45 | -0.66 |
| 2021 | 0.50 | 2.10 | 1.76 | 0.88 | 0.09 | 2.10 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.46

- Top 1% of name-days: -78% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.85% against 0.85%).
- Against the market: long side 0.87% a year (Sharpe 0.70), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 104%. Raw: long 8.74%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.16% | 0.18 | 0.31 |
| mid | 47% | 0.40% | 0.44 | 0.34 |
| high | 34% | 0.29% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -6.3% | 2285 |
| EDMC@2009-10-02 | EDMC | 0.048% | 5.6% | 125 |
| TSLA@2010-06-29 | TSLA | 0.047% | 5.6% | 2305 |
| SGMS@2004-01-02 | SGMS | -0.037% | -4.4% | 2517 |
| MU@2004-01-02 | MU | 0.036% | 4.2% | 2455 |
| CCw@2015-06-19 | CC | 0.035% | 4.2% | 1296 |
| COHR@2004-01-02 | COHR | 0.033% | 3.9% | 2307 |
| TUP@2004-01-02 | TUP | 0.032% | 3.7% | 2368 |
| W@2014-10-02 | W | -0.030% | -3.5% | 1474 |
| ENPH@2012-03-30 | ENPH | 0.029% | 3.3% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00144 | 146.0% | 0.2110% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1754% | 2.1% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00235 | 59.0% | 0.1385% | 1.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00195 | 70.5% | -0.1377% | -1.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00128 | 106.0% | 0.1353% | 1.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00147 | -85.4% | -0.1257% | -1.5% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00151 | -82.8% | -0.1248% | -1.5% | yes |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00171 | 72.9% | -0.1243% | -1.5% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00226 | -54.2% | -0.1222% | -1.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00131 | 92.5% | 0.1209% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -70% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.56% against 0.60%).
- Against the market: long side 0.81% a year (Sharpe 0.85), short side -0.21% (Sharpe -0.22; positive = its names lagged the market); long share 134%. Raw: long 8.68%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.33% | 0.47 | 0.30 |
| mid | 42% | 0.25% | 0.35 | 0.34 |
| high | 2% | 0.01% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.038% | -6.3% | 1414 |
| MRO@2004-01-02 | MRO | 0.036% | 6.0% | 2338 |
| BBBY@2004-01-02 | BBBY | -0.034% | -5.7% | 2438 |
| YELL@2004-01-02 | YRCW | -0.033% | -5.5% | 1306 |
| EDMC@2009-10-02 | EDMC | 0.033% | 5.4% | 125 |
| CWEI@2004-01-02 |  | 0.030% | 5.1% | 1029 |
| BE@2018-07-25 | BE | -0.029% | -4.8% | 483 |
| GME@2004-01-02 | GME | -0.029% | -4.8% | 2150 |
| W@2014-10-02 | W | -0.028% | -4.6% | 1366 |
| RDUS@2014-06-06 | RDUS | 0.027% | 4.5% | 1517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00117 | 171.6% | 0.2006% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00087 | 193.5% | 0.1675% | 2.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00157 | 91.1% | -0.1434% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1186% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00119 | 98.0% | 0.1164% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00079 | 146.0% | 0.1151% | 1.9% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00204 | 55.5% | 0.1130% | 1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00108 | 103.9% | 0.1124% | 1.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00118 | 95.1% | -0.1120% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00134 | 83.0% | -0.1113% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.31 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **56,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
