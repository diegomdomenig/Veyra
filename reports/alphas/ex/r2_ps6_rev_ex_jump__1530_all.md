# r2_ps6_rev_ex_jump__1530_all

Benchmark at the same timing as __1530: minus the sum of z over day t (to 15:30) and t-1 .. t-4 over sqrt 5, no split.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 18.0% |
| cost-model cost a year | 5.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / 1.30% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.64 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.64 |
| residual Sharpe after momentum and reversal | 0.42 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.66 |
| rank IC x 100 | 0.38 | 0.50 |
| IC t-stat | 2.30 | 2.47 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.89 |
| Sharpe, gross, best-net half-life | 0.74 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.64 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.42** | 0.01 | 0.90 | 0.78 |
| unsmoothed (h0) | 0.87 | 0.42 | 0.01 | 0.90 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.05 | -0.11 | 0.06 | 0.23 | -0.24 | -0.69 | -0.04 | -0.27 | 0.12 | 0.25 | 0.16 | 0.06 | -0.02 | 0.64 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.87 | -4.36% | 7.41% | 58.8% |
| 2 | -0.31 | 0.83 | -1.20% | 4.19% | 33.2% |
| 5 | -0.04 | 0.79 | -0.16% | 3.01% | 23.9% |
| 10 | 0.11 | 0.74 | 0.45% | 2.27% | 18.0% |
| 20 | 0.10 | 0.57 | 0.40% | 1.69% | 13.4% |
| 40 | -0.04 | 0.30 | -0.18% | 1.27% | 10.1% |
| 60 | -0.14 | 0.16 | -0.63% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.02 | 0.04 | -0.03 | -0.06 | -0.11 | -0.14 | -0.08 | -0.03 | 0.04 | 0.07 | 0.04 | 0.03 | -0.03 | -0.07 | -0.03 | 0.04 | -0.07 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.06 | -2.45 | 2.06 | -2.45 | 2.06 | 0.94 |
| 2013 | 0.50 | 1.69 | -3.70 | 1.69 | -3.70 | 0.31 | -1.04 |
| 2014 | 0.31 | 0.03 | -3.27 | 0.03 | -3.27 | -0.64 | -1.46 |
| 2015 | 0.51 | 0.97 | -1.99 | 0.97 | -1.99 | -0.65 | -1.41 |
| 2016 | 0.08 | 0.60 | -2.27 | 0.60 | -2.27 | 1.25 | 0.35 |
| 2017 | 0.60 | 0.59 | -3.35 | 0.59 | -3.35 | 1.08 | -0.03 |
| 2018 | 0.51 | 1.90 | -1.81 | 1.90 | -1.81 | 0.52 | -0.51 |
| 2019 | -0.34 | -0.75 | -3.93 | -0.75 | -3.93 | 1.72 | 0.74 |
| 2020 | 1.15 | 1.98 | 1.10 | 1.98 | 1.10 | 1.26 | 0.97 |
| 2021 | 0.15 | 0.37 | -1.19 | 0.37 | -1.19 | 1.13 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.34% against 3.30%).
- Against the market: long side 1.60% a year (Sharpe 0.79), short side 1.70% (Sharpe 0.92; positive = its names lagged the market); long share 48%. Raw: long 9.46%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.62% | 1.17 | 0.34 |
| mid | 32% | 1.06% | 0.70 | 0.34 |
| high | 19% | 0.62% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.7% | 2285 |
| GCO@2004-01-02 | GCO | 0.039% | 1.2% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.038% | -1.1% | 2013 |
| CWEI@2004-01-02 |  | -0.033% | -1.0% | 1336 |
| KOP@2006-02-01 | KOP | 0.029% | 0.9% | 2496 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.8% | 545 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.7% | 2390 |
| X@2004-01-02 | X | -0.024% | -0.7% | 2517 |
| AVAN@2008-04-07 | CLDX | -0.023% | -0.7% | 1005 |
| STRP@2013-08-01 |  | -0.023% | -0.7% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00076 | 281.1% | -0.2144% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1753% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1709% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1689% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00068 | 229.0% | -0.1555% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1341% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1272% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1271% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1195% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1177% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.23 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **2,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
