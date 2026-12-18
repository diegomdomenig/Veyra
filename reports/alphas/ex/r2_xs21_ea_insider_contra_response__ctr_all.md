# r2_xs21_ea_insider_contra_response__ctr_all

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); every in-window buy (any R), x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3), DEC(x, 40) (does the contra condition add to the size sign?).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.89 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.79 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 27% / 31% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.68 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.73 | 0.65 |
| residual Sharpe after momentum and reversal | 0.89 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.61 |
| rank IC x 100 | 0.54 | 0.20 |
| IC t-stat | 3.46 | 1.51 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.06 |
| Sharpe, gross, best-net half-life | 0.78 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.78 | **0.89** | 0.05 | -0.09 | 0.05 |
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
| 2 | 0.05 | 0.73 | 0.11% | 1.12% | 8.9% |
| 5 | 0.24 | 0.78 | 0.47% | 0.79% | 6.3% |
| 10 | 0.33 | 0.78 | 0.62% | 0.60% | 4.8% |
| 20 | 0.32 | 0.72 | 0.57% | 0.48% | 3.8% |
| 40 | 0.30 | 0.69 | 0.50% | 0.39% | 3.1% |
| 60 | 0.32 | 0.70 | 0.51% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.47 | 0.45 | 0.45 | 0.48 | 0.40 | 0.49 | 0.49 | 0.51 | 0.47 | 0.47 | 0.48 | 0.52 | 0.58 | 0.59 | 0.59 | 0.57 | 0.53 | 0.58 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 0.89 | 0.33 | 0.98 | -0.16 | 0.89 | 0.33 |
| 2013 | 0.30 | -0.60 | -1.14 | -0.53 | -1.72 | -0.60 | -1.14 |
| 2014 | 1.19 | 0.04 | -0.44 | -0.28 | -1.24 | 0.04 | -0.44 |
| 2015 | 0.86 | 1.61 | 1.20 | 1.64 | 0.77 | 1.61 | 1.20 |
| 2016 | -0.40 | -1.26 | -1.77 | -0.79 | -1.74 | -1.26 | -1.77 |
| 2017 | 0.50 | 0.85 | 0.42 | 1.12 | 0.11 | 0.85 | 0.42 |
| 2018 | 0.21 | 0.72 | 0.19 | 0.36 | -0.70 | 0.72 | 0.19 |
| 2019 | 0.21 | 1.75 | 1.26 | 2.16 | 1.20 | 1.75 | 1.26 |
| 2020 | -0.03 | 1.85 | 1.48 | 0.94 | 0.25 | 1.85 | 1.48 |
| 2021 | 1.87 | 1.12 | 0.73 | 1.40 | 0.51 | 1.12 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.78

- Top 1% of name-days: 85% of the gross P&L (27% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.43% against 1.47%).
- Against the market: long side 0.82% a year (Sharpe 0.45), short side 0.66% (Sharpe 0.31; positive = its names lagged the market); long share 55%. Raw: long 8.69%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.46% | 1.04 | 0.32 |
| mid | 1% | 0.02% | 0.01 | 0.31 |
| high | -1% | -0.01% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.107% | 7.3% | 525 |
| AVII@2004-01-02 | SRPT | 0.087% | 5.9% | 2328 |
| MTDR@2012-02-02 | MTDR | -0.082% | -5.6% | 1992 |
| MWK@2019-06-12 | ATER | 0.081% | 5.5% | 169 |
| CWH@2016-10-07 | CWH | 0.073% | 5.0% | 1070 |
| CONN@2004-01-02 | CONN | 0.067% | 4.6% | 1970 |
| ORI@2004-01-02 | ORI | -0.067% | -4.5% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.065% | 4.4% | 695 |
| CRR@2004-01-02 | CRR | 0.065% | 4.4% | 1721 |
| GCO@2004-01-02 | GCO | 0.065% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00539 | 95.1% | 0.5126% | 3.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00650 | 62.1% | -0.4036% | -2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00396 | 87.7% | 0.3473% | 2.4% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00545 | -58.3% | 0.3174% | 2.2% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.01050 | 27.5% | -0.2886% | -2.0% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.00697 | 40.1% | 0.2796% | 1.9% |  |
| 2014-11-14 | MOV@2004-01-02 | MOV | -0.00870 | -31.8% | 0.2770% | 1.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00678 | 39.7% | -0.2693% | -1.8% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.00646 | -40.6% | -0.2625% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00177 | 146.0% | -0.2592% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 54% of the gross P&L (33% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.45% against 1.50%).
- Against the market: long side 0.99% a year (Sharpe 0.47), short side 0.52% (Sharpe 0.21; positive = its names lagged the market); long share 66%. Raw: long 8.58%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 1.45% | 0.95 | 0.32 |
| mid | 3% | 0.04% | 0.03 | 0.30 |
| high | 0% | 0.01% | 0.00 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.124% | 8.3% | 1954 |
| ARVN@2018-09-27 | ARVN | 0.108% | 7.2% | 509 |
| REXX@2007-07-25 | REXX | -0.100% | -6.7% | 827 |
| CRR@2004-01-02 | CRR | 0.095% | 6.3% | 1698 |
| BZH@2004-01-02 | BZH | 0.094% | 6.3% | 2275 |
| FOSL@2004-01-02 | FOSL | 0.090% | 6.0% | 2030 |
| CMTL@2004-01-02 | CMTL | 0.087% | 5.8% | 2478 |
| OPK@2007-06-13 | OPK | 0.087% | 5.8% | 1305 |
| KRO@2004-01-02 | KRO | -0.080% | -5.3% | 1969 |
| GMS@2016-05-26 | GMS | 0.077% | 5.1% | 1072 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.01508 | -40.6% | -0.6129% | -4.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00598 | 95.1% | 0.5684% | 3.8% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | -0.01752 | 23.1% | -0.4039% | -2.7% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01173 | -34.4% | 0.4039% | 2.7% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.00942 | 39.3% | -0.3700% | -2.5% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00626 | -58.3% | 0.3647% | 2.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00557 | 62.1% | -0.3461% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00235 | 146.0% | -0.3435% | -2.3% |  |
| 2021-01-20 | BZH@2004-01-02 | BZH | 0.02002 | 16.6% | 0.3333% | 2.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00839 | 39.7% | -0.3333% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.41 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **43,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
