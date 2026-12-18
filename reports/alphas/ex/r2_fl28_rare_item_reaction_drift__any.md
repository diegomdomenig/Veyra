# r2_fl28_rare_item_reaction_drift__any

FL28 control: +1 for every non-earnings 8-K (rarity and reaction ignored), held sessions t0+1 .. t0+10: is there a filing effect at all?.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.93** |
| Sharpe, gross, unsmoothed | -0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.86 / -0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.92 / -0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 12% / -11% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.87 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -3.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.32 |
| Sharpe, net, traded one session later | -1.77 |
| Sharpe, net of the cost model ($100M) | -2.27 |
| annual return, net of 5 bps | -2.61% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.31% / -0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.93 | -0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.93 | -0.83 |
| residual Sharpe after momentum and reversal | -0.86 | -0.82 |
| Sharpe, gross, returns clipped at ±30% | -0.92 | -0.83 |
| rank IC x 100 | -0.19 | -0.22 |
| IC t-stat | -2.87 | -3.13 |
| P&L t-stat, gross, unsmoothed | -3.21 | -2.96 |
| Sharpe, gross, best-net half-life | -1.26 | -0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.77 | -1.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.93 | **-0.86** | -0.03 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.93 | -0.86 | -0.03 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | -0.22 | -0.09 | 0.10 | 0.08 | -0.37 | -0.06 | -0.32 | 0.03 | 0.25 | 0.27 | 0.21 | 0.37 | -0.21 | 0.31 | -2.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | -0.93 | -3.52% | 2.28% | 18.1% |
| 2 | -2.94 | -1.06 | -3.17% | 1.77% | 14.1% |
| 5 | -2.80 | -1.26 | -3.12% | 1.47% | 11.6% |
| 10 | -2.58 | -1.39 | -3.05% | 1.16% | 9.2% |
| 20 | -2.30 | -1.43 | -2.96% | 0.86% | 6.8% |
| 40 | -1.96 | -1.35 | -2.76% | 0.61% | 4.9% |
| 60 | -1.77 | -1.26 | -2.61% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.16 | -0.14 | -0.11 | -0.06 | -0.10 | -0.05 | -0.07 | -0.10 | -0.06 | -0.08 | -0.05 | -0.08 | -0.14 | -0.16 | -0.13 | -0.14 | -0.13 | -0.12 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.17 | -2.48 | 0.17 | -2.48 | -0.40 | -1.01 |
| 2013 | 0.02 | -1.45 | -4.49 | -1.45 | -4.49 | -1.24 | -1.97 |
| 2014 | -0.36 | -0.91 | -3.84 | -0.91 | -3.84 | -1.13 | -1.72 |
| 2015 | -0.46 | -1.27 | -3.84 | -1.27 | -3.84 | -1.76 | -2.34 |
| 2016 | -0.13 | -0.87 | -3.54 | -0.87 | -3.54 | -0.70 | -1.25 |
| 2017 | 0.09 | -0.61 | -3.43 | -0.61 | -3.43 | -3.22 | -3.92 |
| 2018 | -0.47 | -1.81 | -4.44 | -1.81 | -4.44 | -2.75 | -3.31 |
| 2019 | -0.09 | -1.42 | -3.94 | -1.42 | -3.94 | -0.99 | -1.57 |
| 2020 | -0.15 | -1.45 | -3.05 | -1.45 | -3.05 | -1.63 | -1.99 |
| 2021 | -0.48 | 0.13 | -1.90 | 0.13 | -1.90 | -0.01 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.93

- Top 1% of name-days: -72% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.92 (return a year -0.93% against -0.99%).
- Against the market: long side -0.56% a year (Sharpe -0.61), short side -0.40% (Sharpe -0.81; positive = its names lagged the market); long share 58%. Raw: long 7.28%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.24% | -0.37 | 0.31 |
| mid | 71% | -0.70% | -1.01 | 0.33 |
| high | 5% | -0.05% | -0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.041% | 4.1% | 1868 |
| MGNX@2013-10-10 | MGNX | 0.033% | -3.4% | 1742 |
| PATK@2004-01-02 | PATK | 0.032% | -3.3% | 1491 |
| AAOI@2013-09-26 | AAOI | -0.032% | 3.2% | 1553 |
| NAV@2004-01-02 |  | 0.031% | -3.1% | 2411 |
| PRTA@2012-12-21 | PRTA | 0.028% | -2.9% | 1911 |
| FOLD@2007-05-31 | FOLD | 0.028% | -2.9% | 1783 |
| ACTG@2004-01-02 | ACTG | -0.028% | 2.9% | 1007 |
| GME@2004-01-02 | GME | 0.027% | -2.8% | 2285 |
| AXSM@2015-11-19 | AXSM | 0.027% | -2.7% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2334% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00096 | 172.2% | 0.1648% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1635% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1462% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00094 | 134.8% | 0.1273% | -1.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00120 | 103.9% | 0.1243% | -1.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00149 | 81.4% | 0.1214% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00042 | 281.1% | -0.1173% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00143 | -81.2% | -0.1164% | 1.2% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00130 | 87.0% | 0.1132% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.24 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **23,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
