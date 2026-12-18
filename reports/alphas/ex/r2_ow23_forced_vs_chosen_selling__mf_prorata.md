# r2_ow23_forced_vs_chosen_selling__mf_prorata

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, forced filers sold out of at most 25% of positions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 22% / -45% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.46 |
| residual Sharpe after momentum and reversal | 0.45 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.51 |
| rank IC x 100 | -0.11 | -0.00 |
| IC t-stat | -1.14 | -0.04 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.46 |
| Sharpe, gross, best-net half-life | 0.32 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.45** | -0.05 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.45 | -0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.15 | -0.04 | 0.05 | -0.12 | -0.11 | 0.16 | -0.19 | 0.04 | 0.19 | 0.10 | 0.10 | 0.13 | -0.16 | 0.11 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.40 | -0.38% | 0.86% | 6.9% |
| 2 | -0.16 | 0.33 | -0.28% | 0.63% | 5.0% |
| 5 | -0.16 | 0.29 | -0.28% | 0.54% | 4.3% |
| 10 | -0.16 | 0.26 | -0.28% | 0.48% | 3.8% |
| 20 | -0.15 | 0.25 | -0.26% | 0.42% | 3.4% |
| 40 | -0.12 | 0.26 | -0.19% | 0.36% | 2.9% |
| 60 | -0.05 | 0.32 | -0.07% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.14 | -0.15 | -0.15 | -0.11 | -0.13 | -0.11 | -0.10 | -0.09 | -0.11 | -0.08 | -0.07 | -0.06 | -0.08 | -0.05 | -0.06 | -0.03 | -0.07 | -0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.21 | -0.48 | 0.21 | -0.48 | 0.46 | 0.01 |
| 2013 | 0.07 | 2.50 | 1.68 | 2.50 | 1.68 | 1.51 | 1.06 |
| 2014 | 0.14 | 0.75 | -0.14 | 0.75 | -0.14 | 0.45 | -0.02 |
| 2015 | -0.50 | -0.24 | -0.98 | -0.24 | -0.98 | 0.76 | 0.32 |
| 2016 | -0.02 | 0.70 | -0.01 | 0.70 | -0.01 | -0.11 | -0.54 |
| 2017 | 0.24 | 1.35 | 0.75 | 1.35 | 0.75 | 1.15 | 0.72 |
| 2018 | -0.14 | -0.12 | -0.74 | -0.12 | -0.74 | -0.86 | -1.23 |
| 2019 | -0.13 | -0.23 | -0.82 | -0.23 | -0.82 | -0.90 | -1.23 |
| 2020 | 0.29 | -1.01 | -1.55 | -1.01 | -1.55 | 0.02 | -0.29 |
| 2021 | -0.86 | 1.04 | 0.62 | 1.04 | 0.62 | 1.18 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 51% of the gross P&L (22% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.75% against 0.73%).
- Against the market: long side -0.25% a year (Sharpe -0.21), short side 0.97% (Sharpe 0.62; positive = its names lagged the market); long share -35%. Raw: long 7.61%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.82% | 0.68 | 0.33 |
| mid | -6% | -0.04% | -0.03 | 0.36 |
| high | -7% | -0.05% | -0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.066% | -9.0% | 945 |
| HOME@2016-08-04 |  | -0.061% | -8.4% | 670 |
| PRTY@2015-04-16 | PRTY | 0.058% | 7.9% | 776 |
| CCXI@2012-02-08 | CCXI | -0.058% | -7.9% | 483 |
| NTLA@2016-05-06 | NTLA | -0.056% | -7.7% | 1048 |
| CTB@2004-01-02 |  | 0.052% | 7.1% | 2390 |
| TTD@2016-09-21 | TTD | -0.051% | -7.0% | 1070 |
| TWP@2004-01-02 | TREX | -0.051% | -7.0% | 2517 |
| TWOU@2014-03-28 | TWOU | -0.048% | -6.5% | 1595 |
| AM@2014-11-05 | AM | -0.047% | -6.5% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00427 | 171.6% | -0.7323% | -10.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00360 | 96.0% | -0.3457% | -4.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00402 | 83.4% | -0.3356% | -4.6% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00442 | -67.2% | 0.2972% | 4.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00428 | 68.1% | -0.2914% | -4.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00388 | -72.0% | 0.2796% | 3.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00444 | -61.8% | 0.2745% | 3.8% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00366 | 71.6% | 0.2617% | 3.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00380 | -68.8% | -0.2612% | -3.6% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00374 | 65.0% | -0.2431% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.06 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **26,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
