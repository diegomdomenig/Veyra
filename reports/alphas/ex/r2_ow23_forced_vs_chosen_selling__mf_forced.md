# r2_ow23_forced_vs_chosen_selling__mf_forced

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, forced leg alone.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.52 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.50 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 22% / 16% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.35 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.47 | 0.26 |
| residual Sharpe after momentum and reversal | 0.52 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.30 |
| rank IC x 100 | 0.31 | 0.17 |
| IC t-stat | 2.28 | 1.59 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.88 |
| Sharpe, gross, best-net half-life | 0.54 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.54 | **0.52** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.47 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.13 | 0.03 | 0.00 | 0.03 | -0.01 | -0.02 | -0.00 | 0.06 | -0.01 | 0.03 | 0.08 | 0.03 | 0.02 | 0.03 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.47 | -0.12% | 0.76% | 6.1% |
| 2 | 0.07 | 0.51 | 0.13% | 0.59% | 4.7% |
| 5 | 0.13 | 0.54 | 0.24% | 0.51% | 4.0% |
| 10 | 0.14 | 0.54 | 0.25% | 0.45% | 3.6% |
| 20 | 0.12 | 0.52 | 0.20% | 0.40% | 3.2% |
| 40 | 0.04 | 0.43 | 0.07% | 0.35% | 2.7% |
| 60 | -0.01 | 0.38 | -0.01% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.25 | 0.23 | 0.31 | 0.30 | 0.30 | 0.28 | 0.27 | 0.30 | 0.33 | 0.37 | 0.36 | 0.35 | 0.35 | 0.32 | 0.34 | 0.36 | 0.40 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.45 | 0.05 | 0.06 | -0.47 | 0.45 | 0.05 |
| 2013 | 0.35 | -0.02 | -0.46 | 0.12 | -0.51 | -0.02 | -0.46 |
| 2014 | 0.53 | 1.08 | 0.50 | 0.95 | 0.20 | 1.08 | 0.50 |
| 2015 | -0.16 | 0.81 | 0.40 | 0.67 | 0.10 | 0.81 | 0.40 |
| 2016 | 0.68 | 0.65 | 0.18 | 0.89 | 0.27 | 0.65 | 0.18 |
| 2017 | 0.29 | 1.45 | 1.02 | 1.36 | 0.82 | 1.45 | 1.02 |
| 2018 | 0.25 | 0.10 | -0.28 | 0.69 | 0.16 | 0.10 | -0.28 |
| 2019 | -0.09 | 1.70 | 1.36 | 1.23 | 0.83 | 1.70 | 1.36 |
| 2020 | 0.85 | -1.47 | -1.83 | -2.14 | -2.63 | -1.47 | -1.83 |
| 2021 | 0.19 | 1.26 | 0.90 | 1.36 | 0.91 | 1.26 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.54

- Top 1% of name-days: 280% of the gross P&L (22% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.84% against 0.96%).
- Against the market: long side 0.47% a year (Sharpe 0.23), short side 0.48% (Sharpe 0.46; positive = its names lagged the market); long share 50%. Raw: long 8.34%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.25% | 0.18 | 0.34 |
| mid | 72% | 0.69% | 0.53 | 0.34 |
| high | 2% | 0.02% | 0.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.108% | 11.3% | 1595 |
| CLVS@2011-11-16 | CLVS | -0.077% | -8.1% | 1913 |
| HUGO@2004-01-02 | TRQ | -0.064% | -6.7% | 417 |
| ATRO@2004-01-02 | ATRO | 0.064% | 6.7% | 1890 |
| CTB@2004-01-02 |  | 0.063% | 6.6% | 2390 |
| ENTA@2013-03-21 | ENTA | 0.060% | 6.2% | 1953 |
| KPPC@2007-05-29 |  | 0.053% | 5.5% | 1742 |
| SN@2011-12-14 | SN | -0.053% | -5.5% | 1116 |
| AM@2014-11-05 | AM | -0.052% | -5.5% | 589 |
| MTRX@2004-01-02 | MTRX | 0.051% | 5.3% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00658 | 193.5% | 1.2729% | 13.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00189 | 230.9% | 0.4355% | 4.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00643 | 59.8% | 0.3843% | 4.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00411 | 92.5% | 0.3803% | 4.0% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00484 | 71.6% | 0.3466% | 3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00216 | 145.0% | 0.3138% | 3.3% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00571 | 53.6% | 0.3060% | 3.2% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00383 | -68.8% | -0.2636% | -2.8% |  |
| 2020-02-06 | UIS@2004-01-02 | UIS | 0.00545 | 45.9% | 0.2504% | 2.6% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | 0.00551 | -44.4% | -0.2447% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 324% of the gross P&L (24% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.76% against 0.90%).
- Against the market: long side 0.50% a year (Sharpe 0.22), short side 0.40% (Sharpe 0.36; positive = its names lagged the market); long share 55%. Raw: long 8.36%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.13% | 0.09 | 0.34 |
| mid | 80% | 0.72% | 0.52 | 0.34 |
| high | 5% | 0.05% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.131% | -14.6% | 1913 |
| ITCI@2014-01-31 | ITCI | 0.130% | 14.5% | 1595 |
| AM@2014-11-05 | AM | -0.083% | -9.3% | 589 |
| LXU@2004-01-02 | LXU | 0.072% | 8.0% | 1592 |
| LJPC@2004-01-02 | LJPC | 0.067% | 7.4% | 652 |
| HUGO@2004-01-02 | TRQ | -0.065% | -7.3% | 417 |
| ENTA@2013-03-21 | ENTA | 0.062% | 6.9% | 1953 |
| DDS@2004-01-02 | DDS | 0.060% | 6.7% | 2517 |
| RTRX@2014-01-10 | TVTX | 0.056% | 6.3% | 1660 |
| CTB@2004-01-02 |  | 0.056% | 6.2% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00703 | 193.5% | 1.3594% | 15.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00955 | 92.5% | 0.8836% | 9.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00415 | 145.0% | 0.6023% | 6.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00191 | 230.9% | 0.4421% | 4.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00495 | 71.6% | 0.3541% | 3.9% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00645 | 53.6% | 0.3459% | 3.9% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00488 | -69.6% | -0.3395% | -3.8% |  |
| 2014-06-16 | COV@2007-07-02 | COV | 0.01462 | 20.5% | 0.2990% | 3.3% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00488 | 59.9% | 0.2920% | 3.3% |  |
| 2012-02-22 | FIRE@2007-03-09 | FIRE | 0.01086 | 26.1% | 0.2837% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.33 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **25,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
