# r2_pr46_lottery_x_cgo__qs

xr(QS_252) x xr(CGO): the quantile-skewness component alone.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 13% / 12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.18 |
| residual Sharpe after momentum and reversal | 0.46 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.63 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 1.76 | 1.37 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.55 |
| Sharpe, gross, best-net half-life | 0.48 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.46** | -0.04 | 0.04 | 0.04 |
| unsmoothed (h0) | 0.14 | 0.11 | -0.05 | 0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | -0.18 | 0.09 | -0.03 | -0.03 | -0.18 | -0.10 | -0.03 | 0.15 | 0.10 | 0.15 | 0.21 | 0.18 | -0.12 | 0.15 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.14 | -1.88% | 1.80% | 14.3% |
| 2 | -0.89 | 0.14 | -1.03% | 0.95% | 7.5% |
| 5 | -0.61 | 0.19 | -0.71% | 0.68% | 5.4% |
| 10 | -0.42 | 0.26 | -0.48% | 0.53% | 4.2% |
| 20 | -0.20 | 0.38 | -0.24% | 0.43% | 3.4% |
| 40 | -0.06 | 0.45 | -0.07% | 0.37% | 2.9% |
| 60 | -0.00 | 0.48 | -0.00% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.08 | 0.08 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.11 | 0.09 | 0.10 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.05 | -0.59 | 0.80 | -1.74 | 0.05 | -0.59 |
| 2013 | 0.24 | 0.90 | 0.29 | 0.60 | -1.66 | 0.90 | 0.29 |
| 2014 | 0.11 | -0.07 | -0.63 | 0.48 | -1.64 | -0.07 | -0.63 |
| 2015 | -0.10 | -0.11 | -0.55 | -0.66 | -2.33 | -0.11 | -0.55 |
| 2016 | 0.36 | 2.85 | 2.32 | 2.38 | 0.36 | 2.85 | 2.32 |
| 2017 | 0.05 | 1.03 | 0.48 | 0.71 | -1.51 | 1.03 | 0.48 |
| 2018 | 0.09 | 1.41 | 0.88 | 0.30 | -1.76 | 1.41 | 0.88 |
| 2019 | 0.02 | 0.21 | -0.33 | 0.52 | -1.48 | 0.21 | -0.33 |
| 2020 | 0.06 | 0.13 | -0.26 | -0.60 | -1.81 | 0.13 | -0.26 |
| 2021 | -0.21 | -0.62 | -0.98 | -1.58 | -3.23 | -0.62 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -36% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.70% against 0.59%).
- Against the market: long side 0.56% a year (Sharpe 0.70), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 96%. Raw: long 8.43%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.39% | 0.47 | 0.35 |
| mid | 39% | 0.23% | 0.32 | 0.32 |
| high | -6% | -0.04% | -0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.043% | -7.3% | 1853 |
| GNRC@2010-02-11 | GNRC | 0.043% | 7.2% | 2400 |
| AMC@2013-12-18 | AMC | -0.041% | -6.9% | 1310 |
| CLF@2004-01-02 | CLF | 0.040% | 6.9% | 2223 |
| SPWRA@2008-09-30 | SPWR | -0.037% | -6.4% | 2331 |
| RNG@2013-09-27 | RNG | 0.037% | 6.3% | 1435 |
| CWEI@2004-01-02 |  | 0.036% | 6.2% | 1340 |
| PEGA@2004-01-02 | PEGA | 0.034% | 5.8% | 2517 |
| LOGI@2004-01-02 | LOGI | 0.033% | 5.7% | 2517 |
| KERX@2004-01-02 | KERX | -0.033% | -5.5% | 991 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00141 | 114.4% | 0.1614% | 2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00164 | 98.0% | 0.1611% | 2.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00190 | 83.4% | 0.1584% | 2.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00204 | 76.3% | -0.1555% | -2.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00156 | 95.9% | -0.1498% | -2.6% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00199 | 70.5% | 0.1401% | 2.4% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00215 | -64.1% | 0.1379% | 2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00108 | 121.7% | -0.1319% | -2.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00134 | 95.1% | -0.1274% | -2.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00180 | -69.4% | 0.1252% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -231% of the gross P&L (12% of the absolute contributions); top 10 names: -120%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.22% against 0.16%).
- Against the market: long side 0.41% a year (Sharpe 0.53), short side -0.25% (Sharpe -0.34; positive = its names lagged the market); long share 260%. Raw: long 8.30%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 0.26% | 0.32 | 0.34 |
| mid | -22% | -0.04% | -0.05 | 0.32 |
| high | -36% | -0.06% | -0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.042% | -25.6% | 1853 |
| KERX@2004-01-02 | KERX | -0.035% | -21.7% | 991 |
| KPTI@2013-11-06 | KPTI | 0.035% | 21.4% | 1520 |
| MNK@2013-07-01 | MNK | -0.034% | -21.2% | 1122 |
| CONN@2004-01-02 | CONN | 0.032% | 19.8% | 1970 |
| NAV@2004-01-02 |  | -0.032% | -19.7% | 2391 |
| MTDR@2012-02-02 | MTDR | -0.030% | -18.7% | 1812 |
| ENPH@2012-03-30 | ENPH | -0.030% | -18.2% | 808 |
| AMC@2013-12-18 | AMC | -0.029% | -18.0% | 1310 |
| KMRT@2004-01-02 | SHLD | -0.029% | -17.8% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2531% | -15.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00109 | 145.0% | -0.1581% | -9.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1561% | 9.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1474% | -9.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1441% | -8.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1305% | -8.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1209% | 7.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00112 | 106.0% | -0.1187% | -7.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00140 | -84.5% | -0.1186% | -7.3% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1129% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.10 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **27,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
