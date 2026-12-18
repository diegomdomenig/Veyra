# r2_sh3_svr_band_decomposition__slow_own

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band divided by the stock's own 126-session sd of daily q*.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.54 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 0.85 |
| residual Sharpe after momentum and reversal | 1.01 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 0.94 |
| rank IC x 100 | 0.02 | 0.08 |
| IC t-stat | 0.34 | 0.91 |
| P&L t-stat, gross, unsmoothed | 3.54 | 2.63 |
| Sharpe, gross, best-net half-life | 1.07 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.38 |
| best-net half-life | 20 | 20 |
| style R² | 0.10 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.01** | 0.03 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.16 | 1.01 | 0.03 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.04 | 0.04 | -0.02 | 0.02 | 0.11 | 0.05 | -0.17 | -0.11 | 0.10 | -0.06 | 0.03 | -0.05 | 0.04 | 0.06 | 0.10 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 1.16 | 0.46% | 0.78% | 6.2% |
| 2 | 0.49 | 1.09 | 0.63% | 0.51% | 4.1% |
| 5 | 0.54 | 1.08 | 0.67% | 0.43% | 3.4% |
| 10 | 0.56 | 1.07 | 0.70% | 0.38% | 3.0% |
| 20 | 0.59 | 1.07 | 0.73% | 0.33% | 2.7% |
| 40 | 0.59 | 1.04 | 0.72% | 0.30% | 2.4% |
| 60 | 0.56 | 1.00 | 0.68% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.99 | 0.86 | 1.99 | 0.86 | 2.02 | 1.45 |
| 2013 | 0.09 | 0.70 | -0.50 | 0.70 | -0.50 | -0.06 | -0.67 |
| 2014 | 0.53 | 2.67 | 1.62 | 2.67 | 1.62 | 1.61 | 1.04 |
| 2015 | -0.34 | -0.87 | -1.84 | -0.87 | -1.84 | -1.21 | -1.79 |
| 2016 | 0.16 | 2.23 | 1.37 | 2.23 | 1.37 | 2.30 | 1.81 |
| 2017 | 0.08 | 2.43 | 1.54 | 2.43 | 1.54 | 2.44 | 1.93 |
| 2018 | -0.11 | 0.77 | -0.10 | 0.77 | -0.10 | 0.60 | 0.08 |
| 2019 | -0.10 | 0.62 | -0.21 | 0.62 | -0.21 | 1.23 | 0.71 |
| 2020 | 0.02 | 0.34 | -0.10 | 0.34 | -0.10 | 0.22 | -0.11 |
| 2021 | -0.17 | 2.00 | 1.30 | 2.00 | 1.30 | 2.17 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 35% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 1.60% against 1.49%).
- Against the market: long side 0.67% a year (Sharpe 0.96), short side 0.83% (Sharpe 1.20; positive = its names lagged the market); long share 45%. Raw: long 8.53%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.04 | 0.32 |
| mid | 47% | 0.70% | 0.83 | 0.34 |
| high | 55% | 0.82% | 1.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.034% | 2.3% | 1340 |
| CLR@2007-05-15 | CLR | -0.034% | -2.3% | 2517 |
| IMMU@2004-01-02 |  | 0.034% | 2.3% | 926 |
| DDS@2004-01-02 | DDS | 0.029% | 1.9% | 2517 |
| CD@2004-01-02 | CAR | -0.027% | -1.8% | 2517 |
| X@2004-01-02 | X | 0.026% | 1.8% | 2517 |
| APPY@2007-08-28 | RIOT | 0.025% | 1.7% | 439 |
| AGIO@2013-07-24 | AGIO | 0.024% | 1.6% | 1868 |
| OMI@2004-01-02 | OMI | 0.024% | 1.6% | 2367 |
| PAMT@2012-03-22 | HEAR | 0.024% | 1.6% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1982% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1800% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1725% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1584% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00102 | 145.0% | -0.1477% | -1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00133 | 109.7% | -0.1463% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00051 | 281.1% | -0.1429% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00095 | 121.7% | -0.1151% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1147% | -0.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00122 | -92.8% | -0.1135% | -0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.06 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **24,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
