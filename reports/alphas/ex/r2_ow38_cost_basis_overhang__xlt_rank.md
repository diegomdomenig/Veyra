# r2_ow38_cost_basis_overhang__xlt_rank

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, rank transform.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.29 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.34 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.86 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 0.98 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 0.96 |
| residual Sharpe after momentum and reversal | 1.29 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.04 |
| rank IC x 100 | 0.20 | 0.37 |
| IC t-stat | 2.74 | 3.81 |
| P&L t-stat, gross, unsmoothed | 3.41 | 2.78 |
| Sharpe, gross, best-net half-life | 1.28 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 | 0.64 |
| best-net half-life | 40 | 20 |
| style R² | 0.14 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.30 | **1.29** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.17 | 1.01 | 0.02 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.12 | 0.07 | -0.06 | -0.24 | 0.04 | 0.04 | -0.01 | 0.10 | -0.21 | -0.10 | 0.02 | -0.04 | -0.03 | 0.14 | 0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 1.17 | 0.17% | 1.16% | 9.2% |
| 2 | 0.58 | 1.21 | 0.76% | 0.58% | 4.6% |
| 5 | 0.69 | 1.22 | 0.89% | 0.43% | 3.4% |
| 10 | 0.78 | 1.26 | 0.98% | 0.36% | 2.9% |
| 20 | 0.84 | 1.30 | 1.05% | 0.32% | 2.5% |
| 40 | 0.85 | 1.28 | 1.05% | 0.29% | 2.3% |
| 60 | 0.83 | 1.26 | 1.02% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.22 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.24 | 0.24 | 0.22 | 0.22 | 0.24 | 0.24 | 0.26 | 0.26 | 0.27 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.38 | -0.11 | 0.35 | -0.73 | 0.59 | 0.14 |
| 2013 | 0.09 | 0.84 | 0.32 | 0.61 | -0.69 | 0.96 | 0.47 |
| 2014 | 0.55 | 2.85 | 2.31 | 2.95 | 1.59 | 2.39 | 1.89 |
| 2015 | 0.19 | 1.10 | 0.58 | 0.01 | -1.29 | 1.38 | 0.87 |
| 2016 | -0.16 | 2.00 | 1.55 | 1.93 | 0.80 | 1.95 | 1.51 |
| 2017 | -0.27 | 0.82 | 0.32 | -0.06 | -1.29 | 1.00 | 0.52 |
| 2018 | 0.11 | 0.66 | 0.16 | 0.07 | -1.13 | 0.60 | 0.12 |
| 2019 | 0.21 | 0.89 | 0.45 | 0.74 | -0.46 | 1.03 | 0.60 |
| 2020 | 0.50 | 1.07 | 0.66 | 2.61 | 1.83 | 0.60 | 0.21 |
| 2021 | 0.65 | 2.28 | 1.93 | 1.54 | 0.82 | 2.43 | 2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.30

- Top 1% of name-days: 41% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 1.61% against 1.62%).
- Against the market: long side 0.84% a year (Sharpe 1.00), short side 0.79% (Sharpe 0.87; positive = its names lagged the market); long share 51%. Raw: long 8.70%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.42% | 0.51 | 0.34 |
| mid | 39% | 0.64% | 0.82 | 0.33 |
| high | 35% | 0.56% | 0.73 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.046% | 2.9% | 1948 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 2.4% | 2331 |
| NFLX@2004-01-02 | NFLX | 0.038% | 2.4% | 2517 |
| CWEI@2004-01-02 |  | 0.038% | 2.4% | 1340 |
| SDRL@2010-04-15 | SDRL | -0.036% | -2.2% | 828 |
| ENPH@2012-03-30 | ENPH | -0.035% | -2.2% | 862 |
| MU@2004-01-02 | MU | 0.034% | 2.1% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.034% | -2.1% | 1394 |
| BCEI@2011-12-15 |  | -0.033% | -2.1% | 1075 |
| SVU@2004-01-02 |  | 0.033% | 2.1% | 1220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00186 | 199.7% | 0.3714% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1865% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1715% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00146 | 112.2% | 0.1637% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00149 | 108.0% | 0.1612% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00108 | 146.0% | 0.1582% | 1.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00153 | 95.9% | 0.1467% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00112 | 121.7% | 0.1362% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00074 | 172.2% | -0.1274% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1252% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.54% against 1.58%).
- Against the market: long side 1.08% a year (Sharpe 1.04), short side 0.51% (Sharpe 0.51; positive = its names lagged the market); long share 68%. Raw: long 8.96%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.42% | 0.48 | 0.34 |
| mid | 39% | 0.61% | 0.71 | 0.33 |
| high | 35% | 0.55% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.055% | 3.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.049% | 3.1% | 2331 |
| MDP@2004-01-02 |  | 0.045% | 2.8% | 2498 |
| SAGE@2014-07-18 | SAGE | 0.044% | 2.8% | 1118 |
| WLT@2004-01-02 | WLT | -0.041% | -2.6% | 670 |
| SVU@2004-01-02 |  | 0.039% | 2.5% | 1213 |
| NFLX@2004-01-02 | NFLX | 0.037% | 2.3% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.037% | 2.3% | 1948 |
| ADS@2004-01-02 | ADS | 0.036% | 2.3% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.035% | -2.2% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00169 | 199.7% | 0.3385% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00143 | 146.0% | 0.2081% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00144 | 112.2% | 0.1612% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00122 | 130.0% | 0.1587% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00120 | 121.7% | 0.1462% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1441% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00099 | 145.0% | -0.1433% | -0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00149 | 95.9% | 0.1429% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00126 | 108.0% | 0.1357% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1230% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **36,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
