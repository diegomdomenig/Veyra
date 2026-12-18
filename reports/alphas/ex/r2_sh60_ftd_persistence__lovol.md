# r2_sh60_ftd_persistence__lovol

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; traded among names with below-median volatility only (mirror).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 14% / -76% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.16 |
| residual Sharpe after momentum and reversal | 0.56 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.36 |
| rank IC x 100 | 0.57 | 0.62 |
| IC t-stat | 3.49 | 3.57 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.49 |
| Sharpe, gross, best-net half-life | 0.39 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.56** | -0.05 | -0.05 | 0.04 |
| unsmoothed (h0) | -0.07 | -0.03 | -0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.00 | -0.20 | -0.18 | 0.27 | -0.58 | -0.12 | 0.08 | -0.06 | -0.01 | 0.15 | 0.10 | 0.13 | 0.03 | -0.23 | 0.44 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.07 | -1.38% | 1.05% | 8.3% |
| 2 | -0.77 | 0.02 | -1.02% | 0.80% | 6.4% |
| 5 | -0.58 | 0.11 | -0.77% | 0.66% | 5.3% |
| 10 | -0.44 | 0.16 | -0.59% | 0.55% | 4.4% |
| 20 | -0.31 | 0.21 | -0.41% | 0.45% | 3.5% |
| 40 | -0.13 | 0.31 | -0.18% | 0.36% | 2.8% |
| 60 | -0.02 | 0.39 | -0.03% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.57 | 0.57 | 0.56 | 0.55 | 0.55 | 0.56 | 0.57 | 0.59 | 0.59 | 0.59 | 0.59 | 0.60 | 0.61 | 0.62 | 0.62 | 0.62 | 0.62 | 0.61 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.95 | 2.12 | 1.61 | 1.35 | 0.24 | 2.12 | 1.61 |
| 2013 | 0.43 | -1.20 | -1.84 | -1.36 | -2.63 | -1.20 | -1.84 |
| 2014 | 0.62 | 0.14 | -0.44 | -1.02 | -2.27 | 0.14 | -0.44 |
| 2015 | 1.10 | 1.99 | 1.45 | 0.81 | -0.35 | 1.99 | 1.45 |
| 2016 | 0.54 | 2.67 | 2.24 | 2.97 | 1.87 | 2.67 | 2.24 |
| 2017 | 0.19 | 0.02 | -0.50 | -0.65 | -1.76 | 0.02 | -0.50 |
| 2018 | 0.30 | 0.35 | -0.14 | 1.08 | -0.03 | 0.35 | -0.14 |
| 2019 | 0.40 | 1.07 | 0.60 | 0.57 | -0.53 | 1.07 | 0.60 |
| 2020 | 0.08 | -1.22 | -1.47 | -1.90 | -2.49 | -1.22 | -1.47 |
| 2021 | 1.05 | 0.07 | -0.31 | -0.78 | -1.64 | 0.07 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -55% of the gross P&L (14% of the absolute contributions); top 10 names: -76%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.55% against 0.54%).
- Against the market: long side 0.19% a year (Sharpe 0.08), short side 0.32% (Sharpe 0.15; positive = its names lagged the market); long share 37%. Raw: long 8.07%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | 1.53% | 0.81 | 0.29 |
| mid | -66% | -0.36% | -0.43 | 0.33 |
| high | -117% | -0.63% | -0.50 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRSN@2004-01-02 | VRSN | -0.055% | -10.1% | 2517 |
| AEL@2004-01-02 | AEL | -0.046% | -8.5% | 2514 |
| PETS@2004-01-23 | PETS | -0.044% | -8.1% | 2517 |
| FII@2004-01-02 | FHI | -0.042% | -7.7% | 2517 |
| NTLI@2004-01-02 |  | -0.040% | -7.4% | 375 |
| ADS@2004-01-02 | ADS | -0.039% | -7.3% | 2517 |
| RMD@2004-01-02 | RMD | -0.037% | -6.8% | 2517 |
| HAS@2004-01-02 | HAS | -0.037% | -6.8% | 2517 |
| LRCX@2004-01-02 | LRCX | -0.036% | -6.6% | 2517 |
| SAM@2004-01-02 | SAM | -0.035% | -6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00421 | -48.4% | 0.2040% | 3.8% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00355 | 47.5% | -0.1688% | -3.1% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | -0.00424 | -38.4% | 0.1629% | 3.0% |  |
| 2020-03-19 | CZR@2012-02-08 | CZR | -0.00364 | 42.6% | -0.1552% | -2.9% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00302 | 50.4% | -0.1525% | -2.8% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.00289 | -48.8% | 0.1409% | 2.6% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00404 | -34.7% | 0.1402% | 2.6% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | -0.00424 | 31.5% | -0.1333% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1244% | -2.3% |  |
| 2018-07-02 | ALV@2004-01-02 | ALV | -0.00412 | -29.0% | 0.1192% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 273% of the gross P&L (13% of the absolute contributions); top 10 names: 400%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.07% against -0.09%).
- Against the market: long side 0.07% a year (Sharpe 0.03), short side -0.23% (Sharpe -0.08; positive = its names lagged the market); long share -44%. Raw: long 7.95%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1078% | 0.94% | 0.61 | 0.27 |
| mid | 471% | -0.41% | -0.49 | 0.34 |
| high | 707% | -0.62% | -0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NYB@2004-01-02 | NYCB | -0.040% | 45.9% | 2321 |
| TER@2004-01-02 | TER | -0.039% | 45.1% | 1264 |
| TIF@2004-01-02 |  | -0.037% | 42.1% | 1754 |
| Q@2013-05-09 | IQV | -0.035% | 40.4% | 1926 |
| MHO@2004-01-02 | MHO | -0.034% | 39.3% | 1058 |
| AEL@2004-01-02 | AEL | -0.033% | 38.0% | 1432 |
| NRG@2004-03-25 | NRG | -0.033% | 37.9% | 1484 |
| RMD@2004-01-02 | RMD | -0.033% | 37.5% | 2120 |
| BMI@2004-01-02 | BMI | -0.032% | 37.0% | 1710 |
| PETS@2004-01-23 | PETS | -0.032% | 36.8% | 897 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00439 | 50.4% | -0.2212% | 25.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.00321 | 48.9% | -0.1569% | 17.9% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | -0.00341 | 43.9% | -0.1494% | 17.1% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00242 | 59.3% | -0.1433% | 16.4% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | -0.00371 | 38.5% | -0.1428% | 16.3% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | -0.00311 | -45.3% | 0.1410% | -16.1% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00280 | -48.4% | 0.1356% | -15.5% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00239 | 51.2% | -0.1227% | 14.0% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | -0.00319 | -38.4% | 0.1225% | -14.0% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | -0.00336 | 36.0% | -0.1209% | 13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.49 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **72,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
