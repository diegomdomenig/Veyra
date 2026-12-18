# r2_sh60_ftd_persistence__n126_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.78** |
| Sharpe, gross, unsmoothed | 1.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.77 / 1.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.81 / 1.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 25% / 29% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0051 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.53 |
| Sharpe, net, traded one session later | 1.47 |
| Sharpe, net of the cost model ($100M) | 1.24 |
| annual return, net of 5 bps | 7.27% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 7.47% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.78 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.78 | 1.01 |
| residual Sharpe after momentum and reversal | 1.77 | 1.46 |
| Sharpe, gross, returns clipped at ±30% | 1.81 | 1.03 |
| rank IC x 100 | 0.05 | 0.97 |
| IC t-stat | 0.12 | 3.33 |
| P&L t-stat, gross, unsmoothed | 2.48 | 1.51 |
| Sharpe, gross, best-net half-life | 1.73 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.55 | 0.91 |
| best-net half-life | 10 | 0 |
| style R² | 0.58 | 0.91 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.78 | **1.77** | 0.16 | -0.01 | 0.03 |
| unsmoothed (h0) | 1.78 | 1.77 | 0.16 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.37 | -0.34 | -0.09 | -0.06 | -0.61 | 0.15 | -0.05 | -0.07 | 0.34 | -0.01 | 0.26 | 0.51 | 0.27 | -0.14 | 0.58 | 1.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.53 | 1.78 | 7.25% | 0.94% | 7.5% |
| 2 | 1.53 | 1.75 | 7.16% | 0.77% | 6.1% |
| 5 | 1.53 | 1.73 | 7.14% | 0.65% | 5.1% |
| 10 | 1.55 | 1.73 | 7.27% | 0.55% | 4.4% |
| 20 | 1.53 | 1.69 | 7.25% | 0.49% | 3.9% |
| 40 | 1.51 | 1.66 | 7.29% | 0.46% | 3.7% |
| 60 | 1.50 | 1.64 | 7.26% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.10 | 0.03 | 0.08 | 0.12 | 0.11 | 0.15 | 0.19 | 0.15 | 0.19 | 0.20 | 0.14 | 0.16 | 0.12 | 0.16 | 0.11 | 0.14 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.53 | 2.74 | 2.47 | 2.74 | 2.47 | 2.82 | 2.64 |
| 2023 | 0.64 | 0.80 | 0.56 | 0.80 | 0.56 | 0.53 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.78

- Top 1% of name-days: 12% of the gross P&L (25% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 1.81 (return a year 8.33% against 8.44%).
- Against the market: long side 0.34% a year (Sharpe 0.09), short side 8.03% (Sharpe 1.22; positive = its names lagged the market); long share 4%. Raw: long 1.24%, short 7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 3.97% | 1.23 | 0.34 |
| mid | 46% | 3.92% | 1.84 | 0.35 |
| high | 7% | 0.56% | 0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOTV@2021-02-01 | FRGE | 0.417% | 4.9% | 64 |
| CVNA@2017-04-28 | CVNA | -0.410% | -4.9% | 481 |
| BLNK@2018-02-14 | BLNK | 0.351% | 4.2% | 419 |
| PSAC@2020-09-02 | FFIE | 0.346% | 4.1% | 20 |
| NVAX@2004-01-02 | NVAX | 0.332% | 3.9% | 501 |
| AMC@2013-12-18 | AMC | 0.332% | 3.9% | 417 |
| LCID@2021-07-26 | LCID | 0.284% | 3.4% | 316 |
| BYND@2019-05-02 | BYND | 0.275% | 3.3% | 501 |
| SI@2019-11-07 | SI | 0.262% | 3.1% | 314 |
| BTAI@2018-03-08 | BTAI | 0.262% | 3.1% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00535 | 81.7% | -0.4374% | -2.6% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00553 | 66.5% | -0.3677% | -2.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00138 | 259.7% | -0.3590% | -2.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00406 | 82.0% | -0.3330% | -2.0% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00498 | -61.5% | 0.3063% | 1.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00499 | 56.0% | -0.2795% | -1.7% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.00549 | -49.9% | 0.2740% | 1.6% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00534 | -50.6% | 0.2705% | 1.6% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00537 | 50.3% | -0.2701% | -1.6% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00510 | 52.2% | -0.2665% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.22 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **5,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
