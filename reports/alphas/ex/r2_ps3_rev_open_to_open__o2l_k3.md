# r2_ps3_rev_open_to_open__o2l_k3

Minus the residual move from the open of t-3 to 15:30 of t over sigma*sqrt(3): __k3 extended to the decision time.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.00 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 20.7% |
| cost-model cost a year | 6.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / 1.49% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.54 |
| residual Sharpe after momentum and reversal | 0.67 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.76 |
| rank IC x 100 | 0.42 | 0.50 |
| IC t-stat | 2.51 | 2.47 |
| P&L t-stat, gross, unsmoothed | 2.37 | 1.70 |
| Sharpe, gross, best-net half-life | 0.85 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.68 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.67** | -0.02 | 1.00 | 0.89 |
| unsmoothed (h0) | 0.87 | 0.41 | 0.01 | 0.77 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.06 | -0.10 | 0.07 | 0.26 | -0.21 | -0.73 | -0.02 | -0.28 | 0.12 | 0.25 | 0.15 | 0.17 | -0.00 | 0.68 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.87 | -5.62% | 8.64% | 68.6% |
| 2 | -0.35 | 0.96 | -1.40% | 4.94% | 39.2% |
| 5 | -0.02 | 0.91 | -0.07% | 3.49% | 27.7% |
| 10 | 0.14 | 0.85 | 0.56% | 2.61% | 20.7% |
| 20 | 0.11 | 0.63 | 0.44% | 1.93% | 15.3% |
| 40 | -0.05 | 0.34 | -0.21% | 1.44% | 11.5% |
| 60 | -0.15 | 0.18 | -0.68% | 1.24% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.08 | 0.02 | 0.04 | -0.10 | -0.02 | -0.11 | -0.14 | -0.07 | -0.04 | 0.13 | 0.16 | 0.02 | -0.02 | -0.10 | -0.03 | 0.01 | 0.02 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 2.23 | -0.67 | 2.60 | -2.74 | 2.23 | 0.98 |
| 2013 | 0.32 | 2.06 | -1.46 | 1.29 | -4.92 | 0.81 | -0.78 |
| 2014 | 0.30 | -0.02 | -2.02 | -0.08 | -3.72 | -0.49 | -1.41 |
| 2015 | 0.69 | 0.64 | -1.24 | 1.16 | -2.42 | -0.43 | -1.30 |
| 2016 | 0.25 | 0.30 | -1.67 | 0.99 | -2.39 | 1.18 | 0.17 |
| 2017 | 0.71 | 1.27 | -1.28 | 1.34 | -3.23 | 1.23 | -0.04 |
| 2018 | 0.47 | 1.69 | -0.69 | 1.86 | -2.31 | 0.50 | -0.68 |
| 2019 | -0.21 | -0.21 | -2.21 | -0.69 | -4.29 | 1.58 | 0.48 |
| 2020 | 1.17 | 2.09 | 1.53 | 1.90 | 0.87 | 1.52 | 1.20 |
| 2021 | -0.05 | 0.57 | -0.46 | -0.10 | -1.99 | 1.06 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.83% against 3.79%).
- Against the market: long side 2.13% a year (Sharpe 0.99), short side 1.66% (Sharpe 0.87; positive = its names lagged the market); long share 56%. Raw: long 10.00%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.22% | 0.86 | 0.33 |
| mid | 40% | 1.50% | 0.96 | 0.34 |
| high | 28% | 1.06% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -1.3% | 2285 |
| AMC@2013-12-18 | AMC | -0.034% | -0.9% | 1491 |
| CWEI@2004-01-02 |  | -0.034% | -0.9% | 1340 |
| GCO@2004-01-02 | GCO | 0.033% | 0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.030% | -0.8% | 2014 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2055 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.7% | 545 |
| PLNT@2015-08-06 | PLNT | 0.027% | 0.7% | 1342 |
| SPPI@2004-01-02 | SPPI | 0.026% | 0.7% | 1592 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.7% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2685% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00157 | 134.8% | -0.2114% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1816% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00186 | 95.2% | -0.1774% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1706% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00121 | 140.1% | 0.1693% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1334% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00119 | 112.4% | -0.1333% | -0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00140 | 92.7% | -0.1297% | -0.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00187 | 67.9% | -0.1272% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.32% against 3.27%).
- Against the market: long side 1.44% a year (Sharpe 0.72), short side 1.83% (Sharpe 0.99; positive = its names lagged the market); long share 44%. Raw: long 9.32%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.88% | 1.35 | 0.33 |
| mid | 32% | 1.04% | 0.67 | 0.34 |
| high | 11% | 0.35% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -2.1% | 2285 |
| GCO@2004-01-02 | GCO | 0.033% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.0% | 2010 |
| AMC@2013-12-18 | AMC | -0.031% | -0.9% | 1491 |
| CWEI@2004-01-02 |  | -0.030% | -0.9% | 1336 |
| KOP@2006-02-01 | KOP | 0.029% | 0.9% | 2501 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 0.9% | 1087 |
| EXAS@2004-01-02 | EXAS | -0.027% | -0.8% | 2513 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.8% | 2390 |
| PBYI@2012-10-19 | PBYI | 0.026% | 0.8% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2941% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2269% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2065% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00193 | 95.2% | -0.1838% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00128 | 134.8% | -0.1728% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1649% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1518% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00110 | 119.6% | 0.1313% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1295% | -0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00129 | 92.7% | -0.1198% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.35 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **7,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
