# r2_pa20_midspectrum_pc_flow__top

Control: the same continuation on the main factors, PCs 1-15 (what the risk model is meant to hold).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 16% / 1% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 12.1% |
| cost-model cost a year | 5.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.65% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | 0.18 |
| residual Sharpe after momentum and reversal | 0.58 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.24 |
| rank IC x 100 | -0.10 | -0.10 |
| IC t-stat | -0.62 | -0.47 |
| P&L t-stat, gross, unsmoothed | 0.25 | 0.56 |
| Sharpe, gross, best-net half-life | 0.44 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.58** | 0.46 | -0.27 | 0.43 |
| unsmoothed (h0) | 0.08 | 0.45 | 0.02 | -0.38 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.24 | 0.05 | 0.11 | -0.04 | -0.05 | 0.52 | 0.25 | 0.33 | 0.17 | -0.32 | -0.34 | -0.28 | -0.26 | 0.22 | 0.46 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.69 | 0.08 | -12.18% | 12.21% | 96.9% |
| 2 | -2.17 | -0.01 | -7.36% | 7.09% | 56.3% |
| 5 | -1.40 | 0.07 | -4.81% | 4.80% | 38.1% |
| 10 | -0.92 | 0.17 | -3.15% | 3.46% | 27.5% |
| 20 | -0.51 | 0.28 | -1.75% | 2.48% | 19.7% |
| 40 | -0.21 | 0.38 | -0.72% | 1.80% | 14.3% |
| 60 | -0.05 | 0.44 | -0.19% | 1.53% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.28 | -0.01 | 0.11 | 0.02 | 0.09 | 0.12 | 0.14 | 0.12 | 0.03 | -0.02 | -0.07 | 0.07 | 0.25 | 0.08 | 0.03 | -0.17 | -0.22 | -0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.12 | -0.96 | 0.05 | -5.82 | -0.12 | -0.96 |
| 2013 | -0.43 | 0.45 | -0.57 | -0.28 | -7.58 | 0.45 | -0.57 |
| 2014 | 0.01 | 1.90 | 1.28 | 0.64 | -4.41 | 1.90 | 1.28 |
| 2015 | -0.31 | 1.63 | 1.30 | 0.15 | -3.94 | 1.63 | 1.30 |
| 2016 | 0.07 | -0.55 | -1.22 | -0.02 | -4.18 | -0.55 | -1.22 |
| 2017 | 0.67 | 0.48 | -0.13 | 0.81 | -3.81 | 0.48 | -0.13 |
| 2018 | 0.10 | 0.15 | -0.46 | 0.71 | -3.88 | 0.15 | -0.46 |
| 2019 | 0.26 | -0.55 | -1.12 | 0.79 | -3.09 | -0.55 | -1.12 |
| 2020 | -1.22 | 0.78 | 0.51 | -1.27 | -3.38 | 0.78 | 0.51 |
| 2021 | -0.07 | -0.26 | -0.74 | 0.52 | -2.50 | -0.26 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -9% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.63% against 1.59%).
- Against the market: long side 0.94% a year (Sharpe 0.42), short side 0.65% (Sharpe 0.33; positive = its names lagged the market); long share 59%. Raw: long 8.80%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.28% | 0.19 | 0.35 |
| mid | 38% | 0.60% | 0.39 | 0.34 |
| high | 44% | 0.70% | 0.47 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.071% | 4.5% | 958 |
| ICPT@2012-10-11 | ICPT | -0.066% | -4.1% | 2013 |
| BODY@2010-10-15 | BODY | -0.056% | -3.5% | 398 |
| BTAI@2018-03-08 | BTAI | 0.054% | 3.4% | 438 |
| NABI@2004-01-02 | VXRT | 0.049% | 3.1% | 313 |
| AFFY@2006-12-15 | AFFY | 0.046% | 2.9% | 270 |
| TROX@2012-06-18 | TROX | 0.046% | 2.9% | 1650 |
| SI@2019-11-07 | SI | -0.042% | -2.7% | 228 |
| BLNK@2018-02-14 | BLNK | -0.041% | -2.6% | 333 |
| FLGT@2016-09-29 | FLGT | -0.038% | -2.4% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00222 | 281.1% | -0.6246% | -3.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01258 | 47.2% | 0.5931% | 3.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00865 | 46.8% | 0.4046% | 2.6% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00810 | -48.6% | -0.3933% | -2.5% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00859 | 43.1% | -0.3698% | -2.3% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00931 | 37.5% | 0.3490% | 2.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00635 | 51.3% | -0.3259% | -2.1% |  |
| 2012-03-05 | BVSN@2004-01-02 | BVSN | 0.02392 | 12.9% | 0.3082% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00188 | 145.0% | 0.2730% | 1.7% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00852 | 31.8% | 0.2714% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 226% of the gross P&L (13% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.23% against 0.28%).
- Against the market: long side 0.21% a year (Sharpe 0.11), short side 0.07% (Sharpe 0.04; positive = its names lagged the market); long share 74%. Raw: long 8.09%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -125% | -0.35% | -0.23 | 0.35 |
| mid | 159% | 0.45% | 0.31 | 0.34 |
| high | 66% | 0.18% | 0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.053% | -18.8% | 2008 |
| W@2014-10-02 | W | 0.047% | 16.8% | 1572 |
| ENPH@2012-03-30 | ENPH | 0.038% | 13.7% | 957 |
| AG@2010-12-15 | AG | 0.035% | 12.4% | 2238 |
| MTW@2004-01-02 | MTW | 0.034% | 12.3% | 2408 |
| Z@2011-07-20 | Z | 0.034% | 12.3% | 2318 |
| PVG@2012-01-12 | PVG | 0.034% | 12.3% | 1404 |
| SA@2004-04-20 | SA | 0.033% | 11.9% | 2389 |
| PRTA@2012-12-21 | PRTA | -0.031% | -11.0% | 1908 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 10.7% | 2325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00154 | 281.1% | -0.4331% | -15.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1991% | 7.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00111 | 172.2% | -0.1909% | -6.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00157 | 108.0% | 0.1693% | 6.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00194 | 83.0% | 0.1613% | 5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1611% | 5.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00105 | 145.0% | -0.1526% | -5.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00140 | 92.8% | -0.1302% | -4.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00209 | 60.8% | 0.1272% | 4.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00164 | -74.4% | 0.1219% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.06 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **36,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
