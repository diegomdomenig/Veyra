# r2_ps11_voltime_rev__1530_z5_hi

-Z_5 at 15:30 only after heavy volume (av_5 > 0.5: the volume clock is shorter) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.23 / -0.60 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.59 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 24% / -6% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.35 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.00 | -0.17 |
| residual Sharpe after momentum and reversal | 0.23 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.44 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.48 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.01 | -0.49 |
| Sharpe, gross, best-net half-life | 0.36 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.20 |
| best-net half-life | 20 | 10 |
| style R² | 0.41 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.51 | **0.23** | -0.18 | 0.44 | 0.36 |
| unsmoothed (h0) | 0.00 | -0.60 | 0.01 | 1.05 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | -0.08 | -0.04 | 0.03 | 0.15 | -0.39 | -0.38 | -0.06 | -0.30 | 0.16 | 0.25 | 0.18 | 0.20 | -0.07 | 0.41 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 0.00 | -10.69% | 10.45% | 83.0% |
| 2 | -0.77 | 0.29 | -3.74% | 4.91% | 39.0% |
| 5 | -0.36 | 0.47 | -1.34% | 2.87% | 22.8% |
| 10 | -0.16 | 0.51 | -0.50% | 1.79% | 14.2% |
| 20 | -0.16 | 0.36 | -0.42% | 1.14% | 9.0% |
| 40 | -0.31 | 0.08 | -0.83% | 0.81% | 6.4% |
| 60 | -0.39 | -0.04 | -1.08% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.04 | 0.01 | -0.04 | 0.01 | 0.03 | -0.02 | -0.00 | 0.06 | 0.03 | 0.02 | 0.01 | 0.05 | -0.05 | 0.02 | 0.04 | 0.15 | 0.10 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.73 | 0.88 | 0.17 | -2.55 | 1.61 | 1.01 |
| 2013 | -0.01 | -1.71 | -2.80 | -2.33 | -5.15 | -1.37 | -2.14 |
| 2014 | 0.18 | -0.26 | -1.16 | -0.65 | -3.06 | -0.49 | -1.14 |
| 2015 | -0.08 | -1.30 | -2.08 | -1.01 | -3.17 | -1.26 | -1.80 |
| 2016 | -0.11 | 0.50 | -0.30 | 0.66 | -1.34 | 0.57 | -0.04 |
| 2017 | -0.18 | 1.11 | 0.21 | -1.33 | -3.80 | 0.76 | 0.11 |
| 2018 | 0.60 | 0.55 | -0.28 | 3.40 | 1.14 | -0.31 | -0.91 |
| 2019 | -0.07 | 0.28 | -0.53 | -0.69 | -2.74 | 0.79 | 0.18 |
| 2020 | -0.08 | 1.29 | 0.89 | 0.20 | -0.74 | 1.19 | 0.85 |
| 2021 | 0.01 | 1.29 | 0.81 | 0.31 | -0.77 | 0.86 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.51

- Top 1% of name-days: 130% of the gross P&L (24% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.71% against 1.54%).
- Against the market: long side 0.16% a year (Sharpe 0.07), short side 1.38% (Sharpe 0.48; positive = its names lagged the market); long share 10%. Raw: long 8.02%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.26% | 0.19 | 0.34 |
| mid | 21% | 0.33% | 0.20 | 0.36 |
| high | 62% | 0.95% | 0.64 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.132% | -8.5% | 838 |
| OSTK@2004-01-02 | OSTK | -0.101% | -6.5% | 2179 |
| ITCI@2014-01-31 | ITCI | -0.090% | -5.8% | 1592 |
| INHX@2004-06-04 |  | 0.087% | 5.6% | 38 |
| AVII@2004-01-02 | SRPT | 0.080% | 5.2% | 2326 |
| EROS@2013-11-13 | EROS | -0.071% | -4.6% | 947 |
| CARA@2014-01-31 | CARA | 0.067% | 4.3% | 1299 |
| DOMO@2018-06-29 | DOMO | -0.066% | -4.3% | 585 |
| TLRY@2018-07-19 | TLRY | 0.065% | 4.2% | 576 |
| GPRO@2014-06-26 | GPRO | 0.065% | 4.2% | 1228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00612 | 140.1% | 0.8568% | 5.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00333 | 193.5% | -0.6441% | -4.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01429 | -41.2% | 0.5889% | 3.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00632 | 74.6% | 0.4717% | 3.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00475 | 95.2% | -0.4524% | -2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00333 | 134.8% | -0.4496% | -2.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00373 | 112.4% | -0.4198% | -2.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00340 | 121.7% | 0.4135% | 2.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00655 | -62.2% | -0.4074% | -2.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00462 | 87.0% | 0.4017% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: -6252% of the gross P&L (13% of the absolute contributions); top 10 names: 350%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.25% against 0.01%).
- Against the market: long side -0.70% a year (Sharpe -0.17), short side 0.71% (Sharpe 0.13; positive = its names lagged the market); long share -5190%. Raw: long 7.19%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1101% | -0.15% | -0.05 | 0.36 |
| mid | 4367% | 0.60% | 0.17 | 0.36 |
| high | -3166% | -0.43% | -0.15 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRYS@2017-09-20 | KRYS | 0.214% | 1560.8% | 83 |
| IMMU@2004-01-02 |  | 0.195% | 1420.8% | 212 |
| OSTK@2004-01-02 | OSTK | -0.186% | -1359.8% | 418 |
| ITCI@2014-01-31 | ITCI | 0.167% | 1220.5% | 246 |
| BLUE@2013-06-19 | BLUE | -0.154% | -1124.8% | 287 |
| AER@2006-11-21 | AER | -0.154% | -1123.3% | 275 |
| RETA@2016-05-26 | RETA | -0.151% | -1098.3% | 142 |
| SGMS@2004-01-02 | SGMS | -0.134% | -975.4% | 431 |
| AVII@2004-01-02 | SRPT | 0.126% | 916.0% | 463 |
| AXK@2004-01-02 | AXDX | 0.125% | 913.3% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01992 | 99.8% | 1.9882% | 1451.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00948 | 193.5% | 1.8338% | 1338.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01437 | 121.7% | 1.7478% | 1276.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01715 | 96.0% | -1.6462% | -1201.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01451 | 95.2% | -1.3814% | -1008.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01489 | -84.5% | 1.2585% | 918.9% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01106 | 112.4% | -1.2431% | -907.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01662 | 57.0% | -0.9475% | -691.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00642 | 140.1% | 0.8995% | 656.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01229 | 67.9% | -0.8342% | -609.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.03 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **8,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
