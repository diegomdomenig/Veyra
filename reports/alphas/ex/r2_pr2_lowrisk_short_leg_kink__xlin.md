# r2_pr2_lowrisk_short_leg_kink__xlin

Main score after removing the linear percentiles of iv63, SMAX, turnover.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1021% / 14% / -117% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.01 |
| residual Sharpe after momentum and reversal | 0.07 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.42 |
| rank IC x 100 | 0.36 | 0.38 |
| IC t-stat | 4.34 | 4.26 |
| P&L t-stat, gross, unsmoothed | -0.44 | -0.03 |
| Sharpe, gross, best-net half-life | 0.15 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.07** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.15 | -0.19 | 0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.00 | -0.37 | 0.20 | -0.06 | -0.27 | -0.00 | -0.09 | 0.14 | 0.13 | -0.08 | 0.01 | 0.24 | 0.12 | 0.00 | 0.31 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.15 | -2.77% | 2.28% | 18.1% |
| 2 | -0.98 | -0.08 | -1.55% | 1.17% | 9.3% |
| 5 | -0.70 | -0.06 | -1.15% | 0.80% | 6.4% |
| 10 | -0.52 | -0.02 | -0.88% | 0.60% | 4.7% |
| 20 | -0.36 | 0.04 | -0.63% | 0.46% | 3.6% |
| 40 | -0.22 | 0.12 | -0.41% | 0.37% | 2.9% |
| 60 | -0.17 | 0.15 | -0.31% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.36 | 0.35 | 0.34 | 0.34 | 0.35 | 0.34 | 0.32 | 0.31 | 0.30 | 0.32 | 0.31 | 0.30 | 0.31 | 0.31 | 0.29 | 0.30 | 0.28 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.51 | 1.06 | 1.71 | -0.52 | 1.51 | 1.06 |
| 2013 | 0.12 | 0.88 | 0.45 | 0.16 | -2.22 | 0.88 | 0.45 |
| 2014 | 0.23 | 0.45 | 0.06 | 0.14 | -2.03 | 0.45 | 0.06 |
| 2015 | -0.02 | -0.32 | -0.71 | -0.54 | -2.47 | -0.32 | -0.71 |
| 2016 | 0.06 | -0.98 | -1.28 | -1.74 | -3.28 | -0.98 | -1.28 |
| 2017 | 0.55 | 1.03 | 0.67 | -0.34 | -2.19 | 1.03 | 0.67 |
| 2018 | 0.19 | -0.32 | -0.72 | -0.36 | -2.50 | -0.32 | -0.72 |
| 2019 | 0.52 | -0.46 | -0.81 | 0.03 | -1.85 | -0.46 | -0.81 |
| 2020 | 0.52 | -0.30 | -0.61 | -0.76 | -2.03 | -0.30 | -0.61 |
| 2021 | 0.88 | 0.57 | 0.39 | 0.54 | -0.42 | 0.57 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -1021% of the gross P&L (14% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.53% against 0.27%).
- Against the market: long side 0.44% a year (Sharpe 0.43), short side -0.19% (Sharpe -0.12; positive = its names lagged the market); long share 176%. Raw: long 8.32%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | -0.30% | -0.29 | 0.30 |
| mid | 250% | 0.68% | 0.59 | 0.34 |
| high | -41% | -0.11% | -0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.066% | -24.3% | 2282 |
| AMD@2004-01-02 | AMD | -0.061% | -22.2% | 1532 |
| STRP@2013-08-01 |  | -0.055% | -20.3% | 519 |
| TSLA@2010-06-29 | TSLA | -0.055% | -20.0% | 2517 |
| BCEI@2011-12-15 |  | 0.054% | 19.8% | 1544 |
| SPWRA@2008-09-30 | SPWR | -0.049% | -18.0% | 2331 |
| TTD@2016-09-21 | TTD | -0.049% | -18.0% | 1024 |
| ADPT@2014-06-25 | ADPT | 0.048% | 17.5% | 396 |
| CWEI@2004-01-02 |  | -0.043% | -15.7% | 1340 |
| CWH@2016-10-07 | CWH | -0.042% | -15.5% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00166 | 151.2% | -0.2516% | -9.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00142 | 168.1% | -0.2381% | -8.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00065 | 295.4% | -0.1931% | -7.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00163 | 103.9% | -0.1688% | -6.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00112 | 145.0% | -0.1619% | -5.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00176 | 88.3% | -0.1556% | -5.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00165 | -92.8% | 0.1533% | 5.6% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00113 | 124.5% | -0.1412% | -5.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00145 | 95.9% | -0.1394% | -5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00158 | 87.7% | -0.1382% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 1110% of the gross P&L (12% of the absolute contributions); top 10 names: 137%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.23%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side -0.29% (Sharpe -0.24; positive = its names lagged the market); long share -13%. Raw: long 7.91%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | -0.43% | -0.45 | 0.32 |
| mid | -205% | 0.48% | 0.44 | 0.34 |
| high | 120% | -0.28% | -0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.051% | 21.8% | 2517 |
| TGI@2004-01-02 | TGI | -0.040% | 17.2% | 2517 |
| TTD@2016-09-21 | TTD | -0.039% | 16.9% | 1024 |
| EXAS@2004-01-02 | EXAS | -0.039% | 16.6% | 2517 |
| CWEI@2004-01-02 |  | -0.039% | 16.6% | 1340 |
| STRP@2013-08-01 |  | -0.038% | 16.3% | 519 |
| AMD@2004-01-02 | AMD | -0.037% | 16.0% | 1532 |
| GME@2004-01-02 | GME | -0.036% | 15.6% | 2285 |
| RNG@2013-09-27 | RNG | 0.036% | -15.6% | 1570 |
| CWH@2016-10-07 | CWH | -0.036% | 15.5% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2069% | 8.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1848% | 7.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1798% | 7.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1776% | -7.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1645% | 7.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00123 | 112.2% | 0.1383% | -5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1294% | 5.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00106 | 120.1% | 0.1276% | -5.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00085 | 145.0% | -0.1238% | 5.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1170% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.49 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **9,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
