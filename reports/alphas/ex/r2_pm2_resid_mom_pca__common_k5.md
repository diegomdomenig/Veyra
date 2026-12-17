# r2_pm2_resid_mom_pca__common_k5

PCA factor part (lr - residual), 12-1 T-stat, 5 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.62 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 15% / 7% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 1.65% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.52 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.52 |
| residual Sharpe after momentum and reversal | 0.62 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.56 |
| rank IC x 100 | 0.41 | 0.79 |
| IC t-stat | 2.69 | 3.29 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.60 |
| Sharpe, gross, best-net half-life | 0.68 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.35 |
| best-net half-life | 5 | 2 |
| style R² | 0.29 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.62** | 0.40 | -0.04 | 0.27 |
| unsmoothed (h0) | 0.68 | 0.60 | 0.40 | -0.03 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.20 | -0.13 | 0.03 | 0.02 | -0.07 | 0.43 | 0.08 | 0.19 | 0.16 | -0.12 | -0.23 | -0.18 | -0.05 | 0.08 | 0.29 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.68 | 1.08% | 1.10% | 8.7% |
| 2 | 0.46 | 0.69 | 1.63% | 0.56% | 4.4% |
| 5 | 0.49 | 0.68 | 1.71% | 0.43% | 3.4% |
| 10 | 0.46 | 0.63 | 1.61% | 0.37% | 2.9% |
| 20 | 0.38 | 0.55 | 1.34% | 0.33% | 2.6% |
| 40 | 0.32 | 0.48 | 1.11% | 0.31% | 2.5% |
| 60 | 0.31 | 0.47 | 1.08% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.40 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.45 | 0.45 | 0.44 | 0.44 | 0.43 | 0.43 | 0.43 | 0.44 | 0.43 | 0.43 | 0.41 | 0.40 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.46 | 0.13 | 0.30 | -0.28 | 0.49 | 0.20 |
| 2013 | 0.42 | 1.59 | 1.30 | 1.54 | 1.06 | 1.67 | 1.43 |
| 2014 | 0.01 | 0.28 | -0.04 | 0.45 | -0.09 | 0.10 | -0.17 |
| 2015 | 1.49 | 1.85 | 1.69 | 1.80 | 1.55 | 1.90 | 1.76 |
| 2016 | 0.25 | 0.62 | 0.36 | 0.79 | 0.35 | 0.44 | 0.22 |
| 2017 | -0.02 | -0.67 | -0.95 | -0.58 | -1.04 | -0.72 | -0.96 |
| 2018 | 0.19 | 1.10 | 0.71 | 1.19 | 0.50 | 1.11 | 0.80 |
| 2019 | 0.96 | 0.55 | 0.30 | 0.54 | 0.10 | 0.51 | 0.30 |
| 2020 | 0.61 | 1.50 | 1.34 | 1.36 | 1.11 | 1.49 | 1.35 |
| 2021 | -0.00 | -0.47 | -0.64 | -0.47 | -0.74 | -0.41 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: 58% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.42% against 2.43%).
- Against the market: long side 0.78% a year (Sharpe 0.42), short side 1.63% (Sharpe 0.74; positive = its names lagged the market); long share 32%. Raw: long 8.62%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.53% | 0.40 | 0.33 |
| mid | 32% | 0.78% | 0.54 | 0.33 |
| high | 46% | 1.12% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.055% | -2.3% | 1068 |
| OLG@2004-01-02 | BRS | 0.048% | 2.0% | 1742 |
| FLGT@2016-09-29 | FLGT | 0.047% | 1.9% | 442 |
| PTC@2004-01-02 | PAR | 0.042% | 1.7% | 442 |
| AMC@2013-12-18 | AMC | 0.042% | 1.7% | 1398 |
| KRA@2009-12-17 | KRA | -0.040% | -1.7% | 2517 |
| TROX@2012-06-18 | TROX | 0.040% | 1.7% | 1502 |
| ESPR@2004-01-02 | ESPR | -0.040% | -1.7% | 1734 |
| DXCM@2005-04-14 | DXCM | 0.040% | 1.7% | 2517 |
| APPY@2007-08-28 | RIOT | 0.040% | 1.6% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00070 | 295.4% | -0.2081% | -0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00297 | 66.2% | -0.1967% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00194 | 95.2% | 0.1843% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00328 | -52.9% | 0.1735% | 0.7% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00323 | 53.2% | 0.1717% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1647% | -0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00216 | 72.9% | 0.1575% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00107 | 140.1% | -0.1498% | -0.6% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | -0.00273 | 51.2% | -0.1399% | -0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00164 | 84.4% | -0.1388% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 51% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.41% against 2.43%).
- Against the market: long side 0.81% a year (Sharpe 0.43), short side 1.58% (Sharpe 0.72; positive = its names lagged the market); long share 34%. Raw: long 8.66%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.53% | 0.40 | 0.33 |
| mid | 31% | 0.75% | 0.52 | 0.33 |
| high | 47% | 1.15% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.057% | -2.4% | 1068 |
| OLG@2004-01-02 | BRS | 0.049% | 2.0% | 1742 |
| FLGT@2016-09-29 | FLGT | 0.048% | 2.0% | 442 |
| PTC@2004-01-02 | PAR | 0.043% | 1.8% | 442 |
| DXCM@2005-04-14 | DXCM | 0.043% | 1.8% | 2517 |
| TROX@2012-06-18 | TROX | 0.042% | 1.7% | 1502 |
| ESPR@2004-01-02 | ESPR | -0.042% | -1.7% | 1734 |
| KRA@2009-12-17 | KRA | -0.041% | -1.7% | 2517 |
| APPY@2007-08-28 | RIOT | 0.041% | 1.7% | 439 |
| AMC@2013-12-18 | AMC | 0.041% | 1.7% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00308 | 66.2% | -0.2041% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00206 | 95.2% | 0.1958% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1955% | -0.8% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00326 | 53.2% | 0.1734% | 0.7% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00319 | -52.9% | 0.1688% | 0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00218 | 72.9% | 0.1591% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00108 | 140.1% | -0.1518% | -0.6% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | -0.00283 | 51.2% | -0.1448% | -0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00167 | 84.4% | -0.1406% | -0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00142 | 97.6% | 0.1387% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.35 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **3,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
