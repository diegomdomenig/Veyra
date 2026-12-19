# r2_sh76_constraint_x_disagreement__dto_fails_n126_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); DIS from turnover only, CI = fails-only index over 126 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.80** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.80 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 2.13 / 1.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 18% / 4% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | 0.0121 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.61 |
| Sharpe, net, traded one session later | 1.63 |
| Sharpe, net of the cost model ($100M) | 1.17 |
| annual return, net of 5 bps | 5.93% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 5.94% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.80 | 1.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 1.51 | 1.06 |
| residual Sharpe after momentum and reversal | 1.80 | 1.70 |
| Sharpe, gross, returns clipped at ±30% | 2.13 | 1.33 |
| rank IC x 100 | 0.17 | 0.73 |
| IC t-stat | 0.71 | 2.27 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.71 |
| Sharpe, gross, best-net half-life | 1.80 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.61 | 1.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.80 | **1.80** | 0.08 | -0.04 | 0.02 |
| unsmoothed (h0) | 1.51 | 1.50 | 0.04 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.28 | -0.29 | -0.13 | 0.06 | -0.60 | 0.10 | -0.03 | -0.05 | 0.32 | 0.01 | 0.26 | 0.38 | 0.24 | -0.17 | 0.50 | 1.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.23 | 1.51 | 4.50% | 0.78% | 6.2% |
| 2 | 1.37 | 1.60 | 4.97% | 0.61% | 4.8% |
| 5 | 1.40 | 1.62 | 5.16% | 0.55% | 4.3% |
| 10 | 1.43 | 1.64 | 5.31% | 0.51% | 4.0% |
| 20 | 1.49 | 1.68 | 5.53% | 0.47% | 3.8% |
| 40 | 1.56 | 1.74 | 5.76% | 0.45% | 3.6% |
| 60 | 1.61 | 1.80 | 5.93% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.19 | 0.16 | 0.19 | 0.21 | 0.22 | 0.24 | 0.21 | 0.19 | 0.22 | 0.27 | 0.31 | 0.30 | 0.25 | 0.29 | 0.29 | 0.30 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.07 | 1.90 | 1.72 | 1.04 | 0.78 | 1.90 | 1.72 |
| 2023 | 0.40 | 1.69 | 1.49 | 2.12 | 1.81 | 1.69 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.80

- Top 1% of name-days: -14% of the gross P&L (18% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 2.13 (return a year 7.26% against 6.62%).
- Against the market: long side 0.58% a year (Sharpe 0.18), short side 5.94% (Sharpe 1.30; positive = its names lagged the market); long share 9%. Raw: long 1.49%, short 5.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 5.69% | 1.27 | 0.64 |
| mid | 16% | 1.07% | 0.26 | 0.35 |
| high | -2% | -0.14% | -0.56 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.482% | -7.3% | 80 |
| CUTR@2004-03-31 | CUTR | 0.457% | 6.9% | 461 |
| RETA@2016-05-26 |  | -0.456% | -6.9% | 439 |
| AEHR@2004-01-02 | AEHR | -0.352% | -5.3% | 495 |
| BLNK@2018-02-14 | BLNK | 0.329% | 5.0% | 377 |
| RXDX@2021-03-12 |  | -0.297% | -4.5% | 186 |
| MOTV@2021-02-01 | FRGE | 0.294% | 4.4% | 63 |
| GRPN@2011-11-04 | GRPN | 0.273% | 4.1% | 375 |
| TPIC@2016-07-22 | TPIC | 0.272% | 4.1% | 439 |
| ARQT@2020-01-31 | ARQT | 0.256% | 3.9% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00412 | 259.7% | -1.0690% | -8.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00364 | 198.9% | -0.7234% | -5.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00384 | 165.7% | -0.6364% | -4.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00582 | 66.5% | -0.3871% | -2.9% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00569 | 54.1% | -0.3079% | -2.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00216 | 135.8% | 0.2937% | 2.2% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00419 | 69.3% | -0.2905% | -2.2% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00431 | -54.4% | 0.2348% | 1.8% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.00479 | 47.0% | -0.2250% | -1.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00081 | 268.1% | 0.2177% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.51

- Top 1% of name-days: -64% of the gross P&L (15% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.86 (return a year 6.40% against 5.52%).
- Against the market: long side 0.18% a year (Sharpe 0.05), short side 5.20% (Sharpe 1.02; positive = its names lagged the market); long share 3%. Raw: long 1.10%, short 4.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 4.68% | 0.90 | 0.64 |
| mid | 16% | 0.86% | 0.17 | 0.36 |
| high | -0% | -0.02% | -0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.489% | -8.9% | 296 |
| SNTA@2007-02-06 | MDGL | -0.448% | -8.1% | 249 |
| CUTR@2004-03-31 | CUTR | 0.422% | 7.6% | 461 |
| BTAI@2018-03-08 | BTAI | 0.339% | 6.1% | 419 |
| RSVA@2021-01-05 | ENVX | -0.324% | -5.9% | 190 |
| BLNK@2018-02-14 | BLNK | 0.321% | 5.8% | 377 |
| PRVB@2018-07-24 | PRVB | -0.293% | -5.3% | 70 |
| BAND@2017-11-10 | BAND | 0.289% | 5.2% | 501 |
| AEHR@2004-01-02 | AEHR | -0.277% | -5.0% | 307 |
| ARQT@2020-01-31 | ARQT | 0.269% | 4.9% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00322 | 268.1% | -0.8626% | -7.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00398 | 198.9% | -0.7926% | -7.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00259 | 259.7% | -0.6719% | -6.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00307 | 165.7% | -0.5081% | -4.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00331 | 135.8% | -0.4490% | -4.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00525 | 66.5% | -0.3492% | -3.2% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00460 | 69.3% | -0.3185% | -2.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00230 | 118.4% | 0.2726% | 2.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00354 | -74.6% | 0.2643% | 2.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00221 | 109.2% | 0.2415% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.27 | -2.66 |

## Trials

Trials in this window, every evaluation counted: **5,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
