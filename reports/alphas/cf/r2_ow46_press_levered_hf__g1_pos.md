# r2_ow46_press_levered_hf__g1_pos

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; all HF filers, winning holders only.

Family OW, catalogue idea OW46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 18% / 90% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.54 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.62% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | -0.31 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | -0.43 |
| residual Sharpe after momentum and reversal | 0.34 | -0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.42 |
| rank IC x 100 | 0.21 | -0.64 |
| IC t-stat | 1.02 | -2.28 |
| P&L t-stat, gross, unsmoothed | 0.42 | -0.67 |
| Sharpe, gross, best-net half-life | -0.03 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.34** | 0.05 | -0.15 | 0.05 |
| unsmoothed (h0) | 0.31 | 0.34 | 0.05 | -0.15 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.01 | 0.31 | 0.08 | -0.11 | -0.03 | 0.37 | 0.04 | -0.04 | 0.06 | -0.23 | -0.10 | -0.13 | -0.08 | 0.14 | 0.30 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.54 | 0.31 | -7.50% | 8.17% | 64.9% |
| 2 | -1.54 | -0.17 | -4.13% | 3.43% | 27.2% |
| 5 | -1.61 | -0.64 | -3.98% | 2.14% | 17.0% |
| 10 | -1.65 | -0.89 | -3.78% | 1.49% | 11.8% |
| 20 | -1.27 | -0.66 | -2.74% | 1.05% | 8.4% |
| 40 | -0.59 | -0.10 | -1.24% | 0.77% | 6.1% |
| 60 | -0.48 | -0.03 | -0.98% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.24 | 0.51 | 0.19 | 0.41 | 0.24 | 0.15 | 0.02 | 0.13 | 0.19 | 0.07 | 0.08 | 0.10 | -0.01 | 0.16 | -0.13 | 0.19 | 0.05 | 0.02 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.01 | 0.20 | -2.63 | 0.20 | -2.63 | 0.01 | -0.46 |
| 2023 | 0.41 | 0.46 | -2.47 | 0.46 | -2.47 | -0.07 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 31% of the gross P&L (18% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.09% against 0.92%).
- Against the market: long side 0.84% a year (Sharpe 0.24), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 90%. Raw: long 0.56%, short 0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.30% | -0.20 | 0.36 |
| mid | 77% | 0.71% | 0.35 | 0.34 |
| high | 55% | 0.51% | 0.36 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.883% | 96.3% | 499 |
| ITEK@2015-02-18 | RCKT | 0.254% | 27.7% | 499 |
| IMGN@2004-01-02 | IMGN | 0.224% | 24.5% | 210 |
| SILK@2019-04-04 | SILK | -0.193% | -21.1% | 499 |
| STPK@2020-10-08 | STEM | -0.192% | -21.0% | 415 |
| RETA@2016-05-26 |  | 0.190% | 20.8% | 434 |
| PACB@2010-10-27 | PACB | 0.190% | 20.7% | 456 |
| PRTA@2012-12-21 | PRTA | -0.181% | -19.7% | 499 |
| NSTG@2013-06-26 | NSTG | -0.180% | -19.6% | 374 |
| MORF@2019-06-27 | MORF | -0.170% | -18.5% | 182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00625 | 268.1% | 1.6760% | 92.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00345 | 198.9% | 0.6856% | 37.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00191 | 165.7% | 0.3169% | 17.4% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.00934 | -33.3% | -0.3111% | -17.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00225 | 135.8% | 0.3053% | 16.8% |  |
| 2022-05-16 | GFF@2004-01-02 | GFF | 0.01183 | 23.9% | 0.2833% | 15.6% |  |
| 2022-05-13 | PACB@2010-10-27 | PACB | 0.01404 | 17.0% | 0.2391% | 13.1% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | 0.00613 | -36.9% | -0.2262% | -12.4% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | 0.00491 | 45.4% | 0.2229% | 12.2% |  |
| 2022-05-11 | AVYA@2018-01-17 | AVYA | 0.00864 | -22.4% | -0.1939% | -10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.15 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **3,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
