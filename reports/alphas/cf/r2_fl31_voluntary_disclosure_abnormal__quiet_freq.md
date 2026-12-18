# r2_fl31_voluntary_disclosure_abnormal__quiet_freq

FL31 abnormal voluntary disclosure: min(V - base, 0) / sqrt(base + 1) (the going-quiet side only), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; only firms with base >= 1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.59** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.57 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.51 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 10% / 117% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.32 |
| Sharpe, net, traded one session later | -1.33 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -2.58% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.66% / -0.95% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.59 | -0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.59 | -0.53 |
| residual Sharpe after momentum and reversal | -0.57 | -0.44 |
| Sharpe, gross, returns clipped at ±30% | -0.51 | -0.45 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -0.52 | -0.48 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.71 |
| Sharpe, gross, best-net half-life | -0.74 | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.27 | -1.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.59 | **-0.57** | -0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | -0.59 | -0.57 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.04 | -0.09 | 0.08 | -0.03 | -0.01 | 0.07 | 0.08 | -0.02 | -0.04 | -0.05 | 0.05 | -0.12 | -0.05 | 0.06 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | -0.59 | -2.67% | 1.23% | 9.8% |
| 2 | -1.27 | -0.74 | -2.58% | 0.83% | 6.6% |
| 5 | -1.47 | -1.02 | -2.99% | 0.68% | 5.4% |
| 10 | -1.67 | -1.25 | -3.31% | 0.58% | 4.6% |
| 20 | -1.84 | -1.45 | -3.56% | 0.50% | 4.0% |
| 40 | -1.69 | -1.33 | -3.24% | 0.43% | 3.4% |
| 60 | -1.56 | -1.22 | -2.97% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.00 | 0.02 | 0.05 | 0.02 | -0.01 | -0.01 | -0.04 | -0.05 | -0.02 | -0.09 | -0.07 | -0.05 | -0.06 | -0.07 | -0.09 | -0.09 | -0.06 | -0.10 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | -0.17 | -0.95 | -0.17 | -0.95 | -0.29 | -0.86 |
| 2023 | -0.08 | -0.94 | -1.64 | -0.94 | -1.64 | -1.12 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.59

- Top 1% of name-days: 120% of the gross P&L (10% of the absolute contributions); top 10 names: 117%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -0.95% against -1.19%).
- Against the market: long side -0.71% a year (Sharpe -0.31), short side -0.58% (Sharpe -0.26; positive = its names lagged the market); long share 55%. Raw: long 0.21%, short -1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | 0.36% | 0.25 | 0.30 |
| mid | 35% | -0.41% | -0.31 | 0.30 |
| high | 96% | -1.14% | -1.02 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.457% | 38.5% | 314 |
| PLUG@2004-01-02 | PLUG | -0.368% | 31.0% | 343 |
| ZYME@2017-04-28 | ZYME | -0.339% | 28.6% | 501 |
| VIR@2019-10-11 | VIR | 0.289% | -24.4% | 438 |
| RVNC@2014-02-06 | RVNC | -0.261% | 22.0% | 292 |
| HSAC@2019-06-21 | IMVT | -0.254% | 21.4% | 249 |
| KCAC@2020-08-17 | QS | -0.248% | 20.9% | 501 |
| GBT@2015-08-12 |  | 0.240% | -20.3% | 210 |
| BTAI@2018-03-08 | BTAI | 0.214% | -18.0% | 208 |
| LOB@2015-07-23 | LOB | -0.210% | 17.7% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00426 | 97.0% | -0.4137% | 17.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00303 | 124.8% | 0.3785% | -16.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00469 | 79.2% | -0.3711% | 15.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00418 | 82.5% | -0.3453% | 14.6% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00331 | 69.7% | 0.2310% | -9.8% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | -0.00407 | -53.6% | 0.2181% | -9.2% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | 0.00536 | -40.5% | -0.2169% | 9.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00301 | 68.4% | -0.2057% | 8.7% |  |
| 2023-12-11 | BMEA@2021-04-16 | BMEA | -0.00649 | -30.3% | 0.1967% | -8.3% |  |
| 2023-11-29 | BMEA@2021-04-16 | BMEA | -0.00657 | 28.3% | -0.1858% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.09 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **2,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
