# r2_pa3_voltime_resid_s__dflip_sqrt

__dflip at half strength: (Vbar / dv)^0.5 after calm sessions, (dv / Vbar)^0.5 after high dispersion.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.36 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 1.07 |
| residual Sharpe after momentum and reversal | 1.05 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.16 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.31 | 1.00 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.66 |
| Sharpe, gross, best-net half-life | 1.02 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.30 |
| best-net half-life | 40 | 60 |
| style R² | 0.18 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.30 | **1.05** | 0.00 | 0.20 | 0.24 |
| unsmoothed (h0) | 1.22 | 0.92 | 0.01 | 0.26 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.24 | 0.01 | -0.05 | 0.04 | 0.17 | -0.15 | -0.25 | 0.02 | -0.25 | 0.10 | 0.13 | 0.10 | 0.08 | -0.04 | 0.18 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.55 | 1.22 | -2.57% | 4.34% | 34.4% |
| 2 | -0.17 | 1.30 | -0.27% | 2.02% | 16.0% |
| 5 | 0.12 | 1.26 | 0.18% | 1.44% | 11.4% |
| 10 | 0.24 | 1.21 | 0.35% | 1.18% | 9.3% |
| 20 | 0.32 | 1.14 | 0.49% | 1.00% | 7.9% |
| 40 | 0.34 | 1.02 | 0.56% | 0.86% | 6.9% |
| 60 | 0.33 | 0.93 | 0.58% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.10 | 0.12 | 0.13 | 0.11 | 0.11 | 0.12 | 0.06 | 0.08 | 0.10 | 0.08 | 0.09 | 0.04 | 0.03 | 0.05 | 0.04 | -0.01 | 0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.70 | -0.44 | 1.75 | -2.69 | 2.46 | 1.71 |
| 2013 | 0.22 | 0.62 | -1.93 | 1.15 | -4.09 | 0.00 | -1.01 |
| 2014 | 0.16 | 0.28 | -1.57 | 0.53 | -3.03 | -1.03 | -1.71 |
| 2015 | 0.11 | 0.66 | -1.24 | 1.01 | -2.86 | -1.14 | -1.92 |
| 2016 | -0.11 | 0.39 | -1.26 | -0.02 | -3.41 | 1.44 | 0.60 |
| 2017 | 0.42 | 1.99 | -0.16 | 1.82 | -2.72 | 3.32 | 2.35 |
| 2018 | 0.24 | 2.07 | 0.27 | 2.64 | -0.93 | -0.35 | -1.10 |
| 2019 | -0.48 | -0.54 | -2.51 | -0.89 | -4.87 | 1.36 | 0.60 |
| 2020 | 0.27 | 2.24 | 1.49 | 2.15 | 0.86 | 2.08 | 1.65 |
| 2021 | 0.12 | 2.69 | 1.47 | 1.88 | -0.50 | 1.82 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.30

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.04% against 2.00%).
- Against the market: long side 1.06% a year (Sharpe 1.30), short side 0.95% (Sharpe 1.14; positive = its names lagged the market); long share 53%. Raw: long 8.94%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.59% | 0.71 | 0.34 |
| mid | 33% | 0.66% | 0.85 | 0.33 |
| high | 37% | 0.75% | 1.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.045% | 2.3% | 2053 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.7% | 2013 |
| NVAX@2004-01-02 | NVAX | 0.033% | 1.6% | 981 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.6% | 2328 |
| SMTC@2004-01-02 | SMTC | 0.027% | 1.4% | 2499 |
| VECO@2004-01-02 | VECO | 0.027% | 1.4% | 2514 |
| TGI@2004-01-02 | TGI | 0.027% | 1.3% | 2511 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.3% | 1616 |
| ASF@2004-01-02 | NSP | -0.026% | -1.3% | 2517 |
| TEX@2004-01-02 | TEX | 0.026% | 1.3% | 2507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2791% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1323% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1323% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1263% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1227% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00078 | 151.2% | -0.1172% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1162% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1110% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00109 | 92.6% | -0.1008% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0993% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.08% against 2.02%).
- Against the market: long side 1.11% a year (Sharpe 1.26), short side 0.91% (Sharpe 1.03; positive = its names lagged the market); long share 55%. Raw: long 8.99%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.62% | 0.73 | 0.34 |
| mid | 27% | 0.54% | 0.67 | 0.33 |
| high | 42% | 0.85% | 1.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 2.3% | 2039 |
| NVAX@2004-01-02 | NVAX | 0.037% | 1.8% | 963 |
| TEX@2004-01-02 | TEX | 0.034% | 1.7% | 2491 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.5% | 2310 |
| VECO@2004-01-02 | VECO | 0.029% | 1.5% | 2483 |
| TGI@2004-01-02 | TGI | 0.028% | 1.4% | 2468 |
| TK@2004-01-02 | TK | -0.028% | -1.4% | 1708 |
| ASF@2004-01-02 | NSP | -0.027% | -1.3% | 2496 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.3% | 1611 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.3% | 1997 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2633% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1481% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1475% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1442% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1304% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1241% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1086% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00053 | 199.7% | -0.1060% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00061 | 171.6% | 0.1043% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1014% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **9,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
