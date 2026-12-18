# r2_ps31_ats_signed_move__1530_ctrl

Control: -sum 2^-j z over day t (15:30), t-1, t-2, same names.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.98 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 2.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 2.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 26.5% |
| cost-model cost a year | 8.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / 1.60% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.63 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.25 |
| residual Sharpe after momentum and reversal | 0.49 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.67 |
| rank IC x 100 | 0.52 | 0.56 |
| IC t-stat | 2.97 | 2.72 |
| P&L t-stat, gross, unsmoothed | 1.91 | 0.83 |
| Sharpe, gross, best-net half-life | 0.85 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.75 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.92 | **0.49** | -0.01 | 0.96 | 0.76 |
| unsmoothed (h0) | 0.65 | 0.24 | 0.03 | 0.54 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.38 | 0.08 | -0.09 | 0.07 | 0.25 | -0.19 | -0.79 | -0.00 | -0.27 | 0.11 | 0.24 | 0.13 | 0.15 | 0.01 | 0.75 | -1.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.68 | 0.65 | -9.71% | 11.83% | 93.9% |
| 2 | -0.75 | 0.92 | -3.06% | 6.58% | 52.2% |
| 5 | -0.21 | 0.92 | -0.90% | 4.53% | 36.0% |
| 10 | -0.00 | 0.85 | -0.00% | 3.34% | 26.5% |
| 20 | -0.01 | 0.63 | -0.03% | 2.44% | 19.3% |
| 40 | -0.15 | 0.32 | -0.67% | 1.80% | 14.3% |
| 60 | -0.26 | 0.14 | -1.16% | 1.53% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.05 | 0.04 | 0.03 | -0.17 | -0.10 | -0.02 | -0.05 | -0.16 | -0.21 | -0.02 | 0.14 | 0.14 | 0.02 | -0.15 | -0.10 | 0.02 | 0.05 | 0.03 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 2.31 | -1.49 | 0.90 | -6.25 | 2.01 | 0.39 |
| 2013 | 0.11 | 1.27 | -3.01 | 0.04 | -7.68 | 0.63 | -1.29 |
| 2014 | 0.30 | -0.34 | -2.91 | -0.51 | -5.69 | -0.59 | -1.72 |
| 2015 | 0.82 | 0.88 | -1.56 | 0.82 | -4.02 | -0.06 | -1.13 |
| 2016 | 0.97 | 1.32 | -1.12 | 2.16 | -2.08 | 1.66 | 0.42 |
| 2017 | 0.89 | 1.32 | -1.97 | 1.43 | -4.61 | 1.15 | -0.43 |
| 2018 | 0.59 | 2.10 | -0.93 | 1.97 | -3.83 | 0.85 | -0.64 |
| 2019 | 0.02 | -0.65 | -3.16 | -0.87 | -5.79 | 1.10 | -0.27 |
| 2020 | 1.07 | 2.02 | 1.30 | 1.21 | -0.26 | 1.69 | 1.32 |
| 2021 | 0.24 | 0.16 | -1.13 | 0.02 | -2.62 | 0.64 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.92

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.84% against 3.77%).
- Against the market: long side 1.94% a year (Sharpe 0.88), short side 1.82% (Sharpe 0.92; positive = its names lagged the market); long share 52%. Raw: long 9.82%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.61% | 1.11 | 0.32 |
| mid | 34% | 1.28% | 0.78 | 0.34 |
| high | 23% | 0.87% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -2.0% | 2213 |
| GCO@2004-01-02 | GCO | 0.033% | 0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.032% | -0.8% | 1340 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.7% | 2390 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.7% | 1629 |
| MBI@2004-01-02 | MBI | -0.026% | -0.7% | 2517 |
| BZH@2004-01-02 | BZH | 0.026% | 0.7% | 2271 |
| INSM@2004-01-02 | INSM | 0.026% | 0.7% | 2019 |
| IPOA@2017-09-29 | SPCE | -0.026% | -0.7% | 509 |
| CAKE@2004-01-02 | CAKE | 0.026% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00191 | 134.8% | -0.2575% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2368% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00241 | 95.2% | -0.2298% | -0.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00263 | 67.9% | -0.1787% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1749% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00133 | 119.6% | 0.1596% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00172 | 92.7% | -0.1590% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1568% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 130.4% | 0.1418% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00118 | 112.4% | -0.1326% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.48% against 2.37%).
- Against the market: long side 0.85% a year (Sharpe 0.44), short side 1.52% (Sharpe 0.85; positive = its names lagged the market); long share 36%. Raw: long 8.73%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 2.01% | 1.47 | 0.33 |
| mid | 20% | 0.48% | 0.31 | 0.34 |
| high | -5% | -0.12% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -3.0% | 2213 |
| ASPS@2009-08-10 | ASPS | -0.036% | -1.5% | 2149 |
| MBI@2004-01-02 | MBI | -0.034% | -1.4% | 2517 |
| HNI@2004-01-02 | HNI | 0.032% | 1.4% | 2517 |
| OCN@2004-01-02 | OCN | -0.028% | -1.2% | 1088 |
| GGC@2004-01-02 |  | -0.027% | -1.1% | 1174 |
| NVAX@2004-01-02 | NVAX | -0.027% | -1.1% | 875 |
| MTRX@2004-01-02 | MTRX | 0.026% | 1.1% | 2181 |
| GES@2004-01-02 | GES | 0.026% | 1.1% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 1.1% | 1015 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2649% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00141 | 134.8% | -0.1902% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00198 | 95.2% | -0.1890% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1766% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1648% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1363% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00078 | 171.6% | -0.1337% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1335% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1209% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00116 | 103.9% | -0.1208% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.29 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **28,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
