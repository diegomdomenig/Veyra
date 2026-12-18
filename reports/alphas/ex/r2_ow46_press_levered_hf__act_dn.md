# r2_ow46_press_levered_hf__act_dn

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; control: ACT pressure, only sessions after a falling market.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 16% / 0% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 3.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.86% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.65 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 1.04 | 0.62 |
| residual Sharpe after momentum and reversal | 1.14 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.67 |
| rank IC x 100 | 0.51 | 0.71 |
| IC t-stat | 3.16 | 2.63 |
| P&L t-stat, gross, unsmoothed | 2.96 | 1.99 |
| Sharpe, gross, best-net half-life | 0.68 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.23 |
| best-net half-life | 20 | 5 |
| style R² | 0.08 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.14** | -0.02 | -0.05 | 0.01 |
| unsmoothed (h0) | 1.04 | 1.14 | -0.02 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | 0.07 | 0.03 | -0.08 | 0.02 | 0.16 | 0.07 | 0.05 | 0.08 | -0.07 | -0.14 | -0.14 | -0.13 | 0.07 | 0.08 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 1.04 | -1.66% | 3.46% | 27.5% |
| 2 | -0.07 | 0.83 | -0.16% | 1.87% | 14.8% |
| 5 | 0.32 | 0.97 | 0.79% | 1.42% | 11.3% |
| 10 | 0.34 | 0.81 | 0.85% | 0.97% | 7.7% |
| 20 | 0.36 | 0.68 | 0.91% | 0.58% | 4.6% |
| 40 | 0.31 | 0.61 | 0.76% | 0.47% | 3.7% |
| 60 | 0.27 | 0.56 | 0.63% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.49 | 0.23 | 0.45 | 0.36 | 0.20 | 0.09 | 0.08 | -0.04 | 0.27 | 0.24 | 0.21 | 0.41 | 0.27 | 0.21 | 0.29 | 0.17 | 0.24 | 0.19 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.48 | -2.55 | 0.48 | -2.55 | 0.48 | -0.08 |
| 2013 | -0.05 | -0.15 | -3.32 | -0.15 | -3.32 | -0.17 | -0.80 |
| 2014 | 1.48 | 2.60 | -0.25 | 2.60 | -0.25 | 1.76 | 1.36 |
| 2015 | 0.70 | 1.84 | -0.25 | 1.84 | -0.25 | 2.30 | 1.92 |
| 2016 | 0.15 | 1.11 | -0.51 | 1.11 | -0.51 | 1.08 | 0.79 |
| 2017 | -0.27 | -0.01 | -3.14 | -0.01 | -3.14 | 0.43 | 0.01 |
| 2018 | 0.55 | 0.78 | -1.14 | 0.78 | -1.14 | 0.87 | 0.45 |
| 2019 | 0.69 | 1.11 | -0.99 | 1.11 | -0.99 | -0.48 | -0.85 |
| 2020 | 0.85 | 0.82 | -0.16 | 0.82 | -0.16 | 1.68 | 1.50 |
| 2021 | 0.42 | 1.54 | -0.22 | 1.54 | -0.22 | -1.47 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 48% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.92% against 1.91%).
- Against the market: long side 0.95% a year (Sharpe 0.81), short side 0.96% (Sharpe 0.69; positive = its names lagged the market); long share 50%. Raw: long 4.50%, short -2.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.54% | 0.55 | 0.15 |
| mid | 41% | 0.78% | 0.84 | 0.13 |
| high | 31% | 0.59% | 0.80 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACHN@2006-10-26 |  | 0.040% | 2.1% | 439 |
| LPI@2011-12-15 | LPI | -0.034% | -1.8% | 646 |
| ZONA@2004-01-02 | RPRX | -0.032% | -1.7% | 290 |
| TSRO@2012-06-28 | TSRO | -0.032% | -1.7% | 576 |
| OPK@2007-06-13 | OPK | 0.031% | 1.7% | 520 |
| GEVA@2011-11-04 | GEVA | -0.031% | -1.6% | 246 |
| KPTI@2013-11-06 | KPTI | -0.031% | -1.6% | 667 |
| TKMR@2010-11-15 | ABUS | 0.030% | 1.6% | 213 |
| TLRY@2018-07-19 | TLRY | 0.030% | 1.6% | 216 |
| OMER@2009-10-08 | OMER | 0.030% | 1.6% | 688 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00302 | 85.3% | -0.2578% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00198 | 112.2% | -0.2224% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00198 | 108.0% | -0.2142% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00169 | 121.7% | -0.2052% | -1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00201 | 101.1% | -0.2032% | -1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00223 | 83.0% | 0.1848% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00241 | 70.5% | -0.1700% | -0.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00202 | -82.8% | -0.1672% | -0.9% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00180 | 92.4% | -0.1662% | -0.9% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00280 | -55.6% | -0.1555% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.68 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **42,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
