# r2_pa37_small_vs_large_twin__ou

PA37 kept only where the OU fit of the 60-session cumulative residual is valid with a half-life of at most 15 sessions.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.52 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 14% / -13% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -2.55 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 14.4% |
| cost-model cost a year | 7.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.82 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.82 |
| residual Sharpe after momentum and reversal | 0.52 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.88 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.39 | 0.43 |
| P&L t-stat, gross, unsmoothed | 2.15 | 2.16 |
| Sharpe, gross, best-net half-life | 0.68 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.29 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.82 | **0.52** | -0.05 | 0.35 | 0.29 |
| unsmoothed (h0) | 0.80 | 0.26 | 0.05 | 0.58 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | 0.02 | -0.09 | 0.03 | 0.16 | -0.29 | -0.36 | -0.07 | -0.27 | 0.15 | 0.18 | 0.07 | 0.11 | -0.03 | 0.29 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.34 | 0.80 | -6.66% | 8.68% | 68.9% |
| 2 | -1.02 | 0.70 | -2.84% | 4.55% | 36.1% |
| 5 | -0.63 | 0.76 | -1.60% | 3.29% | 26.1% |
| 10 | -0.32 | 0.82 | -0.78% | 2.52% | 20.0% |
| 20 | -0.14 | 0.68 | -0.36% | 1.82% | 14.4% |
| 40 | -0.27 | 0.30 | -0.78% | 1.39% | 11.0% |
| 60 | -0.36 | 0.14 | -1.07% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | -0.02 | -0.20 | -0.17 | -0.11 | -0.05 | 0.03 | 0.10 | 0.18 | 0.17 | 0.12 | 0.08 | -0.04 | 0.04 | -0.00 | -0.10 | -0.08 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 0.97 | -0.56 | 2.79 | -2.15 | 1.29 | 0.30 |
| 2013 | 0.36 | -0.84 | -2.58 | 2.21 | -3.01 | -0.83 | -2.06 |
| 2014 | -0.52 | 0.57 | -0.67 | -0.23 | -4.39 | 0.46 | -0.48 |
| 2015 | 0.04 | 1.75 | 0.42 | 0.73 | -3.12 | 0.60 | -0.31 |
| 2016 | -0.55 | 1.12 | -0.05 | -1.40 | -5.72 | 1.25 | 0.36 |
| 2017 | 0.26 | 1.26 | -0.16 | 0.75 | -3.77 | 1.63 | 0.59 |
| 2018 | 0.38 | 0.55 | -0.87 | 1.73 | -2.36 | 0.27 | -0.73 |
| 2019 | -0.38 | 1.21 | -0.23 | -0.88 | -4.90 | 1.99 | 0.94 |
| 2020 | 0.47 | 0.72 | 0.08 | 1.67 | 0.16 | 0.07 | -0.38 |
| 2021 | -0.09 | 1.00 | 0.06 | 0.68 | -2.28 | 0.84 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.82

- Top 1% of name-days: 51% of the gross P&L (14% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.07% against 1.99%).
- Against the market: long side 0.95% a year (Sharpe 0.46), short side 1.04% (Sharpe 0.53; positive = its names lagged the market); long share 48%. Raw: long 8.83%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.59% | 0.33 | 0.64 |
| mid | 71% | 1.41% | 0.98 | 0.36 |
| high | -0% | -0.01% | -0.06 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLB@2004-01-02 | CLB | -0.082% | -4.1% | 395 |
| MXWL@2004-01-02 | MXWL | -0.061% | -3.1% | 760 |
| CLVS@2011-11-16 | CLVS | -0.057% | -2.9% | 224 |
| ATKR@2016-06-10 | ATKR | -0.053% | -2.7% | 1002 |
| CRBP@2015-04-16 | CRBP | 0.052% | 2.6% | 845 |
| SNCR@2006-06-15 | SNCR | -0.047% | -2.4% | 1345 |
| PRTA@2012-12-21 | PRTA | -0.047% | -2.3% | 1716 |
| STMP@2004-01-02 | STMP | 0.046% | 2.3% | 985 |
| GTHX@2017-05-17 | GTHX | -0.044% | -2.2% | 745 |
| INSM@2004-01-02 | INSM | 0.044% | 2.2% | 1855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00589 | 64.0% | 0.3770% | 1.9% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00598 | 61.9% | -0.3702% | -1.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00427 | 81.1% | -0.3466% | -1.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00321 | 96.0% | -0.3077% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00162 | 168.1% | 0.2728% | 1.4% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | 0.00608 | 42.8% | 0.2600% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00132 | 193.5% | -0.2550% | -1.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00304 | -82.8% | 0.2519% | 1.3% | yes |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00336 | 74.3% | -0.2496% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00284 | 87.3% | 0.2476% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.44% against 2.27%).
- Against the market: long side 0.85% a year (Sharpe 0.38), short side 1.42% (Sharpe 0.52; positive = its names lagged the market); long share 38%. Raw: long 8.73%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.07% | 0.49 | 0.67 |
| mid | 53% | 1.19% | 0.87 | 0.33 |
| high | 0% | 0.00% | 0.10 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | 0.069% | 3.1% | 1925 |
| GTHX@2017-05-17 | GTHX | -0.069% | -3.0% | 437 |
| CENX@2004-01-02 | CENX | 0.062% | 2.7% | 1009 |
| ARVN@2018-09-27 | ARVN | -0.061% | -2.7% | 297 |
| HYH@2014-11-03 | AVNS | 0.060% | 2.7% | 1119 |
| SSRI@2004-01-02 | SSRM | -0.060% | -2.6% | 1354 |
| ESPR@2013-06-26 | ESPR | -0.060% | -2.6% | 716 |
| FTK@2005-07-27 | FTK | -0.058% | -2.5% | 806 |
| CNCE@2014-02-13 | CNCE | 0.057% | 2.5% | 485 |
| GHQ@2008-03-20 | IRDM | 0.055% | 2.4% | 1920 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00507 | 95.1% | -0.4821% | -2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00255 | 145.0% | 0.3701% | 1.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00443 | 81.1% | -0.3590% | -1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00284 | 121.7% | 0.3453% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00189 | 170.8% | 0.3221% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00264 | 120.1% | -0.3169% | -1.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00356 | 84.4% | 0.3006% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 230.9% | 0.2996% | 1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00325 | -87.3% | -0.2835% | -1.3% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00319 | 87.7% | -0.2799% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.15 | nan |

## Trials

Trials in this window, every evaluation counted: **80,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
