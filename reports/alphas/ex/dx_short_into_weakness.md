# dx_short_into_weakness

Minus the 10-session sum of abnormal SVR (z vs own 63 sessions) on days the stock fell against its SIC2 industry (shorting into weakness) [w=10, rank].

Family D, catalogue idea S3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 15% / 3% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.36** | 0.17 | 0.03 | 0.23 |
| unsmoothed (h0) | 0.46 | 0.25 | 0.06 | 0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.28 | -0.05 | 0.07 | -0.03 | -0.12 | 0.41 | -0.09 | 0.25 | 0.24 | -0.21 | -0.22 | -0.11 | -0.17 | 0.16 | 0.32 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 0.46 | -3.11% | 3.38% | 26.8% |
| 2 | -1.55 | 0.46 | -1.75% | 2.02% | 16.1% |
| 5 | -1.03 | 0.50 | -1.20% | 1.54% | 12.2% |
| 10 | -0.68 | 0.52 | -0.84% | 1.23% | 9.8% |
| 20 | -0.42 | 0.52 | -0.56% | 1.00% | 7.9% |
| 40 | -0.18 | 0.54 | -0.27% | 0.83% | 6.6% |
| 60 | -0.06 | 0.56 | -0.10% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.00 | -0.01 | 0.01 | 0.03 | 0.06 | 0.08 | 0.07 | 0.08 | 0.09 | 0.08 | 0.07 | 0.08 | 0.07 | 0.08 | 0.10 | 0.09 | 0.09 | 0.12 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 1.13 | 0.31 | 0.27 | -3.96 | 1.13 | 0.31 |
| 2013 | 0.22 | -1.13 | -2.01 | 0.76 | -4.23 | -1.13 | -2.01 |
| 2014 | 0.58 | 1.63 | 0.89 | 2.95 | -0.78 | 1.63 | 0.89 |
| 2015 | 0.16 | 1.13 | 0.35 | 0.64 | -3.02 | 1.13 | 0.35 |
| 2016 | -0.29 | 0.61 | -0.07 | -0.38 | -3.87 | 0.61 | -0.07 |
| 2017 | 0.23 | 1.26 | 0.48 | 2.28 | -1.85 | 1.26 | 0.48 |
| 2018 | -0.26 | 1.45 | 0.68 | 0.37 | -3.21 | 1.45 | 0.68 |
| 2019 | -0.19 | 0.16 | -0.41 | -1.02 | -4.16 | 0.16 | -0.41 |
| 2020 | 0.04 | -0.27 | -0.67 | 0.51 | -1.41 | -0.27 | -0.67 |
| 2021 | -0.20 | 0.71 | 0.22 | -0.77 | -3.57 | 0.71 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -61% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.05% against 0.90%).
- Against the market: long side 0.98% a year (Sharpe 0.91), short side -0.08% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 8.84%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.37% | -0.39 | 0.33 |
| mid | 71% | 0.64% | 0.66 | 0.33 |
| high | 70% | 0.63% | 0.76 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.066% | 7.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.059% | 6.6% | 985 |
| GPRO@2014-06-26 | GPRO | 0.056% | 6.2% | 1239 |
| FB@2012-05-18 | FB | -0.055% | -6.1% | 2157 |
| SGMS@2004-01-02 | SGMS | -0.054% | -6.0% | 2517 |
| APPY@2007-08-28 | RIOT | -0.045% | -5.0% | 434 |
| SGRY@2015-10-01 | SGRY | -0.040% | -4.5% | 459 |
| TUP@2004-01-02 | TUP | 0.040% | 4.5% | 2368 |
| ARWR@2004-09-03 | ARWR | -0.039% | -4.3% | 1424 |
| EDMC@2009-10-02 | EDMC | 0.035% | 3.9% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00416 | 87.3% | 0.3629% | 4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00141 | 193.5% | -0.2727% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00184 | 145.0% | -0.2671% | -3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00290 | 86.9% | 0.2523% | 2.8% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00537 | 42.9% | 0.2305% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00165 | 134.8% | 0.2228% | 2.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00286 | 72.7% | -0.2082% | -2.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00303 | 61.9% | -0.1873% | -2.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00241 | 76.3% | 0.1839% | 2.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00247 | 74.3% | -0.1833% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.69% against 0.52%).
- Against the market: long side 0.82% a year (Sharpe 1.08), short side -0.31% (Sharpe -0.43; positive = its names lagged the market); long share 160%. Raw: long 8.70%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.14% | -0.18 | 0.33 |
| mid | 63% | 0.33% | 0.47 | 0.33 |
| high | 63% | 0.33% | 0.52 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.043% | -8.2% | 1569 |
| HP@2004-01-02 | HP | 0.035% | 6.8% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.033% | 6.4% | 1908 |
| ICPT@2012-10-11 | ICPT | 0.030% | 5.8% | 2009 |
| SNTA@2007-02-06 | MDGL | -0.029% | -5.6% | 1314 |
| EXPR@2010-05-13 | EXPR | -0.027% | -5.3% | 1843 |
| YELL@2004-01-02 | YRCW | -0.027% | -5.3% | 1386 |
| INSM@2004-01-02 | INSM | -0.026% | -5.1% | 2050 |
| IRWD@2010-02-03 | IRWD | 0.026% | 5.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.026% | -5.0% | 540 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2188% | -4.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00112 | 146.0% | -0.1633% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1532% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1356% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00084 | 145.0% | -0.1219% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00106 | 114.4% | 0.1212% | 2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00098 | 119.6% | -0.1169% | -2.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00115 | 101.1% | 0.1158% | 2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00125 | 87.3% | 0.1091% | 2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00083 | 130.0% | -0.1077% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.15 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **82,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
