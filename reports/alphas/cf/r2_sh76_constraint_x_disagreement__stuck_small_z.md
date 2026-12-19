# r2_sh76_constraint_x_disagreement__stuck_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the swing read the other way: -max(xr(CI), 0) * max(-xr(sd_63(a)), 0), constrained names whose short ratio does not move (the borrow is stuck), the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.81** |
| Sharpe, gross, unsmoothed | 1.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.80 / 1.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.92 / 1.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 17% / -4% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | 0.0152 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.20 |
| Sharpe, net, traded one session later | 1.01 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 5.08% |
| daily turnover | 7.8% |
| cost-model cost a year | 5.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 6.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.81 | 1.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.81 | 1.95 |
| residual Sharpe after momentum and reversal | 1.80 | 2.39 |
| Sharpe, gross, returns clipped at ±30% | 1.92 | 2.01 |
| rank IC x 100 | -0.07 | 0.25 |
| IC t-stat | -0.23 | 0.88 |
| P&L t-stat, gross, unsmoothed | 2.29 | 2.47 |
| Sharpe, gross, best-net half-life | 1.60 | 1.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.30 | 1.63 |
| best-net half-life | 5 | 0 |
| style R² | 0.25 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.81 | **1.80** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.81 | 1.80 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | -0.26 | -0.09 | 0.03 | -0.36 | 0.06 | -0.00 | -0.03 | 0.15 | 0.04 | 0.17 | 0.32 | 0.12 | -0.15 | 0.25 | 1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.20 | 1.81 | 3.91% | 1.73% | 13.7% |
| 2 | 1.26 | 1.66 | 4.08% | 1.08% | 8.6% |
| 5 | 1.30 | 1.60 | 5.08% | 0.98% | 7.8% |
| 10 | 0.91 | 1.19 | 3.16% | 0.74% | 5.8% |
| 20 | 0.97 | 1.22 | 3.47% | 0.63% | 5.0% |
| 40 | 1.15 | 1.37 | 4.23% | 0.54% | 4.3% |
| 60 | 1.24 | 1.45 | 4.63% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.15 | -0.12 | -0.14 | -0.12 | -0.06 | -0.08 | -0.08 | -0.16 | -0.07 | -0.03 | -0.07 | -0.06 | -0.17 | -0.27 | -0.21 | -0.09 | -0.13 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | 2.02 | 1.38 | 2.02 | 1.38 | 1.22 | 0.87 |
| 2023 | 0.23 | 1.58 | 1.02 | 1.58 | 1.02 | 1.92 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.81

- Top 1% of name-days: 10% of the gross P&L (17% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.92 (return a year 5.83% against 5.88%).
- Against the market: long side 0.16% a year (Sharpe 0.04), short side 5.67% (Sharpe 1.17; positive = its names lagged the market); long share 3%. Raw: long 0.38%, short 5.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 4.07% | 1.34 | 0.60 |
| mid | 31% | 1.83% | 0.57 | 0.33 |
| high | -0% | -0.02% | -0.35 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.770% | -13.1% | 296 |
| BLNK@2018-02-14 | BLNK | 0.472% | 8.0% | 377 |
| MOTV@2021-02-01 | FRGE | 0.444% | 7.5% | 63 |
| SWTX@2019-09-13 | SWTX | -0.330% | -5.6% | 463 |
| SCSS@2004-01-02 | SNBR | -0.289% | -4.9% | 465 |
| ZYME@2017-04-28 | ZYME | 0.287% | 4.9% | 465 |
| AI@2020-12-09 | AI | -0.281% | -4.8% | 93 |
| PSAC@2020-09-02 | FFIE | 0.257% | 4.4% | 19 |
| TRUP@2014-07-18 | TRUP | -0.256% | -4.4% | 403 |
| PTGX@2016-08-11 | PTGX | 0.256% | 4.4% | 443 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00584 | 198.9% | -1.1613% | -9.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00177 | 259.7% | 0.4597% | 3.9% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00599 | 66.5% | -0.3985% | -3.4% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00597 | 66.3% | -0.3957% | -3.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00562 | 69.3% | -0.3894% | -3.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00382 | 97.0% | -0.3704% | -3.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00135 | 268.1% | 0.3617% | 3.1% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | -0.00657 | -47.9% | 0.3144% | 2.7% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | -0.00552 | 51.4% | -0.2835% | -2.4% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00588 | -45.6% | 0.2680% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.11 | -1.94 |

## Trials

Trials in this window, every evaluation counted: **5,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
