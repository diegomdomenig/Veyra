# r2_fq90_profit_threshold_cross__fcf_n4_h21

Free-cash-flow crossing, streak 4, decay h = 21 sessions (held 63).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.14 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.15 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 283% / 27% / 100% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 0.99% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.33 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.33 |
| residual Sharpe after momentum and reversal | 0.14 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.34 |
| rank IC x 100 | -0.25 | -0.07 |
| IC t-stat | -0.64 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.47 |
| Sharpe, gross, best-net half-life | 0.23 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.23 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.23 | **0.14** | 0.19 | 0.07 | 0.14 |
| unsmoothed (h0) | 0.23 | 0.17 | 0.18 | 0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | 0.16 | 0.06 | -0.01 | 0.03 | 0.32 | -0.05 | -0.07 | 0.01 | -0.11 | -0.24 | -0.07 | -0.17 | 0.21 | 0.23 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.23 | -0.44% | 0.94% | 7.5% |
| 2 | -0.38 | -0.09 | -1.26% | 0.71% | 5.7% |
| 5 | -0.47 | -0.21 | -1.56% | 0.63% | 5.0% |
| 10 | -0.33 | -0.08 | -1.09% | 0.57% | 4.5% |
| 20 | -0.12 | 0.12 | -0.38% | 0.50% | 4.0% |
| 40 | -0.02 | 0.23 | -0.06% | 0.44% | 3.5% |
| 60 | -0.12 | 0.15 | -0.29% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.26 | -0.38 | -0.44 | -0.51 | -0.55 | -0.54 | -0.53 | -0.62 | -0.58 | -0.54 | -0.61 | -0.60 | -0.62 | -0.63 | -0.70 | -0.63 | -0.71 | -0.70 | -0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.29 | -0.57 | -0.87 | -0.07 | -0.44 | -0.57 | -0.87 |
| 2023 | -0.80 | 0.88 | 0.65 | 0.49 | 0.15 | 0.88 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.23

- Top 1% of name-days: 283% of the gross P&L (27% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.38% against 0.62%).
- Against the market: long side -0.39% a year (Sharpe -0.19), short side 0.99% (Sharpe 0.40; positive = its names lagged the market); long share -65%. Raw: long 0.50%, short 0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -101% | -0.63% | -0.35 | 0.41 |
| mid | 68% | 0.42% | 0.30 | 0.32 |
| high | 133% | 0.83% | 0.62 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | -0.436% | -70.2% | 501 |
| AFRM@2021-01-13 | AFRM | -0.411% | -66.1% | 500 |
| DMYT@2020-04-23 | RSI | 0.391% | 62.9% | 125 |
| SMCI@2007-03-29 | SMCI | 0.362% | 58.2% | 376 |
| COIN@2021-04-14 | COIN | 0.360% | 58.0% | 438 |
| EGRX@2014-02-12 | EGRX | 0.346% | 55.7% | 501 |
| NVCR@2015-10-02 | NVCR | 0.317% | 51.0% | 501 |
| PTEN@2004-01-02 | PTEN | -0.314% | -50.6% | 501 |
| FLWS@2004-01-02 | FLWS | 0.255% | 41.0% | 501 |
| OII@2004-01-02 | OII | -0.247% | -39.7% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | -0.00672 | 92.9% | -0.6242% | -50.5% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.01084 | 50.6% | 0.5488% | 44.4% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | 0.00764 | 39.1% | 0.2985% | 24.2% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00565 | 49.2% | 0.2780% | 22.5% |  |
| 2023-11-09 | EGRX@2014-02-12 | EGRX | -0.00837 | -30.4% | 0.2542% | 20.6% |  |
| 2022-02-09 | NEWR@2014-12-12 | NEWR | -0.00802 | -28.3% | 0.2273% | 18.4% |  |
| 2022-02-10 | AFRM@2021-01-13 | AFRM | 0.01054 | -21.4% | -0.2258% | -18.3% |  |
| 2022-02-11 | AFRM@2021-01-13 | AFRM | 0.01066 | -20.7% | -0.2203% | -17.8% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.00559 | -38.5% | -0.2151% | -17.4% |  |
| 2022-04-20 | NFLX@2004-01-02 | NFLX | -0.00612 | -35.1% | 0.2147% | 17.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 277% of the gross P&L (37% of the absolute contributions); top 10 names: 167%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.67% against 0.75%).
- Against the market: long side -0.42% a year (Sharpe -0.18), short side 1.17% (Sharpe 0.40; positive = its names lagged the market); long share -56%. Raw: long 0.46%, short 0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -206% | -1.55% | -0.71 | 0.40 |
| mid | 114% | 0.86% | 0.48 | 0.32 |
| high | 192% | 1.44% | 0.80 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | -0.501% | -66.8% | 501 |
| U@2020-09-18 | U | 0.442% | 58.9% | 501 |
| AFRM@2021-01-13 | AFRM | -0.406% | -54.1% | 500 |
| NVCR@2015-10-02 | NVCR | 0.392% | 52.2% | 501 |
| TRWH@2019-03-29 | BALY | 0.362% | 48.2% | 501 |
| VIR@2019-10-11 | VIR | 0.329% | 43.9% | 501 |
| FLWS@2004-01-02 | FLWS | 0.321% | 42.8% | 501 |
| LOVE@2018-06-27 | LOVE | 0.309% | 41.2% | 501 |
| SMCI@2007-03-29 | SMCI | 0.306% | 40.8% | 376 |
| PTEN@2004-01-02 | PTEN | -0.301% | -40.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | -0.01044 | 92.9% | -0.9704% | -65.0% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.01125 | 50.6% | 0.5697% | 38.2% |  |
| 2022-02-09 | NEWR@2014-12-12 | NEWR | -0.01531 | -28.3% | 0.4341% | 29.1% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00871 | -47.1% | -0.4099% | -27.5% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00950 | -43.0% | 0.4088% | 27.4% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00749 | 49.2% | 0.3690% | 24.7% |  |
| 2022-02-11 | AFRM@2021-01-13 | AFRM | 0.01662 | -20.7% | -0.3435% | -23.0% |  |
| 2022-02-09 | AVYA@2018-01-17 | AVYA | -0.01509 | -22.1% | 0.3333% | 22.3% |  |
| 2022-02-10 | AFRM@2021-01-13 | AFRM | 0.01525 | -21.4% | -0.3267% | -21.9% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.00784 | -38.5% | -0.3015% | -20.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.06 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **7,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
