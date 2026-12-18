# r2_pr17_predicted_jump_premium__annual_q12_neg

As __annual_q12_w14, double weight where the matched past events had a negative mean residual.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.35 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 1.04 |
| residual Sharpe after momentum and reversal | 1.07 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.97 |
| rank IC x 100 | 0.24 | 0.28 |
| IC t-stat | 2.66 | 3.15 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.96 |
| Sharpe, gross, best-net half-life | 0.32 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.07** | -0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.10 | 1.07 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | -0.17 | 0.01 | 0.02 | 0.04 | -0.26 | 0.02 | -0.41 | 0.11 | 0.15 | 0.18 | 0.24 | 0.21 | -0.21 | 0.24 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 1.10 | -1.52% | 2.52% | 20.0% |
| 2 | -0.81 | 0.93 | -0.95% | 1.80% | 14.3% |
| 5 | -0.85 | 0.61 | -1.02% | 1.51% | 12.0% |
| 10 | -0.87 | 0.37 | -1.06% | 1.26% | 10.0% |
| 20 | -0.68 | 0.28 | -0.88% | 1.00% | 7.9% |
| 40 | -0.40 | 0.30 | -0.57% | 0.75% | 5.9% |
| 60 | -0.25 | 0.32 | -0.38% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.20 | 0.16 | 0.14 | 0.04 | -0.08 | -0.13 | -0.15 | -0.14 | -0.14 | -0.21 | -0.22 | -0.22 | -0.26 | -0.27 | -0.25 | -0.23 | -0.18 | -0.20 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.97 | -0.89 | 1.97 | -0.89 | -0.70 | -1.41 |
| 2013 | 0.12 | -0.26 | -3.86 | -0.26 | -3.86 | 1.36 | 0.60 |
| 2014 | 0.28 | 0.08 | -3.22 | 0.08 | -3.22 | 0.47 | -0.28 |
| 2015 | 0.42 | 0.02 | -2.61 | 0.02 | -2.61 | -0.00 | -0.57 |
| 2016 | 0.55 | 2.53 | -0.16 | 2.53 | -0.16 | 2.15 | 1.64 |
| 2017 | 0.08 | 0.88 | -1.75 | 0.88 | -1.75 | -0.79 | -1.41 |
| 2018 | 0.14 | 1.08 | -1.57 | 1.08 | -1.57 | -0.78 | -1.44 |
| 2019 | 0.28 | 1.90 | -0.65 | 1.90 | -0.65 | -0.68 | -1.31 |
| 2020 | 0.15 | 2.52 | 0.94 | 2.52 | 0.94 | -0.46 | -0.92 |
| 2021 | -0.07 | -0.49 | -2.67 | -0.49 | -2.67 | 2.00 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 84% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.10% against 1.25%).
- Against the market: long side 1.16% a year (Sharpe 1.13), short side 0.10% (Sharpe 0.15; positive = its names lagged the market); long share 92%. Raw: long 9.02%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.59% | 0.76 | 0.32 |
| mid | 36% | 0.45% | 0.63 | 0.33 |
| high | 17% | 0.21% | 0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.050% | 4.0% | 1412 |
| VNDA@2006-04-12 | VNDA | 0.037% | 3.0% | 2098 |
| GEB@2004-01-02 | INO | 0.037% | 3.0% | 1122 |
| PTCT@2013-06-20 | PTCT | -0.033% | -2.7% | 1643 |
| AL@2011-04-19 | AL | 0.032% | 2.6% | 2271 |
| VSTO@2015-02-10 | VSTO | 0.032% | 2.6% | 1308 |
| CONN@2004-01-02 | CONN | 0.030% | 2.4% | 1970 |
| SYNA@2004-01-02 | SYNA | 0.029% | 2.3% | 2517 |
| CIR@2004-01-02 | CIR | 0.029% | 2.3% | 2454 |
| GME@2004-01-02 | GME | 0.029% | 2.3% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00208 | 193.5% | 0.4023% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00207 | 146.0% | 0.3026% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1857% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00119 | 134.8% | 0.1605% | 1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00161 | 95.9% | 0.1540% | 1.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00199 | 76.6% | 0.1523% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1468% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00124 | 112.2% | 0.1387% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00148 | 92.7% | 0.1368% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00112 | 121.7% | 0.1359% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **6,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
