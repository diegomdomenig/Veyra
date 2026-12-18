# r2_ps55_rev_gate_illiq_shock__1530_iprev_volume

15:30 Z_3 times the close-panel volume part 2 R(-av_5) alone.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.02** |
| Sharpe, gross, unsmoothed | 2.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.11 / 2.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.09 / 2.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.70 |
| IC t-stat (Newey-West, 10 lags) | 7.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 7.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.17 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.80 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 12.0% |
| cost-model cost a year | 4.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.02 | 1.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.02 | 1.83 |
| residual Sharpe after momentum and reversal | 2.11 | 1.97 |
| Sharpe, gross, returns clipped at ±30% | 2.09 | 1.85 |
| rank IC x 100 | 0.40 | 0.40 |
| IC t-stat | 7.97 | 7.06 |
| P&L t-stat, gross, unsmoothed | 6.00 | 5.28 |
| Sharpe, gross, best-net half-life | 0.97 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.02 | **2.11** | -0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 2.02 | 2.11 | -0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.18 | -0.05 | -0.04 | -0.01 | 0.21 | 0.09 | -0.03 | 0.11 | -0.04 | -0.06 | -0.12 | -0.04 | 0.04 | 0.11 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.17 | 2.02 | -8.41% | 10.53% | 83.6% |
| 2 | -3.99 | 1.47 | -4.86% | 6.40% | 50.8% |
| 5 | -2.72 | 1.08 | -3.36% | 4.44% | 35.3% |
| 10 | -1.91 | 0.85 | -2.43% | 3.26% | 25.9% |
| 20 | -1.10 | 0.83 | -1.50% | 2.38% | 18.9% |
| 40 | -0.40 | 0.93 | -0.61% | 1.76% | 14.0% |
| 60 | -0.11 | 0.97 | -0.19% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.16 | -0.01 | -0.04 | -0.07 | -0.02 | -0.04 | -0.08 | -0.00 | -0.04 | 0.01 | -0.03 | -0.01 | -0.03 | -0.07 | -0.03 | -0.06 | -0.06 | -0.09 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 1.79 | -9.49 | 1.79 | -9.49 | 0.85 | -0.21 |
| 2013 | 0.64 | 4.18 | -8.58 | 4.18 | -8.58 | 0.84 | -0.67 |
| 2014 | 0.23 | 1.53 | -10.12 | 1.53 | -10.12 | 2.11 | 1.17 |
| 2015 | 0.46 | 1.41 | -8.15 | 1.41 | -8.15 | -0.35 | -1.66 |
| 2016 | 0.28 | 0.76 | -8.78 | 0.76 | -8.78 | 3.01 | 1.76 |
| 2017 | 0.64 | 3.84 | -7.66 | 3.84 | -7.66 | 0.62 | -0.77 |
| 2018 | -0.07 | -0.09 | -10.82 | -0.09 | -10.82 | 1.93 | 0.69 |
| 2019 | 0.37 | 2.44 | -8.22 | 2.44 | -8.22 | -0.48 | -1.71 |
| 2020 | 0.64 | 3.05 | -2.66 | 3.05 | -2.66 | 0.10 | -0.80 |
| 2021 | 0.31 | 1.94 | -5.36 | 1.94 | -5.36 | 1.15 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.02

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 2.09 (return a year 2.33% against 2.38%).
- Against the market: long side 1.08% a year (Sharpe 1.49), short side 1.29% (Sharpe 1.85; positive = its names lagged the market); long share 46%. Raw: long 8.97%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.39% | 1.78 | 0.33 |
| mid | 16% | 0.37% | 0.51 | 0.34 |
| high | 26% | 0.61% | 0.90 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.036% | 1.5% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.035% | -1.5% | 1595 |
| CLVS@2011-11-16 | CLVS | 0.033% | 1.4% | 1913 |
| BCEI@2011-12-15 |  | 0.031% | 1.3% | 1570 |
| CLF@2004-01-02 | CLF | 0.031% | 1.3% | 2223 |
| KMRT@2004-01-02 | SHLD | 0.030% | 1.3% | 1490 |
| TSLA@2010-06-29 | TSLA | 0.030% | 1.3% | 2517 |
| MBI@2004-01-02 | MBI | 0.029% | 1.2% | 2517 |
| WWE@2004-01-02 | WWE | 0.029% | 1.2% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.027% | 1.1% | 2180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00087 | 281.1% | 0.2450% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00118 | 146.0% | 0.1723% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1681% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1421% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1367% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 130.4% | -0.1105% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00085 | 121.7% | -0.1031% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00101 | 99.8% | -0.1008% | -0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00121 | 81.1% | 0.0985% | 0.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00110 | 86.9% | 0.0957% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.29 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **60,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
