# r2_pr46_lottery_x_cgo__lotloss_g21

Minus Lot among CGO (21 sessions earlier) below the median.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / -144% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.23% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: -0.04.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.41 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.41 |
| residual Sharpe after momentum and reversal | 0.57 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.57 |
| rank IC x 100 | 0.25 | 0.94 |
| IC t-stat | 1.56 | 3.21 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.66 |
| Sharpe, gross, best-net half-life | 0.34 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.57** | -0.24 | 0.06 | 0.37 |
| unsmoothed (h0) | 0.10 | 0.09 | -0.11 | 0.25 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.21 | -0.17 | -0.04 | -0.06 | 0.07 | -0.55 | -0.14 | 0.15 | -0.22 | 0.20 | 0.08 | 0.10 | 0.05 | -0.05 | 0.49 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.10 | -2.51% | 2.49% | 19.8% |
| 2 | -0.53 | 0.21 | -1.17% | 1.39% | 11.0% |
| 5 | -0.29 | 0.29 | -0.63% | 1.01% | 8.0% |
| 10 | -0.16 | 0.31 | -0.34% | 0.76% | 6.0% |
| 20 | -0.11 | 0.27 | -0.24% | 0.57% | 4.6% |
| 40 | -0.07 | 0.25 | -0.15% | 0.45% | 3.6% |
| 60 | 0.03 | 0.34 | 0.06% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.29 | 0.20 | 0.31 | 0.34 | 0.41 | 0.40 | 0.40 | 0.37 | 0.35 | 0.32 | 0.32 | 0.28 | 0.31 | 0.25 | 0.24 | 0.28 | 0.21 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.14 | 0.45 | 0.18 | -0.54 | -1.66 | 0.45 | 0.18 |
| 2023 | 0.36 | 0.18 | -0.18 | 0.92 | -0.40 | 0.18 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: -144%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.14% against 0.72%).
- Against the market: long side 0.94% a year (Sharpe 0.35), short side -0.23% (Sharpe -0.13; positive = its names lagged the market); long share 133%. Raw: long 1.85%, short -1.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.16% | -0.15 | 0.36 |
| mid | -3% | -0.02% | -0.02 | 0.32 |
| high | 125% | 0.90% | 0.82 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.255% | -35.5% | 501 |
| NVCR@2015-10-02 | NVCR | -0.201% | -28.0% | 501 |
| CUTR@2004-03-31 | CUTR | -0.178% | -24.7% | 461 |
| MGNX@2013-10-10 | MGNX | -0.134% | -18.7% | 104 |
| MAXR@2017-10-10 |  | -0.133% | -18.4% | 355 |
| RDFN@2017-07-28 | RDFN | -0.131% | -18.2% | 420 |
| KOD@2018-10-04 | KOD | -0.122% | -17.0% | 40 |
| VRX@2004-01-02 | BHC | 0.120% | 16.6% | 478 |
| DISH@2004-01-02 | DISH | 0.113% | 15.7% | 461 |
| NVAX@2004-01-02 | NVAX | -0.111% | -15.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00167 | 268.1% | -0.4482% | -31.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00199 | 124.8% | -0.2479% | -17.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00156 | 118.4% | -0.1842% | -12.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00193 | 93.9% | 0.1810% | 12.7% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00180 | -80.4% | -0.1447% | -10.1% | yes |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | 0.00354 | -37.5% | -0.1327% | -9.3% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | 0.00227 | 57.7% | 0.1312% | 9.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00147 | -70.5% | 0.1037% | 7.3% |  |
| 2022-02-25 | EVBG@2016-09-16 | EVBG | 0.00306 | -33.9% | -0.1036% | -7.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00109 | 87.5% | 0.0951% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 43% of the gross P&L (10% of the absolute contributions); top 10 names: -320%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.99% against 0.23%).
- Against the market: long side 1.52% a year (Sharpe 0.45), short side -1.29% (Sharpe -0.48; positive = its names lagged the market); long share 647%. Raw: long 2.44%, short -2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -362% | -0.82% | -0.72 | 0.37 |
| mid | 250% | 0.57% | 0.46 | 0.32 |
| high | 212% | 0.48% | 0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.322% | -141.5% | 397 |
| VTYX@2021-10-21 | VTYX | -0.164% | -72.0% | 51 |
| DISH@2004-01-02 | DISH | 0.153% | 67.2% | 461 |
| TGTX@2013-05-30 | TGTX | -0.142% | -62.5% | 257 |
| NVAX@2004-01-02 | NVAX | -0.135% | -59.6% | 459 |
| EBS@2006-11-15 | EBS | 0.134% | 59.0% | 419 |
| MARA@2014-07-28 | MARA | -0.131% | -57.7% | 423 |
| PRVB@2018-07-24 | PRVB | -0.118% | -52.0% | 24 |
| NVCR@2015-10-02 | NVCR | -0.116% | -51.0% | 501 |
| SPAQ@2018-10-02 | FSR | 0.115% | 50.6% | 452 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00164 | 268.1% | -0.4403% | -97.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00099 | 259.7% | -0.2575% | -57.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00277 | -80.6% | -0.2230% | -49.4% | yes |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00188 | 92.9% | -0.1746% | -38.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00163 | 93.9% | 0.1532% | 33.9% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00263 | 57.7% | 0.1518% | 33.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00110 | 124.8% | -0.1372% | -30.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00170 | 79.2% | -0.1350% | -29.9% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00262 | 51.4% | 0.1344% | 29.8% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00193 | 68.4% | -0.1322% | -29.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.30 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **2,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
