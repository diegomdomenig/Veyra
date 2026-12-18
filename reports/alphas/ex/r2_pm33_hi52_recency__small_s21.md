# r2_pm33_hi52_recency__small_s21

Recency as of t-22, less liquid half only.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.50 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.59 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0057 / 4.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.43 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.54 | 0.41 |
| residual Sharpe after momentum and reversal | 0.50 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.49 |
| rank IC x 100 | 0.39 | 0.56 |
| IC t-stat | 3.89 | 4.48 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.27 |
| Sharpe, gross, best-net half-life | 0.55 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.23 |
| best-net half-life | 5 | 10 |
| style R² | 0.70 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.50** | 0.55 | -0.02 | 0.73 |
| unsmoothed (h0) | 0.54 | 0.44 | 0.54 | -0.01 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.02 | -0.01 | 0.00 | -0.10 | 0.79 | 0.02 | 0.25 | 0.23 | -0.25 | -0.29 | -0.16 | -0.20 | 0.17 | 0.70 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.54 | 0.26% | 1.05% | 8.3% |
| 2 | 0.25 | 0.56 | 0.71% | 0.66% | 5.3% |
| 5 | 0.28 | 0.55 | 0.82% | 0.54% | 4.3% |
| 10 | 0.26 | 0.50 | 0.75% | 0.46% | 3.7% |
| 20 | 0.18 | 0.41 | 0.54% | 0.40% | 3.2% |
| 40 | 0.14 | 0.35 | 0.42% | 0.36% | 2.9% |
| 60 | 0.16 | 0.36 | 0.48% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.40 | 0.39 | 0.39 | 0.39 | 0.39 | 0.40 | 0.39 | 0.39 | 0.39 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.37 | 0.37 | 0.38 | 0.37 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.55 | 0.12 | 0.35 | -0.24 | 0.73 | 0.35 |
| 2013 | 0.36 | 0.44 | -0.10 | 0.45 | -0.45 | 0.41 | -0.01 |
| 2014 | -0.01 | -0.21 | -0.62 | -0.35 | -0.92 | -0.11 | -0.47 |
| 2015 | 1.10 | 2.18 | 1.91 | 2.19 | 1.82 | 2.17 | 1.93 |
| 2016 | -0.12 | -1.52 | -1.88 | -1.40 | -1.91 | -1.57 | -1.87 |
| 2017 | 0.38 | 1.04 | 0.68 | 1.05 | 0.51 | 0.98 | 0.67 |
| 2018 | 0.54 | 1.28 | 0.93 | 1.25 | 0.76 | 1.23 | 0.93 |
| 2019 | 0.21 | 0.03 | -0.26 | 0.05 | -0.36 | -0.06 | -0.31 |
| 2020 | 0.30 | 0.05 | -0.14 | 0.16 | -0.08 | 0.02 | -0.16 |
| 2021 | 0.85 | 1.71 | 1.39 | 1.48 | 1.00 | 1.73 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: -22% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.68% against 1.62%).
- Against the market: long side 1.39% a year (Sharpe 0.65), short side 0.24% (Sharpe 0.11; positive = its names lagged the market); long share 85%. Raw: long 9.25%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.98% | 0.49 | 0.66 |
| mid | 40% | 0.64% | 0.45 | 0.34 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.066% | -4.1% | 1741 |
| TROX@2012-06-18 | TROX | 0.059% | 3.6% | 1654 |
| VSTO@2015-02-10 | VSTO | 0.056% | 3.4% | 1490 |
| AXSM@2015-11-19 | AXSM | 0.052% | 3.2% | 694 |
| OMI@2004-01-02 | OMI | 0.052% | 3.2% | 2366 |
| UCTT@2004-03-25 | UCTT | 0.049% | 3.0% | 1195 |
| COUP@2014-03-07 | QUOT | -0.048% | -2.9% | 1722 |
| ZGNX@2010-11-23 | ZGNX | 0.044% | 2.7% | 1573 |
| GPAC@2015-10-29 | PRPL | 0.043% | 2.6% | 441 |
| AEGR@2010-10-22 | AEGR | 0.040% | 2.5% | 681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00157 | 230.9% | -0.3623% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00182 | 193.5% | -0.3530% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00146 | 172.2% | 0.2513% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00167 | 130.0% | -0.2175% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2063% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00163 | 124.5% | 0.2027% | 1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00212 | 85.3% | -0.1809% | -1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00216 | 83.4% | 0.1801% | 1.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00231 | 74.1% | 0.1709% | 1.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00191 | 85.2% | -0.1628% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.63% against 1.56%).
- Against the market: long side 1.31% a year (Sharpe 0.62), short side 0.26% (Sharpe 0.12; positive = its names lagged the market); long share 84%. Raw: long 9.18%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.97% | 0.48 | 0.66 |
| mid | 38% | 0.60% | 0.42 | 0.34 |
| high | -0% | -0.00% | -0.27 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.063% | 4.0% | 1487 |
| MGNX@2013-10-10 | MGNX | -0.063% | -4.0% | 1648 |
| VSTO@2015-02-10 | VSTO | 0.058% | 3.7% | 1412 |
| OMI@2004-01-02 | OMI | 0.051% | 3.3% | 2144 |
| UCTT@2004-03-25 | UCTT | 0.048% | 3.1% | 1090 |
| AXSM@2015-11-19 | AXSM | 0.047% | 3.0% | 467 |
| ASTM@2004-01-02 | VCEL | 0.046% | 3.0% | 822 |
| COUP@2014-03-07 | QUOT | -0.046% | -3.0% | 1722 |
| ZGNX@2010-11-23 | ZGNX | 0.042% | 2.7% | 1315 |
| GPAC@2015-10-29 | PRPL | 0.042% | 2.7% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00160 | 230.9% | -0.3692% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00183 | 193.5% | -0.3535% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00142 | 172.2% | 0.2448% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00172 | 130.0% | -0.2242% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00153 | 124.5% | 0.1905% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1837% | 1.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00247 | 74.1% | 0.1833% | 1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00209 | 85.3% | -0.1783% | -1.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00208 | 83.4% | 0.1735% | 1.1% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00180 | -91.8% | -0.1655% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.44 | -2.19 |

## Trials

Trials in this window, every evaluation counted: **28,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
