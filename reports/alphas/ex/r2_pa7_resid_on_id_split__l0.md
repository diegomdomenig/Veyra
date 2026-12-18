# r2_pa7_resid_on_id_split__l0

PA7 with lambda 0: fade the intraday residual alone.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.04 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.22 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 1.29% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.00 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.06 | 0.98 |
| residual Sharpe after momentum and reversal | 1.04 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.02 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.24 | -0.05 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.11 |
| Sharpe, gross, best-net half-life | 1.13 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.24 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **1.04** | -0.08 | 0.51 | 0.59 |
| unsmoothed (h0) | 1.06 | 0.78 | 0.00 | 0.59 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.35 | 0.00 | -0.13 | 0.10 | 0.28 | -0.24 | -0.62 | -0.03 | -0.26 | 0.13 | 0.25 | 0.16 | 0.18 | -0.01 | 0.57 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | 1.06 | -4.94% | 7.33% | 58.2% |
| 2 | -0.57 | 1.19 | -1.40% | 4.07% | 32.3% |
| 5 | -0.05 | 1.20 | -0.13% | 2.91% | 23.1% |
| 10 | 0.19 | 1.13 | 0.50% | 2.18% | 17.3% |
| 20 | 0.19 | 0.89 | 0.51% | 1.61% | 12.8% |
| 40 | 0.05 | 0.56 | 0.13% | 1.21% | 9.6% |
| 60 | -0.07 | 0.37 | -0.20% | 1.04% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.05 | 0.08 | 0.03 | 0.01 | -0.01 | 0.03 | 0.05 | 0.11 | 0.12 | 0.12 | 0.07 | 0.06 | 0.03 | -0.01 | 0.01 | -0.10 | -0.17 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.88 | -0.28 | 2.45 | -3.63 | 2.28 | 0.83 |
| 2013 | 0.05 | 1.36 | -1.25 | 2.31 | -4.64 | 1.05 | -0.76 |
| 2014 | -0.08 | 1.48 | -0.36 | 0.50 | -4.29 | 0.95 | -0.42 |
| 2015 | -0.03 | 0.66 | -1.17 | 0.99 | -4.09 | 0.12 | -1.15 |
| 2016 | -0.46 | 1.25 | -0.64 | -0.17 | -4.94 | 1.60 | 0.25 |
| 2017 | 0.56 | 1.68 | -0.68 | 3.03 | -3.25 | 1.39 | -0.30 |
| 2018 | 0.02 | -0.28 | -2.29 | 1.21 | -4.04 | -0.87 | -2.23 |
| 2019 | -0.65 | 0.77 | -1.12 | -1.42 | -6.67 | 1.14 | -0.19 |
| 2020 | 0.16 | 1.58 | 1.04 | 1.89 | 0.63 | 1.53 | 1.11 |
| 2021 | 0.06 | 2.63 | 1.52 | 1.37 | -1.41 | 2.70 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 3.00% against 3.03%).
- Against the market: long side 1.68% a year (Sharpe 1.24), short side 1.36% (Sharpe 1.05; positive = its names lagged the market); long share 55%. Raw: long 9.55%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.56% | 0.52 | 0.33 |
| mid | 44% | 1.34% | 1.27 | 0.33 |
| high | 37% | 1.13% | 1.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.049% | 1.6% | 2199 |
| INSM@2004-01-02 | INSM | 0.039% | 1.3% | 1994 |
| TGI@2004-01-02 | TGI | 0.037% | 1.2% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2517 |
| MTW@2004-01-02 | MTW | 0.028% | 0.9% | 2328 |
| MGNX@2013-10-10 | MGNX | 0.028% | 0.9% | 1471 |
| BTE@2006-03-27 | BTE | -0.027% | -0.9% | 943 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| MOH@2004-01-02 | MOH | 0.026% | 0.9% | 2517 |
| X@2004-01-02 | X | -0.026% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.1995% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1958% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00143 | 120.1% | -0.1721% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00148 | 109.7% | 0.1618% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00122 | 130.0% | 0.1583% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1387% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00170 | 81.1% | -0.1379% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1375% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1374% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00130 | 103.9% | 0.1353% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.06

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.61% against 2.64%).
- Against the market: long side 1.49% a year (Sharpe 1.13), short side 1.15% (Sharpe 0.90; positive = its names lagged the market); long share 56%. Raw: long 9.37%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.58% | 0.54 | 0.33 |
| mid | 46% | 1.22% | 1.11 | 0.33 |
| high | 32% | 0.84% | 0.84 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.035% | -1.3% | 1338 |
| BTE@2006-03-27 | BTE | -0.027% | -1.0% | 943 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.0% | 1448 |
| TGI@2004-01-02 | TGI | 0.026% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 1.0% | 2390 |
| NBL@2004-01-02 |  | 0.025% | 1.0% | 2206 |
| INSM@2004-01-02 | INSM | 0.025% | 0.9% | 1989 |
| GLNG@2004-01-02 | GLNG | 0.025% | 0.9% | 2517 |
| GCO@2004-01-02 | GCO | 0.024% | 0.9% | 2517 |
| WATT@2014-03-28 | WATT | 0.024% | 0.9% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1577% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1556% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1488% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00119 | 109.7% | 0.1309% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1246% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1209% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1144% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1126% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00107 | 103.9% | 0.1115% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00116 | 95.1% | -0.1104% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.03 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **19,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
