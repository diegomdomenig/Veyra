# r2_nw7_large_move_no_news_reversal__ctrl_all_vsall_h21

Control for __vsall_h21: every name with |z[k]| >= 2.5, news or not, against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.55 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.82 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.59% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.43 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.33 | 0.14 |
| residual Sharpe after momentum and reversal | 0.55 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.51 |
| rank IC x 100 | 0.15 | 0.24 |
| IC t-stat | 1.54 | 2.23 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.43 |
| Sharpe, gross, best-net half-life | 0.74 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.40 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.74 | **0.55** | -0.12 | 0.26 | 0.31 |
| unsmoothed (h0) | 0.33 | -0.29 | -0.02 | 0.50 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.31 | -0.02 | -0.09 | 0.06 | 0.23 | -0.23 | -0.45 | 0.02 | -0.25 | 0.13 | 0.23 | 0.19 | 0.17 | 0.02 | 0.40 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.33 | -2.07% | 2.71% | 21.5% |
| 2 | -0.23 | 0.59 | -0.58% | 1.84% | 14.6% |
| 5 | -0.01 | 0.71 | -0.01% | 1.39% | 11.0% |
| 10 | 0.10 | 0.74 | 0.21% | 1.06% | 8.4% |
| 20 | 0.10 | 0.63 | 0.18% | 0.79% | 6.3% |
| 40 | -0.06 | 0.37 | -0.11% | 0.61% | 4.8% |
| 60 | -0.15 | 0.23 | -0.32% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.12 | 0.09 | 0.08 | 0.06 | 0.04 | 0.06 | 0.06 | 0.02 | 0.05 | 0.00 | -0.02 | -0.05 | -0.03 | 0.02 | 0.02 | -0.01 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.23 | 1.33 | 1.84 | -0.19 | 2.23 | 1.33 |
| 2013 | -0.20 | -1.18 | -2.27 | -2.93 | -5.28 | -1.18 | -2.27 |
| 2014 | -0.23 | 0.13 | -0.65 | -1.54 | -3.03 | 0.13 | -0.65 |
| 2015 | -0.14 | -0.28 | -1.02 | -0.54 | -2.02 | -0.28 | -1.02 |
| 2016 | 0.37 | 0.67 | -0.12 | 0.06 | -1.40 | 0.67 | -0.12 |
| 2017 | 0.14 | -0.83 | -1.69 | -0.85 | -2.57 | -0.83 | -1.69 |
| 2018 | 0.19 | 0.20 | -0.71 | 1.69 | -0.14 | 0.20 | -0.71 |
| 2019 | 0.13 | 1.25 | 0.50 | -0.34 | -1.87 | 1.25 | 0.50 |
| 2020 | 0.54 | 1.63 | 1.31 | 1.49 | 0.98 | 1.63 | 1.31 |
| 2021 | 0.35 | 2.23 | 1.53 | 1.42 | 0.33 | 2.23 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.74

- Top 1% of name-days: 45% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.63% against 1.51%).
- Against the market: long side 0.93% a year (Sharpe 0.75), short side 0.59% (Sharpe 0.50; positive = its names lagged the market); long share 61%. Raw: long 8.79%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.25% | 0.27 | 0.33 |
| mid | 34% | 0.52% | 0.54 | 0.34 |
| high | 49% | 0.75% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -4.5% | 2285 |
| AVII@2004-01-02 | SRPT | 0.041% | 2.7% | 2328 |
| ANGI@2011-11-17 | ANGI | -0.037% | -2.5% | 2034 |
| PTCT@2013-06-20 | PTCT | 0.036% | 2.4% | 1826 |
| TMSTw@2014-06-19 | TMST | 0.035% | 2.3% | 1174 |
| PBYI@2012-10-19 | PBYI | 0.035% | 2.3% | 1951 |
| MGNX@2013-10-10 | MGNX | -0.029% | -1.9% | 1742 |
| MRTX@2013-07-15 | MRTX | -0.029% | -1.9% | 1112 |
| AERI@2013-10-25 | AERI | 0.027% | 1.8% | 1723 |
| TLRY@2018-07-19 | TLRY | 0.027% | 1.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00142 | 230.9% | -0.3273% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00184 | 172.2% | -0.3173% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00087 | 295.4% | 0.2569% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00144 | 134.8% | -0.1947% | -1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00185 | -92.8% | -0.1712% | -1.1% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00170 | -91.8% | -0.1558% | -1.0% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1536% | -1.0% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00403 | 34.8% | -0.1404% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00130 | 103.9% | -0.1347% | -0.9% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00296 | -45.4% | 0.1343% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -79% of the gross P&L (18% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.10% against 0.89%).
- Against the market: long side 0.57% a year (Sharpe 0.35), short side 0.32% (Sharpe 0.19; positive = its names lagged the market); long share 64%. Raw: long 8.43%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.26% | 0.22 | 0.34 |
| mid | 39% | 0.35% | 0.27 | 0.33 |
| high | 31% | 0.28% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.080% | 9.1% | 1890 |
| OSTK@2004-01-02 | OSTK | -0.054% | -6.1% | 2181 |
| AMC@2013-12-18 | AMC | -0.051% | -5.7% | 1491 |
| MGNX@2013-10-10 | MGNX | -0.046% | -5.2% | 1742 |
| GME@2004-01-02 | GME | -0.045% | -5.1% | 2285 |
| AEL@2004-01-02 | AEL | 0.043% | 4.9% | 2517 |
| WVE@2015-11-11 | WVE | -0.042% | -4.8% | 632 |
| CRC@2014-12-01 | CRC | 0.040% | 4.6% | 943 |
| ANGI@2011-11-17 | ANGI | -0.038% | -4.3% | 2034 |
| MNTA@2004-06-22 |  | 0.038% | 4.3% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00232 | 230.9% | -0.5357% | -6.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00213 | 193.5% | -0.4122% | -4.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00332 | 95.2% | -0.3166% | -3.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00410 | 65.4% | -0.2683% | -3.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00301 | -87.3% | -0.2626% | -3.0% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00147 | 172.2% | -0.2534% | -2.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00201 | 121.7% | 0.2443% | 2.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00284 | 85.3% | -0.2423% | -2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00161 | 134.8% | -0.2165% | -2.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00288 | 74.6% | 0.2145% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.11 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **54,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
