# r2_an33_pt_rev_net_of_price__w21

As main over the last 21 sessions.

Family AN, catalogue idea AN33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.21 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.53 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 22% / -339% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 0.23% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.08 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.17 | -0.19 |
| residual Sharpe after momentum and reversal | 0.21 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.27 |
| rank IC x 100 | 0.15 | 0.13 |
| IC t-stat | 1.31 | 0.73 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.33 |
| Sharpe, gross, best-net half-life | 0.05 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.14 |
| best-net half-life | 10 | 10 |
| style R² | 0.33 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.13 | **0.21** | -0.23 | 0.11 | 0.18 |
| unsmoothed (h0) | -0.17 | -0.13 | -0.19 | 0.09 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.40 | 0.36 | 0.16 | 0.02 | 0.05 | 0.23 | -0.39 | -0.22 | 0.11 | -0.35 | -0.01 | 0.02 | -0.22 | -0.04 | 0.17 | 0.33 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.17 | -3.37% | 2.56% | 20.3% |
| 2 | -0.60 | 0.03 | -1.87% | 1.70% | 13.5% |
| 5 | -0.38 | 0.13 | -1.18% | 1.33% | 10.6% |
| 10 | -0.37 | 0.05 | -1.14% | 1.04% | 8.3% |
| 20 | -0.48 | -0.14 | -1.49% | 0.81% | 6.4% |
| 40 | -0.69 | -0.40 | -2.21% | 0.66% | 5.2% |
| 60 | -0.57 | -0.30 | -1.78% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.18 | 0.17 | 0.21 | 0.15 | 0.20 | 0.20 | 0.30 | 0.28 | 0.25 | 0.30 | 0.30 | 0.21 | 0.17 | 0.09 | 0.11 | 0.11 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 0.97 | 0.44 | 1.33 | 0.46 | 0.64 | 0.21 |
| 2023 | 0.02 | -0.69 | -1.20 | -1.81 | -2.72 | -0.52 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.13

- Top 1% of name-days: 103% of the gross P&L (22% of the absolute contributions); top 10 names: -339%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.49% against 0.40%).
- Against the market: long side 0.42% a year (Sharpe 0.10), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 117%. Raw: long 1.35%, short -0.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -362% | -1.45% | -0.85 | 0.24 |
| mid | 236% | 0.94% | 0.59 | 0.36 |
| high | 226% | 0.91% | 0.50 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.488% | -122.1% | 51 |
| MARA@2014-07-28 | MARA | 0.436% | 108.9% | 481 |
| IMGN@2004-01-02 | IMGN | -0.405% | -101.3% | 200 |
| FRC@2010-12-09 |  | -0.376% | -93.9% | 333 |
| BYND@2019-05-02 | BYND | 0.291% | 72.8% | 501 |
| FATE@2013-10-01 | FATE | -0.280% | -69.9% | 376 |
| CVNA@2017-04-28 | CVNA | -0.280% | -69.9% | 481 |
| AFRM@2021-01-13 | AFRM | -0.271% | -67.7% | 500 |
| KOD@2018-10-04 | KOD | 0.253% | 63.3% | 40 |
| APP@2021-04-15 | APP | -0.236% | -58.9% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00412 | 259.7% | -1.0702% | -134.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00495 | 135.8% | -0.6724% | -84.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00650 | -61.5% | -0.3994% | -50.2% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00464 | -80.4% | 0.3730% | 46.9% | yes |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00537 | -63.8% | -0.3428% | -43.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00348 | 81.7% | 0.2840% | 35.7% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00560 | -49.4% | -0.2763% | -34.7% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00414 | -62.6% | 0.2594% | 32.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00125 | 198.9% | -0.2485% | -31.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00239 | 92.9% | 0.2221% | 27.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 305% of the gross P&L (16% of the absolute contributions); top 10 names: 410%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.69% against -0.55%).
- Against the market: long side 0.07% a year (Sharpe 0.01), short side -0.65% (Sharpe -0.18; positive = its names lagged the market); long share -11%. Raw: long 1.00%, short -1.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | -0.91% | -0.51 | 0.23 |
| mid | -59% | 0.33% | 0.18 | 0.35 |
| high | -5% | 0.03% | 0.01 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -0.484% | 87.5% | 40 |
| FRC@2010-12-09 |  | -0.386% | 69.8% | 244 |
| CVNA@2017-04-28 | CVNA | -0.378% | 68.2% | 443 |
| FATE@2013-10-01 | FATE | -0.374% | 67.6% | 182 |
| RETA@2016-05-26 | RETA | -0.355% | 64.1% | 209 |
| BYND@2019-05-02 | BYND | 0.327% | -59.1% | 322 |
| IMGN@2004-01-02 | IMGN | -0.313% | 56.5% | 159 |
| APLS@2017-11-09 | APLS | -0.311% | 56.2% | 407 |
| SI@2019-11-07 | SI | 0.291% | -52.6% | 208 |
| APP@2021-04-15 | APP | -0.289% | 52.2% | 360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00424 | 259.7% | -1.1017% | 100.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00306 | 198.9% | -0.6090% | 55.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00387 | 135.8% | -0.5258% | 47.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00535 | -80.4% | 0.4303% | -39.1% | yes |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00601 | -61.5% | -0.3691% | 33.5% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00537 | -63.8% | -0.3426% | 31.1% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00439 | -60.9% | -0.2670% | 24.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00271 | 92.9% | 0.2515% | -22.9% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | 0.00509 | -49.4% | -0.2514% | 22.8% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00278 | 87.8% | 0.2441% | -22.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.05 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **7,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
