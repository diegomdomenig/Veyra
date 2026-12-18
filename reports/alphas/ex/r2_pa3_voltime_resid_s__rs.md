# r2_pa3_voltime_resid_s__rs

The plain PCA residual, then each day x min(Vbar / dv, 3) before the OU fit.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.30 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.67 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 11% / 7% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.39% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.12.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.53 | 0.60 |
| residual Sharpe after momentum and reversal | 0.30 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.74 |
| rank IC x 100 | -0.07 | 0.21 |
| IC t-stat | -1.05 | 2.25 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.66 |
| Sharpe, gross, best-net half-life | 0.45 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.30** | 0.04 | 0.17 | 0.21 |
| unsmoothed (h0) | 0.53 | 0.12 | 0.04 | 0.20 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.17 | 0.23 | -0.08 | 0.04 | 0.14 | 0.37 | -0.24 | 0.07 | -0.10 | -0.09 | -0.06 | -0.16 | -0.13 | 0.04 | 0.25 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 0.53 | -4.23% | 4.79% | 38.0% |
| 2 | -1.00 | 0.66 | -1.42% | 2.10% | 16.7% |
| 5 | -0.61 | 0.61 | -0.83% | 1.40% | 11.1% |
| 10 | -0.45 | 0.52 | -0.61% | 1.06% | 8.4% |
| 20 | -0.26 | 0.50 | -0.37% | 0.82% | 6.5% |
| 40 | -0.15 | 0.46 | -0.22% | 0.66% | 5.2% |
| 60 | -0.09 | 0.45 | -0.13% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.00 | 0.00 | 0.03 | 0.06 | 0.05 | 0.06 | 0.02 | 0.00 | 0.04 | 0.07 | 0.05 | 0.06 | 0.03 | 0.03 | 0.05 | 0.05 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -1.05 | -3.54 | -1.16 | -6.59 | -0.44 | -1.16 |
| 2013 | 0.09 | 1.38 | -1.17 | 1.42 | -4.14 | 0.22 | -0.39 |
| 2014 | 0.11 | 0.58 | -1.58 | 0.91 | -3.58 | -1.09 | -1.65 |
| 2015 | 0.23 | 1.36 | -0.90 | 0.99 | -3.91 | 0.68 | 0.16 |
| 2016 | -0.27 | -0.50 | -2.47 | -0.40 | -4.48 | -0.33 | -0.93 |
| 2017 | 0.27 | 2.66 | 0.52 | 2.14 | -2.65 | 2.41 | 1.86 |
| 2018 | 0.02 | 1.44 | -0.48 | 1.52 | -2.71 | 0.23 | -0.35 |
| 2019 | -0.37 | -0.20 | -2.40 | -0.44 | -4.87 | 0.77 | 0.16 |
| 2020 | -0.36 | 0.20 | -0.63 | 0.15 | -1.36 | 0.44 | 0.01 |
| 2021 | -0.05 | 1.73 | 0.14 | 1.46 | -1.84 | 1.20 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: 100% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.92% against 0.93%).
- Against the market: long side 0.26% a year (Sharpe 0.32), short side 0.67% (Sharpe 0.90; positive = its names lagged the market); long share 28%. Raw: long 8.14%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.32% | 0.35 | 0.33 |
| mid | 31% | 0.29% | 0.38 | 0.33 |
| high | 35% | 0.32% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.033% | 3.5% | 1980 |
| SNTA@2007-02-06 | MDGL | 0.033% | 3.5% | 1180 |
| KRA@2009-12-17 | KRA | -0.028% | -3.0% | 2214 |
| OMER@2009-10-08 | OMER | -0.027% | -2.9% | 1594 |
| ANF@2004-01-02 | ANF | 0.026% | 2.8% | 2268 |
| WRLD@2004-01-02 | WRLD | 0.026% | 2.8% | 2324 |
| CTRN@2005-05-18 | CTRN | -0.024% | -2.6% | 2208 |
| CNQ@2004-01-02 | CNQ | 0.023% | 2.4% | 2459 |
| BTE@2006-03-27 | BTE | -0.023% | -2.4% | 924 |
| ZGNX@2010-11-23 | ZGNX | 0.022% | 2.4% | 1344 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00125 | 172.2% | 0.2153% | 2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2033% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1681% | 1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00138 | 95.9% | 0.1323% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00076 | 168.1% | 0.1283% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1087% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1085% | -1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00111 | 92.6% | -0.1025% | -1.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00130 | 76.6% | 0.0992% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00107 | 89.7% | -0.0958% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 138% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.79% against 0.81%).
- Against the market: long side 0.28% a year (Sharpe 0.30), short side 0.54% (Sharpe 0.68; positive = its names lagged the market); long share 34%. Raw: long 8.16%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.15% | 0.16 | 0.33 |
| mid | 29% | 0.23% | 0.29 | 0.33 |
| high | 53% | 0.43% | 0.64 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.032% | -3.9% | 1505 |
| INSM@2004-01-02 | INSM | 0.029% | 3.6% | 1875 |
| TEX@2004-01-02 | TEX | 0.029% | 3.6% | 2264 |
| KRA@2009-12-17 | KRA | -0.027% | -3.3% | 2023 |
| PBYI@2012-10-19 | PBYI | 0.026% | 3.2% | 1604 |
| WRLD@2004-01-02 | WRLD | 0.025% | 3.1% | 2106 |
| CNQ@2004-01-02 | CNQ | 0.025% | 3.1% | 2389 |
| VVI@2004-01-02 | VVI | -0.025% | -3.1% | 2227 |
| VECO@2004-01-02 | VECO | 0.024% | 3.0% | 2188 |
| BTE@2006-03-27 | BTE | -0.024% | -3.0% | 876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00115 | 172.2% | 0.1987% | 2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1879% | -2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1679% | 2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1583% | 2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1301% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00076 | 168.1% | 0.1276% | 1.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00168 | 73.9% | 0.1240% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00060 | 193.5% | 0.1162% | 1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00111 | 103.9% | 0.1150% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00084 | 130.0% | -0.1093% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.12 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **10,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
