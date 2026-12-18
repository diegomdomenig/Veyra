# r2_fc22_profit_crossing__h40

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 40 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.02 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3062% / 41% / 1924% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0063 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -2.04 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 9.8% |
| cost-model cost a year | 6.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -1.50% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | -0.10 |
| residual Sharpe after momentum and reversal | -0.02 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.16 |
| rank IC x 100 | 0.84 | 0.05 |
| IC t-stat | 1.36 | 0.13 |
| P&L t-stat, gross, unsmoothed | 0.02 | -0.15 |
| Sharpe, gross, best-net half-life | 0.01 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.27 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **-0.02** | 0.15 | -0.11 | 0.09 |
| unsmoothed (h0) | 0.01 | -0.02 | 0.15 | -0.11 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.16 | 0.22 | -0.06 | 0.13 | -0.02 | 0.22 | 0.18 | -0.10 | 0.10 | -0.17 | -0.20 | -0.26 | -0.15 | 0.14 | 0.27 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.01 | -1.36% | 1.23% | 9.8% |
| 2 | -0.61 | -0.23 | -1.86% | 0.96% | 7.6% |
| 5 | -0.95 | -0.63 | -2.99% | 0.82% | 6.5% |
| 10 | -0.65 | -0.35 | -2.14% | 0.76% | 6.0% |
| 20 | -0.99 | -0.74 | -3.04% | 0.50% | 4.0% |
| 40 | -1.07 | -0.82 | -2.95% | 0.44% | 3.5% |
| 60 | -1.09 | -0.84 | -2.84% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.77 | 0.53 | 0.54 | 0.37 | -0.01 | 0.10 | 0.07 | -0.06 | -0.06 | -0.30 | -0.28 | -0.21 | -0.52 | -0.40 | -0.33 | -0.40 | -0.09 | -0.28 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.26 | 0.92 | 0.49 | 0.92 | 0.49 | 0.92 | 0.49 |
| 2023 | -0.51 | -0.91 | -1.41 | -0.91 | -1.41 | -0.91 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: 3062% of the gross P&L (41% of the absolute contributions); top 10 names: 1924%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.12% against 0.04%).
- Against the market: long side 1.51% a year (Sharpe 0.63), short side -1.50% (Sharpe -0.59; positive = its names lagged the market); long share 24380%. Raw: long -1.80%, short 1.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -861% | -0.37% | -0.21 | 0.25 |
| mid | -1413% | -0.60% | -0.31 | 0.24 |
| high | 2374% | 1.02% | 0.61 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.521% | 1217.2% | 348 |
| SGRY@2015-10-01 | SGRY | -0.468% | -1093.9% | 349 |
| IMGN@2004-01-02 | IMGN | 0.461% | 1079.0% | 166 |
| NVAX@2004-01-02 | NVAX | 0.401% | 937.1% | 349 |
| OMER@2009-10-08 | OMER | -0.342% | -800.2% | 49 |
| STPK@2020-10-08 | STEM | -0.316% | -739.6% | 288 |
| GRWG@2019-12-02 | GRWG | 0.303% | 707.9% | 89 |
| CDLX@2018-02-09 | CDLX | -0.295% | -690.0% | 191 |
| BRKS@2004-01-02 | AZTA | 0.280% | 654.7% | 349 |
| TGTX@2013-05-30 | TGTX | 0.279% | 651.6% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.01148 | 81.7% | -0.9381% | -1103.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.01021 | 82.8% | 0.8450% | 993.7% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.01576 | -50.6% | 0.7980% | 938.4% |  |
| 2022-02-22 | KPTI@2013-11-06 | KPTI | 0.01541 | -28.4% | -0.4382% | -515.3% |  |
| 2022-03-02 | KPTI@2013-11-06 | KPTI | 0.01040 | -39.7% | -0.4132% | -485.9% |  |
| 2022-02-18 | KPTI@2013-11-06 | KPTI | 0.01582 | 19.8% | 0.3138% | 369.1% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | 0.00784 | -36.8% | -0.2885% | -339.2% |  |
| 2022-12-19 | ICPT@2012-10-11 | ICPT | 0.00982 | -23.5% | -0.2303% | -270.9% |  |
| 2022-07-05 | COIN@2021-04-14 | COIN | -0.01733 | 13.0% | -0.2251% | -264.7% |  |
| 2022-07-05 | NVAX@2004-01-02 | NVAX | 0.01751 | 12.5% | 0.2188% | 257.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.08 | 0.62 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **5,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
