# r2_pa5_two_level_resid__n10

PA5 with 10-session sums.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.04 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.97% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.85 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 0.73 |
| residual Sharpe after momentum and reversal | 1.04 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.90 |
| rank IC x 100 | -0.08 | -0.11 |
| IC t-stat | -0.84 | -1.04 |
| P&L t-stat, gross, unsmoothed | 2.45 | 1.95 |
| Sharpe, gross, best-net half-life | 1.01 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.14 |
| best-net half-life | 10 | 20 |
| style R² | 0.50 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.13 | **1.04** | -0.13 | 0.31 | 0.43 |
| unsmoothed (h0) | 0.96 | 0.65 | -0.06 | 0.43 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.01 | -0.11 | 0.07 | 0.23 | -0.36 | -0.47 | -0.07 | -0.30 | 0.18 | 0.28 | 0.18 | 0.20 | -0.05 | 0.50 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | 0.96 | -3.48% | 5.27% | 41.8% |
| 2 | -0.36 | 1.11 | -0.72% | 2.70% | 21.4% |
| 5 | 0.01 | 1.13 | 0.03% | 1.99% | 15.8% |
| 10 | 0.15 | 1.01 | 0.31% | 1.54% | 12.2% |
| 20 | 0.12 | 0.75 | 0.27% | 1.17% | 9.3% |
| 40 | 0.03 | 0.50 | 0.08% | 0.90% | 7.1% |
| 60 | -0.01 | 0.39 | -0.02% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.04 | -0.01 | -0.01 | 0.03 | 0.06 | 0.06 | 0.07 | 0.06 | 0.07 | 0.10 | -0.03 | -0.11 | -0.14 | -0.12 | -0.11 | -0.14 | -0.14 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 2.55 | 0.95 | 1.81 | -2.83 | 2.70 | 1.57 |
| 2013 | -0.10 | 0.02 | -1.76 | 0.35 | -4.91 | -0.04 | -1.32 |
| 2014 | 0.16 | 1.69 | -0.04 | 0.89 | -3.46 | 1.47 | 0.10 |
| 2015 | -0.20 | -0.54 | -2.01 | 0.54 | -3.48 | -0.93 | -1.97 |
| 2016 | -0.19 | 2.64 | 1.18 | 0.77 | -3.29 | 2.87 | 1.81 |
| 2017 | 0.00 | 0.30 | -1.63 | 0.62 | -4.48 | 0.28 | -1.10 |
| 2018 | -0.17 | -0.30 | -1.83 | 1.43 | -2.89 | -0.79 | -1.90 |
| 2019 | -0.31 | 1.16 | -0.33 | -0.07 | -4.07 | 1.38 | 0.30 |
| 2020 | 0.10 | 1.79 | 1.28 | 1.78 | 0.66 | 1.61 | 1.20 |
| 2021 | -0.19 | 1.95 | 0.82 | 1.46 | -0.99 | 1.42 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.13

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.34% against 2.27%).
- Against the market: long side 1.21% a year (Sharpe 1.05), short side 1.06% (Sharpe 1.05; positive = its names lagged the market); long share 53%. Raw: long 9.08%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.54% | 0.63 | 0.33 |
| mid | 38% | 0.87% | 0.96 | 0.33 |
| high | 38% | 0.86% | 0.93 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.032% | 1.4% | 2516 |
| SPR@2006-11-21 | SPR | -0.027% | -1.2% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.027% | 1.2% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 1.2% | 2468 |
| INSM@2004-01-02 | INSM | 0.026% | 1.2% | 1932 |
| SSYS@2004-01-02 | SSYS | -0.026% | -1.1% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1512 |
| BTE@2006-03-27 | BTE | -0.025% | -1.1% | 943 |
| GLNG@2004-01-02 | GLNG | 0.025% | 1.1% | 2497 |
| NSI@2004-05-11 | NTRI | -0.024% | -1.1% | 1749 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2344% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1847% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1647% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00125 | 124.5% | 0.1556% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1543% | -0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00176 | 74.6% | 0.1313% | 0.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00149 | -75.9% | 0.1134% | 0.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00117 | 96.0% | -0.1127% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00046 | 230.9% | -0.1064% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1052% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.06% against 2.04%).
- Against the market: long side 1.02% a year (Sharpe 0.89), short side 1.01% (Sharpe 0.91; positive = its names lagged the market); long share 50%. Raw: long 8.90%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.40% | 0.45 | 0.33 |
| mid | 40% | 0.82% | 0.84 | 0.33 |
| high | 40% | 0.82% | 0.93 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.039% | -1.9% | 1401 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.4% | 1481 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.3% | 1512 |
| PCR@2004-01-02 | TPC | 0.026% | 1.3% | 2506 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.3% | 2487 |
| INSM@2004-01-02 | INSM | 0.024% | 1.2% | 1922 |
| MGNX@2013-10-10 | MGNX | 0.024% | 1.2% | 1399 |
| BTE@2006-03-27 | BTE | -0.023% | -1.1% | 943 |
| LOCO@2014-07-25 | LOCO | 0.023% | 1.1% | 1428 |
| HOLI@2008-08-01 | HOLI | 0.023% | 1.1% | 2360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1949% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1391% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00131 | 95.1% | -0.1248% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1216% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1171% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00150 | 74.6% | 0.1121% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00092 | 112.2% | -0.1030% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00090 | 108.0% | -0.0975% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00077 | 119.6% | 0.0923% | 0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00052 | 172.2% | 0.0902% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.08 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **5,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
