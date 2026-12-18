# r2_pa7_resid_on_id_split__n10

PA7 with 10-session sums.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.97 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.22 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.95% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.95 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.00 | 0.77 |
| residual Sharpe after momentum and reversal | 0.97 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.97 |
| rank IC x 100 | 0.00 | -0.02 |
| IC t-stat | 0.02 | -0.20 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.03 |
| Sharpe, gross, best-net half-life | 1.09 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.22 |
| best-net half-life | 10 | 10 |
| style R² | 0.42 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.19 | **0.97** | -0.05 | 0.30 | 0.38 |
| unsmoothed (h0) | 1.00 | 0.63 | -0.01 | 0.43 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | 0.01 | -0.15 | 0.11 | 0.27 | -0.19 | -0.52 | -0.04 | -0.20 | 0.12 | 0.21 | 0.15 | 0.16 | 0.01 | 0.42 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 1.00 | -3.07% | 4.92% | 39.0% |
| 2 | -0.28 | 1.17 | -0.54% | 2.54% | 20.1% |
| 5 | 0.06 | 1.19 | 0.12% | 1.87% | 14.8% |
| 10 | 0.19 | 1.09 | 0.36% | 1.43% | 11.4% |
| 20 | 0.12 | 0.81 | 0.22% | 1.08% | 8.6% |
| 40 | -0.08 | 0.45 | -0.16% | 0.81% | 6.5% |
| 60 | -0.20 | 0.26 | -0.41% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.09 | 0.12 | 0.14 | 0.17 | 0.18 | 0.16 | 0.15 | 0.17 | 0.18 | 0.18 | 0.06 | 0.01 | 0.01 | -0.00 | 0.03 | -0.00 | -0.00 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 2.04 | 0.25 | 0.78 | -4.09 | 2.45 | 1.14 |
| 2013 | -0.10 | 1.15 | -1.05 | 1.21 | -4.54 | 1.18 | -0.49 |
| 2014 | 0.12 | 0.78 | -0.66 | 0.88 | -2.72 | 0.05 | -1.05 |
| 2015 | 0.05 | -0.03 | -1.56 | 1.03 | -2.99 | -0.44 | -1.56 |
| 2016 | -0.04 | 1.13 | -0.35 | 0.40 | -3.55 | 1.23 | 0.10 |
| 2017 | 0.46 | 1.47 | -0.42 | 2.16 | -2.34 | 1.37 | -0.07 |
| 2018 | -0.35 | -1.31 | -2.89 | -0.47 | -4.71 | -1.66 | -2.79 |
| 2019 | -0.18 | 1.85 | 0.38 | 0.10 | -3.75 | 1.60 | 0.48 |
| 2020 | 0.07 | 1.37 | 0.84 | 1.54 | 0.49 | 1.45 | 1.01 |
| 2021 | 0.27 | 3.81 | 2.78 | 2.43 | 0.29 | 3.76 | 2.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.19

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.20% against 2.24%).
- Against the market: long side 1.27% a year (Sharpe 1.28), short side 0.96% (Sharpe 0.96; positive = its names lagged the market); long share 57%. Raw: long 9.15%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.57% | 0.61 | 0.34 |
| mid | 36% | 0.82% | 0.96 | 0.33 |
| high | 38% | 0.86% | 1.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | 2.8% | 2199 |
| INSM@2004-01-02 | INSM | 0.041% | 1.8% | 1994 |
| TGI@2004-01-02 | TGI | 0.035% | 1.5% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.032% | -1.5% | 1910 |
| ITCI@2014-01-31 | ITCI | 0.029% | 1.3% | 1553 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.3% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.029% | 1.3% | 2163 |
| MUR@2004-01-02 | MUR | 0.028% | 1.2% | 2517 |
| MNK@2013-07-01 | MNK | -0.027% | -1.2% | 1259 |
| ZGNX@2010-11-23 | ZGNX | 0.026% | 1.2% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00128 | 170.8% | 0.2184% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2159% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1679% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00128 | 130.0% | 0.1668% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00111 | 146.0% | 0.1623% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1568% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1476% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1473% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1377% | 0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00122 | 106.0% | 0.1294% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.02% against 2.10%).
- Against the market: long side 1.10% a year (Sharpe 0.99), short side 1.00% (Sharpe 0.91; positive = its names lagged the market); long share 52%. Raw: long 8.98%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.44% | 0.44 | 0.33 |
| mid | 45% | 0.94% | 0.99 | 0.33 |
| high | 34% | 0.72% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.033% | 1.6% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.4% | 1461 |
| NBL@2004-01-02 |  | 0.029% | 1.4% | 2206 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.4% | 2517 |
| GME@2004-01-02 | GME | 0.027% | 1.3% | 2199 |
| INSM@2004-01-02 | INSM | 0.026% | 1.2% | 1984 |
| MOH@2004-01-02 | MOH | 0.024% | 1.2% | 2517 |
| IPXL@2004-01-02 |  | 0.023% | 1.1% | 1598 |
| XENT@2014-07-24 | XENT | 0.023% | 1.1% | 1485 |
| ICPT@2012-10-11 | ICPT | 0.022% | 1.1% | 1963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1877% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1661% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1393% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1359% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00107 | 120.1% | -0.1287% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1284% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00110 | 109.7% | 0.1205% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1203% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00114 | 103.9% | 0.1183% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1113% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.10 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **19,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
