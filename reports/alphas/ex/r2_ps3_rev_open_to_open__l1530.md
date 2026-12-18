# r2_ps3_rev_open_to_open__l1530

Diagnostic: minus the residual open -> 15:30 move of t alone, over sigma_id (the leg after the measurement point).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.39 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.90 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 27.7% |
| cost-model cost a year | 9.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.98% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.49 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.50 | 0.15 |
| residual Sharpe after momentum and reversal | 0.39 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.50 |
| rank IC x 100 | 0.45 | 0.44 |
| IC t-stat | 2.85 | 2.25 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.47 |
| Sharpe, gross, best-net half-life | 0.64 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.24 |
| best-net half-life | 20 | 40 |
| style R² | 0.67 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.87 | **0.39** | -0.00 | 0.87 | 0.68 |
| unsmoothed (h0) | 0.50 | 0.22 | 0.05 | 0.28 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.11 | -0.13 | 0.08 | 0.27 | -0.25 | -0.72 | -0.04 | -0.28 | 0.13 | 0.25 | 0.13 | 0.16 | -0.00 | 0.67 | -1.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.06 | 0.50 | -15.49% | 16.77% | 133.1% |
| 2 | -1.84 | 0.83 | -6.99% | 9.90% | 78.5% |
| 5 | -0.90 | 0.87 | -3.54% | 6.70% | 53.2% |
| 10 | -0.50 | 0.82 | -1.92% | 4.85% | 38.5% |
| 20 | -0.35 | 0.64 | -1.33% | 3.49% | 27.7% |
| 40 | -0.36 | 0.38 | -1.35% | 2.54% | 20.2% |
| 60 | -0.40 | 0.23 | -1.52% | 2.14% | 17.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | -0.10 | -0.04 | 0.06 | -0.17 | -0.10 | 0.03 | -0.01 | -0.03 | -0.29 | -0.06 | 0.13 | 0.05 | 0.10 | -0.04 | -0.10 | 0.07 | 0.02 | -0.01 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 2.09 | -1.63 | 0.24 | -10.46 | 2.23 | 0.64 |
| 2013 | 0.32 | 2.09 | -2.46 | 0.73 | -10.74 | 1.15 | -0.98 |
| 2014 | 0.33 | -0.43 | -2.83 | -0.06 | -7.92 | -0.93 | -2.06 |
| 2015 | 0.63 | 0.75 | -1.77 | 0.78 | -6.32 | -0.31 | -1.55 |
| 2016 | 1.10 | 1.17 | -1.35 | 2.17 | -4.55 | 1.11 | -0.23 |
| 2017 | 0.55 | 1.12 | -2.51 | 0.71 | -8.73 | 0.44 | -1.36 |
| 2018 | 0.33 | 1.46 | -1.76 | 1.63 | -7.45 | -0.29 | -1.77 |
| 2019 | 0.33 | 0.05 | -2.72 | -0.48 | -8.18 | 1.13 | -0.38 |
| 2020 | 0.28 | 1.47 | 0.69 | 0.10 | -2.48 | 1.20 | 0.74 |
| 2021 | 0.69 | 0.80 | -0.60 | 0.65 | -3.61 | 1.06 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.87

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.40% against 3.41%).
- Against the market: long side 1.77% a year (Sharpe 0.80), short side 1.65% (Sharpe 0.89; positive = its names lagged the market); long share 52%. Raw: long 9.63%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.42% | 0.97 | 0.33 |
| mid | 37% | 1.26% | 0.84 | 0.34 |
| high | 21% | 0.72% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.045% | -1.3% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.041% | -1.2% | 2014 |
| BZH@2004-01-02 | BZH | 0.035% | 1.0% | 2307 |
| SUPN@2012-05-01 | SUPN | 0.033% | 1.0% | 1638 |
| STRP@2013-08-01 |  | -0.031% | -0.9% | 565 |
| MBI@2004-01-02 | MBI | -0.031% | -0.9% | 2517 |
| X@2004-01-02 | X | -0.031% | -0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2055 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| GES@2004-01-02 | GES | 0.030% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00137 | 281.1% | -0.3845% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00296 | 110.5% | 0.3273% | 1.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00613 | -41.2% | -0.2526% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1805% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00111 | 140.1% | 0.1551% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00129 | 119.6% | 0.1545% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1442% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1432% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00097 | 146.0% | 0.1416% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00125 | 112.4% | -0.1406% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -18% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.63% against 1.53%).
- Against the market: long side 0.48% a year (Sharpe 0.29), short side 1.05% (Sharpe 0.69; positive = its names lagged the market); long share 32%. Raw: long 8.37%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 1.84% | 1.45 | 0.33 |
| mid | 6% | 0.09% | 0.06 | 0.34 |
| high | -26% | -0.39% | -0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.043% | -2.8% | 985 |
| BAS@2005-12-09 | BAS | -0.041% | -2.7% | 1383 |
| GES@2004-01-02 | GES | 0.041% | 2.7% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.040% | -2.6% | 2185 |
| Z@2011-07-20 | Z | -0.035% | -2.3% | 2391 |
| ICPT@2012-10-11 | ICPT | -0.033% | -2.2% | 2013 |
| MBI@2004-01-02 | MBI | -0.033% | -2.1% | 2517 |
| GME@2004-01-02 | GME | -0.029% | -1.9% | 2285 |
| KMRT@2004-01-02 | SHLD | -0.027% | -1.8% | 1490 |
| AVII@2004-01-02 | SRPT | 0.027% | 1.7% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2015% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1964% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1904% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00085 | 199.7% | 0.1703% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00059 | 281.1% | -0.1650% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00108 | 124.5% | 0.1349% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1289% | -0.8% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00229 | 53.7% | 0.1227% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1221% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00110 | 108.0% | 0.1193% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.25 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **7,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
