# r2_pa7_resid_on_id_split__1530

PA7 with both legs ending at 15:30 of t: the overnight leg includes r_on of t, the intraday leg the open -> 15:30 residual of t.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.04 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.28 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.99% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.02 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 1.01 |
| residual Sharpe after momentum and reversal | 1.04 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.04 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 1.34 | 1.25 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.60 |
| Sharpe, gross, best-net half-life | 0.96 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.25 | **1.04** | -0.02 | 0.45 | 0.58 |
| unsmoothed (h0) | 1.17 | 0.86 | 0.02 | 0.49 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | 0.01 | -0.14 | 0.11 | 0.27 | -0.25 | -0.59 | -0.05 | -0.22 | 0.14 | 0.23 | 0.17 | 0.17 | -0.01 | 0.52 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.97 | 1.17 | -4.69% | 7.23% | 57.4% |
| 2 | -0.63 | 1.22 | -1.45% | 3.99% | 31.7% |
| 5 | -0.12 | 1.25 | -0.28% | 2.83% | 22.5% |
| 10 | 0.12 | 1.20 | 0.25% | 2.10% | 16.7% |
| 20 | 0.12 | 0.96 | 0.25% | 1.53% | 12.2% |
| 40 | -0.03 | 0.62 | -0.06% | 1.12% | 8.9% |
| 60 | -0.15 | 0.41 | -0.32% | 0.95% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.04 | 0.04 | 0.08 | 0.08 | 0.04 | 0.02 | 0.07 | 0.04 | 0.11 | 0.17 | 0.16 | 0.12 | 0.12 | 0.13 | 0.06 | 0.06 | -0.06 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.60 | -0.93 | 2.24 | -4.49 | 2.14 | 0.92 |
| 2013 | 0.27 | 2.84 | -0.29 | 3.37 | -4.10 | 1.99 | 0.40 |
| 2014 | 0.06 | 1.27 | -0.68 | 0.92 | -4.47 | 0.01 | -1.06 |
| 2015 | 0.23 | 0.84 | -1.24 | 1.59 | -3.83 | -0.49 | -1.51 |
| 2016 | -0.09 | 0.72 | -1.32 | 0.83 | -4.25 | 0.69 | -0.42 |
| 2017 | 0.55 | 2.54 | -0.05 | 2.60 | -3.94 | 1.67 | 0.28 |
| 2018 | -0.05 | -0.89 | -3.18 | 0.89 | -4.94 | -1.91 | -2.94 |
| 2019 | -0.22 | 0.61 | -1.50 | -0.40 | -5.80 | 0.62 | -0.46 |
| 2020 | 0.33 | 1.66 | 1.07 | 1.70 | 0.41 | 1.69 | 1.28 |
| 2021 | 0.23 | 2.87 | 1.66 | 1.32 | -1.40 | 3.20 | 2.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.25

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.73% against 2.80%).
- Against the market: long side 1.47% a year (Sharpe 1.21), short side 1.33% (Sharpe 1.16; positive = its names lagged the market); long share 53%. Raw: long 9.35%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.81% | 0.77 | 0.33 |
| mid | 41% | 1.14% | 1.16 | 0.33 |
| high | 31% | 0.86% | 0.91 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | 1.8% | 2199 |
| TGI@2004-01-02 | TGI | 0.038% | 1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.3% | 2517 |
| INSM@2004-01-02 | INSM | 0.035% | 1.3% | 1994 |
| UNFI@2004-01-02 | UNFI | -0.030% | -1.1% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.029% | 1.0% | 1553 |
| CVM@2004-01-02 | CVM | 0.029% | 1.0% | 469 |
| MTW@2004-01-02 | MTW | 0.027% | 1.0% | 2328 |
| MOH@2004-01-02 | MOH | 0.026% | 0.9% | 2517 |
| BTE@2006-03-27 | BTE | -0.026% | -0.9% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00137 | 170.8% | 0.2342% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1949% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00156 | 120.1% | -0.1872% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00120 | 146.0% | 0.1759% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00144 | 103.9% | 0.1501% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00113 | 130.0% | 0.1467% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00129 | 109.7% | 0.1418% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00113 | 119.6% | 0.1356% | 0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00149 | 85.3% | -0.1268% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1208% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.75% against 2.78%).
- Against the market: long side 1.46% a year (Sharpe 1.13), short side 1.32% (Sharpe 1.09; positive = its names lagged the market); long share 53%. Raw: long 9.35%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.25% | 1.16 | 0.32 |
| mid | 35% | 0.97% | 0.91 | 0.33 |
| high | 20% | 0.56% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.039% | -1.4% | 791 |
| ESPR@2013-06-26 | ESPR | -0.034% | -1.2% | 1696 |
| IMMU@2004-01-02 | IMMU | -0.031% | -1.1% | 860 |
| CWEI@2004-01-02 |  | -0.031% | -1.1% | 1336 |
| MBI@2004-01-02 | MBI | -0.029% | -1.0% | 2517 |
| GES@2004-01-02 | GES | 0.029% | 1.0% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.027% | 1.0% | 1946 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.9% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.026% | 0.9% | 1595 |
| AER@2006-11-21 | AER | -0.026% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00105 | 193.5% | 0.2026% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1653% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1258% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1248% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00100 | 121.7% | 0.1214% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00109 | 109.7% | 0.1199% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1131% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00113 | 99.8% | -0.1127% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00118 | 92.6% | 0.1096% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1076% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **19,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
