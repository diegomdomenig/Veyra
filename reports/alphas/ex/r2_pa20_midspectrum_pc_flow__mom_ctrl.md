# r2_pa20_midspectrum_pc_flow__mom_ctrl

Control: 12-1 momentum (sum of log returns t-252 .. t-22 over the 252-session sd), bars to t-1.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.12 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 12% / 18% |
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 4.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.16 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.15 |
| residual Sharpe after momentum and reversal | -0.12 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.18 |
| rank IC x 100 | 0.92 | 1.13 |
| IC t-stat | 4.41 | 4.21 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.47 |
| Sharpe, gross, best-net half-life | 0.34 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **-0.12** | 0.96 | -0.01 | 0.99 |
| unsmoothed (h0) | 0.35 | -0.20 | 0.96 | -0.00 | 0.99 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.19 | 0.01 | -0.04 | 0.00 | 0.91 | -0.03 | 0.45 | 0.13 | -0.37 | -0.39 | -0.28 | -0.31 | 0.32 | 0.89 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.35 | 0.08% | 1.20% | 9.5% |
| 2 | 0.16 | 0.36 | 0.71% | 0.59% | 4.7% |
| 5 | 0.19 | 0.35 | 0.84% | 0.44% | 3.5% |
| 10 | 0.19 | 0.34 | 0.84% | 0.37% | 3.0% |
| 20 | 0.19 | 0.32 | 0.80% | 0.33% | 2.6% |
| 40 | 0.19 | 0.32 | 0.80% | 0.31% | 2.4% |
| 60 | 0.21 | 0.34 | 0.88% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.90 | 0.90 | 0.90 | 0.90 | 0.90 | 0.90 | 0.90 | 0.89 | 0.88 | 0.88 | 0.87 | 0.86 | 0.85 | 0.84 | 0.85 | 0.84 | 0.84 | 0.83 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 0.41 | 0.13 | 0.41 | -0.08 | 0.42 | 0.24 |
| 2013 | 0.74 | 0.68 | 0.36 | 0.69 | 0.12 | 0.70 | 0.48 |
| 2014 | 0.63 | 0.44 | 0.10 | 0.58 | -0.00 | 0.05 | -0.18 |
| 2015 | 2.33 | 1.64 | 1.47 | 1.61 | 1.32 | 1.60 | 1.48 |
| 2016 | -0.16 | -1.20 | -1.44 | -1.20 | -1.60 | -1.40 | -1.53 |
| 2017 | 1.11 | 0.86 | 0.61 | 0.95 | 0.51 | 1.09 | 0.92 |
| 2018 | 1.12 | 0.73 | 0.50 | 0.81 | 0.44 | 0.32 | 0.17 |
| 2019 | 0.17 | -0.51 | -0.69 | -0.51 | -0.84 | -0.34 | -0.46 |
| 2020 | 1.14 | 0.12 | 0.00 | 0.02 | -0.16 | 0.42 | 0.33 |
| 2021 | 1.39 | 0.95 | 0.75 | 0.92 | 0.56 | 0.83 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: -57% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.53% against 1.55%).
- Against the market: long side 1.17% a year (Sharpe 0.48), short side 0.38% (Sharpe 0.19; positive = its names lagged the market); long share 75%. Raw: long 9.04%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.33 |
| mid | 69% | 1.07% | 0.59 | 0.34 |
| high | 32% | 0.50% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.048% | 3.1% | 695 |
| ARIA@2004-01-02 |  | 0.037% | 2.4% | 1257 |
| TGTX@2013-05-30 | TGTX | 0.036% | 2.3% | 1579 |
| GPAC@2015-10-29 | PRPL | 0.035% | 2.3% | 442 |
| CCw@2015-06-19 | CC | 0.033% | 2.1% | 1385 |
| ENPH@2012-03-30 | ENPH | 0.033% | 2.1% | 989 |
| SHOP@2015-05-21 | SHOP | 0.031% | 2.0% | 1407 |
| IMMU@2004-01-02 |  | 0.031% | 2.0% | 926 |
| FLGT@2016-09-29 | FLGT | 0.031% | 2.0% | 442 |
| PLT@2004-01-02 | POLY | -0.031% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00182 | 140.1% | 0.2548% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2145% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00128 | 145.0% | 0.1860% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00138 | 130.0% | -0.1799% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1752% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1457% | -0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00162 | 87.3% | 0.1411% | 0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00136 | 103.9% | 0.1410% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00197 | 70.5% | 0.1390% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00132 | 98.0% | 0.1294% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.52% against 1.54%).
- Against the market: long side 1.17% a year (Sharpe 0.48), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share 76%. Raw: long 9.03%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.06% | -0.05 | 0.33 |
| mid | 73% | 1.11% | 0.62 | 0.34 |
| high | 32% | 0.49% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.047% | 3.1% | 695 |
| ARIA@2004-01-02 |  | 0.035% | 2.3% | 1257 |
| GPAC@2015-10-29 | PRPL | 0.035% | 2.3% | 442 |
| CCw@2015-06-19 | CC | 0.035% | 2.3% | 1385 |
| TGTX@2013-05-30 | TGTX | 0.033% | 2.2% | 1579 |
| ENPH@2012-03-30 | ENPH | 0.032% | 2.1% | 989 |
| IMMU@2004-01-02 |  | 0.031% | 2.0% | 926 |
| SHOP@2015-05-21 | SHOP | 0.031% | 2.0% | 1407 |
| TROX@2012-06-18 | TROX | 0.031% | 2.0% | 1658 |
| AEGR@2010-10-22 | AEGR | 0.031% | 2.0% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00179 | 140.1% | 0.2514% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2241% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00143 | 130.0% | -0.1857% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1844% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1722% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1504% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00131 | 103.9% | 0.1360% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00155 | 87.3% | 0.1357% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00192 | 70.5% | 0.1352% | 0.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00177 | 69.6% | 0.1230% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.94 | 1.26 |

## Trials

Trials in this window, every evaluation counted: **38,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
