# r2_lc59_flow_twin_rev__w3

Minus own 3-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.93 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.15 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.57 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 17.4% |
| cost-model cost a year | 5.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 1.20% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.95 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.05 | 0.84 |
| residual Sharpe after momentum and reversal | 0.93 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.00 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.40 | 0.34 |
| P&L t-stat, gross, unsmoothed | 2.57 | 2.20 |
| Sharpe, gross, best-net half-life | 0.87 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.10 | **0.93** | -0.09 | 0.60 | 0.62 |
| unsmoothed (h0) | 1.05 | 0.74 | 0.00 | 0.52 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | -0.02 | -0.09 | 0.06 | 0.23 | -0.41 | -0.50 | -0.07 | -0.32 | 0.17 | 0.26 | 0.18 | 0.10 | -0.06 | 0.57 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 1.05 | -7.30% | 9.65% | 76.6% |
| 2 | -1.05 | 1.08 | -2.93% | 5.69% | 45.1% |
| 5 | -0.37 | 1.10 | -1.07% | 3.99% | 31.7% |
| 10 | -0.05 | 1.06 | -0.15% | 2.97% | 23.6% |
| 20 | 0.04 | 0.87 | 0.11% | 2.19% | 17.4% |
| 40 | -0.05 | 0.56 | -0.15% | 1.64% | 13.0% |
| 60 | -0.10 | 0.42 | -0.31% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | -0.07 | -0.07 | 0.03 | 0.08 | 0.06 | -0.07 | 0.00 | 0.04 | 0.14 | 0.01 | -0.01 | -0.00 | 0.04 | 0.00 | -0.10 | -0.12 | -0.19 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 2.28 | -0.45 | 3.97 | -3.28 | 2.88 | 1.66 |
| 2013 | 0.17 | 1.42 | -1.87 | 1.96 | -7.01 | 0.84 | -0.66 |
| 2014 | -0.30 | 1.05 | -1.36 | 0.54 | -6.25 | 0.45 | -0.85 |
| 2015 | 0.08 | 0.43 | -2.17 | 1.16 | -5.83 | -0.81 | -1.97 |
| 2016 | -0.34 | 1.15 | -1.26 | 0.25 | -6.04 | 1.08 | -0.08 |
| 2017 | 0.41 | 0.53 | -2.32 | 1.60 | -6.22 | -0.01 | -1.33 |
| 2018 | 0.36 | 1.52 | -1.08 | 2.56 | -4.38 | 0.15 | -0.91 |
| 2019 | -0.50 | 0.08 | -2.28 | -1.15 | -7.75 | 0.87 | -0.21 |
| 2020 | -0.01 | 1.46 | 0.87 | 1.32 | -0.32 | 1.31 | 0.93 |
| 2021 | -0.10 | 2.59 | 1.17 | 1.33 | -2.38 | 1.93 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.10

- Top 1% of name-days: 76% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.24% against 3.18%).
- Against the market: long side 1.63% a year (Sharpe 0.98), short side 1.55% (Sharpe 1.04; positive = its names lagged the market); long share 51%. Raw: long 9.47%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.50% | 0.43 | 0.34 |
| mid | 50% | 1.60% | 1.42 | 0.33 |
| high | 34% | 1.08% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.033% | 1.0% | 2517 |
| DSW@2005-06-29 | DBI | 0.030% | 1.0% | 2075 |
| UNFI@2004-01-02 | UNFI | -0.030% | -1.0% | 2517 |
| INSP@2004-01-02 | BCOR | -0.029% | -0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.9% | 901 |
| PVAC@2016-12-28 | PVAC | 0.027% | 0.8% | 327 |
| OMER@2009-10-08 | OMER | 0.027% | 0.8% | 1503 |
| FARO@2004-01-02 | FARO | 0.027% | 0.8% | 2517 |
| AHC@2004-01-02 | HES | 0.027% | 0.8% | 2517 |
| TDS@2004-01-02 | TDS | 0.026% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00137 | 193.5% | -0.2660% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00206 | 112.4% | -0.2317% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00086 | 229.0% | -0.1980% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 130.4% | 0.1924% | 0.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00274 | -62.9% | 0.1723% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00154 | 109.7% | 0.1692% | 0.5% |  |
| 2021-12-01 | BYSI@2017-03-09 | BYSI | -0.00253 | -61.4% | 0.1555% | 0.5% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00331 | -46.8% | -0.1550% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1534% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00160 | 95.1% | -0.1516% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.55% against 2.60%).
- Against the market: long side 1.42% a year (Sharpe 0.99), short side 1.19% (Sharpe 0.92; positive = its names lagged the market); long share 54%. Raw: long 9.26%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.88% | 0.87 | 0.34 |
| mid | 44% | 1.13% | 1.02 | 0.33 |
| high | 23% | 0.59% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.044% | 1.7% | 1176 |
| CVNA@2017-04-28 | CVNA | 0.031% | 1.2% | 843 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.1% | 1643 |
| CARA@2014-01-31 | CARA | -0.029% | -1.1% | 1074 |
| WATT@2014-03-28 | WATT | 0.029% | 1.1% | 653 |
| AVII@2004-01-02 | SRPT | -0.029% | -1.1% | 2229 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.026% | 1.0% | 1194 |
| CONN@2004-01-02 | CONN | -0.026% | -1.0% | 1955 |
| AMG@2004-01-02 | AMG | 0.026% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00101 | 295.4% | 0.2974% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1633% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00131 | 121.7% | 0.1593% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1497% | 0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00078 | 188.8% | 0.1477% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1359% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00137 | -87.3% | -0.1200% | -0.5% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1167% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1165% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1056% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.10 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
