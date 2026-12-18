# r2_xs21_ea_insider_contra_response__ctr1_allin

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); every in-window buy (any R), x = ln((1 + bps) / 2), DEC(x, 40) (the size sign in the window, no contra condition).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.90 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.80 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 27% / 31% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.68 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.73 | 0.65 |
| residual Sharpe after momentum and reversal | 0.90 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.61 |
| rank IC x 100 | 0.54 | 0.20 |
| IC t-stat | 3.46 | 1.57 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.07 |
| Sharpe, gross, best-net half-life | 0.79 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.26 |
| best-net half-life | 10 | 10 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.79 | **0.90** | 0.05 | -0.09 | 0.05 |
| unsmoothed (h0) | 0.73 | 0.81 | 0.05 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.08 | 0.04 | -0.06 | -0.05 | 0.12 | 0.16 | 0.08 | 0.01 | -0.09 | -0.08 | -0.15 | -0.09 | 0.11 | 0.07 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.73 | -0.44% | 1.69% | 13.4% |
| 2 | 0.06 | 0.73 | 0.11% | 1.12% | 8.9% |
| 5 | 0.24 | 0.78 | 0.47% | 0.79% | 6.3% |
| 10 | 0.33 | 0.79 | 0.63% | 0.60% | 4.8% |
| 20 | 0.32 | 0.73 | 0.57% | 0.48% | 3.8% |
| 40 | 0.31 | 0.69 | 0.50% | 0.39% | 3.1% |
| 60 | 0.33 | 0.70 | 0.51% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.47 | 0.45 | 0.45 | 0.48 | 0.40 | 0.49 | 0.49 | 0.51 | 0.47 | 0.47 | 0.48 | 0.53 | 0.58 | 0.59 | 0.59 | 0.58 | 0.54 | 0.58 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 0.89 | 0.33 | 0.98 | -0.16 | 0.89 | 0.33 |
| 2013 | 0.30 | -0.59 | -1.13 | -0.54 | -1.72 | -0.59 | -1.13 |
| 2014 | 1.20 | 0.04 | -0.44 | -0.28 | -1.24 | 0.04 | -0.44 |
| 2015 | 0.86 | 1.61 | 1.19 | 1.64 | 0.77 | 1.61 | 1.19 |
| 2016 | -0.40 | -1.24 | -1.76 | -0.77 | -1.72 | -1.24 | -1.76 |
| 2017 | 0.49 | 0.86 | 0.43 | 1.12 | 0.11 | 0.86 | 0.43 |
| 2018 | 0.21 | 0.73 | 0.20 | 0.36 | -0.70 | 0.73 | 0.20 |
| 2019 | 0.22 | 1.74 | 1.24 | 2.16 | 1.20 | 1.74 | 1.24 |
| 2020 | -0.03 | 1.86 | 1.49 | 0.94 | 0.25 | 1.86 | 1.49 |
| 2021 | 1.88 | 1.13 | 0.73 | 1.42 | 0.52 | 1.13 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.79

- Top 1% of name-days: 84% of the gross P&L (27% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.44% against 1.48%).
- Against the market: long side 0.82% a year (Sharpe 0.45), short side 0.67% (Sharpe 0.31; positive = its names lagged the market); long share 55%. Raw: long 8.69%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.46% | 1.04 | 0.32 |
| mid | 2% | 0.03% | 0.02 | 0.31 |
| high | -1% | -0.01% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.107% | 7.3% | 525 |
| AVII@2004-01-02 | SRPT | 0.086% | 5.8% | 2328 |
| MTDR@2012-02-02 | MTDR | -0.082% | -5.6% | 1992 |
| MWK@2019-06-12 | ATER | 0.081% | 5.5% | 169 |
| CWH@2016-10-07 | CWH | 0.074% | 5.0% | 1070 |
| CONN@2004-01-02 | CONN | 0.067% | 4.6% | 1970 |
| ORI@2004-01-02 | ORI | -0.067% | -4.6% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.065% | 4.4% | 695 |
| HIBB@2004-01-02 | HIBB | 0.064% | 4.4% | 2517 |
| GCO@2004-01-02 | GCO | 0.064% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00540 | 95.1% | 0.5130% | 3.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00645 | 62.1% | -0.4004% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00395 | 87.7% | 0.3468% | 2.4% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00552 | -58.3% | 0.3217% | 2.2% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.01050 | 27.5% | -0.2886% | -2.0% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.00693 | 40.1% | 0.2780% | 1.9% |  |
| 2014-11-14 | MOV@2004-01-02 | MOV | -0.00868 | -31.8% | 0.2762% | 1.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00670 | 39.7% | -0.2662% | -1.8% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.00645 | -40.6% | -0.2624% | -1.8% |  |
| 2021-08-06 | ACXM@2004-01-02 | RAMP | -0.01156 | 22.3% | -0.2573% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 53% of the gross P&L (33% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.45% against 1.50%).
- Against the market: long side 0.99% a year (Sharpe 0.47), short side 0.52% (Sharpe 0.21; positive = its names lagged the market); long share 66%. Raw: long 8.58%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 1.45% | 0.95 | 0.32 |
| mid | 3% | 0.04% | 0.03 | 0.30 |
| high | 0% | 0.01% | 0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.124% | 8.3% | 1954 |
| ARVN@2018-09-27 | ARVN | 0.108% | 7.2% | 509 |
| REXX@2007-07-25 | REXX | -0.100% | -6.7% | 827 |
| CRR@2004-01-02 | CRR | 0.094% | 6.3% | 1698 |
| BZH@2004-01-02 | BZH | 0.094% | 6.3% | 2275 |
| FOSL@2004-01-02 | FOSL | 0.090% | 6.0% | 2030 |
| OPK@2007-06-13 | OPK | 0.088% | 5.8% | 1305 |
| CMTL@2004-01-02 | CMTL | 0.087% | 5.8% | 2478 |
| KRO@2004-01-02 | KRO | -0.080% | -5.3% | 1969 |
| GMS@2016-05-26 | GMS | 0.077% | 5.1% | 1072 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.01506 | -40.6% | -0.6123% | -4.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00599 | 95.1% | 0.5695% | 3.8% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01179 | -34.4% | 0.4059% | 2.7% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | -0.01755 | 23.1% | -0.4047% | -2.7% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.00942 | 39.3% | -0.3700% | -2.5% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00630 | -58.3% | 0.3671% | 2.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00552 | 62.1% | -0.3429% | -2.3% |  |
| 2021-01-20 | BZH@2004-01-02 | BZH | 0.02001 | 16.6% | 0.3332% | 2.2% |  |
| 2020-10-29 | HOME@2016-08-04 | HOME | 0.01488 | -22.3% | -0.3323% | -2.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00834 | 39.7% | -0.3315% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.41 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **44,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
