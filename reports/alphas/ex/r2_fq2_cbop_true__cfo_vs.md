# r2_fq2_cbop_true__cfo_vs

__ctrl_cfo sized by inverse volatility.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.50** |
| Sharpe, gross, unsmoothed | 1.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.62 / 1.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.62 / 1.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 2.84 |
| IC t-stat (Newey-West, 10 lags) | 8.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0097 / 8.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.22 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.17 |
| Sharpe, net, traded one session later | 1.10 |
| Sharpe, net of the cost model ($100M) | 0.88 |
| annual return, net of 5 bps | 2.31% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / 1.14% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.50 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.50 | 0.70 |
| residual Sharpe after momentum and reversal | 1.62 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.62 | 0.79 |
| rank IC x 100 | 0.97 | 1.07 |
| IC t-stat | 8.52 | 7.10 |
| P&L t-stat, gross, unsmoothed | 4.22 | 2.08 |
| Sharpe, gross, best-net half-life | 1.50 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.17 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.42 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.50 | **1.62** | 0.22 | -0.05 | 0.27 |
| unsmoothed (h0) | 1.50 | 1.62 | 0.22 | -0.05 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.01 | 0.09 | -0.01 | -0.05 | 0.43 | 0.11 | 0.29 | 0.13 | -0.31 | -0.39 | 0.00 | -0.37 | 0.26 | 0.42 | 1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.17 | 1.50 | 2.31% | 0.40% | 3.2% |
| 2 | 1.11 | 1.42 | 2.18% | 0.36% | 2.9% |
| 5 | 1.07 | 1.37 | 2.11% | 0.35% | 2.8% |
| 10 | 1.04 | 1.34 | 2.05% | 0.34% | 2.7% |
| 20 | 1.03 | 1.32 | 2.01% | 0.33% | 2.6% |
| 40 | 1.01 | 1.31 | 1.97% | 0.33% | 2.6% |
| 60 | 1.00 | 1.30 | 1.94% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.94 | 0.92 | 0.91 | 0.90 | 0.89 | 0.89 | 0.89 | 0.88 | 0.86 | 0.86 | 0.86 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.84 | 0.84 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -1.10 | -1.54 | -1.10 | -1.54 | -1.10 | -1.54 |
| 2013 | 0.18 | 0.24 | -0.31 | 0.24 | -0.31 | 0.24 | -0.31 |
| 2014 | 1.02 | 0.65 | 0.22 | 0.65 | 0.22 | 0.65 | 0.22 |
| 2015 | 1.14 | 2.64 | 2.24 | 2.64 | 2.24 | 2.64 | 2.24 |
| 2016 | 0.47 | 0.66 | 0.28 | 0.66 | 0.28 | 0.66 | 0.28 |
| 2017 | 1.33 | 2.01 | 1.63 | 2.01 | 1.63 | 2.01 | 1.63 |
| 2018 | 2.06 | 3.80 | 3.49 | 3.80 | 3.49 | 3.80 | 3.49 |
| 2019 | 0.20 | -1.30 | -1.66 | -1.30 | -1.66 | -1.30 | -1.66 |
| 2020 | 0.99 | 1.86 | 1.62 | 1.86 | 1.62 | 1.86 | 1.62 |
| 2021 | 2.11 | 3.67 | 3.41 | 3.67 | 3.41 | 3.67 | 3.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.50

- Top 1% of name-days: -12% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.62 (return a year 3.15% against 2.96%).
- Against the market: long side 1.80% a year (Sharpe 0.90), short side 1.14% (Sharpe 0.89; positive = its names lagged the market); long share 61%. Raw: long 9.67%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.04% | 1.23 | 0.30 |
| mid | 29% | 0.87% | 1.04 | 0.33 |
| high | 36% | 1.05% | 0.98 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.075% | 2.5% | 2477 |
| MED@2004-01-02 | MED | 0.059% | 2.0% | 2465 |
| STMP@2004-01-02 |  | 0.058% | 2.0% | 2424 |
| ADP@2004-01-02 | ADP | -0.052% | -1.7% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.049% | 1.7% | 2517 |
| CPRT@2004-01-02 | CPRT | 0.047% | 1.6% | 2517 |
| ALGN@2004-01-02 | ALGN | 0.044% | 1.5% | 2517 |
| SRV@2004-01-02 | SCI | -0.043% | -1.4% | 2517 |
| BSX@2004-01-02 | BSX | -0.042% | -1.4% | 2517 |
| TWP@2004-01-02 | TREX | 0.042% | 1.4% | 2372 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2268% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.2000% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1950% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1435% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1344% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1298% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1294% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1154% | -0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00093 | 120.1% | -0.1115% | -0.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00123 | -89.9% | 0.1104% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.98 | 0.83 | 1.13 |

## Trials

Trials in this window, every evaluation counted: **53,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
