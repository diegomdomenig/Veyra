# r2_pa5_two_level_resid__pc1

PA5 with the local factor weighted by the cluster's first principal component (leave-one-out) instead of an equal-weight mean.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.38 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 13.2% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.88% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.89 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.90 | 0.79 |
| residual Sharpe after momentum and reversal | 1.01 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.94 |
| rank IC x 100 | -0.13 | -0.13 |
| IC t-stat | -1.38 | -1.29 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.76 |
| Sharpe, gross, best-net half-life | 0.93 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.15 | **1.01** | -0.10 | 0.39 | 0.52 |
| unsmoothed (h0) | 0.90 | 0.48 | -0.02 | 0.44 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.02 | -0.10 | 0.06 | 0.24 | -0.46 | -0.45 | -0.11 | -0.30 | 0.20 | 0.30 | 0.19 | 0.21 | -0.06 | 0.55 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | 0.90 | -5.81% | 7.39% | 58.7% |
| 2 | -1.07 | 1.05 | -2.22% | 4.17% | 33.1% |
| 5 | -0.37 | 1.15 | -0.79% | 2.99% | 23.8% |
| 10 | -0.02 | 1.12 | -0.05% | 2.25% | 17.9% |
| 20 | 0.09 | 0.93 | 0.20% | 1.67% | 13.2% |
| 40 | 0.05 | 0.67 | 0.13% | 1.25% | 9.9% |
| 60 | 0.02 | 0.54 | 0.05% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.10 | -0.05 | -0.05 | -0.06 | -0.08 | -0.02 | 0.01 | 0.03 | 0.07 | 0.10 | 0.06 | 0.03 | 0.01 | -0.04 | -0.03 | -0.13 | -0.23 | -0.21 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.38 | -0.01 | 2.63 | -4.14 | 2.86 | 1.78 |
| 2013 | -0.19 | 0.46 | -2.32 | 0.85 | -7.20 | -0.12 | -1.36 |
| 2014 | -0.10 | 1.65 | -0.82 | 0.30 | -5.73 | 1.32 | -0.07 |
| 2015 | -0.07 | 0.03 | -2.16 | 0.94 | -5.17 | -0.86 | -1.83 |
| 2016 | -0.51 | 1.80 | -0.32 | -0.61 | -6.49 | 2.54 | 1.49 |
| 2017 | 0.09 | 0.45 | -2.29 | 1.20 | -6.03 | 0.16 | -1.14 |
| 2018 | -0.11 | 0.02 | -2.35 | 1.11 | -5.03 | -0.89 | -1.98 |
| 2019 | -0.52 | 0.99 | -1.19 | -0.60 | -6.69 | 1.44 | 0.42 |
| 2020 | 0.01 | 1.87 | 1.21 | 1.70 | 0.15 | 1.65 | 1.24 |
| 2021 | -0.21 | 1.97 | 0.50 | 1.53 | -2.08 | 0.88 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.15

- Top 1% of name-days: 90% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.48% against 2.46%).
- Against the market: long side 1.30% a year (Sharpe 1.05), short side 1.15% (Sharpe 1.10; positive = its names lagged the market); long share 53%. Raw: long 9.18%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.41% | 0.44 | 0.33 |
| mid | 42% | 1.03% | 1.10 | 0.33 |
| high | 41% | 1.02% | 1.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.032% | 1.3% | 2517 |
| BTE@2006-03-27 | BTE | -0.030% | -1.2% | 943 |
| UAUA@2006-02-02 | UAL | 0.029% | 1.2% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 1.1% | 1932 |
| NSI@2004-05-11 | NTRI | -0.027% | -1.1% | 1754 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.1% | 1409 |
| ITCI@2014-01-31 | ITCI | -0.026% | -1.1% | 1446 |
| SPLK@2012-04-19 | SPLK | 0.026% | 1.0% | 2079 |
| NKTR@2004-01-02 | NKTR | -0.025% | -1.0% | 2462 |
| GLNG@2004-01-02 | GLNG | 0.024% | 1.0% | 2502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00112 | 170.8% | 0.1915% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00165 | 112.4% | -0.1852% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1808% | -0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00218 | 74.6% | 0.1627% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00127 | 124.5% | 0.1586% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1283% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00135 | 95.1% | -0.1283% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1191% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00153 | -75.9% | 0.1162% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00039 | 295.4% | -0.1139% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.82% against 1.83%).
- Against the market: long side 0.95% a year (Sharpe 0.83), short side 0.89% (Sharpe 0.85; positive = its names lagged the market); long share 52%. Raw: long 8.83%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.44% | 0.50 | 0.33 |
| mid | 30% | 0.55% | 0.58 | 0.33 |
| high | 46% | 0.85% | 0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCA@2005-09-23 | EVRI | 0.028% | 1.5% | 841 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.5% | 2365 |
| BZH@2004-01-02 | BZH | 0.028% | 1.5% | 2184 |
| WATT@2014-03-28 | WATT | 0.027% | 1.5% | 566 |
| CWEI@2004-01-02 |  | -0.025% | -1.4% | 1338 |
| VECO@2004-01-02 | VECO | 0.025% | 1.4% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.025% | -1.3% | 2517 |
| CLF@2004-01-02 | CLF | -0.024% | -1.3% | 2029 |
| BAS@2005-12-09 | BAS | 0.024% | 1.3% | 1279 |
| NBL@2004-01-02 |  | 0.024% | 1.3% | 2206 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1688% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00099 | 168.1% | 0.1656% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1387% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00128 | 95.1% | -0.1218% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1067% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00085 | 121.7% | 0.1035% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00116 | -87.3% | -0.1017% | -0.6% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00050 | 193.5% | 0.0969% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0951% | -0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00114 | 78.7% | -0.0896% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.14 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **5,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
