# r2_pa37_small_vs_large_twin__both

PA37 on both tiers: tier-S stocks as PA37, tier-L stocks against a replica of other tier-L names (__ctrl_large).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.72 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.02 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.77% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.85 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.85 |
| residual Sharpe after momentum and reversal | 0.72 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.86 |
| rank IC x 100 | 0.01 | 0.00 |
| IC t-stat | 0.11 | 0.03 |
| P&L t-stat, gross, unsmoothed | 2.24 | 2.10 |
| Sharpe, gross, best-net half-life | 0.64 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **0.72** | -0.05 | 0.65 | 0.80 |
| unsmoothed (h0) | 0.95 | 0.79 | -0.01 | 0.69 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | -0.02 | -0.11 | 0.08 | 0.21 | -0.50 | -0.42 | -0.15 | -0.36 | 0.24 | 0.32 | 0.22 | 0.24 | -0.11 | 0.59 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 0.95 | -5.29% | 7.54% | 59.8% |
| 2 | -0.65 | 0.99 | -1.77% | 4.21% | 33.4% |
| 5 | -0.25 | 0.94 | -0.68% | 3.02% | 23.9% |
| 10 | -0.01 | 0.87 | -0.03% | 2.24% | 17.8% |
| 20 | 0.02 | 0.64 | 0.06% | 1.67% | 13.2% |
| 40 | -0.07 | 0.37 | -0.23% | 1.26% | 10.0% |
| 60 | -0.14 | 0.22 | -0.53% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.06 | 0.04 | -0.03 | -0.05 | -0.07 | -0.02 | -0.01 | 0.02 | 0.04 | 0.05 | 0.02 | -0.02 | -0.06 | -0.05 | 0.02 | -0.08 | -0.14 | -0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.59 | -1.39 | 2.76 | -2.76 | 2.28 | 1.42 |
| 2013 | 0.34 | 1.83 | -1.85 | 2.67 | -3.81 | 0.28 | -0.79 |
| 2014 | -0.28 | 0.20 | -1.98 | -0.42 | -4.56 | -0.42 | -1.17 |
| 2015 | -0.20 | 0.35 | -1.89 | 0.41 | -3.86 | -1.03 | -1.69 |
| 2016 | -0.38 | 0.40 | -2.07 | -0.32 | -4.75 | 1.75 | 0.90 |
| 2017 | 0.18 | 1.18 | -1.81 | 0.76 | -4.76 | 0.75 | -0.19 |
| 2018 | -0.00 | 1.13 | -1.57 | 1.29 | -3.31 | -0.66 | -1.46 |
| 2019 | -0.47 | 0.46 | -1.85 | -0.70 | -5.10 | 1.83 | 1.05 |
| 2020 | 0.47 | 1.77 | 1.02 | 2.07 | 0.75 | 0.79 | 0.48 |
| 2021 | 0.09 | 1.46 | 0.18 | 1.16 | -1.24 | 1.32 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.76% against 2.69%).
- Against the market: long side 1.27% a year (Sharpe 1.01), short side 1.42% (Sharpe 0.85; positive = its names lagged the market); long share 47%. Raw: long 9.15%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.32% | 0.28 | 0.33 |
| mid | 51% | 1.38% | 1.25 | 0.33 |
| high | 37% | 0.99% | 0.84 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.033% | 1.2% | 1472 |
| CWEI@2004-01-02 |  | -0.032% | -1.2% | 1303 |
| MTW@2004-01-02 | MTW | 0.029% | 1.1% | 2383 |
| AAVL@2014-07-31 | ADVM | 0.027% | 1.0% | 634 |
| PBF@2012-12-13 | PBF | 0.026% | 1.0% | 1969 |
| UAUA@2006-02-02 | UAL | 0.026% | 1.0% | 2497 |
| SRNE@2013-10-25 | SRNE | -0.025% | -0.9% | 875 |
| VECO@2004-01-02 | VECO | 0.024% | 0.9% | 2488 |
| CHRS@2014-11-06 | CHRS | 0.024% | 0.9% | 1484 |
| MOH@2004-01-02 | MOH | 0.024% | 0.9% | 2483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00105 | 281.1% | -0.2965% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 230.9% | 0.2045% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1636% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00129 | 112.4% | -0.1453% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1271% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00114 | 109.7% | 0.1246% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00114 | 108.0% | -0.1228% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00126 | 95.1% | -0.1194% | -0.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00148 | -75.9% | 0.1125% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00091 | 120.1% | -0.1097% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.52% against 2.50%).
- Against the market: long side 1.19% a year (Sharpe 1.00), short side 1.31% (Sharpe 0.76; positive = its names lagged the market); long share 48%. Raw: long 9.07%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.58% | 0.52 | 0.33 |
| mid | 47% | 1.16% | 1.08 | 0.33 |
| high | 30% | 0.76% | 0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -1.7% | 2272 |
| CWEI@2004-01-02 |  | -0.039% | -1.6% | 1289 |
| HOLI@2008-08-01 | HOLI | 0.033% | 1.3% | 2374 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.1% | 879 |
| DB@2004-01-02 | DB | -0.027% | -1.1% | 2507 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.1% | 1460 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.1% | 1974 |
| MTW@2004-01-02 | MTW | 0.027% | 1.1% | 2375 |
| VECO@2004-01-02 | VECO | 0.025% | 1.0% | 2476 |
| CHRS@2014-11-06 | CHRS | 0.024% | 1.0% | 1480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2239% | -0.9% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00248 | 57.4% | 0.1422% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00123 | 109.7% | 0.1344% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1274% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1224% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1172% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1063% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00061 | 170.8% | 0.1041% | 0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00118 | -87.3% | -0.1035% | -0.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00108 | 95.1% | -0.1023% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **82,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
