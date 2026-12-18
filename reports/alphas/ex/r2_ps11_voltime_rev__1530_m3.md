# r2_ps11_voltime_rev__1530_m3

__1530 with m = 3 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.54 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 22.5% |
| cost-model cost a year | 7.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / 1.45% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.68 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.75 | 0.43 |
| residual Sharpe after momentum and reversal | 0.54 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.70 |
| rank IC x 100 | 0.33 | 0.43 |
| IC t-stat | 2.04 | 2.19 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.40 |
| Sharpe, gross, best-net half-life | 0.84 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.71 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.54** | -0.02 | 0.95 | 0.84 |
| unsmoothed (h0) | 0.75 | 0.28 | 0.01 | 0.66 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.09 | -0.11 | 0.08 | 0.26 | -0.22 | -0.76 | -0.03 | -0.27 | 0.12 | 0.24 | 0.14 | 0.15 | 0.00 | 0.71 | -1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.75 | -6.71% | 9.10% | 72.2% |
| 2 | -0.53 | 0.92 | -2.04% | 5.37% | 42.7% |
| 5 | -0.12 | 0.90 | -0.47% | 3.81% | 30.2% |
| 10 | 0.06 | 0.84 | 0.26% | 2.83% | 22.5% |
| 20 | 0.06 | 0.64 | 0.26% | 2.08% | 16.5% |
| 40 | -0.04 | 0.38 | -0.18% | 1.54% | 12.2% |
| 60 | -0.13 | 0.24 | -0.54% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.03 | -0.01 | -0.03 | -0.16 | -0.11 | -0.10 | -0.17 | -0.20 | -0.13 | 0.03 | 0.16 | 0.08 | -0.08 | -0.16 | -0.07 | 0.00 | -0.02 | -0.04 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.28 | -1.05 | 1.95 | -3.87 | 2.11 | 0.61 |
| 2013 | 0.03 | 1.93 | -1.90 | 0.58 | -5.95 | 1.05 | -0.77 |
| 2014 | 0.21 | -0.01 | -2.33 | -0.30 | -4.58 | -0.29 | -1.36 |
| 2015 | 0.59 | 0.54 | -1.55 | 0.54 | -3.34 | -0.42 | -1.35 |
| 2016 | 0.27 | 0.38 | -1.73 | 1.17 | -2.25 | 1.26 | 0.14 |
| 2017 | 0.58 | 1.29 | -1.63 | 1.44 | -3.77 | 1.36 | -0.11 |
| 2018 | 0.51 | 1.71 | -0.93 | 1.90 | -2.72 | 0.65 | -0.66 |
| 2019 | -0.28 | -0.42 | -2.60 | -1.09 | -4.98 | 1.54 | 0.31 |
| 2020 | 1.31 | 2.14 | 1.52 | 1.84 | 0.69 | 1.55 | 1.22 |
| 2021 | -0.09 | 0.34 | -0.81 | -0.12 | -2.24 | 0.70 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.55% against 3.59%).
- Against the market: long side 1.93% a year (Sharpe 0.88), short side 1.65% (Sharpe 0.93; positive = its names lagged the market); long share 54%. Raw: long 9.81%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.05% | 0.73 | 0.33 |
| mid | 40% | 1.44% | 0.93 | 0.34 |
| high | 30% | 1.09% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -1.2% | 2285 |
| CWEI@2004-01-02 |  | -0.036% | -1.0% | 1340 |
| CSTM@2013-05-23 | CSTM | 0.028% | 0.8% | 1702 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.8% | 2390 |
| GCO@2004-01-02 | GCO | 0.026% | 0.7% | 2517 |
| STRP@2013-08-01 |  | -0.026% | -0.7% | 565 |
| NX@2008-04-24 | NX | 0.026% | 0.7% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.025% | -0.7% | 2014 |
| ESI@2004-01-02 | ESI | -0.024% | -0.7% | 691 |
| SUPN@2012-05-01 | SUPN | 0.024% | 0.7% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.1998% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1820% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00119 | 145.0% | 0.1725% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00155 | 109.7% | 0.1705% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00139 | 110.5% | 0.1540% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1463% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00139 | 95.1% | -0.1317% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1304% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1262% | -0.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00126 | 97.6% | 0.1234% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.67% against 2.64%).
- Against the market: long side 1.03% a year (Sharpe 0.53), short side 1.61% (Sharpe 0.96; positive = its names lagged the market); long share 39%. Raw: long 8.92%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.59% | 1.18 | 0.33 |
| mid | 28% | 0.73% | 0.49 | 0.34 |
| high | 12% | 0.33% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -1.8% | 2285 |
| CWEI@2004-01-02 |  | -0.036% | -1.4% | 1336 |
| ZAGG@2009-11-10 | ZAGG | 0.032% | 1.2% | 1087 |
| MBI@2004-01-02 | MBI | -0.030% | -1.1% | 2517 |
| GGC@2004-01-02 |  | -0.027% | -1.0% | 1174 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.0% | 2390 |
| ASPS@2009-08-10 | ASPS | -0.026% | -1.0% | 2185 |
| GLNG@2004-01-02 | GLNG | 0.025% | 0.9% | 2517 |
| MTRX@2004-01-02 | MTRX | 0.024% | 0.9% | 2181 |
| OMER@2009-10-08 | OMER | -0.023% | -0.9% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2163% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2057% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00135 | 103.9% | -0.1406% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1399% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00106 | 124.5% | 0.1316% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1252% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00044 | 281.1% | -0.1227% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1218% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1201% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00109 | 109.7% | 0.1199% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.20 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **7,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
