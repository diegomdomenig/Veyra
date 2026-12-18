# r2_ps45_rule201_trigger_daily__1530_exp_pair

After expiry against near misses: -1 if day t-1 triggered (not again by 15:30 of t), +1 if day t-1 was a near miss (7-10% below) and day t has not triggered by 15:30.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.78** |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.69 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.93 / 1.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 36% / 7% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0364 / 7.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.28 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -1.30 |
| Sharpe, net of the cost model ($100M) | -9.05 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 54.5% |
| cost-model cost a year | 48.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.05% / 4.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.78 | 1.69 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.72 | 1.69 |
| residual Sharpe after momentum and reversal | 1.69 | 1.66 |
| Sharpe, gross, returns clipped at ±30% | 1.93 | 1.84 |
| rank IC x 100 | -0.15 | 0.04 |
| IC t-stat | -0.71 | 0.26 |
| P&L t-stat, gross, unsmoothed | 5.28 | 5.24 |
| Sharpe, gross, best-net half-life | 1.78 | 1.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.32 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.78 | **1.69** | 0.00 | 0.15 | 0.02 |
| unsmoothed (h0) | 1.72 | 1.68 | 0.02 | 0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.13 | 0.18 | -0.06 | 0.02 | 0.08 | 0.02 | -0.11 | -0.01 | -0.12 | -0.04 | -0.02 | -0.06 | -0.11 | 0.05 | 0.06 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 1.72 | -6.89% | 21.08% | 167.3% |
| 2 | 0.12 | 1.78 | 0.53% | 6.87% | 54.5% |
| 5 | 0.10 | 1.23 | 0.34% | 3.61% | 28.7% |
| 10 | -0.01 | 0.78 | -0.05% | 2.30% | 18.2% |
| 20 | -0.13 | 0.45 | -0.41% | 1.59% | 12.6% |
| 40 | -0.18 | 0.26 | -0.61% | 1.25% | 10.0% |
| 60 | -0.20 | 0.20 | -0.70% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.22 | 0.01 | -0.04 | 0.32 | 0.36 | 0.43 | 0.33 | 0.10 | 0.10 | 0.36 | 0.19 | 0.31 | 0.21 | 0.58 | 0.28 | 0.53 | -0.00 | 0.14 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.19 | -1.37 | 1.60 | -1.09 | 0.19 | -1.37 |
| 2013 | 0.09 | 2.55 | 0.98 | 1.06 | -1.48 | 2.55 | 0.98 |
| 2014 | -0.39 | 1.36 | -0.14 | 0.08 | -2.74 | 1.36 | -0.14 |
| 2015 | 0.67 | 2.52 | 0.77 | 3.45 | 0.79 | 2.52 | 0.77 |
| 2016 | -0.52 | 2.41 | 0.61 | 0.64 | -1.78 | 2.41 | 0.61 |
| 2017 | 0.12 | 2.53 | 0.65 | 3.33 | 0.48 | 2.53 | 0.65 |
| 2018 | -0.33 | 2.27 | 0.35 | 3.21 | 0.28 | 2.27 | 0.35 |
| 2019 | -0.51 | 2.26 | 0.58 | 1.31 | -0.63 | 2.26 | 0.58 |
| 2020 | -0.66 | 2.13 | 0.18 | 0.69 | -2.39 | 2.13 | 0.18 |
| 2021 | -0.06 | 0.40 | -0.90 | 2.20 | -0.07 | 0.40 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.78

- Top 1% of name-days: 102% of the gross P&L (36% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.93 (return a year 7.38% against 7.65%).
- Against the market: long side 3.05% a year (Sharpe 0.54), short side 4.60% (Sharpe 1.04; positive = its names lagged the market); long share 40%. Raw: long 10.92%, short -3.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 4.06% | 1.54 | 0.35 |
| mid | 24% | 1.82% | 0.64 | 0.36 |
| high | 23% | 1.77% | 0.86 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.216% | -2.8% | 32 |
| ZONA@2004-01-02 | RPRX | 0.213% | 2.8% | 674 |
| MWK@2019-06-12 | ATER | -0.192% | -2.5% | 153 |
| PBYI@2012-10-19 | PBYI | 0.172% | 2.2% | 1951 |
| AVII@2004-01-02 | SRPT | -0.168% | -2.2% | 2327 |
| DERM@2014-10-03 |  | 0.164% | 2.1% | 752 |
| VHC@2007-12-26 | VHC | 0.151% | 2.0% | 857 |
| AVAN@2008-04-07 | CLDX | 0.149% | 2.0% | 921 |
| RCPT@2013-05-09 |  | 0.148% | 1.9% | 337 |
| OSTK@2004-01-02 | OSTK | 0.148% | 1.9% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.03181 | 76.3% | 2.4282% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00750 | 295.4% | 2.2167% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01465 | 140.1% | -2.0526% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01262 | 130.4% | -1.6459% | -2.2% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.03636 | 36.8% | 1.3374% | 1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01346 | 95.2% | 1.2820% | 1.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01488 | 84.4% | 1.2555% | 1.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01322 | 87.0% | 1.1498% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00784 | 145.0% | -1.1367% | -1.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.01809 | -60.0% | -1.0852% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.72

- Top 1% of name-days: 123% of the gross P&L (60% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.88 (return a year 13.90% against 14.43%).
- Against the market: long side 3.39% a year (Sharpe 0.41), short side 11.05% (Sharpe 1.58; positive = its names lagged the market); long share 23%. Raw: long 11.08%, short 3.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 6.60% | 1.17 | 0.34 |
| mid | 37% | 5.35% | 1.07 | 0.35 |
| high | 17% | 2.49% | 0.56 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -1.033% | -7.2% | 2281 |
| MGNX@2013-10-10 | MGNX | -0.637% | -4.4% | 1728 |
| ZONA@2004-01-02 | RPRX | 0.521% | 3.6% | 649 |
| DERM@2014-10-03 |  | 0.451% | 3.1% | 742 |
| AMC@2013-12-18 | AMC | 0.377% | 2.6% | 1436 |
| TACX@2004-01-27 | HMNY | 0.376% | 2.6% | 80 |
| BAS@2005-12-09 | BAS | 0.341% | 2.4% | 1344 |
| CLVS@2011-11-16 | CLVS | 0.341% | 2.4% | 1880 |
| ATOS@2012-11-08 | ATOS | 0.320% | 2.2% | 21 |
| RCPT@2013-05-09 |  | 0.319% | 2.2% | 326 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.05407 | 130.4% | -7.0519% | -4.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.06771 | 73.9% | -5.0009% | -3.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.06302 | 76.3% | 4.8108% | 3.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.04963 | 84.4% | 4.1866% | 2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.03629 | 95.2% | 3.4559% | 2.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03601 | 87.0% | 3.1324% | 2.2% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.08314 | 36.8% | 3.0580% | 2.1% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | 0.10899 | 28.0% | 3.0534% | 2.1% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.04820 | -60.0% | -2.8919% | -2.0% |  |
| 2021-07-13 | ATOS@2012-11-08 | ATOS | 0.21082 | 13.4% | 2.8285% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.15 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **46,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
