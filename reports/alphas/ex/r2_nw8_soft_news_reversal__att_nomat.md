# r2_nw8_soft_news_reversal__att_nomat

As __att without the channel materiality (quiet fixed at its mean): attention only.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.72 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.00 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 1.11% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.77 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.93 | 0.73 |
| residual Sharpe after momentum and reversal | 0.72 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.81 |
| rank IC x 100 | 0.08 | 0.23 |
| IC t-stat | 0.68 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.13 |
| Sharpe, gross, best-net half-life | 0.71 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.00 |
| best-net half-life | 20 | 40 |
| style R² | 0.63 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.72** | -0.03 | 0.76 | 0.89 |
| unsmoothed (h0) | 0.93 | 0.50 | -0.01 | 0.57 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | 0.02 | -0.08 | 0.03 | 0.36 | -0.41 | -0.53 | -0.11 | -0.33 | 0.16 | 0.26 | 0.18 | 0.20 | -0.04 | 0.63 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.86 | 0.93 | -7.14% | 9.20% | 73.0% |
| 2 | -1.16 | 0.96 | -3.53% | 6.19% | 49.2% |
| 5 | -0.55 | 0.92 | -1.72% | 4.35% | 34.5% |
| 10 | -0.21 | 0.88 | -0.66% | 3.18% | 25.3% |
| 20 | -0.08 | 0.71 | -0.24% | 2.29% | 18.2% |
| 40 | -0.09 | 0.47 | -0.31% | 1.65% | 13.1% |
| 60 | -0.13 | 0.34 | -0.46% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | -0.02 | -0.12 | -0.03 | 0.07 | -0.09 | -0.10 | -0.11 | 0.06 | 0.21 | 0.03 | -0.04 | -0.06 | 0.02 | 0.03 | 0.02 | 0.02 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.50 | -1.83 | 3.97 | -3.82 | 2.40 | 1.24 |
| 2013 | 0.25 | 2.40 | -2.56 | 2.25 | -6.55 | 0.71 | -0.80 |
| 2014 | -0.29 | -0.19 | -3.33 | -0.67 | -6.82 | -0.66 | -1.58 |
| 2015 | 0.13 | 0.24 | -2.63 | 0.75 | -4.57 | -0.95 | -1.77 |
| 2016 | -0.41 | -0.62 | -3.70 | -0.33 | -5.89 | 0.36 | -0.68 |
| 2017 | 0.42 | 1.43 | -2.24 | 1.72 | -4.70 | 1.03 | -0.18 |
| 2018 | 0.18 | 1.06 | -2.52 | 1.30 | -4.72 | 0.01 | -1.13 |
| 2019 | -0.68 | -0.39 | -3.66 | -1.20 | -6.98 | 1.74 | 0.61 |
| 2020 | 0.61 | 2.23 | 1.30 | 2.21 | 0.53 | 1.48 | 1.10 |
| 2021 | -0.15 | 1.05 | -0.72 | 0.27 | -2.79 | 1.15 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.96% against 2.91%).
- Against the market: long side 1.53% a year (Sharpe 0.99), short side 1.43% (Sharpe 0.89; positive = its names lagged the market); long share 52%. Raw: long 9.36%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.34% | 0.27 | 0.35 |
| mid | 50% | 1.46% | 1.11 | 0.33 |
| high | 38% | 1.12% | 0.87 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.052% | -1.8% | 2014 |
| VRX@2004-01-02 | BHC | 0.037% | 1.3% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.034% | -1.2% | 2517 |
| BZH@2004-01-02 | BZH | 0.027% | 0.9% | 2307 |
| CWEI@2004-01-02 |  | -0.027% | -0.9% | 1340 |
| GTHX@2017-05-17 | GTHX | -0.026% | -0.9% | 861 |
| SGMS@2004-01-02 | SGMS | -0.025% | -0.9% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.025% | 0.9% | 1342 |
| GCO@2004-01-02 | GCO | 0.024% | 0.8% | 2517 |
| ARVN@2018-09-27 | ARVN | -0.023% | -0.8% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00189 | 281.1% | -0.5326% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1594% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00114 | 140.1% | 0.1591% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1404% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00142 | 95.1% | -0.1347% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1227% | -0.4% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00149 | -78.8% | 0.1177% | 0.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00224 | -51.9% | 0.1162% | 0.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00158 | 71.9% | -0.1140% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00036 | 295.4% | 0.1075% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 20% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.33% against 2.31%).
- Against the market: long side 1.15% a year (Sharpe 0.94), short side 1.18% (Sharpe 0.87; positive = its names lagged the market); long share 49%. Raw: long 9.00%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.76% | 0.71 | 0.36 |
| mid | 45% | 1.05% | 0.93 | 0.33 |
| high | 22% | 0.50% | 0.50 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | -1.9% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.4% | 2014 |
| VRX@2004-01-02 | BHC | 0.031% | 1.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.028% | -1.2% | 2328 |
| WYNw@2006-07-19 | TNL | 0.025% | 1.1% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.023% | -1.0% | 525 |
| KOP@2006-02-01 | KOP | 0.023% | 1.0% | 2517 |
| MUR@2004-01-02 | MUR | 0.023% | 1.0% | 2517 |
| USM@2004-01-02 | USM | 0.023% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.022% | -1.0% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3036% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2204% | -1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00146 | 103.9% | -0.1513% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1448% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1163% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1135% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00057 | 193.5% | 0.1109% | 0.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00109 | 98.0% | -0.1068% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00070 | 140.1% | 0.0987% | 0.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00166 | -51.9% | 0.0860% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.16 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **66,943**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
