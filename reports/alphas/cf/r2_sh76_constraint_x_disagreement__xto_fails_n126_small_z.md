# r2_sh76_constraint_x_disagreement__xto_fails_n126_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the pure turnover interaction on the fails-only index over 126 dates, fitted among the less liquid half, that half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.91** |
| Sharpe, gross, unsmoothed | 1.66 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.90 / 1.66 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 2.29 / 2.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 17% / 18% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.67 |
| Sharpe, net, traded one session later | 1.70 |
| Sharpe, net of the cost model ($100M) | 1.17 |
| annual return, net of 5 bps | 4.48% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 4.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.91 | 1.97 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 1.66 | 1.76 |
| residual Sharpe after momentum and reversal | 1.90 | 2.10 |
| Sharpe, gross, returns clipped at ±30% | 2.29 | 2.30 |
| rank IC x 100 | 0.05 | 0.18 |
| IC t-stat | 0.36 | 1.34 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.54 |
| Sharpe, gross, best-net half-life | 1.91 | 1.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.67 | 1.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.91 | **1.90** | 0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | 1.66 | 1.66 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.20 | -0.21 | -0.04 | 0.06 | -0.34 | 0.06 | -0.07 | -0.07 | 0.24 | -0.06 | 0.20 | 0.38 | 0.20 | -0.11 | 0.28 | 1.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.30 | 1.66 | 3.45% | 0.71% | 5.7% |
| 2 | 1.51 | 1.82 | 3.97% | 0.57% | 4.5% |
| 5 | 1.53 | 1.82 | 4.05% | 0.51% | 4.0% |
| 10 | 1.53 | 1.80 | 4.08% | 0.47% | 3.7% |
| 20 | 1.58 | 1.83 | 4.23% | 0.43% | 3.4% |
| 40 | 1.63 | 1.87 | 4.37% | 0.41% | 3.2% |
| 60 | 1.67 | 1.91 | 4.48% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.07 | 0.12 | 0.09 | 0.07 | 0.06 | 0.06 | 0.08 | 0.05 | 0.05 | 0.06 | 0.06 | 0.11 | 0.11 | 0.07 | 0.06 | 0.02 | 0.00 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.12 | 1.96 | 1.71 | 0.93 | 0.58 | 1.96 | 1.71 |
| 2023 | 0.23 | 1.87 | 1.63 | 2.52 | 2.14 | 1.87 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.91

- Top 1% of name-days: 30% of the gross P&L (17% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 2.29 (return a year 5.52% against 5.12%).
- Against the market: long side 0.14% a year (Sharpe 0.06), short side 4.96% (Sharpe 1.58; positive = its names lagged the market); long share 3%. Raw: long 1.02%, short 4.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 3.75% | 1.79 | 0.64 |
| mid | 28% | 1.43% | 0.87 | 0.35 |
| high | -1% | -0.05% | -0.27 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.443% | 8.6% | 461 |
| PRVB@2018-07-24 |  | -0.421% | -8.2% | 80 |
| RETA@2016-05-26 |  | -0.364% | -7.1% | 439 |
| MOTV@2021-02-01 | FRGE | 0.349% | 6.8% | 63 |
| AEHR@2004-01-02 | AEHR | -0.332% | -6.5% | 495 |
| BLNK@2018-02-14 | BLNK | 0.305% | 5.9% | 377 |
| GRPN@2011-11-04 | GRPN | 0.251% | 4.9% | 375 |
| PSAC@2020-09-02 | FFIE | 0.235% | 4.6% | 19 |
| HAQ.U@2005-07-29 | ALT | 0.230% | 4.5% | 230 |
| TPIC@2016-07-22 | TPIC | 0.226% | 4.4% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00359 | 259.7% | -0.9334% | -9.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00286 | 198.9% | -0.5688% | -5.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00220 | 165.7% | -0.3639% | -3.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00232 | 135.8% | 0.3156% | 3.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00470 | 66.5% | -0.3127% | -3.1% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00425 | 69.3% | -0.2949% | -2.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00087 | 268.1% | 0.2340% | 2.3% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00411 | 54.1% | -0.2224% | -2.2% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00407 | -54.4% | 0.2217% | 2.2% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00376 | 57.7% | -0.2165% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.66

- Top 1% of name-days: -35% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 2.01 (return a year 4.93% against 4.41%).
- Against the market: long side 0.19% a year (Sharpe 0.07), short side 4.19% (Sharpe 1.21; positive = its names lagged the market); long share 4%. Raw: long 1.08%, short 3.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 3.47% | 1.63 | 0.65 |
| mid | 22% | 0.96% | 0.49 | 0.35 |
| high | -0% | -0.02% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.452% | 10.2% | 461 |
| RETA@2016-05-26 | RETA | -0.396% | -9.0% | 296 |
| BLNK@2018-02-14 | BLNK | 0.287% | 6.5% | 377 |
| SNTA@2007-02-06 | MDGL | -0.286% | -6.5% | 249 |
| BTAI@2018-03-08 | BTAI | 0.285% | 6.5% | 419 |
| RSVA@2021-01-05 | ENVX | -0.268% | -6.1% | 190 |
| AEHR@2004-01-02 | AEHR | -0.260% | -5.9% | 307 |
| PSAC@2020-09-02 | FFIE | 0.231% | 5.2% | 19 |
| GRPN@2011-11-04 | GRPN | 0.231% | 5.2% | 375 |
| MOTV@2021-02-01 | FRGE | 0.222% | 5.0% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00313 | 198.9% | -0.6217% | -7.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00209 | 268.1% | -0.5608% | -6.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00189 | 259.7% | -0.4918% | -5.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00257 | 135.8% | -0.3490% | -4.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00428 | 66.5% | -0.2845% | -3.2% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00407 | 69.3% | -0.2821% | -3.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00164 | 165.7% | -0.2721% | -3.1% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00408 | 57.7% | -0.2355% | -2.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00214 | 109.2% | 0.2336% | 2.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00177 | 124.8% | 0.2214% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.26 | -2.66 |

## Trials

Trials in this window, every evaluation counted: **5,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
