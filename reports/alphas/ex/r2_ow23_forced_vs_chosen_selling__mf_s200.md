# r2_ow23_forced_vs_chosen_selling__mf_s200

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers with 10-200 positions (closer to a single fund).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.47 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 24% / -25% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.44 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.37 | 0.41 |
| residual Sharpe after momentum and reversal | 0.48 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.50 |
| rank IC x 100 | 0.02 | 0.05 |
| IC t-stat | 0.13 | 0.56 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.36 |
| Sharpe, gross, best-net half-life | 0.40 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.08 |
| best-net half-life | 10 | 20 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.41 | **0.48** | -0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.37 | 0.44 | -0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.12 | -0.02 | 0.02 | -0.01 | -0.11 | 0.03 | -0.11 | 0.03 | 0.08 | 0.11 | 0.13 | 0.10 | -0.07 | 0.05 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.37 | -0.40% | 0.89% | 7.1% |
| 2 | -0.04 | 0.41 | -0.08% | 0.65% | 5.2% |
| 5 | 0.00 | 0.41 | 0.00% | 0.56% | 4.4% |
| 10 | 0.00 | 0.40 | 0.01% | 0.49% | 3.9% |
| 20 | -0.01 | 0.37 | -0.02% | 0.43% | 3.4% |
| 40 | -0.10 | 0.27 | -0.16% | 0.37% | 2.9% |
| 60 | -0.13 | 0.23 | -0.22% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.00 | 0.01 | 0.06 | 0.02 | 0.06 | 0.05 | 0.03 | -0.01 | -0.01 | 0.02 | 0.02 | 0.03 | 0.02 | 0.03 | 0.03 | 0.02 | 0.00 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.14 | -0.66 | -0.11 | -0.79 | -0.13 | -0.62 |
| 2013 | 0.27 | 0.19 | -0.35 | 0.17 | -0.57 | 0.32 | -0.19 |
| 2014 | -0.35 | 0.33 | -0.27 | 0.49 | -0.32 | 0.17 | -0.40 |
| 2015 | -0.45 | -0.34 | -0.84 | -0.61 | -1.28 | -0.40 | -0.88 |
| 2016 | 0.60 | 0.05 | -0.44 | 0.44 | -0.21 | -0.20 | -0.67 |
| 2017 | -0.02 | 2.05 | 1.64 | 2.16 | 1.59 | 2.04 | 1.64 |
| 2018 | -0.16 | -0.85 | -1.23 | -0.79 | -1.32 | -0.85 | -1.21 |
| 2019 | 0.07 | 1.22 | 0.88 | 1.14 | 0.66 | 1.22 | 0.89 |
| 2020 | 0.90 | -0.36 | -0.75 | -0.51 | -1.01 | -0.15 | -0.53 |
| 2021 | -0.77 | 1.49 | 1.19 | 1.15 | 0.74 | 1.42 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.41

- Top 1% of name-days: 48% of the gross P&L (24% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.86% against 0.81%).
- Against the market: long side 0.06% a year (Sharpe 0.04), short side 0.72% (Sharpe 0.46; positive = its names lagged the market); long share 8%. Raw: long 7.94%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.45% | 0.35 | 0.32 |
| mid | 19% | 0.15% | 0.11 | 0.35 |
| high | 26% | 0.21% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.100% | 12.4% | 1595 |
| SAGE@2014-07-18 | SAGE | -0.069% | -8.5% | 1638 |
| NTLA@2016-05-06 | NTLA | -0.068% | -8.4% | 1048 |
| REXX@2007-07-25 | REXX | 0.065% | 8.0% | 839 |
| AIMT@2015-08-06 |  | -0.063% | -7.7% | 945 |
| OSG@2004-01-02 | OSG | 0.061% | 7.5% | 210 |
| PACB@2010-10-27 | PACB | -0.060% | -7.4% | 881 |
| CLVS@2011-11-16 | CLVS | -0.058% | -7.1% | 1913 |
| RDYN@2006-06-28 | CSII | -0.054% | -6.6% | 1616 |
| CONN@2004-01-02 | CONN | -0.053% | -6.5% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00505 | 193.5% | 0.9770% | 12.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00370 | 171.6% | -0.6348% | -7.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00555 | 87.7% | -0.4868% | -6.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00476 | 83.4% | -0.3974% | -4.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00389 | 92.5% | 0.3602% | 4.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00482 | 70.0% | -0.3379% | -4.2% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00483 | -68.8% | -0.3322% | -4.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00477 | 68.1% | -0.3246% | -4.0% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00485 | -61.8% | 0.3001% | 3.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | -0.00468 | -62.2% | 0.2911% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -3% of the gross P&L (25% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.80% against 0.74%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side 0.68% (Sharpe 0.42; positive = its names lagged the market); long share 6%. Raw: long 7.91%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.37% | 0.28 | 0.32 |
| mid | 18% | 0.13% | 0.09 | 0.35 |
| high | 32% | 0.24% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.110% | 14.8% | 1595 |
| CLVS@2011-11-16 | CLVS | -0.089% | -12.0% | 1913 |
| AIMT@2015-08-06 |  | -0.080% | -10.8% | 945 |
| PACB@2010-10-27 | PACB | -0.079% | -10.6% | 881 |
| NTLA@2016-05-06 | NTLA | -0.072% | -9.7% | 1048 |
| AM@2014-11-05 | AM | -0.066% | -9.0% | 589 |
| LXU@2004-01-02 | LXU | 0.062% | 8.4% | 1592 |
| REXX@2007-07-25 | REXX | 0.061% | 8.3% | 839 |
| OSG@2004-01-02 | OSG | 0.060% | 8.1% | 210 |
| GTT@2013-06-17 | GTT | 0.055% | 7.5% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00501 | 193.5% | 0.9695% | 13.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00495 | 171.6% | -0.8501% | -11.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00504 | 83.4% | -0.4203% | -5.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00450 | 87.7% | -0.3949% | -5.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00416 | 92.5% | 0.3846% | 5.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00486 | 70.0% | -0.3402% | -4.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00469 | -68.8% | -0.3225% | -4.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00466 | 68.1% | -0.3173% | -4.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00430 | -69.6% | -0.2995% | -4.1% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00479 | -61.8% | 0.2961% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **26,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
