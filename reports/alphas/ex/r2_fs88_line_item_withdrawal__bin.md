# r2_fs88_line_item_withdrawal__bin

As the main score, every withdrawn line -1 (no weights).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -835% / 28% / -208% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.09 |
| residual Sharpe after momentum and reversal | 0.26 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.22 |
| rank IC x 100 | 0.16 | -0.10 |
| IC t-stat | 0.97 | -0.67 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.29 |
| Sharpe, gross, best-net half-life | 0.17 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.26** | 0.02 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.09 | -0.02 | 0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | -0.00 | 0.02 | -0.07 | -0.04 | 0.03 | 0.14 | 0.09 | 0.06 | -0.01 | -0.06 | -0.08 | -0.02 | 0.01 | 0.04 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.09 | -0.98% | 0.54% | 4.3% |
| 2 | -0.40 | -0.12 | -0.94% | 0.43% | 3.4% |
| 5 | -0.37 | -0.11 | -0.88% | 0.39% | 3.1% |
| 10 | -0.36 | -0.11 | -0.83% | 0.36% | 2.9% |
| 20 | -0.28 | -0.02 | -0.62% | 0.33% | 2.6% |
| 40 | -0.17 | 0.09 | -0.35% | 0.30% | 2.4% |
| 60 | -0.09 | 0.17 | -0.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.19 | 0.19 | 0.17 | 0.19 | 0.17 | 0.17 | 0.19 | 0.17 | 0.16 | 0.15 | 0.18 | 0.17 | 0.16 | 0.16 | 0.13 | 0.11 | 0.11 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | 0.13 | -0.04 | -0.02 | -0.23 | 0.13 | -0.04 |
| 2013 | 0.15 | 1.02 | 0.83 | 0.66 | 0.35 | 1.02 | 0.83 |
| 2014 | 0.65 | -1.02 | -1.28 | -1.01 | -1.41 | -1.02 | -1.28 |
| 2015 | -0.55 | 1.66 | 1.36 | 1.14 | 0.85 | 1.66 | 1.36 |
| 2016 | -0.56 | -0.95 | -1.22 | -1.24 | -1.57 | -0.95 | -1.22 |
| 2017 | 0.99 | 0.38 | 0.12 | -0.13 | -0.48 | 0.38 | 0.12 |
| 2018 | 0.50 | 0.35 | 0.01 | -0.59 | -0.93 | 0.35 | 0.01 |
| 2019 | 0.42 | -0.13 | -0.46 | 0.34 | -0.06 | -0.13 | -0.46 |
| 2020 | 0.86 | 0.01 | -0.25 | -1.10 | -1.40 | 0.01 | -0.25 |
| 2021 | -0.51 | 0.13 | -0.17 | 1.14 | 0.79 | 0.13 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -835% of the gross P&L (28% of the absolute contributions); top 10 names: -208%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.30% against 0.35%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 0.36% (Sharpe 0.17; positive = its names lagged the market); long share -1%. Raw: long 7.65%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.12% | 0.09 | 0.25 |
| mid | 81% | 0.28% | 0.20 | 0.30 |
| high | -15% | -0.05% | -0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.257% | 74.1% | 381 |
| SGMS@2004-01-02 | SGMS | -0.199% | -57.4% | 2375 |
| GOOG@2004-08-19 | GOOG | -0.174% | -50.2% | 841 |
| YHOO@2004-01-02 | AABA | -0.166% | -47.9% | 1285 |
| ITT@2004-01-02 | ITT | -0.130% | -37.3% | 2375 |
| WFR@2004-01-02 | SUNE | 0.120% | 34.6% | 671 |
| OMI@2004-01-02 | OMI | -0.117% | -33.8% | 2225 |
| CRR@2004-01-02 | CRR | -0.107% | -30.7% | 1579 |
| ICUI@2004-01-02 | ICUI | -0.104% | -29.8% | 2375 |
| SWKS@2004-01-02 | SWKS | -0.102% | -29.5% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03309 | -26.0% | 0.8602% | 24.8% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03140 | -23.1% | 0.7256% | 20.9% |  |
| 2013-07-08 | UNXLD@2010-12-10 | UNXL | -0.02981 | 16.1% | -0.4799% | -13.8% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04103 | 11.5% | -0.4717% | -13.6% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01650 | 28.3% | -0.4672% | -13.5% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03562 | -12.9% | 0.4585% | 13.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00521 | -87.3% | 0.4547% | 13.1% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00449 | 98.0% | -0.4395% | -12.7% |  |
| 2012-11-13 | AKS@2004-01-02 | AKS | -0.02453 | -17.6% | 0.4313% | 12.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00527 | 81.4% | -0.4288% | -12.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 2258% of the gross P&L (35% of the absolute contributions); top 10 names: 342%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.21% against -0.21%).
- Against the market: long side 0.27% a year (Sharpe 0.24), short side -0.46% (Sharpe -0.18; positive = its names lagged the market); long share -137%. Raw: long 7.75%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | -0.40% | -0.26 | 0.25 |
| mid | -228% | 0.47% | 0.29 | 0.29 |
| high | 131% | -0.27% | -0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.183% | -88.9% | 671 |
| MRO@2004-01-02 | MRO | -0.158% | 76.6% | 2245 |
| SGMS@2004-01-02 | SGMS | -0.144% | 70.2% | 2308 |
| INSP@2004-01-02 | BCOR | -0.122% | 59.2% | 2308 |
| UNXLD@2010-12-10 | UNXL | 0.121% | -59.0% | 381 |
| GOOG@2004-08-19 | GOOG | -0.120% | 58.3% | 774 |
| FMI@2013-09-25 |  | -0.119% | 57.9% | 862 |
| SYNA@2004-01-02 | SYNA | -0.117% | 57.0% | 2308 |
| CREE@2004-01-02 | WOLF | -0.117% | 56.8% | 2308 |
| CBT@2004-01-02 | CBT | -0.110% | 53.5% | 2308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01544 | -87.3% | 1.3483% | -65.6% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01540 | 45.6% | -0.7024% | 34.2% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01580 | 41.7% | -0.6592% | 32.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00673 | 98.0% | -0.6591% | 32.1% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.02369 | -26.0% | 0.6158% | -30.0% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.02375 | -23.1% | 0.5486% | -26.7% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01377 | 37.7% | -0.5185% | 25.2% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.01551 | 33.0% | -0.5126% | 24.9% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.02390 | 20.6% | -0.4919% | 23.9% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04113 | 11.5% | -0.4728% | 23.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.22 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **48,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
