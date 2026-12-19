# r2_ps34_cvwap_run__dp

Main with each day's c weighted by dollar pressure, clip(1 + av, 0, 3).

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.27 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 17.4% |
| cost-model cost a year | 5.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 0.75% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.02 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.19 | 0.91 |
| residual Sharpe after momentum and reversal | 1.02 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.05 |
| rank IC x 100 | 0.10 | 0.16 |
| IC t-stat | 0.95 | 1.15 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.33 |
| Sharpe, gross, best-net half-life | 0.95 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.48 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.23 | **1.02** | -0.02 | 0.46 | 0.61 |
| unsmoothed (h0) | 1.19 | 0.93 | -0.01 | 0.46 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.26 | 0.05 | -0.10 | 0.05 | 0.30 | -0.20 | -0.57 | -0.10 | -0.18 | 0.12 | 0.22 | 0.18 | 0.16 | -0.02 | 0.48 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.32 | 1.19 | -5.24% | 7.68% | 60.9% |
| 2 | -0.78 | 1.23 | -1.74% | 4.24% | 33.7% |
| 5 | -0.31 | 1.13 | -0.70% | 2.97% | 23.6% |
| 10 | -0.13 | 0.95 | -0.30% | 2.19% | 17.4% |
| 20 | -0.13 | 0.65 | -0.32% | 1.59% | 12.6% |
| 40 | -0.20 | 0.37 | -0.49% | 1.16% | 9.2% |
| 60 | -0.25 | 0.22 | -0.65% | 0.99% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.16 | 0.10 | 0.00 | 0.02 | 0.01 | -0.08 | 0.04 | 0.02 | 0.11 | 0.20 | 0.13 | 0.08 | 0.05 | 0.03 | -0.05 | -0.13 | -0.12 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.10 | -2.28 | 1.96 | -3.86 | 1.81 | 0.05 |
| 2013 | 0.33 | 2.09 | -1.91 | 2.82 | -4.25 | 0.80 | -1.28 |
| 2014 | -0.14 | 0.95 | -1.70 | -0.14 | -4.98 | 0.12 | -1.22 |
| 2015 | 0.42 | 1.58 | -0.96 | 2.16 | -2.55 | 0.39 | -0.83 |
| 2016 | -0.23 | 0.60 | -2.10 | 0.65 | -3.81 | 0.54 | -0.93 |
| 2017 | 0.35 | 1.13 | -1.93 | 1.28 | -4.45 | 0.42 | -1.04 |
| 2018 | -0.03 | -0.54 | -3.80 | 0.33 | -5.20 | -0.78 | -2.28 |
| 2019 | -0.38 | 0.78 | -2.01 | -0.59 | -5.84 | 1.94 | 0.61 |
| 2020 | 0.57 | 2.08 | 1.14 | 2.49 | 0.89 | 1.60 | 1.05 |
| 2021 | -0.12 | 2.30 | 0.49 | 1.00 | -2.11 | 2.15 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.23

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.74% against 2.75%).
- Against the market: long side 1.71% a year (Sharpe 1.42), short side 1.04% (Sharpe 0.89; positive = its names lagged the market); long share 62%. Raw: long 9.58%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.70% | 0.66 | 0.34 |
| mid | 44% | 1.20% | 1.11 | 0.34 |
| high | 31% | 0.86% | 0.86 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.043% | -1.6% | 2010 |
| PCR@2004-01-02 | TPC | 0.039% | 1.4% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.034% | -1.2% | 691 |
| WRLD@2004-01-02 | WRLD | 0.033% | 1.2% | 2517 |
| CZR@2012-02-08 |  | -0.033% | -1.2% | 1819 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.2% | 2323 |
| ECPG@2004-01-02 | ECPG | 0.029% | 1.1% | 2517 |
| SIG@2004-11-16 | SIG | 0.028% | 1.0% | 2517 |
| WATT@2014-03-28 | WATT | 0.028% | 1.0% | 665 |
| BOFI@2005-03-15 | AX | 0.027% | 1.0% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00151 | 281.1% | -0.4240% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2191% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00112 | 170.8% | 0.1908% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1681% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1489% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1477% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00169 | 81.1% | -0.1367% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00120 | 112.4% | -0.1344% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1247% | -0.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00120 | 101.1% | 0.1215% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.19

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.67% against 2.69%).
- Against the market: long side 1.58% a year (Sharpe 1.31), short side 1.11% (Sharpe 0.92; positive = its names lagged the market); long share 59%. Raw: long 9.46%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.78% | 0.75 | 0.34 |
| mid | 45% | 1.20% | 1.11 | 0.34 |
| high | 26% | 0.71% | 0.72 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.039% | 1.5% | 2517 |
| WATT@2014-03-28 | WATT | 0.030% | 1.1% | 665 |
| CZR@2012-02-08 |  | -0.030% | -1.1% | 1815 |
| CCXI@2012-02-08 | CCXI | 0.028% | 1.0% | 478 |
| FLXN@2014-02-12 |  | 0.027% | 1.0% | 1227 |
| GME@2004-01-02 | GME | -0.027% | -1.0% | 2277 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.0% | 2009 |
| WRLD@2004-01-02 | WRLD | 0.027% | 1.0% | 2517 |
| PETD@2004-01-02 | PDCE | 0.026% | 1.0% | 2517 |
| BOFI@2005-03-15 | AX | 0.026% | 1.0% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2790% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00133 | 134.8% | 0.1795% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1725% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1682% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1573% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1409% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1404% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1359% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1340% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1271% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.25 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **81,111**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
