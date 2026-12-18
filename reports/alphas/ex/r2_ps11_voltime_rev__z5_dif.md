# r2_ps11_voltime_rev__z5_dif

-Z_5 only where |av_5| > 0.5 (control for __dif).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.53 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.88 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 27% / -2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 14.7% |
| cost-model cost a year | 6.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 1.63% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.71 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.50 | 0.43 |
| residual Sharpe after momentum and reversal | 0.53 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.74 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.12 | 0.34 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.21 |
| Sharpe, gross, best-net half-life | 0.75 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.41 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.53** | -0.15 | 0.59 | 0.42 |
| unsmoothed (h0) | 0.50 | -0.13 | -0.03 | 1.09 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.01 | -0.08 | 0.04 | 0.17 | -0.26 | -0.45 | -0.01 | -0.34 | 0.13 | 0.22 | 0.15 | 0.15 | -0.04 | 0.41 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.50 | -8.18% | 10.61% | 84.2% |
| 2 | -0.45 | 0.76 | -1.96% | 5.02% | 39.8% |
| 5 | -0.08 | 0.82 | -0.27% | 2.94% | 23.3% |
| 10 | 0.06 | 0.75 | 0.19% | 1.86% | 14.7% |
| 20 | -0.01 | 0.49 | -0.04% | 1.21% | 9.6% |
| 40 | -0.21 | 0.17 | -0.62% | 0.88% | 7.0% |
| 60 | -0.30 | 0.04 | -0.92% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | -0.03 | 0.02 | 0.06 | -0.03 | 0.01 | 0.03 | -0.01 | -0.02 | -0.02 | 0.03 | -0.06 | -0.04 | 0.08 | 0.15 | 0.09 | -0.01 | 0.02 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.99 | 0.69 | 2.21 | -0.94 | 1.71 | 0.83 |
| 2013 | 0.13 | -1.14 | -2.82 | -0.70 | -4.46 | -1.24 | -2.39 |
| 2014 | 0.01 | 0.81 | -0.47 | -0.65 | -3.58 | 0.60 | -0.35 |
| 2015 | -0.21 | -0.97 | -2.13 | -1.09 | -3.94 | -1.14 | -1.97 |
| 2016 | -0.08 | 0.08 | -1.05 | -0.37 | -2.93 | 0.24 | -0.61 |
| 2017 | 0.03 | 1.81 | 0.52 | 0.18 | -2.93 | 1.67 | 0.73 |
| 2018 | 0.17 | 0.62 | -0.64 | 2.31 | -0.46 | 0.13 | -0.79 |
| 2019 | -0.17 | 0.50 | -0.58 | 0.18 | -2.25 | 0.89 | 0.03 |
| 2020 | -0.02 | 1.68 | 1.22 | 1.11 | 0.06 | 1.69 | 1.31 |
| 2021 | 0.07 | 1.51 | 0.85 | 0.87 | -0.52 | 1.41 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 96% of the gross P&L (27% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.99% against 2.92%).
- Against the market: long side 0.98% a year (Sharpe 0.41), short side 1.94% (Sharpe 0.64; positive = its names lagged the market); long share 34%. Raw: long 8.84%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.69% | 0.42 | 0.36 |
| mid | 29% | 0.84% | 0.49 | 0.36 |
| high | 47% | 1.38% | 0.82 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.105% | -3.6% | 838 |
| ITCI@2014-01-31 | ITCI | -0.098% | -3.4% | 1584 |
| EROS@2013-11-13 | EROS | -0.096% | -3.3% | 946 |
| GPRO@2014-06-26 | GPRO | 0.093% | 3.2% | 1182 |
| INHX@2004-06-04 |  | 0.083% | 2.9% | 38 |
| SGMS@2004-01-02 | SGMS | -0.077% | -2.6% | 2517 |
| PCG@2004-01-02 | PCG | 0.074% | 2.5% | 2517 |
| CARA@2014-01-31 | CARA | 0.065% | 2.2% | 1338 |
| PCYC@2004-01-02 |  | -0.063% | -2.2% | 857 |
| AERI@2013-10-25 | AERI | 0.062% | 2.1% | 1709 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00521 | 193.5% | -1.0075% | -3.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00572 | 140.1% | 0.8014% | 2.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00868 | 78.6% | -0.6829% | -2.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00893 | 74.6% | 0.6663% | 2.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00693 | 82.0% | 0.5682% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00304 | 172.2% | 0.5229% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00383 | 134.8% | -0.5163% | -1.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01197 | -41.2% | 0.4930% | 1.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00808 | 58.5% | -0.4726% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00486 | 95.2% | -0.4631% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 83% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 2.79% against 2.68%).
- Against the market: long side 0.65% a year (Sharpe 0.18), short side 2.04% (Sharpe 0.47; positive = its names lagged the market); long share 24%. Raw: long 8.51%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.75% | 0.29 | 0.37 |
| mid | 28% | 0.76% | 0.27 | 0.36 |
| high | 44% | 1.18% | 0.47 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 |  | 0.231% | 8.6% | 234 |
| OSTK@2004-01-02 | OSTK | -0.167% | -6.2% | 780 |
| RETA@2016-05-26 | RETA | -0.156% | -5.8% | 193 |
| GME@2004-01-02 | GME | -0.148% | -5.5% | 440 |
| CONN@2004-01-02 | CONN | -0.114% | -4.3% | 410 |
| INHX@2004-06-04 | INHX | 0.110% | 4.1% | 18 |
| EXAS@2004-01-02 | EXAS | -0.103% | -3.9% | 462 |
| GTHX@2017-05-17 | GTHX | -0.103% | -3.8% | 216 |
| SGMS@2004-01-02 | SGMS | -0.101% | -3.8% | 545 |
| EROS@2013-11-13 | EROS | -0.095% | -3.6% | 290 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.02508 | 82.0% | 2.0558% | 7.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00973 | 112.4% | -1.0936% | -4.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00772 | 140.1% | 1.0822% | 4.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01228 | -84.5% | 1.0383% | 3.9% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01000 | 95.2% | -0.9522% | -3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00730 | 121.7% | 0.8887% | 3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00886 | 99.8% | 0.8843% | 3.3% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01602 | -50.2% | -0.8039% | -3.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00765 | 97.6% | 0.7468% | 2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00416 | 172.2% | -0.7157% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.03 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **9,886**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
