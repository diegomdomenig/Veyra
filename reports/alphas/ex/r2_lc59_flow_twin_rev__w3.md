# r2_lc59_flow_twin_rev__w3

Minus own 3-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.86 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.13 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 17.4% |
| cost-model cost a year | 5.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 1.25% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.95 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.00 | 0.81 |
| residual Sharpe after momentum and reversal | 0.86 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.99 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.17 | 0.16 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.09 |
| Sharpe, gross, best-net half-life | 0.88 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.86** | -0.09 | 0.60 | 0.62 |
| unsmoothed (h0) | 1.00 | 0.62 | 0.01 | 0.52 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | -0.02 | -0.09 | 0.07 | 0.25 | -0.40 | -0.51 | -0.05 | -0.34 | 0.18 | 0.27 | 0.18 | 0.19 | -0.05 | 0.57 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 1.00 | -7.40% | 9.65% | 76.6% |
| 2 | -1.06 | 1.07 | -2.95% | 5.68% | 45.1% |
| 5 | -0.39 | 1.08 | -1.12% | 3.99% | 31.7% |
| 10 | -0.07 | 1.05 | -0.21% | 2.97% | 23.6% |
| 20 | 0.04 | 0.88 | 0.12% | 2.19% | 17.4% |
| 40 | -0.01 | 0.60 | -0.04% | 1.64% | 13.0% |
| 60 | -0.07 | 0.44 | -0.23% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.02 | -0.08 | -0.06 | 0.03 | 0.08 | 0.06 | -0.08 | -0.01 | 0.02 | 0.14 | 0.02 | -0.01 | -0.01 | 0.03 | -0.01 | -0.10 | -0.11 | -0.17 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 2.19 | -0.53 | 3.83 | -3.54 | 2.74 | 1.53 |
| 2013 | 0.10 | 1.22 | -2.07 | 1.73 | -7.27 | 0.84 | -0.64 |
| 2014 | -0.30 | 0.91 | -1.50 | 0.27 | -6.50 | 0.50 | -0.80 |
| 2015 | 0.02 | 0.50 | -2.06 | 0.98 | -5.89 | -0.78 | -1.94 |
| 2016 | -0.41 | 1.12 | -1.27 | 0.13 | -6.23 | 1.19 | 0.03 |
| 2017 | 0.36 | 0.64 | -2.14 | 1.69 | -6.08 | 0.26 | -1.01 |
| 2018 | 0.40 | 1.30 | -1.26 | 2.56 | -4.33 | 0.01 | -1.06 |
| 2019 | -0.51 | 0.16 | -2.19 | -1.16 | -7.62 | 0.98 | -0.10 |
| 2020 | 0.02 | 1.48 | 0.88 | 1.39 | -0.22 | 1.31 | 0.92 |
| 2021 | -0.10 | 2.56 | 1.15 | 1.22 | -2.56 | 1.77 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 75% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 3.16% against 3.12%).
- Against the market: long side 1.58% a year (Sharpe 0.95), short side 1.55% (Sharpe 1.03; positive = its names lagged the market); long share 50%. Raw: long 9.45%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.47% | 0.41 | 0.33 |
| mid | 49% | 1.53% | 1.35 | 0.34 |
| high | 36% | 1.12% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.032% | 1.0% | 2517 |
| DSW@2005-06-29 | DBI | 0.031% | 1.0% | 2075 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.0% | 2517 |
| OMER@2009-10-08 | OMER | 0.029% | 0.9% | 1503 |
| INSP@2004-01-02 | BCOR | -0.029% | -0.9% | 2517 |
| FARO@2004-01-02 | FARO | 0.028% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.9% | 901 |
| AHC@2004-01-02 | HES | 0.028% | 0.9% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.027% | 0.9% | 895 |
| PVAC@2016-12-28 | PVAC | 0.026% | 0.8% | 327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00136 | 193.5% | -0.2640% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00209 | 112.4% | -0.2352% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00122 | 172.2% | 0.2094% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 130.4% | 0.1940% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00154 | 109.7% | 0.1688% | 0.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00267 | -62.9% | 0.1680% | 0.5% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00327 | -46.8% | -0.1530% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00160 | 95.1% | -0.1524% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1522% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1488% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.45% against 2.50%).
- Against the market: long side 1.36% a year (Sharpe 0.94), short side 1.14% (Sharpe 0.87; positive = its names lagged the market); long share 54%. Raw: long 9.23%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.80% | 0.79 | 0.34 |
| mid | 44% | 1.11% | 0.99 | 0.33 |
| high | 24% | 0.59% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.042% | 1.7% | 1176 |
| CVNA@2017-04-28 | CVNA | 0.031% | 1.2% | 843 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.2% | 1643 |
| WATT@2014-03-28 | WATT | 0.029% | 1.2% | 653 |
| CONN@2004-01-02 | CONN | -0.028% | -1.1% | 1955 |
| RAD@2004-01-02 | RAD | -0.027% | -1.1% | 1439 |
| CARA@2014-01-31 | CARA | -0.027% | -1.1% | 1095 |
| BAS@2005-12-09 | BAS | 0.027% | 1.1% | 1194 |
| GCO@2004-01-02 | GCO | 0.027% | 1.1% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.026% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2953% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1607% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00132 | 121.7% | 0.1600% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1476% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1362% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00087 | 146.0% | 0.1269% | 0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00137 | -87.3% | -0.1193% | -0.5% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00067 | 172.2% | 0.1159% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00101 | 112.4% | -0.1136% | -0.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00108 | 103.9% | -0.1127% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.10 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **8,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
