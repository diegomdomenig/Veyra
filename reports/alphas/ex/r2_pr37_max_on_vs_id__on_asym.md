# r2_pr37_max_on_vs_id__on_asym

Minus (overnight MAX + overnight MIN): right-skewed gaps underperform.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.73 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.61 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.59 | 0.53 |
| residual Sharpe after momentum and reversal | 0.88 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.65 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 0.82 | 0.93 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.61 |
| Sharpe, gross, best-net half-life | 0.50 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.11 |
| best-net half-life | 20 | 10 |
| style R² | 0.40 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.72 | **0.88** | -0.16 | 0.07 | 0.23 |
| unsmoothed (h0) | 0.59 | 0.50 | -0.11 | 0.14 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.15 | -0.07 | 0.04 | -0.01 | 0.03 | -0.56 | -0.01 | -0.13 | -0.26 | 0.20 | 0.25 | 0.18 | 0.16 | -0.13 | 0.40 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.59 | -2.04% | 2.74% | 21.7% |
| 2 | -0.39 | 0.72 | -0.63% | 1.53% | 12.2% |
| 5 | -0.16 | 0.72 | -0.26% | 1.19% | 9.4% |
| 10 | -0.06 | 0.65 | -0.10% | 0.96% | 7.6% |
| 20 | -0.05 | 0.50 | -0.09% | 0.75% | 6.0% |
| 40 | -0.10 | 0.32 | -0.20% | 0.59% | 4.7% |
| 60 | -0.12 | 0.24 | -0.26% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.05 | 0.06 | 0.04 | 0.03 | 0.03 | 0.07 | 0.06 | -0.01 | -0.01 | -0.06 | -0.05 | -0.07 | -0.06 | -0.06 | -0.07 | -0.09 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.57 | 0.36 | 1.55 | -1.09 | 1.49 | 0.75 |
| 2013 | -0.07 | -0.63 | -1.88 | -0.91 | -3.55 | -0.79 | -1.56 |
| 2014 | 0.00 | 1.12 | 0.01 | 0.54 | -1.93 | 0.93 | 0.30 |
| 2015 | -0.25 | -0.32 | -1.13 | 0.01 | -1.83 | -0.86 | -1.32 |
| 2016 | 0.12 | 2.38 | 1.38 | 1.90 | -0.39 | 2.37 | 1.79 |
| 2017 | -0.14 | -0.10 | -1.20 | 0.06 | -2.37 | -0.55 | -1.19 |
| 2018 | 0.12 | 1.52 | 0.48 | 1.74 | -0.62 | 1.51 | 0.90 |
| 2019 | 0.27 | 1.38 | 0.41 | 1.09 | -1.13 | 1.97 | 1.36 |
| 2020 | 0.57 | 1.18 | 0.62 | 1.52 | 0.41 | 0.41 | 0.01 |
| 2021 | -0.27 | -0.46 | -1.20 | -1.25 | -2.78 | -0.81 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.72

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.17% against 1.18%).
- Against the market: long side 0.54% a year (Sharpe 0.59), short side 0.64% (Sharpe 0.62; positive = its names lagged the market); long share 46%. Raw: long 8.40%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.10% | 0.12 | 0.34 |
| mid | 50% | 0.59% | 0.72 | 0.34 |
| high | 41% | 0.49% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -4.1% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.036% | 3.0% | 2014 |
| LL@2007-11-09 | LL | 0.034% | 2.8% | 2075 |
| ANGI@2011-11-17 | ANGI | -0.032% | -2.7% | 2034 |
| TDSC@2004-01-02 | DDD | -0.031% | -2.7% | 2434 |
| ATRA@2014-10-16 | ATRA | -0.028% | -2.4% | 1574 |
| ZGNX@2010-11-23 | ZGNX | -0.028% | -2.3% | 1574 |
| ENDP@2004-01-02 | ENDP | -0.027% | -2.3% | 1948 |
| AMC@2013-12-18 | AMC | -0.027% | -2.2% | 1491 |
| ARVN@2018-09-27 | ARVN | -0.026% | -2.2% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00102 | 281.1% | 0.2854% | 2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00123 | 172.2% | -0.2111% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00069 | 295.4% | 0.2037% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1822% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00145 | -92.8% | -0.1346% | -1.1% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00123 | 103.9% | 0.1283% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00131 | 95.1% | -0.1245% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1222% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00083 | 140.1% | 0.1170% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00078 | 134.8% | -0.1049% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.00% against 0.95%).
- Against the market: long side 0.52% a year (Sharpe 0.57), short side 0.42% (Sharpe 0.41; positive = its names lagged the market); long share 55%. Raw: long 8.39%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.02 | 0.34 |
| mid | 49% | 0.47% | 0.55 | 0.34 |
| high | 49% | 0.47% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -6.0% | 2285 |
| ANGI@2011-11-17 | ANGI | -0.033% | -3.5% | 2034 |
| ICPT@2012-10-11 | ICPT | 0.032% | 3.4% | 2014 |
| TLRY@2018-07-19 | TLRY | -0.031% | -3.3% | 588 |
| LL@2007-11-09 | LL | 0.031% | 3.2% | 2075 |
| TDSC@2004-01-02 | DDD | -0.028% | -3.0% | 2434 |
| ATRA@2014-10-16 | ATRA | -0.025% | -2.6% | 1574 |
| SAGE@2014-07-18 | SAGE | -0.024% | -2.6% | 1638 |
| MSTR@2004-01-02 | MSTR | -0.023% | -2.4% | 2517 |
| TALO@2018-05-10 | TALO | -0.023% | -2.4% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00084 | 281.1% | 0.2365% | 2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1840% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1754% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1374% | -1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00146 | -92.8% | -0.1359% | -1.4% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00041 | 295.4% | 0.1225% | 1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00134 | 85.8% | -0.1147% | -1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00106 | 103.9% | 0.1100% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00082 | 130.0% | -0.1067% | -1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 130.4% | 0.1041% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.00 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **19,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
