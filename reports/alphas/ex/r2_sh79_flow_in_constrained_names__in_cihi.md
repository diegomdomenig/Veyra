# r2_sh79_flow_in_constrained_names__in_cihi

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside CI's top third only (gated; doubt test).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1108% / 21% / -788% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 5.8% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | 0.02 |
| residual Sharpe after momentum and reversal | -0.01 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.18 |
| rank IC x 100 | -0.10 | -0.07 |
| IC t-stat | -2.01 | -1.30 |
| P&L t-stat, gross, unsmoothed | -0.14 | 0.06 |
| Sharpe, gross, best-net half-life | 0.01 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **-0.01** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.04 | -0.02 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.13 | 0.01 | 0.02 | -0.11 | -0.06 | -0.06 | -0.12 | 0.14 | 0.06 | 0.06 | 0.05 | 0.06 | -0.07 | 0.07 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | -0.04 | -3.57% | 3.23% | 25.6% |
| 2 | -1.17 | -0.13 | -2.56% | 2.02% | 16.1% |
| 5 | -0.96 | -0.13 | -2.09% | 1.56% | 12.3% |
| 10 | -0.79 | -0.11 | -1.72% | 1.24% | 9.8% |
| 20 | -0.68 | -0.11 | -1.49% | 0.99% | 7.8% |
| 40 | -0.55 | -0.06 | -1.18% | 0.81% | 6.4% |
| 60 | -0.44 | 0.01 | -0.97% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.08 | -0.09 | -0.08 | -0.08 | -0.05 | -0.04 | -0.03 | 0.00 | -0.03 | -0.04 | -0.06 | -0.05 | -0.03 | -0.01 | 0.06 | 0.03 | 0.01 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.99 | 0.49 | 1.34 | -0.65 | 0.99 | 0.49 |
| 2013 | 0.07 | 0.42 | -0.12 | 0.80 | -1.49 | 0.42 | -0.12 |
| 2014 | 0.40 | 1.27 | 0.73 | 2.49 | 0.45 | 1.27 | 0.73 |
| 2015 | 0.02 | -2.13 | -2.64 | 0.09 | -1.59 | -2.13 | -2.64 |
| 2016 | -0.21 | 1.51 | 0.98 | -1.26 | -3.02 | 1.51 | 0.98 |
| 2017 | -0.08 | -0.33 | -0.83 | 0.21 | -1.51 | -0.33 | -0.83 |
| 2018 | -0.37 | 0.05 | -0.44 | -0.09 | -1.64 | 0.05 | -0.44 |
| 2019 | -0.34 | -0.76 | -1.19 | -2.09 | -3.49 | -0.76 | -1.19 |
| 2020 | -0.28 | -1.69 | -2.05 | -0.33 | -1.41 | -1.69 | -2.05 |
| 2021 | -0.06 | 1.28 | 0.94 | -0.38 | -1.72 | 1.28 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -1108% of the gross P&L (21% of the absolute contributions); top 10 names: -788%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.19% against 0.02%).
- Against the market: long side 0.42% a year (Sharpe 0.17), short side -0.38% (Sharpe -0.13; positive = its names lagged the market); long share 982%. Raw: long 8.27%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1602% | -0.27% | -0.19 | 0.31 |
| mid | 818% | 0.14% | 0.09 | 0.39 |
| high | 885% | 0.15% | 0.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | 0.090% | 533.9% | 1868 |
| TNDM@2013-11-14 | TNDM | -0.082% | -488.4% | 903 |
| CPE@2004-01-02 | CPE | 0.078% | 465.2% | 1426 |
| BLNK@2018-02-14 | BLNK | -0.077% | -458.7% | 336 |
| SQ@2015-11-19 | SQ | -0.077% | -454.6% | 1279 |
| GPRO@2014-06-26 | GPRO | 0.073% | 431.7% | 1244 |
| ELLI@2011-04-15 |  | -0.070% | -416.4% | 1696 |
| CODX@2017-07-12 | CODX | 0.069% | 410.4% | 442 |
| TSLA@2010-06-29 | TSLA | -0.068% | -405.3% | 2517 |
| SGRY@2015-10-01 | SGRY | -0.068% | -405.2% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00821 | 86.9% | 0.7132% | 423.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00718 | 87.3% | 0.6271% | 372.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00685 | 76.3% | 0.5227% | 310.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00690 | 72.7% | -0.5014% | -297.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00151 | 295.4% | -0.4452% | -264.5% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01036 | 42.9% | 0.4447% | 264.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00244 | 171.6% | -0.4186% | -248.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00494 | 74.3% | -0.3671% | -218.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00181 | 193.5% | -0.3501% | -208.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00712 | 47.2% | -0.3358% | -199.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -200% of the gross P&L (11% of the absolute contributions); top 10 names: -301%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.21% against -0.09%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side -0.16% (Sharpe -0.05; positive = its names lagged the market); long share -107%. Raw: long 7.96%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 421% | -0.38% | -0.29 | 0.30 |
| mid | -609% | 0.56% | 0.37 | 0.40 |
| high | 288% | -0.26% | -0.23 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVAC@2016-12-28 | PVAC | 0.094% | -103.0% | 425 |
| ZGNX@2010-11-23 | ZGNX | -0.089% | 97.3% | 1332 |
| AERI@2013-10-25 | AERI | 0.076% | -83.4% | 1639 |
| AGIO@2013-07-24 | AGIO | 0.075% | -82.1% | 1810 |
| ESPR@2013-06-26 | ESPR | -0.070% | 77.3% | 1736 |
| ICPT@2012-10-11 | ICPT | 0.070% | -76.3% | 2009 |
| SNTA@2007-02-06 | MDGL | -0.068% | 75.0% | 1193 |
| FOSL@2004-01-02 | FOSL | 0.067% | -73.3% | 1718 |
| ZONA@2004-01-02 | RPRX | 0.062% | -67.8% | 636 |
| GME@2004-01-02 | GME | 0.059% | -65.1% | 2257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00306 | 193.5% | -0.5919% | 65.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00326 | 112.2% | -0.3659% | 40.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00276 | 114.4% | 0.3159% | -34.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00349 | 87.3% | 0.3049% | -33.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00345 | 87.0% | 0.2998% | -32.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00360 | -81.4% | -0.2933% | 32.2% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00338 | -85.4% | -0.2885% | 31.7% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00321 | 81.6% | -0.2619% | 28.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00274 | 95.2% | -0.2605% | 28.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00217 | 120.1% | -0.2602% | 28.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.05 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **81,951**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
