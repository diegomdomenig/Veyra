# r2_ow23_forced_vs_chosen_selling__mf_snap

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, SNAP clock.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 22% / -10% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.46 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.43 |
| residual Sharpe after momentum and reversal | 0.48 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.45 |
| rank IC x 100 | 0.01 | 0.04 |
| IC t-stat | 0.10 | 0.63 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.35 |
| Sharpe, gross, best-net half-life | 0.48 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.09 |
| best-net half-life | 10 | 2 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.48 | **0.48** | 0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.41 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.13 | -0.02 | 0.06 | -0.03 | -0.01 | 0.03 | -0.10 | 0.07 | 0.07 | 0.05 | 0.08 | 0.07 | -0.07 | 0.04 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.42 | -0.05% | 0.57% | 4.5% |
| 2 | 0.05 | 0.47 | 0.08% | 0.53% | 4.2% |
| 5 | 0.06 | 0.48 | 0.10% | 0.50% | 4.0% |
| 10 | 0.06 | 0.48 | 0.10% | 0.46% | 3.7% |
| 20 | 0.04 | 0.44 | 0.06% | 0.42% | 3.3% |
| 40 | -0.02 | 0.37 | -0.03% | 0.36% | 2.9% |
| 60 | -0.02 | 0.36 | -0.03% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.03 | 0.05 | 0.05 | 0.04 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.05 | 0.04 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.00 | -0.49 | -0.03 | -0.58 | 0.15 | -0.33 |
| 2013 | 0.18 | 0.64 | 0.13 | 0.66 | 0.12 | 0.92 | 0.43 |
| 2014 | 0.13 | 0.90 | 0.31 | 0.89 | 0.25 | 0.93 | 0.37 |
| 2015 | -0.58 | -0.03 | -0.50 | -0.18 | -0.69 | -0.01 | -0.47 |
| 2016 | 0.13 | -0.21 | -0.69 | -0.33 | -0.84 | -0.43 | -0.90 |
| 2017 | 0.48 | 1.55 | 1.10 | 1.24 | 0.78 | 1.62 | 1.17 |
| 2018 | -0.05 | -0.18 | -0.62 | 0.07 | -0.39 | -0.38 | -0.80 |
| 2019 | 0.09 | 1.11 | 0.70 | 1.17 | 0.73 | 1.07 | 0.65 |
| 2020 | 0.36 | -0.51 | -0.87 | -0.87 | -1.24 | -0.34 | -0.71 |
| 2021 | -0.59 | 1.46 | 1.17 | 1.58 | 1.26 | 1.27 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.48

- Top 1% of name-days: 64% of the gross P&L (22% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.74% against 0.85%).
- Against the market: long side 0.24% a year (Sharpe 0.18), short side 0.60% (Sharpe 0.42; positive = its names lagged the market); long share 29%. Raw: long 8.11%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 0.81% | 0.61 | 0.33 |
| mid | 1% | 0.00% | 0.00 | 0.36 |
| high | 4% | 0.03% | 0.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.069% | 8.1% | 1595 |
| TWP@2004-01-02 | TREX | -0.058% | -6.9% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.057% | -6.8% | 483 |
| GPAC@2015-10-29 | PRPL | 0.054% | 6.3% | 442 |
| CWEI@2004-01-02 |  | 0.053% | 6.2% | 1340 |
| RDYN@2006-06-28 | CSII | -0.051% | -6.0% | 1616 |
| QLYS@2012-09-28 | QLYS | -0.050% | -5.9% | 1762 |
| REXX@2007-07-25 | REXX | 0.049% | 5.8% | 839 |
| SUM@2015-03-12 | SUM | -0.049% | -5.7% | 1471 |
| NTLA@2016-05-06 | NTLA | -0.047% | -5.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00378 | 193.5% | 0.7308% | 8.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00248 | 171.6% | -0.4249% | -5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00183 | 230.9% | 0.4220% | 5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00279 | 145.0% | 0.4039% | 4.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00367 | 96.0% | -0.3522% | -4.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00366 | 83.4% | -0.3052% | -3.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00292 | 95.9% | -0.2804% | -3.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00394 | 68.1% | -0.2684% | -3.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00358 | -72.0% | 0.2574% | 3.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00276 | 92.5% | 0.2552% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 59% of the gross P&L (22% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.67% against 0.76%).
- Against the market: long side 0.22% a year (Sharpe 0.16), short side 0.53% (Sharpe 0.37; positive = its names lagged the market); long share 29%. Raw: long 8.08%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.68% | 0.50 | 0.33 |
| mid | 4% | 0.03% | 0.02 | 0.36 |
| high | 7% | 0.06% | 0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.080% | 10.5% | 1595 |
| AIMT@2015-08-06 |  | -0.066% | -8.7% | 945 |
| HOME@2016-08-04 |  | -0.061% | -8.0% | 670 |
| TWP@2004-01-02 | TREX | -0.060% | -7.8% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.057% | -7.4% | 483 |
| QLYS@2012-09-28 | QLYS | -0.054% | -7.1% | 1762 |
| RDYN@2006-06-28 | CSII | -0.054% | -7.0% | 1616 |
| CATM@2007-12-11 |  | 0.050% | 6.6% | 2390 |
| NTLA@2016-05-06 | NTLA | -0.050% | -6.5% | 1048 |
| ABX@2004-01-02 | GOLD | -0.050% | -6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00384 | 193.5% | 0.7435% | 9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00404 | 171.6% | -0.6927% | -9.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00330 | 145.0% | 0.4783% | 6.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00183 | 230.9% | 0.4216% | 5.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00368 | 96.0% | -0.3535% | -4.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00396 | 83.4% | -0.3305% | -4.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00289 | 95.9% | -0.2777% | -3.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00290 | 92.5% | 0.2683% | 3.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00391 | 68.1% | -0.2661% | -3.5% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00359 | 71.6% | 0.2567% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.04 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **26,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
