# r2_pm7_tug_resid_z__losers_third

Main among the bottom third by 12-1 total T-stat only.

Family PM, catalogue idea PM7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 10% / 16% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.22% / 3.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 1.08 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.92 | 0.87 |
| residual Sharpe after momentum and reversal | 0.93 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 1.09 |
| rank IC x 100 | 0.16 | 0.24 |
| IC t-stat | 1.22 | 1.30 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.29 |
| Sharpe, gross, best-net half-life | 0.73 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.90 |
| best-net half-life | 5 | 20 |
| style R² | 0.08 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.93** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.93 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.01 | 0.07 | 0.12 | 0.05 | 0.07 | -0.00 | 0.04 | 0.07 | -0.13 | -0.10 | -0.14 | -0.06 | -0.12 | -0.09 | 0.08 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.92 | -0.45% | 2.52% | 20.0% |
| 2 | 0.20 | 0.78 | 0.50% | 1.18% | 9.4% |
| 5 | 0.29 | 0.73 | 0.71% | 0.82% | 6.5% |
| 10 | 0.29 | 0.66 | 0.70% | 0.63% | 5.0% |
| 20 | 0.21 | 0.54 | 0.49% | 0.51% | 4.1% |
| 40 | 0.15 | 0.46 | 0.32% | 0.43% | 3.4% |
| 60 | 0.16 | 0.46 | 0.34% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.20 | 0.11 | 0.16 | 0.13 | 0.10 | 0.10 | 0.12 | 0.09 | 0.06 | 0.04 | 0.06 | 0.03 | 0.03 | -0.01 | 0.04 | -0.03 | -0.08 | -0.09 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | 0.04 | -1.06 | 0.04 | -1.06 | 0.09 | -0.35 |
| 2023 | 0.41 | 1.80 | 0.71 | 1.80 | 0.71 | 1.40 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 35% of the gross P&L (10% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.12% against 2.33%).
- Against the market: long side -0.78% a year (Sharpe -0.16), short side 3.12% (Sharpe 0.65; positive = its names lagged the market); long share -33%. Raw: long 0.14%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.32% | 0.17 | 0.41 |
| mid | 26% | 0.60% | 0.37 | 0.31 |
| high | 61% | 1.41% | 1.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.234% | 10.1% | 20 |
| SHC@2020-11-20 | SHC | -0.212% | -9.1% | 122 |
| CRTX@2019-05-09 | CRTX | -0.191% | -8.2% | 39 |
| DISH@2004-01-02 | DISH | 0.189% | 8.1% | 420 |
| RNG@2013-09-27 | RNG | 0.186% | 8.0% | 465 |
| NVAX@2004-01-02 | NVAX | -0.180% | -7.8% | 481 |
| IPOE@2020-11-30 | SOFI | 0.175% | 7.5% | 268 |
| YNDX@2011-05-24 |  | 0.174% | 7.5% | 38 |
| OM@2020-09-15 | OM | -0.169% | -7.2% | 75 |
| EVA@2015-04-29 | EVA | 0.155% | 6.7% | 91 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00280 | 99.7% | -0.2789% | -6.0% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00473 | 52.6% | 0.2491% | 5.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00300 | -67.2% | 0.2015% | 4.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00144 | 135.8% | -0.1953% | -4.2% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | 0.00622 | -31.1% | -0.1937% | -4.2% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00336 | -49.9% | -0.1679% | -3.6% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00202 | 81.8% | 0.1657% | 3.6% |  |
| 2023-01-04 | RSVA@2021-01-05 | ENVX | -0.00402 | -41.0% | 0.1649% | 3.6% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00198 | 82.5% | -0.1631% | -3.5% |  |
| 2022-10-27 | AIMC@2006-12-15 | AIMC | -0.00329 | 48.4% | -0.1591% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.23 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **1,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
