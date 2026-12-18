# r2_pa5_two_level_resid__lneg

PA5 with lambda -0.5: fade the specific part and, with half the weight, the local (cluster) part too.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.93 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.16 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 1.17% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.96 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.96 |
| residual Sharpe after momentum and reversal | 0.93 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.00 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 0.42 | 0.55 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.08 |
| Sharpe, gross, best-net half-life | 0.92 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.11 | **0.93** | -0.11 | 0.53 | 0.59 |
| unsmoothed (h0) | 1.04 | 0.74 | -0.00 | 0.61 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.03 | -0.10 | 0.08 | 0.26 | -0.45 | -0.47 | -0.11 | -0.32 | 0.21 | 0.31 | 0.21 | 0.23 | -0.09 | 0.59 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 1.04 | -5.06% | 7.46% | 59.2% |
| 2 | -0.62 | 1.10 | -1.60% | 4.18% | 33.2% |
| 5 | -0.10 | 1.11 | -0.28% | 3.00% | 23.8% |
| 10 | 0.19 | 1.09 | 0.52% | 2.26% | 18.0% |
| 20 | 0.26 | 0.92 | 0.75% | 1.68% | 13.3% |
| 40 | 0.17 | 0.65 | 0.52% | 1.27% | 10.0% |
| 60 | 0.06 | 0.48 | 0.21% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.09 | 0.02 | -0.01 | -0.02 | 0.04 | 0.07 | 0.10 | 0.07 | 0.04 | 0.01 | -0.01 | -0.06 | -0.06 | -0.01 | -0.09 | -0.18 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.85 | -0.18 | 2.69 | -3.19 | 2.19 | 1.29 |
| 2013 | 0.10 | 0.73 | -1.66 | 1.94 | -4.90 | 0.36 | -0.75 |
| 2014 | -0.08 | 1.45 | -0.52 | 0.34 | -4.69 | 0.76 | -0.32 |
| 2015 | 0.04 | 0.43 | -1.28 | 0.62 | -4.37 | -0.51 | -1.28 |
| 2016 | -0.25 | 1.92 | 0.05 | 0.20 | -4.24 | 2.15 | 1.22 |
| 2017 | 0.44 | 0.96 | -1.36 | 1.84 | -4.68 | 0.56 | -0.48 |
| 2018 | 0.16 | 0.35 | -1.56 | 1.51 | -3.66 | -0.59 | -1.42 |
| 2019 | -0.51 | 0.95 | -0.91 | -0.58 | -5.71 | 1.47 | 0.62 |
| 2020 | 0.33 | 1.51 | 1.00 | 1.87 | 0.62 | 1.43 | 1.12 |
| 2021 | 0.03 | 2.06 | 0.90 | 1.26 | -1.59 | 1.60 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.11

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.06% against 2.97%).
- Against the market: long side 1.54% a year (Sharpe 1.06), short side 1.44% (Sharpe 1.05; positive = its names lagged the market); long share 52%. Raw: long 9.41%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.39% | 0.39 | 0.33 |
| mid | 45% | 1.33% | 1.20 | 0.33 |
| high | 42% | 1.24% | 1.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.2% | 1932 |
| INGN@2014-02-14 | INGN | -0.030% | -1.0% | 1482 |
| CRC@2014-12-01 | CRC | 0.029% | 1.0% | 824 |
| GLNG@2004-01-02 | GLNG | 0.028% | 0.9% | 2502 |
| PTCT@2013-06-20 | PTCT | 0.028% | 0.9% | 1719 |
| ASPS@2009-08-10 | ASPS | 0.027% | 0.9% | 2101 |
| MGNX@2013-10-10 | MGNX | 0.027% | 0.9% | 1409 |
| TGI@2004-01-02 | TGI | 0.027% | 0.9% | 2517 |
| SIG@2004-11-16 | SIG | 0.026% | 0.9% | 2502 |
| MTW@2004-01-02 | MTW | 0.025% | 0.8% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00139 | 168.1% | -0.2334% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1879% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1541% | -0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00206 | 74.6% | 0.1537% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1358% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00171 | -75.9% | 0.1301% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1197% | -0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00066 | 172.2% | 0.1131% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00038 | 295.4% | -0.1130% | -0.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00156 | 70.5% | -0.1100% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.65% against 2.65%).
- Against the market: long side 1.36% a year (Sharpe 0.99), short side 1.30% (Sharpe 0.98; positive = its names lagged the market); long share 51%. Raw: long 9.23%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.43% | 0.42 | 0.33 |
| mid | 44% | 1.16% | 1.02 | 0.33 |
| high | 40% | 1.07% | 0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.033% | -1.2% | 1338 |
| GCO@2004-01-02 | GCO | 0.029% | 1.1% | 2453 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.1% | 876 |
| SGMS@2004-01-02 | SGMS | -0.026% | -1.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.026% | 1.0% | 1279 |
| VECO@2004-01-02 | VECO | 0.025% | 0.9% | 2517 |
| PTLA@2013-05-22 | PTLA | 0.024% | 0.9% | 1253 |
| W@2014-10-02 | W | -0.023% | -0.9% | 1470 |
| CTRN@2005-05-18 | CTRN | -0.023% | -0.9% | 2492 |
| KOP@2006-02-01 | KOP | 0.023% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1285% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1133% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00123 | 81.1% | -0.0998% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00081 | 121.7% | 0.0991% | 0.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00138 | 69.6% | -0.0963% | -0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00111 | 87.0% | 0.0962% | 0.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00178 | -52.4% | -0.0934% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00102 | 89.7% | -0.0912% | -0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00091 | 99.8% | 0.0912% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 130.4% | 0.0882% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.05 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **10,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
