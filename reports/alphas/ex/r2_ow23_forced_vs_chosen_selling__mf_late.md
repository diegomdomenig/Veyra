# r2_ow23_forced_vs_chosen_selling__mf_late

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, from the 6th session after disclosure (copycat test).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.55 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.48 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 20% / -11% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.47 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.25 |
| residual Sharpe after momentum and reversal | 0.55 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.49 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.36 | 0.85 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.81 |
| Sharpe, gross, best-net half-life | 0.51 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.13 |
| best-net half-life | 20 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.51 | **0.55** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.23 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.13 | -0.03 | 0.05 | -0.04 | -0.02 | 0.06 | -0.11 | 0.06 | 0.08 | 0.04 | 0.07 | 0.07 | -0.08 | 0.04 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.24 | -1.03% | 1.24% | 9.8% |
| 2 | -0.24 | 0.34 | -0.44% | 0.82% | 6.5% |
| 5 | -0.05 | 0.44 | -0.10% | 0.63% | 5.0% |
| 10 | 0.05 | 0.51 | 0.09% | 0.52% | 4.2% |
| 20 | 0.09 | 0.51 | 0.14% | 0.44% | 3.5% |
| 40 | 0.05 | 0.45 | 0.07% | 0.38% | 3.0% |
| 60 | 0.05 | 0.45 | 0.08% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.03 | 0.03 | 0.06 | 0.05 | 0.06 | 0.08 | 0.09 | 0.09 | 0.05 | 0.12 | 0.12 | 0.12 | 0.12 | 0.07 | 0.08 | 0.10 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.11 | -0.39 | -0.94 | -1.91 | 0.11 | -0.39 |
| 2013 | 0.17 | 1.32 | 0.84 | 1.17 | 0.24 | 1.32 | 0.84 |
| 2014 | 0.22 | 1.06 | 0.49 | 0.81 | -0.33 | 1.06 | 0.49 |
| 2015 | -0.58 | 0.66 | 0.18 | -0.09 | -1.03 | 0.66 | 0.18 |
| 2016 | 0.27 | -0.74 | -1.21 | 0.18 | -0.75 | -0.74 | -1.21 |
| 2017 | 0.39 | 1.73 | 1.25 | 0.79 | -0.08 | 1.73 | 1.25 |
| 2018 | 0.19 | -0.58 | -1.02 | 0.34 | -0.50 | -0.58 | -1.02 |
| 2019 | 0.06 | 0.89 | 0.48 | 0.94 | 0.19 | 0.89 | 0.48 |
| 2020 | 0.45 | -0.27 | -0.67 | -1.63 | -2.30 | -0.27 | -0.67 |
| 2021 | -0.64 | 1.16 | 0.88 | 1.25 | 0.70 | 1.16 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.51

- Top 1% of name-days: 53% of the gross P&L (20% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.75% against 0.84%).
- Against the market: long side 0.30% a year (Sharpe 0.25), short side 0.53% (Sharpe 0.38; positive = its names lagged the market); long share 36%. Raw: long 8.17%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.75% | 0.63 | 0.33 |
| mid | -8% | -0.07% | -0.05 | 0.36 |
| high | 18% | 0.15% | 0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | 0.056% | 6.7% | 442 |
| REXX@2007-07-25 | REXX | 0.055% | 6.6% | 839 |
| TWP@2004-01-02 | TREX | -0.053% | -6.3% | 2517 |
| MANH@2004-01-02 | MANH | -0.051% | -6.1% | 2517 |
| ABX@2004-01-02 | GOLD | -0.050% | -5.9% | 2517 |
| SUM@2015-03-12 | SUM | -0.049% | -5.9% | 1471 |
| AAVL@2014-07-31 | ADVM | -0.048% | -5.8% | 650 |
| CCXI@2012-02-08 | CCXI | -0.047% | -5.7% | 483 |
| CTB@2004-01-02 |  | 0.047% | 5.7% | 2390 |
| MGNX@2013-10-10 | MGNX | 0.046% | 5.5% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00300 | 193.5% | 0.5803% | 7.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 230.9% | 0.3368% | 4.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00342 | 95.9% | -0.3279% | -3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00287 | 96.0% | -0.2750% | -3.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00256 | 103.9% | -0.2658% | -3.2% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00370 | -68.8% | -0.2548% | -3.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00357 | 68.1% | -0.2428% | -2.9% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00350 | -61.8% | 0.2163% | 2.6% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00312 | -67.2% | 0.2096% | 2.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00316 | 65.0% | -0.2051% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 120% of the gross P&L (22% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.36% against 0.45%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.45% (Sharpe 0.31; positive = its names lagged the market); long share -1%. Raw: long 7.86%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 0.61% | 0.46 | 0.33 |
| mid | -30% | -0.14% | -0.09 | 0.36 |
| high | -4% | -0.02% | -0.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.078% | 17.2% | 1595 |
| AIMT@2015-08-06 |  | -0.068% | -15.1% | 945 |
| HOME@2016-08-04 |  | -0.059% | -13.1% | 670 |
| CCXI@2012-02-08 | CCXI | -0.058% | -12.7% | 483 |
| NTLA@2016-05-06 | NTLA | -0.056% | -12.3% | 1048 |
| QLYS@2012-09-28 | QLYS | -0.055% | -12.2% | 1762 |
| AM@2014-11-05 | AM | -0.054% | -12.0% | 589 |
| MGNX@2013-10-10 | MGNX | 0.052% | 11.6% | 1742 |
| ABX@2004-01-02 | GOLD | -0.050% | -11.1% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.050% | 11.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00380 | 193.5% | 0.7360% | 16.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00404 | 171.6% | -0.6927% | -15.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00330 | 145.0% | 0.4783% | 10.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00197 | 230.9% | 0.4558% | 10.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00357 | 96.0% | -0.3424% | -7.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00396 | 83.4% | -0.3305% | -7.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00316 | 95.9% | -0.3032% | -6.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00408 | 68.1% | -0.2774% | -6.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00297 | 92.5% | 0.2747% | 6.1% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00433 | -61.8% | 0.2676% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.01 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **26,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
