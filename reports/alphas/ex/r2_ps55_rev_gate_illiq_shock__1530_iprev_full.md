# r2_ps55_rev_gate_illiq_shock__1530_iprev_full

15:30 Z_3 times (1 + I), I on bars to t-1 (catalogue form).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.10 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 24.0% |
| cost-model cost a year | 7.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / 1.60% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.47 |
| residual Sharpe after momentum and reversal | 0.89 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.79 |
| rank IC x 100 | 0.46 | 0.54 |
| IC t-stat | 2.82 | 2.69 |
| P&L t-stat, gross, unsmoothed | 2.42 | 1.49 |
| Sharpe, gross, best-net half-life | 0.93 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.06 |
| best-net half-life | 10 | 20 |
| style R² | 0.71 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.06 | **0.89** | -0.03 | 0.97 | 0.85 |
| unsmoothed (h0) | 0.88 | 0.46 | 0.00 | 0.66 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.07 | -0.10 | 0.07 | 0.25 | -0.22 | -0.75 | -0.02 | -0.28 | 0.12 | 0.25 | 0.15 | 0.16 | 0.00 | 0.71 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.88 | -6.94% | 9.82% | 77.9% |
| 2 | -0.49 | 1.06 | -1.94% | 5.83% | 46.3% |
| 5 | -0.06 | 1.01 | -0.26% | 4.08% | 32.4% |
| 10 | 0.12 | 0.93 | 0.49% | 3.02% | 24.0% |
| 20 | 0.11 | 0.71 | 0.47% | 2.22% | 17.6% |
| 40 | -0.01 | 0.43 | -0.06% | 1.64% | 13.1% |
| 60 | -0.11 | 0.26 | -0.48% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.16 | 0.06 | -0.06 | -0.11 | -0.06 | 0.02 | -0.12 | -0.21 | -0.13 | 0.06 | 0.19 | 0.06 | -0.08 | -0.12 | -0.05 | 0.04 | 0.03 | 0.04 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.92 | -0.60 | 2.32 | -4.05 | 2.59 | 1.08 |
| 2013 | 0.28 | 2.25 | -1.82 | 1.18 | -5.84 | 1.15 | -0.70 |
| 2014 | 0.38 | -0.01 | -2.38 | -0.18 | -4.49 | -0.39 | -1.45 |
| 2015 | 0.64 | 0.69 | -1.52 | 0.74 | -3.39 | -0.43 | -1.40 |
| 2016 | 0.45 | 0.81 | -1.48 | 1.64 | -2.11 | 1.45 | 0.28 |
| 2017 | 0.71 | 1.45 | -1.52 | 1.46 | -3.90 | 1.34 | -0.12 |
| 2018 | 0.43 | 1.95 | -0.83 | 1.88 | -2.97 | 0.84 | -0.55 |
| 2019 | -0.10 | -0.24 | -2.58 | -0.68 | -4.87 | 1.58 | 0.28 |
| 2020 | 1.46 | 2.29 | 1.62 | 2.04 | 0.80 | 1.69 | 1.33 |
| 2021 | -0.12 | 0.22 | -1.00 | -0.38 | -2.63 | 0.77 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.06

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 4.19% against 4.14%).
- Against the market: long side 2.31% a year (Sharpe 1.05), short side 1.84% (Sharpe 1.00; positive = its names lagged the market); long share 56%. Raw: long 10.19%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.59% | 1.11 | 0.33 |
| mid | 35% | 1.45% | 0.93 | 0.34 |
| high | 27% | 1.10% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -1.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.037% | -0.9% | 1491 |
| GCO@2004-01-02 | GCO | 0.031% | 0.7% | 2517 |
| CWEI@2004-01-02 |  | -0.030% | -0.7% | 1340 |
| SPPI@2004-01-02 | SPPI | 0.027% | 0.7% | 1592 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.6% | 2390 |
| INSM@2004-01-02 | INSM | 0.025% | 0.6% | 2055 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.6% | 1638 |
| SLCA@2012-02-01 | SLCA | 0.025% | 0.6% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.024% | 0.6% | 1702 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2334% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00165 | 134.8% | -0.2221% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00223 | 95.2% | -0.2124% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1838% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1631% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1597% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00133 | 119.6% | 0.1596% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00150 | 95.1% | -0.1430% | -0.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00208 | 67.9% | -0.1409% | -0.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00127 | 110.5% | 0.1401% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.21% against 3.13%).
- Against the market: long side 1.42% a year (Sharpe 0.72), short side 1.71% (Sharpe 1.00; positive = its names lagged the market); long share 45%. Raw: long 9.30%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 2.10% | 1.57 | 0.33 |
| mid | 23% | 0.72% | 0.48 | 0.34 |
| high | 10% | 0.30% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -2.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.037% | -1.2% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.029% | 0.9% | 1951 |
| ASPS@2009-08-10 | ASPS | -0.028% | -0.9% | 2185 |
| GGC@2004-01-02 |  | -0.027% | -0.9% | 1174 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.8% | 1592 |
| MTRX@2004-01-02 | MTRX | 0.025% | 0.8% | 2181 |
| RAD@2004-01-02 | RAD | -0.025% | -0.8% | 1488 |
| GES@2004-01-02 | GES | 0.024% | 0.8% | 2517 |
| CWEI@2004-01-02 |  | -0.024% | -0.8% | 1336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00087 | 295.4% | 0.2561% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00201 | 95.2% | -0.1911% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1884% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1763% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1654% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1589% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00111 | 124.5% | 0.1383% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1364% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1213% | -0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00043 | 281.1% | -0.1205% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.29 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **60,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
