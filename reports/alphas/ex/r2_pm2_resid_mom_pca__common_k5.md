# r2_pm2_resid_mom_pca__common_k5

PCA factor part (lr - residual), 12-1 T-stat, 5 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 1.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.49 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.49 |
| residual Sharpe after momentum and reversal | 0.57 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.53 |
| rank IC x 100 | 0.40 | 0.76 |
| IC t-stat | 2.63 | 3.22 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.51 |
| Sharpe, gross, best-net half-life | 0.64 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.32 |
| best-net half-life | 5 | 2 |
| style R² | 0.28 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.64 | **0.57** | 0.39 | -0.04 | 0.25 |
| unsmoothed (h0) | 0.64 | 0.55 | 0.39 | -0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | -0.13 | 0.04 | 0.02 | -0.10 | 0.41 | 0.07 | 0.17 | 0.17 | -0.19 | -0.23 | -0.17 | -0.08 | 0.06 | 0.28 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.64 | 0.90% | 1.11% | 8.8% |
| 2 | 0.41 | 0.64 | 1.45% | 0.56% | 4.4% |
| 5 | 0.44 | 0.64 | 1.55% | 0.43% | 3.4% |
| 10 | 0.42 | 0.59 | 1.45% | 0.37% | 2.9% |
| 20 | 0.34 | 0.51 | 1.18% | 0.33% | 2.7% |
| 40 | 0.28 | 0.44 | 0.95% | 0.32% | 2.5% |
| 60 | 0.27 | 0.44 | 0.94% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.39 | 0.41 | 0.41 | 0.41 | 0.41 | 0.42 | 0.44 | 0.44 | 0.43 | 0.44 | 0.42 | 0.41 | 0.41 | 0.43 | 0.43 | 0.42 | 0.41 | 0.39 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.39 | 0.07 | 0.25 | -0.30 | 0.41 | 0.14 |
| 2013 | 0.38 | 1.46 | 1.17 | 1.38 | 0.90 | 1.57 | 1.33 |
| 2014 | 0.02 | 0.39 | 0.07 | 0.54 | -0.01 | 0.21 | -0.05 |
| 2015 | 1.56 | 1.91 | 1.75 | 1.86 | 1.61 | 1.95 | 1.82 |
| 2016 | 0.28 | 0.64 | 0.38 | 0.80 | 0.36 | 0.47 | 0.25 |
| 2017 | -0.02 | -0.70 | -0.99 | -0.61 | -1.07 | -0.75 | -0.99 |
| 2018 | 0.18 | 1.03 | 0.62 | 1.13 | 0.39 | 1.03 | 0.71 |
| 2019 | 0.88 | 0.28 | 0.02 | 0.25 | -0.20 | 0.24 | 0.02 |
| 2020 | 0.59 | 1.43 | 1.26 | 1.30 | 1.05 | 1.42 | 1.27 |
| 2021 | -0.02 | -0.48 | -0.65 | -0.48 | -0.75 | -0.41 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.64

- Top 1% of name-days: 57% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.26% against 2.26%).
- Against the market: long side 0.75% a year (Sharpe 0.41), short side 1.48% (Sharpe 0.67; positive = its names lagged the market); long share 34%. Raw: long 8.62%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.59% | 0.45 | 0.33 |
| mid | 30% | 0.68% | 0.47 | 0.33 |
| high | 44% | 0.99% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.055% | -2.4% | 1068 |
| OLG@2004-01-02 | BRS | 0.046% | 2.0% | 1742 |
| FLGT@2016-09-29 | FLGT | 0.046% | 2.0% | 442 |
| PTC@2004-01-02 | PAR | 0.044% | 1.9% | 442 |
| KRA@2009-12-17 | KRA | -0.041% | -1.8% | 2517 |
| AMC@2013-12-18 | AMC | 0.040% | 1.8% | 1398 |
| TROX@2012-06-18 | TROX | 0.040% | 1.8% | 1502 |
| DXCM@2005-04-14 | DXCM | 0.040% | 1.8% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.038% | 1.7% | 336 |
| CVNA@2017-04-28 | CVNA | 0.038% | 1.7% | 768 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00077 | 295.4% | -0.2268% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00195 | 103.9% | -0.2026% | -0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00300 | 66.2% | -0.1987% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00194 | 95.2% | 0.1846% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00334 | -52.9% | 0.1768% | 0.8% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00320 | 53.2% | 0.1705% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1688% | -0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00211 | 72.9% | 0.1539% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00108 | 140.1% | -0.1516% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00167 | 84.4% | -0.1405% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 53% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.25% against 2.25%).
- Against the market: long side 0.79% a year (Sharpe 0.43), short side 1.43% (Sharpe 0.64; positive = its names lagged the market); long share 36%. Raw: long 8.67%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.58% | 0.44 | 0.33 |
| mid | 29% | 0.65% | 0.44 | 0.33 |
| high | 45% | 1.02% | 0.64 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.057% | -2.5% | 1068 |
| OLG@2004-01-02 | BRS | 0.048% | 2.1% | 1742 |
| FLGT@2016-09-29 | FLGT | 0.047% | 2.1% | 442 |
| PTC@2004-01-02 | PAR | 0.044% | 2.0% | 442 |
| DXCM@2005-04-14 | DXCM | 0.043% | 1.9% | 2517 |
| TROX@2012-06-18 | TROX | 0.042% | 1.9% | 1502 |
| KRA@2009-12-17 | KRA | -0.042% | -1.9% | 2517 |
| LXU@2004-01-02 | LXU | 0.040% | 1.8% | 1592 |
| NFLX@2004-01-02 | NFLX | -0.040% | -1.8% | 2517 |
| AMC@2013-12-18 | AMC | 0.039% | 1.7% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00222 | 103.9% | -0.2307% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2188% | -1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00312 | 66.2% | -0.2067% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00206 | 95.2% | 0.1962% | 0.9% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00324 | 53.2% | 0.1723% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00325 | -52.9% | 0.1720% | 0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00214 | 72.9% | 0.1563% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00108 | 140.1% | -0.1515% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00147 | 97.6% | 0.1431% | 0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00170 | 84.4% | -0.1430% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.30 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **9,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
