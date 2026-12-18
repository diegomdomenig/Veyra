# r2_pa25_cluster_rel_rev__ctrl_e5

Control: minus the 5-session sum of e^mkt over its sd x sqrt 5 (no cluster), on the names with a cluster gap (~12).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.48 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 17.8% |
| cost-model cost a year | 5.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 1.18% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.66 |
| residual Sharpe after momentum and reversal | 0.17 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.67 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.18 | 0.18 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.64 |
| Sharpe, gross, best-net half-life | 0.73 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.03 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.17** | 0.00 | 0.92 | 0.98 |
| unsmoothed (h0) | 0.80 | 0.17 | 0.00 | 0.92 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.01 | -0.11 | 0.07 | 0.25 | -0.28 | -0.59 | -0.06 | -0.30 | 0.16 | 0.27 | 0.18 | 0.20 | -0.04 | 0.57 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.80 | -5.09% | 7.59% | 60.3% |
| 2 | -0.51 | 0.77 | -1.77% | 4.19% | 33.3% |
| 5 | -0.17 | 0.75 | -0.59% | 2.99% | 23.7% |
| 10 | 0.04 | 0.73 | 0.14% | 2.24% | 17.8% |
| 20 | 0.00 | 0.50 | 0.00% | 1.66% | 13.1% |
| 40 | -0.13 | 0.23 | -0.54% | 1.25% | 9.9% |
| 60 | -0.22 | 0.08 | -0.98% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | -0.01 | -0.06 | -0.09 | -0.12 | -0.07 | -0.02 | 0.03 | 0.05 | 0.03 | 0.00 | -0.05 | -0.09 | -0.04 | 0.06 | -0.04 | -0.07 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.29 | -2.71 | 2.29 | -2.71 | 1.79 | 0.64 |
| 2013 | 0.42 | 2.44 | -3.18 | 2.44 | -3.18 | 0.22 | -1.16 |
| 2014 | -0.27 | -0.53 | -4.09 | -0.53 | -4.09 | -0.36 | -1.28 |
| 2015 | -0.27 | 0.15 | -3.20 | 0.15 | -3.20 | -0.67 | -1.48 |
| 2016 | -0.50 | -0.72 | -4.10 | -0.72 | -4.10 | 1.34 | 0.40 |
| 2017 | 0.12 | 0.77 | -3.54 | 0.77 | -3.54 | 1.21 | 0.09 |
| 2018 | 0.20 | 1.24 | -2.57 | 1.24 | -2.57 | -0.06 | -1.08 |
| 2019 | -0.53 | -0.87 | -4.28 | -0.87 | -4.28 | 1.73 | 0.77 |
| 2020 | 0.73 | 2.04 | 1.06 | 2.04 | 1.06 | 1.03 | 0.71 |
| 2021 | 0.15 | 1.03 | -0.90 | 1.03 | -0.90 | 1.46 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.79% against 2.76%).
- Against the market: long side 1.42% a year (Sharpe 0.80), short side 1.34% (Sharpe 0.76; positive = its names lagged the market); long share 51%. Raw: long 9.30%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.52% | 0.41 | 0.34 |
| mid | 43% | 1.20% | 0.87 | 0.34 |
| high | 38% | 1.04% | 0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -1.4% | 2279 |
| CWEI@2004-01-02 |  | -0.039% | -1.4% | 1338 |
| HOLI@2008-08-01 | HOLI | 0.031% | 1.1% | 2369 |
| MXWL@2004-01-02 | MXWL | -0.030% | -1.1% | 880 |
| TEX@2004-01-02 | TEX | 0.029% | 1.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.0% | 1501 |
| VECO@2004-01-02 | VECO | 0.027% | 1.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.027% | -1.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.027% | 1.0% | 1381 |
| CHRS@2014-11-06 | CHRS | 0.026% | 1.0% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2207% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00123 | 119.6% | 0.1470% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1338% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00148 | 81.1% | -0.1200% | -0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1198% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00104 | 109.7% | 0.1144% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1027% | -0.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00123 | 82.0% | 0.1010% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00096 | 99.8% | 0.0961% | 0.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00107 | 88.3% | 0.0947% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.02 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **45,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
