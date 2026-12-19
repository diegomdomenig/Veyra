# r2_fc33_accruals_at_filing__h60

The main held 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC33 b).

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 13% / -11% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 4.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.90 |
| residual Sharpe after momentum and reversal | 0.99 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.10 |
| rank IC x 100 | 0.21 | 0.20 |
| IC t-stat | 4.26 | 3.86 |
| P&L t-stat, gross, unsmoothed | 3.06 | 3.02 |
| Sharpe, gross, best-net half-life | 0.57 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.99** | -0.04 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.92 | 0.99 | -0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.10 | -0.02 | -0.01 | -0.09 | -0.13 | 0.03 | -0.19 | -0.01 | 0.12 | 0.11 | 0.06 | 0.08 | -0.16 | 0.07 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.92 | -0.11% | 1.03% | 8.2% |
| 2 | -0.21 | 0.56 | -0.27% | 0.73% | 5.8% |
| 5 | -0.20 | 0.47 | -0.25% | 0.59% | 4.7% |
| 10 | -0.14 | 0.45 | -0.18% | 0.51% | 4.0% |
| 20 | -0.04 | 0.49 | -0.05% | 0.45% | 3.6% |
| 40 | 0.11 | 0.58 | 0.15% | 0.40% | 3.2% |
| 60 | 0.13 | 0.57 | 0.18% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.16 | 0.13 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.41 | -0.42 | 0.41 | -0.42 | 1.21 | 0.80 |
| 2013 | 0.18 | 1.79 | 0.39 | 1.79 | 0.39 | 1.01 | 0.35 |
| 2014 | 0.36 | 1.42 | 0.30 | 1.42 | 0.30 | -0.68 | -1.15 |
| 2015 | 0.19 | 0.64 | -0.46 | 0.64 | -0.46 | -0.65 | -1.12 |
| 2016 | 0.48 | 2.78 | 1.71 | 2.78 | 1.71 | 1.83 | 1.36 |
| 2017 | 0.17 | 1.97 | 0.89 | 1.97 | 0.89 | 1.79 | 1.34 |
| 2018 | 0.50 | 2.69 | 1.62 | 2.69 | 1.62 | 2.02 | 1.55 |
| 2019 | 0.21 | 0.84 | -0.36 | 0.84 | -0.36 | 1.71 | 1.22 |
| 2020 | -0.30 | -2.10 | -2.89 | -2.10 | -2.89 | -2.19 | -2.53 |
| 2021 | 0.34 | 0.94 | -0.01 | 0.94 | -0.01 | 1.48 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: -11% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 1.39% against 1.18%).
- Against the market: long side 0.90% a year (Sharpe 0.77), short side 0.28% (Sharpe 0.24; positive = its names lagged the market); long share 76%. Raw: long 8.76%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.60% | 0.79 | 0.30 |
| mid | 40% | 0.47% | 0.59 | 0.32 |
| high | 9% | 0.10% | 0.13 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -6.9% | 2087 |
| EDMC@2009-10-02 | EDMC | -0.073% | -6.2% | 106 |
| NVAX@2004-01-02 | NVAX | 0.064% | 5.5% | 878 |
| MGNX@2013-10-10 | MGNX | -0.055% | -4.7% | 1337 |
| TEX@2004-01-02 | TEX | 0.048% | 4.1% | 2270 |
| X@2004-01-02 | X | 0.046% | 3.9% | 2263 |
| ITCI@2014-01-31 | ITCI | -0.045% | -3.8% | 1441 |
| ACXM@2004-01-02 | RAMP | -0.039% | -3.3% | 2164 |
| OSTK@2004-01-02 | OSTK | -0.039% | -3.3% | 1491 |
| MRTX@2013-07-15 | MRTX | 0.039% | 3.3% | 999 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00122 | 295.4% | -0.3598% | -3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00301 | 103.9% | -0.3131% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00227 | 130.4% | -0.2959% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00127 | 230.9% | -0.2934% | -2.5% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00461 | -49.1% | -0.2264% | -1.9% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.00766 | 29.2% | 0.2237% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00126 | 171.6% | -0.2166% | -1.8% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01133 | 18.5% | 0.2102% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00153 | 134.8% | -0.2061% | -1.8% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.02045 | 9.3% | 0.1897% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.20 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **80,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
