# r2_fq53_multiple_residual_quality__split_small

__split outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 11% / 24% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.90 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 3.13% |
| daily turnover | 6.8% |
| cost-model cost a year | 3.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.56% / 1.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.42 |
| residual Sharpe after momentum and reversal | 1.23 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.36 |
| rank IC x 100 | 0.24 | -0.08 |
| IC t-stat | 1.41 | -0.43 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.60 |
| Sharpe, gross, best-net half-life | 1.22 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.50 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.23** | -0.04 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.22 | 1.23 | -0.04 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.19 | -0.37 | -0.15 | -0.14 | -0.08 | -0.06 | -0.09 | -0.16 | 0.16 | 0.24 | 0.46 | 0.49 | 0.56 | -0.18 | 0.50 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.90 | 1.22 | 3.13% | 0.85% | 6.8% |
| 2 | 0.75 | 0.97 | 2.60% | 0.53% | 4.2% |
| 5 | 0.67 | 0.87 | 2.31% | 0.45% | 3.6% |
| 10 | 0.62 | 0.81 | 2.12% | 0.42% | 3.3% |
| 20 | 0.55 | 0.74 | 1.86% | 0.39% | 3.1% |
| 40 | 0.48 | 0.67 | 1.63% | 0.38% | 3.0% |
| 60 | 0.37 | 0.55 | 1.25% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.17 | 0.15 | 0.15 | 0.14 | 0.17 | 0.16 | 0.11 | 0.09 | 0.07 | 0.07 | 0.12 | 0.13 | 0.13 | 0.09 | 0.09 | 0.10 | 0.08 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.29 | 1.03 | 0.73 | 1.03 | 0.73 | 1.03 | 0.73 |
| 2023 | 0.19 | 1.49 | 1.14 | 1.49 | 1.14 | 1.49 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: -2% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 4.09% against 4.23%).
- Against the market: long side 2.56% a year (Sharpe 0.76), short side 1.65% (Sharpe 0.41; positive = its names lagged the market); long share 61%. Raw: long 3.49%, short 0.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.64% | 0.33 | 0.63 |
| mid | 60% | 2.54% | 1.21 | 0.33 |
| high | 25% | 1.05% | 1.45 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.316% | 7.5% | 385 |
| TPTX@2019-04-17 |  | 0.306% | 7.2% | 132 |
| CLII@2020-11-20 | EVGO | 0.257% | 6.1% | 235 |
| LPG@2014-05-08 | LPG | -0.242% | -5.7% | 501 |
| CVNA@2017-04-28 | CVNA | -0.229% | -5.4% | 248 |
| W@2014-10-02 | W | 0.215% | 5.1% | 68 |
| BLNK@2018-02-14 | BLNK | 0.193% | 4.6% | 419 |
| VRM@2020-06-09 | VRM | -0.191% | -4.5% | 63 |
| ACMR@2017-11-03 | ACMR | 0.188% | 4.4% | 501 |
| HYFM@2020-12-10 | HYFM | 0.183% | 4.3% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00343 | 109.2% | -0.3741% | -4.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00315 | 118.4% | 0.3725% | 4.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00106 | 259.7% | 0.2747% | 3.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00275 | 93.9% | 0.2584% | 3.1% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00513 | -44.2% | 0.2270% | 2.7% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | 0.00387 | -53.6% | -0.2077% | -2.5% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00447 | -44.9% | -0.2008% | -2.4% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00199 | 99.7% | -0.1979% | -2.4% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | -0.00387 | 50.7% | -0.1962% | -2.3% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | 0.00410 | 45.4% | 0.1861% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.74 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **4,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
