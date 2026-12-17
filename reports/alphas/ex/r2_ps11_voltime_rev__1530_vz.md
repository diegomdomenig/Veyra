# r2_ps11_voltime_rev__1530_vz

__1530 summing x/sqrt(q) (each day's move in volume-time units, q in [1/3, 3]) over the span, over sigma*sqrt(sessions spanned).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.37 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.84 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 1.23% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.75 | 0.50 |
| residual Sharpe after momentum and reversal | 0.37 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.63 |
| rank IC x 100 | 0.25 | 0.34 |
| IC t-stat | 1.52 | 1.69 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.54 |
| Sharpe, gross, best-net half-life | 0.73 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.66 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.82 | **0.37** | -0.03 | 0.96 | 0.87 |
| unsmoothed (h0) | 0.75 | 0.22 | 0.01 | 0.80 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.39 | 0.08 | -0.12 | 0.07 | 0.24 | -0.25 | -0.71 | -0.06 | -0.26 | 0.12 | 0.25 | 0.14 | 0.05 | -0.03 | 0.66 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.75 | -5.47% | 7.99% | 63.4% |
| 2 | -0.35 | 0.82 | -1.34% | 4.26% | 33.8% |
| 5 | -0.05 | 0.78 | -0.20% | 3.02% | 24.0% |
| 10 | 0.09 | 0.73 | 0.36% | 2.26% | 17.9% |
| 20 | 0.07 | 0.55 | 0.27% | 1.66% | 13.2% |
| 40 | -0.06 | 0.30 | -0.24% | 1.23% | 9.8% |
| 60 | -0.15 | 0.15 | -0.64% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.05 | -0.05 | -0.09 | -0.20 | -0.16 | -0.13 | -0.12 | -0.11 | -0.09 | 0.03 | 0.06 | 0.02 | -0.08 | -0.17 | -0.09 | -0.03 | -0.05 | -0.07 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.43 | -1.18 | 1.65 | -3.22 | 1.54 | 0.36 |
| 2013 | 0.25 | 1.70 | -1.39 | 1.28 | -4.29 | 0.69 | -0.76 |
| 2014 | 0.08 | -0.13 | -1.94 | -0.20 | -3.80 | -0.48 | -1.35 |
| 2015 | 0.31 | 0.32 | -1.31 | 0.66 | -2.61 | -0.54 | -1.29 |
| 2016 | 0.17 | 0.42 | -1.30 | 0.75 | -2.27 | 1.34 | 0.42 |
| 2017 | 0.57 | 1.22 | -1.14 | 1.16 | -3.35 | 1.29 | 0.08 |
| 2018 | 0.41 | 1.65 | -0.52 | 1.67 | -2.53 | 0.51 | -0.53 |
| 2019 | -0.31 | -0.09 | -1.90 | -0.93 | -4.38 | 1.77 | 0.77 |
| 2020 | 1.02 | 1.83 | 1.34 | 1.80 | 0.82 | 1.23 | 0.96 |
| 2021 | -0.02 | 0.53 | -0.41 | 0.19 | -1.60 | 0.90 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.82

- Top 1% of name-days: 80% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.15% against 3.17%).
- Against the market: long side 1.75% a year (Sharpe 0.81), short side 1.42% (Sharpe 0.79; positive = its names lagged the market); long share 55%. Raw: long 9.60%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.83% | 0.56 | 0.34 |
| mid | 42% | 1.33% | 0.90 | 0.34 |
| high | 32% | 1.01% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.032% | -1.0% | 2285 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| ICPT@2004-01-02 | ICPT | -0.029% | -0.9% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.027% | -0.9% | 2517 |
| X@2004-01-02 | X | -0.026% | -0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.8% | 2517 |
| NX@2004-01-02 | NX | 0.026% | 0.8% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.8% | 2390 |
| INSM@2004-01-02 | INSM | 0.025% | 0.8% | 2055 |
| SUPN@2012-05-01 | SUPN | 0.024% | 0.8% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2217% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1702% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00106 | 134.8% | -0.1430% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1412% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00113 | 109.7% | 0.1234% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00128 | 95.1% | -0.1212% | -0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00051 | 229.0% | -0.1169% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1163% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00116 | 95.2% | -0.1101% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1099% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.77% against 2.77%).
- Against the market: long side 1.19% a year (Sharpe 0.59), short side 1.58% (Sharpe 0.90; positive = its names lagged the market); long share 43%. Raw: long 9.05%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.39% | 0.97 | 0.34 |
| mid | 32% | 0.88% | 0.60 | 0.34 |
| high | 18% | 0.50% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.5% | 2285 |
| CWEI@2004-01-02 |  | -0.038% | -1.4% | 1336 |
| ICPT@2004-01-02 | ICPT | -0.038% | -1.4% | 2013 |
| GCO@2004-01-02 | GCO | 0.030% | 1.1% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.030% | 1.1% | 2390 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 1.0% | 1087 |
| MBI@2004-01-02 | MBI | -0.023% | -0.8% | 2517 |
| NX@2004-01-02 | NX | 0.023% | 0.8% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.023% | 0.8% | 2517 |
| Z@2011-07-20 | Z | -0.022% | -0.8% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00062 | 281.1% | -0.1733% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1526% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00102 | 134.8% | -0.1372% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1350% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1276% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1224% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00098 | 124.5% | 0.1219% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1193% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1146% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1107% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.13 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **4,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
