# r2_pr2_lowrisk_short_leg_kink__xlin

Main score after removing the linear percentiles of iv63, SMAX, turnover.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1064% / 14% / -137% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | 0.06 |
| residual Sharpe after momentum and reversal | 0.07 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.43 |
| rank IC x 100 | 0.36 | 0.38 |
| IC t-stat | 4.35 | 4.30 |
| P&L t-stat, gross, unsmoothed | -0.27 | 0.18 |
| Sharpe, gross, best-net half-life | 0.14 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **0.07** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.09 | -0.14 | 0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.00 | -0.37 | 0.17 | -0.05 | -0.29 | 0.00 | -0.10 | 0.15 | 0.12 | -0.09 | 0.02 | 0.24 | 0.05 | 0.01 | 0.31 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | -0.09 | -2.68% | 2.28% | 18.1% |
| 2 | -0.91 | -0.02 | -1.45% | 1.17% | 9.3% |
| 5 | -0.65 | -0.01 | -1.07% | 0.80% | 6.4% |
| 10 | -0.49 | 0.00 | -0.84% | 0.60% | 4.7% |
| 20 | -0.35 | 0.05 | -0.62% | 0.46% | 3.6% |
| 40 | -0.23 | 0.10 | -0.43% | 0.37% | 2.9% |
| 60 | -0.18 | 0.14 | -0.33% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.36 | 0.34 | 0.35 | 0.35 | 0.35 | 0.33 | 0.33 | 0.31 | 0.30 | 0.32 | 0.31 | 0.30 | 0.30 | 0.31 | 0.29 | 0.29 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 1.16 | 0.72 | 1.54 | -0.70 | 1.16 | 0.72 |
| 2013 | 0.07 | 1.08 | 0.65 | 0.12 | -2.24 | 1.08 | 0.65 |
| 2014 | 0.21 | 0.41 | 0.02 | 0.47 | -1.67 | 0.41 | 0.02 |
| 2015 | 0.02 | -0.15 | -0.53 | -0.34 | -2.23 | -0.15 | -0.53 |
| 2016 | 0.07 | -0.79 | -1.10 | -1.63 | -3.14 | -0.79 | -1.10 |
| 2017 | 0.55 | 0.94 | 0.59 | -0.18 | -2.03 | 0.94 | 0.59 |
| 2018 | 0.20 | -0.15 | -0.56 | -0.07 | -2.21 | -0.15 | -0.56 |
| 2019 | 0.51 | -0.45 | -0.81 | 0.03 | -1.88 | -0.45 | -0.81 |
| 2020 | 0.52 | -0.43 | -0.75 | -0.82 | -2.08 | -0.43 | -0.75 |
| 2021 | 0.89 | 0.45 | 0.27 | 0.50 | -0.45 | 0.45 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: -1064% of the gross P&L (14% of the absolute contributions); top 10 names: -137%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.54% against 0.26%).
- Against the market: long side 0.51% a year (Sharpe 0.49), short side -0.27% (Sharpe -0.17; positive = its names lagged the market); long share 214%. Raw: long 8.36%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -81% | -0.21% | -0.21 | 0.30 |
| mid | 237% | 0.62% | 0.54 | 0.34 |
| high | -55% | -0.14% | -0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.088% | -33.9% | 2328 |
| AMD@2004-01-02 | AMD | -0.062% | -23.7% | 1532 |
| TSLA@2010-06-29 | TSLA | -0.057% | -21.8% | 2517 |
| STRP@2013-08-01 | STRP | -0.056% | -21.3% | 470 |
| SPWRA@2008-09-30 | SPWR | -0.050% | -19.3% | 2331 |
| ADPT@2014-06-25 | ADPT | 0.049% | 18.8% | 396 |
| TTD@2016-09-21 | TTD | -0.049% | -18.8% | 1024 |
| CWEI@2004-01-02 |  | -0.044% | -17.0% | 1340 |
| WLL@2004-01-02 | WLL | 0.044% | 16.8% | 2098 |
| CWH@2016-10-07 | CWH | -0.043% | -16.5% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00147 | 199.7% | -0.2944% | -11.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00166 | 151.2% | -0.2517% | -9.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00139 | 168.1% | -0.2339% | -9.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2041% | -7.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00172 | -92.8% | 0.1596% | 6.1% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00180 | 88.3% | -0.1588% | -6.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00108 | 145.0% | -0.1572% | -6.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00117 | 124.5% | -0.1452% | -5.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00164 | 87.7% | -0.1438% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1410% | -5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 1761% of the gross P&L (12% of the absolute contributions); top 10 names: 221%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against -0.15%).
- Against the market: long side 0.15% a year (Sharpe 0.15), short side -0.32% (Sharpe -0.27; positive = its names lagged the market); long share -85%. Raw: long 8.00%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 227% | -0.34% | -0.36 | 0.31 |
| mid | -326% | 0.48% | 0.44 | 0.34 |
| high | 199% | -0.29% | -0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.053% | 36.0% | 2517 |
| TGI@2004-01-02 | TGI | -0.041% | 27.8% | 2517 |
| CWEI@2004-01-02 |  | -0.040% | 27.1% | 1340 |
| TTD@2016-09-21 | TTD | -0.040% | 26.8% | 1024 |
| STRP@2013-08-01 | STRP | -0.038% | 26.0% | 350 |
| EXAS@2004-01-02 | EXAS | -0.038% | 25.9% | 2517 |
| GME@2004-01-02 | GME | -0.038% | 25.8% | 2285 |
| AMD@2004-01-02 | AMD | -0.038% | 25.6% | 1532 |
| RNG@2013-09-27 | RNG | 0.037% | -25.2% | 1570 |
| CWH@2016-10-07 | CWH | -0.037% | 25.0% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2092% | 14.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00092 | 199.7% | -0.1836% | 12.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1835% | -12.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00121 | 151.2% | -0.1829% | 12.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1599% | 10.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00127 | 112.2% | 0.1427% | -9.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1393% | 9.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00109 | 120.1% | 0.1313% | -8.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00084 | 145.0% | -0.1221% | 8.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00134 | 87.0% | -0.1162% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.45 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **2,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
