# r2_pa1_etf_resid_s__w120

PA1 with a 120-session fit and OU window (plateau check).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.08 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 11% / 0% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.96% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.96 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.94 |
| residual Sharpe after momentum and reversal | 0.79 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.99 |
| rank IC x 100 | 0.19 | 0.22 |
| IC t-stat | 1.74 | 1.87 |
| P&L t-stat, gross, unsmoothed | 2.66 | 2.59 |
| Sharpe, gross, best-net half-life | 0.99 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.44 |
| best-net half-life | 5 | 5 |
| style R² | 0.33 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.79** | -0.06 | 0.35 | 0.37 |
| unsmoothed (h0) | 1.03 | 0.70 | -0.03 | 0.45 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | 0.00 | -0.12 | 0.06 | 0.24 | -0.15 | -0.42 | 0.02 | -0.24 | 0.08 | 0.19 | 0.17 | 0.14 | 0.01 | 0.33 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 1.03 | -0.77% | 2.96% | 23.5% |
| 2 | 0.32 | 1.05 | 0.70% | 1.33% | 10.6% |
| 5 | 0.41 | 0.99 | 0.84% | 0.93% | 7.4% |
| 10 | 0.35 | 0.84 | 0.69% | 0.73% | 5.8% |
| 20 | 0.24 | 0.66 | 0.48% | 0.61% | 4.8% |
| 40 | 0.11 | 0.47 | 0.23% | 0.53% | 4.2% |
| 60 | 0.05 | 0.38 | 0.12% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.19 | 0.17 | 0.18 | 0.18 | 0.17 | 0.15 | 0.12 | 0.10 | 0.08 | 0.05 | 0.03 | 0.00 | 0.01 | 0.01 | -0.03 | -0.04 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.95 | 0.80 | 1.76 | -0.67 | 2.35 | 1.51 |
| 2013 | -0.06 | -0.74 | -2.13 | -1.00 | -3.87 | -0.55 | -1.56 |
| 2014 | 0.22 | 0.34 | -0.72 | 0.11 | -1.99 | 0.11 | -0.67 |
| 2015 | -0.11 | 0.18 | -0.80 | 0.20 | -1.79 | -0.02 | -0.72 |
| 2016 | 0.53 | 2.22 | 1.11 | 2.16 | -0.01 | 2.17 | 1.35 |
| 2017 | 0.12 | 0.70 | -0.45 | 0.80 | -1.63 | 0.56 | -0.29 |
| 2018 | 0.10 | 0.95 | -0.20 | 1.18 | -1.07 | 0.70 | -0.16 |
| 2019 | 0.22 | 0.81 | -0.14 | 0.51 | -1.42 | 1.02 | 0.30 |
| 2020 | 0.49 | 2.03 | 1.70 | 2.25 | 1.64 | 1.85 | 1.56 |
| 2021 | 0.07 | 1.39 | 0.64 | 1.23 | -0.14 | 1.23 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.31% against 2.28%).
- Against the market: long side 1.13% a year (Sharpe 1.09), short side 1.14% (Sharpe 0.92; positive = its names lagged the market); long share 50%. Raw: long 9.01%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.74% | 0.84 | 0.33 |
| mid | 34% | 0.77% | 0.86 | 0.33 |
| high | 34% | 0.77% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.031% | 1.3% | 2393 |
| INSM@2004-01-02 | INSM | 0.029% | 1.3% | 1933 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.3% | 1771 |
| X@2004-01-02 | X | -0.029% | -1.3% | 2337 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.2% | 1329 |
| ZGNX@2010-11-23 | ZGNX | 0.026% | 1.1% | 1393 |
| HIBB@2004-01-02 | HIBB | -0.025% | -1.1% | 2341 |
| RH@2012-11-02 | RH | -0.024% | -1.1% | 1888 |
| ECOM@2013-05-23 | ECOM | 0.024% | 1.0% | 645 |
| AMHC@2004-01-02 | TVTY | -0.023% | -1.0% | 2212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00077 | 281.1% | -0.2154% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2011% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1667% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00121 | 119.6% | 0.1450% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1365% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1270% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1164% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1140% | -0.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00145 | 68.6% | -0.0996% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00043 | 230.9% | 0.0996% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.46% against 2.44%).
- Against the market: long side 1.11% a year (Sharpe 1.02), short side 1.33% (Sharpe 0.95; positive = its names lagged the market); long share 46%. Raw: long 8.99%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.92% | 0.99 | 0.33 |
| mid | 37% | 0.90% | 0.93 | 0.33 |
| high | 25% | 0.62% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.036% | -1.5% | 1698 |
| X@2004-01-02 | X | -0.030% | -1.2% | 2281 |
| INSM@2004-01-02 | INSM | 0.029% | 1.2% | 1875 |
| ITCI@2014-01-31 | ITCI | -0.028% | -1.1% | 1342 |
| ZGNX@2010-11-23 | ZGNX | 0.027% | 1.1% | 1345 |
| GCO@2004-01-02 | GCO | 0.025% | 1.0% | 2458 |
| MGNX@2013-10-10 | MGNX | 0.025% | 1.0% | 1279 |
| TGI@2004-01-02 | TGI | 0.025% | 1.0% | 2337 |
| AHC@2004-01-02 | HES | 0.024% | 1.0% | 2397 |
| CLVS@2011-11-16 | CLVS | -0.024% | -1.0% | 1480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2268% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2244% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1650% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00121 | 119.6% | 0.1442% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00114 | 121.7% | 0.1392% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00112 | 120.1% | -0.1345% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1278% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1168% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00105 | 109.7% | 0.1149% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00118 | 95.2% | -0.1124% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.08 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **8,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
