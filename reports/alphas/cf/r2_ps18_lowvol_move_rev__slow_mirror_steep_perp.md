# r2_ps18_lowvol_move_rev__slow_mirror_steep_perp

Steeper mirror clip(1 + 2 av, 0, 3) on av net of the move size, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.96** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.64 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.99 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 13% / -18% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.70% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 1.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | 0.47 |
| residual Sharpe after momentum and reversal | 1.64 | 1.63 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 1.20 |
| rank IC x 100 | -0.09 | 0.03 |
| IC t-stat | -0.65 | 0.17 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.69 |
| Sharpe, gross, best-net half-life | 0.96 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.96 | **1.64** | -0.31 | 0.18 | 0.58 |
| unsmoothed (h0) | -0.09 | -0.33 | 0.02 | 0.35 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.31 | -0.13 | -0.05 | 0.02 | 0.26 | -0.63 | -0.31 | -0.04 | -0.34 | 0.15 | 0.14 | 0.00 | 0.08 | -0.06 | 0.58 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.14 | -0.09 | -10.23% | 9.79% | 77.7% |
| 2 | -2.67 | -0.02 | -5.96% | 5.67% | 45.0% |
| 5 | -1.64 | 0.12 | -3.85% | 3.87% | 30.7% |
| 10 | -0.89 | 0.39 | -2.12% | 2.79% | 22.1% |
| 20 | -0.26 | 0.67 | -0.61% | 1.97% | 15.6% |
| 40 | 0.19 | 0.87 | 0.46% | 1.40% | 11.1% |
| 60 | 0.38 | 0.96 | 0.92% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.06 | -0.16 | 0.01 | 0.01 | 0.02 | -0.14 | 0.04 | -0.03 | 0.10 | -0.06 | 0.01 | 0.01 | 0.01 | 0.04 | -0.02 | -0.10 | -0.04 | 0.15 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.29 | 1.13 | 0.59 | -0.89 | -5.61 | 1.13 | 0.59 |
| 2023 | 0.10 | 0.77 | 0.13 | 0.84 | -4.63 | 0.77 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.96

- Top 1% of name-days: 124% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.38% against 2.33%).
- Against the market: long side 1.61% a year (Sharpe 0.43), short side 0.70% (Sharpe 0.15; positive = its names lagged the market); long share 70%. Raw: long 2.54%, short -0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.08% | 0.99 | 0.36 |
| mid | 25% | 0.57% | 0.66 | 0.28 |
| high | 29% | 0.68% | 0.59 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | -0.150% | -6.4% | 501 |
| SMTC@2004-01-02 | SMTC | -0.120% | -5.2% | 501 |
| ALGM@2020-10-29 | ALGM | 0.098% | 4.2% | 500 |
| EGBN@2004-01-02 | EGBN | -0.097% | -4.2% | 501 |
| TBK@2014-11-07 | TFIN | 0.091% | 3.9% | 501 |
| TROW@2004-01-02 | TROW | -0.085% | -3.6% | 501 |
| MCY@2004-01-02 | MCY | -0.082% | -3.5% | 501 |
| CNXC@2020-12-01 | CNXC | -0.077% | -3.3% | 501 |
| CEG@2022-02-02 | CEG | -0.072% | -3.1% | 196 |
| MWD@2004-01-02 | MS | 0.070% | 3.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-09 | EDR@2021-04-29 | EDR | 0.01706 | -8.7% | -0.1487% | -3.2% |  |
| 2022-05-05 | EDR@2021-04-29 | EDR | 0.01509 | -8.4% | -0.1265% | -2.7% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00363 | -32.8% | -0.1192% | -2.6% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00221 | -49.8% | -0.1098% | -2.4% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00204 | 53.7% | 0.1095% | 2.4% |  |
| 2023-11-14 | TCN@2021-10-07 | TCN | -0.01077 | 9.1% | -0.0981% | -2.1% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00231 | 39.9% | 0.0919% | 2.0% |  |
| 2022-02-28 | FTN@2004-01-02 | FHN | -0.00315 | 28.7% | -0.0902% | -2.0% |  |
| 2023-08-25 | UBNT@2011-10-14 | UI | 0.00571 | 15.3% | 0.0876% | 1.9% |  |
| 2022-05-13 | EDR@2021-04-29 | EDR | 0.01635 | 5.2% | 0.0856% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 427% of the gross P&L (9% of the absolute contributions); top 10 names: 137%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.24% against -0.18%).
- Against the market: long side 0.55% a year (Sharpe 0.12), short side -0.73% (Sharpe -0.15; positive = its names lagged the market); long share -299%. Raw: long 1.48%, short -1.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -363% | 0.67% | 0.61 | 0.39 |
| mid | 154% | -0.28% | -0.28 | 0.26 |
| high | 309% | -0.57% | -0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNV@2004-01-02 | SNV | -0.136% | 74.2% | 285 |
| HE@2004-01-02 | HE | -0.128% | 69.5% | 406 |
| CBSH@2004-01-02 | CBSH | 0.117% | -63.9% | 501 |
| FFIN@2004-01-02 | FFIN | 0.115% | -62.9% | 501 |
| SSD@2004-01-02 | SSD | -0.114% | 62.2% | 501 |
| CADE@2017-04-13 | CADE | 0.111% | -60.7% | 404 |
| ANSS@2004-01-02 | ANSS | -0.110% | 60.2% | 482 |
| IBP@2014-02-13 | IBP | -0.107% | 58.1% | 223 |
| WBS@2004-01-02 | WBS | -0.104% | 57.0% | 409 |
| FRHC@2019-10-15 | FRHC | 0.104% | -56.9% | 337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00315 | 44.7% | 0.1408% | -38.6% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00336 | 39.9% | 0.1338% | -36.7% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00344 | -33.5% | 0.1153% | -31.6% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00285 | 39.1% | -0.1114% | 30.5% |  |
| 2023-04-04 | CR@2004-01-02 | CR | -0.00358 | -31.0% | 0.1108% | -30.4% |  |
| 2022-11-02 | KAMNA@2004-01-02 | KAMN | 0.00337 | -32.8% | -0.1107% | 30.3% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00220 | 49.9% | 0.1098% | -30.1% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00318 | -32.8% | -0.1043% | 28.6% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00301 | -33.8% | -0.1015% | 27.8% |  |
| 2022-08-04 | USPH@2004-01-02 | USPH | 0.00369 | -26.9% | -0.0994% | 27.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.13 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **1,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
