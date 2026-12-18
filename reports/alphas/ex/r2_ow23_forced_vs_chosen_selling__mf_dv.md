# r2_ow23_forced_vs_chosen_selling__mf_dv

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, trades over 63 sessions of dollar volume.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 21% / -17% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.45 |
| residual Sharpe after momentum and reversal | 0.47 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.43 |
| rank IC x 100 | 0.09 | 0.02 |
| IC t-stat | 1.17 | 0.26 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.46 |
| Sharpe, gross, best-net half-life | 0.49 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.02 |
| best-net half-life | 20 | 10 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.47** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.47 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.09 | -0.05 | 0.06 | 0.01 | -0.02 | -0.01 | -0.09 | 0.03 | 0.08 | 0.06 | 0.10 | 0.08 | -0.07 | 0.04 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.50 | -0.30% | 0.86% | 6.9% |
| 2 | -0.07 | 0.48 | -0.11% | 0.63% | 5.0% |
| 5 | -0.02 | 0.48 | -0.03% | 0.54% | 4.3% |
| 10 | 0.02 | 0.50 | 0.03% | 0.48% | 3.8% |
| 20 | 0.02 | 0.49 | 0.03% | 0.42% | 3.3% |
| 40 | -0.02 | 0.43 | -0.02% | 0.35% | 2.8% |
| 60 | -0.02 | 0.41 | -0.03% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.07 | 0.07 | 0.06 | 0.11 | 0.11 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.14 | 0.16 | 0.17 | 0.20 | 0.19 | 0.19 | 0.18 | 0.19 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.06 | -0.71 | 0.06 | -0.71 | 0.09 | -0.43 |
| 2013 | 0.20 | 1.20 | 0.34 | 1.20 | 0.34 | 1.38 | 0.86 |
| 2014 | 0.02 | 0.63 | -0.39 | 0.63 | -0.39 | 1.02 | 0.38 |
| 2015 | -0.40 | -1.00 | -1.80 | -1.00 | -1.80 | -0.23 | -0.80 |
| 2016 | 0.54 | 0.80 | -0.02 | 0.80 | -0.02 | -0.46 | -1.02 |
| 2017 | 0.31 | 1.09 | 0.39 | 1.09 | 0.39 | 1.49 | 0.98 |
| 2018 | 0.05 | 0.87 | 0.16 | 0.87 | 0.16 | 0.12 | -0.35 |
| 2019 | -0.06 | 1.56 | 0.93 | 1.56 | 0.93 | 1.33 | 0.89 |
| 2020 | 0.39 | -1.33 | -1.87 | -1.33 | -1.87 | -0.68 | -1.08 |
| 2021 | -0.29 | 1.46 | 0.98 | 1.46 | 0.98 | 1.09 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 123% of the gross P&L (21% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.74% against 0.82%).
- Against the market: long side 0.16% a year (Sharpe 0.13), short side 0.65% (Sharpe 0.51; positive = its names lagged the market); long share 20%. Raw: long 8.03%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.73% | 0.60 | 0.36 |
| mid | 30% | 0.24% | 0.19 | 0.34 |
| high | -18% | -0.15% | -0.18 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.076% | 9.3% | 1595 |
| AIMT@2015-08-06 |  | -0.054% | -6.6% | 945 |
| QTWO@2014-03-20 | QTWO | 0.054% | 6.5% | 1300 |
| NTLA@2016-05-06 | NTLA | -0.047% | -5.8% | 1048 |
| QLYS@2012-09-28 | QLYS | -0.045% | -5.5% | 1762 |
| DXCM@2005-04-14 | DXCM | 0.043% | 5.3% | 2517 |
| AM@2014-11-05 | AM | -0.042% | -5.1% | 589 |
| HUGO@2004-01-02 | TRQ | -0.041% | -5.1% | 417 |
| RDYN@2006-06-28 | CSII | -0.041% | -5.1% | 1616 |
| ABX@2004-01-02 | GOLD | -0.041% | -5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00386 | 193.5% | 0.7474% | 9.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00339 | 171.6% | -0.5810% | -7.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00394 | 83.4% | -0.3285% | -4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00226 | 145.0% | 0.3270% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 230.9% | 0.3154% | 3.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00360 | -72.0% | 0.2588% | 3.2% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00355 | 71.6% | 0.2544% | 3.1% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00397 | -61.8% | 0.2453% | 3.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00340 | 65.2% | -0.2218% | -2.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00332 | 65.0% | -0.2157% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.07 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **26,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
