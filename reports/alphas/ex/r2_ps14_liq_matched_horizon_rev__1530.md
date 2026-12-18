# r2_ps14_liq_matched_horizon_rev__1530

PS14 main on the 15:30 panel (Z_2 and Z_10 end at 15:30 of t).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.90 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 15.7% |
| cost-model cost a year | 4.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 1.27% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.53 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.64 | 0.31 |
| residual Sharpe after momentum and reversal | 0.49 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.57 |
| rank IC x 100 | 0.34 | 0.37 |
| IC t-stat | 2.06 | 1.88 |
| P&L t-stat, gross, unsmoothed | 1.77 | 0.99 |
| Sharpe, gross, best-net half-life | 0.82 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.09 |
| best-net half-life | 10 | 20 |
| style R² | 0.65 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.85 | **0.49** | -0.13 | 0.80 | 0.70 |
| unsmoothed (h0) | 0.64 | 0.08 | 0.01 | 0.74 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.05 | -0.11 | 0.08 | 0.26 | -0.26 | -0.67 | -0.05 | -0.30 | 0.16 | 0.27 | 0.18 | 0.19 | -0.02 | 0.65 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 0.64 | -6.44% | 8.57% | 68.0% |
| 2 | -0.34 | 0.82 | -1.27% | 4.06% | 32.2% |
| 5 | 0.04 | 0.85 | 0.15% | 2.68% | 21.3% |
| 10 | 0.21 | 0.82 | 0.75% | 1.98% | 15.7% |
| 20 | 0.17 | 0.63 | 0.64% | 1.47% | 11.6% |
| 40 | 0.02 | 0.35 | 0.06% | 1.11% | 8.8% |
| 60 | -0.09 | 0.20 | -0.36% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.00 | 0.07 | 0.02 | -0.09 | -0.02 | -0.01 | 0.04 | -0.04 | -0.06 | 0.08 | 0.17 | 0.14 | -0.05 | -0.14 | -0.06 | -0.00 | -0.01 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.64 | 0.05 | 0.89 | -4.23 | 1.99 | 0.93 |
| 2013 | 0.15 | 0.85 | -1.04 | 0.57 | -5.30 | 0.55 | -0.75 |
| 2014 | 0.05 | -0.32 | -1.47 | -0.87 | -4.52 | -0.51 | -1.32 |
| 2015 | 0.34 | -0.51 | -1.60 | 0.17 | -3.28 | -0.80 | -1.56 |
| 2016 | 0.53 | 1.33 | 0.12 | 1.25 | -2.03 | 1.61 | 0.72 |
| 2017 | 0.70 | 1.19 | -0.32 | 1.04 | -3.79 | 1.00 | -0.07 |
| 2018 | 0.62 | 0.96 | -0.44 | 2.31 | -2.02 | 0.43 | -0.53 |
| 2019 | -0.12 | 1.42 | 0.16 | -0.67 | -4.34 | 2.10 | 1.17 |
| 2020 | 0.97 | 1.59 | 1.24 | 1.54 | 0.50 | 1.37 | 1.09 |
| 2021 | 0.17 | 0.95 | 0.26 | 0.24 | -1.68 | 1.19 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.85

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.19% against 3.08%).
- Against the market: long side 1.70% a year (Sharpe 0.93), short side 1.38% (Sharpe 0.70; positive = its names lagged the market); long share 55%. Raw: long 9.57%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.83% | 0.67 | 0.34 |
| mid | 35% | 1.09% | 0.81 | 0.33 |
| high | 38% | 1.16% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.042% | -1.4% | 2014 |
| OSTK@2004-01-02 | OSTK | -0.034% | -1.1% | 2181 |
| GME@2004-01-02 | GME | -0.031% | -1.0% | 2285 |
| INSM@2004-01-02 | INSM | 0.028% | 0.9% | 2055 |
| STRP@2013-08-01 |  | -0.025% | -0.8% | 565 |
| PPC@2009-12-29 | PPC | -0.025% | -0.8% | 2493 |
| SDRL@2010-04-15 | SDRL | -0.025% | -0.8% | 1151 |
| AMC@2013-12-18 | AMC | -0.023% | -0.8% | 1491 |
| GLNG@2004-01-02 | GLNG | 0.023% | 0.7% | 2517 |
| WOR@2004-01-02 | WOR | -0.022% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3368% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00145 | 110.5% | 0.1605% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1595% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1549% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00149 | 95.2% | -0.1420% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00094 | 140.1% | 0.1313% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1267% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00104 | 112.4% | -0.1172% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1126% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00075 | 145.0% | 0.1091% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.48% against 2.37%).
- Against the market: long side 0.93% a year (Sharpe 0.47), short side 1.44% (Sharpe 0.79; positive = its names lagged the market); long share 39%. Raw: long 8.82%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.44% | 1.08 | 0.33 |
| mid | 26% | 0.62% | 0.40 | 0.34 |
| high | 14% | 0.32% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -3.4% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.049% | -2.1% | 2013 |
| ASPS@2009-08-10 | ASPS | -0.035% | -1.5% | 2185 |
| ZAGG@2009-11-10 | ZAGG | 0.032% | 1.3% | 1087 |
| RAD@2004-01-02 | RAD | -0.032% | -1.3% | 1488 |
| MBI@2004-01-02 | MBI | -0.029% | -1.2% | 2517 |
| GCO@2004-01-02 | GCO | 0.028% | 1.2% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.1% | 2390 |
| OSTK@2004-01-02 | OSTK | -0.026% | -1.1% | 2180 |
| KRYS@2017-09-20 | KRYS | 0.026% | 1.1% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2700% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1832% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1710% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00137 | 103.9% | -0.1423% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00143 | 95.2% | -0.1361% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1316% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1193% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00090 | 130.0% | -0.1171% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00060 | 193.5% | 0.1161% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00067 | 168.1% | 0.1121% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.13 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **4,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
