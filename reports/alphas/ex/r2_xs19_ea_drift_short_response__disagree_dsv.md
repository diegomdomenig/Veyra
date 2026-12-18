# r2_xs19_ea_drift_short_response__disagree_dsv

As __disagree with AS from the de-retailed short ratio dsv.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.53 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.68 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 18% / 12% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.43 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.11 | -0.03 |
| residual Sharpe after momentum and reversal | 0.53 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.44 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 3.01 | 3.22 |
| P&L t-stat, gross, unsmoothed | 0.33 | -0.07 |
| Sharpe, gross, best-net half-life | 0.68 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.69 | **0.53** | 0.40 | 0.04 | 0.49 |
| unsmoothed (h0) | 0.11 | -0.16 | 0.42 | 0.08 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.21 | 0.04 | -0.04 | 0.11 | 0.63 | -0.06 | 0.47 | 0.06 | -0.41 | -0.40 | -0.25 | -0.30 | 0.52 | 0.64 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.11 | -2.94% | 3.11% | 24.7% |
| 2 | -0.43 | 0.14 | -1.62% | 1.90% | 15.1% |
| 5 | -0.05 | 0.43 | -0.14% | 1.22% | 9.7% |
| 10 | 0.22 | 0.59 | 0.61% | 0.80% | 6.4% |
| 20 | 0.37 | 0.67 | 0.99% | 0.57% | 4.5% |
| 40 | 0.42 | 0.69 | 1.11% | 0.43% | 3.4% |
| 60 | 0.43 | 0.68 | 1.11% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.20 | 0.21 | 0.22 | 0.21 | 0.16 | 0.22 | 0.21 | 0.19 | 0.18 | 0.16 | 0.14 | 0.10 | 0.13 | 0.13 | 0.13 | 0.12 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.91 | 0.56 | 0.77 | -0.43 | 0.82 | 0.49 |
| 2013 | 0.03 | -1.07 | -1.55 | 0.30 | -1.13 | -1.38 | -1.83 |
| 2014 | -0.09 | 1.77 | 1.25 | -1.24 | -2.48 | 1.70 | 1.22 |
| 2015 | 0.25 | 1.91 | 1.64 | 0.36 | -0.55 | 1.80 | 1.55 |
| 2016 | -0.06 | -1.52 | -1.77 | -2.68 | -3.71 | -1.51 | -1.75 |
| 2017 | 0.52 | 1.10 | 0.78 | 1.82 | 0.99 | 1.07 | 0.76 |
| 2018 | 0.37 | 1.95 | 1.61 | 1.12 | -0.17 | 2.19 | 1.88 |
| 2019 | 0.25 | -0.64 | -0.91 | -0.56 | -1.43 | -0.55 | -0.81 |
| 2020 | 0.05 | 1.09 | 0.93 | 0.43 | -0.12 | 1.21 | 1.06 |
| 2021 | 0.33 | 1.54 | 1.31 | 0.24 | -0.43 | 1.35 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.69

- Top 1% of name-days: -12% of the gross P&L (18% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.73% against 1.78%).
- Against the market: long side 1.44% a year (Sharpe 0.75), short side 0.33% (Sharpe 0.26; positive = its names lagged the market); long share 81%. Raw: long 9.31%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.23% | 0.22 | 0.29 |
| mid | 58% | 1.03% | 0.76 | 0.34 |
| high | 29% | 0.52% | 0.38 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.072% | -4.0% | 493 |
| CLVS@2011-11-16 | CLVS | -0.066% | -3.7% | 1631 |
| FTNT@2009-11-18 | FTNT | 0.066% | 3.7% | 2371 |
| DXCM@2005-04-14 | DXCM | 0.063% | 3.5% | 2429 |
| MRNA@2018-12-07 | MRNA | 0.062% | 3.5% | 464 |
| FLGT@2016-09-29 | FLGT | 0.060% | 3.3% | 352 |
| VEEV@2013-10-16 | VEEV | 0.055% | 3.1% | 1658 |
| SGY@2004-01-02 | SGY | 0.052% | 2.9% | 894 |
| YELP@2012-03-02 | YELP | 0.049% | 2.8% | 2180 |
| PRTA@2012-12-21 | PRTA | -0.048% | -2.7% | 1863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00531 | 98.0% | 0.5204% | 2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00281 | 151.2% | -0.4246% | -2.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00416 | 83.0% | -0.3449% | -1.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00488 | -69.4% | -0.3384% | -1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00393 | 85.3% | 0.3354% | 1.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00351 | -84.5% | 0.2969% | 1.7% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00304 | -89.9% | 0.2728% | 1.5% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 230.9% | 0.2564% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00203 | 114.4% | -0.2324% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00116 | 193.5% | 0.2235% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -93% of the gross P&L (22% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.51% against 0.42%).
- Against the market: long side 0.66% a year (Sharpe 0.20), short side -0.25% (Sharpe -0.08; positive = its names lagged the market); long share 159%. Raw: long 8.54%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.40% | 0.19 | 0.28 |
| mid | -8% | -0.03% | -0.01 | 0.33 |
| high | 14% | 0.06% | 0.03 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | -0.347% | -82.3% | 150 |
| STRP@2013-08-01 | STRP | -0.236% | -56.0% | 81 |
| RHAT@2004-01-02 | RHT | 0.231% | 54.7% | 450 |
| FRED@2004-01-02 | FRED | 0.207% | 49.1% | 136 |
| AXSM@2015-11-19 | AXSM | -0.160% | -37.8% | 120 |
| NMBL@2013-12-13 |  | -0.150% | -35.6% | 150 |
| UNFI@2004-01-02 | UNFI | 0.137% | 32.5% | 313 |
| CASY@2004-01-02 | CASY | -0.136% | -32.3% | 534 |
| ADBE@2004-01-02 | ADBE | 0.135% | 31.9% | 631 |
| CMTL@2004-01-02 | CMTL | -0.131% | -31.0% | 521 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01281 | 151.2% | -1.9364% | -45.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02329 | 72.5% | -1.6889% | -40.1% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.03271 | 40.2% | -1.3140% | -31.2% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.04227 | 24.8% | -1.0489% | -24.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01002 | 98.0% | 0.9815% | 23.3% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.03952 | -22.8% | 0.9014% | 21.4% |  |
| 2021-01-26 | FIZ@2004-01-02 | FIZZ | -0.05553 | 16.2% | -0.9011% | -21.4% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.02066 | 42.6% | 0.8800% | 20.9% |  |
| 2012-06-29 | RHAT@2004-01-02 | RHT | 0.11366 | 7.2% | 0.8199% | 19.5% |  |
| 2012-07-13 | RHAT@2004-01-02 | RHT | 0.20079 | 4.0% | 0.7955% | 18.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.08 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **35,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
