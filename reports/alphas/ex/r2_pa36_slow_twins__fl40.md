# r2_pa36_slow_twins__fl40

PA36 with the weekly correlation floor at 0.4.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.83 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.05 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.68% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.85 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.83 |
| residual Sharpe after momentum and reversal | 0.83 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.85 |
| rank IC x 100 | 0.11 | 0.14 |
| IC t-stat | 0.81 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.05 |
| Sharpe, gross, best-net half-life | 0.71 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.04 | **0.83** | -0.11 | 0.58 | 0.64 |
| unsmoothed (h0) | 0.98 | 0.75 | 0.01 | 0.70 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | -0.02 | -0.11 | 0.08 | 0.22 | -0.47 | -0.45 | -0.13 | -0.32 | 0.23 | 0.31 | 0.23 | 0.22 | -0.11 | 0.57 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.98 | -5.29% | 7.76% | 61.6% |
| 2 | -0.61 | 1.03 | -1.70% | 4.32% | 34.3% |
| 5 | -0.17 | 1.04 | -0.48% | 3.14% | 24.9% |
| 10 | -0.02 | 0.93 | -0.04% | 2.43% | 19.3% |
| 20 | 0.02 | 0.71 | 0.06% | 1.77% | 14.0% |
| 40 | -0.05 | 0.43 | -0.16% | 1.25% | 9.9% |
| 60 | -0.15 | 0.24 | -0.49% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.07 | 0.05 | 0.03 | -0.02 | 0.02 | 0.04 | 0.10 | 0.08 | 0.07 | 0.00 | -0.04 | -0.09 | -0.05 | 0.01 | -0.09 | -0.13 | -0.13 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.81 | -0.42 | 2.07 | -3.66 | 1.89 | 0.79 |
| 2013 | 0.47 | 1.30 | -1.09 | 2.32 | -4.05 | 0.73 | -0.49 |
| 2014 | -0.16 | -0.13 | -1.75 | -0.76 | -5.04 | -0.53 | -1.46 |
| 2015 | 0.06 | 0.14 | -1.45 | 0.87 | -3.25 | -0.49 | -1.33 |
| 2016 | -0.36 | 1.16 | -0.53 | -0.35 | -4.52 | 1.27 | 0.33 |
| 2017 | 0.30 | 1.89 | -0.11 | 1.41 | -4.15 | 0.88 | -0.08 |
| 2018 | 0.20 | 0.54 | -1.37 | 1.17 | -3.47 | -0.42 | -1.28 |
| 2019 | -0.43 | 1.07 | -0.62 | -1.12 | -5.42 | 1.53 | 0.67 |
| 2020 | 0.67 | 1.61 | 1.06 | 2.44 | 1.16 | 1.03 | 0.70 |
| 2021 | 0.15 | 1.69 | 0.73 | 1.21 | -1.19 | 1.42 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.04

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.90% against 2.91%).
- Against the market: long side 1.54% a year (Sharpe 1.00), short side 1.38% (Sharpe 0.89; positive = its names lagged the market); long share 53%. Raw: long 9.41%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.41% | 0.41 | 0.30 |
| mid | 46% | 1.34% | 1.18 | 0.33 |
| high | 40% | 1.17% | 0.78 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.046% | 1.6% | 1184 |
| BTE@2006-03-27 | BTE | -0.034% | -1.2% | 979 |
| OFG@2004-01-02 | OFG | -0.033% | -1.1% | 2447 |
| MTW@2004-01-02 | MTW | 0.031% | 1.1% | 2384 |
| INSM@2004-01-02 | INSM | 0.030% | 1.0% | 1481 |
| PBF@2012-12-13 | PBF | 0.029% | 1.0% | 1633 |
| HA@2004-01-02 | HA | -0.028% | -1.0% | 2338 |
| SGMO@2004-01-02 | SGMO | 0.028% | 1.0% | 1816 |
| SDRL@2010-04-15 | SDRL | -0.028% | -1.0% | 907 |
| MOH@2004-01-02 | MOH | 0.027% | 0.9% | 2507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00124 | 171.6% | 0.2126% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 130.4% | 0.1786% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00228 | 74.6% | 0.1702% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00133 | 120.1% | -0.1602% | -0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00188 | -85.4% | -0.1601% | -0.6% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00124 | 124.5% | 0.1547% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00203 | -75.9% | 0.1544% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1538% | 0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1505% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1402% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.70% against 2.73%).
- Against the market: long side 1.32% a year (Sharpe 0.88), short side 1.42% (Sharpe 0.87; positive = its names lagged the market); long share 48%. Raw: long 9.19%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.67% | 0.64 | 0.28 |
| mid | 38% | 1.04% | 0.88 | 0.33 |
| high | 37% | 1.01% | 0.73 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.048% | -1.8% | 1277 |
| MGNX@2013-10-10 | MGNX | 0.044% | 1.6% | 1144 |
| TEX@2004-01-02 | TEX | 0.037% | 1.4% | 2517 |
| GME@2004-01-02 | GME | -0.035% | -1.3% | 890 |
| CLF@2004-01-02 | CLF | -0.034% | -1.2% | 2183 |
| BZH@2004-01-02 | BZH | 0.032% | 1.2% | 2267 |
| BAS@2005-12-09 | BAS | 0.031% | 1.1% | 1381 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.1% | 1316 |
| DB@2004-01-02 | DB | -0.029% | -1.1% | 2433 |
| MTW@2004-01-02 | MTW | 0.028% | 1.0% | 2354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00135 | 170.8% | 0.2311% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00138 | 146.0% | 0.2011% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00132 | 119.6% | 0.1584% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1514% | 0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00156 | 95.9% | 0.1492% | 0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00166 | 89.7% | -0.1486% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00159 | -87.3% | -0.1389% | -0.5% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00160 | 85.3% | -0.1369% | -0.5% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00208 | -60.5% | 0.1261% | 0.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00142 | 87.0% | 0.1231% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.07 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **77,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
