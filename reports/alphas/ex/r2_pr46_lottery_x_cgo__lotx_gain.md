# r2_pr46_lottery_x_cgo__lotx_gain

Minus (Lot ⟂ 5- and 21-session returns) among CGO above the median.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 11% / 34% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.81% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.11 |
| residual Sharpe after momentum and reversal | 0.19 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.16 |
| rank IC x 100 | 0.18 | 0.33 |
| IC t-stat | 3.48 | 3.67 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.33 |
| Sharpe, gross, best-net half-life | -0.15 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.40 |
| best-net half-life | 60 | 20 |
| style R² | 0.23 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.19** | -0.09 | 0.12 | 0.14 |
| unsmoothed (h0) | 0.30 | 0.19 | -0.09 | 0.12 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | -0.02 | 0.03 | -0.05 | 0.00 | -0.39 | 0.04 | -0.08 | -0.12 | 0.24 | 0.16 | 0.13 | 0.09 | -0.15 | 0.23 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.30 | -2.38% | 2.62% | 20.8% |
| 2 | -0.86 | 0.19 | -1.30% | 1.33% | 10.6% |
| 5 | -0.70 | 0.12 | -1.00% | 0.92% | 7.3% |
| 10 | -0.63 | 0.04 | -0.87% | 0.68% | 5.4% |
| 20 | -0.60 | -0.05 | -0.81% | 0.49% | 3.9% |
| 40 | -0.61 | -0.13 | -0.80% | 0.38% | 3.0% |
| 60 | -0.59 | -0.15 | -0.78% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.17 | 0.18 | 0.16 | 0.15 | 0.15 | 0.13 | 0.13 | 0.10 | 0.06 | 0.06 | 0.08 | 0.07 | 0.07 | 0.05 | 0.06 | 0.06 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -1.52 | -4.39 | -1.52 | -4.39 | -0.60 | -1.19 |
| 2013 | 0.08 | -0.73 | -3.47 | -0.73 | -3.47 | -2.46 | -3.06 |
| 2014 | 0.31 | 1.50 | -1.19 | 1.50 | -1.19 | 0.68 | 0.10 |
| 2015 | 0.03 | -0.23 | -2.55 | -0.23 | -2.55 | 0.08 | -0.38 |
| 2016 | 0.50 | 2.52 | 0.26 | 2.52 | 0.26 | 1.52 | 0.95 |
| 2017 | 0.19 | -0.76 | -3.14 | -0.76 | -3.14 | -0.56 | -1.15 |
| 2018 | 0.02 | -0.01 | -2.28 | -0.01 | -2.28 | 0.43 | -0.09 |
| 2019 | 0.13 | -0.57 | -2.75 | -0.57 | -2.75 | -0.65 | -1.13 |
| 2020 | 0.17 | 1.21 | 0.31 | 1.21 | 0.31 | 0.14 | -0.15 |
| 2021 | 0.27 | -0.02 | -1.68 | -0.02 | -1.68 | -0.57 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -2% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.44% against 0.49%).
- Against the market: long side 0.23% a year (Sharpe 0.10), short side 0.25% (Sharpe 0.09; positive = its names lagged the market); long share 48%. Raw: long 8.11%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.05% | 0.05 | 0.30 |
| mid | 84% | 0.41% | 0.44 | 0.33 |
| high | 7% | 0.03% | 0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.083% | 16.9% | 774 |
| SPWRA@2008-09-30 | SPWR | 0.065% | 13.2% | 887 |
| STRP@2013-08-01 | STRP | 0.047% | 9.7% | 257 |
| NVAX@2004-01-02 | NVAX | 0.042% | 8.7% | 622 |
| SM@2004-01-02 | SM | 0.039% | 8.0% | 861 |
| GNRC@2010-02-11 | GNRC | -0.038% | -7.7% | 1717 |
| ACAD@2004-05-27 | ACAD | 0.038% | 7.7% | 1014 |
| LOGI@2004-01-02 | LOGI | -0.037% | -7.6% | 2005 |
| LNG@2004-01-02 | LNG | -0.037% | -7.6% | 1615 |
| CREE@2004-01-02 | WOLF | -0.037% | -7.6% | 1214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00260 | 134.8% | 0.3504% | 7.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00299 | 92.7% | 0.2775% | 5.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00262 | 95.2% | 0.2499% | 5.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00214 | 92.4% | 0.1973% | 4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1766% | -3.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00178 | 98.0% | -0.1741% | -3.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00349 | -49.7% | -0.1733% | -3.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00324 | 51.1% | 0.1655% | 3.4% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00327 | 48.9% | 0.1597% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1588% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.16 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **28,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
