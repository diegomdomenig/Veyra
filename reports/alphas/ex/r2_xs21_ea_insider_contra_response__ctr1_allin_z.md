# r2_xs21_ea_insider_contra_response__ctr1_allin_z

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1_allin (every in-window buy), z-scored.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.97 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.90 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 29% / 37% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.77 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.77 |
| residual Sharpe after momentum and reversal | 0.97 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.71 |
| rank IC x 100 | 0.57 | 0.15 |
| IC t-stat | 3.41 | 1.17 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.48 |
| Sharpe, gross, best-net half-life | 0.87 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.42 |
| best-net half-life | 60 | 20 |
| style R² | 0.09 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.88 | **0.97** | 0.05 | -0.08 | 0.04 |
| unsmoothed (h0) | 0.87 | 0.94 | 0.05 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | 0.14 | -0.03 | -0.03 | 0.03 | 0.17 | 0.11 | 0.11 | -0.03 | -0.13 | -0.14 | -0.22 | -0.13 | 0.12 | 0.09 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.87 | 0.15% | 1.59% | 12.6% |
| 2 | 0.21 | 0.81 | 0.47% | 1.11% | 8.8% |
| 5 | 0.30 | 0.79 | 0.64% | 0.83% | 6.6% |
| 10 | 0.43 | 0.85 | 0.89% | 0.64% | 5.1% |
| 20 | 0.51 | 0.88 | 1.01% | 0.50% | 3.9% |
| 40 | 0.52 | 0.87 | 0.96% | 0.39% | 3.1% |
| 60 | 0.53 | 0.87 | 0.94% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.60 | 0.56 | 0.57 | 0.65 | 0.57 | 0.58 | 0.59 | 0.59 | 0.57 | 0.56 | 0.54 | 0.58 | 0.60 | 0.62 | 0.63 | 0.63 | 0.62 | 0.64 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 0.49 | 0.02 | 0.75 | -0.23 | 0.46 | 0.00 |
| 2013 | 0.31 | 0.66 | 0.22 | 0.22 | -0.82 | 0.74 | 0.37 |
| 2014 | 1.24 | -0.43 | -0.84 | -0.38 | -1.21 | -0.31 | -0.74 |
| 2015 | 0.86 | 1.31 | 0.97 | 1.42 | 0.65 | 0.64 | 0.32 |
| 2016 | -0.58 | -0.36 | -0.75 | -0.69 | -1.40 | 0.45 | 0.08 |
| 2017 | 0.42 | 1.18 | 0.85 | 1.83 | 1.03 | 1.10 | 0.79 |
| 2018 | 0.45 | 0.21 | -0.21 | 0.11 | -0.82 | 0.06 | -0.29 |
| 2019 | 0.20 | 2.28 | 1.88 | 2.44 | 1.66 | 2.33 | 1.99 |
| 2020 | -0.05 | 1.97 | 1.64 | 1.15 | 0.53 | 1.76 | 1.47 |
| 2021 | 2.03 | 0.87 | 0.52 | 1.76 | 0.93 | 0.80 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.88

- Top 1% of name-days: 137% of the gross P&L (29% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.73% against 1.75%).
- Against the market: long side 1.20% a year (Sharpe 0.63), short side 0.55% (Sharpe 0.27; positive = its names lagged the market); long share 69%. Raw: long 9.08%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.63% | 1.06 | 0.32 |
| mid | -4% | -0.07% | -0.05 | 0.29 |
| high | 11% | 0.20% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.133% | 7.6% | 336 |
| CWH@2016-10-07 | CWH | 0.124% | 7.1% | 1070 |
| UPWK@2018-10-03 | UPWK | 0.118% | 6.7% | 568 |
| MTDR@2012-02-02 | MTDR | -0.113% | -6.5% | 1992 |
| AVII@2004-01-02 | SRPT | 0.112% | 6.4% | 2328 |
| ARVN@2018-09-27 | ARVN | 0.104% | 5.9% | 525 |
| REXX@2007-07-25 | REXX | -0.097% | -5.6% | 839 |
| TROX@2012-06-18 | TROX | 0.095% | 5.4% | 1658 |
| HIBB@2004-01-02 | HIBB | 0.093% | 5.3% | 2517 |
| OMI@2004-01-02 | OMI | 0.085% | 4.9% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00676 | 87.7% | 0.5932% | 3.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00470 | 95.1% | 0.4464% | 2.6% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00971 | -42.0% | -0.4081% | -2.3% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00634 | -58.3% | 0.3694% | 2.1% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00915 | -39.2% | 0.3587% | 2.1% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00775 | 45.9% | 0.3557% | 2.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00571 | 62.1% | -0.3545% | -2.0% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00744 | 47.3% | 0.3519% | 2.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00415 | 81.4% | 0.3377% | 1.9% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.00820 | -40.6% | -0.3334% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 88% of the gross P&L (37% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.90% against 1.98%).
- Against the market: long side 1.34% a year (Sharpe 0.56), short side 0.65% (Sharpe 0.26; positive = its names lagged the market); long share 67%. Raw: long 8.93%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.83% | 1.04 | 0.31 |
| mid | 11% | 0.21% | 0.12 | 0.29 |
| high | -3% | -0.05% | -0.04 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.166% | -8.4% | 827 |
| OPK@2007-06-13 | OPK | 0.139% | 7.0% | 1305 |
| ARVN@2018-09-27 | ARVN | 0.127% | 6.4% | 509 |
| CONN@2004-01-02 | CONN | 0.119% | 6.0% | 1954 |
| GMS@2016-05-26 | GMS | 0.118% | 6.0% | 1072 |
| BZH@2004-01-02 | BZH | 0.108% | 5.4% | 2275 |
| CRR@2004-01-02 | CRR | 0.102% | 5.1% | 1698 |
| ASPS@2009-08-10 | ASPS | 0.097% | 4.9% | 2200 |
| AXK@2004-01-02 | AXDX | 0.096% | 4.9% | 1284 |
| FOSL@2004-01-02 | FOSL | 0.091% | 4.6% | 2030 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00672 | 95.1% | 0.6390% | 3.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00854 | 67.6% | 0.5775% | 2.9% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01170 | -44.1% | -0.5160% | -2.6% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01190 | -42.0% | -0.5002% | -2.5% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00817 | -58.3% | 0.4761% | 2.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01363 | -34.4% | 0.4693% | 2.4% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01116 | 39.3% | -0.4385% | -2.2% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01202 | 35.7% | 0.4286% | 2.2% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01097 | -37.1% | -0.4072% | -2.1% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00783 | 47.3% | 0.3702% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.44 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **45,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
