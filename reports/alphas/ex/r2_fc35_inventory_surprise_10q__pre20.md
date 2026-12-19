# r2_fc35_inventory_surprise_10q__pre20

-SUR(d), d = 365 x inventory / cogs_ttm (else inventory / revenue_ttm), the seasonal surprise standardised by its previous 8 values, public by the 10-Q of the latest 10-Q; SIC 20-39 or 50-59 and inventory / assets > 5%; held from 20 sessions before the next expected release through the session after it (the next quarter's earnings channel); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.08 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.17 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 24% / -68% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 10.3% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.30% / -1.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.13 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.14 | -0.13 |
| residual Sharpe after momentum and reversal | 0.08 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.12 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.62 | 1.78 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.44 |
| Sharpe, gross, best-net half-life | 0.18 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.27 |
| best-net half-life | 5 | 20 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.18 | **0.08** | 0.07 | 0.08 | 0.02 |
| unsmoothed (h0) | -0.14 | -0.29 | 0.10 | 0.22 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.03 | -0.05 | 0.02 | 0.02 | 0.06 | -0.12 | -0.03 | 0.08 | -0.03 | -0.04 | 0.03 | -0.05 | 0.10 | 0.05 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.14 | -4.23% | 3.26% | 25.9% |
| 2 | -0.32 | 0.15 | -1.50% | 1.95% | 15.5% |
| 5 | -0.28 | 0.18 | -0.93% | 1.30% | 10.3% |
| 10 | -0.31 | 0.15 | -0.72% | 0.82% | 6.5% |
| 20 | -0.36 | 0.03 | -0.70% | 0.52% | 4.1% |
| 40 | -0.45 | -0.11 | -0.84% | 0.39% | 3.1% |
| 60 | -0.48 | -0.16 | -0.90% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.09 | 0.08 | 0.08 | 0.04 | 0.02 | 0.05 | 0.04 | 0.06 | 0.09 | 0.09 | 0.06 | 0.08 | 0.03 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -1.01 | -1.49 | -1.18 | -1.84 | -1.01 | -1.49 |
| 2013 | 0.02 | 0.13 | -0.53 | 0.05 | -1.07 | 0.13 | -0.53 |
| 2014 | -0.15 | -1.42 | -2.04 | -1.79 | -2.71 | -1.42 | -2.04 |
| 2015 | 0.20 | 0.31 | -0.24 | 1.31 | 0.49 | 0.31 | -0.24 |
| 2016 | 0.17 | 0.69 | 0.18 | -0.74 | -1.47 | 0.69 | 0.18 |
| 2017 | 0.02 | 0.24 | -0.26 | -0.52 | -1.21 | 0.24 | -0.26 |
| 2018 | 0.29 | 1.63 | 1.12 | 1.76 | 0.99 | 1.63 | 1.12 |
| 2019 | 0.13 | 0.68 | 0.24 | 0.15 | -0.56 | 0.68 | 0.24 |
| 2020 | -0.00 | 0.12 | -0.17 | -0.53 | -0.89 | 0.12 | -0.17 |
| 2021 | 0.01 | -0.18 | -0.67 | -0.06 | -0.81 | -0.18 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.18

- Top 1% of name-days: 0% of the gross P&L (24% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.54% against 0.61%).
- Against the market: long side 2.30% a year (Sharpe 0.72), short side -1.70% (Sharpe -0.56; positive = its names lagged the market); long share 384%. Raw: long 8.52%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.42% | 0.20 | 0.29 |
| mid | 12% | 0.07% | 0.03 | 0.29 |
| high | 18% | 0.11% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | -0.248% | -40.7% | 1176 |
| AEOS@2004-01-02 | AEO | 0.222% | 36.4% | 2149 |
| AVAV@2007-01-23 | AVAV | -0.213% | -35.1% | 1861 |
| URBN@2004-01-02 | URBN | 0.207% | 34.0% | 2163 |
| ZUMZ@2005-05-06 | ZUMZ | -0.199% | -32.8% | 1936 |
| SNX@2004-01-02 | SNX | -0.187% | -30.8% | 1913 |
| WOR@2004-01-02 | WOR | 0.166% | 27.4% | 2091 |
| RAD@2004-01-02 | RAD | -0.161% | -26.4% | 1463 |
| FIVE@2012-07-19 | FIVE | -0.154% | -25.4% | 1779 |
| TSLA@2010-06-29 | TSLA | 0.154% | 25.3% | 1957 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.01778 | 124.5% | 2.2137% | 36.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.02046 | 60.2% | -1.2323% | -20.3% |  |
| 2021-12-08 | SFIX@2017-11-17 | SFIX | -0.03999 | -23.9% | 0.9562% | 15.7% |  |
| 2013-12-18 | JBL@2004-01-02 | JBL | 0.04289 | -20.5% | -0.8808% | -14.5% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | 0.02526 | -32.5% | -0.8198% | -13.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00951 | 85.2% | 0.8096% | 13.3% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.02444 | -32.8% | -0.8023% | -13.2% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.01474 | -54.4% | 0.8017% | 13.2% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | -0.02250 | 33.5% | -0.7533% | -12.4% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01235 | -57.2% | 0.7060% | 11.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 290% of the gross P&L (21% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.89% against -0.74%).
- Against the market: long side 2.05% a year (Sharpe 0.44), short side -2.81% (Sharpe -0.62; positive = its names lagged the market); long share -271%. Raw: long 8.64%, short -9.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -104% | 0.77% | 0.22 | 0.29 |
| mid | 187% | -1.39% | -0.37 | 0.28 |
| high | 17% | -0.13% | -0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AEOS@2004-01-02 | AEO | 0.450% | -60.5% | 740 |
| LE@2014-04-07 | LE | -0.392% | 52.7% | 422 |
| SIG@2004-11-16 | SIG | -0.379% | 51.0% | 745 |
| WGO@2004-01-02 | WGO | 0.346% | -46.6% | 614 |
| AIR@2004-01-02 | AIR | -0.327% | 44.1% | 707 |
| PLCE@2004-01-02 | PLCE | -0.320% | 43.1% | 655 |
| TSLA@2010-06-29 | TSLA | 0.316% | -42.6% | 585 |
| BLI@2004-01-02 | BIG | 0.299% | -40.2% | 720 |
| AVAV@2007-01-23 | AVAV | -0.291% | 39.2% | 633 |
| THO@2004-01-02 | THO | -0.288% | 38.8% | 447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.03166 | 124.5% | 3.9412% | -53.1% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.03642 | 60.2% | -2.1931% | 29.6% |  |
| 2021-12-08 | SFIX@2017-11-17 | SFIX | -0.08376 | -23.9% | 2.0025% | -27.0% |  |
| 2015-09-09 | BKS@2004-01-02 | BKS | -0.06531 | -27.6% | 1.8030% | -24.3% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | -0.04951 | 33.5% | -1.6575% | 22.3% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.02852 | -54.4% | 1.5519% | -20.9% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.04578 | -32.8% | -1.5030% | 20.3% |  |
| 2020-03-18 | POL@2004-01-02 | POL | 0.04436 | -32.2% | -1.4302% | 19.3% |  |
| 2020-03-24 | AA@2016-11-01 | AA | -0.05033 | 28.2% | -1.4204% | 19.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.02377 | -57.2% | 1.3588% | -18.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.07 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **85,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
