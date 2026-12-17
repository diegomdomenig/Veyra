# r2_pm2_resid_mom_pca__xpm1

Main with the PM1 main score regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.52** |
| Sharpe, gross, unsmoothed | -0.58 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.51 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.53 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 13% / 4% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.81% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.91% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.52 | -0.29 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.58 | -0.43 |
| residual Sharpe after momentum and reversal | -0.51 | -0.43 |
| Sharpe, gross, returns clipped at ±30% | -0.53 | -0.34 |
| rank IC x 100 | -0.14 | -0.35 |
| IC t-stat | -1.38 | -2.48 |
| P&L t-stat, gross, unsmoothed | -1.83 | -1.40 |
| Sharpe, gross, best-net half-life | -0.52 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.44 |
| best-net half-life | 40 | 60 |
| style R² | 0.13 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.52 | **-0.51** | -0.13 | 0.05 | 0.06 |
| unsmoothed (h0) | -0.58 | -0.52 | -0.14 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.11 | 0.14 | -0.06 | 0.01 | 0.05 | -0.20 | -0.12 | -0.19 | -0.01 | 0.08 | 0.14 | 0.07 | 0.02 | -0.04 | 0.13 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.58 | -2.93% | 1.20% | 9.6% |
| 2 | -0.89 | -0.57 | -2.27% | 0.58% | 4.6% |
| 5 | -0.84 | -0.58 | -2.13% | 0.43% | 3.4% |
| 10 | -0.81 | -0.57 | -2.03% | 0.36% | 2.8% |
| 20 | -0.77 | -0.54 | -1.89% | 0.32% | 2.5% |
| 40 | -0.74 | -0.52 | -1.81% | 0.29% | 2.3% |
| 60 | -0.75 | -0.53 | -1.82% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.14 | -0.15 | -0.16 | -0.17 | -0.17 | -0.19 | -0.19 | -0.18 | -0.18 | -0.18 | -0.17 | -0.17 | -0.18 | -0.18 | -0.18 | -0.17 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -1.34 | -1.66 | -1.04 | -1.91 | -1.34 | -1.66 |
| 2013 | -0.11 | -1.42 | -1.72 | -0.51 | -1.28 | -1.42 | -1.72 |
| 2014 | 0.02 | -0.57 | -0.88 | -0.33 | -1.08 | -0.57 | -0.88 |
| 2015 | -0.40 | -1.31 | -1.51 | -1.50 | -1.98 | -1.31 | -1.51 |
| 2016 | -0.41 | -0.60 | -0.82 | -1.16 | -1.68 | -0.60 | -0.82 |
| 2017 | 0.38 | 1.67 | 1.43 | 1.11 | 0.41 | 1.67 | 1.43 |
| 2018 | 0.08 | -0.62 | -0.93 | -0.19 | -1.16 | -0.62 | -0.93 |
| 2019 | -0.56 | -0.70 | -1.00 | -1.00 | -1.78 | -0.70 | -1.00 |
| 2020 | -0.39 | -1.60 | -1.77 | -1.72 | -2.05 | -1.60 | -1.77 |
| 2021 | 0.20 | 0.79 | 0.62 | 0.62 | 0.17 | 0.79 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.52

- Top 1% of name-days: 43% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -1.27% against -1.27%).
- Against the market: long side -0.91% a year (Sharpe -0.60), short side -0.35% (Sharpe -0.29; positive = its names lagged the market); long share 72%. Raw: long 6.92%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.65% | -0.54 | 0.33 |
| mid | 13% | -0.17% | -0.16 | 0.32 |
| high | 35% | -0.45% | -0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.041% | -3.2% | 1257 |
| ESPR@2004-01-02 | ESPR | 0.036% | -2.9% | 1734 |
| PTCT@2013-06-20 | PTCT | 0.034% | -2.7% | 1734 |
| OIS@2004-01-02 | OIS | -0.034% | 2.7% | 2075 |
| WLT@2004-01-02 | WLT | -0.033% | 2.6% | 670 |
| STRP@2013-08-01 |  | -0.033% | 2.6% | 565 |
| CHK@2004-01-02 | CHK | -0.033% | 2.6% | 1281 |
| IACI@2004-01-02 | IAC | -0.032% | 2.5% | 2495 |
| AXSM@2015-11-19 | AXSM | 0.031% | -2.5% | 695 |
| PLT@2004-01-02 | POLY | -0.031% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00138 | 171.6% | -0.2376% | 1.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00270 | 66.2% | 0.1785% | -1.4% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00306 | -52.9% | -0.1617% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1486% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1379% | 1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00125 | 108.3% | -0.1356% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1336% | -1.1% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.00348 | -37.8% | -0.1316% | 1.0% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00246 | -52.5% | -0.1291% | 1.0% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00266 | -44.4% | -0.1180% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.58

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.43% against -1.48%).
- Against the market: long side -1.01% a year (Sharpe -0.66), short side -0.46% (Sharpe -0.36; positive = its names lagged the market); long share 69%. Raw: long 6.82%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.52% | -0.42 | 0.33 |
| mid | 26% | -0.38% | -0.34 | 0.32 |
| high | 39% | -0.58% | -0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.039% | -2.6% | 1734 |
| STRP@2013-08-01 |  | -0.039% | 2.6% | 565 |
| ARIA@2004-01-02 |  | 0.038% | -2.6% | 1257 |
| OIS@2004-01-02 | OIS | -0.036% | 2.5% | 2075 |
| SM@2004-01-02 | SM | -0.036% | 2.5% | 2307 |
| IACI@2004-01-02 | IAC | -0.036% | 2.4% | 2495 |
| ESPR@2004-01-02 | ESPR | 0.034% | -2.3% | 1734 |
| PBYI@2012-10-19 | PBYI | 0.032% | -2.2% | 1839 |
| EQT@2004-01-02 | EQT | 0.032% | -2.2% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.031% | -2.1% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00118 | 171.6% | -0.2030% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00137 | 130.0% | -0.1775% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1639% | -1.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00243 | 66.2% | 0.1612% | -1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00175 | 84.4% | 0.1476% | -1.0% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00277 | -52.9% | -0.1465% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1442% | 1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00128 | 108.3% | -0.1386% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1370% | 0.9% |  |
| 2021-06-28 | NTLA@2016-05-06 | NTLA | 0.00266 | 50.2% | 0.1334% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.12 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **3,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
