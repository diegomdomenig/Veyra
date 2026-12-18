# r2_pa20_midspectrum_pc_flow__edge_1530

Continuation of PCs 2 .. the last eigenvalue above the Marchenko-Pastur edge (about 11), partial day as the newer of 2 days.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 16% / 3% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 12.5% |
| cost-model cost a year | 5.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.38% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.58 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.58 |
| residual Sharpe after momentum and reversal | 0.85 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.56 |
| rank IC x 100 | -0.06 | -0.02 |
| IC t-stat | -0.34 | -0.07 |
| P&L t-stat, gross, unsmoothed | 1.22 | 1.75 |
| Sharpe, gross, best-net half-life | 0.66 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.85** | 0.43 | -0.27 | 0.36 |
| unsmoothed (h0) | 0.39 | 0.56 | -0.04 | -0.17 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | -0.01 | 0.10 | -0.04 | -0.04 | 0.47 | 0.26 | 0.29 | 0.16 | -0.29 | -0.34 | -0.23 | -0.24 | 0.18 | 0.40 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.11 | 0.39 | -11.19% | 12.36% | 98.1% |
| 2 | -1.74 | 0.32 | -6.36% | 7.27% | 57.7% |
| 5 | -1.12 | 0.30 | -4.09% | 4.92% | 39.0% |
| 10 | -0.70 | 0.37 | -2.48% | 3.55% | 28.2% |
| 20 | -0.31 | 0.47 | -1.11% | 2.54% | 20.2% |
| 40 | 0.00 | 0.59 | 0.01% | 1.85% | 14.7% |
| 60 | 0.16 | 0.66 | 0.60% | 1.58% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.25 | -0.03 | 0.05 | -0.04 | 0.08 | 0.08 | 0.09 | 0.17 | 0.13 | -0.11 | -0.09 | 0.09 | 0.31 | 0.13 | 0.03 | -0.23 | -0.25 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.34 | -0.45 | 0.20 | -4.43 | 0.34 | -0.45 |
| 2013 | -0.22 | 0.89 | 0.12 | -0.36 | -6.77 | 0.89 | 0.12 |
| 2014 | -0.12 | 1.37 | 0.90 | 0.75 | -3.77 | 1.37 | 0.90 |
| 2015 | -0.91 | 2.00 | 1.66 | -1.10 | -4.47 | 2.00 | 1.66 |
| 2016 | -0.94 | -0.47 | -1.14 | -0.90 | -4.35 | -0.47 | -1.14 |
| 2017 | 0.26 | 0.88 | 0.25 | 0.74 | -3.70 | 0.88 | 0.25 |
| 2018 | 0.54 | -0.50 | -1.17 | 0.89 | -3.61 | -0.50 | -1.17 |
| 2019 | 0.77 | -0.36 | -0.96 | 1.95 | -1.68 | -0.36 | -0.96 |
| 2020 | 0.08 | 1.20 | 0.92 | 1.24 | -0.80 | 1.20 | 0.92 |
| 2021 | -0.14 | 0.36 | -0.11 | 0.28 | -2.85 | 0.36 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 18% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.49% against 2.42%).
- Against the market: long side 1.04% a year (Sharpe 0.50), short side 1.38% (Sharpe 0.63; positive = its names lagged the market); long share 43%. Raw: long 8.91%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.81% | 0.51 | 0.35 |
| mid | 31% | 0.76% | 0.44 | 0.34 |
| high | 35% | 0.86% | 0.59 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.242% | -10.0% | 2013 |
| STRP@2013-08-01 |  | 0.085% | 3.5% | 563 |
| NVAX@2004-01-02 | NVAX | 0.084% | 3.5% | 958 |
| TROX@2012-06-18 | TROX | 0.056% | 2.3% | 1650 |
| CCw@2015-06-19 | CC | -0.055% | -2.3% | 1383 |
| BTAI@2018-03-08 | BTAI | 0.054% | 2.2% | 438 |
| BLNK@2018-02-14 | BLNK | -0.050% | -2.1% | 333 |
| GME@2004-01-02 | GME | 0.047% | 1.9% | 2283 |
| Z@2011-07-20 | Z | 0.046% | 1.9% | 2370 |
| STM@2004-01-02 | STM | 0.046% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00781 | 281.1% | -2.1965% | -9.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01222 | 47.2% | 0.5760% | 2.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01148 | 37.5% | 0.4304% | 1.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00847 | 46.8% | 0.3964% | 1.6% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00772 | 43.1% | -0.3325% | -1.4% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00855 | 37.8% | -0.3230% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00183 | 168.1% | 0.3071% | 1.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00470 | 61.6% | -0.2897% | -1.2% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | -0.01621 | 17.1% | -0.2767% | -1.1% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00560 | -48.6% | -0.2720% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 84% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.37% against 1.42%).
- Against the market: long side 0.78% a year (Sharpe 0.41), short side 0.63% (Sharpe 0.32; positive = its names lagged the market); long share 55%. Raw: long 8.67%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.11% | 0.07 | 0.35 |
| mid | 51% | 0.73% | 0.46 | 0.34 |
| high | 41% | 0.58% | 0.40 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.045% | 3.2% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.040% | 2.8% | 900 |
| AIR@2004-01-02 | AIR | -0.037% | -2.6% | 2517 |
| PAAS@2004-01-02 | PAAS | -0.034% | -2.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.034% | 2.4% | 2325 |
| AG@2010-12-15 | AG | -0.033% | -2.3% | 2238 |
| TSLA@2010-06-29 | TSLA | 0.033% | 2.3% | 2517 |
| LL@2007-11-09 | LL | -0.032% | -2.3% | 2075 |
| PCG@2004-01-02 | PCG | -0.032% | -2.3% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.031% | 2.2% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00164 | 171.6% | 0.2810% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00104 | 193.5% | 0.2012% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1836% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1645% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00165 | 91.1% | 0.1501% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1477% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1450% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00100 | 145.0% | -0.1446% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1363% | -1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00206 | 65.2% | 0.1343% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.13 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **37,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
