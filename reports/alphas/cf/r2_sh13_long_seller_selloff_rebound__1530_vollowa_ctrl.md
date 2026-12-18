# r2_sh13_long_seller_selloff_rebound__1530_vollowa_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-a of d, 0) alone where today's volume is at least 1.5 times normal, whatever today's move (is it the fall or the volume?).

Family SH, catalogue idea SH13; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.70** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.74 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 2.07 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.17 |
| Sharpe, net, traded one session later | 1.07 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 2.45% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / 1.63% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.70 | 1.33 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 1.33 |
| residual Sharpe after momentum and reversal | 1.74 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 2.07 | 1.40 |
| rank IC x 100 | 0.07 | 0.11 |
| IC t-stat | 0.22 | 0.40 |
| P&L t-stat, gross, unsmoothed | 1.21 | 1.62 |
| Sharpe, gross, best-net half-life | 1.70 | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.17 | 0.82 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.70 | **1.74** | -0.05 | 0.02 | 0.02 |
| unsmoothed (h0) | 1.07 | 1.05 | 0.02 | 0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.25 | -0.32 | -0.00 | -0.10 | -0.21 | -0.20 | -0.09 | -0.06 | 0.43 | -0.04 | 0.17 | 0.20 | 0.21 | -0.17 | 0.37 | 1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.35 | 1.07 | -10.72% | 13.12% | 104.1% |
| 2 | -1.59 | 0.80 | -3.50% | 5.02% | 39.9% |
| 5 | -0.55 | 0.84 | -1.23% | 2.88% | 22.8% |
| 10 | 0.06 | 1.05 | 0.12% | 1.93% | 15.3% |
| 20 | 0.60 | 1.36 | 1.26% | 1.35% | 10.7% |
| 40 | 0.91 | 1.51 | 1.88% | 0.99% | 7.8% |
| 60 | 1.17 | 1.70 | 2.45% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.15 | -0.20 | 0.06 | -0.08 | 0.20 | 0.09 | -0.32 | -0.02 | 0.24 | -0.28 | -0.35 | 0.19 | 0.58 | 0.34 | 0.44 | 0.01 | 0.38 | 0.60 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.17 | 2.55 | 2.06 | 0.38 | -4.84 | 2.55 | 2.06 |
| 2023 | 0.31 | 0.74 | 0.17 | 1.82 | -3.82 | 0.74 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.70

- Top 1% of name-days: 5% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 2.07 (return a year 3.97% against 3.54%).
- Against the market: long side 1.96% a year (Sharpe 1.52), short side 1.63% (Sharpe 1.18; positive = its names lagged the market); long share 54%. Raw: long 2.82%, short 0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.14% | 0.88 | 0.34 |
| mid | 53% | 1.87% | 1.46 | 0.34 |
| high | 15% | 0.53% | 0.59 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.207% | -5.8% | 333 |
| SNTA@2007-02-06 | MDGL | 0.202% | 5.7% | 501 |
| PRVB@2018-07-24 |  | -0.170% | -4.8% | 81 |
| PTGX@2016-08-11 | PTGX | 0.153% | 4.3% | 480 |
| RETA@2016-05-26 |  | 0.152% | 4.3% | 439 |
| VTYX@2021-10-21 | VTYX | -0.136% | -3.8% | 230 |
| PSAC@2020-09-02 | FFIE | 0.134% | 3.8% | 20 |
| SIGA@2004-01-02 | SIGA | 0.130% | 3.7% | 274 |
| CVNA@2017-04-28 | CVNA | -0.119% | -3.4% | 481 |
| KOD@2018-10-04 | KOD | -0.117% | -3.3% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00152 | 259.7% | -0.3949% | -5.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00131 | 268.1% | 0.3507% | 5.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00121 | 198.9% | 0.2399% | 3.4% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00297 | -61.5% | -0.1827% | -2.6% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00209 | -80.4% | -0.1681% | -2.4% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00167 | 99.7% | -0.1661% | -2.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00191 | 82.5% | 0.1575% | 2.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00229 | -67.2% | -0.1538% | -2.2% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00187 | -80.6% | -0.1507% | -2.1% | yes |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00298 | 49.2% | 0.1465% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 96% of the gross P&L (25% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.79% against 2.65%).
- Against the market: long side 3.39% a year (Sharpe 1.20), short side -0.75% (Sharpe -0.56; positive = its names lagged the market); long share 128%. Raw: long 4.32%, short -1.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.55% | 0.93 | 0.36 |
| mid | 6% | 0.15% | 0.09 | 0.35 |
| high | 36% | 0.95% | 0.69 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.246% | -9.3% | 333 |
| RXDX@2021-03-12 |  | 0.205% | 7.7% | 177 |
| VTYX@2021-10-21 | VTYX | -0.190% | -7.2% | 229 |
| BTAI@2018-03-08 | BTAI | 0.186% | 7.0% | 419 |
| BIGC@2020-08-05 | BIGC | 0.186% | 7.0% | 501 |
| RIVN@2021-11-10 | RIVN | 0.178% | 6.7% | 291 |
| FATE@2013-10-01 | FATE | -0.175% | -6.6% | 376 |
| CTRN@2005-05-18 | CTRN | 0.174% | 6.6% | 385 |
| CTLT@2014-07-31 | CTLT | -0.173% | -6.5% | 501 |
| TENB@2018-07-26 | TENB | -0.172% | -6.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00686 | 69.7% | 0.4787% | 9.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00516 | 68.5% | 0.3530% | 6.7% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00532 | -61.5% | -0.3269% | -6.2% |  |
| 2023-11-27 | MSTR@2004-01-02 | MSTR | 0.06636 | -4.8% | -0.3171% | -6.0% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | 0.00814 | 32.1% | 0.2612% | 5.0% |  |
| 2022-11-28 | PLL@2020-09-28 | PLL | 0.05810 | -4.4% | -0.2539% | -4.8% |  |
| 2022-11-29 | CTRN@2005-05-18 | CTRN | 0.00914 | 27.5% | 0.2510% | 4.8% |  |
| 2023-02-09 | RDYN@2006-06-28 | CSII | 0.00518 | 48.4% | 0.2506% | 4.8% |  |
| 2023-07-05 | VTYX@2021-10-21 | VTYX | 0.03954 | -6.2% | -0.2433% | -4.6% |  |
| 2023-06-27 | XPOF@2021-07-23 | XPOF | 0.00644 | -37.4% | -0.2409% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | -0.15 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **3,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
