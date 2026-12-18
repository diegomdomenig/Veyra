# r2_ps31_ats_signed_move__1530_wr

Reversal tilted by the rank of trade size at 15:30: -sum 2^-j z (1 - 2 R(tsz)) (weight 2 for the smallest-trade moves, 0 for the largest).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.76 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 19.5% |
| cost-model cost a year | 6.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / 1.02% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.43 |
| residual Sharpe after momentum and reversal | 0.76 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.74 |
| rank IC x 100 | 0.50 | 0.54 |
| IC t-stat | 3.10 | 2.79 |
| P&L t-stat, gross, unsmoothed | 2.59 | 1.41 |
| Sharpe, gross, best-net half-life | 0.69 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.69 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.06 | **0.76** | 0.00 | 0.86 | 0.74 |
| unsmoothed (h0) | 0.90 | 0.54 | 0.03 | 0.48 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.09 | -0.11 | 0.07 | 0.28 | -0.35 | -0.67 | -0.09 | -0.28 | 0.17 | 0.29 | 0.16 | 0.18 | -0.03 | 0.69 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.71 | 0.90 | -8.86% | 11.55% | 91.6% |
| 2 | -0.76 | 1.06 | -2.84% | 6.56% | 52.1% |
| 5 | -0.24 | 1.01 | -0.92% | 4.55% | 36.1% |
| 10 | -0.02 | 0.92 | -0.10% | 3.35% | 26.6% |
| 20 | -0.02 | 0.69 | -0.07% | 2.45% | 19.5% |
| 40 | -0.15 | 0.39 | -0.56% | 1.81% | 14.4% |
| 60 | -0.24 | 0.21 | -0.95% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.04 | -0.03 | -0.01 | -0.17 | -0.09 | -0.03 | -0.07 | -0.16 | -0.22 | -0.03 | 0.14 | 0.12 | -0.00 | -0.19 | -0.11 | 0.02 | 0.06 | 0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.41 | -1.66 | 1.37 | -6.04 | 1.87 | 0.66 |
| 2013 | 0.24 | 1.76 | -2.75 | 0.73 | -7.26 | 0.41 | -0.99 |
| 2014 | 0.29 | -0.12 | -2.76 | -0.25 | -5.44 | -0.77 | -1.59 |
| 2015 | 0.75 | 1.10 | -1.50 | 1.14 | -3.83 | -0.51 | -1.25 |
| 2016 | 0.82 | 1.50 | -1.09 | 2.31 | -2.13 | 1.79 | 0.79 |
| 2017 | 0.86 | 1.86 | -1.74 | 2.06 | -4.41 | 0.86 | -0.39 |
| 2018 | 0.58 | 2.27 | -1.08 | 2.39 | -3.74 | 0.16 | -1.00 |
| 2019 | -0.05 | -0.79 | -3.52 | -0.83 | -6.14 | 1.39 | 0.30 |
| 2020 | 0.91 | 2.11 | 1.32 | 1.25 | -0.36 | 1.37 | 1.04 |
| 2021 | 0.38 | 0.36 | -1.07 | 0.48 | -2.43 | 0.80 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.06

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.92% against 3.97%).
- Against the market: long side 2.15% a year (Sharpe 0.92), short side 1.83% (Sharpe 1.14; positive = its names lagged the market); long share 54%. Raw: long 10.02%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.72% | 1.24 | 0.33 |
| mid | 33% | 1.30% | 0.85 | 0.34 |
| high | 24% | 0.95% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -1.0% | 2213 |
| INSM@2004-01-02 | INSM | 0.034% | 0.9% | 2019 |
| PBYI@2012-10-19 | PBYI | 0.034% | 0.9% | 1936 |
| GCO@2004-01-02 | GCO | 0.031% | 0.8% | 2517 |
| LCI@2004-01-02 | LCI | 0.029% | 0.7% | 1567 |
| CSTM@2013-05-23 | CSTM | 0.029% | 0.7% | 1629 |
| SPPI@2004-01-02 | SPPI | 0.028% | 0.7% | 1556 |
| BTE@2006-03-27 | BTE | -0.026% | -0.7% | 958 |
| CWEI@2004-01-02 |  | -0.026% | -0.6% | 1340 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.6% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00112 | 295.4% | 0.3300% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2124% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1715% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 130.4% | 0.1693% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00134 | 124.5% | 0.1667% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00111 | 146.0% | 0.1620% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00124 | 119.6% | 0.1482% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1361% | -0.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00226 | 52.9% | 0.1194% | 0.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00083 | 134.8% | -0.1123% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.94% against 2.93%).
- Against the market: long side 1.32% a year (Sharpe 0.64), short side 1.61% (Sharpe 1.09; positive = its names lagged the market); long share 45%. Raw: long 9.20%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 2.23% | 1.72 | 0.33 |
| mid | 22% | 0.63% | 0.45 | 0.34 |
| high | 2% | 0.07% | 0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -1.3% | 2213 |
| ASPS@2009-08-10 | ASPS | -0.037% | -1.2% | 2149 |
| OCN@2004-01-02 | OCN | -0.031% | -1.0% | 1088 |
| MBI@2004-01-02 | MBI | -0.031% | -1.0% | 2517 |
| UNT@2004-01-02 | UNT | -0.030% | -1.0% | 1929 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 1.0% | 1015 |
| GGC@2004-01-02 |  | -0.029% | -1.0% | 1174 |
| SEAS@2013-04-19 | SEAS | -0.029% | -1.0% | 1896 |
| HNI@2004-01-02 | HNI | 0.027% | 0.9% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3089% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2196% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00131 | 130.0% | -0.1707% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1522% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00118 | 124.5% | 0.1469% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1442% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1269% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1261% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00079 | 146.0% | 0.1157% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1144% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.28 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **29,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
