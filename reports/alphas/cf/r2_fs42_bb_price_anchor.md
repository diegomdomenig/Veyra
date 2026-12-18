# r2_fs42_bb_price_anchor

ln(anchor / close of t-1) x min(1, (buyback_ttm / mcap) / 2%); anchor = dollar-weighted mean repurchase price (buyback_q / buyback_shares_q, split-adjusted, valid within [0.8 x low, 1.2 x high] of the quarter's closes) over the last 2 quarters, the newest ended within 130 days; names without a valid anchor at 0.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.31 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.62 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 171% / 20% / -53% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0055 / -1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.80% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.80% / -1.27% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.69 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.51 | 0.66 |
| residual Sharpe after momentum and reversal | 1.31 | 1.54 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.68 |
| rank IC x 100 | -0.15 | -0.17 |
| IC t-stat | -1.17 | -1.20 |
| P&L t-stat, gross, unsmoothed | 0.90 | 1.21 |
| Sharpe, gross, best-net half-life | 0.64 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.55 |
| best-net half-life | 20 | 10 |
| style R² | 0.63 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.64 | **1.31** | -0.59 | 0.02 | 0.61 |
| unsmoothed (h0) | 0.51 | 0.95 | -0.56 | 0.20 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.23 | -0.15 | -0.07 | 0.03 | 0.29 | -0.74 | -0.10 | -0.07 | -0.26 | 0.18 | 0.07 | 0.02 | 0.07 | -0.13 | 0.63 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.51 | 0.11% | 1.73% | 13.7% |
| 2 | 0.22 | 0.50 | 0.92% | 0.88% | 7.0% |
| 5 | 0.34 | 0.56 | 1.37% | 0.66% | 5.2% |
| 10 | 0.42 | 0.62 | 1.67% | 0.54% | 4.3% |
| 20 | 0.46 | 0.64 | 1.80% | 0.46% | 3.6% |
| 40 | 0.40 | 0.57 | 1.50% | 0.39% | 3.1% |
| 60 | 0.28 | 0.45 | 1.02% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.14 | -0.11 | -0.14 | -0.12 | -0.10 | -0.04 | -0.11 | -0.13 | -0.21 | -0.25 | -0.23 | -0.24 | -0.28 | -0.26 | -0.29 | -0.30 | -0.31 | -0.26 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.20 | 0.62 | 0.45 | 0.55 | 0.11 | 0.62 | 0.45 |
| 2023 | -0.09 | 0.68 | 0.48 | 0.46 | -0.08 | 0.68 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.64

- Top 1% of name-days: 171% of the gross P&L (20% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.41% against 2.51%).
- Against the market: long side 3.80% a year (Sharpe 1.30), short side -1.27% (Sharpe -0.36; positive = its names lagged the market); long share 150%. Raw: long 4.72%, short -2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.07% | 0.05 | 0.24 |
| mid | 44% | 1.10% | 0.63 | 0.33 |
| high | 53% | 1.33% | 0.51 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PYPL@2015-07-20 | PYPL | -0.418% | -16.7% | 501 |
| BLDR@2005-06-22 | BLDR | -0.363% | -14.5% | 501 |
| SIGA@2004-01-02 | SIGA | 0.358% | 14.3% | 274 |
| NVDA@2004-01-02 | NVDA | -0.322% | -12.8% | 501 |
| DDS@2004-01-02 | DDS | -0.286% | -11.4% | 501 |
| ADBE@2004-01-02 | ADBE | -0.261% | -10.4% | 501 |
| SMG@2004-01-02 | SMG | -0.257% | -10.3% | 501 |
| JXN@2021-09-20 | JXN | 0.219% | 8.7% | 333 |
| UPST@2020-12-16 | UPST | 0.214% | 8.5% | 284 |
| MHO@2004-01-02 | MHO | -0.201% | -8.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-24 | CRMT@2004-01-02 | CRMT | 0.01056 | 30.8% | 0.3248% | 6.5% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00745 | 36.8% | 0.2740% | 5.5% |  |
| 2022-04-04 | TWTR@2013-11-07 | TWTR | 0.00991 | 27.1% | 0.2688% | 5.4% |  |
| 2022-02-02 | PYPL@2015-07-20 | PYPL | 0.00997 | -24.6% | -0.2453% | -4.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00436 | 53.7% | 0.2345% | 4.7% |  |
| 2022-05-18 | TGT@2004-01-02 | TGT | 0.00913 | -24.9% | -0.2276% | -4.6% |  |
| 2023-05-25 | NVDA@2004-01-02 | NVDA | -0.00876 | 24.4% | -0.2134% | -4.3% |  |
| 2022-05-18 | DDS@2004-01-02 | DDS | -0.01234 | -17.2% | 0.2128% | 4.3% |  |
| 2022-01-24 | DDS@2004-01-02 | DDS | -0.01388 | 14.7% | -0.2045% | -4.1% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.00828 | -24.5% | 0.2031% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 188% of the gross P&L (10% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.98% against 2.09%).
- Against the market: long side 3.29% a year (Sharpe 1.06), short side -1.20% (Sharpe -0.32; positive = its names lagged the market); long share 158%. Raw: long 4.22%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | -1.04% | -0.69 | 0.24 |
| mid | 66% | 1.37% | 0.73 | 0.32 |
| high | 84% | 1.76% | 0.61 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PYPL@2015-07-20 | PYPL | -0.470% | -22.5% | 338 |
| VUZI@2015-01-28 | VUZI | -0.463% | -22.2% | 61 |
| NVDA@2004-01-02 | NVDA | -0.398% | -19.0% | 343 |
| DXC@2017-04-03 | DXC | 0.376% | 18.0% | 423 |
| ADBE@2004-01-02 | ADBE | -0.339% | -16.3% | 364 |
| CACC@2004-01-02 | CACC | 0.303% | 14.5% | 494 |
| SIGA@2004-01-02 | SIGA | 0.284% | 13.6% | 87 |
| ETSY@2015-04-16 | ETSY | -0.262% | -12.6% | 477 |
| JXN@2021-09-20 | JXN | 0.252% | 12.0% | 219 |
| CUBI@2013-05-16 | CUBI | -0.240% | -11.5% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-09 | SONO@2018-08-02 | SONO | 0.04004 | 16.5% | 0.6591% | 15.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00606 | 53.7% | 0.3256% | 7.8% |  |
| 2022-02-10 | IRBT@2005-11-09 | IRBT | 0.01979 | -14.3% | -0.2823% | -6.8% |  |
| 2022-05-24 | CRMT@2004-01-02 | CRMT | 0.00878 | 30.8% | 0.2701% | 6.5% |  |
| 2023-02-21 | DDS@2004-01-02 | DDS | -0.01576 | -17.1% | 0.2699% | 6.5% |  |
| 2022-02-18 | CRMT@2004-01-02 | CRMT | 0.02079 | -12.1% | -0.2526% | -6.1% |  |
| 2022-11-29 | CTRN@2005-05-18 | CTRN | 0.00892 | 27.5% | 0.2448% | 5.9% |  |
| 2023-02-23 | NVDA@2004-01-02 | NVDA | -0.01686 | 14.0% | -0.2363% | -5.7% |  |
| 2022-04-04 | TWTR@2013-11-07 | TWTR | 0.00835 | 27.1% | 0.2265% | 5.5% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00604 | 36.8% | 0.2221% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.23 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **1,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
