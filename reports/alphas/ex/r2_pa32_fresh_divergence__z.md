# r2_pa32_fresh_divergence__z

PA32 with the z transform instead of rank, so the age weight sizes the bet (old gaps near zero weight).

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 14% / -8% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.86 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.10% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.57 |
| residual Sharpe after momentum and reversal | 0.57 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.58 |
| rank IC x 100 | -0.12 | -0.16 |
| IC t-stat | -1.05 | -1.18 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.61 |
| Sharpe, gross, best-net half-life | 0.20 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.70 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.57** | -0.28 | 0.51 | 0.70 |
| unsmoothed (h0) | 0.68 | 0.57 | -0.28 | 0.51 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.32 | -0.07 | -0.10 | 0.08 | 0.18 | -0.66 | -0.33 | -0.20 | -0.34 | 0.29 | 0.34 | 0.27 | 0.26 | -0.16 | 0.70 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | 0.68 | -5.11% | 6.74% | 53.5% |
| 2 | -0.63 | 0.48 | -1.78% | 2.89% | 22.9% |
| 5 | -0.32 | 0.35 | -0.94% | 1.71% | 13.6% |
| 10 | -0.25 | 0.20 | -0.77% | 1.13% | 9.0% |
| 20 | -0.28 | 0.04 | -0.90% | 0.77% | 6.1% |
| 40 | -0.34 | -0.11 | -1.22% | 0.56% | 4.5% |
| 60 | -0.38 | -0.18 | -1.43% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.14 | -0.20 | -0.14 | -0.15 | -0.17 | -0.17 | -0.18 | -0.17 | -0.11 | -0.14 | -0.19 | -0.21 | -0.17 | -0.18 | -0.18 | -0.23 | -0.29 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 3.20 | -0.77 | 3.20 | -0.77 | 1.74 | 1.11 |
| 2013 | -0.20 | 0.45 | -4.82 | 0.45 | -4.82 | -0.21 | -1.03 |
| 2014 | -0.20 | 0.03 | -3.64 | 0.03 | -3.64 | 0.06 | -0.59 |
| 2015 | -0.56 | -1.23 | -4.69 | -1.23 | -4.69 | -1.55 | -2.10 |
| 2016 | 0.03 | 0.91 | -2.56 | 0.91 | -2.56 | 1.62 | 0.98 |
| 2017 | -0.21 | -0.01 | -4.11 | -0.01 | -4.11 | -0.45 | -1.07 |
| 2018 | -0.48 | 0.19 | -3.49 | 0.19 | -3.49 | -0.75 | -1.32 |
| 2019 | 0.03 | 0.42 | -2.95 | 0.42 | -2.95 | 0.74 | 0.22 |
| 2020 | -0.05 | 1.44 | 0.27 | 1.44 | 0.27 | 0.46 | 0.23 |
| 2021 | -0.15 | 1.00 | -1.48 | 1.00 | -1.48 | 0.24 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 100% of the gross P&L (14% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.88% against 1.88%).
- Against the market: long side 1.21% a year (Sharpe 0.79), short side 0.68% (Sharpe 0.45; positive = its names lagged the market); long share 64%. Raw: long 9.09%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.86% | 0.76 | 0.33 |
| mid | 24% | 0.45% | 0.40 | 0.33 |
| high | 30% | 0.57% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -2.9% | 2273 |
| TDSC@2004-01-02 | DDD | -0.038% | -2.0% | 2406 |
| GHQ@2008-03-20 | IRDM | 0.037% | 2.0% | 2495 |
| ITMN@2004-01-02 | ITMN | 0.036% | 1.9% | 672 |
| SEDG@2015-03-26 | SEDG | -0.035% | -1.9% | 1446 |
| FPRX@2013-09-18 | FPRX | -0.034% | -1.8% | 1151 |
| HDI@2004-01-02 | HOG | 0.032% | 1.7% | 2517 |
| AMC@2013-12-18 | AMC | -0.032% | -1.7% | 1464 |
| SN@2011-12-14 | SN | -0.030% | -1.6% | 1095 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.6% | 1987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2550% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00145 | 170.8% | 0.2477% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00110 | 171.6% | 0.1896% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00144 | 130.4% | 0.1881% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00124 | 145.0% | 0.1803% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1772% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1707% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00138 | 119.6% | 0.1648% | 0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00188 | -87.3% | -0.1641% | -0.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00104 | 121.7% | 0.1266% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.17 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **73,663**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
