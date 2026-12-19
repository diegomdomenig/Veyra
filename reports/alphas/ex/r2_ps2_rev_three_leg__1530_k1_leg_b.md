# r2_ps2_rev_three_leg__1530_k1_leg_b

Diagnostic: minus today's open -> VWAP leg alone, to 15:30 (the purest test of the leg).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.16 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.76 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 19.0% |
| cost-model cost a year | 6.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.50% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.38 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.37 | -0.00 |
| residual Sharpe after momentum and reversal | 0.16 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.38 |
| rank IC x 100 | 0.45 | 0.41 |
| IC t-stat | 2.95 | 2.09 |
| P&L t-stat, gross, unsmoothed | 1.05 | -0.01 |
| Sharpe, gross, best-net half-life | 0.36 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.25 |
| best-net half-life | 40 | 60 |
| style R² | 0.63 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.73 | **0.16** | -0.00 | 0.80 | 0.67 |
| unsmoothed (h0) | 0.37 | 0.10 | 0.05 | 0.25 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.02 | -0.11 | 0.09 | 0.21 | -0.44 | -0.57 | -0.12 | -0.30 | 0.21 | 0.30 | 0.19 | 0.21 | -0.08 | 0.63 | -1.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.34 | 0.37 | -15.81% | 16.66% | 132.2% |
| 2 | -2.13 | 0.66 | -7.57% | 9.68% | 76.8% |
| 5 | -1.11 | 0.73 | -4.07% | 6.49% | 51.5% |
| 10 | -0.64 | 0.72 | -2.32% | 4.67% | 37.0% |
| 20 | -0.43 | 0.58 | -1.53% | 3.33% | 26.4% |
| 40 | -0.40 | 0.36 | -1.39% | 2.40% | 19.0% |
| 60 | -0.42 | 0.23 | -1.46% | 2.01% | 16.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | -0.11 | -0.02 | 0.06 | -0.11 | -0.04 | 0.00 | 0.02 | 0.01 | -0.28 | -0.01 | 0.11 | 0.03 | 0.11 | -0.06 | -0.16 | 0.11 | 0.05 | -0.00 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.49 | -1.35 | 1.20 | -9.70 | 2.08 | 0.96 |
| 2013 | 0.60 | 2.03 | -2.54 | 1.28 | -10.76 | 0.23 | -1.22 |
| 2014 | 0.25 | -0.55 | -3.08 | -0.42 | -8.56 | -1.09 | -1.96 |
| 2015 | 0.59 | 0.16 | -2.41 | 0.41 | -6.62 | -1.12 | -1.98 |
| 2016 | 1.04 | 1.00 | -1.48 | 2.09 | -4.76 | 1.14 | 0.12 |
| 2017 | 0.46 | 1.64 | -2.10 | 0.31 | -9.38 | 0.25 | -1.06 |
| 2018 | 0.41 | 1.59 | -1.78 | 1.53 | -7.47 | -0.92 | -1.98 |
| 2019 | 0.06 | -0.57 | -3.40 | -0.99 | -8.83 | 1.16 | 0.13 |
| 2020 | 0.14 | 1.19 | 0.37 | -0.06 | -2.73 | 0.79 | 0.43 |
| 2021 | 0.62 | 0.61 | -0.82 | 0.30 | -4.10 | 1.04 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.73

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.69% against 2.67%).
- Against the market: long side 1.29% a year (Sharpe 0.64), short side 1.38% (Sharpe 0.78; positive = its names lagged the market); long share 48%. Raw: long 9.16%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.31% | 0.96 | 0.33 |
| mid | 33% | 0.89% | 0.60 | 0.34 |
| high | 18% | 0.47% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | -1.7% | 2014 |
| AMC@2013-12-18 | AMC | -0.039% | -1.5% | 1491 |
| SUPN@2012-05-01 | SUPN | 0.035% | 1.3% | 1638 |
| GME@2004-01-02 | GME | -0.033% | -1.2% | 2285 |
| BZH@2004-01-02 | BZH | 0.031% | 1.2% | 2307 |
| GES@2004-01-02 | GES | 0.030% | 1.1% | 2517 |
| X@2004-01-02 | X | -0.029% | -1.1% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.029% | -1.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.028% | -1.1% | 985 |
| MVIS@2004-01-02 | MVIS | -0.028% | -1.0% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00147 | 281.1% | -0.4136% | -1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00312 | 110.5% | 0.3451% | 1.3% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00457 | -41.2% | -0.1885% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1764% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00182 | 96.0% | -0.1746% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00077 | 199.7% | 0.1529% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00125 | 112.4% | -0.1401% | -0.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00223 | 61.6% | -0.1371% | -0.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00249 | 52.9% | 0.1317% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1306% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -50% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.21% against 1.10%).
- Against the market: long side 0.22% a year (Sharpe 0.14), short side 0.88% (Sharpe 0.59; positive = its names lagged the market); long share 20%. Raw: long 8.11%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 171% | 1.88% | 1.56 | 0.32 |
| mid | -7% | -0.07% | -0.06 | 0.34 |
| high | -64% | -0.71% | -0.60 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.061% | -5.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.042% | -3.8% | 2013 |
| BAS@2005-12-09 | BAS | -0.041% | -3.8% | 1383 |
| NVAX@2004-01-02 | NVAX | -0.040% | -3.6% | 985 |
| GES@2004-01-02 | GES | 0.039% | 3.5% | 2517 |
| Z@2011-07-20 | Z | -0.032% | -2.9% | 2391 |
| ASPS@2009-08-10 | ASPS | -0.031% | -2.8% | 2185 |
| HNI@2004-01-02 | HNI | 0.030% | 2.7% | 2517 |
| AVII@2004-01-02 | SRPT | 0.029% | 2.6% | 2327 |
| SUPN@2012-05-01 | SUPN | 0.027% | 2.5% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2496% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00132 | 134.8% | -0.1785% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1748% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1626% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00076 | 199.7% | 0.1519% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1513% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1355% | -1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00102 | 124.5% | 0.1267% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1113% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00103 | 108.0% | 0.1112% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.23 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **77,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
