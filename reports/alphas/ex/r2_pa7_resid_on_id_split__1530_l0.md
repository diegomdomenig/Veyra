# r2_pa7_resid_on_id_split__1530_l0

The intraday leg alone over the last 4 full sessions plus open -> 15:30 of t.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.20 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.32 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 17.4% |
| cost-model cost a year | 5.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / 1.50% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.12 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.28 | 1.12 |
| residual Sharpe after momentum and reversal | 1.20 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 1.18 |
| rank IC x 100 | 0.25 | 0.26 |
| IC t-stat | 1.96 | 1.90 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.80 |
| Sharpe, gross, best-net half-life | 1.22 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.33 |
| best-net half-life | 10 | 20 |
| style R² | 0.65 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.28 | **1.20** | -0.07 | 0.60 | 0.67 |
| unsmoothed (h0) | 1.28 | 1.09 | 0.01 | 0.62 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.35 | 0.01 | -0.12 | 0.10 | 0.28 | -0.20 | -0.70 | -0.01 | -0.25 | 0.11 | 0.24 | 0.14 | 0.17 | 0.01 | 0.65 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 1.28 | -4.06% | 7.41% | 58.8% |
| 2 | -0.28 | 1.28 | -0.78% | 4.10% | 32.6% |
| 5 | 0.15 | 1.28 | 0.41% | 2.93% | 23.2% |
| 10 | 0.34 | 1.22 | 0.96% | 2.19% | 17.4% |
| 20 | 0.31 | 0.98 | 0.87% | 1.62% | 12.9% |
| 40 | 0.14 | 0.64 | 0.40% | 1.21% | 9.6% |
| 60 | 0.02 | 0.45 | 0.05% | 1.04% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.04 | 0.02 | 0.06 | 0.04 | 0.00 | -0.03 | 0.04 | 0.04 | 0.12 | 0.12 | 0.10 | 0.06 | 0.05 | 0.03 | -0.02 | 0.01 | -0.11 | -0.17 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.08 | -0.06 | 2.36 | -3.45 | 2.40 | 0.96 |
| 2013 | 0.29 | 2.08 | -0.53 | 2.47 | -4.15 | 1.67 | -0.15 |
| 2014 | 0.20 | 1.49 | -0.29 | 1.24 | -3.46 | 0.98 | -0.35 |
| 2015 | 0.31 | 0.80 | -0.95 | 1.75 | -2.99 | 0.22 | -1.02 |
| 2016 | -0.04 | 1.37 | -0.43 | 1.09 | -3.22 | 1.66 | 0.37 |
| 2017 | 0.67 | 1.97 | -0.38 | 2.31 | -3.98 | 1.64 | -0.06 |
| 2018 | 0.25 | 0.27 | -1.70 | 2.14 | -2.96 | -0.51 | -1.86 |
| 2019 | -0.16 | 0.68 | -1.19 | -0.17 | -4.99 | 1.08 | -0.25 |
| 2020 | 0.69 | 1.80 | 1.33 | 2.05 | 0.93 | 1.74 | 1.36 |
| 2021 | 0.12 | 2.22 | 1.23 | 0.90 | -1.35 | 2.45 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.28

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 3.56% against 3.58%).
- Against the market: long side 1.98% a year (Sharpe 1.32), short side 1.60% (Sharpe 1.14; positive = its names lagged the market); long share 55%. Raw: long 9.86%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.90% | 0.80 | 0.32 |
| mid | 42% | 1.50% | 1.32 | 0.34 |
| high | 33% | 1.18% | 0.99 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.1% | 1994 |
| GME@2004-01-02 | GME | 0.038% | 1.1% | 2199 |
| TGI@2004-01-02 | TGI | 0.036% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.0% | 2517 |
| BTE@2006-03-27 | BTE | -0.031% | -0.9% | 943 |
| X@2004-01-02 | X | -0.029% | -0.8% | 2517 |
| MTW@2004-01-02 | MTW | 0.029% | 0.8% | 2328 |
| MOH@2004-01-02 | MOH | 0.028% | 0.8% | 2517 |
| CVM@2004-01-02 | CVM | 0.028% | 0.8% | 469 |
| UNFI@2004-01-02 | UNFI | -0.027% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00118 | 170.8% | 0.2019% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00138 | 120.1% | -0.1661% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00151 | 109.7% | 0.1659% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1619% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00146 | 103.9% | 0.1518% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00131 | 112.4% | -0.1472% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1291% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00133 | 95.1% | -0.1266% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1219% | 0.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1212% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.28

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.58% against 3.61%).
- Against the market: long side 1.86% a year (Sharpe 1.23), short side 1.74% (Sharpe 1.23; positive = its names lagged the market); long share 52%. Raw: long 9.75%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.52% | 1.31 | 0.32 |
| mid | 37% | 1.35% | 1.11 | 0.34 |
| high | 21% | 0.74% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.035% | 1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.034% | -0.9% | 1336 |
| KOP@2006-02-01 | KOP | 0.032% | 0.9% | 2501 |
| NVAX@2004-01-02 | NVAX | -0.031% | -0.9% | 791 |
| HZNP@2011-07-28 | HZNP | 0.030% | 0.8% | 1946 |
| GES@2004-01-02 | GES | 0.029% | 0.8% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.027% | 0.8% | 1595 |
| WNC@2004-01-02 | WNC | 0.027% | 0.7% | 2477 |
| BTE@2006-03-27 | BTE | -0.026% | -0.7% | 943 |
| RGNX@2015-09-17 | RGNX | 0.026% | 0.7% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1932% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1742% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1280% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1231% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00111 | 109.7% | 0.1219% | 0.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1169% | 0.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00120 | 92.6% | 0.1108% | 0.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00063 | 170.8% | 0.1072% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00085 | 124.5% | 0.1056% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00110 | 95.1% | -0.1042% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.19 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **20,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
