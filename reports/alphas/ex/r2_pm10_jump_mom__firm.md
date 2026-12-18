# r2_pm10_jump_mom__firm

Drop jumps on days the industry itself moved >2 sd.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 15% / 45% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 37% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.06 |
| residual Sharpe after momentum and reversal | 0.14 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.28 |
| rank IC x 100 | -0.05 | 0.00 |
| IC t-stat | -0.55 | 0.03 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.18 |
| Sharpe, gross, best-net half-life | 0.35 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.14** | 0.40 | -0.03 | 0.61 |
| unsmoothed (h0) | -0.06 | -0.06 | 0.22 | -0.14 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | 0.21 | 0.00 | -0.03 | 0.03 | 0.74 | 0.03 | 0.22 | 0.18 | -0.27 | -0.30 | -0.30 | -0.28 | 0.16 | 0.63 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.06 | -1.32% | 0.95% | 7.5% |
| 2 | -0.58 | -0.09 | -1.12% | 0.70% | 5.6% |
| 5 | -0.49 | -0.06 | -0.97% | 0.60% | 4.8% |
| 10 | -0.36 | 0.03 | -0.72% | 0.54% | 4.3% |
| 20 | -0.18 | 0.16 | -0.39% | 0.47% | 3.7% |
| 40 | 0.00 | 0.30 | 0.01% | 0.41% | 3.3% |
| 60 | 0.08 | 0.35 | 0.18% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.06 | -0.06 | -0.07 | -0.06 | -0.05 | -0.02 | -0.04 | -0.03 | -0.02 | -0.02 | -0.03 | -0.05 | -0.05 | -0.05 | -0.04 | -0.02 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.40 | 0.13 | -0.24 | -0.88 | 0.40 | 0.13 |
| 2013 | 0.26 | 1.54 | 1.19 | 1.14 | 0.32 | 1.54 | 1.19 |
| 2014 | 0.05 | 0.30 | -0.03 | 0.60 | -0.03 | 0.30 | -0.03 |
| 2015 | 0.16 | 0.11 | -0.12 | 0.34 | -0.26 | 0.11 | -0.12 |
| 2016 | -0.38 | -1.72 | -2.05 | -1.03 | -1.79 | -1.72 | -2.05 |
| 2017 | 0.06 | 1.08 | 0.81 | 0.93 | 0.22 | 1.08 | 0.81 |
| 2018 | -0.01 | 0.79 | 0.52 | 0.05 | -0.66 | 0.79 | 0.52 |
| 2019 | -0.56 | -0.73 | -1.03 | -1.38 | -2.09 | -0.73 | -1.03 |
| 2020 | -0.14 | 0.04 | -0.19 | -0.65 | -1.10 | 0.04 | -0.19 |
| 2021 | 0.15 | 1.67 | 1.41 | 0.15 | -0.41 | 1.67 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 26% of the gross P&L (15% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.53% against 0.81%).
- Against the market: long side 0.53% a year (Sharpe 0.34), short side 0.32% (Sharpe 0.27; positive = its names lagged the market); long share 62%. Raw: long 8.36%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.14% | 0.16 | 0.34 |
| mid | 39% | 0.32% | 0.28 | 0.34 |
| high | 43% | 0.35% | 0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.111% | 13.7% | 2285 |
| INHX@2004-06-04 |  | 0.058% | 7.2% | 40 |
| PRTA@2012-12-21 | PRTA | 0.058% | 7.2% | 1911 |
| OMI@2004-01-02 | OMI | 0.048% | 5.9% | 2367 |
| MSTR@2004-01-02 | MSTR | 0.046% | 5.7% | 2517 |
| MARA@2014-07-28 | MARA | 0.044% | 5.4% | 251 |
| MAXR@2017-10-10 | MAXR | 0.041% | 5.1% | 756 |
| AVII@2004-01-02 | SRPT | 0.039% | 4.8% | 2328 |
| PTC@2004-01-02 | PAR | -0.039% | -4.8% | 442 |
| DFNS@2020-03-23 | IRNT | -0.039% | -4.8% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00333 | 199.7% | 0.6653% | 8.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00394 | 140.1% | 0.5524% | 6.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00374 | 85.8% | 0.3206% | 4.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00395 | 61.9% | 0.2441% | 3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2432% | -3.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00180 | 134.8% | 0.2424% | 3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00229 | 86.9% | 0.1991% | 2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00185 | 103.9% | 0.1923% | 2.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00309 | 61.9% | 0.1911% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00178 | 92.7% | 0.1655% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 31% of the gross P&L (15% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.30% against -0.12%).
- Against the market: long side 0.10% a year (Sharpe 0.08), short side -0.21% (Sharpe -0.17; positive = its names lagged the market); long share -90%. Raw: long 7.96%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | 0.04% | 0.05 | 0.33 |
| mid | 58% | -0.07% | -0.07 | 0.34 |
| high | 77% | -0.09% | -0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.064% | -54.1% | 2285 |
| APA@2004-01-02 | APA | -0.044% | 37.4% | 2496 |
| IRTC@2016-10-20 | IRTC | 0.044% | -37.3% | 1048 |
| VSTO@2015-02-10 | VSTO | -0.041% | 34.4% | 1491 |
| FLGT@2016-09-29 | FLGT | -0.040% | 33.9% | 442 |
| INHX@2004-06-04 |  | 0.036% | -30.5% | 40 |
| SYNA@2004-01-02 | SYNA | 0.034% | -28.7% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.032% | -26.9% | 2517 |
| TGI@2004-01-02 | TGI | -0.031% | 25.9% | 2517 |
| NLNK@2011-11-11 | NLNK | -0.029% | 24.3% | 1049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00186 | 199.7% | 0.3719% | -31.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00246 | 140.1% | 0.3447% | -29.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2440% | 20.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00130 | 170.8% | -0.2225% | 18.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00246 | 85.8% | 0.2108% | -17.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00216 | -92.8% | 0.2003% | -16.8% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00172 | 103.9% | 0.1784% | -15.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00119 | 134.8% | 0.1608% | -13.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00107 | 146.0% | 0.1564% | -13.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00177 | 87.0% | -0.1542% | 13.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.01 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **6,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
