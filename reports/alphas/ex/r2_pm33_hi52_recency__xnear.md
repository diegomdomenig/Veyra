# r2_pm33_hi52_recency__xnear

Recency with nearness (same window, as of t-6) regressed out each day.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.39 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.59 | 0.38 |
| residual Sharpe after momentum and reversal | 0.32 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.34 |
| rank IC x 100 | 0.38 | 0.28 |
| IC t-stat | 3.27 | 2.13 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.35 |
| Sharpe, gross, best-net half-life | 0.57 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.32** | 0.36 | 0.07 | 0.62 |
| unsmoothed (h0) | 0.59 | 0.32 | 0.36 | 0.07 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.05 | 0.27 | -0.08 | -0.03 | 0.13 | 0.73 | -0.10 | 0.29 | 0.04 | -0.27 | -0.26 | -0.24 | -0.22 | 0.25 | 0.60 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.59 | 0.05% | 0.95% | 7.5% |
| 2 | 0.19 | 0.59 | 0.40% | 0.59% | 4.7% |
| 5 | 0.22 | 0.57 | 0.48% | 0.48% | 3.8% |
| 10 | 0.20 | 0.52 | 0.43% | 0.42% | 3.4% |
| 20 | 0.13 | 0.42 | 0.29% | 0.37% | 3.0% |
| 40 | 0.07 | 0.33 | 0.16% | 0.34% | 2.7% |
| 60 | 0.07 | 0.32 | 0.16% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.37 | 0.37 | 0.37 | 0.35 | 0.36 | 0.37 | 0.37 | 0.36 | 0.35 | 0.35 | 0.34 | 0.35 | 0.35 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.53 | 0.66 | 1.53 | 0.66 | 1.52 | 0.98 |
| 2013 | 0.19 | -0.23 | -1.18 | -0.23 | -1.18 | -0.29 | -0.80 |
| 2014 | 0.19 | -0.07 | -0.79 | -0.07 | -0.79 | -0.23 | -0.67 |
| 2015 | 1.14 | 1.67 | 1.11 | 1.67 | 1.11 | 1.72 | 1.36 |
| 2016 | -0.19 | -0.64 | -1.20 | -0.64 | -1.20 | -0.89 | -1.25 |
| 2017 | 0.48 | 1.08 | 0.37 | 1.08 | 0.37 | 1.22 | 0.80 |
| 2018 | 0.49 | 0.31 | -0.31 | 0.31 | -0.31 | 0.15 | -0.22 |
| 2019 | 0.22 | -0.09 | -0.59 | -0.09 | -0.59 | -0.04 | -0.35 |
| 2020 | 0.13 | 0.55 | 0.18 | 0.55 | 0.18 | 0.52 | 0.28 |
| 2021 | 0.89 | 1.87 | 1.35 | 1.87 | 1.35 | 2.01 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.18% against 1.25%).
- Against the market: long side 0.66% a year (Sharpe 0.58), short side 0.60% (Sharpe 0.41; positive = its names lagged the market); long share 52%. Raw: long 8.53%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.35% | 0.38 | 0.35 |
| mid | 37% | 0.46% | 0.44 | 0.34 |
| high | 35% | 0.44% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.040% | 3.2% | 1951 |
| AXSM@2015-11-19 | AXSM | 0.033% | 2.7% | 695 |
| ZONA@2004-01-02 | RPRX | 0.032% | 2.6% | 674 |
| PTCT@2013-06-20 | PTCT | 0.028% | 2.3% | 1825 |
| CDIS@2004-01-02 | HLX | -0.027% | -2.2% | 1968 |
| CSIQ@2006-11-09 | CSIQ | 0.027% | 2.1% | 2142 |
| ACAD@2004-05-27 | ACAD | 0.027% | 2.1% | 2244 |
| OSTK@2004-01-02 | OSTK | 0.026% | 2.1% | 2181 |
| VRX@2004-01-02 | BHC | -0.025% | -2.0% | 2517 |
| ABX@2004-01-02 | GOLD | 0.024% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00140 | 193.5% | -0.2718% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1988% | 1.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00231 | 82.2% | -0.1900% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00163 | 112.4% | -0.1827% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1765% | 1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00231 | 68.6% | 0.1588% | 1.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00221 | -66.0% | 0.1457% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00096 | 146.0% | 0.1400% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00081 | 172.2% | 0.1399% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00111 | 124.5% | 0.1387% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.24 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **27,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
