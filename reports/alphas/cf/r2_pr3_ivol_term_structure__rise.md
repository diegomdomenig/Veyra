# r2_pr3_ivol_term_structure__rise

Main score, only where the 21-session residual return is positive.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.96 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.02 / -0.99 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.12 / -0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4188% / 12% / 3985% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.04 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.96 | -1.19 |
| residual Sharpe after momentum and reversal | 0.02 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.10 |
| rank IC x 100 | -0.06 | -0.11 |
| IC t-stat | -0.29 | -0.48 |
| P&L t-stat, gross, unsmoothed | -1.35 | -1.82 |
| Sharpe, gross, best-net half-life | 0.01 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.37 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.01 | **0.02** | -0.03 | 0.05 | 0.02 |
| unsmoothed (h0) | -0.96 | -0.99 | -0.03 | 0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.15 | 0.33 | 0.02 | 0.10 | 0.33 | -0.04 | -0.11 | 0.14 | -0.42 | -0.15 | -0.25 | -0.18 | -0.32 | 0.18 | 0.37 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.37 | -0.96 | -6.80% | 4.60% | 36.5% |
| 2 | -2.25 | -0.97 | -4.21% | 2.14% | 17.0% |
| 5 | -1.64 | -0.66 | -2.92% | 1.50% | 11.9% |
| 10 | -1.03 | -0.25 | -1.78% | 1.11% | 8.8% |
| 20 | -0.48 | 0.01 | -0.91% | 0.68% | 5.4% |
| 40 | -0.79 | -0.44 | -1.64% | 0.49% | 3.9% |
| 60 | -0.83 | -0.51 | -1.78% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.07 | 0.03 | -0.01 | -0.04 | -0.07 | -0.07 | 0.01 | -0.01 | 0.07 | 0.06 | 0.13 | 0.13 | 0.14 | 0.07 | 0.09 | 0.05 | -0.02 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.54 | -0.64 | -1.06 | -2.22 | -4.37 | -0.64 | -1.06 |
| 2023 | 0.42 | 0.99 | 0.37 | 0.65 | -2.14 | 0.99 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.01

- Top 1% of name-days: 4188% of the gross P&L (12% of the absolute contributions); top 10 names: 3985%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.23% against 0.02%).
- Against the market: long side 0.77% a year (Sharpe 0.58), short side -0.67% (Sharpe -0.57; positive = its names lagged the market); long share 778%. Raw: long 1.54%, short -1.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2656% | -0.46% | -0.40 | 0.34 |
| mid | 2545% | 0.44% | 0.42 | 0.33 |
| high | 211% | 0.04% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.224% | 1289.4% | 439 |
| MARA@2014-07-28 | MARA | -0.180% | -1038.8% | 441 |
| OPHT@2013-09-25 |  | 0.117% | 672.9% | 364 |
| BBIO@2019-06-27 | BBIO | 0.116% | 669.9% | 501 |
| APPY@2007-08-28 | RIOT | -0.115% | -663.2% | 421 |
| PRVB@2018-07-24 |  | 0.111% | 637.1% | 81 |
| CCXI@2012-02-08 |  | 0.106% | 612.2% | 210 |
| KOD@2018-10-04 | KOD | 0.106% | 611.3% | 21 |
| CVNA@2017-04-28 | CVNA | 0.105% | 605.9% | 436 |
| RYTM@2017-10-05 | RYTM | 0.102% | 588.0% | 394 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00213 | 135.8% | -0.2888% | -836.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00235 | 109.2% | 0.2567% | 743.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00094 | 259.7% | 0.2442% | 707.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00260 | 82.8% | 0.2153% | 623.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00069 | 268.1% | -0.1840% | -532.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00154 | 118.4% | -0.1822% | -527.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00082 | 198.9% | 0.1635% | 473.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00199 | -80.4% | 0.1598% | 462.7% | yes |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00217 | 66.3% | 0.1442% | 417.5% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00147 | 95.5% | 0.1407% | 407.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.96

- Top 1% of name-days: 81% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.89 (return a year -1.75% against -1.94%).
- Against the market: long side 0.07% a year (Sharpe 0.04), short side -1.97% (Sharpe -0.95; positive = its names lagged the market); long share -4%. Raw: long 0.86%, short -2.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | -0.93% | -0.77 | 0.32 |
| mid | 18% | -0.36% | -0.29 | 0.33 |
| high | 34% | -0.65% | -0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.193% | -9.9% | 295 |
| ACAD@2004-05-27 | ACAD | 0.153% | -7.9% | 288 |
| W@2014-10-02 | W | 0.130% | -6.7% | 241 |
| AKRO@2019-06-20 | AKRO | 0.124% | -6.4% | 70 |
| IMGN@2004-01-02 | IMGN | -0.124% | 6.4% | 149 |
| CUBI@2013-05-16 | CUBI | -0.120% | 6.2% | 210 |
| PTIE@2004-01-02 | SAVA | -0.119% | 6.1% | 226 |
| AMBA@2012-10-10 | AMBA | -0.117% | 6.0% | 212 |
| DOCU@2018-04-27 | DOCU | -0.112% | 5.8% | 194 |
| BILL@2019-12-12 | BILL | 0.112% | -5.7% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00215 | 135.8% | -0.2913% | 7.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00233 | 87.5% | -0.2043% | 5.3% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | 0.00312 | 54.0% | 0.1688% | -4.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00199 | 82.5% | -0.1645% | 4.3% |  |
| 2022-02-28 | REGI@2012-01-19 | REGI | -0.00341 | 40.4% | -0.1376% | 3.6% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00234 | -57.7% | 0.1351% | -3.5% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00194 | 63.4% | 0.1227% | -3.2% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00216 | -54.7% | -0.1180% | 3.1% |  |
| 2023-09-26 | ICPT@2004-01-02 | ICPT | 0.00148 | 79.2% | 0.1174% | -3.0% |  |
| 2022-03-02 | KPTI@2013-11-06 | KPTI | -0.00286 | -39.7% | 0.1137% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.03 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **92**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
