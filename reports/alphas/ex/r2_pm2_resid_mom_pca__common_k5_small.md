# r2_pm2_resid_mom_pca__common_k5_small

PCA factor part (5 factors), only the less liquid half.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.70 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.73 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 17% / 16% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 1.92% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.61 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.61 |
| residual Sharpe after momentum and reversal | 0.70 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.65 |
| rank IC x 100 | 0.19 | 0.39 |
| IC t-stat | 1.96 | 2.99 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.86 |
| Sharpe, gross, best-net half-life | 0.71 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.45 |
| best-net half-life | 10 | 5 |
| style R² | 0.26 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.72 | **0.70** | 0.36 | -0.09 | 0.22 |
| unsmoothed (h0) | 0.69 | 0.64 | 0.37 | -0.06 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.23 | -0.12 | 0.05 | 0.02 | -0.09 | 0.40 | 0.13 | 0.19 | 0.13 | -0.10 | -0.24 | -0.17 | -0.05 | 0.09 | 0.26 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.69 | 1.06% | 1.21% | 9.6% |
| 2 | 0.47 | 0.71 | 1.69% | 0.63% | 5.0% |
| 5 | 0.52 | 0.72 | 1.88% | 0.49% | 3.9% |
| 10 | 0.53 | 0.71 | 1.89% | 0.42% | 3.3% |
| 20 | 0.48 | 0.66 | 1.71% | 0.37% | 2.9% |
| 40 | 0.43 | 0.60 | 1.52% | 0.34% | 2.7% |
| 60 | 0.42 | 0.59 | 1.45% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 | 0.23 | 0.23 | 0.23 | 0.23 | 0.22 | 0.21 | 0.22 | 0.23 | 0.24 | 0.23 | 0.23 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.99 | 1.69 | 1.42 | 0.79 | 2.06 | 1.79 |
| 2013 | 0.14 | 1.23 | 0.94 | 1.01 | 0.44 | 1.39 | 1.13 |
| 2014 | -0.10 | 0.35 | 0.07 | 0.66 | 0.11 | 0.14 | -0.12 |
| 2015 | 0.68 | 2.03 | 1.88 | 2.01 | 1.74 | 2.07 | 1.94 |
| 2016 | 0.24 | 0.91 | 0.70 | 1.37 | 0.94 | 0.75 | 0.55 |
| 2017 | -0.23 | -0.78 | -1.03 | -0.78 | -1.24 | -0.81 | -1.03 |
| 2018 | -0.02 | 1.07 | 0.77 | 0.86 | 0.22 | 1.20 | 0.95 |
| 2019 | 0.46 | 0.08 | -0.16 | 0.10 | -0.37 | -0.05 | -0.26 |
| 2020 | 0.46 | 1.52 | 1.37 | 1.37 | 1.11 | 1.46 | 1.33 |
| 2021 | 0.01 | -0.87 | -1.03 | -0.88 | -1.19 | -0.86 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.72

- Top 1% of name-days: 60% of the gross P&L (17% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.57% against 2.61%).
- Against the market: long side 0.70% a year (Sharpe 0.33), short side 1.91% (Sharpe 0.70; positive = its names lagged the market); long share 27%. Raw: long 8.55%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.51% | 0.59 | 0.67 |
| mid | 42% | 1.09% | 0.66 | 0.33 |
| high | 0% | 0.01% | 0.25 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | 0.089% | 3.4% | 441 |
| TROX@2012-06-18 | TROX | 0.081% | 3.1% | 1499 |
| KRA@2009-12-17 | KRA | -0.068% | -2.6% | 2517 |
| LXU@2004-01-02 | LXU | 0.068% | 2.6% | 1571 |
| ZONA@2004-01-02 | RPRX | 0.068% | 2.6% | 673 |
| OLG@2004-01-02 | BRS | 0.064% | 2.5% | 1742 |
| ZAGG@2009-11-10 | ZAGG | 0.063% | 2.4% | 1085 |
| CHEF@2011-07-28 | CHEF | 0.059% | 2.3% | 795 |
| SWIR@2004-01-02 | SWIR | -0.058% | -2.2% | 1885 |
| DOMO@2018-06-29 | DOMO | 0.058% | 2.2% | 474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00641 | 66.2% | -0.4244% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00166 | 193.5% | -0.3217% | -1.2% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00416 | 72.9% | 0.3031% | 1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00126 | 229.0% | -0.2886% | -1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00338 | 84.4% | -0.2849% | -1.1% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00633 | -44.4% | 0.2812% | 1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00309 | -87.3% | 0.2699% | 1.0% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00309 | -85.4% | -0.2640% | -1.0% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00361 | -72.3% | 0.2613% | 1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00274 | 92.4% | 0.2533% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.50% against 2.51%).
- Against the market: long side 0.80% a year (Sharpe 0.37), short side 1.71% (Sharpe 0.63; positive = its names lagged the market); long share 32%. Raw: long 8.65%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.51% | 0.59 | 0.67 |
| mid | 40% | 1.00% | 0.60 | 0.33 |
| high | 0% | 0.00% | 0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.092% | 3.7% | 1332 |
| PTC@2004-01-02 | PAR | 0.089% | 3.5% | 441 |
| LXU@2004-01-02 | LXU | 0.079% | 3.2% | 1571 |
| KRA@2009-12-17 | KRA | -0.075% | -3.0% | 2517 |
| OLG@2004-01-02 | BRS | 0.067% | 2.7% | 1733 |
| ZAGG@2009-11-10 | ZAGG | 0.067% | 2.7% | 1085 |
| MYOV@2016-10-27 | MYOV | 0.066% | 2.6% | 469 |
| DOMO@2018-06-29 | DOMO | 0.066% | 2.6% | 474 |
| LCI@2004-01-02 | LCI | 0.063% | 2.5% | 1130 |
| SWIR@2004-01-02 | SWIR | -0.063% | -2.5% | 1823 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00670 | 66.2% | -0.4437% | -1.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00426 | 72.9% | 0.3102% | 1.2% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00653 | -44.4% | 0.2902% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00341 | 84.4% | -0.2878% | -1.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00330 | -85.4% | -0.2817% | -1.1% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00162 | 168.1% | 0.2717% | 1.1% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00432 | 61.9% | 0.2676% | 1.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00363 | -72.3% | 0.2626% | 1.0% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | -0.00479 | 51.2% | -0.2453% | -1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00272 | -89.9% | 0.2446% | 1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.27 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **3,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
