# r2_fl28_rare_item_reaction_drift__level_any

FL28 rarity level with the filing effect: u - 1 summed over non-earnings 8-Ks (every filer short, a routine filing most, a rare one hardly), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.08 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.97 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 47% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 1.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.99 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.69 | 0.73 |
| residual Sharpe after momentum and reversal | 1.08 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.91 |
| rank IC x 100 | 0.13 | 0.20 |
| IC t-stat | 0.66 | 1.00 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.11 |
| Sharpe, gross, best-net half-life | 0.84 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.06 | **1.08** | -0.03 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.69 | 0.72 | -0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.28 | 0.13 | 0.27 | -0.03 | 0.05 | -0.15 | -0.09 | 0.21 | -0.16 | -0.26 | -0.47 | -0.11 | -0.36 | 0.20 | 0.37 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.69 | -1.74% | 2.32% | 18.4% |
| 2 | -0.85 | 0.83 | -1.04% | 1.80% | 14.3% |
| 5 | -0.37 | 0.99 | -0.47% | 1.50% | 11.9% |
| 10 | 0.02 | 1.06 | 0.03% | 1.20% | 9.5% |
| 20 | 0.25 | 0.98 | 0.39% | 0.90% | 7.2% |
| 40 | 0.33 | 0.84 | 0.58% | 0.66% | 5.2% |
| 60 | 0.17 | 0.59 | 0.32% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.08 | 0.03 | -0.01 | 0.05 | -0.00 | -0.05 | -0.06 | -0.10 | -0.00 | -0.08 | 0.00 | 0.04 | 0.12 | 0.12 | 0.14 | 0.19 | 0.12 | 0.12 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.34 | -0.84 | -1.80 | -1.03 | -3.08 | -0.95 | -1.41 |
| 2023 | -0.08 | 3.38 | 2.22 | 2.66 | 0.35 | 3.13 | 2.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.06

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.27% against 1.48%).
- Against the market: long side 0.33% a year (Sharpe 0.54), short side 1.09% (Sharpe 1.02; positive = its names lagged the market); long share 23%. Raw: long 1.25%, short 0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.28% | 1.51 | 0.32 |
| mid | -8% | -0.12% | -0.14 | 0.33 |
| high | 22% | 0.32% | 0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.239% | 16.2% | 314 |
| VRX@2004-01-02 | BHC | 0.177% | 12.0% | 478 |
| PSAC@2020-09-02 | FFIE | 0.152% | 10.3% | 20 |
| CUTR@2004-03-31 | CUTR | 0.143% | 9.7% | 461 |
| GBT@2015-08-12 |  | -0.142% | -9.6% | 210 |
| EGRX@2014-02-12 | EGRX | 0.133% | 9.0% | 501 |
| SNTA@2007-02-06 | MDGL | 0.121% | 8.2% | 501 |
| MAXR@2017-10-10 |  | -0.120% | -8.1% | 355 |
| AXSM@2015-11-19 | AXSM | -0.103% | -7.0% | 501 |
| TGI@2004-01-02 | TGI | 0.091% | 6.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00200 | 124.8% | -0.2496% | -8.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00065 | 259.7% | -0.1678% | -5.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00059 | 268.1% | 0.1578% | 5.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00147 | -83.1% | 0.1225% | 4.2% | yes |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00267 | -44.3% | 0.1185% | 4.0% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | -0.00276 | 41.4% | -0.1142% | -3.9% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00187 | -57.7% | 0.1077% | 3.7% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00189 | 56.0% | -0.1059% | -3.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00051 | 198.9% | 0.1020% | 3.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00175 | -57.7% | 0.1008% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -247% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.55% against 0.83%).
- Against the market: long side 0.31% a year (Sharpe 0.43), short side 0.52% (Sharpe 0.41; positive = its names lagged the market); long share 37%. Raw: long 1.21%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.60% | 0.71 | 0.32 |
| mid | 32% | 0.27% | 0.35 | 0.32 |
| high | -5% | -0.04% | -0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.143% | 17.3% | 478 |
| TALO@2018-05-10 | TALO | -0.131% | -15.8% | 501 |
| PSAC@2020-09-02 | FFIE | 0.112% | 13.6% | 20 |
| MSTR@2004-01-02 | MSTR | -0.105% | -12.7% | 501 |
| MRTX@2013-07-15 | MRTX | 0.103% | 12.5% | 501 |
| VERV@2021-06-17 | VERV | -0.098% | -11.9% | 333 |
| KCAC@2020-08-17 | QS | 0.093% | 11.2% | 501 |
| MAXR@2017-10-10 |  | -0.090% | -10.9% | 355 |
| AERI@2013-10-25 |  | -0.089% | -10.8% | 231 |
| EGRX@2014-02-12 | EGRX | 0.088% | 10.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00128 | 124.8% | -0.1596% | -9.7% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00179 | 69.4% | -0.1242% | -7.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00042 | 268.1% | 0.1132% | 6.9% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00181 | -54.4% | 0.0983% | 6.0% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | -0.00153 | 55.7% | -0.0852% | -5.2% |  |
| 2023-05-02 | CHGG@2013-11-13 | CHGG | -0.00172 | -48.4% | 0.0834% | 5.1% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00164 | 50.6% | -0.0829% | -5.0% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | -0.00198 | 41.4% | -0.0822% | -5.0% |  |
| 2023-07-27 | TPIC@2016-07-22 | TPIC | -0.00207 | -38.1% | 0.0790% | 4.8% |  |
| 2022-08-19 | AXSM@2015-11-19 | AXSM | -0.00193 | 40.3% | -0.0779% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **1,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
