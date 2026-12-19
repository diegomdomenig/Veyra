# r2_ps2_rev_three_leg__1530_l0

lambda = 0: the overnight leg left out (d = t to 15:30).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.80 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.09 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 24.3% |
| cost-model cost a year | 7.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.07% / 1.55% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.76 | 0.33 |
| residual Sharpe after momentum and reversal | 0.80 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.71 |
| rank IC x 100 | 0.34 | 0.34 |
| IC t-stat | 2.20 | 1.90 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.11 |
| Sharpe, gross, best-net half-life | 0.98 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.01 |
| best-net half-life | 10 | 20 |
| style R² | 0.72 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.06 | **0.80** | -0.03 | 0.89 | 0.77 |
| unsmoothed (h0) | 0.76 | 0.32 | 0.04 | 0.57 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.36 | 0.10 | -0.11 | 0.08 | 0.28 | -0.13 | -0.79 | 0.00 | -0.24 | 0.08 | 0.22 | 0.11 | 0.13 | 0.03 | 0.72 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.46 | 0.76 | -8.40% | 10.74% | 85.2% |
| 2 | -0.63 | 1.05 | -2.37% | 6.03% | 47.9% |
| 5 | -0.11 | 1.06 | -0.43% | 4.17% | 33.1% |
| 10 | 0.08 | 0.98 | 0.31% | 3.06% | 24.3% |
| 20 | 0.07 | 0.75 | 0.26% | 2.24% | 17.8% |
| 40 | -0.07 | 0.44 | -0.25% | 1.66% | 13.2% |
| 60 | -0.16 | 0.27 | -0.61% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.03 | 0.02 | -0.01 | -0.08 | 0.00 | 0.08 | -0.08 | -0.20 | -0.16 | 0.08 | 0.21 | 0.11 | 0.02 | -0.01 | -0.02 | 0.04 | -0.02 | -0.00 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.02 | -0.34 | 1.63 | -5.17 | 2.21 | 0.62 |
| 2013 | 0.05 | 2.22 | -0.79 | 0.98 | -6.42 | 1.82 | -0.31 |
| 2014 | 0.07 | -0.06 | -1.67 | -0.49 | -5.33 | -0.41 | -1.54 |
| 2015 | 0.63 | 0.95 | -0.74 | 1.32 | -3.37 | 0.34 | -0.86 |
| 2016 | 0.55 | 1.01 | -0.73 | 1.77 | -2.53 | 1.04 | -0.23 |
| 2017 | 0.53 | 1.29 | -0.95 | 0.97 | -5.01 | 1.04 | -0.60 |
| 2018 | 0.44 | 0.95 | -1.15 | 2.07 | -3.66 | 0.29 | -1.18 |
| 2019 | 0.09 | 0.72 | -1.15 | -0.75 | -5.53 | 1.50 | 0.10 |
| 2020 | 0.75 | 1.87 | 1.36 | 1.36 | -0.05 | 1.69 | 1.29 |
| 2021 | 0.09 | 1.07 | 0.12 | 0.12 | -2.40 | 1.26 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.06

- Top 1% of name-days: 68% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.98% against 3.98%).
- Against the market: long side 2.23% a year (Sharpe 1.06), short side 1.76% (Sharpe 0.98; positive = its names lagged the market); long share 56%. Raw: long 10.09%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.34% | 0.94 | 0.33 |
| mid | 40% | 1.61% | 1.12 | 0.34 |
| high | 26% | 1.03% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.039% | -1.0% | 2014 |
| AMC@2013-12-18 | AMC | -0.037% | -0.9% | 1491 |
| INSM@2004-01-02 | INSM | 0.035% | 0.9% | 2055 |
| SIG@2004-11-16 | SIG | 0.031% | 0.8% | 2517 |
| INHX@2004-06-04 |  | 0.031% | 0.8% | 39 |
| TGI@2004-01-02 | TGI | 0.030% | 0.8% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.030% | 0.7% | 2517 |
| BZH@2004-01-02 | BZH | 0.028% | 0.7% | 2307 |
| X@2004-01-02 | X | -0.028% | -0.7% | 2517 |
| BTE@2006-03-27 | BTE | -0.028% | -0.7% | 984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00134 | 281.1% | -0.3760% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00223 | 140.1% | 0.3120% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00181 | 110.5% | 0.2000% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1737% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00100 | 170.8% | 0.1710% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1707% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00142 | 112.4% | -0.1594% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1498% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1465% | 0.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00352 | -41.2% | -0.1451% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.66% against 2.59%).
- Against the market: long side 1.14% a year (Sharpe 0.61), short side 1.45% (Sharpe 0.88; positive = its names lagged the market); long share 44%. Raw: long 9.02%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.85% | 1.37 | 0.33 |
| mid | 26% | 0.67% | 0.46 | 0.34 |
| high | 3% | 0.07% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -2.9% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.039% | -1.5% | 2013 |
| MBI@2004-01-02 | MBI | -0.037% | -1.4% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | -1.3% | 984 |
| IMMU@2004-01-02 |  | -0.032% | -1.2% | 920 |
| WTW@2004-01-02 | WW | -0.031% | -1.2% | 2411 |
| GES@2004-01-02 | GES | 0.030% | 1.1% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 1.0% | 1087 |
| ASPS@2009-08-10 | ASPS | -0.027% | -1.0% | 2185 |
| STRP@2013-08-01 |  | -0.027% | -1.0% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2401% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00166 | 134.8% | -0.2244% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1859% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1699% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1498% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1325% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00065 | 199.7% | 0.1289% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1282% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00084 | 145.0% | 0.1211% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1170% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.23 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **76,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
