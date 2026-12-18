# r2_pa25_cluster_rel_rev__sum5_c4

(b) with PA5's clusters of about 4 names.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.17 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.34 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 9.6% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.32% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 0.93 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.04 | 0.84 |
| residual Sharpe after momentum and reversal | 1.17 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 0.98 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 0.73 | 0.52 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.01 |
| Sharpe, gross, best-net half-life | 0.58 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.61 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.27 | **1.17** | -0.09 | 0.47 | 0.59 |
| unsmoothed (h0) | 1.04 | 0.75 | -0.00 | 0.58 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | -0.06 | -0.08 | 0.05 | 0.19 | -0.62 | -0.30 | -0.23 | -0.29 | 0.27 | 0.36 | 0.26 | 0.28 | -0.16 | 0.61 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.18 | 1.04 | -5.36% | 7.67% | 60.9% |
| 2 | -0.72 | 1.19 | -1.75% | 4.39% | 34.8% |
| 5 | -0.23 | 1.27 | -0.54% | 3.27% | 26.0% |
| 10 | -0.08 | 1.17 | -0.18% | 2.60% | 20.7% |
| 20 | -0.03 | 0.86 | -0.06% | 1.81% | 14.4% |
| 40 | -0.02 | 0.58 | -0.04% | 1.20% | 9.6% |
| 60 | -0.04 | 0.43 | -0.11% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.09 | 0.04 | 0.05 | 0.02 | 0.04 | 0.06 | 0.05 | 0.04 | 0.05 | 0.03 | 0.03 | 0.04 | 0.08 | 0.10 | 0.00 | -0.11 | -0.14 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.60 | 0.15 | 2.82 | -3.41 | 2.05 | 1.33 |
| 2013 | 0.40 | 1.17 | -1.72 | 3.18 | -4.21 | 0.46 | -0.35 |
| 2014 | -0.33 | -0.57 | -2.56 | -1.24 | -6.05 | -0.90 | -1.53 |
| 2015 | 0.00 | 0.46 | -1.48 | 1.06 | -3.76 | -0.60 | -1.13 |
| 2016 | -0.26 | 1.41 | -0.78 | -0.17 | -5.54 | 1.94 | 1.21 |
| 2017 | 0.47 | 2.25 | -0.39 | 2.46 | -3.80 | 0.86 | 0.07 |
| 2018 | 0.04 | 1.93 | -0.56 | 1.11 | -4.38 | -0.12 | -0.85 |
| 2019 | -0.34 | 1.77 | -0.30 | -0.10 | -5.20 | 0.34 | -0.32 |
| 2020 | 0.37 | 1.62 | 0.96 | 1.86 | 0.53 | 0.90 | 0.55 |
| 2021 | 0.04 | 2.00 | 0.60 | 1.26 | -1.97 | 1.18 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.27

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.06% against 2.98%).
- Against the market: long side 1.64% a year (Sharpe 1.10), short side 1.34% (Sharpe 1.05; positive = its names lagged the market); long share 55%. Raw: long 9.52%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.62% | 0.60 | 0.30 |
| mid | 38% | 1.14% | 1.01 | 0.33 |
| high | 41% | 1.22% | 1.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.064% | -2.1% | 941 |
| ARVN@2018-09-27 | ARVN | -0.045% | -1.5% | 166 |
| SM@2004-01-02 | SM | -0.045% | -1.5% | 1870 |
| UAUA@2006-02-02 | UAL | 0.041% | 1.4% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.037% | 1.2% | 1562 |
| WLT@2004-01-02 | WLT | -0.035% | -1.2% | 667 |
| MGNX@2013-10-10 | MGNX | 0.035% | 1.2% | 736 |
| PLUG@2004-01-02 | PLUG | -0.034% | -1.2% | 406 |
| CWEI@2004-01-02 | CWEI | -0.034% | -1.1% | 1033 |
| HA@2004-01-02 | HA | -0.032% | -1.1% | 2294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00183 | 281.1% | -0.5136% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00224 | 130.4% | 0.2923% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00197 | 120.1% | -0.2365% | -0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00235 | 95.1% | -0.2237% | -0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00289 | 74.6% | 0.2157% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00190 | 109.7% | 0.2084% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1621% | -0.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00171 | -89.9% | 0.1537% | 0.5% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00122 | 124.5% | 0.1516% | 0.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00174 | 83.0% | 0.1444% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.55% against 2.56%).
- Against the market: long side 1.36% a year (Sharpe 0.87), short side 1.20% (Sharpe 0.86; positive = its names lagged the market); long share 53%. Raw: long 9.24%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.65% | 0.64 | 0.29 |
| mid | 30% | 0.76% | 0.67 | 0.33 |
| high | 45% | 1.14% | 1.05 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.051% | -2.0% | 711 |
| UAUA@2006-02-02 | UAL | 0.038% | 1.5% | 2517 |
| CWEI@2004-01-02 | CWEI | -0.035% | -1.4% | 903 |
| WLT@2004-01-02 | WLT | -0.034% | -1.3% | 667 |
| TEX@2004-01-02 | TEX | 0.032% | 1.3% | 2013 |
| EVR@2006-08-11 | EVR | 0.032% | 1.2% | 2118 |
| PAAS@2004-01-02 | PAAS | 0.031% | 1.2% | 2454 |
| PLUG@2004-01-02 | PLUG | -0.031% | -1.2% | 396 |
| GIII@2004-01-02 | GIII | 0.030% | 1.2% | 1341 |
| ARVN@2018-09-27 | ARVN | -0.029% | -1.1% | 126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00131 | 281.1% | -0.3682% | -1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00183 | 109.7% | 0.2011% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00140 | 130.4% | 0.1828% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00136 | 119.6% | 0.1627% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00164 | 95.1% | -0.1559% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00163 | 95.2% | -0.1553% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1255% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1228% | 0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00135 | -87.3% | -0.1179% | -0.5% | yes |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00224 | -52.4% | -0.1175% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.03 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **45,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
