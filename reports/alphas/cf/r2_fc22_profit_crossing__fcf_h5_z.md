# r2_fc22_profit_crossing__fcf_h5_z

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 30 live events; winsorised z-score instead of rank.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.74 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 44% / 84% |
| rank IC (1 session ahead), mean | 0.0360 |
| IC information ratio, annualised | 5.23 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0076 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 5.3% |
| cost-model cost a year | 3.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 1.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.60 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.00 | -0.70 |
| residual Sharpe after momentum and reversal | 0.74 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.57 |
| rank IC x 100 | 3.60 | 0.29 |
| IC t-stat | 2.31 | 0.24 |
| P&L t-stat, gross, unsmoothed | -0.01 | -1.27 |
| Sharpe, gross, best-net half-life | 0.77 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.23 |
| best-net half-life | 5 | 5 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.74** | 0.08 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.00 | -0.05 | 0.06 | 0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | 0.03 | 0.10 | 0.07 | -0.06 | 0.23 | -0.02 | -0.04 | 0.15 | -0.11 | -0.07 | -0.04 | -0.05 | 0.12 | 0.12 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.00 | -0.86% | 0.83% | 6.6% |
| 2 | -0.28 | 0.17 | -0.45% | 0.67% | 5.3% |
| 5 | 0.34 | 0.77 | 0.58% | 0.67% | 5.3% |
| 10 | -0.58 | -0.20 | -1.22% | 0.70% | 5.6% |
| 20 | -1.45 | -1.08 | -3.90% | 0.80% | 6.3% |
| 40 | -1.22 | -0.96 | -3.31% | 0.46% | 3.6% |
| 60 | -1.27 | -1.00 | -3.30% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.60 | 2.45 | 0.34 | -0.30 | -1.79 | -3.00 | -2.76 | -0.47 | 1.01 | -0.51 | 0.94 | -0.79 | -1.59 | -0.35 | -0.93 | -2.67 | -0.41 | 0.88 | 1.39 | 2.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 5.19 | 0.39 | 0.00 | -0.18 | -0.72 | 0.39 | 0.00 |
| 2023 | 1.94 | 1.31 | 0.82 | 0.24 | -0.42 | 1.31 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 53% of the gross P&L (44% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.26% against 1.31%).
- Against the market: long side 0.06% a year (Sharpe 0.05), short side 1.25% (Sharpe 0.76; positive = its names lagged the market); long share 5%. Raw: long 1.16%, short 0.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.43% | 0.33 | 0.10 |
| mid | 60% | 0.79% | 0.68 | 0.08 |
| high | 8% | 0.10% | 0.11 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPST@2020-12-16 | UPST | -0.216% | -16.5% | 127 |
| NARI@2020-05-22 | NARI | 0.215% | 16.4% | 127 |
| ROKU@2017-09-28 | ROKU | 0.206% | 15.7% | 127 |
| AMEH@2017-12-08 | AMEH | 0.193% | 14.7% | 127 |
| VIR@2019-10-11 | VIR | 0.189% | 14.4% | 127 |
| SCSS@2004-01-02 | SNBR | 0.175% | 13.3% | 127 |
| PCOR@2021-05-20 | PCOR | 0.172% | 13.1% | 97 |
| BEAM@2020-02-06 | BEAM | 0.169% | 12.9% | 127 |
| LNTH@2015-06-25 | LNTH | 0.168% | 12.8% | 127 |
| COMM@2013-10-25 | COMM | -0.165% | -12.6% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-08 | BGFV@2004-01-02 | BGFV | -0.02338 | 19.9% | -0.4646% | -17.8% |  |
| 2023-11-14 | CVNA@2017-04-28 | CVNA | 0.01935 | 16.0% | 0.3087% | 11.8% |  |
| 2022-11-10 | TWOU@2014-03-28 | TWOU | -0.00880 | 29.8% | -0.2620% | -10.0% |  |
| 2022-08-08 | OSTK@2004-01-02 | OSTK | -0.02325 | 10.3% | -0.2394% | -9.2% |  |
| 2022-11-15 | TWOU@2014-03-28 | TWOU | -0.01311 | 17.1% | -0.2248% | -8.6% |  |
| 2022-08-08 | CHGO@2004-01-02 | BJRI | -0.02402 | 8.7% | -0.2080% | -8.0% |  |
| 2022-05-18 | W@2014-10-02 | W | -0.01513 | -13.7% | 0.2077% | 8.0% |  |
| 2022-05-09 | NARI@2020-05-22 | NARI | -0.01745 | -11.6% | 0.2027% | 7.8% |  |
| 2023-11-09 | CVNA@2017-04-28 | CVNA | 0.01936 | -10.4% | -0.2022% | -7.7% |  |
| 2022-08-09 | BGFV@2004-01-02 | BGFV | -0.02069 | -9.7% | 0.2005% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 25971% of the gross P&L (50% of the absolute contributions); top 10 names: 3994%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.07% against -0.01%).
- Against the market: long side -0.19% a year (Sharpe -0.17), short side 0.21% (Sharpe 0.15; positive = its names lagged the market); long share -1360%. Raw: long -0.31%, short 0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4190% | -0.23% | -0.20 | 0.04 |
| mid | -7817% | 0.43% | 0.39 | 0.03 |
| high | 3727% | -0.20% | -0.35 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NARI@2020-05-22 | NARI | 0.352% | -6457.9% | 47 |
| UPST@2020-12-16 | UPST | -0.232% | 4243.0% | 47 |
| BGFV@2004-01-02 | BGFV | -0.204% | 3738.6% | 47 |
| SKX@2004-01-02 | SKX | 0.191% | -3494.6% | 47 |
| ALEC@2019-02-07 | ALEC | -0.182% | 3334.9% | 47 |
| SEDG@2015-03-26 | SEDG | 0.182% | -3330.9% | 47 |
| VRX@2004-01-02 | BHC | -0.175% | 3203.4% | 40 |
| CRSR@2020-09-23 | CRSR | 0.175% | -3201.3% | 47 |
| COMM@2013-10-25 | COMM | -0.163% | 2994.0% | 31 |
| NVAX@2004-01-02 | NVAX | -0.162% | 2964.5% | 47 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | TWOU@2014-03-28 | TWOU | -0.01600 | 29.8% | -0.4765% | 4392.2% |  |
| 2022-05-11 | RCUS@2018-03-15 | RCUS | 0.01446 | -28.2% | -0.4083% | 3763.3% |  |
| 2022-08-08 | BGFV@2004-01-02 | BGFV | -0.02053 | 19.9% | -0.4080% | 3761.2% |  |
| 2022-11-14 | TWOU@2014-03-28 | TWOU | -0.02558 | -13.1% | 0.3356% | -3093.1% |  |
| 2022-11-10 | ALEC@2019-02-07 | ALEC | -0.01577 | 19.6% | -0.3094% | 2851.8% |  |
| 2022-05-13 | UPST@2020-12-16 | UPST | -0.01634 | 16.3% | -0.2667% | 2458.2% |  |
| 2022-11-11 | U@2020-09-18 | U | -0.01578 | 16.9% | -0.2666% | 2457.3% |  |
| 2022-05-12 | UPST@2020-12-16 | UPST | -0.01425 | 17.1% | -0.2432% | 2242.0% |  |
| 2022-05-11 | BEAM@2020-02-06 | BEAM | 0.01425 | -16.3% | -0.2318% | 2136.8% |  |
| 2022-11-10 | KD@2021-11-04 | KD | 0.01592 | 14.4% | 0.2290% | -2110.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.02 | 3.89 | 4.81 |

## Trials

Trials in this window, every evaluation counted: **4,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
