# r2_lc11_passenger_rev__both_gated

Contrast: as both, gated to the passengers (held 5 sessions at their last score), so the evaluator neutralises passengers among themselves.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.09 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.15 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 60% / -197% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.36 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.30 | -0.06 |
| residual Sharpe after momentum and reversal | 0.09 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.41 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.26 | 0.56 |
| P&L t-stat, gross, unsmoothed | -1.00 | -0.18 |
| Sharpe, gross, best-net half-life | 0.03 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | 0.07 |
| best-net half-life | 40 | 20 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.15 | **0.09** | 0.01 | 0.10 | 0.00 |
| unsmoothed (h0) | -0.30 | -0.33 | 0.12 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.03 | 0.02 | 0.01 | 0.03 | -0.11 | -0.04 | -0.02 | -0.09 | 0.04 | 0.05 | 0.06 | 0.04 | -0.05 | 0.03 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -0.30 | -9.60% | 7.16% | 56.9% |
| 2 | -0.74 | -0.13 | -5.42% | 4.24% | 33.6% |
| 5 | -0.33 | 0.15 | -1.89% | 2.48% | 19.7% |
| 10 | -0.32 | 0.07 | -1.47% | 1.55% | 12.3% |
| 20 | -0.28 | 0.05 | -1.05% | 0.99% | 7.8% |
| 40 | -0.26 | 0.03 | -0.80% | 0.66% | 5.2% |
| 60 | -0.35 | -0.08 | -1.03% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.02 | -0.01 | 0.02 | 0.06 | 0.03 | 0.08 | 0.00 | -0.01 | -0.00 | -0.01 | 0.01 | -0.01 | 0.02 | -0.04 | -0.00 | 0.05 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 3.49 | 2.88 | -0.14 | -1.16 | 3.57 | 3.17 |
| 2013 | -0.05 | 0.78 | 0.13 | -0.52 | -1.48 | 1.92 | 1.51 |
| 2014 | 0.24 | 0.28 | -0.30 | 0.43 | -0.73 | -0.42 | -0.88 |
| 2015 | -0.09 | 0.76 | 0.21 | -0.77 | -1.83 | -0.54 | -0.89 |
| 2016 | 0.01 | -1.43 | -2.13 | -0.12 | -1.35 | -0.27 | -0.63 |
| 2017 | 0.19 | 0.91 | 0.21 | 0.49 | -0.92 | 1.66 | 1.26 |
| 2018 | -0.10 | -0.47 | -1.09 | -0.52 | -1.63 | 0.31 | -0.07 |
| 2019 | 0.03 | 0.23 | -0.25 | -2.68 | -3.49 | 0.50 | 0.20 |
| 2020 | -0.13 | -1.25 | -1.52 | -0.93 | -1.37 | -0.90 | -1.15 |
| 2021 | -0.37 | -0.35 | -0.63 | 0.49 | -0.24 | -1.55 | -1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.15

- Top 1% of name-days: 123% of the gross P&L (60% of the absolute contributions); top 10 names: -197%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.83% against 0.83%).
- Against the market: long side 1.82% a year (Sharpe 0.35), short side -0.93% (Sharpe -0.19; positive = its names lagged the market); long share 205%. Raw: long 9.06%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -99% | -0.83% | -0.38 | 0.11 |
| mid | 56% | 0.47% | 0.13 | 0.21 |
| high | 143% | 1.19% | 0.26 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 | APHA | -0.689% | -82.6% | 81 |
| LTHM@2018-10-11 | LTHM | -0.402% | -48.2% | 322 |
| ENPH@2012-03-30 | ENPH | 0.384% | 46.0% | 403 |
| TWTR@2013-11-07 | TWTR | -0.382% | -45.8% | 1363 |
| CRSP@2016-10-19 | CRSP | 0.361% | 43.3% | 632 |
| LYFT@2019-03-29 | LYFT | -0.308% | -36.9% | 306 |
| SOLR@2008-07-24 |  | -0.299% | -35.9% | 295 |
| RCII@2004-01-02 | RCII | -0.286% | -34.3% | 2133 |
| BE@2018-07-25 | BE | -0.263% | -31.5% | 153 |
| MA@2006-05-25 | MA | 0.241% | 28.9% | 2202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.05014 | 68.6% | 3.4401% | 41.3% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.11635 | 21.1% | -2.4549% | -29.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.02517 | -92.8% | -2.3345% | -28.0% | yes |
| 2021-02-16 | APHA@2018-11-02 | APHA | -0.07256 | 28.3% | -2.0518% | -24.6% |  |
| 2020-10-05 | LTHM@2018-10-11 | LTHM | -0.11266 | 18.1% | -2.0386% | -24.5% |  |
| 2020-09-09 | WORK@2019-06-20 | WORK | -0.14219 | -13.9% | 1.9786% | 23.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01858 | 96.0% | -1.7830% | -21.4% |  |
| 2020-12-17 | MDB@2017-10-19 | MDB | -0.15818 | 10.6% | -1.6832% | -20.2% |  |
| 2020-09-14 | CLVS@2011-11-16 | CLVS | 0.10084 | 15.9% | 1.6027% | 19.2% |  |
| 2020-11-09 | LYFT@2019-03-29 | LYFT | -0.05938 | 26.3% | -1.5621% | -18.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 104% of the gross P&L (16% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.77% against -2.27%).
- Against the market: long side -0.81% a year (Sharpe -0.12), short side -1.38% (Sharpe -0.22; positive = its names lagged the market); long share 37%. Raw: long 2.28%, short -4.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.62% | -0.19 | 0.08 |
| mid | 97% | -2.19% | -0.44 | 0.15 |
| high | -24% | 0.55% | 0.09 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALEC@2019-02-07 | ALEC | 0.650% | -28.7% | 4 |
| ARO@2004-01-02 | ARO | -0.540% | 23.8% | 21 |
| UAUA@2006-02-02 | UAL | -0.467% | 20.6% | 144 |
| WEN@2004-01-02 | WEN | -0.463% | 20.4% | 74 |
| LYFT@2019-03-29 | LYFT | -0.392% | 17.3% | 25 |
| WYNN@2004-01-02 | WYNN | -0.342% | 15.1% | 179 |
| MLNX@2007-02-08 | MLNX | -0.336% | 14.8% | 70 |
| SSYS@2004-01-02 | SSYS | 0.317% | -14.0% | 116 |
| FSLR@2006-11-17 | FSLR | 0.314% | -13.9% | 88 |
| MA@2006-05-25 | MA | 0.308% | -13.6% | 211 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-23 | ARO@2004-01-02 | ARO | 0.27093 | -20.2% | -5.4778% | 24.2% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.13672 | -35.8% | 4.8971% | -21.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.05210 | -92.8% | -4.8331% | 21.4% | yes |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.07974 | 52.1% | -4.1554% | 18.4% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.10763 | 30.0% | 3.2320% | -14.3% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | 0.13672 | -23.5% | -3.2158% | 14.2% |  |
| 2021-03-24 | ALEC@2019-02-07 | ALEC | -0.22412 | -14.0% | 3.1272% | -13.8% |  |
| 2020-11-09 | LYFT@2019-03-29 | LYFT | -0.11610 | 26.3% | -3.0542% | 13.5% |  |
| 2020-03-19 | WEN@2004-01-02 | WEN | -0.07008 | 42.7% | -2.9928% | 13.2% |  |
| 2013-07-17 | UAUA@2006-02-02 | UAL | -0.30593 | 8.1% | -2.4840% | 11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **14,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
