# r2_pa1_etf_resid_s__exj

PA1 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 14% / -12% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 1.40% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.04 |
| residual Sharpe after momentum and reversal | 0.73 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.26 |
| rank IC x 100 | -0.21 | -0.27 |
| IC t-stat | -0.88 | -0.98 |
| P&L t-stat, gross, unsmoothed | 0.25 | 0.06 |
| Sharpe, gross, best-net half-life | 0.60 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.73** | -0.19 | 0.19 | 0.23 |
| unsmoothed (h0) | 0.18 | 0.10 | 0.06 | 0.40 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.34 | 0.04 | 0.03 | 0.01 | 0.36 | -0.35 | -0.18 | 0.18 | -0.38 | -0.03 | -0.10 | -0.14 | -0.14 | 0.16 | 0.32 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.18 | -3.69% | 3.88% | 30.8% |
| 2 | -1.10 | -0.18 | -2.55% | 1.88% | 14.9% |
| 5 | -1.05 | -0.33 | -2.34% | 1.36% | 10.8% |
| 10 | -0.87 | -0.25 | -1.93% | 1.13% | 8.9% |
| 20 | -0.51 | 0.01 | -1.21% | 0.98% | 7.8% |
| 40 | -0.10 | 0.34 | -0.26% | 0.88% | 7.0% |
| 60 | 0.20 | 0.60 | 0.55% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.25 | -0.27 | -0.21 | -0.13 | -0.10 | -0.23 | -0.15 | -0.09 | -0.04 | -0.08 | -0.15 | -0.14 | -0.20 | -0.20 | -0.19 | -0.25 | -0.24 | -0.13 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.55 | 0.18 | -0.18 | -0.48 | -1.91 | 0.18 | -0.18 |
| 2023 | 0.12 | 1.17 | 0.72 | 1.27 | -1.02 | 1.17 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 94% of the gross P&L (14% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.37% against 1.63%).
- Against the market: long side 0.22% a year (Sharpe 0.12), short side 1.40% (Sharpe 1.04; positive = its names lagged the market); long share 14%. Raw: long 1.07%, short 0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.40% | -0.31 | 0.35 |
| mid | 66% | 1.08% | 0.84 | 0.33 |
| high | 58% | 0.95% | 0.71 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.302% | 18.5% | 187 |
| PRVB@2018-07-24 |  | 0.287% | 17.5% | 81 |
| IMGN@2004-01-02 | IMGN | 0.196% | 12.0% | 210 |
| RETA@2016-05-26 |  | -0.178% | -10.9% | 439 |
| NINE@2018-01-19 | NINE | -0.177% | -10.9% | 81 |
| SNTA@2007-02-06 | MDGL | -0.144% | -8.8% | 501 |
| HYFM@2020-12-10 | HYFM | -0.131% | -8.0% | 125 |
| EVA@2015-04-29 | EVA | -0.120% | -7.4% | 378 |
| AEHR@2004-01-02 | AEHR | -0.117% | -7.1% | 501 |
| SHC@2020-11-20 | SHC | -0.113% | -6.9% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00391 | 165.7% | 0.6478% | 19.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00237 | 259.7% | 0.6147% | 18.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00116 | 268.1% | -0.3105% | -9.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00213 | 135.8% | 0.2892% | 8.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00127 | 198.9% | -0.2532% | -7.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00214 | 99.7% | -0.2132% | -6.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00265 | -56.7% | -0.1502% | -4.6% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | 0.00271 | -54.4% | -0.1477% | -4.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00147 | -83.1% | -0.1219% | -3.8% | yes |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00175 | 66.5% | 0.1165% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 267% of the gross P&L (10% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.15% against 0.43%).
- Against the market: long side -0.05% a year (Sharpe -0.04), short side 0.47% (Sharpe 0.37; positive = its names lagged the market); long share -12%. Raw: long 0.81%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.09% | 0.08 | 0.33 |
| mid | 236% | 1.02% | 0.90 | 0.33 |
| high | -156% | -0.68% | -0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.130% | -30.1% | 429 |
| SNTA@2007-02-06 | MDGL | 0.120% | 27.8% | 468 |
| UPST@2020-12-16 | UPST | 0.117% | 27.0% | 449 |
| CVNA@2017-04-28 | CVNA | -0.106% | -24.6% | 442 |
| ENTA@2013-03-21 | ENTA | -0.088% | -20.4% | 484 |
| FVRR@2019-06-13 | FVRR | 0.085% | 19.7% | 476 |
| RXDX@2021-03-12 | RXDX | 0.080% | 18.6% | 130 |
| RUN@2015-08-05 | RUN | 0.079% | 18.2% | 490 |
| BTAI@2018-03-08 | BTAI | -0.076% | -17.6% | 389 |
| FHC@2007-07-09 | VERU | 0.076% | 17.5% | 176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00102 | 268.1% | 0.2734% | 31.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00108 | 165.7% | 0.1788% | 20.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00048 | 259.7% | 0.1255% | 14.6% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00144 | 81.8% | -0.1175% | -13.7% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | 0.00116 | 82.0% | 0.0950% | 11.0% |  |
| 2023-05-01 | NNOX@2020-08-21 | NNOX | -0.00113 | 68.4% | -0.0772% | -9.0% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00124 | 58.8% | 0.0732% | 8.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00079 | 87.5% | -0.0687% | -8.0% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | 0.00109 | -60.4% | -0.0659% | -7.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00096 | 67.7% | 0.0653% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.32 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
