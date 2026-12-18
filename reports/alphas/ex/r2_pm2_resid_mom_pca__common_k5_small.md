# r2_pm2_resid_mom_pca__common_k5_small

PCA factor part (5 factors), only the less liquid half.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.71 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 16% / 17% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 1.75% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.62 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.62 |
| residual Sharpe after momentum and reversal | 0.68 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.65 |
| rank IC x 100 | 0.17 | 0.38 |
| IC t-stat | 1.71 | 2.99 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.87 |
| Sharpe, gross, best-net half-life | 0.70 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.46 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.71 | **0.68** | 0.34 | -0.08 | 0.20 |
| unsmoothed (h0) | 0.68 | 0.62 | 0.35 | -0.05 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.22 | -0.13 | 0.04 | 0.04 | -0.12 | 0.36 | 0.10 | 0.16 | 0.14 | -0.16 | -0.25 | -0.15 | -0.10 | 0.07 | 0.24 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.68 | 0.99% | 1.21% | 9.6% |
| 2 | 0.45 | 0.70 | 1.62% | 0.63% | 5.0% |
| 5 | 0.51 | 0.71 | 1.81% | 0.49% | 3.9% |
| 10 | 0.51 | 0.70 | 1.82% | 0.42% | 3.3% |
| 20 | 0.47 | 0.64 | 1.63% | 0.37% | 2.9% |
| 40 | 0.41 | 0.59 | 1.42% | 0.34% | 2.7% |
| 60 | 0.40 | 0.57 | 1.37% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.17 | 0.16 | 0.18 | 0.17 | 0.18 | 0.21 | 0.23 | 0.22 | 0.21 | 0.19 | 0.19 | 0.19 | 0.20 | 0.21 | 0.23 | 0.22 | 0.21 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.71 | 1.42 | 1.14 | 0.55 | 1.79 | 1.53 |
| 2013 | 0.05 | 1.18 | 0.88 | 0.92 | 0.34 | 1.37 | 1.10 |
| 2014 | -0.12 | 0.59 | 0.31 | 0.84 | 0.28 | 0.33 | 0.07 |
| 2015 | 0.74 | 2.15 | 2.00 | 2.14 | 1.88 | 2.18 | 2.05 |
| 2016 | 0.28 | 1.04 | 0.82 | 1.49 | 1.07 | 0.86 | 0.67 |
| 2017 | -0.18 | -0.79 | -1.04 | -0.76 | -1.22 | -0.81 | -1.03 |
| 2018 | -0.01 | 1.04 | 0.73 | 0.85 | 0.16 | 1.18 | 0.92 |
| 2019 | 0.32 | -0.34 | -0.58 | -0.33 | -0.82 | -0.49 | -0.70 |
| 2020 | 0.40 | 1.49 | 1.33 | 1.34 | 1.08 | 1.45 | 1.31 |
| 2021 | 0.06 | -0.81 | -0.97 | -0.83 | -1.14 | -0.79 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.71

- Top 1% of name-days: 66% of the gross P&L (16% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.48% against 2.54%).
- Against the market: long side 0.82% a year (Sharpe 0.38), short side 1.71% (Sharpe 0.64; positive = its names lagged the market); long share 32%. Raw: long 8.70%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.73% | 0.69 | 0.66 |
| mid | 32% | 0.80% | 0.48 | 0.34 |
| high | 0% | 0.01% | 0.14 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | 0.093% | 3.6% | 441 |
| TROX@2012-06-18 | TROX | 0.081% | 3.2% | 1499 |
| KRA@2009-12-17 | KRA | -0.071% | -2.8% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.070% | 2.8% | 673 |
| LXU@2004-01-02 | LXU | 0.067% | 2.6% | 1592 |
| CHEF@2011-07-28 | CHEF | 0.062% | 2.5% | 795 |
| SWIR@2004-01-02 | SWIR | -0.062% | -2.4% | 1886 |
| OLG@2004-01-02 | BRS | 0.062% | 2.4% | 1742 |
| ZAGG@2009-11-10 | ZAGG | 0.061% | 2.4% | 1085 |
| DOMO@2018-06-29 | DOMO | 0.060% | 2.4% | 474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00658 | 66.2% | -0.4354% | -1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00326 | 103.9% | -0.3387% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00172 | 193.5% | -0.3324% | -1.3% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00409 | 72.9% | 0.2981% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00343 | 84.4% | -0.2892% | -1.1% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00649 | -44.4% | 0.2884% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00286 | 92.4% | 0.2644% | 1.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00358 | -72.3% | 0.2591% | 1.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00295 | -85.4% | -0.2514% | -1.0% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00271 | -89.9% | 0.2439% | 1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.42% against 2.45%).
- Against the market: long side 0.92% a year (Sharpe 0.42), short side 1.51% (Sharpe 0.56; positive = its names lagged the market); long share 38%. Raw: long 8.80%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.72% | 0.68 | 0.67 |
| mid | 30% | 0.73% | 0.43 | 0.33 |
| high | 0% | 0.00% | 0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | 0.092% | 3.8% | 441 |
| TROX@2012-06-18 | TROX | 0.092% | 3.8% | 1332 |
| KRA@2009-12-17 | KRA | -0.078% | -3.2% | 2517 |
| LXU@2004-01-02 | LXU | 0.077% | 3.2% | 1592 |
| SWIR@2004-01-02 | SWIR | -0.069% | -2.8% | 1823 |
| DOMO@2018-06-29 | DOMO | 0.068% | 2.8% | 474 |
| MYOV@2016-10-27 | MYOV | 0.066% | 2.7% | 469 |
| LCI@2004-01-02 | LCI | 0.066% | 2.7% | 1110 |
| OLG@2004-01-02 | BRS | 0.064% | 2.6% | 1730 |
| ZONA@2004-01-02 | RPRX | 0.063% | 2.6% | 673 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00686 | 66.2% | -0.4543% | -1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00400 | 103.9% | -0.4155% | -1.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00421 | 72.9% | 0.3068% | 1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00352 | 84.4% | -0.2968% | -1.2% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00666 | -44.4% | 0.2962% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00171 | 168.1% | 0.2870% | 1.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00315 | -85.4% | -0.2692% | -1.1% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00360 | -72.3% | 0.2606% | 1.1% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00413 | 61.9% | 0.2558% | 1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00277 | -89.9% | 0.2491% | 1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.22 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **9,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
