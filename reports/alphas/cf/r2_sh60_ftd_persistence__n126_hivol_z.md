# r2_sh60_ftd_persistence__n126_hivol_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, names with above-median volatility only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.67 / 1.63 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.78 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 26% / 18% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 38% |
| event IC (scored names only), mean / t-stat | 0.0058 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.50 |
| Sharpe, net, traded one session later | 1.42 |
| Sharpe, net of the cost model ($100M) | 1.07 |
| annual return, net of 5 bps | 7.93% |
| daily turnover | 5.6% |
| cost-model cost a year | 2.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 8.73% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 1.20 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.64 | 1.18 |
| residual Sharpe after momentum and reversal | 1.67 | 1.52 |
| Sharpe, gross, returns clipped at ±30% | 1.78 | 1.24 |
| rank IC x 100 | -0.23 | 0.23 |
| IC t-stat | -0.67 | 0.82 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.66 |
| Sharpe, gross, best-net half-life | 1.68 | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.50 | 1.13 |
| best-net half-life | 10 | 20 |
| style R² | 0.45 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.68 | **1.67** | 0.07 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.64 | 1.63 | 0.09 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.29 | -0.26 | -0.07 | -0.05 | -0.56 | 0.05 | -0.06 | -0.09 | 0.27 | -0.04 | 0.20 | 0.41 | 0.22 | -0.11 | 0.45 | 1.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.36 | 1.64 | 7.55% | 1.32% | 10.4% |
| 2 | 1.39 | 1.62 | 7.50% | 1.03% | 8.2% |
| 5 | 1.44 | 1.64 | 7.68% | 0.84% | 6.7% |
| 10 | 1.50 | 1.68 | 7.93% | 0.70% | 5.6% |
| 20 | 1.49 | 1.65 | 7.87% | 0.60% | 4.8% |
| 40 | 1.46 | 1.61 | 7.77% | 0.55% | 4.4% |
| 60 | 1.43 | 1.57 | 7.59% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.22 | -0.25 | -0.17 | -0.15 | -0.10 | -0.05 | -0.04 | -0.10 | -0.05 | -0.02 | -0.05 | -0.06 | -0.07 | -0.03 | -0.11 | -0.06 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.58 | 2.99 | 2.80 | 2.75 | 2.45 | 2.99 | 2.80 |
| 2023 | 0.12 | 0.35 | 0.18 | 0.58 | 0.31 | 0.35 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.68

- Top 1% of name-days: 29% of the gross P&L (26% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.78 (return a year 9.14% against 8.88%).
- Against the market: long side 0.12% a year (Sharpe 0.02), short side 8.73% (Sharpe 0.94; positive = its names lagged the market); long share 1%. Raw: long 1.01%, short 7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 4.17% | 1.05 | 0.37 |
| mid | 47% | 4.17% | 1.64 | 0.36 |
| high | 6% | 0.54% | 0.12 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.782% | -8.8% | 481 |
| AMC@2013-12-18 | AMC | 0.527% | 5.9% | 417 |
| BLNK@2018-02-14 | BLNK | 0.498% | 5.6% | 419 |
| PSAC@2020-09-02 | FFIE | 0.482% | 5.4% | 20 |
| MOTV@2021-02-01 | FRGE | 0.477% | 5.4% | 64 |
| NVAX@2004-01-02 | NVAX | 0.393% | 4.4% | 501 |
| LCID@2021-07-26 | LCID | 0.381% | 4.3% | 316 |
| MSTR@2004-01-02 | MSTR | -0.352% | -4.0% | 501 |
| UPST@2020-12-16 | UPST | -0.346% | -3.9% | 501 |
| VTIQ@2018-06-11 | NKLA | 0.346% | 3.9% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00339 | 198.9% | -0.6747% | -3.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00922 | 66.5% | -0.6127% | -3.5% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00852 | 50.3% | -0.4284% | -2.4% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00736 | 56.0% | -0.4122% | -2.3% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00716 | -53.6% | 0.3835% | 2.2% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00415 | 82.0% | -0.3400% | -1.9% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00634 | 52.2% | -0.3312% | -1.9% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00705 | -44.2% | 0.3118% | 1.8% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00888 | -35.0% | 0.3111% | 1.8% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.00887 | -34.8% | 0.3090% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.64

- Top 1% of name-days: -35% of the gross P&L (21% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 8.78% against 9.11%).
- Against the market: long side -0.17% a year (Sharpe -0.02), short side 9.24% (Sharpe 0.96; positive = its names lagged the market); long share -2%. Raw: long 0.73%, short 8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 5.06% | 1.27 | 0.36 |
| mid | 48% | 4.39% | 1.60 | 0.36 |
| high | -4% | -0.34% | -0.07 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.656% | -7.2% | 481 |
| BLNK@2018-02-14 | BLNK | 0.515% | 5.6% | 419 |
| PSAC@2020-09-02 | FFIE | 0.474% | 5.2% | 20 |
| MOTV@2021-02-01 | FRGE | 0.454% | 5.0% | 64 |
| AMC@2013-12-18 | AMC | 0.442% | 4.9% | 417 |
| BTAI@2018-03-08 | BTAI | 0.408% | 4.5% | 419 |
| UPST@2020-12-16 | UPST | -0.400% | -4.4% | 501 |
| RETA@2016-05-26 |  | 0.390% | 4.3% | 439 |
| NVAX@2004-01-02 | NVAX | 0.373% | 4.1% | 501 |
| EQT@2004-01-02 | EQT | -0.370% | -4.1% | 449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00737 | 81.7% | -0.6023% | -3.3% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00850 | 66.5% | -0.5653% | -3.1% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00846 | -61.5% | 0.5198% | 2.9% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.00875 | -49.9% | 0.4371% | 2.4% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00724 | 56.0% | -0.4055% | -2.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00194 | 198.9% | 0.3864% | 2.1% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | -0.00896 | -43.1% | 0.3858% | 2.1% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00739 | -50.6% | 0.3739% | 2.1% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00706 | 52.2% | -0.3684% | -2.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00141 | 259.7% | -0.3655% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.12 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **5,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
