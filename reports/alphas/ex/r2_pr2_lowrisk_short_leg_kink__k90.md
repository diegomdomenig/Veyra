# r2_pr2_lowrisk_short_leg_kink__k90

As the main one, kink at 0.9.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.26 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -287% / 13% / -30% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.08 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.08 |
| residual Sharpe after momentum and reversal | 0.26 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.20 |
| rank IC x 100 | 0.26 | 0.56 |
| IC t-stat | 2.44 | 5.51 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.25 |
| Sharpe, gross, best-net half-life | 0.21 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.42 | **0.26** | -0.04 | 0.15 | 0.09 |
| unsmoothed (h0) | 0.41 | 0.17 | -0.03 | 0.19 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.03 | -0.40 | 0.01 | 0.08 | -0.57 | -0.24 | -0.03 | 0.00 | 0.03 | 0.07 | 0.15 | 0.30 | 0.09 | -0.17 | 0.53 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.41 | -1.53% | 2.10% | 16.7% |
| 2 | -0.31 | 0.42 | -0.61% | 1.21% | 9.6% |
| 5 | -0.20 | 0.38 | -0.39% | 0.90% | 7.1% |
| 10 | -0.16 | 0.31 | -0.32% | 0.71% | 5.6% |
| 20 | -0.13 | 0.24 | -0.28% | 0.56% | 4.4% |
| 40 | -0.10 | 0.20 | -0.24% | 0.45% | 3.6% |
| 60 | -0.07 | 0.21 | -0.16% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.25 | 0.24 | 0.26 | 0.24 | 0.24 | 0.22 | 0.20 | 0.19 | 0.19 | 0.16 | 0.15 | 0.13 | 0.14 | 0.15 | 0.12 | 0.13 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.24 | 0.28 | 1.29 | -0.32 | 1.18 | 0.82 |
| 2013 | 0.11 | -0.15 | -1.20 | -0.35 | -2.15 | 0.79 | 0.40 |
| 2014 | -0.09 | 0.37 | -0.68 | 0.46 | -1.29 | 0.27 | -0.09 |
| 2015 | 0.01 | 0.64 | -0.34 | 0.65 | -0.93 | 1.13 | 0.78 |
| 2016 | 0.41 | 0.66 | -0.13 | 0.31 | -0.99 | 0.49 | 0.18 |
| 2017 | 0.59 | 0.78 | -0.07 | 0.83 | -0.58 | 0.63 | 0.32 |
| 2018 | 0.09 | -0.40 | -1.36 | -0.15 | -1.73 | -0.62 | -0.96 |
| 2019 | 0.49 | 0.74 | -0.06 | 0.69 | -0.69 | 0.42 | 0.11 |
| 2020 | 0.26 | 0.04 | -0.43 | 0.22 | -0.51 | -1.25 | -1.47 |
| 2021 | 0.43 | 0.69 | 0.18 | 0.57 | -0.27 | 0.47 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.42

- Top 1% of name-days: -287% of the gross P&L (13% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.97% against 0.84%).
- Against the market: long side 0.39% a year (Sharpe 0.31), short side 0.40% (Sharpe 0.23; positive = its names lagged the market); long share 49%. Raw: long 8.24%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 1.02% | 0.69 | 0.32 |
| mid | 70% | 0.59% | 0.59 | 0.34 |
| high | -90% | -0.76% | -0.61 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.080% | -9.5% | 2517 |
| AMD@2004-01-02 | AMD | -0.064% | -7.5% | 1532 |
| CWH@2016-10-07 | CWH | -0.061% | -7.2% | 1024 |
| TTD@2016-09-21 | TTD | -0.049% | -5.7% | 1024 |
| NFLX@2004-01-02 | NFLX | -0.043% | -5.1% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.043% | 5.1% | 2454 |
| WLL@2004-01-02 | WLL | 0.043% | 5.1% | 2098 |
| KBH@2004-01-02 | KBH | -0.040% | -4.8% | 2517 |
| TGI@2004-01-02 | TGI | -0.040% | -4.7% | 2517 |
| BCEI@2011-12-15 |  | 0.038% | 4.5% | 1544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 230.9% | 0.2299% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2226% | -2.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00108 | 188.8% | 0.2038% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1657% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00143 | 112.2% | 0.1600% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00107 | 146.0% | -0.1569% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1512% | -1.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00065 | 229.0% | -0.1491% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00112 | 130.0% | 0.1461% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00118 | 119.6% | 0.1407% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -268% of the gross P&L (13% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.95% against 0.82%).
- Against the market: long side 0.26% a year (Sharpe 0.21), short side 0.51% (Sharpe 0.29; positive = its names lagged the market); long share 34%. Raw: long 8.10%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.91% | 0.64 | 0.32 |
| mid | 77% | 0.63% | 0.64 | 0.34 |
| high | -88% | -0.72% | -0.60 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.072% | -8.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.059% | -7.3% | 1532 |
| CWH@2016-10-07 | CWH | -0.058% | -7.2% | 1024 |
| TGI@2004-01-02 | TGI | -0.046% | -5.6% | 2517 |
| TTD@2016-09-21 | TTD | -0.044% | -5.4% | 1024 |
| WLL@2004-01-02 | WLL | 0.040% | 4.9% | 2098 |
| NFLX@2004-01-02 | NFLX | -0.039% | -4.8% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.035% | 4.3% | 2454 |
| MU@2004-01-02 | MU | -0.034% | -4.2% | 2517 |
| GPOR@2006-02-28 | GPOR | 0.034% | 4.2% | 1588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2264% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 230.9% | 0.2117% | 2.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00108 | 188.8% | 0.2039% | 2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1652% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00131 | 112.2% | 0.1472% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1463% | -1.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00062 | 229.0% | -0.1426% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00107 | 130.0% | 0.1387% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1362% | 1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00082 | 146.0% | -0.1197% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.46 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **1,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
