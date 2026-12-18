# r2_pm59_seasonality_resid__hit_y2to4_n42

Hit rate over years 2-4 on the coming 42-session window.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.55 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.75 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0042 / 5.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.39 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.30 |
| residual Sharpe after momentum and reversal | 0.55 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.48 |
| rank IC x 100 | 0.43 | 0.47 |
| IC t-stat | 5.97 | 5.65 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.01 |
| Sharpe, gross, best-net half-life | 0.45 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.34 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.65 | **0.55** | 0.09 | 0.02 | 0.05 |
| unsmoothed (h0) | 0.58 | 0.49 | 0.08 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.06 | 0.07 | -0.03 | -0.01 | 0.24 | -0.05 | 0.52 | 0.02 | -0.27 | -0.29 | -0.18 | -0.23 | 0.24 | 0.34 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.33 | 0.58 | -3.52% | 4.15% | 32.9% |
| 2 | -0.68 | 0.62 | -1.10% | 1.86% | 14.7% |
| 5 | -0.20 | 0.65 | -0.33% | 1.20% | 9.5% |
| 10 | -0.06 | 0.58 | -0.11% | 0.88% | 7.0% |
| 20 | -0.05 | 0.45 | -0.10% | 0.68% | 5.4% |
| 40 | -0.07 | 0.34 | -0.13% | 0.54% | 4.3% |
| 60 | -0.08 | 0.28 | -0.16% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.40 | 0.41 | 0.36 | 0.37 | 0.34 | 0.34 | 0.36 | 0.32 | 0.33 | 0.30 | 0.30 | 0.30 | 0.23 | 0.23 | 0.20 | 0.20 | 0.20 | 0.20 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.32 | 0.94 | 2.03 | -2.67 | 1.77 | 0.93 |
| 2013 | 0.30 | 0.46 | -0.95 | 0.01 | -4.68 | -0.47 | -1.31 |
| 2014 | 0.24 | 0.24 | -0.83 | 0.32 | -3.21 | 0.26 | -0.42 |
| 2015 | 0.69 | 3.11 | 2.13 | 2.66 | -0.52 | 3.11 | 2.46 |
| 2016 | 0.45 | -0.08 | -0.87 | -0.17 | -2.94 | -0.54 | -0.99 |
| 2017 | 1.04 | 2.86 | 1.87 | 3.45 | 0.06 | 1.79 | 1.19 |
| 2018 | 0.46 | 1.17 | 0.22 | 1.27 | -1.93 | 0.48 | -0.09 |
| 2019 | 0.57 | 1.03 | 0.03 | 0.74 | -2.87 | 0.26 | -0.28 |
| 2020 | 0.28 | 0.03 | -0.57 | 0.07 | -1.89 | 0.72 | 0.35 |
| 2021 | -0.21 | -1.51 | -2.08 | -1.88 | -3.92 | -0.92 | -1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.65

- Top 1% of name-days: -56% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.24% against 1.11%).
- Against the market: long side 0.65% a year (Sharpe 0.73), short side 0.46% (Sharpe 0.43; positive = its names lagged the market); long share 59%. Raw: long 8.52%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.35% | 0.40 | 0.33 |
| mid | 46% | 0.51% | 0.57 | 0.33 |
| high | 23% | 0.25% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.043% | 3.8% | 405 |
| GME@2004-01-02 | GME | -0.041% | -3.7% | 2285 |
| AMC@2013-12-18 | AMC | -0.033% | -3.0% | 1065 |
| MGNX@2013-10-10 | MGNX | -0.032% | -2.9% | 1323 |
| W@2014-10-02 | W | 0.031% | 2.8% | 1077 |
| GEB@2004-01-02 | INO | -0.031% | -2.8% | 1305 |
| PTLA@2013-05-22 |  | 0.030% | 2.7% | 1064 |
| SPWRA@2008-09-30 | SPWR | -0.029% | -2.6% | 2331 |
| AIMT@2015-08-06 |  | 0.029% | 2.6% | 572 |
| HOME@2016-08-04 |  | -0.028% | -2.5% | 381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00168 | 151.2% | 0.2536% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00118 | 171.6% | 0.2024% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00147 | 130.4% | -0.1912% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00129 | 145.0% | -0.1869% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00158 | 95.2% | -0.1509% | -1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00164 | -89.9% | 0.1478% | 1.3% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00130 | 112.4% | -0.1460% | -1.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00151 | 92.4% | 0.1399% | 1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1366% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00134 | 99.8% | 0.1336% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -91% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.04% against 0.87%).
- Against the market: long side 0.60% a year (Sharpe 0.75), short side 0.27% (Sharpe 0.28; positive = its names lagged the market); long share 69%. Raw: long 8.47%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.15% | 0.18 | 0.33 |
| mid | 48% | 0.42% | 0.51 | 0.33 |
| high | 35% | 0.30% | 0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | -0.042% | -4.8% | 2331 |
| GME@2004-01-02 | GME | -0.042% | -4.8% | 2285 |
| STRP@2013-08-01 |  | 0.039% | 4.5% | 405 |
| RETA@2016-05-26 | RETA | -0.036% | -4.1% | 662 |
| PTLA@2013-05-22 |  | 0.028% | 3.3% | 1064 |
| MGNX@2013-10-10 | MGNX | -0.027% | -3.1% | 1323 |
| HOME@2016-08-04 |  | -0.025% | -2.9% | 381 |
| FSLR@2006-11-17 | FSLR | -0.025% | -2.9% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.025% | 2.9% | 836 |
| AIMT@2015-08-06 |  | 0.025% | 2.8% | 572 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00133 | 151.2% | 0.2005% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1711% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 130.4% | -0.1671% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1599% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1587% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1565% | 1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00122 | 108.0% | -0.1321% | -1.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00136 | -89.9% | 0.1219% | 1.4% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1207% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00114 | 103.9% | -0.1183% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.49 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **46,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
