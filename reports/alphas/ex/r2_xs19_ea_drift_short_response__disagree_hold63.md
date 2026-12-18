# r2_xs19_ea_drift_short_response__disagree_hold63

As __disagree, held flat 63 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.46 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.66 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 20% / -0% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.40 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 5.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.43 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.55 | 0.41 |
| residual Sharpe after momentum and reversal | 0.46 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.44 |
| rank IC x 100 | 0.38 | 0.43 |
| IC t-stat | 5.40 | 5.46 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.30 |
| Sharpe, gross, best-net half-life | 0.61 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.63 | **0.46** | 0.41 | 0.04 | 0.49 |
| unsmoothed (h0) | 0.55 | 0.31 | 0.43 | 0.07 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.20 | 0.06 | -0.06 | 0.08 | 0.63 | -0.05 | 0.49 | 0.05 | -0.41 | -0.40 | -0.26 | -0.30 | 0.51 | 0.65 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.55 | 0.34% | 0.99% | 7.9% |
| 2 | 0.25 | 0.59 | 0.70% | 0.72% | 5.7% |
| 5 | 0.31 | 0.62 | 0.86% | 0.60% | 4.7% |
| 10 | 0.35 | 0.63 | 0.93% | 0.51% | 4.1% |
| 20 | 0.37 | 0.63 | 0.97% | 0.43% | 3.4% |
| 40 | 0.37 | 0.61 | 0.96% | 0.36% | 2.8% |
| 60 | 0.38 | 0.61 | 0.98% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.35 | 0.37 | 0.36 | 0.35 | 0.34 | 0.32 | 0.33 | 0.30 | 0.29 | 0.28 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 | 0.26 | 0.27 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.88 | 0.53 | 1.57 | 0.95 | 0.33 | 0.04 |
| 2013 | 0.07 | -0.99 | -1.44 | -1.53 | -2.30 | -1.57 | -1.97 |
| 2014 | 0.22 | 2.44 | 1.94 | 1.50 | 0.69 | 2.43 | 1.99 |
| 2015 | 0.59 | 1.56 | 1.29 | 1.41 | 0.98 | 1.51 | 1.27 |
| 2016 | 0.21 | -1.08 | -1.34 | -1.36 | -1.78 | -1.38 | -1.61 |
| 2017 | 0.85 | 1.59 | 1.26 | 3.25 | 2.69 | 1.36 | 1.07 |
| 2018 | 0.31 | 1.25 | 0.90 | 0.98 | 0.29 | 1.93 | 1.65 |
| 2019 | 0.14 | -1.23 | -1.50 | -1.31 | -1.75 | -0.75 | -1.00 |
| 2020 | 0.29 | 1.22 | 1.06 | 0.72 | 0.48 | 1.41 | 1.26 |
| 2021 | 0.84 | 1.05 | 0.83 | 1.07 | 0.67 | 0.75 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.63

- Top 1% of name-days: -32% of the gross P&L (20% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.69% against 1.65%).
- Against the market: long side 1.35% a year (Sharpe 0.73), short side 0.29% (Sharpe 0.20; positive = its names lagged the market); long share 82%. Raw: long 9.22%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.26% | 0.24 | 0.29 |
| mid | 68% | 1.12% | 0.80 | 0.34 |
| high | 17% | 0.28% | 0.19 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.170% | -10.3% | 2171 |
| CLVS@2011-11-16 | CLVS | -0.066% | -4.0% | 1472 |
| PAYC@2014-04-15 | PAYC | 0.065% | 3.9% | 1673 |
| PLCM@2004-01-02 |  | -0.059% | -3.6% | 1196 |
| FTNT@2009-11-18 | FTNT | 0.059% | 3.6% | 2371 |
| DXCM@2005-04-14 | DXCM | 0.058% | 3.5% | 2429 |
| ABMD@2004-01-02 | ABMD | 0.057% | 3.4% | 2117 |
| NFLX@2004-01-02 | NFLX | 0.055% | 3.3% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.053% | -3.2% | 1863 |
| FLGT@2016-09-29 | FLGT | 0.052% | 3.1% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00456 | 103.9% | -0.4743% | -2.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00663 | -69.4% | -0.4601% | -2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00445 | 98.0% | 0.4359% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00321 | 134.8% | -0.4323% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00315 | 92.7% | -0.2922% | -1.8% |  |
| 2013-11-08 | SNTS@2004-04-01 | SNTS | 0.00726 | 37.6% | 0.2729% | 1.7% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00529 | -50.7% | -0.2684% | -1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00293 | -89.9% | 0.2633% | 1.6% | yes |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00499 | -49.7% | 0.2477% | 1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00208 | 114.4% | -0.2380% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -37% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.65% against 1.58%).
- Against the market: long side 1.36% a year (Sharpe 0.64), short side 0.20% (Sharpe 0.12; positive = its names lagged the market); long share 87%. Raw: long 9.24%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.20% | 0.16 | 0.29 |
| mid | 72% | 1.14% | 0.70 | 0.34 |
| high | 15% | 0.24% | 0.15 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.225% | -14.2% | 1179 |
| CLVS@2011-11-16 | CLVS | -0.082% | -5.2% | 801 |
| FTNT@2009-11-18 | FTNT | 0.074% | 4.7% | 1413 |
| NFLX@2004-01-02 | NFLX | 0.069% | 4.4% | 1271 |
| ABMD@2004-01-02 | ABMD | 0.068% | 4.3% | 1146 |
| SQ@2015-11-19 | SQ | 0.063% | 4.0% | 625 |
| IMMU@2004-01-02 |  | 0.060% | 3.8% | 527 |
| GTHX@2017-05-17 | GTHX | 0.060% | 3.8% | 378 |
| PLCM@2004-01-02 |  | -0.059% | -3.8% | 664 |
| ENPH@2012-03-30 | ENPH | 0.058% | 3.7% | 331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00731 | 98.0% | 0.7161% | 4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00607 | 103.9% | -0.6305% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00429 | 134.8% | -0.5785% | -3.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00694 | -69.4% | -0.4812% | -3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00429 | 92.7% | -0.3978% | -2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00324 | 114.4% | -0.3711% | -2.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00412 | -89.9% | 0.3700% | 2.3% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00474 | 67.9% | -0.3214% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00360 | -84.5% | 0.3043% | 1.9% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00268 | 112.2% | -0.3006% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.42 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **35,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
