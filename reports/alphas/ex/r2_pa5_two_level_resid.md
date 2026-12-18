# r2_pa5_two_level_resid

Minus the 5-session sum of the stock-specific PCA residual (e^pca less gamma x its statistical cluster's leave-one-out mean) over sd, plus 0.5 x the 5-session cluster (local factor) leg over sd; bars to t-1.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.16** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / 0% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 13.2% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.81% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.91 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.90 | 0.80 |
| residual Sharpe after momentum and reversal | 1.01 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.95 |
| rank IC x 100 | -0.12 | -0.12 |
| IC t-stat | -1.25 | -1.14 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.77 |
| Sharpe, gross, best-net half-life | 0.89 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.16 | **1.01** | -0.10 | 0.39 | 0.52 |
| unsmoothed (h0) | 0.90 | 0.47 | -0.02 | 0.45 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.01 | -0.10 | 0.06 | 0.23 | -0.46 | -0.46 | -0.11 | -0.31 | 0.20 | 0.29 | 0.19 | 0.21 | -0.07 | 0.55 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.83 | 0.90 | -5.81% | 7.40% | 58.8% |
| 2 | -1.05 | 1.05 | -2.20% | 4.17% | 33.1% |
| 5 | -0.35 | 1.16 | -0.76% | 2.99% | 23.8% |
| 10 | -0.02 | 1.11 | -0.05% | 2.25% | 17.9% |
| 20 | 0.07 | 0.89 | 0.16% | 1.67% | 13.2% |
| 40 | 0.03 | 0.63 | 0.07% | 1.25% | 9.9% |
| 60 | -0.01 | 0.50 | -0.02% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.09 | -0.05 | -0.05 | -0.05 | -0.06 | 0.00 | 0.03 | 0.06 | 0.10 | 0.11 | 0.07 | 0.05 | 0.02 | -0.03 | -0.02 | -0.12 | -0.22 | -0.19 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.41 | 0.03 | 2.69 | -4.15 | 2.85 | 1.80 |
| 2013 | -0.11 | 0.64 | -2.10 | 1.08 | -6.80 | 0.01 | -1.22 |
| 2014 | -0.05 | 1.70 | -0.67 | 0.41 | -5.54 | 1.34 | -0.01 |
| 2015 | -0.11 | 0.06 | -2.10 | 1.03 | -5.04 | -0.90 | -1.86 |
| 2016 | -0.59 | 1.86 | -0.25 | -0.78 | -6.52 | 2.63 | 1.61 |
| 2017 | 0.09 | 0.44 | -2.29 | 1.22 | -5.94 | 0.22 | -1.05 |
| 2018 | -0.06 | 0.05 | -2.24 | 1.31 | -4.66 | -0.99 | -2.02 |
| 2019 | -0.56 | 0.60 | -1.52 | -1.05 | -6.94 | 1.16 | 0.16 |
| 2020 | 0.01 | 1.88 | 1.22 | 1.69 | 0.13 | 1.55 | 1.15 |
| 2021 | -0.15 | 2.01 | 0.57 | 1.59 | -1.96 | 0.86 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.16

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.51% against 2.48%).
- Against the market: long side 1.34% a year (Sharpe 1.09), short side 1.14% (Sharpe 1.06; positive = its names lagged the market); long share 54%. Raw: long 9.22%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.41% | 0.44 | 0.33 |
| mid | 43% | 1.06% | 1.09 | 0.33 |
| high | 41% | 1.01% | 1.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.033% | 1.3% | 2517 |
| BTE@2006-03-27 | BTE | -0.029% | -1.2% | 943 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.2% | 1409 |
| INSM@2004-01-02 | INSM | 0.028% | 1.1% | 1932 |
| NSI@2004-05-11 | NTRI | -0.027% | -1.1% | 1754 |
| UAUA@2006-02-02 | UAL | 0.027% | 1.1% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.025% | -1.0% | 1446 |
| NKTR@2004-01-02 | NKTR | -0.024% | -1.0% | 2462 |
| MXWL@2004-01-02 | MXWL | -0.023% | -0.9% | 886 |
| GCO@2004-01-02 | GCO | 0.023% | 0.9% | 2473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1876% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1856% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00107 | 170.8% | 0.1834% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00128 | 124.5% | 0.1599% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00199 | 74.6% | 0.1484% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00131 | 95.1% | -0.1249% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1241% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1231% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1220% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1158% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 82% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.84% against 1.85%).
- Against the market: long side 0.99% a year (Sharpe 0.87), short side 0.86% (Sharpe 0.80; positive = its names lagged the market); long share 53%. Raw: long 8.87%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.44% | 0.50 | 0.33 |
| mid | 32% | 0.59% | 0.62 | 0.33 |
| high | 44% | 0.81% | 0.92 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | 0.029% | 1.6% | 2365 |
| WATT@2014-03-28 | WATT | 0.029% | 1.6% | 566 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.5% | 1399 |
| BZH@2004-01-02 | BZH | 0.028% | 1.5% | 2184 |
| GCA@2005-09-23 | EVRI | 0.027% | 1.5% | 841 |
| CWEI@2004-01-02 |  | -0.027% | -1.5% | 1338 |
| VECO@2004-01-02 | VECO | 0.026% | 1.4% | 2517 |
| CLF@2004-01-02 | CLF | -0.025% | -1.4% | 2029 |
| NBL@2004-01-02 |  | 0.025% | 1.4% | 2206 |
| BAS@2005-12-09 | BAS | 0.025% | 1.3% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1882% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1771% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1679% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00129 | 95.1% | -0.1225% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00090 | 119.6% | 0.1073% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00118 | -87.3% | -0.1026% | -0.6% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1007% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00087 | 112.2% | -0.0977% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00048 | 193.5% | 0.0928% | 0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00115 | 78.7% | -0.0909% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.11 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **5,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
