# r2_sh60_ftd_persistence__n252

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 252 settlement dates (window curve).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 31% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.22 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.48 | 0.19 |
| residual Sharpe after momentum and reversal | 0.67 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.30 |
| rank IC x 100 | 0.19 | 0.58 |
| IC t-stat | 1.79 | 3.38 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.56 |
| Sharpe, gross, best-net half-life | 0.51 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.67** | -0.10 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.48 | 0.61 | -0.11 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.04 | -0.39 | -0.13 | 0.25 | -0.66 | -0.21 | 0.04 | -0.13 | 0.13 | 0.23 | 0.22 | 0.33 | 0.15 | -0.32 | 0.64 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.48 | 0.26% | 0.47% | 3.7% |
| 2 | 0.17 | 0.47 | 0.35% | 0.37% | 2.9% |
| 5 | 0.19 | 0.47 | 0.38% | 0.33% | 2.6% |
| 10 | 0.19 | 0.47 | 0.39% | 0.30% | 2.4% |
| 20 | 0.21 | 0.48 | 0.41% | 0.29% | 2.3% |
| 40 | 0.23 | 0.50 | 0.45% | 0.28% | 2.2% |
| 60 | 0.23 | 0.51 | 0.46% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.18 | 0.18 | 0.19 | 0.19 | 0.20 | 0.19 | 0.20 | 0.19 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.89 | 1.49 | 2.08 | 1.57 | 1.89 | 1.49 |
| 2013 | 0.05 | -0.35 | -0.73 | -0.54 | -1.04 | -0.35 | -0.73 |
| 2014 | 0.24 | 1.45 | 1.09 | 1.50 | 0.99 | 1.45 | 1.09 |
| 2015 | 0.20 | 1.54 | 1.21 | 1.47 | 1.05 | 1.54 | 1.21 |
| 2016 | 0.91 | 3.05 | 2.75 | 3.17 | 2.77 | 3.05 | 2.75 |
| 2017 | 0.03 | 0.19 | -0.15 | 0.40 | -0.03 | 0.19 | -0.15 |
| 2018 | -0.16 | -0.15 | -0.47 | 0.14 | -0.29 | -0.15 | -0.47 |
| 2019 | 0.04 | 0.48 | 0.13 | 0.57 | 0.12 | 0.48 | 0.13 |
| 2020 | -0.86 | -1.72 | -1.91 | -1.98 | -2.21 | -1.72 | -1.91 |
| 2021 | 0.89 | 1.43 | 1.21 | 1.15 | 0.89 | 1.43 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.95% against 0.99%).
- Against the market: long side 0.89% a year (Sharpe 0.77), short side 0.09% (Sharpe 0.09; positive = its names lagged the market); long share 91%. Raw: long 8.76%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 257% | 2.56% | 0.97 | 0.35 |
| mid | -88% | -0.88% | -0.64 | 0.33 |
| high | -69% | -0.68% | -0.53 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.068% | -6.9% | 2406 |
| PRTA@2012-12-21 | PRTA | 0.053% | 5.3% | 1911 |
| UBNT@2011-10-14 | UI | -0.036% | -3.7% | 2307 |
| GME@2004-01-02 | GME | 0.036% | 3.6% | 2285 |
| CDIS@2004-01-02 | HLX | -0.034% | -3.4% | 1968 |
| ENSG@2007-11-09 | ENSG | 0.032% | 3.3% | 2416 |
| SEDG@2015-03-26 | SEDG | -0.031% | -3.1% | 1449 |
| HEES@2006-01-31 | HEES | 0.031% | 3.1% | 2412 |
| REGN@2004-01-02 | REGN | 0.029% | 3.0% | 2517 |
| CD@2004-01-02 | CAR | -0.029% | -2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00132 | 145.0% | 0.1920% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1750% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00097 | 172.2% | 0.1676% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00130 | 119.6% | 0.1552% | 1.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00204 | 68.7% | 0.1401% | 1.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00151 | 81.1% | 0.1225% | 1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00145 | 84.2% | 0.1218% | 1.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00122 | 89.7% | 0.1093% | 1.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00184 | 55.7% | 0.1025% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00089 | 110.5% | -0.0980% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 28% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.00% against 0.98%).
- Against the market: long side 0.84% a year (Sharpe 0.71), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 8.72%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 262% | 2.56% | 0.99 | 0.35 |
| mid | -81% | -0.80% | -0.62 | 0.33 |
| high | -80% | -0.79% | -0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.070% | -7.2% | 2406 |
| PRTA@2012-12-21 | PRTA | 0.049% | 5.0% | 1911 |
| ITCI@2014-01-31 | ITCI | -0.038% | -3.9% | 1595 |
| CDIS@2004-01-02 | HLX | -0.037% | -3.7% | 1968 |
| ENSG@2007-11-09 | ENSG | 0.032% | 3.2% | 2416 |
| UBNT@2011-10-14 | UI | -0.030% | -3.1% | 2307 |
| EHTH@2006-10-13 | EHTH | 0.030% | 3.1% | 1723 |
| SEDG@2015-03-26 | SEDG | -0.029% | -3.0% | 1449 |
| LCC@2005-09-27 | AAL | -0.027% | -2.8% | 2516 |
| RUN@2015-08-05 | RUN | -0.027% | -2.8% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00143 | 119.6% | 0.1716% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1616% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1566% | -1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00145 | 84.2% | 0.1218% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1193% | 1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00144 | 83.0% | 0.1193% | 1.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00158 | 68.7% | 0.1085% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1015% | 1.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00124 | 81.1% | 0.1007% | 1.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00168 | 55.7% | 0.0937% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.17 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **72,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
