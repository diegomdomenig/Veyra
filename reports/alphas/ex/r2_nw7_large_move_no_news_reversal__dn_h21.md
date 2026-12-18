# r2_nw7_large_move_no_news_reversal__dn_h21

Down leg only: minus z[k] of no-news moves with z[k] <= -2.5, decayed over 21 sessions, against every other name at 0 (a long of the unexplained drops).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.28 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.52 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 232% / 19% / 32% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.46 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.34 | 0.34 |
| residual Sharpe after momentum and reversal | 0.28 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.49 |
| rank IC x 100 | -0.15 | -0.04 |
| IC t-stat | -1.28 | -0.37 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.12 |
| Sharpe, gross, best-net half-life | 0.47 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.11 |
| best-net half-life | 10 | 5 |
| style R² | 0.18 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.51 | **0.28** | -0.02 | 0.18 | 0.12 |
| unsmoothed (h0) | 0.34 | -0.05 | 0.02 | 0.28 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.23 | 0.00 | -0.04 | 0.01 | 0.04 | -0.14 | -0.30 | -0.01 | -0.06 | 0.11 | 0.21 | 0.16 | 0.17 | 0.02 | 0.18 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.34 | -1.26% | 1.78% | 14.1% |
| 2 | -0.27 | 0.48 | -0.57% | 1.32% | 10.5% |
| 5 | -0.17 | 0.51 | -0.32% | 1.04% | 8.2% |
| 10 | -0.13 | 0.47 | -0.22% | 0.81% | 6.5% |
| 20 | -0.18 | 0.34 | -0.30% | 0.63% | 5.0% |
| 40 | -0.33 | 0.12 | -0.55% | 0.50% | 4.0% |
| 60 | -0.43 | -0.01 | -0.71% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.21 | -0.19 | -0.16 | -0.13 | -0.14 | -0.09 | -0.02 | 0.03 | 0.07 | 0.04 | 0.01 | 0.06 | 0.05 | 0.06 | 0.07 | 0.11 | 0.09 | 0.13 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.19 | -1.15 | 0.16 | -1.14 | -0.16 | -1.01 |
| 2013 | -0.61 | -0.10 | -1.10 | -1.29 | -2.61 | -0.37 | -1.24 |
| 2014 | -0.11 | -0.41 | -1.00 | -0.67 | -1.55 | -0.58 | -1.07 |
| 2015 | -0.00 | -0.24 | -0.91 | -0.14 | -1.10 | -0.15 | -0.73 |
| 2016 | -0.57 | 1.43 | 0.67 | 0.86 | -0.07 | 1.73 | 1.06 |
| 2017 | 0.22 | -0.05 | -0.89 | -0.52 | -1.62 | -0.03 | -0.77 |
| 2018 | -0.27 | 0.96 | -0.08 | 1.05 | -0.27 | 0.83 | -0.08 |
| 2019 | 0.12 | 1.24 | 0.54 | 0.24 | -0.78 | 1.24 | 0.61 |
| 2020 | -0.14 | 0.31 | -0.11 | 0.90 | 0.32 | 0.25 | -0.12 |
| 2021 | 0.12 | 2.54 | 1.81 | 1.85 | 0.96 | 2.61 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.51

- Top 1% of name-days: 232% of the gross P&L (19% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.94% against 0.97%).
- Against the market: long side 0.99% a year (Sharpe 0.53), short side -0.02% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 8.86%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.28% | 0.24 | 0.38 |
| mid | 10% | 0.09% | 0.08 | 0.34 |
| high | 62% | 0.60% | 0.75 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYRX@2015-07-24 | CYRX | 0.066% | 6.8% | 588 |
| ITCI@2014-01-31 | ITCI | 0.052% | 5.4% | 1595 |
| SA@2004-04-20 | SA | 0.051% | 5.3% | 2392 |
| KMRT@2004-01-02 | SHLD | 0.050% | 5.1% | 1490 |
| DNLI@2017-12-08 | DNLI | 0.049% | 5.1% | 756 |
| CPA@2005-12-15 | CPA | 0.047% | 4.9% | 2517 |
| MNTA@2004-06-22 |  | -0.046% | -4.8% | 2224 |
| BTE@2006-03-27 | BTE | -0.045% | -4.6% | 984 |
| TMSTw@2014-06-19 | TMST | 0.044% | 4.5% | 1174 |
| WPXw@2011-12-12 |  | 0.044% | 4.5% | 1969 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00372 | 193.5% | 0.7189% | 7.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00280 | 170.8% | 0.4779% | 4.9% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.01254 | 36.2% | 0.4543% | 4.7% |  |
| 2020-07-28 | LRW@2004-01-02 | TBI | 0.01384 | 23.3% | 0.3230% | 3.3% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00459 | 65.4% | 0.3004% | 3.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00262 | 110.5% | 0.2893% | 3.0% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00609 | -46.8% | -0.2850% | -2.9% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00458 | -60.0% | -0.2748% | -2.8% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | 0.00726 | 37.7% | 0.2736% | 2.8% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | 0.00685 | 37.7% | 0.2581% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 259% of the gross P&L (23% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.87% against 0.76%).
- Against the market: long side 0.80% a year (Sharpe 0.35), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 106%. Raw: long 7.93%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.09% | -0.07 | 0.38 |
| mid | 7% | 0.06% | 0.04 | 0.34 |
| high | 104% | 0.80% | 0.83 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVT@2013-08-09 |  | 0.068% | 8.9% | 295 |
| AVLR@2018-06-15 | AVLR | 0.064% | 8.4% | 630 |
| DNLI@2017-12-08 | DNLI | 0.061% | 8.0% | 734 |
| HIIQ@2013-02-08 |  | 0.060% | 7.8% | 734 |
| OSG@2004-01-02 | OSG | -0.059% | -7.8% | 210 |
| DPII@2004-01-02 | INFI | -0.056% | -7.3% | 962 |
| WPXw@2011-12-12 |  | 0.055% | 7.3% | 1949 |
| SA@2004-04-20 | SA | 0.054% | 7.1% | 2370 |
| SPWRA@2008-09-30 | SPWR | 0.051% | 6.7% | 2309 |
| TGTX@2013-05-30 | TGTX | -0.048% | -6.3% | 1557 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01118 | 65.4% | 0.7311% | 9.6% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | 0.01496 | 37.7% | 0.5638% | 7.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00285 | 170.8% | 0.4872% | 6.4% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.01178 | 36.2% | 0.4267% | 5.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00555 | -69.2% | -0.3839% | -5.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00436 | -87.3% | -0.3807% | -5.0% | yes |
| 2021-05-06 | JRVR@2014-12-12 | JRVR | 0.01411 | -26.4% | -0.3723% | -4.9% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | 0.01769 | 20.0% | 0.3535% | 4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00178 | 193.5% | 0.3453% | 4.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00535 | -62.2% | -0.3325% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.25 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **53,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
