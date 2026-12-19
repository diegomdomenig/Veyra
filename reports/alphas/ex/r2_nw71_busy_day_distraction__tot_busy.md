# r2_nw71_busy_day_distraction__tot_busy

Post-hoc: z[k] on events with B_tot >= 0.8 only (variant b as a dummy).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.33 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 25% / 17% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 12.9% |
| cost-model cost a year | 11.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 1.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.58 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.04 | 0.26 |
| residual Sharpe after momentum and reversal | 0.47 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.57 |
| rank IC x 100 | -0.05 | 0.03 |
| IC t-stat | -0.77 | 0.45 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.80 |
| Sharpe, gross, best-net half-life | 0.35 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.47** | -0.00 | -0.17 | 0.02 |
| unsmoothed (h0) | 0.04 | 0.17 | 0.02 | -0.22 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.01 | 0.07 | -0.07 | -0.01 | 0.02 | 0.15 | -0.02 | 0.01 | 0.03 | 0.00 | 0.01 | 0.06 | -0.02 | 0.04 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.04 | -2.39% | 2.46% | 19.6% |
| 2 | -0.04 | 0.35 | -0.16% | 1.62% | 12.9% |
| 5 | -0.25 | 0.09 | -1.09% | 1.33% | 10.6% |
| 10 | -0.26 | 0.07 | -1.06% | 1.16% | 9.2% |
| 20 | -0.29 | 0.01 | -1.07% | 0.88% | 7.0% |
| 40 | -0.18 | 0.08 | -0.51% | 0.48% | 3.8% |
| 60 | -0.12 | 0.13 | -0.31% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.00 | 0.08 | 0.08 | 0.14 | 0.05 | 0.10 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 | -0.02 | -0.07 | -0.11 | -0.07 | -0.02 | 0.03 | -0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.12 | -0.59 | -0.53 | -1.09 | -0.12 | -0.59 |
| 2013 | -0.00 | 1.48 | 0.95 | 0.51 | -0.25 | 1.48 | 0.95 |
| 2014 | -0.28 | -2.71 | -3.42 | -1.82 | -2.94 | -2.71 | -3.42 |
| 2015 | -0.13 | -1.10 | -1.41 | -1.06 | -1.41 | -1.10 | -1.41 |
| 2016 | -0.03 | 0.47 | 0.14 | 1.03 | 0.53 | 0.47 | 0.14 |
| 2017 | 0.01 | 0.89 | 0.46 | 0.97 | 0.39 | 0.89 | 0.46 |
| 2018 | 0.13 | 0.87 | 0.43 | -0.41 | -1.00 | 0.87 | 0.43 |
| 2019 | -0.17 | 0.27 | -0.14 | -0.26 | -0.89 | 0.27 | -0.14 |
| 2020 | 0.13 | 0.71 | 0.44 | 0.19 | -0.16 | 0.71 | 0.44 |
| 2021 | -0.26 | 1.61 | 1.22 | 0.71 | 0.20 | 1.61 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: 119% of the gross P&L (25% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.42% against 1.57%).
- Against the market: long side -0.30% a year (Sharpe -0.08), short side 1.89% (Sharpe 0.51; positive = its names lagged the market); long share -19%. Raw: long 3.16%, short -1.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 191% | 3.01% | 1.08 | 0.11 |
| mid | 15% | 0.24% | 0.07 | 0.15 |
| high | -106% | -1.67% | -0.70 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.446% | -28.3% | 149 |
| PTCT@2013-06-20 | PTCT | 0.280% | 17.8% | 195 |
| VRX@2004-01-02 | BHC | 0.228% | 14.5% | 383 |
| FLR@2004-01-02 | FLR | -0.196% | -12.5% | 409 |
| EXPE@2005-08-09 | EXPE | 0.193% | 12.2% | 90 |
| ARO@2004-01-02 | ARO | 0.187% | 11.9% | 13 |
| CCXI@2012-02-08 | CCXI | 0.184% | 11.7% | 15 |
| DRNA@2014-01-30 | DRNA | 0.181% | 11.5% | 63 |
| CLVS@2011-11-16 | CLVS | -0.169% | -10.7% | 156 |
| FSLR@2006-11-17 | FSLR | -0.167% | -10.6% | 219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-26 | AVII@2004-01-02 | SRPT | -0.10832 | -26.3% | 2.8476% | 18.1% |  |
| 2020-03-24 | LTD@2004-01-02 | LB | -0.04337 | 39.0% | -1.6933% | -10.8% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.04243 | 39.2% | -1.6613% | -10.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02582 | -61.9% | 1.5996% | 10.2% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | -0.07911 | 19.5% | -1.5410% | -9.8% |  |
| 2012-04-27 | EXPE@2005-08-09 | EXPE | 0.05993 | 23.5% | 1.4104% | 9.0% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | -0.03306 | -42.1% | 1.3932% | 8.9% |  |
| 2019-09-06 | CARB@2011-08-11 | CARB | 0.07769 | 16.6% | 1.2918% | 8.2% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02758 | 45.5% | 1.2559% | 8.0% |  |
| 2015-08-05 | ENPH@2012-03-30 | ENPH | 0.04988 | 23.8% | 1.1850% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -259% of the gross P&L (19% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.34% against 0.17%).
- Against the market: long side -1.57% a year (Sharpe -0.43), short side 1.76% (Sharpe 0.42; positive = its names lagged the market); long share -825%. Raw: long 2.68%, short -2.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2001% | 3.45% | 1.16 | 0.10 |
| mid | -139% | -0.24% | -0.07 | 0.12 |
| high | -1762% | -3.04% | -1.12 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.396% | 229.6% | 45 |
| PBYI@2012-10-19 | PBYI | -0.379% | -219.5% | 50 |
| ZFGN@2014-06-19 | ZFGN | -0.337% | -195.6% | 20 |
| PTCT@2013-06-20 | PTCT | 0.273% | 158.5% | 87 |
| OCUL@2014-07-25 | OCUL | 0.261% | 151.6% | 19 |
| CCXI@2012-02-08 | CCXI | 0.254% | 147.6% | 11 |
| VVUS@2004-01-02 | VVUS | -0.250% | -145.3% | 63 |
| PTIE@2004-01-02 | SAVA | -0.235% | -136.4% | 20 |
| DRNA@2014-01-30 | DRNA | 0.218% | 126.4% | 37 |
| CARA@2014-01-31 | CARA | -0.214% | -124.2% | 52 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | LTD@2004-01-02 | LB | -0.09794 | 39.0% | -3.8236% | -222.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06400 | -50.7% | -3.2454% | -188.5% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | -0.10965 | -26.3% | 2.8823% | 167.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03964 | -61.9% | 2.4559% | 142.6% |  |
| 2020-03-24 | JWN@2004-01-02 | JWN | 0.10957 | 18.9% | 2.0707% | 120.2% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.05254 | 39.2% | -2.0572% | -119.5% |  |
| 2020-03-19 | BKU@2011-01-28 | BKU | -0.11235 | 18.1% | -2.0321% | -118.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02567 | 77.5% | -1.9901% | -115.6% |  |
| 2020-03-13 | COTY@2013-06-13 | COTY | -0.07482 | 23.3% | -1.7458% | -101.4% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.06572 | 25.8% | 1.6965% | 98.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.01 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **81,965**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
