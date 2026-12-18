# r2_pa25_cluster_rel_rev__sum5_c3

(b) with clusters cut to about n / 3 (groups of 2 or more).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.15 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.73% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.88 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.88 |
| residual Sharpe after momentum and reversal | 0.88 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.91 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.42 | 0.33 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.04 |
| Sharpe, gross, best-net half-life | 0.76 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **0.88** | -0.09 | 0.46 | 0.62 |
| unsmoothed (h0) | 1.05 | 0.83 | -0.00 | 0.54 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | -0.01 | -0.11 | 0.06 | 0.26 | -0.44 | -0.48 | -0.13 | -0.32 | 0.21 | 0.31 | 0.20 | 0.23 | -0.08 | 0.58 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | 1.05 | -5.43% | 7.49% | 59.4% |
| 2 | -0.95 | 1.07 | -2.11% | 4.24% | 33.6% |
| 5 | -0.41 | 1.07 | -0.91% | 3.05% | 24.2% |
| 10 | -0.15 | 0.98 | -0.33% | 2.32% | 18.4% |
| 20 | -0.05 | 0.76 | -0.12% | 1.70% | 13.5% |
| 40 | -0.08 | 0.50 | -0.21% | 1.26% | 10.0% |
| 60 | -0.13 | 0.35 | -0.37% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.05 | 0.00 | -0.01 | -0.06 | -0.02 | 0.02 | 0.00 | 0.02 | 0.06 | 0.02 | 0.02 | 0.00 | 0.01 | 0.03 | -0.07 | -0.14 | -0.15 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.23 | -0.22 | 3.20 | -3.92 | 2.61 | 1.53 |
| 2013 | 0.26 | 0.82 | -2.11 | 2.74 | -5.74 | -0.32 | -1.63 |
| 2014 | -0.24 | -0.26 | -2.20 | -0.83 | -6.04 | -0.84 | -1.74 |
| 2015 | -0.06 | -0.02 | -1.90 | 1.02 | -4.38 | -0.99 | -1.86 |
| 2016 | -0.24 | 1.19 | -0.92 | -0.12 | -5.62 | 2.08 | 1.01 |
| 2017 | 0.13 | 1.33 | -1.19 | 1.42 | -5.54 | 0.69 | -0.53 |
| 2018 | 0.17 | 1.26 | -1.26 | 1.94 | -4.28 | -0.04 | -1.19 |
| 2019 | -0.37 | 0.84 | -1.17 | -0.61 | -5.85 | 1.49 | 0.48 |
| 2020 | 0.29 | 1.85 | 1.18 | 2.03 | 0.55 | 1.43 | 1.02 |
| 2021 | 0.06 | 1.80 | 0.43 | 1.26 | -2.02 | 1.28 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.47% against 2.39%).
- Against the market: long side 1.30% a year (Sharpe 1.07), short side 1.09% (Sharpe 0.94; positive = its names lagged the market); long share 55%. Raw: long 9.18%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.33% | 0.34 | 0.33 |
| mid | 46% | 1.09% | 1.09 | 0.33 |
| high | 41% | 0.97% | 1.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.061% | -2.6% | 1970 |
| UAUA@2006-02-02 | UAL | 0.031% | 1.3% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.2% | 1479 |
| NVTL@2004-01-02 | INSG | -0.028% | -1.2% | 384 |
| BTE@2006-03-27 | BTE | -0.028% | -1.2% | 873 |
| CRZO@2004-01-02 |  | 0.028% | 1.2% | 2002 |
| VECO@2004-01-02 | VECO | 0.028% | 1.2% | 2313 |
| PCR@2004-01-02 | TPC | 0.028% | 1.2% | 2506 |
| WLT@2004-01-02 | WLT | -0.028% | -1.2% | 667 |
| HA@2004-01-02 | HA | -0.027% | -1.2% | 2104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00200 | 281.1% | -0.5628% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00124 | 171.6% | 0.2135% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2040% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00124 | 120.1% | -0.1487% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1396% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1359% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00078 | 172.2% | 0.1350% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00108 | 124.5% | 0.1347% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00168 | 74.6% | 0.1250% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00112 | 109.7% | 0.1230% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.27% against 2.31%).
- Against the market: long side 1.18% a year (Sharpe 0.99), short side 1.13% (Sharpe 1.02; positive = its names lagged the market); long share 51%. Raw: long 9.06%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.77% | 0.81 | 0.33 |
| mid | 34% | 0.78% | 0.79 | 0.33 |
| high | 33% | 0.76% | 0.87 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.047% | -2.1% | 1941 |
| MGNX@2013-10-10 | MGNX | 0.041% | 1.8% | 1459 |
| GME@2004-01-02 | GME | -0.030% | -1.3% | 2106 |
| UAUA@2006-02-02 | UAL | 0.027% | 1.2% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 1.1% | 1260 |
| VECO@2004-01-02 | VECO | 0.026% | 1.1% | 2223 |
| GIII@2004-01-02 | GIII | 0.026% | 1.1% | 2475 |
| SCSS@2004-01-02 | SNBR | 0.025% | 1.1% | 2517 |
| SNTA@2007-02-06 | MDGL | -0.025% | -1.1% | 1146 |
| PAAS@2004-01-02 | PAAS | 0.025% | 1.1% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2733% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 230.9% | 0.2528% | 1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00120 | 109.7% | 0.1313% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1188% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1167% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00084 | 124.5% | 0.1045% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00080 | 130.0% | 0.1043% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00085 | 121.7% | 0.1031% | 0.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00117 | 78.7% | -0.0920% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00046 | 193.5% | 0.0881% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.01 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **46,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
