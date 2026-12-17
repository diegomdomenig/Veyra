# r2_pa3_voltime_resid_s__sqrt

PA3 with the weight (Vbar / dv)^0.5, clipped to [1/3, 3]: half-strength trading time.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.24 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.52 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.33 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.25 | 1.12 |
| residual Sharpe after momentum and reversal | 1.24 | 1.23 |
| Sharpe, gross, returns clipped at ±30% | 1.52 | 1.41 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.49 | 1.54 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.16 |
| Sharpe, gross, best-net half-life | 1.26 | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.49 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.44 | **1.24** | -0.01 | 0.24 | 0.32 |
| unsmoothed (h0) | 1.25 | 1.00 | 0.01 | 0.27 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.30 | 0.00 | -0.10 | 0.05 | 0.16 | -0.10 | -0.43 | 0.01 | -0.19 | 0.06 | 0.15 | 0.13 | 0.04 | -0.02 | 0.28 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 1.25 | -2.40% | 4.33% | 34.4% |
| 2 | 0.06 | 1.44 | 0.09% | 1.98% | 15.7% |
| 5 | 0.34 | 1.39 | 0.53% | 1.41% | 11.2% |
| 10 | 0.39 | 1.26 | 0.63% | 1.16% | 9.2% |
| 20 | 0.37 | 1.09 | 0.63% | 0.99% | 7.9% |
| 40 | 0.31 | 0.91 | 0.57% | 0.86% | 6.9% |
| 60 | 0.27 | 0.81 | 0.54% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.15 | 0.19 | 0.19 | 0.19 | 0.16 | 0.14 | 0.14 | 0.12 | 0.14 | 0.14 | 0.08 | 0.07 | 0.02 | 0.05 | 0.04 | 0.04 | -0.02 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.38 | -0.59 | 1.37 | -2.79 | 1.86 | 0.71 |
| 2013 | 0.26 | 1.27 | -1.11 | 1.49 | -3.32 | 0.74 | -0.72 |
| 2014 | 0.33 | 1.02 | -0.75 | 0.95 | -2.55 | -0.32 | -1.36 |
| 2015 | 0.18 | 1.69 | -0.24 | 1.89 | -1.90 | 0.18 | -0.97 |
| 2016 | -0.15 | 0.60 | -0.99 | 0.09 | -3.17 | 1.47 | 0.44 |
| 2017 | 0.42 | 2.27 | 0.06 | 2.11 | -2.56 | 3.07 | 1.74 |
| 2018 | 0.32 | 2.15 | 0.43 | 2.85 | -0.59 | 0.77 | -0.33 |
| 2019 | -0.39 | 0.22 | -1.67 | -0.59 | -4.49 | 0.97 | -0.15 |
| 2020 | 0.15 | 1.69 | 1.01 | 1.45 | 0.23 | 1.56 | 1.12 |
| 2021 | 0.09 | 2.85 | 1.66 | 2.23 | -0.05 | 2.86 | 2.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.44

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 2.36% against 2.33%).
- Against the market: long side 1.15% a year (Sharpe 1.34), short side 1.17% (Sharpe 1.36; positive = its names lagged the market); long share 50%. Raw: long 9.00%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.70% | 0.84 | 0.34 |
| mid | 41% | 0.95% | 1.17 | 0.33 |
| high | 29% | 0.68% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 1.6% | 2050 |
| TGI@2004-01-02 | TGI | 0.033% | 1.4% | 2510 |
| PRTA@2012-12-21 | PRTA | -0.028% | -1.2% | 1928 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.2% | 2329 |
| SNTA@2007-02-06 | MDGL | 0.028% | 1.2% | 1312 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.2% | 2013 |
| SMTC@2004-01-02 | SMTC | 0.027% | 1.2% | 2474 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.2% | 1616 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.1% | 983 |
| TLRY@2018-07-19 | TLRY | 0.025% | 1.1% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00097 | 281.1% | -0.2737% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00084 | 229.0% | -0.1914% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1445% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1362% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1309% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1299% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1215% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00101 | 112.2% | -0.1134% | -0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00146 | 76.2% | 0.1114% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00074 | 146.0% | 0.1080% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.25% against 2.18%).
- Against the market: long side 1.12% a year (Sharpe 1.21), short side 1.07% (Sharpe 1.16; positive = its names lagged the market); long share 51%. Raw: long 8.97%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.76% | 0.90 | 0.34 |
| mid | 33% | 0.72% | 0.86 | 0.33 |
| high | 32% | 0.70% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.035% | 1.6% | 2318 |
| INSM@2004-01-02 | INSM | 0.034% | 1.6% | 2037 |
| NVAX@2004-01-02 | NVAX | 0.032% | 1.5% | 968 |
| SNTA@2007-02-06 | MDGL | 0.031% | 1.4% | 1281 |
| TGI@2004-01-02 | TGI | 0.029% | 1.3% | 2471 |
| SNCR@2006-06-15 | SNCR | -0.027% | -1.2% | 1598 |
| ICPT@2004-01-02 | ICPT | -0.026% | -1.2% | 2005 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.2% | 2422 |
| TEX@2004-01-02 | TEX | 0.025% | 1.1% | 2474 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.1% | 1908 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00093 | 281.1% | -0.2609% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00072 | 229.0% | -0.1644% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1514% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1376% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1329% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1221% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1111% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00064 | 171.6% | 0.1104% | 0.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00143 | 76.6% | 0.1095% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00074 | 146.0% | 0.1084% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **2,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
