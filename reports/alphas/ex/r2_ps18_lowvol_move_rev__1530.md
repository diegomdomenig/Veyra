# r2_ps18_lowvol_move_rev__1530

PS18 main at 15:30: day t (close t-1 -> 15:30, 09:30-15:30 dollar volume against its own norm) and t-1, t-2.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.56 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 17.2% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 1.08% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.68 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.39 |
| residual Sharpe after momentum and reversal | 0.56 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.69 |
| rank IC x 100 | 0.22 | 0.30 |
| IC t-stat | 1.35 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.29 |
| Sharpe, gross, best-net half-life | 0.63 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.66 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.94 | **0.56** | -0.02 | 0.91 | 0.82 |
| unsmoothed (h0) | 0.78 | 0.33 | 0.01 | 0.63 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.38 | 0.08 | -0.12 | 0.07 | 0.25 | -0.38 | -0.63 | -0.11 | -0.31 | 0.18 | 0.30 | 0.18 | 0.20 | -0.06 | 0.66 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.78 | -7.47% | 9.93% | 78.8% |
| 2 | -0.66 | 0.94 | -2.50% | 5.80% | 46.0% |
| 5 | -0.21 | 0.90 | -0.80% | 4.04% | 32.1% |
| 10 | -0.01 | 0.83 | -0.02% | 2.97% | 23.6% |
| 20 | 0.00 | 0.63 | 0.01% | 2.16% | 17.2% |
| 40 | -0.11 | 0.36 | -0.42% | 1.59% | 12.6% |
| 60 | -0.18 | 0.21 | -0.74% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.03 | -0.07 | -0.17 | -0.19 | -0.10 | -0.01 | -0.18 | -0.24 | -0.16 | 0.05 | 0.16 | 0.05 | -0.13 | -0.16 | -0.05 | 0.02 | -0.00 | -0.01 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.92 | -1.68 | 1.58 | -5.07 | 2.06 | 1.00 |
| 2013 | -0.06 | 2.08 | -2.01 | 1.18 | -6.05 | 0.96 | -0.33 |
| 2014 | -0.04 | -0.20 | -2.63 | -0.71 | -5.14 | -0.63 | -1.38 |
| 2015 | 0.58 | 0.88 | -1.39 | 0.79 | -3.38 | -0.92 | -1.58 |
| 2016 | 0.23 | 0.54 | -1.74 | 1.41 | -2.40 | 1.43 | 0.54 |
| 2017 | 0.56 | 1.40 | -1.69 | 1.58 | -4.07 | 0.96 | -0.14 |
| 2018 | 0.13 | 1.06 | -1.83 | 1.08 | -4.07 | -0.03 | -0.97 |
| 2019 | -0.31 | -0.28 | -2.70 | -0.76 | -5.07 | 2.09 | 1.16 |
| 2020 | 1.26 | 2.31 | 1.62 | 1.98 | 0.72 | 1.11 | 0.82 |
| 2021 | -0.18 | 0.20 | -1.08 | -0.10 | -2.50 | 0.46 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.94

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.52% against 3.55%).
- Against the market: long side 1.87% a year (Sharpe 0.87), short side 1.69% (Sharpe 0.98; positive = its names lagged the market); long share 53%. Raw: long 9.74%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.16% | 0.81 | 0.33 |
| mid | 36% | 1.28% | 0.84 | 0.34 |
| high | 31% | 1.11% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.030% | 0.9% | 2517 |
| GME@2004-01-02 | GME | -0.028% | -0.8% | 2285 |
| BZH@2004-01-02 | BZH | 0.027% | 0.7% | 2307 |
| SUPN@2012-05-01 | SUPN | 0.026% | 0.7% | 1638 |
| INSM@2004-01-02 | INSM | 0.026% | 0.7% | 2055 |
| AMC@2013-12-18 | AMC | -0.025% | -0.7% | 1491 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.7% | 2517 |
| CWEI@2004-01-02 |  | -0.025% | -0.7% | 1340 |
| GLNG@2004-01-02 | GLNG | 0.024% | 0.7% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.024% | 0.7% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2484% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2259% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1802% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00153 | 110.5% | 0.1689% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00150 | 109.7% | 0.1640% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1313% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00132 | 95.1% | -0.1256% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1248% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1220% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1219% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.71% against 2.71%).
- Against the market: long side 1.26% a year (Sharpe 0.64), short side 1.45% (Sharpe 0.89; positive = its names lagged the market); long share 46%. Raw: long 9.15%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.88% | 1.42 | 0.33 |
| mid | 17% | 0.46% | 0.31 | 0.34 |
| high | 14% | 0.37% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.6% | 2285 |
| AMC@2013-12-18 | AMC | -0.032% | -1.2% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.031% | 1.2% | 1951 |
| GGC@2004-01-02 |  | -0.029% | -1.1% | 1174 |
| ASPS@2009-08-10 | ASPS | -0.029% | -1.1% | 2185 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.1% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.026% | -0.9% | 1133 |
| MBI@2004-01-02 | MBI | -0.025% | -0.9% | 2517 |
| UNT@2004-01-02 | UNT | -0.024% | -0.9% | 1929 |
| SUPN@2012-05-01 | SUPN | 0.024% | 0.9% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2591% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00141 | 130.0% | -0.1831% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1782% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1391% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00109 | 124.5% | 0.1361% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1279% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1267% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00115 | 109.7% | 0.1258% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1244% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00109 | 110.5% | 0.1201% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.03 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **17,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
