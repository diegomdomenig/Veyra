# r2_pr37_max_on_vs_id__onraw_w42

Minus overnight MAX from the 5 largest in 42 sessions (plateau).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.13 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.94 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.46 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.85 | 0.34 |
| residual Sharpe after momentum and reversal | 1.13 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.43 |
| rank IC x 100 | 0.05 | -0.07 |
| IC t-stat | 0.59 | -0.73 |
| P&L t-stat, gross, unsmoothed | 2.52 | 1.09 |
| Sharpe, gross, best-net half-life | 0.86 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.23 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.96 | **1.13** | -0.11 | 0.00 | 0.10 |
| unsmoothed (h0) | 0.85 | 0.91 | -0.09 | 0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.05 | -0.10 | 0.08 | -0.01 | 0.06 | -0.38 | 0.07 | -0.01 | -0.17 | 0.04 | 0.05 | 0.06 | 0.02 | -0.02 | 0.23 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.85 | -0.58% | 1.64% | 13.0% |
| 2 | 0.10 | 0.94 | 0.15% | 1.05% | 8.4% |
| 5 | 0.25 | 0.96 | 0.40% | 0.86% | 6.8% |
| 10 | 0.26 | 0.86 | 0.41% | 0.73% | 5.8% |
| 20 | 0.16 | 0.66 | 0.27% | 0.61% | 4.8% |
| 40 | 0.02 | 0.43 | 0.03% | 0.50% | 4.0% |
| 60 | -0.05 | 0.32 | -0.09% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.03 | 0.04 | 0.03 | 0.05 | 0.05 | 0.07 | 0.08 | 0.04 | 0.05 | 0.03 | 0.02 | -0.01 | -0.01 | -0.01 | -0.03 | -0.04 | -0.05 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.28 | -0.61 | 0.22 | -1.33 | 0.45 | -0.32 |
| 2013 | -0.12 | -0.65 | -1.62 | -0.79 | -2.55 | -0.71 | -1.51 |
| 2014 | 0.12 | 1.53 | 0.63 | 1.19 | -0.42 | 1.35 | 0.59 |
| 2015 | -0.51 | 0.08 | -0.74 | -0.70 | -2.21 | 0.18 | -0.51 |
| 2016 | -0.06 | 1.55 | 0.73 | 1.85 | 0.33 | 1.68 | 0.99 |
| 2017 | -0.09 | -0.16 | -1.03 | 0.12 | -1.46 | -0.30 | -1.01 |
| 2018 | 0.06 | 1.86 | 1.10 | 1.77 | 0.39 | 1.87 | 1.23 |
| 2019 | 0.24 | 1.65 | 0.87 | 0.77 | -0.59 | 1.99 | 1.31 |
| 2020 | 0.85 | 2.24 | 1.76 | 2.64 | 1.87 | 1.81 | 1.39 |
| 2021 | -0.04 | 0.37 | -0.16 | 0.02 | -0.95 | -0.07 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.96

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.44% against 1.51%).
- Against the market: long side 0.89% a year (Sharpe 0.90), short side 0.63% (Sharpe 0.63; positive = its names lagged the market); long share 59%. Raw: long 8.74%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.40% | 0.50 | 0.34 |
| mid | 49% | 0.74% | 0.87 | 0.34 |
| high | 24% | 0.36% | 0.43 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -3.5% | 2285 |
| AVII@2004-01-02 | SRPT | 0.044% | 2.9% | 2328 |
| PBYI@2012-10-19 | PBYI | 0.035% | 2.3% | 1951 |
| STMP@2004-01-02 |  | 0.035% | 2.3% | 2475 |
| CLB@2004-01-02 | CLB | -0.035% | -2.3% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.034% | -2.3% | 944 |
| HIBB@2004-01-02 | HIBB | -0.030% | -2.0% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.029% | -1.9% | 985 |
| TDSC@2004-01-02 | DDD | -0.029% | -1.9% | 2434 |
| ANGI@2011-11-17 | ANGI | -0.026% | -1.8% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00110 | 295.4% | 0.3259% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00162 | 140.1% | -0.2265% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1685% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00080 | 199.7% | 0.1607% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1397% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1370% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1352% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00089 | 151.2% | 0.1347% | 0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00149 | 85.8% | -0.1282% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00094 | 119.6% | -0.1120% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.30% against 1.30%).
- Against the market: long side 0.71% a year (Sharpe 0.75), short side 0.62% (Sharpe 0.61; positive = its names lagged the market); long share 53%. Raw: long 8.55%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.46% | 0.58 | 0.34 |
| mid | 43% | 0.56% | 0.67 | 0.34 |
| high | 21% | 0.27% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -4.0% | 2285 |
| STMP@2004-01-02 |  | 0.038% | 2.9% | 2475 |
| RUBI@2014-04-02 | MGNI | -0.031% | -2.4% | 944 |
| PBYI@2012-10-19 | PBYI | 0.028% | 2.2% | 1951 |
| CLB@2004-01-02 | CLB | -0.028% | -2.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.026% | 2.0% | 2328 |
| TLRY@2018-07-19 | TLRY | -0.026% | -2.0% | 588 |
| ASF@2004-01-02 | NSP | -0.026% | -2.0% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.026% | -2.0% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.026% | 2.0% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2586% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00140 | 140.1% | -0.1962% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1877% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1580% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00103 | 151.2% | 0.1564% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1369% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00067 | 199.7% | 0.1333% | 1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00152 | 85.8% | -0.1308% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1220% | 0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00102 | 109.7% | -0.1119% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.02 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **19,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
