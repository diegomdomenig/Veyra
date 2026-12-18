# r2_pa7_resid_on_id_split__tier2

PA7 with lambda 0.5 in the least liquid third, -0.5 in the most liquid third, 0 between.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.20 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 12.6% |
| cost-model cost a year | 3.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.97% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.98 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.02 | 0.95 |
| residual Sharpe after momentum and reversal | 1.02 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.99 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.24 | -0.08 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.01 |
| Sharpe, gross, best-net half-life | 0.86 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.19 | **1.02** | -0.08 | 0.49 | 0.58 |
| unsmoothed (h0) | 1.02 | 0.68 | 0.00 | 0.57 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | -0.02 | -0.12 | 0.08 | 0.27 | -0.41 | -0.51 | -0.10 | -0.28 | 0.20 | 0.29 | 0.20 | 0.22 | -0.06 | 0.57 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 1.02 | -5.09% | 7.29% | 57.8% |
| 2 | -0.64 | 1.17 | -1.52% | 4.05% | 32.2% |
| 5 | -0.10 | 1.19 | -0.25% | 2.89% | 22.9% |
| 10 | 0.15 | 1.12 | 0.37% | 2.15% | 17.1% |
| 20 | 0.15 | 0.86 | 0.39% | 1.58% | 12.6% |
| 40 | 0.01 | 0.53 | 0.03% | 1.18% | 9.3% |
| 60 | -0.12 | 0.32 | -0.35% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.06 | 0.10 | 0.05 | 0.04 | -0.02 | 0.02 | 0.04 | 0.09 | 0.09 | 0.09 | 0.05 | 0.03 | 0.00 | -0.03 | -0.01 | -0.10 | -0.17 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.95 | -0.31 | 1.88 | -4.32 | 2.57 | 1.55 |
| 2013 | 0.09 | 1.04 | -1.55 | 2.32 | -4.98 | 0.33 | -0.89 |
| 2014 | -0.11 | 1.50 | -0.38 | 0.61 | -4.30 | 0.39 | -0.62 |
| 2015 | -0.05 | 0.42 | -1.39 | 0.63 | -4.52 | -0.64 | -1.47 |
| 2016 | -0.34 | 1.72 | -0.23 | 0.34 | -4.61 | 1.85 | 0.87 |
| 2017 | 0.52 | 1.83 | -0.51 | 3.03 | -3.30 | 0.95 | -0.15 |
| 2018 | 0.02 | -0.46 | -2.56 | 0.86 | -4.53 | -1.45 | -2.34 |
| 2019 | -0.69 | 0.60 | -1.26 | -1.63 | -6.66 | 0.90 | -0.00 |
| 2020 | 0.20 | 1.63 | 1.06 | 1.90 | 0.61 | 1.46 | 1.11 |
| 2021 | 0.07 | 2.46 | 1.34 | 1.39 | -1.47 | 2.12 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.19

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.84% against 2.89%).
- Against the market: long side 1.60% a year (Sharpe 1.22), short side 1.30% (Sharpe 1.04; positive = its names lagged the market); long share 55%. Raw: long 9.47%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.47% | 0.47 | 0.36 |
| mid | 43% | 1.24% | 1.25 | 0.32 |
| high | 41% | 1.18% | 0.94 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.037% | 1.3% | 2517 |
| TGI@2004-01-02 | TGI | 0.036% | 1.2% | 2517 |
| INSM@2004-01-02 | INSM | 0.035% | 1.2% | 1994 |
| ITCI@2014-01-31 | ITCI | 0.033% | 1.1% | 1553 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.0% | 1471 |
| MTW@2004-01-02 | MTW | 0.029% | 1.0% | 2328 |
| GME@2004-01-02 | GME | 0.028% | 1.0% | 2199 |
| ZGNX@2010-11-23 | ZGNX | 0.025% | 0.9% | 1532 |
| ONCE@2015-01-30 |  | -0.025% | -0.9% | 893 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00157 | 130.0% | 0.2046% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.2000% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00110 | 171.6% | 0.1888% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00108 | 172.2% | 0.1868% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1785% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00144 | 120.1% | -0.1730% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00129 | 109.7% | 0.1418% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00164 | 81.1% | -0.1333% | -0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00153 | 85.3% | -0.1305% | -0.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00113 | 106.0% | 0.1202% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.41% against 2.45%).
- Against the market: long side 1.39% a year (Sharpe 1.09), short side 1.06% (Sharpe 0.86; positive = its names lagged the market); long share 57%. Raw: long 9.27%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.37% | 0.37 | 0.35 |
| mid | 45% | 1.10% | 1.06 | 0.32 |
| high | 40% | 0.98% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.035% | -1.4% | 1338 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.2% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.1% | 1448 |
| BTE@2006-03-27 | BTE | -0.027% | -1.1% | 943 |
| WNC@2004-01-02 | WNC | 0.026% | 1.1% | 2477 |
| WATT@2014-03-28 | WATT | 0.024% | 1.0% | 628 |
| NPO@2004-01-02 | NPO | 0.024% | 1.0% | 2517 |
| TGI@2004-01-02 | TGI | 0.023% | 1.0% | 2517 |
| TEX@2004-01-02 | TEX | 0.023% | 0.9% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.022% | 0.9% | 1301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1987% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00098 | 193.5% | 0.1888% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1527% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1274% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00089 | 134.8% | -0.1194% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1177% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00069 | 168.1% | 0.1156% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1129% | -0.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00127 | -85.4% | 0.1081% | 0.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1075% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.02 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **20,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
