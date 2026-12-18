# r2_fl49_shelf_runup_hazard__shelf378

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 378 sessions, whether or not it has sold from it since; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -164% / 26% / -46% |
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.53 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0194 / -4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 1.55% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.42 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 0.42 |
| residual Sharpe after momentum and reversal | 0.70 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.61 |
| rank IC x 100 | -0.56 | 0.02 |
| IC t-stat | -2.53 | 0.14 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.26 |
| Sharpe, gross, best-net half-life | 0.61 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.30 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.70** | -0.19 | 0.05 | 0.09 |
| unsmoothed (h0) | 0.61 | 0.70 | -0.19 | 0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.33 | 0.07 | 0.04 | -0.20 | -0.31 | -0.05 | -0.14 | 0.10 | 0.13 | 0.21 | 0.39 | 0.25 | -0.17 | 0.27 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.61 | 1.16% | 0.43% | 3.4% |
| 2 | 0.40 | 0.61 | 1.19% | 0.38% | 3.0% |
| 5 | 0.39 | 0.60 | 1.17% | 0.36% | 2.9% |
| 10 | 0.38 | 0.59 | 1.13% | 0.35% | 2.8% |
| 20 | 0.35 | 0.56 | 1.04% | 0.35% | 2.7% |
| 40 | 0.32 | 0.52 | 0.91% | 0.34% | 2.7% |
| 60 | 0.29 | 0.50 | 0.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.56 | -0.56 | -0.56 | -0.56 | -0.56 | -0.54 | -0.54 | -0.54 | -0.54 | -0.55 | -0.55 | -0.56 | -0.55 | -0.54 | -0.55 | -0.55 | -0.56 | -0.56 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.13 | 1.22 | 0.91 | 1.22 | 0.91 | 1.24 | 0.95 |
| 2013 | -0.26 | 0.20 | -0.11 | 0.20 | -0.11 | 0.25 | -0.03 |
| 2014 | -1.13 | -0.93 | -1.16 | -0.93 | -1.16 | -0.93 | -1.15 |
| 2015 | -0.58 | 1.71 | 1.49 | 1.71 | 1.49 | 1.71 | 1.51 |
| 2016 | 0.38 | 2.16 | 1.91 | 2.16 | 1.91 | 2.16 | 1.92 |
| 2017 | -0.63 | -0.34 | -0.59 | -0.34 | -0.59 | -0.34 | -0.58 |
| 2018 | -0.22 | 1.15 | 0.91 | 1.15 | 0.91 | 1.02 | 0.80 |
| 2019 | -0.33 | 0.84 | 0.63 | 0.84 | 0.63 | 0.76 | 0.56 |
| 2020 | -0.36 | -0.74 | -0.93 | -0.74 | -0.93 | -0.72 | -0.89 |
| 2021 | -1.38 | 1.48 | 1.27 | 1.48 | 1.27 | 1.52 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -164% of the gross P&L (26% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.27% against 1.84%).
- Against the market: long side 0.30% a year (Sharpe 0.14), short side 1.53% (Sharpe 0.40; positive = its names lagged the market); long share 16%. Raw: long 8.17%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.86% | 0.32 | 0.50 |
| mid | 62% | 1.14% | 0.52 | 0.30 |
| high | -9% | -0.16% | -0.15 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.130% | -7.0% | 985 |
| ITCI@2014-01-31 | ITCI | -0.118% | -6.4% | 1553 |
| CONN@2004-01-02 | CONN | -0.109% | -5.9% | 1970 |
| ENPH@2012-03-30 | ENPH | -0.106% | -5.8% | 947 |
| MGNX@2013-10-10 | MGNX | -0.105% | -5.7% | 1700 |
| ITMN@2004-01-02 |  | -0.103% | -5.6% | 691 |
| TMSTw@2014-06-19 | TMST | -0.096% | -5.2% | 1132 |
| OMI@2004-01-02 | OMI | -0.090% | -4.9% | 2367 |
| ZAGG@2009-11-10 | ZAGG | 0.088% | 4.8% | 1087 |
| MRVL@2004-01-02 | MRVL | -0.087% | -4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00391 | 295.4% | -1.1561% | -6.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00500 | 230.9% | -1.1557% | -6.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00431 | 193.5% | -0.8331% | -4.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00402 | 151.2% | -0.6084% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00417 | 145.0% | -0.6041% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00327 | 170.8% | -0.5590% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00310 | 172.2% | -0.5331% | -2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00466 | -92.8% | 0.4326% | 2.3% | yes |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00602 | 69.6% | -0.4188% | -2.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00451 | 92.5% | -0.4168% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.60 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **51,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
