# r2_sh12_supplied_rally_reversal__rev21_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: minus the 21-session log return through t-1 (plain 1-month reversal).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.59 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.32% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.54 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.54 |
| residual Sharpe after momentum and reversal | 0.59 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.56 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 0.46 | 0.43 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.78 |
| Sharpe, gross, best-net half-life | 0.76 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.22 |
| best-net half-life | 5 | 5 |
| style R² | 0.47 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.59** | -0.22 | 0.58 | 0.45 |
| unsmoothed (h0) | 0.80 | 0.45 | -0.15 | 0.76 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | 0.01 | -0.13 | 0.06 | 0.25 | -0.34 | -0.42 | -0.08 | -0.33 | 0.19 | 0.28 | 0.19 | 0.21 | -0.06 | 0.47 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.80 | -0.80% | 3.62% | 28.7% |
| 2 | 0.26 | 0.81 | 0.95% | 1.73% | 13.7% |
| 5 | 0.33 | 0.76 | 1.17% | 1.28% | 10.1% |
| 10 | 0.25 | 0.59 | 0.90% | 1.03% | 8.2% |
| 20 | 0.06 | 0.32 | 0.22% | 0.82% | 6.5% |
| 40 | -0.15 | 0.06 | -0.67% | 0.67% | 5.3% |
| 60 | -0.26 | -0.08 | -1.25% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.07 | 0.03 | 0.04 | 0.01 | -0.03 | 0.01 | 0.03 | -0.01 | -0.00 | -0.08 | -0.15 | -0.18 | -0.15 | -0.16 | -0.20 | -0.25 | -0.30 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.07 | 1.13 | 2.30 | 0.37 | 2.14 | 1.47 |
| 2013 | -0.05 | -0.69 | -1.78 | -0.39 | -2.60 | -0.74 | -1.53 |
| 2014 | -0.12 | -0.56 | -1.29 | -0.57 | -2.01 | -0.67 | -1.21 |
| 2015 | -0.48 | 0.11 | -0.52 | 0.08 | -1.20 | -0.16 | -0.62 |
| 2016 | 0.80 | 2.20 | 1.46 | 2.07 | 0.59 | 2.09 | 1.53 |
| 2017 | 0.34 | 0.99 | 0.07 | 0.92 | -0.91 | 0.86 | 0.18 |
| 2018 | -0.40 | -0.09 | -0.93 | 0.30 | -1.41 | -0.16 | -0.77 |
| 2019 | 0.55 | 1.77 | 1.07 | 1.36 | -0.01 | 1.69 | 1.16 |
| 2020 | 0.07 | 1.21 | 0.94 | 1.47 | 0.99 | 1.07 | 0.85 |
| 2021 | -0.19 | 1.14 | 0.66 | 0.70 | -0.18 | 1.35 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: 68% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.06% against 2.93%).
- Against the market: long side 1.42% a year (Sharpe 0.69), short side 1.51% (Sharpe 0.79; positive = its names lagged the market); long share 48%. Raw: long 9.29%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.82% | 0.64 | 0.35 |
| mid | 36% | 1.07% | 0.75 | 0.34 |
| high | 36% | 1.04% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.050% | 1.7% | 2055 |
| TGI@2004-01-02 | TGI | 0.043% | 1.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.037% | -1.3% | 1491 |
| INGN@2014-02-14 | INGN | -0.037% | -1.3% | 1616 |
| PTCT@2013-06-20 | PTCT | 0.035% | 1.2% | 1826 |
| BOOT@2014-10-30 | BOOT | -0.034% | -1.2% | 1471 |
| MRTX@2013-07-15 | MRTX | -0.033% | -1.1% | 1112 |
| GBX@2004-01-02 | GBX | 0.032% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.1% | 2014 |
| OCN@2004-01-02 | OCN | 0.031% | 1.0% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3560% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00096 | 295.4% | -0.2845% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00115 | 170.8% | 0.1966% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 130.4% | 0.1888% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1873% | -0.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00229 | 78.6% | -0.1800% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00125 | 130.0% | 0.1626% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1605% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00126 | 119.6% | 0.1512% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00157 | 95.2% | -0.1495% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 65% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.19% against 3.06%).
- Against the market: long side 1.44% a year (Sharpe 0.67), short side 1.61% (Sharpe 0.80; positive = its names lagged the market); long share 47%. Raw: long 9.32%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.81% | 0.62 | 0.35 |
| mid | 39% | 1.20% | 0.79 | 0.34 |
| high | 34% | 1.05% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 1.5% | 2055 |
| TGI@2004-01-02 | TGI | 0.043% | 1.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.040% | 1.3% | 1826 |
| PCR@2004-01-02 | TPC | 0.037% | 1.2% | 2517 |
| AMC@2013-12-18 | AMC | -0.037% | -1.2% | 1491 |
| GBX@2004-01-02 | GBX | 0.034% | 1.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.033% | -1.1% | 1471 |
| INGN@2014-02-14 | INGN | -0.032% | -1.1% | 1616 |
| VECO@2004-01-02 | VECO | 0.031% | 1.0% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.0% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00115 | 281.1% | -0.3234% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00081 | 295.4% | -0.2396% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00113 | 170.8% | 0.1936% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1817% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1816% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00137 | 119.6% | 0.1635% | 0.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00198 | 78.6% | -0.1558% | -0.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00277 | 55.7% | -0.1541% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1471% | 0.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00208 | 68.6% | -0.1430% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.09 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **33,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
