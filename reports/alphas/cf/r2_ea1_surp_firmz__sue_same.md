# r2_ea1_surp_firmz__sue_same

EA1 control: the SEC seasonal surprise eps_sue (decayed over 42 sessions) on exactly the names where the main score is live: is its lead the measure or the sample?.

Family EA, catalogue idea EA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -518% / 14% / -234% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.86% / 0.52% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.20 |
| residual Sharpe after momentum and reversal | -0.23 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.33 |
| rank IC x 100 | 0.21 | 0.38 |
| IC t-stat | 1.24 | 1.93 |
| P&L t-stat, gross, unsmoothed | -0.04 | 0.31 |
| Sharpe, gross, best-net half-life | -0.13 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.02 | **-0.23** | 0.29 | -0.01 | 0.44 |
| unsmoothed (h0) | -0.02 | -0.23 | 0.29 | -0.01 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | -0.11 | -0.01 | -0.10 | -0.26 | 0.65 | -0.04 | 0.03 | 0.30 | -0.05 | 0.09 | 0.34 | 0.15 | 0.23 | 0.60 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.02 | -2.17% | 1.87% | 14.8% |
| 2 | -0.85 | -0.15 | -1.81% | 1.24% | 9.8% |
| 5 | -0.74 | -0.21 | -1.53% | 0.85% | 6.7% |
| 10 | -0.60 | -0.20 | -1.26% | 0.60% | 4.7% |
| 20 | -0.49 | -0.16 | -1.07% | 0.46% | 3.7% |
| 40 | -0.41 | -0.13 | -0.96% | 0.40% | 3.2% |
| 60 | -0.39 | -0.13 | -0.94% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.23 | 0.30 | 0.33 | 0.37 | 0.37 | 0.35 | 0.34 | 0.28 | 0.33 | 0.28 | 0.29 | 0.30 | 0.29 | 0.32 | 0.32 | 0.27 | 0.28 | 0.22 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.38 | 0.87 | -0.08 | 0.87 | -0.08 | -0.16 | -0.40 |
| 2023 | 0.04 | -0.94 | -1.86 | -0.94 | -1.86 | -0.10 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.02

- Top 1% of name-days: -518% of the gross P&L (14% of the absolute contributions); top 10 names: -234%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.29% against -0.05%).
- Against the market: long side -0.22% a year (Sharpe -0.11), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share 373%. Raw: long 0.69%, short -0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1453% | -0.76% | -0.71 | 0.32 |
| mid | -485% | 0.26% | 0.21 | 0.31 |
| high | -868% | 0.46% | 0.34 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTNX@2016-09-30 | NTNX | 0.291% | -553.7% | 289 |
| ACCD@2020-07-02 | ACCD | -0.241% | 457.6% | 336 |
| ZS@2018-03-16 | ZS | 0.199% | -378.6% | 337 |
| TGTX@2013-05-30 | TGTX | 0.168% | -319.5% | 256 |
| DOCU@2018-04-27 | DOCU | -0.162% | 306.9% | 331 |
| VSAT@2004-01-02 | VSAT | -0.141% | 268.2% | 333 |
| BLNK@2018-02-14 | BLNK | 0.136% | -259.2% | 277 |
| NVAX@2004-01-02 | NVAX | 0.134% | -255.3% | 329 |
| SLP@2004-03-17 | SLP | -0.132% | 250.4% | 336 |
| AEHR@2004-01-02 | AEHR | -0.131% | 248.9% | 308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.01542 | 24.6% | 0.3790% | -362.2% |  |
| 2023-07-13 | VSAT@2004-01-02 | VSAT | 0.00912 | -28.5% | -0.2597% | 248.1% |  |
| 2022-07-20 | SI@2019-11-07 | SI | 0.01322 | 16.3% | 0.2153% | -205.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00077 | 268.1% | -0.2070% | 197.8% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00415 | 46.5% | -0.1930% | 184.4% |  |
| 2023-01-20 | AEHR@2004-01-02 | AEHR | 0.01154 | 14.8% | 0.1712% | -163.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00198 | 81.7% | -0.1617% | 154.5% |  |
| 2022-01-18 | ASAN@2020-09-30 | ASAN | 0.01382 | -11.6% | -0.1600% | 152.9% |  |
| 2023-10-18 | AEHR@2004-01-02 | AEHR | 0.01553 | -10.0% | -0.1547% | 147.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00150 | 97.0% | -0.1452% | 138.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.00 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **3,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
