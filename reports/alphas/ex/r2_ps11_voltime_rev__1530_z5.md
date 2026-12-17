# r2_ps11_voltime_rev__1530_z5

Benchmark at 15:30: -Z_5 over day t (to 15:30) and t-1 .. t-4, over sigma(t)*sqrt 5.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 1.30% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.64 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.62 |
| residual Sharpe after momentum and reversal | 0.40 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.67 |
| rank IC x 100 | 0.38 | 0.50 |
| IC t-stat | 2.27 | 2.43 |
| P&L t-stat, gross, unsmoothed | 2.31 | 1.87 |
| Sharpe, gross, best-net half-life | 0.75 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.64 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.40** | 0.01 | 0.90 | 0.78 |
| unsmoothed (h0) | 0.86 | 0.40 | 0.01 | 0.90 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.05 | -0.11 | 0.06 | 0.23 | -0.24 | -0.69 | -0.04 | -0.27 | 0.12 | 0.25 | 0.16 | 0.06 | -0.02 | 0.64 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.86 | -4.39% | 7.45% | 59.1% |
| 2 | -0.29 | 0.83 | -1.15% | 4.18% | 33.2% |
| 5 | -0.02 | 0.79 | -0.09% | 3.00% | 23.8% |
| 10 | 0.12 | 0.75 | 0.50% | 2.26% | 17.9% |
| 20 | 0.10 | 0.57 | 0.42% | 1.68% | 13.4% |
| 40 | -0.04 | 0.30 | -0.19% | 1.27% | 10.0% |
| 60 | -0.14 | 0.15 | -0.65% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.02 | 0.04 | -0.03 | -0.06 | -0.11 | -0.14 | -0.08 | -0.03 | 0.04 | 0.07 | 0.04 | 0.03 | -0.04 | -0.08 | -0.04 | 0.04 | -0.07 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.07 | -2.46 | 2.07 | -2.46 | 2.05 | 0.93 |
| 2013 | 0.49 | 1.68 | -3.70 | 1.68 | -3.70 | 0.33 | -1.02 |
| 2014 | 0.31 | 0.06 | -3.24 | 0.06 | -3.24 | -0.64 | -1.46 |
| 2015 | 0.51 | 0.96 | -2.00 | 0.96 | -2.00 | -0.62 | -1.37 |
| 2016 | 0.07 | 0.59 | -2.29 | 0.59 | -2.29 | 1.25 | 0.35 |
| 2017 | 0.59 | 0.57 | -3.38 | 0.57 | -3.38 | 1.08 | -0.02 |
| 2018 | 0.52 | 1.93 | -1.79 | 1.93 | -1.79 | 0.49 | -0.53 |
| 2019 | -0.34 | -0.73 | -3.91 | -0.73 | -3.91 | 1.70 | 0.73 |
| 2020 | 1.14 | 1.94 | 1.07 | 1.94 | 1.07 | 1.29 | 1.01 |
| 2021 | 0.14 | 0.36 | -1.21 | 0.36 | -1.21 | 1.13 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.34% against 3.30%).
- Against the market: long side 1.60% a year (Sharpe 0.79), short side 1.70% (Sharpe 0.90; positive = its names lagged the market); long share 49%. Raw: long 9.46%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.64% | 1.16 | 0.34 |
| mid | 32% | 1.07% | 0.69 | 0.34 |
| high | 18% | 0.59% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.7% | 2285 |
| GCO@2004-01-02 | GCO | 0.039% | 1.2% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.038% | -1.2% | 2013 |
| CWEI@2004-01-02 |  | -0.032% | -1.0% | 1336 |
| KOP@2006-02-01 | KOP | 0.029% | 0.9% | 2496 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.8% | 545 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.8% | 2390 |
| STRP@2013-08-01 |  | -0.024% | -0.7% | 564 |
| AVAN@2008-04-07 | CLDX | -0.024% | -0.7% | 1005 |
| AMC@2013-12-18 | AMC | -0.023% | -0.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00077 | 281.1% | -0.2168% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1754% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1721% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1682% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00068 | 229.0% | -0.1548% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1338% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1269% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1257% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1224% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1179% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.23 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **3,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
