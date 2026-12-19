# r2_pa57_ll_big_small_ind__1530_mkt

PA57 at 15:30 (leaders' residual of t-1 plus close of t-1 to 15:30 of t), market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 11% / 29% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.74 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -2.27 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 12.2% |
| cost-model cost a year | 5.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.93.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.44 |
| residual Sharpe after momentum and reversal | 0.45 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.44 |
| rank IC x 100 | 0.07 | 0.11 |
| IC t-stat | 0.64 | 0.87 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.24 |
| Sharpe, gross, best-net half-life | 0.27 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.45** | -0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.45 | -0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.06 | 0.03 | -0.02 | -0.02 | 0.23 | 0.08 | 0.13 | 0.10 | -0.17 | -0.13 | -0.10 | -0.06 | 0.14 | 0.10 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.74 | 0.38 | -10.38% | 10.97% | 87.0% |
| 2 | -3.26 | 0.06 | -7.56% | 7.44% | 59.0% |
| 5 | -2.37 | -0.04 | -5.49% | 5.14% | 40.8% |
| 10 | -1.74 | -0.03 | -4.05% | 3.72% | 29.5% |
| 20 | -1.24 | 0.03 | -2.83% | 2.64% | 20.9% |
| 40 | -0.79 | 0.16 | -1.75% | 1.86% | 14.8% |
| 60 | -0.53 | 0.27 | -1.18% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.08 | -0.00 | 0.14 | -0.04 | -0.16 | -0.14 | -0.05 | 0.06 | 0.13 | 0.16 | 0.00 | -0.15 | 0.09 | 0.14 | 0.06 | -0.10 | -0.18 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.78 | -7.74 | -0.78 | -7.74 | 2.21 | 1.33 |
| 2013 | -0.25 | -0.74 | -10.39 | -0.74 | -10.39 | 0.73 | -0.54 |
| 2014 | -0.09 | 0.13 | -6.91 | 0.13 | -6.91 | 0.10 | -0.64 |
| 2015 | -0.07 | 0.07 | -6.19 | 0.07 | -6.19 | -0.90 | -1.84 |
| 2016 | -0.21 | -1.24 | -6.70 | -1.24 | -6.70 | -0.51 | -1.53 |
| 2017 | 0.10 | -0.98 | -7.71 | -0.98 | -7.71 | 0.42 | -0.53 |
| 2018 | 0.24 | 0.42 | -5.64 | 0.42 | -5.64 | 0.00 | -0.84 |
| 2019 | 0.28 | 1.08 | -5.17 | 1.08 | -5.17 | 0.45 | -0.25 |
| 2020 | 0.50 | 1.66 | -0.82 | 1.66 | -0.82 | 0.20 | -0.26 |
| 2021 | 0.41 | 1.94 | -3.57 | 1.94 | -3.57 | 0.18 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 102% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.73% against 0.83%).
- Against the market: long side 0.69% a year (Sharpe 0.40), short side 0.14% (Sharpe 0.08; positive = its names lagged the market); long share 83%. Raw: long 8.57%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.53% | 0.38 | 0.48 |
| mid | 21% | 0.18% | 0.14 | 0.43 |
| high | 15% | 0.13% | 0.24 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.049% | 5.9% | 1347 |
| ERI@2014-09-22 | CZR | 0.046% | 5.5% | 683 |
| HRTX@2014-01-23 | HRTX | -0.044% | -5.3% | 1489 |
| XHR@2015-02-04 | XHR | 0.039% | 4.7% | 1364 |
| FOLD@2007-05-31 | FOLD | 0.038% | 4.6% | 1652 |
| DK@2006-05-04 | DK | 0.038% | 4.6% | 2452 |
| AIMT@2015-08-06 | AIMT | 0.037% | 4.5% | 772 |
| DENN@2005-05-10 | DENN | 0.037% | 4.5% | 1635 |
| KSS@2004-01-02 | KSS | -0.035% | -4.3% | 2143 |
| GRA@2004-01-02 |  | 0.035% | 4.2% | 2441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00163 | 193.5% | 0.3163% | 3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00164 | 170.8% | -0.2795% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2098% | 2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00155 | 130.4% | -0.2024% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00122 | 151.2% | 0.1839% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1777% | 2.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00183 | 96.0% | -0.1756% | -2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00148 | 114.4% | 0.1689% | 2.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00187 | 86.9% | -0.1623% | -2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00129 | 124.5% | 0.1605% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.03 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **85,661**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
