# r2_pa5_two_level_resid__l0_g63

__l0 with gamma fitted over 63 sessions.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 13.2% |
| cost-model cost a year | 3.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.00% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.92 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.01 | 0.92 |
| residual Sharpe after momentum and reversal | 1.01 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.96 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.38 | -0.22 |
| P&L t-stat, gross, unsmoothed | 2.25 | 1.98 |
| Sharpe, gross, best-net half-life | 0.87 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **1.01** | -0.12 | 0.52 | 0.60 |
| unsmoothed (h0) | 1.01 | 0.70 | -0.01 | 0.59 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | -0.02 | -0.10 | 0.07 | 0.25 | -0.46 | -0.49 | -0.11 | -0.32 | 0.21 | 0.31 | 0.20 | 0.22 | -0.08 | 0.60 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 1.01 | -5.08% | 7.37% | 58.5% |
| 2 | -0.62 | 1.11 | -1.58% | 4.15% | 32.9% |
| 5 | -0.08 | 1.14 | -0.22% | 2.98% | 23.7% |
| 10 | 0.18 | 1.10 | 0.50% | 2.25% | 17.8% |
| 20 | 0.20 | 0.87 | 0.58% | 1.66% | 13.2% |
| 40 | 0.09 | 0.58 | 0.28% | 1.25% | 9.9% |
| 60 | 0.02 | 0.44 | 0.07% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.02 | 0.02 | -0.02 | -0.04 | -0.05 | 0.01 | 0.04 | 0.07 | 0.09 | 0.09 | 0.04 | 0.03 | -0.02 | -0.07 | -0.03 | -0.13 | -0.21 | -0.17 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.11 | 0.05 | 3.08 | -2.93 | 2.41 | 1.53 |
| 2013 | 0.01 | 0.85 | -1.62 | 1.83 | -5.05 | 0.23 | -0.87 |
| 2014 | -0.06 | 1.55 | -0.39 | 0.56 | -4.36 | 0.95 | -0.14 |
| 2015 | -0.04 | 0.28 | -1.51 | 0.92 | -4.17 | -0.80 | -1.60 |
| 2016 | -0.58 | 1.80 | -0.10 | -0.65 | -5.47 | 2.17 | 1.26 |
| 2017 | 0.28 | 0.88 | -1.52 | 1.78 | -4.90 | 0.58 | -0.51 |
| 2018 | 0.05 | 0.30 | -1.66 | 1.56 | -3.63 | -0.73 | -1.59 |
| 2019 | -0.60 | 0.82 | -1.02 | -0.83 | -5.99 | 1.37 | 0.54 |
| 2020 | 0.19 | 1.61 | 1.09 | 1.79 | 0.54 | 1.34 | 1.02 |
| 2021 | -0.05 | 2.19 | 1.04 | 1.43 | -1.43 | 1.34 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.06% against 3.01%).
- Against the market: long side 1.61% a year (Sharpe 1.12), short side 1.41% (Sharpe 1.07; positive = its names lagged the market); long share 53%. Raw: long 9.48%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.40% | 0.39 | 0.33 |
| mid | 45% | 1.34% | 1.21 | 0.33 |
| high | 42% | 1.27% | 1.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.2% | 1964 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.1% | 1441 |
| UAUA@2006-02-02 | UAL | 0.030% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.0% | 2502 |
| BTE@2006-03-27 | BTE | -0.029% | -1.0% | 943 |
| INSP@2004-01-02 | BCOR | -0.026% | -0.9% | 2401 |
| PCR@2004-01-02 | TPC | 0.025% | 0.8% | 2517 |
| PCG@2004-01-02 | PCG | 0.024% | 0.8% | 2386 |
| DSW@2005-06-29 | DBI | 0.024% | 0.8% | 2075 |
| MXWL@2004-01-02 | MXWL | -0.024% | -0.8% | 886 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00197 | 109.7% | 0.2159% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1882% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00158 | 112.4% | -0.1777% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00210 | 74.6% | 0.1568% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1478% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1369% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1358% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00175 | -75.9% | 0.1330% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1291% | -0.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00168 | 74.3% | -0.1246% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.53% against 2.54%).
- Against the market: long side 1.31% a year (Sharpe 0.97), short side 1.23% (Sharpe 0.96; positive = its names lagged the market); long share 52%. Raw: long 9.19%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.49% | 0.49 | 0.33 |
| mid | 39% | 0.99% | 0.89 | 0.33 |
| high | 42% | 1.05% | 0.99 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.032% | 1.3% | 1431 |
| CWEI@2004-01-02 |  | -0.031% | -1.2% | 1338 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.1% | 876 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.0% | 1418 |
| CLF@2004-01-02 | CLF | -0.026% | -1.0% | 2031 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.0% | 2365 |
| VECO@2004-01-02 | VECO | 0.026% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.025% | 1.0% | 2492 |
| TEX@2004-01-02 | TEX | 0.024% | 1.0% | 2517 |
| BZH@2004-01-02 | BZH | 0.024% | 1.0% | 2216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1557% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1514% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1431% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00119 | 109.7% | 0.1302% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00061 | 193.5% | 0.1177% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1119% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1115% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00086 | 121.7% | 0.1045% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00072 | 145.0% | 0.1039% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00087 | 112.4% | -0.0981% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **11,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
