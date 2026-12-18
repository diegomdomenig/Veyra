# r2_pm2_resid_mom_pca__xpm1

Main with the PM1 main score regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.52** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.52 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.54 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 13% / -1% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.44 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.81 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.82% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.89% / -0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.52 | -0.30 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.42 |
| residual Sharpe after momentum and reversal | -0.52 | -0.44 |
| Sharpe, gross, returns clipped at ±30% | -0.54 | -0.35 |
| rank IC x 100 | -0.14 | -0.35 |
| IC t-stat | -1.44 | -2.48 |
| P&L t-stat, gross, unsmoothed | -1.81 | -1.36 |
| Sharpe, gross, best-net half-life | -0.52 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.44 |
| best-net half-life | 40 | 60 |
| style R² | 0.13 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.52 | **-0.52** | -0.12 | 0.05 | 0.06 |
| unsmoothed (h0) | -0.57 | -0.52 | -0.14 | 0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.11 | 0.14 | -0.06 | 0.00 | 0.07 | -0.19 | -0.12 | -0.18 | -0.01 | 0.13 | 0.15 | 0.06 | 0.04 | -0.02 | 0.13 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.57 | -2.92% | 1.21% | 9.6% |
| 2 | -0.89 | -0.56 | -2.26% | 0.58% | 4.6% |
| 5 | -0.84 | -0.57 | -2.12% | 0.43% | 3.4% |
| 10 | -0.80 | -0.56 | -2.02% | 0.36% | 2.9% |
| 20 | -0.76 | -0.53 | -1.89% | 0.32% | 2.5% |
| 40 | -0.75 | -0.52 | -1.82% | 0.30% | 2.3% |
| 60 | -0.76 | -0.54 | -1.85% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.15 | -0.15 | -0.16 | -0.18 | -0.18 | -0.19 | -0.20 | -0.19 | -0.19 | -0.19 | -0.17 | -0.17 | -0.18 | -0.19 | -0.19 | -0.18 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -1.57 | -1.89 | -1.21 | -2.04 | -1.57 | -1.89 |
| 2013 | -0.08 | -1.50 | -1.80 | -0.51 | -1.30 | -1.50 | -1.80 |
| 2014 | -0.04 | -0.82 | -1.13 | -0.39 | -1.15 | -0.82 | -1.13 |
| 2015 | -0.46 | -1.35 | -1.55 | -1.57 | -2.05 | -1.35 | -1.55 |
| 2016 | -0.41 | -0.50 | -0.71 | -1.08 | -1.60 | -0.50 | -0.71 |
| 2017 | 0.37 | 1.61 | 1.37 | 0.98 | 0.29 | 1.61 | 1.37 |
| 2018 | 0.12 | -0.52 | -0.83 | -0.03 | -1.01 | -0.52 | -0.83 |
| 2019 | -0.53 | -0.53 | -0.83 | -0.77 | -1.54 | -0.53 | -0.83 |
| 2020 | -0.35 | -1.47 | -1.64 | -1.66 | -1.99 | -1.47 | -1.64 |
| 2021 | 0.15 | 0.74 | 0.57 | 0.59 | 0.13 | 0.74 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.52

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -1.29% against -1.28%).
- Against the market: long side -0.89% a year (Sharpe -0.58), short side -0.39% (Sharpe -0.32; positive = its names lagged the market); long share 70%. Raw: long 6.98%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.67% | -0.55 | 0.32 |
| mid | 13% | -0.17% | -0.15 | 0.32 |
| high | 35% | -0.45% | -0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.040% | -3.1% | 1257 |
| ESPR@2013-06-26 | ESPR | 0.035% | -2.7% | 1734 |
| WLT@2004-01-02 | WLT | -0.034% | 2.7% | 670 |
| AXSM@2015-11-19 | AXSM | 0.033% | -2.6% | 695 |
| OIS@2004-01-02 | OIS | -0.033% | 2.6% | 2075 |
| CHK@2004-01-02 | CHK | -0.033% | 2.6% | 1281 |
| PTCT@2013-06-20 | PTCT | 0.031% | -2.4% | 1734 |
| PLT@2004-01-02 | POLY | -0.030% | 2.4% | 2517 |
| STRP@2013-08-01 |  | -0.030% | 2.4% | 565 |
| TREE@2008-08-21 | TREE | 0.030% | -2.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2336% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00093 | 199.7% | -0.1857% | 1.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00263 | 66.2% | 0.1741% | -1.4% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00298 | -52.9% | -0.1574% | 1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00145 | 103.9% | 0.1510% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1471% | -1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00134 | 108.3% | -0.1451% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1381% | -1.1% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00250 | -52.5% | -0.1314% | 1.0% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.00340 | -37.8% | -0.1283% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 51% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.43% against -1.47%).
- Against the market: long side -0.96% a year (Sharpe -0.63), short side -0.49% (Sharpe -0.38; positive = its names lagged the market); long share 66%. Raw: long 6.89%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.56% | -0.45 | 0.32 |
| mid | 24% | -0.35% | -0.30 | 0.32 |
| high | 38% | -0.56% | -0.54 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.038% | -2.6% | 1257 |
| STRP@2013-08-01 |  | -0.038% | 2.6% | 565 |
| SM@2004-01-02 | SM | -0.038% | 2.6% | 2307 |
| PTCT@2013-06-20 | PTCT | 0.037% | -2.5% | 1734 |
| OIS@2004-01-02 | OIS | -0.036% | 2.5% | 2075 |
| ESPR@2013-06-26 | ESPR | 0.033% | -2.2% | 1734 |
| AXSM@2015-11-19 | AXSM | 0.033% | -2.2% | 695 |
| PBYI@2012-10-19 | PBYI | 0.033% | -2.2% | 1839 |
| EQT@2004-01-02 | EQT | 0.032% | -2.2% | 2517 |
| WLT@2004-01-02 | WLT | -0.031% | 2.1% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1968% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1842% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1778% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00133 | 130.0% | -0.1729% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1635% | 1.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00239 | 66.2% | 0.1584% | -1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00150 | 103.9% | 0.1554% | -1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00178 | 84.4% | 0.1503% | -1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00138 | 108.3% | -0.1491% | 1.0% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00267 | -52.9% | -0.1414% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.11 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **10,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
