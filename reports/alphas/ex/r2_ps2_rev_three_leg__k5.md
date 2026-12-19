# r2_ps2_rev_three_leg__k5

The three-leg score over the 5 newest days (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.13 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / 1% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 18.7% |
| cost-model cost a year | 5.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 1.26% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.57 |
| residual Sharpe after momentum and reversal | 0.85 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.78 |
| rank IC x 100 | -0.00 | -0.03 |
| IC t-stat | -0.00 | -0.17 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.57 |
| Sharpe, gross, best-net half-life | 0.98 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.09 |
| best-net half-life | 10 | 20 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.13 | **0.85** | 0.03 | 0.64 | 0.74 |
| unsmoothed (h0) | 0.98 | 0.56 | 0.03 | 0.61 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.32 | 0.07 | -0.12 | 0.08 | 0.30 | -0.08 | -0.65 | -0.01 | -0.19 | 0.06 | 0.19 | 0.12 | 0.13 | 0.04 | 0.53 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.29 | 0.98 | -6.39% | 8.88% | 70.5% |
| 2 | -0.61 | 1.13 | -1.72% | 4.63% | 36.7% |
| 5 | -0.14 | 1.09 | -0.39% | 3.20% | 25.4% |
| 10 | 0.05 | 0.98 | 0.13% | 2.36% | 18.7% |
| 20 | 0.04 | 0.74 | 0.10% | 1.72% | 13.7% |
| 40 | -0.08 | 0.45 | -0.22% | 1.27% | 10.1% |
| 60 | -0.16 | 0.30 | -0.47% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.11 | 0.12 | 0.03 | 0.09 | 0.09 | -0.04 | -0.04 | -0.09 | 0.17 | 0.23 | 0.14 | 0.12 | 0.11 | 0.05 | 0.05 | -0.07 | -0.10 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.29 | -1.94 | 2.73 | -3.52 | 1.43 | -0.01 |
| 2013 | 0.07 | 2.74 | -1.43 | 2.68 | -5.14 | 1.44 | -0.63 |
| 2014 | -0.20 | 0.50 | -1.89 | -0.61 | -5.38 | -0.09 | -1.25 |
| 2015 | 0.28 | 1.54 | -0.90 | 1.73 | -3.05 | 0.52 | -0.78 |
| 2016 | -0.45 | 0.10 | -2.37 | 0.03 | -4.51 | 0.36 | -0.84 |
| 2017 | 0.31 | 2.03 | -0.89 | 1.81 | -3.75 | 1.62 | 0.06 |
| 2018 | 0.08 | 0.21 | -2.67 | 1.09 | -4.08 | -0.63 | -2.01 |
| 2019 | -0.55 | 0.22 | -2.33 | -1.06 | -6.20 | 1.70 | 0.45 |
| 2020 | 0.11 | 1.70 | 0.92 | 1.72 | 0.29 | 1.26 | 0.82 |
| 2021 | 0.00 | 2.04 | 0.59 | 1.17 | -1.62 | 2.62 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.13

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 3.07% against 3.16%).
- Against the market: long side 1.70% a year (Sharpe 1.11), short side 1.46% (Sharpe 1.06; positive = its names lagged the market); long share 54%. Raw: long 9.58%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.97% | 0.80 | 0.34 |
| mid | 43% | 1.37% | 1.15 | 0.33 |
| high | 26% | 0.82% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.039% | -1.2% | 2328 |
| UNFI@2004-01-02 | UNFI | -0.030% | -1.0% | 2517 |
| TGI@2004-01-02 | TGI | 0.030% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2055 |
| WATT@2014-03-28 | WATT | 0.028% | 0.9% | 669 |
| GLNG@2004-01-02 | GLNG | 0.028% | 0.9% | 2517 |
| CZR@2012-02-08 |  | -0.027% | -0.9% | 1823 |
| X@2004-01-02 | X | -0.027% | -0.9% | 2517 |
| MOH@2004-01-02 | MOH | 0.026% | 0.8% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.026% | 0.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00137 | 199.7% | -0.2746% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2253% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00124 | 170.8% | 0.2115% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2025% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1823% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00125 | 140.1% | 0.1745% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00145 | 109.7% | 0.1594% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1550% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1410% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00164 | 81.1% | -0.1326% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.66% against 2.74%).
- Against the market: long side 1.41% a year (Sharpe 0.93), short side 1.33% (Sharpe 0.97; positive = its names lagged the market); long share 52%. Raw: long 9.29%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.88% | 0.74 | 0.34 |
| mid | 46% | 1.25% | 1.03 | 0.34 |
| high | 22% | 0.61% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHRS@2014-11-06 | CHRS | 0.030% | 1.1% | 1491 |
| AVII@2004-01-02 | SRPT | -0.028% | -1.0% | 2327 |
| WATT@2014-03-28 | WATT | 0.027% | 1.0% | 669 |
| CWEI@2004-01-02 |  | -0.027% | -1.0% | 1337 |
| CZR@2012-02-08 |  | -0.027% | -1.0% | 1819 |
| INSM@2004-01-02 | INSM | 0.026% | 1.0% | 2054 |
| BWS@2004-01-02 | CAL | 0.024% | 0.9% | 2517 |
| WYNw@2006-07-19 | TNL | 0.024% | 0.9% | 2516 |
| CCXI@2012-02-08 | CCXI | 0.023% | 0.9% | 482 |
| ZAGG@2009-11-10 | ZAGG | 0.023% | 0.8% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2450% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1892% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00095 | 193.5% | 0.1838% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00138 | 109.7% | 0.1508% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00101 | 134.8% | 0.1365% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1343% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 130.4% | -0.1337% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1304% | 0.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00152 | -85.4% | 0.1295% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.11 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **75,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
