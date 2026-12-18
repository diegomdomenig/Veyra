# r2_ow73_activist_track_record__small_poor

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, poor records only.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.44 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.41 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 55% / 18% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.19 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 3.07% |
| daily turnover | 3.6% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 2.34% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.35 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.22 | 0.15 |
| residual Sharpe after momentum and reversal | 0.44 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.34 |
| rank IC x 100 | -0.29 | 0.36 |
| IC t-stat | -1.19 | 2.92 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.50 |
| Sharpe, gross, best-net half-life | 0.42 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.31 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.42 | **0.44** | -0.00 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.22 | 0.25 | 0.00 | -0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | 0.02 | -0.01 | 0.00 | -0.02 | 0.01 | -0.00 | -0.02 | -0.02 | 0.00 | -0.02 | -0.04 | 0.00 | -0.04 | 0.01 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.22 | 1.22% | 0.60% | 4.7% |
| 2 | 0.14 | 0.22 | 1.23% | 0.53% | 4.2% |
| 5 | 0.20 | 0.27 | 1.76% | 0.49% | 3.9% |
| 10 | 0.23 | 0.31 | 2.06% | 0.47% | 3.7% |
| 20 | 0.35 | 0.42 | 3.07% | 0.45% | 3.6% |
| 40 | 0.27 | 0.35 | 2.32% | 0.45% | 3.5% |
| 60 | 0.25 | 0.33 | 1.98% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.21 | -0.21 | -0.27 | -0.33 | -0.28 | -0.34 | -0.33 | -0.35 | -0.43 | -0.46 | -0.49 | -0.48 | -0.47 | -0.48 | -0.50 | -0.48 | -0.48 | -0.49 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.39 | 0.34 | 0.17 | 0.12 | 0.39 | 0.34 |
| 2013 | -0.23 | -0.34 | -0.40 | 0.30 | 0.20 | -0.34 | -0.40 |
| 2014 | -2.00 | 0.29 | 0.21 | -0.24 | -0.34 | 0.29 | 0.21 |
| 2015 | -0.30 | 0.56 | 0.47 | 0.57 | 0.46 | 0.56 | 0.47 |
| 2016 | 0.23 | -0.04 | -0.13 | 0.09 | 0.00 | -0.04 | -0.13 |
| 2017 | -0.31 | -0.35 | -0.43 | 0.18 | 0.08 | -0.35 | -0.43 |
| 2018 | -0.26 | 0.03 | -0.07 | -0.38 | -0.50 | 0.03 | -0.07 |
| 2019 | -0.11 | 1.90 | 1.81 | 0.27 | 0.16 | 1.90 | 1.81 |
| 2020 | -0.39 | 1.04 | 0.97 | 0.61 | 0.54 | 1.04 | 0.97 |
| 2021 | 1.00 | 0.55 | 0.41 | 1.04 | 0.87 | 0.55 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.42

- Top 1% of name-days: 61% of the gross P&L (55% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 3.59% against 3.74%).
- Against the market: long side 1.28% a year (Sharpe 0.48), short side 2.34% (Sharpe 0.26; positive = its names lagged the market); long share 35%. Raw: long 7.14%, short -3.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.28% | 0.04 | 0.38 |
| mid | 75% | 2.79% | 0.51 | 0.29 |
| high | 18% | 0.68% | 0.39 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEN@2004-01-02 | TEN | 1.125% | 30.1% | 1958 |
| REZI@2018-10-29 | REZI | 0.951% | 25.4% | 103 |
| TWI@2004-01-02 | TWI | 0.875% | 23.4% | 910 |
| GMS@2016-05-26 | GMS | -0.811% | -21.7% | 1008 |
| CSU@2004-01-02 | CSU | 0.787% | 21.0% | 648 |
| FMI@2013-09-25 |  | -0.743% | -19.9% | 714 |
| GBX@2004-01-02 | GBX | -0.716% | -19.1% | 2212 |
| DGIT@2004-01-02 |  | -0.669% | -17.9% | 468 |
| ETH@2004-01-02 | ETD | -0.571% | -15.3% | 2212 |
| MX@2011-03-11 | MX | 0.460% | 12.3% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.25487 | 26.5% | -6.7505% | -18.1% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.26219 | 22.8% | -5.9751% | -16.0% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.32371 | 17.3% | -5.5936% | -15.0% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.11689 | -37.5% | 4.3818% | 11.7% |  |
| 2012-08-10 | DGIT@2004-01-02 | DGIT | -0.26044 | -16.8% | 4.3716% | 11.7% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.21537 | -19.1% | 4.1154% | 11.0% |  |
| 2014-04-24 | TWI@2004-01-02 | TWI | -0.37368 | -8.5% | 3.1891% | 8.5% |  |
| 2013-08-07 | DGIT@2004-01-02 | DGIT | -0.11697 | 26.3% | -3.0819% | -8.2% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.10880 | -28.2% | 3.0653% | 8.2% |  |
| 2016-04-26 | ETH@2004-01-02 | ETH | -0.27328 | 11.0% | -3.0149% | -8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 27% of the gross P&L (57% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.99% against 2.02%).
- Against the market: long side 2.04% a year (Sharpe 0.68), short side -0.17% (Sharpe -0.02; positive = its names lagged the market); long share 109%. Raw: long 6.75%, short -4.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.00 | 0.34 |
| mid | 64% | 1.29% | 0.23 | 0.28 |
| high | 35% | 0.71% | 0.49 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 1.028% | 50.9% | 103 |
| CSU@2004-01-02 | CSU | 0.788% | 39.1% | 608 |
| GMS@2016-05-26 | GMS | -0.766% | -38.0% | 968 |
| FMI@2013-09-25 |  | -0.755% | -37.4% | 674 |
| ELY@2004-01-02 | ELY | -0.742% | -36.8% | 2032 |
| HIIQ@2013-02-08 | BFYT | -0.627% | -31.0% | 681 |
| TWI@2004-01-02 | TWI | 0.624% | 30.9% | 810 |
| GBX@2004-01-02 | GBX | -0.584% | -28.9% | 2032 |
| MX@2011-03-11 | MX | 0.460% | 22.8% | 944 |
| SUP@2004-01-02 | SUP | 0.449% | 22.2% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.29059 | 26.5% | -7.6965% | -38.2% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.27249 | 22.8% | -6.2096% | -30.8% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.32374 | 17.3% | -5.5942% | -27.7% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.28094 | -19.1% | 5.3684% | 26.6% |  |
| 2012-08-10 | DGIT@2004-01-02 | DGIT | -0.26789 | -16.8% | 4.4967% | 22.3% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | 0.06377 | -52.0% | -3.3138% | -16.4% |  |
| 2019-08-09 | ELY@2004-01-02 | ELY | -0.44521 | 7.4% | -3.2743% | -16.2% |  |
| 2014-04-24 | TWI@2004-01-02 | TWI | -0.37919 | -8.5% | 3.2362% | 16.1% |  |
| 2018-02-22 | BLMN@2012-08-08 | BLMN | -0.40737 | 7.9% | -3.2005% | -15.9% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.11092 | -28.2% | 3.1249% | 15.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **65,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
