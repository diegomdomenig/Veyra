# r2_pa37_small_vs_large_twin__both

PA37 on both tiers: tier-S stocks as PA37, tier-L stocks against a replica of other tier-L names (__ctrl_large).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.10 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 167% / 14% / -35% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 1.41% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 1.01 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 1.01 |
| residual Sharpe after momentum and reversal | 1.10 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.90 |
| rank IC x 100 | -0.33 | -0.17 |
| IC t-stat | -1.11 | -0.49 |
| P&L t-stat, gross, unsmoothed | 0.61 | 1.54 |
| Sharpe, gross, best-net half-life | 0.47 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.76 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **1.10** | -0.65 | 0.33 | 0.71 |
| unsmoothed (h0) | 0.44 | 1.00 | -0.02 | 0.67 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.52 | 0.45 | -0.02 | -0.00 | -0.02 | 0.42 | -0.72 | -0.30 | 0.03 | -0.49 | 0.10 | 0.08 | -0.10 | 0.02 | -0.00 | 0.76 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.27 | 0.44 | -6.50% | 7.49% | 59.5% |
| 2 | -0.96 | 0.44 | -3.03% | 4.17% | 33.1% |
| 5 | -0.63 | 0.33 | -2.12% | 2.98% | 23.7% |
| 10 | -0.37 | 0.32 | -1.33% | 2.24% | 17.7% |
| 20 | -0.07 | 0.42 | -0.29% | 1.68% | 13.4% |
| 40 | 0.09 | 0.45 | 0.38% | 1.30% | 10.3% |
| 60 | 0.16 | 0.47 | 0.69% | 1.14% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.17 | -0.30 | -0.19 | -0.20 | -0.18 | -0.35 | -0.31 | -0.26 | -0.13 | -0.12 | 0.09 | 0.07 | -0.05 | -0.19 | -0.23 | -0.17 | -0.11 | 0.08 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.53 | 0.22 | -0.06 | 0.02 | -2.30 | 0.22 | -0.06 |
| 2023 | -0.13 | 0.81 | 0.45 | 1.06 | -2.32 | 0.81 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 167% of the gross P&L (14% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.91% against 2.07%).
- Against the market: long side 0.61% a year (Sharpe 0.25), short side 1.41% (Sharpe 0.64; positive = its names lagged the market); long share 30%. Raw: long 1.54%, short 0.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.22% | -0.13 | 0.32 |
| mid | 88% | 1.82% | 1.04 | 0.34 |
| high | 23% | 0.48% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.259% | 12.5% | 78 |
| RXDX@2021-03-12 |  | 0.247% | 11.9% | 184 |
| HYFM@2020-12-10 | HYFM | -0.189% | -9.1% | 125 |
| EVA@2015-04-29 | EVA | -0.185% | -8.9% | 374 |
| COIN@2021-04-14 | COIN | -0.154% | -7.4% | 435 |
| RETA@2016-05-26 |  | -0.150% | -7.2% | 439 |
| FRC@2010-12-09 |  | -0.142% | -6.9% | 333 |
| PTGX@2016-08-11 | PTGX | -0.138% | -6.7% | 428 |
| SMCI@2007-03-29 | SMCI | -0.137% | -6.6% | 372 |
| PTAC@2020-01-13 | PRCH | -0.131% | -6.3% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00194 | 259.7% | 0.5026% | 12.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00275 | 165.7% | 0.4560% | 11.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00320 | 82.0% | 0.2622% | 6.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00111 | 198.9% | -0.2211% | -5.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00248 | -67.2% | -0.1666% | -4.0% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00326 | -49.9% | -0.1630% | -4.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00113 | 135.8% | 0.1540% | 3.7% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | 0.00383 | 32.0% | 0.1223% | 3.0% |  |
| 2022-03-09 | BMBL@2021-02-11 | BMBL | 0.00282 | 41.9% | 0.1183% | 2.9% |  |
| 2022-11-11 | NPA@2019-11-01 | ASTS | -0.00627 | 18.7% | -0.1172% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 171% of the gross P&L (10% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.81% against 1.24%).
- Against the market: long side 0.69% a year (Sharpe 0.47), short side 0.55% (Sharpe 0.37; positive = its names lagged the market); long share 56%. Raw: long 1.63%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.44% | -0.38 | 0.33 |
| mid | 91% | 1.13% | 0.95 | 0.33 |
| high | 45% | 0.55% | 0.45 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.149% | 12.0% | 407 |
| FRC@2010-12-09 |  | -0.120% | -9.7% | 303 |
| BBIO@2019-06-27 | BBIO | 0.093% | 7.5% | 488 |
| RXDX@2021-03-12 | RXDX | 0.088% | 7.1% | 144 |
| FVRR@2019-06-13 | FVRR | 0.085% | 6.9% | 484 |
| APPY@2007-08-28 | RIOT | -0.082% | -6.6% | 410 |
| ARCT@2017-11-16 | ARCT | -0.081% | -6.5% | 497 |
| TWST@2018-10-31 | TWST | -0.080% | -6.5% | 501 |
| PAGS@2018-01-24 | PAGS | -0.080% | -6.4% | 501 |
| MARA@2014-07-28 | MARA | -0.080% | -6.4% | 471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00110 | 198.9% | 0.2186% | 8.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00118 | 165.7% | 0.1963% | 7.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00062 | 259.7% | 0.1610% | 6.5% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00122 | 82.5% | -0.1003% | -4.1% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00153 | -61.8% | -0.0943% | -3.8% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00110 | 68.5% | 0.0754% | 3.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00088 | 82.8% | -0.0727% | -2.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00076 | 93.9% | -0.0716% | -2.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00073 | 87.5% | -0.0640% | -2.6% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.00140 | -43.3% | -0.0607% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | -0.12 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **6,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
