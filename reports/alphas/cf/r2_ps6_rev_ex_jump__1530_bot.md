# r2_ps6_rev_ex_jump__1530_bot

__1530 within the less liquid half.

Family PS, catalogue idea PS6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 272% / 16% / -37% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 8.9% |
| cost-model cost a year | 4.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 1.14% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.81 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.81 |
| residual Sharpe after momentum and reversal | 0.51 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.73 |
| rank IC x 100 | -0.01 | 0.23 |
| IC t-stat | -0.03 | 0.79 |
| P&L t-stat, gross, unsmoothed | 0.38 | 1.35 |
| Sharpe, gross, best-net half-life | 0.29 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.03 |
| best-net half-life | 60 | 40 |
| style R² | 0.51 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **0.51** | -0.42 | 0.33 | 0.46 |
| unsmoothed (h0) | 0.26 | 0.23 | 0.06 | 0.65 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.42 | 0.43 | 0.12 | 0.06 | 0.00 | 0.37 | -0.56 | -0.28 | 0.08 | -0.46 | -0.05 | -0.14 | -0.26 | -0.16 | 0.08 | 0.51 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.26 | -7.05% | 7.71% | 61.2% |
| 2 | -0.96 | 0.24 | -3.59% | 4.25% | 33.7% |
| 5 | -0.70 | 0.15 | -2.70% | 3.02% | 23.9% |
| 10 | -0.46 | 0.19 | -1.78% | 2.27% | 18.0% |
| 20 | -0.24 | 0.26 | -0.92% | 1.69% | 13.4% |
| 40 | -0.15 | 0.24 | -0.59% | 1.29% | 10.3% |
| 60 | -0.06 | 0.29 | -0.22% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.17 | -0.11 | -0.11 | -0.05 | -0.10 | -0.14 | -0.27 | -0.31 | -0.18 | -0.07 | -0.08 | 0.05 | 0.04 | -0.10 | -0.20 | -0.08 | 0.03 | 0.12 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 0.02 | -0.29 | 0.39 | -1.57 | 0.02 | -0.29 |
| 2023 | -0.12 | 0.69 | 0.26 | 0.09 | -2.84 | 0.69 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: 272% of the gross P&L (16% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.59% against 1.16%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 1.14% (Sharpe 0.51; positive = its names lagged the market); long share -1%. Raw: long 0.83%, short 0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.89% | 0.32 | 0.62 |
| mid | 19% | 0.21% | 0.11 | 0.36 |
| high | 4% | 0.05% | 0.24 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.489% | 42.3% | 186 |
| PRVB@2018-07-24 |  | 0.467% | 40.4% | 80 |
| EVA@2015-04-29 | EVA | -0.294% | -25.5% | 377 |
| NAKD@2015-12-18 | CENN | -0.236% | -20.4% | 19 |
| RETA@2016-05-26 |  | -0.229% | -19.8% | 439 |
| MOTV@2004-06-25 | FRGE | -0.224% | -19.4% | 63 |
| HYFM@2020-12-10 | HYFM | -0.205% | -17.7% | 125 |
| PTAC@2020-01-13 | PRCH | -0.196% | -16.9% | 83 |
| BDE@2010-06-11 | CLAR | 0.196% | 16.9% | 355 |
| XPDI@2021-04-08 | CORZ | -0.191% | -16.5% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00559 | 165.7% | 0.9260% | 40.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00353 | 259.7% | 0.9160% | 39.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00184 | 198.9% | -0.3657% | -15.9% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00469 | -67.2% | -0.3148% | -13.7% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | 0.00924 | 32.0% | 0.2954% | 12.9% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00535 | -54.4% | 0.2913% | 12.7% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00828 | -35.0% | 0.2900% | 12.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00391 | -56.7% | -0.2216% | -9.6% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.00612 | -34.8% | 0.2131% | 9.3% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00302 | 66.5% | 0.2005% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.31% against 0.91%).
- Against the market: long side 1.26% a year (Sharpe 0.51), short side -0.35% (Sharpe -0.15; positive = its names lagged the market); long share 138%. Raw: long 2.11%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.92% | 0.39 | 0.67 |
| mid | -1% | -0.01% | -0.01 | 0.33 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.262% | -28.6% | 291 |
| SNTA@2007-02-06 | MDGL | 0.253% | 27.7% | 244 |
| RUBI@2014-04-02 | MGNI | 0.212% | 23.2% | 481 |
| OM@2020-09-15 | OM | 0.207% | 22.7% | 439 |
| PRVB@2018-07-24 | PRVB | 0.204% | 22.3% | 65 |
| AVXL@2015-10-28 | AVXL | -0.202% | -22.1% | 501 |
| SCSS@2004-01-02 | SNBR | -0.182% | -19.9% | 501 |
| RXDX@2021-03-12 | RXDX | 0.169% | 18.5% | 46 |
| BTAI@2018-03-08 | BTAI | -0.168% | -18.3% | 419 |
| IMGN@2004-01-02 | IMGN | -0.156% | -17.1% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00159 | 259.7% | 0.4130% | 22.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00202 | 198.9% | -0.4025% | -22.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00211 | 165.7% | 0.3495% | 19.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00127 | 268.1% | 0.3416% | 18.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00237 | 135.8% | -0.3217% | -17.7% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00283 | 95.5% | 0.2701% | 14.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00208 | 87.5% | -0.1819% | -10.0% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | 0.00357 | 49.4% | 0.1760% | 9.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00187 | 93.9% | -0.1754% | -9.7% |  |
| 2022-07-08 | SRG@2015-07-06 | SRG | -0.00217 | 80.3% | -0.1741% | -9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.18 | nan |

## Trials

Trials in this window, every evaluation counted: **330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
