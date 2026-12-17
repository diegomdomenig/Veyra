# r2_ps3_rev_open_to_open__l1530

Diagnostic: minus the residual open -> 15:30 move of t alone, over sigma_id (the leg after the measurement point).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.42 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.92 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 27.7% |
| cost-model cost a year | 9.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.94% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.49 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.15 |
| residual Sharpe after momentum and reversal | 0.42 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.50 |
| rank IC x 100 | 0.45 | 0.45 |
| IC t-stat | 2.87 | 2.29 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.47 |
| Sharpe, gross, best-net half-life | 0.63 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.24 |
| best-net half-life | 20 | 40 |
| style R² | 0.67 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.86 | **0.42** | -0.01 | 0.87 | 0.69 |
| unsmoothed (h0) | 0.48 | 0.21 | 0.05 | 0.28 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.11 | -0.12 | 0.07 | 0.25 | -0.26 | -0.72 | -0.05 | -0.26 | 0.12 | 0.24 | 0.12 | 0.04 | -0.01 | 0.67 | -1.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.04 | 0.48 | -15.53% | 16.77% | 133.1% |
| 2 | -1.83 | 0.83 | -6.98% | 9.89% | 78.5% |
| 5 | -0.90 | 0.86 | -3.56% | 6.70% | 53.1% |
| 10 | -0.50 | 0.81 | -1.95% | 4.85% | 38.5% |
| 20 | -0.35 | 0.63 | -1.34% | 3.49% | 27.7% |
| 40 | -0.35 | 0.38 | -1.34% | 2.54% | 20.1% |
| 60 | -0.40 | 0.23 | -1.53% | 2.14% | 17.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | -0.09 | -0.04 | 0.07 | -0.17 | -0.10 | 0.03 | -0.02 | -0.03 | -0.30 | -0.05 | 0.12 | 0.05 | 0.10 | -0.04 | -0.10 | 0.08 | 0.02 | -0.01 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 2.05 | -1.65 | 0.30 | -10.34 | 2.11 | 0.54 |
| 2013 | 0.36 | 2.28 | -2.26 | 0.87 | -10.62 | 1.45 | -0.70 |
| 2014 | 0.36 | -0.43 | -2.84 | -0.03 | -7.88 | -0.98 | -2.12 |
| 2015 | 0.61 | 0.82 | -1.74 | 0.73 | -6.40 | -0.24 | -1.50 |
| 2016 | 1.09 | 1.14 | -1.39 | 2.14 | -4.63 | 1.05 | -0.30 |
| 2017 | 0.55 | 1.05 | -2.55 | 0.65 | -8.75 | 0.45 | -1.34 |
| 2018 | 0.32 | 1.45 | -1.77 | 1.66 | -7.50 | -0.30 | -1.77 |
| 2019 | 0.30 | 0.00 | -2.78 | -0.53 | -8.24 | 1.06 | -0.47 |
| 2020 | 0.25 | 1.41 | 0.65 | 0.04 | -2.51 | 1.13 | 0.67 |
| 2021 | 0.73 | 0.81 | -0.57 | 0.66 | -3.57 | 1.14 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.86

- Top 1% of name-days: 65% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.37% against 3.39%).
- Against the market: long side 1.77% a year (Sharpe 0.81), short side 1.62% (Sharpe 0.87; positive = its names lagged the market); long share 52%. Raw: long 9.61%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.47% | 0.96 | 0.34 |
| mid | 37% | 1.24% | 0.83 | 0.34 |
| high | 20% | 0.68% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.043% | -1.3% | 1491 |
| ICPT@2004-01-02 | ICPT | -0.040% | -1.2% | 2014 |
| BZH@2004-01-02 | BZH | 0.035% | 1.0% | 2307 |
| SUPN@2012-05-01 | SUPN | 0.033% | 1.0% | 1638 |
| STRP@2013-08-01 |  | -0.031% | -0.9% | 565 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2055 |
| MBI@2004-01-02 | MBI | -0.030% | -0.9% | 2517 |
| X@2004-01-02 | X | -0.030% | -0.9% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.029% | -0.9% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00135 | 281.1% | -0.3793% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00294 | 110.5% | 0.3248% | 1.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00601 | -41.2% | -0.2478% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00095 | 199.7% | 0.1892% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00128 | 119.6% | 0.1525% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1511% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1422% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00135 | 103.9% | 0.1398% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1388% | -0.4% |  |
| 2014-01-10 | ICPT@2004-01-02 | ICPT | -0.00224 | 61.6% | -0.1379% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.60% against 1.49%).
- Against the market: long side 0.46% a year (Sharpe 0.28), short side 1.03% (Sharpe 0.67; positive = its names lagged the market); long share 31%. Raw: long 8.32%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 1.86% | 1.44 | 0.33 |
| mid | 4% | 0.07% | 0.05 | 0.34 |
| high | -29% | -0.44% | -0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.043% | -2.9% | 985 |
| BAS@2005-12-09 | BAS | -0.040% | -2.7% | 1383 |
| GES@2004-01-02 | GES | 0.040% | 2.7% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.038% | -2.5% | 2180 |
| Z@2011-07-20 | Z | -0.035% | -2.3% | 2391 |
| ICPT@2004-01-02 | ICPT | -0.033% | -2.2% | 2013 |
| MBI@2004-01-02 | MBI | -0.032% | -2.2% | 2517 |
| GME@2004-01-02 | GME | -0.028% | -1.9% | 2285 |
| AVII@2004-01-02 | SRPT | 0.027% | 1.8% | 2327 |
| KMRT@2004-01-02 | SHLD | -0.027% | -1.8% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2009% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1926% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1853% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00088 | 199.7% | 0.1749% | 1.2% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00058 | 281.1% | -0.1633% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1326% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1304% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00093 | 130.0% | -0.1215% | -0.8% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00226 | 53.7% | 0.1215% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00127 | 92.7% | 0.1177% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.22 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **1,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
