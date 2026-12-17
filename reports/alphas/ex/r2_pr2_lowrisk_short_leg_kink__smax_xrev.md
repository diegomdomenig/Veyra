# r2_pr2_lowrisk_short_leg_kink__smax_xrev

SMAX hinge after removing the 5- and 21-session returns (through t-1).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -282% / 15% / 78% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.55 | -0.39 |
| residual Sharpe after momentum and reversal | 0.06 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.19 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 2.13 | 2.09 |
| P&L t-stat, gross, unsmoothed | -1.72 | -1.26 |
| Sharpe, gross, best-net half-life | 0.20 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.06** | 0.42 | -0.11 | 0.57 |
| unsmoothed (h0) | -0.55 | -0.35 | 0.07 | -0.19 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.21 | 0.07 | 0.06 | -0.06 | -0.12 | 0.70 | 0.12 | 0.29 | 0.20 | -0.23 | -0.30 | -0.20 | -0.12 | 0.22 | 0.57 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.26 | -0.55 | -5.47% | 4.29% | 34.1% |
| 2 | -1.78 | -0.44 | -3.20% | 2.16% | 17.2% |
| 5 | -1.30 | -0.34 | -2.48% | 1.58% | 12.5% |
| 10 | -0.96 | -0.21 | -1.94% | 1.26% | 10.0% |
| 20 | -0.62 | -0.04 | -1.36% | 1.02% | 8.1% |
| 40 | -0.32 | 0.13 | -0.78% | 0.84% | 6.6% |
| 60 | -0.19 | 0.20 | -0.50% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.16 | 0.21 | 0.21 | 0.16 | 0.16 | 0.13 | 0.14 | 0.14 | 0.10 | 0.14 | 0.19 | 0.22 | 0.18 | 0.19 | 0.20 | 0.24 | 0.22 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -1.80 | -2.31 | -1.34 | -5.20 | -1.80 | -2.31 |
| 2013 | -0.07 | 0.50 | -0.12 | -0.74 | -5.27 | 0.50 | -0.12 |
| 2014 | 0.12 | 0.51 | -0.08 | 0.21 | -2.93 | 0.51 | -0.08 |
| 2015 | 0.36 | 1.46 | 1.10 | -0.41 | -3.43 | 1.46 | 1.10 |
| 2016 | -0.15 | -0.63 | -1.12 | -1.83 | -5.08 | -0.63 | -1.12 |
| 2017 | -0.01 | 0.36 | -0.17 | -1.30 | -5.05 | 0.36 | -0.17 |
| 2018 | 0.46 | 0.83 | 0.35 | -0.24 | -3.45 | 0.83 | 0.35 |
| 2019 | 0.15 | -0.86 | -1.36 | -0.30 | -3.12 | -0.86 | -1.36 |
| 2020 | 0.58 | 0.25 | 0.03 | -0.12 | -1.74 | 0.25 | 0.03 |
| 2021 | 0.21 | 0.76 | 0.44 | -0.68 | -2.90 | 0.76 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -282% of the gross P&L (15% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.37% against 0.51%).
- Against the market: long side 0.64% a year (Sharpe 0.36), short side -0.13% (Sharpe -0.10; positive = its names lagged the market); long share 125%. Raw: long 8.48%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.31% | -0.23 | 0.34 |
| mid | 79% | 0.40% | 0.30 | 0.34 |
| high | 82% | 0.42% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.117% | 22.9% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.091% | 17.9% | 985 |
| GME@2004-01-02 | GME | 0.074% | 14.6% | 2285 |
| RUBI@2014-04-02 | MGNI | -0.046% | -9.0% | 773 |
| BCRX@2004-01-02 | BCRX | -0.044% | -8.6% | 987 |
| AKS@2004-01-02 | AKS | 0.043% | 8.5% | 313 |
| CCw@2015-06-19 | CC | 0.043% | 8.5% | 1339 |
| ENPH@2012-03-30 | ENPH | 0.041% | 8.1% | 943 |
| GPRO@2014-06-26 | GPRO | 0.038% | 7.5% | 1198 |
| ANAC@2010-11-24 |  | 0.038% | 7.5% | 522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00439 | 199.7% | 0.8774% | 17.3% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00169 | 188.8% | -0.3194% | -6.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00123 | 229.0% | 0.2826% | 5.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00275 | 95.2% | 0.2614% | 5.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00178 | 134.8% | 0.2401% | 4.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00370 | 64.4% | -0.2379% | -4.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00376 | 62.5% | 0.2351% | 4.6% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | 0.00496 | -45.4% | -0.2251% | -4.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00231 | 96.0% | 0.2212% | 4.4% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00407 | -54.2% | -0.2206% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 102% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -0.96% against -0.93%).
- Against the market: long side -0.49% a year (Sharpe -0.28), short side -0.43% (Sharpe -0.35; positive = its names lagged the market); long share 53%. Raw: long 7.36%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.02% | -0.02 | 0.33 |
| mid | 18% | -0.17% | -0.19 | 0.33 |
| high | 79% | -0.74% | -0.93 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.040% | 4.3% | 773 |
| STRP@2013-08-01 |  | 0.036% | -3.9% | 519 |
| X@2004-01-02 | X | 0.034% | -3.6% | 2517 |
| SAGE@2014-07-18 | SAGE | -0.033% | 3.5% | 1592 |
| AGIO@2013-07-24 | AGIO | -0.030% | 3.2% | 1822 |
| INSM@2004-01-02 | INSM | -0.030% | 3.2% | 2009 |
| TGI@2004-01-02 | TGI | -0.029% | 3.1% | 2517 |
| MXWL@2004-01-02 | MXWL | 0.029% | -3.1% | 901 |
| CARA@2014-01-31 | CARA | 0.028% | -3.1% | 1336 |
| ENPH@2012-03-30 | ENPH | 0.028% | -3.0% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00120 | 295.4% | 0.3560% | -3.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00102 | 229.0% | 0.2336% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1877% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1859% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1604% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00085 | 170.8% | -0.1452% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1410% | 1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00135 | 96.0% | 0.1299% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00082 | 151.2% | 0.1247% | -1.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00157 | -78.8% | -0.1241% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.25 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **2,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
