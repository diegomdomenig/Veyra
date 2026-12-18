# r2_ea24_surp_carry_next_window__rz_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA4's RZ in W(3), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 18% / 21% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | -0.23 |
| residual Sharpe after momentum and reversal | 0.52 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.62 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.26 | 1.29 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.79 |
| Sharpe, gross, best-net half-life | 0.61 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.52** | 0.30 | -0.02 | 0.40 |
| unsmoothed (h0) | 0.07 | 0.17 | 0.22 | -0.46 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.11 | 0.07 | -0.08 | 0.04 | 0.57 | 0.03 | 0.34 | 0.09 | -0.36 | -0.29 | -0.22 | -0.22 | 0.37 | 0.44 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.07 | -5.19% | 5.74% | 45.5% |
| 2 | -0.71 | -0.25 | -4.65% | 2.86% | 22.7% |
| 5 | -0.43 | 0.11 | -1.48% | 1.67% | 13.2% |
| 10 | -0.22 | 0.26 | -0.54% | 0.98% | 7.8% |
| 20 | 0.10 | 0.47 | 0.23% | 0.60% | 4.8% |
| 40 | 0.27 | 0.58 | 0.60% | 0.45% | 3.6% |
| 60 | 0.33 | 0.61 | 0.72% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.04 | -0.00 | -0.11 | -0.10 | -0.05 | -0.02 | 0.00 | 0.08 | 0.09 | 0.16 | 0.27 | 0.19 | 0.18 | 0.15 | 0.11 | 0.17 | 0.11 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.01 | 0.07 | -0.20 | 0.54 | 0.15 | 0.07 | -0.20 |
| 2014 | 0.34 | 1.88 | 1.41 | 1.03 | 0.39 | 1.88 | 1.41 |
| 2015 | 0.06 | 1.00 | 0.68 | 0.63 | -0.08 | 1.00 | 0.68 |
| 2016 | -0.09 | -2.77 | -3.10 | -1.44 | -2.20 | -2.77 | -3.10 |
| 2017 | 0.29 | 2.04 | 1.67 | 0.49 | -0.19 | 2.04 | 1.67 |
| 2018 | -0.16 | 1.96 | 1.66 | 1.95 | 1.30 | 1.96 | 1.66 |
| 2019 | 0.17 | -0.32 | -0.65 | 0.56 | -0.14 | -0.32 | -0.65 |
| 2020 | -0.18 | 0.58 | 0.37 | -2.16 | -2.61 | 0.58 | 0.37 |
| 2021 | 0.26 | 1.91 | 1.60 | 0.37 | -0.35 | 1.91 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: 1% of the gross P&L (18% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.44% against 1.33%).
- Against the market: long side 1.43% a year (Sharpe 1.02), short side -0.13% (Sharpe -0.11; positive = its names lagged the market); long share 110%. Raw: long 7.25%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.19% | 0.18 | 0.26 |
| mid | 38% | 0.51% | 0.44 | 0.27 |
| high | 48% | 0.63% | 0.61 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.094% | -7.1% | 885 |
| STMP@2004-01-02 |  | 0.084% | 6.3% | 2022 |
| HUBS@2014-10-09 | HUBS | 0.082% | 6.2% | 1429 |
| TRHC@2016-09-29 | TRHC | 0.080% | 6.1% | 925 |
| RPD@2015-07-17 | RPD | 0.077% | 5.8% | 861 |
| RCAP@2013-06-05 | RCAP | -0.076% | -5.7% | 218 |
| ALGN@2004-01-02 | ALGN | 0.066% | 5.0% | 2070 |
| FIVN@2014-04-04 | FIVN | 0.063% | 4.7% | 1300 |
| SPAR@2004-01-02 | SHYF | -0.052% | -3.9% | 425 |
| VIRT@2015-04-16 | VIRT | 0.051% | 3.8% | 1178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-08-02 | STAA@2004-01-02 | STAA | 0.02737 | 21.5% | 0.5877% | 4.4% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01544 | 26.2% | 0.4051% | 3.1% |  |
| 2013-10-25 | AMHC@2004-01-02 | HWAY | -0.01292 | -31.0% | 0.4008% | 3.0% |  |
| 2019-08-06 | WKHS@2016-01-07 | WKHS | -0.01906 | -20.6% | 0.3917% | 3.0% |  |
| 2015-08-04 | ELNK@2004-01-02 | ELNK | 0.03443 | 9.3% | 0.3202% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00186 | 168.1% | -0.3132% | -2.4% |  |
| 2013-10-22 | ICUI@2004-01-02 | ICUI | -0.04941 | 6.0% | -0.2982% | -2.3% |  |
| 2014-03-07 | NLNK@2011-11-11 | NLNK | -0.01783 | -16.2% | 0.2889% | 2.2% |  |
| 2018-08-07 | RPD@2015-07-17 | RPD | 0.03142 | 8.8% | 0.2752% | 2.1% |  |
| 2013-10-30 | FLEX@2004-01-02 | FLEX | 0.02465 | -11.1% | -0.2746% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -122% of the gross P&L (33% of the absolute contributions); top 10 names: -207%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 1.25% against 0.69%).
- Against the market: long side 0.34% a year (Sharpe 0.04), short side 0.29% (Sharpe 0.03; positive = its names lagged the market); long share 54%. Raw: long 6.12%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 333% | 2.30% | 0.32 | 0.17 |
| mid | 56% | 0.39% | 0.06 | 0.18 |
| high | -289% | -2.00% | -0.37 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.916% | -132.6% | 107 |
| CLDR@2017-04-28 | CLDR | -0.714% | -103.3% | 39 |
| ZQK@2004-01-02 | ZQK | 0.668% | 96.7% | 1 |
| LE@2014-04-07 | LE | 0.647% | 93.6% | 76 |
| ASPS@2009-08-10 | ASPS | -0.601% | -87.1% | 115 |
| CONN@2004-01-02 | CONN | -0.561% | -81.2% | 55 |
| CTR@2004-01-02 | CATO | 0.542% | 78.5% | 111 |
| HOME@2016-08-04 | HOME | 0.517% | 74.9% | 39 |
| JWN@2004-01-02 | JWN | -0.511% | -74.0% | 144 |
| COUP@2016-10-06 | COUP | -0.500% | -72.4% | 73 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.06299 | 124.5% | -7.8418% | -113.7% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.16235 | -41.1% | 6.6733% | 96.7% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.07933 | -57.2% | 4.5351% | 65.7% |  |
| 2020-03-06 | ASPS@2009-08-10 | ASPS | 0.15479 | -27.7% | -4.2856% | -62.1% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.10178 | -40.8% | -4.1520% | -60.2% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.08576 | -43.5% | -3.7282% | -54.0% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.14521 | -23.2% | -3.3639% | -48.8% |  |
| 2015-06-05 | VNCE@2013-11-22 | VNCE | -0.15946 | -19.7% | 3.1412% | 45.5% |  |
| 2018-03-22 | GES@2004-01-02 | GES | -0.10994 | 28.3% | -3.1097% | -45.1% |  |
| 2021-08-13 | PVG@2012-01-12 | PVG | 0.18665 | 16.6% | 3.0924% | 44.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.11 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **61,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
