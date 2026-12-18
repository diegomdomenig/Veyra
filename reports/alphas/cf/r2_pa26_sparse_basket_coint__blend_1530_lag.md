# r2_pa26_sparse_basket_coint__blend_1530_lag

Equal blend of the ranks of __1530 (the current fit's level) and __d5_1530_lag (the previous fit's 5-session change).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 10% / 6% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.16 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.49% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.88 |
| residual Sharpe after momentum and reversal | 1.17 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.92 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.12 | -0.27 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.30 |
| Sharpe, gross, best-net half-life | 0.56 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.14 |
| best-net half-life | 60 | 40 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **1.17** | -0.11 | 0.33 | 0.48 |
| unsmoothed (h0) | 0.89 | 1.17 | -0.11 | 0.33 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.30 | -0.13 | -0.07 | -0.05 | 0.32 | -0.71 | -0.20 | -0.08 | -0.34 | 0.27 | 0.27 | 0.07 | 0.19 | -0.11 | 0.73 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 0.89 | -4.72% | 6.43% | 51.0% |
| 2 | -1.14 | 0.34 | -2.67% | 3.21% | 25.5% |
| 5 | -0.80 | 0.20 | -1.87% | 2.10% | 16.6% |
| 10 | -0.38 | 0.31 | -0.93% | 1.42% | 11.3% |
| 20 | 0.08 | 0.63 | 0.20% | 1.11% | 8.8% |
| 40 | 0.18 | 0.57 | 0.49% | 0.80% | 6.3% |
| 60 | 0.21 | 0.56 | 0.55% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.39 | -0.27 | -0.31 | -0.22 | -0.27 | -0.23 | -0.22 | -0.35 | -0.35 | -0.25 | -0.24 | -0.23 | -0.17 | -0.16 | -0.17 | -0.16 | -0.14 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.04 | 0.94 | -1.91 | 0.94 | -1.91 | 0.07 | -0.26 |
| 2023 | -0.01 | 0.84 | -2.46 | 0.84 | -2.46 | 1.13 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 59% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.02% against 1.96%).
- Against the market: long side 0.80% a year (Sharpe 0.61), short side 1.15% (Sharpe 0.89; positive = its names lagged the market); long share 41%. Raw: long 1.73%, short 0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.39% | -0.38 | 0.30 |
| mid | 89% | 1.73% | 1.62 | 0.33 |
| high | 31% | 0.61% | 0.53 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.169% | -8.6% | 261 |
| TTD@2016-09-21 | TTD | 0.104% | 5.3% | 404 |
| NBR@2004-01-02 | NBR | 0.098% | 5.0% | 363 |
| MAXN@2020-08-27 | MAXN | -0.094% | -4.8% | 147 |
| NCNO@2020-07-14 | NCNO | 0.093% | 4.7% | 474 |
| CRSP@2016-10-19 | CRSP | 0.087% | 4.5% | 302 |
| SQ@2015-11-19 | SQ | -0.087% | -4.4% | 328 |
| KRTX@2019-06-28 | KRTX | 0.082% | 4.2% | 329 |
| FSLR@2006-11-17 | FSLR | 0.079% | 4.1% | 329 |
| CROX@2006-02-08 | CROX | -0.079% | -4.0% | 408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00137 | 118.4% | -0.1626% | -4.2% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00180 | 71.8% | 0.1295% | 3.3% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00171 | -59.6% | -0.1016% | -2.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00104 | 97.0% | -0.1012% | -2.6% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00150 | 65.7% | -0.0985% | -2.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00037 | 259.7% | -0.0949% | -2.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00072 | 124.8% | 0.0895% | 2.3% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00115 | 75.9% | -0.0871% | -2.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00084 | 99.7% | 0.0842% | 2.2% |  |
| 2023-01-04 | RSVA@2021-01-05 | ENVX | -0.00192 | -41.0% | 0.0789% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.11 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **4,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
