# r2_pr2_lowrisk_short_leg_kink__z

As the main one, z-scored instead of ranked: keeps the kink's shape.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.24 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.44 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -319% / 15% / -43% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.08% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.05 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.05 |
| residual Sharpe after momentum and reversal | 0.24 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.16 |
| rank IC x 100 | 0.35 | 0.79 |
| IC t-stat | 3.01 | 6.17 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.15 |
| Sharpe, gross, best-net half-life | 0.19 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.38 | **0.24** | -0.07 | 0.17 | 0.08 |
| unsmoothed (h0) | 0.36 | 0.13 | -0.05 | 0.23 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.03 | -0.42 | 0.01 | 0.10 | -0.62 | -0.27 | -0.04 | -0.01 | 0.05 | 0.08 | 0.16 | 0.31 | 0.08 | -0.19 | 0.60 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.36 | -1.34% | 1.97% | 15.6% |
| 2 | -0.17 | 0.38 | -0.43% | 1.10% | 8.7% |
| 5 | -0.08 | 0.36 | -0.19% | 0.82% | 6.5% |
| 10 | -0.05 | 0.31 | -0.13% | 0.65% | 5.2% |
| 20 | -0.06 | 0.24 | -0.15% | 0.51% | 4.1% |
| 40 | -0.06 | 0.19 | -0.17% | 0.42% | 3.4% |
| 60 | -0.04 | 0.19 | -0.11% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.32 | 0.32 | 0.33 | 0.32 | 0.31 | 0.31 | 0.30 | 0.26 | 0.24 | 0.22 | 0.19 | 0.18 | 0.18 | 0.19 | 0.17 | 0.16 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.16 | 0.40 | 1.29 | -0.00 | 0.96 | 0.66 |
| 2013 | 0.18 | -0.04 | -0.81 | -0.17 | -1.50 | 0.12 | -0.19 |
| 2014 | 0.01 | 1.26 | 0.45 | 1.15 | -0.23 | 0.82 | 0.53 |
| 2015 | -0.12 | 0.22 | -0.55 | 0.29 | -0.96 | 0.90 | 0.59 |
| 2016 | 0.59 | 0.62 | 0.02 | 0.21 | -0.78 | 0.52 | 0.26 |
| 2017 | 0.42 | -0.01 | -0.65 | -0.13 | -1.20 | 0.47 | 0.21 |
| 2018 | 0.10 | -0.45 | -1.23 | -0.11 | -1.41 | -0.21 | -0.51 |
| 2019 | 0.65 | 1.10 | 0.45 | 1.02 | -0.09 | 0.47 | 0.20 |
| 2020 | 0.40 | -0.16 | -0.51 | 0.07 | -0.47 | -1.31 | -1.49 |
| 2021 | 0.66 | 0.70 | 0.34 | 0.59 | -0.00 | 0.52 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.38

- Top 1% of name-days: -319% of the gross P&L (15% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.07% against 0.92%).
- Against the market: long side 0.58% a year (Sharpe 0.47), short side 0.27% (Sharpe 0.13; positive = its names lagged the market); long share 68%. Raw: long 8.43%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | 1.75% | 0.85 | 0.31 |
| mid | 24% | 0.22% | 0.19 | 0.34 |
| high | -114% | -1.05% | -0.67 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.104% | -11.3% | 2517 |
| AMD@2004-01-02 | AMD | -0.075% | -8.1% | 1532 |
| EXAS@2004-01-02 | EXAS | -0.063% | -6.9% | 2517 |
| CWH@2016-10-07 | CWH | -0.056% | -6.1% | 1024 |
| GPRO@2014-06-26 | GPRO | 0.054% | 5.8% | 1198 |
| NFLX@2004-01-02 | NFLX | -0.053% | -5.8% | 2517 |
| ROKU@2017-09-28 | ROKU | -0.049% | -5.3% | 773 |
| ENPH@2012-03-30 | ENPH | -0.048% | -5.3% | 943 |
| ADPT@2014-06-25 | ADPT | 0.047% | 5.1% | 396 |
| PBF@2012-12-13 | PBF | -0.044% | -4.8% | 1947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00213 | 193.5% | -0.4112% | -4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00184 | 112.2% | 0.2060% | 2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00179 | 112.4% | -0.2009% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1830% | -2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00177 | 97.6% | -0.1733% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1709% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1579% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1559% | 1.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00183 | 84.4% | -0.1545% | -1.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00177 | -86.4% | 0.1528% | 1.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -336% of the gross P&L (14% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.05% against 0.88%).
- Against the market: long side 0.46% a year (Sharpe 0.39), short side 0.35% (Sharpe 0.17; positive = its names lagged the market); long share 57%. Raw: long 8.31%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 1.62% | 0.82 | 0.31 |
| mid | 35% | 0.31% | 0.27 | 0.34 |
| high | -119% | -1.05% | -0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.100% | -11.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.073% | -8.3% | 1532 |
| EXAS@2004-01-02 | EXAS | -0.062% | -7.1% | 2517 |
| CWH@2016-10-07 | CWH | -0.052% | -5.9% | 1024 |
| GPRO@2014-06-26 | GPRO | 0.052% | 5.9% | 1198 |
| ENPH@2012-03-30 | ENPH | -0.049% | -5.6% | 943 |
| NFLX@2004-01-02 | NFLX | -0.048% | -5.5% | 2517 |
| CWEI@2004-01-02 |  | -0.048% | -5.4% | 1340 |
| ROKU@2017-09-28 | ROKU | -0.048% | -5.4% | 773 |
| CROX@2006-02-08 | CROX | -0.045% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00212 | 193.5% | -0.4099% | -4.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00204 | 112.4% | -0.2295% | -2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00173 | 112.2% | 0.1938% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1705% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00172 | 97.6% | -0.1683% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1670% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1569% | 1.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00176 | -86.4% | 0.1517% | 1.7% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1478% | 1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00159 | -92.8% | 0.1471% | 1.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.58 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **1,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
