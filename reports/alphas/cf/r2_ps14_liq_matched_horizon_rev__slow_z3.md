# r2_ps14_liq_matched_horizon_rev__slow_z3

-Z_3 to t-1 only in the slowest third (plateau).

Family PS, catalogue idea PS14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.15** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 2.00 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.15 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 14% / -7% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.76% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.48% / 0.73% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 1.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | 0.38 |
| residual Sharpe after momentum and reversal | 2.00 | 1.85 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.36 |
| rank IC x 100 | -0.11 | 0.00 |
| IC t-stat | -0.72 | 0.02 |
| P&L t-stat, gross, unsmoothed | -0.30 | 0.59 |
| Sharpe, gross, best-net half-life | 1.15 | 1.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.90 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.15 | **2.00** | -0.37 | 0.20 | 0.60 |
| unsmoothed (h0) | -0.21 | -0.52 | 0.02 | 0.42 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.31 | -0.11 | -0.07 | 0.04 | 0.26 | -0.64 | -0.30 | -0.06 | -0.33 | 0.17 | 0.13 | 0.00 | 0.06 | -0.07 | 0.59 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.65 | -0.21 | -10.97% | 10.22% | 81.1% |
| 2 | -2.40 | -0.09 | -6.23% | 5.74% | 45.6% |
| 5 | -1.35 | 0.18 | -3.66% | 3.90% | 31.0% |
| 10 | -0.60 | 0.52 | -1.63% | 2.80% | 22.2% |
| 20 | 0.06 | 0.87 | 0.15% | 1.98% | 15.7% |
| 40 | 0.49 | 1.09 | 1.37% | 1.41% | 11.2% |
| 60 | 0.64 | 1.15 | 1.76% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.14 | 0.03 | 0.07 | 0.07 | -0.11 | -0.04 | -0.03 | 0.19 | -0.05 | 0.04 | -0.03 | 0.11 | 0.12 | -0.06 | -0.15 | 0.02 | 0.21 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.15 | 1.49 | 0.99 | -0.54 | -4.81 | 1.49 | 0.99 |
| 2023 | -0.07 | 0.78 | 0.24 | 0.15 | -4.48 | 0.78 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.15

- Top 1% of name-days: 112% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.18% against 3.18%).
- Against the market: long side 2.48% a year (Sharpe 0.67), short side 0.73% (Sharpe 0.16; positive = its names lagged the market); long share 77%. Raw: long 3.39%, short -0.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.21% | 0.80 | 0.37 |
| mid | 35% | 1.11% | 1.13 | 0.28 |
| high | 27% | 0.86% | 0.72 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | -0.137% | -4.3% | 501 |
| ALGM@2020-10-29 | ALGM | 0.132% | 4.2% | 500 |
| FARO@2004-01-02 | FARO | -0.105% | -3.3% | 501 |
| TBK@2014-11-07 | TFIN | 0.096% | 3.0% | 501 |
| SMTC@2004-01-02 | SMTC | -0.096% | -3.0% | 501 |
| BANF@2004-01-05 | BANF | -0.092% | -2.9% | 501 |
| AGII@2007-09-05 |  | -0.090% | -2.8% | 482 |
| SFBS@2014-05-14 | SFBS | 0.082% | 2.6% | 501 |
| MLAB@2004-01-02 | MLAB | -0.082% | -2.6% | 501 |
| CNS@2004-08-13 | CNS | 0.080% | 2.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-09 | EDR@2021-04-29 | EDR | 0.01666 | -8.7% | -0.1452% | -2.3% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00367 | -32.8% | -0.1204% | -1.9% |  |
| 2022-05-05 | EDR@2021-04-29 | EDR | 0.01408 | -8.4% | -0.1180% | -1.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00198 | 53.7% | 0.1063% | 1.7% |  |
| 2022-05-09 | FYBR@2021-05-04 | FYBR | 0.01788 | -5.6% | -0.1009% | -1.6% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00198 | -49.8% | -0.0983% | -1.6% |  |
| 2023-11-14 | STEP@2020-09-16 | STEP | 0.01608 | 5.8% | 0.0940% | 1.5% |  |
| 2022-05-13 | FYBR@2021-05-04 | FYBR | 0.01533 | 6.0% | 0.0925% | 1.5% |  |
| 2023-03-13 | VBTX@2014-10-09 | VBTX | 0.00414 | -22.1% | -0.0914% | -1.4% |  |
| 2022-05-10 | FYBR@2021-05-04 | FYBR | 0.01626 | -5.6% | -0.0911% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: -7% of the gross P&L (9% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.56% against -0.50%).
- Against the market: long side 0.94% a year (Sharpe 0.21), short side -1.44% (Sharpe -0.29; positive = its names lagged the market); long share -189%. Raw: long 1.87%, short -2.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.14% | 0.11 | 0.39 |
| mid | -37% | 0.18% | 0.16 | 0.26 |
| high | 165% | -0.82% | -0.66 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FFIN@2004-01-02 | FFIN | 0.143% | -28.9% | 501 |
| SNV@2004-01-02 | SNV | -0.142% | 28.5% | 285 |
| KAMNA@2004-01-02 | KAMN | -0.136% | 27.4% | 271 |
| SPSC@2010-04-22 | SPSC | 0.131% | -26.4% | 463 |
| CADE@2017-04-13 | CADE | 0.125% | -25.2% | 404 |
| WBS@2004-01-02 | WBS | -0.120% | 24.2% | 409 |
| LASR@2018-04-26 | LASR | -0.115% | 23.1% | 19 |
| CBSH@2004-01-02 | CBSH | 0.115% | -23.1% | 501 |
| HE@2004-01-02 | HE | -0.112% | 22.5% | 406 |
| DSGX@2004-01-02 | DSGX | 0.108% | -21.8% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00309 | 49.9% | 0.1540% | -15.6% |  |
| 2022-11-02 | KAMNA@2004-01-02 | KAMN | 0.00415 | -32.8% | -0.1361% | 13.8% |  |
| 2023-04-04 | CR@2004-01-02 | CR | -0.00363 | -31.0% | 0.1125% | -11.4% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00334 | -33.5% | 0.1119% | -11.3% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00268 | 39.1% | -0.1050% | 10.6% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00184 | -56.9% | 0.1049% | -10.6% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00231 | 44.7% | 0.1034% | -10.5% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00295 | -33.8% | -0.0998% | 10.1% |  |
| 2022-11-04 | PODD@2007-05-15 | PODD | -0.00423 | 22.6% | -0.0955% | 9.7% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00235 | 39.9% | 0.0937% | -9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.05 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
