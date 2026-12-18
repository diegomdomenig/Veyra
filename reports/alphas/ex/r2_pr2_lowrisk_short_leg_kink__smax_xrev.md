# r2_pr2_lowrisk_short_leg_kink__smax_xrev

SMAX hinge after removing the 5- and 21-session returns (through t-1).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -599% / 15% / 119% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.59 | -0.42 |
| residual Sharpe after momentum and reversal | -0.08 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.16 |
| rank IC x 100 | 0.20 | 0.23 |
| IC t-stat | 2.25 | 2.14 |
| P&L t-stat, gross, unsmoothed | -1.86 | -1.39 |
| Sharpe, gross, best-net half-life | 0.11 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.08** | 0.42 | -0.10 | 0.57 |
| unsmoothed (h0) | -0.59 | -0.38 | 0.07 | -0.18 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.21 | 0.08 | 0.07 | -0.06 | -0.12 | 0.69 | 0.12 | 0.28 | 0.21 | -0.28 | -0.32 | -0.20 | -0.22 | 0.21 | 0.57 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.30 | -0.59 | -5.53% | 4.29% | 34.1% |
| 2 | -1.82 | -0.47 | -3.26% | 2.16% | 17.2% |
| 5 | -1.34 | -0.37 | -2.53% | 1.58% | 12.5% |
| 10 | -1.01 | -0.25 | -2.02% | 1.26% | 10.0% |
| 20 | -0.68 | -0.10 | -1.48% | 1.02% | 8.1% |
| 40 | -0.40 | 0.05 | -0.97% | 0.83% | 6.6% |
| 60 | -0.28 | 0.11 | -0.73% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.18 | 0.23 | 0.22 | 0.17 | 0.18 | 0.15 | 0.15 | 0.14 | 0.10 | 0.14 | 0.20 | 0.23 | 0.19 | 0.19 | 0.21 | 0.25 | 0.23 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -2.45 | -3.06 | -1.79 | -5.84 | -2.45 | -3.06 |
| 2013 | -0.01 | 0.37 | -0.28 | -0.54 | -5.15 | 0.37 | -0.28 |
| 2014 | 0.13 | 0.26 | -0.33 | -0.02 | -3.20 | 0.26 | -0.33 |
| 2015 | 0.36 | 1.55 | 1.19 | -0.33 | -3.34 | 1.55 | 1.19 |
| 2016 | -0.11 | -0.87 | -1.34 | -1.79 | -5.02 | -0.87 | -1.34 |
| 2017 | 0.04 | 0.30 | -0.23 | -1.32 | -4.97 | 0.30 | -0.23 |
| 2018 | 0.43 | 0.65 | 0.16 | -0.39 | -3.56 | 0.65 | 0.16 |
| 2019 | 0.18 | -1.03 | -1.53 | -0.24 | -3.02 | -1.03 | -1.53 |
| 2020 | 0.60 | 0.18 | -0.03 | -0.16 | -1.78 | 0.18 | -0.03 |
| 2021 | 0.20 | 0.91 | 0.59 | -0.67 | -2.92 | 0.91 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -599% of the gross P&L (15% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.25% against 0.28%).
- Against the market: long side 0.36% a year (Sharpe 0.21), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share 127%. Raw: long 8.22%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -127% | -0.35% | -0.27 | 0.34 |
| mid | 58% | 0.16% | 0.12 | 0.33 |
| high | 169% | 0.47% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.088% | 31.8% | 985 |
| GME@2004-01-02 | GME | 0.075% | 27.1% | 2285 |
| AVII@2004-01-02 | SRPT | 0.049% | 17.8% | 2282 |
| CCw@2015-06-19 | CC | 0.043% | 15.7% | 1339 |
| BCRX@2004-01-02 | BCRX | -0.043% | -15.5% | 987 |
| RUBI@2014-04-02 | MGNI | -0.043% | -15.4% | 898 |
| AKS@2004-01-02 | AKS | 0.041% | 15.0% | 313 |
| ENPH@2012-03-30 | ENPH | 0.041% | 14.9% | 943 |
| GPRO@2014-06-26 | GPRO | 0.038% | 13.7% | 1198 |
| ANAC@2010-11-24 |  | 0.038% | 13.6% | 522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00280 | 95.2% | 0.2666% | 9.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00087 | 295.4% | -0.2573% | -9.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00180 | 134.8% | 0.2425% | 8.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00359 | 64.4% | -0.2312% | -8.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00363 | 62.5% | 0.2269% | 8.2% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | 0.00491 | -45.4% | -0.2226% | -8.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00230 | 96.0% | 0.2207% | 8.0% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00404 | -54.2% | -0.2189% | -7.9% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | 0.00474 | 42.9% | 0.2032% | 7.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00322 | -62.9% | 0.2028% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 111% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -0.96% against -0.99%).
- Against the market: long side -0.59% a year (Sharpe -0.34), short side -0.40% (Sharpe -0.32; positive = its names lagged the market); long share 59%. Raw: long 7.29%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.02% | -0.02 | 0.34 |
| mid | 28% | -0.28% | -0.32 | 0.33 |
| high | 70% | -0.69% | -0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.042% | 4.3% | 898 |
| STRP@2013-08-01 |  | 0.036% | -3.6% | 519 |
| ZGNX@2010-11-23 | ZGNX | -0.036% | 3.6% | 1528 |
| X@2004-01-02 | X | 0.032% | -3.3% | 2517 |
| SAGE@2014-07-18 | SAGE | -0.032% | 3.2% | 1592 |
| INSM@2004-01-02 | INSM | -0.029% | 3.0% | 2009 |
| AGIO@2013-07-24 | AGIO | -0.029% | 2.9% | 1822 |
| TGI@2004-01-02 | TGI | -0.029% | 2.9% | 2517 |
| MXWL@2004-01-02 | MXWL | 0.029% | -2.9% | 901 |
| CARA@2014-01-31 | CARA | 0.028% | -2.9% | 1336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00114 | 295.4% | 0.3382% | -3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00126 | 172.2% | -0.2177% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1882% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1464% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1391% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1362% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1314% | -1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00136 | 96.0% | 0.1308% | -1.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00153 | -78.8% | -0.1206% | 1.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00146 | 81.1% | 0.1181% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.23 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **9,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
