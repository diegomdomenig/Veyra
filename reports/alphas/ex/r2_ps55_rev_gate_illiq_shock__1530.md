# r2_ps55_rev_gate_illiq_shock__1530

PS55 main on the 15:30 panel: Z_3 ends at 15:30 of t, the newest spread term q(t-1) uses day t's 09:30-15:30 range and last trade, av_5 today's partial volume.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.87 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 24.1% |
| cost-model cost a year | 7.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.10% / 1.67% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.44 |
| residual Sharpe after momentum and reversal | 0.87 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.79 |
| rank IC x 100 | 0.44 | 0.51 |
| IC t-stat | 2.67 | 2.56 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.40 |
| Sharpe, gross, best-net half-life | 0.93 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.06 |
| best-net half-life | 10 | 20 |
| style R² | 0.71 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.87** | -0.03 | 0.96 | 0.85 |
| unsmoothed (h0) | 0.85 | 0.42 | 0.01 | 0.65 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.07 | -0.10 | 0.07 | 0.25 | -0.22 | -0.75 | -0.02 | -0.27 | 0.12 | 0.25 | 0.15 | 0.16 | 0.00 | 0.71 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 0.85 | -7.08% | 9.81% | 77.9% |
| 2 | -0.52 | 1.05 | -2.02% | 5.85% | 46.4% |
| 5 | -0.07 | 1.01 | -0.29% | 4.10% | 32.5% |
| 10 | 0.12 | 0.93 | 0.48% | 3.04% | 24.1% |
| 20 | 0.12 | 0.72 | 0.48% | 2.23% | 17.7% |
| 40 | -0.01 | 0.43 | -0.05% | 1.65% | 13.1% |
| 60 | -0.11 | 0.27 | -0.47% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.16 | 0.06 | -0.06 | -0.11 | -0.06 | 0.01 | -0.12 | -0.21 | -0.12 | 0.06 | 0.19 | 0.07 | -0.08 | -0.12 | -0.05 | 0.05 | 0.03 | 0.04 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.79 | -0.74 | 2.14 | -4.23 | 2.52 | 1.01 |
| 2013 | 0.21 | 2.22 | -1.86 | 1.00 | -6.01 | 1.17 | -0.68 |
| 2014 | 0.32 | -0.12 | -2.51 | -0.32 | -4.63 | -0.43 | -1.50 |
| 2015 | 0.62 | 0.67 | -1.55 | 0.72 | -3.43 | -0.44 | -1.42 |
| 2016 | 0.41 | 0.73 | -1.58 | 1.52 | -2.27 | 1.41 | 0.22 |
| 2017 | 0.68 | 1.41 | -1.59 | 1.43 | -3.99 | 1.32 | -0.14 |
| 2018 | 0.45 | 1.97 | -0.84 | 1.92 | -3.00 | 0.86 | -0.55 |
| 2019 | -0.10 | -0.21 | -2.57 | -0.73 | -4.94 | 1.65 | 0.34 |
| 2020 | 1.45 | 2.30 | 1.62 | 2.05 | 0.80 | 1.72 | 1.35 |
| 2021 | -0.13 | 0.27 | -0.96 | -0.37 | -2.64 | 0.80 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 4.12% against 4.08%).
- Against the market: long side 2.25% a year (Sharpe 1.03), short side 1.83% (Sharpe 1.01; positive = its names lagged the market); long share 55%. Raw: long 10.13%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.56% | 1.09 | 0.32 |
| mid | 35% | 1.45% | 0.93 | 0.34 |
| high | 26% | 1.08% | 0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -1.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.037% | -0.9% | 1491 |
| CWEI@2004-01-02 |  | -0.031% | -0.8% | 1340 |
| GCO@2004-01-02 | GCO | 0.030% | 0.7% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.7% | 2390 |
| INSM@2004-01-02 | INSM | 0.027% | 0.7% | 2054 |
| NAV@2004-01-02 |  | 0.026% | 0.6% | 2394 |
| SPPI@2004-01-02 | SPPI | 0.026% | 0.6% | 1592 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.6% | 1638 |
| SLCA@2012-02-01 | SLCA | 0.025% | 0.6% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00166 | 134.8% | -0.2241% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2222% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00224 | 95.2% | -0.2136% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1762% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00133 | 119.6% | 0.1593% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1584% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1537% | -0.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00134 | 110.5% | 0.1478% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00152 | 95.1% | -0.1445% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00208 | 67.9% | -0.1411% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.05% against 2.99%).
- Against the market: long side 1.24% a year (Sharpe 0.63), short side 1.75% (Sharpe 1.04; positive = its names lagged the market); long share 41%. Raw: long 9.12%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.04% | 1.54 | 0.33 |
| mid | 23% | 0.70% | 0.47 | 0.34 |
| high | 8% | 0.24% | 0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -2.5% | 2285 |
| AMC@2013-12-18 | AMC | -0.039% | -1.3% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.030% | 1.0% | 1951 |
| ASPS@2009-08-10 | ASPS | -0.029% | -1.0% | 2185 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.9% | 545 |
| CWEI@2004-01-02 |  | -0.026% | -0.9% | 1336 |
| GES@2004-01-02 | GES | 0.025% | 0.8% | 2517 |
| GGC@2004-01-02 |  | -0.025% | -0.8% | 1174 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| MTRX@2004-01-02 | MTRX | 0.024% | 0.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00087 | 295.4% | 0.2573% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00205 | 95.2% | -0.1948% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1842% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1767% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1647% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1454% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1376% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1368% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00047 | 281.1% | -0.1312% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00119 | 103.9% | -0.1233% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.28 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **57,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
