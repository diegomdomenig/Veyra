# r2_fs77_cfo_reclass_up

Sum over the last 252 sessions of comparative-column recasts of a prior period's operating cash flow with net income unchanged (|dNI| < 0.05% of assets): -rc for upward recasts (rc = (restated - first-reported cfo) / first-reported assets > 0.25% and > 2% of |first cfo|), +0.25|rc| for downward ones; ASU 2016-09/15/18 adoption years masked; clipped +-0.05; known at filed + 1; other names 0.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 56% / 83% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.91 |
| Sharpe, net, traded one session later | 0.94 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 3.94% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.89% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 1.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 1.22 |
| residual Sharpe after momentum and reversal | 1.08 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.27 |
| rank IC x 100 | 0.41 | 0.85 |
| IC t-stat | 0.90 | 1.94 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.81 |
| Sharpe, gross, best-net half-life | 1.09 | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.91 | 1.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.08** | 0.06 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.09 | 1.08 | 0.06 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.09 | 0.08 | -0.12 | -0.06 | 0.08 | 0.04 | 0.23 | -0.00 | 0.05 | -0.05 | 0.11 | -0.04 | -0.06 | 0.13 | 1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.91 | 1.09 | 3.94% | 0.53% | 4.2% |
| 2 | 0.91 | 1.07 | 3.88% | 0.45% | 3.6% |
| 5 | 0.90 | 1.05 | 3.83% | 0.42% | 3.4% |
| 10 | 0.87 | 1.02 | 3.74% | 0.40% | 3.2% |
| 20 | 0.83 | 0.98 | 3.51% | 0.39% | 3.1% |
| 40 | 0.70 | 0.85 | 2.80% | 0.37% | 2.9% |
| 60 | 0.53 | 0.69 | 2.02% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.62 | 0.76 | 0.75 | 0.83 | 0.72 | 0.61 | 0.70 | 0.84 | 0.72 | 0.67 | 0.60 | 0.53 | 0.49 | 0.53 | 0.62 | 0.63 | 0.56 | 0.64 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.87 | 0.82 | 0.61 | 0.82 | 0.61 | 0.82 | 0.61 |
| 2023 | 1.71 | 1.32 | 1.16 | 1.32 | 1.16 | 1.32 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 95% of the gross P&L (56% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 4.84% against 4.72%).
- Against the market: long side 4.89% a year (Sharpe 1.43), short side -0.14% (Sharpe -0.04; positive = its names lagged the market); long share 103%. Raw: long 5.78%, short -1.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 4.87% | 1.71 | 0.39 |
| mid | 2% | 0.07% | 0.03 | 0.28 |
| high | -5% | -0.23% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | 1.509% | 32.0% | 438 |
| WAL@2005-06-30 | WAL | -1.373% | -29.1% | 501 |
| VTNR@2013-02-13 | VTNR | 1.096% | 23.2% | 336 |
| FOUR@2020-06-05 | FOUR | 0.868% | 18.4% | 501 |
| PVH@2004-01-02 | PVH | 0.840% | 17.8% | 501 |
| GFF@2004-01-02 | GFF | 0.817% | 17.3% | 501 |
| EB@2018-09-20 | EB | 0.778% | 16.5% | 501 |
| FNC@2004-01-02 | SSB | -0.605% | -12.8% | 501 |
| ABNB@2020-12-10 | ABNB | -0.469% | -9.9% | 462 |
| SWBI@2020-06-01 | SWBI | 0.453% | 9.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.01903 | 49.2% | 0.9371% | 10.0% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.01962 | -47.1% | -0.9234% | -9.8% |  |
| 2023-01-26 | WRLD@2004-01-02 | WRLD | -0.02340 | 33.9% | -0.7943% | -8.5% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.01921 | -38.5% | -0.7386% | -7.9% |  |
| 2022-11-04 | DKNG@2020-04-24 | DKNG | -0.02112 | -27.8% | 0.5877% | 6.3% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | 0.02259 | 24.5% | 0.5531% | 5.9% |  |
| 2022-10-27 | WRLD@2004-01-02 | WRLD | -0.01973 | -27.0% | 0.5327% | 5.7% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.02126 | -24.5% | 0.5216% | 5.6% |  |
| 2023-07-25 | VTNR@2013-02-13 | VTNR | -0.02160 | -24.1% | 0.5210% | 5.6% |  |
| 2023-11-09 | VERX@2020-07-29 | VERX | 0.02387 | 21.0% | 0.5019% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.50 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **2,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
