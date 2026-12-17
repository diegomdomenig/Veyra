# r2_pm2_resid_mom_pca__common

T-stat of the PCA factor part (lr - residual), 12-1: the other side of the split.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 15% / 14% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 1.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.41 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.41 |
| residual Sharpe after momentum and reversal | 0.46 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.46 |
| rank IC x 100 | 0.46 | 0.83 |
| IC t-stat | 3.22 | 3.70 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.28 |
| Sharpe, gross, best-net half-life | 0.55 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.25 |
| best-net half-life | 10 | 5 |
| style R² | 0.34 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.56 | **0.46** | 0.42 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.55 | 0.40 | 0.43 | 0.00 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | -0.12 | 0.08 | -0.01 | -0.09 | 0.50 | 0.07 | 0.26 | 0.15 | -0.16 | -0.22 | -0.16 | -0.06 | 0.11 | 0.34 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.55 | 0.46% | 1.14% | 9.1% |
| 2 | 0.31 | 0.56 | 1.05% | 0.57% | 4.5% |
| 5 | 0.36 | 0.56 | 1.19% | 0.43% | 3.4% |
| 10 | 0.36 | 0.55 | 1.20% | 0.37% | 2.9% |
| 20 | 0.34 | 0.52 | 1.09% | 0.33% | 2.6% |
| 40 | 0.32 | 0.50 | 1.02% | 0.31% | 2.5% |
| 60 | 0.32 | 0.50 | 1.02% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.45 | 0.46 | 0.47 | 0.48 | 0.49 | 0.48 | 0.49 | 0.50 | 0.48 | 0.49 | 0.47 | 0.46 | 0.46 | 0.47 | 0.47 | 0.46 | 0.45 | 0.43 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.42 | 0.10 | 0.12 | -0.55 | 0.49 | 0.19 |
| 2013 | 0.44 | 0.95 | 0.65 | 0.82 | 0.22 | 1.03 | 0.75 |
| 2014 | 0.29 | 0.37 | 0.07 | 0.62 | 0.01 | 0.23 | -0.05 |
| 2015 | 1.59 | 2.01 | 1.86 | 1.93 | 1.64 | 2.02 | 1.88 |
| 2016 | 0.26 | 0.25 | 0.03 | 0.44 | 0.00 | 0.20 | -0.00 |
| 2017 | 0.07 | -0.01 | -0.28 | 0.09 | -0.47 | -0.10 | -0.35 |
| 2018 | -0.07 | -0.12 | -0.47 | -0.29 | -1.06 | -0.03 | -0.33 |
| 2019 | 0.83 | 0.60 | 0.37 | 0.64 | 0.15 | 0.47 | 0.27 |
| 2020 | 0.66 | 1.23 | 1.08 | 1.28 | 1.02 | 1.14 | 1.00 |
| 2021 | 0.13 | -0.37 | -0.52 | -0.46 | -0.74 | -0.28 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.56

- Top 1% of name-days: 41% of the gross P&L (15% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.92% against 1.87%).
- Against the market: long side 0.50% a year (Sharpe 0.27), short side 1.34% (Sharpe 0.68; positive = its names lagged the market); long share 27%. Raw: long 8.35%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.65% | 0.49 | 0.34 |
| mid | 32% | 0.60% | 0.44 | 0.33 |
| high | 33% | 0.62% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.048% | 2.5% | 442 |
| TROX@2012-06-18 | TROX | 0.047% | 2.5% | 1502 |
| PBYI@2012-10-19 | PBYI | -0.044% | -2.4% | 1839 |
| IACI@2004-01-02 | IAC | 0.044% | 2.4% | 2495 |
| OSTK@2004-01-02 | OSTK | 0.044% | 2.3% | 2181 |
| PLT@2004-01-02 | POLY | 0.042% | 2.3% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.042% | 2.3% | 674 |
| STRP@2013-08-01 |  | 0.042% | 2.2% | 565 |
| GMCR@2004-01-02 |  | -0.039% | -2.1% | 1068 |
| IPOA@2017-09-29 | SPCE | 0.038% | 2.1% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00091 | 295.4% | -0.2689% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00150 | 171.6% | 0.2578% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1900% | -1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00258 | 66.2% | -0.1706% | -0.9% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00276 | -55.6% | 0.1535% | 0.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00211 | -72.3% | 0.1525% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00281 | -52.9% | 0.1486% | 0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1447% | -0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00198 | 72.9% | 0.1442% | 0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00169 | 84.4% | -0.1421% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 41% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.90% against 1.85%).
- Against the market: long side 0.52% a year (Sharpe 0.28), short side 1.30% (Sharpe 0.65; positive = its names lagged the market); long share 28%. Raw: long 8.37%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.61% | 0.46 | 0.34 |
| mid | 29% | 0.54% | 0.39 | 0.33 |
| high | 38% | 0.70% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.052% | -2.8% | 1839 |
| FLGT@2016-09-29 | FLGT | 0.051% | 2.7% | 442 |
| TROX@2012-06-18 | TROX | 0.049% | 2.7% | 1502 |
| GMCR@2004-01-02 |  | -0.048% | -2.6% | 1068 |
| IACI@2004-01-02 | IAC | 0.044% | 2.4% | 2495 |
| OSTK@2004-01-02 | OSTK | 0.042% | 2.3% | 2181 |
| PLT@2004-01-02 | POLY | 0.042% | 2.3% | 2517 |
| ANGI@2011-11-17 | ANGI | 0.040% | 2.2% | 1901 |
| OMI@2004-01-02 | OMI | -0.040% | -2.2% | 2367 |
| FSLR@2006-11-17 | FSLR | -0.040% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00097 | 295.4% | -0.2878% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00145 | 171.6% | 0.2485% | 1.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00278 | 66.2% | -0.1838% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00106 | 168.1% | 0.1785% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1584% | -0.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00216 | -72.3% | 0.1560% | 0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00210 | 72.9% | 0.1530% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00281 | -52.9% | 0.1489% | 0.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00293 | 50.7% | -0.1484% | -0.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00288 | 47.2% | -0.1359% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.39 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **3,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
