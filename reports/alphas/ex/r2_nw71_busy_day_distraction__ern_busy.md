# r2_nw71_busy_day_distraction__ern_busy

Post-hoc: z[k] on earnings events with B >= 0.8 only.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 16% / 17% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.82 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | -0.02 |
| residual Sharpe after momentum and reversal | 0.60 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.81 |
| rank IC x 100 | 0.27 | 0.30 |
| IC t-stat | 2.73 | 2.90 |
| P&L t-stat, gross, unsmoothed | 0.38 | -0.07 |
| Sharpe, gross, best-net half-life | 0.70 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.70 | **0.60** | 0.35 | 0.02 | 0.56 |
| unsmoothed (h0) | 0.13 | 0.19 | 0.09 | -0.09 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.12 | 0.02 | -0.02 | -0.06 | 0.70 | -0.06 | 0.31 | 0.18 | -0.31 | -0.30 | -0.17 | -0.23 | 0.23 | 0.56 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.13 | -2.53% | 2.69% | 21.3% |
| 2 | -0.74 | 0.23 | -1.42% | 1.74% | 13.8% |
| 5 | -0.87 | 0.01 | -1.63% | 1.50% | 11.9% |
| 10 | -0.63 | 0.21 | -1.22% | 1.43% | 11.4% |
| 20 | 0.02 | 0.52 | 0.03% | 0.74% | 5.9% |
| 40 | 0.32 | 0.65 | 0.66% | 0.42% | 3.3% |
| 60 | 0.39 | 0.70 | 0.82% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.22 | 0.30 | 0.27 | 0.30 | 0.33 | 0.39 | 0.37 | 0.37 | 0.35 | 0.19 | 0.12 | 0.08 | 0.12 | 0.09 | 0.09 | 0.06 | 0.08 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.50 | 1.16 | 0.80 | -0.46 | -2.32 | 1.16 | 0.80 |
| 2013 | -0.13 | 1.82 | 1.41 | -0.53 | -2.22 | 1.82 | 1.41 |
| 2014 | 0.42 | 1.59 | 1.18 | 0.92 | -0.91 | 1.59 | 1.18 |
| 2015 | 0.52 | 1.21 | 0.88 | 1.27 | -0.03 | 1.21 | 0.88 |
| 2016 | 0.17 | 0.14 | -0.19 | -0.53 | -1.97 | 0.14 | -0.19 |
| 2017 | 0.51 | 1.17 | 0.86 | 0.77 | -0.81 | 1.17 | 0.86 |
| 2018 | 0.14 | 0.65 | 0.34 | -0.67 | -1.94 | 0.65 | 0.34 |
| 2019 | 0.89 | -0.27 | -0.55 | 1.23 | -0.56 | -0.27 | -0.55 |
| 2020 | 0.45 | -0.46 | -0.70 | -0.41 | -1.25 | -0.46 | -0.70 |
| 2021 | 0.27 | 1.53 | 1.25 | 0.32 | -0.84 | 1.53 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.70

- Top 1% of name-days: -65% of the gross P&L (16% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.40% against 1.46%).
- Against the market: long side 1.36% a year (Sharpe 0.87), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 93%. Raw: long 9.22%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.74% | 0.67 | 0.35 |
| mid | 23% | 0.34% | 0.31 | 0.35 |
| high | 26% | 0.38% | 0.38 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.096% | 6.6% | 962 |
| HZNP@2011-07-28 | HZNP | 0.060% | 4.1% | 1863 |
| PINS@2019-04-18 | PINS | -0.054% | -3.7% | 417 |
| TRUE@2014-05-16 | TRUE | 0.051% | 3.5% | 1086 |
| NVAX@2004-01-02 | NVAX | 0.050% | 3.4% | 744 |
| SODA@2010-11-03 |  | 0.050% | 3.4% | 1761 |
| FLGT@2016-09-29 | FLGT | -0.049% | -3.4% | 418 |
| LOPE@2008-11-20 | LOPE | 0.047% | 3.2% | 2517 |
| REAL@2019-06-28 | REAL | -0.047% | -3.2% | 286 |
| RDYN@2006-06-28 | CSII | 0.046% | 3.2% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00624 | -48.6% | 0.3030% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00204 | 146.0% | 0.2973% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00284 | 87.7% | -0.2488% | -1.7% |  |
| 2020-07-31 | PINS@2019-04-18 | PINS | -0.00525 | 36.1% | -0.1896% | -1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00155 | 119.6% | -0.1850% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00105 | 172.2% | -0.1813% | -1.2% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | 0.00409 | 44.3% | 0.1809% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00149 | 120.1% | -0.1792% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 130.4% | 0.1786% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00096 | 170.8% | 0.1633% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -171% of the gross P&L (19% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.32% against 0.26%).
- Against the market: long side 0.31% a year (Sharpe 0.18), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 119%. Raw: long 2.96%, short -2.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -248% | -0.65% | -0.54 | 0.14 |
| mid | 155% | 0.41% | 0.31 | 0.14 |
| high | 193% | 0.51% | 0.43 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | -0.133% | -50.4% | 260 |
| PVAC@2016-12-28 | PVAC | -0.123% | -46.6% | 40 |
| ADS@2004-01-02 | ADS | 0.116% | 44.0% | 281 |
| TBRG@2018-07-17 | RPAY | -0.097% | -36.9% | 50 |
| SCSS@2004-01-02 | SNBR | 0.095% | 35.9% | 250 |
| HNI@2004-01-02 | HNI | -0.088% | -33.4% | 308 |
| FL@2004-01-02 | FL | -0.088% | -33.2% | 65 |
| PRAA@2004-01-02 | PRAA | -0.081% | -30.9% | 320 |
| GKOS@2015-06-25 | GKOS | 0.078% | 29.6% | 160 |
| RP@2010-08-12 | RP | -0.078% | -29.4% | 280 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | SGMO@2004-01-02 | SGMO | 0.04396 | -24.3% | -1.0676% | -40.5% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02119 | 37.3% | -0.7910% | -30.0% |  |
| 2020-03-16 | IRTC@2016-10-20 | IRTC | 0.03235 | -21.0% | -0.6803% | -25.8% |  |
| 2020-03-16 | GKOS@2015-06-25 | GKOS | -0.03857 | -17.1% | 0.6611% | 25.1% |  |
| 2020-04-27 | SCSS@2004-01-02 | SNBR | 0.04331 | 13.0% | 0.5646% | 21.4% |  |
| 2020-03-16 | VMW@2007-08-14 | VMW | -0.05052 | -11.1% | 0.5591% | 21.2% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | -0.02264 | -24.6% | 0.5568% | 21.1% |  |
| 2020-03-16 | TTD@2016-09-21 | TTD | 0.02749 | -19.8% | -0.5431% | -20.6% |  |
| 2021-10-21 | KALU@2006-07-07 | KALU | -0.05129 | -10.5% | 0.5377% | 20.4% |  |
| 2020-03-16 | RP@2010-08-12 | RP | 0.04142 | -12.7% | -0.5253% | -19.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.45 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **81,867**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
