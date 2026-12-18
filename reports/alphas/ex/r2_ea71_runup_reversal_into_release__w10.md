# r2_ea71_runup_reversal_into_release__w10

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(10), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 47% / 36% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -3.08 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 34.8% |
| cost-model cost a year | 23.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.30% / 1.09% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.82 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.71 | 0.79 |
| residual Sharpe after momentum and reversal | 0.52 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.82 |
| rank IC x 100 | 0.06 | 0.14 |
| IC t-stat | 0.81 | 1.74 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.41 |
| Sharpe, gross, best-net half-life | 0.73 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.20 |
| best-net half-life | 2 | 2 |
| style R² | 0.09 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.73 | **0.52** | -0.06 | 0.54 | 0.11 |
| unsmoothed (h0) | 0.71 | 0.53 | -0.03 | 0.56 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.09 | -0.01 | -0.03 | 0.03 | 0.06 | -0.03 | -0.28 | 0.01 | -0.06 | 0.04 | 0.06 | 0.04 | 0.05 | 0.02 | 0.09 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.71 | -3.44% | 8.95% | 71.1% |
| 2 | -0.03 | 0.73 | -0.18% | 4.38% | 34.8% |
| 5 | -0.14 | 0.61 | -0.46% | 2.34% | 18.5% |
| 10 | -0.28 | 0.41 | -0.67% | 1.45% | 11.5% |
| 20 | -0.32 | 0.22 | -0.71% | 1.00% | 7.9% |
| 40 | -0.40 | 0.03 | -0.87% | 0.74% | 5.9% |
| 60 | -0.45 | -0.07 | -0.99% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.04 | 0.08 | 0.10 | 0.10 | 0.07 | 0.12 | 0.05 | 0.04 | 0.08 | -0.02 | 0.10 | -0.08 | -0.02 | -0.07 | -0.05 | -0.01 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.34 | 1.97 | 1.24 | 2.24 | 1.13 | 1.97 | 1.24 |
| 2015 | 0.21 | 0.53 | -0.52 | 0.39 | -1.14 | 0.53 | -0.52 |
| 2016 | -0.10 | 0.57 | -0.52 | 0.05 | -1.50 | 0.57 | -0.52 |
| 2017 | 0.14 | 0.50 | -0.40 | 0.89 | -0.67 | 0.50 | -0.40 |
| 2018 | -0.02 | 1.12 | 0.36 | 0.84 | -0.34 | 1.12 | 0.36 |
| 2019 | -0.21 | -0.83 | -1.74 | -0.52 | -1.68 | -0.83 | -1.74 |
| 2020 | 0.24 | 1.75 | 1.08 | 1.44 | 0.38 | 1.75 | 1.08 |
| 2021 | -0.06 | 0.41 | -0.51 | 1.11 | -0.16 | 0.41 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.73

- Top 1% of name-days: 89% of the gross P&L (47% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 4.23% against 4.39%).
- Against the market: long side 3.30% a year (Sharpe 0.71), short side 1.09% (Sharpe 0.23; positive = its names lagged the market); long share 75%. Raw: long 8.23%, short -3.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.98% | 0.25 | 0.24 |
| mid | 31% | 1.35% | 0.34 | 0.25 |
| high | 47% | 2.06% | 0.71 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZQK@2004-01-02 | ZQK | 0.448% | 10.2% | 10 |
| SAIC@2013-09-30 | SAIC | 0.436% | 9.9% | 1096 |
| GCO@2004-01-02 | GCO | 0.341% | 7.8% | 1158 |
| AYI@2004-01-02 | AYI | 0.329% | 7.5% | 1888 |
| ADBE@2004-01-02 | ADBE | 0.311% | 7.1% | 1344 |
| KFY@2004-01-02 | KFY | -0.284% | -6.5% | 1059 |
| RIMM@2004-01-02 | BB | 0.263% | 6.0% | 999 |
| CTR@2004-01-02 | CATO | -0.233% | -5.3% | 1122 |
| COUP@2016-10-06 | COUP | -0.225% | -5.1% | 555 |
| AIR@2004-01-02 | AIR | 0.214% | 4.9% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.08261 | -41.1% | 3.3956% | 7.7% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.06682 | 37.8% | -2.5283% | -5.8% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | -0.06082 | -34.8% | 2.1166% | 4.8% |  |
| 2019-03-28 | VRNT@2004-01-02 | VRNT | 0.12514 | 14.3% | 1.7870% | 4.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.01407 | 124.5% | 1.7516% | 4.0% |  |
| 2018-06-28 | GMS@2016-05-26 | GMS | -0.10779 | -16.2% | 1.7488% | 4.0% |  |
| 2020-03-19 | WSM@2004-01-02 | WSM | 0.06682 | 24.8% | 1.6563% | 3.8% |  |
| 2020-03-24 | SAIC@2013-09-30 | SAIC | 0.08590 | 18.7% | 1.6098% | 3.7% |  |
| 2019-12-12 | CIEN@2004-01-02 | CIEN | 0.07555 | 20.4% | 1.5383% | 3.5% |  |
| 2017-09-29 | CAMP@2004-01-02 | CAMP | -0.14977 | 10.1% | -1.5105% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 78% of the gross P&L (33% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 5.62% against 5.69%).
- Against the market: long side 3.75% a year (Sharpe 0.56), short side 1.95% (Sharpe 0.33; positive = its names lagged the market); long share 66%. Raw: long 7.93%, short -2.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.63% | 0.31 | 0.22 |
| mid | 30% | 1.73% | 0.33 | 0.22 |
| high | 41% | 2.33% | 0.60 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAIC@2013-09-30 | SAIC | 0.657% | 11.5% | 216 |
| GCO@2004-01-02 | GCO | 0.510% | 9.0% | 255 |
| KFY@2004-01-02 | KFY | -0.489% | -8.6% | 230 |
| AMBA@2012-10-10 | AMBA | -0.465% | -8.2% | 252 |
| FRAN@2011-07-22 | FRAN | 0.425% | 7.5% | 135 |
| ORCL@2004-01-02 | ORCL | 0.415% | 7.3% | 297 |
| GWRE@2012-01-25 | GWRE | 0.389% | 6.8% | 313 |
| NDSN@2004-01-02 | NDSN | 0.371% | 6.5% | 363 |
| ZUMZ@2005-05-06 | ZUMZ | -0.370% | -6.5% | 249 |
| COUP@2016-10-06 | COUP | -0.343% | -6.0% | 159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.16596 | -23.4% | -3.8915% | -6.9% |  |
| 2015-06-05 | ZUMZ@2005-05-06 | ZUMZ | 0.16925 | -19.3% | -3.2667% | -5.8% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | -0.09182 | -34.8% | 3.1954% | 5.6% |  |
| 2020-06-10 | GES@2004-01-02 | GES | 0.14942 | -20.0% | -2.9861% | -5.3% |  |
| 2019-09-06 | SAIC@2013-09-30 | SAIC | -0.36634 | -8.1% | 2.9813% | 5.2% |  |
| 2019-09-06 | GWRE@2012-01-25 | GWRE | 0.18167 | 14.7% | 2.6657% | 4.7% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.08475 | 30.5% | 2.5879% | 4.6% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.06782 | 37.8% | -2.5660% | -4.5% |  |
| 2014-05-28 | DSW@2005-06-29 | DSW | 0.08768 | -27.4% | -2.3996% | -4.2% |  |
| 2019-03-28 | VRNT@2004-01-02 | VRNT | 0.16508 | 14.3% | 2.3574% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.00 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **69,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
