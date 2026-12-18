# r2_pm42_signed_volume_co__raw_dv_b6

__raw_dv on 6 blocks (2-7).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 14% / 25% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.22 |
| residual Sharpe after momentum and reversal | 0.31 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.35 |
| rank IC x 100 | 0.52 | 0.69 |
| IC t-stat | 3.64 | 3.80 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.67 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.31** | 0.90 | -0.01 | 0.93 |
| unsmoothed (h0) | 0.31 | 0.04 | 0.56 | -0.04 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.18 | 0.00 | -0.04 | 0.01 | 0.91 | -0.01 | 0.34 | 0.21 | -0.35 | -0.36 | -0.29 | -0.28 | 0.26 | 0.89 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.31 | -6.01% | 6.67% | 52.9% |
| 2 | -0.51 | 0.30 | -1.73% | 2.51% | 19.9% |
| 5 | -0.12 | 0.33 | -0.43% | 1.36% | 10.8% |
| 10 | 0.06 | 0.36 | 0.21% | 0.86% | 6.8% |
| 20 | 0.16 | 0.38 | 0.61% | 0.59% | 4.7% |
| 40 | 0.23 | 0.41 | 0.94% | 0.46% | 3.6% |
| 60 | 0.28 | 0.44 | 1.17% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.46 | 0.48 | 0.48 | 0.43 | 0.45 | 0.46 | 0.45 | 0.50 | 0.49 | 0.48 | 0.50 | 0.51 | 0.52 | 0.48 | 0.48 | 0.50 | 0.48 | 0.53 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.14 | -0.06 | -0.61 | -3.77 | 0.14 | -0.06 |
| 2013 | 0.47 | 0.43 | 0.19 | 0.50 | -2.77 | 0.43 | 0.19 |
| 2014 | 0.34 | -0.47 | -0.73 | 0.11 | -3.05 | -0.47 | -0.73 |
| 2015 | 1.15 | 1.08 | 0.94 | 0.93 | -1.15 | 1.08 | 0.94 |
| 2016 | 0.15 | -1.15 | -1.33 | -0.39 | -3.39 | -1.15 | -1.33 |
| 2017 | 0.64 | 1.07 | 0.89 | 0.66 | -1.92 | 1.07 | 0.89 |
| 2018 | 0.74 | 0.87 | 0.69 | 0.95 | -1.66 | 0.87 | 0.69 |
| 2019 | 0.29 | 0.01 | -0.15 | -0.01 | -2.47 | 0.01 | -0.15 |
| 2020 | 0.60 | 0.60 | 0.49 | 0.15 | -1.32 | 0.60 | 0.49 |
| 2021 | 0.77 | 1.38 | 1.22 | 0.74 | -1.47 | 1.38 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -32% of the gross P&L (14% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.62% against 1.84%).
- Against the market: long side 1.30% a year (Sharpe 0.51), short side 0.58% (Sharpe 0.31; positive = its names lagged the market); long share 69%. Raw: long 9.14%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.26% | 0.19 | 0.33 |
| mid | 56% | 1.03% | 0.57 | 0.35 |
| high | 30% | 0.55% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.074% | 4.0% | 2285 |
| AVII@2004-01-02 | SRPT | 0.073% | 4.0% | 2328 |
| INHX@2004-06-04 |  | 0.063% | 3.4% | 40 |
| NVAX@2004-01-02 | NVAX | 0.060% | 3.2% | 985 |
| AXSM@2015-11-19 | AXSM | 0.057% | 3.1% | 695 |
| PCYC@2004-01-02 |  | 0.049% | 2.7% | 857 |
| BVSN@2004-01-02 | BVSN | -0.046% | -2.5% | 231 |
| GPAC@2015-10-29 | PRPL | 0.046% | 2.5% | 442 |
| AEGR@2010-10-22 | AEGR | 0.046% | 2.5% | 817 |
| IMMU@2004-01-02 |  | 0.041% | 2.2% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00306 | 199.7% | 0.6113% | 3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00428 | 140.1% | 0.5998% | 3.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00254 | -81.2% | -0.2063% | -1.1% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00185 | 110.5% | 0.2048% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00136 | 134.8% | 0.1836% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00138 | 130.0% | -0.1799% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1774% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00168 | 103.9% | 0.1746% | 0.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00329 | 47.2% | 0.1551% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1544% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -65% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.80% against 0.91%).
- Against the market: long side 0.69% a year (Sharpe 0.40), short side 0.24% (Sharpe 0.17; positive = its names lagged the market); long share 74%. Raw: long 8.54%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.03% | 0.03 | 0.33 |
| mid | 65% | 0.59% | 0.47 | 0.34 |
| high | 31% | 0.29% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | 6.9% | 2285 |
| AVII@2004-01-02 | SRPT | 0.035% | 3.8% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.034% | -3.7% | 1951 |
| MBI@2004-01-02 | MBI | -0.032% | -3.5% | 2517 |
| INHX@2004-06-04 |  | 0.031% | 3.4% | 40 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 3.4% | 2331 |
| PCYC@2004-01-02 |  | 0.031% | 3.4% | 857 |
| AMHC@2004-01-02 | TVTY | -0.031% | -3.4% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.030% | 3.3% | 2245 |
| AMC@2013-12-18 | AMC | 0.029% | 3.2% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00172 | 199.7% | 0.3427% | 3.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00217 | 140.1% | 0.3043% | 3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00095 | 295.4% | -0.2816% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00148 | 130.0% | -0.1930% | -2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00184 | 95.2% | 0.1755% | 1.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00170 | -87.3% | -0.1481% | -1.6% | yes |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00170 | -81.2% | -0.1380% | -1.5% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00144 | 95.1% | -0.1371% | -1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00108 | 110.5% | 0.1189% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00088 | 134.8% | 0.1185% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.66 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **38,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
