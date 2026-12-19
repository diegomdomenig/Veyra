# r2_sh79_flow_in_constrained_names__size

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the size half as the constraint proxy: weight 1.5 in the less liquid half, 0.5 in the more liquid half (63-session dollar volume through t-1; catalogue variant).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 16% / -30% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.20 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.45 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.45 |
| residual Sharpe after momentum and reversal | 0.43 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.59 |
| rank IC x 100 | -0.07 | -0.05 |
| IC t-stat | -1.20 | -0.92 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.40 |
| Sharpe, gross, best-net half-life | 0.51 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.43** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.39 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | -0.04 | 0.04 | -0.03 | 0.04 | 0.02 | -0.11 | -0.06 | 0.16 | -0.02 | -0.04 | -0.01 | -0.02 | 0.01 | 0.09 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | 0.50 | -2.63% | 2.92% | 23.2% |
| 2 | -1.56 | 0.33 | -1.72% | 1.84% | 14.6% |
| 5 | -1.13 | 0.37 | -1.28% | 1.45% | 11.5% |
| 10 | -0.79 | 0.43 | -0.94% | 1.20% | 9.6% |
| 20 | -0.54 | 0.46 | -0.69% | 1.02% | 8.1% |
| 40 | -0.32 | 0.49 | -0.45% | 0.89% | 7.1% |
| 60 | -0.20 | 0.51 | -0.31% | 0.84% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.09 | -0.08 | -0.06 | -0.04 | -0.02 | -0.00 | -0.01 | 0.01 | 0.02 | 0.01 | 0.02 | 0.01 | 0.03 | 0.06 | 0.06 | 0.06 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.20 | 0.32 | 1.35 | -2.48 | 1.20 | 0.32 |
| 2013 | 0.12 | 0.66 | -0.25 | 0.36 | -3.71 | 0.66 | -0.25 |
| 2014 | 0.56 | 0.94 | 0.37 | 3.47 | 0.20 | 0.94 | 0.37 |
| 2015 | 0.11 | -1.03 | -1.82 | 0.43 | -2.74 | -1.03 | -1.82 |
| 2016 | -0.21 | 0.99 | 0.15 | 0.16 | -2.94 | 0.99 | 0.15 |
| 2017 | 0.08 | -0.32 | -1.12 | 1.73 | -1.68 | -0.32 | -1.12 |
| 2018 | -0.37 | 1.00 | 0.19 | -0.15 | -3.27 | 1.00 | 0.19 |
| 2019 | -0.32 | 0.46 | -0.30 | -1.41 | -4.17 | 0.46 | -0.30 |
| 2020 | -0.21 | -0.12 | -0.65 | 0.00 | -1.91 | -0.12 | -0.65 |
| 2021 | -0.16 | 1.49 | 0.88 | 0.03 | -2.42 | 1.49 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 10% of the gross P&L (16% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.01% against 0.78%).
- Against the market: long side 0.73% a year (Sharpe 0.70), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 93%. Raw: long 8.59%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.23% | -0.21 | 0.41 |
| mid | 78% | 0.61% | 0.60 | 0.34 |
| high | 52% | 0.41% | 0.68 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.140% | -18.0% | 2013 |
| AGIO@2013-07-24 | AGIO | 0.048% | 6.1% | 1867 |
| ZGNX@2010-11-23 | ZGNX | -0.045% | -5.8% | 1573 |
| IFRX@2017-11-08 | IFRX | 0.038% | 4.9% | 19 |
| TNDM@2013-11-14 | TNDM | -0.037% | -4.7% | 902 |
| ZONA@2004-01-02 | RPRX | 0.036% | 4.6% | 673 |
| ADXS@2013-10-17 | ADXS | -0.036% | -4.6% | 652 |
| RDNT@2007-02-14 | RDNT | -0.034% | -4.4% | 463 |
| GPRE@2006-03-15 | GPRE | -0.034% | -4.3% | 1867 |
| IPOA@2017-09-29 | SPCE | -0.033% | -4.3% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00466 | 281.1% | -1.3096% | -16.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00466 | -91.8% | 0.4274% | 5.5% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00418 | 86.9% | 0.3635% | 4.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00402 | 76.3% | 0.3073% | 3.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00326 | 87.3% | 0.2849% | 3.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00390 | 72.7% | -0.2836% | -3.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00457 | 61.6% | -0.2814% | -3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00120 | 193.5% | -0.2325% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2013% | -2.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00325 | 61.9% | -0.2010% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.70% against 0.55%).
- Against the market: long side 0.45% a year (Sharpe 0.62), short side 0.09% (Sharpe 0.12; positive = its names lagged the market); long share 83%. Raw: long 8.33%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.06% | 0.07 | 0.42 |
| mid | 59% | 0.32% | 0.46 | 0.34 |
| high | 30% | 0.17% | 0.38 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.039% | -7.1% | 1573 |
| CTMX@2015-10-08 | CTMX | -0.031% | -5.7% | 945 |
| YELL@2004-01-02 | YRCW | -0.028% | -5.2% | 1385 |
| SNTA@2007-02-06 | MDGL | -0.028% | -5.1% | 1315 |
| LXU@2004-01-02 | LXU | -0.028% | -5.0% | 1592 |
| HP@2004-01-02 | HP | 0.027% | 5.0% | 2517 |
| AERI@2013-10-25 | AERI | 0.027% | 5.0% | 1722 |
| ENSG@2007-11-09 | ENSG | 0.027% | 4.9% | 2508 |
| ZONA@2004-01-02 | RPRX | 0.027% | 4.9% | 673 |
| ZINC@2007-08-10 | ZINC | -0.026% | -4.8% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2546% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2373% | -4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2031% | -3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00115 | 146.0% | -0.1677% | -3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00102 | 119.6% | -0.1225% | -2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1218% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00081 | 145.0% | -0.1175% | -2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00108 | 101.1% | 0.1096% | 2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00093 | 114.4% | 0.1062% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 130.4% | -0.1051% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.03 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **81,531**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
