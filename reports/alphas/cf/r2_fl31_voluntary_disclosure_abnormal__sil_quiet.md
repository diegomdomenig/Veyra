# r2_fl31_voluntary_disclosure_abnormal__sil_quiet

FL31 blend: the mean of the cross-sectional ranks of silence (``__silence_gated``) and the going-quiet count (min(V - base, 0) / sqrt(base + 1), W = 63), among firms with 6+ voluntary 8-Ks on rows t-504 .. t-1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -465% / 10% / -174% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.08 |
| residual Sharpe after momentum and reversal | 0.11 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.34 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.71 | 0.66 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.11 |
| Sharpe, gross, best-net half-life | -0.01 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.60 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.11** | 0.04 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.12 | 0.11 | 0.04 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.01 | -0.09 | 0.07 | -0.09 | 0.09 | 0.07 | 0.12 | 0.11 | -0.04 | -0.04 | 0.09 | -0.08 | -0.03 | 0.07 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.12 | -1.39% | 1.37% | 10.9% |
| 2 | -0.64 | -0.01 | -1.18% | 0.91% | 7.2% |
| 5 | -0.73 | -0.20 | -1.35% | 0.73% | 5.8% |
| 10 | -0.87 | -0.39 | -1.56% | 0.60% | 4.8% |
| 20 | -1.02 | -0.59 | -1.79% | 0.50% | 4.0% |
| 40 | -1.03 | -0.64 | -1.77% | 0.42% | 3.3% |
| 60 | -0.81 | -0.43 | -1.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.03 | 0.05 | 0.08 | 0.06 | 0.07 | 0.04 | -0.01 | -0.02 | 0.05 | 0.06 | 0.09 | 0.05 | 0.04 | 0.04 | 0.07 | 0.06 | 0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | 0.67 | -0.23 | 0.67 | -0.23 | 0.55 | -0.11 |
| 2023 | -0.01 | -0.36 | -1.22 | -0.36 | -1.22 | -0.50 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -465% of the gross P&L (10% of the absolute contributions); top 10 names: -174%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.68% against 0.23%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.16% (Sharpe 0.08; positive = its names lagged the market); long share 7%. Raw: long 0.91%, short -0.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 278% | 0.63% | 0.46 | 0.32 |
| mid | -82% | -0.18% | -0.16 | 0.31 |
| high | -96% | -0.22% | -0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.263% | 116.9% | 131 |
| PLUG@2004-01-02 | PLUG | -0.206% | -91.4% | 482 |
| ZYME@2017-04-28 | ZYME | -0.204% | -90.7% | 501 |
| RVNC@2014-02-06 | RVNC | -0.200% | -88.9% | 501 |
| VRX@2004-01-02 | BHC | -0.199% | -88.4% | 467 |
| HSAC@2019-06-21 | IMVT | -0.198% | -88.2% | 249 |
| MGNX@2013-10-10 | MGNX | 0.190% | 84.5% | 103 |
| LBIO@2015-02-26 | IOVA | -0.183% | -81.5% | 458 |
| LPG@2014-05-08 | LPG | 0.175% | 77.7% | 379 |
| CUBI@2013-05-16 | CUBI | 0.171% | 76.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00128 | 259.7% | -0.3330% | -74.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00336 | 97.0% | -0.3262% | -72.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00378 | 82.5% | -0.3118% | -69.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00244 | 124.8% | 0.3040% | 67.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00370 | 79.2% | -0.2929% | -65.5% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00284 | -80.6% | -0.2291% | -51.2% | yes |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00307 | 68.4% | -0.2098% | -46.9% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00253 | 81.8% | -0.2071% | -46.3% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | -0.00356 | -53.6% | 0.1910% | 42.7% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00328 | 56.0% | 0.1837% | 41.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.03 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **2,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
